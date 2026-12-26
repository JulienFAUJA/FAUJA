# SPDX-License-Identifier: MPL-2.0
"""Contextual, copyable syntax examples for the keyword Properties panel."""

from .core import RULE_VERBS, FaujaError, parse
from .documentation import field_help, if_examples, search_example
from .script_examples import examples_for, python_filter_examples
from .semantic import validate
from .rule_store import RuleSession
from .translation import spelling, translated_option, translate_script


_VALUES = {
    "STRING": ('"exemple"', '"autre texte"'),
    "NUMBER": ("3", "10"), "INTEGER": ("3", "10"),
    "TAILLE": ("3", "1024"), "DATE": ('"2026-01-01T00:00:00"', '"2026-12-01T00:00:00"'),
    "FILEPATH": ('"C:/Test/note.txt"', '"C:/Test/rapport.txt"'),
    "FOLDERPATH": ('"C:/Test"', '"C:/Documents"'), "PATH": ('"C:/Test"', '"C:/Documents"'),
    "EXT": ('"txt"', '"pdf"'), "FILEKIND": ("FICHIER", "IMAGE"),
    "ARRAY": ("[1, 2, 3]", "[4, 5]"), "OBJECT": ('{"nom": "Ada"}', '{"nom": "Sam"}'),
    "BOOLEAN": ("VRAI", "FAUX"),
}
_GROUPS = {"ALL", "ANY", "NOT"}
_OPERATORS = {"EQUALS", "NOT_EQUALS", "GREATER_THAN", "GREATER_OR_EQUAL", "LESS_THAN",
              "LESS_OR_EQUAL", "CONTAINS", "STARTSWITH", "ENDSWITH", "MATCHES"}
_TEXT_OPERATORS = {"CONTAINS", "STARTSWITH", "ENDSWITH", "MATCHES"}
_NUMERIC_OPERATORS = {"GREATER_THAN", "GREATER_OR_EQUAL", "LESS_THAN", "LESS_OR_EQUAL"}
_NUMERIC_FIELDS = {"SIZE", "WIDTH", "HEIGHT", "PIXEL_COUNT", "DURATION"}
_TEXT_FIELDS = {"TYPE", "NAME", "FILENAME", "EXT", "FILEPATH", "CREATED_AT"}

