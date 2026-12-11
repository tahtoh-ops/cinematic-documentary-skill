# Adding the `green` look to cinematic-skill

Edit two files in `skills/cinematic-film/scripts/`.

## 1. `prep_assets.py`: add the texture
Add above `make_blueprint`:
```python
def make_green(size=1024):
    """Deep green classroom board: matte felt-slate with faint chalk dust (tileable)."""
    a = make_flat((24, 66, 46), 81, size, amount=0.07)
    rng = np.random.default_rng(82)
    dust = np.zeros((size, size), np.float32)
    for _ in range(60):                           # soft wiped chalk smears
        x, y = rng.integers(0, size, 2); ln = rng.integers(60, 220); ang = rng.random() * math.pi
        for k in range(ln):
            dust[int(y + k * math.sin(ang)) % size, int(x + k * math.cos(ang)) % size] += 1
    dust = np.asarray(Image.fromarray((dust.clip(0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9)), np.float32) / 255
    return (a + dust[..., None] * np.array([34, 44, 38], np.float32) * 0.9).clip(0, 255)
```
and, next to the other textures in the same function, before the blueprint line:
```python
    if force or not (prep / "green.png").exists():
        made.append(save("green.png", make_green()))
```

## 2. `engine.py`: register the look
Inside the `LOOKS` dict, before `"blueprint"`:
```python
    "green": dict(board="green.png", bg=(8, 24, 16), grade=(0.98, 1.02, 0.99), grain=0.026, glow=0.22, vignette=0.72, curve=0.25, dim=(2, 10, 6)),
```

## 3. Use it
```python
film = Film(doc.duration, fps=30, look="green")
```
Then run `prep_assets.py --project <dir> --textures` to build `green.png`.
