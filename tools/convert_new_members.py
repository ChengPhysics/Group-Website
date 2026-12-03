"""Convert the two new member photos to the site's member-card format.

Both sources are already exactly 3:4, same as every other portrait on the Team
page, so no cropping is needed — only scaling and a format change to JPEG.

Target: 320x427 (3:4), quality 82 — identical to the existing member photos
(ziqi-zhou.jpg, le-ruan.jpg, ...). At 320x427 the card renders it at 96x128
CSS pixels, i.e. 3.3x the largest size any visitor sees.

Usage:
    $env:PYTHONPATH = "$PWD\\.pillibs"
    python tools/convert_new_members.py
"""
import os
import sys

from PIL import Image

TARGET = (320, 427)
QUALITY = 82

# source -> destination (the name people/index.html already references).
# One source per person. Each is looked up in several places because the loose
# copies in img/people/ get cleaned up while the backups in img/people/photo/
# and img/people/good size/ stay; the first match wins.
SOURCES = {
    "wang-xingke.jpg": [
        "img/people/Xingke Wang.png",
        "img/people/Xingke-Wang.png",
        "img/people/photo/Xingke Wang.png",
        "img/people/good size/Xingke Wang.png",
    ],
    "wenqi-zhang.jpg": [
        "img/people/Wenqi-Zhang.png",
        "img/people/Wenqi Zhang.png",
        "img/people/photo/Wenqi Zhang.png",
        "img/people/good size/Wenqi Zhang.png",
    ],
}
JOBS = [(next((s for s in cands if os.path.exists(s)), cands[0]), "img/people/" + dst)
        for dst, cands in SOURCES.items()]


def resample():
    try:
        return Image.Resampling.LANCZOS
    except AttributeError:
        return Image.LANCZOS


def main():
    print(f"Pillow {Image.__version__}   target {TARGET[0]}x{TARGET[1]} (3:4)   quality {QUALITY}")
    print()
    print(f"{'source':28s} {'from':>12s}  {'to':>9s}   {'size'}")
    print("-" * 74)
    total_before = total_after = 0
    for src, dst in JOBS:
        if not os.path.exists(src):
            print(f"  {src:26s} (missing, skipped)")
            continue
        before = os.path.getsize(src)
        total_before += before
        with Image.open(src) as im:
            im.load()
            w, h = im.size
            ar = w / h
            rgb = im.convert("RGB")
            # the sources are already 3:4; if one were not, centre-crop to 3:4
            if abs(ar - 0.75) > 0.01:
                want = 3 / 4
                if ar > want:
                    cw = round(h * want)
                    left = (w - cw) // 2
                    rgb = rgb.crop((left, 0, left + cw, h))
                else:
                    ch = round(w / want)
                    top = (h - ch) // 2
                    rgb = rgb.crop((0, top, w, top + ch))
                print(f"  note: {src} was {ar:.2f}:1, centre-cropped to 3:4")
            rgb = rgb.resize(TARGET, resample())
            # no ICC profile or EXIF carried over
            rgb.save(dst, "JPEG", quality=QUALITY, optimize=True,
                     progressive=False, subsampling=2)
        after = os.path.getsize(dst)
        total_after += after
        print(f"  {os.path.basename(src):26s} {w:>5}x{h:<6} -> {TARGET[0]}x{TARGET[1]:<4}"
              f"   {before/1024:9.1f} KB -> {after/1024:6.1f} KB")
    print()
    if total_before:
        print(f"  total {total_before/1024/1024:.2f} MB -> {total_after/1024:.0f} KB "
              f"({total_after/total_before*100:.1f}%)")
    else:
        print("  nothing converted (no sources found)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
