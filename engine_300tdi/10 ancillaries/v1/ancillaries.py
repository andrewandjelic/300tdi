"""300Tdi engine, section 10, version 1: the ancillary belt drive (alternator, power steering pump,
automatic tensioner, the belt).

    python "engine_300tdi/10 ancillaries/v1/ancillaries.py"

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side; the viewer's right seen from the front), Z up, crank
axis at Z = CRANK_Z. Positions are (Y, Z above the crank) seen from the front. The generator ends
with partlib's check of this folder and a check of its parts against every other section.

What is in it (the catalogue's alternator, power steering pump, coolant pump and fan belt diagrams)
    belt         ERR5911, a 7PK1580: seven ribs, 1580 mm. Its path is worked out here from the
                 pulleys' places and sizes (tdi300, "ancillary belt drive"), along the route the
                 catalogue's drawing ST3468 shows: round the bottom of the crank pulley, up and over
                 the fan pulley, under the tensioner's pulley (on the belt's back), over the water
                 pump, round the outside of the alternator, back over the top of the power steering
                 pump's pulley (on the belt's back again: that pulley is smooth) and down to the
                 crank. The tensioner's arm is turned to where the belt, measured along its cord
                 line, is 1580 mm.
    tensioner    ERR4708, automatic: the spring body on the pump housing's round pad, the arm, the
                 smooth pulley with its bolt, the M10 x 75 stud TE110151 and its nut FN110047L.
    alternator   Lucas A127 (65 A): drive-end bracket, stator, slip-ring-end bracket with the
                 regulator's box and the output stud, fan, the 49 mm pulley STC3202 and its nut,
                 the heat shield ERR4859; its M8 x 125 bolt through both feet and the pump
                 housing's boss, and the nut.
    steering     power steering pump ANR2157 with its outlet union and inlet pipe, its bracket
                 ERR2228 on the pump housing's frame (three of the four M8 x 20: the frame's fourth
                 lug is under the pump housing's arm), three M8 x 16 pump to bracket,
                 the pulley ERR3733 (a smooth, deep pressed-steel cup) and its three M8 x 12.
Not drawn: the alternator's second fixing (M8 x 30 and nut: the catalogue lists it, nothing shows
where), its wiring, the power steering hoses and reservoir, the alternator's and the pump's
insides. The belt's ribs are not drawn (its flat back is; the ribs sit in the pulleys' grooves).

Where the numbers come from ([C] catalogue, [P] scaled from photos, [E] estimate; the shared ones
are in tdi300.py). The catalogue gives the parts, the bolts and the belt; the belt drawing ST3468
the route. The pulleys' places and sizes are tdi300's; the bodies of the alternator, the pump and
the tensioner are drawn from sellers' photos, every size an estimate.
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

COOLING = ENGINE / "07 cooling" / "v2"
_spec = importlib.util.spec_from_file_location("cooling_v2", COOLING / "cooling.py")
C = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(C)                 # the pump housing's frame, boss and pad, and its drawing helpers
at, disc, hull, push, polar, turned, one, soft, bolt_from_front = C.at, C.disc, C.hull, C.push, C.polar, C.turned, C.one, C.soft, C.bolt_from_front

OTHERS = [("block v12", ENGINE / "01 block" / "v12"), ("crank train v5", ENGINE / "02 crank and pistons" / "v5"),
          ("valve gear v4", ENGINE / "03 valve gear" / "v4"), ("head v6", ENGINE / "04 head" / "v6"),
          ("timing case v5", ENGINE / "05 timing case" / "v5"), ("oil system v3", ENGINE / "06 oil system" / "v3"),
          ("cooling v2", COOLING), ("fuel v2", ENGINE / "08 fuel" / "v2")]

# ----------------------------- PARAMETERS (mm) -----------------------------
# belt
BELT_T = 3.2                # [E] the belt's body over the rib tops
BELT_GAP = 0.15             # [E] drawn between the belt and each pulley

# tensioner ERR4708
TEN_BODY = (62.0, 16.0)     # [E] spring body: diameter, length (it sits on the pad's face)
TEN_ARM_T = 5.5             # [E] arm plate
TEN_ARM_W = (22.0, 16.0)    # [E] arm half width at the pivot, at the pulley
TEN_BOSS = (14.0, 10.0)     # [E] boss behind the pulley on the arm: radius, length
TEN_PULLEY_BORE = 15.0      # [E] radius of the bearing's inner race
STUD_IN = 18.0              # [E] how far the stud goes into the pump housing

# alternator A127
ALT_R = 59.0                # [P] body radius (sellers' photos, scaled by the 49 mm pulley)
ALT_X = (205.0, 268.0, 300.0, 340.0)   # [E] slip-ring end bracket back, stator, drive-end bracket, its front
ALT_FAN = (50.0, 342.0, 353.0, 10)     # [E] fan: radius, back, front, blades
ALT_EARS = ((205.0, 239.98), (300.02, 313.0))   # [E] the two feet along the engine, each side of the pump housing's boss (C.ALT_BOSS_X)
ALT_HUB = (8.5, 13.0)       # [E] pulley bore radius, hub radius
HEAT_SHIELD = (66.0, 1.5, 20.0, 150.0, 225.0, 330.0)   # [P+E] ERR4859: radius, thickness, from, to (degrees), X range

# power steering pump ANR2157 and bracket ERR2228
BRACKET_X = (296.02, 304.0)  # [E] the bracket's plate
PAS_FLANGE = (304.02, 312.0, 54.0, (178.0, 268.0, 358.0), 30.0)   # [E] pump flange: back, front, ear radius, ear directions (between the bracket's bolts and below the pump housing's arm), radius of its middle
PAS_BODY = (28.0, 240.0)    # [E] body radius, back end: the body reaches back from the flange through the bracket and the housing's frame, toward the block (the pump's arm lies in front of it)
PAS_NOSE = (22.0, 370.0)    # [E] bearing boss radius, front: the shaft's housing runs forward from the flange to the pulley
PAS_HUB = (20.0, 372.0, E.AUX_BELT_X1 + 3.0 - 2.5 - 0.02, 14.0)   # [E] hub flange on the shaft: radius, back, front (just behind the cup's face), bolt circle radius
PAS_CUP = (2.5, 3.0)        # [P+E] the pulley ERR3733: sheet thickness, how far its face stands in front of the belt
PAS_OUTLET = (0.0, 9.0, 12.0, 250.0)    # [E] high pressure outlet union: direction, radius, height above the body, X
PAS_INLET = (270.0, 8.0, 34.0, 255.0)    # [E] inlet pipe from the reservoir: direction, radius, length beyond the body, X

THREAD_DRAW = 0.1
TOUCH = 0.02
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
M8, M10 = hardware.metric("M8"), hardware.metric("M10")
X0, X1 = E.AUX_BELT_X0, E.AUX_BELT_X1
LIP0, LIP1 = X0 - C.RIM[1], X1 + C.RIM[1]       # the pulleys' rims
W, T, A, P, F = E.WATER_PUMP, E.BELT_TENSIONER_PAD, E.ALTERNATOR_AT, E.PAS_PUMP, E.FAN_AXIS
D = E.AUX_PULLEYS


def zr(rel):
    return ZC + rel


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


def loop_face(pulleys):
    spans = tangents(pulleys)
    edges = []
    for i, ((y, z, r, s), (a0, sweep)) in enumerate(zip(pulleys, wraps(pulleys, spans))):
        pin, pout = spans[i - 1][1], spans[i][0]
        mid = a0 - sweep / 2
        if abs(sweep) > 1e-4:
            edges.append(ThreePointArc(pin, (y + r * math.cos(mid), z + r * math.sin(mid)), pout))
        edges.append(Line(pout, spans[i][1]))
    return Face(Wire(edges))


def belt_parts(parts, deg):
    inner = loop_face(route(deg, C.TOUCH + BELT_GAP, BELT_GAP + BELT_T))
    outer = loop_face(route(deg, BELT_GAP + BELT_T, BELT_GAP))
    band = outer - inner
    plane = Plane(origin=(X0, 0, ZC), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    parts["ancillary belt"] = one(extrude(plane * band, amount=X1 - X0, dir=(1, 0, 0)), "ancillary belt")
    spans = tangents(route(deg))
    lengths = [math.dist(a, b) for a, b in spans]
    names = ["crank", "fan", "tensioner", "water pump", "alternator", "steering pump"]
    wrap = [math.degrees(abs(w[1])) for w in wraps(route(deg), spans)]
    print(f"belt: tensioner arm at {deg:.1f} degrees ({deg - E.TENSIONER_ARM[1]:+.1f} from the drawing's); {path_length(route(deg, *E.AUX_BELT_CORD)):.1f} mm along the cord line, "
          f"{path_length(route(deg)):.0f} over the pulleys' outsides")
    print("  wrap: " + ", ".join(f"{n} {w:.0f}" for n, w in zip(names, wrap)))
    print("  longest free span %.0f mm" % max(lengths))


# ----------------------------------------------------------------------------- tensioner
def tensioner_parts(parts, deg):
    m10t = M10.d + THREAD_DRAW
    pad_face = C.PAD[2]
    tp = tensioner_at(deg)
    bd, bl = TEN_BODY
    body_front = pad_face + TOUCH + bl
    body = soft(at(T, bd, pad_face + TOUCH, body_front), 2.0)
    body += push(Pos(*polar(T, bd / 2 - 2.0, deg + 200.0)) * Rectangle(14.0, 14.0), pad_face + TOUCH, body_front - 2.0)     # the stop lug
    body -= at(T, M10.clearance("medium"), pad_face - 1, body_front + 1)
    parts["belt tensioner body"] = one(body, "belt tensioner body")
    arm_back = body_front + TOUCH
    arm_front = arm_back + TEN_ARM_T
    r0, r1 = TEN_ARM_W
    br, bl2 = TEN_BOSS
    arm = soft(push(hull(disc(T, r0), disc(tp, r1)), arm_back, arm_front), 1.5)
    arm += at(tp, 2 * br, arm_back, LIP0 - 0.6) + at(tp, 2 * TEN_PULLEY_BORE - 0.4, LIP0 - 1.0, LIP1)      # the pulley's spindle
    arm -= [at(T, M10.clearance("medium"), arm_back - 1, arm_front + 1), at(tp, m10t, LIP1 - 30.0, LIP1 + 1)]
    parts["belt tensioner arm"] = one(arm, "belt tensioner arm")
    ro = D["tensioner"] / 2
    prof = [(LIP0, TEN_PULLEY_BORE), (LIP0, ro - 4.0), (LIP0 + 1.5, ro - 4.0), (LIP0 + 1.5, ro - 1.0), (LIP0 + 2.5, ro), (LIP1 - 2.5, ro), (LIP1 - 1.5, ro - 1.0),
            (LIP1 - 1.5, ro - 4.0), (LIP1, ro - 4.0), (LIP1, TEN_PULLEY_BORE)]
    parts["belt tensioner pulley"] = one(turned(prof, tp), "belt tensioner pulley")
    parts["belt tensioner pulley bolt"] = bolt_from_front("M10", 25, tp, LIP1 + TOUCH)
    stud_back = pad_face - STUD_IN
    nut_x = arm_front + TOUCH
    parts["belt tensioner stud"] = at(T, M10.d, stud_back, nut_x + 22.0)
    parts["belt tensioner stud nut"] = Pos(nut_x, T[0], zr(T[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M10")
    return stud_back


# ----------------------------------------------------------------------------- alternator
def alternator_parts(parts):
    xb, xs, xd, xf = ALT_X
    foot = C.ALT_BOSS
    (e0, e1), (f0, f1) = ALT_EARS
    rear = soft(at(A, 2 * ALT_R - 4.0, xb, xs), 4.0, front=False) + at(A, 2 * ALT_R - 8.0, xb - 6.0, xb + 1.0)
    rear += push(hull(disc(foot, 11.0), disc(polar(A, ALT_R - 10.0, 225.0), 14.0)), e0, e1)                   # the rear foot
    rear += push(Pos(*polar(A, ALT_R - 14.0, 100.0)) * Rot(0, 0, 10.0) * Rectangle(44.0, 30.0), xb - 14.0, xb + 1.0)   # the regulator's box on the back
    for k in range(10):                                                                                     # air slots in the end bracket
        rear -= push(Pos(*polar(A, ALT_R - 12.0, 18.0 + 36.0 * k)) * Rot(0, 0, 18.0 + 36.0 * k) * Rectangle(14.0, 5.0), xb - 7.0, xb + 2.0)
    rear -= at(foot, M8.clearance("medium"), e0 - 1, e1 + 1)
    parts["alternator slip ring end bracket"] = one(rear, "alternator slip ring end bracket")
    parts["alternator output stud"] = at(polar(A, 30.0, 300.0), 6.0, xb - 24.0, xb - 6.0 - TOUCH) + at(polar(A, 30.0, 300.0), 12.0, xb - 12.0, xb - 6.0 - TOUCH)
    stator = at(A, 2 * ALT_R, xs + TOUCH, xd - TOUCH)
    for k in range(5):                                                                                      # the laminations' edges
        x = xs + 4.0 + k * (xd - xs - 8.0) / 4
        stator -= at(A, 2 * ALT_R + 2, x - 0.6, x + 0.6) - at(A, 2 * ALT_R - 1.6, x - 1.0, x + 1.0)
    parts["alternator stator"] = one(stator, "alternator stator")
    front = soft(at(A, 2 * ALT_R - 4.0, xd, xf), 4.0, back=False)
    front += push(hull(disc(foot, 11.0), disc(polar(A, ALT_R - 10.0, 225.0), 14.0)), f0, f1)                  # the front foot
    front += at(A, 30.0, xf - 1.0, ALT_FAN[1] - 0.5)
    for k in range(8):
        front -= push(Pos(*polar(A, ALT_R - 14.0, 22.5 + 45.0 * k)) * Rot(0, 0, 22.5 + 45.0 * k) * Rectangle(18.0, 7.0), xf - 6.0, xf + 1.0)
    front -= [at(foot, M8.clearance("medium"), f0 - 1, f1 + 1), at(A, 2 * ALT_HUB[0], xd - 1, ALT_FAN[1])]
    parts["alternator drive end bracket"] = one(front, "alternator drive end bracket")
    fr, fx0, fx1, blades = ALT_FAN
    fan = at(A, 2 * ALT_HUB[1] + 6.0, fx0, fx1) + at(A, 2 * fr, fx0, fx0 + 2.0)
    for k in range(blades):
        a = 360.0 * k / blades
        fan += push(Pos(*polar(A, (ALT_HUB[1] + 3.0 + fr) / 2, a)) * Rot(0, 0, a + 20.0) * Rectangle(fr - ALT_HUB[1] - 3.0, 2.0), fx0 + 2.0, fx1)
    fan -= at(A, 2 * ALT_HUB[0], fx0 - 1, fx1 + 1)
    parts["alternator fan"] = one(fan, "alternator fan")
    ro = D["alternator"] / 2
    ribs, pitch, _ = E.AUX_BELT
    prof = [(fx1 + TOUCH, ALT_HUB[0]), (fx1 + TOUCH, ALT_HUB[1]), (LIP0, ALT_HUB[1]), (LIP0, ro - 1.0), (X0, ro)]
    for k in range(ribs):
        x = X0 + k * pitch
        prof += [(x + pitch / 2, ro - C.RIB_DEPTH), (x + pitch, ro)]
    prof += [(LIP1, ro - 1.0), (LIP1, ALT_HUB[0])]
    parts["alternator pulley"] = one(turned(prof, A), "alternator pulley")
    parts["alternator shaft"] = at(A, 2 * ALT_HUB[0] - 0.2, xd + 5.0, LIP1) + at(A, 15.6, LIP1 - 1.0, LIP1 + 14.0)
    parts["alternator pulley nut"] = Pos(LIP1 + TOUCH, A[0], zr(A[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M16")
    r, t, a0, a1, hx0, hx1 = HEAT_SHIELD
    shield = Pos(0, A[0], zr(A[1])) * Rot(0, 90, 0) * extrude(
        Plane.XY * (Circle(r + t) - Circle(r)), amount=hx1 - hx0)
    wedge = push(Pos(*A) * Polygon((0, 0), (300 * math.cos(math.radians(a0)), 300 * math.sin(math.radians(a0))),
                                   (300 * math.cos(math.radians((a0 + a1) / 2)), 300 * math.sin(math.radians((a0 + a1) / 2))),
                                   (300 * math.cos(math.radians(a1)), 300 * math.sin(math.radians(a1))), align=None), hx0 - 1, hx1 + 1)
    shield = Pos(hx0, 0, 0) * shield
    parts["alternator heat shield"] = one(shield & wedge, "alternator heat shield")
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
    parts["power steering pump bracket"] = one(bracket, "power steering pump bracket")
    for k, p in enumerate(lugs, 1):
        parts[f"power steering bracket bolt {k}"] = bolt_from_front("M8", 20, p, bx1 + TOUCH)
    flange = at(P, 2 * fr, fl0, fl1)
    for a, e in zip(ears, ear_pts):
        flange += push(hull(disc(polar(P, fr - 6.0, a), 9.0), disc(e, 9.0)), fl0, fl1)                    # three narrow ears, clear of the bracket's bolts
    pump = soft(flange, 1.5) + soft(at(P, 2 * body_r, body_back, fl0 + 1.0), 3.0, front=False)
    pump += soft(at(P, 2 * PAS_NOSE[0], fl1 - 1.0, PAS_NOSE[1]), 1.5, back=False)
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
    parts["power steering pump shaft"] = one(at(P, 16.0, PAS_NOSE[1] + TOUCH, hx0 + TOUCH) + at(P, 2 * hr, hx0, hx1) - [at(p, m8t, hx0 - 1, hx1 + 1) for p in holes], "power steering pump shaft")
    st, ahead = PAS_CUP
    ro = D["power steering"] / 2
    web0 = hx1 + TOUCH
    face = X1 + ahead                                       # the cup's flat face, in front of the belt
    prof = [(LIP0 - 2.0, ro - 3.0), (LIP0 - 2.0, ro), (face - 3.0, ro), (face, ro - 3.0), (face, 9.0), (web0, 9.0), (web0, ro - st - 3.0),
            (face - st - 3.0, ro - st), (LIP0 - 2.0 + st, ro - st), (LIP0 - 2.0 + st, ro - 3.0)]
    if web0 + st > face + 1e-6:
        raise RuntimeError("the hub is not behind the cup's face")
    pulley = turned(prof, P) - [at(p, M8.clearance("medium"), web0 - 1, face + 1) for p in holes]
    parts["power steering pump pulley"] = one(pulley, "power steering pump pulley")
    for k, p in enumerate(holes, 1):
        parts[f"power steering pulley bolt {k}"] = bolt_from_front("M8", 12, p, face + TOUCH)


# ----------------------------------------------------------------------------- assembly
def main(folder):
    parts = {}
    deg = solve_arm()
    belt_parts(parts, deg)
    stud_back = tensioner_parts(parts, deg)
    alternator_parts(parts)
    steering_parts(parts)
    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=0.03 if name in ("ancillary belt", "alternator stator", "alternator slip ring end bracket") else 0.01)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"ancillary belt": "#1b1c1e", "belt tensioner body": "#9ea3a8", "belt tensioner arm": "#8d9399", "belt tensioner pulley": "#c9ccd1", "belt tensioner pulley bolt": "#c9a44a",
              "belt tensioner stud": "#c9ccd1", "belt tensioner stud nut": "#c9a44a",
              "alternator": "#b9bcc0", "alternator stator": "#6c7176", "alternator fan": "#3a3c40", "alternator pulley": "#2f3134", "alternator pulley nut": "#c9a44a",
              "alternator shaft": "#8d9399", "alternator output stud": "#c8a24a", "alternator heat shield": "#c9ccd1", "alternator bolt": "#c9a44a",
              "power steering pump": "#a3a7ac", "power steering pump bracket": "#3a3c40", "power steering bracket bolt": "#c9a44a", "power steering pump bolt": "#c9a44a",
              "power steering outlet union": "#c9a44a", "power steering pump shaft": "#8d9399", "power steering pump pulley": "#2f3134", "power steering pulley bolt": "#c9a44a"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "ancillaries.fsass").write_text(json.dumps({"name": "300Tdi ancillaries v1", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in OTHERS:
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
