# Green Board: video style guide

A reusable style for short vertical documentaries (YouTube Shorts / Reels / TikTok), built with the
`cinematic-film` skill (Moh4696/cinematic-skill). First used on **"The 2,000-Year-Old Computer"** (the Antikythera Mechanism, 45 s).

## The style in one paragraph
One continuous camera glides over one tall green evidence board. The board is read top to bottom. Facts arrive as
pinned prints with red name bars, yellow highlight blocks, a map with a pin, counters, pen circles and stamps, joined by
red string. The narrator's voice drives every hit. A final pull-back shows the whole board as one designed picture.

## Files
| File | What it covers |
|---|---|
| `01-look-and-palette.md` | Board, colours, grain, vignette, the `green` look settings |
| `02-camera.md` | Portrait framing maths, zoom ranges, whips, focus, the final pull-back |
| `03-board-items.md` | Every item type, the sizes that work in portrait, layout rules |
| `04-story-and-timing.md` | 45 s structure, voice-to-timing workflow, hit rules |
| `05-sound.md` | Sound effects, score, ducking and loudness settings |
| `06-render-pipeline.md` | Commands, chunked rendering, muxing, file sizes |
| `07-facts-and-sources.md` | Sourced facts used, what is not verified |
| `08-checklist.md` | Quality checklist before posting |
| `09-lessons-learned.md` | What went wrong and how to avoid it |
| `patches/green-look.md` | Code to add the `green` look to the skill |
| `templates/scene-portrait-board.py` | The full scene file of the first film, as a starting point |
| `templates/timing.example.json` | Shape of `audio/timing.json` |

## Quick start
1. Add the green look (`patches/green-look.md`).
2. `new_project.py <dir>`, then `prep_assets.py --textures`, `get_fonts.py`, `make_map.py` if you need a map.
3. Put prints in `assets/photos/`, list them in `photos.json`.
4. Build `audio/timing.json` from the voice (`04-story-and-timing.md`).
5. Copy `templates/scene-portrait-board.py` to `scene.py` and rewrite the content.
6. Probe stills at 540x960, fix, then render in chunks (`06-render-pipeline.md`).
