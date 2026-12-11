# Board items

Sizes below are for **portrait 1080x1920** (world width 3840). Landscape sizes from the skill are too small here.

| Item | Use | Sizes that worked |
|---|---|---|
| `BigText` + `bar=HILITE, bar_h=0.92, rgb=INK, shadow=False` | The key date or phrase | 600 to 900 (headline 880) |
| `BigText` plain cream, `hit=None` | Secondary words (MOON, SPONGE DIVERS) | 400 to 760 |
| `Counter` | A hard number with a caption | size 1250, caption under it |
| `Print` | A picture with a red name bar | width 3000 to 3400, rot between -1.6 and 1.8 |
| `PenMark("ellipse")` | Circle what the voice points at | width 26 to 28, cream |
| `PenMark("underline")` | Underline a title | width 30, `HILITE` |
| `Stamp` | A verdict word | size 330, rot -7 |
| `StringLine(..., persist=True)` | Link clusters | width 18, small sag (0.03 to 0.04) |
| `XMarker` | Pin a place on the map | label_size 170 |
| `RegionFill` | Colour a country, change it later | `RUST` to `MUSTARD` |

## Layout rules
- One cluster per idea. Stack clusters downward with about 6000 to 8000 world px between them.
- Counters sit to the right of a print (x about 1900 to 2050), one per voice beat.
- Never place a text item over a print's red name bar.
- Two-line titles: line gap about 0.95 x text size, never more.
- Long phrases: split into two blocks (e.g. "OLDEST KNOWN" / "ASTRONOMICAL CALCULATOR") instead of shrinking the font.
- Say a phrase once: either type it on the board or burn it as a caption, never both.

## Labels for generated art
Every print that is not a real photo gets `label="ILLUSTRATION: ..."` or `label="RECONSTRUCTION (ILLUSTRATION)"`.
