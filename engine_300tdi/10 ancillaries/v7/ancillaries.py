"""300Tdi engine, section 10, version 7: the ancillary belt drive (alternator, power steering pump,
automatic tensioner, the belt), and the back of the engine: the flywheel housing, the starter motor
and the brake vacuum pump (rear.py).

    python "engine_300tdi/10 ancillaries/v7/ancillaries.py"                          everything, then the checks
    python "engine_300tdi/10 ancillaries/v7/ancillaries.py" belt alternator          only those groups, no checks
    python "engine_300tdi/10 ancillaries/v7/ancillaries.py" check                    only the checks
    (groups: belt, tensioner, alternator, steering, housing, starter, vacuum)

What changed from v6 (2026-12-21): the steering pump, its bracket and the alternator are redrawn from photos of
the real parts. The belt, the pulleys' places and sizes and the tensioner's place are v6's. The brackets now bolt
to cooling v8's pump housing (its FRAME, FRAME_X, FRAME_EXTRA, ALT_BOLT, ALT_BOSS_X and TAB).
    bracket      ERR2228, a 6 mm plate, open like a claw round the pump's neck, seven 9 mm holes. Measured: three
                 photos solved together. Laid on two tapped holes of the bare pump housing (measured on its own
                 photos), its other two outer holes land within 1.5 mm, and the middle of its three pump holes
                 falls 4 mm from where the belt drive has the pump's shaft. v6 had a closed plate on three bolts.
    steering     ANR2157: a front and a rear half held by six screws, ribs over the screws, a round neck 51 across,
    pump         three tapped lugs on a 38.6 radius, the flow valve's cylinder across the bottom with the pressure
                 port on a 27 mm hexagon pointing out and a little down, the feed spigot pointing forward and
                 down, and a black three-cornered flange that the pulley bolts to. Measured on five photos hung
                 on the bracket's holes: about 2 mm across, 4 along the engine. Its rear lug comes straight in
                 front of the plain hole in the pump housing's tab, so a bolt is drawn there: a deduction, not seen.
    its pulley   three bolts on a 24.7 radius (v6: 17), 24.8 in his photo 8.
    a misfit     between the bracket's face and the pulley's web the photos of the pump give 37 to 43, the belt's
                 plane asks for 48: the drive flange is drawn 3 to 8 further forward than measured, and the web 16
                 behind the pulley's rim (his photo 8: 13). The belt's plane or the pump housing's face is a few mm out.
    alternator   his photos 8 and 10, the blue-floor and crate engines and the catalogue drawing show one type: two
                 castings that meet, squared at four corners for the long bolts, a flat front with four openings,
                 slots over the shoulders, the fan inside. The makers' photos of an outside fan and bare stator are
                 another type. Shaft, pulley and 59 mm radius are v6's (video); the length is new: castings X 240
                 to 340, a black shield (ERR4859) over the back to 206, scaled from photo 10 by the 73 mm column
                 between its ears; v6's castings ran back to 205, and its shield was a strip over the side, which
                 no photo shows. The long bolt is at cooling v8's ALT_BOLT, a second one goes into the fifth hole.
                 Guesses: everything inside, the shield's back, the number of slots (counted on one quarter).
    tensioner    the case's face has four pockets between four spokes, a peg in each (v6: eight small pockets);
                 the pulley has eight 16 mm holes (v6: 9) and a bright pressed ring under its bolt.

What versions 2 to 6 changed, the catalogue's parts lists and the belt's route are in v5's and v6's notes.
Positions are (Y, Z above the crank) seen from the front. [V] = measured in his video, [P] = from
photos, [C] = catalogue, [E] = estimate.
"""
import importlib.util
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
from build123d import *  # noqa: E402,F401,F403
from partlib import export, fasteners, hardware  # noqa: E402
from partlib.features import cyl_x, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402
import rear  # noqa: E402  (v4: the flywheel housing, starter motor and vacuum pump)

COOLING = ENGINE / "07 cooling" / "v8"
_spec = importlib.util.spec_from_file_location("cooling_v8", COOLING / "cooling.py")
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)                 # the pump housing's frame, lug and pad, the belt drive's places, and its drawing helpers
at, disc, hull, push, polar, turned, one, soft, bolt_from_front = C.at, C.disc, C.hull, C.push, C.polar, C.turned, C.one, C.soft, C.bolt_from_front

SECTIONS = ["01 block", "02 crank and pistons", "03 valve gear", "04 head", "05 timing case", "06 oil system", "08 fuel", "09 manifolds"]   # each checked at its newest finished version, and cooling v8

# ----------------------------- PARAMETERS (mm) -----------------------------
# belt
BELT_T = 2.8                # [E] the belt's body, from the ribs' roots to its flat back (a 7PK is about 4.5 over all)
BELT_RIB_H = 1.8            # [E] the ribs: they stop 0.65 short of the bottoms of the grooves
BELT_RIB_SIDE = 0.25        # [E] drawn between a rib's flank and a groove's, along the engine (0.2 square to the flank)
BELT_GAP = 0.15             # [E] drawn between the belt and each pulley

# tensioner ERR4708
TEN_BASE = (82.0, 20.3)     # [V+E] the fixed cup on the pad: diameter, length (cut off flat below C.PAD_CUT: the timing case's top corner)
TEN_SLEEVE = (22.0, 2.0)    # [V+E] the pivot sleeve the arm turns on, round the stud: diameter, how far its end stands out of the spring case's face
TEN_HOUSING = (42.0, 39.5, 37.0, 8.1, 10.5)   # [V] the arm's round spring case: radius of the drum, of the part in front of its shoulder, of its face; how far the face stays behind the belt; the shoulder behind the face
TEN_SEAL = (33.0, 35.5, 1.2)  # [V] the groove of the yellow dust seal in its face: inside and outside radius, depth
TEN_SPOKES = (4, 15.0, 30.5, 5.0, 6.0, 5.5)   # [P] pockets in the case's face: how many, from, to (radius), depth, thickness of the spokes between them, the round peg in each (his photo 8 and four photos of the bare part; v6 had eight small ones)
TEN_BEAM = (36.0, 17.0)     # [V] the arm's half width at the case, at the pulley
TEN_BOSS = (14.0, 10.0)     # [E] boss behind the pulley on the arm: radius, length
TEN_PULLEY_BORE = 15.0      # [E] radius of the bearing's inner race (the arm's spindle)
TEN_PULLEY = (3.2, 3.0, 20.0, 21.5, 8, 30.0, 16.0)   # [P] the pulley: rim thickness, how far its web is set back from the front, web thickness, hub radius, holes in the web, their circle (radius), their size (v6: 9 mm holes)
TEN_CAP = (20.5, 13.0, 2.0)  # [P] the bright pressed ring on the pulley's middle: radius, radius of its dished middle, how far it stands out
STUD_IN = 12.0              # [V+E] how far the stud goes into the pump housing (its end is seen at X 363)
STUD_L = 75.0               # [C] TE110151: M10 x 75

