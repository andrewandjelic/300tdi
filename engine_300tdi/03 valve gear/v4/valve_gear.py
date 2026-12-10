"""300Tdi engine, section 3, version 4: camshaft, cam followers, pushrods, rocker shaft and rockers, valves and springs.

    python "engine_300tdi/03 valve gear/v4/valve_gear.py"

What changed from v3 (from the parts catalogue and its drawings; see engine_300tdi/ledger):
    camshaft    the gear hub is located by a dowel pin (ERR4709) in the shoulder at the front of
                the seal land, not by a key in the nose. The seal land is 4.75 mm shorter and
                the nose 2.5 mm shorter, so that the hub's flange can sit behind the gear, as
                the catalogue draws it (tdi300.CAM_SHOULDER_X, CAM_NOSE_END_X, CAM_DOWEL). The
                bolt hole is deeper, for the M12 x 45 bolt.
    springs     a coil spring (ERR2405) between the two rockers of each cylinder, where v1 to
                v3 drew a plain spacer. The eight washers were already right: the catalogue
                has six of one kind and two of another, at the two end pedestals.

What changed in v3 (still in; from the timing belt, section 5):
    camshaft    5 mm further down the follower line: 202.7 mm from the crank, not 206.5. The
                118-tooth belt only closes round the gears at that distance (tdi300.CAM_DROP2).
                The follower guides stay where they were, at the top of their bores, so the
                rollers and slides sit 5 mm lower in them and the pushrods are 5 mm longer.
    slides      lower arms 6.5 mm long, not 11.5, so that they still stop above the bottom of
                the follower bores.

What changed in v2 (still in; all from fitting the cylinder head round it, section 4):
    pedestals   33.5 mm from pad to shaft, not 18: the pads are where the long head bolts seat,
                90.5 mm above the head face (v1 guessed 106). Studs and bolts are longer to suit.
    shaft       1.5 mm shorter each end, to fit inside the rocker chamber.
    spacers     20.5 mm across, not 23, and the adjusting screws 27 mm long, not 31: the rocker
                cover's wall comes within a millimetre of the shaft at each injector scallop, and
                its roof is 41 mm above the joint.

Everything is in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. The parts are
shown at crank angle CRANK_DEG of the four-stroke cycle (0 = cylinder 1 at top centre, firing), and
every follower, pushrod, rocker, valve and spring is placed where the cam puts it at that angle.
The generator ends by checking the parts against each other, against block v8 and against the
crank train.

How it is laid out (reasons and sources are with the numbers in tdi300.py, section 3):
    The valves are upright, 8.8 mm to the manifold side of the bore centres. The rocker shaft is
    over the pedestal studs, 22.8 mm to the cam side. Each pushrod and its follower lie on one
    line that leans 12.7 degrees, from the cam up through the block's head face (72.5 mm to the cam
    side) to the rocker's adjusting screw. With the pad 31.6 mm from the shaft that gives the
    manual's valve lift from the manual's cam lift. The follower guides sit at the top of their bores.

Where the numbers come from ([M] manual, [C] catalogue, [P] scaled from photos, [E] estimate):
    manual   cam and valve lifts, valve head and stem diameters, stand-down, seat angles, valve
             clearance, spring lengths, five pedestals on three nuts and two bolts, firing order
    photos   camshaft: one photographed side-on beside its thrust plate (LandyZone thread 285234,
             attachment 73315), scaled by the lobe spacing: order of lobes, journals and the two
             pump lobes, their lengths and diameters
             followers: sellers' photos of the guide, brass slide, roller and bolt (proportions),
             the guide diameter from the bores seen from above (attachment 90533)
             rockers: sellers' photos of ERR3342 / ERR3343 and of a complete shaft seen from above
             (order of parts, hub length, pad and screw offsets), scaled by the valve spacing
             valves, springs, caps, collets: attachment 73319, scaled by the valve heads
    catalogue  valve length 116.5 (AE, for the 200Tdi inlet valve)
Still estimates, to be replaced by measurements: the lean and the cam height (see tdi300.py),
valve timing (the usual Tdi figures, not confirmed), lobe shape (a plain cosine rise and fall),
every size of the follower parts, pushrod and rocker details, rocker shaft diameter, pedestal
shape, spring wire and diameter, cap, collet and stem cap sizes, the front end of the camshaft.
Valve guides and seat inserts belong to the head (section 4) and are not here.
"""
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
from partlib import export, fasteners, features, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

BLOCK = ENGINE / "01 block" / "v8"
CRANK_TRAIN = ENGINE / "02 crank and pistons" / "v3"

