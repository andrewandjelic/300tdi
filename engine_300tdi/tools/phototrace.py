"""Read real positions off a photo of the engine.

A photo is calibrated from points whose position is already known (the head-face holes, from
the gasket), then any other point picked in the photo is projected back onto a chosen plane of
the engine (a side wall, the sump face) to give its position in mm.

    cam = fit(known)                     # known = [((X, Y, Z), (u, v)), ...]  mm and pixels
    X, Z = cam.on_plane((u, v), y=-114)  # where that pixel lies on the plane Y = -114

Coordinates are the engine's (see tdi300.py), with Z relative to the crank axis.
"""
import numpy as np
from scipy.optimize import least_squares


def _rot(rv):
    th = np.linalg.norm(rv)
    if th < 1e-12:
        return np.eye(3)
    k = rv / th
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * K @ K


class Camera:
    def __init__(self, p, size):
        self.p, self.size = np.asarray(p, float), size

    @property
    def f(self):
        return self.p[6]

    def project(self, xyz):
        R, t = _rot(self.p[:3]), self.p[3:6]
        c = (R @ np.atleast_2d(xyz).T).T + t
        return np.column_stack([self.size[0] / 2 + self.f * c[:, 0] / c[:, 2],
                                self.size[1] / 2 + self.f * c[:, 1] / c[:, 2]])

    def ray(self, uv):
        """Camera position and the direction through pixel uv, in engine coordinates."""
        R, t = _rot(self.p[:3]), self.p[3:6]
        d = R.T @ np.array([(uv[0] - self.size[0] / 2) / self.f, (uv[1] - self.size[1] / 2) / self.f, 1.0])
        return -R.T @ t, d

    def on_plane(self, uv, x=None, y=None, z=None):
        """Point where pixel uv meets the plane X = x, Y = y or Z = z (give exactly one)."""
        o, d = self.ray(uv)
        axis, val = next((i, v) for i, v in enumerate((x, y, z)) if v is not None)
        s = (val - o[axis]) / d[axis]
        return o + s * d

    def position(self):
        return self.ray((0, 0))[0]


def look_at(eye, target, roll, f, size):
    """Camera standing at `eye`, looking at `target` (engine coordinates, Z up), turned `roll`
    radians about its own axis. Use this form when the fit needs limits on where the camera can
    be: a flat target seen at an angle fits two mirror-image camera positions equally well, and
    limits on `eye` pick the one the photo really shows."""
    eye, target = np.asarray(eye, float), np.asarray(target, float)
    z = (target - eye) / np.linalg.norm(target - eye)
    x = np.cross(z, [0.0, 0.0, 1.0])
    x /= np.linalg.norm(x)
    y = np.cross(z, x)
    c, s = np.cos(roll), np.sin(roll)
    R = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]]) @ np.array([x, y, z])
    th = np.arccos(np.clip((np.trace(R) - 1) / 2, -1, 1))
    if th < 1e-9:
        rv = np.zeros(3)
    else:
        rv = th / (2 * np.sin(th)) * np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0], R[1, 0] - R[0, 1]])
    return Camera(np.concatenate([rv, -R @ eye, [f]]), size)


def solve_bounded(residuals, lo, hi, tries=40, seed=1):
    """Least squares inside the box lo..hi from `tries` random starts. Returns (rms, parameters)."""
    rng = np.random.default_rng(seed)
    lo, hi = np.asarray(lo, float), np.asarray(hi, float)
    best = None
    for _ in range(tries):
        try:
            r = least_squares(residuals, lo + rng.random(len(lo)) * (hi - lo), bounds=(lo, hi), max_nfev=3000)
        except Exception:
            continue
        rms = float(np.sqrt(np.mean(r.fun ** 2)))
        if best is None or rms < best[0]:
            best = (rms, r.x)
    if best is None:
        raise RuntimeError("no fit inside these limits")
    return best


def fit(known, size, f0=1400.0, free_f=True, start=None):
    """Fit a pinhole camera (square pixels, centre of the picture as principal point)."""
    P = np.array([k[0] for k in known], float)
    uv = np.array([k[1] for k in known], float)

    def res(p):
        q = p if free_f else np.append(p, f0)
        return (Camera(q, size).project(P) - uv).ravel()

    best = None
    starts = [start] if start is not None else [
        np.array([rx, ry, rz, 0, 0, dist]) for rx in (1.2, 1.8, 2.4, -1.2, -1.8) for ry in (-0.6, 0, 0.6)
        for rz in (-0.6, 0, 0.6) for dist in (600.0, 1200.0)]
    for s in starts:
        p0 = np.append(s, f0) if free_f else s
        try:
            r = least_squares(res, p0, method="lm", max_nfev=4000)
        except Exception:
            continue
        q = r.x if free_f else np.append(r.x, f0)
        cam = Camera(q, size)
        if (((_rot(q[:3]) @ P.T).T + q[3:6])[:, 2] <= 0).any():        # points must be in front
            continue
        rms = float(np.sqrt(np.mean(r.fun ** 2)))
        if best is None or rms < best[0]:
            best = (rms, cam, r.fun.reshape(-1, 2))
    if best is None:
        raise RuntimeError("no camera fits these points")
    return best
