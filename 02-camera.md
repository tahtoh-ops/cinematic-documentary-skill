# Camera

## Portrait maths
The engine scale is `k = zoom * width / 3840`. So at output 1080x1920:
- zoom 1.0 shows 3840 x 6827 world px
- zoom 0.5 shows 7680 x 13653
- zoom 0.185 shows about 20700 x 36800 (the whole board)

World coordinates: x centred on 0, y grows downward. The board is a tall column, clusters stacked at roughly 6000 to 8000 world px apart.

## Zoom ranges that worked
| Moment | Zoom |
|---|---|
| Cold-open headline | 0.72 |
| Establishing the map | 0.40 |
| Landing on a pin or a print | 0.55 to 0.70 |
| Reading a cluster (print + counters) | 0.50 to 0.60 |
| Title text | 0.56 to 0.62 |
| Final pull-back | 0.22, ending at 0.185 |

## Rules
1. One camera, never cut. Move along the string that links two clusters (a "whip") in about 1 s, then settle.
2. Each cluster gets its own settle point; the camera never rests between clusters.
3. Small drift (rotation of -0.8 to +0.8 degrees) keeps frames alive; do not exceed 1 degree.
4. Pull focus (`foc`) to the thing being discussed: deep blur only on far clusters.
5. The last move pulls back to show the whole board, then fades out.
6. Check every cluster fits the portrait width: width of content must stay under 3840 / zoom.

## Keyframe pattern
```python
cam(L(5) + 0.5, -300, 10700, 0.56, -0.5)   # whip to the next cluster, seconds from the voice timing
cam(L(6) + 0.8,  400, 11500, 0.50,  0.0)   # settle
foc(L(5) + 0.5, -300, 11500, 4800, 0.4)    # focus there
```
