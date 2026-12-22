"""The castings at the back of the engine as they come out of the mould: the flywheel housing, the starter's drive end housing, the vacuum
pump's body and its cover. Sculpted with partlib.casting; rear.py cuts the machined faces, bores and holes afterwards and holds all measured
numbers that other parts hang on (it passes itself in as `r`, so nothing is written twice).

Read off the photos of the bare parts laid flat through their solved cameras (reference/photos/solved): [Ph] below.
Set REAR_COARSE=1 in the environment for a quick, coarse grid while shaping.
"""
import math
import os

import numpy as np
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union

from partlib import casting as C

import tdi300 as E

ZC = E.CRANK_Z
RAW = 2.5                       # stock left on every face that is machined


def grid(fine):
    return fine * (1.7 if os.environ.get("REAR_COARSE") else 1.0)


# ----------------------------- shared shapes -----------------------------
def ring_of(shape):
    """The outer edge of a shapely shape as an outline."""
    return [tuple(p) for p in np.array(shape.exterior.coords)[:-1]]


def disc(p, rad):
    return Point(*p).buffer(rad, 24)


def web(*discs):
    """The outline round some discs [((u, v), radius)]."""
    return unary_union([disc(p, q) for p, q in discs]).convex_hull


def flow(shape, inside, outside=0.0):
    """Inside corners of an outline rounded by one radius, outside corners by the other."""
    s = shape.buffer(inside, 16).buffer(-inside, 16)
    return s.buffer(-outside, 16).buffer(outside, 16) if outside else s


def polar(rad, deg, at=(0.0, 0.0)):
    return (at[0] + rad * math.cos(math.radians(deg)), at[1] + rad * math.sin(math.radians(deg)))


def beam(p, q, w):
    """A flat bar from p to q, w wide, square ends."""
    return ring_of(LineString([p, q]).buffer(w / 2, cap_style=2))


def arc_band(r0, r1, a0, a1, step=3.0):
    n = max(2, int(abs(a1 - a0) / step))
    a = [a0 + (a1 - a0) * k / n for k in range(n + 1)]
    return [polar(r1, t) for t in a] + [polar(r0, t) for t in a[::-1]]


def half(p0, n):
    """Everything on the side of the plane through p0 that n points to."""
    p0, n = np.array(p0, float), np.array(n, float)
    n = n / np.linalg.norm(n)
    return C.Shape((-1e3, -1e3, -1e3), (1e3, 1e3, 2e3), lambda x, y, z: -((x - p0[0]) * n[0] + (y - p0[1]) * n[1] + (z - p0[2]) * n[2]))


# ----------------------------- flywheel housing (engine's frame, heights above the crank) -----------------------------
FACE = E.BLOCK_REAR_X
RIM = -326.0
BELL = ((-253.0, 184.5, 3), (-268.0, 201.5, 14), (-285.0, 202.8), (-316.0, 204.3, 1), (-317.0, 209.0))            # [Ph] outside of the bell: X, radius, rounding. Nearly a cylinder, with a round shoulder in front (block/08)
HOLLOW = ((-258.0, 0.0), (-258.0, 166.0, 8), (-265.0, 179.0, 8), (-277.0, 188.4, 6), (-300.0, 191.0), (-318.0, 193.0), (-335.0, 193.0), (-335.0, 0.0))       # its inside
TOPS = ((-267.0, 0.0), (-267.0, 172.0, 6), (-277.0, 185.5, 6), (-300.0, 187.0), (-323.0, 193.2), (-340.0, 193.2), (-340.0, 0.0))                          # how far in the ribs stand
TOP = -85.0                     # [Ph] height of the lip under which the front wall lies back
CORE = ((-255.0, 0.0), (-255.0, 178.0), (-278.0, 197.0), (-321.0, 198.5), (-321.0, 0.0))      # where the inner ribs root
PITS = (12.0, 16.0, 19.0, 23.0, 16.0)      # [E] depth of the five pits in the pad: the middle ones are black holes in the photos, and the hump behind has room for them
OPEN_R, OPEN_LOW, OPEN_CORNER = 105.0, -68.0, 7.0
PLATE_CAM = [(-150, 46), (-163, 40, 6), (-168.5, 20, 8), (-169.5, -52, 8), (-160, -68, 5), (-146, -48), (-154, -28.5, 2), (-117, -20.5), (-117, -13.5), (-136, -16, 3), (-141.5, -5, 4), (-150.5, 2.5, 3), (-155, 9.5, 2), (-149, 14)]     # [Ph] the flat-topped web between the two lower bolts on the cam side, with the finger that curls into its pocket


def yz(points):
    return [(p[0], p[1] + ZC, *p[2:]) for p in points]


def along(points, x0, x1, **k):
    """An outline (Y, height above the crank) pushed along the engine."""
    return C.prism("X", yz(points), x0, x1, **k)


def turned(points, at=(0.0, 0.0)):
    """Points (X, radius) turned about the line along the engine through (Y, height above the crank)."""
    return C.turned((0.0, at[0], ZC + at[1]), (1.0, at[0], ZC + at[1]), points)


def pin(p, x0, x1, r0, r1=None, **k):
    return C.rod((x0, p[0], ZC + p[1]), (x1, p[0], ZC + p[1]), r0, r1, **k)


