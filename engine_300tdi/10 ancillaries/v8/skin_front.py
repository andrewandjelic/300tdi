"""The rough castings at the front of the engine: the belt tensioner's case and arm, the steering pump's two halves, the alternator's two end
brackets. Sculpted with partlib.casting; ancillaries.py cuts the machined faces, bores and holes afterwards.

X to the front, Y to the manifold side, Z up, mm. Directions are seen from the front, degrees from +Y toward +Z.
[Ph] = read off photos of the bare part through solved cameras, [E] = estimate.
FRONT_VOXEL=1.0 in the environment builds everything on a coarser grid, for a quick look while shaping.
"""
import math
import os

from shapely.geometry import LineString, Point, Polygon as Area
from shapely.ops import unary_union

from partlib import casting as K

RAW = 1.5                   # stock left on machined faces


def grid(fine):
    return float(os.environ.get("FRONT_VOXEL", fine))


# ---------------------------------------------------------------- outlines (Y, Z) with shapely, so that circles, webs and lugs join in clean arcs
def dot(p, r):
    return Point(p).buffer(r, 48)


def web(*discs):
    """The hull round some discs [(point, radius)]."""
    return unary_union([dot(p, r) for p, r in discs]).convex_hull


def smooth(area, inside=0.0, outside=0.0):
    """An outline with its inside corners rounded by one radius and its outside corners by another."""
    if inside:
        area = area.buffer(inside, 32).buffer(-inside, 32)
    if outside:
        area = area.buffer(-outside, 32).buffer(outside, 32)
    return area


def points(area):
    return list(area.simplify(0.01).exterior.coords)[:-1]


def slab(area, x0, x1, **k):
    """An outline (Y, Z) pushed along the engine."""
    return K.prism("X", points(area), x0, x1, **k)


def polar(p, r, deg):
    return (p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg)))


def leaning(p, deg, a, b, x1):
    """All that is in front of a plane which leans forward outward: a, b = (distance from p in direction deg, X of the plane there); up to x1."""
    slope = (b[1] - a[1]) / (b[0] - a[0])
    at = lambda d, t: (p[0] + d * math.cos(math.radians(deg)) - t * math.sin(math.radians(deg)), p[1] + d * math.sin(math.radians(deg)) + t * math.cos(math.radians(deg)))          # noqa: E731
    far = 60.0
    pts = [(a[1] + slope * (d - a[0]), *at(d, t)) for d in (a[0], far) for t in (-far, far)] + [(x1, *at(d, t)) for d in (a[0], far) for t in (-far, far)]
    return K.hull(pts)


def sector(p, r0, r1, a0, a1, corner):
    """Part of a ring about p from direction a0 to a1, its corners rounded."""
    n = max(4, int(abs(a1 - a0) / 3))
    arc = [polar(p, r1, a0 + (a1 - a0) * k / n) for k in range(n + 1)] + [polar(p, r0, a1 - (a1 - a0) * k / n) for k in range(n + 1)]
    return smooth(Area(arc), 0.0, corner)


