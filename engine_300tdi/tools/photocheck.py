"""Check the model against a photo by drawing the model through the photo's own camera.

    python tools/photocheck.py list
    python tools/photocheck.py fit <photo>                    work out where the camera stood, from the photo's known points
    python tools/photocheck.py overlay <photo> [options]      the model's part outlines over the photo, and a score per part
    python tools/photocheck.py locate <photoA> u,v <photoB> u,v   where two lines of sight cross: a point seen in two photos

A photo is "registered" once, in reference/photos/registry.json or in any file in reference/photos/registry.d/
(reference/ is never published; several people or sessions registering photos at once each keep their own file there,
and saving a photo's camera rewrites only the file that photo is in):

    "turbo going on": {
      "file": "turbo going on.webp",                 the photo, beside the registry
      "shows": "what it is a photo of, whose engine, what is missing or different from the model",
      "lens_mm": null,                               35 mm equivalent focal length if known; else the photo's own data, else 26
      "hide": ["inlet manifold"],                    parts of the model that are not in the photo (name prefixes; "=fan" = that name only)
      "differs": ["compressor housing"],             parts the photo shows as a different unit: drawn, but not judged
      "cover": true,                                 the engine wears the plastic engine top cover: draw it (otherwise left out)
      "points": [                                    points whose position the model already knows, picked in the photo
        {"name": "inlet port 2", "xyz": [136.75, 79.5, 574.0], "uv": [196.7, 338.3]},
        {"name": "nut", "xyz": [38.2, null, 606.6], "uv": [459, 291], "guess": 100, "sigma": 15}   null = not known: solved
      ]
    }

Coordinates are the model's own (mm, Z up from the print bed, as the STL files). Pixels are the photo's, from its top
left corner; pick them with photogrid.py.

fit     --lens-search tries 35 mm equivalent lenses from 16 to 70 mm and keeps the one that fits best; it says when the points
        cannot tell (all on one face). Photos sent through a chat lose their lens data, so most need it.
        Never assume the camera was level or square to the engine: hand-held photos are always tilted and twisted, so all six
        of the camera's position and direction numbers are solved. A pinhole camera, square pixels, the middle of the picture as the principal point, no lens distortion. With
        points on one flat face the focal length cannot be found from the photo, so it is taken from the lens data and the
        fit is repeated 15 % shorter and longer to show how much the answer depends on it. Each point is also left out in
        turn and predicted from the others: that error is the honest measure of the fit.
overlay Every part is drawn in its own flat colour through the fitted camera, so the picture says which part each pixel
        belongs to. Along a part's outline the photo's colour just inside is compared with its colour just outside
        (--tol mm either side, smoothed so that rough casting and gasket texture average out): a real boundary shows a
        step there. The outline is then slid about (--search mm) and the step measured at every position. A part that is
        really in the photo gives one sharp peak: within --near mm of zero it is "on"; elsewhere it is "shifted" by that
        much (right and down in the photo, in mm at the part's distance); no sharp peak, or one at the edge of the search,
        means the photo cannot tell (hidden, a different part, the wrong shape, or no contrast with what is behind it).
        Plain edge detection was tried first and could not tell a match from chance on rough castings.
        The picture is the real result; the numbers say where to look.
locate  Both photos must show the same object (the same engine, nothing moved), and both must be fitted.
        Simulated with picks good to 3 px (2026-12-10): views 30 degrees apart and known points that are not all on one
        face give a position good to about 5 mm (9 in 10 within 10 mm), against 15 to 20 mm from one photo with the depth
        guessed 10 mm wrong. With every known point on one face, or views only 12 degrees apart, two photos gain little
        (10 to 15 mm). So: pick known points on at least two faces, and photos well apart.
"""
import argparse
import datetime
import json
import math
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ENGINE = HERE.parent
sys.path.insert(0, str(HERE))
from phototrace import Camera, _rot, look_at  # noqa: E402

PHOTOS = ENGINE / "reference" / "photos"
REGISTRY = PHOTOS / "registry.json"
DEFAULT_LENS = 26.0          # a phone's main camera, 35 mm equivalent


REGISTRY_DIR = PHOTOS / "registry.d"


def _registry_files():
    return ([REGISTRY] if REGISTRY.is_file() else []) + sorted(REGISTRY_DIR.glob("*.json"))


