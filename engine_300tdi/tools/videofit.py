"""Line the model up with a COLMAP reconstruction of a walk-round video, then measure from it.

    python tools/videofit.py align   <work> <picks.json>             fit the reconstruction to the model on its sure points
    python tools/videofit.py measure <work> <picks.json>             where every picked point really is, in model mm
    python tools/videofit.py predict <work> <frame> [point names]    where known points should appear in a frame (for picking)
    python tools/videofit.py register <work> <key prefix> <frame>... add frames to photocheck's registry, model-aligned

<work> holds frames/ (the video frames COLMAP saw) and sparse/0/ (COLMAP's model as text). Make it with
photo-depth-tools/run/video_frames.py and run/colmap_video.sh.

picks.json lists points picked by eye in two or more frames, in the frame's own pixels (photogrid.py helps):

    {"rocker cover bolt 1": {"f01334.jpg": [1290, 1702], "f01439.jpg": [1410, 2730]},
     "pump front flange bolt": {"model": [270, -240, 420], "f02020.jpg": [..], "f02032.jpg": [..]}}

A name found in reference/photos/known_points.json takes its model position from there; "sure" and "fair" points are
the ones the fit uses ("fair" at half weight). Other points may carry their model position as "model" to be compared
with where the video puts them. Each point is triangulated from all its frames through COLMAP's cameras (lens
distortion removed), so each pick's miss in pixels is a check on the pick.

align   A similarity transform (turn, shift and scale: COLMAP has no units) from COLMAP's frame to the model's, fitted
        to the sure points with a robust loss. Each point is also left out in turn and predicted from the rest: that
        miss, in mm, is the honest measure of the fit. Written to <work>/align.json.
measure Every picked point in model mm, and its distance from the model's position where one is given (dx dy dz:
        + is further forward, further to the manifold side, higher).
register Writes undistorted, half-size copies of the frames into reference/photos/<key prefix>/ and registers each in
        reference/photos/registry.d/<key prefix>.json with its camera, so photocheck.py overlay draws the model over it.
"""
import argparse
import datetime
import json
import pathlib
import sys

import numpy as np
from scipy.optimize import least_squares

HERE = pathlib.Path(__file__).resolve().parent
ENGINE = HERE.parent
PHOTOS = ENGINE / "reference" / "photos"


# ---------------------------------------------------------------------------------------------- COLMAP text model
def qvec2rot(q):
    w, x, y, z = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                     [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
                     [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])


