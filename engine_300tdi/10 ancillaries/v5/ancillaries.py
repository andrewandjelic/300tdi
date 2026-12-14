"""300Tdi engine, section 10, version 5: the ancillary belt drive (alternator, power steering pump,
automatic tensioner, the belt), and the back of the engine: the flywheel housing, the starter motor
and the brake vacuum pump.

    python "engine_300tdi/10 ancillaries/v5/ancillaries.py"

What changed from v4: the belt drive's places, from his walk-round video of 2026-12-12 (cooling v5 and
timing case v8 read the same video; their notes say how each place was found).
    water pump   (cooling v5) back to (177, 315), its pulley 138 across (v4: (150, 347), 112).
    fan          (cooling v5, timing case v8) to (-101, 174) (v4: (-93, 199)).
    alternator   (cooling v5) down 36, to (228, 200), its pivot bolt to (238, 274) (cooling v5 says why); the
                 ears reach 74 up and 10 out to the bolt (v4: 73 straight up).
    tensioner    the arm is set at the angle the video shows, ARM_DEG, not solved for the catalogue's
                 belt length any more. The video sees the pulley's bolt in five frames at (45, 259) and the
                 body's pivot nut at (-21, 293); on the drawing's pad (-10, 285) with the drawing's 72 mm
                 arm, -25 degrees puts the pulley 10 from where the video has it. The belt round these
                 places is then about 2 % longer than the catalogue's 1580 (the build prints how much);
                 the catalogue's length would need the arm 36 higher than the video shows it. Either his
                 belt is not the catalogue's, or a place is still a few mm out; the video settles the
                 arm, so the arm is drawn where it is seen.
    heat shield  stops at 70 degrees round the shaft (v4: 76), clear of the rear ear.
    steering     unchanged (the video agrees with v4's (112, 147)).
The back of the engine (rear.py) is v4's, unchanged.

What changed in v4 (still in), from v3: new parts, all drawn in rear.py (read its notes for what each is and where its
numbers come from); the belt drive is v3's, unchanged.
    flywheel housing   ERR4723 on the block's rear face (block v14 has the holes for it): bell, front
                       wall with the D-shaped opening, starter boss, gearbox studs, wading plug, the
                       twelve bolts to the block (six from behind, six from the front), two ring
                       dowels, two harness brackets with their washers.
    starter motor      NAD500210, drawn as its parts (drive end housing, drive, output shaft and
                       planet gears, yoke and magnets, armature, commutator, brush gear, end cover,
                       bushes, through bolts, solenoid, plunger, lever, terminals) and its fixings,
                       high on the manifold side at tdi300.STARTER_AXIS.
    vacuum pump        ERR3539 on the cam side's rear opening, with its plunger, spring, cover and
                       screws, gasket ERR2027, five bolts and harness bracket ERC9404.

What changed in v3 (still in), from v2: where the parts are, from the photo check of 2026-12-10 (the owner's two photos
of his own belt drive and his photo of the alternator from the side, each fitted to the model's
camera with tools/photocheck.py and the model drawn through it). The pulleys' places and the water
pump's and the fan's sizes are now cooling v4's parameters, read from there (no longer tdi300's).
    alternator   up 56 and 22 in, to (Y 228, 236 above the crank) (v2: (250, 180); his photos put
                 it near (228, 240)). It now hangs as in his photo: two ears on top of the body, one
                 on each end bracket, either side of a lug cast on the pump housing under the bottom
                 hose's spigot, the M8 x 125 bolt through all three along the engine from the front,
                 its nut at the back with spare thread beyond it (v2: two feet below the body, on a
                 boss low on the housing). The second fixing's ear moves round to the bottom
                 (250 degrees, toward the block), the slots keep clear of the top ears instead.
    steering     the pump moves 11 in and 2 down with the pump housing's frame, to (112, 147); its
                 pulley is 116 across (v2: 124; measured 111 to 121). His photos have it about 35 mm
                 higher (near (110, 185)): there the pump's body would run through the block's water
                 port and its long bolts (block v13 puts the port at (83, 208)). Left open.
    belt         recomputed on the same route round the new places, still the catalogue's 1580 mm:
                 the tensioner's arm turns to about 4 degrees, its pulley near (62, 290) (his photos:
                 about (50, 305); with the steering pump where it is, the belt's length puts it here).
    water pump   (cooling v4) up 35 and 27 in, to (150, 347), its pulley 112 across (v2: 128).
    fan          (cooling v4, timing case v7) up 18 and 11 toward the cam side, to (-93, 199), its
                 pulley 158 across (v2: 151).

What changed in v2 (still in), from v1 (the exterior pass: how the parts look, not where they are; every axis, pulley
diameter, belt plane, foot and bolt position is v1's). Drawn from the owner's photos of his own
engine's front with the fan off (pulleys, tensioner) and of his alternator from the side.
    belt         a real poly-V belt: seven ribs on its inside, which sit in the grooves of the crank,
                 fan, water pump and alternator pulleys and show on the free spans and round the
                 outside of the tensioner's and the steering pump's pulleys (its flat back runs on
                 those two). 2.8 mm body and 1.8 mm ribs (v1: a plain 3.2 mm band on the rib tops).
    tensioner    the die-cast unit of the photos: a fixed cup on the pad with the pivot sleeve, the
                 arm's round spring case in front of it (six pockets between spokes in its face,
                 a small hole in each, the nut on the sleeve's end in the middle), the arm behind
                 a black pressed-steel pulley:
                 a wide smooth rim, a web with eight round holes set back in it, the bearing's
                 bolt in the middle. The stud is its catalogue 75 mm.
    alternator   the compact A127 of the photos, its fan inside: two finned die-cast end brackets
                 (slots along the engine round both skirts, in groups between the four through
                 bolts; windows between six spokes in the front) with the dark laminated stator
                 clamped between them, the copper of the windings seen through the slots, a black
                 plastic rear cover with the plug's socket and the output stud, a small pulley with
                 its nut in a recess. v1 was an older pattern with a fan behind the pulley: the fan
                 is now the pressed one on the rotor, inside the drive end bracket. A second
                 (unused) fixing ear on the drive end bracket. The heat shield stops short of the
                 drive end bracket, to clear that ear.
    steering     the pulley is a dished black pressing: a flat web 10 mm back inside the rim, a
                 raised land in its middle with the three bolts round the shaft's end (v1: a flat
                 face in front of the belt). The hub and the pump's nose are shorter to suit.
New parts: alternator rotor and windings, alternator rear cover, alternator through bolt 1 to 4.

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side; the viewer's right seen from the front), Z up, crank
axis at Z = CRANK_Z. Positions are (Y, Z above the crank) seen from the front. The generator ends
with partlib's check of this folder and a check of its parts against every other section.

What is in it (the catalogue's alternator, power steering pump, coolant pump and fan belt diagrams)
    belt         ERR5911, a 7PK1580: seven ribs, 1580 mm. Its path is worked out here from the
                 pulleys' places and sizes (cooling v4's and tdi300's, "ancillary belt drive"), along the route the
                 catalogue's drawing ST3468 shows: round the bottom of the crank pulley, up and over
                 the fan pulley, under the tensioner's pulley (on the belt's back), over the water
                 pump, round the outside of the alternator, back over the top of the power steering
                 pump's pulley (on the belt's back again: that pulley is smooth) and down to the
                 crank. The tensioner's arm is turned to where the belt, measured along its cord
                 line, is 1580 mm.
    tensioner    ERR4708, automatic: the fixed cup on the pump housing's round pad, the arm with its
                 spring housing, the smooth pulley with its bolt, the M10 x 75 stud TE110151 and its
                 nut FN110047L.
    alternator   Lucas / Marelli A127 (65 A): drive-end bracket, stator, slip-ring-end bracket, rear
                 cover and the output stud, rotor and windings, through bolts, the fan on the rotor,
                 the 49 mm pulley STC3202
                 and its nut, the heat shield ERR4859; its M8 x 125 bolt through both top ears and
                 the pump housing's lug, and the nut.
    steering     power steering pump ANR2157 with its outlet union and inlet pipe, its bracket
                 ERR2228 on the pump housing's frame (three of the four M8 x 20: the frame's fourth
                 lug is under the pump housing's arm), three M8 x 16 pump to bracket,
                 the pulley ERR3733 (a smooth, deep pressed-steel cup) and its three M8 x 12.
Not drawn: the alternator's second fixing (M8 x 30 and nut: the catalogue lists it; the ear it goes
through is drawn, what it bolts to is not known), its wiring, the power steering hoses and
reservoir, the pump's insides.

Where the numbers come from ([C] catalogue, [P] scaled from photos, [E] estimate; the shared ones
are in tdi300.py). The catalogue gives the parts, the bolts and the belt; the belt drawing ST3468
the route. The pulleys' places and sizes are cooling v4's (from the photo check of 2026-12-10) and tdi300's; the bodies of the alternator, the pump and
the tensioner are drawn from the owner's photos of his own engine and of rebuilt engines, every
size an estimate.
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

COOLING = ENGINE / "07 cooling" / "v5"
_spec = importlib.util.spec_from_file_location("cooling_v5", COOLING / "cooling.py")
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)                 # the pump housing's frame, lug and pad, the belt drive's places, and its drawing helpers
at, disc, hull, push, polar, turned, one, soft, bolt_from_front = C.at, C.disc, C.hull, C.push, C.polar, C.turned, C.one, C.soft, C.bolt_from_front

SECTIONS = ["01 block", "02 crank and pistons", "03 valve gear", "04 head", "05 timing case", "06 oil system", "08 fuel", "09 manifolds"]   # each checked at its newest finished version, and cooling v5

# ----------------------------- PARAMETERS (mm) -----------------------------
# belt
BELT_T = 2.8                # [E] the belt's body, from the ribs' roots to its flat back (a 7PK is about 4.5 over all)
BELT_RIB_H = 1.8            # [E] the ribs: they stop 0.65 short of the bottoms of the grooves
BELT_RIB_SIDE = 0.25        # [E] drawn between a rib's flank and a groove's, along the engine (0.2 square to the flank)
BELT_GAP = 0.15             # [E] drawn between the belt and each pulley

# tensioner ERR4708
TEN_BASE = (62.0, 12.0)     # [E] the fixed cup on the pad: diameter (v1's: a front cover bolt's head is beside the pad), length
TEN_SLEEVE = (24.0, 6.0)    # [P+E] the pivot sleeve the arm turns on, round the stud: diameter, how far its end stands out of the spring case's face (the boss under the nut)
TEN_HOUSING = (35.0, 30.5, 4.5)   # [P+E] the arm's round spring case: radius of the drum, of its face, how far the face stays behind the belt
TEN_SPOKES = (6, 15.0, 26.5, 4.0, 16.0, 5.0)   # [P] pockets in the case's face: how many, from, to (radius), depth, width of the spokes between them (degrees), the small hole in each
TEN_BEAM = (25.0, 15.0)     # [E] the arm's half width at the case, at the pulley
TEN_BOSS = (14.0, 10.0)     # [E] boss behind the pulley on the arm: radius, length
TEN_PULLEY_BORE = 15.0      # [E] radius of the bearing's inner race (the arm's spindle)
TEN_PULLEY = (2.8, 6.0, 3.0, 20.0, 8, 27.5, 9.0)   # [P] the pressed pulley: rim thickness, how far its web is set back from the front, web thickness, hub radius, holes in the web, their circle (radius), their size
STUD_IN = 18.0              # [E] how far the stud goes into the pump housing
STUD_L = 75.0               # [C] TE110151: M10 x 75

# alternator A127
ALT_R = 59.0                # [P] body radius (sellers' photos, scaled by the 49 mm pulley)
ALT_X = (205.0, 270.0, 292.0, 340.0)   # [P+E] slip-ring end bracket back, stator, drive-end bracket, its front (the stator shows as a band a fifth of the body's length)
ALT_WALL = 4.0              # [E] the end brackets' walls
ALT_WINDOWS = (6, 28.0, 47.5, 40.0)   # [E] windows in the drive end bracket's front: how many, from, to (radius), width (degrees)
ALT_SLOTS = (32, 7.0, 16.0, 34.0)     # [P] cooling slots along the engine round both skirts: places round, width, length on the drive end bracket, on the slip ring end bracket
ALT_NOSE = (8.0, 17.0)      # [E] the front bearing's boss: how far it stands in front of the bracket, radius of its end
ALT_FAN = (44.0, 10)        # [E] the fan on the rotor, inside the drive end bracket: radius, blades
ALT_EARS = ((205.0, 239.98), (300.02, 313.0))   # [E] the two ears on top along the engine, each side of the pump housing's lug (C.ALT_BOSS_X)
ALT_HANG = 90.0             # [P] (v3) the direction from the alternator's shaft to its pivot bolt: straight up (v2's feet were at 225, below and in)
ALT_EAR2 = (250.0, 74.0, 9.0)   # [E] the second fixing's ear on the drive end bracket: direction (v3: 250, under the body toward the block; v2 110, now where the top ears are), radius of its hole, metal round it
ALT_HUB = (8.5, 13.0)       # [E] pulley bore radius, hub radius
ALT_PULLEY = (18.0, 9.0)    # [P] the recess in the pulley's front that the nut sits in: radius, depth
ALT_TB = ((45.0, 135.0, 225.0, 315.0), 2.5, 8.4, 10.4, 45)   # [E] the four through bolts (v3: turned 45 degrees, clear of the top ears; v2 0, 90, 180, 270): directions, how far outside the body's radius their line is, their lugs, the spot face under each head, length
ALT_COVER = (47.0, 26.0)    # [P] the plastic rear cover: radius, length
HEAT_SHIELD = (66.0, 1.5, 0.0, 70.0, 225.0, 297.0)    # [P+E] ERR4859: radius, thickness, from, to (degrees round the shaft, 0 = toward the manifold side, 90 = up), X range (v5: to 70, clear of the rear ear, which now leans 10 out to the pivot; v3: over the outboard top quarter, the top ears and the pump housing's lug being over the top; v2's ran over the top, about 20 to 150) (v1 ran on to 330, over the drive end bracket)

# power steering pump ANR2157 and bracket ERR2228
BRACKET_X = (296.02, 304.0)  # [E] the bracket's plate
PAS_FLANGE = (304.02, 312.0, 54.0, (178.0, 268.0, 358.0), 30.0)   # [E] pump flange: back, front, ear radius, ear directions (between the bracket's bolts and below the pump housing's arm), radius of its middle
PAS_BODY = (28.0, 240.0)    # [E] body radius, back end: the body reaches back from the flange through the bracket and the housing's frame, toward the block (the pump's arm lies in front of it)
PAS_NOSE = (22.0, 352.0)    # [E] bearing boss radius, front: the shaft's housing runs forward from the flange toward the pulley
PAS_HUB = (24.0, 364.0, 371.5, 17.0)   # [P+E] hub flange on the shaft: radius, back, front (the pulley's web sits on it), bolt circle radius
PAS_CUP = (2.5, 3.0, 9.0, 26.5, 1.5)   # [P+E] the pulley ERR3733: sheet thickness, how far its rim stands in front of the belt, the hole in its middle (radius), the raised land round it (radius, height)
PAS_OUTLET = (0.0, 9.0, 12.0, 250.0)    # [E] high pressure outlet union: direction, radius, height above the body, X
PAS_INLET = (270.0, 8.0, 34.0, 255.0)    # [E] inlet pipe from the reservoir: direction, radius, length beyond the body, X

THREAD_DRAW = 0.1
TOUCH = 0.02
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
M5, M8, M10 = hardware.metric("M5"), hardware.metric("M8"), hardware.metric("M10")
X0, X1 = E.AUX_BELT_X0, E.AUX_BELT_X1
LIP0, LIP1 = X0 - C.RIM[1], X1 + C.RIM[1]       # the pulleys' rims
W, T, A, P, F = C.WATER_PUMP_AT, E.BELT_TENSIONER_PAD, C.ALT_AT, C.PAS_AT, C.FAN_AT      # v5: cooling v5's places (his walk-round video)
ARM_DEG = -25.0     # [V] (v5) the tensioner arm's angle, degrees from +Y toward +Z: the video's pulley bolt at (45, 259), body nut at (-21, 293)
D = dict(E.AUX_PULLEYS, **C.PULLEY_D)
D["power steering"] = 116.0     # [P] (v3; tdi300 124) the steering pump's pulley, measured 111 to 121 in his photos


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
    arm = E.TENSIONER_ARM[0]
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
    target = E.AUX_BELT[2]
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
    hr, fr, behind = TEN_HOUSING
    base_front = pad_face + TOUCH + bl
    face = X0 - behind                                     # the spring case's face, behind the belt
    # the fixed part: a cup on the pad, the sleeve the arm turns on
    body = soft(at(T, bd, pad_face + TOUCH, base_front), 2.0)
    sleeve_d, sleeve_out = TEN_SLEEVE
    nose = face + sleeve_out                               # the sleeve's end, where the nut sits
    body += at(T, sleeve_d, base_front - 1.0, nose)
    body -= at(T, M10.clearance("medium"), pad_face - 1, nose + 1)
    parts["belt tensioner body"] = one(body, "belt tensioner body")
    # the arm: its round spring case on the sleeve, the beam, the boss and spindle the pulley runs on
    h0 = base_front + TOUCH
    bore = sleeve_d / 2 + 0.2
    arm = turned([(h0, 0), (h0, hr - 1.5), (h0 + 1.5, hr), (face - 7.0, hr), (face - 3.5, fr + 1.0), (face - 1.0, fr), (face, fr - 1.0), (face, 0)], T)
    r0, r1 = TEN_BEAM
    br, _ = TEN_BOSS
    beam_x = (h0 + 3.0, face - 3.0)
    arm += soft(push(hull(disc(T, r0), disc(tp, r1)), *beam_x), 1.5)
    rim_t, set_back, web_t, hub_r, holes, hole_r, hole_d = TEN_PULLEY
    web_f = LIP1 - set_back                                # the front of the pulley's web
    spindle_front = web_f + 0.5
    arm += at(tp, 2 * br, beam_x[0], LIP0 - 0.6) + at(tp, 2 * TEN_PULLEY_BORE - 0.4, LIP0 - 1.0, spindle_front)
    n, p0, p1, depth, spoke, dimple = TEN_SPOKES
    pitch = 360.0 / n
    arm -= [push(ring_sector(T, p0, p1, deg + pitch * k + spoke / 2, deg + pitch * (k + 1) - spoke / 2, 2.0), face - depth, face + 1) for k in range(n)]
    arm -= [at(polar(T, p1 - dimple / 2 - 1.5, deg + pitch * (k + 0.5)), dimple, face - depth - 3.0, face) for k in range(n)]
    arm -= [at(T, 2 * bore, h0 - 1, face + 1), at(tp, m10t, spindle_front - 30.0, spindle_front + 1)]
    parts["belt tensioner arm"] = one(arm, "belt tensioner arm")
    # the pulley, a steel pressing: a wide smooth rim for the belt's back, a web with round holes set back in it, the hub on the bearing
    ro = D["tensioner"] / 2
    ri = ro - rim_t
    web_b = web_f - web_t
    prof = [(LIP0, ri), (LIP0, ro - 1.0), (LIP0 + 1.0, ro), (LIP1 - 1.0, ro), (LIP1, ro - 1.0), (LIP1, ri), (web_f + 1.5, ri), (web_f, ri - 1.5), (web_f, hub_r + 1.5),
            (web_f + 1.0, hub_r), (web_f + 1.0, TEN_PULLEY_BORE), (LIP0 + 5.0, TEN_PULLEY_BORE), (LIP0 + 5.0, hub_r), (web_b, hub_r), (web_b, ri)]
    pulley = turned(prof, tp) - [at(polar(tp, hole_r, 360.0 * k / holes), hole_d, web_b - 1, web_f + 1) for k in range(holes)]
    parts["belt tensioner pulley"] = one(pulley, "belt tensioner pulley")
    parts["belt tensioner pulley bolt"] = bolt_from_front("M10", 25, tp, spindle_front + TOUCH)
    stud_back = pad_face - STUD_IN
    nut_x = nose + TOUCH
    parts["belt tensioner stud"] = at(T, M10.d, stud_back, stud_back + STUD_L)
    parts["belt tensioner stud nut"] = Pos(nut_x, T[0], zr(T[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M10")
    print(f"tensioner: fixed cup {pad_face:.1f} to {base_front:.1f}, the arm's spring case to {face:.1f} ({X0 - face:.1f} behind the belt), stud end {stud_back + STUD_L:.1f} ({stud_back + STUD_L - nose - M10.nut_m:.1f} past the nut)")


# ----------------------------------------------------------------------------- alternator
def alternator_parts(parts):
    xb, xs, xd, xf = ALT_X
    R, wall = ALT_R, ALT_WALL
    foot = C.ALT_BOSS
    (e0, e1), (f0, f1) = ALT_EARS
    tb_deg, tb_out, tb_lug, tb_face, tb_len = ALT_TB
    tb = [polar(A, R + tb_out, a) for a in tb_deg]
    m5t = M5.d + THREAD_DRAW
    shaft_r = ALT_HUB[0]
    places, slot_w, slot_de, slot_sre = ALT_SLOTS
    nose, nose_r = ALT_NOSE
    ea, er, em = ALT_EAR2

    def b(dx):                                              # from the slip ring end bracket's back
        return xb + dx

    def near(a, c, within):
        return abs((a - c + 180.0) % 360.0 - 180.0) < within

    def slots(x0, x1, keep_out):
        """Cooling slots along the engine through a bracket's skirt: in groups, with a land at each through bolt, none at the feet."""
        out = []
        for k in range(places):
            a = (k + 0.5) * 360.0 / places
            if any(near(a, c, 360.0 / places) for c in tb_deg) or any(near(a, c, w) for c, w in keep_out):
                continue
            out.append(push(Pos(*polar(A, R - 2.0, a)) * Rot(0, 0, a) * Rectangle(12.0, slot_w), x0, x1))
        return out

    # ---- drive end bracket: a cup with the front bearing's boss, windows between spokes in its front, slots round its skirt, the front foot, the second ear
    front = turned([(xd, 0), (xd, R), (xf - 22, R), (xf - 14, R - 2.5), (xf - 7, R - 8), (xf - 3, R - 16), (xf - 2, R - 24), (xf - 2, 27), (xf, 25),
                    (xf + nose - 2, nose_r + 5), (xf + nose, nose_r), (xf + nose, 0)], A)
    front += push(hull(disc(foot, 11.0), disc(polar(A, R - 10.0, ALT_HANG), 14.0)), f0, f1)                    # the front ear, up to the pivot
    front += soft(push(hull(disc(polar(A, R - 8.0, ea), em + 3.0), disc(polar(A, er, ea), em)), f0, f0 + 12.0), 1.5)   # the second fixing's ear
    front += [at(p, tb_lug, xd, xd + 13) for p in tb]                                                         # the through bolts' lugs
    one(front, "drive end bracket blank")
    front -= turned([(xd - 1, 0), (xd - 1, R - wall), (xf - 22, R - wall), (xf - 16, R - wall - 2), (xf - 10.5, R - wall - 7.5), (xf - 7, R - wall - 14), (xf - 6, R - wall - 21),
                     (xf - 6, 25), (xf - 9, 23), (xf - 9, 0)], A)
    n, w0, w1, wide = ALT_WINDOWS
    front -= [push(ring_sector(A, w0, w1, (k + 0.5) * 360.0 / n - wide / 2, (k + 0.5) * 360.0 / n + wide / 2, 3.0), xf - 11.5, xf + 1) for k in range(n)]
    front -= slots(xd + 4.0, xd + 4.0 + slot_de, [(ALT_HANG, 20.0), (ea, 16.0)])
    front -= [at(foot, M8.clearance("medium"), f0 - 1, f1 + 1), at(polar(A, er, ea), M8.d + THREAD_DRAW, f0 - 1, f0 + 13.0), at(A, 2 * shaft_r, xd - 1, xf + nose + 1)]
    front -= [at(p, M5.clearance("medium"), xd - 1, xd + 14) for p in tb] + [at(p, tb_face, xd + 13, xd + 22) for p in tb]
    parts["alternator drive end bracket"] = one(front, "alternator drive end bracket")

    # ---- slip ring end bracket: a cup closed at the back, slots round its skirt, the rear foot
    rear = turned([(xs, 0), (xs, R), (xs - 18, R), (xs - 36, R - 1), (b(12), R - 3), (b(5), R - 7.5), (b(0), R - 15), (b(0), 0)], A)
    rear += push(hull(disc(foot, 11.0), disc(polar(A, R - 10.0, ALT_HANG), 14.0)), e0, e1)                     # the rear ear, up to the pivot
    rear += [at(p, tb_lug, xs - 13.0, xs) for p in tb]
    one(rear, "slip ring end bracket blank")
    rear -= turned([(xs + 1, 0), (xs + 1, R - wall), (xs - 18, R - wall), (xs - 36, R - wall - 1), (b(14), R - wall - 3), (b(8), R - wall - 7.5), (b(4), R - wall - 14), (b(4), 0)], A)
    rear -= slots(xs - 16.0 - slot_sre, xs - 16.0, [(ALT_HANG, 20.0)])
    rear -= [at(foot, M8.clearance("medium"), e0 - 1, e1 + 1)] + [at(p, m5t, xs - 12.0, xs + 1) for p in tb]
    parts["alternator slip ring end bracket"] = one(rear, "alternator slip ring end bracket")

    # ---- rear cover (plastic) with the plug's socket, the output stud through it
    cr, cl = ALT_COVER
    stud_at = polar(A, 30.0, 300.0)
    cover = soft(at(A, 2 * cr, b(-cl), b(-TOUCH)), 3.0, front=False)
    cover += soft(push(Pos(*polar(A, 27.0, 75.0)) * Rot(0, 0, -15.0) * Rectangle(26.0, 16.0), b(-cl - 9.0), b(-cl + 1.0)), 1.5, front=False)   # the plug's socket
    cover += soft(push(Pos(*polar(A, 30.0, 180.0)) * Rectangle(14.0, 20.0), b(-cl - 5.0), b(-cl + 1.0)), 1.5, front=False)                  # over the regulator and brushes
    cover -= [push(Pos(*polar(A, 36.0, a)) * Rot(0, 0, a) * Rectangle(13.0, 3.5), b(-cl - 1.0), b(-cl + 3.0)) for a in (120.0, 145.0, 215.0, 240.0, 265.0, 335.0, 0.0, 25.0)]
    cover -= at(stud_at, 13.0, b(-cl - 10.0), b(1.0))
    parts["alternator rear cover"] = one(cover, "alternator rear cover")
    stud = at(stud_at, 6.0, b(-cl - 16.0), b(-TOUCH)) + at(stud_at, 11.0, b(-cl - 5.0), b(-cl + 2.0))
    stud += Pos(b(-cl - 5.0 - hardware.metric("M6").nut_m), stud_at[0], zr(stud_at[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M6")
    parts["alternator output stud"] = one(stud, "alternator output stud")

    # ---- stator: the laminated ring between the brackets; the windings and the rotor inside, seen through the slots
    stator = at(A, 2 * R, xs + TOUCH, xd - TOUCH) - at(A, 2 * R - 11.0, xs - 1, xd + 1)
    lines = 5
    for k in range(lines):                                                                                  # the laminations' edges
        x = xs + 3.0 + k * (xd - xs - 6.0) / (lines - 1)
        stator -= at(A, 2 * R + 2, x - 0.35, x + 0.35) - at(A, 2 * R - 1.0, x - 1.0, x + 1.0)
    stator -= [at(p, M5.d + 1.4, xs - 1, xd + 1) for p in tb]
    parts["alternator stator"] = one(stator, "alternator stator")
    rotor_front = xf - 17.5
    inside = turned([(b(9), 0), (b(9), 36), (b(13), 42), (xs - 28, 42), (xs - 24, 52), (xd + 10, 52), (xd + 12, 44), (rotor_front, 44), (rotor_front, 0)], A)
    parts["alternator rotor and windings"] = one(inside, "alternator rotor and windings")
    for k, p in enumerate(tb, 1):
        parts[f"alternator through bolt {k}"] = bolt_from_front("M5", tb_len, p, xd + 13 + TOUCH, flanged=False)

    # ---- the fan on the rotor's front, inside the drive end bracket (seen through its windows)
    fr, blades = ALT_FAN
    fx0, fx1, fx2 = rotor_front + 0.5, rotor_front + 2.1, xf - 10.5       # disc back, disc front, the blades' tips
    fan = at(A, 2 * fr, fx0, fx1) + at(A, 2 * ALT_HUB[1] + 4.0, fx0, fx2)
    for k in range(blades):
        a = 360.0 * k / blades
        fan += push(Pos(*polar(A, fr - 8.0, a)) * Rot(0, 0, a + 30.0) * Rectangle(14.0, 1.6), fx1 - 0.5, fx2)
    fan -= at(A, 2 * shaft_r, fx0 - 1, fx2 + 1)
    parts["alternator fan"] = one(fan, "alternator fan")

    # ---- pulley, shaft, nut
    ro = D["alternator"] / 2
    ribs, pitch, _ = E.AUX_BELT
    rec_r, rec_d = ALT_PULLEY
    hub_back = xf + nose + 0.5
    seat = LIP1 - rec_d                                     # the nut's seat, in the recess
    prof = [(hub_back, shaft_r), (hub_back, ALT_HUB[1]), (LIP0, ALT_HUB[1]), (LIP0, ro - 1.0), (X0, ro)]
    for k in range(ribs):
        x = X0 + k * pitch
        prof += [(x + pitch / 2, ro - C.RIB_DEPTH), (x + pitch, ro)]
    prof += [(LIP1, ro - 1.0), (LIP1, rec_r + 0.5), (seat, rec_r - 0.5), (seat, shaft_r)]
    parts["alternator pulley"] = one(turned(prof, A), "alternator pulley")
    nut = fasteners.hex_nut("M16", standard="iso4035")       # a thin nut
    nut_m = nut.bounding_box().max.Z
    parts["alternator shaft"] = at(A, 2 * shaft_r - 0.2, rotor_front + TOUCH, seat) + at(A, 15.6, seat - 1.0, seat + nut_m + 3.0)
    parts["alternator pulley nut"] = Pos(seat + TOUCH, A[0], zr(A[1])) * Rot(0, 90, 0) * nut

    # ---- heat shield, the long bolt through both ears and the lug between them (the nut at the back, spare thread beyond it)
    r, t, a0, a1, hx0, hx1 = HEAT_SHIELD
    parts["alternator heat shield"] = one(push(ring_sector(A, r, r + t, a0, a1), hx0, hx1), "alternator heat shield")
    parts["alternator bolt"] = bolt_from_front("M8", 125, foot, f1 + TOUCH)
    parts["alternator bolt nut"] = Pos(e0 - TOUCH - M8.nut_m if hasattr(M8, "nut_m") else e0 - 6.52, foot[0], zr(foot[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M8")


# ----------------------------------------------------------------------------- power steering pump
def steering_parts(parts):
    m8t = M8.d + THREAD_DRAW
    bx0, bx1 = BRACKET_X
    lugs = C.FRAME[:3]                     # the frame's fourth lug is under the pump housing's arm: no room for a bolt from the front there
    fl0, fl1, er, ears, fr = PAS_FLANGE
    ear_pts = [polar(P, er, a) for a in ears]
    body_r, body_back = PAS_BODY
    bracket = soft(push(hull(*[disc(p, 10.0) for p in list(lugs) + ear_pts]), bx0, bx1), 1.5)
    bracket -= [at(P, 2 * body_r + 2.0, bx0 - 1, bx1 + 1)] + [at(p, M8.clearance("medium"), bx0 - 1, bx1 + 1) for p in lugs] + [at(p, m8t, bx0 - 1, bx1 + 1) for p in ear_pts]
    bracket -= push(hull(disc(W, C.ARM_R + 1.5), *[disc(b, C.EAR_R + 1.5) for b in E.PUMP_PORT_BOLTS]), bx0 - 1, bx1 + 1)   # (v3) clear of the pump housing's arm down to the water port
    parts["power steering pump bracket"] = one(bracket, "power steering pump bracket")
    for k, p in enumerate(lugs, 1):
        parts[f"power steering bracket bolt {k}"] = bolt_from_front("M8", 20, p, bx1 + TOUCH)
    flange = at(P, 2 * fr, fl0, fl1)
    for a, e in zip(ears, ear_pts):
        flange += push(hull(disc(polar(P, fr - 6.0, a), 9.0), disc(e, 9.0)), fl0, fl1)                    # three narrow ears, clear of the bracket's bolts
    pump = soft(flange, 1.5) + soft(at(P, 2 * body_r, body_back, fl0 + 1.0), 3.0, front=False)
    nose_r, nose_x = PAS_NOSE
    pump += turned([(fl1 - 1.0, 0), (fl1 - 1.0, nose_r + 4.0), (fl1 + 6.0, nose_r), (nose_x - 2.0, nose_r), (nose_x, nose_r - 2.0), (nose_x, 0)], P)   # the shaft's housing, tapering off the flange
    oa, orad, oh, ox = PAS_OUTLET
    out_at = Plane(origin=(ox, P[0], zr(P[1])), x_dir=(1, 0, 0), z_dir=(0, math.cos(math.radians(oa)), math.sin(math.radians(oa)))).location
    pump += out_at * cyl_z(2 * orad, body_r - 6.0, body_r + oh)
    ia, ir, il, ix = PAS_INLET
    u = (math.cos(math.radians(ia)), math.sin(math.radians(ia)))
    inlet_at = Plane(origin=(ix, P[0], zr(P[1])), x_dir=(1, 0, 0), z_dir=(0, u[0], u[1])).location
    pump += inlet_at * (cyl_z(2 * ir + 6.0, body_r - 8.0, body_r + 4.0) + cyl_z(2 * ir, body_r, body_r + il) + cyl_z(2 * ir + 3.0, body_r + il - 8.0, body_r + il - 5.0))
    pump -= [at(p, M8.clearance("medium"), fl0 - 1, fl1 + 1) for p in ear_pts]
    pump -= [inlet_at * cyl_z(2 * ir - 4.0, body_r - 2.0, body_r + il + 1), out_at * cyl_z(8.0, body_r, body_r + oh + 1)]
    parts["power steering pump"] = one(pump, "power steering pump")
    parts["power steering outlet union"] = out_at * Pos(0, 0, body_r + oh + TOUCH) * fasteners.hex_nut("M16")
    for k, p in enumerate(ear_pts, 1):
        parts[f"power steering pump bolt {k}"] = bolt_from_front("M8", 16, p, fl1 + TOUCH)
    hr, hx0, hx1, pcd = PAS_HUB
    holes = [polar(P, pcd, 90.0 + 120.0 * k) for k in range(3)]
    st, ahead, hole, land_r, land_h = PAS_CUP
    ro = D["power steering"] / 2
    back, lip = LIP0 - 2.0, X1 + ahead                     # the rim's two edges
    web0, web1 = hx1 + TOUCH, hx1 + TOUCH + st
    shaft = at(P, 16.0, nose_x + TOUCH, hx0 + TOUCH) + at(P, 2 * hr, hx0, hx1) + at(P, 16.0, hx1 - 1.0, web1 + land_h + 2.5)      # its end shows in the middle of the pulley
    parts["power steering pump shaft"] = one(shaft - [at(p, m8t, hx0 - 1, hx1 + 1) for p in holes], "power steering pump shaft")
    # the pulley: a smooth rim for the belt's back, a flat web set back inside it, a raised land in the middle for the bolts
    prof = [(back, ro), (lip - 1.5, ro), (lip, ro - 1.5), (lip, ro - 4.0), (lip - 1.0, ro - 5.0), (web1 + 1.5, ro - 7.5), (web1, ro - 9.0), (web1, land_r + land_h),
            (web1 + land_h, land_r), (web1 + land_h, hole), (web0, hole), (web0, ro - 5.0), (web0 - 2.5, ro - st), (back, ro - st)]
    pulley = turned(prof, P) - [at(p, M8.clearance("medium"), web0 - 1, web1 + land_h + 1) for p in holes]
    parts["power steering pump pulley"] = one(pulley, "power steering pump pulley")
    for k, p in enumerate(holes, 1):
        parts[f"power steering pulley bolt {k}"] = bolt_from_front("M8", 12, p, web1 + land_h + TOUCH)
    print(f"steering pump: pulley rim {back:.1f} to {lip:.1f}, its web {web0:.1f} to {web1:.1f} ({lip - web1:.1f} back inside the rim)")


# ----------------------------------------------------------------------------- assembly
def main(folder):
    parts = {}
    deg = ARM_DEG
    try:
        print(f"belt: the catalogue's {E.AUX_BELT[2]:.0f} mm would put the arm at {solve_arm():.1f} degrees; it is drawn at the video's {deg:.1f}")
    except RuntimeError as e:
        print(f"belt: {e}; the arm is drawn at the video's {deg:.1f} degrees")
    print(f"belt: {path_length(route(deg, *E.AUX_BELT_CORD)) - E.AUX_BELT[2]:+.1f} mm against the catalogue's length")
    belt_parts(parts, deg)
    tensioner_parts(parts, deg)
    alternator_parts(parts)
    steering_parts(parts)
    rear.housing_parts(parts)
    rear.starter_parts(parts)
    rear.vacuum_parts(parts)
    coarse = ("flywheel housing", "starter motor drive end housing", "starter motor yoke", "starter motor end cover", "starter motor solenoid",
              "starter motor armature", "vacuum pump", "vacuum pump cover", "ancillary belt", "alternator stator", "alternator slip ring end bracket", "alternator drive end bracket", "alternator rotor and windings",
              "alternator rear cover", "alternator heat shield", "power steering pump pulley", "power steering pump", "belt tensioner arm", "belt tensioner pulley")
    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=0.02 if name in coarse else 0.01)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"ancillary belt": "#232528", "belt tensioner body": "#a9adb2", "belt tensioner arm": "#b4b8bd", "belt tensioner pulley": "#17181a", "belt tensioner pulley bolt": "#c9ccd1",
              "belt tensioner stud": "#c9ccd1", "belt tensioner stud nut": "#c9a44a",
              "alternator": "#b9bcc0", "alternator stator": "#4a4d52", "alternator rotor and windings": "#8a5a32", "alternator rear cover": "#1b1c1e", "alternator through bolt": "#c9ccd1",
              "alternator fan": "#a8acb1", "alternator pulley": "#17181a", "alternator pulley nut": "#c9ccd1",
              "alternator shaft": "#8d9399", "alternator output stud": "#c8a24a", "alternator heat shield": "#c9ccd1", "alternator bolt": "#c9a44a",
              "power steering pump": "#a3a7ac", "power steering pump bracket": "#2a2c2f", "power steering bracket bolt": "#c9a44a", "power steering pump bolt": "#c9a44a",
              "power steering outlet union": "#c9a44a", "power steering pump shaft": "#8d9399", "power steering pump pulley": "#17181a", "power steering pulley bolt": "#c9a44a",
              # v4: the back of the engine
              "flywheel housing": "#a7abb0", "flywheel housing bolt": "#c9a44a", "flywheel housing front bolt": "#c9a44a", "flywheel housing dowel": "#d5d8dc",
              "flywheel housing stud": "#c9ccd1", "flywheel housing wading plug": "#c9ccd1", "flywheel housing harness bracket": "#2a2c2f",
              "flywheel housing bracket washer": "#c9ccd1", "flywheel housing starter stud": "#c9ccd1",
              "starter motor": "#8d9399", "starter motor drive end housing": "#b4b8bd", "starter motor yoke": "#1f2022", "starter motor end cover": "#9ea2a7",
              "starter motor solenoid": "#c9ccd1", "starter motor armature": "#4a4d52", "starter motor commutator": "#b87333", "starter motor magnet": "#5a5d61",
              "starter motor brush": "#2a2c2f", "starter motor brush box": "#7a5a3a", "starter motor brush guide": "#c9ccd1", "starter motor brush spring": "#c9ccd1",
              "starter motor bush": "#c8a24a", "starter motor front bush": "#c8a24a", "starter motor rear bush": "#c8a24a", "starter motor engagement lever": "#2a2c2f",
              "starter motor through bolt": "#c9ccd1", "starter motor bolt": "#c9a44a", "starter motor nut": "#c9a44a", "starter motor stud": "#c9ccd1",
              "starter motor battery terminal": "#c8a24a", "starter motor battery terminal nut": "#c9ccd1", "starter motor motor terminal": "#c8a24a", "starter motor link": "#b87333",
              "vacuum pump": "#a7abb0", "vacuum pump cover": "#a7abb0", "vacuum pump gasket": "#6fa8a0", "vacuum pump bolt": "#c9a44a", "vacuum pump cover screw": "#c9ccd1",
              "vacuum pump plunger": "#8d9399", "vacuum pump spring": "#c9ccd1", "vacuum pump harness bracket": "#2a2c2f"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "ancillaries.fsass").write_text(json.dumps({"name": "300Tdi ancillaries v5", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for other in [C.newest(s) for s in SECTIONS] + [COOLING]:
        if other is None:
            continue
        print(f"\nagainst {other.parent.name} {other.name}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
