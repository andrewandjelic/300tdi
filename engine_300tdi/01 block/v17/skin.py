"""The outside of the cylinder block as cast: walls, ribs, pockets, bosses and the flared front end, sculpted with partlib.casting.

Used by block.py, which cuts the machined faces, bores and holes afterwards. Every table is in mm in the engine's axes, heights
ABOVE THE CRANK: X to the front, Y to the manifold side. Read off photos of bare 300Tdi blocks (reference/photos/bare parts/block)
laid flat on the block's sides through cameras solved from the head bolt holes and side openings:
    pump side      23 (square on), 09, 24, 25, 08 (rear half)
    manifold side  10 (square on), 26, 17, 20, 29
    front          27, 28;   head face outline 26, 20;   rear 08, 15
Outlines (X, height) are good to about 2 mm, depths (Y) to 3 to 5; the pockets' floors are held clear of the crank's swing and the jacket.
"""
import math

from partlib import casting as C

import tdi300 as E

ZC = E.CRANK_Z
X0, X1 = E.BLOCK_REAR_X, E.BLOCK_FRONT_X
DH, SF = E.DECK_H, E.SUMP_FACE
RAW = 2.5                       # stock left on machined faces; block.py planes it off

# ---- walls between the ribs, as cross-sections (Y, height, corner radius) -------------------------------------------------------
CORE = [(-111.5, SF - RAW), (112.0, SF - RAW), (112.0, 0, 12), (108.0, 43, 3), (101.0, 47.5, 2), (100.0, 57, 9), (86.0, 82, 16), (76.5, 97, 6), (67.5, 101, 3),
        (67.5, 262, 3), (80.0, 266, 3), (80.0, DH + RAW), (-98.5, DH + RAW), (-98.5, 241, 10), (-128.0, 212, 18), (-128.0, 132, 9), (-107.0, 127, 5),
        (-105.5, 60, 20), (-109.0, 4, 10), (-111.5, -10, 8)]
RAIL_Y = 132.5                  # sump rail, both sides
FACE_L, FACE_R = 79.0, -117.0   # tops of the ribs: upper wall on the manifold side, pump side below the cam housing

# ---- manifold side: upper wall, pockets between the plug bosses and ribs (X, height, corner radius) ------------------------------
PLUG_X, PLUG_Z, PLUG_OD = (123.0, 0.0, -123.0), 187.6, 74.0
UPPER_L = [(233, 99.0), (-251, 99.0), (-251, 263), (233, 263)]
POCKETS_UPPER_L = [
    [(111, 268, 5), (66, 268, 5), (62, 200, 5), (86, 200, 6), (98, 209, 12), (111, 222, 5)],
    [(56, 268, 5), (6, 268, 5), (6, 224, 5), (22, 221, 12), (34, 208, 12), (41, 200, 6), (57, 200, 4)],
    [(-2, 268, 5), (-52, 268, 5), (-53, 200, 4), (-41, 200, 6), (-34, 208, 12), (-22, 221, 12), (-2, 224, 5)],
    [(-60, 268, 5), (-108, 268, 5), (-108, 222, 5), (-97, 211, 12), (-88, 200, 6), (-61, 200, 4)],
    [(-117, 268, 5), (-157, 268, 5), (-157, 236, 5), (-145, 226, 8), (-117, 226, 5)],
    [(106, 146, 5), (96, 156, 10), (84, 172, 6), (60, 172, 5), (58, 102, 5), (106, 102, 5)],
    [(51, 171, 4), (39, 171, 5), (30, 158, 12), (16, 150, 10), (3, 148, 4), (3, 102, 5), (52, 102, 5)],
    [(-7, 148, 4), (-18, 150, 10), (-31, 160, 12), (-40, 171, 5), (-54, 171, 4), (-55, 102, 5), (-7, 102, 5)],
    [(-61, 171, 4), (-90, 171, 5), (-99, 160, 12), (-110, 149, 5), (-110, 102, 5), (-61, 102, 5)]]
