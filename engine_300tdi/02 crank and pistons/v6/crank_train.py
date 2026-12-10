"""300Tdi engine, section 2, version 6: crankshaft, bearings, connecting rods, pistons, flywheel and crank pulley.

    python "engine_300tdi/02 crank and pistons/v6/crank_train.py"

What changed from v5: only the crank pulley's front (the exterior pass), from the owner's photos of
his own engine with the fan off. Every other part is v5's, and so are the pulley's bore, keyway,
hub, back, rim diameter and ribs.
    front   a thin lip round a wide dish: a steep, slightly coned wall down to a flat floor with a
            step in it, and the hub standing 4 mm out of the floor with the bolt and its washer
            on it (v5: a 12 mm rim round a straight-sided well 49 mm deep, the hub standing in
            it like a post; the line of the rubber, which the photos do not show, is gone).

What changed in v5 (still in): only the crank pulley's rim, for the ancillary belt (ancillaries v1).
    size    164 mm across the ribs (tdi300.CRANK_PULLEY_OD: ERR2220 as IJS 17-1227), not 175.
    ribs    seven, for the 7PK1580 belt ERR5911 (v4 had eight), and at the front of the rim, with
            the plain damper ring behind them: the water pump's long bolts fix how far forward
            its pulley sits, and the belt has to run straight from there to here.

What changed in v4 (still in): the front main journal ends at the front face of the block. v1 to v3 let it
run 3.5 mm further (the journal was drawn the same length each side of its bearing), into where
the oil pump's cover plate sits; the 45 mm step that carries the oil pump rotor and the timing
gear now starts at the block face (section 6).

What changed in v3 (still in): one part added, the mud flinger ERR2100 the parts ledger showed missing: a
pressed steel cup on the pulley hub, just behind the pulley, its skirt reaching back over the boss
of the front cover that holds the dust seal. Sellers' photos show the part (a dished ring); that
it sits behind the pulley and every size are estimates (the catalogue draws it in front).

What changed in v2 (still in): only the crank pulley, to suit the timing case in front of it (section 5).
    hub     76 mm across, the owner's own measurement of his old pulley (v1 had 60 from a photo).
            The front cover's dust seal runs on it.
    rim     38 mm further forward. v1 had the rim reaching back over the crank nose to X = 273,
            which is where the timing gear housing and its cover are. The belt rim now starts
            3 mm in front of the cover and the pulley bolt sits in a deep recess, as it does in
            the photo of the cover with the pulley on (LandyZone 285234, attachment 92518).

Everything is in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. The parts are
shown with cylinders 1 and 4 at top centre (CRANK_DEG turns the whole train). The generator ends
by checking the parts against each other and against the sections round them.

Where the numbers come from ([M] manual, [C] maker's catalogue, [P] scaled from photos, [S] seller,
[U] the owner's measurement, [E] estimate; shared ones are in tdi300.py with the same marks):
    manual      bore, stroke, journal diameters, rod length, piston diameter, pin diameter, clearances
    catalogue   compression height 55.4 (Nural 87-521800-20), rear flange 98.4, shell width 24.53
    photos      crankshaft: a new genuine ERR2112 seen side-on (pioneerauto.com.sg) for the order
                and thickness of webs, journals, flange and nose; the rear end from the owner's
                photos (bolt circle, dowel, boss, bush)
                rods: big-end bolt spacing from the underside photo of a rebuilt engine; shape from
                seller photos (Rovers North LR007414, Hobson ERR2418)
                pistons: bowl size and offset from pistons seen in the block (LandyZone 285234);
                skirt shape from a Nural piston photo (John Craddock)
                flywheel: Bearmach / Britpart ERR719 photos, scaled by the flywheel bolt circle
                pulley: seller photos scaled by the 38 mm bore
    owner       crank nose 38 mm, 6 mm keys, pulley hub 48 long
Still estimates, to be replaced by measurements: every ring width and groove height, piston length
and inside shape, shell and thrust washer thicknesses, the rod's beam section and small-end width,
counterweight radius and angle (one shape is used for all eight webs), flywheel thickness and
recess depth, where the pulley rim sits along the nose and how wide it is, the spigot bush.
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
from partlib import export, fasteners, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

OTHERS = [("block v13", ENGINE / "01 block" / "v13"), ("valve gear v4", ENGINE / "03 valve gear" / "v4"), ("head v6", ENGINE / "04 head" / "v6"),
          ("timing case v5", ENGINE / "05 timing case" / "v5"), ("oil system v3", ENGINE / "06 oil system" / "v3"),
          ("cooling v2", ENGINE / "07 cooling" / "v2"), ("ancillaries v2", ENGINE / "10 ancillaries" / "v2")]

# ----------------------------- PARAMETERS (mm) -----------------------------
CRANK_DEG = 0.0             # crank angle shown: 0 = cylinders 1 and 4 at top centre
# crankshaft
CENTRE_JOURNAL_L = 30.72    # [E] centre main between cheeks: the 26 mm block web plus two thrust washers and end float
REAR_WEB_FACE_X = -212.0    # [P] rear face of the last web; the rear main journal runs from here to the flange
FLANGE_FRONT_X = E.BLOCK_REAR_X - 1.0   # [P] front face of the rear flange, just behind the block's rear face
WEB_MAIN_R = 40.0           # [P] web radius round a main journal
WEB_PIN_R = 38.0            # [P] web radius round a crankpin
CW_R = 76.0                 # [P] counterweight radius, +/- 6 (must pass under the piston skirts at 88)
CW_HALF_ANGLE = 50.0        # [E] half width of each counterweight, set with the radii so the crank weighs about what a seller quotes
OIL_HOLE_D = 6.0            # [P] oil hole in every journal (seen in the photo; the drillings between them are not modelled)
KEY_L = 22.0                # [E] length of each nose key
KEY_X = (265.0, 308.0)      # [E] where the two keys start: one under the timing gear, one under the pulley
KEY_DEPTH = 3.5             # [E] key seat depth in the nose
FLYWHEEL_BOLT = hardware.metric("M12")   # [P] thread judged from the holes in the flange (manual: 146 Nm, no size)
FLYWHEEL_BOLT_L = 30.0      # [E]
FLYWHEEL_TAP = 22.0         # [E] depth of the tapped holes in the flange
DOWEL_D = 8.0               # [P] flywheel dowel
DOWEL_R = 34.0              # [P] its distance from the crank axis
BOSS_L = 8.0                # [E] how far the centre boss stands out of the flange
BUSH_OD = 31.7              # [P] spigot bush outside diameter, +/- 3
BUSH_ID = 26.5              # [P] spigot bush bore, +/- 3
BUSH_L = 20.0               # [E]
# bearings
MAIN_SHELL_T = 2.04         # [E] main shell wall: half of housing bore minus journal, less the running clearance
THRUST_T = 2.26             # [E] thrust washer thickness (drawn with 0.05 each side)
THRUST_OD = 84.0            # [E]
BIG_END_SHELL_T = 1.77      # [E] big-end shell wall
BIG_END_SHELL_W = 24.0      # [E] big-end shell width
# connecting rod
BIG_END_W = E.CRANKPIN_L - 0.3   # [M] width across the big end: pin length less the end float (0.15 to 0.35)
BIG_END_OD = 77.0           # [P] outside of the big-end eye
ROD_BOLT = hardware.metric("M10")   # [E] big-end bolts with nuts (manual: nuts, 59 Nm)
ROD_BOLT_L = 55.0           # [E]
ROD_BOSS_Y = 8.5            # [E] half width of each bolt boss
ROD_SEAT_UP = 22.0          # [E] bolt head seat above the split
ROD_SEAT_DOWN = 20.0        # [E] nut seat below the split
SMALL_END_OD = 46.0         # [P]
SMALL_END_W = BIG_END_W     # [P] the photos show both ends the same width
BUSH_WALL = 1.5             # [E] small-end bush wall
BEAM_T = 20.0               # [E] thickness of the rod beam
BEAM_W = (34.0, 26.0)       # [P] beam width at the big end and at the small end
BEAM_POCKET = 7.0           # [E] depth of the pocket in each side of the beam (leaves a 6 mm web)
BEAM_FLANGE = 5.0           # [E] width of the beam's flanges
# piston
CROWN_T = 31.4              # [E] crown thickness down to the inside
LAND_D = 89.8               # [E] diameter of the ring lands
RINGS = ((12.0, 3.0), (17.0, 2.0), (25.0, 3.0))   # [E] top of each groove below the crown, groove height; types are [M]: barrel-faced, taper-faced, oil control
RING_RADIAL = 3.8           # [E] ring radial thickness
GROOVE_D = 82.0             # [E] groove bottom diameter
SKIRT_ID = 78.0             # [E] inside diameter of the skirt
PIN_BOSS_D = 46.0           # [E]
PIN_BOSS_GAP = 35.0         # [E] clear width between the two pin bosses (the rod's small end goes here)
PIN_L = 78.0                # [P] gudgeon pin length (about 2.6 times its diameter in a seller's photo)
PIN_BORE = 13.0             # [P] hole through the pin
PIN_FLAT_X = 42.5           # [P] the skirt is cut flat at each end of the pin, this far from the piston centre
CIRCLIP_WIRE = 1.6          # [E]
BOWL_CORNER = 6.0           # [E] slope round the bottom of the bowl
BOWL_PIP = (18.0, 6.0, 5.0)  # [P] the pip in the middle of the bowl: base diameter, top diameter, height (a flat-topped cone in the photo)
# flywheel
FLYWHEEL_WEB = 16.0         # [E] thickness at the bolt circle (the recess is the rest)
FRICTION_OD = 250.0         # [P] a step shows at about 245 on the clutch face
RING_GEAR_W = 14.0          # [E]
RING_SEAT_D = 332.0         # [E] shoulder the ring gear is shrunk onto
COVER_BOLT = hardware.metric("M8")       # [S] clutch cover bolts, M8 x 20 from the factory
CLUTCH_DOWEL = (8.0, 14.0)  # [E] diameter and length of the three cover dowels
# crank pulley
PULLEY_HUB_D = E.CRANK_PULLEY_HUB_D   # [U] hub sleeve: 76 across on the owner's old pulley
PULLEY_RIM_W = 62.0         # [P] rim width front to back, +/- 10
PULLEY_RIM_BACK = -38.0     # [E] the rim's front edge sits this far behind the front of the hub (negative: ahead of it), so its back clears the timing cover
PULLEY_DAMPER_W = 28.0      # [P] plain front part of the rim (the damper ring)
PULLEY_RIM_ID = 140.0       # [E] inside of the rim at the back, behind the web
PULLEY_DISH = (75.0, 68.5, 4.0, 57.0, 2.0)   # [P] the dish in the front: radius at its mouth, at the foot of its wall, how far the hub stands out of its floor, radius of the step in the floor, the step's height
PULLEY_WEB = (322.0, 334.0)  # [E] X range of the web between hub and rim
RIBS = 7                    # [C] poly-V ribs (PK section, 3.56 pitch): the belt is a 7PK1580
RIB_PITCH = 3.56
RIB_DEPTH = 2.3
PULLER_PCD = 46.5           # [P] four small holes in the hub face
WASHER = (50.0, 6.0)        # [E] pulley bolt washer: diameter, thickness
FLINGER = (114.0, 1.2, 319.6, 315.0, 2.0)   # [E] mud flinger ERR2100: outside diameter, sheet thickness, back face of its disc, where its skirt ends (the front cover's boss ends at 318, its ribs at 314.5), length of the lip on the hub
# drawing allowances: a fit closer than the STL tolerance would show as a false clash
RUN = 0.06                  # diametral clearance drawn on plain running fits (real ones are 0.003 to 0.08)
PRESS = 0.2                 # diametral clearance drawn where a part is really pressed or sprung into a bore
THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
R = E.STROKE / 2
ROD_L = E.ROD_LENGTH
XF = E.CRANK_FLANGE_END_X           # the flywheel seats here
BIG_END_BORE = E.CRANKPIN + RUN + 2 * BIG_END_SHELL_T
SMALL_END_BORE = E.GUDGEON_PIN_D + RUN + 2 * BUSH_WALL
PIN_BORE_D = E.GUDGEON_PIN_D + RUN
ROD_BOLT_Y = E.ROD_BOLT_PITCH / 2
CROWN = E.PISTON_COMP_H             # piston-local heights are from the pin centre
SKIRT_BOTTOM = CROWN - E.PISTON_LENGTH


def _one(body, what):
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError(f"{what}: not one valid solid ({len(body.solids())} solids)")
    return body


def on_face(sketch, x0, length):
    """Push a sketch drawn as (engine Y, engine Z) along +X from x0."""
    plane = Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return extrude(plane * sketch, amount=length, dir=(1, 0, 0))


def ring_points(n, radius, start_deg=0.0):
    return [(radius * math.sin(math.radians(start_deg + 360.0 * k / n)),
             radius * math.cos(math.radians(start_deg + 360.0 * k / n))) for k in range(n)]


# ----------------------------------------------------------------------------- crankshaft
def journal_ends():
    """(front, rear) X of every main journal and every crankpin, between the cheeks."""
    mains = []
    for i, x in enumerate(E.MAIN_X):
        half = (CENTRE_JOURNAL_L if i == 2 else E.MAIN_JOURNAL_L) / 2
        mains.append((x + half, x - half))
    mains[0] = (min(mains[0][0], E.BLOCK_FRONT_X), mains[0][1])      # the front journal stops at the block face: the oil pump is in front of it
    mains[4] = (REAR_WEB_FACE_X, FLANGE_FRONT_X)
    pins = [(x + E.CRANKPIN_L / 2, x - E.CRANKPIN_L / 2) for x in E.CYL_X]
    return mains, pins


def web_outline():
    """One crank web seen along the crank, for a pin standing straight up: main boss, pin boss,
    the neck between them and the counterweight opposite the pin."""
    beta = math.asin((WEB_MAIN_R - WEB_PIN_R) / R)
    cb, sb = math.cos(beta), math.sin(beta)
    neck = Polygon((WEB_MAIN_R * cb, WEB_MAIN_R * sb), (WEB_PIN_R * cb, R + WEB_PIN_R * sb),
                   (-WEB_PIN_R * cb, R + WEB_PIN_R * sb), (-WEB_MAIN_R * cb, WEB_MAIN_R * sb), align=None)
    h = math.radians(CW_HALF_ANGLE)
    wedge = Polygon((0, 0), (300 * math.sin(h), -300 * math.cos(h)), (-300 * math.sin(h), -300 * math.cos(h)), align=None)
    return Circle(WEB_MAIN_R) + Pos(0, R) * Circle(WEB_PIN_R) + neck + (Circle(CW_R) & wedge)


def crankshaft():
    """Built about the X axis with the pins of cylinders 1 and 4 straight up; placed by main()."""
    mains, pins = journal_ends()
    up = [1, -1, -1, 1]                                   # pins 1 and 4 up, 2 and 3 down
    lap = 1.0                                             # journals run this far into the webs so the pieces fuse
    body = cyl_x(E.MAIN_JOURNAL, mains[0][1] - lap, mains[0][0])
    outline = web_outline()
    for i in range(4):
        sign = up[i]
        sk = outline if sign > 0 else Rot(0, 0, 180) * outline
        body += on_face(sk, pins[i][0], mains[i][1] - pins[i][0])                       # web in front of pin i
        body += cyl_x(E.CRANKPIN, pins[i][1] - lap, pins[i][0] + lap, 0, sign * R)      # the pin
        body += on_face(sk, mains[i + 1][0], pins[i][1] - mains[i + 1][0])              # web behind it
        body += cyl_x(E.MAIN_JOURNAL, mains[i + 1][1] - lap, mains[i + 1][0] + lap)     # next main
        _one(body, f"crank throw {i + 1}")
    # front: timing gear seat, nose, keys, pulley bolt hole
    body += cyl_x(E.CRANK_SEAT_D, mains[0][0] - lap, E.CRANK_SEAT_END_X)
    body += cyl_x(E.CRANK_NOSE, E.CRANK_SEAT_END_X - lap, E.CRANK_FRONT_X)
    # rear: flange, centre boss
    body += cyl_x(E.CRANK_FLANGE_D, XF, FLANGE_FRONT_X)
    body += cyl_x(E.FLYWHEEL_BORE, XF - BOSS_L, XF + lap)
    _one(body, "crank ends")
    volume = body.volume
    nose_r = E.CRANK_NOSE / 2
    cuts = [box(kx, kx + KEY_L, -E.CRANK_KEY_W / 2, E.CRANK_KEY_W / 2, nose_r - KEY_DEPTH, nose_r + 5) for kx in KEY_X]
    bolt = hardware.metric(E.PULLEY_BOLT[0])
    cuts.append(cyl_x(bolt.d + THREAD_DRAW, E.CRANK_FRONT_X - E.PULLEY_BOLT[1] - 3, E.CRANK_FRONT_X + 1))
    cuts.append(cyl_x(BUSH_OD + PRESS, XF - BOSS_L - 1, XF - BOSS_L + BUSH_L + 2))
    cuts += [cyl_x(FLYWHEEL_BOLT.d + THREAD_DRAW, XF - 1, XF + FLYWHEEL_TAP, y, z)
             for y, z in ring_points(8, E.FLYWHEEL_BOLT_PCD / 2, 22.5)]
    cuts.append(cyl_x(DOWEL_D + 0.05, XF - 1, XF + 10, 0, DOWEL_R))
    mr, pr = E.MAIN_JOURNAL / 2, E.CRANKPIN / 2
    cuts += [cyl_z(OIL_HOLE_D, mr - 18, mr + 1, x) for x in E.MAIN_X]
    for i, x in enumerate(E.CYL_X):
        z0, z1 = up[i] * (R + pr - 18), up[i] * (R + pr + 1)
        cuts.append(cyl_z(OIL_HOLE_D, min(z0, z1), max(z0, z1), x))
    body -= cuts
    if volume - body.volume < 1000:
        raise RuntimeError("crank holes did not cut")
    return _one(body, "crankshaft")


def half_ring(od, bore, x0, x1, upper):
    ring = cyl_x(od, x0, x1) - cyl_x(bore, x0 - 1, x1 + 1)
    keep = box(x0 - 2, x1 + 2, -od, od, 0, od) if upper else box(x0 - 2, x1 + 2, -od, od, -od, 0)
    return _one(ring & keep, "half ring")


# ----------------------------------------------------------------------------- connecting rod
def rod_body():
    """Rod and cap as one piece: big end at the origin, small end at +Z, crank axis along X."""
    hw, hs = BIG_END_W / 2, SMALL_END_W / 2
    body = cyl_x(BIG_END_OD, -hw, hw)
    body += cyl_x(SMALL_END_OD, -hs, hs, 0, ROD_L)
    for s in (-1, 1):
        body += box(-hw, hw, s * (ROD_BOLT_Y - ROD_BOSS_Y), s * (ROD_BOLT_Y + ROD_BOSS_Y), -ROD_SEAT_DOWN, ROD_SEAT_UP)
    w0, w1 = BEAM_W[0] / 2, BEAM_W[1] / 2
    z0, z1 = 28.0, ROD_L - SMALL_END_OD / 2 + 4
    plane = Plane(origin=(-BEAM_T / 2, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    beam = Polygon((-w0, z0), (w0, z0), (w1, z1), (-w1, z1), align=None)
    shoulder = Polygon((-ROD_BOLT_Y + ROD_BOSS_Y, ROD_SEAT_UP - 4), (ROD_BOLT_Y - ROD_BOSS_Y, ROD_SEAT_UP - 4), (w0, z0 + 16), (-w0, z0 + 16), align=None)
    body += extrude(plane * (beam + shoulder), amount=BEAM_T, dir=(1, 0, 0))
    _one(body, "rod blank")
    cuts = [cyl_x(BIG_END_BORE, -hw - 1, hw + 1), cyl_x(SMALL_END_BORE, -hs - 1, hs + 1, 0, ROD_L)]
    for s in (-1, 1):
        cuts.append(cyl_z(ROD_BOLT.clearance("close"), -ROD_SEAT_DOWN - 1, ROD_SEAT_UP + 1, 0, s * ROD_BOLT_Y))
        cuts.append(cyl_z(ROD_BOLT.hex_ac + 3, ROD_SEAT_UP, ROD_SEAT_UP + 30, 0, s * ROD_BOLT_Y))     # room for the bolt head beside the beam
        cuts.append(cyl_z(ROD_BOLT.hex_ac + 3, -ROD_SEAT_DOWN - 30, -ROD_SEAT_DOWN, 0, s * ROD_BOLT_Y))   # flat seat for the nut on the cap
    f = BEAM_FLANGE
    pz0, pz1 = z0 + 22, z1 - 12
    wa = w0 + (w1 - w0) * (pz0 - z0) / (z1 - z0) - f
    wb = w0 + (w1 - w0) * (pz1 - z0) / (z1 - z0) - f
    pocket = Polygon((-wa, pz0), (wa, pz0), (wb, pz1), (-wb, pz1), align=None)
    for s in (-1, 1):
        px = s * (BEAM_T / 2 - BEAM_POCKET) if s > 0 else -BEAM_T / 2 - 1
        cuts.append(extrude(Plane(origin=(px, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * pocket, amount=BEAM_POCKET + 1, dir=(1, 0, 0)))
    volume = body.volume
    body -= cuts
    if volume - body.volume < 1000:
        raise RuntimeError("rod cuts did not cut")
    return _one(body, "rod")


def rod_parts():
    """Everything that moves with one rod, in the rod's own frame: {name: shape}."""
    whole = rod_body()
    big = BIG_END_OD + 60
    parts = {"con rod": _one(whole & box(-50, 50, -big, big, 0, ROD_L + 60), "rod half"),
             "con rod cap": _one(whole & box(-50, 50, -big, big, -big, 0), "cap half")}
    bolt = fasteners.hex_bolt(ROD_BOLT.name, ROD_BOLT_L, threaded=False)
    nut = fasteners.hex_nut(ROD_BOLT.name)
    for k, s in enumerate((1, -1), 1):
        parts[f"big-end bolt {k}"] = Pos(0, s * ROD_BOLT_Y, ROD_SEAT_UP) * bolt
        parts[f"big-end nut {k}"] = Pos(0, s * ROD_BOLT_Y, -ROD_SEAT_DOWN) * Rot(180, 0, 0) * nut
    hw = BIG_END_SHELL_W / 2
    for name, upper in (("big-end shell upper", True), ("big-end shell lower", False)):
        parts[name] = half_ring(BIG_END_BORE - PRESS, E.CRANKPIN + RUN, -hw, hw, upper)
    hs = SMALL_END_W / 2
    parts["small-end bush"] = Pos(0, 0, ROD_L) * (cyl_x(SMALL_END_BORE - PRESS, -hs, hs) - cyl_x(PIN_BORE_D, -hs - 1, hs + 1))
    return parts


