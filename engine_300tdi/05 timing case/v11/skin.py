"""The timing case's two castings as cast: front cover (ERR7146) and timing gear housing (ERR4664), sculpted with partlib.casting.
timing.py cuts the machined faces, bores and holes afterwards.

Plans are (Y, height above the crank); along the engine the cover counts up from its joint face, the housing uses X itself. mm.
    cover     read off a photo of its front and one of its back, each laid flat by its fourteen bolt holes (3 mm at worst), and close-ups
              (reference/photos/front cover: the oblique one, web 01, 04, 08).
    housing   read off three photos of it on the block from behind (reference/photos/bare parts/block 08, 23, 25), solved together with the
              block's own known points (under 5 px in 1000), and four of whole engines for the platform on top and the foot.
[Ph] marks a number read that way, [E] an estimate.
"""
import math

import cupy as cp
import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from partlib import casting as C

import tdi300 as E

RAW = 2.0                       # stock on every machined face
ZC = E.CRANK_Z


# ---------------------------------------------------------------- shapes from plans
def rings(shape):
    """A shapely shape -> [(outline, [holes])] as point lists in (Y, absolute Z)."""
    shape = shape.simplify(0.08)
    up = lambda ring: [(y, v + ZC) for y, v in list(ring.coords)[:-1]]                       # noqa: E731
    return [(up(g.exterior), [up(h) for h in g.interiors]) for g in getattr(shape, "geoms", [shape]) if not g.is_empty and g.area > 0.5]


def slab(shape, x0, x1, **k):
    """A plan (shapely, holes and all) pushed along the engine from x0 to x1: a list of casting shapes."""
    out = []
    for edge, holes in rings(shape):
        s = C.prism("X", edge, x0, x1, **k)
        for h in holes:
            s = C.less(s, C.prism("X", h, x0 - 2, x1 + 2))
        out.append(s)
    return out


def plan(points, x0, x1, **k):
    """An outline [(Y, height) or (Y, height, corner radius)] pushed along the engine."""
    return C.prism("X", [(p[0], p[1] + ZC, *p[2:]) for p in points], x0, x1, **k)


def bar(p, x0, x1, r0, r1=None, round=0.0):
    """A round bar along the engine at p = (Y, height)."""
    return C.rod((x0, p[0], p[1] + ZC), (x1, p[0], p[1] + ZC), r0, r1, round=round)


def disc(p, r):
    return Point(p).buffer(r, quad_segs=24)


def blade(a, b, side, x0, top=3.4, swell=1.5, draft=1.3, round=0.6):
    """A thin drafted rib or fin standing on a face across the engine. a, b: where its line starts and the point it runs toward (Y, height);
    side: its outline seen from the side, [(distance from a, height above x0) or with a corner radius], its foot well inside the metal;
    top: its thickness along its free edge; swell: how much thicker it is a few mm further down; draft (degrees a side) below that."""
    a, b = np.array(a, float), np.array(b, float)
    u = (b - a) / np.linalg.norm(b - a)
    P = C.outline(side)
    k = math.tan(math.radians(draft))
    ends = [a + u * s for s in (P[:, 0].min(), P[:, 0].max())]
    wide = top / 2 + swell + 70 * k + 1.0
    lo = (x0 + P[:, 1].min(), min(e[0] for e in ends) - wide, min(e[1] for e in ends) - wide + ZC)
    hi = (x0 + P[:, 1].max(), max(e[0] for e in ends) + wide, max(e[1] for e in ends) + wide + ZC)

    def f(x, y, z):
        s = (y - a[0]) * u[0] + (z - ZC - a[1]) * u[1]
        t = cp.abs(-(y - a[0]) * u[1] + (z - ZC - a[1]) * u[0])
        d = C._poly_field(P, s, x - x0)
        deep = cp.maximum(-d, 0)                                    # how far below the free edge
        return C._cap(d, t - top / 2 - k * deep - swell * (1 - cp.exp(-deep / 3.0)), round)
    return C.Shape(lo, hi, f)


# ================================================================ the front cover
ARC = (96.0, (-160.0, 283.5))                    # [Ph] the raised face runs round the pump on this radius and then straight to this point: outside it only the thin flange reaches to bolts 1 and 13
CAVITY_ARC = 88.5                                # [Ph] the hollow behind it, the same way
RIB_EDGE = 3.2                                   # [Ph] thickness of the ribs and of the tower's fins along their free edge
PAD = ((-85.5, 272.5), 8.6, 8.2, 15.0)           # [Ph] the round stub on the top edge between bolts 2 and 3: place, radius at its foot, at its top, its top above the joint
BULGE_TOP = (15.0, 34.5, 9.0)                    # [Ph] the hollow boss: radius and height of its machined ring, radius of the tube in the middle of it that carries the thread
TAB = [(-31, 99, 3), (-13.5, 80, 5), (-5, 79.5, 5), (8.5, 91.5, 3), (0, 100), (-45, 135), (-62, 120)]          # [Ph] the tab of the higher face under the rib to bolt 6 with the three little hexagons on it


def round_the_pump(v, r, top):
    """Everything but the corners outside an arc round the pump that runs on straight to the point `top`."""
    y, h = top
    return disc(v.P, r).union(Polygon([(y, h), (y, -100.0), (-262.0, -100.0), (v.P[0], v.P[1] + r)])).convex_hull.union(Polygon([(y - 1, 400), (200, 400), (200, -200), (y - 1, -200)]))