# ---------------------------------------------------------------- belt tensioner: read off the photo of its back laid flat, two side views and a front view, solved together (2.4 px per 1000)
CASE_CORNER = ((-9.6, 40.9), (-38.3, 27.0), (-44.4, 12.2), (-35.7, -11.3))      # [Ph] corner the spring's hook comes out at, from the stud (Y, Z)
CASE_STOP = ((40.5, 3.0), (47.4, -14.8), (40.9, -30.5), (27.0, -30.0))          # [Ph] the stop beside the arm
STOP_TAB = (8.5, 42.9)      # [Ph] how far it reaches forward beside the arm's drum, its inside radius
CASE_POCKETS = ((16.5, 32.0, 11.0, 71.0), (17.0, 32.5, 111.0, 168.0), (15.8, 31.5, 180.0, 236.0), (16.5, 32.0, 245.5, 262.0), (16.5, 31.5, 303.0, 362.0))     # [Ph] shallow pockets in its back: radius from, to, direction from, to
CASE_CONE = (8.0, 3.2)      # [Ph] the back of its wall leans in: over how much of its length, by how much
LUG_SLOPE = (-0.6, 8.0)      # [Ph] how far the backs of the corner and of the stop lie in front of the case's back (the corner's is planed flush with it)
HOOK = (183.0, 171.0)       # [Ph] the two small bosses either side of the slot for the hook, their directions
ARM_FLAT = ((12.0, 39.0), (82.0, -15.5))        # [Ph] the arm's upper edge, a straight line: from the drum, from the stud (Y, Z)
ARM_LOW = ((-16.0, -36.7), (8.0, -47.0), (22.0, -44.0), (64.5, -52.5))   # [Ph] its lower edge: the drum's tangent, a corner, a step, to the end
ARM_END = 18.0              # [Ph] radius round the pulley's axis
ARM_POCKETS = (((48.5, -35.5), (44.0, -44.0), (32.5, -42.0), (32.0, -38.0), (40.5, -31.5)), ((56.0, -16.5), (49.7, -30.0), (43.0, -27.0), (48.0, -14.0)), ((63.5, -5.5), (59.5, -13.5), (50.0, -9.0), (53.5, 2.0)))      # [Ph; the second and third partly behind the stop] pockets in the back of the arm
ARM_SQUARE = (13.4, 27.5)   # [Ph] the square recess behind the pulley's bolt: size, turned


def tensioner_case(at, z0, back, front, r, keep_out):
    """The fixed cup. at = the stud (Y, Z), back = its face on the pump housing, front = where the arm turns against it, r = its radius; keep_out: outlines (Y, Z) of what is beside it, over their X."""
    p = (at[0], at[1] + z0)
    rel = lambda q: (p[0] + q[0], p[1] + q[1])          # noqa: E731
    s = K.Casting((back - RAW - 2, p[0] - 50, p[1] - 47), (front + STOP_TAB[0] + 3, p[0] + 54, p[1] + 47), grid(0.45))
    cone, lean = CASE_CONE
    s.add(K.turned((back - 0.9, *p), (front, *p), [(0, 0), (0, r - lean, 2.4), (cone + 0.9, r), (front + RAW - back, r), (front + RAW - back, 0)]))        # its back's rounded edge is as cast: only 0.9 is planed off
    corner = smooth(unary_union([Area([rel(q) for q in CASE_CORNER]), dot(p, r - 6)]).convex_hull, 0, 2.0)
    stop = smooth(Area([rel(q) for q in CASE_STOP]).union(dot(p, r - 1.5)), 7.0, 1.2)
    # both lugs slope back to the case's back face
    s.add(K.both(slab(corner, back - 1, front + RAW), leaning(p, 155.0, (r - 5.0, back - 0.9), (46.5, back + LUG_SLOPE[0]), front + RAW), 1.5))
    s.add(K.both(slab(stop, back - 1, front + RAW), leaning(p, -25.0, (r - 5.0, back - 0.9), (48.5, back + LUG_SLOPE[1]), front + RAW), 1.5))
    s.add(slab(smooth(stop.intersection(Area([p, polar(p, 90, -12.5), polar(p, 90, -40.0)])).difference(dot(p, r - 4)), 0, 1.0), front - 4, front + STOP_TAB[0], round=0.8))
    s.carve(K.rod((front, *p), (front + 30, *p), STOP_TAB[1]))
    for a in HOOK:
        q0, q1 = polar(p, r + 1.5, a), polar(p, r + 1.5, a)
        s.add(K.rod((back + 7.0, *q0), (front - 1.0, *q1), 3.4, round=0.6), blend=1.5)
    for r0, r1, a0, a1 in CASE_POCKETS:
        s.carve(slab(sector(p, r0, r1, a0, a1, 2.0), back - 3, back + 2.0, draft=12, wide=-1, round=0.6))
    s.add(slab(Area([polar(p, r - 1, 70.0), polar(p, r + 0.7, 70.0), polar(p, r + 0.7, 72.0), polar(p, r - 1, 74.0)]), back + cone + 0.5, front + RAW))        # the little step where the mould's halves met
    for x0, x1, outline in keep_out:
        s.carve(K.prism("X", [(y, z + z0) for y, z in outline], x0, x1))
    s.soften(concave=1.5, convex=0.8, smooth=0.8)
    return s.solid(simplify=0.02)