# ----------------------------------------------------------------------------- piston
def piston():
    """Piston with its pin axis along X through the origin; the crown is at Z = +compression height."""
    top, bottom = CROWN, SKIRT_BOTTOM
    under = top - CROWN_T
    body = cyl_z(E.PISTON_D, bottom, top)
    last_groove = top - RINGS[-1][0] - RINGS[-1][1]
    body -= cyl_z(E.PISTON_D + 2, last_groove - 3, top + 1) - cyl_z(LAND_D, last_groove - 4, top + 2)      # ring lands are smaller than the skirt
    body -= [cyl_z(E.PISTON_D + 2, top - d - h, top - d) - cyl_z(GROOVE_D, top - d - h - 1, top - d + 1) for d, h in RINGS]
    body -= cyl_z(SKIRT_ID, bottom - 1, under)
    _one(body, "piston shell")
    inside = cyl_z(E.PISTON_D - 0.4, bottom, top)
    for s in (-1, 1):
        x0, x1 = sorted((s * PIN_BOSS_GAP / 2, s * 46.0))
        boss = cyl_x(PIN_BOSS_D, x0, x1) + box(x0, x1, -PIN_BOSS_D / 2 + 2, PIN_BOSS_D / 2 - 2, 0, under + 1)
        body += boss & inside
    _one(body, "piston bosses")
    cuts = [cyl_x(PIN_BORE_D, -50, 50)]
    for s in (-1, 1):
        x0, x1 = sorted((s * PIN_FLAT_X, s * 50.0))
        cuts.append(box(x0, x1, -50, 50, bottom - 1, PIN_BOSS_D / 2 - 3))                     # flat at each end of the pin
        g0, g1 = sorted((s * (PIN_L / 2 + 0.2), s * (PIN_L / 2 + 0.2 + CIRCLIP_WIRE + 0.1)))
        cuts.append(cyl_x(PIN_BORE_D + 2 * CIRCLIP_WIRE * 0.75, g0, g1))                       # circlip groove
    floor = top - E.BOWL_DEPTH
    r = E.BOWL_D / 2
    bowl = cyl_z(2 * r, floor + BOWL_CORNER - 0.01, top + 1) + Pos(0, 0, floor + BOWL_CORNER / 2) * Cone(r - BOWL_CORNER, r, BOWL_CORNER)
    bowl -= Pos(0, 0, floor + BOWL_PIP[2] / 2 - 0.01) * Cone(BOWL_PIP[0] / 2, BOWL_PIP[1] / 2, BOWL_PIP[2] + 0.02)    # the pip left standing in the middle
    cuts.append(Pos(0, E.BOWL_OFFSET_Y, 0) * bowl)
    volume = body.volume
    body -= cuts
    if volume - body.volume < 1000:
        raise RuntimeError("piston cuts did not cut")
    return _one(body, "piston")


