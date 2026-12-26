<div align="center">

[English](README.md) · [Français](README.fr.md) · [Español](README.es.md) · [日本語](README.ja.md) · [Nederlands](README.nl.md) · **Svenska**

# FAUJA · Community Edition

**Programmera på svenska och frilägg ditt första porträtt.**

[**↓ Hämta för Windows x64**](https://github.com/JulienFAUJA/FAUJA-Community/releases/latest/download/Installer-FAUJA.exe)　·　[Snabbguide på engelska · PDF](docs/manuels/Start-EN.pdf)　·　[▶ Se Modux 3D på 36 sekunder](docs/manuels/video/Modux-3D-EN.mp4)

`v6.134.2b629`　·　[MPL 2.0](LICENSE)　·　[Utgåvor](https://github.com/JulienFAUJA/FAUJA-Community/releases)

</div>

FAUJA är ett flerspråkigt programmeringsspråk. Välj en uppgift i redigeraren och se skriptet som skapas. Läs koden, ändra den och använd den igen med ett annat foto.

![Porträtt före och efter friläggning](docs/screenshots/sv-photo.png)

*Till vänster visas exempelporträttet och till höger resultatet från MediaPipe Pose. Spara en PNG med genomskinlig bakgrund och behåll originalet.*

<sub>[Grace Hopper · James S. Davis, U.S. Navy, 1984](docs/manuels/video/CREDITS.txt) · Bilden innebär inte att USA:s flotta eller försvarsdepartement stödjer FAUJA.</sub>

## Kom igång i tre steg

1. Öppna **Installer-FAUJA.exe**. Du kan se demonstrationen innan du installerar.
2. Låt **FAUJA IDE** vara valt och aktivera **MediaPipe Pose** för fotot. Läs villkoren och klicka på **Installera** om du godkänner dem.
3. Klicka på **Öppna FAUJA**, välj **Skript → Prova exempelporträttet** och tryck på **F5**.

![Installationsalternativ](docs/screenshots/sv-setup.png)

*Python och konsolen ingår. Fotot bearbetas lokalt. Tillvalet MediaPipe kan skicka användningsdata och prestandamått till Google.*

## Ditt första skript

Ändra meningen inom citattecken i välkomstexemplet och tryck på **F5**. Nyckelorden följer ditt språkval. Den japanska översättningen är delvis klar.

![Redigeraren och resultatet](docs/screenshots/sv-ide.png)

*Exemplet gör om texten till stora bokstäver. Resultatet visas under koden.*

## [▶ Se Modux 3D på 36 sekunder](docs/manuels/video/Modux-3D-EN.mp4)

I den engelska videon filtrerar Modux 3D tre bilder med NudeNet. Modux 3D är ett kommersiellt program. Modux och NudeNet ingår inte i installationspaketet för Community Edition.

[Undertexter](docs/manuels/video/Modux-3D-EN.vtt) · [Galleri](docs/manuels/video/Photos) · [Källor](docs/manuels/video/CREDITS.txt)

## Delta i projektet

Förbättra en förklaring, översätt en meny eller skapa ett kommando. Exempelmodulen FRAMES kombinerar en kort Python-funktion med sex översättningar.

[**Bidra**](CONTRIBUTING.md) · [Översättningar](src/IDE/locales) · [Exempelmodul](examples/modules/FRAMES/module.toml) · [Handbok på engelska · PDF](docs/manuels/FAUJA-EN.pdf)

<details>
<summary>Prova språket med Python 3.12 eller senare</summary>

```sh
python tools/build_community.py
python dist/FAUJA-Community.pyz --safe-run examples/bonjour.fja
```

→ `BONJOUR, FAUJA !`

</details>

## Källkod och licenser

Du får ändra och sprida den berörda källkoden enligt MPL 2.0. Redigerarens proprietära körmiljö är gratis att använda med FAUJA Community Edition och modifierade versioner.

[MPL 2.0](LICENSE) · [Licens för körmiljön](community/RUNTIME-LICENSE.txt) · [Utveckling](community/README.md) · [Källkod till Qt](https://github.com/JulienFAUJA/FAUJA-Community/releases/download/v6.134.2b629/FAUJA-Qt-Sources-6.12.0.zip)
