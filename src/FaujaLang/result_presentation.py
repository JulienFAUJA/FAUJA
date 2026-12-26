# SPDX-License-Identifier: MPL-2.0
"""Classification des résultats destinés à une vue, sans dépendance Qt."""

from __future__ import annotations

import json
import mimetypes
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ResultContent:
    kind: str
    text: str = ""
    paths: tuple[Path, ...] = ()
    path: Path | None = None
    metadata: tuple[tuple[str, str], ...] = ()
    source_path: Path | None = None


@dataclass(frozen=True)
class FileResultPage:
    paths: tuple[Path, ...]
    size: int
    index: int = 0

    @property
    def items(self) -> tuple[Path, ...]:
        start = self.index * self.size
        return self.paths[start:start + self.size]

    @property
    def count(self) -> int:
        return max(1, (len(self.paths) + self.size - 1) // self.size)

    @property
    def label(self) -> str:
        return f"Page {self.index + 1} / {self.count} · {len(self.paths)} fichier(s)"

    def can_move(self, delta: int) -> bool:
        return 0 <= self.index + delta < self.count


def _existing_file(value: object) -> Path | None:
    if not isinstance(value, (str, Path)):
        return None
    try:
        path = Path(value)
        return path if path.is_file() else None
    except (OSError, ValueError):
        return None


_INVENTORY_COLUMNS = {
    'RESEAU.NETSTAT': ('connexions', 'Connexions et ports locaux', 'LocalAddress',
                       (('LocalPort', 'Port local'), ('protocole', 'Protocole'), ('etat', 'État'),
                        ('RemoteAddress', 'Adresse distante'), ('RemotePort', 'Port distant'),
                        ('OwningProcess', 'PID'), ('processus', 'Processus'))),
    'RESEAU.IPCONFIG': ('interfaces', 'Interfaces', 'interface',
                        (('id', 'Indice'), ('etat', 'État'), ('adresses', 'Adresses'),
                         ('passerelles', 'Passerelles'), ('dns', 'DNS'))),
    'RESEAU.ROUTES': ('routes', 'Routes', 'DestinationPrefix',
                      (('InterfaceAlias', 'Interface'), ('NextHop', 'Passerelle'),
                       ('RouteMetric', 'Métrique'))),
    'RESEAU.VOISINS': ('voisins', 'Voisins en cache', 'IPAddress',
                       (('InterfaceAlias', 'Interface'), ('LinkLayerAddress', 'Adresse physique'), ('etat', 'État'))),
    'RESEAU.VPN_LISTER': ('profils', 'Profils VPN', 'profil',
                          (('etat', 'État'), ('tunnel', 'Tunnel'), ('fournisseur', 'Fournisseur'))),
}


def format_inventory(value: object) -> str | None:
    if not isinstance(value, dict) or value.get('schema_version') != 1:
        return None
    action = value.get('action')
    if action == 'RESEAU.PING':
        host, sent, received, loss = (value.get(name) for name in ('hote', 'envoyes', 'recus', 'perte_pct'))
        if (isinstance(host, str) and type(sent) is int and type(received) is int
                and type(loss) in (int, float)):
            lines = [f'{host} · {received}/{sent} reçues · {loss:g} % de perte']
            probes = value.get('essais')
            if isinstance(probes, list):
                for probe in probes:
                    if not isinstance(probe, dict) or not isinstance(probe.get('etat'), str):
                        continue
                    status = probe['etat']
                    delay = probe.get('latence_ms')
                    lines.append(f'{status} · {delay:g} ms' if type(delay) in (int, float) else status)
            return '\n'.join(lines)
        return None
    if not isinstance(action, str) or action not in _INVENTORY_COLUMNS:
        return None
    key, label, name, columns = _INVENTORY_COLUMNS[action]
    rows = value.get(key)
    if not isinstance(rows, list) or not all(isinstance(row, dict) and isinstance(row.get(name), str) for row in rows):
        return None
    lines = [f'{label} · {len(rows)}']
    for row in rows:
        fields = [row[name]]
        for field, title in columns:
            item = row.get(field)
            if item is not None and item != '' and item != []:
                text = ', '.join(map(str, item)) if isinstance(item, list) else str(item)
                fields.append(f'{title} {text}')
        lines.append(' · '.join(fields))
    warnings = value.get('avertissements', [])
    if isinstance(warnings, list):
        lines.extend(f'Avertissement · {warning}' for warning in warnings if isinstance(warning, str))
    return '\n'.join(lines)


def _text(value: object) -> str:
    inventory = format_inventory(value)
    if inventory is not None:
        return inventory
    if isinstance(value, list):
        if all(not isinstance(item, (list, dict)) for item in value):
            return "\n".join(map(str, value))
        return json.dumps(value, ensure_ascii=False, indent=2, default=str)
    return str(value)


def format_code_matches(matches, skipped=None):
    rows = [f"{item['source']}:{item['ligne']} · {item['signature'] or item['nom']}" for item in matches]
    if not rows:
        rows.append("Aucune déclaration Python trouvée.")
    if skipped:
        rows.append(f"{len(skipped)} fichier(s) Python ignoré(s)")
        rows.extend(f"  {path} · {error}" for path, error in skipped.items())
    return "\n".join(rows)


def classify_result(execution: dict[str, object]) -> ResultContent:
    """Classe le dernier retour, en conservant le repli texte des anciens clients."""
    results = execution.get("results") or []
    if not isinstance(results, list) or not results:
        return ResultContent("empty", "Aucune sortie")
    value = results[-1]
    subjects = execution.get("result_subjects")
    subject = subjects[-1] if isinstance(subjects, list) and len(subjects) == len(results) else None
    if value is None:
        return ResultContent("empty", "Aucune sortie")
    if subject == "code":
        return ResultContent("text", format_code_matches(value, execution.get("skipped_python_files")))
    if isinstance(value, dict) and value.get('kind') == 'reference_comparison':
        matches = [face for face in value.get('faces', [])
                   if isinstance(face, dict) and face.get('matched') is True]
        paths = tuple(dict.fromkeys(path for face in matches
                                    if (path := _existing_file(face.get('source'))) is not None))
        partial = value.get('status') == 'partial'
        summary = 'Analyse partielle' if partial else 'Comparaison terminée'
        if 'indexed_files' in value:
            summary += f" · {value['indexed_files']} photos indexées"
            if value['matching_files'] > len(paths):
                summary += f" · {len(paths)} sur {value['matching_files']} correspondances"
        elif value.get('mode') == 'fast':
            summary += ' · mode rapide'
        skipped = value.get('skipped_files') or []
        ignored_count = value.get('skipped_count', len(skipped))
        ignored = f' · {ignored_count} fichier(s) ignoré(s)' if ignored_count else ''
        metadata = (('Fichiers non analysés', '\n'.join(map(str, skipped))),) if skipped else ()
        if value.get('mode') == 'fast':
            metadata = (('Mode', 'Rapide · moteur différent du mode précis'),) + metadata
            if value.get('backend'):
                metadata += (('Moteur', str(value['backend'])),)
        if paths:
            if 'indexed_files' in value and value['matching_files'] > len(paths):
                return ResultContent('files', summary + ignored, paths=paths, metadata=metadata)
            return ResultContent('files', f'{summary} : {len(paths)} média(s) correspondant(s).{ignored}', paths=paths, metadata=metadata)
        if matches:
            return ResultContent('text', summary + ' : correspondances trouvées, fichiers indisponibles.')
        return ResultContent('empty_files', summary + ' : aucune correspondance dans les médias analysés.' + ignored, metadata=metadata)
    if isinstance(value, dict) and isinstance(value.get("recognition"), dict):
        recognition = value["recognition"]
        sources = execution.get("result_sources")
        source_photo = (_existing_file(sources[-1])
                        if isinstance(sources, list) and len(sources) == len(results) else None)
        if recognition.get("action") != "recognized":
            return ResultContent("recognition", "Personne non reconnue", source_path=source_photo)
        candidates = recognition.get("candidates")
        first = candidates[0] if isinstance(candidates, list) and candidates else {}
        first = first if isinstance(first, dict) else {}
        name = first.get("display_name") or recognition.get("display_name") or "Personne sans nom"
        # Public SDK resources are authoritative; never reconstruct private paths.
        portrait = value.get("portrait")
        raw_path = None
        if isinstance(portrait, dict):
            image = portrait.get("image")
            if (portrait.get("status") == "available" and isinstance(image, dict)
                    and image.get("kind") == "image"
                    and recognition.get("person_id") is not None
                    and str(portrait.get("person_id")) == str(recognition["person_id"])
                    and str(first.get("person_id")) == str(recognition["person_id"])):
                raw_path = image.get("path")
        elif "portrait" not in value:
            # Old providers may already supply a resolved absolute candidate path.
            raw_path = first.get("image_rel_path")
        photo = None
        if isinstance(raw_path, str):
            try:
                if Path(raw_path).is_absolute():
                    photo = _existing_file(raw_path)
            except (OSError, ValueError):
                pass
        fields = [("Nom", str(name)), ("État", "Reconnu")]
        for key, label in (("person_id", "Identifiant"), ("name_status", "Statut du nom"),
                           ("previous_seen_at", "Dernière apparition")):
            if recognition.get(key) is not None:
                fields.append((label, str(recognition[key])))
        distance = recognition.get("match_distance_sq")
        if isinstance(distance, (int, float)) and not isinstance(distance, bool):
            fields.append(("Distance au carré", f"{distance:.6f}".replace(".", ",")))
        for key, label, owner in (("photo_added", "Photo ajoutée", recognition),
                                   ("read_only", "Lecture seule", value)):
            if isinstance(owner.get(key), bool):
                fields.append((label, "Oui" if owner[key] else "Non"))
        if raw_path:
            fields.append(("Photo", str(raw_path)))
        return ResultContent("recognition", str(name), path=photo, metadata=tuple(fields),
                             source_path=source_photo)
    if isinstance(value, list):
        if not value:
            return ResultContent("empty_files" if subject in {"file", "image", "video"} else "empty",
                                 "Aucun fichier trouvé." if subject in {"file", "image", "video"} else "Aucun résultat.")
        if all(isinstance(item, (str, Path)) for item in value):
            paths = tuple(Path(item) for item in value)
            if subject in {"file", "image", "video"} or all(_existing_file(path) for path in paths):
                return ResultContent("files", paths=paths)
        return ResultContent("text", _text(value))
    path = _existing_file(value)
    if path is not None:
        media_type = mimetypes.guess_type(path.name)[0] or ""
        if media_type.startswith("image/"):
            return ResultContent("image", path=path)
        if media_type.startswith("video/"):
            return ResultContent("video", path=path)
    return ResultContent("text", _text(value))


def latest_file_result(execution: dict[str, object], *, start: int = 0) -> ResultContent | None:
    """Find the latest result that represents a file or gallery, after a given output."""
    results = execution["results"]
    for index in range(len(results) - 1, start - 1, -1):
        entry = {"results": [results[index]]}
        for key in ("result_subjects", "result_sources"):
            values = execution.get(key)
            if values is not None and len(values) == len(results):
                entry[key] = [values[index]]
        content = classify_result(entry)
        if content.kind in {"files", "image", "video", "recognition", "empty_files"}:
            return content
    return None