def load_model(work):
    m = pathlib.Path(work) / "sparse" / "0"
    cams = {}
    for ln in (m / "cameras.txt").read_text().splitlines():
        if ln and not ln.startswith("#"):
            s = ln.split()
            cams[int(s[0])] = {"model": s[1], "w": int(s[2]), "h": int(s[3]), "p": [float(v) for v in s[4:]]}
    imgs = {}
    lines = [ln for ln in (m / "images.txt").read_text().splitlines() if not ln.startswith("#")]
    for k in range(0, len(lines) - 1, 2):
        s = lines[k].split()
        if len(s) < 10:
            continue
        o = lines[k + 1].split()
        xy = np.array([[float(o[j]), float(o[j + 1])] for j in range(0, len(o), 3)]).reshape(-1, 2)
        ids = np.array([int(o[j + 2]) for j in range(0, len(o), 3)], int)
        imgs[s[9]] = {"id": int(s[0]), "R": qvec2rot([float(v) for v in s[1:5]]), "t": np.array([float(v) for v in s[5:8]]),
                      "cam": cams[int(s[8])], "xy": xy[ids >= 0], "pid": ids[ids >= 0]}
    pts = []
    pf = m / "points3D.txt"
    if pf.is_file():
        for ln in pf.read_text().splitlines():
            if ln and not ln.startswith("#"):
                s = ln.split()
                pts.append([float(s[0]), float(s[1]), float(s[2]), float(s[3]), float(s[7]), (len(s) - 8) // 2])
    pts = np.array(pts)
    global POINTS3D
    POINTS3D = {int(r[0]): r[1:4] for r in pts} if len(pts) else {}
    return imgs, pts


def intr(cam):
    """f, cx, cy, k1, k2 for the camera models a phone video uses."""
    p = cam["p"]
    if cam["model"] == "SIMPLE_RADIAL":
        return p[0], p[1], p[2], p[3], 0.0
    if cam["model"] == "RADIAL":
        return p[0], p[1], p[2], p[3], p[4]
    if cam["model"] in ("SIMPLE_PINHOLE",):
        return p[0], p[1], p[2], 0.0, 0.0
    sys.exit(f"camera model {cam['model']} not handled")


def undistort_px(cam, uv):
    """Normalised, distortion-free image coordinates of a pixel."""
    f, cx, cy, k1, k2 = intr(cam)
    d = np.array([(uv[0] - cx) / f, (uv[1] - cy) / f])
    u = d.copy()
    for _ in range(30):
        r2 = u @ u
        u = d / (1 + k1 * r2 + k2 * r2 * r2)
    return u


def project(img, X):
    f, cx, cy, k1, k2 = intr(img["cam"])
    c = img["R"] @ X + img["t"]
    u = c[:2] / c[2]
    r2 = u @ u
    u = u * (1 + k1 * r2 + k2 * r2 * r2)
    return np.array([f * u[0] + cx, f * u[1] + cy]), c[2]


def triangulate(imgs, obs):
    """Point seen at pixels obs {frame: (u, v)}: least squares on reprojection. Returns X and each frame's miss in px."""
    A = []
    for name, uv in obs.items():
        im = imgs[name]
        u = undistort_px(im["cam"], uv)
        P = np.hstack([im["R"], im["t"][:, None]])
        A.append(u[0] * P[2] - P[0])
        A.append(u[1] * P[2] - P[1])
    X = np.linalg.svd(np.array(A))[2][-1]
    X = X[:3] / X[3]
    res = lambda X: np.concatenate([project(imgs[n], X)[0] - np.asarray(uv) for n, uv in obs.items()])  # noqa: E731
    X = least_squares(res, X, loss="soft_l1", f_scale=3.0).x
    miss = {n: float(np.linalg.norm(project(imgs[n], X)[0] - np.asarray(uv))) for n, uv in obs.items()}
    return X, miss


POINTS3D = {}
SCALE_HINT = [1.0]           # mm per COLMAP unit once aligned, for messages


def from_one(imgs, name, uv, r=25.0):
    """A point seen in one frame only: its depth from the COLMAP points seen near it in that frame.
    Returns X, the spread of their depths (COLMAP units) and how many there were."""
    im = imgs[name]
    d = np.linalg.norm(im["xy"] - np.asarray(uv, float), axis=1)
    near = d < r
    if near.sum() < 3:
        near = np.argsort(d)[:5]
    P = np.array([POINTS3D[i] for i in im["pid"][near]])
    z = (im["R"] @ P.T).T[:, 2] + im["t"][2]
    zz = float(np.median(z))
    u = undistort_px(im["cam"], uv)
    Xc = np.array([u[0] * zz, u[1] * zz, zz])
    X = im["R"].T @ (Xc - im["t"])
    q = np.percentile(z, [25, 75])
    return X, float(q[1] - q[0]), int(np.size(z))


# ---------------------------------------------------------------------------------------------- similarity
def umeyama(A, B, w=None):
    """s, R, t with B ~ s R A + t (weighted)."""
    w = np.ones(len(A)) if w is None else np.asarray(w, float)
    w = w / w.sum()
    ma, mb = w @ A, w @ B
    A0, B0 = A - ma, B - mb
    C = (B0 * w[:, None]).T @ A0
    U, S, Vt = np.linalg.svd(C)
    D = np.diag([1, 1, np.sign(np.linalg.det(U @ Vt))])
    R = U @ D @ Vt
    va = (w * (A0 ** 2).sum(1)).sum()
    s = np.trace(np.diag(S) @ D) / va
    return s, R, mb - s * R @ ma


def robust_sim(A, B, w):
    s, R, t = umeyama(A, B, w)
    for _ in range(10):
        r = np.linalg.norm((s * (R @ A.T)).T + t - B, axis=1)
        sc = max(np.median(r), 1.0) * 1.5
        ww = w * np.where(r < sc, 1.0, sc / r)
        s, R, t = umeyama(A, B, ww)
    return s, R, t


def apply(T, X):
    return T["s"] * (np.asarray(T["R"]) @ np.asarray(X, float)) + np.asarray(T["t"])


# ---------------------------------------------------------------------------------------------- commands
def known():
    return {p["name"]: p for p in json.loads((PHOTOS / "known_points.json").read_text(encoding="utf-8"))}


def load_picks(path):
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))