def tensioner_arm(at, pulley, z0, back, shoulder, face, r, r1, boss_front, spokes):
    """The arm: the drum that turns against the case, the plate in front of it with the beam, the boss behind the pulley.
    r, r1: radius of the drum and of the front plate; spokes: (how many, first direction, hub radius, outer radius, depth, width, pegs' radius, peg)."""
    p, e = (at[0], at[1] + z0), (pulley[0], pulley[1] + z0)
    rel = lambda q: (p[0] + q[0], p[1] + q[1])          # noqa: E731
    s = K.Casting((back - RAW - 2, p[0] - r - 3, e[1] - 42), (boss_front + RAW + 2, e[0] + 22, p[1] + r + 3), grid(0.45))
    # the front plate and beam
    a, b = (rel(q) for q in ARM_FLAT)
    c0, c1, c2, c3 = (rel(q) for q in ARM_LOW)
    beam = unary_union([Area([p, a, b, polar(e, ARM_END, 20.0), polar(e, ARM_END, -75.0), c3, c2, c1, c0]).buffer(0), dot(e, ARM_END)])
    plate = smooth(unary_union([dot(p, r1), beam]), 4.0, 1.5)
    s.add(slab(plate, shoulder, face))
    s.add(K.turned((shoulder, *p), (face, *p), [(0, 0), (0, r1), (face - 0.8 - shoulder, r1), (face - shoulder, r1 - 0.8), (face - shoulder, 0)]))
    # the drum behind it: round, cut flat above, with a corner below that ends in a step
    line = LineString([rel((ARM_FLAT[0][0] - 1.5, ARM_FLAT[0][1] + 3.0)), rel((38.5, 16.5))])
    low = Area([p, rel((-17.5, -38.2)), rel((8.0, -47.5)), rel((17.0, -44.3)), rel((17.0, -20.0))])
    drum = smooth(unary_union([dot(p, r).difference(Area([line.coords[0], line.coords[1], rel((60, 60))])), low]), 1.5, 1.0)
    s.add(slab(drum, back - RAW, shoulder + 0.5))
    # the boss behind the pulley, swept out of the beam, broad on the case's side
    near = Area([polar(e, 80, 157.4 - 90), polar(e, 80, 157.4 + 90), polar(e, 200, -22.6)])
    d = 20.5
    near = Area([(q[0] + d * math.cos(math.radians(157.4)), q[1] + d * math.sin(math.radians(157.4))) for q in list(near.exterior.coords)[:-1]])
    foot = smooth(plate.intersection(dot(e, 26.0)).intersection(near), 0, 4.0)
    s.add(slab(foot, shoulder + 2, boss_front + RAW, draft=1.0, wide=-1), blend=7.0)
    # pockets in the back of the beam, the square one behind the bolt
    for q in ARM_POCKETS:
        s.carve(slab(smooth(Area([rel(k) for k in q]), 0, 1.6), shoulder - 3, shoulder + 7.0, draft=4, wide=-1))
    k, turn = ARM_SQUARE
    sq = [polar(e, k / math.sqrt(2), turn + 45.0 + 90.0 * j) for j in range(4)]
    s.carve(slab(Area(sq), shoulder - 3, shoulder + 14.0))
    # the face: four spokes, a peg between each two of them
    n, first, hub, out, depth, wide, rp, peg = spokes
    for j in range(n):
        m = first + 360.0 / n * (j + 0.5)
        half = 180.0 / n
        da, db = math.degrees(math.asin(wide / 2 / hub)), math.degrees(math.asin(wide / 2 / out))
        ring = Area([polar(p, hub, m - half + da), *[polar(p, out, m - half + db + (2 * half - 2 * db) * i / 24) for i in range(25)], *[polar(p, hub, m + half - da - (2 * half - 2 * da) * i / 16) for i in range(17)]])
        hole = slab(smooth(ring, 0, 1.6), face - depth, face + 6, draft=6, wide=1, exact=face, round=0.5)
        q = polar(p, rp, m)
        hole = K.less(hole, slab(web((q, peg / 2 + 0.3), (polar(p, out, m + 5.0), peg / 2 - 0.6)), face - depth - 1, face - 1.8, draft=3, wide=-1))      # the web the peg stands on, over to the outer wall
        s.carve(K.less(hole, K.rod((face - depth - 1, *q), (face - 0.5, *q), peg / 2 + 0.2, peg / 2)))
    s.soften(concave=1.1, convex=0.6, smooth=0.8)
    return s.solid(simplify=0.02)


