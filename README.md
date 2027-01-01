# OpenBHD website

The project site and field manual live at [openbhd.github.io](https://openbhd.github.io/).

## Features

- [Home](https://openbhd.github.io/#features) shows campaign screenshots and a gallery of mission editor views.
- The [mission editor](https://openbhd.github.io/editor.html) has its own download page. Update the version in `build_docs.py` after checking the published assets.
- The [field manual](https://openbhd.github.io/docs.html) covers downloads, controls, the editor, LAN games and mods.
- The [roadmap](https://openbhd.github.io/roadmap.html) shows how many events load in each mission. The same build generates the progress badge for the engine README.

## Local checks

Use Python 3.10 or newer. No third-party Python modules are required.

```sh
python3 -B -m unittest test_progress
python3 -B build_docs.py
python3 -B build_roadmap.py
python3 -B check.py public
python3 -B tools/smoke.py
```

## Update progress

Edit the [engine checklist](https://github.com/OpenBHD/OpenBHD/blob/master/TODO.md) once. The Pages workflow rebuilds the site daily at 04:37 UTC and on site changes. Use **Actions**, **Website**, **Run workflow** to refresh immediately.

`build_roadmap.py` resolves the latest commit that changed the checklist on master. It reads only that revision of TODO.md, checks counts, percentages and map IDs, then generates the roadmap and the progress badge shared by the site and engine README. The roadmap links back to the exact commit. An invalid table stops publication.

For an offline preview, replace the roadmap command with `python3 -B build_roadmap.py --local ../OpenBHD/TODO.md`. The other steps stay the same.

Preview with `python3 -m http.server 8000 --bind 127.0.0.1 --directory public`. Pushes to master deploy through GitHub Pages.

## Contribute

For a broken instruction, reproduce it from a clean checkout and include your platform and revision in the pull request. For visual changes, inspect the home page, manual, privacy policy and roadmap on a phone and desktop. Run [Lighthouse](tools/lighthouse/README.md) before changing the shared styles or adding large files.

Agents can run the same offline checks using the local checklist above. Edit source Markdown and templates directly. Keep generated HTML, reports, game files and private logs out of Git. For engine work, use the [contributor guide](https://openbhd.github.io/docs.html#contribute).

## Credits

The weapons screenshots come from [OpenBHD Weapons](https://github.com/OpenBHD/OpenBHD-Weapons). The campaign screenshots were captured with the [OpenBHD client](https://github.com/OpenBHD/OpenBHD) in enhanced mode. The MIT license covers site code. The original game artwork belongs to its respective owners. Barlow Condensed is distributed under the [SIL Open Font License](public/OFL.txt).

The white Fluxer symbol is an unmodified [official SVG](https://fluxer.com/press/download/fluxer-symbol-white.svg) from the [Fluxer press kit](https://fluxer.com/press). Fluxer Platform AB owns the mark and licenses [Fluxer artwork](https://fluxer.com/governance) under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Edit the manual and privacy policy

Edit [the manual](docs/manual.md) or [privacy policy](docs/privacy.md), then run `python3 -B build_docs.py`. Keep both generated HTML files out of Git. Check policy changes against the current software, including local storage and network requests. The build takes navigation and footer markup from `docs/home.html`.

The Python builder supports a small Markdown subset. Write each paragraph on one line. Use `## Heading {#stable-anchor}` for contents entries and `### Heading` for subsections. It accepts bold text, inline code, fenced code, bullets, HTTPS links, local page anchors and the project contact email. HTML is escaped.

Store documentation screenshots as WebP in `public/manual`. Use a separate line for each image, for example `![Server console](manual/server.webp "Check the bind address before hosting.")`. The editor, launcher and server images come from their respective OpenBHD projects.

## Refresh the gallery

Use the client's offscreen capture tool with `--4k --enhanced --opening BH13 TS10 TS11 BH16 TS07 BH14`. On Linux with libwebp development headers installed, convert the resulting frames from a scratch directory.

```sh
c++ -std=c++17 -O2 tools/gallery.cpp -lwebp -o /tmp/openbhd-gallery
/tmp/openbhd-gallery < TS11-opening.ppm > TS11.webp
```

Review the frame before moving it into `public`. Keep raw captures outside the repository.

The controls, platform marks and navigation icons come from [Font Awesome Free 6.7.2](https://github.com/FortAwesome/Font-Awesome/tree/6.7.2/svgs) under [CC BY 4.0](public/icons/LICENSE.txt). The SVG files are unmodified. CSS changes their display colours.

The editor showcase uses 16:10 WebP screenshots from [OpenBHD Editor](https://github.com/OpenBHD/OpenBHD-Editor). Keep `editor.webp`, `editor-classic.webp`, `navigation.webp` and `editor-playtest.webp` in `public/manual`. The editor page lives in `docs/editor.html`. Each thumbnail in `public/compact` is 680 pixels wide and links to its full-size image. Consecutive screenshots in the field manual appear in pairs on wider screens. Inspect every capture for personal paths or private data before adding it.

The original gold Delta mark is in `public/mark.svg`. The manual uses the open book from Font Awesome. Generate the compact version of each new gallery capture with ImageMagick.

```sh
magick public/TS11.webp -resize 960x540 -quality 82 public/compact/TS11.webp
```

The roadmap build also renders the home page, sitemap, robots.txt and both llms.txt files. Edit the home page in `docs/home.html`. The hero and roadmap share one score.

[Open issues](https://github.com/OpenBHD/OpenBHD.github.io/issues) · [How to contribute](CONTRIBUTING.md)
