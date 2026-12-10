"""Exploded-view layout, shared by the web viewer (web_export.py writes it into parts.json) and the
animation (explode_animation.py).

    offsets = layout(parts, project)   # parts: [{"section", "path"}], offsets: (N, 3) mm at full explosion

It works like a drawn exploded diagram, from the inside out:

1. Who sits in whom. A part whose convex hull is at least half inside a bigger part's hull belongs to
   the smallest such part (its "holder"): rings and gudgeon pin to the piston, valve springs to the head,
   an injector's insides to its body, a piston to the block. The biggest part, the block, stays put.
2. Which way each part comes off. A held part leaves its holder the shortest way, weighted: along its
   own axis (a bolt, a washer, a spring) first, then straight up or down, then any other axis. A part
   held by nothing moves out from the engine's centre along the nearest axis (the head up, the timing
   case forward, the sump down), or along its own axis if it has one.
3. Placing. Starting with the block, each part is placed, then the parts it holds, innermost first.
   A held part starts where its holder ended up (it rides along), is pushed out until it is clear of its
   holder's hull, then slides on until it touches nothing already placed, with a gap. It also starts
   beyond every part in its line that already came off the same holder the same way, so parts stack outward
   in the order they come off (caps, rods and pistons above the block, then the gasket, the head, the
   valve gear and the rocker cover) instead of dropping into a gap lower down.

"Touches nothing" is tested on voxels (PITCH mm, each placed part grown by one voxel for the gap), and a
part also may not end up mostly inside another part's hull, where it would be hidden.

Hulls and voxels are cached in tools/.explode_cache.pkl, keyed by file and modification time.
"""
import pathlib
import pickle
import re
import sys
from collections import defaultdict

import numpy as np
import trimesh
from scipy import ndimage

PITCH = 6.0         # mm, voxel size for the touch test; also the gap between parts and the slide step
MARGIN = np.array([1500.0, 1500.0, 1500.0, 1500.0, 1500.0, 3200.0])   # mm of room in the voxel grid
                    # (-x, -y, -z, +x, +y, +z: the head and valve gear stack high); beyond it counts as free
HELD = 0.5          # share of a part's hull corners inside a bigger hull that makes that part its holder
HELD_TOL = 1.0      # mm: for that test a corner up to this far outside still counts (piston rings on a piston)
SOLID = 0.15        # a holder must fill at least this share of its own hull: a pipe or a thin pan holds nothing
HIDDEN = 0.3        # a part may not end with this share of its hull inside another placed hull
TOL = 0.5           # mm: a corner this close to a hull's surface counts as outside
MAX_SLIDE = 4000.0  # mm
LONG_TRIP = 150.0   # mm past its holder: a part going further than this also tries its other ways out
WEIGHT = dict(own=1.0, vertical=1.15, other=1.5)   # how much longer a way out may be on the preferred ones
# Ways out fixed by name, where the shortest way is not how the part comes off (engine axes: X front, Z up).
# "own" = along the part's own axis, whichever end is shorter. Written so the crank train lays out like the
# catalogue's diagram: caps, rods and pistons in a column above each bore, the crank and its caps below.
UP, DOWN, RIGHT = (0, 0, 1), (0, 0, -1), (0, -1, 0)
RULES = [
    (r"^(piston|con rod|con rod cap|top ring|second ring|oil ring) cyl", UP),
    (r"^(head gasket|head bolt \d|pushrod \d)", UP),
    # valve gear: each valve's parts in a column straight up out of the head, the rocker gear above them
    (r"^(inlet valve|exhaust valve|valve spring|spring cap|spring seat|stem seal|stem cap|collet|valve guide)", UP),
    (r"^(rocker( \d| bush| shaft| pedestal| washer)|pedestal|adjusting)", UP),
    (r"^camshaft$", RIGHT),
    (r"^(gudgeon pin|circlip \d|small-end bush)", "own"),
    (r"^big-end (bolt|nut)", "own"),
    (r"^crankshaft$", DOWN),
    (r"^(main cap|main shell \d lower)", DOWN),
]
# Parts that come off the block itself, whatever hull they sit in (a rod's cap sits inside the crank's hull,
# but belongs in its rod's column above the bore).
# holder forced by name: "block" = the anchor. The rocker gear comes off the head (above the valve
# columns) rather than out of the rocker cover's hull, which it sits under.
HELD_BY = [
    (r"^con rod cap cyl", "block"),
    (r"^head gasket$", "block"),
    (r"^(rocker( \d| bush| shaft| pedestal| washer)|pedestal|adjusting)", "cylinder head"),
]
VERSION = 3

