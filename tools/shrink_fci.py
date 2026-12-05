"""Downscale fci.png to 804px keeping it indexed-colour.

The first attempt converted it to RGB and the file grew from 51 KB to 204 KB:
the source is a palette PNG, and a full-colour PNG stores three bytes per pixel
instead of one. Quantising back to a palette keeps a screenshot — which has few
distinct colours — both smaller and just as legible.

Usage:
    $env:PYTHONPATH = "$PWD\\.pillibs"
    python tools/shrink_fci.py
"""
import os
import sys

from PIL import Image

SRC = "img/news/fci.png"
BACKUP = "img/_backup-before-optimisation/news/fci.png"
TARGET_W = 804
COLORS = 256


def resample():
    try:
        return Image.Resampling.LANCZOS
    except AttributeError:
        return Image.LANCZOS


def main():
    if not os.path.exists(BACKUP):
        print(f"no backup at {BACKUP}, refusing to overwrite")
        return 1
    before = os.path.getsize(BACKUP)
    with Image.open(BACKUP) as im:
        im.load()
        w, h = im.size
        mode = im.mode
        tw, th = TARGET_W, round(h * TARGET_W / w)
        rgb = im.convert("RGB")

    # two candidates: quantise the original, and quantise the downscaled version
    cands = []
    for label, src in [("original size", rgb),
                       ("downscaled", rgb.resize((tw, th), resample()))]:
        q = src.quantize(colors=COLORS, method=Image.Quantize.MEDIANCUT)
        tmp = ".tmp-fci.png"
        q.save(tmp, "PNG", optimize=True)
        cands.append((label, q, os.path.getsize(tmp), src.size))
        os.remove(tmp)

    # a downscaled image must be chosen over an unscaled one when it is smaller
    scaled = [c for c in cands if c[3] == (tw, th)]
    best = min(scaled or cands, key=lambda c: c[2])

    tmp = ".tmp-fci.png"
    best[1].save(tmp, "PNG", optimize=True)
    os.replace(tmp, SRC)
    after = os.path.getsize(SRC)

    print(f"  source     {BACKUP}  {w}x{h}  mode={mode}  {before/1024:.0f} KB")
    for label, _, size, dim in cands:
        print(f"    candidate {label:14s} {dim[0]}x{dim[1]:<5} {size/1024:>6.0f} KB")
    print(f"  output     {SRC}  {best[1].size[0]}x{best[1].size[1]}  "
          f"palette  {after/1024:.0f} KB")
    print(f"  {before/1024:.0f} KB -> {after/1024:.0f} KB "
          f"({after/before*100:.0f}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
