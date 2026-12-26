# SPDX-License-Identifier: MPL-2.0
from pathlib import Path
import pytest
from FaujaLang import Catalog, complete, execute, validate, translate_script
from FaujaLang.extensions import ExtensionStore, ExtensionError, MissingModules, read_module
from FaujaLang.nudenet_classes import CLASSES, class_filter, localized_class


def example(root, name="BIBLIO", variant="LIVRE", word="FEUILLETER"):
    folder = root / name
    folder.mkdir(parents=True)
    (folder / "main.py").write_text(
        "def run(command, fields, base):\n    return [command, fields.get('TYPE')]\n", "utf-8")
    (folder / "module.toml").write_text(f"""
id = "{name}"
version = "1.0.0"
api = 1
entry = "main.py"
permissions = []
[name]
fr = "Bibliothèque"
en = "Library"
[[verbs]]
name = "{word}"
help = "Lire un livre"
attributes = ["TITRE"]
[[variants]]
verb = "CHERCHER"
value = "{variant}"
help = "Trouver un livre"
""", "utf-8")
    return folder


def test_inert_declaration_and_consent(tmp_path):
    store = ExtensionStore(tmp_path)
    folder = example(store.root)
    (folder / "main.py").write_text("raise RuntimeError('No import')", "utf-8")
    catalog = store.catalog()
    assert catalog.resolve_verb('FEUILLETER')
    with pytest.raises(MissingModules):
        execute("FEUILLETER:\n    .TITRE: Poe", catalog)
    assert store.describe("BIBLIO").permissions == ()
    with pytest.raises(ExtensionError):
        store.activate("BIBLIO", "stale")
    assert not store.active()


def test_variants_conflicts_and_reapproval(tmp_path):
    store = ExtensionStore(tmp_path)
    folder = example(store.root)
    store.activate("BIBLIO", read_module(folder).digest)
    second = example(store.root, "AUTRE", word="MAJUSCULE")
    catalog = store.catalog()
    assert catalog.resolve_verb("MAJUSCULE").canonical == "UPPER"
    assert catalog.resolve_verb("AUTRE.MAJUSCULE") is None
    assert "AUTRE.LIVRE" in store.errors["AUTRE"]
    store.activate("AUTRE", read_module(second).digest, qualified=True)
    catalog = store.catalog().copy()
    assert catalog.resolve_verb("AUTRE.MAJUSCULE")
    assert execute("CHERCHER:\n    .TYPE: LIVRE", catalog)["results"] == [["SEARCH", "LIVRE"]]
    assert execute("CHERCHER:\n    .TYPE: AUTRE.LIVRE", catalog)["results"] == [["SEARCH", "LIVRE"]]
    prefix = "CHERCHER:\n    .TYPE: LI"
    assert "LIVRE" in {s["insert_text"] for s in complete(prefix, len(prefix), catalog)["suggestions"]}
    assert execute("FEUILLETER:\n    .TITRE: Poe", catalog)["results"][0][0] == "FEUILLETER"
    (folder / 'main.py').write_text("raise RuntimeError('changed')", "utf-8")
    with pytest.raises(MissingModules):
        execute("FEUILLETER:\n    .TITRE: Poe", catalog)
    assert "BIBLIO" not in store.active()


def test_invalid_module_isolated(tmp_path):
    store = ExtensionStore(tmp_path)
    folder = example(store.root)
    (folder / 'module.toml').write_text('api=400', 'utf-8')
    (store.root / "EMPTY").mkdir()
    assert store.catalog().resolve_verb('CHERCHER')
    assert set(store.errors) == {"EMPTY", "BIBLIO"}


def test_preflight_happens_before_any_execution(tmp_path):
    store = ExtensionStore(tmp_path)
    example(store.root)
    script = 'MAJUSCULE:\n    .INVALIDE: test\nFEUILLETER:\n    .TITRE: Poe\nEXTRAIRE:\n    .TYPE: PERSONNE\n    .SOURCE: "absente.jpg"'
    with pytest.raises(MissingModules) as exc:
        execute(script, store.catalog())
    assert set(exc.value.modules) == {"BIBLIO", "MEDIAPIPE_POSE"}


def test_unavailable_providers_block_earlier_writes(tmp_path):
    store = ExtensionStore(tmp_path)
    target = tmp_path / "untouched.txt"
    source = (f'WRITE:\n    .FILEPATH: "{target}"\n    .TEXT: "hello"\n'
              'EXTRAIRE:\n    .TYPE: VISAGES\n    .SOURCE: "photo.jpg"\n'
              'LECTURE:\n    .TEXTE: "Bonjour"')
    with pytest.raises(MissingModules) as error:
        execute(source, store.catalog())
    assert error.value.modules == ("AUDIO", "RECO")
    assert not target.exists()


def test_nudenet_language():
    assert len({localized_class(c, "FR") for c in CLASSES}) == 18
    for original in CLASSES:
        assert class_filter(localized_class(original, 'FR')) == class_filter(original)
    assert class_filter("VISAGE_FEMININ ET VISAGE_MASCULIN").matches({"FACE_FEMALE","FACE_MALE"})
    script = 'CHERCHER:\n    .DESTINATION: "FACE_FEMALE"\n    .NUDENET:\n        .CLASSE: FACE_FEMALE'
    fr = translate_script(script, 'FR')
    assert '.CLASSE: VISAGE_FEMININ' in fr and '"FACE_FEMALE"' in fr
    assert 'FACE_FEMALE' in translate_script(fr,'EN').splitlines()[-1]

def test_variants_in_both_editors_and_nested_search(tmp_path):
    from fauja.community_console import run
    from fauja.command_translation import translate_command
    store = ExtensionStore(tmp_path)
    for name in ("BIBLIO", "AUTRE"):
        folder = example(store.root, name)
        store.activate(name, read_module(folder).digest, qualified=name == "AUTRE")
    for value in ("LIVRE", "AUTRE.LIVRE"):
        assert run("CHERCHER TYPE=" + value, store, console=True)["results"] == [["SEARCH", "LIVRE"]]
    fr = translate_command('SEARCH NUDENET DESTINATION="FACE_MALE" CLASS=FACE_MALE', "FR")
    assert "CLASSE=VISAGE_MASCULIN" in fr and '"FACE_MALE"' in fr
    prefix = "CHERCHER:\n    .NUDENET:\n        .CLASSE: [VIS"
    assert {s["insert_text"] for s in complete(prefix, len(prefix))["suggestions"]} == {
        "VISAGE_FEMININ", "VISAGE_MASCULIN"}
