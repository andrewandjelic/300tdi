"""Photo | before | now, through the photo's own camera.

    python tools/beside.py out.png picks.json --before "05 timing case/v10/front cover.stl" --now "05 timing case/v11/front cover.stl" 02.jpg:100:80:1500:1200[:0.8] ...

picks.json has been solved with tools/partsolve.py (its folder holds the photos). Each photo gets a crop box in its pixels and, if it is
dark or pale, a gamma. Several files after --before or --now are drawn together.
"""
import argparse
import math
import pathlib
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import partsolve as ps

W = 620


def through(cam, size, box, stls):
    x0, y0, x1, y1 = box
    h = int((y1 - y0) * W / (x1 - x0))
    ren, win, _, _ = ps.scene(stls, 2 * W, 2 * h)
    R = cv2.Rodrigues(cam[:3])[0]
    eye = -R.T @ cam[3:6]
    c = ren.GetActiveCamera()
    c.SetPosition(*eye)
    c.SetFocalPoint(*(eye + R.T @ [0, 0, 500.0]))
    c.SetViewUp(*(-(R.T @ [0, 1.0, 0])))
    c.SetViewAngle(2 * math.degrees(math.atan((y1 - y0) / 2 / math.exp(cam[6]))))
    c.SetWindowCenter(2 * ((x0 + x1) / 2 - size[0] / 2) / (x1 - x0), -2 * ((y0 + y1) / 2 - size[1] / 2) / (y1 - y0))
    ren.ResetCameraClippingRange()
    win.Render()
    return ps.grab(win, 2 * W, 2 * h).resize((W, h), Image.LANCZOS)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("out")
    a.add_argument("picks")
    a.add_argument("photos", nargs="+")
    a.add_argument("--before", nargs="+", action="append", default=[])
    a.add_argument("--now", nargs="+", action="append", default=[])
    argv = sys.argv[1:]
    # photos may stand after the --now list: they are the ones that are not .stl
    stl = {"--before": [], "--now": []}
    rest, where = [], None
    for s in argv:
        if s in stl:
            where = s
        elif where and s.lower().endswith(".stl"):
            stl[where].append(s)
        else:
            where = None
            rest.append(s)
    out, picks, *photos = rest
    d, cams = ps.cameras(pathlib.Path(picks))
    rows = []
    for spec in photos:
        name, *b = spec.split(":")
        box, gamma = [int(v) for v in b[:4]], float(b[4]) if len(b) > 4 else 1.0
        im = ps.photo(d, name).convert("RGB")
        before, now = (through(cams[name], im.size, box, stl[k]) for k in ("--before", "--now"))
        rows.append((im.crop(box).resize(now.size, Image.LANCZOS).point(lambda v: int(255 * (v / 255) ** gamma)), before, now))
    s = Image.new("RGB", (3 * W + 16, 40 + sum(r[0].height + 8 for r in rows)), "white")
    d_, f = ImageDraw.Draw(s), ImageFont.truetype("arial.ttf", 24)
    for i, t in enumerate(("Photo", "Before", "Now")):
        d_.text((i * (W + 8) + W / 2 - 30, 6), t, fill="black", font=f)
    y = 40
    for r in rows:
        for i, m in enumerate(r):
            s.paste(m, (i * (W + 8), y))
        y += r[0].height + 8
    s.save(out)
    print(out, s.size)


if __name__ == "__main__":
    main()