def face_plan(v, out, grow=0.0):
    """Outline of the cover's raised face: the bolt line grown by COVER_OUT, on the arc round the pump, less the two bottom corners."""
    r, (py, ph) = ARC
    pump = round_the_pump(v, r, (py, ph))
    corner7 = Polygon([(14.0, -120.0), (120.0, -120.0), (120.0, 22.0), (40.0, 22.0), (14.0, -30.0)]).difference(disc((0, 0), v.CRANK_FACE_R).union(Polygon([(0.0, -84.0), (41.0, -84.0), (0.0, 0.0)])).convex_hull)
    corner8 = Polygon([(-130.0, -120.0), (-64.0, -120.0), (-64.0, -63.0), (-78.0, -57.5), (-130.0, -44.0)])
    s = out.buffer(v.COVER_OUT, quad_segs=16).intersection(pump).difference(corner7).difference(corner8)
    s = s.buffer(-9.0, quad_segs=12).buffer(17.0, quad_segs=12).buffer(-8.0, quad_segs=12)
    return s.buffer(grow, quad_segs=12) if grow else s


def cavity_plan(v, out, grow=0.0):
    r, (py, ph) = CAVITY_ARC, ARC[1]
    pump = round_the_pump(v, r, (py, ph - 8.0))
    s = face_plan(v, out).buffer(-v.COVER_OUT - v.RAIL_IN).intersection(pump)
    s = s.buffer(-7.0, quad_segs=12).buffer(12.0, quad_segs=12).buffer(-5.0, quad_segs=12)
    return s.buffer(grow, quad_segs=12) if grow else s