def tri_all(imgs, picks):
    out = {}
    for name, obs in picks.items():
        o = {k: v for k, v in obs.items() if k.endswith(".jpg")}
        o = {k: v for k, v in o.items() if k in imgs}
        if not o:
            print(f"  {name}: not in a registered frame")
            continue
        if len(o) == 1:
            (fr, uv), = o.items()
            X, spread, n = from_one(imgs, fr, uv)
            miss = {fr: 0.0}
            print(f"  {name}: one frame, depth from {n} COLMAP points (spread {spread * SCALE_HINT[0]:.1f} mm)")
            out[name] = (X, miss)
            continue
        X, miss = triangulate(imgs, o)
        out[name] = (X, miss)
    return out


def cmd_align(a):
    imgs, _ = load_model(a.work)
    picks, kp = load_picks(a.picks), known()
    tri = tri_all(imgs, picks)
    names, A, B, W = [], [], [], []
    for n, (X, miss) in tri.items():
        kind = picks[n].get("kind") or (kp[n]["kind"] if n in kp else None)       # a pick may say "kind": "fair" itself
        ref = picks[n].get("model") or (kp[n]["xyz"] if n in kp else None)
        if kind in ("sure", "fair") and ref is not None:
            names.append(n)
            A.append(X)
            B.append(ref)
            W.append(1.0 if kind == "sure" else 0.5)
            kp.setdefault(n, {"kind": kind, "xyz": ref})
    A, B, W = np.array(A), np.array(B), np.array(W)
    if len(names) < 4:
        sys.exit(f"only {len(names)} sure points triangulated; need 4")
    s, R, t = robust_sim(A, B, W)
    T = {"s": float(s), "R": R.tolist(), "t": t.tolist()}
    print(f"{len(names)} points; scale {s:.3f} mm per COLMAP unit")
    print(f"{'point':28s} {'kind':5s} {'picks':>5s} {'worst px':>8s} {'fit mm':>7s} {'left out mm':>11s}")
    loo_all = []
    for i, n in enumerate(names):
        fit = np.linalg.norm(apply(T, A[i]) - B[i])
        keep = np.arange(len(names)) != i
        s2, R2, t2 = robust_sim(A[keep], B[keep], W[keep])
        loo = np.linalg.norm(s2 * R2 @ A[i] + t2 - B[i])
        loo_all.append(loo)
        miss = tri[n][1]
        print(f"{n:28s} {kp[n]['kind']:5s} {len(miss):5d} {max(miss.values()):8.1f} {fit:7.1f} {loo:11.1f}")
    print(f"left-out miss: median {np.median(loo_all):.1f} mm, worst {max(loo_all):.1f} mm")
    T["points"] = names
    T["left_out_median_mm"] = float(np.median(loo_all))
    T["fitted"] = datetime.date.today().isoformat()
    (pathlib.Path(a.work) / "align.json").write_text(json.dumps(T, indent=1))


def trusted_mesh(prefixes):
    """One mesh of every part, in the newest finished sections, whose name starts with one of the prefixes."""
    import trimesh
    sys.path.insert(0, str(HERE))
    from photocheck import newest_folders
    ms, names = [], []
    for folder in newest_folders([]):
        for f in sorted(folder.glob("*.stl")):
            if any(f.stem.startswith(pr) for pr in prefixes):
                ms.append(trimesh.load(f))
                names.append(f"{folder.parent.name}/{folder.name}/{f.stem}")
    return trimesh.util.concatenate(ms), names


