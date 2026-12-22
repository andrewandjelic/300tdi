"""The picture of the assembled engine used on the home page's project card and in the repo's README.

    python engine_300tdi/tools/card_picture.py OUT_FOLDER [--side left|right]

Draws engine.fsass (run tools/assemble.py first) with the explode animation's scene: Workshop colours,
dark feature edges, white background, the owner's plastic cover left off. The view is the animation's
front three-quarter view from above, on the given side (left = the exhaust and turbo side), framed so
the engine fills 86 % of the picture's height. Rendered at 2880 x 1620 and scaled down, so the edges
are smooth. Writes "<side> 1440.png" (1440 x 810) and the two webp sizes the home page uses:
"300tdi-engine-<side>-1440.webp" and "-800.webp".
"""
import argparse
import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import explode_animation as ea

VIEWS = {"left": np.array([1.0, 0.9, 0.55]), "right": np.array([1.0, -0.9, 0.55])}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--side", choices=sorted(VIEWS), default="left")
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    W, H = 2880, 1620
    parts = ea.load_parts()
    for p in parts:
        p["offset"] = np.zeros(3)
    pts = np.vstack([p["hull"] for p in parts])
    c0 = (np.min([p["lo"] for p in parts], axis=0) + np.max([p["hi"] for p in parts], axis=0)) / 2
    vtk, ns, ren, win, actors = ea.build_scene(parts, (W, H))
    ea.VIEW_DIR = VIEWS[a.side]
    ea.MARGIN = 0.86
    focal, dist = ea.fit_tight(pts, c0, 0.0, W / H)
    cam = ren.GetActiveCamera()
    cam.SetViewAngle(ea.FOV)
    cam.SetPosition(*ea.camera_at(focal, 0.0, dist))
    cam.SetFocalPoint(*focal)
    cam.SetViewUp(0, 0, 1)
    ren.ResetCameraClippingRange()
    win.Render()
    grab = vtk.vtkWindowToImageFilter()
    grab.SetInput(win)
    grab.Update()
    arr = ns.vtk_to_numpy(grab.GetOutput().GetPointData().GetScalars()).reshape(H, W, -1)[::-1, :, :3]
    big = Image.fromarray(np.ascontiguousarray(arr)).resize((1440, 810), Image.LANCZOS)
    big.save(out / f"{a.side} 1440.png")
    big.save(out / f"300tdi-engine-{a.side}-1440.webp", "WEBP", quality=86, method=6)
    big.resize((800, 450), Image.LANCZOS).save(out / f"300tdi-engine-{a.side}-800.webp", "WEBP", quality=86, method=6)
    print("written to", out)


if __name__ == "__main__":
    main()