def piston_parts():
    """Piston, pin, circlips and rings in the piston's own frame: {name: shape}."""
    parts = {"piston": piston()}
    parts["gudgeon pin"] = cyl_x(E.GUDGEON_PIN_D, -PIN_L / 2, PIN_L / 2) - cyl_x(PIN_BORE, -PIN_L / 2 - 1, PIN_L / 2 + 1)
    clip_od = PIN_BORE_D + 2 * CIRCLIP_WIRE * 0.75 - 0.1
    for k, s in enumerate((1, -1), 1):
        x0, x1 = sorted((s * (PIN_L / 2 + 0.25), s * (PIN_L / 2 + 0.25 + CIRCLIP_WIRE)))
        clip = cyl_x(clip_od, x0, x1) - cyl_x(clip_od - 2 * CIRCLIP_WIRE, x0 - 1, x1 + 1)
        parts[f"circlip {k}"] = clip - box(x0 - 1, x1 + 1, -3, 3, -clip_od, 0)                 # open at the bottom
    od = E.BORE - PRESS
    for k, ((d, h), name) in enumerate(zip(RINGS, ("top ring", "second ring", "oil ring"))):
        z1, z0 = CROWN - d - 0.03, CROWN - d - h + 0.03
        ring = cyl_z(od, z0, z1) - cyl_z(od - 2 * RING_RADIAL, z0 - 1, z1 + 1) - box(-0.25, 0.25, 0, 60, z0 - 1, z1 + 1)
        parts[name] = Rot(0, 0, 120 * k) * ring                                               # gaps spaced round the piston
    return parts