# ---------------------------------------------------------------- power steering pump: x = forward of the face its bracket sits on, u = along the flow valve toward its open end,
# v = from the shaft toward the valve; read off five photos through solved cameras, places +/- 1.5
PUMP_PLATE = (-7.8, -1.0)       # [Ph] the plate the three lugs stand on: back, front
PUMP_PAD = (42.4, 6.4, 9.6, -9.0)    # [Ph] the two square ribs: outer radius, half width there, at the body, front end
PUMP_RIB = 6.2                  # [Ph] radius of the round ribs over the other screws
PUMP_SADDLE = (-20.0, 11.0, 21.0)    # [Ph] the metal between the neck and the valve: x from, to, half length along the valve
PUMP_DOME = (15.5, 31.0, 10.5, 21.0)    # [Ph] the dome beside the neck, over the passage: u, v, radius, front
PUMP_PLUG = (0.0, 50.2, 4.7, 3.5)       # [Ph] the round pip on the valve's side: u, v, radius, front
PUMP_RIB_V = (-3.8, 5.8, 8.0, 32.0, 55.8)     # [Ph] the flat pad along the valve's outer side, over a cross drilling: x from, to, u from, to, v
PUMP_BOSS_V = (-9.0, 1.5, -27.0, 6.2, 57.8)     # [Ph] the oval one near its closed end: x from, to, u (its middle line), radius, v
PUMP_FEED = ((-18.0, 5.5, 13.5, 55.5), (-25.0, -2.0, 7.6, 70.5))        # [Ph] the feed's boss in two steps: x, u, radius, outer end (v)
PUMP_SOCKET = 9.4               # [Ph] radius of the socket its pipe is pressed into


def pump_places(shaft, z0, x_face, valve_deg):
    """The pump's own numbers -> engine: q(x, u, v), and the shaft in (Y, Z)."""
    p = (shaft[0], shaft[1] + z0)
    c, s = math.cos(math.radians(valve_deg)), math.sin(math.radians(valve_deg))
    return p, lambda x, u, v: (x_face + x, p[0] + u * c + v * s, p[1] + u * s - v * c)


def pump_outline(p, lugs, screws, body):
    """The pump cut across behind its lugs: both halves have it at their joint. lugs: [(place, direction)], screws the same; the first two screws lie under square ribs."""
    r1, w1, w0, _ = PUMP_PAD
    pads = [Area([polar(p, r1, a + math.degrees(math.atan2(w1, r1))), polar(p, 34.0, a + math.degrees(math.atan2(w0, 34.0))), p, polar(p, 34.0, a - math.degrees(math.atan2(w0, 34.0))), polar(p, r1, a - math.degrees(math.atan2(w1, r1)))]) for _, a in screws[:2]]
    ribs = [web((q, PUMP_RIB), (polar(p, 20.0, a), PUMP_RIB + 1.0)) for q, a in screws[2:]]
    return pads, ribs, [dot(p, body)]


