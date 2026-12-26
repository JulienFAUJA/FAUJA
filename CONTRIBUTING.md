# Contributing to FAUJA Community Edition

[Participer en français](#participer-en-français) · [License scope](#license-scope) · [Security](SECURITY.md)

Use the issue and review forms to share a task you want to complete, a small example and the result you expected. Follow the [code of conduct](CODE_OF_CONDUCT.md).

## Change the language or editor

Use a fresh copy of the Community sources. To exercise the language tools with Python 3.12 or later, run the following from the root of that copy.

```sh
python tools/build_community.py
python dist/FAUJA-Community.pyz --safe-run examples/bonjour.fja
python -I -S tests/test_community.py -v
```

Look for `BONJOUR, FAUJA !` in the output. See [the developer guide](community/README.md) for more examples. The graphical editor requires a [separate runtime](community/README.md#windows). Once it is available in your environment, start in `src/` and run `python -m fauja.community_ide`.

For a keyword, include a script and a test for each supported spelling. Check translation in both directions. For an editor change, describe how to reproduce it, the expected display and the platforms you tried. Use fictional data.

## Translate the editor

**Japanese is partially translated.** Pick one [menu label](src/IDE/locales/ide/ja.json), [help example](src/IDE/locales/help/ja.json) or [installer message](src/IDE/locales/setup/ja.json). In **Issues → New issue**, select **Translation · Traduction**. Tell us the language, where you saw the text, the current wording and your suggestion. A single correction helps.

1. Open **Settings → Languages… → Translation folder**. The IDE creates editable copies in your profile and keeps your earlier edits.
2. In `ide/en.json`, find `"Exécuter": "Run"`. Keep the key on the left. Edit the text on the right, preserve any `{}` or named placeholders and save as UTF-8. To start another language, copy the file to a new name such as `fi.json` and set `name` to the language’s own name.
3. Click **Reload**, then **Apply**. The IDE reports missing or invalid entries. A new menu language appears as a custom preview. Choosing a FAUJA language again restores its matching menus.
4. For a contribution, send only the changed files under [src/IDE/locales](src/IDE/locales). Use `ide` for the menus, `help` for the teaching material and `setup` for installation, language settings and modules. Keep code block markers and filenames consistent. List new files in [community/desktop.txt](community/desktop.txt).

To check your files from the repository root, run `python -I -S -X utf8 tools/check_translations.py --drafts`. A new language can be submitted in stages. A language pack changes the displayed text. Adding a script language also requires entries in the FAUJA vocabulary and tests.

## Propose an extension

Keep one extension in its own folder with a `module.toml` manifest and the single Python file `main.py`. Include a short example, expected output, dependency versions and licensing information. Describe which files, devices or services the code accesses. Show what happens when input is missing.

An extension runs Python code. Review [the precautions](SECURITY.md) before trying code from another person. Leave credentials, real portraits, model weights, executables and personal settings out of your submission.

### Example · Exemple

1. Open **Scripts → Extensions… → Create a module… → Use the example** in the IDE. If `FRAMES` already exists, select it and choose **Translations…**.
2. Switch between languages. The [manifest](examples/modules/FRAMES/module.toml) has a name, description, help and tutorial for the module. Each command, parameter and optional search variant has its own keyword, description, help and tutorial.
3. Choose **Save**, then **Open folder**. Review [main.py](examples/modules/FRAMES/main.py) and the manifest. Choose **Enable** only after reviewing both. Close the dialog, create a script and press **F5**.

```text
FRAME:
    .TEXT: "Ada"
```

The result is `[Ada]`. Omit the second line to get `[]`. Try the equivalent French script below. The same Python function receives `FRAME` and `TEXT` for every language.

For your own module, enter stable IDs instead of opening the example. **Next missing field** locates gaps. **Save draft** keeps unfinished work. French and English are the two reference languages. You can add Japanese, Spanish, Dutch and Swedish later. A fallback in the viewer leaves the original field empty. After editing either file, review the new version before enabling it again.

The desktop editor uses TOMLKit (`tomlkit>=0.13,<1`), included in the Windows installer. The portable language tools only need the Python standard library.

## License scope

The [scope notice](LICENSE) and [full MPL 2.0 text](community/LICENSE) cover the marked FAUJA code, including its generated views, plus the listed translation files, example scripts and example module manifest. You may edit and redistribute them under MPL 2.0. Keep existing notices and identify the origin and license of new material. Leave the JSON and script syntax intact. The notice in `LICENSE` covers those files by path.

Separate terms apply to the FHUD and SoftHUB SDKs and [compiled runtime](community/RUNTIME-LICENSE.txt), the Modux and Modux 3D applications, private sources, manuals, [demo media](docs/manuels/video/CREDITS.txt), models and dependencies. Keep private libraries and build outputs out of contributions.

For an independent extension, state its license and the terms of any dependencies. Before distributing an executable containing covered code, make the corresponding covered source available and tell recipients how to obtain it. See [Mozilla’s guidance](https://www.mozilla.org/en-US/MPL/2.0/FAQ/).

## Participer en français

Utilisez les formulaires de signalement et de revue. Présentez votre objectif, un exemple minimal et le résultat attendu. Respectez la [charte](CODE_OF_CONDUCT.md).

### Modifier le langage ou l’éditeur

Depuis la racine d’une copie des sources Community, lancez les trois commandes indiquées plus haut avec Python 3.12 ou plus récent. La première construit une archive locale, la deuxième doit afficher `BONJOUR, FAUJA !` et la dernière vérifie les outils du langage. Le [guide technique](community/README.md) décrit d’autres essais.

L’éditeur nécessite un [moteur fourni séparément](community/README.md#windows). Une fois le moteur disponible dans votre environnement, lancez `python -m fauja.community_ide` depuis `src/`. Décrivez le parcours graphique et les systèmes testés. Pour un mot-clé, joignez un script et un test par graphie prise en charge. Vérifiez la traduction dans les deux sens.

### Traduire l’éditeur

**Le japonais est partiellement traduit.** Choisissez un [libellé de menu](src/IDE/locales/ide/ja.json), un [exemple de l’aide](src/IDE/locales/help/ja.json) ou un [message de l’installation](src/IDE/locales/setup/ja.json). Dans **Issues → New issue**, choisissez **Translation · Traduction**. Indiquez la langue, l’écran, le texte actuel et votre proposition. Une seule correction est utile.

1. Ouvrez **Configuration → Langues… → Dossier des traductions**. L’éditeur crée des copies dans votre profil et conserve vos modifications.
2. Dans `ide/fr.json`, repérez `"Exécuter": "Exécuter"`. Gardez la clé de gauche. Changez le texte de droite en conservant les variables comme `{}` et enregistrez en UTF-8. Pour ajouter une langue, dupliquez le fichier sous un nom comme `fi.json` et inscrivez son nom local dans `name`.
3. Cliquez sur **Recharger**, puis **Appliquer**. Les entrées absentes ou invalides sont signalées. Vous pouvez essayer une nouvelle traduction des menus. Choisir à nouveau une langue de FAUJA rétablit les menus correspondants.
4. Pour contribuer, partagez uniquement les fichiers modifiés dans [src/IDE/locales](src/IDE/locales). Le dossier `ide` contient les menus, `help` les contenus pédagogiques et `setup` les textes de l’installation, du choix de langue et des modules. Conservez les balises des exemples et la correspondance des noms de fichiers. Inscrivez chaque nouveau fichier dans [community/desktop.txt](community/desktop.txt).

Depuis la racine du dépôt, lancez `python -I -S -X utf8 tools/check_translations.py --drafts`. Vous pouvez proposer une nouvelle langue par étapes. Un fichier de menus change les textes affichés. L’ajout d’une langue de script demande aussi de compléter le vocabulaire FAUJA et ses tests.

### Proposer une extension

Regroupez le manifeste `module.toml` et le fichier Python unique `main.py` dans un dossier dédié. Joignez un exemple, le résultat attendu et un essai avec une entrée manquante. Précisez les versions des dépendances, les licences et les accès nécessaires aux fichiers, appareils ou services.

1. Dans l’IDE, ouvrez **Scripts → Extensions… → Créer un module… → Partir de l’exemple**. Si `FRAMES` existe déjà, sélectionnez-le puis cliquez sur **Traductions…**.
2. Changez de langue. Le [manifeste](examples/modules/FRAMES/module.toml) contient le nom, la description, l’aide et le didacticiel du module. Chaque commande, chaque paramètre et chaque variante de recherche a son propre mot-clé, sa description, son aide et son didacticiel.
3. Cliquez sur **Enregistrer**, puis sur **Ouvrir le dossier**. Lisez [main.py](examples/modules/FRAMES/main.py) et le manifeste avant de choisir **Activer**. Fermez la fenêtre, ouvrez un script et appuyez sur **F5** après avoir saisi ces deux lignes.

```text
ENCADRER:
    .TEXTE: "Ada"
```

Le résultat est `[Ada]`. Supprimez la deuxième ligne pour obtenir `[]`. Les identifiants transmis à la fonction Python restent `FRAME` et `TEXT` dans toutes les langues.

Pour votre propre module, saisissez vos identifiants dans la fenêtre de création. **Champ manquant suivant** repère les textes à compléter. **Garder le brouillon** conserve le travail en cours. Le français et l’anglais servent de référence. Le japonais, l’espagnol, le néerlandais et le suédois peuvent être ajoutés ensuite. Un texte affiché en dépannage laisse le champ d’origine vide.

Une extension exécute du code Python avec vos droits. Consultez les [précautions](SECURITY.md) avant de tester du code reçu. Vérifiez à nouveau les deux fichiers après toute modification. Retirez les secrets, les portraits réels, les poids de modèles, les exécutables et les paramètres personnels.

L’éditeur utilise TOMLKit (`tomlkit>=0.13,<1`), fourni dans l’installateur Windows. Les outils portables du langage fonctionnent avec la bibliothèque standard de Python.

### Périmètre de la licence

La [notice de licence](LICENSE) et le [texte intégral de la MPL 2.0](community/LICENSE) couvrent le code FAUJA marqué, y compris les vues générées, ainsi que les traductions, les scripts d’exemple et le manifeste cités dans la notice. Vous pouvez les modifier et les redistribuer sous MPL 2.0. Conservez les mentions existantes et précisez l’origine et la licence des ajouts. La notice désigne les fichiers JSON et les scripts par leur chemin pour préserver leur syntaxe.

Les SDK et le [moteur compilé](community/RUNTIME-LICENSE.txt) FHUD et SoftHUB, les applications Modux et Modux 3D, les sources privées, les manuels, les [médias de démonstration](docs/manuels/video/CREDITS.txt), les modèles et les dépendances gardent leurs propres conditions. Excluez les bibliothèques privées et les fichiers de compilation de vos contributions.

Indiquez la licence de toute extension indépendante et les conditions de ses dépendances. Avant de distribuer un exécutable qui contient du code couvert, rendez les sources couvertes correspondantes accessibles et indiquez comment les obtenir. Consultez les [explications de Mozilla](https://www.mozilla.org/en-US/MPL/2.0/FAQ/).
