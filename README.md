# Mica — a Python Digital Pet

Mica is the grey-cat mascot for [Micah Masuka's UX portfolio](https://micah.digitale-tech.com/) and a small Tamagotchi-style digital pet. Feed, play with, rest, and pet Mica while keeping three needs balanced.

**[Play with Mica online →](https://micah-masuka.github.io/mica-mascot/)**

![Mica, a charcoal-grey cartoon cat with purple eyes and a teal accent](assets/iterations/original-mascot/mica-full.png)

## Current assets

- `assets/mica-pixel-sprites.png` — eight-frame pocket-pet pixel animation sheet
- `assets/favicon-32.png` — browser favicon
- `assets/apple-touch-icon.png` — 180px Apple touch icon
- `assets/favicon-192.png` and `assets/favicon-512.png` — web-app icons

The live pet uses `mica-pixel-sprites.png`. The favicon files remain at the top level of `assets/` so their public URLs stay stable.

## Design iterations

- `assets/iterations/original-mascot/` — the original smooth mascot illustration and square source icon
- `assets/iterations/room-pet/` — the animated companion sheet from Mica’s living-room phase
- `assets/mica-pixel-sprites.png` — the current pocket-pet direction

Run `python3 scripts/build_icons.py` after replacing `assets/iterations/original-mascot/mica-icon.png` to rebuild every icon size. The script requires [Pillow](https://pillow.readthedocs.io/).

## How the pet works

- `main.py` contains the pet state, moods, actions, time decay, and browser save logic.
- Pyodide runs that Python directly in the visitor's browser.
- `index.html`, `style.css`, and `app.js` provide the interface and load the Python runtime.
- Progress is saved in the browser, so Mica remembers how you cared for her.
- A care diary tracks consecutive visit days and the number of care moments shared with Mica.

## Design process

The feeding interaction was explored through three low-fidelity concepts before implementation: a tap-to-open food tray, drag-to-feed inventory, and a compact quick-feed menu.

![Three feeding-interface sketches for Mica](design/feeding-interface-sketches.png)

## AI-assisted iteration

Micah designed and developed Mica as a personal portfolio mascot and interactive Python pet. AI was used as a collaborative tool to explore interaction ideas, refine interface details, and help iterate on the implementation. Micah directed the concept, visual decisions, testing, and final experience.

To test locally, run `python3 -m http.server 8080`, then open `http://localhost:8080`. Opening `index.html` directly will not work because browsers block loading the Python file from `file://` pages.

## Use

Mica is Micah Masuka's personal brand character. The code in this repository is MIT licensed; the mascot artwork and character are © Micah Masuka and are not licensed for reuse as another person's or company's identity.