TAPPED_L = ((78.0, 166.0, 84.0), (78.0, 117.0, 84.0), (15.0, 122.0, 80.0))      # X, height, face Y: three tapped bosses (v15 and before drew cup plugs)
STUBS_L = ((-206.0, 202.0, 80.0, 11.0), (-224.0, 111.0, 78.0, 8.5))             # round-nosed lugs running to the rear face: X of the nose, height, Y, radius
# the box over the front of the wall: it carries the coolant passage to the pump housing's port
BOX_L = [(66, 268), (84, 267), (99, 256), (111, 243), (114.5, 226), (113.5, 208), (104, 200.5), (66, 197)]            # section (Y, height), X 166 to the front
LUG_L = [(222, 219, 3), (204, 219, 3), (204, 199, 6), (213, 189, 7), (222, 199, 6)]                                  # its tab with a tapped hole
STEP_L = [((78, 264), (90, 245), (103, 226), (103, 208), (66, 205))]                                                 # rear lifting pad: section (Y, height), X -180 to -160
# ---- manifold side below the ledge --------------------------------------------------------------------------------------------
ZIG_FACE = [(100.0, 47.0), (117.0, 41.0), (118.0, -6.0), (100.0, -6.0)]         # section of the band that carries the zigzag rib
ZIG_POCKETS = [                                                                   # mouths; the walls lean 40 degrees
    [(119, 47, 5), (70, 47, 5), (68, 8, 5), (104, 2, 5), (119, 2, 5)],
    [(24, 38, 5), (13, 30, 5), (19, 3, 4), (30, 3, 4)],
    [(6, 45, 8), (-126, 45, 8), (-63, -7, 9)],
    [(-13, 12, 4), (-37, -5, 3), (-8, -5, 4)],
    [(-86, -5, 3), (-103, 9, 4), (-106, -5, 3)],
    [(-155, 38, 9), (-131, 22, 6), (-126, 8, 5), (-126, -6, 5), (-222, -6, 5)],
    [(-167, 45, 5), (-204, 45, 8), (-220, 32, 8), (-243, 27, 6), (-243, 3, 5)]]
WEDGE_FRONT = [(76, 97), (84, 93), (108, 64), (112.5, 55), (111.5, 47.5), (100, 46), (70, 46)]                      # (Y, height), X 170 to the front
WEDGE_REAR = [(76, 90), (86, 87), (104, 76), (112, 56), (114, 35), (100, 32), (70, 32)]                             # X -207 to the rear
MOUNT_PAD = [(202, 24, 3), (131, 24, 3), (131, 2, 3), (143, -13, 5), (184, -13, 5), (202, -5, 4)]                     # two-hole pad, face Y 146
MOUNT_PAD_LOW = [(190, SF - RAW), (190, -60, 5), (150, -60, 8), (137, -52, 10), (131, -45, 9), (107, -45, 14), (104, -62, 5), (104, SF - RAW)]  # face Y 149
LOWER_L = [                                                                       # pockets between the slanted ribs under the belt
    [(229, -13, 5), (190, -13, 5), (190, -58, 5), (229, -58, 5)],
    [(181, -10, 4), (147, -10, 4), (147, -57, 6), (181, -57, 6)],
    [(136, -10, 4), (104, -10, 4), (101, -44, 6), (128, -40, 8), (136, -47, 4)],
    [(72, -13, 5), (42, -13, 5), (22, -57, 6), (21, -74, 5), (70, -74, 6), (74, -60, 6)],
    [(31, -13, 5), (-21, -13, 5), (-27, -40, 6), (-22, -57, 5), (0, -46, 12), (14, -51, 6)],
    [(-34, -13, 5), (-86, -13, 5), (-104, -50, 6), (-97, -74, 5), (-61, -74, 8), (-52, -62, 6), (-54, -40, 6)],
    [(-97, -13, 5), (-153, -13, 5), (-178, -64, 5), (-177, -74, 5), (-135, -74, 6), (-132, -58, 6), (-118, -47, 6)],
    [(-165, -13, 5), (-238, -13, 5), (-240, -60, 6), (-207, -66, 4), (-204, -74, 4), (-192, -74, 6)]]
