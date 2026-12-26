# SPDX-License-Identifier: MPL-2.0
"""End-to-end coverage across the six languages offered by the IDE."""
import pytest

from FaujaLang import Catalog, complete, execute, translate_script, validate
from FaujaLang.languages import ADDITIONAL_LANGUAGES, LANGUAGES, SUBJECTS, display_spelling, language_code
from FaujaLang.nudenet_classes import CLASSES, class_filter, localized_class, translate_classes
from FaujaLang.script_draft import ScriptDraft
from IDE.language import STARTUP_EXAMPLES
from fauja.command_translation import translate_command


def descendants(catalog, verb, parent=()):
    for field in catalog.attributes(verb, parent):
        yield parent, field
        if not field.recursive:
            yield from descendants(catalog, verb, (*parent, field.canonical))


@pytest.mark.parametrize("language", LANGUAGES)
def test_builtin_vocabulary_is_complete_and_unambiguous(language):
    catalog = Catalog()
    for verb in catalog.verbs():
        word = display_spelling(verb, language)
        assert word and catalog.resolve_verb(word) is verb
        assert dict(verb.localized_summaries)[language].strip()
        for parent, field in descendants(catalog, verb):
            word = display_spelling(field, language)
            assert word and catalog.resolve_attribute(verb, parent, word) is field
            assert dict(field.localized_summaries)[language].strip()


def test_locale_selection():
    assert tuple(LANGUAGES) == ("FR", "EN", "JA", "ES", "NL", "SV")
    assert set(STARTUP_EXAMPLES) == set(LANGUAGES)
    for locale, expected in (("ja_JP", "JA"), ("es-MX", "ES"), ("nl_BE", "NL"), ("sv_FI", "SV"),
                             ("da_DK", "EN"), ("fi_FI", "EN")):
        assert language_code(locale) == expected


@pytest.mark.parametrize("language", LANGUAGES)
def test_script_and_command_surfaces(language):
    catalog = Catalog()
    code = STARTUP_EXAMPLES[language]
    assert not validate(code, catalog)
    assert execute(code, catalog)["results"] == [code.split('"')[1].upper()]
    verb = catalog.resolve_verb("UPPER")
    word = display_spelling(verb, language)
    suggestions = complete(word, len(word), catalogue=catalog, language=language)["suggestions"]
    assert any(item["insert_text"] == word and item["summary"] == dict(verb.localized_summaries)[language]
               for item in suggestions)
    draft = ScriptDraft("", catalog, language=language)
    draft.add_action("UPPER")
    if language in ADDITIONAL_LANGUAGES:
        assert draft.source.startswith(word + ":")
    for source in ('UPPER:\n    .TEXT: "Hola"\n# UPPER TEXT', 'SUM:\n    .LIST: [1, 2, 3]',
                   'CONCATENATE:\n    .LIST: ["abc", "xyz"]'):
        local = translate_script(source, language, catalog)
        assert not validate(local, catalog)
        assert execute(local, catalog)["results"] == execute(source, catalog)["results"]
        assert translate_script(local, "EN", catalog) == source
    for command in ('UPPER TEXT="Hello" | LOWER', 'EXTRACT TYPE=PERSON SOURCE="demo.jpg"',
                    'SEARCH NUDENET DESTINATION="FACE_MALE" CLASS=FACE_FEMALE AND FACE_MALE'):
        local = translate_command(command, language, catalog)
        assert translate_command(local, "EN", catalog) == command
    assert '"FACE_MALE"' in local
    assert localized_class("FACE_FEMALE", language) in local
    extract = catalog.resolve_verb("EXTRACT")
    field = catalog.resolve_attribute(extract, (), "TYPE")
    assert catalog.suggested_values(extract, field, "", {}, language) == tuple(
        names[language] for names in SUBJECTS.values())


