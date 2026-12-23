"""The injection pump's castings as they leave the mould: housing, governor cover, compensator cover; and the lift pump's lower casting. Sculpted with partlib.casting;
fuel.py cuts the machined faces, bores and holes afterwards and adds the plugs and the shaft.

In the pump's own frame: x forward from the flange's front face, y toward the block, z toward the pump's top, the shaft on the x axis. mm.
[Ph] Read off photos of bare pumps (reference/photos/bare parts/injection pump) laid flat with their solved cameras: the outer side from 10,
the block side from 03 and 07, the front from 05, the rear from 06. Places on the two sides are good to about 1.5, depths across the pump to
about 2, the block side behind the plug and the lever (hidden in every photo) is a guess.

Each function takes f, the fuel module, for the numbers the machining shares with it.
"""
import math

from partlib import casting as C

OUT, IN = -1, 1                                 # the outer side (away from the block), the block side

# ---------------------------------------------------------------- housing
WALL = 30.5                                     # [Ph] half width of the upper box's flat walls
PROUD = 33.0                                    # [Ph] the ribs, the band under the joint
RIBS_OUT = (((-78.0, 39.3), (-78.0, 42.3), (-40.0, 42.0), (-29.0, 41.0), (-29.0, 40.0), (-40.0, 39.3)),          # [Ph] ribs of the outer side, (x, z)
            ((-60.5, 28.6), (-60.5, 31.4), (-42.0, 31.2), (-29.0, 30.4), (-29.0, 29.4), (-42.0, 28.6)),
            ((-61.7, 19.0), (-61.7, 54.0), (-58.6, 54.0), (-58.6, 19.0)),
            ((-45.6, 19.0), (-45.6, 54.0), (-42.6, 54.0), (-42.6, 19.0)),
            ((-76.6, 32.4), (-76.6, 41.0), (-74.0, 41.0), (-74.0, 32.4)))
DISCS_OUT = ((-99.0, 45.5, 6.4), (-82.7, 45.5, 6.2))                    # [Ph] x, z, radius of the flat cast discs
CLOCK_OUT, CLOCK_IN = (-90.7, 31.5, 5.8, 35.0), (-91.0, 31.0, 5.9, -62.0)      # [Ph] the date marks: x, z, radius, lean of the bar across it
NAME_OUT, NAME_IN = (-69.4, 29.9), (-74.5, 30.0)                        # [Ph] the maker's name: middle (x, z)
FRONT_WALL = 32.5                               # [Ph] half width of the step in front of the upper box
STEP_TAB = 39.0                                 # [Ph] how far its ledge reaches on the block side
EAR_POCKET = ((-15.2, 9.5, 3), (-26.0, 9.5, 3), (-26.0, 35.0, 3), (-15.2, 35.0, 3))    # [Ph] the deep pocket behind the flange's ear, block side
BELLY_IN = ((-14.0, -12.0), (-16.0, -27.0), (-27.0, -43.0, 5), (-49.0, -54.0, 5), (-62.0, -63.0, 5), (-88.0, -63.0, 6), (-99.0, -50.0, 3), (-99.0, -12.0))
BELLY_OUT = ((-14.0, -12.0), (-16.0, -28.5, 2), (-44.0, -29.5, 4), (-53.0, -45.0, 5), (-62.0, -63.0, 5), (-88.0, -63.0, 6), (-99.0, -50.0, 3), (-99.0, -12.0))    # [Ph] casting round the timing cylinder, (x, z)
LOBE = (-54.0, -119.3, -132.5)                  # [Ph] the two lobes under the rear part: their bottom, x of each


def above(p0, n):
    """Everything on the side of a plane that n points to."""
    k = math.sqrt(sum(c * c for c in n))
    n = [c / k for c in n]
    return C.Shape((-1e3, -1e3, -1e3), (1e3, 1e3, 1e3), lambda x, y, z: -((x - p0[0]) * n[0] + (y - p0[1]) * n[1] + (z - p0[2]) * n[2]))


def side(s, outline, y0, y1, draft=10.0, **k):
    """An outline (x, z) standing out of the side s of the pump, from depth y0 to y1 (both counted outward), wider at its root."""
    return C.prism("Y", list(outline), s * y0, s * y1, draft=draft, wide=-s, **k)


def disc(s, x, z, r, y0, y1, round=0.5):
    return C.rod((x, s * y0, z), (x, s * y1, z), r + 0.12 * abs(y1 - y0), r, round=round)