# ---- pump side ----------------------------------------------------------------------------------------------------------------
WINDOW = (118.0 + 2, 97.0 + 2)
RECESSES = [                                                                      # between the cam housing and the belt
    [(-166, 133, 3), (-166, 105, 5), (-68, 105, 5), (-68, 133, 3)],
    [(-57, 133, 3), (-57, 105, 5), (-14, 105, 5), (-14, 133, 3)],
    [(-5, 133, 3), (-5, 105, 5), (61, 105, 5), (61, 133, 3)],
    [(-168, 93, 6), (-70, 93, 6), (-68, 60, 6), (-79, 49, 7), (-157, 49, 7), (-168, 61, 7)],
    [(-57, 92, 6), (-22, 92, 5), (-36, 74, 7), (-40, 60, 7), (-57, 44, 6)],
    [(18, 92, 5), (62, 92, 5), (55, 40, 6), (45, 46, 6), (40, 70, 9)],
    [(-181, 93, 5), (-224, 93, 5), (-181, 61, 5)],
    [(-251, 80, 4), (-240, 80, 5), (-182, 44, 4), (-201, 38, 6), (-251, 30, 4)],
    [(-251, 20, 4), (-214, 29, 6), (-182, 30, 5), (-180, 5, 6), (-251, 5, 4)],
    [(-168, 36, 4), (-159, 36, 6), (-140, 21, 6), (-139, 5, 5), (-168, 5, 5)],
    [(-101, 19, 6), (-78, 34, 6), (-70, 29, 4), (-70, 5, 5), (-101, 5, 5)],
    [(-58, 38, 5), (-37, 54, 6), (-24, 45, 6), (-21, 26, 6), (-22, 5, 5), (-58, 5, 5)],
    [(46, 36, 5), (58, 40, 4), (58, 5, 5), (22, 5, 5), (42, 12, 7)],
    [(66, 24, 4), (166, 24, 4), (166, 5, 5), (66, 5, 5)]]
LOWER_R = [                                                                       # slanted ribs under the belt
    [(-251, -12, 4), (-176, -12, 5), (-190, -48, 6), (-206, -54, 6), (-251, -54, 4)],
    [(-161, -12, 5), (-109, -12, 5), (-124, -47, 6), (-140, -56, 6), (-143, -74, 5), (-169, -74, 5), (-173, -44, 6)],
    [(-97, -12, 5), (-44, -12, 5), (-60, -60, 6), (-62, -74, 5), (-101, -74, 5), (-103, -60, 6), (-112, -43, 6)],
    [(-30, -12, 5), (-1, -12, 5), (-1, -49, 5), (-19, -58, 6), (-23, -74, 5), (-49, -74, 5), (-48, -60, 6)],
    [(11, -12, 5), (39, -12, 5), (62, -58, 6), (60, -74, 5), (17, -74, 5), (12, -52, 6)],
    [(52, -12, 5), (102, -12, 5), (125, -58, 6), (123, -74, 5), (77, -74, 5), (75, -60, 6)],
    [(115, -12, 5), (151, -12, 5), (158, -32, 6), (166, -44, 5), (163, -74, 5), (140, -74, 5), (139, -58, 6)]]