@pytest.mark.parametrize("language", LANGUAGES)
def test_nudenet_uses_the_same_internal_ids(language):
    names = {localized_class(name, language) for name in CLASSES}
    assert len(names) == len(CLASSES)
    for key in CLASSES:
        label = localized_class(key, language)
        assert localized_class(label, "EN") == key
        assert class_filter(label) == class_filter(key)
    expression = "(FACE_FEMALE OR FACE_MALE) AND FEET_COVERED"
    local = translate_classes(expression, language)
    assert translate_classes(local, "EN") == expression
    assert class_filter(local) == class_filter(expression)


@pytest.mark.parametrize("language", LANGUAGES)
def test_translated_conditions_resolve_both_files(tmp_path, language):
    from FaujaLang.script_files import run_script
    catalog = Catalog()
    source = ('IF:\n    .TEST:\n        .VALUE: {}\n        .EQUALS: 1\n'
              '    .THEN: SCRIPT.YES\n    .ELSE: SCRIPT.NO\n')
    for stem in ("YES", "NO"):
        script = translate_script(f'UPPER:\n    .TEXT: "{stem.lower()}"\n', language, catalog)
        (tmp_path / f"{stem}.fja").write_text(script, encoding="utf-8")
    main = tmp_path / "main.fja"
    for value, expected in ((1, "YES"), (0, "NO")):
        main.write_text(translate_script(source.format(value), language, catalog), encoding="utf-8")
        assert run_script(main)["results"][0]["results"] == [expected]


@pytest.mark.parametrize("language", LANGUAGES)
def test_every_guide_example_is_valid(tmp_path, language):
    import re
    from IDE.i18n import Translations
    catalog = Catalog()
    guide = Translations(tmp_path, language).help("syntax.guide")
    blocks = re.findall(r"(?ms)^\[\[code\]\]\n(.*?)\n\[\[/code\]\]$", guide)
    assert len(blocks) >= 4
    for block in blocks:
        script = translate_script(block, language, catalog)
        assert not validate(script, catalog), script


@pytest.mark.parametrize("language", LANGUAGES)
def test_teaching_material_preserves_valid_scripts_and_links(tmp_path, language):
    import re
    from IDE.i18n import Translations
    from IDE.script_examples import examples_for, example_files
    catalog = Catalog()
    texts = Translations(tmp_path, language)
    for index, verb in enumerate(catalog.verbs()):
        for number, example in enumerate(examples_for(verb)):
            local_files = example_files(example.files, texts, catalog)
            folder = tmp_path / str(index) / str(number)
            for filename, body in local_files:
                if filename.endswith(".py"):
                    target = (folder / filename).resolve()
                    assert target.is_relative_to(folder.resolve())
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_text(body, encoding="utf-8")
            names = {path for path, _ in local_files}
            assert len(names) == len(example.files), (verb.canonical, example.title)
            for (name, original), (target, local) in zip(example.files, local_files, strict=True):
                if not name.endswith(".fja"):
                    continue
                assert not validate(local, catalog, base_dir=folder), (verb.canonical, target, local)
                for reference in re.findall(r"(?m):\s*SCRIPT\.(\w+)\s*$", local):
                    assert reference + ".fja" in names, (target, local)


@pytest.mark.parametrize("language,store,word", [
    ("FR", "STOCKER", "TEXTE"), ("EN", "STORE", "TEXT"), ("JA", "保存", "テキスト"),
    ("ES", "GUARDAR", "TEXTO"), ("NL", "OPSLAAN", "TEKST"), ("SV", "SPARA", "TEXT"),
])
def test_local_choices_in_scripts_and_commands(language, store, word):
    from FaujaLang.commands import expand_word_contexts, parse_command
    catalog = Catalog()
    source = ('UPPER:\n    .TEXT: "STORE"\n    .RETURN:\n        .MODE: STORE\n        # STORE\n'
              '        .AS: message\nDISPLAY:\n    .TEXT: %message')
    localized = translate_script(source, language, catalog)
    assert '"STORE"' in localized
    assert f": {store}\n        # STORE" in localized
    assert not validate(localized, catalog)
    assert execute(localized, catalog)["results"] == [None, "STORE"]
    assert translate_script(localized, "EN", catalog) == source
    before = localized.partition(f": {store}\n")[0] + ": "
    options = complete(before, len(before), catalog, language=language)["suggestions"]
    assert len(options) == 3
    assert options[1]["insert_text"] == store
    command = 'fauja CREATE TYPE=TEXT FILEPATH="TEXTO" TEXT="TEXT"'
    translated = translate_command(command, language, catalog)
    assert f'={word} ' in translated
    assert translate_command(translated, "EN", catalog) == command
    parsed = parse_command(expand_word_contexts(translated, catalog), catalog)
    assert [a["value"] for a in parsed["attributes"]] == ["TEXT", "TEXTO", "TEXT"]