def pump_front(shaft, z0, x_face, joint, lugs, screws, body, neck, valve, pips, pipe):
    """The front half as cast. neck = (radius, front), valve = (direction, v, x, radius, closed end, open end); pips: the two round pips beside the lugs; pipe = (from, to), the feed pipe's axis."""
    p, q = pump_places(shaft, z0, x_face, valve[0])
    X = lambda x: x_face + x                                                        # noqa: E731
    nr, nx = neck
    _, vv, vx, vr, vu0, vu1 = valve
    s = K.Casting((X(joint) - RAW - 1, p[0] - 62, p[1] - 92), (X(nx) + RAW + 1, p[0] + 52, p[1] + 52), grid(0.42))
    pads, ribs, core = pump_outline(p, lugs, screws, body)
    s.add(*[slab(a, X(joint) - RAW, X(-4.0)) for a in core])
    s.add(*[slab(a, X(joint) - RAW, X(-3.5)) for a in ribs], blend=2.0)
    s.add(*[slab(a, X(joint) - RAW, X(PUMP_PAD[3]), round=0.4) for a in pads])
    # the plate with its three lugs and two pips, drawn in between them
    plate = smooth(unary_union([dot(p, body), *[web((a, 8.4), (p, 22.0)) for a, _ in lugs], *[web((a, 4.4), (p, 24.0)) for a in pips], web((pips[0], 4.4), (lugs[0][0], 7.0)), web((pips[1], 4.4), (lugs[2][0], 7.0))]), 14.0, 0)
    s.add(slab(plate, X(PUMP_PLATE[0]), X(PUMP_PLATE[1]), draft=3, wide=-1, round=1.0))
    for a in pips:
        s.add(K.rod((X(-12.0), *a), (X(-0.4), *a), 4.5, round=0.5), blend=1.0)
    for (a, d), side, ribbed in zip(lugs, ((0, 1), (-1, 1), (-1, 0)), (True, False, True)):                           # each lug: a boss whose thread comes out behind, webs that slope from it back into the body
        s.add(K.rod((X(-15.0), *a), (X(RAW), *a), 8.7, 8.4), blend=1.0)
        t = lambda r, w: polar(polar(p, r, d), w, d + 90.0)                         # noqa: E731
        wedge = K.hull([(X(x), *t(r, k * w)) for k in side for x, r, w in ((-5.0, 44.5, 6.0), (-13.5, 44.5, 6.0), (-5.0, 28.0, 11.0), (-22.0, 35.0, 10.5), (-22.0, 28.0, 11.0))])
        s.add(K.less(wedge, K.rod((X(-40.0), *a), (X(-15.0), *a), 7.2)))
        if ribbed:
            s.add(slab(web((polar(p, 33.0, d), 4.8), (polar(p, 20.0, d), 6.5)), X(joint) - RAW, X(-12.0)))
    # the neck, flared at its root
    s.add(K.rod((X(-5.0), *p), (X(nx) + 0.6, *p), nr + 0.35, nr + 0.05), blend=5.0)
    # the flow valve's barrel, the saddle that joins it to the neck, the dome, pads and pip on it
    s.add(K.rod(q(vx, vu0, vv), q(vx, vu1 + RAW, vv), vr, round=4.0), blend=3.0)
    s.add(K.rod(q(vx, vu1 - 11.0, vv), q(vx, vu1 + RAW, vv), vr + 1.6, round=1.0), blend=2.0)
    a, b, h = PUMP_SADDLE
    s.add(K.hull([q(x, u, v) for x, w in ((a, h), (b - 4.0, h - 1.0), (b, h - 6.0)) for u in (-w, w) for v in (4.0, vv)], round=2.5), blend=3.0)
    u, v, r, x1 = PUMP_DOME
    s.add(K.capsule(q(-2.0, u, v), q(x1 - r, u, v), r), blend=2.5)
    u, v, r, x1 = PUMP_PLUG
    s.add(K.rod(q(-7.0, u, v), q(x1, u, v), r, round=0.8), blend=2.0)
    xa, xb, u0, u1, v1 = PUMP_RIB_V
    s.add(K.hull([q(x, u, v) for x in (xa, xb) for u in (u0, u1) for v in (vv, v1)], round=0.9), blend=1.2)
    xa, xb, u, r, v1 = PUMP_BOSS_V
    ring = [(x + r * math.cos(k * math.pi / 12), u + r * math.sin(k * math.pi / 12)) for x in (xa, xb) for k in range(24)]
    s.add(K.hull([q(x, w, v) for x, w in ring for v in (vv, v1)], round=0.8), blend=1.5)
    # the feed: a stepped boss out of the body's side, the socket of its pipe
    (x0, u0, r0, v0), (x1, u1, r1, v1) = PUMP_FEED
    s.add(K.rod(q(x0, u0 - 1.0, 22.0), q(x0, u0, v0), r0 + 1.0, r0, round=1.2), blend=4.0)
    s.add(K.rod(q(x1, u1, 40.0), q(x1, u1, v1), r1 + 0.4, r1, round=1.0), blend=3.0)
    f, t = (q(*k) for k in pipe)
    n = [(j - i) / math.dist(f, t) for i, j in zip(f, t)]
    s.add(K.rod([i - k * 12.0 for i, k in zip(f, n)], f, PUMP_SOCKET + 0.6, PUMP_SOCKET, round=0.7), blend=3.0)
    s.soften(concave=1.6, convex=0.7, smooth=0.8)
    return s.solid(simplify=0.02)