def d_outline(rad, low, corner):
    return [polar(rad, a) for a in range(0, 181, 5)] + [(-rad, low, corner), (rad, low, corner)]


def housing(r):
    """The flywheel housing, with stock on its front face, its rear faces and the bosses of the six bolts."""
    studs, plain, hole_r, _ = r.FH_HOLES
    small = r.FH_SMALL_HOLE[0]
    sa = r.SA
    ears = r.starter_holes_global()
    plate_x = r.FH_PLATE[0]
    s = C.Casting((RIM - RAW, -214, ZC - 216), (FACE + RAW, 238, ZC + 236), grid(0.9))
    _, sx0, sx1, st = r.FH_SKIRT
    skirt = lambda back: half((sx0 - back, 0, ZC + TOP), (-95.0, 0, sx0 - sx1))              # noqa: E731  behind the front wall below the lip: X falls from sx0 at the lip to sx1 95 lower
    above = half((0, 0, ZC + TOP), (0, 0, 1))

    # ---- the bell: closed in front, its lower front lying back
    out = [(FACE + RAW, 0.0), (FACE + RAW, 183.5)] + list(BELL) + [(RIM - RAW, 209.0), (RIM - RAW, 0.0)]
    bell = turned(out)
    s.add(C.both(bell, above), C.both(bell, skirt(0.0), round=9.0))
    # the plate on the engine's rear face: the starter's flange with three ears, and the pad on top
    pad = flow(Polygon(r.FH_BRACKET).union(unary_union([disc(q, 13.0) for q in r.FH_BRACKET_HOLES])), 5.0, 3.0)
    flange = unary_union([web((sa, r.ST_BOSS[0]), ((111.0, 150.0), 20.0), ((168.0, 30.0), 12.0))] + [web((q, 13.0), (polar(58.0, g, sa), 17.0)) for (q, _), (g, _) in zip(ears, r.ST_HOLES)])
    plate = flow(unary_union([pad, flange, disc((0, 0), 178.0)]), 9.0).difference(Polygon([(-300, TOP + 2), (300, TOP + 2), (300, -300), (-300, -300)]))
    s.add(along(ring_of(plate), plate_x, FACE + RAW, draft=2, wide=1, exact=FACE), blend=5)
    s.add(turned([(plate_x + 2, 0), (plate_x + 2, r.ST_BOSS[1], 3), (RIM - RAW, r.ST_BOSS[2] + 0.5), (RIM - RAW, 0)], sa), blend=9)
    # swellings over the gearbox's bolts, each running out forward in a sharp little fin [Ph: block/08]
    for a in studs + plain + (small,):
        q = lambda x, rad: (x, polar(rad, a)[0], ZC + polar(rad, a)[1])           # noqa: E731,B023
        s.add(C.capsule(q(-313.0, 197.3), q(-303.0, 197.6), 10.3, 9.8), blend=2.5)
        if a < 220.0 or a > 320.0:
            s.add(C.capsule(q(-300.0, 203.5), q(-271.0, 202.2), 4.6, 1.8), blend=1.5)
    # the hump that carries the pad on top: a sloping roof from the pad's upper edge down to the rim, with a ridge either side [Ph: block/08]
    pt = lambda x, *yv: [(x, y, ZC + v) for y, v in yv]                          # noqa: E731
    lo = plate_x + 4.0
    s.add(C.hull(pt(lo, (69, 225), (-27, 230), (69, 170), (-27, 170)) + pt(-316.0, (80, 188), (-13, 203), (70, 170), (-13, 170)), round=1.5), blend=3)
    s.add(C.hull(pt(lo, (-26, 229), (-60, 212), (-80, 186), (-26, 165), (-75, 155)) + pt(-314.0, (-13, 202), (-84, 184), (-60, 160)), round=1.5), blend=4)
    s.add(C.hull(pt(lo, (68, 224), (99, 211), (110, 188), (60, 165), (100, 150)) + pt(-314.0, (79, 187), (97, 176), (70, 160)), round=1.5), blend=5)
    for q in r.FH_BRACKET_HOLES:                                               # flats for the bolt heads
        s.carve(pin(q, plate_x - 45.0, plate_x - 0.5, 14.0, 11.5, round=1.5))

    # ---- the front below the lip: the fan of ribs, running over the shoulder and down the bell; the timing hole's boss
    proud = C.both(turned([(FACE + RAW, 0), (FACE + RAW, 187.0), (-253.0, 188.0, 3), (-268.0, 205.5, 14), (-318.0, 209.0), (-318.0, 0)]), skirt(-4.6), round=11.0)
    for k, a in enumerate(r.FH_FAN_OUT):
        start = (TOP + 6) / math.sin(math.radians(a))
        bar = along(beam(polar(start, a), polar(215.0, a), 5.0), RIM + 6, FACE, draft=2.0, wide=-1, exact=-256.0)
        lim = half((0, 0, ZC + TOP + 5), (0, 0, -1))
        piece = C.both(C.both(bar, proud), lim)
        if k in (0, len(r.FH_FAN_OUT) - 1):
            piece = C.both(piece, half((-270.0, 0, 0), (1, 0, 0)))
        s.add(piece, blend=1.5)
    (ty, tv), tr, _ = r.FH_TIMING
    s.add(pin((ty, tv), -268.0, r.skirt_x(tv) + 5.0 + 1.5, tr + 1.0, tr), blend=4)

    # ---- the two ears low down: corner, side wall, sloping web, back wall, two long bosses
    ey, evs, _, er, erear = r.FH_EARS
    mid = sum(evs) / 2
    for g in (1.0, -1.0):
        m = lambda pts: [(g * p[0], *p[1:]) for p in pts]                         # noqa: E731,B023
        s.add(along(m([(150, -89), (150, -50), (174, -58, 10), (188.5, -75, 5), (188.5, -89)]), -263.0, FACE + RAW, round=1.0), blend=4)
        s.add(along(m([(182.0, -72), (188.5, -72), (185.0, -156), (178.0, -156)]), -300.0, FACE + RAW), blend=4)
        s.add(along(m([(180, -78), (184, -190), (168, -203), (88, -188), (130, -138)]), -300.0, -293.0, round=1.5), blend=6)
        base = along(m([(170, -205.6), (170, -197.0), (118, -188.0), (84, -178), (74, -192), (100, -198)]), -301.0, -250.0)
        slope = C.prism("Z", [(-302.0, g * 58), (-289.0, g * 74, 8), (-253.0, g * 158, 8), (-249.0, g * 176), (-302.0, g * 176)], ZC - 215, ZC - 150)
        s.add(C.both(base, slope, round=2.0), blend=6)
        kidney = flow(web(((g * ey, evs[0]), er + 0.4), ((g * ey, evs[1]), er + 0.4)).difference(disc((g * (ey - 22.5), mid), 13.0)), 1.0, 4.0)
        s.add(along(ring_of(kidney), -272.0, FACE + RAW, draft=1.5, wide=-1, exact=FACE), blend=3)
        for v in evs:
            s.add(pin((g * ey, v), erear - RAW, -262.0, er - 0.6, er + 0.6), blend=4)
        s.add(along(m([(ey - 1, mid - 20), (ey + 11, mid - 20), (ey + 11, mid + 20), (ey - 1, mid + 20)]), erear + 9.0, -262.0, round=2.0), blend=4)
    wx, wy, wr, _, _ = r.FH_WADING
    s.add(C.rod((wx, wy, ZC - r.FH_RIM[2] + 1.0 - RAW), (wx, wy, ZC - 192.0), wr, wr + 2.5), blend=7)

    # ---- the hollow
    inner = turned(HOLLOW)
    s.carve(C.both(inner, half((0, 0, ZC + TOP + 7), (0, 0, 1))), C.both(inner, skirt(st), round=5.0))
    s.carve(C.both(pin(sa, RIM - 10, -300.0, 38.0), turned([(-340, 0), (-340, 191), (-300, 189), (-300, 0)])))

    # ---- what stands in it: ribs along the wall and up the bell, the round rib, the band round the opening
    core = turned(CORE)
    upper = C.both(C.less(core, turned(TOPS)), half((0, 0, ZC + TOP + 5), (0, 0, 1)))
    low_hollow = C.both(turned([(-250.0, 0), (-250.0, 170.0), (-277.0, 185.5, 8), (-300.0, 187.0), (-323.0, 193.2), (-340.0, 193.2), (-340.0, 0)]), skirt(st + 4.4), round=6.0)
    lower = C.both(C.less(C.both(core, skirt(3.0), round=6.0), low_hollow), half((0, 0, ZC + TOP + 9), (0, 0, -1)))
    bar = lambda a, r0, r1, w: along(beam(polar(r0, a), polar(r1, a), w), RIM + 4, -252.0, draft=1.2, wide=1, exact=-266.0)          # noqa: E731
    for a, r0, r1 in r.FH_SPOKES:
        s.add(C.both(bar(a, r0, 199.0 if r1 > 170 and abs(a - 22.0) > 1 else r1, 4.4), upper))
    for k, a in enumerate(r.FH_FAN):
        start = (TOP + 8) / math.sin(math.radians(a))
        s.add(C.both(bar(a, start, 145.0, 5.0), lower), C.both(bar(a, 143.0, 199.0, 4.2), lower))
    rr, rw = r.FH_RING_RIB
    for a0, a1 in ((62.0, 128.0), (133.0, 164.0), (-18.0, 18.0)):
        s.add(C.both(along(arc_band(rr - rw / 2, rr + rw / 2, a0, a1), -290.0, -252.0, draft=1.5, wide=1, exact=-267.0), upper))
    s.add(C.both(along(arc_band(rr - rw / 2, rr + rw / 2, 208.0, 332.0), -290.0, -252.0, draft=1.5, wide=1, exact=-267.0), lower))
    for y0, y1, v in ((118.0, 162.0, -73.0), (-118.0, -160.0, -72.0)):           # the shelf either side of the opening's lower corners
        s.add(C.both(along(beam((y0, v), (y1, v), 4.5), -290.0, -252.0, draft=1.5, wide=1, exact=-267.0), upper))
    b = E.FLYWHEEL_HOUSING_BOLTS
    s.add(along(beam(b[0], b[2], 5.0), -266.2, -254.0, draft=2, wide=1))
    s.add(along(d_outline(OPEN_R + r.FH_OPENING[2], OPEN_LOW - r.FH_OPENING[2] - 1.0, 9.0), -267.0, -254.0, draft=3, wide=1))
    s.add(along(PLATE_CAM, -266.8, -254.0, draft=3, wide=1))
    s.add(pin(sa, -267.3, -254.0, r.ST_BOSS[1] - 1.0, r.ST_BOSS[1] + 1.0))
    for q in b:
        s.add(pin(q, r.FH_TOPS - 0.6 - RAW, -254.0, r.FH_PAD[0], r.FH_PAD[0] + 1.5))
    for q in E.FLYWHEEL_HOUSING_FRONT_BOLTS:
        s.add(pin(q, r.FH_TOPS - 0.3, -254.0, r.FH_FRONT_BOSS, r.FH_FRONT_BOSS + 1.0))
    s.add(pin(r.FH_CAM[0], FACE - 12.0, -254.0, r.FH_CAM[1] + 2.0, r.FH_CAM[1] + 6.0), blend=4)      # the front pocket shows as a bulge
    # the pillars behind the gearbox's bolts: a flat inner face, spreading into the wall and the floor
    within = C.both(turned([(FACE, 0), (FACE, 176), (-283.0, 197.0), (RIM - RAW, 201.0), (RIM - RAW, 0)]), skirt(3.5), round=9.0)
    keep = pin(sa, RIM - 10, -262.0, r.ST_NOSE[3] + 1.0)
    for a in studs + plain + (small,):
        c, d = np.array((math.cos(math.radians(a)), math.sin(math.radians(a)))), np.array((-math.sin(math.radians(a)), math.cos(math.radians(a))))
        low = 225.0 < a < 315.0
        foot = -270.0 if low else -277.0
        pts = [(x, *(c * rad + d * t + (0, ZC))) for x, rad, w in ((RIM - RAW, 184.0, 7.2), (RIM - RAW, 198.0, 13.0), (-290.0, 184.0, 7.8), (foot, 198.0, 15.5), (foot - 3.0, 186.0 if not low else 180.0, 9.0)) for t in (-w, w)]
        s.add(C.both(C.less(C.hull(pts, round=1.2), keep), within), blend=2.5)
    # ---- holes that are cast: the opening, the pocket in the front face, the pits of the pad
    s.carve(along(d_outline(OPEN_R, OPEN_LOW, OPEN_CORNER), -290.0, FACE + 8, draft=0.6, wide=-1, exact=FACE))
    s.carve(pin(r.FH_CAM[0], FACE - r.FH_CAM[2], FACE + 8, r.FH_CAM[1] - 2.5, r.FH_CAM[1] + 3.0, round=2.0))
    for q, deep in zip(r.FH_BRACKET_POCKETS, PITS):
        s.carve(along(ring_of(flow(Polygon(q).buffer(0.7), 0.0, 1.5)), FACE - deep, FACE + 8, draft=4, wide=1, exact=FACE, round=1.0))
    ly, lv, lr = r.ST_BOSS[5]                                                   # the round notch in the rim behind the starter's nose
    s.carve(pin((sa[0] + ly, sa[1] + lv), RIM - 10, RIM + 12.0, lr))
    s.soften(concave=2.0, convex=1.0, smooth=0.9)
    return s.solid(simplify=0.04)