CACHE = pathlib.Path(__file__).with_name(".explode_cache.pkl")


def _own_axis(moments, axes):
    """The part's axis of symmetry from its principal moments: a rod's smallest, a disc's largest; None if neither stands out."""
    order = np.argsort(moments)
    m0, m1, m2 = (float(moments[k]) for k in order)
    if m2 <= 0:
        return None
    if m1 - m0 > 0.15 * m2 and m1 - m0 > m2 - m1:
        return np.asarray(axes[order[0]])
    if m2 - m1 > 0.15 * m2:
        return np.asarray(axes[order[2]])
    return None


def _shape(mesh):
    """Convex hull data and voxels (filled, and grown by one voxel) of one part."""
    try:
        h = mesh.convex_hull
        axes = np.asarray(h.principal_inertia_vectors)
        own = _own_axis(np.asarray(h.principal_inertia_components), axes)
    except Exception:
        lo, hi = mesh.bounds
        h = trimesh.creation.box(bounds=[lo, hi])
        axes, own = np.eye(3), None
    try:
        vg = mesh.voxelized(PITCH)
        try:
            vg = vg.fill()
        except Exception:
            pass
        idx = np.unique(np.round(np.asarray(vg.points) / PITCH).astype(np.int32), axis=0)
    except Exception:
        idx = np.unique(np.round(np.asarray(mesh.vertices) / PITCH).astype(np.int32), axis=0)
    lo = idx.min(axis=0) - 1
    dense = np.zeros(idx.max(axis=0) - lo + 2, dtype=bool)
    dense[tuple((idx - lo).T)] = True
    grown = ndimage.binary_dilation(dense, structure=np.ones((3, 3, 3), dtype=bool))
    return dict(v=np.asarray(h.vertices), n=np.asarray(h.face_normals),
                d=np.einsum("ij,ij->i", h.face_normals, h.triangles[:, 0]),
                vol=float(abs(h.volume)), axes=axes, own=own,
                vox=idx.astype(np.int16), grown=(np.argwhere(grown) + lo).astype(np.int16))


def shapes(paths, project, meshes=None):
    cache = {}
    if CACHE.exists():
        try:
            cache = pickle.loads(CACHE.read_bytes())
        except Exception:
            cache = {}
    out, changed = [], False
    for path in paths:
        f = pathlib.Path(project) / path
        key = (str(path), f.stat().st_mtime_ns, VERSION, PITCH)
        if key not in cache:
            mesh = (meshes or {}).get(path)
            if mesh is None:
                mesh = trimesh.load(f, force="mesh")
            cache[key] = _shape(mesh)
            changed = True
        out.append(cache[key])
    if changed:
        keep = {(str(p), (pathlib.Path(project) / p).stat().st_mtime_ns, VERSION, PITCH) for p in paths}
        CACHE.write_bytes(pickle.dumps({k: v for k, v in cache.items() if k in keep}))
    return out


def _inside(P, Q, shift, tol=-TOL):
    """Share of P's hull corners (moved by shift, relative to Q) inside Q's hull (within tol of its surface)."""
    s = (P["v"] + shift) @ Q["n"].T - Q["d"][None, :]
    return float((s.max(axis=1) <= tol).mean())


def _clear(Pv, Qv, d, gap=PITCH):
    """How far P must move along unit d so its shadow on d clears Q's."""
    return float((Qv @ d).max() - (Pv @ d).min() + gap)


def _axis_of(s):
    """A part's own axis from the size of its hull along its principal axes: a flat part's (gasket,
    washer, ring) thin direction, else a long part's (bolt, pin, rod) length; None for a chunky part."""
    ext = np.ptp(s["v"] @ np.asarray(s["axes"]).T, axis=0)
    k = np.argsort(ext)
    if ext[k[0]] < 0.5 * ext[k[1]]:
        return np.asarray(s["axes"][k[0]])
    if ext[k[2]] > 1.8 * ext[k[1]]:
        return np.asarray(s["axes"][k[2]])
    return None


def _snap(v):
    d = np.zeros(3)
    k = int(np.argmax(np.abs(v)))
    d[k] = 1.0 if v[k] >= 0 else -1.0
    return d


