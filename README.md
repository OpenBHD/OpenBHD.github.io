# OpenBHD website

The project site and field manual live at [openbhd.github.io](https://openbhd.github.io/).

Run `python3 check.py public` to check navigation. Preview with `python3 -m http.server 8000 --bind 127.0.0.1 --directory public`. Pushes to master deploy through GitHub Pages.

The screenshots were captured with the [OpenBHD client](https://github.com/OpenBHD/OpenBHD) in enhanced mode. The MIT license covers site code. The original game artwork belongs to its respective owners. Barlow Condensed is distributed under the [SIL Open Font License](public/OFL.txt).

## Refresh the gallery

Use the client's offscreen capture tool with `--4k --enhanced --opening TS11 BH16 TS07 BH14`. On Linux with libwebp development headers installed, convert the resulting frames from a scratch directory.

```sh
c++ -std=c++17 -O2 tools/gallery.cpp -lwebp -o /tmp/openbhd-gallery
/tmp/openbhd-gallery < TS11-opening.ppm > TS11.webp
```

Review the frame before moving it into `public`. Keep raw captures outside the repository.