# alternator: the Marelli type of his photos 8 and 10, the blue-floor engine and the catalogue drawing: two castings that meet, fan inside
ALT_R = 59.0                # [V] body radius (points on it in his video)
ALT_X = (240.0, 285.0, 340.0)   # [P+E] back of the rear casting, the joint between the castings, the flat front (photo 10, scaled by the 73 mm column between its ears; v6 ran back to 205)
ALT_WALL = (4.0, 7.0)       # [E] thickness of the castings round the body, at the front
ALT_CORNERS = (57.0, 61.5, 14.0, 334.0)   # [P] the body's four corners, for the long bolts: direction of the first (the others 90 apart), radius the bolts stand at, metal round them (diameter), the seats of the heads
ALT_WINDOWS = (24.0, 45.0, 60.0)     # [P] four openings in the front, between arms that run out to the columns: from, to (radius), width (degrees)
ALT_ARM = (8.0, 2.0)        # [P+E] the arms: half width, how far they stand out of the front
ALT_SLOTS = (9.0, 5.0, 27.0, 22.0)     # [P] cooling slots over the shoulders: spacing (degrees), width, how far back from the front, how far forward from the back
ALT_NOSE = (8.0, 17.0)      # [E] the front bearing's boss: how far it stands in front, radius of its end
ALT_FAN = (44.0, 10)        # [E] the fan on the rotor, inside the front casting: radius, blades
ALT_EAR_T = (13.0, 12.5)    # [P] the two ears on the long bolt: thickness of the front one, of the rear one (C.ALT_BOSS_X, the pump housing's column, is between them)
ALT_EAR2_T = 11.0           # [P+E] the ear for the bolt FB108061 into the pump housing's fifth hole (C.FRAME_EXTRA)
ALT_HUB = (8.5, 13.0)       # [E] pulley bore radius, hub radius
ALT_PULLEY = (23.0, 17.0)    # [P] the dish in the pulley's front that the nut sits in: radius, depth
ALT_SHIELD = (56.5, 206.0, 3.0, 3.5)   # [P] ERR4859, the black shield over the back: radius, back, wall, thickness of its four tabs on the long bolts
ALT_POSTS = ((80.0, 45.0, 0.0), 38.0, 192.0)    # [P+E] three guards standing out of the back, the studs between them: directions, radius, how far back

# power steering pump ANR2157 (ZF) and bracket ERR2228. The pump is drawn in its own numbers: x = forward of the face its bracket
# sits on, angles seen from the front of the engine. [P] = seven photos solved on the bracket's three holes, +/- 2 (along x +/- 4)
BRACKET_T = 6.0              # [C] the bracket: 6 mm steel
BRACKET_ARC = 32.7           # [P] the claw's inside radius round the pump's neck
PAS_BOLTS = (38.6, (-22.7, 63.5, 150.6))   # [P] the pump's three tapped lugs: radius, directions (three photos of the bracket, 0.5 mm)
PAS_JOINT = -37.0            # [P] the joint between the pump's two halves
PAS_BACK = -58.0             # [P] the back of its two rear lugs (they are straight behind the first and third front ones); -62 +/- 4 measured, set to the flat tab in the pump housing's leg
PAS_NECK = (25.7, 24.5)      # [P] the round neck: radius, front
PAS_BODY = 36.5              # [P] radius of the body between its ribs
PAS_SCREWS = (36.0, (20.0, 107.0, 180.0, 217.0, 267.0, 306.0))    # [P] the six M6 screws that hold the halves together, and the ribs over them
PAS_VALVE = (-26.5, 38.5, 3.0, 16.0, -45.0, 34.0)    # [P] the cylinder of the flow valve, across the shaft: direction of its open end, distance from the shaft, x, radius, its two ends
PAS_FEED = (-12.0, 10.0, 64.0)       # [P] the boss of the feed from the reservoir, square to the valve: x, place along the valve, end
PAS_PIPE = ((-9.0, 20.0, 62.0), (22.0, 28.0, 77.0), 7.2, 5.3)    # [P] its spigot: where it leaves the boss and where it ends, as (x, along the valve, from the shaft); radius, bore
PAS_DRIVE = (45.5, 6.5, 24.7, 9.0, 14.0, 5.3)    # [P] the black drive flange: front (37 to 43 measured), thickness, radius of its three holes (his photo 8: 24.8; v6: 17), its corners, its nose: radius, length
PAS_CUP = (2.5, 3.0)         # [P+E] the pulley ERR3733: sheet thickness, how far its rim stands in front of the belt. Its web is 16 behind the rim (his photo 8: 13)

THREAD_DRAW = 0.1
TOUCH = 0.02
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
M5, M8, M10 = hardware.metric("M5"), hardware.metric("M8"), hardware.metric("M10")
X0, X1 = E.AUX_BELT_X0, E.AUX_BELT_X1
LIP0, LIP1 = X0 - C.RIM[1], X1 + C.RIM[1]       # the pulleys' rims
W, T, A, P, F = C.WATER_PUMP_AT, C.TENSIONER_AT, C.ALT_AT, C.PAS_AT, C.FAN_AT      # cooling's places
ARM_DEG = -22.6     # [V+P] the tensioner arm's angle, degrees from +Y toward +Z: pulley (46, 263), stud (-19, 290)
ARM_L = 70.4        # [V+P] its length (the drawing's 72)
BELT_L = 1595.0     # [C] ERR3287, the belt that goes with the early 61 mm alternator pulley
D = dict(E.AUX_PULLEYS, **C.PULLEY_D)
D.update({"power steering": 124.0, "tensioner": 84.0, "alternator": 61.0})     # [P+C] rims 125.8, 83.4 and 66.5 in photo 8 (the last less its lips: the catalogue's early pulley)


def zr(rel):
    return ZC + rel


def ring_sector(p, r0, r1, a0, a1, corner=0.0):
    """Part of a ring about p = (Y, Z above the crank), from direction a0 to a1 (degrees), as a sketch seen from the front."""
    far = 3.0 * r1
    wedge = Polygon((0, 0), *[(far * math.cos(math.radians(a)), far * math.sin(math.radians(a))) for a in (a0, (a0 + a1) / 2, a1)], align=None)
    sk = (Circle(r1) - Circle(r0)) & wedge
    if corner:
        try:
            rounded = fillet(sk.vertices(), corner)
            if rounded.area > 0.5 * sk.area:
                sk = rounded
        except Exception:       # noqa: BLE001  (a finish, not a fit)
            pass
    return Pos(p[0], p[1]) * sk


# ----------------------------------------------------------------------------- the belt's path
def tangents(pulleys):
    """Pulleys in travel order as (y, z, r, side): side +1 = the pulley inside the loop, -1 = outside
    (the belt's back on it). Returns each span's (start, end)."""
    spans = []
    for i, (ya, za, ra, sa) in enumerate(pulleys):
        yb, zb, rb, sb = pulleys[(i + 1) % len(pulleys)]
        a, b = (ya, za), (yb, zb)
        ra_, rb_ = ra * sa, rb * sb
        dy, dz = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dy, dz)
        u, w = (dy / L, dz / L), (-dz / L, dy / L)
        c = (ra_ - rb_) / L
        s = math.sqrt(1 - c * c)
        for sg in (1, -1):
            n = (c * u[0] + sg * s * w[0], c * u[1] + sg * s * w[1])
            pa, pb = (a[0] + ra_ * n[0], a[1] + ra_ * n[1]), (b[0] + rb_ * n[0], b[1] + rb_ * n[1])
            d = (pb[0] - pa[0], pb[1] - pa[1])
            dl = math.hypot(*d)
            if (-d[1] * n[0] + d[0] * n[1]) / dl > 0.999:          # the span's left side faces the normal: the belt goes clockwise
                spans.append((pa, pb))
                break
        else:
            raise RuntimeError("no tangent")
    return spans


