"""The routes of the engine's hoses and cables.

A generator asks for a hose's centre line with routes.line(...). The line is kept in routes.json beside the generator, so a normal build
needs neither the photos nor the graphics card. To work the lines out afresh (after an end has moved, or a neighbour has changed):

    HOSES=settle python "engine_300tdi/08 fuel/v11/fuel.py" pipes          (or HOSES=spill settles only lines with "spill" in their name)

Settling uses partlib.hoses: the gentlest curve between the two ends, clear of every neighbouring part, laid over what the photos show.
The photo picks are in reference/photos/hose picks.json (private; without it the photos are simply left out):
    {"hose name": [{"photo": "blue floor front pump side", "sigma": 5, "uv": [[u, v], ...]}, ...]}
"""
import json
import os
import pathlib
import sys

import numpy as np

ENGINE = pathlib.Path(__file__).resolve().parent.parent
PICKS = ENGINE / "reference/photos/hose picks.json"
_NEAR = {}


def _xyz(p):
    return [p.X, p.Y, p.Z] if hasattr(p, "X") else [float(v) for v in p]


def _wanted(name):
    w = os.environ.get("HOSES", "")
    return w == "settle" or (w and w in name)


def neighbours(folder, lo, hi, skip):
    """What stands near the hose: the newest version of every other section, and this folder's own parts."""
    from partlib import hoses
    sys.path.insert(0, str(ENGINE / "tools"))
    import photocheck
    folder = pathlib.Path(folder).resolve()
    places = [f for f in photocheck.newest_folders([]) if f.parent != folder.parent] + [folder]
    key = (str(folder), tuple(np.round(lo, -1)), tuple(np.round(hi, -1)), tuple(skip))
    if key not in _NEAR:
        _NEAR[key] = hoses.Obstacles.from_files([p for f in places for p in sorted(f.glob("*.stl"))], lo, hi, tuple(skip) + ("spring",))
    return _NEAR[key]


def line(folder, name, start, leaves, end, arrives, od, skip=(), clear=1.5, room=60.0, **how):
    """The hose's centre line as points [n, 3]. skip: parts of names that do not count as in the way (the hose itself, its clips, what it is
    pushed onto); how: anything else hoses.settle takes (via, cuffs, slack, min_radius ...)."""
    store = pathlib.Path(folder) / "routes.json"
    kept = json.loads(store.read_text(encoding="utf-8")) if store.exists() else {}
    a, b = np.array(_xyz(start)), np.array(_xyz(end))
    if _wanted(name):
        from partlib import hoses
        via = [(_xyz(p), s) for p, s in how.pop("via", ())]
        reach = np.array([a, b] + [p for p, _ in via])
        seen = []
        if PICKS.exists():
            sys.path.insert(0, str(ENGINE / "tools"))
            import photocheck as pc
            reg = pc.registry()
            for q in json.loads(PICKS.read_text(encoding="utf-8")).get(name, []):
                cam = pc.camera_of(reg[q["photo"]])
                seen.append((cam.project, q["uv"], q["sigma"]))
        near = neighbours(folder, reach.min(0) - room, reach.max(0) + room, tuple(skip))
        got = hoses.settle(a, _xyz(leaves), b, _xyz(arrives), via=via, seen=seen, od=od, avoid=near, clear=clear, **how)
        print(f"   {name}: {got.report}")
        kept[name] = np.asarray(got).round(3).tolist()
        store.write_text("{\n" + ",\n".join(f'  "{k}": {json.dumps(v)}' for k, v in sorted(kept.items())) + "\n}\n", encoding="utf-8")
    if name not in kept:
        raise RuntimeError(f"the route of '{name}' has not been worked out: run this with HOSES=settle (see tools/routes.py)")
    p = np.array(kept[name])
    if max(np.linalg.norm(p[0] - a), np.linalg.norm(p[-1] - b)) > 0.05:
        raise RuntimeError(f"an end of '{name}' has moved since its route was worked out: run this with HOSES=settle (see tools/routes.py)")
    return p
