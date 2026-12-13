#!/usr/bin/env python3
"""Build preview.png for the repository / gallery: the same Pelton window cut
into three vertical strips, Wave | Dragon | Lotus. Needs Pillow."""
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
shots = [Image.open(HERE / f"{f}.png").convert("RGB") for f in ("wave", "dragon", "lotus")]
w, h = shots[0].size
assert all(s.size == (w, h) for s in shots), "screenshots must be the same size"
out = Image.new("RGB", (w, h))
for i, shot in enumerate(shots):
    x0, x1 = w * i // 3, w * (i + 1) // 3
    out.paste(shot.crop((x0, 0, x1, h)), (x0, 0))
out.save(HERE.parent / "preview.png", optimize=True)
print("wrote preview.png", out.size)
