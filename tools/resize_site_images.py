"""One script to resize every image on the site to the width it is actually
displayed at, times two for retina screens.

Measured display widths (assets/style.css):
  News pictures   384px   (3-column grid at a 1200px container)
  Team portraits   96px   (fixed grid column; 3:4 frame)
  PI portrait     112px   (clamp(90px,10vw,112px) column; 4:5 frame)

So the targets below are 2x those, which is as much as any visitor can resolve.

Formats are preserved deliberately:
  * photos  -> JPEG, quality 82
  * screenshots that are already PNG -> stay PNG (text stays crisp; JPEG would
    smear small type)
  * animated GIFs -> left untouched, they need frame-by-frame work

Usage (Pillow is unpacked in .pillibs, so PYTHONPATH must point there):
    $env:PYTHONPATH = "$PWD\\.pillibs"
    python tools/resize_site_images.py --dry
    python tools/resize_site_images.py

Output goes to <dir>/_new/ and the sources are never modified.
"""
import argparse
import os
import sys

from PIL import Image

# directory: target width, height=None means "keep the aspect ratio"
JOBS = {
    "img/news": [
        # name, target width, exact size or None, force format
        ("antoine.jpg",         768, None, "JPEG"),
        ("baking.jpg",          768, None, "JPEG"),
        ("computer.jpg",        768, None, "JPEG"),
        ("iaqmep-vacuum.jpg",   512, None, "JPEG"),   # portrait, shown 384 wide
        ("optical-table.jpg",   768, None, "JPEG"),
        ("the-students.jpg",    768, None, "JPEG"),
        ("spin.png",            768, None, "PNG"),
        ("fci.png",             768, None, "PNG"),
        # 2d-mot.gif intentionally omitted: animation needs frame work
    ],
    "img": [
        ("chen.jpg",            320, (320, 427), "JPEG"),   # PI, 4:5 -> saved 3:4 like the others
    ],
    "img/people": [
        ("le-ruan.jpg",         320, (320, 427), "JPEG"),
        ("tong-wu.jpg",         320, (320, 427), "JPEG"),
        ("yuchen-guo.jpg",      320, (320, 427), "JPEG"),
        ("zhijie-yu.jpg",       320, (320, 427), "JPEG"),
        ("ziqi-zhou.jpg",       320, (320, 427), "JPEG"),
    ],
}

JPEG_QUALITY = 82


def resample():
    try:
        return Image.Resampling.LANCZOS
    except AttributeError:
        return Image.LANCZOS


def process(src, dst, target_w, exact, fmt, dry=False):
    before = os.path.getsize(src)
    with Image.open(src) as im:
        im.load()
        w, h = im.size
        im = im.convert("RGB") if fmt == "JPEG" else im.convert("RGBA")

        if exact:
            # crop to the frame's aspect ratio first, then resize
            tw, th = exact
            want = tw / th
            have = w / h
            if have > want:                       # too wide: trim the sides
                cw = round(h * want)
                left = (w - cw) // 2
                im = im.crop((left, 0, left + cw, h))
            elif have < want:                     # too tall: trim top/bottom
                ch = round(w / want)
                top = (h - ch) // 2
                im = im.crop((0, top, w, top + ch))
        else:
            # never upscale: a small source keeps its own width
            tw = min(target_w, w)
            th = round(h * tw / w)

        if im.size != (tw, th):
            im = im.resize((tw, th), resample())

        if dry:
            print(f"  {os.path.basename(src):22s} {w:>5}x{h:<5} -> {tw}x{th:<5} {fmt:>4s}"
                  f"   {before/1024:8.1f} KB -> [dry]")
            return None

        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if fmt == "JPEG":
            im.convert("RGB").save(dst, "JPEG", quality=JPEG_QUALITY, optimize=True,
                                   progressive=False, subsampling=2)
        else:
            im.save(dst, "PNG", optimize=True)

    after = os.path.getsize(dst)
    print(f"  {os.path.basename(src):22s} {w:>5}x{h:<5} -> {tw}x{th:<5} {fmt:>4s}"
          f"   {before/1024:8.1f} KB -> {after/1024:6.1f} KB  ({after/before*100:.0f}%)")
    return after


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    args = ap.parse_args()

    print(f"Pillow {Image.__version__}   JPEG 质量 {JPEG_QUALITY}"
          f"{'   [dry run, nothing written]' if args.dry else ''}")
    tb = ta = 0
    for d, jobs in JOBS.items():
        print(f"\n{d}/")
        for name, tw, exact, fmt in jobs:
            src = os.path.join(d, name)
            if not os.path.exists(src):
                print(f"  {name:22s} (不存在，跳过)")
                continue
            tb += os.path.getsize(src)
            out = process(src, os.path.join(d, "_new", name), tw, exact, fmt, args.dry)
            if out is not None:
                ta += out
    print()
    if args.dry:
        print(f"源合计 {tb/1024/1024:.2f} MB（未修改任何文件）")
    else:
        print(f"合计 {tb/1024/1024:.2f} MB -> {ta/1024:.0f} KB "
              f"({ta/tb*100:.1f}%)")
        print("\n检查 *_new/ 后替换：")
        for d in JOBS:
            print(f'  Copy-Item "{d}\\_new\\*" "{d}\\" -Force')
    return 0


if __name__ == "__main__":
    sys.exit(main())