# ----------------------------- starter motor's drive end housing (in the starter's own frame: X along it, +Y toward the solenoid) -----------------------------
FLANGE = [(66.5, 55, 11.5), (66.5, 66.5, 12.5), (54, 66.5, 12.5), (0, 57.5, 30), (-31, 49.0, 30), (-50, 28, 25), (-57.0, 0, 30), (-66.5, -47, 13), (-66.5, -66.5, 13), (-50, -66.0, 13), (0, -55.0, 25), (50, -66.0, 13), (66.5, -66.5, 13), (66.5, -46, 10),
          (66.5, -28.5, 1.5), (60.5, -26.5, 6), (56.5, -17, 6), (58.5, -10.5, 1), (66.5, -10.5, 1.5), (66.5, 10.5, 1.5), (58.5, 11, 1), (57.0, 21, 7), (60.5, 28.5, 6), (66.5, 30.5, 1.5)]      # [Ph: 04 and 07 laid flat] round the flange: three ears, a bite either side of the square tab under the lever's box
FLANGE_PITS = ([(43, 60.0, 1), (24, 58.0, 1), (5.5, 54.5, 2), (5.5, 51.5, 2), (16, 49.0, 3), (28, 43.0, 3), (34, 37.5, 2), (43, 46.5, 2), (41, 53, 4)],
               [(62, 40.5, 1.5), (56, 38.5, 3), (46.5, 41.5, 2), (38.5, 33, 2), (43.5, 26, 5), (47.5, 16.5, 1), (54, 14.5, 1), (54.5, 21, 5), (57, 28, 4), (62.5, 32.5, 1)],
               [(63.5, 8, 1.5), (50, 8, 1.5), (50, -7, 1.5), (63.5, -7, 1.5)],
               [(55, -14.5, 1.5), (49.5, -14.5, 1.5), (46.5, -24, 5), (40.5, -33.5, 1.5), (46, -41.5, 2), (54, -40.5, 4), (62.5, -43, 1.5), (63.5, -31.5, 1.5), (57, -27, 5), (54, -20, 4)],
               [(42, -60.0, 1), (22, -57, 1), (5, -53.0, 1.5), (5, -51.2, 1.5), (16, -48.5, 4), (27, -43, 3), (33, -38, 1.5), (39, -43, 2), (41.5, -47, 2), (40, -53, 4)],
               [(-7, -53.3, 1.5), (-24, -57.0, 1), (-41, -60.5, 1.5), (-40, -53, 4), (-41.5, -48, 2), (-34, -38, 2), (-27, -43.5, 3), (-16, -48.8, 4), (-7, -51.3, 1)],
               [(-47.5, -15.5, 1.5), (-56, -15.5, 2), (-60.5, -41.5, 1.5), (-53, -40.3, 4), (-45, -42.0, 2), (-38.5, -34.5, 2), (-44, -26, 5)])             # [Ph: 07, 04] the pits in its back face