# These additional cases exercise mode-dependent input combinations that cannot
# be inferred from required-field flags alone.
_EXTRA_SOURCES = {
    "SOFTHUB.LIST": (("Lister les actions d'un logiciel", 'SOFTHUB.LIST:\n    .OBJECT: ACTIONS\n    .TARGET: "MapChecker"\n    .FILTER: "lire"'),),
    "IDENTIFIER": (
        ("Choisir un visage dans une vidéo", 'IDENTIFIER:\n    .TYPE: VISAGE\n    .REFERENCE:\n        .FILE: "C:/Test/video.mp4"\n        .VISIBLE_TIMESTAMP: 00:00:12\n        .INDEX: 2'),
        ("Enregistrer la référence", 'IDENTIFIER:\n    .TYPE: VISAGE\n    .REFERENCE:\n        .FILE: "C:/Test/portrait.jpg"\n        .SAVE: "C:/Test/personne.ref"'),
        ("Comparer un dossier récursivement", 'IDENTIFIER:\n    .TYPE: VISAGE\n    .REFERENCE:\n        .FILE: "C:/Test/portrait.jpg"\n    .SOURCE: "C:/Photos"\n    .RECURSIVE: OUI\n    .FAST: OUI'),
        ("Préchauffer la reconnaissance", 'IDENTIFIER:\n    .TYPE: VISAGE\n    .PRECHARGER: OUI'),
    ),
    "REGEX": (
        ("Filtrer les correspondances", 'REGEX:\n    .PATTERN:\n        .TYPE: EMAIL\n        .STARTSWITH: "contact"\n        .CONTAINS: "exemple"\n        .ENDSWITH: ".fr"\n    .SOURCE:\n        .FILE: "C:/Test/contacts.txt"'),
        ("Enregistrer un motif réutilisable", 'REGEX:\n    .PATTERN:\n        .TYPE: "FAC-[0-9]+"\n        .SAVE: FACTURES_DEMO'),
    ),
    "SET": (
        ("Limiter les attributs d'un alias", 'SET:\n    .TYPE: ALIAS\n    .NAME: SALUT\n    .BASED_ON: UPPER\n    .FILLABLE: ["TEXT"]'),
        ("Déclarer le type de retour d'une fonction", 'SET:\n    .TYPE: FUNCTION\n    .NAME: SALUER\n    .RETURN_TYPE: STRING\n    .PARAMETERS:\n        .MESSAGE:\n            .TYPE: TEXT\n    .BODY:\n        UPPER:\n            .TEXT: %MESSAGE'),
    ),
    "LECTURE": (
        ("Préparer une banque de phrases", 'LECTURE:\n    .MODE: BANQUE\n    .COUVERTURE: MODUX\n    .LIMIT: 10'),
        ("Lire une liste de phrases", 'LECTURE:\n    .VOIX: "PAR_DEFAUT"\n    .PHRASES: ["Bonjour", "Au revoir"]'),
        ("Comparer des réglages de synthèse", 'LECTURE:\n    .MODE: AUTO\n    .VOIX: "PAR_DEFAUT"\n    .TEXTE_A_LIRE: "C:/Test/texte.txt"\n    .EXAGGERATION: [0.3, 0.5]\n    .CFG_WEIGHT: [0.3, 0.5]'),
    ),
    "MODIFY": (("Extraire la piste audio d'une vidéo", 'MODIFY:\n    .TYPE: VIDEO\n    .SOURCE: "C:/Test/source.mp4"\n    .FILEPATH: "C:/Test/piste.wav"\n    .ACTION:\n        .EXTRACT_AUDIO:'),),
    "REGLE": (
        ("Combiner des conditions", 'REGLE: DEMO\n    .LIFETIME: SCRIPT\n    .SI:\n        .CORPS.ASSIS: VRAI\n    .ET:\n        .CORPS.DEBOUT: FAUX\n    .ET_NON:\n        .CORPS.GENOU: 120\n    .CONTINU:\n        .CORPS.DEBOUT: FAUX\n    .PENDANT: 2S\n    .ACTIF: 4S'),
        ("Accepter une des deux conditions", 'REGLE: DEMO\n    .LIFETIME: SCRIPT\n    .SI:\n        .CORPS.ASSIS: VRAI\n    .OU:\n        .CORPS.DEBOUT: VRAI'),
        ("Détecter une séquence dans le temps", 'REGLE: DEMO\n    .LIFETIME: SCRIPT\n    .SI:\n        .CORPS.ASSIS: VRAI\n    .PUIS:\n        .CORPS.DEBOUT: VRAI\n    .DANS: 5S'),
    ),
    "MOTEUR_REGLES": (("Configurer le moteur", 'MOTEUR_REGLES: DEMO\n    .LIFETIME: SCRIPT\n    .EVALUATION: ON_DEMAND\n    .COMPILATION: AUTOMATIQUE\n    .CACHE: VRAI\n    .OPTIMISATION: AUTOMATIQUE\n    .RACCOURCIS: AUTOMATIQUE\n    .MUTUALISATION: VRAI\n    .TRAITEMENT:\n        .PAR_PERSONNE: VRAI\n    .DECISION_MAKER:\n        .ACTIVATION: SI_AMBIGUITE'),),
}


def _contains_path(source, catalog, verb, target):
    """Match resolved paths, so the same spelling under another parent is ignored."""
    def contains(attributes, parent):
        for attribute in attributes:
            if parent == ("FAITS",) and "." in attribute.name:
                # The script parser preserves dotted fact names as a single attribute.
                fact = (*parent, *attribute.name.split("."))
                if fact[:len(target)] == target:
                    return True
            definition = catalog.resolve_attribute(verb, parent, attribute.name)
            if definition is None:
                # Imported method names are aliases chosen by the author.
                if verb.canonical == "IMPORT" and parent == ("METHODS",) and contains(attribute.children, parent):
                    return True
                continue
            path = (*parent, definition.canonical)
            if path == target or contains(attribute.children, path):
                return True
        return False

    try:
        return any(catalog.resolve_verb(item.verb) == verb and
                   (not target or contains(item.attributes, ())) for item in parse(source))
    except FaujaError:
        return False