def cover(v, out, voxel):
    """The rough casting of the front cover. v: the numbers and helpers of timing.py; out: the line through its bolts."""
    X0 = v.COVER0
    up = lambda h: X0 + h                                                                    # noqa: E731
    F, (r0, r1, hf, ht) = v.FAN_BOSS, v.FAN_TOWER
    top_face, foot = v.COVER_FACE, v.COVER_FACE + v.COVER_STEP
    s = C.Casting((X0 - RAW, -374, ZC - 98), (up(ht + 3), 72, ZC + 294), voxel)

    # ---- the thin flange, the face with its rounded shoulder, the low step over the camshaft gear and the tensioner
    face = face_plan(v, out)
    s.add(*slab(out.buffer(v.RAIL_OUT, quad_segs=16), X0 - RAW, up(v.COVER_FLANGE_T), draft=3, wide=-1, exact=X0))
    s.add(*slab(face.buffer(0.8), X0 - RAW, up(top_face), draft=4, wide=-1, exact=X0, round=6.0), blend=1.5)
    raised = v.step_area(TAB).intersection(face.buffer(-5.5))
    s.add(*slab(raised, up(4.0), up(foot), draft=12, wide=-1, exact=up(foot)))

    # ---- posts under the bolt heads: drafted, swelling out of the shoulder
    for n, h in enumerate(v.HOLES + (E.COVER_BOLT_INSIDE,), 1):
        tall = v.COVER_LUG[v.COVER_BOLT_L[n]]
        r = v.COVER_POST_D.get(n, 20.0) / 2 - 0.2
        s.add(bar(h, X0 - RAW, up(tall + RAW), r + 0.028 * (tall + RAW), r), blend=3.0 if tall > 15 else 1.5)

    # ---- round things on the face
    rd, rh, ed = v.ACCESS_RING
    s.add(bar((0, 0), up(2), v.CRANK_NOSE_BOSS[1] + RAW, v.CRANK_NOSE_BOSS[0] / 2 + 0.6, v.CRANK_NOSE_BOSS[0] / 2 - 0.2), blend=2.5)
    ears = unary_union([disc(v.P, rd / 2)] + [disc(v.polar(v.P, v.ACCESS_PLATE[2], a), ed / 2) for a in v.ACCESS_BOLT_ANGLES]
                       + [LineString([v.polar(v.P, 25.0, a), v.polar(v.P, v.ACCESS_PLATE[2] + 2.5, a)]).buffer(ed / 2, cap_style="square", quad_segs=6) for a in v.ACCESS_BOLT_ANGLES])
    ears = ears.intersection(disc(v.P, 52.0)).buffer(-2.5, quad_segs=8).buffer(5.0, quad_segs=8).buffer(-2.5, quad_segs=8)
    s.add(*slab(ears, up(1), up(rh + RAW), draft=2, wide=-1, exact=up(rh)))
    dr, dh, df = v.TENSIONER_DOME
    axis = lambda p: ((X0, p[0], p[1] + ZC), (X0 + 1.0, p[0], p[1] + ZC))                    # noqa: E731
    s.add(C.turned(*axis(E.TENSIONER_BOLT), [(4, 0), (4, dr + 2.4), (foot, dr + 1.6, 3), (dh - 0.6, dr - 1.5, df), (dh, 0)]), blend=4)
    # the hollow boss: a dome cut off by the cover's own wall, a machined ring on it, a short tube with the thread
    bc, br, _, bh, *_ = v.BULGE
    tr, th, nose = BULGE_TOP
    dome = C.turned(*axis(bc), [(-3, 0), (-3, br + 5.0), (top_face - 1.5, br + 3.0), (20, br - 5.5, 40), (th - 1.0, tr + 1.8, 4), (th + RAW, tr + 0.8), (th + RAW, 0)])
    s.add(C.both(dome, slab(face.buffer(0.5), X0 - 5, up(80), draft=3, wide=-1, exact=X0)[0], 2.0), blend=2.5)
    s.add(bar(bc, up(20), up(bh + 1.0), nose + 0.3, nose))
    # the wading plug's boss lying up the cover from its bottom edge, and the stub on the top edge
    wy, wr, wx, wtop, _ = v.WADING_PLUG
    s.add(C.both(C.rod((up(wx), wy, ZC + E.SUMP_FACE - 6), (up(wx), wy, ZC + wtop), wr + 0.6, wr - 0.4, round=9.0), C.box(X0 - RAW, up(60), -200, 200, ZC - 120, ZC), 0.5), blend=3)
    (qy, qh), q0, q1, qt = PAD
    s.add(bar((qy, qh), X0 - RAW, up(qt), q0, q1, round=0.8), blend=1.5)

    # ---- the tower: a skirt hollow in outline, a plain cylinder, the fins with the ribs they turn into
    skirt = [(foot - 6, 0), (foot - 6, r0), (foot - 0.5, r0)]
    mid = (foot + 0.5 * (hf - foot), r1 + 0.42 * (r0 - r1))
    A = np.array([(foot, r0), mid, (hf, r1)])
    skirt += [tuple(A[0] * (1 - t) * (1 - 2 * t) + A[1] * 4 * t * (1 - t) + A[2] * t * (2 * t - 1)) for t in (0.1, 0.25, 0.4, 0.55, 0.7, 0.85)]
    s.add(C.turned(*axis(F), skirt + [(hf, r1 + 0.6), (ht + RAW, r1), (ht + RAW, 0)]))
    deep_, rib_top = -40.0, v.RIB_TOP
    keep = out.buffer(1.0)

    def rib(p, q, start=0.0):
        """A rib from p to q, as far as the edge of the flange; it runs over the face's shoulder into the bolt posts (their machined seats trim it) and stops at the pump opening's ring."""
        free = LineString([v.polar(p, start, math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))), q]).intersection(keep)
        free = free.difference(ears.buffer(-1.5))
        out_ = []
        for g in getattr(free, "geoms", [free]):
            if g.is_empty or g.length < 2:
                continue
            a = math.hypot(g.coords[0][0] - p[0], g.coords[0][1] - p[1])
            b = math.hypot(g.coords[-1][0] - p[0], g.coords[-1][1] - p[1])
            out_.append(blade(p, q, [(a, deep_), (b, deep_), (b, rib_top), (a, rib_top)], X0, RIB_EDGE))
        return out_

    fins, ribs = [], []
    for toward, elbow, goes_on in v.TOWER_FINS:
        t = v.TOWER_FIN_TOP
        if goes_on is None:                                             # runs out to nothing on the face
            fins.append(blade(F, toward, [(r1 - 6, deep_), (r1 - 6, t), (r1 + 0.3, t, 2), (elbow, foot - 0.6), (elbow, deep_)], X0, RIB_EDGE))
            continue
        if goes_on:
            ribs += rib(F, toward, elbow - 6.0)
        fins.append(blade(F, toward, [(r1 - 6, deep_), (r1 - 6, t), (r1 + 0.3, t, 2), (elbow, rib_top, 34), (elbow + 9, rib_top), (elbow + 9, deep_)], X0, RIB_EDGE))
    edge = keep.buffer(0.5)
    for f in fins:
        s.add(C.both(f, slab(edge, up(3.0), up(90))[0]), blend=1.6)
    for p, q in v.COVER_RIBS:
        ribs += rib(p, q)
    for r in ribs:
        s.add(C.both(r, slab(edge, up(3.0), up(90))[0]), blend=1.6)

    # ---- the hollow behind: a wall's thickness inside the face, deeper behind the step, with the joint's lugs left standing
    hollow = cavity_plan(v, out)
    lugs = [bar(h, X0 - 5, up(30), 9.6, 9.0) for h in v.HOLES] + [bar(E.COVER_BOLT_INSIDE, X0 - 5, up(30), 9.6, 9.0)]
    deep = v.step_area(None).buffer(-2.0).intersection(hollow)
    room = [slab(hollow, X0 - 8, up(top_face - v.COVER_WALL), draft=3, wide=-1, exact=X0, round=3.0)[0]] + slab(deep, X0 - 8, up(foot - v.COVER_WALL), draft=20, wide=-1, exact=up(foot - v.COVER_WALL))
    wall_r = disc(v.P, v.ACCESS_HOLE_D / 2 + 8.5).union(unary_union([disc(v.polar(v.P, v.ACCESS_PLATE[2], a), 8.0) for a in v.ACCESS_BOLT_ANGLES])).buffer(-2, quad_segs=8).buffer(4, quad_segs=8).buffer(-2, quad_segs=8)
    leave = lugs + slab(wall_r, up(1.5), up(30), draft=2, wide=1) + [bar((0, 0), up(3.5), up(30), 47.5)]
    for shape in room:
        for keep_ in leave:
            shape = C.less(shape, keep_)
        s.carve(shape)
    cr0, cr1, ch = v.FAN_TOWER_IN
    s.carve(C.turned(*axis(F), [(-8, 0), (-8, cr0 + 2), (foot - v.COVER_WALL - 0.5, cr0, 2), (ch, cr1), (ch, 0)]))
    s.carve(C.turned(*axis(E.TENSIONER_BOLT), [(-8, 0), (-8, 13.5), (foot - 2, 12.8), (dh - 3.8, 11.0, 4), (dh - 3.8, 0)]))
    # inside the hollow boss: a post with a round end under the thread and four webs
    w = v.COVER_WALL + 0.6
    room = C.turned(*axis(bc), [(-8, 0), (-8, br + 1.5), (8, br, 4), (17, br - 8.0, 20), (th - 5.5, tr - 0.5, 3), (th - 5.5, 0)])
    room = C.both(room, slab(hollow.buffer(-0.5), X0 - 9, up(80), draft=4, wide=-1, exact=X0)[0], 1.5)
    room = C.less(room, C.capsule((up(13.0), bc[0], bc[1] + ZC), (up(60), bc[0], bc[1] + ZC), 8.0, 9.5), 2.0)
    room = C.less(room, bar(E.COVER_BOLT_INSIDE, X0 - 9, up(40), 10.0))
    for a in (72.0, 152.0, 262.0, 350.0):
        room = C.less(room, blade(bc, v.polar(bc, 60, a), [(0, 9), (60, 9), (60, 90), (0, 90)], X0, 3.4, 0.6, 1.0))
    s.carve(room)
    # the drain pocket behind the wading plug's hole
    s.carve(plan([(wy - 7.5, -63.5, 1.5), (wy + 7.5, -63.5, 1.5), (wy + 7.5, -47.0, 1.5), (wy - 7.5, -47.0, 1.5)], X0 - 6, up(6.5)))
    # the flat pockets in the flange's two bottom corners
    rim = out.buffer(v.RAIL_OUT - 3.0)
    for area in (Polygon([(47.0, -110.0), (110.0, -110.0), (110.0, -30.0), (60.0, -38.0)]).intersection(rim).difference(disc((0, 0), v.CRANK_FACE_R + 3.0)).difference(disc(v.HOLES[6], 11.5)),
                 Polygon([(-130.0, -110.0), (-69.0, -110.0), (-73.0, -69.5), (-130.0, -58.0)]).intersection(rim).difference(disc(v.HOLES[7], 12.0))):
        area = area.difference(face.buffer(3.0)).buffer(-1.5).buffer(1.5, quad_segs=6)
        for g in getattr(area, "geoms", [area]):
            if g.area > 25:
                s.carve(*slab(g, up(v.COVER_FLANGE_T - 2.6), up(20), draft=12, wide=1))
    s.soften(concave=1.4, convex=0.6, smooth=0.8)
    return s.solid(simplify=0.03)