def layout(parts, project, meshes=None, report=False, info=None):
    """Offsets (N, 3), mm, of every part at full explosion. parts: [{"section", "path"}, ...].
    info: optional dict, filled with each part's holder and way out (for checking)."""
    S = shapes([p["path"] for p in parts], project, meshes)
    names = [pathlib.Path(p["path"]).stem for p in parts]
    n = len(parts)
    lo = np.array([s["v"].min(axis=0) for s in S])
    hi = np.array([s["v"].max(axis=0) for s in S])
    centre = (lo + hi) / 2
    engine_c = (lo.min(axis=0) + hi.max(axis=0)) / 2
    vol = np.array([s["vol"] for s in S])
    anchor = int(np.argmax(vol))
    own = [_axis_of(s) for s in S]

    # 1. holders
    holder = [None] * n
    by_size = np.argsort(vol)
    solid = np.array([len(s["vox"]) * PITCH ** 3 / max(s["vol"], 1.0) for s in S])
    for i in range(n):
        if i == anchor:
            continue
        for j in by_size:
            if vol[j] <= 1.5 * vol[i] or j == i or (solid[j] < SOLID and j != anchor):
                continue
            if (hi[i] < lo[j]).any() or (hi[j] < lo[i]).any():
                continue
            if _inside(S[i], S[j], 0.0, HELD_TOL) >= HELD:
                holder[i] = int(j)         # the smallest holder
                break
        forced = next((h for pat, h in HELD_BY if re.search(pat, names[i])), None)
        if forced is not None:
            holder[i] = anchor if forced == "block" else names.index(forced)

    # 2. ways out
    way = np.zeros((n, 3))
    options = {}                  # held parts without a rule: [(weight, way)], best first

    def ways_out(i, j):
        cands = [(WEIGHT["vertical"], s * np.array([0.0, 0.0, 1.0])) for s in (1, -1)]
        cands += [(WEIGHT["other"], s * a) for a in (np.array([1.0, 0, 0]), np.array([0, 1.0, 0])) for s in (1, -1)]
        if own[i] is not None:
            cands += [(WEIGHT["own"], s * own[i]) for s in (1, -1)]
        if j != anchor:
            # not back the way the holder came (a gasket behind a cover goes out with the cover)
            back = centre[anchor] - centre[j]
            back = back / (np.linalg.norm(back) + 1e-9)
            cands = [(w * (3.0 if float(d @ back) > 0.3 else 1.0), d) for w, d in cands]
        return sorted(cands, key=lambda c: _clear(S[i]["v"], S[j]["v"], c[1]) * c[0])
    for i in range(n):
        if i == anchor:
            continue
        rule = next((v for pat, v in RULES if re.search(pat, names[i])), None)
        j = anchor if holder[i] is None else holder[i]
        if rule == "own" and own[i] is not None:
            a = own[i]
            way[i] = min((a, -a), key=lambda d: _clear(S[i]["v"], S[j]["v"], d))
        elif rule is not None and rule != "own":
            way[i] = np.asarray(rule, float) / np.linalg.norm(rule)
        elif holder[i] is not None:
            options[i] = ways_out(i, holder[i])
            way[i] = options[i][0][1]
        else:
            out = centre[i] - engine_c
            if own[i] is not None and vol[i] < 0.02 * vol[anchor]:
                a = own[i]
                way[i] = a if a @ out >= 0 else -a
            else:
                way[i] = _snap(out if np.linalg.norm(out) > 1e-6 else np.array([0, 0, 1.0]))

    # 3. place, inside out
    allv = np.vstack([s["vox"] for s in S])
    g0 = allv.min(axis=0).astype(np.int64) - (MARGIN[:3] / PITCH).astype(np.int64)
    shape = np.array((allv.max(axis=0).astype(np.int64) + (MARGIN[3:] / PITCH).astype(np.int64)) - g0 + 1)
    grid = np.zeros(tuple(shape), dtype=bool)
    off = np.zeros((n, 3))
    placed = []

    def cells(i, shift, grown=False):
        g = S[i]["grown" if grown else "vox"].astype(np.int64) + np.round(shift / PITCH).astype(np.int64) - g0
        ok = ((g >= 0) & (g < shape)).all(axis=1)
        return g[ok]

    def free(i, shift):
        g = cells(i, shift)
        if grid[g[:, 0], g[:, 1], g[:, 2]].sum() > max(2, 0.002 * len(S[i]["vox"])):
            return False
        a0, a1 = lo[i] + shift, hi[i] + shift
        for j in placed:
            if vol[j] < 2 * vol[i]:
                continue
            b0, b1 = lo[j] + off[j], hi[j] + off[j]
            if (a1 < b0).any() or (b1 < a0).any():
                continue
            if _inside(S[i], S[j], shift - off[j]) >= HIDDEN:
                return False
        return True

    def put(i):
        g = cells(i, off[i], grown=True)
        grid[g[:, 0], g[:, 1], g[:, 2]] = True
        placed.append(i)

    children = defaultdict(list)
    for i in range(n):
        if i != anchor:
            children[anchor if holder[i] is None else holder[i]].append(i)

    stuck = []
    groups = defaultdict(list)          # (holder, way) -> parts placed that way, for stacking in order
    order = []

    def gkey(j, d):
        return (j, tuple(np.round(d, 3)))

    def place(i):
        if i != anchor:
            j = anchor if holder[i] is None else holder[i]
            start = off[j].copy()

            def trip(d, limit=MAX_SLIDE):
                t0 = max(_clear(S[i]["v"] + start, S[j]["v"] + off[j], d), 0.0) if holder[i] is not None else 0.0
                near = float(((S[i]["v"] + start) @ d).min())
                u = np.cross(d, [0.0, 0.0, 1.0] if abs(d[2]) < 0.9 else [1.0, 0.0, 0.0])
                u /= np.linalg.norm(u)
                w = np.cross(d, u)
                pi = (S[i]["v"] + start) @ np.stack([u, w]).T
                for g in groups[gkey(j, d)]:        # beyond the parts in its line that came off this way before
                    if solid[g] < SOLID:
                        continue                    # a bent pipe or a ring: mostly air, nothing to stack on
                    pg = (S[g]["v"] + off[g]) @ np.stack([u, w]).T
                    if (pi.max(axis=0) < pg.min(axis=0)).any() or (pg.max(axis=0) < pi.min(axis=0)).any():
                        continue                    # not in its line
                    t0 = max(t0, float(((S[g]["v"] + off[g]) @ d).max()) - near + PITCH)
                t = t0
                while t <= limit and not free(i, start + d * t):
                    t += PITCH
                return t, t - t0

            d = way[i]
            t, extra = trip(d)
            if extra > LONG_TRIP and i in options:          # a long trip: is another way out shorter?
                best = (t * options[i][0][0], d, t)
                for w, d2 in options[i][1:5]:
                    t2, _ = trip(d2, limit=min(MAX_SLIDE, best[0] / w))
                    if t2 * w < best[0]:
                        best = (t2 * w, d2, t2)
                _, d, t = best
                way[i] = d
            if t > MAX_SLIDE:
                stuck.append(names[i])
                t = MAX_SLIDE
            off[i] = start + d * t
            groups[gkey(j, d)].append(i)
        order.append(i)
        put(i)
        kids = children.get(i, [])
        kids.sort(key=lambda c: float((centre[c] - centre[i]) @ way[c]))
        for c in kids:
            place(c)

    sys.setrecursionlimit(max(10000, sys.getrecursionlimit()))
    place(anchor)
    if report:
        held = sum(1 for h in holder if h is not None)
        print(f"explode layout: block = {names[anchor]}, {held} of {n} parts held by another, "
              f"{len(stuck)} could not find a clear place{': ' + ', '.join(stuck[:8]) if stuck else ''}")
    if info is not None:
        info.update(names=names, holder=holder, way=way, anchor=anchor, order=order)
    return off


def check(parts, project, off):
    """(parts touching another, parts mostly inside a bigger part's hull) at the given offsets."""
    S = shapes([p["path"] for p in parts], project)
    n = len(parts)
    owner, touching = {}, set()
    for i in range(n):
        g = S[i]["vox"].astype(np.int64) + np.round(off[i] / PITCH).astype(np.int64)
        for k in map(tuple, g.tolist()):
            j = owner.setdefault(k, i)
            if j != i:
                touching.update((i, j))
    lo = np.array([s["v"].min(axis=0) for s in S]) + off
    hi = np.array([s["v"].max(axis=0) for s in S]) + off
    vol = np.array([s["vol"] for s in S])
    hidden = 0
    for i in range(n):
        for j in range(n):
            if j == i or vol[j] < 2 * vol[i] or (hi[i] < lo[j]).any() or (hi[j] < lo[i]).any():
                continue
            if _inside(S[i], S[j], off[i] - off[j]) >= HIDDEN:
                hidden += 1
                break
    return len(touching), hidden
