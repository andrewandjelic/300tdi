"""Crops of video frames around where the model puts a point, with a pixel grid, for picking the real point by eye.

    python tools/videocrops.py <work> <out.png> "<name>=x,y,z" ... --frames f02188.jpg f02248.jpg [--half 260]

Each row is one point, each column one frame; the red cross is where the aligned model puts the point. Grid labels are
the frame's own full-size pixels.
"""
import argparse, pathlib, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import videofit as V

ap = argparse.ArgumentParser()
ap.add_argument("work"); ap.add_argument("out"); ap.add_argument("points", nargs="+")
ap.add_argument("--frames", nargs="+", required=True)
ap.add_argument("--half", type=int, default=260)
ap.add_argument("--cell", type=int, default=360)
a = ap.parse_args()
imgs, _ = V.load_model(a.work)
T = V.load_align(a.work)
Ra, ta, s = np.asarray(T["R"]), np.asarray(T["t"]), T["s"]
pts = []
for p in a.points:
    n, xyz = p.split("=")
    pts.append((n, np.array([float(v) for v in xyz.split(",")])))
C = a.cell
sheet = Image.new("RGB", (C * len(a.frames) + 150, C * len(pts) + 20), "white")
d = ImageDraw.Draw(sheet)
for i, (n, Xm) in enumerate(pts):
    d.text((4, 20 + i * C + C // 2), n[:22], fill="black")
    for j, fr in enumerate(a.frames):
        im = imgs[fr]
        uv, z = V.project(im, Ra.T @ (Xm - ta) / s)
        src = Image.open(pathlib.Path(a.work) / "frames" / fr)
        x0, y0 = int(uv[0]) - a.half, int(uv[1]) - a.half
        crop = src.crop((x0, y0, x0 + 2 * a.half, y0 + 2 * a.half)).resize((C, C))
        g = ImageDraw.Draw(crop)
        k = C / (2 * a.half)
        step = 50
        for gx in range((x0 // step + 1) * step, x0 + 2 * a.half, step):
            g.line([((gx - x0) * k, 0), ((gx - x0) * k, C)], fill=(0, 255, 255) if gx % 100 == 0 else (0, 120, 120))
            if gx % 100 == 0:
                g.text(((gx - x0) * k + 2, 2), str(gx), fill="yellow")
        for gy in range((y0 // step + 1) * step, y0 + 2 * a.half, step):
            g.line([(0, (gy - y0) * k), (C, (gy - y0) * k)], fill=(0, 255, 255) if gy % 100 == 0 else (0, 120, 120))
            if gy % 100 == 0:
                g.text((2, (gy - y0) * k + 2), str(gy), fill="yellow")
        cx, cy = (uv[0] - x0) * k, (uv[1] - y0) * k
        g.line([(cx - 10, cy), (cx + 10, cy)], fill="red", width=2); g.line([(cx, cy - 10), (cx, cy + 10)], fill="red", width=2)
        sheet.paste(crop, (150 + j * C, 20 + i * C))
        if i == 0:
            d.text((150 + j * C + 4, 4), fr, fill="black")
sheet.save(a.out)
print(a.out, sheet.size)
