"""300Tdi engine, section 6, version 5: the oil system.

What changed from v4: the dipstick's top only. The photo check of 2026-12-10 (reference photos
drawn through fitted cameras, engine_300tdi/tools/photocheck.py) put the real handle higher and
further in than v4: about 50 mm higher on the owner's engine (his belt-drive photos, low
confidence), 36 mm higher and 17 mm inboard on the blue-floor engine (two views, 60 degrees
apart), about 20 mm inboard on another stock engine. The inlet manifold of section 9 v7, redrawn in
the same check, also puts its intake spigot just over v4's handle. v5 raises the tube's top end
40 mm and moves it 15 mm inboard (its last bend 6 mm); the rest of the tube, its bracket and the
stick's blade are as in v4. v5 is checked against block v13, crank train v6, valve gear v4, head
v7, timing case v6, cooling v3, fuel v3 and manifolds v7.

What changed in v4 (still in): the breather drain pipe. v3 stood its open end straight up under the
fuel lift pump's flange, 13 mm below it, where no hose could be pushed on. It now leaves the oval
port as before, slants back and outward under the pump, and stands up behind the pump's flange,
where the cyclone breather's drain hose (section 9 v6) comes down to it. The route is an estimate:
no photo found shows the pipe, only its two ends are known (the port, and a hose from the cyclone).
v4 is checked against block v13, crank train v6, valve gear v4, head v7, timing case v6, cooling
v3 and fuel v3.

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

What changed in v2 (still in): shapes only (same parts, same places).
    sump     a pressed pan now: rounded where the walls meet the floors, the front of the well
             slopes up to the shallow part, and the well is a little narrower than the pan.
    adaptor  the oil filter adaptor's body, arm and thermostat housing are rounded, its flange
             and gasket have rounded corners (so has the face on block v10).
v2 was checked against block v10, head v3 and timing case v4.

    python "engine_300tdi/06 oil system/v5/oil_system.py"

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. Heights in the
parameter block are relative to the crank axis. The generator ends with partlib's check of this
folder and a check of its parts against block v9, crank train v4, valve gear v4, head v2 and timing
case v3 (those three versions were made for this section: tapped holes, the pump pocket, the
relief valve bore, the front main journal).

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
    photos    rotor teeth; the cover plate; the pick-up pipe's run down the manifold side with the
              strainer under main cap 4; the sump's deep well at the rear; the shape of a jet
Still not real: every size. The rotors' tooth shape (a plain wave, drawn with more play than
the real 0.05 mm) and their drive (the real inner rotor is turned by flats on the crank); the
sump's depths; the filter adaptor (a plain block with the right fittings in guessed places; its
oil cooler unions are stubs); the oil filter's size; where exactly the jets sit and how their
tubes run. Pipes are drawn solid.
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
from shapely.geometry import LineString, Point as SPoint, Polygon as SPolygon  # noqa: E402
from shapely.ops import unary_union  # noqa: E402
from partlib import export, fasteners, features, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

BLOCK = ENGINE / "01 block" / "v13"
CRANK_TRAIN = ENGINE / "02 crank and pistons" / "v6"
VALVE_GEAR = ENGINE / "03 valve gear" / "v4"
HEAD = ENGINE / "04 head" / "v7"
TIMING = ENGINE / "05 timing case" / "v6"
COOLING = ENGINE / "07 cooling" / "v3"
FUEL = ENGINE / "08 fuel" / "v3"
MANIFOLDS = ENGINE / "09 manifolds" / "v7"

# ----------------------------- PARAMETERS (mm) -----------------------------
CRANK_DEG = 0.0             # crank angle shown (keep it the same as the crank train's)
# oil pump
ROTOR_ROOT_WALL = 6.0       # [E] metal between the inner rotor's bore and the bottom of its teeth
ROTOR_PLAY = 0.3            # [E] play drawn between the two rotors' teeth (the manual: 0.025 to 0.075)
ROTOR_END = 0.05            # [E] play drawn at each end of the rotors (the manual: 0.026 to 0.135 in all)
PLATE_CORNER_R = 5.0        # [P] rounding of the cover plate's seven corners
PLUNGER = (10.9, 18.0, 2.0, 7.8)        # [E] relief valve plunger, a cup: diameter, length, thickness of its end, bore
RELIEF_SPRING = (7.2, 1.2, 14.0)        # [E] relief valve spring: outside diameter, wire, coils (free length 68 [M])
# sump
SUMP_OUTLINE = ((-250.0, -133.0), (252.0, -133.0), (252.0, -95.0), (298.0, -95.0), (298.0, 81.0), (252.0, 81.0), (252.0, 133.0), (-250.0, 133.0))   # [P+E] outside of its flange, (X, Y): round the block's sump face and the housing's
SUMP_CORNER_R = 8.0         # [E]
PAN_X = (-212.0, 256.0)     # [E] inside of the pan along the engine: from just ahead of the rear main cap to under the housing
PAN_Y = 104.0               # [E] inside half width (the block's crankcase mouth is 105.5)
PAN_R = 20.0                # [P] corner radius of the pan in plan
WELL_X = (-212.0, 20.0)     # [P] the deep well at the rear: about half the length
SHALLOW = 60.0              # [P] depth of the shallow front part below the sump face (0.4 of the well in the photo)
WELL = 150.0                # [E] depth of the well
SUMP_T = 2.0                # [E] sheet thickness
FLOOR_R = 10.0              # [E] bend between the walls and the floors, outside
WELL_INSET = 3.0            # [E] the well's side and rear walls stand this far inside the pan's
WELL_SLOPE = 45.0           # [P] the well's front wall slopes forward this far on its way up to the shallow floor
SUMP_FLANGE_T = 3.0         # [E] flange thickness
SUMP_SCREW = ("M8", 16)     # [C] FS108161, 22 off [M]
DRAIN = (-170.0, 19.0)      # [P] drain plug: along the engine, and above the well's floor; on the manifold side of the well
DRAIN_PLUG = ("M14", 12)    # [C] UAM2857: M14
DRAIN_BOSS = (28.0, 8.0)    # [E] boss welded inside the well for the plug: diameter, thickness
DRAIN_WASHER = (22.0, 1.5)  # [E] washer UAM2957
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
BREATHER_PIPE_END = (-50.0, -144.0, 134.0, 186.0)   # [E] its upright end behind the lift pump's flange (v4): X, Y, height where the upright starts, height of its open end
BREATHER_FLANGE = (4.0, 20.0, 26.0, 0.8)   # [E] flange thickness, ear diameter, middle diameter, gasket thickness
# oil filter adaptor
ADAPTOR_FLANGE_T = 10.0     # [E]
ADAPTOR_R = 6.0             # [E] rounding of the adaptor's body and arm, and of its flange's corners
ADAPTOR_GASKET_T = 0.8      # [E] gasket ERR3283
ADAPTOR_BOLT = ("M10", 30)  # [C] FS110301, four [M]
ADAPTOR_BODY = (98.0, 134.0, 58.0, 117.0, 52.0)   # [E] the body on the flange: X0, X1, bottom, top (inside the flange's outline), how far it stands out
ADAPTOR_ARM = (38.0, 64.0, 100.0)       # [E] the arm that carries the filter seat: bottom, top, how far out it reaches
FILTER_SEAT = (98.0, 10.0, 113.0, 53.0)   # [E] filter seat, facing down: diameter, thickness, X, how far out from the flange its middle is
FILTER_SPIGOT = (19.0, 14.0)            # [E] threaded spigot the filter screws onto (3/4 in UNF on most such filters)
FILTER = (93.0, 142.0)      # [E] oil filter ERR3340: diameter, height
TOWER = (34.0, 20.0, 100.0, 31.0, 86.0, 160.0)   # [D+E] the thermostat's housing, along the engine: outside, bore, height, how far out from the flange, rear end, front end
THERMOSTAT = (19.6, 30.0)   # [E] thermostat ERC5923: diameter, length
THERMO_SPRING = (17.0, 1.6, 4.5)        # [E] spring ERC3727 behind it: outside, wire, coils
THERMO_WASHER = (19.5, 1.0)             # [E] the two washers ERC3725
CAP = (6.0, 22.0, 26.0, 16.0, 18.0, 12.0, 8.0)   # [D+E] thermostat cap ("waxstat adaptor" ERR2241): flange thickness, bolt distance from the middle, hex body across, its length, union diameter, union length, spigot length
CAP_BOLT = ("M6", 16)       # [C] FS106167, two [M]
CAP_ORING = (8.6, 1.2)      # [C] O-ring ERC5913: ring radius, section radius [E]
SWITCH_AT = (116.0, 82.0)   # [E] oil pressure switch: X, height; it points outward from the body
SWITCH = (24.0, 12.0, 20.0, 18.0, 6.3, 8.0)   # [E] switch PRC6387: hexagon across, hexagon length, body diameter, body length, terminal width, terminal length
SWITCH_ADAPTOR = (17.0, 10.0)           # [E] adaptor LQS105070 between switch and casting: across, length
SWITCH_WASHER = (16.0, 1.5)             # [E] copper washer ADU6847
UNION = (18.0, 12.0, 70.0)  # [E] second oil cooler union, on the rear end of the body: diameter, length, height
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


def face_xz(points, y0, y1):
    """A polygon given as (X, Z above the crank) on the cam-side face, as a plate from y0 to y1."""
    face = Face(Wire.make_polygon([(x, y0, zr(v)) for x, v in points]))
    return extrude(face, amount=abs(y1 - y0), dir=(0, 1 if y1 > y0 else -1, 0))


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


def ell_block(x0, x1, y_face, out_body, out_arm, z_arm0, z_arm1, z_top, r):
    """The adaptor's body and arm as one rounded casting: seen from the front an L lying against
    the flange's outer face (y_face), tall for out_body, then an arm from z_arm0 to z_arm1 out to
    out_arm. It runs 7.5 mm into the flange so that its rounded ends start inside it."""
    y_in = y_face + 7.5
    sk = Polygon((y_in, z_top), (y_face - out_body, z_top), (y_face - out_body, z_arm1), (y_face - out_arm, z_arm1),
                 (y_face - out_arm, z_arm0), (y_in, z_arm0), align=None)
    sk = fillet([v for v in sk.vertices() if v.X < y_face - 1.0], r + 1.5)
    body = on_face(sk, x0, x1 - x0)
    return fillet(list(body.edges().group_by(Axis.X)[0]) + list(body.edges().group_by(Axis.X)[-1]), r)


def tub(x0, x1, half, r_plan, z_floor, z_top, r_floor, x1_top=None):
    """An open-topped pan as a solid: rounded in plan, the bend to its floor rounded. With x1_top
    its front wall slopes from x1 at the floor to x1_top at the top."""
    def section(xa, xb, z):
        return Pos((xa + xb) / 2, 0, z) * RectangleRounded(xb - xa, 2 * half, r_plan)
    if x1_top is None:
        body = extrude(section(x0, x1, z_floor), amount=z_top - z_floor, dir=(0, 0, 1))
    else:
        body = loft([section(x0, x1, z_floor), section(x0, x1_top, z_top)], ruled=True)
    return one(fillet(body.edges().group_by(Axis.Z)[0], r_floor), "pan")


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
def sump_parts(parts):
    top = SUMP - E.SUMP_SEALANT_T                       # the flange's top face: the sealant fills the gap
    flange2 = SPolygon(SUMP_OUTLINE).buffer(-SUMP_CORNER_R, quad_segs=16).buffer(SUMP_CORNER_R, quad_segs=16)
    pan2 = rounded([(PAN_X[0], -PAN_Y), (PAN_X[1], -PAN_Y), (PAN_X[1], PAN_Y), (PAN_X[0], PAN_Y)], PAN_R)
    well2 = rounded([(WELL_X[0], -PAN_Y), (WELL_X[1], -PAN_Y), (WELL_X[1], PAN_Y), (WELL_X[0], PAN_Y)], PAN_R)
    z_shallow, z_well = SUMP - SHALLOW, SUMP - WELL     # inside floors
    t = SUMP_T
    wy = PAN_Y - WELL_INSET                             # inside half width of the well
    wx0 = WELL_X[0] + WELL_INSET
    k = WELL_SLOPE / (WELL - SHALLOW)                   # the front wall's slope: forward per mm of rise
    x_out = WELL_X[1] + t * (math.hypot(1.0, k) - k)    # outside of that wall at the outside floor's height (the sheet is t thick square to the slope)
    body = slab(flange2, top - SUMP_FLANGE_T, top)
    body += tub(PAN_X[0] - t, PAN_X[1] + t, PAN_Y + t, PAN_R + t, z_shallow - t, top, FLOOR_R)
    body += tub(wx0 - t, x_out, wy + t, PAN_R + t, z_well - t, top, FLOOR_R, x1_top=x_out + k * (top - z_well + t))
    dx, dup = DRAIN
    bd, bt = DRAIN_BOSS
    dz = z_well + dup
    one(body, "sump outside")
    body -= tub(PAN_X[0], PAN_X[1], PAN_Y, PAN_R, z_shallow, top + 1, FLOOR_R - t)
    body -= tub(wx0, WELL_X[1], wy, PAN_R, z_well, top + 1, FLOOR_R - t, x1_top=WELL_X[1] + k * (top + 1 - z_well))
    body += cyl_y(bd, wy - bt, wy + 0.5, dx, dz)                                   # boss inside the well for the drain plug
    plug = hardware.metric(DRAIN_PLUG[0])
    body -= cyl_y(plug.d + THREAD_DRAW, wy - bt - 1, wy + t + 1, dx, dz)
    screws = list(E.SUMP_BOLTS_BLOCK) + [E.SUMP_BOLT_REAR_CAP] + list(E.SUMP_BOLTS_HOUSING)
    land = flange2.difference(pan2.buffer(SUMP_T + 0.5))
    for x, y in screws:
        if not land.contains(disc((x, y), M8.clearance("medium") + 2.0)):
            raise RuntimeError(f"the sump screw at ({x}, {y}) is not on the sump's flange")
    body -= [cyl_z(M8.clearance("medium"), top - SUMP_FLANGE_T - 1, top + 1, x, y) for x, y in screws]
    parts["sump"] = one(body, "sump")
    screw = up(fasteners.hex_flange_bolt(SUMP_SCREW[0], SUMP_SCREW[1], threaded=False))
    for k, (x, y) in enumerate(screws, 1):
        parts[f"sump screw {k}"] = Pos(x, y, top - SUMP_FLANGE_T - TOUCH) * screw
    wd, wt = DRAIN_WASHER
    y_out = wy + SUMP_T
    parts["sump drain plug washer"] = cyl_y(wd, y_out + TOUCH, y_out + wt, dx, dz) - cyl_y(plug.d + 0.5, y_out - 1, y_out + wt + 1, dx, dz)
    parts["sump drain plug"] = Pos(dx, y_out + wt + TOUCH, dz) * Rot(-90, 0, 0) * fasteners.hex_bolt(DRAIN_PLUG[0], DRAIN_PLUG[1], threaded=False)   # head outward
    volume = (well2.area * (z_shallow - z_well) + pan2.area * 16.0) / 1e6
    print(f"sump: flange {flange2.bounds[2] - flange2.bounds[0]:.0f} x {flange2.bounds[3] - flange2.bounds[1]:.0f}, shallow part {SHALLOW:.0f} deep, well {WELL:.0f} deep; "
          f"{len(screws)} screws reach {SUMP_SCREW[1] - SUMP_FLANGE_T - E.SUMP_SEALANT_T:.1f} into the block, the rear cap and the housing; "
          f"holds {volume:.1f} litres with the oil 16 mm over the shallow floor (the engine takes about 5.8 without the filter)")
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
def filter_parts(parts):
    y0 = FILTER_FACE_Y
    y_g = y0 - ADAPTOR_GASKET_T                         # outer face of the gasket
    y_f = y_g - ADAPTOR_FLANGE_T                        # outer face of the flange
    bolt_d = M10.clearance("medium")
    bolts = [cyl_y(bolt_d, y_f - 1, y0 + 1, x, zr(v)) for x, v in B.OIL_FILTER_BOLTS]
    ports = [cyl_y(d, y_g - 1, y0 + 1, x, zr(v)) for x, v, d in B.OIL_FILTER_PORTS]
    parts["oil filter adaptor gasket"] = one(plate_xz(B.OIL_FILTER_FACE, y0 - TOUCH, y_g + TOUCH, ADAPTOR_R) - bolts - ports, "adaptor gasket")

    bx0, bx1, bz0, bz1, bout = ADAPTOR_BODY
    az0, az1, aout = ADAPTOR_ARM
    sd, st, sx, sout = FILTER_SEAT
    td, tbore, tz, tout, tx0, tx1 = TOWER
    seat_y, tower_y = y_f - sout, y_f - tout
    seat_top = zr(az0) + 3.0
    body = plate_xz(B.OIL_FILTER_FACE, y_g - TOUCH, y_f, ADAPTOR_R)
    body += ell_block(bx0, bx1, y_f, bout, aout, zr(az0), zr(az1), zr(bz1), ADAPTOR_R)
    seat = cyl_z(sd, seat_top - st, seat_top, sx, seat_y)
    body += fillet(seat.edges().group_by(Axis.Z)[-1], 3.0)
    spd, spl = FILTER_SPIGOT
    body += cyl_z(spd, seat_top - st - spl, seat_top - st + 1, sx, seat_y)
    tower = cyl_x(td, tx0, tx1, tower_y, zr(tz))
    body += fillet(tower.edges().group_by(Axis.X)[0], 8.0)                                         # its closed rear end is domed
    cft, cbolt, chex, chl, ud, ul, cspig = CAP
    body += [cyl_x(14.0, tx1 - 12.0, tx1, tower_y, zr(tz + s * cbolt)) for s in (-1, 1)]            # ears the cap's two bolts screw into
    ud2, ul2, uz = UNION
    body += cyl_x(ud2, bx0 - ul2, bx0 + 1, y_f - bout / 2, zr(uz))                                 # second oil cooler union, rear end
    one(body, "adaptor outside")
    sw_x, sw_z = SWITCH_AT
    y_body = y_f - bout                                 # outer face of the body
    cuts = bolts + [cyl_y(d, y_f - 12.0, y0 + 1, x, zr(v)) for x, v, d in B.OIL_FILTER_PORTS]
    cuts.append(cyl_x(tbore, tx0 + 14.0, tx1 + 1, tower_y, zr(tz)))                                 # the thermostat's bore, open at the front
    cuts += [cyl_x(M6.d + THREAD_DRAW, tx1 - 11.0, tx1 + 1, tower_y, zr(tz + s * cbolt)) for s in (-1, 1)]
    cuts.append(cyl_x(ud2 - 8.0, bx0 - ul2 - 1, bx0 + 6.0, y_f - bout / 2, zr(uz)))
    cuts.append(cyl_z(spd - 9.0, seat_top - st - spl - 1, seat_top + 4.0, sx, seat_y))
    cuts.append(cyl_y(M10.d + THREAD_DRAW, y_body - 1, y_body + 10.0, sw_x, zr(sw_z)))
    body -= cuts
    parts["oil filter adaptor"] = one(body, "oil filter adaptor")
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt(ADAPTOR_BOLT[0], ADAPTOR_BOLT[1], threaded=False)
    for k, (x, v) in enumerate(B.OIL_FILTER_BOLTS, 1):
        parts[f"oil filter adaptor bolt {k}"] = Pos(x, y_f - TOUCH, zr(v)) * bolt

    # in the thermostat's bore, from its closed end forward: spring, thermostat, two washers, then the cap's spigot
    hd, hl = THERMOSTAT
    wd, wt = THERMO_WASHER
    spring_od, spring_wire, spring_turns = THERMO_SPRING
    x_cap = tx1 + TOUCH                                 # back face of the cap's flange
    x = x_cap - cspig - TOUCH
    for k in (2, 1):
        parts[f"oil thermostat washer {k}"] = cyl_x(wd, x - wt, x, tower_y, zr(tz))
        x -= wt + TOUCH
    parts["oil thermostat"] = cyl_x(hd, x - hl, x, tower_y, zr(tz))
    x -= hl + TOUCH
    floor = tx0 + 14.0 + TOUCH
    parts["oil thermostat spring"] = Pos(floor, tower_y, zr(tz)) * Rot(0, 90, 0) * features.coil_spring(spring_od, spring_wire, x - floor, spring_turns)
    ring_r, ring_s = CAP_ORING
    cap2 = unary_union([disc((tower_y, tz), td), disc((tower_y, tz - cbolt), 14.0), disc((tower_y, tz + cbolt), 14.0),
                        LineString([(tower_y, tz - cbolt), (tower_y, tz + cbolt)]).buffer(6.0)])
    cap = ext_x(cap2, x_cap, x_cap + cft)
    hexagon = extrude(Plane(origin=(x_cap + cft - 1, tower_y, zr(tz)), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * RegularPolygon(chex / 2 / math.cos(math.pi / 6), 6), amount=chl + 1, dir=(1, 0, 0))
    cap += hexagon + cyl_x(ud, x_cap + cft + chl - 1, x_cap + cft + chl + ul, tower_y, zr(tz)) + cyl_x(tbore - 0.3, x_cap - cspig, x_cap + 1, tower_y, zr(tz))
    groove_x = x_cap - cspig / 2
    cap -= [cyl_x(M6.clearance("medium"), x_cap - 1, x_cap + cft + 1, tower_y, zr(tz + s * cbolt)) for s in (-1, 1)]
    cap -= cyl_x(ud - 8.0, x_cap - cspig - 1, x_cap + cft + chl + ul + 1, tower_y, zr(tz))
    cap -= cyl_x(tbore + 1.0, groove_x - ring_s - 0.1, groove_x + ring_s + 0.1, tower_y, zr(tz)) - cyl_x(2 * (ring_r - ring_s) - 0.1, groove_x - ring_s - 1, groove_x + ring_s + 1, tower_y, zr(tz))
    parts["waxstat adaptor"] = one(cap, "waxstat adaptor")
    parts["waxstat adaptor O-ring"] = Pos(groove_x, tower_y, zr(tz)) * Rot(0, 90, 0) * Torus(ring_r, ring_s)
    cap_bolt = Rot(0, 90, 0) * fasteners.hex_bolt(CAP_BOLT[0], CAP_BOLT[1], threaded=False)             # head to the front
    for k, s in enumerate((1, -1), 1):
        parts[f"waxstat adaptor bolt {k}"] = Pos(x_cap + cft + TOUCH, tower_y, zr(tz + s * cbolt)) * cap_bolt

    # pressure switch, pointing outward: adaptor, copper washer, switch
    aw, al = SWITCH_ADAPTOR
    cw, ct = SWITCH_WASHER
    hex_af, hex_l, body_d, body_l, term_w, term_l = SWITCH

    def hex_y(across, ya, yb, hole=0.0):
        """Hexagon bar along Y between ya and yb (ya nearer the engine), at the switch's place."""
        prism = extrude(Plane(origin=(sw_x, ya, zr(sw_z)), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * RegularPolygon(across / 2 / math.cos(math.pi / 6), 6), amount=abs(yb - ya), dir=(0, -1, 0))
        return prism - cyl_y(hole, yb - 1, ya + 1, sw_x, zr(sw_z)) if hole else prism

    y = y_body - TOUCH
    adaptor = hex_y(aw, y, y - al, hole=6.0) + (cyl_y(M10.d, y - 0.5, y + 8.0, sw_x, zr(sw_z)) - cyl_y(6.0, y - 1, y + 9.0, sw_x, zr(sw_z)))
    parts["oil pressure switch adaptor"] = one(adaptor, "switch adaptor")
    y -= al + TOUCH
    parts["oil pressure switch washer"] = cyl_y(cw, y - ct, y, sw_x, zr(sw_z)) - cyl_y(10.3, y - ct - 1, y + 1, sw_x, zr(sw_z))
    y -= ct + TOUCH
    switch = hex_y(hex_af, y, y - hex_l) + cyl_y(body_d, y - hex_l - body_l, y - hex_l + 1, sw_x, zr(sw_z)) \
        + box(sw_x - term_w / 2, sw_x + term_w / 2, y - hex_l - body_l - term_l, y - hex_l - body_l + 1, zr(sw_z) - 0.4, zr(sw_z) + 0.4)
    parts["oil pressure switch"] = one(switch, "oil pressure switch")

    fd, fh = FILTER
    f_top = seat_top - st - TOUCH
    filt = cyl_z(fd, f_top - fh, f_top, sx, seat_y) - cyl_z(spd + 0.4, f_top - spl - 3.0, f_top + 1, sx, seat_y)
    filt = fillet(filt.edges().filter_by(GeomType.CIRCLE).sort_by(Axis.Z)[0], 8.0)                       # rounded bottom
    parts["oil filter"] = one(filt, "oil filter")
    print(f"oil filter: {fd:.0f} x {fh:.0f}, hanging down beside the sump at X = {sx:.0f}, Y = {seat_y:.0f}; its bottom is {SUMP - (f_top - fh):.0f} below the sump face")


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
    wall_x = WELL_X[1] + WELL_SLOPE / (WELL - SHALLOW) * (tip.Z - (SUMP - WELL))
    length = sum((Vector(*path[i + 1]) - Vector(*path[i])).length for i in range(len(path) - 1))
    print(f"dipstick: tube about {length:.0f} long (bends not taken off), enters the boss at {p0.X:.0f}, {p0.Y:.0f}, {p0.Z - ZC:.0f} above the crank; "
          f"stick about {length - t_in + t_tip:.0f} below the cap; blade at least {near:.0f} from the crank axis in the crankcase; "
          f"tip {tip.Z - (SUMP - WELL):.0f} above the well's floor and {wall_x - tip.X - bw / 2:.0f} behind its sloping front; "
          f"marks at {E.DIPSTICK_MARKS[0]:.0f} and {E.DIPSTICK_MARKS[1]:.0f} ({SHALLOW + E.DIPSTICK_MARKS[0] - E.SUMP_FACE:.0f} and {SHALLOW + E.DIPSTICK_MARKS[1] - E.SUMP_FACE:.0f} over the shallow floor)")


# ----------------------------------------------------------------------------- assembly
def main(folder):
    parts = {}
    pump_parts(parts)
    sump_parts(parts)
    pickup_parts(parts)
    drain_parts(parts)
    filter_parts(parts)
    jet_parts(parts)
    dipstick_parts(parts)

    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=0.03 if name in ("sump", "oil filter adaptor") else 0.01)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"oil pump inner rotor": "#8d9399", "oil pump outer rotor": "#6f757c", "oil pump cover plate": "#3d4246", "oil pump cover screw": "#c9a44a",
              "relief valve plug": "#c9a44a", "relief valve plunger": "#d5d8dc", "relief valve spring": "#33363a",
              "sump": "#2a2c2f", "sump screw": "#c9a44a", "sump drain plug": "#c9ccd1", "sump drain plug washer": "#c8743c",
              "oil pick-up pipe": "#aeb3b9", "oil pick-up O-ring": "#1f2123", "oil pick-up flange screw": "#c9a44a", "oil pick-up bracket bolt": "#c9a44a",
              "oil drain pipe": "#aeb3b9", "oil drain pipe gasket": "#6fa8a0", "oil drain pipe bolt": "#c9a44a",
              "breather drain pipe": "#aeb3b9", "breather drain pipe gasket": "#6fa8a0", "breather drain pipe bolt": "#c9a44a",
              "oil filter adaptor": "#b9bcc0", "oil filter adaptor gasket": "#6fa8a0", "oil filter adaptor bolt": "#c9a44a",
              "oil thermostat": "#c8a24a", "oil thermostat spring": "#33363a", "oil thermostat washer": "#d5d8dc",
              "waxstat adaptor": "#c4c7cb", "waxstat adaptor O-ring": "#1f2123", "waxstat adaptor bolt": "#c9a44a",
              "oil pressure switch": "#3f6fb0", "oil pressure switch adaptor": "#c8a24a", "oil pressure switch washer": "#c8743c",
              "oil filter": "#e8e9ea", "piston cooling jet": "#8d9399", "piston cooling jet bolt": "#c9a44a",
              "oil dipstick tube": "#aeb3b9", "oil dipstick tube O-ring": "#1f2123", "oil dipstick tube screw": "#c9a44a",
              "oil dipstick blade": "#d5d8dc", "oil dipstick cap": "#1f2123", "oil dipstick handle": "#f2c200"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "oil system.fsass").write_text(json.dumps({"name": "300Tdi oil system v5", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in (("block v13", BLOCK), ("crank train v6", CRANK_TRAIN), ("valve gear v4", VALVE_GEAR), ("head v7", HEAD), ("timing case v6", TIMING),
                         ("cooling v3", COOLING), ("fuel v3", FUEL), ("manifolds v7", MANIFOLDS)):
        if not other.is_dir() or not list(other.glob("*.stl")):
            print(f"\nagainst {label}: NOT CHECKED, {other} has no parts yet")
            problems.append(f"{label} not built")
            continue
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
