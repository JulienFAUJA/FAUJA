# SPDX-License-Identifier: MPL-2.0
"""Fait exécuter les scripts interlogiciels par le moteur FAUJA de SoftHUB."""

from pathlib import Path
import time

from FaujaLang import ExecutionCancelled

from FaujaLang.core import parse
from FaujaLang.gallery_progress import GalleryProgress
from FaujaLang.intersoftware import external_steps
from FaujaLang.landmark_consent import landmark_steps
from FaujaLang.return_values import ACTIVE_RESULT_REQUIRED, active_return_instruction
from FaujaLang.script_command import script_commands
from FaujaLang.script_files import inspect_script, run_script, _expand_with_origins


def run_for_ide(path: Path, source: str, catalog, client, *, executor=None, cancel_event=None,
                client_factory=None, on_active_result=None, on_partial_media=None, on_face_selection=None,
                on_reference_progress=None):
    """Le client IDE ne lance jamais directement une capacité d'un autre logiciel."""
    if cancel_event is not None and cancel_event.is_set():
        raise ExecutionCancelled("Exécution annulée")
    if client is None and any("." in item.verb and not item.verb.startswith(("SOFTHUB.", "SCRIPT."))
                              and catalog.resolve_verb(item.verb) is None for item in parse(source)):
        client = client_factory() if client_factory is not None else None
        if client is None:
            raise RuntimeError("SoftHUB indisponible pour les capacités interlogiciels")
    main = Path(path).resolve()
    inspection = inspect_script(main, catalog, source_override=source)
    remote_required = False
    active_return = None
    pending = set()
    for current in inspection.files:
        text = source if current == main else current.read_text(encoding="utf-8")
        expanded, _ = _expand_with_origins(text, current)
        instructions = parse(expanded)
        if catalog.extensions is not None:
            from FaujaLang.extensions import MissingModules
            try:
                catalog.extensions.preflight(instructions, catalog)
            except MissingModules as missing:
                pending.update(missing.modules)
        working_catalog = catalog.copy()
        active_return = active_return or active_return_instruction(instructions, working_catalog)
        from FaujaLang.semantic import _register_function_declarations, execute_set
        from FaujaLang.python_imports import prepare_import
        _register_function_declarations(working_catalog, instructions)
        for instruction in instructions:
            definition = working_catalog.resolve_verb(instruction.verb)
            if definition is not None and definition.canonical == 'SET':
                execute_set(instruction, working_catalog)
            elif definition is not None and definition.canonical == 'IMPORT':
                prepare_import(instruction, working_catalog, current.parent)
        dependency = next(external_steps(instructions, working_catalog), None)
        if (dependency is not None or any(script_commands(instructions, working_catalog))
                or any(landmark_steps(instructions, working_catalog))):
            remote_required = True
            if client is None and client_factory is not None:
                client = client_factory()
            if client is None:
                if dependency is not None:
                    instruction, verb = dependency
                    raise RuntimeError(f"SoftHUB indisponible pour {instruction.verb} : "
                                       f"{verb.provider_app} · {verb.capability_id}")
                raise RuntimeError("SoftHUB indisponible pour les capacités interlogiciels")
    if pending:
        raise MissingModules(pending)
    if remote_required:
        if active_return is not None:
            raise RuntimeError(f"{ACTIVE_RESULT_REQUIRED}. Le moteur distant ne peut pas attendre ce choix local.")
        return _remote_execution(client, source, main, cancel_event, on_partial_media, on_face_selection,
                                 on_reference_progress)
    return run_script(main, catalog=catalog, source_override=source,
                      executor=executor, cancel_event=cancel_event, on_active_result=on_active_result)


def _remote_execution(client, source, path, cancel_event, on_partial_media=None, on_face_selection=None,
                      on_reference_progress=None):
    """Keep long scripts in broker jobs so RPC deadlines and Stop remain useful."""
    if cancel_event is not None and cancel_event.is_set():
        raise ExecutionCancelled("Exécution annulée")
    gallery = GalleryProgress(on_reference_progress) if on_reference_progress else None
    response = client.submit("fauja.execute", source=source, path=str(path),
                             **({"progressive_media": True} if gallery else {}),
                             **({"interactive_faces": True} if on_face_selection else {}))
    job_id = response.get("id") if isinstance(response, dict) else None
    seen = set()
    answered = set()
    try:
        while isinstance(response, dict) and response.get("state") in {"queued", "running", "input_required"}:
            if not isinstance(job_id, str) or not job_id:
                raise RuntimeError("Réponse SoftHUB invalide : identifiant de tâche absent")
            state = response.get("state")
            request = response.get("input") or {}
            if (state == "input_required" and on_face_selection and request.get("mode") == "resumable"
                    and request.get("kind") == "reco_face" and request.get("provider") == "fauja"):
                key = (request["id"], request["revision"])
                if key not in answered:
                    import uuid
                    selected = on_face_selection(request)
                    if cancel_event is not None and cancel_event.is_set():
                        raise ExecutionCancelled("Exécution annulée")
                    response = client.respond_interaction(job_id, *key, response_id=uuid.uuid4().hex,
                                                          response=selected)
                    answered.add(key)
                    continue
            elif state not in {"queued", "running"}:
                break
            if gallery and not (cancel_event and cancel_event.is_set()):
                gallery.update(response)
            paths = response.get("partial_media_paths")
            if on_partial_media and isinstance(paths, list):
                added = tuple(dict.fromkeys(Path(p) for p in paths if isinstance(p, str)
                                            and p and Path(p) not in seen))
                if added:
                    seen.update(added)
                    on_partial_media(added)
            if cancel_event is not None:
                if cancel_event.wait(.15):
                    raise ExecutionCancelled("Exécution annulée")
            else:
                time.sleep(.15)
            response = client.status(job_id)
        if cancel_event is not None and cancel_event.is_set():
            raise ExecutionCancelled("Exécution annulée")
        if isinstance(response, dict) and response.get("state") == "cancelled":
            raise ExecutionCancelled("Exécution annulée")
        if not isinstance(response, dict) or response.get("state") != "succeeded":
            detail = response.get("error") or response.get("input") if isinstance(response, dict) else None
            message = detail.get("message", "réponse invalide ou intervention requise") if isinstance(detail, dict) else str(detail)
            raise RuntimeError(f"Exécution SoftHUB impossible : {message}")
        result = response.get("result")
        if not isinstance(result, dict) or "results" not in result or "instruction_count" not in result:
            raise RuntimeError("Résultat d'exécution SoftHUB invalide")
        return result
    finally:
        if job_id and isinstance(response, dict) and response.get("state") in {"queued", "running", "input_required"}:
            try:
                client.cancel(job_id)
            except (RuntimeError, OSError, ValueError):
                pass
