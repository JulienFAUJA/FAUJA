# SPDX-License-Identifier: MPL-2.0
"""Translation round trips, approval and native dispatch, without a GUI."""
import tomllib

import pytest

from FaujaLang import complete, execute, translate_script
from FaujaLang.extensions import ExtensionError, ExtensionStore, MissingModules, read_module
from FaujaLang.languages import LANGUAGES
from FaujaLang.module_texts import MODULE, Text, variant_target, verb_target
from fauja.command_translation import translate_command
from fauja.community_console import run

GREET = verb_target("GREET")
WHO = GREET.attribute("WHO")
BOOK = variant_target("BOOK")

WORDS = {
    "FR": ("SALUER", "QUI", "LIVRE"),
    "EN": ("GREET", "WHO", "BOOK"),
    "JA": ("挨拶", "相手", "本"),
    "ES": ("SALUDAR", "QUIÉN", "LIBRO"),
    "NL": ("GROETEN", "WIE", "BOEK"),
    "SV": ("HÄLSA", "VEM", "BOK"),
}


def sample(store):
    draft = store.draft("HELLO", "GREET", ["WHO"], variant="BOOK")
    texts = {}
    for code, labels in WORDS.items():
        for target, label in zip(draft.texts.targets, (f"Hello {code}", *labels), strict=True):
            texts[target, code] = Text(label, f"Info {label}", f"Help {code}", f'Step 1\n"{label}" #2')
    return store.save_texts(draft, texts)


def test_draft_and_persistent_gaps(tmp_path):
    store = ExtensionStore(tmp_path)
    draft = store.draft("hello", "greet", ["who"], variant="book")
    assert not store.root.exists()
    assert len(list(draft.texts.gaps())) == 4 * len(LANGUAGES) * 4
    module = store.save_texts(draft, {(MODULE, "FR"): Text("Bonjour"), (GREET, "EN"): Text("GREET")})
    data = tomllib.loads((module.folder / "module.toml").read_text("utf-8"))
    assert set(data["translations"]) == {code.lower() for code in LANGUAGES}
    assert data["translations"]["fr"]["verbs"]["GREET"]["attributes"]["WHO"]["tutorial"] == ""
    assert data["translations"]["en"]["variants"]["BOOK"]["description"] == ""
    assert not store.active() and module.title("JA") == "Bonjour"
    assert (MODULE, "JA", "name") in set(module.texts.gaps())
    assert len(list(module.texts.gaps())) == 4 * len(LANGUAGES) * 4 - 2
    assert not module.texts.reference_complete()
    with pytest.raises(ExtensionError):
        store.save_texts(draft, {})
    with pytest.raises(ExtensionError):
        store.draft("hello", "greet")
    for value in ("A/B", "..", "aux", "MODUX", "FAUJA", "NUL"):
        with pytest.raises(ExtensionError):
            store.draft(value, "greet")


@pytest.mark.parametrize("language", LANGUAGES)
def test_module_keywords_help_and_variants_round_trip(tmp_path, language):
    store = ExtensionStore(tmp_path)
    m = sample(store)
    assert m.texts.reference_complete() and not list(m.texts.gaps())
    assert m.texts == read_module(m.folder).texts
    store.activate(m.id, m.digest)
    catalog = store.catalog()
    word, who, book = WORDS[language]
    script = 'GREET:\n    .WHO: "GREET WHO BOOK"\n# WHO'
    local = translate_script(script, language, catalog)
    assert local == f'{word}:\n    .{who}: "GREET WHO BOOK"\n# WHO'
    assert translate_script(local, "EN", catalog) == script
    assert execute(local, catalog)["results"] == [{"command": "GREET", "fields": {"WHO": "GREET WHO BOOK"}}]
    command = translate_command('GREET WHO="GREET"', language, catalog)
    assert command == f'{word} {who}="GREET"'
    assert run(command, store, console=True)["results"][0]["fields"] == {"WHO": "GREET"}
    local_book = translate_script("SEARCH:\n    .TYPE: BOOK", language, catalog)
    assert local_book.endswith(": " + book)
    search = catalog.resolve_verb("SEARCH")
    field = catalog.resolve_attribute(search, (), "TYPE")
    assert catalog.suggested_values(search, field, "", {}, language) == (book,)
    assert catalog.option_summary(search, field, book, language) == "Info " + book
    assert execute(local_book, catalog)["results"][0]["fields"] == {"TYPE": "BOOK"}
    command = translate_command("SEARCH TYPE=BOOK", language, catalog)
    assert command.endswith("=" + book)
    assert run(command, store, console=True)["results"][0]["fields"] == {"TYPE": "BOOK"}
    assert translate_command(command, "EN", catalog) == "SEARCH TYPE=BOOK"
    verb = catalog.resolve_verb(word)
    assert catalog.extensions.documentation(verb, language).help == f"Help {language}"
    assert catalog.extensions.documentation(verb, language, "WHO").tutorial == f'Step 1\n"{who}" #2'
    suggestions = complete(word, len(word), catalogue=catalog, language=language)["suggestions"]
    assert any(item["insert_text"] == word and item["summary"] == "Info " + word for item in suggestions)


