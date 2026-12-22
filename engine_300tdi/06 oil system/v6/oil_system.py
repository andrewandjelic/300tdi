"""300Tdi engine, section 6, version 6: the oil system.

    python "engine_300tdi/06 oil system/v6/oil_system.py"                everything, then the checks
    python "engine_300tdi/06 oil system/v6/oil_system.py" sump filter    only those groups, no checks (groups: pump, sump, pickup, drain, filter, jets, dipstick)
    python "engine_300tdi/06 oil system/v6/oil_system.py" check          only the assembly file and the checks

What changed from v5: the sump and the oil filter adaptor, redrawn from photos of the bare parts (reference/photos/bare parts).
The breather drain pipe's upper end is 5 further forward (X -45), clear of the vacuum pump's real flange (ancillaries v7).
Everything else is v5's.
    sump     LSB102610 / ERR4696, from seven photos with cameras fitted to its 22 holes and to the well's outline. A pressed pan:
             flange 550 x 264 in one plane, its four corners cut, its edge turned down 6 except along the rear, a raised sealing
             land from hole to hole; a tray 51 deep at the front and a short step of the same depth behind the well; the well
             168 deep, X -165 to 69 at its floor, 200 wide, with a three-cornered dip toward the drain plug; the slanting
             channel in the tray, 20 deeper, which runs under the pick-up pipe. The drain plug is in the well's REAR wall (v5:
             in its side), with a flanged head. The well is at the rear: the wider hole spacing at the housing end and the
             channel under the pick-up pipe both say so.
             Measured: outline, bends and depths, +/- 3 (the tray +/- 4). Guesses: sheet 2 thick, the land's 1.2 height,
             the inside boss for the plug.
    adaptor  ERR2317, from six photos (four of one new casting, two of another maker's) with cameras fitted to the four bolt
             holes: flange with hollows in its back, neck and dished ring for the filter with a stub, column and head with
             the thermostat's bore, square oil passage, a threaded port to the rear, a plain one to the front, four webs.
             The thermostat, its cap and the pressure switch point straight OUT from the engine (v5: thermostat and cap to the
             front). Cap (ERR2241), its bolts, the switch, its adaptor and washer redrawn the same way; the copper washer is
             on the casting. The gasket has the flange's outline and hollows.
             Measured: +/- 3. Guesses: everything inside (thermostat's bore, how the passages join), the threads' cores.
             The stub's and the ports' threads are drawn plain.
             Kept, though the photos differ: the filter's place. In the photos its axis is 54 out from the block's face, here
             63: so all of the casting beyond the flange stands 8.6 further out than measured (CASTING_SHIFT).
    filter   100 long (v5: 142): in a photo of one on an engine it is about as long as it is wide.
Not solved: in "blue floor front pump side" the filter shows about 110 pixels further left than here, as if it hung some 100
further back or 50 further out; the photos of bare blocks and of the filter on another engine agree with its place here.
Seen in the photos and left alone: the sump's hole in the rear main cap is 8 toward the manifold side of the middle (tdi300.py: in
the middle), its front three 0, 3 and 5 further that way than tdi300.py; the pick-up's strainer now hangs 42 above
the well's floor, which is too high to be real; the breather's drain pipe shows in two photos of bare blocks (block/04 and
09): from its flange up and back, ending just below the lift pump, much shorter than the one here.

What changed in v5 (still in): the dipstick's top. The photo check of 2026-12-10 (tools/photocheck.py) put the real handle higher
and further in than v4; v5 raises the tube's top end 40 mm and moves it 15 mm inboard (its last bend 6 mm).

What changed in v4 (still in): the breather drain pipe. v3 stood its open end straight up under the
fuel lift pump's flange, 13 mm below it, where no hose could be pushed on. It now leaves the oval
port as before, slants back and outward under the pump, and stands up behind the pump's flange,
where the cyclone breather's drain hose (section 9 v6) comes down to it. The route is an estimate:
no photo found shows the pipe, only its two ends are known (the port, and a hose from the cyclone).

What changed in v3 (still in): the dipstick.

v1 and v2 left the dipstick out because nothing showed where it goes.
The owner sent two photos (numbers and how they were read: tdi300.py, "dipstick"):
    tube     ERR4697 pushes into the boss low on the manifold side's skirt (block v12) with the
             O-ring ERR3683 on it and a bead that stops it on the boss's face; it runs up and
             forward past where the alternator goes, held by a welded bracket and one M8 x 16
             screw (FS108161) into a boss on the block, then straight up behind the water pump
             housing to just above the head's manifold face height.
    dipstick ERR3809 as its three parts: the yellow handle, the rubber cap that seals the tube's
             top, and the steel stick: round where it follows the tube's bends, a flat blade with
             the full and add-oil marks from the block's drilling down into the sump's deep well.
It is checked against block v12, crank train v4, valve gear v4, head v6, timing case v5, cooling
v1 and fuel v2.

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. Heights in the
parameter block are relative to the crank axis. A full run ends with partlib's check of this folder and
a check of its parts against the newest finished version of every other section.

What is in it
    pump      the two rotors in the timing gear housing's pocket (inner on the crank, 8 teeth;
              outer ring, 9, 2.6 mm off centre), the seven-sided cover plate and its seven
              screws, the relief valve: plunger, spring and plug.
    sump      the pressed sump with its 22 screws, drain plug and washer; the pick-up pipe with
              its strainer, flange, O-ring and bracket, one screw to the housing and two bolts
              into the bolts of main cap 4; the oil drain pipe inside the sump on its two-bolt
              flange; the breather's drain pipe on the outside of the block.
    filter    the oil filter adaptor on the cam side with its gasket and four bolts, the oil
              cooler thermostat with spring and washers inside it, the thermostat's cap (the
              catalogue's "waxstat adaptor") with O-ring and two bolts, the pressure switch
              with its adaptor and washer, and the filter.
    jets      the four piston cooling jets with their banjo bolts.

Where the numbers come from (tdi300.py, section 6: [M] manual, [C] catalogue, [D] its drawings,
[P] photos, [E] estimate)
    manual    7 pump cover screws, relief spring 68 mm free, 22 sump screws, how the pick-up pipe
              and the drain pipes are held, the jets' banjo bolts, the filter adaptor's 4 bolts
    catalogue what exists, how many, bolt sizes
    drawings  the order of the relief valve's parts and that its plug points down; the sump's
              shape; the filter adaptor's make-up; that the jets bolt up from below
    photos    the sump, the filter adaptor, its cap and the switch (measured, v6); rotor teeth; the cover plate; the
              pick-up pipe's run down the manifold side with the strainer under main cap 4; the shape of a jet
Still not real: the rotors' tooth shape (a plain wave, drawn with more play than the real 0.05 mm) and
their drive (the real inner rotor is turned by flats on the crank); the pick-up pipe's height; the oil
filter's size; where exactly the jets sit and how their tubes run. Pipes are drawn solid.
Not drawn, because nothing shows where it goes: the camshaft oil jet ERR2767.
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
from shapely.geometry import LineString, Point as SPoint, Polygon as SPolygon, box as sbox  # noqa: E402
from shapely.ops import unary_union  # noqa: E402
from partlib import export, fasteners, features, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

BLOCK = ENGINE / "01 block" / "v15"

# ----------------------------- PARAMETERS (mm) -----------------------------
CRANK_DEG = 0.0             # crank angle shown (keep it the same as the crank train's)
# oil pump
ROTOR_ROOT_WALL = 6.0       # [E] metal between the inner rotor's bore and the bottom of its teeth
ROTOR_PLAY = 0.3            # [E] play drawn between the two rotors' teeth (the manual: 0.025 to 0.075)
ROTOR_END = 0.05            # [E] play drawn at each end of the rotors (the manual: 0.026 to 0.135 in all)
PLATE_CORNER_R = 5.0        # [P] rounding of the cover plate's seven corners
PLUNGER = (10.9, 18.0, 2.0, 7.8)        # [E] relief valve plunger, a cup: diameter, length, thickness of its end, bore
RELIEF_SPRING = (7.2, 1.2, 14.0)        # [E] relief valve spring: outside diameter, wire, coils (free length 68 [M])
# sump (v6: measured in seven photos of the bare part, cameras fitted to its 22 holes; [P] here = +/- 3)
SUMP_EDGE = (303.0, -247.0, 132.0)      # [P] outside of its flange: front, rear, half width
SUMP_CHAMFER = ((41.0, 45.0, 22.0), (32.0, 34.0, 4.0))   # [P] cut corners of the flange, front and rear: along the engine, across it, rounding of the two corners each makes
SUMP_T = 2.0                # [E] sheet thickness
SUMP_LIP = (6.0, 2.5)       # [P] the flange's edge is turned down (away from the block) on the front, the sides and the rear corners: height over all, outside bend
SUMP_LAND = (8.0, 6.0, 12.0, 1.2)       # [P] raised sealing land between the holes: how far it reaches in and out from the line of holes; half length of the full-width pad at each hole; its height over the margins [E]
PAN_X = (-225.0, 275.5)     # [P] outside of the pan along the engine, at the flange
PAN_Y = 107.5               # [P] outside half width at the flange
PAN_CHAMFER = (28.0, 33.0, 20.0)        # [P] its front corners are cut too: along, across, rounding
PAN_REAR_R = 28.0           # [P] its rear corners are round
PAN_DRAFT = 2.8             # [P] its walls lean in this much, all the way down the well (degrees)
TRAY = (51.0, 14.0, 0.025, -0.008, 90.0)       # [P] the shallow front part and the short step behind the well: depth of the outside below the flange's top, bend round the floor, how much shallower it gets per mm toward the manifold side and per mm toward the front, and the X that depth is for (+/- 4 in depth)
WELL_X = (-172.5, 72.5)     # [P] outside of the deep well along the engine where it leaves the tray
WELL = 168.0                # [P] depth of the well's outside below the flange's top
WELL_R = (42.0, 26.0, 60.0)     # [P] round corners of the well in plan (at the tray), bend round its floor, front corners where the hollow bend ends
WELL_ROOT = (21.0, 10.0)    # [P] hollow bend where the well's front wall meets the tray, and its rear wall the step
DRAIN_DIP = (12.0, -54.0, -8.0, 6.0, 48.0, -88.0)      # [P] the well's floor falls to the drain plug in a three-cornered dip: extra depth at the rear wall; where it starts, is deepest (two) and ends across the engine; how far forward it reaches (X)
CHANNEL = ((64.0, -6.5, 5.5, 30.0, 41.0), (270.0, 24.5, 36.0, 65.5, 83.0))      # [P] the slanting channel pressed down in the tray under the pick-up pipe, at the well and at the front wall: X, then across the engine: foot, edge, edge, foot
CHANNEL_DEPTH = 72.0        # [P] depth of its outside below the flange's top
CHANNEL_R = 7.0             # [E] rounding of its edges and feet
CHANNEL_FRONT = 45.0        # [P] bend between its floor and the pan's front wall
SUMP_SCREW = ("M8", 16)     # [C] FS108161, 22 off [M]
DRAIN_DIP = (12.0, -54.0, -8.0, 6.0, 48.0, -88.0)      # [P] the well's floor falls to the drain plug in a three-cornered dip: extra depth at the rear wall; where it starts, is deepest (two) and ends across the engine; how far forward it reaches (X)
DRAIN = (-3.0, 12.0)        # [P] drain plug in the well's REAR wall: across the engine, and above the well's outside floor
DRAIN_PLUG = ("M14", 12)    # [C] UAM2857: M14; flanged head [P]
DRAIN_BOSS = (28.0, 8.0, 34.0)          # [P+E] boss welded inside the well for the plug: diameter, thickness; the flat pressed in the wall for the plug's head
DRAIN_WASHER = (28.0, 1.5)  # [E] washer UAM2957
# pick-up pipe
PIPE_D = 14.0               # [P] pick-up pipe, outside (no wider: it comes down between the block's front face and the housing's sump joint)
PIPE_Z = -100.0             # [E] height of its run under the main caps
PIPE_Y = 48.0               # [P] where that run is: under the manifold-side bolts of the main caps
PIPE_JOG_X = 28.0           # [E] it reaches that line this far behind the pump inlet
STRAINER = (72.0, 14.0, 15.0, -200.0)   # [P] strainer: diameter, height, where across the engine, height of its top
PICKUP_FLANGE = (3.0, 14.0)             # [E] the pipe's flange at the pump: thickness, width
PICKUP_NECK = (10.6, 12.0)              # [E] the end that pushes into the pump inlet: diameter, length
PICKUP_ORING = (5.4, 1.0, 7.0)          # [C] O-ring ERR3417 on it: ring radius, section radius, how far up the neck [E]
PICKUP_SCREW = ("M8", 16)               # [C] FS108161, one [M]
STRAP = (20.0, 112.0, 2.0)              # [E] the bracket under main cap 4: along the engine, across, thickness
# oil drain pipe inside the sump (the breather's oil comes back through it)
RETURN_PIPE_D = 16.0        # [E]
RETURN_FLANGE = (4.0, 24.0, 1.0)        # [E] flange thickness, ear diameter, gasket thickness
RETURN_END = (-70.0, -45.0, -200.0)     # [P] where its open end is: beside the strainer, deep in the well
RETURN_DROP = -112.0        # [E] it drops straight to here first
DRAIN_BOLT = ("M8", 20)     # [C] FS108207, two on each drain flange
# breather drain pipe on the outside of the block (cam side, the two-bolt oval port under the lift pump)
BREATHER_PIPE = (12.0, 14.0, 28.0)      # [D+E] diameter, how far it stands off the flange, how far it rises before it slants back
BREATHER_PIPE_END = (-45.0, -142.0, 104.0, 150.0)   # [Ph: measured on a bare block, top (-49, -140, 148 above the crank) +/- 4; drawn 4 further forward, clear of the vacuum pump's flange] its upright end behind the lift pump's flange (v4; v6: 5 further forward, clear of the vacuum pump's flange of ancillaries v7): X, Y, height where the upright starts, height of its open end
BREATHER_FLANGE = (4.0, 20.0, 26.0, 0.8)   # [E] flange thickness, ear diameter, middle diameter, gasket thickness
# oil filter adaptor (v6: measured in six photos of the bare casting, cameras fitted to its four bolt holes; [P] here = +/- 3).
# Places are (X, height above the crank); "out" is the distance from the gasket's outer face, away from the engine
ADAPTOR_FLANGE_T = 14.2     # [P]
ADAPTOR_FACE = ((75.5, 114.5), (157.5, 114.5), (181.5, 29.5), (46.5, 29.5))       # [P] corners of its flange and gasket, (X, height). The block's own face (block.py, OIL_FILTER_FACE) stops 4.5 below the lower bolts' middles and 13 above the upper ones: the real flange has 9 to 10 all round
ADAPTOR_R = 10.0            # [P] rounding of those corners
ADAPTOR_GASKET_T = 0.8      # [E] gasket ERR3283
ADAPTOR_BOLT = ("M10", 30)  # [C] FS110301, four [M]
FILTER_AT = (113.0, 31.0, 63.0)         # [E] the filter's axis (X), the height of the ring it seals on, and how far out its axis is: kept from v5
CASTING_SHIFT = 8.6         # the photos put the filter's axis only 54.4 out; it is kept where v5 had it, so everything beyond the flange stands this much further out than measured
RING = (86.0, 67.0, 8.0)    # [P] ring the filter seals on: outside, inside, height of its rim
RING_STUB = (30.0, 5.5, 19.0, 16.0, 13.0)               # [P] boss in the middle of the ring: diameter, how far below the rim it stops; threaded stub: diameter (3/4 in), how far it stands out of the rim, bore
FILTER = (93.0, 100.0)      # [E+P] oil filter ERR3340: diameter; height, from a photo of one on an engine, about as long as it is wide (v5: 142)
CAP_AT = (84.0, 62.0, 92.2)             # [P] thermostat's bore: X, height; how far out the joint with the cap is
CAP_BOLTS_AT = ((60.6, 53.2), (105.8, 72.8))            # [P] the cap's two bolts
CAP_BOLT = ("M6", 16)       # [C] FS106167, two [M]; flanged heads [P]
CAP = (4.2, 9.0, 19.0, 32.0, 36.4, 21.0, 21.0, 14.0, 8.0)       # [P] cap ("waxstat adaptor" ERR2241): flange thickness, radius round its bolts and round its middle, tube outside, how far its end is from the joint, threaded bore, its depth, the bore behind it; spigot length [E]
CAP_ORING = (8.6, 1.2)      # [C] O-ring ERC5913: ring radius, section radius [E]
THERMO_BORE = (20.0, 60.0)  # [E] the thermostat's bore: diameter, depth from the joint
THERMOSTAT = (19.6, 30.0)   # [E] thermostat ERC5923: diameter, length
THERMO_SPRING = (17.0, 1.6, 4.5)        # [E] spring ERC3727 behind it: outside, wire, coils
THERMO_WASHER = (19.5, 1.0)             # [E] the two washers ERC3725
BLOCK_BOTTOM = 58.0         # [P] the thick head of the casting under the cap reaches from the joint back to here (out)
REAR_PORT = (48.2, 75.5, 32.7, 31.0, 21.0, 20.0)        # [P] threaded port facing the rear (oil cooler): X of its end, height, out, outside, bore, depth
FRONT_PORT = (151.7, 76.0, 52.7, 24.0, 12.0, 26.0)      # [P] plain port facing the front: the same
PASSAGE = (97.0, 129.5, 111.0, 59.5, 68.0)              # [P] the square passage up from the flange's top: X0, X1, top, how far out its end is at the top and at the bottom
NECK = (87.0, 145.0, 62.0)  # [P] the neck under the ring: X0, X1, top
WINDOWS = (((72.0, 38.5), (72.0, 44.5), (95.0, 58.5), (131.0, 56.0), (156.5, 42.5), (154.5, 34.5), (85.0, 34.5)),
           ((64.0, 51.0), (70.5, 51.0), (92.0, 64.0), (95.5, 89.0), (78.0, 93.0), (73.0, 88.0)),
           ((162.0, 49.0), (138.0, 63.5), (136.0, 88.0), (155.0, 90.5), (165.5, 53.0)),
           ((101.0, 66.0), (104.0, 63.5), (127.0, 63.5), (127.0, 83.0), (103.0, 85.0)),
           ((103.0, 92.5), (127.0, 92.0), (127.0, 105.5), (105.0, 106.5)))     # [P] the hollows in the flange's back, (X, height): the big one, rear, front, and the two oil passages
SWITCH_AT = (125.5, 64.6)   # [P] oil pressure switch: X, height; it points straight out beside the cap
SWITCH_WASHER = (15.6, 1.8)             # [P] copper washer ADU6847, on the casting
SWITCH_ADAPTOR = (14.0, 9.5)            # [P] adaptor LQS105070: diameter, length
SWITCH = (20.0, 8.0, 19.0, 3.0, 16.0, 11.9, 6.5, 9.2)   # [P] switch PRC6387: hexagon across flats, its height; collar; blue body; terminal
# piston cooling jets
JET_BODY = (12.0, 14.0, 12.0)           # [P] the block the bolt goes through: along the engine, across, height
JET_TUBE_D = 4.0            # [P] jet tube
JET_ARC_R = 90.5            # [E] the tube runs up the wall of the crank bay at this radius from the crank axis (the crank's webs sweep 86.5, the wall is at 94)
JET_TUBE_X = 19.0           # [E] ... this far from the middle of the main bearing web
JET_START_Z = -6.0          # [E] height at which the tube leaves the block
JET_END_Y = -33.0           # [E] where the tube's bend ends, across the engine (just outside the cylinder bore's edge)
JET_NOZZLE = 6.0            # [E] length of the straight tip
# drawing allowances
# dipstick (v3; where it goes is in tdi300.py, "dipstick")
DIP_BEND = 40.0             # [E] bend radius of the tube (and of the stick inside it)
DIP_OUT = 25.0              # [E] how far the tube runs straight out of the boss before it turns up toward the bracket
DIP_BEAD = (17.0, 2.5)      # [E] bead rolled on the tube that stops it on the boss's face: diameter, length
DIP_ORING = (0.9, 9.0)      # [E] O-ring ERR3683: section radius, how far into the counterbore
DIP_SLEEVE = (17.0, 14.0)   # [E] the bracket's sleeve round the tube: outside, length
DIP_ARM = (14.0, 2.5)       # [E] the bracket's arm from the block out to the sleeve: width, thickness
DIP_FOOT = (18.0, 22.0)     # [E] its foot on the block's boss: along the engine, height
DIP_SCREW = ("M8", 16)      # [C] FS108161, flanged
DIP_STICK = (5.0, 7.0, 1.4)     # [E] the stick: diameter where it is round (it follows the tube), the blade's width and thickness
DIP_MARK = (1.6, 1.2)       # [E] the notches at the full and add-oil marks: depth into each edge, length
DIP_CAP = (16.5, 15.0, 3.5)     # [E] rubber cap over the tube's top end: outside, length, thickness of its top
DIP_TOP_V5 = ((220.0, 136.0, 250.0), (222.0, 131.0, 405.0))   # [P] the tube's last bend and its top end (X, Y, height), v5: tdi300.py's DIPSTICK_TOP moved by the photo check of 2026-12-10
DIP_HANDLE = (34.0, 20.0, 5.0, 7.0, 9.0, 40.0)   # [P+E] yellow handle: tab width and height, its thickness, neck diameter and length, how far the tab leans back (degrees; the photo from above sees its face)

RUN = 0.06                  # diametral clearance drawn on running fits
PRESS = 0.2                 # diametral clearance drawn where a part is really pressed in
THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
XB = E.BLOCK_FRONT_X
BACK = XB + E.TIMING_GASKET_T               # back face of the timing gear housing
SUMP = ZC + E.SUMP_FACE                     # the block's sump face
K = (0.0, 0.0)
M5, M6, M8, M10, M12, M14 = (hardware.metric(n) for n in ("M5", "M6", "M8", "M10", "M12", "M14"))


def load_block():
    """The block generator's own tables (faces and holes traced on the block that this section bolts to)."""
    spec = importlib.util.spec_from_file_location("block_for_oil_system", BLOCK / "block.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


B = load_block()
FILTER_FACE_Y = -B.SKIRT_Y - 6.0            # the oil filter adaptor's face and the breather drain port's, on the cam side


def zr(rel):
    return ZC + rel


def one(body, what):
    solids = body.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError(f"'{what}' is not one valid solid ({len(solids)} solids)")
    return solids[0]


def rod(p0, p1, d):
    """Cylinder of diameter d from point p0 to point p1."""
    a, b = Vector(*p0), Vector(*p1)
    v = b - a
    return Solid.make_cylinder(d / 2, v.length, Plane(origin=(a.X, a.Y, a.Z), z_dir=(v.X / v.length, v.Y / v.length, v.Z / v.length)))


def tube(points, d, bend=None):
    """A bent pipe through the points, swept along them with rounded bends."""
    path = FilletPolyline(*points, radius=bend or 0.9 * d)
    return sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(d / 2), path)


