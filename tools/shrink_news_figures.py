"""Re-encode the news figures that ship more pixels than the layout can use.

Only files whose width is well above what the slot needs are touched, and the
slot is 402 CSS pixels, so 804 device pixels covers a 2x display. Anything
already at or below that is left completely alone — `spin.png` in particular is
under 402, so shrinking it would make it softer, not smaller.

Originals live in img/_backup-before-optimisation/.

Usage:
    $env:PYTHONPATH = "$PWD\\.pillibs"
    python tools/shrink_news_figures.py --dry
    python tools/shrink_news_figures.py
"""
import argparse
import os
import sys

from PIL import Image

SLOT = 402                    # CSS pixels the news picture column occupies
TARGET_W = SLOT * 2           # 804 device pixels for a 2x display
QUALITY_JPEG = 80
QUALITY_PNG = 78

# name -> why it is listed (or None to skip)
JOBS = {
    "img/news/electrodes.jpg": "1165px into a 402px slot",
    "img/news/fci.png": "989px into a 402px slot",
    "img/news/antoine.jpg": "856px into a 402px slot",
    "img/news/ATS.png": "772px into a 402px slot",
    "img/news/the-students.jpg": None,
    "img/news/optical-table.jpg": None,
    "img/news/T2star.jpg": None,
    "img/news/baking.jpg": None,
    "img/news/computer.jpg": None,
    "img/news/q-aims-vacuum.jpg": None,
    # spin.png is 360px wide — deliberately excluded, it is already under target
}


def resample():
    try:
        return Image.Resampling.LANCZOS
    except AttributeError:
        return Image.LANCZOS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    args = ap.parse_args()

    print(f"slot {SLOT} CSS px -> target {TARGET_W} device px (2x)")
    print(f"{'file':30s} {'from':>12s} {'to':>11s} {'size':>18s}")
    print("-" * 76)
    total_before = total_after = 0
    for name, note in JOBS.items():
        if note is None:
            print(f"  {name:28s} (skipped: already within target)")
            continue
        if not os.path.exists(name):
            print(f"  {name:28s} (missing)")
            continue
        before = os.path.getsize(name)
        with Image.open(name) as im:
            im.load()
            w, h = im.size
            if w <= TARGET_W:
                print(f"  {name:28s} (skipped: {w}px <= {TARGET_W}px)")
                continue
            scale = TARGET_W / w
            tw, th = TARGET_W, round(h * scale)
            rgb = im.convert("RGB").resize((tw, th), resample())
            if args.dry:
                print(f"  {name:28s} {w:>5}x{h:<6} -> {tw}x{th:<6} {before/1024:>8.0f} KB  [dry]")
                continue
            if name.lower().endswith(".png"):
                # a screenshot: keep PNG so any text stays crisp
                rgb.save(name, "PNG", optimize=True)
            else:
                rgb.save(name, "JPEG", quality=QUALITY_JPEG, optimize=True,
                         progressive=False, subsampling=2)
        after = os.path.getsize(name)
        total_before += before
        total_after += after
        print(f"  {name:28s} {w:>5}x{h:<6} -> {tw}x{th:<6} "
              f"{before/1024:>8.0f} KB -> {after/1024:>5.0f} KB")

    if not args.dry and total_before:
        print("-" * 76)
        print(f"  total {total_before/1024:.0f} KB -> {total_after/1024:.0f} KB "
              f"({total_after/total_before*100:.0f}%)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
