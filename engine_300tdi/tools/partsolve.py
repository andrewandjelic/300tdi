"""Measure a part from several photos of it, and draw the model's part through the same cameras.

    python tools/partsolve.py solve   picks.json                      cameras + measured points (written to picks.solved.json)
    python tools/partsolve.py compare picks.json out.png a.stl b.stl  each photo beside the model, same camera
    python tools/partsolve.py on      picks.json photo.jpg axis value u v [u v ...]   where pixels fall on the plane X, Y or Z = value
    python tools/partsolve.py views   out.png a.stl b.stl ...         six views of the model's part (no photos needed)
    python tools/partsolve.py grid    photo.jpg x0 y0 x1 y1 step out.png   an enlarged crop with a labelled pixel grid, for picking points

picks.json: {"folder": "reference/photos/bare parts/sump",             relative to engine_300tdi
             "points": {"hole 1": [X, Y, Z, sigma], ...},               the model's place in mm and how far it may be off:
                                                                        0.3 = known (scale and frame hang on these), 20 = unknown, to be measured;
                                                                        or [X, Y, Z, sx, sy, sz] with one sigma per axis
             "photos": {"02.jpg": {"hole 1": [u, v], ...}, ...},        pixel positions, 6 or more per photo, not all in one plane if possible
             "mirrored": ["06.jpg"]}                                    photos the seller flipped (picks are in the flipped-back picture)
Z in here is the model's own Z (crank axis at 250). A point seen in only one photo is not measured, only carried along.
Read the result with the "off" column: pixels per 1000 of picture width. 1 to 3 is good, over 6 is a wrong pick or a wrong pattern.
"""
import json
import math
import pathlib
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageOps
from scipy.optimize import least_squares

E = pathlib.Path(__file__).resolve().parent.parent


def photo(d, name):
    im = Image.open(E / d["folder"] / name).convert("RGB")
    return ImageOps.mirror(im) if name in d.get("mirrored", []) else im


def project(c, X, size):
    q = (cv2.Rodrigues(c[:3])[0] @ np.atleast_2d(X).T).T + c[3:6]
    f = np.exp(c[6])
    return np.c_[f * q[:, 0] / q[:, 2] + size[0] / 2, f * q[:, 1] / q[:, 2] + size[1] / 2]


def alone(uv, X, size):
    best = None
    w = max(size)
    for f in (0.9, 1.5, 2.5, 4.0, 7.0):
        K = np.array([[f * w, 0, size[0] / 2], [0, f * w, size[1] / 2], [0, 0, 1.0]])
        starts = []
        for flag in (cv2.SOLVEPNP_SQPNP, cv2.SOLVEPNP_EPNP, cv2.SOLVEPNP_ITERATIVE):
            try:
                n, rs, ts, _ = cv2.solvePnPGeneric(X, uv, K, None, flags=flag)
                starts += list(zip(rs, ts))
            except cv2.error:
                pass
        for r, t in starts:
            if float(t.ravel()[2]) <= 0:
                continue
            fun = lambda c: np.r_[(project(c, X, size) - uv).ravel() * 1000 / w, 2 * (c[6] - math.log(2.0 * w))]
            s = least_squares(fun, np.r_[r.ravel(), t.ravel(), math.log(f * w)], loss="soft_l1", f_scale=4, x_scale="jac", max_nfev=400)
            depth = ((cv2.Rodrigues(s.x[:3])[0] @ X.T).T + s.x[3:6])[:, 2]
            if depth.min() > 0 and (best is None or s.cost < best.cost):
                best = s
    if best is None:
        raise SystemExit("no camera found: check the picks (or the photo is mirrored)")
    return best.x, best.cost