def _sample(field, variant, language, path):
    key = field.canonical
    if key in {"THEN", "ELSE"}:
        if language == "EN":
            return "SCRIPT.YES" if key == "THEN" else "SCRIPT.NO"
        return "SCRIPT.OUI" if key == "THEN" else "SCRIPT.NON"
    if key == "AS":
        return "RESULTAT"
    if key == "MODE" and path[:-1] == ("RETURN",):
        return "STORE" if variant == 0 else "RETURN_STORE"
    if key in {"DUREE", "DELAI", "INTERFACE", "TAILLE_MAX_MIO", "RADIUS", "WIDTH", "HEIGHT", "ANGLE"}:
        return ("3", "10")[variant]
    if key == "FIELD":
        return "SIZE"
    if key == "PATTERN":
        return '"^rapport"' if variant == 0 else '"^note"'
    if key == "PHRASES":
        return ('["Bonjour", "Au revoir"]', '["Une phrase", "Deux phrases"]')[variant]
    if key == "MATCHES":
        return '"^rapport"' if variant == 0 else '"^note"'
    if key in _NUMERIC_OPERATORS or key == "VALUE" and field.value_type == "ANY":
        return ("3", "10")[variant]
    if field.choices:
        return field.choices[0 if variant == 0 else -1]
    values = _VALUES.get(field.value_type, ('"exemple"', '"autre exemple"'))
    if field.value_type == "BOOLEAN" and language == "EN":
        values = ("TRUE", "FALSE")
    return values[variant]


def _import_examples(catalog, verb, language, path):
    def field(name, parent=()):
        return "." + spelling(catalog.resolve_attribute(verb, parent, name), language)

    name = spelling(verb, language)
    function = (f'{name}:\n    {field("MODULE")}: "features.py"\n    {field("FUNCTION")}: saluer\n'
                f'    {field("NAME")}: SALUER\n    {field("PARAMETERS")}:\n        .PERSONNE: nom\n'
                'SALUER:\n    .PERSONNE: "Ada"')
    klass = (f'{name}:\n    {field("MODULE")}: "messagerie.py"\n    {field("CLASS")}: Messagerie\n'
             f'    {field("METHODS")}:\n        .SALUER:\n'
             f'            {field("FUNCTION", ("METHODS",))}: saluer\n'
             f'            {field("PARAMETERS", ("METHODS",))}:\n                .PERSONNE: nom\n'
             'SALUER:\n    .PERSONNE: "Ada"')
    cases = (
        ("Importer une fonction Python", (("main.fja", function), ("features.py", 'def saluer(nom):\n    return f"Bonjour {nom}"'))),
        ("Importer une méthode Python", (("main.fja", klass), ("messagerie.py", 'class Messagerie:\n    def saluer(self, nom):\n        return f"Bonjour {nom}"'))),
    )
    return tuple((title, files) for title, files in cases if _contains_path(files[0][1], catalog, verb, path))