MOUNTS = ((-119.0, 13.0), (-2.5, 13.0), (-120.5, -67.5), (-3.5, -67.5))          # X, height of the four engine mount bosses, pump side
MOUNTS_L = ((0.5, 9.5), (-114.5, 9.5), (-1.0, -66.0), (-114.5, -66.5))           # the same, manifold side
MOUNT_FACE_R, MOUNT_FACE_L = -126.0, 129.0
SMALL_R = ((28.3, 24.8, -123.5, 13.0), (172.8, -24.0, -121.0, 15.0))             # X, height, face Y, radius: two small tapped bosses
SMALL_L = (-38.3, -44.0, 129.0, 14.5)                                             # the same on the manifold side (v15 and before: "skirt plug")
CORNER_R = (((-232, -57, 6), (-173, -57, 4), (-173, SF - RAW), (-232, SF - RAW)), ((167, -53, 6), (222, -53, 6), (222, SF - RAW), (167, SF - RAW)))
CORNER_HOLES_R = ((-214.8, -70.0, 15.0), (204.5, -71.5, 15.0))                   # large holes in those two blocks
SHOULDER_HOLES = (-167.0, -57.5, 58.6)                                            # X of the three small holes on the cam housing's top shoulder
_LX, _LZ = E.LIFT_PUMP_FACE_V16[1:3]
LIFT = tuple((_LX + x, _LZ + v, r) for x, v, r in E.LIFT_PUMP_OUTLINE_V16)
# ---- head face, pump side ------------------------------------------------------------------------------------------------------
TOWER_X, TOWER_R, TOWER_Y = (110.0, -112.0), 15.5, -115.5                         # round the two slots: middle, half width, centre of the round end
SLOT = (10.5, -118.5)                                                             # the slots: width, how far out they reach
BOLT_LOBE = 15.0
# ---- front end -----------------------------------------------------------------------------------------------------------------
FRONT_WEBS = (((-134, 213), (-196, 199), 5.0), ((-131, 163), (-201, 150), 5.0), ((-114, 92), (-200, 66), 5.0), ((-118, 4), (-186, 4), 5.0), ((-114, -30), (-150, -30), 5.0))
BELL = 42.0                                                                       # radius that joins the side walls to the front flange


REAR_PLATE_L = [(30, 141), (84, 141, 16), (108, 116, 20), (141, 78, 22), (146, 40, 20), (148, SF - RAW), (30, SF - RAW)]            # flange for the flywheel housing, each side [E: the housing hides it]
REAR_PLATE_R = [(-60, 122), (-112, 122, 16), (-138, 78, 22), (-155, 46, 18), (-153, -34, 14), (-152, SF - RAW), (-60, SF - RAW)]


def _inside(outline, y, v, margin):
    from shapely.geometry import Point, Polygon
    return Polygon([p[:2] for p in outline]).buffer(-margin).contains(Point(y, v))


def z(points):
    """Heights above the crank -> the engine's Z, for outlines whose second number is a height."""
    return [(p[0], p[1] + ZC, *p[2:]) for p in points]


def side(points, y0, y1, **k):
    """An outline (X, height) pushed across the engine from y0 to y1."""
    return C.prism("Y", z(points), y0, y1, **k)


def along(points, x0, x1, **k):
    """A section (Y, height) pushed along the engine."""
    return C.prism("X", z(points), x0, x1, **k)


def disc(x, v, y0, y1, r, r1=None, **k):
    return C.rod((x, y0, v + ZC), (x, y1, v + ZC), r, r1, **k)


def circle(u, v, r, n=28):
    return [(u + r * math.cos(2 * math.pi * k / n), v + r * math.sin(2 * math.pi * k / n)) for k in range(n)]


def hull2(circles):
    """Outline round several circles (u, v, r)."""
    from scipy.spatial import ConvexHull
    import numpy as np
    P = np.array([p for c in circles for p in circle(*c)])
    return [tuple(P[i]) for i in ConvexHull(P).vertices]


