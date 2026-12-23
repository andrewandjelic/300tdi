"""The four rough castings of the cooling section, sculpted with partlib.casting: pump housing, pump body, thermostat housing, elbow.
cooling.py cuts the machined faces, bores and holes afterwards, and hands its own numbers in as K.

Everything here is drawn as (X, Y, height above the crank) for the pump's castings and (X, Y, height above the head's bottom face) for the
thermostat's, and moved to the engine's Z at the end. [Ph] = read off the solved photos of the bare part, through their cameras.
"""
import math
import os

import cupy as cp
import numpy as np
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

from partlib import casting as C

FINE = float(os.environ.get("CASTING_SIMPLIFY", "0.02"))
COARSE = float(os.environ.get("CASTING_VOXEL", "0")) or None          # a coarser grid while shaping


# ---------------------------------------------------------------- outlines (shapely) and two more shapes
def spot(p, r):
    return Point(p).buffer(r, 24)


def ring_of(area):
    return list(np.array(area.exterior.coords)[:-1])


def eased(area, inside, outside=0.0):
    """An outline with its inside corners rounded, then its outside ones."""
    a = area.buffer(inside, 16).buffer(-inside - outside, 16)
    return (a.buffer(outside, 16) if outside else a).simplify(0.02)


def curve(points, n=6):
    """A smooth line through points (each a tuple of any length): Catmull-Rom, n steps between two points."""
    P = np.array(points, float)
    Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]])
    out = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]
        for t in np.arange(n) / n:
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t ** 2 + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [P[-1]])


def wall(points, draft=1.0, part=None, round=0.8):
    """An upright wall along the engine that follows a line seen from the front: points = (Y, Z, back X, front X, thickness), all of which
    may change along it. It is thickest at X = part (where the two halves of the die met) and thins away from there."""
    P = np.array(points, float)
    slope = math.tan(math.radians(draft))
    t = P[:, 4].max() / 2
    lo = np.array((P[:, 2].min(), P[:, 0].min() - t, P[:, 1].min() - t))
    hi = np.array((P[:, 3].max(), P[:, 0].max() + t, P[:, 1].max() + t))

    def f(x, y, z):
        best = None
        for a, b in zip(P[:-1], P[1:]):
            e = b[:2] - a[:2]
            s = cp.clip(((y - a[0]) * e[0] + (z - a[1]) * e[1]) / float(e @ e), 0.0, 1.0)
            q = cp.sqrt((y - a[0] - s * e[0]) ** 2 + (z - a[1] - s * e[1]) ** 2)
            v = [a[k] + s * (b[k] - a[k]) for k in (2, 3, 4)]
            if best is None:
                best = [q, *v]
            else:
                near = q < best[0]
                best = [cp.where(near, m, n) for m, n in zip([q, *v], best)]
        q, back, front, thick = best
        half = thick / 2 - (cp.abs(x - part) * slope if part is not None else 0.0)
        return C._cap(q - half, cp.maximum(back - x, x - front), round)
    return C.Shape(lo, hi, f)


def leaning(shape, how_far, over):
    """A wall pushed sideways (Y) toward its front: how_far = (height, distance), growing smoothly between two X."""
    h, d = (np.array(c, np.float32) for c in zip(*how_far))

    def f(x, y, z):
        t = cp.clip((x - over[0]) / (over[1] - over[0]), 0.0, 1.0)
        return shape.f(x, y - cp.interp(z.ravel(), cp.asarray(h), cp.asarray(d)).reshape(z.shape) * t * t * (3 - 2 * t), z)
    return C.Shape(shape.lo, shape.hi + np.array((0, d.max(), 0)), f)


def column(p, profile):
    """A round column along the engine at p = (Y, Z): profile = (X, radius) or (X, radius, corner radius), back to front."""
    y, z = p
    return C.turned((0, y, z), (1, y, z), [(profile[0][0], 0.0), *profile, (profile[-1][0], 0.0)])


def side(axis, level, sign):
    """Everything on one side of a plane square to X, Y or Z: sign 1 above the level, -1 below it."""
    i = "XYZ".index(axis)
    return C.Shape((-1e3,) * 3, (1e3,) * 3, lambda *q: sign * (level - q[i]))


def placed(skin, dz):
    return C.MeshSolid(skin.m.translate((0.0, 0.0, float(dz))))


# ---------------------------------------------------------------- the coolant pump housing
PARTING = 257.0                     # [Ph] the line round the leg where the two halves of the die met: every wall and column is thickest there
PLATE = (309.5, 316.0)              # [Ph] the leg's front plate: back, front (the pump's joint stands 4 proud of it)
CAST_BACK = 233.7                   # back ends that are not machined
# the leg's walls as lines through their middle: (Y, Z, back X, front X, thickness) [Ph; the first one stands 2 to 4 further in than on the casting and its front edge leans in by up to 4.5 and is hollowed outside, to clear the timing case and the steering pump]
LEG_LEFT = ((50.4, 157.0, 236.0, 316.5, 5.6), (52.7, 147.0, 236.0, 314.0, 5.6), (55.6, 135.0, 236.0, 304.2, 5.6), (58.4, 125.0, 236.0, 298.0, 5.6), (60.1, 118.0, 236.0, 293.5, 5.6),
            (62.0, 110.0, 236.0, 288.6, 5.6), (63.4, 104.0, 236.0, 284.0, 5.6), (65.3, 95.0, 236.0, 277.5, 5.6), (65.9, 86.0, 236.0, 273.5, 5.6), (67.0, 68.0, 236.0, 272.5, 5.6))
