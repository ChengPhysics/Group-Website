"""Compress the hero background photo.

The hero band is at most about 1366 x 413 CSS pixels, so on a 2x display it needs
roughly 2732 x 826 device pixels. A 1920-wide crop (1920x581) covers the retina
case and is far smaller than the 4096x3072 original.

The crop matters here: the band is short and wide, while the source is 4:3. The
browser already centre-crops the image, so baking that crop in loses nothing
that is visible today — it just stops shipping pixels nobody sees.

`img/background-original.jpg` holds the untouched original; delete it once you
are happy with the result. Only img/background.jpg is written.

Usage:
    $env:PYTHONPATH = "$PWD\\.pillibs"
    python tools/compress_hero.py
"""
import os
import sys

from PIL import Image

SRC = "img/background.jpg"
BACKUP = "img/background-original.jpg"
TARGET_W = 1920
TARGET_H = 581          # 1920 / 3.30, close to the hero band's proportions
QUALITY = 82


def resample():
    try:
        return Image.Resampling.LANCZOS
    except AttributeError:
        return Image.LANCZOS


def main():
    if not os.path.exists(BACKUP):
        print(f"refusing to touch {SRC}: no backup at {BACKUP}")
        return 1
    before = os.path.getsize(SRC)
    with Image.open(BACKUP) as im:
        im.load()
        w, h = im.size
        rgb = im.convert("RGB")
        want = TARGET_W / TARGET_H
        have = w / h
        if have > want:                       # too wide: trim the sides
            cw = round(h * want)
            left = (w - cw) // 2
            rgb = rgb.crop((left, 0, left + cw, h))
        elif have < want:                     # too tall: trim top and bottom
            ch = round(w / want)
            top = (h - ch) // 2
            rgb = rgb.crop((0, top, w, top + ch))
        if rgb.size != (TARGET_W, TARGET_H):
            rgb = rgb.resize((TARGET_W, TARGET_H), resample())
        rgb.save(SRC, "JPEG", quality=QUALITY, optimize=True,
                 progressive=False, subsampling=2)
    after = os.path.getsize(SRC)
    print(f"  source     {BACKUP}  {w}x{h}  {before}")
    print(f"  output     {SRC}  {TARGET_W}x{TARGET_H}  {after}")
    print(f"  {before/1024/1024:.2f} MB -> {after/1024:.0f} KB  "
          f"({after/before*100:.0f}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