def housing(f, voxel):
    """The aluminium housing of the pump, with stock on the faces that are machined."""
    s = C.Casting((-145, -56, -68), (23, 50, 61), voxel)
    ft = f.FLANGE_T
    studs = f.studs_in_pump_frame()

    # ---- body: barrel, its narrower neck behind the flange, the block round the timing cylinder, the square rear part, the upper box
    s.add(C.rod((-114, 0, 0), (-28.5, 0, 0), f.BARREL[0] / 2, round=4.0), C.rod((-32, 0, 0), (-6, 0, 0), 28.5))
    s.add(C.box(-114, -95, -19, 20, -50, -10, round=3.0))
    s.add(C.prism("Y", BELLY_IN, -4, 27, round=3.0), C.prism("Y", BELLY_OUT, -26, 4, round=3.0), blend=4)
    rx0, rx1, rz0, rz1, ry = f.REAR_PAD
    s.add(C.prism("X", [(-27.5, -35.0, 5), (27.5, -35.0, 5), (29.5, -20), (29.5, 30), (-29.5, 30), (-29.5, -20)], rx0 - 1.5, rx1 - 2.0, round=1.0))
    ux0, ux1, uz, _, zj, jy = f.GOV_BOX
    s.add(C.prism("X", [(-WALL, zj + 2), (-WALL, 20.5, 2.5), (-24, 15), (24, 15), (WALL, 20.5, 2.5), (WALL, zj + 2)], ux0 - 0.5, ux1, round=2.0))
    s.add(C.prism("Z", [(ux0 - 1.5, -jy, 5), (ux1 + 1, -jy, 3), (ux1 + 1, jy, 3), (ux0 - 1.5, jy, 5)], uz + 0.3, zj + 2, draft=8, wide=1))

    # ---- in front of the upper box: the step with the ledge on the block side, the ridge the plug is in, the shoulder that runs into the outer ear
    sx0, sx1, sz1 = f.FRONT_STEP
    s.add(C.prism("Z", [(sx0 - 2, -28.0), (sx1 - 0.5, -28.0, 3), (sx1 - 0.5, FRONT_WALL + 0.5, 3), (sx0 - 2, FRONT_WALL + 0.5)], 26.0, sz1 + 0.6, round=0.6),
          C.prism("Z", [(sx0 - 2, -FRONT_WALL), (sx1 - 0.5, -FRONT_WALL, 3), (sx1 - 0.5, 20.0), (sx0 - 2, 20.0)], 41.0, sz1 + 0.6, round=0.6),
          C.prism("Z", [(-37.0, 28.0), (sx1 - 0.5, 28.0), (sx1 - 0.5, STEP_TAB, 3), (-37.0, STEP_TAB, 3)], 40.0, sz1 + 0.6, round=0.8))
    s.add(C.hull([(x, y, z) for x, y, z in ((-46, -WALL + 0.3, 40), (-46, -WALL + 0.3, 21), (-30.0, -PROUD + 0.1, 40), (-30.5, -PROUD + 0.3, 24), (-14, -PROUD + 0.1, 40), (-14, -PROUD + 0.6, 24), (-14, -29.0, 9),
                                             (-26, -27.0, 9), (-46, 20, 40), (-14, 20, 40), (-46, 20, 20), (-14, 20, 9))], round=1.5))       # the outer side rises toward the front: the ribs run out in it, with shallow valleys between them
    s.add(C.prism("X", [(24, 10), (WALL, 20.5, 3), (WALL, 44), (24, 44)], -46, -26.5, round=2.5))
    s.add(C.hull([(x, a * w, z) for a in (-1, 1) for x in (-40, -15.0) for w, z in ((9.4, 34), (9.4, 43.5), (5.4, 56.0))], round=0.8), blend=1.0)
    ex, ey, ez = f.TRUE_INLET
    s.add(C.rod((ex, ey, ez - 4), (ex, ey, ez + 1), 9.5, 9.0), blend=1.5)

    # ---- flange, with bosses for the nuts, and the webs that carry it
    s.add(C.prism("X", f.points_of(f.flange_outline()[0]), -ft + 0.6, 9.0, round=5.0), blend=2.5)
    s.add(C.hull([(x, y, z) for x, h, z in ((-24.0, 11.0, -22), (-21.0, 9.0, -33.5), (-12.0, 13.0, -22), (-12.0, 11.0, -33.5)) for y in (-h, h)], round=2.5), blend=2)
    for y, z in studs:
        s.add(C.rod((-ft - 2.6, y, z), (-ft + 3, y, z), 8.9, 9.4))
    for k in (OUT, IN):
        px0, px1, pz0, pz1, py, (qx, qz), qd, _ = f.SIDE_PLUG
        s.add(side(k, [(px0 + 1, pz0, 2.5), (px1, pz0, 2.5), (px1, pz1 - 1, 2.5), (px0 + 1, pz1 - 1, 2.5)], 18, py + (1.0 if k == OUT else -1.0), draft=4), blend=3)
        s.add(C.prism("X", [(k * 24.0, -10), (k * 26.0, -12), (k * 25.0, -27.5), (k * 18.0, -27.5)], -34, -12, round=1.5), blend=1.5)
    s.add(disc(IN, qx + 1.0, qz - 0.5, 10.0, 34, py + 0.6))

    # ---- the timing cylinder with the flanges of its two covers
    tx, tz, td, half = f.TIMING
    s.add(C.rod((tx, -half - 1.5, tz), (tx, half + 1.5, tz), td / 2), blend=5)
    diamond = f.points_of(f.timing_outline(1.6)[0])
    for k in (OUT, IN):
        s.add(side(k, diamond, 30.0, half + 1.5, draft=6, exact=k * half), blend=3)
    s.add(C.capsule((-37, 25.0, -32.5), (-58, 27.5, -36.5), 4.2, 4.8), blend=3)               # block side: the round ridge from the front to the cover's flange
    s.add(disc(IN, -33.0, -31.0, 4.7, 24, 29.0), disc(OUT, -34.0, -31.0, 0.01, 22, 22.1))

    # ---- the pads on the sides: six-sided, rear, the plugs and the unions
    corners, hy, (hx, hz) = f.HEXPAD
    for k in (OUT, IN):
        s.add(side(k, [(*c, 2.0) for c in corners], 20, hy + (1.0 if k == OUT else 0.0), draft=14, exact=k * hy), blend=2.5)
        s.add(side(k, [(rx0 - 1.5, rz0, 2), (rx1, rz0, 2.5), (rx1, rz1, 2.5), (rx0 - 1.5, rz1, 2)], 20, ry + 0.15, draft=4), blend=1.5)
    s.carve(C.rod((hx + 0.5, hy - 6.5, hz), (hx + 0.5, hy + 1.5, hz), 9.0, 17.0, round=1.0))                 # the dish, block side
    ix, iz, iface = f.INLET
    s.add(disc(IN, -113.0, 34.0, 12.8, 18, 39.0))

    # ---- walls of the upper box, outer side: ribs, discs, the recesses at the rear
    for r in RIBS_OUT:
        s.add(side(OUT, r, WALL - 3, PROUD - 0.2, draft=14), blend=0.8)
    for x, z, r in DISCS_OUT:
        s.add(side(OUT, [(x + (r + 2.3) * math.cos(a * math.pi / 24), z + (r + 2.3) * math.sin(a * math.pi / 24)) for a in range(48)], WALL - 3, WALL + 0.2), disc(OUT, x, z, r, WALL - 4, PROUD + 0.3))
    s.add(C.capsule((-81.8, -WALL + 0.6, 40), (-81.8, -WALL + 0.6, 34.3), 2.4), blend=0.8)
    s.add(side(OUT, [(-93.2, 47.0), (-93.2, 50.5), (-88.5, 50.5), (-88.5, 47.0)], WALL - 3, WALL + 1.0), side(OUT, [(-93.2, 41.2), (-93.2, 43.4), (-88.5, 43.4), (-88.5, 41.2)], WALL - 3, WALL + 1.6))
    for k in (OUT, IN):
        s.add(side(k, [(ux0 - 1, 35.0, 1), (-121.0, 35.0, 3), (-121.0, 54.0), (ux0 - 1, 54.0)], WALL - 3, WALL + 1.2, draft=20), blend=1)
        s.add(disc(k, -131.2, 43.3, 5.0, WALL - 3, WALL + 2.0, round=0.4))
        s.add(side(k, [(-119.8, 46.0), (-119.8, 54.0), (-117.4, 54.0), (-117.4, 46.0)], WALL - 3, PROUD - 0.4, draft=14))
        s.carve(side(k, [(ux0 - 4, 25.0), (-127.0, 25.0, 2), (-127.0, 33.0, 3), (ux0 - 4, 33.0)], WALL - 3.0, WALL + 8, draft=-20))
        s.add(side(k, [(-134.0, 20), (-131.4, 20), (-131.4, 36), (-134.0, 36)], WALL - 6, WALL - 0.6), blend=1)

    # ---- walls of the upper box, block side: a pocket under the joint, a slot below it, the ring with the small plug, bosses
    s.add(side(IN, [(-78.5, 38.9), (-78.5, 42.0), (-40.0, 42.0), (-40.0, 38.9)], WALL - 3, PROUD, draft=14), side(IN, [(-62.5, 38.9), (-62.5, 54), (-39.0, 54), (-39.0, 38.9)], WALL - 3, PROUD, draft=14), blend=0.8)
    s.carve(side(IN, [(-63.8, 43.2, 2), (-77.0, 43.2, 2), (-77.0, 51.4, 2), (-63.8, 51.4, 2)], WALL - 5.0, WALL + 8, draft=-12), side(IN, [(-64.0, 32.5, 2), (-83.5, 32.5, 2), (-83.5, 37.6, 2), (-64.0, 37.6, 2)], WALL - 4.0, WALL + 8, draft=-12))
    s.add(side(IN, [(-44.0, 34.0, 1.5), (-58.5, 34.0, 1.5), (-58.5, 38.0, 1.5), (-44.0, 38.0, 1.5)], WALL - 3, WALL + 1.8), blend=1)
    s.add(disc(IN, -82.7, 45.0, 6.8, WALL - 5, PROUD + 2.2), blend=1.2)
    s.add(disc(IN, -99.0, 45.5, 5.6, WALL - 4, PROUD + 0.3))
    s.add(disc(IN, -31.0, 28.0, 6.6, WALL - 6, WALL + 1.8), blend=1.5)
    for k, (x, z, r, a) in ((OUT, CLOCK_OUT), (IN, CLOCK_IN)):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        bar = [(x + u * ca - v * sa, z + u * sa + v * ca) for u, v in ((-8, -0.7), (8, -0.7), (8, 0.7), (-8, 0.7))]
        s.carve(C.less(C.rod((x, k * (WALL - 0.8), z), (x, k * (WALL + 3), z), r, r + 0.4), C.prism("Y", bar, k * 20, k * (WALL + 6))))

    rings = ((OUT, *DISCS_OUT[0]), (OUT, *DISCS_OUT[1]), (IN, -99.0, 45.5, 5.6), (IN, -82.7, 45.0, 6.8), (OUT, f.INLET[0], f.INLET[1], 14.4), (IN, -113.0, 34.0, 12.8))
    for k, x, z, r in rings:                                                # the groove round every disc and ring
        groove = C.rod((x, k * (WALL + 0.1), z), (x, k * 45, z), r + 2.1, r + 2.4)
        for k2, x2, z2, r2 in rings:
            if k2 == k:
                groove = C.less(groove, C.rod((x2, k * 10, z2), (x2, k * 70, z2), r2 + 0.3, r2 - 0.6))
        s.carve(groove)

    # the inlet union's tower
    s.add(C.rod((ix, -20, iz), (ix, -40.5, iz), 14.4, 13.0, round=1.0))
    s.add(C.rod((ix, -30, iz), (ix, -iface - 1.0, iz), f.BJ.eye_od / 2 + 1.6, f.BJ.eye_od / 2 + 0.8), blend=2)

    # ---- under the rear part: two lobes, a nub, the tablet with the core's number
    bot, x1, x2 = LOBE
    s.add(C.prism("Z", [(-137.5, -17, 5), (-111.5, -17, 3), (-111.5, 19, 3), (-137.5, 19, 5)], bot, -30, round=2.0), blend=3)
    s.add(C.rod((x1, -20.5, bot), (x1, -20.5, -22), 8.0, 8.6, round=2.0), C.rod((x2, -17.0, bot + 1.0), (x2, -17.0, -30), 5.2, 5.6, round=2.0), blend=1.5)
    s.add(C.prism("Z", [(-127.8, 8, 2), (-111.0, 8, 2), (-111.0, 25.5, 4), (-127.8, 25.5, 4)], bot - 0.5, -26, draft=2, wide=1, round=2.0), blend=1.5)
    s.add(disc(IN, -120.0, -40.5, 5.0, 20, 26.6), C.rod((-127.0, 4, -52), (-127.0, 4, -65.5), 4.0, 2.4, round=1.0), blend=0.6)
    for k in (OUT, IN):
        s.add(side(k, [(-109.0, -49.0, 1), (-101.0, -49.0, 1), (-101.0, -28.0, 1.5), (-109.0, -28.0, 1.5)], 12, 24.0, draft=5), blend=1)

    # ---- hollows: behind the ears, round the nuts, the notch for the front plug, the flange's flutes and three-cornered pockets
    s.carve(C.prism("Y", EAR_POCKET, 24.0, 60, draft=4, wide=1, round=3.0), blend=2)
    for y, z in studs:
        s.carve(C.rod((-ft - 22.0, y, z), (-ft - 2.2, y, z), 10.4, 10.6, round=3.0), blend=1.5)
    s.carve(C.prism("X", [(-17, 42), (17, 42), (12.0, 35.4), (9.0, 33.0, 1.5), (-9.0, 33.0, 1.5), (-12.0, 35.4)], sx1 + 0.4, 6))
    for x0, x1 in ((-5.5, -7.5), (-13.6, -14.6)):
        s.carve(C.capsule((x0, 33.0, -13.5), (x1, 24.2, -28.0), 2.7, 1.9))
    tri, depth = f.FLANGE_POCKET
    off = f.flange_outline()[2]
    for a in (30 + off, 150 + off, 270 + off):
        for m in (-1, 1):
            s.carve(C.prism("X", [(r * math.cos(math.radians(a + m * w)), r * math.sin(math.radians(a + m * w)), 1.8) for w, r in tri], -depth, 8, draft=9, wide=1, exact=0.0, round=1.0))

    # ---- inside the pilot ring: the cast bearing tube with its flat top and webs, a deep hollow round it
    pd, pl, pin = f.PILOT
    nd, nl, nt = f.NOSE
    s.carve(C.rod((-15.0, 0, 0), (14, 0, 0), pin / 2 + 0.3, round=2.0))
    s.add(C.both(C.rod((-16, 0, 0), (nl, 0, 0), 20.5, nd / 2 - 0.5, round=1.0), C.prism("X", [(-30, -30), (30, -30), (30, 2), (8.5, nt, 1.5), (-8.5, nt, 1.5), (-30, 2)], -17, nl + 1)), blend=1.5)
    for a in (60, 120, 180, 240, 300):
        c, d = math.cos(math.radians(a + 90)), math.sin(math.radians(a + 90))
        s.add(C.hull([(x, r * c - w * d, r * d + w * c) for x in (-14, pl - 2.5) for r in (17.0, pin / 2 + 1.0) for w in (-2.2, 2.2)], round=0.6), blend=1)
    s.add(C.prism("X", [(-8.5, nt - 4), (8.5, nt - 4), (8.0, pin / 2 + 1), (-8.0, pin / 2 + 1)], -14, pl - 1.0), blend=1)

    s.soften(concave=0.9, convex=0.6, smooth=0.8)
    return s.solid(simplify=0.03)