def pump_cover(shaft, z0, x_face, joint, back, lugs, screws, body, pips):
    """The rear half as cast: a plate with the front half's outline, two lugs behind the outer two of the front, a drum with bites for the screws' heads."""
    p = (shaft[0], shaft[1] + z0)
    X = lambda x: x_face + x                                                        # noqa: E731
    s = K.Casting((X(back) - RAW - 1, p[0] - 55, p[1] - 52), (X(joint) + RAW + 1, p[0] + 55, p[1] + 52), grid(0.4))
    pads, ribs, core = pump_outline(p, lugs, screws, body)
    ears = [lugs[0], lugs[2]]
    outline = smooth(unary_union([*pads, *ribs, *core, *[web((a, 8.9), (p, 16.0)) for a, _ in ears], web((ears[0][0], 8.6), (pips[0], 4.9)), web((ears[1][0], 8.6), (pips[1], 4.9)), web((ears[0][0], 8.9), (screws[0][0], 7.2)), web((ears[1][0], 8.9), (screws[1][0], 7.2))]), 2.5, 1.5)
    s.add(slab(outline, X(joint) - 8.0, X(joint) + RAW, round=0.0))
    a = lugs[1][1]
    drum = unary_union([dot(p, 33.5), *[web((q, 8.9), (polar(p, 12.0, d), 15.0)) for q, d in ears], web((polar(p, 30.0, a - 9), 9.2), (polar(p, 30.0, a + 9), 9.2), (p, 14.0))])
    for (q, d), r in zip(screws, (10.6, 10.6, 8.3, 8.3, 8.3, 8.3)):               # room round the screws' heads, open to the outside
        drum = drum.difference(web((q, r), (polar(q, 14.0, d), r + 1.5)))
    drum = max(getattr(drum, "geoms", [drum]), key=lambda g: g.area)
    s.add(slab(smooth(drum, 2.0, 1.8), X(back) - 0.35, X(joint) - 6.0, draft=2.5, wide=1, exact=X(back), round=1.0), blend=1.0)
    s.soften(concave=1.4, convex=0.7, smooth=0.8)
    return s.solid(simplify=0.02)


# ---------------------------------------------------------------- alternator: two die castings. No photo of this type off the engine exists, so its places are v7's; the forms are read off an engine
# photographed from the front corner through its solved camera (good to about 3 mm here), one from above, one from the side, and the catalogue's drawing
ALT_SHOULDER = 6.0              # [Ph] radius of the front casting's shoulder
ALT_COLUMN = (7.8, 6.2)         # [Ph] the half-round columns of the long bolts, and how far out the flats between them come (radius round the same point)
ALT_COLLAR = (8.8, 5.5)         # [Ph] the collar on each at the joint: radius, length
ALT_HUB = (25.0, 7.0)           # [Ph] the raised middle the arms run into: radius, how far in front of the face
ALT_ARMS = (9.5, 5.6, 56.0)     # [Ph] the arms: half width at the hub, at the column, how far out; they slope down from the hub to the face
ALT_FLUTE = (1.0, 1.8)          # [Ph] the shallow panels behind the front slots: depth, width of the thin ribs between them
ALT_TOP_SLOTS = ((71.5, 85.5, 98.5, 115.0), 49.5, 57.0, 6.4)    # [Ph] the slots under the ear on top: directions, from, to (radius), width
ALT_EAR_WEB = 7.5               # [Ph] thickness of the rear ear between its boss and the body