def test_preserve_source_comments_and_user_metadata_and_require_reapproval(tmp_path):
    store = ExtensionStore(tmp_path)
    folder = store.root / "HELLO"
    folder.mkdir(parents=True)
    (folder / "main.py").write_text("raise RuntimeError('No import')", "utf-8")
    manifest = folder / "module.toml"
    manifest.write_text('''# Author
id = "HELLO"
api = 1
entry = "main.py"
version = "1.1.1"
permissions = ["read"]
[name]
fr = "Bonjour" # Local name
[[verbs]]
name = "GREET"
attributes = ["WHO"]
[translations.pt]
name = "Olá"
[metadata]
tag = "A"
''', "utf-8")
    m = store.describe("HELLO")
    store.activate(m.id, m.digest)
    assert m.texts.get(MODULE, "FR").label == "Bonjour"
    updated = store.save_texts(m, {(GREET, "ES"): Text("SALUDAR", "Saludar", "Hola", '¡Hola!\n¿Qué tal?')})
    assert not store.active()
    assert m.digest != updated.digest
    assert updated.permissions == ("read",)
    content = manifest.read_text("utf-8")
    assert "# Author" in content and "# Local name" in content
    assert tomllib.loads(content)["translations"]["pt"]["name"] == "Olá"
    assert tomllib.loads(content)["metadata"] == {"tag": "A"}
    with pytest.raises(ExtensionError, match="changé"):
        store.save_texts(m, {})
    assert content == manifest.read_text("utf-8")
    with pytest.raises(MissingModules):
        execute('SALUDAR:\n    .WHO: "Ada"', store.catalog())
    assert (folder / "main.py").read_text("utf-8") == "raise RuntimeError('No import')"


def test_reject_ambiguous_names_without_damaging_module(tmp_path):
    store = ExtensionStore(tmp_path)
    m = store.save_texts(store.draft("HELLO", "GREET", ["WHO", "WHEN"]), {})
    for label in ("WHEN", "WORD TWO", ".NAME", "42", "A:B"):
        with pytest.raises(ValueError):
            store.save_texts(m, {(WHO, "ES"): Text(label)})
    assert store.describe(m.id) == m
    m = store.save_texts(m, {(GREET, "FR"): Text("MAJUSCULE")})
    with pytest.raises(ExtensionError):
        store.activate(m.id, m.digest)
    store.activate(m.id, m.digest, qualified=True)
    catalog = store.catalog()
    assert catalog.resolve_verb("MAJUSCULE").canonical == "UPPER"
    assert translate_script('GREET:\n    .WHO: "Bob"', "FR", catalog).startswith("HELLO.MAJUSCULE:")


def test_sample_tutorial_executes_only_after_explicit_approval(tmp_path):
    store = ExtensionStore(tmp_path)
    draft = store.example_draft()
    assert not list(draft.texts.gaps())
    assert not store.root.exists()
    module = store.save_texts(draft, {})
    assert (module.folder / "main.py").read_bytes() == draft.draft_source
    with pytest.raises(ExtensionError):
        store.example_draft()
    with pytest.raises(ExtensionError):
        store.save_texts(draft, {})
    with pytest.raises(MissingModules):
        execute('FRAME:\n    .TEXT: "Ada"', store.catalog())
    store.activate(module.id, module.digest)
    catalog = store.catalog()
    for lang in LANGUAGES:
        source = module.texts.get(verb_target("FRAME"), lang).tutorial
        assert execute(source, catalog)["results"] == ["[Ada]"]
        assert execute(source.splitlines()[0], catalog)["results"] == ["[]"]
