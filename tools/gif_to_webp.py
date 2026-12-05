"""Turn the animated GIF into an animated WebP plus a JPEG poster.

Wy the WebP route rather than MP4: WebP is an image format, so it drops into the
existing `<img>` markup with autoplay and looping for free. A video would need
`<video autoplay loop muted playsinline>` markup instead, and ffmpeg is not
available in this environment.

The animation changes only about 4% of its pixels between frames, and the moving
part occupies the middle band (x 52-374). GIF stores nearly a full frame each
time; WebP stores inter-frame differences, which is where the saving comes from.

Nothing here touches the original: it reads img/news/2d-mot.gif and writes new
files alongside it.

Usage:
    $env:PYTHONPATH = "$PWD\\.pillibs"
    python tools/gif_to_webp.py
"""
import os
import sys

from PIL import Image, ImageSequence

SRC = "img/news/2d-mot.gif"
OUT_WEBP = "img/news/2d-mot.webp"
OUT_POSTER = "img/news/2d-mot-poster.jpg"
QUALITY = 72
METHOD = 6          # 0-6, higher = slower encode but smaller file
POSTER_Q = 82


def pick_quality(src_bytes, target_kb):
    """Binary-search the WebP quality that lands closest to the target size."""
    lo, hi, best = 40, 90, None
    for _ in range(6):
        mid = (lo + hi) // 2
        size = try_encode(mid)
        print(f"    quality {mid} -> {size/1024:.0f} KB  (target {target_kb} KB)")
        if size <= target_kb * 1024:
            best = mid
            lo = mid + 1
        else:
            hi = mid - 1
    return best or lo


def try_encode(q):
    """Encode to a temp file and return its size, so quality can be tuned."""
    with Image.open(SRC) as im:
        frames = [f.convert("RGBA").copy() for f in ImageSequence.Iterator(im)]
    tmp = ".tmp-anim.webp"
    frames[0].save(tmp, "WEBP", save_all=True, append_images=frames[1:],
                   duration=im.info.get("duration", 60) if hasattr(im, "info") else 60,
                   loop=0, quality=q, method=METHOD)
    size = os.path.getsize(tmp)
    os.remove(tmp)
    return size


def main():
    if not os.path.exists(SRC):
        print(f"missing {SRC}")
        return 1
    src_bytes = os.path.getsize(SRC)
    print(f"source   {SRC}  {src_bytes/1024:.0f} KB")

    with Image.open(SRC) as im:
        frames = [f.convert("RGBA").copy() for f in ImageSequence.Iterator(im)]
        dur = im.info.get("duration", 60)
        loop = im.info.get("loop", 0)
    print(f"         {len(frames)} frames, {dur} ms each, loop={loop}")

    # poster: the first frame, as a plain JPEG for browsers with no WebP support
    frames[0].convert("RGB").save(OUT_POSTER, "JPEG", quality=POSTER_Q,
                                 optimize=True, progressive=False, subsampling=2)
    print(f"poster   {OUT_POSTER}  {os.path.getsize(OUT_POSTER)/1024:.0f} KB")

    print("\n  searching for a quality that fits the size target:")
    target = 220          # aim comfortably under the 554 KB GIF
    q = pick_quality(src_bytes, target)
    frames[0].save(OUT_WEBP, "WEBP", save_all=True, append_images=frames[1:],
                   duration=dur, loop=loop, quality=q, method=METHOD)
    out_bytes = os.path.getsize(OUT_WEBP)

    print(f"\nresult   {OUT_WEBP}  {out_bytes/1024:.0f} KB  (quality {q})")
    print(f"         {src_bytes/1024:.0f} KB -> {out_bytes/1024:.0f} KB  "
          f"({out_bytes/src_bytes*100:.0f}%, saved {100-out_bytes/src_bytes*100:.0f}%)")
    print(f"         with the poster instead of the GIF the page ships "
          f"{(out_bytes+os.path.getsize(OUT_POSTER))/1024:.0f} KB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