CRESCENT = (36.8, 43.8, 105.0, 174.0, -251.5)         # [Ph] the curved pit in the spigot's end, beside the opening: radii, directions, how deep
NOSE = ((-313.0, 0.0), (-313.0, 11.0, 1.5), (-306.0, 17.0, 5), (-299.5, 25.0, 8), (-286.0, 35.3, 14), (-272.0, 40.3, 8), (-258.0, 42.0), (-258.0, 0.0))       # [Ph] X, radius
MOUTH = (11.0, ((-296.0, 14.0, 3), (-278.5, 28.5, 5), (-263.0, 29.5, 4), (-256.5, 24.0, 4)))       # [Ph] the opening toward the ring gear: distance of its flat from the axis, half its outline (X, across)
BODY_R, RING_R, SHOULDER = 42.6, 48.5, (-203.5, -194.5)      # [Ph] the body behind the flange, the ring the yoke sits on, the shoulder between them
BODY_RIBS = (125.0, 165.0, 213.0, 257.0, 72.0)               # [Ph, the third by symmetry] ribs along the body: direction from the solenoid's
EAR_WEBS = (((36.0, 58.5), 53.0), ((26.0, 52.5), 65.0), ((43.0, -61.5), -45.0), ((17.0, -53.0), -63.0), ((-42.0, -58.5), -121.0), ((-58.0, -42.0), -148.0))      # [Ph: 04, 06; the last by symmetry] webs from the ears to the ring: where they leave the flange, direction where they meet the ring
NIPPLE = (107.0, 44.5, 5.2, -217.0, -201.0)            # [Ph: 06] the drain's stub: direction, radius of its middle from the axis, its own radius, from, to


