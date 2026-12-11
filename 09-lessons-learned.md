# Lessons learned (first film)

1. **Portrait needs 2x bigger type.** Landscape sizes looked tiny at 1080x1920. Headlines 600 to 900, counters 1250.
2. **Probe first.** Probe stills at 540x960 cost 0.4 s each; a full render costs about 22 min. Always probe the whole timeline before rendering.
3. **`render.py` deletes `out/chunks/`.** Write parts to `out/parts/` or you lose them (this cost one re-render).
4. **Background processes die** when a shell call returns in the sandbox. Render in foreground chunks under 300 s.
5. **Single core = about 1 fps** at full resolution. On a multi-core machine the same render takes a few minutes.
6. **No real photos in a locked-down sandbox.** Illustrations were used and labelled. Real archive photos make the board far stronger.
7. **Unknown spoken text means approximate hits.** Get the script text with the voice file. It allows word-exact hits and correct captions.
8. **CDN data may be blocked.** Natural Earth from `raw.githubusercontent.com` worked when `cdn.jsdelivr.net` did not.
9. **Keep the first Remotion version as a fallback.** The gear animations (meshing gear train, dials) are reusable as prints.