# ----------------------------- PARAMETERS (mm) -----------------------------
CRANK_DEG = 0.0             # crank angle shown, 0 to 720: 0 = cylinder 1 at top centre, firing (keep it the same as the crank train's, plus 0 or 360)
# camshaft
CAM_REAR_X = -206.2         # [P] rear end of the camshaft (the back of the last lobe)
JOURNAL_OVERHANG = 1.0      # [E] each inner journal is this much longer than its bearing, each end
VACUUM_LOBE = (38.0, 3.0, 19.6)    # [P] vacuum pump lobe: diameter, how far off centre, width (44 across in the photo)
LIFT_PUMP_ECC = (39.8, 2.9, 15.4)  # [P] lift pump eccentric: diameter, how far off centre, width
CAST_LUG = (165.0, 6.7, 20.0, 14.0)  # [P] small lug cast on the shaft between the lobes of cylinder 1: X, width, how far out, across
THRUST_GROOVE = (34.0, 4.75)       # [E] groove the thrust plate sits in: diameter, width (plate plus end float [M: 0.1 to 0.2])
SEAL_LAND = (45.0, E.CAM_SHOULDER_X - E.BLOCK_FRONT_X - THRUST_GROOVE[1])   # [P] the part the front oil seal runs on: diameter; its length ends at tdi300.CAM_SHOULDER_X (20.25; v1 to v3 had 25)
NOSE = (28.0, E.CAM_NOSE_END_X - E.CAM_SHOULDER_X)   # [P] the nose the timing gear hub goes on: diameter; its length ends at tdi300.CAM_NOSE_END_X
CAM_BOLT = hardware.metric(E.CAM_GEAR_BOLT[0])  # [C] gear bolt thread (manual: 80 Nm)
CAM_BOLT_HOLE = 42.0        # [E] depth of its hole from the end of the nose (the M12 x 45 bolt reaches 34 in)
BEARING_WALL = 1.5          # [E] cam bearing shell wall
THRUST_PLATE = (96.0, 38.0, 4.6, 3.0)   # [P] thrust plate: across, height, thickness, how far its middle is above the cam axis
THRUST_BOLT = hardware.metric("M6")     # [P] thrust plate bolts (manual: 9 Nm)
THRUST_BOLT_L = 12.0        # [E]
# cam followers
ROLLER_D = 25.0             # [P] roller diameter (three quarters of the guide)
ROLLER_W = 13.0             # [P] roller width
GUIDE_TOP = 4.0             # [E] guide top, down the follower line from the head face (its high edge is just below the face)
GUIDE_L = 63.0              # [P] guide length (1.85 times its diameter in the photos)
GUIDE_SLOT = (25.6, 13.6)   # [P] the two crossed slots through the guide: long way, short way
GUIDE_BORE = 20.0           # [E] round hole down the middle of the guide
SLIDE = (24.6, 13.0)        # [P] brass slide: width along the engine, thickness
SLIDE_WEB = 8.0             # [E] thickness of the slide's web over the roller
SLIDE_HORN = 14.0           # [P] the slide's upper arms above the web
SLIDE_LEG = 6.5             # [E] its lower arms, down each side of the roller (they must stop above the bottom of the follower bore; 11.5 in v2, when the cam was 5 mm higher)
GUIDE_BOLT = hardware.metric("M6")   # [P] guide locating bolt with a plain point (manual: 14 Nm)
GUIDE_BOLT_Z = 263.5        # [P] its height above the crank axis (block v5 has the same number)
GUIDE_BOSS_Y = -106.5       # [P] face of the boss it screws into (block v5: shelf face less 2.5)
DOG = (4.8, 4.5)            # [P] plain point on the bolt: diameter, length
# pushrods
PUSHROD_D = 8.0             # [E] pushrod diameter
BALL_R = 4.5                # [E] ball on the bottom of the pushrod
SCREW_BALL_R = 4.0          # [E] ball on the adjusting screw
CUP_D = 12.0                # [E] cup on the top of the pushrod
# rocker shaft
SHAFT_HALF_L = 229.5        # [P] the shaft reaches this far each side of the engine centre
SHAFT_BORE = 11.0           # [E] the shaft is hollow (oil feed), plugged at each end
PEDESTAL = (22.0, 30.0, E.ROCKER_SHAFT_H - E.HEAD_BOLT_SEAT_H, 15.0)  # [P] pedestal: along the engine, across, from pad up to the shaft axis, above the shaft axis
PEDESTAL_FIX = hardware.metric("M8")   # [E] pedestal studs and bolts (manual: 5 Nm then 50 degrees)
STUD_IN_HEAD = 14.0         # [E] how far the studs and bolts go into the head
HUB_OD = 28.5               # [P] rocker hub outside diameter
HUB_L = 26.9                # [P] rocker hub length
BUSH_OD = 22.0              # [E] rocker bush outside diameter
SHAFT_SPRING = (21.6, 1.1, 4.5)   # [C+E] spring ERR2405 between the two rockers of a cylinder: outside diameter, wire, pitch (v1 to v3 drew a plain spacer). No wider: the rocker cover's wall is 1.7 mm from the shaft at each injector scallop
WASHER_OD = 28.0            # [P] washers each side of a pedestal
WASHER_T = (1.45, 2.95)     # [E] washer thickness in the end bays and in the two middle bays (two washers there in the photo)
PAD_ARM = E.VALVE_Y - E.ROCKER_SHAFT_Y   # the pad is over the valve
BALL_BELOW = 6.0            # [E] the screw's ball centre below the shaft axis
PAD_R = 12.0                # [E] radius of the rocker pad
PAD_W = 13.0                # [P] pad width
ARM_T = 11.0                # [P] thickness of the rocker arm
BOSS_D = 15.0               # [P] boss the adjusting screw goes through
BOSS = (7.0, 20.0)          # [E] where that boss starts and ends above the ball centre
ADJ = hardware.metric("M8")  # [E] adjusting screw thread
ADJ_L = 27.0                # [E] adjusting screw length from the ball centre
# valves
MARGIN = 1.6                # [E] flat rim of the valve head
SEAT_W = 3.0                # [E] width of the seat face
TULIP = (10.0, 8.0, 3.0)    # [E] back of the head: two tapers, and how much thicker than the stem where they meet
GROOVES = ((4.1, 1.0), (6.1, 1.0), (8.1, 1.0))   # [P] three collet grooves: top edge below the tip, width
GROOVE_DEPTH = 0.5          # [E]
STEM_CAP = (11.0, 5.5, 2.0)  # [E] hardened cap on the valve tip: diameter, height, thickness of its top
COLLET = (3.8, 6.4, 1.6, 3.0)   # [E] collets: top below the valve tip, height, wall at the bottom, wall at the top
CAP_FLANGE = (33.0, 2.6, 9.0)   # [P] spring cap: flange diameter, flange thickness, underside below the valve tip
CAP_PILOT = (22.0, 3.5)     # [E] the part of the cap that sits inside the spring: diameter, depth
SPRING_OD = 32.0            # [P] valve spring outside diameter, +/- 2
SPRING_WIRE = 4.2           # [P] wire diameter, +/- 0.4
SPRING_TURNS = 5.75         # [P] coils in all
SEAT = (34.0, 15.0, 1.5)    # [E] spring seat washer: outside, inside, thickness
SEAL = (14.5, 9.0, 6.0)     # [E] stem seal: diameter, height, bottom above the head's spring face
# drawing allowances: a fit closer than the STL tolerance would show as a false clash
RUN = 0.06                  # diametral clearance drawn on plain running fits
PRESS = 0.2                 # diametral clearance drawn where a part is really pressed in
THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.03                # gap drawn where two parts really touch (roller on cam, slide on roller)
GAP = 0.08                  # gap drawn between neighbours along the rocker shaft
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
DECK = E.z(E.DECK_H)
HF = E.z(E.HEAD_FACE_H)                 # bottom face of the head
LEAN = math.radians(E.FOLLOWER_LEAN)
SIN, COS = math.sin(LEAN), math.cos(LEAN)
CAM = (E.CAMSHAFT_Y, E.z(E.CAMSHAFT_Z))  # cam axis: Y, Z
RB = E.CAM_BASE_D / 2
RR = ROLLER_D / 2
SHAFT = (E.ROCKER_SHAFT_Y, HF + E.ROCKER_SHAFT_H)   # rocker shaft axis: Y, Z
PAD_Z = SHAFT[1] - PEDESTAL[2]          # top of the pads the pedestals stand on
if abs(PAD_Z - (HF + E.HEAD_BOLT_SEAT_H)) > 0.01:
    raise RuntimeError("pedestal height and pad height no longer add up to the shaft height")