def solve(path):
    d = json.loads(path.read_text(encoding="utf-8"))
    names = list(d["points"])
    P0 = np.array([d["points"][n][:3] for n in names], float)
    S = np.array([(d["points"][n][3:6] if len(d["points"][n]) >= 6 else [d["points"][n][3]] * 3) for n in names], float)
    idx = {n: i for i, n in enumerate(names)}
    ph = {k: v for k, v in d["photos"].items() if v}
    size = {k: photo(d, k).size for k in ph}
    cams = {}
    for k, v in ph.items():
        use = [n for n in v if S[idx[n]].max() < 12] or list(v)
        use = use if len(use) >= 6 else list(v)
        cams[k], cost = alone(np.array([v[n] for n in use], float), P0[[idx[n] for n in use]], size[k])
        print(f"{k}: alone, cost {cost:.0f}, focal length {math.exp(cams[k][6]) / max(size[k]):.2f} of the picture's width")
    ks = list(ph)
    nc = 7 * len(ks)

    def res(x):
        P = P0 + x[nc:].reshape(-1, 3) * S
        r = [((project(x[7 * i:7 * i + 7], P[[idx[n] for n in ph[k]]], size[k]) - np.array(list(ph[k].values()), float)) * 1000 / max(size[k])).ravel() / 2 for i, k in enumerate(ks)]
        return np.r_[np.concatenate(r), x[nc:]]
    s = least_squares(res, np.r_[np.concatenate([cams[k] for k in ks]), np.zeros(3 * len(names))], loss="soft_l1", f_scale=2, x_scale="jac", max_nfev=600)
    P = P0 + s.x[nc:].reshape(-1, 3) * S
    print("\npoint                        photos   measured X, Y, Z             moved from the model       off (px per 1000)")
    off = {}
    for i, k in enumerate(ks):
        for n, q, u in zip(ph[k], project(s.x[7 * i:7 * i + 7], P[[idx[n] for n in ph[k]]], size[k]), ph[k].values()):
            off.setdefault(n, []).append(float(np.hypot(*(q - np.array(u)))) * 1000 / max(size[k]))
    for n in names:
        i = idx[n]
        o = off.get(n, [])
        print(f"{n:28s} {len(o):3d}   " + " ".join(f"{a:8.1f}" for a in P[i]) + "   " + " ".join(f"{a:+7.1f}" for a in P[i] - P0[i]) + "    " + " ".join(f"{a:.1f}" for a in o))
    out = path.with_suffix(".solved.json")
    out.write_text(json.dumps({"cameras": {k: s.x[7 * i:7 * i + 7].tolist() for i, k in enumerate(ks)}, "points": {n: P[idx[n]].round(2).tolist() for n in names}}, indent=1))
    print("\nwritten:", out)


def cameras(path):
    d = json.loads(path.read_text(encoding="utf-8"))
    return d, {k: np.array(v) for k, v in json.loads(path.with_suffix(".solved.json").read_text())["cameras"].items()}


def on(path, name, axis, value, uv):
    d, cams = cameras(path)
    c, (w, h), a = cams[name], photo(d, name).size, "XYZ".index(axis)
    R = cv2.Rodrigues(c[:3])[0]
    o = -R.T @ c[3:6]
    for u, v in uv:
        r = R.T @ np.array([(u - w / 2) / math.exp(c[6]), (v - h / 2) / math.exp(c[6]), 1.0])
        print((u, v), "->", (o + r * (value - o[a]) / r[a]).round(1).tolist())


def scene(stls, w, h):
    import vtk
    ren, win = vtk.vtkRenderer(), vtk.vtkRenderWindow()
    ren.SetBackground(1, 1, 1)
    win.SetOffScreenRendering(1)
    win.SetMultiSamples(8)
    win.SetSize(w, h)
    win.AddRenderer(ren)
    B = []
    for f in map(pathlib.Path, stls):
        cols = {}
        for a in f.parent.glob("*.fsass"):
            cols = {pathlib.PurePosixPath(p["path"]).stem: p["color"] for p in json.loads(a.read_text(encoding="utf-8"))["parts"]}
        c = cols.get(f.stem, "#aeb3b9").lstrip("#")
        r, n, m, a = vtk.vtkSTLReader(), vtk.vtkPolyDataNormals(), vtk.vtkPolyDataMapper(), vtk.vtkActor()
        r.SetFileName(str(f))
        n.SetInputConnection(r.GetOutputPort())
        n.SetFeatureAngle(32)
        m.SetInputConnection(n.GetOutputPort())
        m.ScalarVisibilityOff()
        a.SetMapper(m)
        q = a.GetProperty()
        q.SetColor(*(max(0.16, int(c[i:i + 2], 16) / 255) for i in (0, 2, 4)))
        q.SetAmbient(0.2)
        q.SetDiffuse(0.75)
        q.SetSpecular(0.2)
        ren.AddActor(a)
        B.append(a.GetBounds())
    B = np.array(B)
    lo, hi = B[:, ::2].min(0), B[:, 1::2].max(0)
    R = float(np.linalg.norm(hi - lo) / 2)
    ss = vtk.vtkSSAOPass()
    ss.SetRadius(R * 0.12)
    ss.SetBias(R * 0.004)
    ss.SetKernelSize(64)
    ss.BlurOn()
    ss.SetDelegatePass(vtk.vtkRenderStepsPass())
    ren.SetPass(ss)
    return ren, win, (lo + hi) / 2, R


def grab(win, w, h):
    import vtk
    from vtk.util.numpy_support import vtk_to_numpy
    g = vtk.vtkWindowToImageFilter()
    g.SetInput(win)
    g.ReadFrontBufferOff()
    g.Update()
    return Image.fromarray(vtk_to_numpy(g.GetOutput().GetPointData().GetScalars()).reshape(h, w, -1)[::-1].copy()).convert("RGB")


