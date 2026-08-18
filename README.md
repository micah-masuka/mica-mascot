# Mica — Micah’s Python Digital Pet

Mica is Micah Masuka’s grey-cat mascot and a pocket-sized virtual pet inspired by classic handheld care games. Visitors can feed, play with, rest, and pet Mica while balancing appetite, happiness, and energy.

**[Play with Mica online →](https://micah-masuka.github.io/mica-mascot/)**

**[Visit Micah’s portfolio →](https://micah.digitale-tech.com/)**

![Mica’s current eight-frame pixel animation sheet](assets/mica-pixel-sprites.png)

## What Mica can do

- Respond to feeding, games, rest, and attention with animated states
- Choose between fish, chicken, and milk through a pocket-pet pantry
- Change mood when hungry, sleepy, lonely, content, or delighted
- Reduce needs gradually as time passes—even between visits
- Save progress locally in the visitor’s browser
- Remember consecutive visit days and total care moments in a care diary
- Celebrate every fifth care moment with a small pixel-style effect
- Support mouse, touch, keyboard focus, and the on-device A/B/C controls

## Built with Python in the browser

The pet’s state and behaviour are genuinely written in Python rather than recreated in JavaScript.

- [`main.py`](main.py) manages needs, moods, actions, time decay, visit streaks, and saved state.
- [Pyodide](https://pyodide.org/) runs the Python directly in the browser.
- [`app.js`](app.js) loads the Python runtime and wakes Mica up.
- [`index.html`](index.html) and [`style.css`](style.css) provide the accessible pocket-pet interface.

No account or backend is required. Mica’s progress stays in the visitor’s browser using local storage.

## Controls

| Control | Interaction |
|---|---|
| Food | Opens the pantry and adds a meal to Mica’s bowl |
| Game | Raises happiness while using appetite and energy |
| Sleep | Restores energy |
| Care | Gives Mica attention and raises happiness |
| A | Moves the selection to the next care icon |
| B | Activates the selected icon |
| C | Closes the current tray |

## Design evolution

Mica developed through three visual and interaction directions:

1. **Original mascot** — a smooth cartoon character created as Micah’s portfolio identity.
2. **Room companion** — a larger animated pet living inside an illustrated room.
3. **Pocket pet** — the current focused, pixel-art interface influenced by classic virtual pets.

The repository keeps the earlier artwork as a transparent record of that process:

- `assets/iterations/original-mascot/` — original full mascot and source icon
- `assets/iterations/room-pet/` — earlier eight-frame room-companion sheet
- `assets/mica-pixel-sprites.png` — current eight-frame pocket-pet sheet

The feeding interaction was also explored through tap-to-open, drag-to-feed, and quick-feed concepts before implementation.

![Three feeding-interface sketches for Mica](design/feeding-interface-sketches.png)

## AI-assisted iteration

Micah designed and developed Mica as a personal mascot and interactive Python project. AI supported the process as a collaborative tool for exploring interaction ideas, refining code, testing responsive behaviour, and iterating interface details. Micah directed the concept, character, visual decisions, testing, and final experience.

## Run locally

Because browsers block Python-file loading from `file://` pages, serve the repository through a small local web server:

```bash
git clone https://github.com/micah-masuka/mica-mascot.git
cd mica-mascot
python3 -m http.server 8080
```

Then open [http://localhost:8080](http://localhost:8080).

To rebuild the favicon sizes after changing the original source icon:

```bash
python3 scripts/build_icons.py
```

The icon script requires [Pillow](https://pillow.readthedocs.io/).

## License and character use

The code is available under the [MIT License](LICENSE). Mica’s artwork, name, and character identity are © Micah Masuka and are not licensed for reuse as another person’s or company’s mascot.