LEAN = tuple((z, 4.5 * math.exp(-((z - 113.0) / 10.0) ** 2)) for z in range(83, 146, 3)), (272.0, 289.0)     # its front edge leans in past the front cover: (height, how far), between these X
LEG_LOW = ((67.0, 64.3, 235.5, 273.5, 6.6), (88.0, 63.4, 235.5, 273.0, 6.6), (103.0, 65.4, 235.5, 272.0, 6.4), (114.0, 70.3, 235.5, 271.5, 6.2), (125.0, 78.5, 235.5, 276.0, 6.0),
           (134.0, 87.8, 235.5, 287.0, 5.8), (143.0, 98.0, 235.5, 299.5, 5.6), (152.0, 107.0, 235.5, 309.0, 5.6), (160.0, 111.0, 235.5, 314.0, 5.6))
LEG_TOP = ((50.5, 161.5, 235.0, 315.0, 5.4), (58.0, 171.0, 235.0, 315.0, 5.2), (71.5, 186.0, 235.0, 315.0, 5.2), (86.0, 199.8, 235.0, 315.0, 5.4), (100.0, 205.4, 235.0, 315.0, 5.6),
           (114.0, 206.4, 236.0, 315.0, 5.6), (132.0, 202.0, 243.0, 315.0, 5.6), (142.0, 194.8, 247.0, 315.0, 5.6), (149.0, 186.0, 248.5, 315.0, 5.6))
LEG_RIGHT = ((149.0, 186.0, 248.5, 315.0, 5.6), (153.3, 178.5, 249.5, 314.5, 5.6), (164.0, 156.5, 252.5, 314.0, 5.4), (173.5, 136.0, 254.0, 314.0, 5.4), (178.5, 128.5, 254.0, 314.0, 5.4))
LEG_OUTER = ((48.5, 165.0, 235.0, 315.0, 5.2), (62.0, 207.0, 235.0, 315.0, 5.2))               # from the left column to the port
SCOOP = (66.3, 71.6, 5.2)           # [Ph] the hollow for the alternator: its radius in front, at its back edge (the die's draft), the thickness of its wall
SCOOP_BACK = 248.6                  # [Ph] that back edge
FACE_BACK = 310.6                   # [Ph] the round face is about 9 thick at its rim, and swells toward the drum
RECESS = (52.0, 5.0)                # [Ph] behind the round face, round the drum: how far out it goes from the pump's axis, thickness of the wall that closes the arm there
PAD_RINGS = (34.8, 27.0)            # [Ph] inside of the round end behind the pad, a step in its floor


# [Ph] two ears on the edge of the round face, on the housing and the pump alike: beside ring bolt 2 and ring bolt 4
EARS = (((213.0, 288.0), (212.0, 309.0), (217.0, 308.5), (223.6, 307.5), (224.4, 303.0), (224.0, 294.0), (221.6, 288.0)),
        ((126.0, 347.0), (128.6, 356.5), (131.5, 361.5), (136.0, 364.6), (142.0, 364.0), (152.0, 360.5), (150.0, 350.0)))


def housing_joint(K):
    """The outline of the joint with the pump, and the strip out to the alternator's bolt."""
    b1, b2, b3 = K.PORT_BOLTS
    r = K.RING[1]
    face = [spot(K.W, K.RING[0])] + [spot(b, r) for b in K.RING_BOLTS]
    face += [unary_union([spot(b, K.PORT_R) for b in K.PORT_BOLTS] + [spot(K.PORT_CORNER[:2], K.PORT_CORNER[2])]).convex_hull]
    face += [unary_union([spot(b2, K.PORT_R), spot(b3, K.PORT_R), spot(K.RING_BOLTS[4], r), spot(K.NECK, K.PORT_R)]).convex_hull]
    joint = eased(unary_union(face + [Polygon(e) for e in EARS]), 6.0)
    alt = K.ALT_BOLT
    strip = unary_union([spot(alt, 11.0), spot(K.RING_BOLTS[1], r)]).convex_hull.union(Polygon([(160.0, 262.0), (178.0, 246.5), (190.0, 253.0), (205.0, 263.0), (213.0, 259.0), (222.0, 268.0), (214.0, 288.0), (190.0, 300.0)]))
    return joint, eased(joint.union(strip), 2.0, 1.5)


