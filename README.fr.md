<div align="center">

[English](README.md) · **Français** · [Español](README.es.md) · [日本語](README.ja.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md)

# FAUJA

**Écrivez du code en français. Détourez votre première photo.**

[**↓ Télécharger pour Windows x64**](https://github.com/JulienFAUJA/FAUJA/releases/latest/download/Installer-FAUJA.exe)　·　[Guide de démarrage · PDF](docs/manuels/Demarrer-FR.pdf)　·　[▶ Voir Modux 3D en 36 s](docs/manuels/video/Modux-3D-FR.mp4)

[MPL 2.0](LICENSE)　·　[Versions](https://github.com/JulienFAUJA/FAUJA/releases)

</div>

FAUJA est un langage de programmation multilingue. Son éditeur prépare le script à partir de vos choix. Vous pouvez ensuite le lire, le modifier et le réutiliser sur une autre photo.

![Portrait avant et après détourage](docs/screenshots/fr-photo.png)

*À gauche, le portrait fourni. À droite, le résultat de MediaPipe Pose. Enregistrez le PNG pour conserver la transparence et gardez l’original intact.*

<sub>[Grace Hopper · James S. Davis, U.S. Navy, 1984](docs/manuels/video/CREDITS.txt) · Ni l’U.S. Navy ni le ministère américain de la Défense ne parrainent FAUJA.</sub>

## Essayer en trois étapes

1. Ouvrez **Installer-FAUJA.exe**. Vous pouvez regarder la démo avant l’installation.
2. Gardez **IDE FAUJA** et activez **MediaPipe Pose** pour la photo. Lisez les conditions et, si vous les acceptez, cliquez sur **Installer**.
3. Cliquez sur **Ouvrir FAUJA**. Choisissez **Scripts → Essayer avec le portrait fourni**, puis appuyez sur **F5**.

![Choix des composants](docs/screenshots/fr-setup.png)

*Python et la console sont inclus. Le détourage est local. Le module facultatif MediaPipe peut envoyer à Google des mesures d’utilisation et de performance.*

## Votre premier script

Changez la phrase entre guillemets dans l’exemple de bienvenue et appuyez sur **F5**. Les mots-clés changent avec la langue. La traduction japonaise reste partielle.

![Éditeur et sortie du script](docs/screenshots/fr-ide.png)

*La commande MAJUSCULE transforme la phrase. Le résultat apparaît sous le code.*

## [▶ Voir Modux 3D en 36 s](docs/manuels/video/Modux-3D-FR.mp4)

Dans la vidéo, Modux 3D filtre trois images avec NudeNet. Modux 3D est commercial. L’installateur de FAUJA ne contient ni Modux ni NudeNet.

[Sous-titres](docs/manuels/video/Modux-3D-FR.vtt) · [Galerie](docs/manuels/video/Photos) · [Crédits](docs/manuels/video/CREDITS.txt)

## Participer

Améliorez une explication, traduisez un menu ou inventez une commande. Le module FRAMES associe une courte fonction Python à six traductions.

[**Contribuer**](CONTRIBUTING.md) · [Traductions](src/IDE/locales) · [Exemple de module](examples/modules/FRAMES/module.toml) · [Manuel complet · PDF](docs/manuels/FAUJA-FR.pdf)

<details>
<summary>Essayer le langage seul avec Python 3.12 ou plus récent</summary>

```sh
python tools/build_community.py
python dist/FAUJA-Community.pyz --safe-run examples/bonjour.fja
```

→ `BONJOUR, FAUJA !`

</details>

## Sources et droits

Vous pouvez modifier et redistribuer les sources couvertes sous MPL 2.0. Le moteur propriétaire de l’IDE est gratuit pour FAUJA et ses versions modifiées.

Build local des sources : v6.134.2b630. Les liens de téléchargement publiés restent inchangés.

[MPL 2.0](LICENSE) · [Licence du moteur](community/RUNTIME-LICENSE.txt) · [Développement](community/README.md) · [Sources Qt](https://github.com/JulienFAUJA/FAUJA/releases/download/v6.134.2b629/FAUJA-Qt-Sources-6.12.0.zip)
