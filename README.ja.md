<div align="center">

[English](README.md) · [Français](README.fr.md) · [Español](README.es.md) · **日本語** · [Nederlands](README.nl.md) · [Svenska](README.sv.md)

# FAUJA · Community Edition

**日本語でコードを書いて、写真から人物を切り抜こう。**

[**↓ Windows x64 版をダウンロード**](https://github.com/JulienFAUJA/FAUJA-Community/releases/latest/download/Installer-FAUJA.exe)　·　[入門ガイド（英語） · PDF](docs/manuels/Start-EN.pdf)　·　[▶ 36 秒で見る Modux 3D](docs/manuels/video/Modux-3D-EN.mp4)

`v6.134.2b629`　·　[MPL 2.0](LICENSE)　·　[リリース](https://github.com/JulienFAUJA/FAUJA-Community/releases)

</div>

FAUJA は多言語対応のプログラミング言語です。エディターで操作を選ぶと、スクリプトが生成されます。コードを読みながら書き換えて、別の写真にも使えます。

![人物の切り抜き前と切り抜き後](docs/screenshots/ja-photo.png)

*左がサンプル写真、右が MediaPipe Pose で人物を切り抜いた結果です。元の写真を残したまま、背景が透明な PNG として保存できます。*

<sub>[Grace Hopper · James S. Davis, U.S. Navy, 1984](docs/manuels/video/CREDITS.txt) · 米海軍および米国防総省による推奨を意味するものではありません。</sub>

## 3 ステップで試す

1. **Installer-FAUJA.exe** を開きます。インストール前にデモ動画を視聴できます。
2. **FAUJA IDE** を選択したまま、写真用に **MediaPipe Pose** を有効にします。利用条件を読み、同意する場合は **インストール** をクリックします。
3. **FAUJAを開く** をクリックし、スクリプトのメニューから **サンプルの写真を試す** を選び、**F5** キーを押します。

![インストールする機能の選択](docs/screenshots/ja-setup.png)

*Python とコンソールは標準で付属します。写真はこのパソコンで処理されます。オプションの MediaPipe は使用状況とパフォーマンスの指標を Google に送信することがあります。*

## 初めてのスクリプト

最初のサンプルで引用符の中の文を書き換えて **F5** キーを押してください。選択した言語に応じてキーワードが変わります。日本語訳は一部未完成です。

![エディターと実行結果](docs/screenshots/ja-ide.png)

*英字を大文字に変換する例です。コードの下に結果が表示されます。*

## [▶ 36 秒で見る Modux 3D](docs/manuels/video/Modux-3D-EN.mp4)

英語の動画では、Modux 3D が NudeNet を使って 3 枚の画像を絞り込みます。Modux 3D は商用アプリです。Community 版のインストーラーに Modux と NudeNet は含まれません。

[字幕](docs/manuels/video/Modux-3D-EN.vtt) · [写真](docs/manuels/video/Photos) · [クレジット](docs/manuels/video/CREDITS.txt)

## 開発に参加する

説明の改善やメニューの翻訳、新しいコマンドの作成から始められます。サンプルの FRAMES モジュールには短い Python 関数と 6 言語の翻訳があります。

[**参加方法**](CONTRIBUTING.md) · [翻訳](src/IDE/locales) · [サンプルモジュール](examples/modules/FRAMES/module.toml) · [リファレンス（英語） · PDF](docs/manuels/FAUJA-EN.pdf)

<details>
<summary>Python 3.12 以降で言語だけを試す</summary>

```sh
python tools/build_community.py
python dist/FAUJA-Community.pyz --safe-run examples/bonjour.fja
```

→ `BONJOUR, FAUJA !`

</details>

## ソースコードとライセンス

対象のソースコードは MPL 2.0 に従って変更・再配布できます。独自ライセンスの IDE ランタイムは FAUJA Community Edition とその改変版で無料で使えます。

[MPL 2.0](LICENSE) · [ランタイムのライセンス](community/RUNTIME-LICENSE.txt) · [開発ガイド](community/README.md) · [Qt のソースコード](https://github.com/JulienFAUJA/FAUJA-Community/releases/download/v6.134.2b629/FAUJA-Qt-Sources-6.12.0.zip)