def block(p, a, x0, x1, r0, r1, wide, round):
    """A box out along direction a from p, with rounded edges."""
    out = []
    for r in (r0, r1):
        for t in (-wide / 2, wide / 2):
            q = polar(polar(p, r, a), t, a + 90.0)
            out += [(x0, *q), (x1, *q)]
    return K.hull(out, round=round)


def alternator_outline(p, r, corners):
    """The body cut across: round, flat between the columns of the long bolts, which stand out of the flats as half-round ridges."""
    rc, rf = ALT_COLUMN
    flats = [web((q, rf), (polar(p, r - 9.0, a - 27.0), 9.0), (polar(p, r - 9.0, a + 27.0), 9.0)) for q, a in corners]
    return smooth(unary_union([dot(p, r), *flats, *[dot(q, rc) for q, _ in corners]]), 3.0, 0)


def alternator_front(at, z0, joint, face, r, corners, pivot, ear_x, ear_deg, fifth, ear2_x, away, slots, slot, windows, cavity):
    """The drive end casting. corners: [(place, direction)] of the long bolts; pivot, fifth: the holes of its two ears, ear_x, ear2_x: their faces; slots: directions of the cooling slots, slot = (width, back, front);
    windows = (from, to, width in degrees); cavity: its inside, [(X, radius)]."""
    p = (at[0], at[1] + z0)
    up = lambda q: (q[0], q[1] + z0)                                                # noqa: E731
    corners = [(up(q), a) for q, a in corners]
    s = K.Casting((joint - RAW - 1, p[0] - 100, p[1] - 88), (face + 12, p[0] + 75, p[1] + 90), grid(0.45))
    body = alternator_outline(p, r, corners)
    s.add(slab(body, joint - RAW - ALT_SHOULDER, face, round=ALT_SHOULDER))
    for q, _ in corners:
        s.add(K.rod((joint - RAW, *q), (joint + ALT_COLLAR[1], *q), ALT_COLLAR[0], round=0.8), blend=1.0)
        s.add(K.rod((joint, *q), (face - 0.8, *q), ALT_COLUMN[0], round=1.0))
    # the ears: the long bolt's on top, the fifth hole's below
    e = up(pivot)
    s.add(slab(web((e, 11.0), (polar(p, r - 1.5, ear_deg[0] + 1.0), 5.0), (polar(p, r - 11.0, ear_deg[0]), 8.0), (polar(p, r - 11.0, ear_deg[1]), 8.0)), ear_x[0], ear_x[1], round=0.8), blend=2.5)        # its long edge runs straight to the column beside it
    s.add(K.rod((ear_x[0] - 1.0, *e), (ear_x[1] + 1.0, *e), 11.0))
    e = up(fifth)
    s.add(slab(web((e, 10.0), (polar(p, r - 11.0, away - 17.0), 8.0), (polar(p, r - 11.0, away + 13.0), 8.0)), ear2_x[0], ear2_x[1], round=0.8), blend=2.5)
    s.add(K.rod((ear2_x[0] - 1.0, *e), (ear2_x[1] + 1.0, *e), 10.0))
    # inside
    s.carve(K.turned((joint, *p), (face, *p), [(joint - 12 - joint, 0), (joint - 12 - joint, cavity[0][1])] + [(x - joint, q, 2.0) for x, q in cavity] + [(cavity[-1][0] - joint, 0)]))
    # the hub and the arms that slope down from it to the columns
    hr, hx = ALT_HUB
    w0, w1, far = ALT_ARMS
    s.add(K.rod((face - 6.5, *p), (face + hx, *p), hr + 1.0, hr - 0.5, round=1.0))
    for q, a in corners:
        t = lambda rr, w: polar(polar(p, rr, a), w, a + 90.0)                       # noqa: E731
        s.add(K.hull([(x, *t(rr, k * w)) for k in (-1, 1) for x, rr, w in ((face - 6.5, 8.0, w0 + 1.0), (face + hx - 0.6, 8.0, w0), (face + hx - 0.6, hr - 2.0, w0 - 0.6), (face - 6.5, far, w1 + 0.8), (face + 1.2, far, w1))], round=1.0), blend=1.0)
    # openings: four windows round the hub, slots over the shoulders, shallow panels behind them, the slots under the ear
    r0, r1, wide = windows
    for _, a in corners:
        hole = slab(sector(p, r0, r1, a + 45.0 - wide / 2, a + 45.0 + wide / 2, 5.0), face - 12, face + 12, draft=5, wide=1, exact=face - 6)
        s.carve(hole)
    w, x0, x1 = slot
    depth, rib = ALT_FLUTE
    pitch = min(abs(a - b) for a, b in zip(slots, slots[1:]))
    for a in slots:
        s.carve(block(p, a, x0, x1, r - 10.0, r + 14.0, w, w / 2 - 0.2))
        s.carve(K.tube([(x, *polar(p, q, a)) for x, q in ((x1 - 3.0, r - 0.5), (face - 3.4, r - 2.0), (face - 1.6, r - 4.0), (face - 0.3, r - 7.5))], [w / 2, w / 2, w / 2, w / 2 - 0.6]))        # each runs out over the shoulder
    degs, r0, r1, w = ALT_TOP_SLOTS
    for a in degs:
        s.carve(block(p, a, face - 14.0, face + 8.0, r0, r1, w, 1.8))
    s.soften(concave=1.8, convex=1.1, smooth=0.8)
    for a in slots:
        s.carve(block(p, a, joint - 6.0, x0 - 2.5, r - depth, r + 14.0, math.radians(pitch) * r - rib, 0.2))
    s.soften(concave=0.5, convex=0.4, smooth=0.6)
    return s.solid(simplify=0.02)