def _model(catalog, verb, target, language, variant):
    """Build a small contextual syntax model, with the selected path and its parents."""
    if verb.canonical in {"DEDUIRE", "EXPLIQUER"} and target[:1] == ("FAITS",):
        facts = spelling(catalog.resolve_attribute(verb, (), "FAITS"), language)
        return ("REGLE: DEMO\n    .LIFETIME: SCRIPT\n    .SI:\n        .CORPS.ANGLE_GENOU_GAUCHE < 120\n"
                f"{spelling(verb, language)}: DEMO\n    .{facts}:\n        .CORPS.ANGLE_GENOU_GAUCHE: {(95, 140)[variant]}")
    lines = []
    if verb.canonical == "SELECT":
        search = catalog.resolve_verb("SEARCH")
        lines.extend(_model(catalog, search, ("RETURN", "AS"), language, variant).splitlines())
    lines.append(spelling(verb, language) + ":")

    def children(parent, requested=()):
        fields = catalog.attributes(verb, parent)
        by_name = {field.canonical: field for field in fields}
        selected = requested[0] if requested else None
        names = [field.canonical for field in fields if field.required]
        key = parent[-1] if parent else None
        predicate = "WHERE" in parent or verb.canonical == "IF" and key in _GROUPS | {"TEST", "FIELDS"}
        if not parent and verb.canonical == "IF":
            names = [selected if selected in _GROUPS | {"TEST"} else "TEST", "THEN", "ELSE"]
        elif not parent and verb.canonical == "SEARCH":
            names = ["DESTINATION", selected or "WHERE"]
        elif not parent and verb.canonical == "SELECT":
            names = ["SOURCE", "WHERE"]
        elif not parent and verb.canonical == "RESEAU.CAPTURER":
            names = [selected] if selected in {"LISTER", "TERMINER"} else ["INTERFACE", "DESTINATION", "DUREE"]
        elif not parent and verb.canonical == "CONCATENATE":
            names = ["TYPE", "LIST"] if selected not in {"TEXT1", "TEXT2", "TEXT3"} else ["TEXT1", "TEXT2"]
        elif not parent and verb.canonical == "SET":
            names = ["TYPE", "NAME", "BASED_ON"]
        elif not parent and verb.canonical == "LECTURE":
            names = ["VOIX", selected or "TEXTE_A_LIRE"]
        elif not parent and verb.canonical == "MODIFY":
            names = ["TYPE", "FILEPATH", "ACTION"]
        elif not parent and verb.canonical == "REGEX":
            names = ["PATTERN", "SOURCE"]
        elif key == "WHERE" or key in _GROUPS and predicate:
            names = [selected or "TEST"]
        elif key == "TEST" and predicate:
            if verb.canonical == "IF":
                names = ["VALUE", selected if selected in _OPERATORS else "GREATER_THAN"]
            elif selected == "FIELDS" or selected is None:
                names = ["FIELDS"]
            else:
                names = ["FIELD", selected if selected in _OPERATORS else "GREATER_THAN"]
        elif key == "FIELDS" and predicate:
            names = [selected or "SIZE"]
        elif key == "DIMENSIONS" and predicate:
            names = [selected or "WIDTH"]
        elif key == "RETURN":
            names = ["MODE", "AS"]
        elif fields and all(field.canonical in _OPERATORS for field in fields):
            names = [selected or ("GREATER_THAN" if fields[0].value_type in {"TAILLE", "INTEGER", "NUMBER"} else "EQUALS")]
        if selected and selected not in names:
            names.append(selected)
        if not names and fields:
            preferred = next((name for name in ("EXT", "FILEPATH", "TEXT", "SOURCE", "PATTERN") if name in by_name), None)
            choices = [field.canonical for field in fields if field.canonical != "RETURN"]
            if preferred or choices:
                names.append(preferred or choices[0 if variant == 0 else -1])
        for name in dict.fromkeys(names):
            field = by_name.get(name)
            if field is None:
                continue
            path = (*parent, name)
            tail = requested[1:] if name == selected else ()
            prefix = "    " * len(path) + "." + spelling(field, language) + ":"
            nested = bool(tail) or (field.children or field.recursive) and name not in _TEXT_OPERATORS and name != "PATTERN"
            if nested:
                lines.append(prefix)
                children(path, tail)
            else:
                value = _sample(field, variant, language, path)
                if verb.canonical == "SELECT" and name == "SOURCE" and not parent:
                    value = "%RESULTAT"
                elif verb.canonical == "IDENTIFIER" and path == ("REFERENCE", "FILE"):
                    value = '"C:/Test/portrait.jpg"'
                elif verb.canonical == "RESEAU.CAPTURER" and name == "DESTINATION":
                    value = '"C:/Test/capture.pcapng"'
                elif verb.canonical == "CREATE" and name == "TYPE":
                    value = ("TEXT", "IMAGE")[variant]
                elif verb.canonical == "MODIFY" and name == "TYPE":
                    value = "IMAGE" if "ACTION" in target and len(target) > 1 and target[1] not in {"REPLACE", "APPEND", "SET"} else "TEXT"
                elif verb.canonical == "SET" and name == "TYPE":
                    value = "ALIAS"
                elif verb.canonical == "SET" and name == "NAME":
                    value = "SALUT"
                elif verb.canonical == "SET" and name == "BASED_ON":
                    value = "UPPER"
                elif verb.canonical == "LECTURE" and name == "VOIX":
                    value = '"PAR_DEFAUT"'
                elif verb.canonical == "CONCATENATE" and name == "LIST":
                    value = '["a", "b"]' if variant == 0 else '["bonjour", "Ada"]'
                elif verb.canonical == "CONCATENATE" and name == "TYPE":
                    value = "TEXT"
                elif verb.canonical in {"SEARCH", "VIDEO"} and path == ("NUDENET", "CLASS"):
                    value = ("FACE_FEMALE", "FACE_MALE")[variant]
                elif verb.canonical == "VIDEO" and path == ("NUDENET", "INTERVAL"):
                    value = ("2", "NORMAL")[variant]
                elif verb.canonical == "SEARCH" and path == ("NUDENET", "BLUR_MATCHES"):
                    value = ("VRAI", "FAUX")[variant] if language == "FR" else ("TRUE", "FALSE")[variant]
                elif verb.canonical == "SEARCH" and parent == ("CODE",) and name == "TYPE":
                    value = "CLASSE" if "METHOD" in target else "FONCTION"
                elif verb.canonical in RULE_VERBS and name in {"NAME", "OWNER", "CONTEXT", "LIFETIME", "DEFAUT", "FOURNISSEUR", "SI_AMBIGUITE", "DECLENCHEMENT"}:
                    value = {"NAME": "DEMO", "OWNER": "FAUJA", "CONTEXT": "COMPUTER", "LIFETIME": "SCRIPT",
                             "DEFAUT": "INDETERMINE", "FOURNISSEUR": "MEDIAPIPE", "SI_AMBIGUITE": "INDETERMINE",
                             "DECLENCHEMENT": "UNE_FOIS"}[name]
                elif key == "RETURN" and name == "MODE" and selected == "FIELD":
                    value = "CONSOLE_ACTIF"
                if key == "TEST" and predicate and name in _TEXT_OPERATORS:
                    value = '"rapport"' if variant == 0 else '"note"'
                elif key == "TEST" and predicate and name in {"FIELD", "VALUE"} and any(op in _TEXT_OPERATORS for op in names):
                    value = "FILENAME" if name == "FIELD" else '"rapport initial"'
                elif key == "TEST" and predicate and name in _OPERATORS:
                    value = ("3", "10")[variant]
                if field.value_type == "NUDENET_CLASS":
                    from .nudenet_classes import localized_class
                    value = localized_class(value, language)
                elif verb.canonical in RULE_VERBS:
                    from .rule_locales import rule_option
                    if choice := rule_option(verb.canonical, path, value, language):
                        value = choice[1]
                elif choice := translated_option(catalog, verb, path, field, value, language):
                    value = choice[1]
                lines.append(prefix + " " + value)

    children((), target)
    return "\n".join(lines)