def rough_casting(voxel=1.25, front_flange=None, front_t=14.0, rear_lugs=(), rear_t=14.0, port_ear=None, leg_lug=None):
    s = C.Casting((X0 - 3, -212, ZC + SF - 4), (X1 + 3, 155, ZC + DH + 4), voxel)
    s.add(along(CORE, X0 - RAW, X1 + RAW))

    # ---- head face, pump side: bolt lobes, slot towers, bosses for the follower guide bolts, all running down into the cam housing
    top, foot = ZC + DH + RAW, ZC + 214
    for x, y, *_ in E.HEAD_BOLTS:
        if y < -100:
            s.add(C.rod((x, y, foot), (x, y, top), BOLT_LOBE + 1.0, BOLT_LOBE), blend=10)
    for x in TOWER_X:
        s.add(C.prism("Z", [(x - TOWER_R, -80), (x + TOWER_R, -80), (x + TOWER_R, TOWER_Y - TOWER_R, 13), (x - TOWER_R, TOWER_Y - TOWER_R, 13)], foot, top), blend=9)
    for x in E.FOLLOWER_X:
        s.add(C.prism("Z", [(x - 21, -80), (x + 21, -80), (x + 15, -106.5 - RAW, 13), (x - 15, -106.5 - RAW, 13)], foot, ZC + 270, round=5), blend=9)

    # ---- cam housing: faces of the two openings, the lift pump's boss, the rear end
    for x in E.SIDE_OPENING_X_V15:
        w, h = WINDOW[0] / 2, WINDOW[1] / 2
        c = E.SIDE_OPENING_Z_V15
        s.add(side([(x - w, c - h, 15), (x + w, c - h, 15), (x + w, c + h, 15), (x - w, c + h, 15)], -132 - RAW, -112, draft=6, wide=1))
    s.add(side(hull2(LIFT), E.LIFT_PUMP_FACE_V16[0] - RAW, -112, draft=6, wide=1, exact=E.LIFT_PUMP_FACE_V16[0]), blend=7)
    s.carve(C.prism("Z", [(-260, -45, 8), (-242, -45, 8), (-242, -215), (-260, -215)], ZC + 134, ZC + DH + 6), blend=5)                 # the rear face steps in beside cylinder 4
    s.carve(C.prism("Z", [(-206, -104), (-234, -84, 6), (-262, -78), (-262, -180), (-206, -180)], ZC + 236, ZC + DH + 6), blend=8)      # and the head face's corner is cut off there
    s.add(C.rod((-242 - RAW, E.CAMSHAFT_Y, ZC + E.CAMSHAFT_Z), (-215, E.CAMSHAFT_Y, ZC + E.CAMSHAFT_Z), 37, 40), blend=6)               # pad round the plug behind the camshaft

    # ---- pump side below the housing: the ribbed wall, the belt, the slanted ribs, the rail
    band = C.less(along([(-100, 134), (-115.5, 134), (FACE_R, 100), (FACE_R, -6), (-100, -6)], X0 + 1, 178), C.box(-260, 260, -90, 0, 0, 600))
    deep = [side(p, -140, -90, draft=20, wide=-1, round=3, exact=FACE_R, grow=2.3) for p in RECESSES]
    for p in deep:
        band = C.less(band, p)
    s.add(band)
    s.add(side(E_FILTER, -118 - RAW, -100, draft=8, wide=1))
    low = along([(-100, 2), (-123, 1, 4), (-126, -5, 4), (-128, -60), (-RAIL_Y, -74, 3), (-RAIL_Y, SF - RAW), (-100, SF - RAW)], X0 + 1, 226)
    for p in LOWER_R:
        low = C.less(low, side(p, -145, -90, draft=20, wide=-1, round=3, exact=-126, grow=2.6))
    s.add(low)
    for x, v in ((x, -58) for x, y in E.SUMP_BOLTS_BLOCK if y < -100):                                                                   # the lumps the sump screws go up into
        s.add(side([(x - 9, SF), (x + 9, SF), (x + 7, v, 5), (x - 7, v, 5)], -120.5, -100, draft=10, wide=1))
    for x, v in MOUNTS:
        s.add(disc(x, v, MOUNT_FACE_R - RAW, -98, 16.5, 19.0), blend=6)
    for x, v, y, r in SMALL_R:
        s.add(disc(x, v, y - RAW, -98, r, r + 2.5), blend=5)
    s.add(C.capsule((-2, -112, ZC + 14), (28, -112, ZC + 24), 10.0), blend=5)
    s.add(side(hull2(((-3.5, 62, 15), (-25.5, 62, 10.5), (18.5, 62, 10.5))), -118 - RAW, -100, draft=16, wide=1), blend=5)               # two-bolt port
    for p in CORNER_R:
        s.add(side(p, -125 - RAW, -100, draft=5, wide=1), blend=4)

    # ---- manifold side, upper wall
    wall = side(UPPER_L, 60, FACE_L)
    for p in POCKETS_UPPER_L:
        wall = C.less(wall, side(p, 50, 95, draft=20, wide=1, round=2, exact=FACE_L, grow=1.6))
    s.add(wall)
    for x in PLUG_X:
        s.add(disc(x, PLUG_Z, 60, 80.0, PLUG_OD / 2 + 3, PLUG_OD / 2))
    for x, v, y in TAPPED_L:
        s.add(disc(x, v, 60, y + RAW, 15.0, 12.5), blend=5)
    s.add(C.capsule((74, 70, ZC + 166), (76, 72, ZC + 117), 8.5), disc(-74, 114, 60, 76, 10.5, 10.0))
    s.add(disc(128.5, 123.5, 60, 78 + RAW, 17, 15), blend=4)
    dx, dz, dy = E.DIPSTICK_SCREW
    s.add(disc(dx, dz, 60, dy + RAW, 12, 10), blend=5)
    for x, v, y, r in STUBS_L:
        s.add(C.capsule((x, y, ZC + v), (X0 - 8, y, ZC + v), r, r), blend=6)
    s.add(C.hull([(x, y, ZC + v) for x in (166, X1 + RAW) for y, v in BOX_L] + [(122, 66, ZC + 262), (122, 81, ZC + 260), (128, 66, ZC + 205), (140, 80, ZC + 206)], round=6), blend=5)
    s.add(side([(181, 242, 3), (158, 242, 3), (158, 203, 3), (181, 203, 3)], 90, 114.5, draft=4, wide=-1), side([(181, 242, 3), (158, 242, 3), (158, 221, 3), (181, 221, 3)], 90, 118, draft=4, wide=-1))
    s.add(side(LUG_L, 88, 112 + RAW, draft=4, wide=-1), blend=3)
    for sec in STEP_L:
        s.add(along(sec, -180, -160), blend=6)
    s.add(C.hull([(-158, 66, ZC + 262), (-158, 94, ZC + 240), (-158, 82, ZC + 222), (-120, 74, ZC + 222), (-120, 70, ZC + 230), (-158, 66, ZC + 215)], round=4), blend=6)

    # ---- manifold side, below the ledge
    zig = along(ZIG_FACE, X0 + 1, 126)
    for k, p in enumerate(ZIG_POCKETS):
        zig = C.less(zig, side(p, 100, 123, draft=40 if k in (2, 5) else 22, wide=1, exact=117.5, grow=2.6))
    s.add(zig)
    s.add(along(WEDGE_FRONT, 170, X1 + RAW), along(WEDGE_REAR, X0 - RAW, -207), blend=5)
    belt = along([(100, 1), (118, 0, 4), (130, -4, 3), (131, -9, 3), (129, -60), (RAIL_Y, -74, 3), (RAIL_Y, SF - RAW), (100, SF - RAW)], X0 + 1, 229)
    for p in LOWER_L:
        belt = C.less(belt, side(p, 90, 160, draft=20, wide=1, round=3, exact=130, grow=2.8))
    s.add(belt)
    for x, y in E.SUMP_BOLTS_BLOCK:
        if y > 100 and x < 90:
            s.add(side([(x - 10, SF), (x + 10, SF), (x + 8, -58, 5), (x - 8, -58, 5)], 100, 121, draft=10, wide=-1))
    s.add(side(MOUNT_PAD, 90, 146 + RAW, draft=3, wide=-1), blend=4)
    s.add(side(MOUNT_PAD_LOW, 100, 149 + RAW, draft=3, wide=-1), blend=4)
    for x in (185.5, 141.5):
        s.add(side([(x - 4, -5, 2), (x + 4, -5, 2), (x + 4, -66, 2), (x - 4, -66, 2)], 100, 138, draft=3, wide=-1), blend=4)
    s.add(C.rod((87, 114, ZC - 72), (87, 114, ZC - 6), 12.5, 11.5), blend=5)
    gx, gz = E_GALLERY
    s.add(disc(gx, gz, 90, 116 + RAW, 27, 23), blend=6)
    for x, v in MOUNTS_L:
        s.add(disc(x, v, 98, MOUNT_FACE_L + RAW, 19.5, 16.5), blend=6)
    x, v, y, r = SMALL_L
    s.add(disc(x, v, 98, y + RAW, r + 2.5, r), blend=5)
    tx, tz = E.TURBO_OIL_DRAIN_AT
    s.add(side([(tx - 14, tz + 1, 13), (tx + 14, tz + 1, 13), (tx + 15, tz - 17, 3), (tx - 15, tz - 17, 3)], 70, 98 + RAW, draft=5, wide=-1), disc(tx, tz, 70, 98 + RAW, 15.5, 14.0), blend=4)

    # ---- ends: the flared front flange with its webs, the lugs for the flywheel housing, the rear foot
    if front_flange:
        s.add(along(front_flange, X1 - front_t, X1 + RAW), blend=BELL)
        for (ya, va), (yb, vb), r in FRONT_WEBS:
            s.add(C.capsule((X1 - 52, ya, ZC + va), (X1 - 8, yb, ZC + vb), r), C.hull([(X1 - 52, ya, ZC + va - r), (X1 - 52, ya, ZC + va + r), (X1 - 6, yb, ZC + vb - r), (X1 - 6, yb, ZC + vb + r), (X1 - 6, ya, ZC + va - r), (X1 - 6, ya, ZC + va + r)]), blend=14)
    for g, plate in ((1.0, REAR_PLATE_L), (-1.0, REAR_PLATE_R)):
        for y, v in rear_lugs:
            if y * g > 0 and not _inside(plate, y, v, 8.0):
                raise RuntimeError(f"a flywheel housing bolt at {y}, {v} is too near the edge of the rear flange")
        s.add(along(plate, X0 - RAW, X0 + 8), blend=12)
    sy, sv = E.STARTER_AXIS[0] * math.cos(math.radians(E.STARTER_AXIS[1])), E.STARTER_AXIS[0] * math.sin(math.radians(E.STARTER_AXIS[1]))
    s.carve(C.rod((X0 - 8, sy, ZC + sv), (X0 + 40, sy, ZC + sv), 59.0), blend=3)                                                          # the flange dips round the starter's nose
    for y, v in rear_lugs:
        s.add(C.rod((X0 - RAW, y, ZC + v), (X0 + rear_t + RAW, y, ZC + v), 12.0), blend=4)
    s.add(along([(100, -34, 3), (147, -34, 4), (150, SF - RAW), (100, SF - RAW)], X0 - RAW, X0 + 13), blend=4)
    if port_ear:
        s.add(along(port_ear[0], X1 - port_ear[1], X1 + RAW))
    if leg_lug:
        s.add(along(leg_lug[0], X1 - leg_lug[1], X1 + RAW), blend=5)

    s.soften(concave=4.0, convex=1.6)
    return s.solid(simplify=0.05)