# ----------------------------------------------------------------------------- flywheel
def flywheel():
    t, web = E.FLYWHEEL_T, FLYWHEEL_WEB
    face = XF - t                                             # clutch face
    body = cyl_x(E.FLYWHEEL_D, face, XF)
    cuts = [cyl_x(E.FLYWHEEL_RECESS_D, face - 1, XF - web),
            cyl_x(E.FLYWHEEL_D + 2, face - 1, face + 1) - cyl_x(FRICTION_OD, face - 2, face + 2),          # cover face 1 mm below the friction face
            cyl_x(E.FLYWHEEL_D + 2, XF - RING_GEAR_W, XF + 1) - cyl_x(RING_SEAT_D, XF - RING_GEAR_W - 1, XF + 2),   # ring gear shoulder
            cyl_x(E.FLYWHEEL_BORE + 0.1, face - 1, XF + 1),
            cyl_x(DOWEL_D + 0.05, face - 1, XF + 1, 0, DOWEL_R)]
    cuts += [cyl_x(FLYWHEEL_BOLT.clearance("close"), face - 1, XF + 1, y, z) for y, z in ring_points(8, E.FLYWHEEL_BOLT_PCD / 2, 22.5)]
    cover = face + 1
    cuts += [cyl_x(COVER_BOLT.d + THREAD_DRAW, cover - 1, cover + 14, y, z) for y, z in ring_points(6, E.CLUTCH_COVER_PCD / 2, 0)]
    cuts += [cyl_x(CLUTCH_DOWEL[0] + 0.05, cover - 1, cover + CLUTCH_DOWEL[1] / 2, y, z) for y, z in ring_points(3, E.CLUTCH_COVER_PCD / 2, 30)]
    body -= cuts
    return _one(body, "flywheel")


