<div align="center">

[English](README.md) · [Français](README.fr.md) · **Español** · [日本語](README.ja.md) · [Nederlands](README.nl.md) · [Svenska](README.sv.md)

# FAUJA · Community Edition

**Programa en español y recorta tu primer retrato.**

[**↓ Descargar para Windows x64**](https://github.com/JulienFAUJA/FAUJA-Community/releases/latest/download/Installer-FAUJA.exe)　·　[Guía rápida en inglés · PDF](docs/manuels/Start-EN.pdf)　·　[▶ Ver Modux 3D en 36 segundos](docs/manuels/video/Modux-3D-EN.mp4)

`v6.134.2b629`　·　[MPL 2.0](LICENSE)　·　[Versiones](https://github.com/JulienFAUJA/FAUJA-Community/releases)

</div>

FAUJA es un lenguaje de programación multilingüe. Elige una tarea en el editor para ver el código que genera. Puedes leerlo, cambiarlo y volver a usarlo con otra foto.

![Retrato antes y después de quitar el fondo](docs/screenshots/es-photo.png)

*A la izquierda está el retrato de ejemplo. A la derecha, el resultado de MediaPipe Pose. Guarda un PNG con fondo transparente y conserva el original.*

<sub>[Grace Hopper · James S. Davis, U.S. Navy, 1984](docs/manuels/video/CREDITS.txt) · La Marina y el Departamento de Defensa de los Estados Unidos no patrocinan FAUJA.</sub>

## Pruébalo en tres pasos

1. Abre **Installer-FAUJA.exe**. Puedes ver el vídeo antes de instalar.
2. Deja seleccionado el **IDE de FAUJA** y activa **MediaPipe Pose** para la foto. Lee las condiciones y pulsa **Instalar** si estás de acuerdo.
3. Pulsa **Abrir FAUJA**. Elige **Scripts → Probar con el retrato de ejemplo** y pulsa **F5**.

![Opciones de instalación](docs/screenshots/es-setup.png)

*Python y la consola están incluidos. La foto se procesa en tu equipo. El módulo opcional MediaPipe puede enviar métricas de uso y rendimiento a Google.*

## Tu primer programa

Cambia la frase entre comillas del ejemplo inicial y pulsa **F5**. Las palabras clave cambian según el idioma. La traducción al japonés es parcial.

![Editor y resultado del programa](docs/screenshots/es-ide.png)

*El ejemplo convierte la frase a mayúsculas. El resultado aparece debajo del código.*

## [▶ Ver Modux 3D en 36 segundos](docs/manuels/video/Modux-3D-EN.mp4)

En el vídeo en inglés, Modux 3D filtra tres imágenes con NudeNet. Modux 3D es una aplicación comercial. El instalador Community no incluye Modux ni NudeNet.

[Subtítulos](docs/manuels/video/Modux-3D-EN.vtt) · [Galería](docs/manuels/video/Photos) · [Créditos](docs/manuels/video/CREDITS.txt)

## Participa

Mejora una explicación, traduce un menú o crea un comando. El módulo FRAMES combina una pequeña función de Python con seis traducciones.

[**Cómo contribuir**](CONTRIBUTING.md) · [Traducciones](src/IDE/locales) · [Módulo de ejemplo](examples/modules/FRAMES/module.toml) · [Manual en inglés · PDF](docs/manuels/FAUJA-EN.pdf)

<details>
<summary>Prueba el lenguaje con Python 3.12 o posterior</summary>

```sh
python tools/build_community.py
python dist/FAUJA-Community.pyz --safe-run examples/bonjour.fja
```

→ `BONJOUR, FAUJA !`

</details>

## Código y licencias

Puedes modificar y redistribuir el código cubierto por la MPL 2.0. El motor propietario del editor es gratuito para FAUJA Community Edition y sus versiones modificadas.

[MPL 2.0](LICENSE) · [Licencia del motor](community/RUNTIME-LICENSE.txt) · [Desarrollo](community/README.md) · [Código fuente de Qt](https://github.com/JulienFAUJA/FAUJA-Community/releases/download/v6.134.2b629/FAUJA-Qt-Sources-6.12.0.zip)