def pump_housing(K, voxel=0.5):
    """The housing as cast, with about 2 of stock on the joint, the port, the pad, the columns' machined ends and the hose ends."""
    voxel = COARSE or voxel
    F0, F1 = K.FRAME_X
    W, T = K.W, K.T
    b1, b2, b3 = K.PORT_BOLTS
    left, low_right, up_right, up_left = K.FRAME
    pad_d, pad_back, pad_face = K.PAD
    r0, r1 = K.RING[0], K.RING[1]
    s = C.Casting((229.0, -64.0, 44.0), (324.0, 274.0, 370.0), voxel)
    joint, face = housing_joint(K)

    # ---- the pump's face and the leg's front plate
    s.add(C.prism("X", ring_of(face), FACE_BACK, F1 + 2.0, draft=1.0, wide=1, round=1.0))
    hy, hz = K.HOLLOW[:2]
    plate = Polygon([left, (54.0, 189.0), (58.0, 207.0), (b1[0], b1[1] + 6), (b2[0], b2[1] + 6), (150.0, 246.0), (165.0, 250.0), (205.0, 268.0), (221.0, 266.0), (hy - 2, hz + 2), up_right, (120.0, 190.0), up_left])
    inner = [LEG_TOP, LEG_RIGHT, tuple(reversed(LEG_LOW)), tuple(reversed(LEG_LEFT))]
    window = Polygon([(q[0], q[1]) for line in inner for q in line])                               # the middle of the walls all round
    s.add(C.prism("X", ring_of(plate.difference(window)), *PLATE))
    s.add(C.prism("X", [(84.0, 260.0), (82.0, 268.0), (107.5, 284.0), (113.0, 291.0), (122.0, 286.0), (108.0, 262.0)], K.ARM_FLOOR[0], F1 - 6.0))          # metal in the corner by the port
    # ---- the port, right through, and the underside of the way to the chamber
    port = unary_union([spot(b, K.PORT_R) for b in K.PORT_BOLTS] + [spot(K.PORT_CORNER[:2], K.PORT_CORNER[2])]).convex_hull
    s.add(C.prism("X", ring_of(port), F0 - 2.0, F1 - 2.0, draft=0.4, wide=1))
    under = unary_union([spot(b2, 8.0), spot(b3, 8.0), spot(K.RING_BOLTS[4], 8.0), spot(K.RING_BOLTS[0], 8.0)]).convex_hull.union(Polygon(K.CHANNEL).buffer(5.5))
    s.add(C.prism("X", ring_of(under), K.CHANNEL_X - 6.0, F1 - 1.0, draft=3.0, wide=1))
    # ---- the drum behind the pump, the chamber's wall round it, the spigot
    s.add(column(W, [(K.DRUM[1], K.DRUM[0] - 0.6, 1.0), (F1 - 5.0, K.DRUM[0] + 1.0)]))
    s.add(column(W, [(294.0, 31.0, 1.0), (299.5, 37.0, 2.0), (FACE_BACK + 0.5, r0 - 1.5), (F1 - 5.0, r0 - 1.5)]))
    sx, sup, sod, sbore, send, slip = K.SPIGOT
    sz = W[1] + sup
    s.add(C.tube([(sx, send - 1.0, sz), (sx, W[0] - 2.0, sz), (sx + 2.0, W[0] - 14.0, sz + 0.5)], [sod / 2, sod / 2 + 0.4, sod / 2 - 4.0]))
    s.add(C.rod((sx, send - 4.5, sz), (sx, send + 2.0, sz), slip / 2, round=0.8))                  # the lip at its end
    s.add(C.prism("X", ring_of(face.buffer(-0.4).intersection(Polygon([(203.5, 283.0), (203.5, 340.0), (240.0, 340.0), (240.0, 276.0), (207.0, 276.0)]))), sx + 2.0, F1 - 6.0))          # the wall under the lug, flush with the face's edge
    lug, lx0, lx1 = K.SPIGOT_LUG
    s.add(C.prism("X", lug, lx0, lx1, round=0.6))
    s.add(wall([(207.0, 276.0, 261.0, 306.0, 4.6), (208.0, 292.0, 263.0, 306.0, 4.6)], part=300.0), wall([(164.0, 262.0, 268.0, 308.0, 4.2), (163.0, 284.0, 267.0, 308.0, 4.2)], part=300.0))      # two short webs beside the spigot
    # ---- the bypass stub's boss: an arch standing on the round face
    sy, sxx, stop, sdia, _ = K.STUB
    r = sdia / 2 - 1.8
    arch = [(sxx + r * math.sin(a), sy - r * math.cos(a)) for a in np.linspace(math.pi, 2 * math.pi, 19)]
    s.add(C.prism("Z", arch + [(F1 - 6.0, sy - r - 0.6), (F1 - 6.0, sy + r + 0.6)], W[1] + 4.0, K.STUB_BOSS + 0.7, draft=0.5, wide=-1))
    for k in (0, 2, 3, 4):                                                                         # the round ends of the pump's bolt holes, behind the face
        s.add(column(K.RING_BOLTS[k], [(F1 - 26.5, r1 - 0.6, 8.0), (F1 - 2.0, r1 + 0.2)]))

    # ---- the arm to the tensioner: floor, walls, lattice in front
    level = lambda y: pad_face - 1.5 + (PLATE[1] - pad_face + 1.5) * max(0.0, min(1.0, (y - 12.0) / 114.0))        # the walls' front edge falls from the joint to the pad
    (ty0, tz0), (ty1, tz1) = K.ARM_TOP
    top_z = lambda y: tz0 + (tz1 - tz0) * (y - ty0) / (ty1 - ty0)
    fb, ff = K.ARM_FLOOR
    rr, rt = RECESS
    floor = Polygon([(122.0, top_z(122.0)), (ty1, tz1), (-19.0, 262.0), K.ARM_LOW[1], K.ARM_LOW[0], b1, b3, (112.0, 285.0)]).difference(spot(W, rr - 1.0))
    s.add(C.prism("X", ring_of(floor), fb, ff))
    arc = [(W[0] + rr * math.cos(math.radians(a)), W[1] + rr * math.sin(math.radians(a))) for a in range(163, 206, 6)]
    s.add(wall([(y, z, fb, F1 - 8.0, rt) for y, z in arc + [(107.5, 283.8), (84.0, 267.5)]], part=300.0))
    s.add(wall([(y, top_z(y), 266.6 if y > 60 else K.ARM_BACK, level(y), K.ARM_T) for y in (127.0, 126.0, 90.0, 50.0, 12.0)] + [(-6.0, top_z(-6.0), K.ARM_BACK, pad_face - 6.0, K.ARM_T)], part=277.0, draft=0.6))
    s.add(wall([(*K.ARM_LOW[0], F0 + 1.5, level(68.0), 5.8), (*K.ARM_LOW[1], F0 + 4.5, level(-8.0), 5.8)], part=277.0, draft=0.7))
    s.add(wall([(141.0, tz0, 268.6, F1 - 4.0, K.ARM_T), (125.5, top_z(125.5), 268.6, F1 - 4.0, K.ARM_T)], part=277.0, draft=0.6))          # its end by the drum steps down
    joint_pin = K.PINS[1]
    for (p, q) in ((K.FRONT_RIBS[0][0], joint_pin), K.FRONT_RIBS[1], K.FRONT_RIBS[2]):
        s.add(wall([(*p, ff - 1.0, level(p[0]) - 0.3, 6.6), (*q, ff - 1.0, level(q[0]) - 0.3, 6.6)], part=ff, draft=1.3, round=1.2))
    for p in K.PINS:
        deep = fb + 1.0 if p == joint_pin else K.ARM_BACK + 1.0                                     # the two on the walls run right through
        s.add(column(p, [(deep, 4.2), (level(p[0]) + 1.6, 3.9, 0.5)]))
    # ---- the pad and its round end behind: ring, crescent, the block round the upper hole, the domed boss and its webs
    R = pad_d / 2
    room = Polygon(K.CLEAR[3][2]).buffer(0.1)                                                     # the timing case's top corner: the pad and the crescent are flattened there
    pad = eased(spot(T, R).difference(room), 0.0, 5.0)
    rim = lambda t, a0, a1: pad.difference(pad.buffer(-t, 16)).intersection(Polygon([T] + [(T[0] + 90 * math.cos(a), T[1] + 90 * math.sin(a)) for a in np.radians(np.linspace(a0, a1, 25))]))
    s.add(C.prism("X", ring_of(pad), pad_back, pad_face + 2.0), column(T, [(pad_back - 1.8, PAD_RINGS[1], 1.0), (pad_back + 2.0, PAD_RINGS[1])]))
    s.add(C.prism("X", ring_of(rim(R - PAD_RINGS[0], 84.0, 245.0)), K.ARM_BACK, pad_back + 1.0))
    s.add(C.prism("X", ring_of(rim(5.4, -46.0, 84.0)), fb - 5.6, pad_back + 1.0))
    (h1y, h1z, h1r, _, _, h1x), (h2y, h2z, h2r, _, _, h2x) = K.PAD_HOLES
    below = Polygon([(16.0, 262.4), (h1y, h1z + 1.0), (-60.0, 266.0), (-60.0, 235.0), (16.0, 235.0)])       # the crescent: a band round its outside, its floor a little lower
    s.add(C.prism("X", ring_of(rim(4.2, 239.0, 322.0).intersection(below.buffer(2.0))), F0 + 4.0, pad_back + 1.0), C.prism("X", ring_of(pad.buffer(-1.0).intersection(below)), F0 + 7.4, pad_back + 1.0))
    s.add(column((h1y, h1z), [(h1x - 1.5, h1r - 0.2), (pad_back + 1.0, h1r + 0.6)]), column((h2y, h2z), [(K.ARM_BACK, h2r + 1.6), (pad_back + 1.0, h2r + 2.0)]))
    s.add(C.prism("X", [(13.0, 330.0), (-24.0, 331.0), (-28.0, 321.0, 3), (-14.0, 311.0, 4), (-8.0, 315.5, 4), (-1.0, 309.5, 2), (3.5, 312.0, 3), (12.0, 319.0, 3)], K.ARM_BACK, pad_back + 1.0))
    s.add(column(T, [(255.0, 8.8, 7.6), (pad_back + 1.0, 9.6)]))
    s.add(wall([(*T, 256.5, pad_back + 1.0, 4.6), (h1y, h1z, 249.0, pad_back + 1.0, 4.6)], part=pad_back), wall([(*T, 256.5, pad_back + 1.0, 4.6), (0.5, 320.0, K.ARM_BACK + 0.3, pad_back + 1.0, 4.6)], part=pad_back))

    # ---- the fan of ribs behind, from the port
    ribs = list(K.BACK_RIBS)
    ribs[4] = ((108.0, 212.0), (190.0, 252.0), 314.0, 235.0, 249.0)                                # [Ph] it runs up to the alternator's column
    ribs[3] = ((90.0, 257.0), (215.0, 265.0), 312.0, 235.0, 248.6)
    for k, (p, q, front, x_p, x_q) in enumerate(ribs):
        if k == 5:                                                                                 # (one of the leg's walls)
            continue
        s.add(wall([(*p, max(x_p, F0 + 2.0), front, 6.2), (*q, x_q, front, 6.2)], part=front, draft=0.9 if front > 300 else 1.4))

    # ---- the leg: the hollow for the alternator, walls, columns, tab
    a_front, a_back, at = SCOOP
    cone = lambda grow: [(SCOOP_BACK - 14.0, a_back + (a_back - a_front) * 14.0 / (PLATE[1] - SCOOP_BACK) + grow), (F1 + 6.0, a_front - (a_back - a_front) * (F1 + 6.0 - PLATE[1]) / (PLATE[1] - SCOOP_BACK) + grow)]
    s.carve(column((hy, hz), cone(0.0)))
    out = Polygon([(hy, hz), (hy - 4.0, hz + 90.0), (130.0, 290.0), (130.0, 184.0)])
    s.add(C.both(C.less(column((hy, hz), cone(at)), column((hy, hz), cone(0.0))), C.prism("X", ring_of(out), SCOOP_BACK, PLATE[1] - 1.0)))
    s.add(leaning(wall(curve(LEG_LEFT), part=PARTING, draft=0.9), *LEAN))
    for line in (LEG_LOW, LEG_TOP, LEG_RIGHT, LEG_OUTER):
        s.add(wall(curve(line), part=PARTING, draft=0.9))
    p0, pm = CAST_BACK, PARTING
    s.add(column(left, [(p0, 10.4, 0.8), (pm, 11.2), (F1 + 2.0, 10.2)]), column(low_right, [(p0, 10.5, 0.8), (pm, 11.5), (F1 + 2.0, 10.4)]))
    s.add(column(up_left, [(271.0, 8.8, 1.0), (F1 + 2.0, 9.4)]), column(up_right, [(279.0, 4.0), (287.0, 8.8, 3.0), (F1 + 2.0, 9.6)]))
    ax0, ax1 = K.ALT_BOSS_X
    s.add(column(K.FRAME_EXTRA, [(ax0 - 1.5, 10.0), (pm, 10.7), (F1 + 2.0, 10.4)]))
    s.add(C.prism("X", ring_of(eased(unary_union([spot(low_right, 6.0), spot(K.FRAME_EXTRA, 6.0)]).convex_hull, 0.0)), ax0 + 3.0, F1 + 2.0))
    s.add(column(K.ALT_BOLT, [(ax0 + 1.1, 10.8, 0.8), (pm, 11.6), (F1 + 2.0, 11.0)]), column(K.ALT_BOLT, [(ax0 - 1.5, 7.4), (ax0 + 4.0, 7.4)]))
    for p in K.LEG_BOLTS:
        s.add(column(p, [(F0 - 1.5, 10.3), (pm, 11.0), (K.LEG_FRONT_X + 1.5, 9.8)]))
    s.add(column(K.PIN[:2], [(F0 + 2.2, K.PIN[2]), (K.PIN[3], K.PIN[2] + 0.2)]))
    s.add(C.prism("X", [(163.0, 170.0), (154.5, 154.5, 6), (138.0, 142.5, 10), (134.8, 129.0, 9), (143.0, 103.0), (160.0, 112.0), (176.0, 127.0), (176.0, 137.0)], K.TAB[1], K.TAB[2], round=0.6))
    # ---- room for the steering pump and for the timing case
    s.carve(column(K.PAS_AT, [(K.TAB[2] + 0.5, K.STEERING_R + 0.2), (F1 + 6.0, K.STEERING_R + 0.2)]))
    for xa, xb, outline in K.CLEAR:
        s.carve(C.prism("X", ring_of(Polygon(outline).buffer(0.1)), xa - (6.0 if xa < 240 else 0.3), xb + (0.4 if xb < 300 else 6.0)))
    # ---- the way from the port to the chamber, left as cast: it rounds over into the port
    s.carve(C.prism("X", ring_of(eased(Polygon(K.CHANNEL), 2.0, 4.0)), K.CHANNEL_X, F1 + 6.0, draft=3.0, wide=1, exact=F1))
    mouth = ring_of(eased(Polygon(K.PORT_MOUTH), 0.0, 4.0))
    s.carve(C.prism("X", mouth, F0 + 40.0, F1 + 6.0), blend=5.0)
    s.carve(C.prism("X", mouth, F0 - 6.0, F0 + 60.0))
    s.soften(concave=2.4, convex=0.7, smooth=0.8 / voxel)
    return placed(s.solid(simplify=FINE), K.ZC)


