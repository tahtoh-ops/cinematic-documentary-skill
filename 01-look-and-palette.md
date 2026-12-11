# Look and palette

## Board
- Look name: `green` (added to the engine, see `patches/green-look.md`).
- Texture `green.png`: matte felt-slate, base colour about RGB (24, 66, 46), fine noise, faint wiped chalk smears. Tileable, 1024 px.
- Look settings used: `bg=(8,24,16)`, `grade=(0.98,1.02,0.99)`, `grain=0.026`, `glow=0.22`, `vignette=0.72`, `curve=0.25`, `dim=(2,10,6)`.
- Keep the vignette: it hides the edge of the board and focuses the eye.

## Colours (engine constants)
| Use | Colour |
|---|---|
| Highlight block behind key words | `HILITE` (yellow) with dark ink text `(30,26,22)` |
| Plain headline text | cream `(244,240,232)` |
| Region before the story reaches it | `RUST` |
| Region once it matters | `MUSTARD` (use `to_rgb` + `t_change`) |
| Pen marks | cream, or `HILITE` for underlines |
| String and label bars | red (engine default) |

Rules
- Yellow is the only loud colour. Use it for 1 idea per beat, never for decoration.
- White/cream text on green must stay large (see `03-board-items.md`); thin text disappears.
- Prints keep their own colours but are graded `natural`. Illustrations must be labelled as illustrations.

## Film finish
Grain, soft glow and vignette come from the look. Fade in about 0.9 s and fade out about 2.2 s (engine defaults).
Do not add extra filters on top; the engine already handles the finish.

## Maps
- Source: Natural Earth 50 m countries (GeoJSON from GitHub raw). `cdn.jsdelivr.net` was blocked in the sandbox.
- Aegean setup: equirect, `lon0=25, lat0=37`, frame `[19, 33.5, 30, 41]`, scale `K=48000`, neighbours dark, Greece filled.
- The map sheet was about 8360 x 7283 world px. Pin: Antikythera at (-1132, 930).