def polar(centre, r, deg):
    return (centre[0] + r * math.cos(math.radians(deg)), centre[1] + r * math.sin(math.radians(deg)))


def on_face(sketch, x0, length):
    """Push a sketch drawn as (engine Y, engine Z) along +X from x0."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=length, dir=(1, 0, 0))


def sketch_yz(shape):
    """A shapely shape in (Y, Z above the crank) as a build123d sketch in (Y, absolute Z)."""
    out = None
    for poly in (shape.geoms if hasattr(shape, "geoms") else [shape]):
        s = Polygon(*[(y, zr(v)) for y, v in list(poly.exterior.coords)[:-1]], align=None)
        for hole in poly.interiors:
            s -= Polygon(*[(y, zr(v)) for y, v in list(hole.coords)[:-1]], align=None)
        out = s if out is None else out + s
    return out


def ext_x(shape, x0, x1):
    return on_face(sketch_yz(shape.simplify(0.01)), x0, x1 - x0)


def slab(shape, z0, z1):
    """A shapely shape in (X, Y) pushed up from z0 to z1 (absolute heights)."""
    out = None
    for poly in (shape.geoms if hasattr(shape, "geoms") else [shape]):
        s = Polygon(*list(poly.exterior.coords)[:-1], align=None)
        for hole in poly.interiors:
            s -= Polygon(*list(hole.coords)[:-1], align=None)
        out = s if out is None else out + s
    return extrude(Pos(0, 0, z0) * out, amount=z1 - z0, dir=(0, 0, 1))


def rounded(points, r):
    return SPolygon(points).buffer(-r, quad_segs=6).buffer(r, quad_segs=6)


def smooth(sk, r):
    """Round every corner of a sketch, inside and outside, to radius r (true arcs)."""
    return offset(offset(offset(sk, -r, kind=Kind.ARC), 2 * r, kind=Kind.ARC), -r, kind=Kind.ARC)


def plate_xz(points, y0, y1, r):
    """A polygon given as (X, Z above the crank) on the cam-side face, its corners rounded to r, as a plate from y0 to y1."""
    sk = Polygon(*points, align=None)
    sk = fillet(sk.vertices(), r)
    plane = Plane(origin=(0, y0, ZC), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return extrude(plane * sk, amount=abs(y1 - y0), dir=(0, 1 if y1 > y0 else -1, 0))


def disc(p, d):
    return SPoint(p).buffer(d / 2, quad_segs=12)


def up(shape):
    """A bolt turned to point up (head underneath)."""
    return Rot(180, 0, 0) * shape


# ----------------------------------------------------------------------------- oil pump
def rotor_outlines(turn):
    """The two rotors as shapely shapes in (Y, Z above the crank): inner about the crank axis,
    outer about its own centre. They are laid so that a tooth of the inner rotor is fully home in
    the outer one on the side where the centres are apart, and turned on from there by the crank
    angle (the outer ring turns 8/9 as fast). Returns (inner, outer, play used)."""
    n, e = E.OIL_PUMP_LOBES, E.OIL_PUMP_ECC
    oc = polar(K, e, E.OIL_PUMP_ECC_DIR)
    home = E.OIL_PUMP_ECC_DIR + 180.0                    # direction from the outer centre to the inner one
    r_root = E.CRANK_SEAT_D / 2 + ROTOR_ROOT_WALL
    r_tip = r_root + 2 * e
    ring_od = E.OIL_PUMP_POCKET[0] - 0.1
    steps = 720

    def shapes(play):
        ai = math.radians(home - turn)
        ao = math.radians(home - turn * n / (n + 1))
        inner = [((r_tip - e - play / 2) + e * math.cos(n * (t - ai))) for t in (2 * math.pi * k / steps for k in range(steps))]
        outer = [((r_tip + play / 2) + e * math.cos((n + 1) * (t - ao))) for t in (2 * math.pi * k / steps for k in range(steps))]
        ipoly = SPolygon([(r * math.cos(2 * math.pi * k / steps), r * math.sin(2 * math.pi * k / steps)) for k, r in enumerate(inner)])
        opoly = SPolygon([(oc[0] + r * math.cos(2 * math.pi * k / steps), oc[1] + r * math.sin(2 * math.pi * k / steps)) for k, r in enumerate(outer)])
        return ipoly, opoly

    play = ROTOR_PLAY
    while True:
        ipoly, opoly = shapes(play)
        if ipoly.difference(opoly).area < 1e-6:
            break
        play += 0.1
        if play > 1.5:
            raise RuntimeError("the two oil pump rotors run into each other whatever the play")
    inner = ipoly.difference(disc(K, E.CRANK_SEAT_D + RUN))
    outer = disc(oc, ring_od).difference(opoly)
    if min(r_root - E.CRANK_SEAT_D / 2, ring_od / 2 - (r_tip + e)) < 3:
        raise RuntimeError("an oil pump rotor has come out too thin")
    return inner, outer, play, (r_root, r_tip, ring_od)


def cover_plate():
    """Seven-sided pump cover plate, a countersunk screw in each corner. Returns (plate, [screw positions])."""
    across, t, hole = E.OIL_PUMP_PLATE
    count, sr, ssize, slen, a0 = E.OIL_PUMP_SCREWS
    corners = [polar(K, across / 2, a0 + 360.0 * k / count) for k in range(count)]
    screws = [polar(K, sr, a0 + 360.0 * k / count) for k in range(count)]
    shape = rounded(corners, PLATE_CORNER_R).difference(disc(K, hole))
    x0, x1 = BACK + TOUCH, BACK + t - TOUCH
    body = ext_x(shape, x0, x1)
    d = hardware.metric(ssize).d
    head = fasteners.countersunk_screw(ssize, slen).bounding_box().max.X * 2      # head diameter
    depth = (head - d) / 2                                                        # 90 degree countersink
    for y, z in screws:
        body -= cyl_x(d + 0.5, x0 - 1, x1 + 1, y, zr(z))
        body -= cyl_x(head + 0.2, x0 - 1, x0 + 0.6, y, zr(z))                                      # the screw head has a short straight edge above its cone
        body -= Pos(x0 + 0.55 + depth / 2, y, zr(z)) * Rot(0, 90, 0) * Cone(head / 2 + 0.1, d / 2 + 0.1, depth + 0.1)
    return one(body, "oil pump cover plate"), screws, x0


def pump_parts(parts):
    turn = CRANK_DEG % 360
    inner2, outer2, play, (r_root, r_tip, ring_od) = rotor_outlines(turn)
    x0 = BACK + E.OIL_PUMP_PLATE[1] + ROTOR_END
    x1 = BACK + E.OIL_PUMP_PLATE[1] + E.OIL_PUMP_POCKET[1] - ROTOR_END
    parts["oil pump inner rotor"] = one(ext_x(inner2, x0, x1), "inner rotor")
    parts["oil pump outer rotor"] = one(ext_x(outer2, x0, x1), "outer rotor")
    plate, screws, face = cover_plate()
    parts["oil pump cover plate"] = plate
    _, _, ssize, slen, _ = E.OIL_PUMP_SCREWS
    screw = Rot(0, -90, 0) * fasteners.countersunk_screw(ssize, slen)             # head to the rear, flush with the plate
    for k, (y, z) in enumerate(screws, 1):
        parts[f"oil pump cover screw {k}"] = Pos(face, y, zr(z)) * screw
    print(f"oil pump: inner rotor {E.OIL_PUMP_LOBES} teeth, {2 * r_root:.1f} at the root, {2 * r_tip:.1f} over the tips, on the crank's {E.CRANK_SEAT_D:.0f} mm step; "
          f"outer ring {E.OIL_PUMP_LOBES + 1} teeth, {ring_od:.1f} outside, {E.OIL_PUMP_ECC} off centre; {x1 - x0:.1f} thick; play drawn between them {play:.1f}")

    # relief valve: plug at the bottom, spring, plunger at the top of the bore
    rx, ry, rbore, _ = E.RELIEF_VALVE
    rz0, rz1 = E.RELIEF_VALVE_Z
    pd, pl, pend, pbore = PLUNGER
    plug = up(fasteners.hex_bolt(E.RELIEF_PLUG[0], E.RELIEF_PLUG[1], threaded=False))
    parts["relief valve plug"] = Pos(rx, ry, zr(rz0) - TOUCH) * plug
    top = zr(rz1) - 0.1
    plunger = cyl_z(pd, top - pl, top, rx, ry) - cyl_z(pbore, top - pl - 1, top - pend, rx, ry)
    parts["relief valve plunger"] = one(plunger, "plunger")
    s0, s1 = zr(rz0) + E.RELIEF_PLUG[1] + TOUCH, top - pend - TOUCH
    sod, swire, sturns = RELIEF_SPRING
    if s1 - s0 >= 68.0:
        raise RuntimeError("the relief valve spring would be loose in its bore")
    parts["relief valve spring"] = Pos(rx, ry, s0) * features.coil_spring(sod, swire, s1 - s0, sturns)
    print(f"relief valve: spring 68.0 free [M], {s1 - s0:.1f} fitted")


# ----------------------------------------------------------------------------- sump
def flange_outline():
    """The outside of the sump's flange as a sketch: a rectangle with its four corners cut, the front ones well rounded."""
    x1, x0, half = SUMP_EDGE
    (fx, fy, fr), (rx, ry, rr) = SUMP_CHAMFER
    pts = [(x1, -half + fy), (x1, half - fy), (x1 - fx, half), (x0 + rx, half), (x0, half - ry), (x0, -half + ry), (x0 + rx, -half), (x1 - fx, -half)]
    sk = Polygon(*pts, align=None)
    sk = fillet([v for v in sk.vertices() if v.X > 100], fr)
    return fillet([v for v in sk.vertices() if v.X < -100], rr)