def local(points, x0, x1, **k):
    """An outline (local Y, local Z) pushed along the starter."""
    return C.prism("X", points, x0, x1, **k)


def round_axis(points, at=(0.0, 0.0)):
    return C.turned((0.0, at[0], at[1]), (1.0, at[0], at[1]), points)


def starter(r):
    """The drive end housing, with stock on the flange's back face, round the spigot and on the two faces the yoke and the solenoid sit on."""
    fl_t = r.ST_FLANGE[0]
    seat = r.FH_FACE + r.TOUCH
    front = seat + fl_t
    yoke = r.ST_X[4]
    spigot = r.ST_NOSE[1]
    off = r.ST_SOL[1]
    s_face, sol_r = r.ST_SOLENOID[0], r.ST_SOLENOID[3]
    x = lambda p, q, a0, a1, rad, rad1=None, **k: C.rod((a0, p, q), (a1, p, q), rad, rad1, **k)          # noqa: E731
    s = C.Casting((-317, -72, -72), (yoke + RAW, 116, 72), grid(0.5))
    # ---- the nose: a dome cut flat on the side toward the ring gear, hollow, open there
    w_dir, dist = r.ST_WINDOW[0], MOUTH[0]
    n = np.array((0.0, math.cos(math.radians(w_dir)), math.sin(math.radians(w_dir))))
    t = np.array((0.0, -n[2], n[1]))
    nose = C.both(round_axis(NOSE), half(n * dist + (-275, 0, 0), -n))
    s.add(nose)
    s.add(C.rod((-313.0, 0, 0), (-296.0, 0, 0), 11.0))
    s.add(round_axis([(spigot, 0), (spigot, r.ST_NOSE[3] + RAW), (seat, r.ST_NOSE[3] + RAW), (seat, 0)]))
    # ---- the flange, the body, the ring
    s.add(local(FLANGE, seat - RAW, front, draft=1.5, wide=-1, exact=seat))
    s.add(round_axis([(seat, 0), (seat, BODY_R + 1.0), (SHOULDER[0], BODY_R, 3), (SHOULDER[1], RING_R - 0.4, 5), (yoke + RAW, RING_R), (yoke + RAW, 0)]), blend=3)
    for a in BODY_RIBS:
        s.add(local(beam(polar(36.0, a), polar(RING_R - 0.6, a), 3.2), front - 3.0, SHOULDER[1] + 1.0), blend=2.5)
    for (y, z), a in EAR_WEBS:                                                    # flat plates, each lying in a plane through the starter's axis at the middle of its length
        p, q = np.array((front - 2.0, y, z)), np.array((SHOULDER[1] + 1.5, *polar(RING_R - 0.4, a)))
        m = np.array(((p[0] + q[0]) / 2, 0.0, 0.0))
        w = np.cross(q - p, m - p)
        w *= 1.8 / np.linalg.norm(w)
        s.add(C.hull([c + g * w for c in (p, q, p + (m - p) * (1 - 38.0 / math.hypot(y, z)), q + (m - q) * 0.22) for g in (-1, 1)]), blend=2)
    a, rad, own, x0, x1 = NIPPLE
    s.add(x(*polar(rad, a), x0, x1, own, round=1.5), blend=1.5)
    s.carve(C.rod((x0 - 5.5, *polar(rad + 3.5, a)), (x0, *polar(rad + 1.5, a)), 6.5, round=2.0))
    s.add(x(*polar(BODY_R + 0.6, -76.0), -216.0, -204.0, 2.6, round=1.0), blend=1)                   # [Ph: 04] a small stub on the other side
    # ---- the lever's box, the tube behind it, the solenoid's round seat with three lugs and the webs down to the ring
    s.add(C.box(front - 1.5, -207.0, off - 45.0, off + 13.0, -14.5, 14.5, round=4.5), blend=3)
    s.add(C.hull([(px, y, g * z) for px in (front - 1.0, -201.0) for y, z in ((20, 24), (50, 22), (57, 18.5), (66, 15.7), (71, 14.5)) for g in (-1, 1)], round=2.0), blend=3)       # the box stands on a broader foot
    s.add(C.hull([(px, y, z) for px in (-214.0, -200.0) for y, z in ((36, -17), (36, 17), (off - 8, -20), (off - 8, 20))], round=3.0), blend=3)
    s.add(x(off, 0, -216.0, -196.0, 19.0, 20.5, round=3.0), blend=3)
    s.add(x(off, 0, -200.5, s_face + RAW, sol_r - 3.0, sol_r, round=2.0), blend=4)
    for d, q in ((math.radians(g), q) for g, q in r.ST_LUGS):
        p = (off + q * math.cos(d), q * math.sin(d))
        s.add(x(*p, -223.0, s_face, 7.0, 7.4), blend=3)
        if p[1] > 5 or p[1] < -5:
            g = 1 if p[1] > 0 else -1
            s.add(C.hull([(px, y, g * z) for px in (-203.5, -195.0) for y, z in ((34, 27), (34, 31), (p[0], 16.5), (p[0], 22.0))], round=1.5), blend=2)
    for g, q in r.ST_LUGS:                                                       # the way to the two lower screws, past the box
        p = (off + q * math.cos(math.radians(g)), q * math.sin(math.radians(g)))
        if abs(p[1]) > 5:
            s.carve(C.both(x(*p, -238.0, -223.0, 6.4, round=2.0), half((0, 0, 15.4 if p[1] > 0 else -15.4), (0, 0, 1 if p[1] > 0 else -1))), blend=1.5)
    # ---- pits and hollows that are cast
    for q in FLANGE_PITS:
        s.carve(local([(p[0], p[1], *p[2:]) for p in q], seat - RAW - 6, seat + 6.8, draft=3, wide=-1, exact=seat, round=0.8))
    c0, c1, a0, a1, deep = CRESCENT
    s.carve(local(ring_of(Polygon(arc_band(c0, c1, a0, a1)).buffer(-1.5).buffer(1.5)), spigot - RAW - 6, deep, draft=3, wide=-1, exact=spigot, round=0.8))
    cave = round_axis([(-300.0, 0), (-300.0, 12.0, 2), (-296.0, 19.0, 4), (-285.0, 30.0, 6), (-272.0, 35.5, 5), (-258.0, 37.0), (-258.0, 0)])
    half_out = [(p[0], p[1], *p[2:]) for p in MOUTH[1]]
    outline = C.outline(half_out + [(p[0], -p[1], *p[2:]) for p in half_out[::-1]])
    centre = np.array((outline[:, 0].mean(), 0.0))
    rim = lambda d, k: [tuple(np.array((px, 0, 0)) + t * v + n * d) for px, v in centre + (outline - centre) * k]                 # noqa: E731
    s.carve(C.hull(rim(-2.0, 0.93) + rim(dist + 40.0, 1.12)))                          # the mouth, with drafted sides
    s.carve(C.both(cave, C.hull(rim(-60.0, 1.22) + rim(dist + 5.0, 1.02))))
    s.soften(concave=1.8, convex=0.9, smooth=0.9)
    return s.solid(simplify=0.03)