def compare(path, out, stls):
    d, cams = cameras(path)
    rows = []
    for k, c in cams.items():
        im = photo(d, k)
        z = min(1.0, 1400 / max(im.size))
        w, h = int(im.width * z), int(im.height * z)
        ren, win, _, _ = scene(stls, w, h)
        R = cv2.Rodrigues(c[:3])[0]
        e = -R.T @ c[3:6]
        cam = ren.GetActiveCamera()
        cam.SetPosition(*e)
        cam.SetFocalPoint(*(e + R.T @ [0, 0, 500.0]))
        cam.SetViewUp(*(-(R.T @ [0, 1.0, 0])))
        cam.SetViewAngle(2 * math.degrees(math.atan(im.height / 2 / math.exp(c[6]))))
        ren.ResetCameraClippingRange()
        win.Render()
        m = grab(win, w, h)
        a = np.array(m).min(2) < 250
        ys, xs = np.nonzero(a)
        pad = 60
        b = (max(0, xs.min() - pad), max(0, ys.min() - pad), min(w, xs.max() + pad), min(h, ys.max() + pad)) if len(xs) else (0, 0, w, h)
        s = 880 / (b[2] - b[0])
        sz = (880, int((b[3] - b[1]) * s))
        r = Image.new("RGB", (1770, sz[1]), "white")
        r.paste(im.resize((w, h), Image.LANCZOS).crop(b).resize(sz, Image.LANCZOS), (0, 0))
        r.paste(m.crop(b).resize(sz, Image.LANCZOS), (890, 0))
        rows.append(r)
    o = Image.new("RGB", (1770, sum(r.height + 8 for r in rows)), "white")
    y = 0
    for r in rows:
        o.paste(r, (0, y))
        y += r.height + 8
    if o.height > 2600:
        o = o.resize((int(o.width * 2600 / o.height), 2600), Image.LANCZOS)
    o.save(out)
    print("photo | model:", out, o.size)


def views(out, stls, w=460):
    ren, win, c, R = scene(stls, 2 * w, 2 * w)
    ims = []
    for v in ((1, -0.8, 0.7), (1, 0.8, 0.7), (-1, 0.8, 0.6), (-1, -0.8, 0.6), (0.15, 0.1, 1), (0.3, -0.4, -1)):
        v = np.array(v, float) / np.linalg.norm(v)
        cam = ren.GetActiveCamera()
        cam.SetFocalPoint(*c)
        cam.SetPosition(*(c + v * R * 5))
        cam.SetViewUp(*((0, 0, 1) if abs(v[2]) < 0.95 else (-1, 0, 0)))
        cam.SetViewAngle(math.degrees(2 * math.asin(1 / 5)) * 0.98)
        ren.ResetCameraClippingRange()
        win.Render()
        ims.append(grab(win, 2 * w, 2 * w).resize((w, w), Image.LANCZOS))
    s = Image.new("RGB", (3 * w, 2 * w), "white")
    for i, im in enumerate(ims):
        s.paste(im, ((i % 3) * w, (i // 3) * w))
    s.save(out)
    print("front-pump side, front-manifold side, rear-manifold side / rear-pump side, top, underneath:", out)


def grid(src, x0, y0, x1, y1, step, out):
    im = Image.open(src).convert("RGB").crop((x0, y0, x1, y1))
    z = 1500 / max(im.size)
    im = im.resize((int(im.width * z), int(im.height * z)), Image.LANCZOS)
    dr = ImageDraw.Draw(im)
    for x in range((x0 // step + 1) * step, x1, step):
        dr.line([((x - x0) * z, 0), ((x - x0) * z, im.height)], fill=(255, 255, 0))
        dr.text(((x - x0) * z + 2, 2), str(x), fill=(0, 200, 255))
    for y in range((y0 // step + 1) * step, y1, step):
        dr.line([(0, (y - y0) * z), (im.width, (y - y0) * z)], fill=(255, 255, 0))
        dr.text((2, (y - y0) * z + 2), str(y), fill=(0, 200, 255))
    im.save(out)
    print(out, im.size, "labels are the photo's own pixels")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("solve", "compare", "on", "views", "grid"):
        sys.exit(__doc__)
    if a[0] == "solve":
        solve(pathlib.Path(a[1]))
    elif a[0] == "compare":
        compare(pathlib.Path(a[1]), a[2], a[3:])
    elif a[0] == "on":
        n = [float(x) for x in a[5:]]
        on(pathlib.Path(a[1]), a[2], a[3], float(a[4]), list(zip(n[::2], n[1::2])))
    elif a[0] == "views":
        views(a[1], a[2:])
    else:
        grid(a[1], *[int(x) for x in a[2:7]], a[7])
