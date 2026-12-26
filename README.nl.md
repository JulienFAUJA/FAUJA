<div align="center">

[English](README.md) · [Français](README.fr.md) · [Español](README.es.md) · [日本語](README.ja.md) · **Nederlands** · [Svenska](README.sv.md)

# FAUJA · Community Edition

**Programmeer in het Nederlands en maak je eerste portret vrijstaand.**

[**↓ Downloaden voor Windows x64**](https://github.com/JulienFAUJA/FAUJA-Community/releases/latest/download/Installer-FAUJA.exe)　·　[Snelstartgids in het Engels · PDF](docs/manuels/Start-EN.pdf)　·　[▶ Bekijk Modux 3D in 36 seconden](docs/manuels/video/Modux-3D-EN.mp4)

`v6.134.2b629`　·　[MPL 2.0](LICENSE)　·　[Releases](https://github.com/JulienFAUJA/FAUJA-Community/releases)

</div>

FAUJA is een meertalige programmeertaal. Kies een taak in de editor en bekijk het script dat erbij hoort. Je kunt de code lezen, aanpassen en opnieuw gebruiken voor een andere foto.

![Portret voor en na het verwijderen van de achtergrond](docs/screenshots/nl-photo.png)

*Links zie je het voorbeeldportret, rechts het resultaat van MediaPipe Pose. Sla een PNG met transparante achtergrond op en behoud het origineel.*

<sub>[Grace Hopper · James S. Davis, U.S. Navy, 1984](docs/manuels/video/CREDITS.txt) · De Amerikaanse marine en het Amerikaanse ministerie van Defensie bevelen FAUJA hiermee niet aan.</sub>

## Aan de slag in drie stappen

1. Open **Installer-FAUJA.exe**. Je kunt de demo voor de installatie bekijken.
2. Laat de **FAUJA IDE** aangevinkt en schakel **MediaPipe Pose** in voor de foto. Lees de voorwaarden en klik op **Installeren** als je akkoord gaat.
3. Klik op **FAUJA openen**, kies **Scripts → Probeer het voorbeeldportret** en druk op **F5**.

![Installatieopties](docs/screenshots/nl-setup.png)

*Python en de console zijn inbegrepen. Je foto wordt lokaal verwerkt. De optionele module MediaPipe kan gebruiksgegevens en prestatiemetingen naar Google sturen.*

## Je eerste script

Wijzig de zin tussen aanhalingstekens in het welkomstvoorbeeld en druk op **F5**. De trefwoorden veranderen mee met de taal. De Japanse vertaling is nog niet af.

![Editor en uitvoer](docs/screenshots/nl-ide.png)

*Het voorbeeld zet de zin om in hoofdletters. Het resultaat verschijnt onder de code.*

## [▶ Bekijk Modux 3D in 36 seconden](docs/manuels/video/Modux-3D-EN.mp4)

In de Engelstalige video filtert Modux 3D drie afbeeldingen met NudeNet. Modux 3D is een commerciële toepassing. Modux en NudeNet zitten niet in het installatiepakket van de Community Edition.

[Ondertiteling](docs/manuels/video/Modux-3D-EN.vtt) · [Galerij](docs/manuels/video/Photos) · [Bronvermelding](docs/manuels/video/CREDITS.txt)

## Doe mee

Verbeter een uitleg, vertaal een menu of bedenk een opdracht. De voorbeeldmodule FRAMES koppelt een korte Python-functie aan zes vertalingen.

[**Bijdragen**](CONTRIBUTING.md) · [Vertalingen](src/IDE/locales) · [Voorbeeldmodule](examples/modules/FRAMES/module.toml) · [Engelstalige handleiding · PDF](docs/manuels/FAUJA-EN.pdf)

<details>
<summary>Probeer de taal met Python 3.12 of hoger</summary>

```sh
python tools/build_community.py
python dist/FAUJA-Community.pyz --safe-run examples/bonjour.fja
```

→ `BONJOUR, FAUJA !`

</details>

## Broncode en licenties

Je mag de gedekte broncode onder de MPL 2.0 wijzigen en verspreiden. De gesloten runtime van de editor is gratis te gebruiken met FAUJA Community Edition en aangepaste versies ervan.

[MPL 2.0](LICENSE) · [Licentie van de runtime](community/RUNTIME-LICENSE.txt) · [Ontwikkelen](community/README.md) · [Broncode van Qt](https://github.com/JulienFAUJA/FAUJA-Community/releases/download/v6.134.2b629/FAUJA-Qt-Sources-6.12.0.zip)