def lettering(sketch, origin, across, out, height=0.8, sink=0.6):
    """Raised cast letters: a flat sketch laid on a face, reading along `across`, standing `height` out of it along `out`."""
    x, n = np.array(across, float), np.array(out, float)
    y = np.cross(n, x)
    M = np.column_stack([x, y, n, np.array(origin, float)])
    return C.MeshSolid(C.raised(sketch, -sink, height).m.transform(M))


# ---------------------------------------------------------------- the coolant pump's body
# [Ph] three photos of the pump solved together (bolts and shaft within 1.5 mm); X along the engine, heights above the crank
PUMP_LEVELS = (325.2, 328.7, 327.4, 336.0)          # the flange's gutter, the rim and pads round it, the strip along the arm, the top of the cover
PUMP_COVER_R = 45.0                                 # the round part of the cover
PUMP_ARM = ((98.0, 210.0), (81.0, 210.8), (73.6, 217.0), (72.6, 247.0), (78.0, 253.0), (97.0, 257.5), (130.0, 275.5), (140.0, 309.0), (175.0, 318.0), (200.0, 285.0), (194.0, 271.5), (158.0, 247.6), (115.0, 220.5))      # foot of the cover over the way to the port
PUMP_BOWL = (31.5, 25.5, 328.0)                     # the hollow round the nose: radius at the top, at the floor, the floor
PUMP_NOSE = (23.0, 21.4, 360.0)                     # the nose: radius at its foot, at its end, its end
PUMP_RIBS = ((49.0, 38.5), (133.3, 40.5), (209.6, 37.5), (314.7, 38.5))        # directions of the four ribs on the nose, how far out they end
PUMP_PADS = ((191.7, 262.7), (210.5, 321.1), (162.3, 359.1), (111.5, 303.0), (125.0, 271.8))   # the round pads on the rim
PUMP_DRAIN = (162.6, 12.0, 25.8, 347.0, 341.8, 6.0)                            # the block that carries the weep hole, above the nose: Y, width, how far out, its top, the hole's X and diameter


