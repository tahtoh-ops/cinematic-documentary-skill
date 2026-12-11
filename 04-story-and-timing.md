# Story and timing

## 45-second structure (5 beats, one cluster each)
| Time | Beat | Board content |
|---|---|---|
| 0 to 6 s | Hook | Yellow headline ("2,000 YEARS OLD"), pull back to the map, pin the place |
| 6 to 13 s | Discovery | Print of the find, date block ("1900-1901"), pen circle on the pin |
| 13 to 21 s | The object | Print of the object, two counters (82 fragments, 30 gears), circle + detail block |
| 21 to 32 s | How it works | Reconstruction print, one block per idea (SUN, MOON, ECLIPSES), one counter, stamp |
| 32 to 45 s | Reveal | Whole-machine print, two-line title, underline, one-line claim, final pull-back |

One fact per beat. If a beat needs two ideas, give it two highlights, not more text.

## From a finished voice file to timing
The skill normally builds `audio/timing.json` from separate takes. If you only have one audio file:
1. Detect pauses: `ffmpeg -i voice.wav -af silencedetect=noise=-38dB:d=0.28 -f null -` and turn each speech run into a segment.
2. If the voice is longer than the target, speed it up with `atempo` (x1.05 was inaudible). Keep it under x1.08.
3. Write `audio/timing.json` (see `templates/timing.example.json`): one segment per speech run with `start`, `end`, `duration`, `vo`.
4. Export the narration as `audio/narration.m4a`, mono 48 kHz, loudnorm about -16 LUFS, trimmed or padded to the exact length.
5. In `scene.py`, use `L(i)` (start of segment i) and `E(i)` (end of segment i) for every hit.

If you know the spoken text, put the real words in `vo` so word-level hits (`W`) land exactly. If you do not, hit on segment starts only.

## Hit rules
- Place a highlight, counter or pen mark 0.1 to 0.4 s after the word it belongs to, never before.
- Stagger items inside a segment by 0.5 to 1.4 s so each one registers.
- Silence is fine: let the board breathe for 0.3 s before the next whip.
- The title appears when the narrator says it, not earlier.
- Final pull-back starts at the end of the last full sentence, fade-out takes the last 2 s.

## Captions
Skip burned captions when the board already types the key phrases. If you do caption, only use text that matches the spoken words.