def cmd_refine(a):
    """Pull COLMAP's points onto the model's sure surfaces (point-to-plane ICP with scale).

    The sure parts' surfaces are sampled once (about one point per mm^2, with normals) into a k-d tree; each round
    takes every COLMAP point's nearest sample, keeps those within the round's distance, and solves the small turn,
    shift and scale that best closes the gaps along the normals (Huber weights). The distance limit shrinks round by
    round so that points on hoses and brackets near the surfaces drop out."""
    import trimesh
    from scipy.spatial import cKDTree
    imgs, pts = load_model(a.work)
    T = load_align(a.work)
    mesh, names = trusted_mesh([s.strip() for s in a.parts.split(",")])
    n_s = int(min(2_000_000, mesh.area / a.spacing ** 2))
    S, fi = trimesh.sample.sample_surface(mesh, n_s, seed=1)
    N = mesh.face_normals[fi]
    tree = cKDTree(S)
    print(f"{len(names)} sure parts, {n_s} surface samples, {len(pts)} COLMAP points")
    good = (pts[:, 4] < a.max_err) & (pts[:, 5] >= 3)
    P = pts[good, 1:4]
    s, R, tt = T["s"], np.asarray(T["R"]), np.asarray(T["t"])
    import cv2
    for thr in a.steps:
        for _ in range(8):
            X = (s * (R @ P.T)).T + tt
            d, j = tree.query(X, distance_upper_bound=thr)
            sel = np.isfinite(d)
            Xs, Ss, Ns = X[sel], S[j[sel]], N[j[sel]]
            c = Xs.mean(0)
            r = ((Xs - Ss) * Ns).sum(1)                             # signed gap along the normal
            q = Xs - c
            # gap after a small change: r + n.(w x q + v + k q)  ->  rows [q x n, n, n.q]
            J = np.column_stack([np.cross(q, Ns), Ns, (Ns * q).sum(1) * (1.0 if a.free_scale else 0.0)])
            w = np.ones(len(r))
            for _ in range(5):
                hub = thr / 4
                w = np.where(np.abs(r + J @ (np.zeros(7) if _ == 0 else x)) < hub, 1.0,
                             hub / np.abs(r + J @ (np.zeros(7) if _ == 0 else x)))
                x = np.linalg.lstsq(J * w[:, None] ** 0.5, -r * w ** 0.5, rcond=None)[0]
            dR = cv2.Rodrigues(x[:3])[0]
            k = 1 + x[6]
            # X' = k dR (X - c) + c + v,  X = s R P + tt
            R = dR @ R
            tt = k * (dR @ (tt - c)) + c + x[3:6]
            s = s * k
            if np.linalg.norm(x[3:6]) < 0.05 and np.linalg.norm(x[:3]) < 1e-4:
                break
        X = (s * (R @ P.T)).T + tt
        d, _ = tree.query(X, distance_upper_bound=thr)
        sel = np.isfinite(d)
        print(f"  within {thr:5.1f} mm: {sel.sum():6d} points, median gap {np.median(d[sel]):.2f} mm")
    T0 = load_align(a.work)
    X0 = apply(T0, P[sel].T.T[0]) if False else None
    Pc = P[sel].mean(0)
    move = np.linalg.norm(apply({"s": s, "R": R, "t": tt}, Pc) - apply(T0, Pc))
    print(f"scale {s:.3f} mm per COLMAP unit (was {T0['s']:.3f}); the fitted points' middle moved {move:.1f} mm")
    T.update({"s": float(s), "R": R.tolist(), "t": tt.tolist(), "refined": {"parts": a.parts, "points": int(sel.sum()),
              "median_mm": float(np.median(d[sel]))}})
    (pathlib.Path(a.work) / "align.json").write_text(json.dumps(T, indent=1))


def load_align(work):
    return json.loads((pathlib.Path(work) / "align.json").read_text())


def cmd_measure(a):
    imgs, _ = load_model(a.work)
    picks, kp, T = load_picks(a.picks), known(), load_align(a.work)
    SCALE_HINT[0] = T["s"]
    tri = tri_all(imgs, picks)
    print(f"{'point':34s} {'picks':>5s} {'worst px':>8s}   {'model X Y Z':>22s}   {'video X Y Z':>22s}   {'dx':>6s} {'dy':>6s} {'dz':>6s} {'off':>6s}")
    for n, (X, miss) in tri.items():
        Xm = apply(T, X)
        ref = picks[n].get("model") or (kp[n]["xyz"] if n in kp else None)
        line = f"{n:34s} {len(miss):5d} {max(miss.values()):8.1f}   "
        if ref is not None:
            d = Xm - np.asarray(ref, float)
            line += f"{ref[0]:7.1f}{ref[1]:7.1f}{ref[2]:7.1f}   {Xm[0]:7.1f}{Xm[1]:7.1f}{Xm[2]:7.1f}   {d[0]:6.1f} {d[1]:6.1f} {d[2]:6.1f} {np.linalg.norm(d):6.1f}"
        else:
            line += f"{'':22s}   {Xm[0]:7.1f}{Xm[1]:7.1f}{Xm[2]:7.1f}"
        print(line)


def cam_in_model(img, T):
    """photocheck-style camera parameters (rotation vector, shift, f) for a frame, in model coordinates."""
    import cv2
    Ra, ta, s = np.asarray(T["R"]), np.asarray(T["t"]), T["s"]
    Rc = img["R"] @ Ra.T
    tc = s * img["t"] - Rc @ ta
    rv = cv2.Rodrigues(Rc)[0].ravel()
    return rv, tc