# the screw's ball centre, in the rocker's own frame (shaft axis at the origin), on the pushrod line
BALL0 = (E.FOLLOWER_Y + (SHAFT[1] - BALL_BELOW - DECK) * math.tan(LEAN) - SHAFT[0], -BALL_BELOW)
CUP_UP = RR + SLIDE_WEB + 1.5           # pushrod ball centre above the roller centre


def _one(body, what):
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError(f"{what}: not one valid solid ({len(body.solids())} solids)")
    return body.solids()[0]


def ball(r):
    """Ball of radius r centred on the origin with the very bottom cut flat (0.04 mm): a sphere's
    pole on an outside surface makes the STL leak."""
    return Sphere(r) & box(-r - 1, r + 1, -r - 1, r + 1, -r + 0.04, r + 1)


def on_face(sketch, x0, length):
    """Push a sketch drawn as (engine Y, engine Z) along +X from x0."""
    plane = Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return extrude(plane * sketch, amount=length, dir=(1, 0, 0))


def on_line(x, shape):
    """Place a shape built in the follower frame (origin on the cam axis, Z up the follower line,
    X along the engine) on the follower line of the follower at X = x."""
    return Pos(x, CAM[0], CAM[1]) * Rot(-E.FOLLOWER_LEAN, 0, 0) * shape


def line_point(r):
    """(Y, Z) of the point r mm up the follower line from the cam axis."""
    return CAM[0] + r * SIN, CAM[1] + r * COS


# ----------------------------------------------------------------------------- timing
def peak_angle(cyl, kind):
    """Crank angle (0 to 720, cylinder 1 firing at 0) at which this valve is fully open."""
    opens, closes = E.VALVE_TIMING[kind]
    centre = ((360 - opens) + (540 + closes)) / 2 if kind == "in" else ((180 - opens) + (360 + closes)) / 2
    return (centre + 180.0 * E.FIRING_ORDER.index(cyl)) % 720


def half_event(kind):
    """Half the opening period, in cam degrees."""
    opens, closes = E.VALVE_TIMING[kind]
    return (opens + 180 + closes) / 4


def cam_lift(kind, beta):
    """Follower lift at cam angle beta (degrees) from full lift: a plain cosine rise and fall."""
    w = half_event(kind)
    return E.CAM_LIFT[kind] / 2 * (1 + math.cos(math.pi * beta / w)) if abs(beta) < w else 0.0


def lobe_outline(kind, peak_deg):
    """Cam lobe outline as (Y, Z) points about the cam axis, its nose at peak_deg from +Y toward +Z.
    It is the shape that gives cam_lift() to a roller of radius RR moving on a line through the axis."""
    w, lift = math.radians(half_event(kind)), E.CAM_LIFT[kind]
    pts, n = [], 288
    for k in range(n):
        b = -math.pi + 2 * math.pi * k / n
        inside = abs(b) < w
        s = lift / 2 * (1 + math.cos(math.pi * b / w)) if inside else 0.0
        ds = -lift / 2 * math.pi / w * math.sin(math.pi * b / w) if inside else 0.0
        rho = RB + RR + s                                    # roller centre
        tx, ty = ds * math.cos(b) - rho * math.sin(b), ds * math.sin(b) + rho * math.cos(b)
        t = math.hypot(tx, ty)
        cx, cy = rho * math.cos(b) - RR * ty / t, rho * math.sin(b) + RR * tx / t    # step back one roller radius along the normal
        a = math.radians(peak_deg)
        pts.append((cx * math.cos(a) - cy * math.sin(a), cx * math.sin(a) + cy * math.cos(a)))
    return pts


