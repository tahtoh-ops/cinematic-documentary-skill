# Render pipeline

## Setup
```bash
git clone https://github.com/Moh4696/cinematic-skill.git
pip install -r requirements.txt          # skia-python, numpy, pillow, scipy
# ffmpeg and ffprobe required
python3 skills/cinematic-film/scripts/new_project.py my-film --title "My film"
python3 .../prep_assets.py --project my-film --textures     # boards, incl. green once patched
python3 .../get_fonts.py --project my-film
python3 .../make_map.py --project my-film                   # only if the film has a map
```

## Probe before rendering (fast)
```bash
python3 .../render.py --project my-film --probe 1,5,10,20,30,40 --size 540x960
```
About 0.4 s per frame. Fix type size, framing and overlaps here.

## Sound
```bash
python3 .../render.py --project my-film --cues
python3 .../build_sfx.py --project my-film
python3 .../mix_soundtrack.py --project my-film --music audio/score.wav ...   # see 05-sound.md
```

## Full render in chunks
Measured on a single CPU core: about 1 frame per second at 1080x1920 (30 fps, 45 s = 1350 frames, about 22 min).
A shell call is cut off at 300 s, so render 8 seconds at a time:
```bash
python3 .../render.py --project my-film --size 1080x1920 --t0 0  --t1 8  --out out/parts/p1.mp4
python3 .../render.py --project my-film --size 1080x1920 --t0 8  --t1 16 --out out/parts/p2.mp4
# ... and so on up to the end
```
**Write outputs to `out/parts/`, not `out/chunks/`.** `render.py` deletes `out/chunks/` after each run.

## Join and mux
```bash
printf "file 'parts/p1.mp4'\nfile 'parts/p2.mp4'\n..." > out/list.txt
ffmpeg -f concat -safe 0 -i out/list.txt -c copy out/video_only.mp4
ffmpeg -i out/video_only.mp4 -i audio/mix.m4a -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 45 -movflags +faststart final.mp4
```
Use a Python/Remotion-style background render only on a machine that keeps background processes alive; in the sandbox they are killed when the call ends.

## File sizes
Full quality (crf 16, heavy grain): about 260 MB for 45 s. A crf 22 copy is still about 117 MB because of the grain. For posting, re-encode at crf 24 to 26 or reduce grain slightly.

## Shorts safe area
Keep key text out of the bottom 20% (about y > 1536) and the top 8%.
