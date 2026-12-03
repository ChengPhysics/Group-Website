"""ASCII preview of an image, so its framing can be checked from a terminal.

Uses Pillow to downscale to a character grid and maps luminance to a ramp.
Bright areas read as dense characters, so a face shows up as a lighter blob
against a darker surround.
"""
import sys
from PIL import Image

RAMP = " .:-=+*#%@"


def preview(path, cols=48, rows=24):
    with Image.open(path) as im:
        im.load()
        rgb = im.convert("RGB")
        small = rgb.resize((cols, rows * 2), Image.Resampling.LANCZOS)
        px = small.load()
        # sample every other row so characters (which are ~2:1 tall) look square
        lines = []
        for y in range(0, rows * 2, 2):
            line = ""
            for x in range(cols):
                r, g, b = px[x, y]
                lum = 0.299 * r + 0.587 * g + 0.114 * b
                line += RAMP[min(len(RAMP) - 1, int(lum / 256 * len(RAMP)))]
            lines.append(line)
        return lines


def main():
    for path in sys.argv[1:]:
        print("=" * 52)
        print(path)
        with Image.open(path) as im:
            print(f"  {im.size[0]}x{im.size[1]}  {im.mode}")
        for line in preview(path):
            print("  " + line)
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