def cmd_predict(a):
    imgs, _ = load_model(a.work)
    T = load_align(a.work)
    img = imgs[a.frame]
    kp = known()
    Ra, ta, s = np.asarray(T["R"]), np.asarray(T["t"]), T["s"]
    names = a.names or list(kp)
    for n in names:
        Xm = np.asarray(kp[n]["xyz"], float)
        Xc = Ra.T @ (Xm - ta) / s
        uv, z = project(img, Xc)
        w, h = img["cam"]["w"], img["cam"]["h"]
        if z > 0 and 0 <= uv[0] < w and 0 <= uv[1] < h:
            print(f"{n:30s} {uv[0]:7.0f} {uv[1]:7.0f}")


def cmd_register(a):
    import cv2
    imgs, _ = load_model(a.work)
    T = load_align(a.work)
    out_dir = PHOTOS / a.key
    out_dir.mkdir(parents=True, exist_ok=True)
    reg_path = PHOTOS / "registry.d" / f"{a.key}.json"
    reg = json.loads(reg_path.read_text(encoding="utf-8")) if reg_path.is_file() else {}
    tmpl = json.loads(a.template) if a.template else {}
    for fr in a.frames:
        img = imgs[fr]
        f, cx, cy, k1, k2 = intr(img["cam"])
        w, h = img["cam"]["w"], img["cam"]["h"]
        K = np.array([[f, 0, cx], [0, f, cy], [0, 0, 1.0]])
        Kn = np.array([[f, 0, w / 2], [0, f, h / 2], [0, 0, 1.0]])        # principal point moved to the middle
        src = cv2.imread(str(pathlib.Path(a.work) / "frames" / fr))
        und = cv2.undistort(src, K, np.array([k1, k2, 0, 0.0]), None, Kn)
        half = cv2.resize(und, (w // 2, h // 2), interpolation=cv2.INTER_AREA)
        name = fr.replace(".jpg", ".png")
        cv2.imwrite(str(out_dir / name), half)
        rv, tc = cam_in_model(img, T)
        key = f"{a.key} {fr[:-4]}"
        e = dict(tmpl)
        e.update({"file": f"{a.key}/{name}", "lens_mm": round(f / max(w, h) * 36.0, 1), "points": e.get("points", []),
                  "camera": {"p": [*map(float, rv), *map(float, tc), float(f / 2)], "size": [w // 2, h // 2],
                             "rms_px": None, "lens_mm": round(f / max(w, h) * 36.0, 1),
                             "lens_from": f"COLMAP reconstruction of the video, model fitted on {len(T['points'])} sure points "
                                          f"(left-out miss {T['left_out_median_mm']:.1f} mm median)",
                             "leave_one_out_px": None, "fitted": datetime.date.today().isoformat()}})
        reg[key] = e
        print("registered", key)
    reg_path.write_text(json.dumps(reg, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("align"); p.add_argument("work"); p.add_argument("picks")
    p = sp.add_parser("measure"); p.add_argument("work"); p.add_argument("picks")
    p = sp.add_parser("refine"); p.add_argument("work")
    p.add_argument("--parts", default="rocker cover,cylinder head,head bolt,cylinder block,injector clamp")
    p.add_argument("--steps", type=float, nargs="+", default=[25, 12, 6, 4])
    p.add_argument("--max-err", type=float, default=2.0, help="largest COLMAP reprojection error kept, px")
    p.add_argument("--spacing", type=float, default=1.5, help="surface sample spacing, mm")
    p.add_argument("--free-scale", action="store_true",
                   help="let the scale change too (it tends to shrink the cloud onto the surfaces: keep it off)")
    p = sp.add_parser("predict"); p.add_argument("work"); p.add_argument("frame"); p.add_argument("names", nargs="*")
    p = sp.add_parser("register"); p.add_argument("work"); p.add_argument("key"); p.add_argument("frames", nargs="+")
    p.add_argument("--template", default="", help="JSON of fields every entry gets (shows, hide, differs)")
    a = ap.parse_args()
    {"align": cmd_align, "measure": cmd_measure, "refine": cmd_refine, "predict": cmd_predict, "register": cmd_register}[a.cmd](a)


if __name__ == "__main__":
    main()
