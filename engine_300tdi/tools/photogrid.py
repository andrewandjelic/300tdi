"""Crop a photo, enlarge it and draw a labelled pixel grid on it, so points can be picked by eye
in the photo's own pixel coordinates.

    python -I tools/photogrid.py <image> <out.png> [x0 y0 x1 y1] [--step 50] [--scale 2]
                                 [--gamma 0.6] [--marks "x,y;x,y;..."]

The grid labels are pixels of the ORIGINAL image. --gamma below 1 lifts dark areas. --marks
draws small numbered crosses at the given original-image pixels (to check picks).

Run with -I because the photos are downloaded files; the image libraries live in the user's
site-packages, which -I leaves out, so that one folder is added back by hand.
"""
import argparse
import site
import sys

sys.path.append(site.getusersitepackages())

from PIL import Image, ImageDraw, ImageFont  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("out")
    ap.add_argument("box", nargs="*", type=float)
    ap.add_argument("--step", type=float, default=50)
    ap.add_argument("--scale", type=float, default=2.0)
    ap.add_argument("--gamma", type=float, default=1.0)
    ap.add_argument("--marks", default="")
    a = ap.parse_args()

    im = Image.open(a.image).convert("RGB")
    x0, y0, x1, y1 = a.box if len(a.box) == 4 else (0, 0, im.width, im.height)
    crop = im.crop((int(x0), int(y0), int(x1), int(y1)))
    if a.gamma != 1.0:
        lut = [int(255 * (i / 255) ** a.gamma) for i in range(256)] * 3
        crop = crop.point(lut)
    s = a.scale
    crop = crop.resize((int(crop.width * s), int(crop.height * s)), Image.LANCZOS)
    d = ImageDraw.Draw(crop, "RGBA")
    try:
        font = ImageFont.truetype("arial.ttf", 13)
    except OSError:
        font = ImageFont.load_default()

    def line(p, q, major):
        d.line([p, q], fill=(0, 255, 255, 150 if major else 70), width=1)

    gx = (int(x0 // a.step) + 1) * a.step
    while gx < x1:
        px = (gx - x0) * s
        major = round(gx / a.step) % 2 == 0
        line((px, 0), (px, crop.height), major)
        if major:
            for py in (2, crop.height - 16):
                d.rectangle([px + 1, py, px + 34, py + 14], fill=(0, 0, 0, 170))
                d.text((px + 2, py), f"{gx:g}", fill=(255, 255, 0, 255), font=font)
        gx += a.step
    gy = (int(y0 // a.step) + 1) * a.step
    while gy < y1:
        py = (gy - y0) * s
        major = round(gy / a.step) % 2 == 0
        line((0, py), (crop.width, py), major)
        if major:
            for px in (2, crop.width - 36):
                d.rectangle([px, py + 1, px + 34, py + 15], fill=(0, 0, 0, 170))
                d.text((px + 1, py + 1), f"{gy:g}", fill=(255, 255, 0, 255), font=font)
        gy += a.step

    if a.marks:
        for i, pair in enumerate(a.marks.split(";"), 1):
            mx, my = (float(v) for v in pair.split(","))
            px, py = (mx - x0) * s, (my - y0) * s
            d.line([(px - 7, py), (px + 7, py)], fill=(255, 0, 255, 255), width=1)
            d.line([(px, py - 7), (px, py + 7)], fill=(255, 0, 255, 255), width=1)
            d.text((px + 5, py + 4), str(i), fill=(255, 0, 255, 255), font=font)

    crop.save(a.out)
    print(a.out, crop.size)


if __name__ == "__main__":
    main()
