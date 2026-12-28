# FAUJA changelog

## Local build · v6.134.2b630

- Optional native PCRE2 JIT regex acceleration on Windows x64, with AVX2 when supported. Existing results and Python fallback are preserved; no new query syntax or projection.

## v6.134.2b629

- Run FAUJA on Windows with a compiled runtime licensed for free use with FAUJA and its forks.
- Try the optional MediaPipe portrait cutout. The Modux 3D demo shows NudeNet, which is not included in this installer.
- Read the illustrated introduction in English, French, Spanish, Japanese, Dutch or Swedish.

## Local preview · v6.134.1b628

- [Try the language](README.md) with Python alone. The [original editor](community/README.md#windows) uses a separate compiled Windows runtime.
- The [MPL 2.0 notice](LICENSE) includes the listed translations, examples and generated views. The portable language archive includes the full license.
- Keep private SDK sources out of Windows builds and reject older packages that contain them. See the [demo credits](docs/manuels/video/CREDITS.txt) for image attribution.

## Local preview · v6.134.0b627

- Choose French, English, Japanese, Spanish, Dutch or Swedish for the editor, script keywords, help, examples and NudeNet class filters. Japanese is partially translated and open for review.
- Edit [translation files](src/IDE/locales) in your own profile, check them and reload the editor without losing your scripts.
- Watch the 36-second Modux 3D demo before installation and return to your selected options.
- Choose the setup language and try the bundled [FRAMES module](examples/modules/FRAMES/module.toml). The quick starts, manuals and demo remain available in English and French.
- Create an extension in the IDE and keep its localized keywords, descriptions, help and tutorials in `module.toml`.
- Find missing translations, save work in progress and review changes before activation.

## Local preview · v6.133.0b626

- Start with a portrait cutout and PNG export in the [English](docs/manuels/Start-EN.pdf) or [French](docs/manuels/Demarrer-FR.pdf) quick start.
- Explore the graphical editor in the Windows preview.
- Propose a language change or a Python extension through the [contribution guide](CONTRIBUTING.md).
- Identify original FAUJA source files selected for publication under [MPL 2.0](CONTRIBUTING.md#license-scope). Review third-party terms separately.

## Local prototype · v6.132.0b625

- Build a portable Python archive from a reviewed list of modules.
- Try restricted text and arithmetic scripts, translate keywords, inspect the language reference and simulate file operations.
- Read the [English](docs/manuels/FAUJA-EN.pdf) and [French](docs/manuels/FAUJA-FR.pdf) technical manuals.
- Check the distribution locally with [community tests](tests/test_community.py).

Both milestones are private previews. The Android app has its own version history.