# ----------------------------------------------------------------------------- crank pulley
def crank_pulley():
    front = E.CRANK_FRONT_X
    hub_back = front - E.PULLEY_HUB_L
    rim_front = front - PULLEY_RIM_BACK
    rim_back = rim_front - PULLEY_RIM_W
    ro = E.CRANK_PULLEY_OD / 2
    ribs_back = E.AUX_BELT_X0                                 # the ribs at the rim's front, the damper ring behind them
    damper_r = ro - 1.0
    web_back = PULLEY_WEB[0]
    mouth, foot_r, proud, step_r, step_h = PULLEY_DISH
    floor = front - proud                                     # the dish's floor; the hub stands out of it
    prof = [(rim_back, PULLEY_RIM_ID / 2), (rim_back, damper_r - 1.0), (rim_back + 1.0, damper_r), (ribs_back - 3.0, damper_r),
            (ribs_back - 3.0, ro - RIB_DEPTH - 1.0), (ribs_back, ro - RIB_DEPTH - 1.0), (ribs_back, ro)]
    for k in range(RIBS):                                     # V grooves, cut from the rib tops
        x = ribs_back + k * RIB_PITCH
        prof += [(x, ro), (x + RIB_PITCH / 2, ro - RIB_DEPTH), (x + RIB_PITCH, ro)]
    prof += [(rim_front - 1.0, ro), (rim_front, ro - 1.0)]
    # the front: a thin lip, the dish's steep wall, its floor with a step, in to the hub
    prof += [(rim_front, mouth + 1.0), (rim_front - 1.0, mouth), (floor + step_h + 3.0, foot_r), (floor + step_h + 0.9, foot_r - 1.1), (floor + step_h, foot_r - 3.0),
             (floor + step_h, step_r), (floor, step_r - 1.5), (floor, PULLEY_HUB_D / 2 - 1.0), (web_back, PULLEY_HUB_D / 2 - 1.0), (web_back, PULLEY_RIM_ID / 2)]
    clean = [prof[0]] + [p for a, p in zip(prof, prof[1:]) if math.dist(a, p) > 1e-6]
    rim = revolve(Plane.XY * Polygon(*clean, align=None), Axis.X)
    body = cyl_x(PULLEY_HUB_D, hub_back, front) + rim
    _one(body, "pulley blank")
    nose_r = E.CRANK_NOSE / 2
    cuts = [cyl_x(E.CRANK_NOSE + RUN, hub_back - 1, front + 1),
            box(hub_back - 1, front + 1, -E.CRANK_KEY_W / 2 - 0.05, E.CRANK_KEY_W / 2 + 0.05, 0, nose_r + (E.CRANK_KEY_W - KEY_DEPTH) + 0.2)]
    cuts += [cyl_x(5.5, front - 12, front + 1, y, z) for y, z in ring_points(4, PULLER_PCD / 2, 45)]
    body -= cuts
    return _one(body, "crank pulley")