def test_japanese_suggestions_do_not_expose_other_languages():
    from FaujaLang.nudenet_classes import class_suggestions
    catalog = Catalog()
    assert "GUARDAR" not in catalog.suggested_values(
        catalog.resolve_verb("UPPER"),
        catalog.resolve_attribute(catalog.resolve_verb("UPPER"), ("RETURN",), "MODE"), "", {}, "JA")
    for fragment in ("ROSTRO", "VISAGE", "FACE_", "GEZICHT", "ANSIKTE"):
        assert not class_suggestions(fragment, "JA")[1]
        assert not class_suggestions("[" + fragment, "JA")[1]
    result = complete("", 0, catalog, language="JA")
    assert result["suggestions"]
    assert all(item.get("language") == "JA" for item in result["suggestions"])


@pytest.mark.parametrize("language", LANGUAGES)
def test_builtin_menu_values_can_be_resolved_in_their_own_context(language):
    from FaujaLang.choice_locales import canonical_choice
    catalog = Catalog()
    for verb in catalog.verbs():
        for _, field in descendants(catalog, verb):
            if not field.choices or field.value_provider:
                continue
            choices = catalog.suggested_values(verb, field, "", {}, language)
            assert choices and len(choices) == len(set(choices))
            for choice in choices:
                assert canonical_choice(field, choice) in field.choices, (verb.canonical, field.canonical, choice)


@pytest.mark.parametrize("language", LANGUAGES)
def test_result_names_and_translated_rules_run_without_the_desktop(tmp_path, language):
    from IDE.i18n import Translations
    from IDE.script_examples import examples_for, example_files
    from FaujaLang.keyword_locales import ATTRIBUTE_NAMES

    catalog = Catalog()
    texts = Translations(tmp_path, language)
    selection = catalog.resolve_verb("RETURN")
    field = catalog.resolve_attribute(selection, (), "FIELD")
    options = catalog.suggested_values(selection, field, "", {}, language)
    assert len(set(options)) == 10
    assert options[0] == dict(ATTRIBUTE_NAMES["FILEPATH"])[language]
    source = ('UPPER:\n    .TEXT: "Ada"\n    .RETURN:\n        .MODE: STORE\n'
              '        .AS: TITRE\nDISPLAY:\n    .TEXT: %TITRE')
    _, localized = example_files((("lesson.fja", source),), texts, catalog)[0]
    assert "%" + texts.help("sample.TITRE") in localized
    assert execute(localized, catalog)["results"] == [None, "ADA"]
    for name in ("REGLE", "ARBITRAGE"):
        example = examples_for(catalog.resolve_verb(name))[0]
        _, localized = example_files(example.files, texts, catalog)[0]
        assert texts.help("sample.DEMO_POSTURE") in localized
        assert not validate(localized, catalog)
        assert execute(localized, catalog)["results"]


def test_translating_rules_preserves_custom_facts_and_quoted_text():
    source = 'REGLE: EXEMPLE\n    .LIFETIME: SCRIPT\n    .SI:\n        .Client.Titre: "VRAI"\n'
    for language in LANGUAGES:
        assert '.Client.Titre: "VRAI"' in translate_script(source, language)
