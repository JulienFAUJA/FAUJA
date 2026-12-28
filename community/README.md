# FAUJA

[English](#try-a-file-collision) · [Français](#simuler-un-conflit-de-fichiers) · [Windows](#windows)

## Windows

**From source.** The [language exercise](#try-a-file-collision) works with Python alone. The original IDE also needs a separate compiled runtime. Use CPython 3.14 on Windows x64. Download the matching wheel from the [release](https://github.com/JulienFAUJA/FAUJA/releases/tag/v6.134.2b629) under the [free proprietary runtime license](RUNTIME-LICENSE.txt). You can edit the open sources and [translations](../src/IDE/locales) without it.

**Depuis les sources.** [L’exercice sur les fichiers](#simuler-un-conflit-de-fichiers) fonctionne avec Python seul. L’IDE d’origine utilise aussi un moteur compilé distinct. Utilisez CPython 3.14 pour Windows x64. Téléchargez le moteur de [cette version](https://github.com/JulienFAUJA/FAUJA/releases/tag/v6.134.2b629) sous [licence propriétaire gratuite](RUNTIME-LICENSE.txt). Vous pouvez déjà modifier les sources et les [traductions](../src/IDE/locales).

### Run the IDE locally · Lancer l’IDE en local

Check the SHA-256 digest of the `fauja_ide_runtime` wheel against `SHA256SUMS.txt` and put it in `dist/` in a fresh source copy. Run these commands in PowerShell from the project root. Use a new environment to keep it separate from the development SDKs. The first install downloads public dependencies from PyPI.

Vérifiez l’empreinte SHA-256 du moteur dans `SHA256SUMS.txt`, puis placez ce seul fichier `.whl` dans le dossier `dist/` d’une copie neuve des sources. Depuis la racine du projet, ouvrez PowerShell. Ces commandes isolent l’IDE des SDK de développement. La première installation télécharge les dépendances publiques depuis PyPI.

```powershell
python -m venv .venv-community
$wheel = Get-Item .\dist\fauja_ide_runtime-*-cp314-cp314-win_amd64.whl
.\.venv-community\Scripts\python.exe -m pip install $wheel.FullName
cd src
..\.venv-community\Scripts\python.exe -m fauja.community_ide
```

Press **F5** to run the opening example. After editing a FAUJA source file, restart the editor with the last command from `src/`. Keep the wheel and your environment out of Git.

Appuyez sur **F5** pour lancer le premier exemple. Après une modification des sources FAUJA, relancez l’éditeur avec la dernière commande depuis `src/`. Gardez le moteur et l’environnement virtuel hors de Git.

### Packaging · Assemblage

To build the installer, activate the environment above and return to the project root. Install the vision packages in [PACKS](../tools/build_windows_community.py) and download the [Pose Landmarker Full model](https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_full/float16/1/pose_landmarker_full.task). Ship the Qt source ZIP alongside the installer. See [distribution notices](legal/NOTICES.txt). Only use matching compiled libraries. Check redistribution rights separately before distributing any binary.

Pour reconstruire l’installateur, activez cet environnement et revenez à la racine du projet. Installez les paquets de vision de la liste PACKS et téléchargez le modèle indiqué ci-dessus. Distribuez le ZIP des sources Qt avec l’installateur. Utilisez les bibliothèques compilées correspondantes. Vérifiez séparément les droits de redistribution avant de diffuser tout binaire.

| Action | PowerShell |
|---|---|
| IDE depuis les sources / source checkout, depuis `src/` | `python -m fauja.community_ide` |
| Console classique / classic console, depuis `src/` | `python -m fauja.community_console` |
| Sources Qt et mentions / Qt sources and notices | `python tools/prepare_qt_sources.py` |
| Assemblage local / local build, depuis la racine / project root | `python tools/build_windows_community.py --model C:\models\pose_landmarker_full.task` |
| Vérifier le paquet dans un profil temporaire / temporary profile test | `& .\dist\FAUJA-Community-Windows\offline\Installer-FAUJA.exe --verify` |

Tested locally / essais locaux · Windows x64, CPython 3.14.5, PySide6 Essentials + Addons 6.12.0, Pillow 13.0.0, TOMLKit 0.15.3. [Build inputs / Dépendances](../tools/build_windows_community.py) · [Extension example / Exemple d’extension](../CONTRIBUTING.md#example--exemple)

The `modux` flag below selects command syntax for translation and simulation. The commercial interfaces are distributed separately. L’option `modux` ci-dessous sert à traduire et simuler la syntaxe des commandes. Les interfaces commerciales sont distribuées séparément.

## Try a file collision

Use Python 3.12 or newer from the project root. No package installation is required. Build once, then copy the resulting archive to any working directory where Python is available.

```sh
python tools/build_community.py
python dist/FAUJA-Community.pyz --version
python dist/FAUJA-Community.pyz --safe-run examples/bonjour.fja
python dist/FAUJA-Community.pyz --translate FR examples/bonjour.fja
python dist/FAUJA-Community.pyz --simulate community/demo.fja
```

The [demo](demo.fja) describes creating a draft, moving it to `report.txt`, then deleting the result. **Use simulation only.** An ordinary desktop execution could change real files.

1. If both files are absent, all three steps say `would_change`. Look for `"execution_started": false`. Nothing was written.
2. Copy the demo into an empty test directory. Create a file called `report.txt` there and type a sentence into it.
3. Repeat the last command using the path of the copied demo. The move is now `blocked`, the deletion is `skipped`, and the program exits with code 1. Open the report to check your sentence.

Script paths start at the script's folder. Modux paths start at the current working directory. Try this single-command preview in PowerShell or a POSIX shell.

```sh
python dist/FAUJA-Community.pyz modux --simulate 'write filepath="draft.txt" text="OK"'
python dist/FAUJA-Community.pyz modux --translate FR 'upper text="café" | lower'
```

Translation prints the new text to standard output. Keep the original file separate. A pipeline can be translated, while the Modux preview accepts one local command at a time.

## Simuler un conflit de fichiers

Utilisez Python 3.12 ou plus récent depuis la racine du projet. Les commandes du premier bloc fonctionnent sans installation de paquets. Le fichier `dist/FAUJA-Community.pyz` peut ensuite être déplacé sur un poste doté de Python.

1. Lisez [le scénario](demo.fja). Il décrit une création, un déplacement et une suppression. **Utilisez seulement la simulation.** Une exécution ordinaire sur le poste complet pourrait modifier vos fichiers.
2. Exécutez les cinq commandes du premier bloc. Si les deux fichiers sont absents, le plan indique trois fois `would_change`. Le champ `execution_started` reste faux.
3. Copiez le scénario dans un dossier de test vide. Créez-y un fichier `report.txt` contenant une phrase. Relancez la dernière commande avec le chemin du scénario copié.
4. Le déplacement devient `blocked`, puis la suppression est ignorée avec `skipped`. Le code de sortie vaut 1. Ouvrez votre fichier pour retrouver la phrase intacte.

Les chemins relatifs d’un script partent de son dossier. Dans Modux, ils partent du dossier courant. Le deuxième bloc de commandes montre une simulation locale et la traduction d’une chaîne de commandes. La simulation Modux traite une seule commande locale à la fois. La traduction écrit dans le terminal. Préservez le fichier d’origine.

## Command guide · Repères

| Option | English | Français |
|---|---|---|
| `--language-help` | List switches for this mode | Afficher les options du mode courant |
| `--safe-run file.fja` | Restricted text and arithmetic, scripts only | Texte et calculs restreints, scripts uniquement |
| `--simulate` | Inspect paths and expected file changes | Examiner les chemins et les effets prévus |
| `--translate` + `FR`, `EN`, `JA`, `ES`, `NL`, `SV` | Choose one script language | Choisir une langue de script |
| `--reference FR` / `--reference EN` | Full desktop catalog, including optional operations | Catalogue PC complet, opérations facultatives comprises |

**Restricted operations · Opérations restreintes**
`UPPER`, `LOWER`, `CAPITALIZE`, `WORDCOUNT`, `DISPLAY` (text / texte), `SUM`, `AVG`, `MIN`, `MAX`, `LEN`, `CONCATENATE`. UTF-8, 256 000 characters maximum / caractères maximum. No imports or stored variables. Aucun import ni stockage de variables.

**Exit codes · Codes de sortie**
0 = completed / traité. 1 = predicted conflict / conflit prévu. 2 = invalid input or unavailable option / entrée invalide ou option indisponible. An `unknown` step can occur even with code 0. Une étape `unknown` reste indéterminée même avec un code 0.

Simulation may read file metadata and script dependencies. It cannot confirm permissions, file contents or runtime success. Share only redacted plans. La simulation peut lire des métadonnées et les dépendances d’un script. Elle ne vérifie ni les droits, ni le contenu des fichiers, ni la réussite de l’opération. Masquez les chemins privés avant tout partage.

[Contribution guide · Participer](../CONTRIBUTING.md) · [Security · Sécurité](../SECURITY.md)

## Optional native regex engine · Moteur regex natif facultatif

Windows x64 builds may enable the optional PCRE2 JIT engine. It uses AVX2
when supported by the CPU and preserves the Python engine as a fallback
for unsupported patterns, unavailable binaries, Unicode-specific classes,
empty matches and errors. The portable source archive and other platforms
do not require native binaries.

On Windows, build with a compatible x64 MinGW-w64 compiler and a licensed
PCRE2 8-bit Windows DLL. Pass the library and its accompanying licence
and copying notices explicitly:

    python tools/build_regex_native.py --compiler g++ --pcre2-dll <path-to-dll> --license <path-to-licence> --copying <path-to-copying>

The helper places four files in src/FaujaLang/_regex_native_bin/. They
are local build products, not source ZIP contents. The Windows assembler
includes the optional package only when all four files exist.
Set FAUJA_DISABLE_NATIVE=1 to choose Python. No new FAUJA or Modux syntax,
and no result projection, is introduced.

Sous Windows x64, compiler le module facultatif avec les fichiers PCRE2
et leurs mentions de licence. AVX2 est sélectionné seulement si disponible.
Les autres systèmes, les motifs non compatibles et les erreurs utilisent
le moteur Python existant. L'archive portable ne contient pas les DLL.
Aucune syntaxe ni projection des résultats nouvelle n'est introduite.