# ---------------------------------------------------------------- governor cover
BELL = ((94.0, 0), (94.0, 14.0), (103.0, 17.0), (109.7, 21.2, 1.5), (117.5, 25.6, 2), (127.5, 26.2, 2), (131.5, 28.6, 4), (137.5, 32.7, 5), (142.8, 35.2, 1.5), (144.0, 37.0), (152.0, 37.0), (152.0, 0))    # [Ph] outside of the compensator's bell: (z, radius)


def governor(f, voxel):
    """The governor cover with the compensator's bell, 2 of stock on its joint face and on the bell's."""
    s = C.Casting((-168, -46, 54), (-35, 48, 153), voxel)
    fb, ff, fw, _ = f.COVER_FLANGE
    zj = f.GOV_BOX[4]
    x0, x1, w, top = f.COVER_FRONT
    X = f.LDA_X

    def col(points, z0, z1, **k):
        return C.prism("Z", points, z0, z1, **k)

    # ---- the joint flange, the walls above it in steps, the low front part
    s.add(col([(fb, -fw, 5), (ff, -fw, 3), (ff, fw, 3), (fb, fw, 5)], zj - 2, 69.4, round=0.8))
    s.add(col([(-137.0, -24.0, 5), (-83.0, -26.0, 5), (-83.0, 31.0, 5), (-137.0, 31.0, 5)], 60, 79.0, round=2.0), blend=2)
    s.add(col([(-125.0, -28.5, 3), (-83.5, -28.5, 4), (-83.0, 31.0, 5), (-126.0, 31.0, 4)], 60, 92.5, round=2.5), blend=2)
    s.add(col([(-139.0, -21.0, 6), (-82.5, -21.0, 5), (-82.5, 31.0, 5), (-120.0, 31.0, 6), (-124.0, 21.0, 4), (-139.0, 21.0, 6)], 60, 108.6, round=4.0), col([(-132.0, -15.5, 5), (-83.0, -15.5, 5), (-83.0, 24.0, 5), (-132.0, 24.0, 5)], 90, 111.5, round=2.0), blend=2)
    s.add(col([(-139.0, -21.0, 5), (-101.0, -21.0, 3), (-101.0, 21.0, 4), (-139.0, 21.0, 5)], 90, 118.0, round=3.0), col([(-112.0, -21.0, 3), (-101.0, -21.0, 1.5), (-101.0, 17.0, 4), (-112.0, 17.0, 4)], 95, 128.0, round=1.0))
    s.add(col([(x0 - 6, -29.0), (x1, -29.0, 4), (x1, 29.5, 4), (x0 - 6, 29.5)], 60, top + 0.6, round=1.8), blend=2)
    ft = 67.0
    s.carve(C.both(C.both(above((x1, 0, ft + 1.2), (16.3, 0, 14.0)), above((x1, 6.0, 0), (19.4, -14.0, 0))), C.box(x1 - 25, x1 + 6, -46, 12, ft, ft + 24)))      # the sloping facet with its crease
    # ---- outer side: raised panel round the shaft's plug, the two D-shaped lugs, screw posts, the posts of the max-speed screw, bosses
    bx, by, bz, bd, _ = f.COVER_BOSSES[1]
    ring = C.rod((bx, by - 4, bz), (bx, -28.5, bz), bd / 2 + 2.6)
    s.add(C.less(col([(-86.0, -32.0), (-48.0, -32.0), (-48.0, -20.0), (-86.0, -20.0)], 60, 77.0, round=0.8), ring))
    for a, b, y in f.COVER_LUGS:
        m = (a + b) / 2
        s.add(col([(a + 0.2, -18), (a + 0.2, y + 6.0), (a + 1.4, y + 2.6), (a + 4.0, y + 0.4), (m, y), (b - 4.0, y + 0.4), (b - 1.4, y + 2.6), (b - 0.2, y + 6.0), (b - 0.2, -18)], 67.6, 78.6, round=0.8), blend=1)
    for k, (gx, gy, seat) in enumerate(f.GOV_SCREWS):
        if k != 2:
            s.add(C.rod((gx, gy, 60), (gx, gy, seat + 0.8), 6.5, 6.0), blend=1.5)
    for r0, r1, rz in f.RAILS[:2]:
        s.add(col([(r0, f.RAILS[2], 1.5), (r1, f.RAILS[2], 1.5), (r1, -18.0), (r0, -18.0)], rz, f.RAILS[4], round=1.0), blend=1.2)
    for bx, by, bz, bd, _ in f.COVER_BOSSES:
        k = 1 if by > 0 else -1
        s.add(C.rod((bx, k * 15.0, bz), (bx, by + k * 0.8, bz), bd / 2 + 0.8, bd / 2, round=0.6), blend=1.2)
    # ---- block side: the ledge, the return union's boss, the block with the tapped hole beside the bell
    a, b, y1, z0, z1 = f.COVER_LEDGE
    s.add(col([(a + 1, 18), (a + 1, y1 - 0.5, 4), (b + 1.5, y1 - 0.5, 5), (b + 1.5, 18)], z0, z1 + 0.6, round=1.2), blend=1.5)
    s.add(col([(a + 1, 18), (a + 1, y1 - 2.0, 3), (-73.0, y1 - 2.0, 3), (-73.0, 18)], z0 + 4, top, round=1.5), blend=1.5)
    ox, oz, oface = f.OUTLET
    s.add(C.rod((ox, 18, oz), (ox, oface + 0.8, oz), f.BJ.eye_od / 2 + 2.0, f.BJ.eye_od / 2 + 0.8), blend=3)
    s.add(col([(-98.0, 6.0, 1.5), (-86.0, 6.0, 1.5), (-86.0, 22.0, 1.5), (-98.0, 22.0, 1.5)], 96.0, 126.0, round=1.0), blend=1)
    # ---- rear: the overhanging block, the full-load screw's boss, the overflow's, the lug for the lead seal, the vent's
    c = f.COVER_SHELF
    s.add(col([(c[0], c[2] + 1, 2), (-126.0, c[2] + 1), (-126.0, c[3], 2), (c[0], c[3], 2)], c[4], c[5], round=1.2), blend=2)
    fy, fz, _, _, fbd, fbe, _ = f.FULL_LOAD_SCREW
    s.add(C.rod((-132.0, fy, fz), (fbe - 1, fy, fz), fbd / 2 + 1.6, fbd / 2 + 0.6), blend=4)
    vy, vz, _, vbd, vbe = f.OVERFLOW
    s.add(C.rod((-128.0, vy, vz), (vbe - 1, vy, vz), vbd / 2 + 1.0, vbd / 2, round=0.5), C.hull([(-150.0, vy + a * 5, 97) for a in (-1, 1)] + [(-137.0, vy + a * 7, 97) for a in (-1, 1)] + [(-137.0, fy + a * 5, 79) for a in (-1, 1)] + [(-141.0, fy + a * 4, 79) for a in (-1, 1)], round=2.0), blend=4)
    s.add(C.prism("Y", [(-155.0, 88.0, 1), (-155.0, 95.0, 1), (-134.0, 95.0), (-134.0, 88.0)], -20.5, -12.0, round=0.8), blend=1.5)
    ly, lz, l0, _, _ = f.LDA_VENT
    s.add(C.rod((l0 + 8.5, ly, lz), (X - 10, ly, lz), 8.6, 11.0), C.box(-147.5, -128.0, ly - 9.8, ly + 9.8, 112.5, 131.0, round=1.5), blend=1.0)
    # ---- the compensator's bell and its flange with the four ears
    s.add(C.turned((X, 0, 0), (X, 0, 1), BELL))
    flange = [(X + p[0], p[1]) for p in f.points_of(f.lda_outline())]
    s.add(col(flange, f.LDA_BELL[1], 152.0, draft=3, wide=1, round=1.0), blend=1)
    for px, py in f.lda_ear_at():
        s.add(C.rod((X + px, py, 141.8), (X + px, py, 148), 6.4, 7.0, round=0.8), blend=1.0)
    # ---- on the front part: the idle screw's post, the spring's stop post
    ix, iy, _, _, itip = f.IDLE_SCREW
    s.add(C.rod((ix, iy, 80), (ix, iy, itip + 0.6), 4.8, 4.0), col([(-45.2, 5.0, 1), (-40.3, 5.0, 1), (-40.3, 13.0, 1), (-45.2, 13.0, 1)], 80, 92.0, round=0.7), blend=1)
    # ---- room for the screws' heads
    for k, (gx, gy, seat) in enumerate(f.GOV_SCREWS):
        s.carve(C.rod((gx, gy, seat + 1.0), (gx, gy, seat + 32), 7.6 if k == 0 else 6.5, 7.8 if k == 0 else 6.6))

    s.soften(concave=2.0, convex=0.7, smooth=0.8)
    return s.solid(simplify=0.03)


