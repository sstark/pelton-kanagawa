#!/usr/bin/env python3
"""Zip each flavor into a .peltontheme (manifest.json at the archive root).

Each container gets source/shared/ (font, font CSS, font tokens), the
flavor's own files from source/<flavor>/ and its screenshot from
previews/<flavor>.png as preview.png.
"""
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SHARED = ROOT / "source" / "shared"
FLAVORS = {"wave": "KanagawaWave", "dragon": "KanagawaDragon", "lotus": "KanagawaLotus"}


def files(base: Path):
    return {f.relative_to(base).as_posix(): f for f in base.rglob("*") if f.is_file()}


for flavor, out_name in FLAVORS.items():
    entries = {**files(SHARED), **files(ROOT / "source" / flavor)}
    entries["preview.png"] = ROOT / "previews" / f"{flavor}.png"
    out = ROOT / f"{out_name}.peltontheme"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(entries.pop("manifest.json"), "manifest.json")
        for name in sorted(entries):
            zf.write(entries[name], name)
    print(f"built {out.name} ({out.stat().st_size // 1024} KB)")