def alternator_rear(at, z0, back, joint, r, corners, pivot, ear_x, ear_deg, slots, slot, cavity):
    """The slip ring end casting: a cup up against the front one, short slots by its back, the rear ear."""
    p = (at[0], at[1] + z0)
    up = lambda q: (q[0], q[1] + z0)                                                # noqa: E731
    corners = [(up(q), a) for q, a in corners]
    s = K.Casting((min(back, ear_x[0]) - RAW - 1, p[0] - 75, p[1] - 75), (joint + RAW + 1, p[0] + 75, p[1] + 90), grid(0.45))
    s.add(slab(alternator_outline(p, r, corners), back - 1.0, joint + RAW + 3.0, round=2.4))
    for q, _ in corners:
        s.add(K.rod((joint - ALT_COLLAR[1], *q), (joint + RAW, *q), ALT_COLLAR[0], round=0.8), blend=1.0)
    e = up(pivot)
    mid = (ear_x[0] + ear_x[1]) / 2
    ear = web((e, 10.0), (polar(p, r - 11.0, ear_deg[0]), 8.0), (polar(p, r - 11.0, ear_deg[1]), 8.0))
    s.add(slab(ear, mid - ALT_EAR_WEB / 2, mid + ALT_EAR_WEB / 2, round=1.0), blend=3.0)
    s.add(K.rod((ear_x[0] - 0.6, *e), (ear_x[1] + 0.6, *e), 11.0), blend=3.0)
    s.carve(K.turned((back, *p), (joint, *p), [(joint - back + 12, 0), (joint - back + 12, cavity[0][1])] + [(x - back, q, 2.0) for x, q in cavity] + [(cavity[-1][0] - back, 0)]))
    w, x0, x1 = slot
    for a in slots:
        s.carve(block(p, a, x0, x1, r - 10.0, r + 14.0, w, w / 2 - 0.2))
    s.soften(concave=1.6, convex=1.0, smooth=0.8)
    return s.solid(simplify=0.02)