# ----------------------------- vacuum pump (engine's frame; X and heights from the plunger's axis, Y across the engine) -----------------------------
TUBE = ((-142.0, 27.5), (-146.0, 25.0, 5), (-153.5, 24.3, 1.5), (-155.0, 22.6, 1.5), (-200.0, 21.8), (-219.5, 21.8, 3), (-222.5, 40.5, 5), (-230.0, 42.4, 4), (-243.5, 43.2, 1), (-245.0, 45.8, 1.2), (-258.0, 45.8))     # [Ph] the long body with its collar, the drum and its lip (Y, radius)
PIPE = (-192.5, 14.7)                   # [Ph: 01, 02] the chamber's round front (toward the engine) and its radius
HUB = (8.2, -265.4)                     # [Ph: block/08] the hub in the middle of the cover: radius, its end
COVER_FLOOR = -255.6                    # [E] the cover's face between its ribs


def from_axis(r, points):
    ax, az = r.VP_AXIS
    return [(ax + p[0], ZC + az + p[1], *p[2:]) for p in points]


def across(r, points, y0, y1, **k):
    """An outline (X, height, both from the pump's axis) pushed across the engine."""
    return C.prism("Y", from_axis(r, points), y0, y1, **k)


def pump_lug(q, own, inner):
    """A screw's lug: round outside, widening into the drum."""
    q = np.array(q)
    return web((q, own), (q * inner / np.linalg.norm(q), own + 2.5))