def _validated(source, catalog):
    try:
        return not validate(source, catalog, rule_session=RuleSession(isolated=True))
    except (FaujaError, ValueError):
        return False


def _attribute_range(source, catalog, verb, root):
    """Find the selected top-level block in the verb's instruction."""
    instructions = parse(source)
    for index, instruction in enumerate(instructions):
        if catalog.resolve_verb(instruction.verb) != verb:
            continue
        end = instructions[index + 1].line - 1 if index + 1 < len(instructions) else len(source.splitlines())
        for position, attribute in enumerate(instruction.attributes):
            field = catalog.resolve_attribute(verb, (), attribute.name)
            if field and field.canonical == root:
                stop = instruction.attributes[position + 1].line - 1 if position + 1 < len(instruction.attributes) else end
                return attribute.line - 1, stop
        return end, end
    return None


def _with_context(source, catalog, verb, path, language):
    """Try the requested branch in a curated executable script before using a model."""
    if not path:
        return None
    try:
        start, stop = _attribute_range(source, catalog, verb, path[0])
        block = source.splitlines()[start:stop]
        for example in examples_for(verb, use_catalog_fallback=False):
            for filename, original in example.files:
                if not filename.endswith(".fja"):
                    continue
                try:
                    base = translate_script(original, language, catalog=catalog)
                    span = _attribute_range(base, catalog, verb, path[0])
                    if span is None:
                        continue
                    start, stop = span
                    lines = base.splitlines()
                    candidate = "\n".join(lines[:start] + block + lines[stop:])
                    if _contains_path(candidate, catalog, verb, path) and _validated(candidate, catalog):
                        return candidate
                except (FaujaError, ValueError):
                    continue
    except (FaujaError, ValueError, TypeError):
        return None
    return None