def lifts(angle):
    """Cam lift at each of the eight followers (front to rear) at this crank angle."""
    out = []
    for i, (_, kind) in enumerate(E.VALVES):
        d = (angle - peak_angle(i // 2 + 1, kind) + 360) % 720 - 360
        out.append(cam_lift(kind, d / 2))
    return out


# ----------------------------------------------------------------------------- camshaft
def camshaft():
    """Built about the X axis as it stands at crank angle 0; main() turns and places it."""
    lap = 1.0
    jx = [(x - w / 2, x + w / 2) for x, w in zip(E.CAM_BEARING_X, E.CAM_BEARING_W)]
    front = jx[0][1]                                          # front face of the block
    body = cyl_x(E.CAM_SHAFT_D, CAM_REAR_X, jx[0][0] + lap)
    body += cyl_x(E.CAM_JOURNAL_D, jx[0][0], front)
    for a, b in jx[1:]:
        body += cyl_x(E.CAM_JOURNAL_D, a - JOURNAL_OVERHANG, b + JOURNAL_OVERHANG)
    follower_dir = 90.0 - E.FOLLOWER_LEAN                    # direction of the followers seen from the cam axis
    for i, (fx, (_, kind)) in enumerate(zip(E.FOLLOWER_X, E.VALVES)):
        nose = follower_dir + peak_angle(i // 2 + 1, kind) / 2
        x0 = max(fx - E.CAM_LOBE_W / 2, CAM_REAR_X)
        body += on_face(Polygon(*lobe_outline(kind, nose), align=None), x0, fx + E.CAM_LOBE_W / 2 - x0)
    for x, (d, off, w), ang in ((E.VACUUM_LOBE_X, VACUUM_LOBE, 200.0), (E.LIFT_PUMP_ECC_X, LIFT_PUMP_ECC, 320.0)):
        a = math.radians(ang)
        body += cyl_x(d, x - w / 2, x + w / 2, off * math.cos(a), off * math.sin(a))
    lx, lw, lr, la = CAST_LUG
    body += box(lx - lw / 2, lx + lw / 2, -la / 2, la / 2, -lr, 0)
    gd, gw = THRUST_GROOVE
    x1 = front + gw
    body += cyl_x(gd, front - lap, x1 + lap)
    body += cyl_x(SEAL_LAND[0], x1, x1 + SEAL_LAND[1])
    x2 = x1 + SEAL_LAND[1]
    x3 = x2 + NOSE[1]
    body += cyl_x(NOSE[0], x2 - lap, x3)
    _one(body, "camshaft blank")
    dd, dr, d0, _ = E.CAM_DOWEL
    volume = body.volume
    body -= [cyl_x(dd + 0.04, d0 - 0.3, x2 + 1, 0, dr),                       # dowel pin hole in the shoulder, on the cam's own +Z
             cyl_x(CAM_BOLT.d + THREAD_DRAW, x3 - CAM_BOLT_HOLE, x3 + 1)]
    if volume - body.volume < 500:
        raise RuntimeError("camshaft cuts did not cut")
    return _one(body, "camshaft"), (x1, x2, x3)


def thrust_plate(front):
    w, h, t, up = THRUST_PLATE
    half = E.THRUST_PLATE_BOLT_PITCH / 2
    slot = THRUST_GROOVE[0] + 0.6
    sk = Pos(0, up) * RectangleRounded(w, h, 8)
    sk -= Circle(slot / 2) + Pos(0, -h / 2) * Rectangle(slot, h)             # open underneath, so it slides down over the cam
    sk -= [Pos(s * half, 0) * Circle(THRUST_BOLT.clearance("medium") / 2) for s in (-1, 1)]
    plate = on_face(sk, front + 0.02, t)
    return Pos(0, CAM[0], CAM[1]) * _one(plate, "thrust plate")


# ----------------------------------------------------------------------------- cam followers
def follower_guide():
    """In the follower frame. A sleeve with two crossed slots through it: the long one along the
    engine for the slide, the one across for the roller, and a round hole down the middle."""
    z1 = E.CAM_DROP2 - GUIDE_TOP
    z0 = z1 - GUIDE_L
    a, b = GUIDE_SLOT
    hole = cyl_z(GUIDE_BORE, z0 - 1, z1 + 1) + box(-a / 2, a / 2, -b / 2, b / 2, z0 - 1, z1 + 1) + box(-b / 2, b / 2, -a / 2, a / 2, z0 - 1, z1 + 1)
    body = cyl_z(E.FOLLOWER_BORE - PRESS, z0, z1) - hole
    body -= cyl_y(6.0, -E.FOLLOWER_BORE / 2 - 1, -a / 2 + 2, 0, z0 + 0.27 * GUIDE_L)     # the second hole seen in the photos, on the cam side
    return _one(body, "follower guide")


def follower_slide():
    """Brass slide in the follower frame with the roller centre at the origin: an H seen from the
    side of the engine. Its lower arms go down each side of the roller, the web sits on the
    roller and carries the cup for the pushrod, the upper arms run in the guide."""
    w, t = SLIDE
    z0, z_web, z_top = RR - SLIDE_LEG, RR + TOUCH, RR + TOUCH + SLIDE_WEB
    body = box(-w / 2, w / 2, -t / 2, t / 2, z0, z_top + SLIDE_HORN)
    gap = ROLLER_W / 2 + 0.25
    body -= box(-gap, gap, -t, t, z0 - 1, z_web)
    body -= box(-gap, gap, -t, t, z_top, z_top + SLIDE_HORN + 1)
    body -= Pos(0, 0, CUP_UP) * Sphere(BALL_R + 0.05) + cyl_z(2.5, z_web - 1, CUP_UP)     # oil hole through the web (it also takes the pole of the cup away)
    return _one(body, "follower slide")


def guide_bolt():
    """Head toward the cam side (-Y), underside of the head at the origin, plain point toward +Y."""
    bolt = Rot(90, 0, 0) * fasteners.hex_bolt(GUIDE_BOLT.name, 14, threaded=False)
    return _one(bolt + cyl_y(DOG[0], 13.5, 14 + DOG[1]), "guide bolt")


# ----------------------------------------------------------------------------- pushrod
def pushrod(length):
    """Along Z: the centre of its bottom ball at the origin, the centre of the screw's ball at Z = length."""
    body = ball(BALL_R) + cyl_z(PUSHROD_D, 0, length - 5) + cyl_z(CUP_D, length - 7.5, length + 1.0)
    body -= Pos(0, 0, length) * Sphere(SCREW_BALL_R + 0.05) + cyl_z(2.5, length - SCREW_BALL_R - 3.0, length)    # the small hole takes the pole of the socket away
    return _one(body, "pushrod")


# ----------------------------------------------------------------------------- rocker
def rocker(pad_dx, adj_dx, pad_bottom):
    """One rocker in its own frame: shaft axis on X through the origin, valve toward +Y, hub centred
    on X = 0. pad_dx and adj_dx are how far the pad and the screw sit along the shaft from the
    middle of the hub; pad_bottom is the height of the pad's lowest point (negative: below the shaft)."""
    h = HUB_L / 2
    by, bz = BALL0
    body = cyl_x(HUB_OD, -h, h)
    xa = 0.6 * pad_dx
    top = pad_bottom + 13.0
    arm = Polygon((4.0, 11.0), (PAD_ARM - 2.0, top), (PAD_ARM + 7.0, top - 3.0), (PAD_ARM + 7.0, pad_bottom + 3.0),
                  (PAD_ARM - 6.0, pad_bottom + 3.5), (10.0, -9.5), align=None)
    body += on_face(arm, xa - ARM_T / 2, ARM_T)
    pad = cyl_x(2 * PAD_R, pad_dx - PAD_W / 2, pad_dx + PAD_W / 2, PAD_ARM, pad_bottom + PAD_R)
    body += pad & box(pad_dx - PAD_W, pad_dx + PAD_W, PAD_ARM - 7.0, PAD_ARM + 7.0, pad_bottom - 1, pad_bottom + 6.0)
    xb = 0.6 * adj_dx
    body += box(xb - ARM_T / 2, xb + ARM_T / 2, by - 3.0, -5.0, -2.0, 9.0) - Pos(adj_dx, by + BOSS[1] * SIN, bz + BOSS[1] * COS) * Rot(-E.FOLLOWER_LEAN, 0, 0) * Cylinder(BOSS_D, 20, align=(Align.CENTER, Align.CENTER, Align.MIN))
    b0, b1 = BOSS
    boss = Pos(adj_dx, by + (b0 + b1) / 2 * SIN, bz + (b0 + b1) / 2 * COS) * Rot(-E.FOLLOWER_LEAN, 0, 0) * Cylinder(BOSS_D / 2, b1 - b0)
    body += boss
    _one(body, "rocker blank")
    volume = body.volume
    hole = Pos(adj_dx, by + 10 * SIN, bz + 10 * COS) * Rot(-E.FOLLOWER_LEAN, 0, 0) * Cylinder((ADJ.d + THREAD_DRAW) / 2, 40)
    body -= [cyl_x(BUSH_OD, -h - 1, h + 1), hole]
    if volume - body.volume < 1000:
        raise RuntimeError("rocker cuts did not cut")
    return _one(body, "rocker")


def adjusting_screw(adj_dx):
    """Ball-ended screw in the rocker's frame, drawn with a plain shank and a screwdriver slot."""
    by, bz = BALL0
    up = Pos(adj_dx, by, bz) * Rot(-E.FOLLOWER_LEAN, 0, 0)
    body = ball(SCREW_BALL_R) + cyl_z(ADJ.d, 0, ADJ_L)
    body -= box(-0.6, 0.6, -ADJ.d, ADJ.d, ADJ_L - 2.0, ADJ_L + 1)
    nut = Pos(0, 0, BOSS[1]) * fasteners.hex_nut(ADJ.name)
    return up * _one(body, "adjusting screw"), up * nut


def rocker_angle(lift, length):
    """How far (radians) the rocker has turned when the cam has lifted the pushrod by `lift`: the
    angle at which the screw's ball is one pushrod length from the pushrod's bottom ball."""
    cy, cz = line_point(RB + RR + TOUCH + CUP_UP + lift)
    by, bz = BALL0

    def gap(phi):
        y = SHAFT[0] + by * math.cos(phi) + bz * math.sin(phi)
        z = SHAFT[1] - by * math.sin(phi) + bz * math.cos(phi)
        return math.hypot(y - cy, z - cz) - length
    lo, hi = -0.05, 0.6
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(mid) < 0 else (lo, mid)
    return (lo + hi) / 2


def pad_drop(phi, pad_bottom):
    """How far the lowest point of the rocker pad has come down at rocker angle phi."""
    zc = pad_bottom + PAD_R
    return zc - (-PAD_ARM * math.sin(phi) + zc * math.cos(phi))


# ----------------------------------------------------------------------------- valve
def valve(kind):
    """Valve with the face of its head at Z = 0 and the stem up the Z axis."""
    r_head, r_stem, length = E.VALVE_HEAD_D[kind] / 2, E.VALVE_STEM_D[kind] / 2, E.VALVE_LENGTH
    seat_h = SEAT_W * math.tan(math.radians(E.VALVE_SEAT_ANGLE[kind]))
    t1, t2, thick = TULIP
    z1 = MARGIN + seat_h
    body = cyl_z(2 * r_head, 0, MARGIN)
    body += Pos(0, 0, MARGIN + seat_h / 2) * Cone(r_head, r_head - SEAT_W, seat_h)
    body += Pos(0, 0, z1 + t1 / 2) * Cone(r_head - SEAT_W, r_stem + thick, t1)
    body += Pos(0, 0, z1 + t1 + t2 / 2) * Cone(r_stem + thick, r_stem, t2)
    body += cyl_z(2 * r_stem, z1 + t1 + t2 - 0.5, length)
    _one(body, "valve blank")
    for top, w in GROOVES:
        body -= cyl_z(2 * r_stem + 2, length - top - w, length - top) - cyl_z(2 * (r_stem - GROOVE_DEPTH), length - top - w - 1, length - top + 1)
    return _one(body, "valve")


def top_parts(kind):
    """What rides on the top of a valve, in the valve's frame (tip at Z = valve length): stem cap,
    spring cap and the two collets."""
    r_stem, tip = E.VALVE_STEM_D[kind] / 2, E.VALVE_LENGTH
    d, h, t = STEM_CAP
    parts = {"stem cap": cyl_z(d, tip + t - h, tip + t) - cyl_z(2 * r_stem + 0.05, tip + t - h - 1, tip)}
    c_top, c_h, w0, w1 = COLLET
    z1 = tip - c_top
    z0 = z1 - c_h
    cone = Pos(0, 0, (z0 + z1) / 2) * Cone(r_stem + w0, r_stem + w1, c_h)
    ring = cone - cyl_z(2 * r_stem + 0.04, z0 - 1, z1 + 1)
    for name, s in (("a", 1), ("b", -1)):
        parts[f"collet {name}"] = _one(ring & box(-20, 20, s * 0.5, s * 20, z0 - 1, z1 + 1), "collet")
    fd, ft, under = CAP_FLANGE
    pd, pdepth = CAP_PILOT
    zf = tip - under
    cap = cyl_z(fd, zf, zf + ft) + cyl_z(pd, zf - pdepth, z1)
    cap -= Pos(0, 0, (z0 + z1) / 2) * Cone(r_stem + w0 + 0.03, r_stem + w1 + 0.03, c_h) + cyl_z(2 * (r_stem + w0 + 0.03), zf - pdepth - 1, z0 + 0.01)
    parts["spring cap"] = _one(cap, "spring cap")
    return parts


# ----------------------------------------------------------------------------- assembly
def main(folder):
    parts = {}
    angle = CRANK_DEG % 720
    turn = Rot(-angle / 2, 0, 0)                              # the cam turns at half crank speed, the same way
    cam, (x1, x2, x3) = camshaft()
    parts["camshaft"] = Pos(0, CAM[0], CAM[1]) * turn * cam
    dd, dr, d0, d1 = E.CAM_DOWEL
    parts["cam dowel pin"] = Pos(0, CAM[0], CAM[1]) * turn * cyl_x(dd, d0, d1 - 0.05, 0, dr)
    for i, (x, w) in enumerate(zip(E.CAM_BEARING_X, E.CAM_BEARING_W), 1):
        shell = cyl_x(E.CAM_JOURNAL_D + 2 * BEARING_WALL - PRESS, x - w / 2, x + w / 2) - cyl_x(E.CAM_JOURNAL_D + RUN, x - w / 2 - 1, x + w / 2 + 1)
        parts[f"cam bearing {i}"] = Pos(0, CAM[0], CAM[1]) * shell
    front = E.CAM_BEARING_X[0] + E.CAM_BEARING_W[0] / 2
    parts["cam thrust plate"] = thrust_plate(front)
    tbolt = Rot(0, 90, 0) * fasteners.hex_bolt(THRUST_BOLT.name, THRUST_BOLT_L, threaded=False)      # head toward the front
    for k, s in enumerate((1, -1), 1):
        parts[f"thrust plate bolt {k}"] = Pos(front + 0.02 + THRUST_PLATE[2], CAM[0] + s * E.THRUST_PLATE_BOLT_PITCH / 2, CAM[1]) * tbolt

    # ---- followers and pushrods ------------------------------------------------------------
    lift = lifts(angle)
    guide, slide, bolt = follower_guide(), follower_slide(), guide_bolt()
    roller = cyl_x(ROLLER_D, -ROLLER_W / 2, ROLLER_W / 2)
    rod_l = math.hypot(SHAFT[0] + BALL0[0] - line_point(RB + RR + TOUCH + CUP_UP)[0],
                       SHAFT[1] + BALL0[1] - line_point(RB + RR + TOUCH + CUP_UP)[1])
    rod = pushrod(rod_l)
    gy = E.FOLLOWER_Y - (DECK - E.z(GUIDE_BOLT_Z)) * math.tan(LEAN)          # follower line at the guide bolts
    wall_y = gy - E.FOLLOWER_BORE / 2 / COS
    phis = []
    for i, fx in enumerate(E.FOLLOWER_X):
        n = i + 1
        placed = on_line(fx, guide) - cyl_y(DOG[0] + 0.4, wall_y - 1, wall_y + 5, fx, E.z(GUIDE_BOLT_Z))
        parts[f"follower guide {n}"] = _one(placed, "guide with its bolt hole")
        c = RB + RR + TOUCH + lift[i]
        parts[f"follower roller {n}"] = on_line(fx, Pos(0, 0, c) * roller)
        parts[f"follower slide {n}"] = on_line(fx, Pos(0, 0, c) * slide)
        head_y = GUIDE_BOSS_Y - 1.5
        parts[f"guide bolt {n}"] = Pos(fx, head_y, E.z(GUIDE_BOLT_Z)) * bolt
        parts[f"guide bolt washer {n}"] = cyl_y(12.0, head_y, GUIDE_BOSS_Y, fx, E.z(GUIDE_BOLT_Z)) - cyl_y(GUIDE_BOLT.clearance("close"), head_y - 1, GUIDE_BOSS_Y + 1, fx, E.z(GUIDE_BOLT_Z))
        phi = rocker_angle(lift[i], rod_l)
        phis.append(phi)
        cy, cz = line_point(c + CUP_UP)
        by, bz = BALL0
        ty = SHAFT[0] + by * math.cos(phi) + bz * math.sin(phi)
        tz = SHAFT[1] - by * math.sin(phi) + bz * math.cos(phi)
        tilt = math.degrees(math.atan2(ty - cy, tz - cz))
        parts[f"pushrod {n}"] = Pos(fx, cy, cz) * Rot(-tilt, 0, 0) * rod

    # ---- rocker shaft ------------------------------------------------------------------------
    at_shaft = Pos(0, SHAFT[0], SHAFT[1])
    pw, pa, p_down, p_up = PEDESTAL
    shaft = cyl_x(E.ROCKER_SHAFT_D, -SHAFT_HALF_L, SHAFT_HALF_L) - cyl_x(SHAFT_BORE, -SHAFT_HALF_L - 1, SHAFT_HALF_L + 1)
    shaft -= [cyl_z(PEDESTAL_FIX.clearance("close"), -20, 20, x) for x in E.PEDESTAL_X]
    parts["rocker shaft"] = at_shaft * _one(shaft, "rocker shaft")
    plug = features.cup_plug(SHAFT_BORE - 0.1, 6.0, 1.2)
    parts["rocker shaft plug 1"] = at_shaft * Pos(SHAFT_HALF_L - 6.5, 0, 0) * Rot(0, 90, 0) * plug
    parts["rocker shaft plug 2"] = at_shaft * Pos(-SHAFT_HALF_L + 6.5, 0, 0) * Rot(0, -90, 0) * plug
    ped = box(-pw / 2, pw / 2, -pa / 2, pa / 2, -p_down, p_up)
    ped = chamfer(ped.edges().filter_by(Axis.X).group_by(Axis.Z)[-1], 4.0)
    ped -= [cyl_x(E.ROCKER_SHAFT_D + RUN, -pw, pw), cyl_z(PEDESTAL_FIX.clearance("close"), -p_down - 1, p_up + 1)]
    ped = _one(ped, "pedestal")
    stud_top = p_up + hardware.metric(PEDESTAL_FIX.name).nut_m + 2.5
    stud = cyl_z(PEDESTAL_FIX.d, -p_down - STUD_IN_HEAD, stud_top)
    nut = Pos(0, 0, p_up) * fasteners.hex_nut(PEDESTAL_FIX.name)
    pbolt = Pos(0, 0, p_up) * fasteners.hex_flange_bolt(PEDESTAL_FIX.name, p_up + p_down + STUD_IN_HEAD, threaded=False)
    studs = bolts = 0
    for i, x in enumerate(E.PEDESTAL_X, 1):
        here = at_shaft * Pos(x, 0, 0)
        parts[f"rocker pedestal {i}"] = here * ped
        if i in (1, len(E.PEDESTAL_X)):                       # bolts in the end pedestals, studs and nuts in the other three [M]
            bolts += 1
            parts[f"pedestal bolt {bolts}"] = here * pbolt
        else:
            studs += 1
            parts[f"pedestal stud {studs}"] = here * stud
            parts[f"pedestal nut {studs}"] = here * nut

    # along the shaft, bay by bay (front to rear): washer, rocker, spring, rocker, washer (the catalogue's drawing shows this order)
    s_od, s_wire, s_pitch = SHAFT_SPRING
    hubs, washers = [], 0
    for bay in range(4):
        a, b = E.PEDESTAL_X[bay] - pw / 2, E.PEDESTAL_X[bay + 1] + pw / 2      # the bay runs from a back to b
        wt = WASHER_T[0] if bay in (0, 3) else WASHER_T[1]
        spacer_l = (a - b) - 2 * wt - 2 * HUB_L - 5 * GAP
        if spacer_l < 5:
            raise RuntimeError("the rockers no longer fit between the pedestals")
        x = a - GAP / 2
        for piece, length in (("washer", wt), ("hub", HUB_L), ("spacer", spacer_l), ("hub", HUB_L), ("washer", wt)):
            x0, x1 = x - length, x
            if piece == "washer":
                washers += 1
                parts[f"rocker washer {washers}"] = at_shaft * (cyl_x(WASHER_OD, x0, x1) - cyl_x(E.ROCKER_SHAFT_D + 0.3, x0 - 1, x1 + 1))
            elif piece == "spacer":
                if s_od - 2 * s_wire < E.ROCKER_SHAFT_D + 0.3:
                    raise RuntimeError("the rocker shaft spring no longer goes over the shaft")
                coil = features.coil_spring(s_od, s_wire, length - 0.04, max(3.0, round((length - s_wire) / s_pitch * 2) / 2))
                parts[f"rocker shaft spring {bay + 1}"] = at_shaft * Pos(x0 + 0.02, 0, 0) * Rot(0, 90, 0) * coil
            else:
                hubs.append((x0 + x1) / 2)
            x = x0 - GAP

    # ---- rockers and valves --------------------------------------------------------------------
    bush = cyl_x(BUSH_OD - PRESS, -HUB_L / 2, HUB_L / 2) - cyl_x(E.ROCKER_SHAFT_D + RUN, -HUB_L, HUB_L)
    seat_d, seat_id, seat_t = SEAT
    print(f"\npushrod {rod_l + BALL_R + 1.0:.1f} mm long over all; follower line leans {E.FOLLOWER_LEAN} degrees; "
          f"cam axis {E.CAMSHAFT_Y:.1f} across, {E.CAMSHAFT_Z:.1f} above the crank, {math.hypot(E.CAMSHAFT_Y, E.CAMSHAFT_Z):.1f} from it")
    print(f"crank angle {angle:.0f}:")
    for i, ((vx, kind), fx, hx) in enumerate(zip(E.VALVES, E.FOLLOWER_X, hubs)):
        n = i + 1
        word = "inlet" if kind == "in" else "exhaust"
        face0 = HF + E.VALVE_STANDDOWN[kind]                  # face of the valve head when shut
        tip0 = face0 + E.VALVE_LENGTH
        pad_bottom = tip0 + STEM_CAP[2] + E.VALVE_CLEARANCE - SHAFT[1]
        pad_dx, adj_dx = vx - hx, fx - hx
        turned = at_shaft * Pos(hx, 0, 0) * Rot(-math.degrees(phis[i]), 0, 0)
        parts[f"rocker {n}"] = turned * rocker(pad_dx, adj_dx, pad_bottom)
        parts[f"rocker bush {n}"] = turned * bush
        screw, lock = adjusting_screw(adj_dx)
        parts[f"adjusting screw {n}"] = turned * screw
        parts[f"adjusting nut {n}"] = turned * lock
        opened = max(0.0, pad_drop(phis[i], pad_bottom) - E.VALVE_CLEARANCE)
        at_valve = Pos(vx, E.VALVE_Y, face0 - opened)
        parts[f"{word} valve {n}"] = at_valve * valve(kind)
        for name, shape in top_parts(kind).items():
            head, _, tail = name.partition(" ")
            label = f"{name} {n}" if not tail or head != "collet" else f"collet {n} {tail}"
            parts[label] = at_valve * shape
        spring_top = tip0 - CAP_FLANGE[2] - opened
        spring_bottom = tip0 - CAP_FLANGE[2] - E.SPRING_FITTED_L
        parts[f"valve spring {n}"] = Pos(vx, E.VALVE_Y, spring_bottom) * features.coil_spring(SPRING_OD, SPRING_WIRE, spring_top - spring_bottom - 0.04, SPRING_TURNS)
        parts[f"spring seat {n}"] = Pos(vx, E.VALVE_Y, 0) * (cyl_z(seat_d, spring_bottom - seat_t, spring_bottom - 0.02) - cyl_z(seat_id, spring_bottom - seat_t - 1, spring_bottom + 1))
        floor = spring_bottom - seat_t
        sd, sh, s_up = SEAL
        parts[f"stem seal {n}"] = Pos(vx, E.VALVE_Y, 0) * (cyl_z(sd, floor + s_up, floor + s_up + sh) - cyl_z(E.VALVE_STEM_D[kind] + RUN, floor + s_up - 1, floor + s_up + sh + 1))
        print(f"  valve {n} ({word:7s} cyl {i // 2 + 1}): cam lift {lift[i]:5.2f}, rocker turned {math.degrees(phis[i]):5.2f} deg, valve open {opened:5.2f}")

    # ---- what the geometry gives at full lift, against the manual ------------------------------------
    for kind in ("in", "ex"):
        pb = HF + E.VALVE_STANDDOWN[kind] + E.VALVE_LENGTH + STEM_CAP[2] + E.VALVE_CLEARANCE - SHAFT[1]
        full = pad_drop(rocker_angle(E.CAM_LIFT[kind], rod_l), pb)
        print(f"full lift, {kind}: cam {E.CAM_LIFT[kind]}, rocker pad comes down {full:.2f} (manual's valve lift {E.VALVE_LIFT[kind]}), ratio {full / E.CAM_LIFT[kind]:.3f}")
    floor_h = HF + E.VALVE_STANDDOWN["in"] + E.VALVE_LENGTH - CAP_FLANGE[2] - E.SPRING_FITTED_L - seat_t - HF
    if abs(floor_h - E.SPRING_FLOOR_H) > 0.01:
        raise RuntimeError(f"the spring face comes out at {floor_h:.2f}, tdi300.SPRING_FLOOR_H says {E.SPRING_FLOOR_H}")
    print(f"spring face of the head {floor_h:.1f} above its bottom face; pedestal pads {PAD_Z - HF:.1f}; rocker shaft {E.ROCKER_SHAFT_H:.1f}")

    for name, shape in parts.items():
        export.save(name, shape, folder)

    steel = 7.85
    mass = lambda name: parts[name].volume / 1000 * steel
    print(f"\nmass check: camshaft {mass('camshaft') / 1000:.2f} kg (a seller lists 4.37 kg), exhaust valve {mass('exhaust valve 1'):.0f} g "
          f"(a seller lists 99 g), inlet valve {mass('inlet valve 2'):.0f} g, pushrod {mass('pushrod 1'):.0f} g, rocker {mass('rocker 1'):.0f} g")

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"camshaft": "#8d9399", "cam dowel pin": "#d5d8dc", "cam bearing": "#c8b98a", "cam thrust plate": "#b4b8bd", "thrust plate bolt": "#c9a44a",
              "follower guide": "#6f757c", "follower slide": "#c8a24a", "follower roller": "#4a4d52", "guide bolt": "#c9a44a",
              "pushrod": "#aeb3b9", "rocker shaft": "#9aa0a6", "rocker shaft plug": "#c9a44a", "rocker pedestal": "#b9bcc0",
              "pedestal stud": "#55595e", "pedestal nut": "#c9ccd1", "pedestal bolt": "#c9ccd1", "rocker": "#5d6166", "rocker bush": "#c8a24a",
              "adjusting screw": "#d5d8dc", "adjusting nut": "#c9ccd1", "rocker shaft spring": "#33363a", "rocker washer": "#c9ccd1",
              "inlet valve": "#a7acb2", "exhaust valve": "#6b5a4e", "valve spring": "#33363a", "spring seat": "#8a8f95", "spring cap": "#7a7f85",
              "collet": "#d5d8dc", "stem cap": "#e2e4e7", "stem seal": "#2f3134"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "valve gear.fsass").write_text(json.dumps({"name": "300Tdi valve gear v4", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    print("\nagainst block v8:")
    problems += fits.between(folder, BLOCK)
    print("\nagainst the crank train:")
    problems += fits.between(folder, CRANK_TRAIN)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