def vacuum(r):
    """The vacuum pump's body, with stock on the flange's face and on the cover's joint."""
    wx, wz, face = r.VP_WINDOW
    ax, az = r.VP_AXIS
    at = np.array((ax, 0.0, ZC + az))
    P = lambda x, y, z: tuple(at + (x, y, z))                                     # noqa: E731
    y_g = face - r.VP_GASKET
    fl_t, fl_w, fl_h, fl_r, (mx, mz) = r.VP_FLANGE
    y_f, joint = y_g - fl_t, r.VP_COVER[0]
    cx, cz = wx + mx - ax, wz + mz - az
    s = C.Casting(P(-62, joint - RAW, -60), P(64, y_g + RAW, 62), grid(0.5))
    # ---- the flange with its tab, the tube, the drum
    s.add(across(r, [(cx + a * fl_w / 2, cz + b * fl_h / 2, fl_r) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], y_f, y_g + RAW, draft=1, wide=1, exact=y_g, round=1.0))
    t0, t1, low, deep = r.VP_TAB
    s.add(across(r, [(t0, low, 3), (t1, low, 3), (t1, -36, 1), (t0, -36, 1)], y_g - deep, y_g + RAW, draft=1, wide=1, exact=y_g, round=2.0), blend=2)
    s.add(C.turned(P(0, 0, 0), P(0, 1, 0), [(y_g + RAW, 0.0), (y_g + RAW, 27.5)] + list(TUBE) + [(TUBE[-1][0], 0.0)]), blend=5)
    for deg, reach in ((82.0, 38.0), (180.0, 34.0), (15.0, 34.0)):              # [Ph: block/08, 04] webs from the flange to the collar
        u, w = np.array(polar(1.0, deg)), np.array(polar(1.6, deg + 90.0))
        s.add(C.hull([P(*(u * rad + g * w)[:1], y, (u * rad + g * w)[1]) for g in (-1, 1) for y, rad in ((y_f + 2, 20), (y_f + 2, reach), (-154.0, 23.5), (-154.0, 15))]), blend=2)
    # ---- under the tube: the oil way, the block at the drum's foot with the drain's stub, a web from the stub up to the tube
    s.add(across(r, ring_of(web(((14, -25), 9.5), ((16, -20), 9.0), ((8, -10), 10.0))), -232.0, y_f + 1), blend=2.5)
    foot = web(((22.5, -33.5), 5.5), ((22.5, -20), 5.5), ((-11.0, -35.0), 7.0), ((-12.0, -20), 6.0), ((4, -39), 4.0))
    s.add(across(r, ring_of(foot), joint - RAW, -210.0, draft=3, wide=-1, round=4.0), blend=3)
    s.add(C.rod(P(10, -220, -29.4), P(51, -220, -29.4), 8.6, 8.0, round=1.0), blend=2.5)
    s.add(C.hull([P(x, y, z) for y in (-224, -216) for x, z in ((20, -30), (41, -28), (34, -21), (20, -10))], round=2.0), blend=3)
    # ---- on top: the pipe from the valve's chamber to the cover, the chamber, its neck, the half round beside it, an ejector pin's lug
    vy, vz, vr, v0, v1, _ = r.VP_VALVE
    (px, pz), pr, _ = r.VP_CAPS[0]
    side = [(vy + PIPE[1], ZC + az + vz - 14.7, 11), (vy - 6, ZC + az + vz - 15.5, 4), (joint - RAW, ZC + az + vz - 15), (joint - RAW, ZC + az + vz + 14.7), (vy + PIPE[1], ZC + az + vz + 14.7, 14.4)]
    s.add(C.prism("X", side, ax - 7.0, ax + v0 + 1.5, round=1.8), blend=2)
    s.add(C.hull([P(x, y, vz + h) for x, y in ((-6, -219), (-6, -238), (-19, -219)) for h in (-12, 11.5)], round=1.5), blend=3)          # [Ph: 04] the corner between chamber and pipe is filled
    s.add(C.rod(P(v0 - 2, vy, vz), P(v1, vy, vz), vr, vr, round=1.0), blend=1.5)
    s.add(C.rod(P(px, -235.0, pz), P(px, joint - RAW, pz), pr - 1.0, pr + 0.4), blend=3)
    s.add(C.rod(P(px, -244.5, pz), P(px, joint - RAW, pz), pr + 2.3, round=1.0), blend=2)                   # the band round the joint
    s.add(C.box(ax - 12.5, ax + 8.0, vy - 9.0, vy + 9.5, ZC + az + 12, ZC + az + vz - 4, round=2.0), blend=3)
    s.add(across(r, ring_of(web(((8.5, 34.0), 8.8), ((2, 30), 9.0), ((8.0, 22), 9.0))), -228.0, -193.5, draft=1.5, wide=-1, round=1.5), blend=2)
    s.add(C.hull([P(x, y, z) for x in (-24.0, -12.0) for y, z in ((-224, 30), (-224, 42), (-211, 36), (-211, 42))], round=1.5), blend=3)
    # ---- the drum's rim: six lugs for the cover's screws, the seats of the two round ends
    (lx, lz), lr, _ = r.VP_CAPS[1]
    for q in r.vacuum_screws():
        q = (q[0] - ax, q[1] - az)
        s.add(across(r, ring_of(pump_lug(q, r.VP_SCREWS[2], 38.0)), joint - RAW, r.VP_SCREWS[3], round=0.6), blend=3)
    s.add(C.rod(P(lx, joint - RAW, lz), P(lx, -236.0, lz), lr + 1.0, lr - 1.5, round=1.0), blend=4)
    # ---- the flange's face: the pits round it, the big pocket with the boss and two bridges
    holes = [(wx + bx - ax, wz + bz - az) for bx, bz in r.VP_COVER_BOLTS]
    big = Polygon(r.VP_RECESS[0]).buffer(-3.5).buffer(3.0).difference(unary_union([disc((0, 0), r.VP_RECESS[2])] + [Polygon([(a, -6.2), (b, -6.2), (b, 6.2), (a, 6.2)]) for a, b in ((26, 45), (-46, -26))] + [disc(h, 8.2) for h in holes]))
    edge = Polygon([(cx + a * fl_w / 2, cz + b * fl_h / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]).buffer(-fl_r).buffer(fl_r - 4.3)
    for q in r.VP_POCKETS:
        pit = Polygon(q).buffer(0.4).difference(unary_union([disc(h, 8.0) for h in holes] + [big.buffer(2.6), web(((16, -21), 8.3), ((14, -25), 8.3))])).intersection(edge)
        s.carve(across(r, ring_of(flow(max(getattr(pit, "geoms", [pit]), key=lambda g: g.area), 0.0, 1.0)), y_g - 6.0, y_g + 8, draft=4, wide=1, exact=y_g, round=0.8))
    big = flow(big, 0.0, 2.6)
    for g in getattr(big, "geoms", [big]):
        if g.area > 30:
            s.carve(across(r, ring_of(g), y_g - r.VP_RECESS[1], y_g + 8, draft=4, wide=1, exact=y_g, round=1.0))
    for x, half_len, deep in ((33.0, 3.2, 3.5), (-35.0, 3.0, 5.0)):               # [Ph: 01] a small pit in each bridge
        s.carve(across(r, ring_of(LineString([(x - half_len, 0), (x + half_len, 0)]).buffer(3.0)), y_g - deep, y_g + 8, draft=3, wide=1, exact=y_g))
    s.soften(concave=1.8, convex=0.8, smooth=0.9)
    return s.solid(simplify=0.03)


def vacuum_cover(r):
    """The pump's cover, with stock on its joint: a rimmed plate with a hub, ribs out to the screws, and two round ends."""
    ax, az = r.VP_AXIS
    at = np.array((ax, 0.0, ZC + az))
    P = lambda x, y, z: tuple(at + (x, y, z))                                     # noqa: E731
    joint, y_face = r.VP_COVER
    screws = [np.array((q[0] - ax, q[1] - az)) for q in r.vacuum_screws()]
    own = r.VP_SCREWS[2]
    s = C.Casting(P(-60, min(c[2] for c in r.VP_CAPS) - 1, -60), P(62, joint + RAW, 62), grid(0.45))
    round_part = unary_union([disc((0, 0), r.VP_LIP)] + [web((q, own), (q * 0.8, own + 2)) for q in screws[:3]] + [web(*[(q, own) for q in screws[3:]])])        # round in front and on top, straight between the three screws behind and below
    plate = flow(round_part, 3.0)
    s.add(across(r, ring_of(plate), y_face, joint + RAW, draft=2, wide=1, round=0.8))
    s.carve(across(r, ring_of(flow(plate.buffer(-3.6).difference(unary_union([disc(q, own - 0.4) for q in screws])), 0.0, 3.0)), y_face - 5, COVER_FLOOR, draft=4, wide=-1, exact=y_face, round=1.0))
    s.add(C.rod(P(0, COVER_FLOOR + 2, 0), P(0, HUB[1], 0), HUB[0] + 1.0, HUB[0], round=0.8), blend=2)
    for k, q in enumerate(screws):                                               # [Ph: block/08, 22] single webs fore and aft and up, a pair to each of the two lower screws
        u = q / np.linalg.norm(q)
        w = np.array((-u[1], u[0]))
        for off in ((-5.5, 5.5) if k in (4, 5) else (0.0,)):
            a, b = u * 3.0 + w * off, q * 0.9 + w * off * 0.25
            e = (b - a) / np.linalg.norm(b - a)
            n = 1.5 * np.array((-e[1], e[0]))
            s.add(C.hull([P(*(c + g * n)[:1], y, (c + g * n)[1]) for c, y1 in ((a, HUB[1] + 3.0), (b, y_face)) for y in (COVER_FLOOR + 1.5, y1) for g in (-1, 1)]), blend=1.5)
    (cx, cz), cr, _ = r.VP_CAPS[0]
    s.add(C.rod(P(cx, joint + RAW, cz), P(cx, joint - 6.0, cz), cr + 2.3, round=1.0), blend=2)
    for (cx, cz), cr, end in r.VP_CAPS:
        s.add(C.rod(P(cx, joint + RAW, cz), P(cx, end, cz), cr + 0.4, cr, round=1.0), blend=2)
        s.carve(C.rod(P(cx, end + 4.5, cz), P(cx, end - 5, cz), cr - 4.0, cr - 3.0, round=0.8))
    s.soften(concave=1.4, convex=0.7, smooth=0.9)
    return s.solid(simplify=0.03)