def registry():
    """Every registered photo, from registry.json and registry.d/*.json; each entry remembers its file (key '_file')."""
    reg = {}
    for f in _registry_files():
        for key, e in json.loads(f.read_text(encoding="utf-8")).items():
            if key in reg:
                sys.exit(f"photo '{key}' is registered twice: in {reg[key]['_file']} and in {f}")
            e["_file"] = str(f)
            reg[key] = e
    return reg


def save(reg, key):
    """Write one photo's entry back into its own file, re-reading that file first so other entries in it are kept as they are now."""
    e = dict(reg[key])
    path = pathlib.Path(e.pop("_file", REGISTRY))
    path.parent.mkdir(parents=True, exist_ok=True)
    held = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    held[key] = e
    path.write_text(json.dumps(held, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def entry(reg, key):
    if key not in reg:
        sys.exit(f"no photo called '{key}' in {REGISTRY} or {REGISTRY_DIR}; there are: {', '.join(reg) or 'none'}")
    return reg[key]


def load_photo(e):
    from PIL import Image
    return Image.open(PHOTOS / e["file"])


def lens(e, im):
    """35 mm equivalent focal length and where it came from."""
    if e.get("lens_mm"):
        return float(e["lens_mm"]), "given in the registry"
    try:
        f35 = im.getexif().get_ifd(0x8769).get(41989)
        if f35:
            return float(f35), "the photo's own data"
    except Exception:                                   # noqa: BLE001
        pass
    return DEFAULT_LENS, "assumed (a phone's main camera): the photo carries no lens data"


def camera_of(e):
    if "camera" not in e:
        sys.exit("this photo has no camera yet: run 'fit' first")
    return Camera(e["camera"]["p"], tuple(e["camera"]["size"]))


# ---------------------------------------------------------------------------------------------- fit
def _fit(points, size, f, runner_up=False):
    """Camera with focal length f (pixels) through the points; a null coordinate is solved with its guess as a prior.
    Points on one flat face fit two mirror-image camera positions almost equally well, and a search started in the wrong
    place stays there: so the search starts from every side of the points and the best answer wins."""
    from scipy.optimize import least_squares
    full = np.array([p["xyz"] for p in points if None not in p["xyz"]], float)
    if len(full) < 4:
        raise RuntimeError("at least four fully known points are needed")
    loose = [(i, p["xyz"].index(None)) for i, p in enumerate(points) if None in p["xyz"]]
    uv = np.array([p["uv"] for p in points], float)
    guess = [points[i].get("guess", 0.0) for i, _ in loose]

    def place(extra):
        xyz = [list(p["xyz"]) for p in points]
        for (i, axis), v in zip(loose, extra):
            xyz[i][axis] = v
        return np.array(xyz, float)

    def res(q):
        r = (Camera(np.append(q[:6], f), size).project(place(q[6:])) - uv).ravel()
        prior = [(q[6 + k] - g) / points[i].get("sigma", 20.0) for k, ((i, _), g) in enumerate(zip(loose, guess))]
        return np.append(r, prior)

    centre, spread = full.mean(axis=0), float(np.linalg.norm(full.max(axis=0) - full.min(axis=0)))
    found = []
    for az in np.radians(np.arange(0, 360, 30)):
        for el in np.radians((-50, -15, 15, 50)):
            way = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
            for dist in (1.2, 3.0):
                q0 = np.append(look_at(centre + way * dist * spread * f / max(size), centre, 0.0, f, size).p[:6], guess)
                try:
                    r = least_squares(res, q0, method="lm", max_nfev=3000)
                except Exception:                           # noqa: BLE001
                    continue
                cam = Camera(np.append(r.x[:6], f), size)
                if ((_rot(cam.p[:3]) @ place(r.x[6:]).T).T + cam.p[3:6])[:, 2].min() <= 0:      # every point in front of the camera
                    continue
                found.append((float(r.cost), cam, r))
    if not found:
        raise RuntimeError("no camera fits these points")
    found.sort(key=lambda c: c[0])
    cost, cam, r = found[0]
    n = 2 * len(points)
    out = (cam, float(np.sqrt(np.mean(r.fun[:n] ** 2))), r.fun[:n].reshape(-1, 2), list(r.x[6:]), loose)
    if not runner_up:
        return out
    other = next(((float(np.sqrt(np.mean(c[2].fun[:n] ** 2))), c[1].position()) for c in found[1:]
                  if np.linalg.norm(c[1].position() - cam.position()) > 0.15 * np.linalg.norm(cam.position() - centre)), None)
    return out + (other,)


def cmd_fit(args):
    reg = registry()
    e = entry(reg, args.photo)
    im = load_photo(e)
    size = im.size
    f35, why = lens(e, im)
    if args.lens:
        f35, why = args.lens, "given on the command line"
    to_px = math.hypot(*size) / 43.27
    if args.lens_search:
        # the lens that fits the points best; only meaningful when the known points stand off one flat face
        curve = []
        for k in np.arange(16.0, 72.0, 2.0):
            try:
                curve.append((_fit(e["points"], size, k * to_px)[1], float(k)))
            except Exception:                           # noqa: BLE001
                pass
        if not curve:
            sys.exit("no camera fits these points at any lens")
        best = min(curve)
        print("lens search, rms px by 35 mm equivalent lens: " + ", ".join(f"{k:.0f}: {r:.1f}" for r, k in curve))
        spread = sorted(r for r, _ in curve)
        if spread[min(4, len(spread) - 1)] - best[0] < 0.5:
            print("CAUTION: the fit hardly changes with the lens: the points cannot settle it; the lens found is a guess")
        f35, why = best[1], f"searched: {best[1]:.0f} mm fits best ({best[0]:.1f} px rms)"
    f = f35 * to_px
    pts = e["points"]
    cam, rms, resid, extra, loose, other = _fit(pts, size, f, runner_up=True)
    eye = cam.position()
    look = cam.ray((size[0] / 2, size[1] / 2))[1]
    look /= np.linalg.norm(look)
    print(f"{args.photo}: {size[0]} x {size[1]}, lens {f35:.0f} mm equivalent ({why}) = {f:.0f} px")
    print(f"camera at X {eye[0]:.0f}  Y {eye[1]:.0f}  Z {eye[2]:.0f}, looking along ({look[0]:+.2f}, {look[1]:+.2f}, {look[2]:+.2f}): "
          f"{math.degrees(math.asin(-look[2])):.0f} degrees below level")
    print(f"fit: {rms:.1f} px rms over {len(pts)} points")
    for p, d in zip(pts, resid):
        print(f"   {p['name'][:38]:38s} off by {math.hypot(*d):5.1f} px")
    for (i, axis), v in zip(loose, extra):
        print(f"   solved: {pts[i]['name']} {'XYZ'[axis]} = {v:.1f}")
    if other and other[0] < 2.5 * rms + 2.0:
        print(f"CAUTION: a second, different camera position fits nearly as well ({other[0]:.1f} px rms, at X {other[1][0]:.0f} Y {other[1][1]:.0f} Z {other[1][2]:.0f}).\n"
              "         Check the outline picture, and add known points off the flat face to settle it.")
    known = np.array([p["xyz"] for p in pts if None not in p["xyz"]], float)
    off_plane = float(np.linalg.svd(known - known.mean(axis=0), compute_uv=False)[-1] / math.sqrt(len(known)))
    if off_plane < 5.0:
        print("CAUTION: the fully known points all lie on one flat face. The camera's distance and the lens then trade off against each other;\n"
              "         two or three known points that stand off that face (30 mm or more) roughly halve the error of anything measured.")
    # each point left out in turn and predicted from the others
    worst = []
    full = [i for i, p in enumerate(pts) if None not in p["xyz"]]
    if len(full) >= 5:
        for i in full:
            try:
                c2 = _fit([p for k, p in enumerate(pts) if k != i], size, f)[0]
                worst.append((float(np.linalg.norm(c2.project(np.array([pts[i]["xyz"]], float))[0] - np.array(pts[i]["uv"]))), pts[i]["name"]))
            except Exception:                           # noqa: BLE001
                pass
        if worst:
            print("left out and predicted from the others: " + ", ".join(f"{n} {d:.0f} px" for d, n in sorted(worst, reverse=True)[:4])
                  + f" (worst of {len(worst)})")
    # how much the answer depends on the focal length
    for k in (0.85, 1.2):
        try:
            c2, r2 = _fit(pts, size, f * k)[:2]
            e2 = c2.position()
            print(f"   with a lens of {f35 * k:.0f} mm: {r2:.1f} px rms, camera at X {e2[0]:.0f} Y {e2[1]:.0f} Z {e2[2]:.0f}")
        except Exception:                               # noqa: BLE001
            pass
    e["camera"] = {"p": [float(v) for v in cam.p], "size": list(size), "rms_px": round(rms, 2), "lens_mm": f35, "lens_from": why,
                   "leave_one_out_px": round(max(worst)[0], 1) if worst else None, "fitted": datetime.date.today().isoformat()}
    save(reg, args.photo)


# ---------------------------------------------------------------------------------------------- overlay
def newest_folders(pinned):
    """The newest finished version folder of every section, or the pinned one ('09 manifolds/v5')."""
    pins = {pathlib.PurePosixPath(p.replace("\\", "/")).parts[0]: p for p in pinned}
    out = []
    for sec in sorted(d for d in ENGINE.iterdir() if d.is_dir() and d.name[:2].isdigit()):
        if sec.name in pins:
            out.append(ENGINE / pins[sec.name])
            continue
        done = [v for v in sec.iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
        if done:
            out.append(max(done, key=lambda v: int(v.name[1:])))
    return out


def hidden(stem, hide):
    """A part is left out if its name starts with one of `hide`, or equals one written with a leading '=' ('=fan')."""
    pre = tuple(h for h in hide if not h.startswith("="))
    return bool(pre and stem.startswith(pre)) or ("=" + stem) in hide


def colours(folder):
    cols = {}
    for fs in folder.glob("*.fsass"):
        try:
            for row in json.loads(fs.read_text(encoding="utf-8")).get("parts", []):
                cols[pathlib.PurePosixPath(row["path"]).stem] = row.get("color", "#9aa0a6")
        except Exception:                               # noqa: BLE001
            pass
    return cols


def render(cam, parts, cols):
    """(ids, depth in mm, shaded picture) of the parts as the camera sees them. ids: 0 = nothing, k = parts[k - 1]."""
    import vtk
    from vtk.util.numpy_support import vtk_to_numpy
    W, H = cam.size
    near, far = 20.0, 6000.0
    ren = vtk.vtkRenderer()
    ren.UseFXAAOff()
    win = vtk.vtkRenderWindow()
    win.SetOffScreenRendering(1)
    win.SetMultiSamples(0)
    win.SetSize(W, H)
    win.AddRenderer(ren)
    actors = []
    for p in parts:
        rd = vtk.vtkSTLReader()
        rd.SetFileName(str(p))
        nm = vtk.vtkPolyDataNormals()
        nm.SetInputConnection(rd.GetOutputPort())
        nm.SetFeatureAngle(35.0)
        mp = vtk.vtkPolyDataMapper()
        mp.SetInputConnection(nm.GetOutputPort())
        ac = vtk.vtkActor()
        ac.SetMapper(mp)
        ren.AddActor(ac)
        actors.append(ac)
    R, eye = _rot(cam.p[:3]), cam.position()
    vc = ren.GetActiveCamera()
    vc.SetPosition(*eye)
    vc.SetFocalPoint(*(eye + R.T @ np.array([0.0, 0.0, 1.0]) * 400.0))
    vc.SetViewUp(*(-(R.T @ np.array([0.0, 1.0, 0.0]))))
    vc.SetViewAngle(math.degrees(2 * math.atan(H / 2 / cam.f)))
    vc.SetClippingRange(near, far)

    def grab(zbuf=False):
        w2i = vtk.vtkWindowToImageFilter()
        w2i.SetInput(win)
        (w2i.SetInputBufferTypeToZBuffer if zbuf else w2i.SetInputBufferTypeToRGB)()
        w2i.ReadFrontBufferOff()
        w2i.Update()
        return vtk_to_numpy(w2i.GetOutput().GetPointData().GetScalars()).reshape(H, W, -1)[::-1]

    ren.SetBackground(1, 1, 1)
    for ac, p in zip(actors, parts):
        h = cols.get(p.stem, "#9aa0a6").lstrip("#")
        pr = ac.GetProperty()
        pr.SetColor(*(int(h[k:k + 2], 16) / 255 for k in (0, 2, 4)))
        pr.SetAmbient(0.35)
        pr.SetDiffuse(0.7)
        pr.SetSpecular(0.15)
    win.Render()
    shaded = grab().copy()
    ren.SetBackground(0, 0, 0)
    for k, ac in enumerate(actors, 1):
        pr = ac.GetProperty()
        pr.LightingOff()
        pr.SetAmbient(0.0)                       # unlit colour = ambient + diffuse: these must add up to exactly the id's colour
        pr.SetDiffuse(1.0)
        pr.SetSpecular(0.0)
        pr.SetColor((k & 255) / 255, ((k >> 8) & 255) / 255, ((k >> 16) & 255) / 255)
    win.Render()
    rgb = grab().astype(np.int64)
    ids = rgb[..., 0] + 256 * rgb[..., 1] + 65536 * rgb[..., 2]
    z = grab(True)[..., 0].astype(float)
    depth = 2 * near * far / (far + near - (2 * z - 1) * (far - near))
    return ids, depth, shaded


COLOURS = {"on": (0, 150, 0), "shifted": (215, 0, 0), "no clear match": (235, 140, 0), "differs in this photo": (70, 100, 215)}
KEY = {"on": "outline found where the model draws it", "shifted": "outline found, but moved", "no clear match": "the photo cannot tell",
       "differs in this photo": "known to be a different part in this photo"}


def cmd_overlay(args):
    import cv2
    from PIL import Image
    reg = registry()
    e = entry(reg, args.photo)
    cam = camera_of(e)
    W, H = cam.size
    photo = np.array(load_photo(e).convert("RGB"))
    hide = tuple(e.get("hide", [])) + tuple(args.hide or ())
    if not e.get("cover"):                      # the plastic engine top cover is drawn only over photos marked "cover": true
        hide += ("engine top cover",)
    differs = tuple(e.get("differs", []))
    folders = [ENGINE / f for f in args.folder] if args.folder else newest_folders(args.use or [])
    parts, cols = [], {}
    for fo in folders:
        cols.update(colours(fo))
        parts += [p for p in sorted(fo.glob("*.stl")) if not hidden(p.stem, hide)]
    print("model: " + ", ".join(str(f.relative_to(ENGINE)).replace("\\", "/") for f in folders) + f" ({len(parts)} parts)")
    ids, depth, shaded = render(cam, parts, cols)
    lab = cv2.cvtColor(photo, cv2.COLOR_RGB2LAB).astype(np.float32)
    blurred = {}

    def colour(px, py, s):
        if s not in blurred:
            blurred[s] = cv2.GaussianBlur(lab, (0, 0), s)
        return blurred[s][np.clip(np.round(py).astype(int), 0, H - 1), np.clip(np.round(px).astype(int), 0, W - 1)]

    pad = np.pad(ids, 1, mode="edge")
    mid = pad[1:-1, 1:-1]
    boundary = (mid != pad[:-2, 1:-1]) | (mid != pad[2:, 1:-1]) | (mid != pad[1:-1, :-2]) | (mid != pad[1:-1, 2:])
    over = (0.5 * photo + 0.5 * 255).astype(np.uint8)
    rows = []
    for k in np.unique(ids[boundary]):
        if k == 0:
            continue
        ys, xs = np.nonzero(boundary & (ids == k))
        if len(ys) < args.min_outline:
            continue
        # the outline's normal at each of its pixels: the gradient of the part's own blurred mask
        y0, y1, x0, x1 = max(ys.min() - 8, 0), min(ys.max() + 9, H), max(xs.min() - 8, 0), min(xs.max() + 9, W)
        m = cv2.GaussianBlur((ids[y0:y1, x0:x1] == k).astype(np.float32), (0, 0), 2.0)
        gx, gy = cv2.Sobel(m, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(m, cv2.CV_32F, 0, 1, ksize=3)
        nx, ny = gx[ys - y0, xs - x0], gy[ys - y0, xs - x0]
        nn = np.hypot(nx, ny) + 1e-6
        nx, ny = nx / nn, ny / nn
        scale = cam.f / float(np.median(depth[ys, xs]))                   # pixels per mm at this part
        w = max(3.0, args.tol * scale)                                    # compare the photo this far either side of the outline
        s = round(max(1.5, 0.5 * args.tol * scale), 1)                    # smoothed over about half that: surface texture averages out
        # slide the outline about (+/- --search mm) and take the colour step across it at every position
        reach, step = max(4, int(round(args.search * scale))), max(1, int(round(0.5 * scale)))
        sh = np.arange(-reach, reach + 1, step)
        dxs, dys = (g.ravel() for g in np.meshgrid(sh, sh))
        X, Y = xs[None, :] + dxs[:, None], ys[None, :] + dys[:, None]
        stepc = np.linalg.norm(colour(X + w * nx[None, :], Y + w * ny[None, :], s) - colour(X - w * nx[None, :], Y - w * ny[None, :], s), axis=2)
        score = np.median(stepc, axis=1)
        zero, best = int(np.argmin(np.abs(dxs) + np.abs(dys))), int(np.argmax(score))
        usual = float(np.median(score))
        peak = (float(score[best]) - usual) / (1.4826 * float(np.median(np.abs(score - usual))) + 0.3)
        off_mm = (float(dxs[best]) / scale, float(dys[best]) / scale)
        moved = math.hypot(*off_mm)
        at_limit = max(abs(int(dxs[best])), abs(int(dys[best]))) >= reach - step
        clear = peak >= args.peak and not at_limit
        verdict = "on" if clear and moved <= args.near else "shifted" if clear else "no clear match"
        if differs and parts[k - 1].stem.startswith(differs):
            verdict = "differs in this photo"
        rows.append({"part": parts[k - 1].stem, "outline_px": int(len(ys)), "step_in_place": round(float(score[zero]), 1), "step_usual": round(usual, 1),
                     "step_best": round(float(score[best]), 1), "peak": round(peak, 1), "shift_px": [int(dxs[best]), int(dys[best])],
                     "shift_mm": [round(v, 1) for v in off_mm], "px_per_mm": round(scale, 2), "verdict": verdict})
        col = COLOURS[verdict]
        for dy, dx in ((0, 0), (0, 1), (1, 0)):
            over[np.clip(ys + dy, 0, H - 1), np.clip(xs + dx, 0, W - 1)] = col
    for i, (name, c) in enumerate(COLOURS.items()):                      # the key, bottom left
        y = H - 14 - 22 * (len(COLOURS) - 1 - i)
        cv2.rectangle(over, (8, y - 13), (int(190 + 7.6 * len(KEY[name])), y + 6), (255, 255, 255), -1)
        cv2.line(over, (14, y - 4), (44, y - 4), c, 3)
        cv2.putText(over, KEY[name], (52, y), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (30, 30, 30), 1, cv2.LINE_AA)
    out = PHOTOS / "checks"
    out.mkdir(parents=True, exist_ok=True)
    stem = args.photo + (f" {args.tag}" if args.tag else "")
    Image.fromarray(over).save(out / f"{stem} outlines.png")
    Image.fromarray(np.hstack([photo, np.ascontiguousarray(shaded)])).save(out / f"{stem} photo and model.png")
    rows.sort(key=lambda r: -r["outline_px"])
    (out / f"{stem} report.json").write_text(json.dumps({"photo": args.photo, "folders": [str(f.relative_to(ENGINE)) for f in folders],
                                                         "tolerance_mm": args.tol, "parts": rows}, indent=1), encoding="utf-8")
    n = {v: sum(r["verdict"] == v for r in rows) for v in COLOURS}
    print(f"{len(rows)} parts show at least {args.min_outline} px of outline: {n['on']} on (within {args.near} mm), {n['shifted']} shifted, "
          f"{n['no clear match']} with no clear match, {n['differs in this photo']} known to differ in this photo (searched +/- {args.search} mm)")
    print(f"{'part':34s} {'outline':>7s} {'in place':>8s} {'usual':>6s} {'best':>6s} {'peak':>5s} {'best shift, mm':>15s}  verdict")
    for r in rows[:args.rows]:
        print(f"{r['part'][:34]:34s} {r['outline_px']:7d} {r['step_in_place']:8.1f} {r['step_usual']:6.1f} {r['step_best']:6.1f} {r['peak']:5.1f} "
              f"{r['shift_mm'][0]:+7.1f},{r['shift_mm'][1]:+6.1f}  {r['verdict']}")
    print(out / f"{stem} outlines.png")
    print(out / f"{stem} photo and model.png")


# ---------------------------------------------------------------------------------------------- locate
def cross(cam_a, uv_a, cam_b, uv_b):
    """Where the lines of sight through pixel uv_a of one camera and uv_b of another pass closest:
    (the point midway, how far apart the lines pass in mm, the angle between them in degrees)."""
    (oa, da), (ob, db) = cam_a.ray(uv_a), cam_b.ray(uv_b)
    da, db = da / np.linalg.norm(da), db / np.linalg.norm(db)
    w = oa - ob
    b, d, e_ = float(da @ db), float(da @ w), float(db @ w)
    den = 1.0 - b * b
    if den < 1e-9:
        raise ValueError("the two lines of sight are parallel: the photos were taken from the same place")
    s, u = (b * e_ - d) / den, (e_ - b * d) / den
    pa, pb = oa + s * da, ob + u * db
    return (pa + pb) / 2, float(np.linalg.norm(pa - pb)), math.degrees(math.acos(max(-1.0, min(1.0, b))))


def cmd_locate(args):
    reg = registry()
    ca, cb = camera_of(entry(reg, args.photo)), camera_of(entry(reg, args.photo_b))
    try:
        mid, gap, angle = cross(ca, tuple(map(float, args.uv.split(","))), cb, tuple(map(float, args.uv_b.split(","))))
    except ValueError as err:
        sys.exit(str(err))
    print(f"X {mid[0]:.1f}  Y {mid[1]:.1f}  Z {mid[2]:.1f}   (the two lines of sight pass {gap:.1f} mm apart, {angle:.0f} degrees between them)")
    if angle < 8:
        print("under 8 degrees between the views: the distance from the cameras is poorly fixed")


def cmd_list(_):
    reg = registry()
    for key, e in reg.items():
        c = e.get("camera")
        print(f"{key}: {e.get('file')}; {len(e.get('points', []))} points; "
              + (f"camera fitted {c['fitted']}, {c['rms_px']} px rms, lens {c['lens_mm']:.0f} mm ({c['lens_from']})" if c else "no camera yet"))
        if e.get("shows"):
            print(f"   {e['shows']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list").set_defaults(go=cmd_list)
    p = sub.add_parser("fit")
    p.add_argument("photo")
    p.add_argument("--lens", type=float, help="35 mm equivalent focal length, overriding the photo's data")
    p.add_argument("--lens-search", action="store_true", help="try lenses from 16 to 70 mm and keep the best fit (needs known points off one flat face)")
    p.set_defaults(go=cmd_fit)
    p = sub.add_parser("overlay")
    p.add_argument("photo")
    p.add_argument("--use", action="append", help="pin a section's version, e.g. '09 manifolds/v5' (default: newest finished)")
    p.add_argument("--folder", action="append", help="draw only these folders (relative to the engine folder)")
    p.add_argument("--hide", action="append", help="leave out parts whose name starts with this")
    p.add_argument("--tol", type=float, default=1.5, help="the photo is compared this far either side of an outline, mm at the part (default 1.5)")
    p.add_argument("--near", type=float, default=3.0, help="a part whose best position is within this of where it is drawn is on, mm (default 3)")
    p.add_argument("--search", type=float, default=10.0, help="how far to slide each outline looking for its match, mm (default 10)")
    p.add_argument("--peak", type=float, default=4.0, help="how far the best position must stand above the rest to count (default 4)")
    p.add_argument("--min-outline", type=int, default=300, help="ignore parts showing less outline than this, px (small parts give false matches)")
    p.add_argument("--rows", type=int, default=30)
    p.add_argument("--tag", default="", help="added to the output file names")
    p.set_defaults(go=cmd_overlay)
    p = sub.add_parser("locate")
    p.add_argument("photo")
    p.add_argument("uv")
    p.add_argument("photo_b")
    p.add_argument("uv_b")
    p.set_defaults(go=cmd_locate)
    args = ap.parse_args()
    args.go(args)


if __name__ == "__main__":
    main()