def pump_body(K, voxel=0.4):
    """The pump's body as cast, 1.5 of stock on the joint and on the bolt bosses, solid where the bearing sits."""
    voxel = COARSE or voxel
    W, back, front = K.W, K.PUMP_BACK, K.PUMP_FRONT
    gutter, rim, strip, top = PUMP_LEVELS
    bolts = list(K.PORT_BOLTS) + list(K.RING_BOLTS)
    joint, _ = housing_joint(K)
    outline = joint.buffer(-1.0, 16)
    s = C.Casting((back - 3.0, 50.0, 198.0), (PUMP_NOSE[2] + 4.0, 229.0, 370.0), voxel)
    whole = C.prism("X", ring_of(outline), back - 1.5, rim + 1.0, draft=1.5, wide=-1, exact=back)
    s.add(C.both(whole, side("X", gutter, -1)))
    arm_side = Polygon([(40.0, 190.0), (172.0, 190.0), (172.0, 256.0), (128.0, 278.0), (106.0, 290.0), (40.0, 290.0)])
    s.add(C.prism("X", ring_of(outline.intersection(arm_side)), back - 1.0, strip, draft=1.5, wide=-1))
    band = outline.difference(spot(W, 51.6)).difference(arm_side)
    for piece in getattr(band, "geoms", [band]):
        if piece.area > 2.0:
            s.add(C.prism("X", ring_of(piece), back - 1.0, rim))
    for p in PUMP_PADS:
        s.add(column(p, [(back, 4.8), (rim + 0.4, 4.6)]))
    # ---- the cover: round the nose and over the way to the port, its shoulders well rounded
    s.add(column(W, [(back, PUMP_COVER_R + 0.6), (top - 5.0, PUMP_COVER_R), (top, PUMP_COVER_R - 1.5, 6.0)]))
    fall = C.Shape((-1e3,) * 3, (1e3,) * 3, lambda x, y, z: (x - top - (y - 90.0) * 0.42) * 0.92)                # it falls away over the port
    s.add(C.both(C.prism("X", ring_of(eased(Polygon(PUMP_ARM), 0.0, 6.0)), back, top, draft=17.0, wide=-1, exact=strip - 1.0, round=5.0), fall, 4.0))
    # ---- the hollow round the nose, the nose, its ribs, the block with the weep hole
    r_top, r_floor, floor = PUMP_BOWL
    s.carve(column(W, [(floor, r_floor), (top, r_top), (top + 30.0, r_top + 8.0)]), blend=1.5)
    foot, tip, end = PUMP_NOSE
    s.add(column(W, [(back, foot + 1.5), (floor + 2.0, foot + 1.3, 1.0), (floor + 3.0, foot - 0.4), (end, tip, 1.2)]))
    for a, out in PUMP_RIBS:
        c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
        at = lambda x, r, w: (x, W[0] + r * c - w * d, W[1] + r * d + w * c)
        s.add(C.hull([at(x, r, w) for w in (-2.5, 2.5) for x, r in ((back + 2.0, 16.0), (end - 5.0, 16.0), (end - 6.5, 21.5), (top + 1.2, out - 1.5), (top - 2.0, out), (back + 2.0, out - 6.0))], round=1.8))
    y, w, out, level, _, _ = PUMP_DRAIN
    s.add(C.box(back + 2.0, level, y - w / 2, y + w / 2, W[1] + 10.0, W[1] + out, round=1.0))
    # ---- the bolts: room for their heads, bosses, a web from each to the cover
    for b in bolts:
        s.carve(column(b, [(front + 1.0, 9.8), (front + 14.0, 11.0)]))
        s.add(column(b, [(back - 1.0, 8.6), (front + 1.5, 8.1)]))
    for b in K.RING_BOLTS:
        u = np.array(W) - np.array(b)
        q = np.array(b) + u * (1.0 - (PUMP_COVER_R - 2.0) / np.linalg.norm(u))
        s.add(wall([(*b, back, front - 2.0, 8.0), (*q, back, front - 1.0, 8.0)]))
    s.add(wall([(*K.PORT_BOLTS[0], back, front - 2.0, 7.0), (77.0, 223.0, back, front - 2.0, 7.0)]))
    s.soften(concave=1.6, convex=0.7, smooth=0.5 / voxel)
    # ---- hollow behind: the room round the shaft and the way to the port, left as cast
    r_in = K.BORE[0]
    s.carve(C.less(column(W, [(back - 6.0, r_in), (top - 5.0, r_in - 2.5, 3.0)]), column(W, [(back - 7.0, 0.0), (back + 3.0, r_top + 3.0, 2.0), (top + 1.0, r_top + 1.0)])))
    s.carve(column(W, [(back - 6.0, r_in), (back + 3.0, r_in - 1.0, 2.0)]))
    under = C.Shape((-1e3,) * 3, (1e3,) * 3, lambda x, y, z: (x - (top - 5.0) - (y - 92.0) * 0.42) * 0.92)       # follows the cover down over the port
    s.carve(C.less(C.both(C.prism("X", ring_of(eased(Polygon(K.CHANNEL), 0.0, 4.0)), back - 6.0, top - 4.8, draft=20.0, wide=-1, exact=back, round=4.0), under, 3.0), column(W, [(back - 7.0, r_top + 3.0), (top + 1.0, r_top + 3.0)])))
    return placed(s.solid(simplify=FINE), K.ZC)