def wraps(pulleys, spans):
    """For each pulley: (angle in, angle swept, signed: + clockwise)."""
    out = []
    for i, (y, z, r, s) in enumerate(pulleys):
        pin, pout = spans[i - 1][1], spans[i][0]
        a0 = math.atan2(pin[1] - z, pin[0] - y)
        a1 = math.atan2(pout[1] - z, pout[0] - y)
        sweep = (a0 - a1) % (2 * math.pi) if s > 0 else (a1 - a0) % (2 * math.pi)
        out.append((a0, sweep if s > 0 else -sweep))
    return out


def path_length(pulleys):
    spans = tangents(pulleys)
    return sum(math.dist(a, b) for a, b in spans) + sum(p[2] * abs(w[1]) for p, w in zip(pulleys, wraps(pulleys, spans)))


def tensioner_at(deg):
    arm = ARM_L
    return (T[0] + arm * math.cos(math.radians(deg)), T[1] + arm * math.sin(math.radians(deg)))


def route(deg, extra_in=0.0, extra_out=0.0):
    """The loop in travel order (clockwise seen from the front); extra_in is added to the radius of the
    grooved pulleys (inside the loop), extra_out to the smooth ones the belt's back runs on (outside it)."""
    ty, tz = tensioner_at(deg)
    return [(0.0, 0.0, E.CRANK_PULLEY_OD / 2 + extra_in, 1), (F[0], F[1], D["fan"] / 2 + extra_in, 1),
            (ty, tz, D["tensioner"] / 2 + extra_out, -1), (W[0], W[1], D["water pump"] / 2 + extra_in, 1),
            (A[0], A[1], D["alternator"] / 2 + extra_in, 1), (P[0], P[1], D["power steering"] / 2 + extra_out, -1)]


def solve_arm():
    """The arm's angle at which the belt's length along its cord line is the catalogue's."""
    target = BELT_L
    lo, hi = E.TENSIONER_ARM[1] - 45.0, E.TENSIONER_ARM[1] + 30.0
    f = lambda d: path_length(route(d, *E.AUX_BELT_CORD)) - target       # noqa: E731
    if f(lo) * f(hi) > 0:
        raise RuntimeError(f"the belt cannot be {target} mm within the tensioner's travel: {f(lo) + target:.0f} to {f(hi) + target:.0f}")
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(lo) * f(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def belt_section():
    """The belt cut across, as (X, d): d = 0 at the ribs' roots (the level of the grooved pulleys' outsides plus
    the drawn gap), + toward the flat back, - down the ribs into the grooves. The ribs' flanks are the grooves'
    (cooling's pk_pulley, the crank pulley, the alternator pulley), moved BELT_RIB_SIDE off them."""
    ribs, pitch, _ = E.AUX_BELT
    slope = (pitch / 2) / C.RIB_DEPTH                     # a groove's flank: mm along the engine per mm of depth
    root = BELT_RIB_SIDE - slope * BELT_GAP               # where a rib's flank meets d = 0, from the groove's edge
    tip = BELT_RIB_SIDE + slope * (BELT_RIB_H - BELT_GAP)
    if tip >= pitch / 2 - 0.1 or root <= 0.02:
        raise RuntimeError("the belt's ribs do not fit the grooves")
    pts = [(X0 + root, BELT_T), (X1 - root, BELT_T)]
    for k in reversed(range(ribs)):
        x = X0 + k * pitch
        pts += [(x + pitch - root, 0.0), (x + pitch - tip, -BELT_RIB_H), (x + tip, -BELT_RIB_H), (x + root, 0.0)]
    return pts


def belt_parts(parts, deg):
    sec = belt_section()
    loop = route(deg, BELT_GAP, BELT_GAP + BELT_T)         # the loop at the ribs' roots (d = 0)
    spans = tangents(loop)
    pieces = []
    for i, ((y, z, r, s), (a0, sweep)) in enumerate(zip(loop, wraps(loop, spans))):
        if abs(sweep) > 1e-6:                              # round the pulley: the section in the plane through its axis, turned through the wrap
            ca, sa = math.cos(a0), math.sin(a0)
            plane = Plane(origin=(0, y, zr(z)), x_dir=(1, 0, 0), z_dir=(0, -sa, ca))
            axis = Axis((0, y, zr(z)), (1, 0, 0) if sweep < 0 else (-1, 0, 0))
            pieces.append(revolve(plane * Polygon(*[(x, r + s * d) for x, d in sec], align=None), axis, revolution_arc=math.degrees(abs(sweep))))
        pa, pb = spans[i]                                  # the free span to the next pulley
        length = math.dist(pa, pb)
        u = ((pb[0] - pa[0]) / length, (pb[1] - pa[1]) / length)
        n = (-u[1], u[0])                                  # out of the loop
        plane = Plane(origin=(0, pa[0], zr(pa[1])), x_dir=(1, 0, 0), z_dir=(0, -n[1], n[0]))
        pieces.append(extrude(plane * Polygon(*sec, align=None), amount=length, dir=(0, u[0], u[1])))
    belt = pieces[0]
    for piece in pieces[1:]:
        belt = belt + piece
    parts["ancillary belt"] = one(belt, "ancillary belt")
    spans = tangents(route(deg))
    lengths = [math.dist(a, b) for a, b in spans]
    names = ["crank", "fan", "tensioner", "water pump", "alternator", "steering pump"]
    wrap = [math.degrees(abs(w[1])) for w in wraps(route(deg), spans)]
    print(f"belt: tensioner arm at {deg:.1f} degrees ({deg - E.TENSIONER_ARM[1]:+.1f} from the drawing's); {path_length(route(deg, *E.AUX_BELT_CORD)):.1f} mm along the cord line, "
          f"{path_length(route(deg)):.0f} over the pulleys' outsides")
    print("  wrap: " + ", ".join(f"{n} {w:.0f}" for n, w in zip(names, wrap)))
    print("  longest free span %.0f mm" % max(lengths))

    def off(p, a, b):                                      # distance from p to the span a-b
        t = max(0.0, min(1.0, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / math.dist(a, b) ** 2))
        return math.dist(p, (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])))
    print("  the belt's nearest span passes %.1f mm from the tensioner's stud" % min(off(T, a, b) for a, b in spans))


