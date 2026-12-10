"""Exploded-view layout, shared by the web viewer (web_export.py writes it into parts.json) and the
animation (explode_animation.py).

    offsets = layout(parts)        # parts: [{"name", "section", "path"}], offsets: (N, 3) mm at full explosion

Base move: each section moves out from the engine's centre (SECTION_K) and each part out from its
section's centre (PART_K), measured between bounding-box centres. That alone leaves small parts sitting
inside big ones: valve springs and guides in the head, rings in the block, the twelve pieces of an injector
inside its holder body, washers on their banjo bolts.

So, biggest part first, every part that still has INSIDE or more of its convex hull's corners inside an
already placed bigger part's hull slides further out, the way it would be taken out: along its own axis
if it has one (a bolt, a washer, a spring, an injector's insides), else up or down (a piston out of its
bore, a bearing shell out of the crankcase), else along another world axis or the bigger part's own axes,
whichever is shortest once weighted that way. It goes until the two hulls' shadows on that axis no
longer overlap, plus a gap. If it then lands inside another part, it carries on along the same axis.

Convex hulls are cached in tools/.explode_hulls.pkl, keyed by file and modification time.
"""
import pathlib
import pickle

import numpy as np
import trimesh

SECTION_K = 1.6
PART_K = 0.9
INSIDE = 0.2        # share of a part's hull corners inside a bigger part's hull that counts as "inside it"
TOL = 0.5           # mm: a corner this close to the bigger hull's surface counts as outside
GAP = 3.0           # mm, plus 4 % of the part's own size, between the two after the slide
MAX_SLIDES = 12
WEIGHT = dict(own=1.0, vertical=1.15, other=1.5)   # how much longer a slide may be on the preferred ways out
VERSION = 2                                         # of the cached hull data

CACHE = pathlib.Path(__file__).with_name(".explode_hulls.pkl")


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


def _hull(mesh):
    try:
        h = mesh.convex_hull
        axes = np.asarray(h.principal_inertia_vectors)
        own = _own_axis(np.asarray(h.principal_inertia_components), axes)
    except Exception:
        lo, hi = mesh.bounds
        h = trimesh.creation.box(bounds=[lo, hi])
        axes, own = np.eye(3), None
    return dict(v=np.asarray(h.vertices), n=np.asarray(h.face_normals),
                d=np.einsum("ij,ij->i", h.face_normals, h.triangles[:, 0]),
                vol=float(abs(h.volume)), axes=axes, own=own)


def hulls(paths, project, meshes=None):
    """Convex hull data for each part file (cached). meshes: optional {path: trimesh} already loaded."""
    cache = {}
    if CACHE.exists():
        try:
            cache = pickle.loads(CACHE.read_bytes())
        except Exception:
            cache = {}
    out, changed = [], False
    for path in paths:
        f = pathlib.Path(project) / path
        key = (str(path), f.stat().st_mtime_ns, VERSION)
        if key not in cache:
            mesh = (meshes or {}).get(path)
            if mesh is None:
                mesh = trimesh.load(f, force="mesh")
            cache[key] = _hull(mesh)
            changed = True
        out.append(cache[key])
    if changed:
        keep = {(str(p), (pathlib.Path(project) / p).stat().st_mtime_ns, VERSION) for p in paths}
        CACHE.write_bytes(pickle.dumps({k: v for k, v in cache.items() if k in keep}))
    return out


def base_offsets(parts, H):
    lo = np.array([h["v"].min(axis=0) for h in H])
    hi = np.array([h["v"].max(axis=0) for h in H])
    engine_c = (lo.min(axis=0) + hi.max(axis=0)) / 2
    sec = np.array([p["section"] for p in parts])
    off = np.zeros((len(parts), 3))
    for s in set(sec):
        m = sec == s
        sec_c = (lo[m].min(axis=0) + hi[m].max(axis=0)) / 2
        off[m] = (sec_c - engine_c) * SECTION_K + ((lo[m] + hi[m]) / 2 - sec_c) * PART_K
    return off, lo, hi


def _inside(P, Q, shift):
    """Share of P's hull corners (moved by shift, relative to Q) inside Q's hull."""
    s = (P["v"] + shift) @ Q["n"].T - Q["d"][None, :]
    return float((s.max(axis=1) <= -TOL).mean())


def _container(i, placed, H, off, lo, hi):
    """The placed part that holds most of part i, or None."""
    a0, a1 = lo[i] + off[i], hi[i] + off[i]
    best, best_f = None, INSIDE
    for j in placed:
        b0, b1 = lo[j] + off[j], hi[j] + off[j]
        if (a1 < b0).any() or (b1 < a0).any():
            continue
        f = _inside(H[i], H[j], off[i] - off[j])
        if f >= best_f:
            best, best_f = j, f
    return best


def _slide(Pv, Qv, d, gap):
    """How far P must move along unit d so its shadow on d clears Q's (both already at their offsets)."""
    return float((Qv @ d).max() - (Pv @ d).min() + gap)


def layout(parts, project, meshes=None, report=False):
    """Offsets (N, 3), mm, of every part at full explosion. parts: [{"section", "path"}, ...]."""
    H = hulls([p["path"] for p in parts], project, meshes)
    off, lo, hi = base_offsets(parts, H)
    base = off.copy()
    order = sorted(range(len(parts)), key=lambda i: -H[i]["vol"])
    placed, moved = [], 0
    for i in order:
        axis = None
        size = float(np.linalg.norm(hi[i] - lo[i]))
        for _ in range(MAX_SLIDES):
            j = _container(i, placed, H, off, lo, hi)
            if j is None:
                break
            Pv, Qv = H[i]["v"] + off[i], H[j]["v"] + off[j]
            gap = GAP + 0.04 * size
            if axis is None:
                cands = [(WEIGHT["vertical"], s * np.array([0.0, 0.0, 1.0])) for s in (1, -1)]
                cands += [(WEIGHT["other"], s * a) for a in [np.array([1.0, 0, 0]), np.array([0, 1.0, 0])] + list(H[j]["axes"]) for s in (1, -1)]
                if H[i]["own"] is not None:
                    cands += [(WEIGHT["own"], s * H[i]["own"]) for s in (1, -1)]
                b = base[i] / (np.linalg.norm(base[i]) + 1e-9)
                # shortest weighted way out; a slight preference for the way the part already moves
                axis = min(cands, key=lambda c: _slide(Pv, Qv, c[1], gap) * c[0] * (1.05 - 0.05 * float(c[1] @ b)))[1]
            off[i] += axis * max(_slide(Pv, Qv, axis, gap), 0.0)
        if axis is not None:
            moved += 1
        placed.append(i)
    if report:
        print(f"explode layout: {moved} of {len(parts)} parts slid clear of a bigger part")
    return off


def count_inside(parts, project, off, share=0.5):
    """How many parts still have `share` or more of their hull inside a bigger part's hull."""
    H = hulls([p["path"] for p in parts], project)
    lo = np.array([h["v"].min(axis=0) for h in H])
    hi = np.array([h["v"].max(axis=0) for h in H])
    n = 0
    for i in range(len(parts)):
        a0, a1 = lo[i] + off[i], hi[i] + off[i]
        for j in range(len(parts)):
            if j == i or H[j]["vol"] <= H[i]["vol"]:
                continue
            b0, b1 = lo[j] + off[j], hi[j] + off[j]
            if (a1 < b0).any() or (b1 < a0).any():
                continue
            if _inside(H[i], H[j], off[i] - off[j]) >= share:
                n += 1
                break
    return n
