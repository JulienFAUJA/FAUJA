<div align="center">

**English** · [Français](README.fr.md) · [Español](README.es.md) · [日本語](README.ja.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md)

# FAUJA

**Write code in your language. Cut out your first portrait.**

[**↓ Download for Windows x64**](https://github.com/JulienFAUJA/FAUJA/releases/latest/download/Installer-FAUJA.exe)　·　[Quick start · PDF](docs/manuels/Start-EN.pdf)　·　[▶ Watch Modux 3D in 36 seconds](docs/manuels/video/Modux-3D-EN.mp4)

[MPL 2.0](LICENSE)　·　[Releases](https://github.com/JulienFAUJA/FAUJA/releases)

</div>

FAUJA is a multilingual programming language. Choose a task in the editor and see the script it creates. Read it, change it and reuse it on your next photo.

![Portrait before and after background removal](docs/screenshots/en-photo.png)

*The sample portrait is on the left. MediaPipe Pose isolates the person on the right. Save a transparent PNG and keep the original intact.*

<sub>[Grace Hopper · James S. Davis, U.S. Navy, 1984](docs/manuels/video/CREDITS.txt) · No U.S. Navy or Department of Defense endorsement.</sub>

## Try it in three steps

1. Open **Installer-FAUJA.exe**. You can watch the demo before installing.
2. Keep **FAUJA IDE** selected and turn on **MediaPipe Pose** for the photo. Read the terms and select **Install** if you agree.
3. Choose **Open FAUJA**, then **Scripts → Try the sample portrait**. Press **F5**.

![Installer options](docs/screenshots/en-setup.png)

*Python and the console are included. Cutouts run locally. The optional MediaPipe component may send usage and performance metrics to Google.*

## Your first script

Change the sentence in quotes in the welcome example and press **F5**. Keywords change with the selected language. Japanese translation is still in progress.

![Script editor and output](docs/screenshots/en-ide.png)

*UPPER converts the sentence to uppercase. The result appears below the code.*

## [▶ Watch Modux 3D in 36 seconds](docs/manuels/video/Modux-3D-EN.mp4)

In the video, Modux 3D filters three images with NudeNet. Modux 3D is a commercial application. The FAUJA installer excludes Modux and NudeNet.

[Captions](docs/manuels/video/Modux-3D-EN.vtt) · [Gallery](docs/manuels/video/Photos) · [Credits](docs/manuels/video/CREDITS.txt)

## Get involved

Improve an explanation, translate a menu or invent a command. The FRAMES module pairs a short Python function with six translations.

[**Contribute**](CONTRIBUTING.md) · [Translations](src/IDE/locales) · [Sample module](examples/modules/FRAMES/module.toml) · [Full manual · PDF](docs/manuels/FAUJA-EN.pdf)

<details>
<summary>Try the language on its own with Python 3.12 or later</summary>

```sh
python tools/build_community.py
python dist/FAUJA-Community.pyz --safe-run examples/bonjour.fja
```

→ `BONJOUR, FAUJA !`

</details>

## Source and licensing

Local source build: v6.134.2b630. Published installer and Qt source download links remain unchanged.

You can modify and redistribute the covered sources under MPL 2.0. The proprietary IDE runtime is free to use with FAUJA and its forks.

[MPL 2.0](LICENSE) · [Runtime license](community/RUNTIME-LICENSE.txt) · [Development](community/README.md) · [Qt sources](https://github.com/JulienFAUJA/FAUJA/releases/download/v6.134.2b629/FAUJA-Qt-Sources-6.12.0.zip)