# ---------------------------------------------------------------- the thermostat housing
# [Ph] four photos solved together on the flange's holes; drawn as (X, Y, height above the head's bottom face)
TH_PROFILE = ((246.0, 9.0), (249.5, 12.5, 2), (258.0, 50.0, 40), (270.0, 74.0, 22), (296.0, 86.5, 14), (309.5, 97.5, 12), (314.0, 114.0, 14), (314.0, 149.5, 7), (250.0, 149.5, 7), (250.0, 98.0, 10), (246.0, 86.0))      # the duct and the box seen from the side
TH_INSIDE = ((250.6, 36.0), (253.5, 50.0, 40), (266.0, 78.0, 20), (292.0, 91.0, 12), (304.5, 101.0, 10), (309.0, 116.0, 10), (309.0, 144.5, 5), (255.0, 144.5, 5), (254.5, 98.0, 8), (250.6, 84.0))      # their inside
TH_MOUTH = ((230.0, 12.5), (245.6, 14.0), (253.0, 48.0, 40), (259.0, 64.0), (259.0, 95.0), (230.0, 95.0))      # the mouth, as far as it goes in behind the flange
TH_SIDES = (-21.6, -18.5, 33.0, 35.0)                # Y: the box's cam side (up to the elbow's joint), the duct's, the duct's manifold side, the box's
TH_POCKET = (11.2, 9.7)                              # radius of the hollows for the bolts' heads and a socket: the two upper bolts, the two lower ones
TH_NUMBERS = (("HRC 2651", 6.4, 1.4, 125.0), ("002", 6.4, 16.7, 137.6), (45.0, 9.6, 0.7))        # [Ph, the owner's engine] cast on the front: height of the letters, their middle (Y, height); the long shallow panel round the first: length, width, depth
TH_LUG = (246.5, 254.0, -21.0, -5.5, 138.0, 146.5)   # the small lug at the back, high up beside the joint: X, Y, heights


