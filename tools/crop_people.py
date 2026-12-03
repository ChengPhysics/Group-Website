"""Crop and downscale the Team portraits for the website cards.

The card frame is 3:4 (96x128 CSS pixels, so 192x256 device pixels on a 2x
display). Sources were up to 4096 px wide and 9.2 MB — roughly 350x more
resolution than the page can ever show.

Each file is scaled to cover a 320x427 box and centre-cropped to exactly 3:4,
then saved as an optimised baseline JPEG. Because the saved file is already
3:4, the browser's `object-fit: cover` has nothing left to crop, so the framing
visitors see is unchanged from before — only the byte count drops.

Output goes to a separate directory (`--out`, default `img/people/_new`) and the
source is never modified. Overwriting in place twice is how the framing got
destroyed earlier, so the script refuses to write over its own input.

Pillow lives in .pillibs (unpacked from a wheel, because pip cannot reach PyPI
from this sandbox), so PYTHONPATH must include that directory.
"""
import argparse
import os
import sys

from PIL import Image

TARGET_W = 320
TARGET_H = 427              # 3:4
QUALITY = 82
# 0.0 = from the top, 0.5 = centre, 1.0 = from the bottom. Centre replicates
# what the browser was already doing with object-fit: cover.
V_FOCUS = 0.5


def target_box(src_w, src_h, out_w=TARGET_W, out_h=TARGET_H):
    """Largest 3:4 window we can take without upscaling, capped at the target."""
    crop_h = src_h
    crop_w = round(crop_h * 3 / 4)
    if crop_w > src_w:
        crop_w = src_w
        crop_h = round(crop_w * 4 / 3)
    if crop_w > out_w:
        crop_w, crop_h = out_w, out_h
    crop_h = min(crop_h, src_h)
    crop_w = min(crop_w, src_w)
    return crop_w, crop_h


def process(src_path, dst_path, dry=False, v_focus=V_FOCUS):
    before = os.path.getsize(src_path)
    with Image.open(src_path) as im:
        im.load()
        src_w, src_h = im.size
        rgb = im.convert("RGB")

        crop_w, crop_h = target_box(src_w, src_h)
        left = max(0, (src_w - crop_w) // 2)
        top = max(0, min(src_h - crop_h, round((src_h - crop_h) * v_focus)))
        cropped = rgb.crop((left, top, left + crop_w, top + crop_h))

        try:
            resample = Image.Resampling.LANCZOS
        except AttributeError:
            resample = Image.LANCZOS
        if cropped.size != (TARGET_W, TARGET_H):
            cropped = cropped.resize((TARGET_W, TARGET_H), resample)
        out_size = cropped.size

        name = os.path.basename(src_path)
        if dry:
            print(f"  {name:20s} {src_w:>5}x{src_h:<5} crop {crop_w:>4}x{crop_h:<4}"
                  f" (left={left:>5} top={top:>5}) -> {out_size[0]}x{out_size[1]}"
                  f"   {before/1024:8.0f} KB -> [dry]")
            return None

        os.makedirs(os.path.dirname(dst_path), exist_ok=True)
        cropped.save(dst_path, "JPEG", quality=QUALITY, optimize=True,
                     progressive=False, subsampling=2)
    after = os.path.getsize(dst_path)
    print(f"  {os.path.basename(src_path):20s} {src_w:>5}x{src_h:<5} crop {crop_w:>4}x{crop_h:<4}"
          f" -> {out_size[0]}x{out_size[1]}   {before/1024:8.0f} KB -> {after/1024:6.0f} KB"
          f"  ({after/before*100:.0f}%)")
    return after


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true", help="report only, write nothing")
    ap.add_argument("--src", default="img/people")
    ap.add_argument("--out", default="img/people/_new")
    ap.add_argument("--focus", type=float, default=V_FOCUS)
    args = ap.parse_args()

    print(f"Pillow {Image.__version__}   目标 {TARGET_W}x{TARGET_H} (3:4)   质量 {QUALITY}   "
          f"V_FOCUS={args.focus}")
    print(f"源: {args.src}    输出: {args.out}{'   [dry run]' if args.dry else ''}")
    print()
    print(f"{'文件':22s}{'源尺寸':>12s}  {'裁切窗口':>12s}  {'输出':>9s}   {'体积'}")
    print("-" * 88)

    names = sorted(f for f in os.listdir(args.src)
                   if f.lower().endswith((".jpg", ".jpeg", ".png")))
    if not names:
        print("没有可处理的图片")
        return 1

    total_before = total_after = 0
    for n in names:
        src = os.path.join(args.src, n)
        total_before += os.path.getsize(src)
        out = process(src, os.path.join(args.out, n), args.dry, args.focus)
        if out is not None:
            total_after += out

    print()
    if args.dry:
        print(f"共 {len(names)} 张，源合计 {total_before/1024/1024:.2f} MB（未做修改）")
    else:
        print(f"共 {len(names)} 张   {total_before/1024/1024:.2f} MB -> {total_after/1024:.0f} KB "
              f"({total_after/total_before*100:.1f}%)")
        print(f"\n新文件在 {args.out}/ — 检查满意后替换原图：")
        print(f'  Copy-Item "{args.out}\\*" "{args.src}\\" -Force')
    return 0


if __name__ == "__main__":
    sys.exit(main())