def syntax_examples(catalog, verb, language, path=()):
    """Return titled code blocks for every public verb and contextual attribute."""
    if verb.canonical == "PYTHON":
        return tuple((example.title, tuple(
            (name, translate_script(text, language, catalog=catalog) if name.endswith(".fja") else text)
            for name, text in example.files
        )) for example in python_filter_examples(path, "FR"))
    examples = list(_import_examples(catalog, verb, language, path)) if verb.canonical == "IMPORT" else []
    for title, source in _EXTRA_SOURCES.get(verb.canonical, ()):
        if not _contains_path(source, catalog, verb, path):
            continue
        try:
            source = translate_script(source, language, catalog=catalog)
        except (FaujaError, ValueError):
            continue
        if _validated(source, catalog):
            examples.append((title, (("", source),)))
        if len(examples) >= 3:
            break
    if verb.canonical == "IF" and (not path or path in {("TEST",), ("THEN",), ("ELSE",), ("TEST", "VALUE"), ("TEST", "GREATER_THAN")}):
        examples.append(("Créer ces trois fichiers dans le même dossier", if_examples(language, catalog)))
    if verb.canonical == "SEARCH" and (not path or path[0] == "WHERE"):
        for target in (path, ("WHERE", "ALL")):
            source = search_example(language, catalog, target).replace(': "."', ': "C:/Test"', 1)
            if _contains_path(source, catalog, verb, path):
                examples.append(("Filtrer les fichiers (adapter le chemin au dossier de test)", (("", source),)))
    for example in examples_for(verb, use_catalog_fallback=False):
        if not any(filename.endswith(".fja") and _contains_path(source, catalog, verb, path)
                   for filename, source in example.files):
            continue
        try:
            files = tuple((filename, translate_script(source, language, catalog=catalog))
                          for filename, source in example.files if filename.endswith(".fja"))
        except (FaujaError, ValueError):
            continue
        examples.append((example.title, files))
        if len(examples) >= 3:
            break
    if len(examples) < 2:
        rejected = any(field_help(catalog.resolve_attribute(verb, path[:index], name), path[:index + 1], language, verb)[1]
                       in {"non accepté dans ce contexte", "not accepted in this context"}
                       for index, name in enumerate(path))
        if verb.canonical in {"SEARCH", "IMAGE", "DOCUMENT", "VIDEO", "SELECT"} and path and path[0] == "FILE":
            rejected |= bool(_NUMERIC_FIELDS.intersection(path) and _TEXT_OPERATORS.intersection(path))
            rejected |= bool(_TEXT_FIELDS.intersection(path) and _NUMERIC_OPERATORS.intersection(path))
        rejected |= verb.canonical == "CREATE" and path[:1] == ("ACTION",)
        rejected |= verb.canonical == "CONCATENATE" and path == ("ORIENTATION",)
        # The script validator currently rejects even textual arrays for the
        # declared LECTURE.PHRASES field; its single-selector alternative works.
        rejected |= verb.canonical == "LECTURE" and path == ("PHRASES",)
        for variant in (0, 1):
            source = _model(catalog, verb, path, language, variant)
            title = "Forme déclarée mais refusée dans ce contexte" if rejected else "Syntaxe déclarée, non implémentée"
            if verb.executable and not rejected:
                valid = _validated(source, catalog)
                if not valid and verb.canonical != "IF":
                    contextual = _with_context(source, catalog, verb, path, language)
                    if contextual:
                        source, valid = contextual, True
                title = "Exemple de syntaxe (adapter les valeurs)" if valid else "Structure de syntaxe à compléter"
            files = (("", source),)
            if verb.canonical == "IF" and not rejected:
                files += if_examples(language, catalog)[1:]
            examples.append((title, files))
            if len(examples) >= 2:
                break
        if verb.canonical == "CREATE" and path[:1] == ("ACTION",):
            modifier = catalog.resolve_verb("MODIFY")
            for title, files in syntax_examples(catalog, modifier, language, path):
                if title not in {"Structure de syntaxe à compléter", "Forme déclarée mais refusée dans ce contexte"}:
                    examples.append(("Cette action s'utilise avec " + spelling(modifier, language), files))
                    break
        if verb.canonical == "LECTURE" and path == ("PHRASES",):
            alternative = _model(catalog, verb, ("LISTER_PHRASES",), language, 0).replace('.LISTER_PHRASES: "exemple"', '.LISTER_PHRASES: "Toutes"')
            examples.append(("Variante prise en charge dans les scripts", (("", alternative),)))
    # Keep one occurrence when the two generated models happen to be identical.
    return tuple(dict.fromkeys(examples))
