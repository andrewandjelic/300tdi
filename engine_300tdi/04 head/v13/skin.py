"""The cylinder head as cast: the bolt columns, webs, bays and tabs of the pump side, the rocker chamber's walls, the ends. Sculpted with
partlib.casting; head.py cuts the machined faces, ports, bores and holes afterwards.

X to the front, Y to the manifold side, heights h ABOVE THE HEAD'S BOTTOM FACE, mm. Read off photos of bare 300Tdi heads
(reference/photos/bare parts/head): the bottom outline from 06, laid flat by its 18 bolt holes (0.9 mm); the pump side from 03, 04, 07, 09; the
rear end from 08 and from the engine in block/08 (two photos, the rear bosses good to about 4 mm).
"""
import math

import numpy as np

from partlib import casting as C

import tdi300 as E

HF = E.z(E.HEAD_FACE_H)
RAW = 2.5
X_REAR, X_FRONT = -233.0, 232.0                 # [Ph] the cast end faces
COLUMN = (16.6, 15.6)                           # radius of the pump-side bolt columns, foot and top
PLATE = [(-231, 60), (-231, -52, 6), (-221, -79, 10), (-207, -94, 8), (-190, -97, 3), (-189, -115.5, 2), (-166, -115.5, 4), (-150, -103, 8), (-80, -103, 8), (-46, -103, 4), (-38, -97.5, 6), (38, -97.5, 6),
         (46, -103, 4), (80, -103, 8), (131, -103, 3), (133, -116, 4), (170, -116, 4), (190, -97, 8), (222, -95, 8), (232, -84, 8), (232, 60)]       # [Ph] outline of the bottom edge
TABS = ((-131.5, -98.5), (98.5, 131.5))         # [Ph] the two tabs over the block's towers: X from, to
TAB = (-130.0, 13.0)                            # [Ph] how far out they reach, their thickness
BAY = [(-70, 80), (-74.8, 78, 3), (-78.5, 42, 14), (-90, 28, 10), (-103.5, 14, 5), (-103.5, 0), (-70, 0)]                      # sections (Y, h): the two ribbed bays
MIDDLE = [(-70, 81), (-82, 79, 4), (-91, 65, 7), (-97.5, 55, 8), (-97.5, 0), (-70, 0)]                                # the wall between columns 2 and 3
ENDS = [(-70, 72), (-76, 62, 8), (-86, 40, 14), (-94, 18, 8), (-95, 0), (-70, 0)]
RIB_X, RIB_T = 109.5, 5.8                       # [Ph] thin rib in the middle of each bay
RIB = [(-70, 82), (-77, 82, 3), (-101, 21, 6), (-101, 4), (-70, 4)]
PLUG_BOSS = (0.0, 32.0, 21.0)                   # X, h, radius of the core plug's boss on the pump side
REAR_BOSSES = ((14.0, 55.0, 11.5), (-49.0, 17.0, 12.5))    # [Ph] Y, h, half size: the two square bosses the rear lifting bracket bolts to
REAR_BOSS_X = -251.5                            # [Ph] their faces
REAR_PLUG = (-20.6, 27.5, 23.5)                 # [Ph] Y, h, radius of the ring round the rear core plug (v12: a guess, at 10 and 36)


def z(points):
    return [(p[0], p[1] + HF, *p[2:]) for p in points]


def along(points, x0, x1, **k):
    """A section (Y, h) pushed along the engine."""
    return C.prism("X", z(points), x0, x1, **k)


def slab(points, h0, h1, **k):
    """An outline (X, Y) pushed up."""
    return C.prism("Z", points, HF + h0, HF + h1, **k)


def above(p0, n):
    """Everything on the side of a plane that n points to."""
    p0, n = np.array(p0, float), np.array(n, float)
    n = n / np.linalg.norm(n)
    return C.Shape((-1e3, -1e3, -1e3), (1e3, 1e3, 2e3), lambda x, y, zz: -((x - p0[0]) * n[0] + (y - p0[1]) * n[1] + (zz - p0[2]) * n[2]))


