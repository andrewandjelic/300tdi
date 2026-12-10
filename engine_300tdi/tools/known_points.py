"""Points on the model that a photo can be pinned to, written to reference/photos/known_points.json.

    python tools/known_points.py

Each point is a characteristic spot on one part (the middle of a bolt head's top, the middle of a pulley's front face),
taken from the newest finished version of its section. "sure" points sit where the engine's own datum puts them (head,
rocker cover, injectors, crank axis): use these to fit a photo's camera. "fair" points (the timing cover's bolts) are traced
across the engine from its gasket, their depth estimated: usable for a fit from the front, with a looser weight. "estimate"
points are on parts whose place the model only estimates (pulleys, pumps, manifolds): do not fit the camera to them; they
are what a photo judges. Head bolts 6 to 10 are under the rocker cover and are left out.
"""
import json
import pathlib
import sys

import numpy as np
import trimesh

HERE = pathlib.Path(__file__).resolve().parent
ENGINE = HERE.parent
sys.path.insert(0, str(HERE))
from photocheck import newest_folders  # noqa: E402

# (point name, section number, part file stem, face, kind, what it is)
#   face: +z = middle of the part's topmost face, +x = its front face, -y = its face on the pump side, +y = manifold side
POINTS = [
    *[(f"rocker cover bolt {k}", "04", f"rocker cover bolt {k}", "+z", "sure", f"top of the head of rocker cover screw {k} (numbered from the front)") for k in (1, 2, 3)],
    ("oil filler cap", "04", "oil filler cap", "+z", "sure", "middle of the yellow filler cap's top"),
    *[(f"injector clamp nut {k}", "04", f"injector clamp nut {k}", "+z", "sure", f"top of the nut on injector {k}'s clamp (cylinder 1 at the front)") for k in (1, 2, 3, 4)],
    *[(f"head bolt {k}", "04", f"head bolt {k}", "+z", "sure", f"top of head bolt {k}'s head, manifold side{', the outer row' if k > 10 else ''}") for k in (1, 2, 3, 4, 5, 11, 12, 13, 14)],
    *[(f"head bolt {k}", "04", f"head bolt {k}", "+z", "sure", f"top of head bolt {k}'s head, pump side, low under the injectors") for k in (15, 16, 17, 18)],
    *[(f"front cover bolt {k}", "05", f"front cover bolt {k}", "+x", "fair", f"front of the head of timing cover bolt {k}") for k in range(1, 15)],
    *[(f"glow plug nut {k}", "04", f"glow plug nut {k}", "-y", "sure", f"outer end of glow plug {k}'s terminal nut, pump side") for k in (1, 2, 3, 4)],
    ("crank pulley bolt", "02", "pulley bolt", "+x", "sure", "front end of the crank pulley bolt: on the crank axis"),
    ("crank pulley front", "02", "crank pulley", "+x", "estimate", "middle of the crank pulley's front face (on the crank axis; how far forward it sits is an estimate)"),
    ("thermostat housing plug", "07", "thermostat housing plug", "+z", "estimate", "top of the plug in the thermostat housing"),
    ("coolant pump pulley", "07", "coolant pump pulley", "+x", "estimate", "middle of the water pump pulley's front face"),
    ("fan pulley", "07", "fan pulley", "+x", "estimate", "middle of the fan pulley's front face"),
    ("viscous coupling", "07", "viscous coupling", "+x", "estimate", "middle of the viscous coupling's front"),
    ("alternator pulley", "10", "alternator pulley", "+x", "estimate", "middle of the alternator pulley's front face"),
    ("steering pump pulley", "10", "power steering pump pulley", "+x", "estimate", "middle of the steering pump pulley's front face"),
    ("tensioner pulley", "10", "belt tensioner pulley", "+x", "estimate", "middle of the belt tensioner pulley's front face"),
    ("front lifting bracket", "04", "front lifting bracket", "+z", "estimate", "top edge of the front lifting bracket's eye"),
    ("inlet manifold spigot", "09", "inlet manifold", "+x", "estimate", "middle of the inlet manifold's intake spigot end"),
    ("breather cyclone cap", "09", "breather cyclone", "+z", "estimate", "middle of the breather cyclone's cap"),
    ("compensator cap", "08", "pump compensator cap", "+z", "estimate", "top of the boost compensator on the injection pump"),
    ("lift pump", "08", "fuel lift pump", "-y", "estimate", "outermost point of the fuel lift pump's dome"),
    ("dipstick handle", "06", "oil dipstick handle", "+z", "estimate", "top of the yellow dipstick handle"),
]
AXIS = {"+x": (0, 1), "-x": (0, -1), "+y": (1, 1), "-y": (1, -1), "+z": (2, 1), "-z": (2, -1)}


def face_point(mesh, face):
    axis, sign = AXIS[face]
    v = mesh.vertices
    top = (v[:, axis] * sign).max()
    sel = v[(v[:, axis] * sign) > top - 0.3]
    lo, hi = sel.min(axis=0), sel.max(axis=0)
    p = (lo + hi) / 2                               # middle of the face's extent: the axis of a round part
    p[axis] = top * sign
    return [round(float(c), 1) for c in p]


def main():
    folders = {f.parent.name[:2]: f for f in newest_folders([])}
    out = []
    for name, sec, stem, face, kind, what in POINTS:
        f = folders[sec] / f"{stem}.stl"
        if not f.is_file():
            print(f"   missing: {f}")
            continue
        out.append({"name": name, "xyz": face_point(trimesh.load(f, force="mesh"), face), "kind": kind, "what": what,
                    "part": f"{folders[sec].relative_to(ENGINE).as_posix()}/{stem}"})
    path = ENGINE / "reference" / "photos" / "known_points.json"
    path.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    for p in out:
        print(f"{p['kind']:8s} {p['name']:24s} {p['xyz']}")
    print(path)


if __name__ == "__main__":
    main()