def mud_flinger():
    """Pressed cup on the pulley hub: a disc, a short lip gripping the hub, a skirt back toward the cover."""
    od, t, x0, x_skirt, lip = FLINGER
    r0, r1 = PULLEY_HUB_D / 2 + 0.05, od / 2
    prof = [(x0, r0), (x0 + lip, r0), (x0 + lip, r0 + t), (x0 + t, r0 + t), (x0 + t, r1), (x_skirt, r1), (x_skirt, r1 - t), (x0, r1 - t)]
    return _one(revolve(Plane.XY * Polygon(*prof, align=None), Axis.X), "mud flinger")


# ----------------------------------------------------------------------------- assembly
def main(folder):
    spin = Pos(0, 0, ZC) * Rot(-CRANK_DEG, 0, 0)              # parts that turn with the crank are built about the X axis
    parts = {"crankshaft": spin * crankshaft()}

    mains, _ = journal_ends()
    for i, x in enumerate(E.MAIN_X):
        hw = E.MAIN_SHELL_W / 2
        for name, upper in (("upper", True), ("lower", False)):
            parts[f"main shell {i + 1} {name}"] = Pos(0, 0, ZC) * half_ring(E.MAIN_HOUSING - PRESS, E.MAIN_JOURNAL + RUN, x - hw, x + hw, upper)
    web_half = 13.0                                           # half width of the block's centre main web (block v4 MAIN_W)
    for k, s in enumerate((1, -1), 1):
        x0, x1 = sorted((s * (web_half + 0.05), s * (web_half + 0.05 + THRUST_T)))
        parts[f"thrust washer {k}"] = Pos(0, 0, ZC) * half_ring(THRUST_OD, E.MAIN_HOUSING + 1.0, x0, x1, True)

    rod, pis = rod_parts(), piston_parts()
    for i, xc in enumerate(E.CYL_X):
        a = math.radians(CRANK_DEG + (0 if i in (0, 3) else 180))
        by, bz = R * math.sin(a), R * math.cos(a)             # big end, from the crank axis
        tilt = math.degrees(math.asin(by / ROD_L))
        pin_h = bz + math.sqrt(ROD_L ** 2 - by ** 2)
        at_rod = Pos(xc, by, ZC + bz) * Rot(tilt, 0, 0)
        at_pin = Pos(xc, 0, ZC + pin_h)
        for name, shape in rod.items():
            parts[f"{name} cyl {i + 1}"] = at_rod * shape
        for name, shape in pis.items():
            parts[f"{name} cyl {i + 1}"] = at_pin * shape
        print(f"cylinder {i + 1}: pin {pin_h:.1f} above the crank, crown {pin_h + CROWN - E.DECK_H:+.2f} from the block face")

    fw = flywheel()
    parts["flywheel"] = spin * fw
    module, teeth = E.RING_GEAR
    gear = Rot(0, 90, 0) * fasteners.spur_gear(module, teeth, RING_GEAR_W, bore=RING_SEAT_D + PRESS)
    parts["starter ring gear"] = spin * Pos(XF - RING_GEAR_W / 2, 0, 0) * gear
    fbolt = Rot(0, -90, 0) * fasteners.hex_bolt(FLYWHEEL_BOLT.name, FLYWHEEL_BOLT_L, threaded=False)       # head toward the rear
    for k, (y, z) in enumerate(ring_points(8, E.FLYWHEEL_BOLT_PCD / 2, 22.5), 1):
        parts[f"flywheel bolt {k}"] = spin * Pos(XF - FLYWHEEL_WEB, y, z) * fbolt
    parts["flywheel dowel"] = spin * cyl_x(DOWEL_D, XF - 8, XF + 8, 0, DOWEL_R)
    cover = XF - E.FLYWHEEL_T + 1
    for k, (y, z) in enumerate(ring_points(3, E.CLUTCH_COVER_PCD / 2, 30), 1):
        parts[f"clutch dowel {k}"] = spin * cyl_x(CLUTCH_DOWEL[0], cover - CLUTCH_DOWEL[1] / 2, cover + CLUTCH_DOWEL[1] / 2 - 0.05, y, z)
    parts["spigot bush"] = spin * (cyl_x(BUSH_OD, XF - BOSS_L, XF - BOSS_L + BUSH_L) - cyl_x(BUSH_ID, XF - BOSS_L - 1, XF - BOSS_L + BUSH_L + 1))

    parts["crank pulley"] = spin * crank_pulley()
    parts["mud flinger"] = spin * mud_flinger()
    front = E.CRANK_FRONT_X
    bolt = hardware.metric(E.PULLEY_BOLT[0])
    parts["pulley washer"] = spin * (cyl_x(WASHER[0], front, front + WASHER[1]) - cyl_x(bolt.clearance("close"), front - 1, front + WASHER[1] + 1))
    parts["pulley bolt"] = spin * Pos(front + WASHER[1], 0, 0) * Rot(0, 90, 0) * fasteners.hex_bolt(bolt.name, E.PULLEY_BOLT[1], threaded=False)
    nose_r = E.CRANK_NOSE / 2
    for k, kx in enumerate(KEY_X, 1):
        parts[f"crank key {k}"] = spin * box(kx + 0.05, kx + KEY_L - 0.05, -E.CRANK_KEY_W / 2 + 0.02, E.CRANK_KEY_W / 2 - 0.02,
                                             nose_r - KEY_DEPTH, nose_r - KEY_DEPTH + E.CRANK_KEY_W)

    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=0.02 if name in ("starter ring gear", "flywheel", "crankshaft") else 0.01)

    steel, iron, alloy = 7.85, 7.2, 2.75
    mass = lambda name, density: parts[name].volume / 1000 * density / 1000
    print(f"\nmass check: crankshaft {mass('crankshaft', steel):.1f} kg (a seller's crate says 25 net of a 28 kg crate), "
          f"flywheel with ring gear {mass('flywheel', iron) + mass('starter ring gear', steel):.1f} kg (sellers say 19 to 21), "
          f"piston {mass('piston cyl 1', alloy) * 1000:.0f} g bare, rod and cap {(mass('con rod cyl 1', steel) + mass('con rod cap cyl 1', steel)) * 1000:.0f} g")

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"crankshaft": "#8d9399", "main shell": "#c8b98a", "thrust washer": "#c8a24a", "con rod": "#6f757c", "con rod cap": "#7c838a",
              "big-end bolt": "#3a3d41", "big-end nut": "#3a3d41", "big-end shell": "#c8b98a", "small-end bush": "#c8a24a",
              "piston": "#b9bcc0", "gudgeon pin": "#d5d8dc", "circlip": "#2f3134", "top ring": "#55595e", "second ring": "#55595e",
              "oil ring": "#55595e", "flywheel": "#7a7f85", "starter ring gear": "#4a4d52", "flywheel bolt": "#8a5a3c",
              "flywheel dowel": "#d5d8dc", "clutch dowel": "#d5d8dc", "spigot bush": "#c8a24a", "crank pulley": "#1e2023",
              "pulley washer": "#c9ccd1", "pulley bolt": "#c9ccd1", "crank key": "#d5d8dc", "mud flinger": "#c9a44a"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "crank train.fsass").write_text(json.dumps({"name": "300Tdi crank train v6", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in OTHERS:
        if not other.is_dir():
            print(f"\nagainst {label}: not built yet")
            continue
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