# ---------------------------------------------------------------- compensator cover
def compensator(f, voxel):
    """The compensator's upper cover, round its own axis (x from there); 1.5 of stock under its flange."""
    s = C.Casting((-48, -41, 148), (44, 41, 176), voxel)
    z0, ztop = f.LDA_COVER[0][1], f.LDA_FLANGE_TOP
    s.add(C.turned((0, 0, 0), (0, 0, 1), [(z0 - 1.5, 0), (z0 - 1.5, 37.3), (ztop + 0.2, 37.3, 1.0), (156.6, 29.0, 2), (160.8, 23.6, 5), (164.4, 17.4, 3), (165.6, 15.2, 1.5), (172.6, 14.0), (174.2, 13.8), (174.2, 0)]))
    s.add(C.prism("Z", f.points_of(f.lda_outline()), z0 - 1.5, ztop + 0.2, round=1.0), blend=1.0)
    uy, uz, ud, uend = f.LDA_UNION
    ue = uend - f.LDA_X
    s.add(C.rod((-8.0, uy, uz + 1.0), (ue - 1.0, uy, uz), ud / 2 - 0.6, ud / 2 + 0.2, round=0.4), blend=3.5)
    for x, y in f.lda_ear_at():
        s.carve(C.rod((x, y, ztop + 0.6), (x, y, 180), 5.6, 6.2))
    s.soften(concave=1.8, convex=0.6, smooth=0.8)
    return s.solid(simplify=0.02)