def flat_shape(sketch, step=1.0):
    """A sketch as a shapely shape (its outer edge only)."""
    wire = sketch.faces()[0].outer_wire()
    n = int(wire.length / step)
    return SPolygon([(v.X, v.Y) for v in (wire.position_at(k / n) for k in range(n))])


def sump_flange(top, screws):
    """The flange as pressed: a raised sealing land that runs from hole to hole and widens to the
    flange's full width at each, the margins beside it lower, and the outer edge turned down except along the rear."""
    t = SUMP_T
    out_sk = flange_outline()
    whole, hole = flat_shape(out_sk), flat_shape(pan_outline(1.0))
    r_in, r_out, pad, step = SUMP_LAND
    ring = SPolygon(sorted(screws, key=lambda q: math.atan2(q[1], q[0] - 20.0)))
    land = ring.buffer(r_out, join_style=2).difference(ring.buffer(-r_in, join_style=2))
    for x, y in screws:
        land = land.union(SPolygon([(x + pad * 1.45 * math.cos(math.radians(22.5 + 45 * k)), y + pad * 1.45 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]))
    x_rear = SUMP_EDGE[1]
    land = land.union(sbox(x_rear - 5, -95, -239.0, 95))                                 # flat to the edge along the rear
    land = land.buffer(-2.0).buffer(2.0).buffer(2.0).buffer(-2.0).intersection(whole).difference(hole).simplify(0.05)
    margin = whole.difference(land).difference(hole)
    margin = unary_union([g for g in getattr(margin, "geoms", [margin]) if g.area > 20.0]).buffer(1.0).intersection(whole).difference(hole).simplify(0.05)
    body = slab(land, top - t, top)
    pieces = list(margin.geoms) if hasattr(margin, "geoms") else [margin]
    for g in pieces:
        body += slab(g, top - step - t, top - step)
    lip_h, bend = SUMP_LIP
    lip = extrude(Pos(0, 0, top - lip_h) * (out_sk - offset(out_sk, -t, kind=Kind.ARC)), amount=lip_h - step - 0.3, dir=(0, 0, 1))
    lip -= box(x_rear - 5, x_rear + t + 0.5, -SUMP_EDGE[2] + SUMP_CHAMFER[1][1] + 1.0, SUMP_EDGE[2] - SUMP_CHAMFER[1][1] - 1.0, top - lip_h - 1, top + 1)
    for s in lip.solids():
        body += s
    # the bend round the flange's outer edge
    hood = extrude(Pos(0, 0, top - lip_h - 1) * out_sk, amount=lip_h + 1 - bend, dir=(0, 0, 1))
    z, inset = top - bend, 0.0
    for a0, a1 in ((0, 30), (30, 60), (60, 85)):
        dz, dx = bend * (math.sin(math.radians(a1)) - math.sin(math.radians(a0))), bend * (math.cos(math.radians(a0)) - math.cos(math.radians(a1)))
        hood += extrude(Pos(0, 0, z) * offset(out_sk, -inset, kind=Kind.ARC), amount=dz + (0.1 if a1 == 85 else 0.0), dir=(0, 0, 1), taper=math.degrees(math.atan2(dx, dz)))
        z, inset = z + dz, inset + dx
    return one(body & hood, "sump flange")


def pan_outline(inside):
    """The pan's opening at the flange as a sketch; inside = 0 for the sheet's outside, SUMP_T for its inside."""
    cx, cy, cr = PAN_CHAMFER
    x0, x1 = PAN_X
    pts = [(x1, -PAN_Y + cy), (x1, PAN_Y - cy), (x1 - cx, PAN_Y), (x0, PAN_Y), (x0, -PAN_Y), (x1 - cx, -PAN_Y)]
    sk = Polygon(*pts, align=None)
    sk = fillet([v for v in sk.vertices() if v.X > 0], cr)
    sk = fillet([v for v in sk.vertices() if v.X < x0 + 1], PAN_REAR_R)
    return offset(sk, -inside, kind=Kind.ARC) if inside else sk


def pan_solid(top, inside):
    """The pressed pan as a solid, from the flange's top down: the sheet's outside, or with inside =
    SUMP_T the space in it. Bends that bulge out get smaller by the sheet's thickness inside, hollow ones bigger."""
    d = inside
    up_to = top + (1.0 if d else -SUMP_LAND[3])         # the sheet's outside starts under the flange's margins
    lean = math.tan(math.radians(PAN_DRAFT))
    depth, r_floor, tilt, tip, x_ref = TRAY
    z_t = top - depth + d                               # the tray's floor on the engine's middle line
    tilted = Plane(origin=(x_ref, 0, z_t), z_dir=(-tip, -tilt, 1))

    # the tray and the step, one shallow pan from end to end
    body = extrude(Pos(0, 0, up_to) * pan_outline(d), amount=up_to - z_t + 12.0, dir=(0, 0, -1), taper=PAN_DRAFT)
    body = split(body, tilted, keep=Keep.TOP)
    low = body.faces().sort_by(Axis.Z)[0]
    pan = one(fillet(low.edges(), r_floor - d), "tray")

    # the well: level sections lofted, with the hollow bends at its front and rear drawn as steps of the loft
    x0, x1 = WELL_X
    r_plan, r_bend, r_end = WELL_R
    r_front, r_rear = (r + d for r in WELL_ROOT)
    z_b = top - WELL + d
    z_s = z_t - r_front                                 # here the front bend starts

    def level(z, front=0.0, rear=0.0, up=0.0):
        """The well's outline at height z on the middle line; front and rear: how far the hollow bends have taken it out."""
        half = PAN_Y - 0.6 - d - lean * (top - z)
        xa, xb = x0 + d + lean * (z_t - z) - rear, x1 - d - lean * (z_t - z) + front
        k = min(1.0, max(0.0, (z - z_b) / (z_s - z_b)))
        plane = Plane(origin=(x_ref, 0, z + up), z_dir=(-tip * k, -tilt * k, 1), x_dir=(1, 0, tip * k))
        xa, xb, r = xa - x_ref, xb - x_ref, r_plan - d - lean * (z_t - z)
        sk = Polygon((xa, -half), (xb, -half), (xb, half), (xa, half), align=None)
        sk = fillet([v for v in sk.vertices() if v.X < 0.5 * (xa + xb)], r)
        return plane * fillet([v for v in sk.vertices() if v.X > xb - 1.0], r + (r_end - r_plan) * front / r_front)

    def out(r, z):
        """How far a hollow bend of radius r that ends in the tray's floor stands out from the wall at height z."""
        h = z - (z_t - r)
        return 0.0 if h <= 0 else r - math.sqrt(max(r * r - h * h, 0.0))
    steps = [0.0, 0.3, 0.52, 0.7, 0.84, 0.94, 1.0]
    levels = [level(z_b), *[level(z_s + r_front * s, out(r_front, z_s + r_front * s), out(r_rear, z_s + r_front * s)) for s in steps]]
    levels.append(level(z_t, r_front, r_rear, up=r_floor + 3.0))
    well = one(loft(levels, ruled=True), "well")
    well = one(fillet(well.edges().group_by(Axis.Z)[0], r_bend - d), "well with its bend")

    # the dip in its floor: sections along the engine, lofted across it; at its two ends they are the well's own
    deep, y1, y2, y3, y4, px = DRAIN_DIP

    def section(y, extra, x_front):
        z = z_b + 0.2 - extra                                                       # a hair inside the well where it starts and ends, so that the two cross cleanly
        wall = x0 + d + lean * (z_t - z) + 0.12
        up = z_b + 40.0
        sk = Polygon((wall - lean * (up - z), up), (wall, z), (x_front, z_b + 0.2), (x_front, up), align=None)
        sk = fillet([min(sk.vertices(), key=lambda v: abs(v.X - wall) + abs(v.Y - z))], r_bend - d)
        return Plane(origin=(0, y, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sk
    near = x0 + lean * (z_t - z_b) + r_bend + 4.0
    dip = one(loft([section(y1, 0.0, near), section(y2, deep, px), section(y3, deep, px), section(y4, 0.0, near)], ruled=True), "drain dip")
    well = one(well + dip, "well with its drain dip")

    # the channel in the tray: sections across the engine, lofted along it
    (xw, *at_w), (xf, *at_f) = CHANNEL
    z_c = top - CHANNEL_DEPTH + d

    def across(x):
        k = (x - xw) / (xf - xw)
        a, b, c, e = (p + (q - p) * k for p, q in zip(at_w, at_f))
        a, b, c, e = a + 0.6 * d, b + 0.6 * d, c - 0.6 * d, e - 0.6 * d
        za, ze = (z_t + tilt * v + tip * (x - x_ref) for v in (a, e))               # its feet, in the tray's floor
        s = max(0.0, x1 - d + r_front - x)                                          # in the hollow bend of the well's front wall it opens out like the bend
        z = z_c - (r_front - math.sqrt(max(r_front ** 2 - min(s, r_front) ** 2, 0.0)))
        up = 12.0
        # the slopes keep their slant: deeper at the bend means wider at the feet; they run on up into the tray
        m1, m2 = (b - a) / (za - z_c), (e - c) / (ze - z_c)
        pts = [(b - m1 * (za + up - z), za + up), (b, z), (c, z), (c + m2 * (za + up - z), za + up)]
        sk = Polygon(*pts, align=None)
        sk = fillet([v for v in sk.vertices() if v.Y < z + 1.0], CHANNEL_R - d)
        return Plane(origin=(x, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sk
    xe = x1 - d
    first = 0.12 if d else 0.06
    stations = [(xe - 9.0, xe + r_front * first)] + [(xe + r_front * s,) * 2 for s in (first, 0.18, 0.3, 0.48, 0.7, 1.0)] + [(xf + 15.0,) * 2]
    bar = loft([Pos(at - of, 0, 0) * across(of) for at, of in stations], ruled=True)       # (it starts inside the well)
    # the pan's outline carried on down to the channel's floor, and a big bend at the front: that rounds the channel's front end
    deep_pan = extrude(Pos(0, 0, up_to) * pan_outline(d), amount=up_to - z_c + 5.0, dir=(0, 0, -1), taper=PAN_DRAFT) & box(100.0, 400.0, -200, 200, 0, up_to)
    x_top, x_low = PAN_X[1] - d - lean * (top - up_to), PAN_X[1] - d - lean * (top - z_c)
    nose = Polygon((90.0, up_to), (90.0, z_c), (x_low, z_c), (x_top, up_to), align=None)
    nose = fillet([v for v in nose.vertices() if v.X > 200 and v.Y < z_c + 1.0], CHANNEL_FRONT - d)
    deep_pan = deep_pan & extrude(Plane(origin=(0, 200.0, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * nose, amount=400.0, dir=(0, -1, 0))
    cx, cy, _ = PAN_CHAMFER                             # the same bend along the cut corner next to it
    n = Vector(cy, cx, 0).normalized()
    shift = n.X * PAN_X[1] + n.Y * (PAN_Y - cy) - PAN_X[1]
    along = Vector(n.Y, -n.X, 0)
    corner = extrude(Plane(origin=(n.X * shift - along.X * 400, n.Y * shift - along.Y * 400, 0), x_dir=(n.X, n.Y, 0), z_dir=(along.X, along.Y, 0)) * (Pos(0, 0) * nose + Pos(0, 0) * Polygon((-300.0, up_to), (-300.0, z_c), (100.0, z_c), (100.0, up_to), align=None)),
                     amount=800.0, dir=(along.X, along.Y, 0))
    deep_pan = deep_pan & corner
    bar = one((bar & box(0, 110.0, -200, 200, 0, up_to)) + (bar & deep_pan), "channel")
    return pan, well, bar


def whole_pan(top, inside):
    pan, well, bar = pan_solid(top, inside)
    return one(one(pan + bar, "tray and channel") + well, "tray, channel and well")


def sump_parts(parts):
    top = SUMP - E.SUMP_SEALANT_T                       # the flange's top face: the sealant fills the gap
    t = SUMP_T
    screws = list(E.SUMP_BOLTS_BLOCK) + [E.SUMP_BOLT_REAR_CAP] + list(E.SUMP_BOLTS_HOUSING)
    outside, inside = whole_pan(top, 0.0), whole_pan(top, t)
    # the flat for the drain plug in the well's rear wall
    dy, dup = DRAIN
    bd, bt, flat_d = DRAIN_BOSS
    dz = top - WELL + dup
    x_wall = WELL_X[0] + math.tan(math.radians(PAN_DRAFT)) * (top - TRAY[0] - dz)        # the rear wall at the plug's height
    x_plug = x_wall + 3.0
    outside = one(outside + cyl_x(flat_d, x_plug, x_plug + 12.0, dy, dz) - cyl_x(flat_d, x_plug - 10.0, x_plug, dy, dz), "sump outside")
    inside = one(inside - cyl_x(flat_d + 2.0, x_plug - 10.0, x_plug + t, dy, dz) - cyl_x(bd, x_plug, x_plug + t + bt, dy, dz), "sump inside")      # keeps the wall whole behind the flat, and the boss
    flange = sump_flange(top, screws)
    body = one(flange + outside, "flange and pan")
    body = one(body - inside, "sump shell")
    plug = hardware.metric(DRAIN_PLUG[0])
    body -= cyl_x(plug.d + THREAD_DRAW, x_plug - 1, x_plug + t + bt + 1, dy, dz)
    body -= [cyl_z(M8.clearance("medium"), top - t - 3, top + 1, x, y) for x, y in screws]
    body -= [cyl_z(18.4, top - t - 12.0, top - t, x, y) for x, y in screws]                    # room for the screws' heads: the one at the front on the manifold side stands close to the pan's wall
    parts["sump"] = one(body, "sump")
    screw = up(fasteners.hex_flange_bolt(SUMP_SCREW[0], SUMP_SCREW[1], threaded=False))
    for k, (x, y) in enumerate(screws, 1):
        parts[f"sump screw {k}"] = Pos(x, y, top - t - TOUCH) * screw
    wd, wt = DRAIN_WASHER
    parts["sump drain plug washer"] = cyl_x(wd, x_plug - wt, x_plug - TOUCH, dy, dz) - cyl_x(plug.d + 0.5, x_plug - wt - 1, x_plug + 1, dy, dz)
    parts["sump drain plug"] = Pos(x_plug - wt - TOUCH, dy, dz) * Rot(0, -90, 0) * fasteners.hex_flange_bolt(DRAIN_PLUG[0], DRAIN_PLUG[1], threaded=False)      # head to the rear
    level = box(-400, 400, -200, 200, -100, SUMP - TRAY[0] + 16.0)
    volume = (inside & level).volume / 1e6
    print(f"sump: flange {SUMP_EDGE[0] - SUMP_EDGE[1]:.0f} x {2 * SUMP_EDGE[2]:.0f}, tray {TRAY[0]:.0f} deep, well {WELL:.0f} deep; "
          f"{len(screws)} screws reach {SUMP_SCREW[1] - t - E.SUMP_SEALANT_T:.1f} into the block, the rear cap and the housing; "
          f"holds {volume:.1f} litres with the oil 16 mm over the tray's floor (the engine takes about 5.8 without the filter)")
    return top


def pickup_parts(parts):
    ix, iy, ibore, iface = E.OIL_INLET
    ft, fw = PICKUP_FLANGE
    nd, nl = PICKUP_NECK
    capx = E.MAIN_X[E.PICKUP_CAP]
    sd, sh, sy, stop = STRAINER
    z_f = zr(iface) - TOUCH                              # top of the flange, on the pump inlet's face
    pts = [(ix, iy, z_f - ft + 0.5), (ix, iy, zr(PIPE_Z)), (ix - PIPE_JOG_X, PIPE_Y, zr(PIPE_Z)), (capx, PIPE_Y, zr(PIPE_Z)),
           (capx, sy, zr(PIPE_Z)), (capx, sy, zr(stop) - 1.0)]
    body = tube(pts, PIPE_D, bend=13.0)
    by = E.OIL_INLET_BOLT_Y
    flange2 = unary_union([disc((ix, iy), fw), disc((ix, by), fw), LineString([(ix, iy), (ix, by)]).buffer(fw / 2, quad_segs=6)])
    body += slab(flange2, z_f - ft, z_f)
    body += cyl_z(nd, z_f - ft, z_f + nl, ix, iy)
    oring_r, oring_s, oring_up = PICKUP_ORING
    groove = cyl_z(2 * (oring_r + oring_s) + 1.0, z_f + oring_up - oring_s - 0.1, z_f + oring_up + oring_s + 0.1, ix, iy) \
        - cyl_z(2 * (oring_r - oring_s) - 0.1, z_f + oring_up - oring_s - 1, z_f + oring_up + oring_s + 1, ix, iy)
    body -= groove
    body -= cyl_z(M8.clearance("medium"), z_f - ft - 1, z_f + 1, ix, by)
    # strainer: a shallow drum, mesh side down (the mesh is not drawn)
    body += cyl_z(sd, zr(stop) - sh, zr(stop), capx, sy) + cyl_z(sd + 3.0, zr(stop) - sh, zr(stop) - sh + 2.5, capx, sy)
    # bracket: a strap under main cap 4, held by a bolt into each of the cap's bolts
    head_h = fasteners.hex_flange_bolt(B.CAP_BOLT.name, 30, threaded=False).bounding_box().max.Z
    strap_top = ZC - B.CAP_H - head_h - TOUCH
    sl, sw, st = STRAP
    body += box(capx - sl / 2, capx + sl / 2, -sw / 2, sw / 2, strap_top - st, strap_top)
    body += box(capx - 1.5, capx + 1.5, sy + 4.0, B.CAP_BOLT_Y - 9.0, zr(PIPE_Z) + PIPE_D / 2 - 1.0, strap_top - st + 0.5)      # web from the strap down to the pipe, between the two bolts
    body -= [cyl_z(M6.clearance("medium"), strap_top - st - 1, strap_top + 1, capx, s * B.CAP_BOLT_Y) for s in (-1, 1)]
    parts["oil pick-up pipe"] = one(body, "oil pick-up pipe")
    parts["oil pick-up O-ring"] = Pos(ix, iy, z_f + oring_up) * Torus(oring_r, oring_s)
    parts["oil pick-up flange screw"] = Pos(ix, by, z_f - ft - TOUCH) * up(fasteners.hex_flange_bolt(PICKUP_SCREW[0], PICKUP_SCREW[1], threaded=False))
    bolt = up(fasteners.hex_bolt(E.PICKUP_BOLT[0], E.PICKUP_BOLT[1], threaded=False))
    for k, s in enumerate((1, -1), 1):
        parts[f"oil pick-up bracket bolt {k}"] = Pos(capx, s * B.CAP_BOLT_Y, strap_top - st - TOUCH) * bolt
    run = math.hypot(PIPE_Y, PIPE_Z) - PIPE_D / 2
    print(f"pick-up: run {abs(PIPE_Z):.0f} below the crank on the manifold side ({run:.0f} from the crank axis at its nearest), strainer under main cap {E.PICKUP_CAP + 1}, "
          f"{zr(stop) - sh - (SUMP - WELL):.0f} above the well's floor")


def drain_parts(parts):
    # inside the sump: the pipe that brings the breather's oil back below the oil level
    ox, oy, ohalf, _ = B.OIL_RETURN
    ft, ear, gt = RETURN_FLANGE
    z_g = SUMP - TOUCH
    shape = unary_union([disc((ox - ohalf, oy), ear), disc((ox + ohalf, oy), ear), LineString([(ox - ohalf, oy), (ox + ohalf, oy)]).buffer(ear / 2 - 2.0, quad_segs=6)])
    holes = unary_union([disc((ox + s * ohalf, oy), M8.clearance("medium")) for s in (-1, 1)])
    port = disc((ox, oy), RETURN_PIPE_D - 4.0)
    parts["oil drain pipe gasket"] = one(slab(shape.difference(holes).difference(port), z_g - gt + TOUCH, z_g), "drain pipe gasket")
    z_f = z_g - gt
    body = slab(shape.difference(holes), z_f - ft, z_f - TOUCH)
    body += tube([(ox, oy, z_f - ft + 0.5), (ox, oy, zr(RETURN_DROP)), (RETURN_END[0], RETURN_END[1], zr(RETURN_END[2]))], RETURN_PIPE_D)
    parts["oil drain pipe"] = one(body, "oil drain pipe")
    bolt = up(fasteners.hex_flange_bolt(DRAIN_BOLT[0], DRAIN_BOLT[1], threaded=False))
    for k, s in enumerate((1, -1), 1):
        parts[f"oil drain pipe bolt {k}"] = Pos(ox + s * ohalf, oy, z_f - ft - TOUCH) * bolt

    # outside the block: the breather's drain pipe on the oval port of the cam side
    px, pz = B.OIL_PORT_X, B.OIL_PORT_Z
    ft, ear, mid, gt = BREATHER_FLANGE
    pd, off, rise = BREATHER_PIPE
    y_g = FILTER_FACE_Y - gt                            # outer face of the gasket
    y_f = y_g - ft                                      # outer face of the flange

    def plate(y0, y1):
        """The oval two-bolt flange shape, as a plate between y0 and y1."""
        out = cyl_y(ear, y0, y1, px - 22.0, zr(pz)) + cyl_y(ear, y0, y1, px + 22.0, zr(pz)) + cyl_y(mid, y0, y1, px, zr(pz))
        return out + box(px - 22.0, px + 22.0, y0, y1, zr(pz) - ear / 2 + 2.0, zr(pz) + ear / 2 - 2.0)

    holes = [cyl_y(M8.clearance("medium"), y_f - 1, FILTER_FACE_Y + 1, px + s * 22.0, zr(pz)) for s in (-1, 1)]
    gasket = plate(y_g + TOUCH, FILTER_FACE_Y - TOUCH) - holes - cyl_y(pd, y_g - 1, FILTER_FACE_Y + 1, px, zr(pz))
    parts["breather drain pipe gasket"] = one(gasket, "breather drain pipe gasket")
    body = plate(y_f, y_g - TOUCH) - holes
    ex, ey, ez0, ez1 = BREATHER_PIPE_END
    body += tube([(px, y_f + 0.5, zr(pz)), (px, y_f - off, zr(pz)), (px, y_f - off, zr(pz) + rise), (ex, ey, zr(ez0)), (ex, ey, zr(ez1))], pd)
    body += cyl_z(pd + 2.0, zr(ez1) - 6.0, zr(ez1) - 3.0, ex, ey)                           # bead for the hose
    parts["breather drain pipe"] = one(body, "breather drain pipe")
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt(DRAIN_BOLT[0], DRAIN_BOLT[1], threaded=False)      # head outward
    for k, s in enumerate((1, -1), 1):
        parts[f"breather drain pipe bolt {k}"] = Pos(px + s * 22.0, y_f - TOUCH, zr(pz)) * bolt


# ----------------------------------------------------------------------------- oil filter
Y_GASKET = FILTER_FACE_Y - ADAPTOR_GASKET_T             # the gasket's outer face: "out" counts from here


def out_y(out):
    return Y_GASKET - out


def prism(sketch, o0, o1):
    """A sketch drawn as (X, height above the crank) pushed outward, away from the engine, from o0 to o1."""
    return extrude(Plane(origin=(0, out_y(o0), ZC), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, amount=o1 - o0, dir=(0, -1, 0))


def plate_x(points, x0, x1):
    """A polygon drawn as (out, height above the crank), from x0 to x1 along the engine."""
    return extrude(Plane(origin=(x0, Y_GASKET, ZC), x_dir=(0, -1, 0), z_dir=(-1, 0, 0)) * Polygon(*points, align=None), amount=x1 - x0, dir=(1, 0, 0))


def plate_z(points, z, t):
    """A thin web lying level at this height, drawn as (X, out)."""
    return extrude(Pos(0, 0, zr(z) - t / 2) * Polygon(*[(x, out_y(o)) for x, o in points], align=None), amount=t, dir=(0, 0, 1))


def hull(discs):
    """The smooth outline round some discs (X, height, radius), as a sketch with true arcs."""
    return make_hull([e for x, z, r in discs for e in (Pos(x, z) * Circle(r)).edges()])


def soft(body, edges, radii, what):
    """Round these edges with the first radius that gives one good solid; leave them sharp if none does."""
    edges = list(edges)
    for r in radii:
        try:
            new = fillet(edges, r)
            if len(new.solids()) == 1 and new.is_valid:
                return new.solids()[0]
        except Exception:                               # noqa: BLE001  (a finish, not a fit)
            pass
    print(f"    {what}: edges left sharp")
    return body


def rounded_pocket(points, r):
    """A polygon as a shapely-rounded sketch: every outer corner to radius r (or as much of it as fits)."""
    shape = SPolygon(points)
    while shape.buffer(-r).is_empty:
        r *= 0.7
    shape = shape.buffer(-r, join_style=2).buffer(r, quad_segs=6)
    return Polygon(*list(shape.exterior.coords)[:-1], align=None)


def adaptor_casting():
    """The oil filter adaptor ERR2317 as one casting."""
    s, ft = CASTING_SHIFT, ADAPTOR_FLANGE_T
    fx, fz, fo = FILTER_AT
    cx, cz, joint = CAP_AT[0], CAP_AT[1], CAP_AT[2] + s
    root = BLOCK_BOTTOM + s
    sx, sz = SWITCH_AT

    face = Polygon(*ADAPTOR_FACE, align=None)
    face = fillet(face.vertices(), ADAPTOR_R)
    flange = prism(face, 0.0, ft)
    flange = soft(flange, flange.edges().group_by(Axis.Y)[0], (1.8, 1.0), "flange")

    # the head under the cap and the switch
    (b1x, b1z), (b2x, b2z) = CAP_BOLTS_AT
    head = prism(hull([(b1x, b1z, 9.5), (b2x, b2z, 9.5), (69.5, 66.5, 10.0), (cx, cz, 20.0), (sx, sz, 10.5), (128.5, 48.0, 6.0)]), root, joint)
    head = soft(head, head.edges().group_by(Axis.Y)[-1], (6.0, 4.0, 2.0), "head")
    ramp = [(joint + 1.0, 54.0), (joint + 1.0, 30.0), (joint - 32.0, 30.0), (joint - 32.0, 40.0), (joint - 12.0, 54.0)]     # toward the filter the head falls away beside the cap
    head -= plate_x(ramp, 104.0, 150.0) - prism(Pos(sx, sz) * Circle(10.5), root, joint + 5)

    # what stands on the flange: column under the head, neck under the ring, trunk between them, square passage
    column = cyl_y(36.0, out_y(root + 4.0), out_y(ft - 2.0), cx, zr(cz))
    nx0, nx1, nz = NECK
    low = ADAPTOR_FACE[2][1] + 0.6
    neck = prism(fillet(Polygon((nx0, low), (nx1, low), (nx1, nz), (nx0, nz), align=None).vertices(), 4.0), ft - 2.0, fo - 4.0)
    px0, px1, pz, po_top, po_low = PASSAGE
    passage = plate_x([(ft - 2.0, 58.0), (ft - 2.0, pz), (po_top + s, pz - 3.0), (po_low + s, 87.0), (po_low + s, 58.0)], px0, px1)
    passage = soft(passage, [e for e in passage.edges().filter_by(Axis.X) if e.center().Z > zr(100.0) and e.center().Y < out_y(ft + 10)], (7.0, 5.0), "passage")
    passage = soft(passage, [e for f in (passage.faces().sort_by(Axis.X)[0], passage.faces().sort_by(Axis.X)[-1]) for e in f.edges() if e.center().Z > zr(88.0) and e.center().Y < out_y(ft)], (5.0, 4.0, 3.0), "passage sides")

    def footed(piece, what):
        """The piece with a cast corner round its foot, where it rises from the flange."""
        slab_ = prism(Pos(114, 72) * Rectangle(400, 400), ft - 3.0, ft) + piece
        foot = [e for e in slab_.edges().filter_by(Plane.XZ) if abs(e.center().Y - out_y(ft)) < 0.01 and 20 < e.center().X < 200 and e.length < 300]
        slab_ = soft(slab_, foot, (4.0, 3.0, 2.0), what)
        return one(slab_ & prism(offset(face, -2.0, kind=Kind.ARC), ft - 1.0, 250.0), what)
    neck, column, passage = footed(neck, "foot of the neck"), footed(column, "foot of the column"), footed(passage, "foot of the passage")

    rd, rb, rh = RING
    neck = one(neck - box(0, 200, out_y(200), out_y(fo - rd / 2 + 2.0), 0, zr(fz) + 2.6), "neck")             # nothing below the ring's face
    window = fo - rb / 2 - 4.0                          # the big window behind the neck stops short of the bowl

    # the dished ring: a rim, and a shallow cone up to the neck
    bd, bh, sd, sl, sb = RING_STUB
    def turned(points):
        return revolve(Plane(origin=(fx, out_y(fo), zr(fz)), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Polygon(*points, align=None), Axis((fx, out_y(fo), 0), (0, 0, 1)))
    dish = turned([(0, 0), (rd / 2, 0), (rd / 2, rh), (rd / 2 - 4.5, rh), (rd / 2 - 5.5, rh - 1.5), (20.0, 21.0), (0, 21.0)])
    dish = soft(dish, dish.edges().filter_by(GeomType.CIRCLE).sort_by(lambda e: e.radius + e.center().Z * 1e-3)[-2:], (1.0, 0.6), "rim")
    bowl = turned([(0, -1), (rb / 2, -1), (rb / 2, 3.0), (17.5, 17.0), (0, 17.0)])
    boss = cyl_z(bd, zr(fz) + bh, zr(fz) + 20.0, fx, out_y(fo))
    stub = cyl_z(sd, zr(fz) - sl, zr(fz) + bh + 1.0, fx, out_y(fo))
    stub = fillet(stub.edges().group_by(Axis.Z)[0], 1.2)

    # side ports
    rx, rz, ro, rod_, rbore, rdeep = REAR_PORT
    qx, qz, qo, qod, qbore, qdeep = FRONT_PORT
    rear = cyl_x(rod_, rx, cx + 14.0, out_y(ro + s), zr(rz))
    front = cyl_x(qod, 112.0, qx, out_y(qo + s), zr(qz))

    # webs
    q = qo + s
    webs = [plate_z([(120.0, ft - 2.0), (162.0, ft - 2.0), (qx - 1.5, q - 6.0), (120.0, q - 6.0)], qz, 4.0),                       # flange to front port
            plate_z([(118.0, joint - 1.0), (sx + 9.0, joint - 1.0), (sx + 15.0, joint - 19.0), (qx - 5.0, q + 7.0), (118.0, q + 7.0)], sz, 4.0),       # front port to switch
            prism(Polygon((118.0, 74.0), (146.5, 68.0), (fx + 34.0, fz + rh - 0.5), (118.0, 44.0), align=None), q - 2.0, q + 2.0),   # front port to ring
            plate_z([(cx, joint - 14.0), (65.0, joint - 16.0), (rx + 2.5, ro + s + 14.0), (cx, ro + s + 14.0)], rz - 1.0, 5.0)]     # head to rear port

    body = one(flange + neck, "flange and neck")
    for what, piece in (("passage", passage), ("column", column), ("ring", dish), ("head", head), ("rear port", rear), ("front port", front),
                        *((f"web {k}", w) for k, w in enumerate(webs, 1))):
        before = body.volume
        body = one(body + piece, what)
        if body.volume < before + 1.0:
            raise RuntimeError(f"adaptor: the {what} added nothing")
    body -= bowl
    body = one(body + boss, "boss")
    body = one(body + stub, "stub")
    # cuts: the windows in the flange's back
    big, left, right, middle, small = (rounded_pocket(q, 3.0) for q in WINDOWS)
    cuts = [prism(big, -1.0, ft - 4.0), prism(rounded_pocket([(95.0, 34.5), (95.0, 57.0), (130.0, 55.0), (130.0, 34.5)], 3.0), -1.0, window),
            prism(left, -1.0, ft - 4.5), prism(right, -1.0, ft - 4.5), prism(middle, -1.0, 46.0), prism(small, -1.0, 46.0)]
    # the triangular pocket between ring, cap and switch
    cuts.append(prism(rounded_pocket([(100.0, 45.5), (129.0, 45.5), (129.0, 51.5), (117.0, 53.5), (110.5, 61.0), (107.5, 59.0)], 2.5), joint - 24.0, joint + 2.0))
    # the way from the bowl up into the casting, seen beside the stub's boss
    cuts.append(Plane(origin=(fx - 19.0, out_y(fo + 6.0), zr(fz) + 12.0), z_dir=(0, 0, 1)).location * extrude(SlotOverall(24.0, 11.0, rotation=90), amount=14.0))
    td, tdeep = THERMO_BORE
    cuts.append(cyl_y(td, out_y(joint + 1.0), out_y(joint - tdeep), cx, zr(cz)))
    cuts += [cyl_y(M6.d + THREAD_DRAW, out_y(joint + 1.0), out_y(joint - 14.0), x, zr(z)) for x, z in CAP_BOLTS_AT]
    cuts.append(cyl_y(M10.d + THREAD_DRAW, out_y(joint + 1.0), out_y(joint - 13.0), sx, zr(sz)))
    cuts.append(cyl_x(rbore, rx - 1.0, rx + rdeep, out_y(ro + s), zr(rz)))
    cuts.append(cyl_x(qbore, qx - qdeep, qx + 1.0, out_y(qo + s), zr(qz)))
    cuts.append(cyl_z(sb, zr(fz) - sl - 1.0, zr(fz) + 16.0, fx, out_y(fo)))
    cuts += [cyl_y(M10.clearance("medium"), out_y(ft + 12.0), out_y(-1.0), x, zr(v)) for x, v in B.OIL_FILTER_BOLTS]
    cuts += [cyl_y(23.5, out_y(ft + 14.0), out_y(ft), x, zr(v)) for x, v in B.OIL_FILTER_BOLTS]      # room for the bolts' heads
    for c in cuts:
        body -= c
    return one(body, "oil filter adaptor")


def filter_parts(parts):
    y0 = FILTER_FACE_Y
    bolts = [cyl_y(M10.clearance("medium"), Y_GASKET - 1, y0 + 1, x, zr(v)) for x, v in B.OIL_FILTER_BOLTS]
    ports = [cyl_y(d, Y_GASKET - 1, y0 + 1, x, zr(v)) for x, v, d in B.OIL_FILTER_PORTS]
    parts["oil filter adaptor gasket"] = one(plate_xz(ADAPTOR_FACE, y0 - TOUCH, Y_GASKET + TOUCH, ADAPTOR_R) - bolts - ports
                                               - [prism(rounded_pocket(q, 3.0), -2.0, 1.0) for q in WINDOWS], "adaptor gasket")
    parts["oil filter adaptor"] = adaptor_casting()
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt(ADAPTOR_BOLT[0], ADAPTOR_BOLT[1], threaded=False)
    for k, (x, v) in enumerate(B.OIL_FILTER_BOLTS, 1):
        parts[f"oil filter adaptor bolt {k}"] = Pos(x, out_y(ADAPTOR_FLANGE_T) - TOUCH, zr(v)) * bolt

    # in the thermostat's bore, from its closed end outward: spring, thermostat, two washers, then the cap's spigot
    cx, cz, joint = CAP_AT[0], CAP_AT[1], CAP_AT[2] + CASTING_SHIFT
    cft, r_bolt, r_mid, tube_d, tube_l, bore, bore_l, bore2, spigot = CAP
    td, tdeep = THERMO_BORE
    hd, hl = THERMOSTAT
    wd, wt = THERMO_WASHER
    o = joint - spigot
    for k in (2, 1):
        o -= TOUCH
        parts[f"oil thermostat washer {k}"] = cyl_y(wd, out_y(o), out_y(o - wt), cx, zr(cz))
        o -= wt
    o -= TOUCH
    parts["oil thermostat"] = cyl_y(hd, out_y(o), out_y(o - hl), cx, zr(cz))
    o -= hl + TOUCH
    floor = joint - tdeep + TOUCH
    spring_od, spring_wire, spring_turns = THERMO_SPRING
    parts["oil thermostat spring"] = Pos(cx, out_y(floor), zr(cz)) * Rot(90, 0, 0) * features.coil_spring(spring_od, spring_wire, o - floor, spring_turns)

    # the cap
    j = joint + TOUCH
    plate = prism(hull([(CAP_BOLTS_AT[0][0], CAP_BOLTS_AT[0][1], r_bolt), (CAP_BOLTS_AT[1][0], CAP_BOLTS_AT[1][1], r_bolt), (cx, cz, r_mid)]), j, j + cft)
    plate = soft(plate, plate.edges().group_by(Axis.Y)[0], (1.0, 0.6), "cap flange")
    rt = tube_d / 2
    tube_ = Polygon((0, 0.5), (rt + 1.8, 0.5), (rt + 1.8, cft), (rt + 0.7, cft + 0.5), (rt, cft + 1.8), (rt, tube_l - 0.8), (rt - 0.8, tube_l), (0, tube_l), align=None)     # with a cast corner at its root
    cap = one(plate + revolve(Plane(origin=(cx, out_y(j), zr(cz)), x_dir=(1, 0, 0), z_dir=(0, 0, -1)) * tube_, Axis((cx, 0, zr(cz)), (0, 1, 0))), "cap")
    cap += cyl_y(td - 0.3, out_y(j + 1.0), out_y(joint - spigot), cx, zr(cz))
    cap -= [cyl_y(M6.clearance("medium"), out_y(j + cft + 1), out_y(j - 1), x, zr(z)) for x, z in CAP_BOLTS_AT]
    cap -= cyl_y(bore, out_y(j + tube_l + 1.0), out_y(j + tube_l - bore_l), cx, zr(cz)) + cyl_y(bore2, out_y(j + tube_l - bore_l + 1.0), out_y(joint - spigot - 1.0), cx, zr(cz))
    ring_r, ring_s = CAP_ORING
    g = joint - spigot / 2
    cap -= cyl_y(td + 1.0, out_y(g + ring_s + 0.1), out_y(g - ring_s - 0.1), cx, zr(cz)) - cyl_y(2 * (ring_r - ring_s) - 0.1, out_y(g + ring_s + 1.0), out_y(g - ring_s - 1.0), cx, zr(cz))
    parts["waxstat adaptor"] = one(cap, "waxstat adaptor")
    parts["waxstat adaptor O-ring"] = Pos(cx, out_y(g), zr(cz)) * Rot(90, 0, 0) * Torus(ring_r, ring_s)
    cap_bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt(CAP_BOLT[0], CAP_BOLT[1], threaded=False)      # head outward
    for k, (x, z) in enumerate(CAP_BOLTS_AT, 1):
        parts[f"waxstat adaptor bolt {k}"] = Pos(x, out_y(j + cft) - TOUCH, zr(z)) * cap_bolt

    # pressure switch beside the cap, from the casting outward: copper washer, adaptor, switch
    sx, sz = SWITCH_AT
    cw, ct = SWITCH_WASHER
    aw, al = SWITCH_ADAPTOR
    hex_af, hex_l, collar_d, collar_l, body_d, body_l, term_w, term_l = SWITCH

    def turn(d, o0, o1):
        return cyl_y(d, out_y(o1), out_y(o0), sx, zr(sz))
    o = joint + TOUCH
    parts["oil pressure switch washer"] = turn(cw, o, o + ct) - turn(M10.d + 0.3, o - 1, o + ct + 1)
    o += ct + TOUCH
    adaptor = turn(aw, o, o + al) + turn(M10.d, joint - 11.0, o + 0.5)
    parts["oil pressure switch adaptor"] = one(adaptor - turn(5.0, joint - 12.0, o + al + 1), "switch adaptor")
    o += al + TOUCH
    hexagon = prism(Pos(sx, sz) * RegularPolygon(hex_af / 2 / math.cos(math.pi / 6), 6), o, o + hex_l)
    cone = extrude(Plane(origin=(sx, out_y(o - 0.01), zr(sz)), z_dir=(0, -1, 0)) * Circle(hex_af / 2 + 0.6), amount=hex_l + 0.02, taper=-9.0)
    switch = one((hexagon & (cone + turn(40.0, o + 1.6, o + hex_l + 1.0))), "switch hexagon")
    o += hex_l
    switch += turn(collar_d, o - 0.5, o + collar_l)
    o += collar_l
    switch += turn(body_d, o - 0.5, o + body_l) - (turn(body_d + 2, o + 2.6, o + 5.0) - turn(body_d - 2.4, o, o + 6.0))
    o += body_l
    blade = box(sx - 0.4, sx + 0.4, out_y(o + term_l), out_y(o - 1.0), zr(sz) - term_w / 2, zr(sz) + term_w / 2)
    blade -= cyl_x(2.4, sx - 2, sx + 2, out_y(o + term_l - 3.8), zr(sz))
    parts["oil pressure switch"] = one(switch + blade, "oil pressure switch")

    fx, fz, fo = FILTER_AT
    fd, fh = FILTER
    sd, sl = RING_STUB[2:4]
    f_top = zr(fz) - TOUCH
    filt = cyl_z(fd, f_top - fh, f_top - 4.0, fx, out_y(fo)) + cyl_z(fd - 7.0, f_top - 6.0, f_top, fx, out_y(fo))                     # the seam at its top stands a little prouder than the rubber ring
    filt = soft(one(filt, "oil filter"), filt.edges().filter_by(GeomType.CIRCLE).sort_by(Axis.Z)[:1], (9.0, 6.0), "filter")
    filt = soft(filt, [e for e in filt.edges().filter_by(GeomType.CIRCLE) if abs(e.radius - fd / 2) < 0.01 and e.center().Z > f_top - 5], (2.0, 1.0), "filter seam")
    parts["oil filter"] = one(filt - cyl_z(sd + 0.4, f_top - sl - 3.0, f_top + 1, fx, out_y(fo)), "oil filter")
    print(f"oil filter: {fd:.0f} x {fh:.0f}, hanging down beside the sump at X = {fx:.0f}, Y = {out_y(fo):.0f}; its bottom is {f_top - fh - SUMP:.0f} above the sump face")


# ----------------------------------------------------------------------------- piston cooling jets
def jet_parts(parts):
    bl, bw, bh = JET_BODY
    bolt = up(fasteners.hex_bolt(E.JET_BOLT[0], E.JET_BOLT[1], threaded=False))
    y_s = -math.sqrt(JET_ARC_R ** 2 - JET_START_Z ** 2)
    if not all(jy - bw / 2 + 0.5 < y_s < jy + bw / 2 - 0.5 for jy in E.JET_Y):
        raise RuntimeError("a jet tube no longer leaves its block inside the block's width")
    a_start = math.degrees(math.atan2(JET_START_Z, y_s)) % 360          # where the tube leaves the block, as an angle about the crank axis
    z_e = math.sqrt(JET_ARC_R ** 2 - JET_END_Y ** 2)
    a_end = math.degrees(math.atan2(z_e, JET_END_Y)) % 360
    if not 0 < a_start - a_end < 120:
        raise RuntimeError("the jet tube's bend has come out the wrong way round")
    ae = math.radians(a_end)
    n = 0
    for w in E.JET_WEBS:
        xw = E.MAIN_X[w]
        for s, jy in zip((1, -1), E.JET_Y):             # +1: the jet for the cylinder in front of this web, -1: for the one behind
            n = 2 * E.JET_WEBS.index(w) + (1 if s > 0 else 2)
            xb = xw + s * E.JET_X
            body = box(xb - bl / 2, xb + bl / 2, jy - bw / 2, jy + bw / 2, ZC - bh, ZC - TOUCH)
            xt = xw + s * JET_TUBE_X
            body += rod((xb, y_s, zr(JET_START_Z)), (xt + s * (JET_TUBE_D / 2 + 0.6), y_s, zr(JET_START_Z)), JET_TUBE_D + 0.6)    # a stub a little thicker than the tube, through the start of the bend
            end = (xt, JET_ARC_R * math.cos(ae), ZC + JET_ARC_R * math.sin(ae))
            profile = Plane(origin=end, x_dir=(1, 0, 0), z_dir=(0, -math.sin(ae), math.cos(ae))) * Circle(JET_TUBE_D / 2)
            body += revolve(profile, Axis((0, 0, ZC), (1, 0, 0)), revolution_arc=a_start - a_end)
            tip = (end[0], end[1] + JET_NOZZLE * math.sin(ae), end[2] - JET_NOZZLE * math.cos(ae))      # on along the bend's own line, up into the bore
            back = (end[0], end[1] - 1.5 * math.sin(ae), end[2] + 1.5 * math.cos(ae))
            body += rod(back, tip, JET_TUBE_D - 0.8)
            body -= cyl_z(hardware.metric(E.JET_BOLT[0]).clearance("medium"), ZC - bh - 1, ZC + 1, xb, jy)
            parts[f"piston cooling jet {n}"] = one(body, "piston cooling jet")
            parts[f"piston cooling jet bolt {n}"] = Pos(xb, jy, ZC - bh - TOUCH) * bolt
    print(f"jets: under main bearing webs {', '.join(str(w + 1) for w in E.JET_WEBS)}; the tubes run up the wall of the crank bay at radius {JET_ARC_R} "
          f"and end {z_e - JET_NOZZLE * math.cos(ae):.0f} mm above the crank axis")


# ----------------------------------------------------------------------------- dipstick
def tup(v):
    return (v.X, v.Y, v.Z)


def along(p, b, d, t0, t1):
    """Cylinder of diameter d on the line p + t b, from t0 to t1."""
    a = p + b * t0
    return Solid.make_cylinder(d / 2, t1 - t0, Plane(origin=tup(a), z_dir=tup(b)))


def dipstick_parts(parts):
    p0, b = B.dipstick_axis()                           # middle of the boss's face, and the drilling's direction into the engine
    od, wall, t_in = E.DIPSTICK_TUBE
    cb_d, cb_depth, bore_d = E.DIPSTICK_BORE
    cx, cy, cz = E.DIPSTICK_CLIP
    sx, sz, sy = E.DIPSTICK_SCREW
    clip = Vector(cx, cy, zr(cz))
    (ax, ay, az), (hx, hy, hz) = DIP_TOP_V5
    bend, top = Vector(ax, ay, zr(az)), Vector(hx, hy, zr(hz))
    end = p0 + b * t_in                                 # the tube's lower end, in the counterbore
    out = p0 - b * DIP_OUT                              # where it turns up toward the bracket
    up_dir = (top - bend).normalized()
    path = [tup(v) for v in (end, out, clip, bend, top)]

    # tube ERR4697 with its bead and its welded bracket
    body = tube(path, od, bend=DIP_BEND)
    bd, bl = DIP_BEAD
    body += along(p0, b, bd, -bl, -TOUCH)
    leg = ((clip - out).normalized() + (bend - clip).normalized()).normalized()
    sod, sl = DIP_SLEEVE
    body += along(clip, leg, sod, -sl / 2, sl / 2)
    aw, at = DIP_ARM
    fw, fh = DIP_FOOT
    body += box(cx - aw / 2, cx + aw / 2, sy + TOUCH, cy - od / 2 - 0.5, zr(cz) - at / 2, zr(cz) + at / 2)
    body += box(sx - fw / 2, sx + fw / 2, sy + TOUCH, sy + at, zr(cz) + at / 2 - fh, zr(cz) + at / 2)
    body -= tube([tup((end + b * 1.0))] + path[1:-1] + [tup((top + up_dir * 1.0))], od - 2 * wall, bend=DIP_BEND)
    body -= cyl_y(M8.clearance("medium"), sy - 1, sy + at + 1, sx, zr(sz))
    parts["oil dipstick tube"] = one(body, "oil dipstick tube")
    s_r, s_in = DIP_ORING
    parts["oil dipstick tube O-ring"] = Plane(origin=tup((p0 + b * s_in)), z_dir=tup(b)).location * Torus(od / 2 + s_r + TOUCH, s_r)
    if od / 2 + 2 * s_r + TOUCH >= cb_d / 2:
        raise RuntimeError("the dipstick tube's O-ring does not fit its counterbore")
    parts["oil dipstick tube screw"] = Pos(sx, sy + at + TOUCH, zr(sz)) * Rot(-90, 0, 0) * fasteners.hex_flange_bolt(DIP_SCREW[0], DIP_SCREW[1], threaded=False)   # head outward

    # the stick: round where it follows the tube, a flat blade from the drilling down into the well
    sd, bw, bt = DIP_STICK
    flat_t = cb_depth + 2.0
    stick = tube([tup(v) for v in (top, bend, clip, out, p0 + b * flat_t)], sd, bend=DIP_BEND)
    t_tip = (zr(E.DIPSTICK_TIP) - p0.Z) / b.Z
    w = b.cross(Vector(0, 0, 1)).normalized()           # across the blade: level, square to the drilling
    n = b.cross(w).normalized()
    mid = p0 + b * ((flat_t - 1.0 + t_tip) / 2)
    blade = Plane(origin=tup(mid), x_dir=tup(w), z_dir=tup(b)).location * Box(bw, bt, t_tip - flat_t + 1.0)
    tip = p0 + b * t_tip
    corners = [e for e in blade.edges() if abs((e.center() - tip).dot(b)) < 0.1 and abs(e.tangent_at(0).dot(n)) > 0.99]
    blade = fillet(corners, bw / 2 - 0.6)
    md, ml = DIP_MARK
    for zm in E.DIPSTICK_MARKS:
        tm = (zr(zm) - p0.Z) / b.Z
        for s in (-1, 1):
            c = p0 + b * tm + w * (s * bw / 2)
            blade -= Plane(origin=tup(c), x_dir=tup(w), z_dir=tup(b)).location * Box(2 * md, bt + 1.0, ml)
    parts["oil dipstick blade"] = one(stick + blade, "oil dipstick blade")

    # rubber cap over the tube's top, and the yellow handle on it
    cod, cl, ctop = DIP_CAP
    cap = along(top, up_dir, cod, -(cl - ctop), ctop) + along(top, up_dir, cod + 2.0, ctop - 2.0, ctop)
    cap -= along(top, up_dir, od + 0.08, -(cl - ctop) - 1.0, TOUCH)
    parts["oil dipstick cap"] = one(cap, "oil dipstick cap")
    tw, th, tt, nd, nl, lean = DIP_HANDLE
    across = (Vector(0, 1, 0) - up_dir * up_dir.Y).normalized()
    back = Vector(-1, 0, 0)
    back = (back - up_dir * back.dot(up_dir) - across * back.dot(across)).normalized()
    r = up_dir * math.cos(math.radians(lean)) + back * math.sin(math.radians(lean))
    face = across.cross(r).normalized()                 # the tab's face: forward and up
    neck_top = top + up_dir * (ctop + nl)
    centre = neck_top + r * (th / 2 - 2.0)
    tab = extrude(Plane(origin=tup((centre - face * (tt / 2))), x_dir=tup(across), z_dir=tup(face)) * RectangleRounded(tw, th, 5.0), amount=tt)
    try:
        tab = fillet(tab.edges(), 1.0)
    except Exception:                                   # noqa: BLE001  (a finish, not a fit)
        pass
    tab -= extrude(Plane(origin=tup((centre + face * (tt / 2 - 0.8))), x_dir=tup(across), z_dir=tup(face)) * RectangleRounded(tw - 10.0, th - 8.0, 3.0), amount=2.0)
    handle = tab + along(top, up_dir, nd, ctop + TOUCH, ctop + nl + 1.0)
    parts["oil dipstick handle"] = one(handle, "oil dipstick handle")

    # what it clears
    pts = [p0 + b * t for t in range(int(flat_t), int(t_tip) + 1)]
    inside = [p for p in pts if abs(p.Y) < B.MOUTH_HALF_W and p.Z > SUMP]
    near = min(math.hypot(p.Y, p.Z - ZC) for p in inside) - bw / 2
    wall_x = WELL_X[1] - SUMP_T - math.tan(math.radians(PAN_DRAFT)) * (SUMP - TRAY[0] - tip.Z)
    length = sum((Vector(*path[i + 1]) - Vector(*path[i])).length for i in range(len(path) - 1))
    print(f"dipstick: tube about {length:.0f} long (bends not taken off), enters the boss at {p0.X:.0f}, {p0.Y:.0f}, {p0.Z - ZC:.0f} above the crank; "
          f"stick about {length - t_in + t_tip:.0f} below the cap; blade at least {near:.0f} from the crank axis in the crankcase; "
          f"tip {tip.Z - (SUMP - WELL):.0f} above the well's floor and {wall_x - tip.X - bw / 2:.0f} behind its front wall; "
          f"marks at {E.DIPSTICK_MARKS[0]:.0f} and {E.DIPSTICK_MARKS[1]:.0f} ({TRAY[0] + E.DIPSTICK_MARKS[0] - E.SUMP_FACE:.0f} and {TRAY[0] + E.DIPSTICK_MARKS[1] - E.SUMP_FACE:.0f} over the tray's floor)")


# ----------------------------------------------------------------------------- assembly
GROUPS = {"pump": pump_parts, "sump": sump_parts, "pickup": pickup_parts, "drain": drain_parts, "filter": filter_parts, "jets": jet_parts, "dipstick": dipstick_parts}
COARSE = ("sump", "oil filter adaptor", "waxstat adaptor", "oil filter")
OTHERS = ("01 block", "02 crank and pistons", "03 valve gear", "04 head", "05 timing case", "07 cooling", "08 fuel", "09 manifolds", "10 ancillaries")


def newest(section):
    """The newest finished version folder of a section (one that has a .fsass)."""
    done = [v for v in (ENGINE / section).iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
    return max(done, key=lambda v: int(v.name[1:])) if done else None


def build(folder, groups):
    """Build the named groups and write their parts. The groups do not depend on each other: they can run side by side."""
    for g in groups:
        parts = {}
        GROUPS[g](parts)
        for name, shape in parts.items():
            if name in COARSE:            # many small rounded faces: a finer mesh would only be heavier
                export.save(name, shape, folder, tolerance=0.03, angular_tolerance=0.15)
            else:
                export.save(name, shape, folder, tolerance=0.01)


def assembly(folder):
    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"oil pump inner rotor": "#8d9399", "oil pump outer rotor": "#6f757c", "oil pump cover plate": "#3d4246", "oil pump cover screw": "#c9a44a",
              "relief valve plug": "#c9a44a", "relief valve plunger": "#d5d8dc", "relief valve spring": "#33363a",
              "sump": "#2a2c2f", "sump screw": "#c9a44a", "sump drain plug": "#c9ccd1", "sump drain plug washer": "#c8743c",
              "oil pick-up pipe": "#aeb3b9", "oil pick-up O-ring": "#1f2123", "oil pick-up flange screw": "#c9a44a", "oil pick-up bracket bolt": "#c9a44a",
              "oil drain pipe": "#aeb3b9", "oil drain pipe gasket": "#6fa8a0", "oil drain pipe bolt": "#c9a44a",
              "breather drain pipe": "#aeb3b9", "breather drain pipe gasket": "#6fa8a0", "breather drain pipe bolt": "#c9a44a",
              "oil filter adaptor": "#b9bcc0", "oil filter adaptor gasket": "#6fa8a0", "oil filter adaptor bolt": "#c9a44a",
              "oil thermostat": "#c8a24a", "oil thermostat spring": "#33363a", "oil thermostat washer": "#d5d8dc",
              "waxstat adaptor": "#c4c7cb", "waxstat adaptor O-ring": "#1f2123", "waxstat adaptor bolt": "#c9ccd1",
              "oil pressure switch": "#2f86b0", "oil pressure switch adaptor": "#c9ccd1", "oil pressure switch washer": "#c8743c",
              "oil filter": "#e8e9ea", "piston cooling jet": "#8d9399", "piston cooling jet bolt": "#c9a44a",
              "oil dipstick tube": "#aeb3b9", "oil dipstick tube O-ring": "#1f2123", "oil dipstick tube screw": "#c9a44a",
              "oil dipstick blade": "#d5d8dc", "oil dipstick cap": "#1f2123", "oil dipstick handle": "#f2c200"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "oil system.fsass").write_text(json.dumps({"name": "300Tdi oil system v6", "parts": rows}, indent=1))


def main(folder, args):
    groups = [a for a in args if a in GROUPS]
    if groups:
        build(folder, groups)
        return 0
    if "check" not in args:
        build(folder, GROUPS)
    assembly(folder)
    _, problems = export.check(folder)
    for other in [newest(s) for s in OTHERS]:
        if other is not None:
            print(f"\nagainst {other.parent.name} {other.name}:")
            problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE, sys.argv[1:]))
