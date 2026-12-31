# OpenBHD website

The project site and field manual live at [openbhd.github.io](https://openbhd.github.io/).

Build the manual and roadmap, then check the local links.

```sh
python3 -B -m unittest test_progress
python3 -B build_docs.py
python3 -B build_roadmap.py
python3 -B check.py public
```

## Update progress

Edit the [engine checklist](https://github.com/OpenBHD/OpenBHD/blob/master/TODO.md) once. The Pages workflow rebuilds the site daily at 04:37 UTC and on site changes. Use **Actions**, **Website**, **Run workflow** to refresh immediately.

`build_roadmap.py` resolves the latest commit that changed the checklist on master. It reads only that revision of TODO.md, checks counts, percentages and map IDs, then generates the roadmap and the progress badge shared by the site and engine README. The roadmap links back to the exact commit. An invalid table stops publication.

For an offline preview, replace the roadmap command with `python3 -B build_roadmap.py --local ../OpenBHD/TODO.md`. The other steps stay the same.

Preview with `python3 -m http.server 8000 --bind 127.0.0.1 --directory public`. Pushes to master deploy through GitHub Pages.

The gameplay screenshots were captured with the [OpenBHD client](https://github.com/OpenBHD/OpenBHD) in enhanced mode. The MIT license covers site code. The original game artwork belongs to its respective owners. Barlow Condensed is distributed under the [SIL Open Font License](public/OFL.txt).

## Edit the manual

Edit [docs/manual.md](docs/manual.md), then rebuild the site before previewing it. Keep the generated `public/docs.html` out of Git. The build takes navigation and footer markup from `public/index.html`.

The Python builder supports a small Markdown subset. Write each paragraph on one line. Use `## Heading {#stable-anchor}` for contents entries and `### Heading` for subsections. It accepts bold text, inline code, fenced code, bullets, HTTPS links and section links. HTML is escaped.

Store documentation screenshots as WebP in `public/manual`. Use a separate line for each image, for example `![Server console](manual/server.webp "Check the bind address before hosting.")`. The editor, launcher and server images come from their respective OpenBHD projects.

## Refresh the gallery

Use the client's offscreen capture tool with `--4k --enhanced --opening BH13 TS10 TS11 BH16 TS07 BH14`. On Linux with libwebp development headers installed, convert the resulting frames from a scratch directory.

```sh
c++ -std=c++17 -O2 tools/gallery.cpp -lwebp -o /tmp/openbhd-gallery
/tmp/openbhd-gallery < TS11-opening.ppm > TS11.webp
```

Review the frame before moving it into `public`. Keep raw captures outside the repository.

The controls, platform marks and navigation icons come from [Font Awesome Free 6.7.2](https://github.com/FortAwesome/Font-Awesome/tree/6.7.2/svgs) under [CC BY 4.0](public/icons/LICENSE.txt). The SVG files are unmodified. CSS changes their display colours.

The original gold Delta mark is in `public/mark.svg`. The manual uses the open book from Font Awesome. Generate the compact version of each new gallery capture with ImageMagick.

```sh
magick public/TS11.webp -resize 960x540 -quality 82 public/compact/TS11.webp
```