# ---------------------------------------------------------------- lift pump
CUP = ((-9.0, 0), (-9.0, 5.0), (2.5, 12.6, 5), (8.5, 13.5, 4), (14.0, 17.0, 4), (24.0, 28.6, 5), (28.0, 30.4, 3), (38.0, 31.2), (38.0, 0))      # [Ph: silhouettes in 01, 03 and 05] the cup under the crimped rim, down to its neck: (height, radius)
COLUMN = (-34.5, 13.6, 12.6)                    # [Ph 02, 03] the box's outer end stands proud of its side walls: from here outward (y); half widths, end and side walls


def lift(f, voxel, outline):
    """The lift pump's lower casting: the flange with its hollow bolt bosses, the box with the levers' pivot across it, the neck and the cup.
    x from the pump's middle, y from the flange's face (outward is minus), z from the studs. outline: the flange's (x, z)."""
    s = C.Casting((-50, -80, -48), (50, 3, 50), voxel)
    ft, half, out = f.LIFT_FLANGE[0], f.E.LIFT_PUMP_FACE_V16[3], -f.LIFT_OUT
    bw, bout, b0, _ = f.LIFT_BODY
    s.add(C.prism("Y", outline, -ft, 2, draft=2, wide=1, exact=0.0, round=1.0))
    for a in (-1, 1):
        s.add(C.rod((a * half, -4, 0), (a * half, -ft - 8.0, 0), 12.4, 12.0, round=0.8), blend=2.5)
    y1, w1, w0 = COLUMN
    s.add(C.prism("X", [(-3, b0 - 1), (-bout + 2.5, b0 - 1, 5), (-bout + 2.0, 6), (-3, 14)], -w0, w0, round=2.0))                                        # box, its floor and outer end
    s.add(C.prism("Z", [(-w1, y1, 3), (-w1, -bout + 2.5, 5), (w1, -bout + 2.5, 5), (w1, y1, 3)], b0 - 1.2, 9, round=2.5), blend=1.5)
    s.add(C.hull([(a * w, y, z) for a in (-1, 1) for w, y, z in ((3.0, -4, -40), (3.0, -4, b0), (3.0, -36, b0), (2.4, -20, b0 - 4))], round=1.5), blend=2)                              # web under the floor to the flange's foot
    s.add(C.turned((0, out, 0), (0, out, 1), CUP), blend=2.5)
    s.add(C.hull([(a * w, y, z) for a in (-1, 1) for w, y, z in ((6.5, -4, 25), (6.5, -4, 4), (6.0, out + 8, 20), (6.0, out + 8, 4))], round=2.0), blend=2)                             # flange's top to the neck and the cup, with a rib along each side
    for a in (-1, 1):
        s.add(C.hull([(a * w, y, z) for w in (7.0, 10.0) for y, z in ((-4, 27), (-4, 2), (out + 14, 24), (out + 14, 2))], round=1.2), blend=1.5)
    pout, ph, pd, pl = f.LIFT_PIVOT
    s.add(C.rod((-pl + 1, -pout, ph), (pl - 1, -pout, ph), pd / 2 + 1.0, round=1.0), blend=2)
    s.add(C.box(pl - 5, pl - 1.2, -pout - 9.5, -pout - 5, ph - 2, ph + 2, round=0.6), blend=0.8)                                                           # the tab beside the pin
    s.add(C.rod((-17.5, out + 8, 14), (-17.5, out + 8, 26), 4.2, 4.6, round=1.0), C.rod((-w1 + 1, -36.5, 5.5), (-w1 - 3.2, -36.5, 5.5), 3.4, round=0.8), blend=1)         # the stop on the cup, the lever's stop on the box
    y, z = -40.3, -4.0
    oval = [(y + 2.7 * math.cos(k * math.pi / 12) + (2.6 if math.cos(k * math.pi / 12) > 0 else -2.6) * 0.6, z + 2.7 * math.sin(k * math.pi / 12)) for k in range(24)]
    s.add(C.less(C.prism("X", oval, w1 - 1, w1 + 1.3, grow=0.6), C.prism("X", oval, w1 - 2, w1 + 3, grow=-1.2)))                                            # the oval mark on its front side
    s.soften(concave=1.2, convex=0.6, smooth=0.8)
    return s.solid(simplify=0.02)