def thermostat_housing(K, voxel=0.45):
    """The housing as cast, 1.5 of stock on the flange, the elbow's joint and the ends of the bosses; hollow, the thermostat's chamber still to bore."""
    voxel = COARSE or voxel
    bolts = K.TH_BOLTS
    low, high = bolts[:2], bolts[2:]
    back, front = K.TH_BACK, K.TH_BACK + K.TH_FLANGE_T
    bx0, bx1, _, _, top = K.TH_BOX
    jx, jh, jr, _, jy = K.TH_JOINT
    s = C.Casting((back - 3.0, -42.0, 0.0), (bx1 + 4.0, K.TH_STUB[2] + 4.0, K.TH_RIDGE[1] + 6.0), voxel)
    y0, d0, d1, y1 = TH_SIDES
    mouth = eased(Polygon(K.TH_OUTLET), 0.0, 5.0)
    # ---- the flange: two round lugs above, two slotted ones below
    plate = unary_union([spot(b, K.TH_LUG_R) for b in high] + [spot((b[0], b[1] + 5.0), K.TH_LUG_R - 1.0) for b in low]).convex_hull
    plate = eased(plate.union(unary_union([spot(b, K.TH_LUG_R) for b in low])), 2.5)
    s.add(C.prism("X", ring_of(plate), back - 1.5, front, draft=1.0, wide=-1, exact=back))
    # ---- the duct that rises off it, wrapped round the mouth, and the box
    grow, _, (_, _, dh) = K.TH_DUCT
    foot = mouth.buffer(grow, 16).union(Polygon([(d0, dh - 6.0), (d1 - 4.0, dh - 6.0), (d1, dh + 6.0), (d1, 114.0), (d0, 114.0)]))
    foot = foot.buffer(-3.0, 16).buffer(6.0, 16).buffer(-3.0, 16)
    profile = [*TH_PROFILE]
    s.add(C.both(C.prism("X", ring_of(foot), back, bx1 + 2.0), C.prism("Y", profile, -60.0, 60.0), 2.0))
    s.add(C.both(C.prism("Y", profile, y0, y1, draft=0.5, wide=-1, round=5.0), side("Z", 87.0, 1), 3.0))
    # ---- the joint with the elbow: a round face with an ear above and below, the ears' lugs
    ears = [(jx, jh - K.TH_EARS), (jx, jh + K.TH_EARS)]
    joint = eased(unary_union([spot((jx, jh), jr)] + [spot(e, K.EAR_PAD) for e in ears]), 5.0)
    s.add(C.prism("Y", ring_of(joint), jy - 1.5, y0 + 12.0))
    for (x, h), end in zip(ears, (1.0, 6.0)):
        s.add(C.rod((x, jy - 1.0, h), (x, end, h), K.EAR_PAD, K.EAR_PAD - 0.6, round=1.0), blend=3)
    ry, rh = K.TH_RIDGE
    s.add(C.prism("Y", [(jx - 9.4, top - 6.0), (jx + 9.4, top - 6.0), (jx + 8.6, rh, 3), (jx - 8.6, rh, 3)], jy, ry + 8.0), blend=2)
    # ---- the bosses: the filler plug's, the bypass spigot's, the sensor's lump across the duct, the corner with the small spigot, the lug at the back
    px, py, ptop, pdia = K.TH_PLUG
    s.add(C.rod((px, py, top - 6.0), (px, py, ptop + 1.5), pdia / 2 + 0.5, pdia / 2), blend=4)
    s.carve(C.rod((px, py, ptop), (px, py, ptop + 12.0), pdia / 2 + 0.7))                           # its cap sits level with the ridge
    sx, sh, sy1, sdia, _, _ = K.TH_STUB
    s.add(C.rod((sx, y1 - 6.0, sh), (sx, sy1 + 1.5, sh), sdia / 2 + 0.6, sdia / 2), blend=1.5)
    nx, nh, nys, nr, ny1 = K.TH_SENSOR
    s.add(C.capsule((nx, nys + 6.0, nh), (nx, ny1 - nr + 1.0, nh), nr), C.rod((nx, nys - 1.5, nh), (nx, 0.0, nh), nr), blend=2.5)
    gx, gh = K.TH_SPIGOT[:2]
    s.add(C.box(gx - 11.0, bx1, y0, 4.0, gh - 9.5, top + 2.0, round=1.5), C.hull([(x, y, h) for y in (y0, 3.5) for x, h in ((gx - 9.0, 128.0), (bx1 - 0.5, 128.0), (gx + 6.7, gh - 6.5), (gx + 6.7, top + 2.0), (gx - 9.0, top + 2.0))], round=2.0))
    s.add(C.box(*TH_LUG, round=2.0), blend=2)
    # ---- hollows for the bolts' heads: they run up past the duct and die out in the box
    pockets = [(b, TH_POCKET[0]) for b in high] + [(b, TH_POCKET[1]) for b in low]
    for b, r in pockets:
        s.carve(C.rod((front, *b), (front + 24.0, *b), r), C.rod((front + 20.0, *b), (bx1 + 20.0, *b), r, r - 1.2))
    s.carve(C.box(gx - 9.0, bx1 + 9.0, jy - 9.0, K.TH_BOX[2] - 1.5, gh - 9.0, top + 9.0, round=1.0))              # room for the small spigot's hexagon
    # ---- inside, as the core left it
    keep = [C.rod((front - 2.8, *b), (bx1 + 20.0, *b), r + 3.2) for b, r in pockets]
    core = C.both(C.prism("X", ring_of(mouth.buffer(-0.4)), back - 5.0, front + 7.0), C.prism("Y", TH_MOUTH, -60.0, 60.0))
    rise = C.both(C.prism("X", ring_of(foot.buffer(-K.TH_DUCT[1])), front, bx1), C.prism("Y", TH_INSIDE, -60.0, 60.0), 3.0)
    room = C.both(C.prism("Y", TH_INSIDE, y0 + 19.6, y1 - 5.0, round=3.0), side("Z", 91.0, 1), 3.0)
    for k in keep:
        core, rise, room = C.less(core, k), C.less(rise, k, 1.5), C.less(room, k, 1.5)
    s.carve(core, rise, room)
    s.soften(concave=2.6, convex=1.1, smooth=0.6 / voxel)
    return placed(s.solid(simplify=FINE), K.HF)