E_FILTER = [(75, 122.5, 6), (158, 122.5, 6), (180, 30, 8), (46, 30, 8)]            # outline of the oil filter's face
E_GALLERY = (47.2, 28.3)


def side_cover(middle, ys, half, dome, pipe, posts):
    """The breather cover ERR4706 as cast [Ph: two photos of the bare part]: a plate with a raised rim, a square dome with a round
    shoulder that climbs into the pipe, three tall posts leaning on it and three low bosses.
    ys: gasket face, plate's outer face, dome's outer face (outward is -Y); posts: [(X, Z, tall, how far a low boss stands out)]."""
    wx, wz = middle
    y_g, y_p, y_d = ys
    fw, fh = half
    dx0, dx1, dz0, dz1 = dome
    xp, y_pipe, pod, top = pipe
    s = C.Casting((wx - fw - 6, y_d - 8, wz - fh - 6), (wx + fw + 6, y_g + 6, wz + fh + 12), 0.5)
    plate = lambda x0, x1, z0, z1, r: [(wx + x0, wz + z0, r), (wx + x1, wz + z0, r), (wx + x1, wz + z1, r), (wx + x0, wz + z1, r)]
    s.add(C.prism("Y", plate(-fw, fw, -fh, fh, 17.0), y_p, y_g + 2.0, draft=1.5, wide=1, round=0.8))
    s.carve(C.prism("Y", plate(-37.0, fw - 5.0, -fh + 5.0, fh - 5.0, 12.0), y_p - 2.0, y_p + 3.8, draft=12, wide=-1, exact=y_p + 3.8, round=1.0))
    s.add(C.capsule((wx - 42.0, y_p + 2.2, wz + 1.0), (wx - 20.0, y_p + 1.6, wz + 1.0), 2.0))                       # the bridge across the channel beside the dome
    s.carve(C.prism("Y", plate(-fw + 6.0, -fw + 17.5, -15.0, 15.0, 4.0), y_p - 2.0, y_p + 3.5, draft=12, wide=-1, exact=y_p + 3.5, round=1.0))
    s.add(C.prism("Y", plate(dx0, dx1, dz0, dz1, 9.0), y_d, y_p + 6.0, draft=4.0, wide=1, round=4.5), blend=4)
    s.add(C.tube([(xp, y_pipe + 1.5, wz + dz1 - 16.0), (xp, y_pipe + 0.5, wz + dz1 - 4.0), (xp, y_pipe, top - 3.0)], [11.5, 11.8, pod / 2 + 2.4]), blend=5)
    s.add(C.prism("Z", [(xp - pod / 2 - 3.5, y_pipe), (xp + pod / 2 + 3.5, y_pipe), (xp + pod / 2 + 5.5, y_p + 6.0), (xp - pod / 2 - 5.5, y_p + 6.0)], wz + dz1 - 10.0, top - 1.0), blend=3)
    for x, z, tall, out in posts:
        if tall:
            s.add(C.rod((x, y_d - 3.5, z), (x, y_p + 6.0, z), 8.2, 9.4), blend=4)
        else:
            s.add(C.rod((x, y_p - out - 0.8, z), (x, y_p + 6.0, z), 8.4, 9.0), blend=1.0)
    s.soften(concave=2.2, convex=0.9, smooth=1.0)
    return s.solid(simplify=0.03)


def bar_cap(x, w, half, zs, gap, step, waist):
    """A main bearing cap's rough casting, with 1.5 of stock on its machined faces. zs: bolt pads, joint face; gap: the waist lies between these Y."""
    z0, z1 = zs
    y0, y1 = gap
    s = C.Casting((x - w / 2 - 5, -half - 4, z0 - 5), (x + w / 2 + 5, half + 4, z1 + 5), 0.5)
    s.add(C.prism("X", [(-half, z1 + 1.5), (-half, z0 - 1.5, 9), (half, z0 - 1.5, 9), (half, z1 + 1.5)], x - w / 2 - 0.4, x + w / 2 + 0.4))
    for e in (-1, 1):
        ya, yb = sorted((e * y0, e * y1))
        s.carve(C.prism("X", [(ya, z0 - 9), (yb, z0 - 9), (yb, z0 + step, 3.0), (ya, z0 + step, 3.0)], x - w, x + w))
        for g in (-1, 1):
            s.carve(C.box(*sorted((x + g * (w / 2 - waist), x + g * (w / 2 + 9))), ya, yb, z0 - 9, z1 - 40, round=3.0))
    s.soften(concave=3.0, convex=1.6, smooth=1.0)
    return s.solid(simplify=0.03)