# ================================================================ the timing gear housing
BACK_X = 234.5                                   # the cast back of the wall behind the gears: 2 mm in front of the gasket's plane
FLOOR_X = 240.5                                  # its front
RECESS_X = 247.5                                 # [E] how far forward the two recesses in the back go (the photos show them deep; the belt is at 265)
RECESS_WALL = 5.5                                # [E] the wall in front of them: it stands into the tray
END_ROUND = 13.0                                 # [Ph] rounding of the far end's back edge (24 of the real one's 100 mm radius is lost in it and the ring)
TOP_RECESS = [(-284, 271, 5), (-203, 227, 5), (-186, 213, 6), (-169, 235, 6), (-134, 256, 6), (-119, 271, 4)]       # [Ph] the recess under the platform's rear beam (Y, height, corner)
TOP_RIBS = (((-172.0, 241.5), (-259.0, 272.5), 4.6), ((-211.0, 276.0), (-200.0, 226.0), 5.2), ((-203.0, 228.5), (-287.0, 273.0), 5.6))   # [Ph] its three ribs: from, to, thickness
LOW_RECESS = [(-206, 129, 4), (-252, 92.5, 5), (-206, 76, 4)]                       # [Ph] the recess below the pump, beside the block
LOW_RIB = ((-198.0, 119.0), (-226.0, 79.0), 4.4)                                    # [Ph] and its rib
BEAM = (233.0, 293.5, 5.0, 4.2)                  # [Ph] the platform's frame: its back and front along the engine (v10: 236 to 290), thickness of its rear and its front wall
PLATFORM_FLOOR = (276.0, 270.0)                  # [Ph] heights of the floor inside the platform and of the tray's ceiling under it
PLATFORM_DIP = 11.0                              # [Ph] how far the frame's top edge drops, in two straight slopes, to the web in the middle
REAR_PLATE = [(-262, 100), (-258, 87, 5), (-219, 47), (-178, 3, 6), (-170, -6, 8), (-134, -88), (-78, -88), (-78, -40), (-130, 16), (-180, 75)]        # [Ph] the plate that runs on below the tray, level with the block's face, down to the foot
FRONT_PLATE = [(-262, 100), (-243, 79, 6), (-206, 38), (-172, -2, 7), (-150, -14, 4), (-138, 6), (-130, 16), (-180, 75)]                                # [Ph] the thin plate behind the cover's joint; between the two is an open channel
FRONT_PLATE_X = (286.5, 293.5)                   # [Ph]
CHANNEL_RIB = ((-150.0, 43.0), (-214.0, 41.0), 4.2)                                 # [Ph] the one rib across that channel
LEFT_PLATE = [(60, 24), (72, 20), (86, 2, 14), (101, -52, 16), (133, -80, 4), (133, -88), (60, -88)]                       # [Ph] the plate against the block on the manifold side, from the wall down to the foot
STUD_RING = 56.0                                 # [Ph] radius of the ring the pump bolts to (v10: 54)
RING_HOLES = ((25.0, 146.0, 268.0), 47.0, 5.6, 8.0)                                 # [Ph] three small blind holes in it: angles, radius, diameter, depth