# ----------------------------------------------------------------------------- tensioner
def tensioner_parts(parts, deg):
    m10t = M10.d + THREAD_DRAW
    pad_face = C.PAD[2]
    tp = tensioner_at(deg)
    bd, bl = TEN_BASE
    hr, hr1, fr, behind, shoulder = TEN_HOUSING
    base_front = pad_face + TOUCH + bl
    face = X0 - behind                                     # the spring case's face, behind the belt
    # the fixed part: a wide cup on the pad, the sleeve the arm turns on
    body = soft(at(T, bd, pad_face + TOUCH, base_front), 2.0, front=False)
    body -= C.box(pad_face - 1, base_front + 1, T[0] - 60, T[0] + 60, zr(150.0), zr(C.PAD_CUT))
    sleeve_d, sleeve_out = TEN_SLEEVE
    nose = face + sleeve_out                               # the sleeve's end, where the nut sits
    body += at(T, sleeve_d, base_front - 1.0, nose)
    body -= at(T, M10.clearance("medium"), pad_face - 1, nose + 1)
    parts["belt tensioner body"] = one(body, "belt tensioner body")
    # the arm: its round spring case on the sleeve, the beam, the boss and spindle the pulley runs on
    h0 = base_front + TOUCH
    bore = sleeve_d / 2 + 0.2
    arm = turned([(h0, 0), (h0, hr - 1.5), (h0 + 1.5, hr), (face - shoulder - 1.0, hr), (face - shoulder, hr - 1.0), (face - shoulder, hr1), (face - 2.0, hr1), (face, fr), (face, 0)], T)
    r0, r1 = TEN_BEAM
    br, _ = TEN_BOSS
    beam_x = (h0 + 3.0, face - 3.0)
    arm += soft(push(hull(disc(T, r0), disc(tp, r1)), *beam_x), 1.5)
    rim_t, set_back, web_t, hub_r, holes, hole_r, hole_d = TEN_PULLEY
    web_f = LIP1 - set_back                                # the front of the pulley's web
    spindle_front = web_f + 0.5
    arm += at(tp, 2 * br, beam_x[0], LIP0 - 0.6) + at(tp, 2 * TEN_PULLEY_BORE - 0.4, LIP0 - 1.0, spindle_front)
    n, p0, p1, depth, spoke, peg = TEN_SPOKES
    pockets = disc(T, p1) - disc(T, p0) - [Pos(*polar(T, (p0 + p1) / 2, 45.0 + 360.0 / n * k)) * Rot(0, 0, 45.0 + 360.0 / n * k) * Rectangle(40.0, spoke) for k in range(n)]
    pockets -= [disc(polar(T, p1 - peg / 2 - 2.5, 360.0 / n * k), peg / 2) for k in range(n)]
    arm -= push(pockets, face - depth, face + 1)
    arm -= [at(polar(T, p1 - peg / 2 - 2.5, 360.0 / n * k), peg + 1.0, face - 1.0, face + 1) for k in range(n)]          # the pegs end a little below the face
    arm -= at(T, 2 * TEN_SEAL[1], face - TEN_SEAL[2], face + 1) - at(T, 2 * TEN_SEAL[0], face - TEN_SEAL[2] - 1, face + 2)
    arm -= [at(T, 2 * bore, h0 - 1, face + 1), at(tp, m10t, spindle_front - 30.0, spindle_front + 1)]
    parts["belt tensioner arm"] = one(arm, "belt tensioner arm")
    # the pulley, a steel pressing: a wide smooth rim for the belt's back, a web with round holes set back in it, the hub on the bearing
    ro = D["tensioner"] / 2
    ri = ro - rim_t
    web_b = web_f - web_t
    prof = [(LIP0, ri), (LIP0, ro - 1.0), (LIP0 + 1.0, ro), (LIP1 - 1.0, ro), (LIP1, ro - 1.0), (LIP1, ri), (web_f + 0.5, ri), (web_f, ri - 0.5), (web_f, hub_r + 0.2),
            (web_f + 0.5, hub_r - 0.3), (web_f + 0.5, TEN_PULLEY_BORE), (LIP0 + 5.0, TEN_PULLEY_BORE), (LIP0 + 5.0, hub_r), (web_b, hub_r), (web_b, ri)]
    pulley = turned(prof, tp) - [at(polar(tp, hole_r, 360.0 * k / holes), hole_d, web_b - 1, web_f + 1) for k in range(holes)]
    parts["belt tensioner pulley"] = one(pulley, "belt tensioner pulley")
    cap_r, dish_r, cap_h = TEN_CAP                          # the bright pressed ring over the bearing, under the bolt's head
    c0 = spindle_front + TOUCH
    parts["belt tensioner pulley cap"] = one(turned([(c0, 5.4), (c0, cap_r), (c0 + cap_h - 0.8, cap_r - 0.6), (c0 + cap_h, cap_r - 2.0), (c0 + cap_h, dish_r + 2.0), (c0 + 1.2, dish_r), (c0 + 1.2, 5.4)], tp), "belt tensioner pulley cap")
    parts["belt tensioner pulley bolt"] = bolt_from_front("M10", 25, tp, c0 + 1.2 + TOUCH, flanged=False)
    stud_back = pad_face - STUD_IN
    nut_x = nose + TOUCH
    parts["belt tensioner stud"] = at(T, M10.d, stud_back, stud_back + STUD_L)
    parts["belt tensioner stud nut"] = Pos(nut_x, T[0], zr(T[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M10")
    print(f"tensioner: fixed cup {pad_face:.1f} to {base_front:.1f}, the arm's spring case to {face:.1f} ({X0 - face:.1f} behind the belt), stud end {stud_back + STUD_L:.1f} ({stud_back + STUD_L - nose - M10.nut_m:.1f} past the nut)")


# ----------------------------------------------------------------------------- alternator
def alternator_parts(parts):
    xb, xj, xf = ALT_X
    R, (wall, face_t) = ALT_R, ALT_WALL
    a0, cr, cd, cfront = ALT_CORNERS
    corner_deg = [a0 + 90.0 * k for k in range(4)]
    corners = [polar(A, cr, a) for a in corner_deg]
    pivot, (px0, px1), fifth = C.ALT_BOLT, C.ALT_BOSS_X, C.FRAME_EXTRA
    ear_f, ear_r = ALT_EAR_T
    shaft_r = ALT_HUB[0]
    pitch, slot_w, slot_f, slot_b = ALT_SLOTS
    away = math.degrees(math.atan2(fifth[1] - A[1], fifth[0] - A[0])) % 360.0          # toward the fifth hole

    def near(a, c, within):
        return abs((a - c + 180.0) % 360.0 - 180.0) < within

    def slots(x0, x1, r0, keep_out):
        """Cooling slots over a casting's shoulder, open to the inside, in the three quarters clear of the ear on top; none at the columns."""
        out = []
        for k in range(int(360 / pitch)):
            a = corner_deg[0] - pitch * (k + 0.5)
            if near(a, 102.0, 45.0) or any(near(a, c, 10.0) for c in corner_deg) or any(near(a, c, w) for c, w in keep_out):
                continue
            out.append(push(Pos(*polar(A, (r0 + R + 8.0) / 2, a)) * Rot(0, 0, a) * Rectangle(R + 8.0 - r0, slot_w), x0, x1))
        return out

    # ---- the front casting: a flat face with a sharp shoulder, four arms from the bearing out to the columns, the ear on the long bolt, the ear for the fifth hole
    x_ear = (px1 + TOUCH, px1 + TOUCH + ear_f)
    x_ear2 = (C.FRAME_X[1] + TOUCH, C.FRAME_X[1] + TOUCH + ALT_EAR2_T)
    front = turned([(xj, 0), (xj, R), (xf - 6.0, R), (xf - 2.0, R - 1.5), (xf, R - 5.0), (xf, 0)], A)
    corner_sk = [hull(disc(p, cd / 2), disc(polar(A, R - 9.0, a - 27.0), 9.0), disc(polar(A, R - 9.0, a + 27.0), 9.0)) for p, a in zip(corners, corner_deg)]
    front += [soft(push(c, xj, xf - 1.5), 3.0, back=False) for c in corner_sk]
    front += soft(push(hull(disc(pivot, 11.0), disc(polar(A, R - 11.0, corner_deg[0] + 6.0), 8.0), disc(polar(A, R - 11.0, corner_deg[1] - 6.0), 8.0)), *x_ear), 1.5)
    front += soft(push(hull(disc(fifth, 10.0), disc(polar(A, R - 11.0, away - 17.0), 8.0), disc(polar(A, R - 11.0, away + 13.0), 8.0)), *x_ear2), 1.5)
    one(front, "alternator front casting, blank")
    front -= turned([(xj - 1, 0), (xj - 1, R - wall), (xf - 13.0, R - wall), (xf - face_t, R - wall - 6.0), (xf - face_t, 0)], A)
    w0, w1, wide = ALT_WINDOWS
    front -= [push(ring_sector(A, w0, w1, a + 45.0 - wide / 2, a + 45.0 + wide / 2, 4.0), xf - face_t - 1, xf + 1) for a in corner_deg]
    front -= slots(xf - slot_f, xf + 1, R - 11.3, [(away, 15.0)])
    front -= [push(Pos(*polar(A, R - 8.0, a)) * Rot(0, 0, a) * Rectangle(8.0, slot_w + 1.5), xf - face_t - 1, xf + 1) for a in (75.0, 88.0, 101.0, 114.0, 127.0)]      # the slots under the ear on top are only in the front
    half, proud = ALT_ARM
    front += [push(hull(disc(A, 12.0), disc(polar(A, cr - 9.0, a), half)), xf - face_t, xf + proud) for a in corner_deg]
    nose, nose_r = ALT_NOSE
    front += turned([(xf - face_t, 0), (xf - face_t, 21.5), (xf + proud, 21.5), (xf + nose - 1.0, nose_r + 1.0), (xf + nose, nose_r), (xf + nose, 0)], A)
    front -= [at(pivot, M8.clearance("medium"), x_ear[0] - 1, x_ear[1] + 1), at(fifth, M8.clearance("medium"), x_ear2[0] - 1, x_ear2[1] + 1), at(A, 2 * shaft_r, xf - 20.0, xf + nose + 1)]
    front -= [at(p, M5.clearance("medium"), xj - 1, cfront + 1) for p in corners] + [at(p, 10.2, cfront, xf + proud + 1) for p in corners]
    parts["alternator drive end bracket"] = one(front, "alternator drive end bracket")

    # ---- the rear casting, up against the front one: slots over its shoulder, the rear ear on the long bolt
    x_rear = (px0 - TOUCH - ear_r, px0 - TOUCH)
    rear = turned([(xj - TOUCH, 0), (xj - TOUCH, R), (xb + 4.0, R), (xb, R - 4.0), (xb, 0)], A)
    rear += [soft(push(c, xb, xj - TOUCH), 2.0, front=False) for c in corner_sk]
    ear_sk = lambda grow: hull(disc(pivot, 11.0 + grow), disc(polar(A, R - 11.0, corner_deg[0] + 6.0), 8.0 + grow), disc(polar(A, R - 11.0, corner_deg[1] - 6.0), 8.0 + grow))       # noqa: E731
    rear += soft(push(ear_sk(0.0), *x_rear), 1.5)
    one(rear, "alternator rear casting, blank")
    rear -= turned([(xj + 1, 0), (xj + 1, R - wall), (xb + 10.0, R - wall), (xb + 7.0, R - wall - 5.0), (xb + 7.0, 0)], A)
    rear -= slots(xb - 1, xb + slot_b, R - 8.0, [])
    rear -= slots(xb + slot_b + 4.0, xj + 1, R - 1.3, [])                                           # and on between them as shallow flutes
    rear -= [at(pivot, M8.clearance("medium"), x_rear[0] - 1, x_rear[1] + 1)] + [at(p, M5.clearance("medium"), xb - 1, xj + 1) for p in corners]
    parts["alternator slip ring end bracket"] = one(rear, "alternator slip ring end bracket")

    # ---- the black shield over the back: a deep dish on the ends of the long bolts, cut out round the rear ear; the guards and studs in the plate on its back
    sr, sx, sw, tab_t = ALT_SHIELD
    top = xb - TOUCH
    shield = soft(at(A, 2 * sr, sx, top), 4.0, front=False)
    shield += [push(hull(disc(p, 7.0), disc(polar(A, sr - 12.0, a), 9.0)), top - tab_t, top) for p, a in zip(corners, corner_deg)]
    shield -= at(A, 2 * (sr - sw), sx + sw, top + 1)
    shield -= [push(ear_sk(1.0), x_rear[0] - 1.0, top + 1)] + [at(p, M5.clearance("medium"), top - tab_t - 1, top + 1) for p in corners]
    parts["alternator heat shield"] = one(shield, "alternator heat shield")
    post_deg, post_r, post_x = ALT_POSTS
    cover = soft(at(A, 92.0, sx - 3.0, sx - TOUCH), 1.0, front=False)
    cover += [soft(push(Pos(*polar(A, post_r, a)) * Rot(0, 0, a) * Rectangle(9.0, 10.5), post_x, sx - 2.5), 1.0, front=False) for a in post_deg]
    parts["alternator rear cover"] = one(cover, "alternator rear cover")
    stud_at = polar(A, post_r, (post_deg[0] + post_deg[1]) / 2)
    stud = at(stud_at, 6.0, post_x - 2.0, sx - 3.0 - TOUCH) + Pos(sx - 3.0 - TOUCH - hardware.metric("M6").nut_m, stud_at[0], zr(stud_at[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M6")
    parts["alternator output stud"] = one(stud, "alternator output stud")

    # ---- inside, seen through the slots: the stator's iron, the windings and the rotor, the fan
    stator = at(A, 2 * (R - wall) - 0.2, xj - 17.0, xj + 27.0) - at(A, 98.0, xj - 18.0, xj + 28.0)
    parts["alternator stator"] = one(stator, "alternator stator")
    rotor_front = xf - 12.6
    inside = turned([(xb + 12.0, 0), (xb + 12.0, 38), (xb + 15.0, 53), (xj - 17.2, 53), (xj - 17.2, 46), (xj + 27.2, 46), (xj + 27.2, 53), (rotor_front - 1.5, 53), (rotor_front, 47), (rotor_front, 0)], A)
    parts["alternator rotor and windings"] = one(inside, "alternator rotor and windings")
    fr, blades = ALT_FAN
    fx0, fx1, fx2 = rotor_front + 0.4, rotor_front + 1.8, xf - face_t - 0.6          # the disc's back and front, the blades' tips
    fan = at(A, 2 * fr, fx0, fx1) + at(A, 2 * ALT_HUB[1] + 4.0, fx0, fx2)
    for k in range(blades):
        a = 360.0 * k / blades
        fan += push(Pos(*polar(A, fr - 8.0, a)) * Rot(0, 0, a + 30.0) * Rectangle(14.0, 1.6), fx1 - 0.5, fx2)
    fan -= at(A, 2 * shaft_r, fx0 - 1, fx2 + 1)
    parts["alternator fan"] = one(fan, "alternator fan")

    # ---- the four long bolts, from the front casting's columns out through the shield's tabs, a nut on each
    nut_m = M5.nut_m
    for k, p in enumerate(corners, 1):
        parts[f"alternator through bolt {k}"] = bolt_from_front("M5", 110, p, cfront + TOUCH, flanged=False)
        parts[f"alternator heat shield nut {k}"] = Pos(top - tab_t - TOUCH - nut_m, p[0], zr(p[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M5")

    # ---- pulley, shaft, nut
    ro = D["alternator"] / 2
    ribs, rib_pitch, _ = E.AUX_BELT
    rec_r, rec_d = ALT_PULLEY
    rl = ro + 2.7                                           # its lips (66.4 across, as measured)
    hub_back = xf + nose + 0.5
    seat = LIP1 - rec_d                                     # the nut's seat, in the recess
    prof = [(hub_back, shaft_r), (hub_back, ALT_HUB[1]), (LIP0, ALT_HUB[1]), (LIP0, rl - 0.4), (LIP0 + 0.4, rl), (X0 - 0.3, rl), (X0 - 0.3, ro), (X0, ro)]
    for k in range(ribs):
        x = X0 + k * rib_pitch
        prof += [(x + rib_pitch / 2, ro - C.RIB_DEPTH), (x + rib_pitch, ro)]
    prof += [(X1 + 0.3, ro), (X1 + 0.3, rl), (LIP1 - 0.4, rl), (LIP1, rl - 0.4), (LIP1, rec_r + 0.5), (seat, rec_r - 0.5), (seat, shaft_r)]
    parts["alternator pulley"] = one(turned(prof, A), "alternator pulley")
    nut = fasteners.hex_nut("M16", standard="iso4035")       # a thin nut
    nut_h = nut.bounding_box().max.Z
    parts["alternator shaft"] = at(A, 2 * shaft_r - 0.2, rotor_front + TOUCH, seat) + at(A, 15.6, seat - 1.0, seat + nut_h + 3.0)
    parts["alternator pulley nut"] = Pos(seat + TOUCH, A[0], zr(A[1])) * Rot(0, 90, 0) * nut

    # ---- what holds it: the long bolt through both ears and the column between them (nut at the back, spare thread beyond it), the short one into the fifth hole
    parts["alternator bolt"] = bolt_from_front("M8", 125, pivot, x_ear[1] + TOUCH)
    parts["alternator bolt nut"] = Pos(x_rear[0] - TOUCH - M8.nut_m, pivot[0], zr(pivot[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M8")
    parts["alternator lower bolt"] = bolt_from_front("M8", 30, fifth, x_ear2[1] + TOUCH)
    print(f"alternator: castings {xb:.0f} to {xj:.0f} to {xf:.0f}, shield back to {sx:.0f}; ears {x_rear[0]:.1f} to {x_rear[1]:.1f} and {x_ear[0]:.1f} to {x_ear[1]:.1f}; lower ear {math.dist(A, fifth):.0f} from the shaft at {away:.0f} degrees")


# ----------------------------------------------------------------------------- power steering pump
def pas_axis(x, v):
    """A cylinder's own axes for the steering pump: origin x forward of the bracket's face and v from the shaft toward the valve; its Z runs
    along the valve toward the open end, its X forward."""
    d = PAS_VALVE[0]
    o = polar(P, v, d - 90.0)
    return Plane(origin=(C.FRAME_X[1] + x, o[0], zr(o[1])), x_dir=(1, 0, 0), z_dir=(0, math.cos(math.radians(d)), math.sin(math.radians(d)))).location


def pas_point(x, u, v):
    """x forward of the bracket's face, u along the valve toward its open end, v from the shaft toward the valve."""
    d = math.radians(PAS_VALVE[0])
    return Vector(C.FRAME_X[1] + x, P[0] + u * math.cos(d) + v * math.sin(d), zr(P[1] + u * math.sin(d) - v * math.cos(d)))


def between(a, b, r):
    """Cylinder of radius r from point a to point b."""
    return Plane(origin=a, z_dir=(b - a).normalized()).location * cyl_z(2 * r, 0.0, (b - a).length)


def bracket_sketch():
    """The bracket seen from the front: a claw round the pump's neck, traced from photo 03 of the bare part and laid on the pump housing's four holes."""
    left, low, up, far = C.FRAME
    first, _, third = [polar(P, PAS_BOLTS[0], a) for a in PAS_BOLTS[1]]
    claw = hull(disc(up, 10.0), disc((131.5, 193.0), 5.0), disc(far, 8.6), disc(left, 9.0), disc(third, 9.2)) + hull(disc(up, 10.0), disc(first, 9.2), disc((157.0, 124.5), 8.6)) + hull(disc(up, 10.0), disc(polar(P, 32.0, 48.0), 3.0), disc(polar(P, 32.0, 8.0), 3.0))
    inside = disc(P, BRACKET_ARC)
    flat = PAS_BOLTS[1][1]                                        # a flat on the arc, by the middle hole
    inside -= Pos(*polar(P, 31.3 + 10.0, flat)) * Rot(0, 0, flat) * Rectangle(20.0, 60.0)
    sk = claw - inside
    sk += [hull(disc(first, 9.2), disc(low, 9.3)), hull(disc(third, 9.2), disc(left, 9.0)),       # the claw's two ends, and how the arc runs into them
           hull(disc(first, 9.2), disc(polar(P, BRACKET_ARC + 9.2, 6.0), 9.2)), hull(disc(third, 9.2), disc(polar(P, BRACKET_ARC + 9.2, 122.0), 9.2))]
    sk = Sketch() + max(sk.faces(), key=lambda f: f.area)
    for r in (4.0, 3.0, 2.0, 1.0):                                # its inside corners are rounded
        try:
            out = offset(offset(sk, r, kind=Kind.ARC), -r, kind=Kind.ARC)
            if len(out.faces()) == 1 and sk.area <= out.area < 1.03 * sk.area:
                return out
        except Exception:           # noqa: BLE001  (a finish, not a fit)
            pass
    return sk


def steering_parts(parts):
    m8t, m8c = M8.d + THREAD_DRAW, M8.clearance("medium")
    F0 = C.FRAME_X[1]                                             # the bracket's back: the pump housing's leg and the pump's lugs both sit against it
    br, bdeg = PAS_BOLTS
    lugs = [polar(P, br, a) for a in bdeg]
    # ---- the bracket and its seven bolts
    bx0, bx1 = F0 + TOUCH, F0 + TOUCH + BRACKET_T
    bracket = soft(push(bracket_sketch(), bx0, bx1), 0.5)
    bracket -= [at(p, m8c, bx0 - 1, bx1 + 1) for p in list(C.FRAME) + lugs]
    parts["power steering pump bracket"] = one(bracket, "power steering pump bracket")
    for k, p in enumerate(C.FRAME, 1):
        parts[f"power steering bracket bolt {k}"] = bolt_from_front("M8", 20, p, bx1 + TOUCH)
    for k, p in enumerate(lugs, 1):
        parts[f"power steering pump bolt {k}"] = bolt_from_front("M8", 16, p, bx1 + TOUCH)

    # ---- the pump's front half: body with ribs over the screws, a plate with the three lugs, the round neck, the valve's cylinder across it, the feed
    X = lambda x: F0 + x                                          # noqa: E731
    xj, xk = PAS_JOINT, PAS_BACK
    sr, sdeg = PAS_SCREWS
    screws = [polar(P, sr, a) for a in sdeg]
    ribs = [hull(disc(p, 5.6), disc(polar(P, 20.0, a), 5.6)) for p, a in zip(screws[2:], sdeg[2:])]
    pads = [Pos(*polar(P, 30.0, a)) * Rot(0, 0, a) * Rectangle(23.0, 13.0) for a in sdeg[:2]]                   # the two ribs away from the valve are square
    body = push(disc(P, PAS_BODY) + ribs, X(xj), X(-5.0))
    body += [soft(push(s, X(xj), X(-9.0)), 1.5, back=False) for s in pads]
    pins = [polar(P, 44.5, bdeg[0] - 15.0), polar(P, 43.0, bdeg[2] + 17.5)]                                      # two cast pips beside the lugs
    plate = push(hull(*[disc(p, 8.3) for p in lugs], *[disc(p, 4.5) for p in pins]) + disc(P, PAS_BODY - 1.0), X(-7.5), X(-1.2))
    body += soft(plate, 2.5, back=False)
    for p, a in zip(lugs, bdeg):                                  # lugs with a machined face; a thinner rib behind two of them, a sloping web behind the middle one
        body += soft(at(p, 16.8, X(-14.8), X(0.0)), 2.0, front=False)
        body += soft(push(hull(disc(p, 8.0), disc(P, 24.0)), X(-13.0), X(-2.0)), 3.0)
        if a == bdeg[1]:
            c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
            web = Plane(origin=(X(0.0), P[0], zr(P[1])), x_dir=(1, 0, 0), z_dir=(0, -d, c)) * Polygon((-12.0, 25.0), (-12.0, 45.5), (-31.0, 35.0), (-31.0, 25.0), align=None)
            body += extrude(web, amount=7.0, both=True)
        else:
            body += push(hull(disc(p, 4.8), disc(polar(P, 24.0, a), 9.0)), X(xj), X(-13.0))
    body += [at(p, 8.0, X(-12.0), X(-0.6)) for p in pins]
    nr, nx = PAS_NECK
    body += turned([(X(-3.0), 0), (X(-3.0), nr + 8.0), (X(-1.2), nr + 7.0), (X(-0.4), nr + 2.6), (X(1.5), nr + 1.4), (X(4.5), nr + 0.5), (X(8.0), nr + 0.1), (X(nx - 2.0), nr), (X(nx), nr - 2.0), (X(nx), 0)], P)
    one(body, "steering pump, front half before the valve")
    vdeg, vv, vx, vr, vu0, vu1 = PAS_VALVE
    valve_at = pas_axis(vx, vv)
    body += valve_at * soft(cyl_z(2 * vr, vu0, vu1), 5.0, front=False, axis=Axis.Z)
    side = vdeg - 90.0                                            # from the shaft toward the valve
    body += soft(push(Pos(*polar(P, 22.0, side)) * Rot(0, 0, vdeg) * RectangleRounded(44.0, 34.0, 6.0), X(-20.0), X(12.0)), 3.0)      # the metal between the neck and the valve
    c, e = polar(P, 27.0, side), math.radians(vdeg)
    body += soft(at((c[0] + 12.0 * math.cos(e), c[1] + 12.0 * math.sin(e)), 21.0, X(-5.0), X(18.0)), 6.0, back=False)                 # a dome beside the neck, over the passage
    body += valve_at * Pos(-1.0, -vr - 0.6, 14.0) * Box(9.0, 6.0, 36.0)                                          # a flat rib along the valve's outer side
    fx, fu, fv = PAS_FEED
    foot = lambda r, v0, v1: between(pas_point(fx, fu, v0), pas_point(fx, fu, v1), r)          # noqa: E731
    body += foot(13.0, 14.0, 47.0)
    body += foot(9.3, 40.0, fv - 7.0)
    body += foot(6.2, 40.0, fv)
    pa, pb = pas_point(*PAS_PIPE[0]), pas_point(*PAS_PIPE[1])
    ur = (pb - pa).normalized()
    body += between(pa - ur * 9.0, pa, PAS_PIPE[2] + 1.8)
    body += between(pa - ur * 9.0, pb, PAS_PIPE[2])
    body += between(pb - ur * 5.0, pb - ur * 2.5, PAS_PIPE[2] + 0.9)                                             # the bead at its mouth
    one(body, "steering pump, front half")
    body -= [at(p, m8t, X(-16.0), X(1.0)) for p in lugs] + [at(P, 2 * (nr - 4.0), X(nx - 5.0), X(nx + 1.0)), at(P, 17.6, X(-6.0), X(nx + 1.0))]
    body -= [at(p, hardware.metric("M6").d + THREAD_DRAW, X(xj - 1.0), X(xj + 18.0)) for p in screws]
    body -= valve_at * (cyl_z(31.4, vu1 - 1.0, vu1 + 1.0) + cyl_z(16.5, vu1 - 16.0, vu1))
    body -= between(pa - ur * 6.0, pb + ur, PAS_PIPE[3])
    parts["power steering pump"] = one(body, "power steering pump")
    union = fasteners.hex_nut("M18", standard="iso4035")          # 27 across its flats, as the photos have it
    parts["power steering outlet union"] = valve_at * Pos(0, 0, vu1 - 1.0 + TOUCH) * Rot(0, 0, 30.0) * union

    # ---- its rear half: a plate as the front half's outline, two lugs straight behind the first and third front ones, a round drum with bites for the screws
    ears = [lugs[0], lugs[2]]
    outline = disc(P, PAS_BODY + 0.4) + [hull(disc(p, 6.6), disc(polar(P, 18.0, a), 6.6)) for p, a in zip(screws, sdeg)] + pads
    outline += [hull(disc(p, 8.7), disc(P, 14.0)) for p in ears] + [hull(disc(ears[0], 8.7), *[disc(p, 7.0) for p in screws[:2]], disc(ears[1], 8.7))] + [hull(disc(p, 4.6), disc(P, 10.0)) for p in pins]
    cover = push(outline, X(xj - 8.0), X(xj) - TOUCH)
    drum = disc(P, 33.5) + [hull(disc(p, 8.7), disc(polar(P, 12.0, a), 14.0)) for p, a in zip(ears, (bdeg[0], bdeg[2]))] + hull(disc(polar(P, 30.0, bdeg[1]), 9.0), disc(P, 14.0))
    drum -= [disc(p, 8.4) for p in screws]
    drum = max((Sketch() + drum).faces(), key=lambda f: f.area)
    cover += soft(push(Sketch() + drum, X(xk), X(xj - 7.0)), 1.0, front=False)
    one(cover, "steering pump, rear half")
    cover -= [at(p, hardware.metric("M6").clearance("medium"), X(xj - 9.0), X(xj + 1.0)) for p in screws] + [at(p, m8t, X(xk - 1.0), X(xj + 1.0)) for p in ears]
    cover -= push(disc(P, 26.0) - [disc(p, 15.0) for p in screws[:2]], X(xk - 1.0), X(xk + 0.8))                 # the lettered field, a step lower
    parts["power steering pump cover"] = one(cover, "power steering pump cover")
    for k, p in enumerate(screws, 1):
        parts[f"power steering pump screw {k}"] = Pos(X(xj - 8.0) - TOUCH, p[0], zr(p[1])) * Rot(0, -90, 0) * fasteners.hex_bolt("M6", 25, threaded=False)

    tab_back = C.TAB[1]                                           # the pump housing's tab behind the first rear lug: its plain hole is straight behind the lug's thread
    parts["power steering pump rear bolt"] = Pos(tab_back - TOUCH, ears[0][0], zr(ears[0][1])) * Rot(0, -90, 0) * fasteners.hex_flange_bolt("M8", 20, threaded=False)

    # ---- the shaft, the black three-cornered drive flange on it, the pulley bolted to that
    dx, dt, dr, dc, dn, dl = PAS_DRIVE
    holes = [polar(P, dr, 30.0 + 120.0 * k) for k in range(3)]
    flange = soft(push(hull(*[disc(p, dc) for p in holes]), X(dx - dt), X(dx)), 1.0) + soft(at(P, 2 * dn, X(dx - 1.0), X(dx + dl)), 1.0, back=False) + at(P, 25.0, X(dx - dt - 3.0), X(dx - 1.0))
    flange -= [at(p, m8t, X(dx - dt - 1.0), X(dx + 1.0)) for p in holes] + [at(P, 16.0, X(dx - dt - 4.0), X(dx + dl + 1.0))]
    parts["power steering pump drive flange"] = one(flange, "power steering pump drive flange")
    shaft = at(P, 15.8, X(-5.5), X(dx + dl + 3.0)) - at(P, 3.0, X(dx + dl - 6.0), X(dx + dl + 4.0))              # its end shows in the middle of the pulley
    parts["power steering pump shaft"] = one(shaft, "power steering pump shaft")
    st, ahead = PAS_CUP
    ro = D["power steering"] / 2
    back, lip = LIP0 - 2.0, X1 + ahead                            # the rim's two edges
    web0, web1 = X(dx) + TOUCH, X(dx) + TOUCH + st
    prof = [(back, ro), (lip - 1.5, ro), (lip, ro - 1.5), (lip, ro - 3.0), (lip - 1.0, ro - 3.8), (web1 + 2.0, ro - 4.8), (web1, ro - 7.0), (web1, dn + 0.4), (web0, dn + 0.4), (web0, ro - 5.0), (web0 - 2.5, ro - st), (back, ro - st)]
    pulley = turned(prof, P) - [at(p, m8c, web0 - 1, web1 + 1) for p in holes]
    parts["power steering pump pulley"] = one(pulley, "power steering pump pulley")
    for k, p in enumerate(holes, 1):
        parts[f"power steering pulley bolt {k}"] = bolt_from_front("M8", 12, p, web1 + TOUCH)
    print(f"steering pump: bracket {bx0:.1f} to {bx1:.1f}, pump {X(xk):.0f} to {X(dx + dl):.0f}; pulley rim {back:.1f} to {lip:.1f}, its web {web0:.1f} to {web1:.1f} ({lip - web1:.1f} back inside the rim)")


# ----------------------------------------------------------------------------- assembly
def belt_group(parts):
    try:
        print(f"belt: the catalogue's {BELT_L:.0f} mm would put the arm at {solve_arm():.1f} degrees; it is drawn as measured, at {ARM_DEG:.1f}")
    except RuntimeError as e:
        print(f"belt: {e}; the arm is drawn as measured, at {ARM_DEG:.1f} degrees")
    print(f"belt: {path_length(route(ARM_DEG, *E.AUX_BELT_CORD)) - BELT_L:+.1f} mm against the catalogue's length")
    belt_parts(parts, ARM_DEG)


GROUPS = {"belt": belt_group, "tensioner": lambda parts: tensioner_parts(parts, ARM_DEG), "alternator": alternator_parts, "steering": steering_parts,
          "housing": rear.housing_parts, "starter": rear.starter_parts, "vacuum": rear.vacuum_parts}


def build(folder, groups):
    """Build the named groups and write their parts. The groups do not depend on each other: they can run side by side."""
    coarse = ("flywheel housing", "starter motor drive end housing", "starter motor yoke", "starter motor end cover", "starter motor solenoid",
              "starter motor armature", "vacuum pump", "vacuum pump cover", "ancillary belt", "alternator stator", "alternator slip ring end bracket", "alternator drive end bracket", "alternator rotor and windings",
              "alternator rear cover", "alternator heat shield", "power steering pump pulley", "power steering pump", "belt tensioner arm", "belt tensioner pulley")
    for g in groups:
        parts = {}
        GROUPS[g](parts)
        for name, shape in parts.items():
            export.save(name, shape, folder, tolerance=0.02 if name in coarse else 0.01)


def assembly(folder):
    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"ancillary belt": "#232528", "belt tensioner body": "#a9adb2", "belt tensioner arm": "#b4b8bd", "belt tensioner pulley": "#17181a", "belt tensioner pulley bolt": "#c9ccd1",
              "belt tensioner stud": "#c9ccd1", "belt tensioner stud nut": "#c9ccd1", "belt tensioner pulley cap": "#c9ccd1",
              "alternator": "#b9bcc0", "alternator stator": "#4a4d52", "alternator rotor and windings": "#a85f32", "alternator rear cover": "#1b1c1e", "alternator through bolt": "#c9ccd1",
              "alternator fan": "#a8acb1", "alternator pulley": "#17181a", "alternator pulley nut": "#c9ccd1",
              "alternator shaft": "#8d9399", "alternator output stud": "#c8a24a", "alternator heat shield": "#1b1c1e", "alternator heat shield nut": "#c9ccd1", "alternator bolt": "#c9ccd1", "alternator lower bolt": "#c9ccd1",
              "power steering pump": "#b4b6b2", "power steering pump cover": "#adafab", "power steering pump screw": "#c9ccd1", "power steering pump rear bolt": "#c9a44a", "power steering pump drive flange": "#1f2022", "power steering pump bracket": "#c0a860", "power steering bracket bolt": "#c9a44a", "power steering pump bolt": "#c9a44a",
              "power steering outlet union": "#8d9399", "power steering pump shaft": "#8d9399", "power steering pump pulley": "#17181a", "power steering pulley bolt": "#c9ccd1",
              # v4: the back of the engine
              "flywheel housing": "#a7abb0", "flywheel housing bolt": "#c9a44a", "flywheel housing front bolt": "#c9a44a", "flywheel housing dowel": "#d5d8dc",
              "flywheel housing stud": "#c9ccd1", "flywheel housing wading plug": "#c9ccd1", "flywheel housing harness bracket": "#2a2c2f",
              "flywheel housing bracket washer": "#c9ccd1", "flywheel housing starter stud": "#c9ccd1",
              "starter motor": "#8d9399", "starter motor drive end housing": "#b4b8bd", "starter motor yoke": "#1f2022", "starter motor end cover": "#1f2022",
              "starter motor solenoid": "#1f2022", "starter motor solenoid cap": "#1f2022", "starter motor solenoid screw": "#c9ccd1", "starter motor cable grommet": "#1f2022", "starter motor pole screw": "#1f2022", "starter motor pole shoe": "#5a5d61", "starter motor motor terminal nut": "#c9ccd1", "starter motor armature": "#4a4d52", "starter motor commutator": "#b87333", "starter motor magnet": "#5a5d61",
              "starter motor brush": "#2a2c2f", "starter motor brush box": "#7a5a3a", "starter motor brush guide": "#c9ccd1", "starter motor brush spring": "#c9ccd1",
              "starter motor bush": "#c8a24a", "starter motor front bush": "#c8a24a", "starter motor rear bush": "#c8a24a", "starter motor engagement lever": "#2a2c2f",
              "starter motor through bolt": "#c9ccd1", "starter motor bolt": "#c9a44a", "starter motor nut": "#c9a44a", "starter motor stud": "#c9ccd1",
              "starter motor battery terminal": "#c8a24a", "starter motor battery terminal nut": "#c9ccd1", "starter motor motor terminal": "#c8a24a", "starter motor link": "#b87333",
              "vacuum pump": "#1d1e20", "vacuum pump cover": "#1d1e20", "vacuum pump valve nozzle": "#1d1e20", "vacuum pump guide": "#9ea2a7", "vacuum pump gasket": "#6fa8a0", "vacuum pump bolt": "#c9a44a", "vacuum pump cover screw": "#1d1e20",
              "vacuum pump plunger": "#8d9399", "vacuum pump spring": "#c9ccd1", "vacuum pump harness bracket": "#2a2c2f"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "ancillaries.fsass").write_text(json.dumps({"name": "300Tdi ancillaries v7", "parts": rows}, indent=1))


def main(folder, args):
    groups = [a for a in args if a in GROUPS]
    if groups:
        build(folder, groups)
        return 0
    if "check" not in args:
        build(folder, GROUPS)
    assembly(folder)
    _, problems = export.check(folder)
    for other in [C.newest(s) for s in SECTIONS] + [COOLING]:
        if other is not None and "alone" not in args:
            print(f"\nagainst {other.parent.name} {other.name}:")
            problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE, sys.argv[1:]))