def rough_casting(voxel, rail, cavity, notch, injector, inj_face, glow, pads, floor, seat_h, rail_h, shelf):
    """rail, cavity: outlines [(X, Y)] of the chamber's outside and inside; notch: (half width, apex Y) of the scallops; injector(i, across, out, up) -> a point in the
    injector's frame; glow: [(start, face end)] of the plug bosses; pads: the rockers' pedestals (X, half width, Y of the inner end)."""
    my = E.HEAD_MANIFOLD_Y
    s = C.Casting((-256, -134, HF - 3), (248, my + 4, HF + rail_h + 4), voxel)
    core = along([(my + RAW, -RAW), (my + RAW, 84), (my - 5, shelf, 2), (-74.3, shelf), (-74.3, 40, 10), (-88, 18, 10), (-90, -RAW)], X_REAR, X_FRONT)
    plan = slab([(X_REAR, my + 5), (X_REAR, -50, 8), (-222, -78, 14), (-206, -96, 10), (-190, -140), (200, -140), (222, -96, 10), (X_FRONT, -80, 10), (X_FRONT, my + 5)], -5, shelf + 2)
    s.add(C.both(core, plan))

    # ---- pump side: bottom edge, bays with their ribs, middle wall, ends, columns, webs
    s.add(slab(PLATE, -RAW, 9.0, draft=5, wide=-1), blend=3)
    for a, b in TABS:
        s.add(C.both(slab([(a, -80), (b, -80), (b, TAB[0], 8), (a, TAB[0], 8)], -RAW, 40, draft=3, wide=-1), along([(-78, 32), (-95, 25, 8), (-115, TAB[1] - 1, 10), (TAB[0] - 2, TAB[1] - 2.5), (TAB[0] - 2, -RAW), (-78, -RAW)], a - 4, b + 4), 2.0), blend=9)
    s.add(slab([(-190, -90), (-166, -90), (-166, -115.5, 3), (-190, -115.5, 3)], -RAW, 26, draft=4, wide=-1), C.rod((-181, -100, HF + 19), (-181, -117.5, HF + 19), 8.5, round=1), blend=4)
    s.add(slab([(132, -90), (166, -90), (166, -115.5, 3), (133, -115.5, 3)], -RAW, 12, draft=4, wide=-1), blend=5)
    for g in (-1, 1):
        x0, x1 = sorted((g * 62, g * 164))
        s.add(along(BAY, x0, x1))
        s.add(along(RIB, g * RIB_X - RIB_T / 2, g * RIB_X + RIB_T / 2), blend=5)
    s.add(along(MIDDLE, -50, 50))
    s.add(C.both(along(ENDS, X_REAR, -164), plan), C.both(along(ENDS, 164, X_FRONT), plan))
    low = sorted((b[0], b[1]) for b in E.HEAD_BOLTS if b[1] < -90)
    for (bx, by), i in zip(low, (3, 2, 1, 0)):
        cx = E.CYL_X[i]
        s.add(C.rod((bx, by, HF - RAW), (bx, by, HF + E.HEAD_BOLT_SEAT_LOW_H + RAW), *COLUMN), blend=9)
        s.add(C.hull([(cx + a * w, y, HF + h) for a in (-1, 1) for w, y, h in ((36, -72, 81), (36, -72, 4), (12, -99, 60), (14, -101, 0), (30, -80, 0))], round=3), blend=7)                 # the roof-shaped web, broad at the wall
        s.add(C.hull([(cx + a * w, y, HF + h) for a in (-1, 1) for w, y, h in ((11, -60, 102), (9.5, -84, 93), (11, -96, 62), (12, -60, 40), (12, -96, 40))], round=3), blend=4)              # the nose from the injector's pad down to the column
    for a, b in glow:
        s.add(C.rod(a, b, 13.0, 12.0), blend=5)
    px, ph, pr = PLUG_BOSS
    s.add(C.rod((px, -75, HF + ph), (px, -98.5 - RAW, HF + ph), pr + 2.5, pr), blend=5)
    s.add(C.hull([(px + a * 17, y, HF + ph + 8) for a in (-1, 1) for y in (-80, -97)] + [(px + a * 5, y, HF + ph + 31) for a in (-1, 1) for y in (-80, -95)], round=3), blend=5)

    # ---- rocker chamber: walls set in below a proud rim, scalloped at the injectors
    s.add(slab(rail, 95, rail_h + RAW), slab(rail, 48, 100, grow=-3.2), C.both(slab(rail, 80, 100), above((0, 14, 0), (0, 1, 0))))
    back = [(p[0], p[1]) for p in rail]
    s.add(C.both(slab(back, 66, 100, grow=-1.5), above((X_REAR + 40, 0, 0), (-1, 0, 0))), blend=3)              # the chamber overhangs the rear face
    half, apex = notch
    for i, cx in enumerate(E.CYL_X):
        p0, p1 = np.array(injector(i, 0, 0, inj_face - 2.2)), np.array(injector(i, 0, 0, inj_face + 8))
        gap = slab([(cx - half, apex, half - .1), (cx + half, apex, half - .1), (cx + half, -140), (cx - half, -140)], 20, rail_h + 8)
        s.carve(C.both(gap, above(p0, p1 - p0)))
        pts = [injector(i, r * math.cos(t) + 0, o + r * math.sin(t), u) for o, r in ((0.0, 14.6), (-19.0, 12.5), (-27.5, 9.5)) for t in np.linspace(0, 2 * math.pi, 24, endpoint=False) for u in (inj_face - 16, inj_face + RAW)]
        s.add(C.hull(pts), blend=2)
    hole = slab(cavity, floor, rail_h + 8, draft=1.0, wide=1)
    for x, w, y in pads:
        hole = C.less(hole, slab([(x - w, -100), (x + w, -100), (x + w, y, 7), (x - w, y, 7)], floor - 4, seat_h + RAW, draft=2, wide=-1))
    s.carve(hole)

    # ---- ends
    s.add(along([(p[0], p[1], 5) for p in E.FRONT_PAD_V12], X_FRONT - 14, E.HEAD_FRONT_X + RAW), blend=3)
    for (x, y) in ((-217.5, 47.0), (-220.5, -51.5)):
        s.add(C.rod((x, y, HF - RAW), (x, y, HF + (seat_h if y > 0 else 66)), 15.5, 15.0), blend=6)
    ry, rh, rr = REAR_PLUG
    s.add(C.rod((X_REAR + 10, ry, HF + rh), (X_REAR - 3, ry, HF + rh), rr + 1.5, rr), blend=4)
    for y, h, w in REAR_BOSSES:
        s.add(along([(y - w, h - w, 3), (y + w, h - w, 3), (y + w, h + w, 3), (y - w, h + w, 3)], REAR_BOSS_X - RAW, X_REAR + 8, draft=5, wide=1), blend=5)
    s.add(C.hull([(x, y, HF + h) for x, y, h in ((-236, 14, 50), (-236, 14, 62), (-230, 14, 50), (-230, 14, 62), (-236, -14, 44), (-236, -14, 52), (-230, -14, 44), (-230, -14, 52))], round=1.5), blend=4)       # web from the upper boss to the plug's ring

    s.soften(concave=3.0, convex=1.2)
    return s.solid(simplify=0.04)