def dished(v, y0, y1, top):
    """Outline (Y, height) of the platform's frame seen from the front: level ends, two straight slopes down to the middle."""
    end = v.PLATFORM_ENDS[0]
    ym = (y0 + y1) / 2
    return [(y0, 262), (y0, top), (y0 + end, top), (y0 + end + 1.0, top - 1.2), (ym - 6, top - PLATFORM_DIP, 30), (ym + 6, top - PLATFORM_DIP, 30), (y1 - end - 1.0, top - 1.2), (y1 - end, top), (y1, top), (y1, 262)]


def housing(v, out, face2, seats, inside_bolts, voxel):
    """The rough casting of the housing. face2: the face on the block (and so the gasket); seats: [(bolt, X of its head's seat)]."""
    JOINT, BACK = v.JOINT, v.BACK
    P, TB, ID, CAM = v.P, v.TB, v.ID, v.C
    s = C.Casting((BACK - RAW - 1, -376, ZC - 92), (JOINT + RAW, 142, ZC + 312), voxel)
    tray = out.buffer(-v.WALL_IN, quad_segs=16)
    pump = round_the_pump(v, 91.0, (ARC[1][0], ARC[1][1] - 7.5))
    room = out.buffer(-v.WALL_IN - v.WALL_T, quad_segs=16).intersection(pump).buffer(-9, quad_segs=12).buffer(18, quad_segs=12).buffer(-9, quad_segs=12)
    top_back, low_back = (Polygon([tuple(q) for q in C.outline(k)]) for k in (TOP_RECESS, LOW_RECESS))

    # ---- the tray, its far end well rounded behind, sharper where it lies along the block
    s.add(*[C.both(q, C.box(200, 400, -400, -196, 0, 900)) for q in slab(tray, BACK_X, JOINT + 30, round=END_ROUND)])
    s.add(*[C.both(q, C.box(200, 400, -210, 200, 0, 900)) for q in slab(tray, BACK_X, JOINT + 30, round=4.0)])
    corner = v.HOLES[0]                                     # [Ph] the square block of metal round bolt 1, its top a flat shelf beside the platform
    s.add(plan([(corner[0] - 12, corner[1] - 34), (corner[0] - 11, corner[1] + 7.5, 4), (corner[0] + 22, corner[1] + 7.5), (corner[0] + 22, corner[1] - 34)], 243, JOINT + RAW, draft=2, wide=1, round=3), blend=6)
    s.add(*slab(out.buffer(v.RAIL_OUT, quad_segs=16), JOINT - 4.5, JOINT + RAW), *slab(out.buffer(v.RAIL_OUT - 0.6, quad_segs=16), JOINT - 17, JOINT - 4, draft=27, wide=1, exact=JOINT - 4), blend=2)      # the wall flares out to the joint

    # ---- the plates and the channel below, the foot on the pump side
    s.add(plan(REAR_PLATE, BACK_X - 1.0, FLOOR_X), plan(FRONT_PLATE, *FRONT_PLATE_X), blend=4)
    (a, b, t) = CHANNEL_RIB
    s.add(plan(LineString([a, b]).buffer(t / 2, cap_style="flat").exterior.coords[:-1], FLOOR_X - 3, FRONT_PLATE_X[0] + 3), blend=3)
    sump = E.SUMP_FACE
    wall = lambda x, w: [(x, y + ZC * 0, h + ZC) for y, h in w]                                       # noqa: E731
    s.add(C.hull(wall(BACK_X - 1, [(-169, -4), (-161, -4), (-133.5, sump - RAW), (-126, sump - RAW)]) + wall(FRONT_PLATE_X[1], [(-166.5, -6), (-159.5, -6), (-124, sump - RAW), (-117, sump - RAW)]), round=1.5), blend=4)       # the foot's slanting outer wall
    foot = [(BACK_X - 1, -133.5), (254, -133.5, 6), (291, -121, 8), (293.5, -76), (BACK_X - 1, -76)]
    s.add(C.prism("Z", foot, ZC + sump - RAW, ZC + sump + 8.5, draft=5, wide=-1), blend=4)
    s.add(C.box(BACK_X - 1, 253, -130, -80, ZC + sump - RAW, ZC + sump + v.SUMP_FLANGE_T), blend=4)
    # ---- the foot on the manifold side: a web from the tray's wall out to the last sump bolt, under the long bolt's column
    m = [(BACK_X - 1, 60), (296, 60), (294, 74, 6), (268, 100, 10), (252, 133, 6), (BACK_X - 1, 133)]
    s.add(C.prism("Z", m, ZC + sump - RAW, ZC + sump + 9.0, draft=5, wide=-1), blend=4)
    s.add(C.box(BACK_X - 1, 252, 80, 133, ZC + sump - RAW, ZC + sump + v.SUMP_FLANGE_T), blend=4)
    s.add(plan(LEFT_PLATE, BACK_X - 1, FLOOR_X), blend=4)
    lb = E.HOUSING_BOLTS[8]
    s.add(C.hull([(x, y, ZC + h) for x, y, h in ((236, lb[0] - 3, sump), (236, lb[0] + 3, sump), (236, lb[0] - 3, lb[1]), (236, lb[0] + 3, lb[1]), (284, lb[0] - 2.5, lb[1]), (284, lb[0] + 2.5, lb[1]), (268, lb[0] - 2.5, sump), (268, lb[0] + 2.5, sump))], round=1), blend=4)
    s.add(C.box(FLOOR_X - 2, JOINT + RAW, -80 - v.RAIL_OUT, 66 + v.RAIL_OUT, ZC + sump - RAW, ZC + sump + v.SUMP_FLANGE_T + 2), blend=2)

    # ---- the face on the block: a low land behind, thicker where it reaches outside the tray, swelling round the bolts
    s.add(*slab(face2, BACK - RAW, FLOOR_X - 1.0))
    s.add(*slab(face2.difference(tray).buffer(-1.0), BACK_X, FLOOR_X, draft=8, wide=-1), blend=6)
    whole = face2.union(tray)
    gaps = [Polygon(r) for g in getattr(whole, "geoms", [whole]) for r in g.interiors]                                  # no windows between the wall and the bolts beside it
    left = Polygon([(0, -44), (120, -44), (120, 300), (-60, 300)])                                                         # [Ph] on the manifold side the wall swells out toward the block, like a second, softer step
    s.add(*[k for g in gaps if g.area > 5 for k in slab(g.buffer(1.0), BACK_X, FLOOR_X)])
    s.add(*[k for k in slab(unary_union(gaps + [face2, Polygon([tuple(q) for q in C.outline(LEFT_PLATE)])]).difference(tray).intersection(left).buffer(-3.5), BACK_X, 247, draft=22, wide=-1)], blend=8)

    # ---- the platform: a frame with two solid ends, crossed webs, standing over the tray; its rear wall is a deep beam
    y0, y1, _, _, top = v.HOUSING_PLATFORM
    end, across, along, sw, sl = v.PLATFORM_ENDS
    x0, x1, wb, wf = BEAM
    floor, ceiling = PLATFORM_FLOOR
    ym, xm = (y0 + y1) / 2, (v.HOUSING_PLATFORM[2] + v.HOUSING_PLATFORM[3]) / 2
    crown = lambda extra: plan(dished(v, y0, y1, top) if not extra else [(y0 - 5, 200), (y0 - 5, top + 20), (y1 + 5, top + 20), (y1 + 5, 200)], x0 - 5, x1 + 5)      # noqa: E731
    body = C.prism("Z", [(x0, y0, 9), (x1, y0, 1.5), (x1, y1, 1.5), (x0, y1, 9)], ZC + 266, ZC + top + RAW, draft=1, wide=-1, exact=ZC + top)
    frame = C.both(body, plan([(p[0], p[1] + (RAW if p[1] == top else 0), *p[2:]) for p in dished(v, y0, y1, top)], x0 - 5, x1 + 5))
    s.add(frame, blend=3)
    a, b = y0 + end, y1 - end
    inner = Polygon([(x0 + wb, a), (x1 - wf, a), (x1 - wf, b), (x0 + wb, b)])
    webs = unary_union([LineString([(x0 + wb, a + 2), (x1 - wf, b - 2)]).buffer(1.9), LineString([(x1 - wf, a + 2), (x0 + wb, b - 2)]).buffer(1.9), LineString([(x0, ym - 1.0), (x1, ym + 1.0)]).buffer(1.8),
                        Point((x0 + x1) / 2, ym).buffer(4.5)])
    holes = inner.difference(webs).buffer(-1.0).buffer(1.0, quad_segs=6)
    slots = [LineString([(xm - (sl - sw) / 2, y), (xm + (sl - sw) / 2, y)]).buffer(sw / 2, quad_segs=12) for y in (ym - across / 2, ym + across / 2)]
    lugs = [C.capsule((JOINT - v.LUG_L - 14, h[0], h[1] + ZC - 1), (JOINT + 8, h[0], h[1] + ZC), 9.0, 9.6) for h in v.HOLES[:2]]
    for g in list(holes.geoms) + slots:
        q = C.prism("Z", [tuple(p) for p in g.simplify(0.05).exterior.coords[:-1]], ZC + floor, ZC + top + 20, draft=1.0, wide=1, exact=ZC + top - 2, round=3)
        for lug in lugs:                                                        # bolts 1 and 2's lugs run on inside the frame
            q = C.less(q, lug)
        s.carve(q)

    # ---- lugs of the cover's bolts outside the wall: half round, drafted, with a round end; the long bolts' columns run right through
    for h in v.HOLES:
        if h in v.LONG:
            s.add(bar(h, BACK - RAW, JOINT + RAW, 9.0), blend=3)
        else:
            s.add(C.rod((JOINT - v.LUG_L - 6, h[0], h[1] + ZC), (JOINT + RAW, h[0], h[1] + ZC), 8.2, 9.4, round=7.0), blend=3)
    s.add(bar(E.COVER_BOLT_INSIDE, BACK - RAW, JOINT + RAW, 9.2, 8.6))

    # ---- the hollow in front, the wall standing forward over the two recesses in the back
    hollow = slab(room, FLOOR_X, JOINT + 30, draft=0.8, wide=1, round=9.0)
    under = C.box(200, JOINT + 40, y0 - 40, y1 + 8, ZC + ceiling, ZC + 330, round=3)                                    # the ceiling is lower under the platform
    kept = [under] + [C.prism("X", [(p[0], p[1] + ZC) for p in q.buffer(RECESS_WALL, quad_segs=8).exterior.coords[:-1]], BACK_X, RECESS_X + RECESS_WALL, draft=14, wide=-1, exact=RECESS_X + RECESS_WALL, round=3) for q in (top_back, low_back)]
    kept += [C.rod((JOINT - v.LUG_L - 6, h[0], h[1] + ZC), (JOINT + 40, h[0], h[1] + ZC), 8.2, 9.4, round=7.0) for h in v.HOLES if h not in v.LONG]
    kept += [bar(h, BACK - 5, JOINT + 40, 9.0) for h in v.LONG] + [bar(E.COVER_BOLT_INSIDE, BACK - 5, JOINT + 40, 9.2, 8.6)]
    s.add(*kept[1:3])
    for q in hollow:
        for k in kept:
            q = C.less(q, k, 1.5)
        s.carve(q)
    # ---- inside: seals' bosses, the pump, pads, bolt bosses, ribs, the oil passage
    ring = lambda p, x0_, x1_, r, **k: s.add(bar(p, x0_, x1_, r + 0.02 * (x1_ - x0_), r), **k)                          # noqa: E731
    pump_back = BACK + v.OIL_PUMP_PLATE_T
    s.add(bar(v.K, pump_back - RAW, FLOOR_X + 11.5, v.OIL_PUMP_BODY_D / 2 + 0.6, v.OIL_PUMP_BODY_D / 2 - 0.3), blend=3)
    ring(v.K, FLOOR_X + 6, v.CRANK_BOSS_X + RAW, v.CRANK_BOSS_D / 2, blend=4)
    w, hgt, px, rise = v.CAM_PAD
    oval = LineString([(CAM[0] - (w - hgt) / 2, CAM[1] + rise), (CAM[0] + (w - hgt) / 2, CAM[1] + rise)]).buffer(hgt / 2, quad_segs=24)
    s.add(*slab(oval, BACK_X, px, draft=6, wide=-1, exact=px), blend=3)
    ring(CAM, BACK_X + 0.5, v.CAM_BOSS_X + RAW, v.CAM_BOSS_D / 2, blend=4)
    ring(P, BACK_X, FLOOR_X + v.PUMP_RING_H + 1.0, v.PUMP_RING_D / 2, blend=2)
    for q in E.PUMP_STUDS:
        ring(q, FLOOR_X, FLOOR_X + v.PUMP_RING_H + 5.0, 7.5, blend=2)
    ring(ID, FLOOR_X - 2, v.PAD_X + RAW, v.IDLER_PAD_D / 2, blend=3)
    ring(TB, FLOOR_X - 2, v.PAD_X + RAW, v.TENSIONER_PAD_D / 2, blend=3)
    for q, seat in seats:
        if seat > FLOOR_X + 20:
            s.add(bar(q, BACK - RAW, seat + RAW, 10.4, 9.0), blend=4)
        elif q not in inside_bolts:
            s.add(bar(q, BACK - RAW, seat + RAW, v.BOSS_D / 2 + 1.0), blend=3)
        else:
            s.add(bar(q, BACK_X, seat + (RAW if seat > FLOOR_X + 0.5 else 0.0), v.BOSS_D / 2 + 1.2, v.BOSS_D / 2 + 0.6), blend=3)
    ribs = unary_union([LineString(r).buffer(v.RIB_T / 2 - 0.2) for r in v.RIBS] + [LineString([v.polar(P, v.PUMP_RIBS[1], 360.0 * k / v.PUMP_RIBS[0] + 20), v.polar(P, v.PUMP_RIBS[2], 360.0 * k / v.PUMP_RIBS[0] + 20)]).buffer(v.RIB_T / 2 - 0.2)
                                                                                    for k in range(v.PUMP_RIBS[0])])
    ribs = ribs.intersection(room.buffer(-0.5)).difference(unary_union([disc(q, v.BOSS_D / 2 + 1) for q in inside_bolts] + [disc(TB, v.TENSIONER_PAD_D / 2)]))
    s.add(*slab(ribs, FLOOR_X - 2, FLOOR_X + v.RIB_H, draft=6, wide=-1), blend=1.5)
    path = [(FLOOR_X + v.OIL_PASSAGE_UP, y, h + ZC) for y, h in C.outline([(p[0], p[1], 14.0 if 0 < i < len(v.OIL_PASSAGE) - 1 else 0) for i, p in enumerate(v.OIL_PASSAGE)])[:]]
    s.add(C.tube(path, v.OIL_PASSAGE_D / 2), blend=2)
    # the chamber the oil pick-up feeds, boxed in from the belt case and open to the sump; the relief valve's column and the pipe's boss in it
    cy0, cy1, ctop, cfront, cwall = E.OIL_INLET_CHAMBER
    s.add(C.box(FLOOR_X - 2, cfront + cwall + 2.0, cy0 - cwall - 2.5, cy1 + cwall + 2.5, ZC + sump - RAW, ZC + ctop + cwall + 2.8, round=2), blend=3)
    s.carve(C.less(C.box(BACK - 5, cfront, cy0, cy1, ZC + sump - 10, ZC + ctop, round=2), bar(v.K, BACK_X - 3, cfront + 3, v.OIL_PUMP_BODY_D / 2 + 3.2), 2.0))
    rx, ry, _, rcol = E.RELIEF_VALVE
    rz0, rz1 = E.RELIEF_VALVE_Z
    s.add(C.both(C.rod((rx, ry, ZC + rz0 - RAW), (rx, ry, ZC + rz1 + 2.0), rcol / 2), C.box(pump_back - RAW, rx + rcol, ry - rcol, ry + rcol, 0, 900)), blend=1.0)
    bx0, bx1, by0, by1, btop = E.OIL_INLET_BOSS
    s.add(C.box(bx0 - 1.2, bx1 + 1.8, by0 - 0.5, by1 + 0.5, ZC + E.OIL_INLET[3] - RAW, ZC + btop, round=1.0))
    # metal round the blind holes: the sump's three front bolts, the locating pins, the idler's stud
    for x, y in E.SUMP_BOLTS_HOUSING[:3]:
        s.add(C.rod((x, y, ZC + sump), (x, y, ZC + sump + v.SUMP_HOLE_DEPTH + 4.5), 9.0, 8.0), blend=3)
    for q in E.HOUSING_DOWELS:
        s.add(bar(q, BACK_X, FLOOR_X + 5.0, 8.5, 7.5), blend=2)
    s.add(bar(ID, BACK + 0.7, FLOOR_X, 9.0))
    # ---- the two recesses from behind, with their ribs
    outside = lambda q: q.difference(face2.buffer(0.5))                                                                 # noqa: E731
    s.carve(*[k for q in (top_back, low_back) for k in slab(outside(q), BACK - 10, RECESS_X, draft=9, wide=-1, exact=BACK_X, round=3)])
    beam_top = ZC + floor
    for (a, b, t) in TOP_RIBS + (LOW_RIB,):
        line = LineString([a, b]).buffer(t / 2, cap_style="flat")
        s.add(C.both(plan(line.exterior.coords[:-1], BACK_X - 1.0, RECESS_X + 1, draft=2.0, wide=1), C.box(200, 260, -330, -120, ZC + 60, beam_top)), blend=2.5)
    # the skin dips below the lowest rib and beside the block, so the pump's ring stands clear of it
    s.carve(C.capsule((BACK_X - 7.0, -214, ZC + 226), (BACK_X - 7.5, -272, ZC + 256), 9.5, 8.5), C.capsule((BACK_X - 6.5, -205, ZC + 194), (BACK_X - 6.5, -207, ZC + 146), 9.0, 9.0), blend=5)
    s.add(C.capsule((FLOOR_X, -214, ZC + 226), (FLOOR_X, -272, ZC + 254), 4.5), C.capsule((FLOOR_X, -205, ZC + 200), (FLOOR_X, -207, ZC + 140), 4.5), blend=4)      # and stands forward there inside
    step = plan([(-279, 274, 2), (-288, 262, 5), (-318, 236, 10), (-334, 226, 4), (-400, 214), (-400, 330), (-291, 330)], BACK_X - 5, BACK_X + 20, draft=6, wide=1, exact=BACK_X)
    s.add(C.both(step, slab(tray.buffer(0.9), BACK_X - 1.7, JOINT, round=END_ROUND)[0]))                                                                    # the beam runs out as a low step along the shoulder
    s.carve(C.capsule((BACK_X - 2.5, -279, ZC + 268), (BACK_X - 3.0, -293, ZC + 250), 5.0, 3.8), blend=1.5)                                                  # and a short groove beside it
    s.add(bar(P, v.PUMP_FACE_X - RAW, FLOOR_X, STUD_RING, STUD_RING + 1.2))
    # the coolant pump's housing stands on the block close beside the wall in three places: nothing may swell out there
    solid_plan = unary_union([face2, tray] + gaps + [disc(h, 9.2) for h in v.HOLES[2:5]] + [LineString([v.HOLES[2], v.HOLES[3], v.HOLES[4]]).buffer(v.RAIL_OUT - 1.0)])
    for zone in (Polygon([(-50, 244), (60, 200), (60, 300), (-50, 300)]), Polygon([(20, 135), (80, 135), (80, 215), (20, 215)]), Polygon([(54, 42), (90, 42), (90, 84), (54, 84)])):
        s.carve(*[k for g in [zone.difference(solid_plan.buffer(-0.2))] for k in slab(g, BACK - 6, JOINT - 14)], blend=1.0)
    s.soften(concave=2.5, convex=1.1, smooth=1.0)
    return s.solid(simplify=0.04)
