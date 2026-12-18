# <img src="images/icon.svg" width="40" align="top" alt=""> IES Browser

Browse folders of IES photometric files as room previews: every light shown
in the same box with floor, walls and ceiling, as in a renderer's IES preview.

## [▶ Open IES Browser](https://tomaszdzieduszynski.github.io/ies-browser/)

or [try it on the sample files](https://tomaszdzieduszynski.github.io/ies-browser/?demo)

## [⬇ Download IES Browser](https://github.com/TomaszDzieduszynski/ies-browser/releases/latest/download/IES_Browser.zip)

The page and the Windows launcher in one zip, to keep next to your IES library.

Version 1.0.0 · runs in any current browser with WebGL2 · nothing to install · your files
never leave your computer

![IES Browser showing a folder of light distributions](images/screenshot.png)

## How to use

1. **Open a folder.** Click **Choose folder** and pick the folder that holds
   your .ies files. Everything below it is included. Chrome and Edge remember
   the folder, so next time it is one click. No files at hand? Try the sample
   files on the start screen.
2. **Browse.** Pick a folder in the tree. Its files appear as thumbnails,
   rendered as you scroll, so folders with thousands of files stay quick. Tick
   **Subfolders** to see everything below the folder at once, or type in
   **Filter** to narrow it down by name.
3. **Look closer.** Click a thumbnail for a large render, the polar candela
   curve and the data in the file: manufacturer, luminaire, lamp, flux, power,
   peak intensity, angles.

New files and folders show up after **Refresh** (F5).

| Key | Action |
|---|---|
| ← / → | Previous / next file in the large view |
| R | Rotate the light 90° (C0 ↔ C90) |
| Esc | Close the large view |
| F5 | Rescan the folders |

## Keep it next to your IES library

[Download the zip](https://github.com/TomaszDzieduszynski/ies-browser/releases/latest/download/IES_Browser.zip)
and unpack `IES_Browser.html` (and, on Windows, `IES_Browser.bat`) into your
IES folder. The page is a single file. Then:

- **Double-click it** and choose the folder once, as above (Chrome or Edge;
  Firefox loads a one-off snapshot of the folder instead).
- **Or run `IES_Browser.bat`** next to it (Windows, needs Python on the
  PATH). It starts a small web server that only this computer can reach and
  opens the page straight on its own folder, with no folder to pick. The
  folder must not contain an `index.html`, which the server would show
  instead. On macOS or Linux, run
  `python3 -m http.server 8765 --bind 127.0.0.1` in the folder, then open
  `http://127.0.0.1:8765/IES_Browser.html`.

## Good to know

- The room is 4 × 5 m and 3 m high. The light hangs 2.8 m above the floor and
  0.4 m from the back wall, aimed straight down.
- Exposure is set per file, so a 5 lm marker light and a 20,000 lm floodlight
  both read well. Thumbnails compare shapes, not brightness. The **Exposure**
  slider under **View** brightens or darkens everything.
- Only direct light is computed, plus an even fill for the light bouncing off
  the walls. It is a preview, not a lighting calculation.
- C0 points to the right of the image and C90 into the back wall (angles
  counter-clockwise seen from above, as in the IES standard). Use **R** if
  your renderer turns the light differently.
- Type C (nearly all architectural luminaires), type B (floodlights) and
  type A files are supported. Type A and B lights are shown aimed straight
  down. Tilt data is ignored.
- The sample files in `samples/` are synthetic, made by
  `tools/make_samples.py`. They describe no real product.
- IES Browser is an independent tool. It is not affiliated with or endorsed
  by the Illuminating Engineering Society or any other holder of the "IES"
  name.

## License and credits

<img src="images/bzqp_logo.png" width="40" align="middle" alt="bzqp"> Tomasz "bzqp" Dzieduszyński, 2026. With assistance from Claude Opus 5.5 and GPT-6.3 Astra.

Licensed under [Creative Commons Attribution-NonCommercial 4.0](LICENSE):
you may share and adapt it for non-commercial purposes, as long as you credit
the author. The sample files in `samples/` and their generator
`tools/make_samples.py` are an exception: they are dedicated to the public
domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

What changed in each version: [CHANGELOG.md](CHANGELOG.md).