# ---------------------------------------------------------------- the thermostat elbow
# [Ph] two photos of the bare elbow solved together on its joint face; (X, Y, height above the head's bottom face). The mouth is where the video has it
EL_BEND = ((282.0, -20.0, 117.5, 25.6), (282.6, -30.0, 117.5, 25.4), (285.5, -38.0, 117.4, 25.0), (292.0, -43.0, 117.0, 24.6), (303.0, -45.4, 116.2, 24.0), (318.0, -45.8, 114.8, 23.2), (332.0, -42.0, 113.2, 22.9),
           (343.5, -34.0, 111.6, 22.6), (351.5, -23.0, 110.4, 22.2), (354.6, -10.0, 109.8, 21.6), (355.0, 5.0, 109.5, 20.9), (355.0, 24.0, 109.5, 20.4))      # the middle of the pipe and its outside radius
EL_WALL = ((0.0, 5.4), (0.3, 4.2), (0.8, 4.0), (1.0, 3.5))           # wall thickness along it
EL_LIP = (21.9, 4.0)                # the bead at its end: radius, length
EL_RIB = (-9.4, ((-118.0, -60.0), (76.0, 135.0)), 1.8)       # the two short raised bands, underneath and on top (that one from the engine photos): Y, from and to (degrees round the pipe, from the front), height
EL_LETTERS = ("HRC2500", 6.6, 317.0, -47.6, 0.6)            # [Ph: two engine photos] the casting number on top of the bend: height of the letters, their middle (X, Y), how far they stand out


def thermostat_elbow(K, voxel=0.4):
    """The elbow as cast in sand: 1.5 of stock on the joint, the ears' spot faces, the mouth; hollow."""
    voxel = COARSE or voxel
    jx, jh, jr, _, jy = K.TH_JOINT
    eft = K.ELBOW[0]
    mouth = K.ELBOW_PATH[2]
    s = C.Casting((jx - jr - 4.0, -78.0, 69.0), (mouth[0] + 27.0, mouth[1] + 4.0, jh + K.TH_EARS + K.EAR_PAD + 4.0), voxel)
    ears = [(jx, jh - K.TH_EARS), (jx, jh + K.TH_EARS)]
    joint = eased(unary_union([spot((jx, jh), jr)] + [spot(e, K.EAR_PAD) for e in ears]), 5.0)
    s.add(C.prism("Y", ring_of(joint), jy - eft, jy + 1.5, draft=2.0, wide=1, exact=jy))
    P = curve(EL_BEND, 5)
    s.add(C.tube(P[:, :3], P[:, 3]))
    s.add(C.rod((jx, jy, jh), (jx, jy - 14.0, jh), 27.5, 25.0), blend=3)
    for x, h in ears:
        s.add(C.rod((x, jy, h), (x, jy - eft - 5.0, h), K.EAR_PAD - 0.2, K.EAR_PAD - 0.8), blend=3)
    b1, b2, bh, bd, _, _ = K.ELBOW_BOSSES
    for x, y in (b1, b2):
        s.add(C.rod((x, y, bh), (x, y, bh + 24.0), bd / 2 - 0.6, bd / 2 + 0.8, round=1.6), blend=5)
    y, bands, up = EL_RIB
    for a0, a1 in bands:
        s.add(C.tube([(mouth[0] + 21.1 * math.cos(math.radians(a)), y, mouth[2] + 0.2 + 21.1 * math.sin(math.radians(a))) for a in np.linspace(a0, a1, 12)], up + 0.6))
    s.add(C.rod((mouth[0], mouth[1] - EL_LIP[1], mouth[2]), (mouth[0], mouth[1] + 2.0, mouth[2]), EL_LIP[0], round=1.2), blend=1.5)
    t = np.linspace(0, 1, len(P))
    inside = P[:, 3] - np.interp(t, *zip(*EL_WALL))
    s.carve(C.tube(P[:, :3], inside), C.rod((mouth[0], mouth[1] - 12.0, mouth[2]), (mouth[0], mouth[1] + 9.0, mouth[2]), K.ELBOW[3] / 2), C.rod((jx, jy + 6.0, jh), (jx, jy - 10.0, jh), 20.2))
    s.soften(concave=3.4, convex=1.0, smooth=0.6 / voxel)
    return placed(s.solid(simplify=FINE), K.HF)


def elbow_letters(K, sketch):
    """The elbow's casting number: the letters cut out of a skin that lies just over the bend."""
    _, _, x, y, up = EL_LETTERS
    P = curve(EL_BEND, 5)
    s = C.Casting((x - 22.0, y - 6.0, 128.0), (x + 22.0, y + 7.0, 146.0), 0.35)
    s.add(C.tube(P[:, :3], P[:, 3] + up))
    s.carve(C.tube(P[:, :3], P[:, 3] - 1.8))
    skin = s.solid(simplify=0.01)
    letters = C.raised(sketch, 100.0, 160.0)
    return placed(C.MeshSolid(skin.m ^ letters.m), K.HF)
