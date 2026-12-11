# Sound

## Layers
1. **Narration** (always on top, about -16 LUFS before the mix).
2. **Event sounds** (from `render.py --cues`, then `build_sfx.py`): pop (prints), slide (whips), pencil (pen marks), stamp, ticks (counters), whoosh (big camera moves). The first film had 19 cues.
3. **Score**: a low drone that grows with the story. We synthesised one (55 / 82.4 / 110 / 165 Hz sines, slow movement, sparse high pings) so there is nothing to license.

## Mix settings used
```
python3 mix_soundtrack.py --project . --music audio/score.wav \
  --music-db -4 --sfx-db -3 --duck-ratio 3 --duck-threshold 0.03 \
  --music-level 0.07 --music-eq-dip 4
```
Result: about -16.2 LUFS measured, normalised to about -15 LUFS. The score ducks under the voice.

## Rules
- Every sound matches a visible event. No sound without a reason.
- Event sounds are quieter than the voice; they should be felt, not noticed.
- Score starts almost silent, peaks at the reveal, ends with a short tail.
- Do not add trailer-style booms; this style is quiet and precise.
- Always listen to the final file once before posting: the mix was never checked by ear during production.
