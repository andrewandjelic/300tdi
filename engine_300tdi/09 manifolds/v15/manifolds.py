"""300Tdi engine, section 9, version 15: inlet and exhaust manifolds, the turbo, wastegate, boost pipe and breather.

    python "engine_300tdi/09 manifolds/v15/manifolds.py"                     everything, then the checks
    python "engine_300tdi/09 manifolds/v15/manifolds.py" exhaust inlet       only those groups, no checks
    python "engine_300tdi/09 manifolds/v15/manifolds.py" check               only the checks
    (groups: exhaust, turbo, wastegate, oil, egr, inlet, boost, breather)

What changed from v13: the six rough castings of the exhaust side are sculpted (partlib.casting) instead of being drawn with cylinders and
plates. Every machined face, bore, bolt hole, socket and axis is where v13 had it. No STEP files for these six.
    end pipes         from photos of the bare pipes (four solved together on the stud holes): a longer bend (57 for 44; the photos say 62 to 74, but there the inlet manifold's runners are in the way), the four-lobed flange 17 thick
                      with the nuts sunk in milled seats, the moulding seam's rib round the outside of the bend, a turned end with its step.
    turbine housing   from the owner's video and his photo of the turbo going on: the neck as two merged runners, a round chamber under the log, a duct
                      that carries the EGR flange down into a scroll that swells and tapers round the shaft (its underside 17 lower), bosses round
                      its rear face, a raised band over the log. Hollow, as a sand core leaves it.
    outlet elbow      61 outside at the joint and 66 at the foot (64 all along), soft roots, the first cast letters on its side.
    bearing housing   a waisted body flaring into both ends, hollows and webs, a foot for the oil drain; its back plate reaches the compressor's rim.
    compressor        a broad rim with a lug at each clamp bolt, a scroll that grows round to a full outlet with a rolled lip; hollow.
Not touched, though his engine differs: the log's front socket (its mouth is at X 72 here and at about 105 on his), the V-band clamp (his has bolts round
the turbine housing's rear face, on the bosses now drawn), the compressor outlet's 34 outside (about 43 on his).

What changed in v13 (still in), from v12: the inlet manifold's casting is sculpted (partlib.casting) from the same photos of the bare part. v11 and v12 had drawn its legs
as flat sheets with sharp folds. Now a smooth sheet drops from the box's inner wall to each flange, two round pipes swell out of the underside and
curve into it with a valley between them, and the box has rounded ends and soft ribs. Its machined faces, ports and holes have not moved. No STEP file.

What changed in v12 (still in), from v11: only the boost pipe's run behind the head, 4 further back.

What changed from v10: the inlet manifold (ERR3481) and its heat shield, from seven photos of the bare part (three solved
together on the four ports, 1 to 7 px per 1000).
    box               60 deep (v10: 36): its underside is 24 lower, its inner wall leans out under a short upright; ribs across
                      the underside and up the inner wall, a cast stub and the drain plug's boss on the rear end.
    legs              full-width skirts from the box's inner edge down to the flanges, the two runners as humps under each
                      (v10: pairs of long separate tubes). Its flanges are hexagons.
    heat shield       a curved plate that hangs from two tapped bosses under the outer edge (v10: a small flat plate).
    EGR blank         an oval cast pad without holes.
    The skirts are drawn about 6 lower at the box than in the photos, because the heater rail lies there.

What changed in v10 (still in), from v9: only the turbo's outlet elbow and what bolts to it, from three frames of his video (f00249, f00429,
f00668: two of the flange's studs triangulated to 2 or 3 px) and photos of bare T250 turbos.
    three-stud flange turned half a turn: one corner points straight outboard, the flat side faces the engine (v9 the
                      other way round), its middle 18 further back and 14 further inboard, at (X 103, Y 203); its top is
                      6 higher; ears 14.5 in radius. The studs end flush in its top, as on his engine.
    elbow             64 outside (v9: 60), bore 54.
    down pipe         new: its own thinner flange, gasket, three nuts and the first 120 mm of the pipe, 60 outside (v9's studs
                      held nothing). It belongs to the exhaust system, not to the engine's catalogue.
    elbow's joint     three M10 studs (v9: four M8): the frames show none where v9 had one on the engine's side at the top; the third [E] is
                      taken to be behind the elbow, opposite the two that show.

What changed in v9 (still in), from v8, from the geometry audit of 2026-12-21 (the point cloud of his walk-round video):
    exhaust pipes     run level with the ports, straight out and round, at (Y 166, 324 above the crank). v2 to v8 had
                      them dip under the inlet runners at (130, 280): 36 further in and 44 lower. The turbine housing's
                      log moves with them; its neck is now short and level, and the gas's way down to the scroll
                      passes the EGR flange on its way, as on his engine.
    outlet elbow      shorter: its flange stands at 176 to 186 above the crank and 22 further outboard than the turbo's shaft
                      (v8: 126 to 137, straight under the shaft).
    inlet manifold    the box is 368 long, sharper cornered (14), with a sloped inboard edge and nine broad ribs 10 apart
                      (v8: thirteen narrow ones); it stands 7 higher (its ribs' tops 435 above the crank) and reaches X 186 at
                      the front; the hose spigot is 54 thick (v8: 46), its axis at (Y 182, 405), bulging below the box.
    boost hose        a thin rubber hose that leaves the compensator inboard and lies close to the engine (v8: a steel pipe that swung out
                      150 past the pump).
    wastegate can     drawn 2 mm off where the video has it (v8: 8), the box being higher.
Everything else is v8's. What versions 2 to 8 changed is in v8's notes.
[V] = measured in his video, [P] and [Ph] = from photos, [C] = catalogue, [E] = estimate, [O] = the owner's engine only.
"""
import json
import math
import os
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
from build123d import *  # noqa: E402,F401,F403
from partlib import casting as C, export, fasteners, fittings, hardware, hoses  # noqa: E402
from partlib.features import box_at as box  # noqa: E402
from partlib.features import cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402
import routes  # noqa: E402

def newest_others():
    """The newest finished version (one with a .fsass) of every other section."""
    out = []
    for sec in sorted(d for d in ENGINE.iterdir() if d.is_dir() and d.name[:2].isdigit() and d.name[:2] != "09"):
        done = [v for v in sec.iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
        if done:
            v = max(done, key=lambda v: int(v.name[1:]))
            out.append((f"{sec.name[3:]} {v.name}", v))
    return out


OTHERS = newest_others()
RAIL_V4 = ((192.0, 86.0, 662.0), (-258.0, 97.0, 662.0), 16.0)   # the heater rail cooling v4 will draw: ends, diameter (checked against here)

# ----------------------------- PARAMETERS (mm) -----------------------------
FLANGE_T = 12.0             # [E] every manifold flange
EX_PIPE = (46.0, 36.0)      # [E] the two exhaust pipes: outside, bore
SOCKET = (54.0, 46.6, 17.0) # [V+E] the turbine housing's sockets for them: outside, bore, how far a pipe goes in
LOG_X = 72.0                # [E] the turbine housing's manifold part runs from -LOG_X to +LOG_X
NUT_POCKET = 26.0           # [E] room for a socket round the turbine housing's three nuts

# turbo (along the shaft, X). v8: placed from his walk-round video (tools/videofit.py). The shaft is where the outlet
# joint's four studs centre: 35 further outboard and 41 higher than v7's; the joint's face is 24 further forward; his
# TurboTechnics is shorter from that face to the compressor's inlet than the stock Garrett v1 to v7 drew.
TURBO_V8 = (195.0, 481.0)   # [V] Y, Z of the shaft (v7: 160, 440, from tdi300.TURBO_AXIS)
TH_X = (8.0, 50.0, 92.0)    # [V+E] turbine housing's middle: back face, front, diameter
SCROLL = (29.0,)            # [E] turbine scroll: X of its plane (its path and section: VOLUTE)
ELBOW = (64.0, 54.0, 37.0, 103.3, 442.4, 203.1)  # [V] outlet elbow: outside, bore, bend radius, X of the down pipe's axis, its flange's top face, Y of that axis
DP_FLANGE = (12.0, 41.2, 14.5, 41.5)      # [V+Ph] down pipe flange: thickness, stud circle radius, metal round each stud, middle radius
DP_ANGLES = (-30.0, 90.0, 210.0)          # [V] its three studs, degrees from +X (front) toward +Y (outboard)
DOWN_PIPE = (0.8, 9.0, 60.3, 57.0, 120.0)  # [V+E] gasket thickness; the pipe's own flange thickness, outside, bore, how much of it is drawn
BH = (-38.0, -30.0, -8.0, -0.02, 96.0, 72.0, 94.0)   # [E] bearing housing: back plate from, to; body to; turbine flange to; back plate, body, flange diameters
CH = (-70.0, -38.02, 92.0, -56.0, 28.0, 44.0, 15.0)  # [V+E] compressor housing: back, front, middle diameter, scroll plane, path radius v13 started with, path radius at the outlet, v13's section radius (his is smaller than the Garrett; the scroll itself: CH_VOLUTE)
CH_NOSE = (-100.0, 72.0, 78.0, 54.0)      # [V+E] compressor inlet: end, outside, bead, bore (the inlet hose's clip sits on it at X -81 in the video)
CH_OUTLET = (34.0, 28.0, 350.0)           # [E] compressor outlet: outside, bore (the third number was v1 to v4's bottom end; unused)
VBAND = (94.0, 102.0, -5.0, 5.0, -35.0)  # [V+E] the V-band clamp joining the turbine housing and the bearing housing behind the scroll (it has to pass under the log, 53 from the shaft): their flanges' diameter, the band's outside, X from, to; direction of its latch, degrees from +Y toward +Z
OIL_BOSS = (-19.0, 24.0, 530.0)           # [E] oil inlet boss on top: X, diameter, top (tall enough for the banjo to clear the flanges either side)
DRAIN_FLANGE = (-15.0, 12.0, 50.0, 16.0)  # [E] drain flange: X, length along X, width across, bolt spacing either side

# wastegate (v8: the walk-round video). The can is high on the outboard side, just under the inlet manifold's box, its
# closed face outboard and tilted up; a zinc plate on its back reaches forward, with an empty oblong hole. The axis is a
# circle fitted to the cover's rim in three frames (10 px); the hole, three frames.
CAN_V8 = ((-22.9, 269.4, 663.7), (0.12, 0.716, 0.688))   # [V] middle of the front face's rim, and the axis out of the face (43 degrees up from level)
CAN_DEPTH = 53.0            # [V] from the front face back to the plate it is bolted to (the plate's hole lies in that plane)
CAN_SHIFT = 2.0             # [E] drawn this far down its face from where the video puts it, so its back clears the inlet manifold's box (v8: 8)
CAN_SHAPE = (25.0, 26.0, 28.5, 4.0, 25.5, 24.5, 23.5)   # [V+E] back cup: radius, length; crimped rim: radius, width; front cover: radius at the rim, at the face, length to the face
WG_SLOT_AT = (9.9, 224.2, 627.7)            # [V] the plate's oblong hole (empty on his engine)
WG_SLOT = (7.0, 14.0)                       # [E] its width and length
WG_PLATE = (27.0, 2.5, 29.0, (-20.0, 8.0), 79.0)   # [E] the plate round the can's back: radius; thickness; its straight lower edge, this far down from the axis, where the leg bends back; the leg's width (from, to, along the plate); how far back from the plate the leg reaches
WG_FOOT = (-50.0, 207.0)                    # [E] the leg's foot on the compressor housing's top: X, Y of its M6 bolt (its height follows the leg)
# The rod, its end yoke and the lever are under the inlet manifold, out of the video's sight: not drawn.
EGR_FACE = (37.7, 231.1, 571.1)             # [V] middle of the turbine housing's EGR flange face (from the blanking plate's two bolts and the probe)
EGR_NORMAL = (0.0607, 0.7648, 0.6414)       # [V] out of the face: 40 degrees up from level, outboard
EGR_BOLT_DIR = (0.014, -0.643, 0.766)       # [V] from the lower bolt toward the upper (58.8 apart in the video: 2 x 29)
EGR_FLANGE = (22.0, 29.0, 10.0, 24.0)       # [O] its outline: radius in the middle, the two bolts' distance from the port, metal round each, the port
EGR_BOSS = 44.0                             # [E] how far the flange's boss reaches back into the casting
EGR_PLATE_T = 6.0                           # [E] the blanking plate
ELBOW_JOINT = (62.0, 8.0, 44.0, 98.0)       # [V] the outlet elbow's bolted joint: X of the joint face, each flange's thickness, the four studs' radius, flange diameter
JOINT_DEG = (-9.0, 81.0, 216.0)      # [V+E] the three M10 studs' directions, degrees from +Y toward +Z (two seen in the video; the third is behind the elbow, opposite them)
CH_CLAMP = (6, 44.0, 0.0)                  # [O] compressor clamp bolts round the back plate: count, radius, first one's direction

# inlet manifold (v2)
RUNNER = (47.0, 26.0, 146.0, 14.0, 4.0)      # [P+E] runners: outside, bend radius, Y where they reach into the box (v8: 132), how far up into it, splay of a pair's runners at the top
WEB = 36.0                                  # [P] the web joining a pair's two runners, square to them: the pair reads as one two-lobed duct (seller photos)
BOLT_SEAT_Y = 149.0                         # [M+E] M8 x 85 bolt, its end 1 short of the bottom of the head's hole: its head sits in the pocket between the runners
FINS = (7, 4.6, 2.6, 9.0, 151.0, 211.0)     # [V] ribs along the flat top: count, width, height, how far short of the box's ends they stop, Y of the first and the last
SLOPE_FINS = (128.0, 139.0)                 # [V] and two on the sloped edge: Y of each
BOX_R = (14.0, 7.0, 9.0, 6.0)               # [V+E] the box as a sand casting: corner radius in plan, round along the top edge, along the bottom edge; wall thickness
BOX_SLOPE = (33.0, 17.0)                    # [V] its inboard top edge slopes off: how far in, how far down
BADGE = (-12.0, 42.0, 20.0, 2.6, 5.0)       # [Ph] oval badge pad on top: X, half length, half width, height, the clear border round it
SPIGOT_BEAD = 57.5          # [E] the hose bead round the spigot
SPIGOT_ROOT = (22.0, 12.0, 9.0, 72.0, 50.0, 20.0)   # [V+E] how far the spigot starts inside the box; its blend: from this far inside the front end to this far beyond, its root's width, height, corners
                                            # front end to this far out, starting as a rounded rectangle this wide and tall, corner radius
EGR_PAD = (175.0, 184.0, 46.0, 9.0)         # [P] the EGR valve's pad under the front end (cast blank): X, Y, diameter, how far it stands down

# heat shield, boost pipe
SHIELD = (-206.0, -66.0, 196.0, 214.0, 610.0, 1.5)   # [Ph+E] the heat shield: X from, to; its top tab's Y from, to; the tab's underside; thickness (it hangs down to SHIELD_LOW)
SHIELD_LOW = 545.0
BOOST_PIPE = 9.0             # [P+E] the boost hose, outside (v8: a 6 mm steel pipe)
BOOST_PORT = ((114.0, -323.5, 593.3), (0.0, 0.7547, 0.6561))      # the compensator's connection, its end and direction (fuel v6 prints it)
CABLE_END, CABLE_WAY = (-85.0, 264.0, 547.0), (-0.87, 0.0, -0.5)      # [V] the probe cable is drawn as far as its plug: it falls steadily to the rear in two frames
BOOST_VIA = ((-271.0, -128.0, 588.0), (-190.0, -214.0, 588.0), (-60.0, -240.0, 582.0), (30.0, -236.0, 592.0), (90.0, -258.0, 592.0))      # [E] its run on the pump side
CH_SIDE_OUTLET = (438.0, 288.0, 24.0)      # [V+O] his compressor's outlet, down out of the housing and then outboard, flat: height of its run, Y of its end, bend radius (v8: the intercooler hose's top clip in the video)
BOOST_T = (438.0, 6.0, 20.0)               # [O+E] the brass T screwed into the back of the outlet's run outboard: height, how far its boss stands out, how far in from the outlet's end (v8: the blue hose's end, where he says it is)
BOOST_RUN = (584.0, -271.0)                # [E] the pipe's run: height under the heat shield and behind the head; X behind the head (v12: 4 further back, clear of the rear lifting bracket's bolt)
BOOST_HOSE = (46.0, 66.0, 12.2, 18.0)      # [E] hose on the compensator's connection: X from, to, bore, outside

# engine breather (v6): the cyclone beside the rocker cover and its two hoses. Read off the owner's
# reference photos (a crated engine from above, and one on a blue floor from the front of the pump
# side); the scale is the injector pipe unions' spacing and the 17 mm union nuts.
CYCLONE = (0.0, -124.0, 628.0, 723.0, 54.0, 738.0, 65.0)   # [Ph] v13: 12 higher, 7 forward and 4 inboard (its outlet's mouth found in three photos) [P] canister: X, Y of its upright axis; body from, to; body diameter; top of the cap; cap diameter
CYCLONE_PORT = (1.0, 680.0, -80.0, 23.6, 10.0)     # [Ph] v13: into the hood on head v14's cover [P+E] its inlet spigot into the rocker cover (head v7's port): X, Z, Y of the port's face, spigot diameter, how far it goes in
CYCLONE_BOSS = (20.0, 680.0, -80.0)                 # [Ph] v13: beside the port in the same face (head v14) [P+E] the rocker cover's tapped boss for its bolt (head v7): X, Z, Y of the face
CYCLONE_BOLT = ("M6", 55)                           # [C] the one bolt that holds it, parallel to the spigot
CYCLONE_STUB = (2.0, 701.0, 22.0, 16.0, 24.0)      # [P+E] outlet stub to the air cleaner hose: degrees from forward toward outboard, height, outside, bore, length beyond the body
#   (the photos put it about 15 mm higher; there it would meet injector pipe 2, which in the model climbs past the canister's front)
CYCLONE_DRAIN = (13.8, 9.0, 580.0)                  # [E] drain spigot under it: outside, bore, bottom end
DRAIN_HOSE = (19.0, 14.6, 558.0, 505.0, 25.0)       # [E] ERR1351: outside, bore; it runs straight down to here, slants back to reach here, bend radius
DRAIN_PIPE_END = (-45.0, -142.0, 400.0)             # the breather drain pipe's open end (oil system v6; v10: 5 further back, where the vacuum pump's flange is)
CRANK_HOSE = (26.0, 20.9, 15.0, 6.0)                # [E] ERR3084: outside, bore, how far it is pushed onto the cover's pipe, and onto the block's (which stands only 7 mm clear of its cover)
BLOCK_BREATHER_PIPE = (108.5, -151.3, 509.3)        # top of the block side cover's pipe (block v13)
COVER_BREATHER_PIPE = ((105.9, -96.9, 673.4), 95.0)   # the rocker cover's breather pipe (head v14): its end, and how far it leans outboard from upright (degrees): outboard and 15 down
CRANK_HOSE_RUN = (30.0, 585.0, 28.0)                # [E] how far it runs straight off the cover's pipe; height where it is over the block's pipe; bend radius

TOUCH = 0.02
INLET = (-190.0, 186.0, 115.0, 220.0, 622.0, 682.4)   # [V+Ph] the finned box: X from, to; Y from, to; Z from, to (v11: its underside 24 lower, its rear end 8 further back)
SPIGOT = (218.0, 182.0, 655.0, 54.0)                  # [V] the hose spigot along +X: X of its end, Y, Z, outside diameter
THREAD_DRAW = 0.1
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
HF = E.z(E.HEAD_FACE_H)
FACE = E.HEAD_MANIFOLD_Y
PZ = HF + E.PORT_H                          # port centres
G0, G1 = FACE + TOUCH, FACE + E.MANIFOLD_GASKET_T   # gasket
F0, F1 = G1 + TOUCH, G1 + TOUCH + FLANGE_T          # flanges
PORTS_X = [E.PORT_PITCH * (3.5 - k) for k in range(8)]
KIND = ["ex", "in", "in", "ex", "ex", "in", "in", "ex"]
STUDS = [(x, HF + h) for x, h in E.MANIFOLD_STUDS_V2]
STUD_KIND = list(E.MANIFOLD_FIXING_KIND)
TY, TZ = TURBO_V8
EXY, EXZ = E.EXHAUST_PIPE_LINE_V9[0], ZC + E.EXHAUST_PIPE_LINE_V9[1]
CAN_N = Vector(*CAN_V8[1]).normalized()
CAN_X = (Vector(1, 0, 0) - CAN_N * CAN_N.X).normalized()     # along the can's plate, forward
CAN_Y = CAN_N.cross(CAN_X)                                    # along the plate, down the can's face (outboard and down)
_BACK = Vector(*CAN_V8[0]) - CAN_N * CAN_DEPTH                # the plate's face, where the video puts it
CAN_PLANE = Plane(origin=tuple(_BACK + CAN_Y * CAN_SHIFT), x_dir=tuple(CAN_X), z_dir=tuple(CAN_N))
SLOT_UV = ((Vector(*WG_SLOT_AT) - _BACK).dot(CAN_X), (Vector(*WG_SLOT_AT) - _BACK).dot(CAN_Y))
EGR_N = Vector(*EGR_NORMAL).normalized()
EGR_B = (Vector(*EGR_BOLT_DIR) - EGR_N * Vector(*EGR_BOLT_DIR).dot(EGR_N)).normalized()
EGR_PLANE = Plane(origin=EGR_FACE, x_dir=tuple(EGR_B), z_dir=tuple(EGR_N))
M5, M6, M8, M10 = (hardware.metric(s) for s in ("M5", "M6", "M8", "M10"))
MIN3 = (Align.CENTER, Align.CENTER, Align.MIN)


def can_at(u, v, w):
    """A point in the can's frame: u along its plate (forward), v down its face (outboard and down), w out along its axis
    from the plate."""
    return CAN_PLANE.origin + CAN_X * u + CAN_Y * v + CAN_N * w


def egr_at(u, w=0.0):
    """A point u along the EGR flange's bolt line (toward the upper bolt), w out from the casting's face."""
    return EGR_PLANE.origin + EGR_B * u + EGR_N * w


def one(body, what):
    solids = body.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError(f"'{what}' is not one valid solid ({len(solids)} solids)")
    return solids[0]


def xz_plate(face, y0, y1):
    """A sketch drawn as (X, Z), pushed along Y from y0 to y1."""
    plane = Plane(origin=(0, y0, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return extrude(plane * face, amount=y1 - y0, dir=(0, 1, 0))


def yz_plate(face, x0, x1):
    """A sketch drawn as (Y, Z), pushed along X from x0 to x1."""
    plane = Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return extrude(plane * face, amount=x1 - x0, dir=(1, 0, 0))


def xy_plate(face, z0, z1):
    return extrude(Plane(origin=(0, 0, z0)) * face, amount=z1 - z0)


def disc(u, v, r):
    return Pos(u, v) * Circle(r)


def hull(*shapes):
    return make_hull((Sketch() + list(shapes)).edges())


def tube(path, od, bore=0.0):
    """Sweep a round section (hollow if bore) along a path (an Edge or Wire)."""
    plane = Plane(origin=path @ 0, z_dir=path % 0)
    body = sweep(plane * Circle(od / 2), path=path)
    if bore:
        body = body - sweep(plane * Circle(bore / 2), path=path)
    return body


def spline(points, t0, t1):
    return Spline(*points, tangents=(Vector(*t0).normalized(), Vector(*t1).normalized()))


def ring_x(od, bore, x0, x1, y, z):
    return cyl_x(od, x0, x1, y, z) - cyl_x(bore, x0 - 1, x1 + 1, y, z)


def ring_y(od, bore, y0, y1, x, z):
    return cyl_y(od, y0, y1, x, z) - cyl_y(bore, y0 - 1, y1 + 1, x, z)


def ring_z(od, bore, z0, z1, x, y):
    return cyl_z(od, z0, z1, x, y) - cyl_z(bore, z0 - 1, z1 + 1, x, y)


def on_axis(shape, p, axis):
    """Put a part drawn along +Z (head up, as partlib draws fasteners) at point p pointing along axis ('+x', '-y', ...)."""
    rot = {"+z": Rot(0, 0, 0), "-z": Rot(180, 0, 0), "+y": Rot(-90, 0, 0), "-y": Rot(90, 0, 0), "+x": Rot(0, 90, 0), "-x": Rot(0, -90, 0)}[axis]
    return Pos(*p) * rot * shape


def turbo_point(deg, r, x):
    """Point at radius r from the turbo's shaft, deg from +Y toward +Z, at X = x."""
    return (x, TY + r * math.cos(math.radians(deg)), TZ + r * math.sin(math.radians(deg)))


# ------------------------------- flange outlines -------------------------------
def stud_xz(i):
    return STUDS[i]


EX_FLANGES = {   # port index: the studs that hold its flange
    0: (0, 6), 7: (1, 7), 34: (4, 5, 10),
}
IN_FLANGES = {   # the two port pairs: their bolt and stud
    (1, 2): (2, 8), (5, 6): (3, 9),
}


def ex_outline(key, grow=0.0):
    ports = (3, 4) if key == 34 else (key,)
    shapes = [disc(PORTS_X[p], PZ, 25.0 + grow) for p in ports] + [disc(*stud_xz(s), 11.5 + grow) for s in EX_FLANGES[key]]
    return hull(*shapes)


def in_outline(pair, grow=0.0):
    """The inlet flange: a hexagon with soft corners round the two ports, a bolt hole at its top and a slot at its bottom (v11, photos)."""
    b, s = IN_FLANGES[pair]
    side = 1.0 if PORTS_X[pair[0]] + PORTS_X[pair[1]] > 0 else -1.0
    pts = [(163.0, 589.0), (154.5, 558.0), (113.5, 537.0), (98.0, 537.0), (56.0, 556.0), (54.0, 589.0), (94.0, 619.0), (120.0, 619.0)]
    flat = Polygon(*[(side * x, z) for x, z in pts], align=None)
    flat = offset(offset(flat, -6.0, kind=Kind.ARC), 6.0 + grow, kind=Kind.ARC)
    return flat


def stud_hole(i, y0, y1):
    d = (M10.d if STUD_KIND[i] == "M10 stud" else M8.d) + 1.0
    return cyl_y(d, y0, y1, *stud_xz(i))


# ------------------------------- parts -------------------------------
def gasket_in_outline(pair, grow):
    """The gasket round an inlet flange, as v2 to v10 drew it. v11 gave the flange itself a new outline and with that the gasket no longer built
    in one piece, so v11 to v13 kept v10's file; the part is still that one."""
    b, s = IN_FLANGES[pair]
    return hull(*[disc(PORTS_X[p], PZ, 25.0 + grow) for p in pair], disc(*stud_xz(b), 11.0 + grow), disc(*stud_xz(s), 10.0 + grow))


def gasket():
    outline = [ex_outline(k, 2.6) for k in EX_FLANGES] + [gasket_in_outline(p, 2.6) for p in IN_FLANGES]
    body = xz_plate(Sketch() + outline, G0, G1)
    for x, kind in zip(PORTS_X, KIND):
        body -= cyl_y(E.PORT_D[kind] + 2.0, G0 - 1, G1 + 1, x, PZ)
    for i in range(len(STUDS)):
        body -= stud_hole(i, G0 - 1, G1 + 1)
    return one(body, "manifold gasket")


def grid(fine):
    """The sculpting grid (mm). CASTING_GRID=2 in the environment makes it twice as coarse, for quick looks while shaping."""
    return fine * float(os.environ.get("CASTING_GRID", "1"))


def one_casting(body, what):
    """The finished casting: one closed piece (loose crumbs of the cuts dropped)."""
    pieces = body.solids(50.0)
    if len(pieces) != 1:
        raise RuntimeError(f"'{what}' came out in {len(pieces)} pieces: {[round(p.volume) for p in pieces]}")
    return body.largest()


# the end pipes' flange, read off photo 02 of the bare rear pipe (its two stud holes and its port solved to 2 px): from the port, (toward the
# engine's middle, up). Two ears with the studs, two plain lobes, hollows between them.
EX_FLANGE = ((21.5, -34.0), (18.5, -40.5), (12.0, -43.0), (5.0, -42.5), (-3.0, -38.8), (-12.8, -38.0), (-20.7, -40.4), (-28.5, -42.3), (-34.0, -40.5), (-37.6, -36.5), (-38.8, -31.0), (-38.0, -16.6),
             (-37.2, 0.0), (-35.0, 20.0), (-32.2, 38.5), (-28.5, 45.0), (-23.0, 46.8), (-16.7, 46.0), (-10.3, 42.8), (-5.0, 40.6), (1.2, 40.2), (8.8, 43.6), (14.6, 45.3), (20.6, 44.6), (25.4, 41.6),
             (27.6, 37.0), (27.4, 30.4), (25.5, 8.0), (23.5, -14.7))
EX_FLANGE_T = 17.0          # [Ph] its thickness; the nuts sit in recesses down to the old 12
EX_BEND = 57.0              # [Ph+E] the pipes' bend (photo 02 fits 62 to 74; more than 57 meets the inlet manifold's runners as drawn; v2 to v13: 44)
EX_ROUGH = (47.6, 10.0)     # [Ph] the pipe as cast, outside; its turned end stops this far outside the socket
EX_FIN = (2.7, 1.6, 76.0)   # [Ph] the moulding seam's rib along the outside of the bend: radius at the flange, at its end, degrees it runs


def exhaust_path(side):
    px = PORTS_X[0 if side > 0 else 7]
    return FilletPolyline((px, F0 + 6, PZ), (px, EXY, EXZ), (side * (LOG_X - SOCKET[2]), EXY, EXZ), radius=EX_BEND)


def rounded(points, n=120):
    """A smooth closed curve through the points."""
    from scipy.interpolate import splev, splprep
    p = np.array(list(points) + [points[0]], float)
    curve, _ = splprep(p.T, s=len(p) * 0.15, per=True)
    return np.array(splev(np.linspace(0, 1, n, endpoint=False), curve)).T.tolist()


def nut_seat(i, px, r, y0, y1):
    """The milled seat round stud i, run out over the edge of its ear."""
    x, z = stud_xz(i)
    d = math.hypot(x - px, z - PZ)
    over = [disc(x + (x - px) / d * 14.0, z + (z - PZ) / d * 14.0, r)]
    if i in (0, 1):
        over.append(disc(x - math.copysign(10.0, x), z + 4.0, r))                            # these ears end just past the washer on the engine's middle side too
    return xz_plate(hull(disc(x, z, r), *over), y0, y1)


def exhaust_skin(side):
    """An end pipe as cast, with 2.5 of stock on its flange's face and its end left for the turning."""
    port = 0 if side > 0 else 7
    px = PORTS_X[port]
    xs = [px, side * (LOG_X + EX_ROUGH[1])]
    s = C.Casting((min(xs) - 42, F0 - 3, PZ - 50), (max(xs) + 42, EXY + 32, PZ + 52), grid(0.6))
    s.add(C.prism("Y", [(px - side * u, PZ + v) for u, v in rounded(EX_FLANGE)], F0 - 2.5, F0 + EX_FLANGE_T, draft=2.0, wide=-1, round=1.0))
    r = EX_ROUGH[0] / 2
    cx, cy = px - side * EX_BEND, EXY - EX_BEND
    arc = [(cx + side * EX_BEND * math.cos(t), cy + EX_BEND * math.sin(t), PZ) for t in (math.radians(a) for a in range(0, 91, 5))]
    line = [(px, F0 + 16, PZ)] + arc
    s.add(C.tube(line, r), blend=11)
    s.add(C.rod((cx, EXY, EXZ), (side * (LOG_X + EX_ROUGH[1]), EXY, EXZ), r))
    # the upper outer lobe's metal climbs the pipe's root; the inner ear and the lower inner lobe are lower than the rest
    s.add(C.capsule((px + side * 16.0, F1 - 2, PZ + 31.0), (px + side * 9.0, F1 + 15, PZ + 15.0), 11.0, 9.0), blend=7)
    collar = C.tube(line, r + 3.0)                                                        # the pipe's root keeps its round
    def step(u0, u1, v0, v1, y):
        return C.less(C.prism("Y", [(px - side * u, PZ + v, 3.0) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))], F0 + y, F0 + 34.0, draft=8.0, exact=F0 + EX_FLANGE_T, round=2.0), collar, round=2.0)
    s.carve(step(-1.0, 60.0, 24.5, 80.0, 14.4), step(-22.0, 60.0, -80.0, -26.0, 11.9), step(-80.0, -15.0, -80.0, -19.0, 15.0))
    a0, a1, run = EX_FIN
    n = 16
    s.add(C.tube([(cx + side * (EX_BEND + r + h) * math.cos(t), cy + (EX_BEND + r + h) * math.sin(t), PZ) for t, h in ((math.radians(run * k / n - 3.0), 0.6 - 0.5 * (k / n) - 1.7 * (k / n) ** 4) for k in range(n + 1))],
                 [a0 + (a1 - a0) * k / n for k in range(n + 1)]))
    s.soften(concave=2.5, convex=1.1, smooth=1.0)
    return s.solid(simplify=0.03)


def exhaust_pipe(side):
    """side +1: front pipe on port 1 (ERR4001); -1: rear pipe on port 8 (ERR4000)."""
    port = 0 if side > 0 else 7
    px = PORTS_X[port]
    end_x, rough_x = side * (LOG_X - SOCKET[2]), side * (LOG_X + EX_ROUGH[1])
    od, bore = EX_PIPE
    x0, x1 = sorted((end_x, end_x + side * 21.0))
    x2, x3 = sorted((end_x + side * 21.0, rough_x + side * 3.0))
    body = exhaust_skin(side) - box(px - 60, px + 60, F0 - 20, F0, PZ - 70, PZ + 70)
    body = body + [chamfer(cyl_x(od, x0, x1, EXY, EXZ).edges().group_by(Axis.X)[0 if side > 0 else -1], 1.0), cyl_x(od + 0.8, x2, x3, EXY, EXZ)]      # the turned end, with its small step
    path = exhaust_path(side)
    cut = [sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(bore / 2), path=path), cyl_y(E.PORT_D["ex"], F0 - 1, F0 + 10, px, PZ), cyl_x(bore, *sorted((end_x - side, end_x + side)), EXY, EXZ)]
    for s in EX_FLANGES[port]:
        x, z = stud_xz(s)
        cut += [stud_hole(s, F0 - 1, F1 + 1), nut_seat(s, px, 12.0, F1, F1 + 18.0), nut_seat(s, px, 13.7, F1 + 1.6, F1 + 18.0)]        # the nut's seat, milled in two steps, open to the ear's edge
    return one_casting(body - cut, "exhaust pipe")


# the turbine housing as cast (v14), from the owner's walk-round video (f00249, f00410), his photo of the turbo going on and photos of bare T250 housings
VOLUTE = ((40.0, 40.0, 21.0), (10.0, 46.0, 22.0), (-30.0, 52.0, 22.0), (-90.0, 56.0, 21.0), (-150.0, 49.0, 18.0), (-210.0, 41.0, 15.0), (-270.0, 35.0, 12.5), (-310.0, 31.0, 11.0))
                            # [V+E] the scroll: degrees from +Y toward +Z, its middle's distance from the shaft, its section's radius
TH_REAR = (6.5, 13.0, 56.0)             # [V+E] X where the bosses end, X of the rear face between them, that face's radius (the V-band lies in front of it)
TH_BOSSES = (52.0, -4.0, -46.0, -112.0, 178.0, 118.0)   # [V+E] the bosses round the rear face: his photo shows the first three with bolts in them, the others are taken to go on round
TH_BAND = (14.0, 29.0, 5.0)             # [V] the flat raised band across the log beside the EGR flange: X from, to, how far it stands up
CHAMBER = ((32.0, 158.0, 562.0, 33.0), (36.0, 150.0, 536.0, 36.0), (32.0, 147.0, 508.0, 32.0), (29.0, 149.0, 478.0, 19.0))    # [V+E] the swelling under the log on the engine's side (X 66 to 74 at the front in f00410): X, Y, Z, radius


def volute(inset=0.0, n=60):
    """The scroll's middle line and radii, evened out between the stations of VOLUTE."""
    d, r, s = (np.array(c) for c in zip(*VOLUTE))
    t = np.linspace(d[0], d[-1], n)
    from scipy.interpolate import PchipInterpolator
    rr, ss = PchipInterpolator(-d, r)(-t), PchipInterpolator(-d, s)(-t) - inset
    return [turbo_point(a, q, SCROLL[0]) for a, q in zip(t, rr)], list(ss)


def volute_outside(deg):
    pts, rad = volute()
    k = min(range(len(pts)), key=lambda i: abs((math.degrees(math.atan2(pts[i][2] - TZ, pts[i][1] - TY)) - deg + 180) % 360 - 180))
    return math.hypot(pts[k][1] - TY, pts[k][2] - TZ) + rad[k]


def boss_places():
    return [turbo_point(a, volute_outside(a) - 5.0, 0)[1:] for a in TH_BOSSES]


def turbine_skin():
    """The housing as cast: 2.5 of stock on the port flange, the joint face, the EGR face, the log's ends and the bosses."""
    jx, jt, jr, jd = ELBOW_JOINT
    s = C.Casting((-LOG_X - 3, F0 - 4, TZ - 78), (LOG_X + 3, 272, 612), grid(0.7))
    # port flange, the neck from its two ports out to the log
    s.add(C.prism("Y", outline_points(ex_outline(34)), F0 - 2.5, F1 + 4.0, draft=2.0, wide=-1, round=1.0))
    lobes = [(sx_ * (PORTS_X[3] + r * math.cos(t)), y, PZ + r * math.sin(t)) for y, r in ((F1 - 6.0, 22.5), (128.0, 21.5), (EXY - 4.0, 23.0)) for sx_ in (1, -1) for t in (math.radians(a) for a in range(-90, 91, 12))]
    s.add(C.hull(lobes), blend=7)
    s.add(C.rod((-LOG_X - 2.5, EXY, EXZ), (LOG_X + 2.5, EXY, EXZ), SOCKET[0] / 2), blend=6)
    # under the log: the round chamber on the engine's side, and the duct that drops from the log to the scroll
    s.add(C.tube([c[:3] for c in CHAMBER], [c[3] for c in CHAMBER]), blend=6)
    s.add(C.hull([(x, y, z) for x in (9.0, 51.0) for y, z in ((172.0, 594.0), (150.0, 560.0), (186.0, 490.0), (243.0, 478.0), (252.0, 506.0), (236.0, 545.0), (205.0, 588.0))], round=13.0), blend=8)
    # the scroll, the body behind it, the outlet's neck and the joint flange
    pts, rad = volute()
    s.add(C.tube(pts, rad), blend=12)
    s.add(C.turned((0, TY, TZ), (1, TY, TZ), [(TH_REAR[1], 0.0), (TH_REAR[1], TH_REAR[2], 4.0), (24.0, TH_REAR[2] + 1.0, 8.0), (41.0, 42.0, 8.0), (jx, 35.0), (jx, 0.0)]), blend=6)
    for a in TH_BOSSES:
        out = volute_outside(a)                                                      # the boss stands a little proud of the scroll there
        s.add(C.rod((TH_REAR[0] - 2.0, *turbo_point(a, out - 5.0, 0)[1:]), (34.0, *turbo_point(a, out - 12.0, 0)[1:]), 8.0, 11.0, round=0.8), blend=4)
    s.add(C.prism("X", outline_points(joint_outline()), jx - jt, jx + 2.5, round=0.8), blend=3)
    # the EGR flange with its boss running back into the duct
    def ring(w, grow):
        return [tuple(EGR_PLANE.from_local_coords((x, y, w))) for x, y in outline_points(egr_outline(grow), 4.0)]
    s.add(C.hull(ring(-7.0, -1.0) + ring(-18.0, -2.0) + ring(-36.0, -9.0), round=5.0), blend=5)
    low = [p for p in ring(-7.0, -1.0) if p[2] < EGR_FACE[2] - 8.0]                       # its lower end runs straight down into the scroll's back
    s.add(C.hull(low + [turbo_point(a, r, x) for a in (12.0, 34.0) for r in (42.0, volute_outside(a) - 1.0) for x in (17.0, 41.0)], round=8.0), blend=5)
    s.add(C.part(extrude(EGR_PLANE * egr_outline(0.4), amount=11.5, both=False, dir=tuple(-EGR_N)) + extrude(EGR_PLANE * egr_outline(0.4), amount=2.5, dir=tuple(EGR_N))), blend=2)
    # the raised band over the log
    x0, x1, up = TH_BAND
    r = SOCKET[0] / 2 + up
    band = [(EXY + r * math.cos(math.radians(a)), EXZ + r * math.sin(math.radians(a))) for a in range(-5, 116, 5)]
    s.add(C.prism("X", band + [(EXY - 8, EXZ), (EXY, EXZ - 10)], x0, x1, draft=0.0, round=1.2))
    s.soften(concave=3.5, convex=1.2, smooth=1.3)
    return s.solid(simplify=0.04)


def turbine_core():
    """The gas passages, as a sand core leaves them: ports to the log, down past the EGR port, round the scroll and in to the wheel."""
    s = C.Casting((-LOG_X, F0 - 3, TZ - 78), (LOG_X, 268, 606), grid(0.9))
    deep = LOG_X - SOCKET[2] + 1.5
    s.add(C.rod((-deep, EXY, EXZ), (deep, EXY, EXZ), 20.5))
    for p in (3, 4):
        s.add(C.rod((PORTS_X[p], F0 + 2, PZ), (PORTS_X[p], EXY - 2, PZ), E.PORT_D["ex"] / 2), blend=4)
    s.add(C.capsule((34.0, 158.0, 552.0), (36.0, 152.0, 526.0), 23.0), blend=6)
    pts, rad = volute(5.0)
    s.add(C.tube([(29.0, EXY, EXZ), (29.0, 190.0, 553.0), (29.0, 214.0, 526.0), pts[0]], [18.0, 16.0, 13.5, rad[0] - 1.0]), blend=6)
    s.add(C.tube(pts, rad), blend=2)
    s.add(C.rod((23.0, TY, TZ), (34.0, TY, TZ), 36.0, round=2.0), blend=3)
    s.soften(concave=4.0, convex=1.0, smooth=1.0)
    return s.solid(simplify=0.05)


def turbine_housing():
    od, bore = ELBOW[:2]
    jx, jt, jr, jd = ELBOW_JOINT
    fr, fb, fm, fp = EGR_FLANGE
    big = 400.0
    body = turbine_skin()
    # faces milled off the stock
    face = [box(-big, big, F0 - 30, F0, 480, 660), yz_plate(offset(joint_outline(), 2.5, kind=Kind.ARC), jx, jx + 30.0), box(LOG_X, LOG_X + 30, 120, 215, 530, 620), box(-LOG_X - 30, -LOG_X, 120, 215, 530, 620),
            extrude(EGR_PLANE * egr_outline(14.0), amount=20.0, dir=tuple(EGR_N))]
    face += [cyl_x(24.0, -12.0, TH_REAR[0], *p) for p in boss_places()] + [cyl_x(129.0, -12.0, TH_REAR[0] - 0.4, TY, TZ)]      # the bosses, and room for the V-band
    body = body - face
    body = body + cyl_x(VBAND[0], 0.0, TH_REAR[1] + 3.0, TY, TZ)                        # turned: the V-band's flange
    cut = [cyl_x(56, -1.0, TH_X[1] + 2, TY, TZ), cyl_x(bore, TH_X[1] - 5, jx + 1, TY, TZ)]      # the turbine wheel's room, the outlet
    for a in JOINT_DEG:
        q = turbo_point(a, jr, 0)
        cut.append(cyl_x(M10.d + THREAD_DRAW, jx - jt - 1, jx + 1, q[1], q[2]))
    for p in (3, 4):
        cut.append(cyl_y(E.PORT_D["ex"], F0 - 1, F1 + 6, PORTS_X[p], PZ))
    for s in EX_FLANGES[34]:
        cut += [stud_hole(s, F0 - 1, F1 + 1), nut_seat(s, 0.0, NUT_POCKET / 2, F1 + TOUCH / 2, F1 + 34.0)]
    for g in (1, -1):
        cut.append(cyl_x(SOCKET[1], *sorted((g * (LOG_X - SOCKET[2] - 3), g * (LOG_X + 1))), EXY, EXZ))
        cut.append(Solid.make_cone(SOCKET[1] / 2, SOCKET[1] / 2 + 2.0, 2.0, Plane(origin=(g * (LOG_X - 1.0), EXY, EXZ), z_dir=(g, 0, 0))))      # the socket's chamfered mouth
    cut += [EGR_PLANE.location * Pos(0, 0, -14.0) * Cylinder(fp / 2, 15.0, align=MIN3), EGR_PLANE.location * Pos(0, 0, -40.0) * Cylinder(fp / 2 - 1.5, 41.0, align=MIN3)]      # its port, a little narrower behind the machined mouth
    for u in (-fb, fb):
        cut.append(EGR_PLANE.location * Pos(u, 0, -20.0) * Cylinder((M8.d + THREAD_DRAW) / 2, 21.0, align=MIN3))
    return one_casting(body - cut - turbine_core(), "turbine housing")


def joint_outline():
    """The outlet joint's flange: round, with an ear for each of the four studs."""
    jx, jt, jr, jd = ELBOW_JOINT
    ears = [disc(*turbo_point(a, jr, 0)[1:], 10.0) for a in JOINT_DEG]
    return hull(disc(TY, TZ, jd / 2 - 6), *ears)


def egr_outline(grow=0.0):
    """The EGR flange's outline in its own plane (EGR_PLANE: X along the bolts' line)."""
    fr, fb, fm, fp = EGR_FLANGE
    return hull(disc(0, 0, fr + grow), disc(-fb, 0, fm + grow), disc(fb, 0, fm + grow))


ELBOW_SKIN = (61.0, 61.0, 66.0)          # [V+Ph] the elbow as cast, outside: at the joint, in the bend, at the down pipe's flange (v9 to v13: 64 all along)
ELBOW_MARK = ("TT10", 11.0, 1.0)          # [V] the first four of the seven cast characters on its outboard side (the rest cannot be read for certain): text, height, how far they stand up


def elbow_line(n=40):
    """The elbow's middle line as points, joint to down pipe flange."""
    od, bore, bend, dpx, dptop, dpy = ELBOW
    return FilletPolyline((ELBOW_JOINT[0] + TOUCH, TY, TZ), (dpx, dpy, TZ), (dpx, dpy, dptop - 4), radius=bend)


def elbow_skin(grow=0.0):
    """The elbow as cast: 2.5 of stock on the joint face and under the down pipe's flange. grow: the whole skin moved out (for the cast letters)."""
    od, bore, bend, dpx, dptop, dpy = ELBOW
    jx, jt, jr, jd = ELBOW_JOINT
    t, rs, ms, mr = DP_FLANGE
    x0 = jx + TOUCH
    s = C.Casting((x0 - 4, 135, dptop - t - 4), (dpx + 60, 262, TZ + 58), grid(0.6))
    path = elbow_line()
    n = 36
    a, b, c = (d / 2 for d in ELBOW_SKIN)
    q = [path @ (k / n) for k in range(n + 1)]
    rad = [np.interp(k / n, (0.0, 0.5, 1.0), (a, b, c)) for k in range(n + 1)]
    s.add(C.prism("X", outline_points(joint_outline()), x0 - 2.5, x0 + jt + 0.6, round=1.0))
    corners = [(dpx + rs * math.cos(math.radians(g)), dpy + rs * math.sin(math.radians(g))) for g in DP_ANGLES]
    s.add(C.prism("Z", outline_points(hull(disc(dpx, dpy, mr), *[disc(u, v, ms) for u, v in corners])), dptop - t - 2.5, dptop, draft=2.0, wide=-1, exact=dptop - t, round=1.2))
    s.add(C.tube([(p.X, p.Y, p.Z) for p in q], rad), blend=6)
    s.soften(concave=4.0, convex=1.2, smooth=1.0)
    if grow:
        s.d = s.d - grow
    return s.solid(simplify=0.03)


def elbow_mark():
    """The cast letters on the elbow's outboard side, inboard of its bend, reading from the down pipe's flange up to the joint: each stands square to the skin."""
    text, size, up = ELBOW_MARK
    path = elbow_line()
    out = []
    for i, ch in enumerate(text):
        t = 0.80 - 0.10 * i                                                                  # along the elbow, from its lower end
        p, along = path @ t, (path % t) * -1.0
        r = np.interp(t, (0.0, 0.5, 1.0), ELBOW_SKIN) / 2
        inner = along.cross(Vector(0, 1, 0)).normalized()                                     # square to the elbow's plane's line, toward the bend's outside
        inner = inner if inner.dot(Vector(1, 0, 1)) > 0 else inner * -1.0
        lean = math.radians(14.0)
        n_ = (Vector(0, 1, 0) * math.cos(lean) + inner * math.sin(lean)).normalized()
        n_ = (n_ - along * n_.dot(along)).normalized()
        plane = Plane(origin=p + n_ * r, x_dir=along, z_dir=n_)
        flat = Text(ch, font_size=size, font_style=FontStyle.BOLD)
        out.append(extrude(plane * flat, amount=4.0, both=True))
    return out


def outlet_elbow():
    """The cast elbow bolted to the turbine's outlet: forward, then down to the down pipe's three-stud flange."""
    od, bore, bend, dpx, dptop, dpy = ELBOW
    jx, jt, jr, jd = ELBOW_JOINT
    x0 = jx + TOUCH
    t, rs, ms, mr = DP_FLANGE
    corners = [(dpx + rs * math.cos(math.radians(a)), dpy + rs * math.sin(math.radians(a))) for a in DP_ANGLES]
    path = elbow_line()
    body = elbow_skin()
    body = body + (elbow_skin(ELBOW_MARK[2]) & elbow_mark())
    cut = [box(x0 - 30, x0, 100, 300, 380, 560), box(0, 200, 100, 300, dptop - t - 30, dptop - t), tube(path, bore), cyl_z(bore, dptop - t - 1, dptop + 1, dpx, dpy), cyl_x(bore, x0 - 1, x0 + 7.0, TY, TZ)]
    for u, v in corners:
        cut.append(cyl_z(M8.d + THREAD_DRAW, dptop - t - 1, dptop + 1, u, v))
    for a in JOINT_DEG:
        q = turbo_point(a, jr, 0)
        cut += [cyl_x(M10.d + 0.6, x0 - 1, x0 + jt + 1, q[1], q[2]), cyl_x(20.0, x0 + jt, x0 + jt + 9.5, q[1], q[2]), cyl_x(12.0, x0 + jt, x0 + jt + 19.0, q[1], q[2])]      # room for the nut and the stud's end
    return one_casting(body - cut, "turbo outlet elbow"), corners


def down_pipe(corners):
    """The start of the exhaust's down pipe: (its flange with a length of pipe, the gasket over it, the underside of the flange)."""
    _, bore, _, x, y = ELBOW[0], ELBOW[1], ELBOW[2], ELBOW[3], ELBOW[5]
    gt, ft, od, inside, length = DOWN_PIPE
    _, _, ms, mr = DP_FLANGE
    top = ELBOW[4] - DP_FLANGE[0]
    f1 = top - gt - TOUCH
    f0 = f1 - ft
    flat = hull(disc(x, y, mr - 1.0), *[disc(u, v, ms - 1.5) for u, v in corners])
    keep = cyl_x(400.0, x - 400.0, ELBOW_JOINT[0] + 1.0, y, f0)                       # clear of the turbine housing's side of the joint
    holes = [cyl_z(M8.d + 1.0, f0 - 1, top + 1, u, v) for u, v in corners]
    pipe = xy_plate(flat, f0, f1) - keep + cyl_z(od, f1 - length, f1 - 1.0, x, y) - cyl_z(inside, f1 - length - 1, f1 + 1, x, y) - holes
    gasket = xy_plate(flat, f1 + TOUCH, top - TOUCH) - keep - cyl_z(bore + 1.0, f0, top + 1, x, y) - holes
    return one(pipe, "down pipe"), one(gasket, "down pipe gasket"), f0


BACK_PLATE = 54.0                       # [Ph] radius of its compressor end's plate: it reaches the compressor's rim (v1 to v13: 48, 1.2 of metal outside the clamp bolts)


def bearing_skin():
    """The bearing housing as cast: a waisted body that flares into its flange at each end, the oil inlet's boss on top, the drain's foot
    underneath and a hollow on each side between two webs."""
    b0, b1, body_end, f1, bp_d, body_d, fl_d = BH
    ox, od, otop = OIL_BOSS
    dx, dl, dw, ds = DRAIN_FLANGE
    s = C.Casting((b0 - 3, TY - 58, TZ - 58), (f1 + 3, TY + 58, TZ + 58), grid(0.5))
    s.add(C.turned((0, TY, TZ), (1, TY, TZ), [(b0 - 2.5, 0.0), (b0 - 2.5, BACK_PLATE + 1.0), (b1 + 0.9, BACK_PLATE + 1.0, 1.0), (b1 + 0.9, 37.5, 2.0), (-24.0, 34.0, 6.0), (-18.0, 28.0, 8.0), (-11.5, 33.0, 6.0), (body_end, 43.0, 2.0),
                                              (body_end, fl_d / 2 + 1.0), (f1 + 2.5, fl_d / 2 + 1.0), (f1 + 2.5, 0.0)]))
    s.add(C.rod((ox, TY, TZ + 8), (ox, TY, otop + 2.5), 15.0, od / 2), blend=5)
    # the drain: a neck that widens into its flat two-bolt foot
    foot = [(dx - 8.0, TY - dw / 2, 5.0), (dx + 6.4, TY - dw / 2, 5.0), (dx + 6.4, TY + dw / 2, 5.0), (dx - 8.0, TY + dw / 2, 5.0)]
    s.add(C.prism("Z", foot, DRAIN_TOP - 2.5, DRAIN_TOP + 9.0, round=1.0), blend=2)
    s.add(C.hull([(dx + x, TY + y, z) for x, y, z in ((-8, -15, DRAIN_TOP + 7), (6, -15, DRAIN_TOP + 7), (-8, 15, DRAIN_TOP + 7), (6, 15, DRAIN_TOP + 7), (-7, -20, TZ - 18), (6, -20, TZ - 18), (-7, 20, TZ - 18), (6, 20, TZ - 18))], round=5.0), blend=4)
    for y in (-ds, ds):
        s.add(C.rod((dx, TY + y, DRAIN_TOP), (dx, TY + y, DRAIN_TOP + 17.0), 7.6, 7.0, round=2.0), blend=3)
    # webs between the two flanges, and the hollows between them
    for a in (38.0, -32.0, 142.0, 212.0):
        p, q = turbo_point(a, 33.0, -28.0), turbo_point(a, 38.0, -9.0)
        s.add(C.capsule(p, q, 3.2, 3.6), blend=3)
    for a in (3.0, 177.0):
        s.carve(C.capsule(turbo_point(a - 14.0, 36.0, -18.5), turbo_point(a + 14.0, 36.0, -18.5), 8.5), blend=2)
    s.soften(concave=2.5, convex=1.0, smooth=1.0)
    return s.solid(simplify=0.03)


def bearing_housing():
    b0, b1, body_end, f1, bp_d, body_d, fl_d = BH
    ox, od, otop = OIL_BOSS
    dx, dl, dw, _ = DRAIN_FLANGE
    body = bearing_skin()
    big = 200.0
    ring = lambda d, xa, xb: cyl_x(130.0, xa, xb, TY, TZ) - cyl_x(d, xa - 1, xb + 1, TY, TZ)
    face = [cyl_x(big, b0 - 20, b0, TY, TZ), cyl_x(big, f1, f1 + 20, TY, TZ), ring(2 * BACK_PLATE, b0 - 1, b1 + 2), ring(fl_d, body_end - 1.5, f1 + 1), box(b1 + 0.5, body_end - 0.2, TY - 32, TY + 32, DRAIN_TOP - 20, DRAIN_TOP), cyl_z(27.0, otop, otop + 20, ox, TY)]
    n_c, r_c, a_c = CH_CLAMP
    face.append(cyl_x(2 * BACK_PLATE + 4, b1, b1 + 6.6, TY, TZ) - cyl_x(76.0, b1 - 1, b1 + 8, TY, TZ) - cyl_z(26.0, TZ, otop + 30, ox, TY))      # the face the clamp plates sit on, stopping short of the oil inlet's boss
    cut = [cyl_x(8.6, b0 - 1, f1 + 1, TY, TZ)]                                                      # the shaft
    for k in range(n_c):
        q = turbo_point(a_c + 360.0 / n_c * k, r_c, 0)
        cut.append(cyl_x(M5.d + 0.5, b0 - 1, b1 + 1, q[1], q[2]))                                  # the compressor's clamp bolts pass through the back plate
        cut.append(cyl_x(11.5, b1, b1 + 6.6, q[1], q[2]))                                    # room for their heads
    cut.append(cyl_z(fittings.banjo("M12").d + THREAD_DRAW, otop - 15, otop + 1, ox, TY))
    for s in (-1, 1):
        cut.append(cyl_z(M8.d + THREAD_DRAW, DRAIN_TOP - 1, DRAIN_TOP + 14, dx, TY + s * DRAIN_FLANGE[3]))
    cut.append(cyl_z(10, DRAIN_TOP - 1, TZ - 10, dx, TY))
    return one_casting(body - face - cut, "turbo bearing housing")


# the compressor housing as cast (v14), from his photo of the turbo going on and the video
CH_RIM = (-52.0, 57.0, 60.5, 6.5)       # [Ph] the broad rim behind the back plate: X where it ends, its radius; the lugs at the clamp bolts: radius, half width
CH_VOLUTE = ((300.0, 32.0, 7.0), (270.0, 33.0, 8.0), (180.0, 35.5, 10.5), (90.0, 39.0, 12.5), (0.0, CH[5], 14.0))      # [Ph+E] the scroll: degrees from +Y toward +Z, its middle's distance from the shaft, its section's radius
CH_LIP = (6.5, 20.0)                    # [Ph] the rolled lip at the outlet's mouth: width, radius


def compressor_volute(inset=0.0, n=54):
    d, r, s = (np.array(c, float) for c in zip(*CH_VOLUTE))
    t = np.linspace(d[0], d[-1], n)
    from scipy.interpolate import PchipInterpolator
    return [turbo_point(a, q, CH[3]) for a, q in zip(t, PchipInterpolator(-d, r)(-t))], list(PchipInterpolator(-d, s)(-t) - inset)


def compressor_outlet_line():
    sx, oy = CH[3], TY + CH[5]
    oz, oend, obend = CH_SIDE_OUTLET
    return FilletPolyline((sx, oy, TZ), (sx, oy, oz), (sx, oend, oz), radius=obend)      # down out of the scroll, then outboard


def compressor_skin():
    """The compressor housing as cast: rim and lugs, the scroll growing round to the outlet, the outlet's run, the inlet's root."""
    c0, c1, cd, sx, r0, r1, sr = CH
    end, nose_od, bead_od, bore = CH_NOSE
    ood, obore, _ = CH_OUTLET
    oz, oend, obend = CH_SIDE_OUTLET
    s = C.Casting((c0 - 24, TY - 62, oz - 24), (c1 + 3, oend + 3, TZ + 74), grid(0.6))
    rx, rr, rl, rw = CH_RIM
    s.add(C.turned((0, TY, TZ), (1, TY, TZ), [(c0 - 14.0, 0.0), (c0 - 14.0, nose_od / 2 - 0.2), (c0 - 3.0, nose_od / 2 + 0.3, 6.0), (sx - 1.0, 44.0, 8.0), (rx, 45.0, 3.0), (rx, rr, 1.5), (c1 + 2.5, rr), (c1 + 2.5, 0.0)]))
    pts, rad = compressor_volute()
    s.add(C.tube(pts, rad), blend=4)
    # the outlet's run: out of the scroll's end, a little narrower toward the mouth
    line = compressor_outlet_line()
    n = 40
    q = [line @ (k / n) for k in range(n + 1)]
    s.add(C.tube([(p.X, p.Y, p.Z) for p in q[:-3]], [np.interp(k / n, (0.0, 0.3, 0.5, 0.7, 1.0), (14.0, 17.8, 18.5, 20.5, ood / 2 + 1.0)) for k in range(n - 2)]), blend=6)
    s.add(C.rod((sx, oend - 30, oz), (sx, oend + 2.5, oz), ood / 2 + 2.0, ood / 2 + 1.0), C.rod((sx, oend - CH_LIP[0], oz), (sx, oend + 2.5, oz), CH_LIP[1], round=1.5))
    # lugs at the clamp bolts, back over the rim and into the scroll
    n_c, r_c, a_c = CH_CLAMP
    for k in range(n_c):
        a = math.radians(a_c + 360.0 / n_c * k)
        u, v = np.array((math.cos(a), math.sin(a))), np.array((-math.sin(a), math.cos(a)))
        ring = [np.array((TY, TZ)) + u * r + v * w for r, w in ((40.0, -rw - 1), (rl - 2.5, -rw), (rl, -rw + 2.5), (rl, rw - 2.5), (rl - 2.5, rw), (40.0, rw + 1))]
        s.add(C.hull([(x, *p) for x in (rx - 2.0, c1 + 2.5) for p in ring], round=0.8), blend=2.5)
    # bosses: the boost T's on the back of the outlet's run, the wastegate bracket's on top
    tz, tout, tin = BOOST_T
    s.add(C.rod((sx - ood / 2 - tout - 2.0, oend - tin, tz), (sx - 6.0, oend - tin, tz), 8.2, 9.5), blend=4)
    bx, by, bz0, bz1, _ = wg_foot()
    s.add(C.rod((bx, by, TZ + 34.0), (bx, by, bz0 + 2.0), 11.0, 8.2), blend=5)
    s.soften(concave=3.0, convex=1.1, smooth=1.0)
    return s.solid(simplify=0.03)


def compressor_core():
    """The scroll's hollow, open to the outlet."""
    c0, c1, cd, sx, r0, r1, sr = CH
    s = C.Casting((sx - 16, TY - 52, CH_SIDE_OUTLET[0] - 18), (sx + 16, CH_SIDE_OUTLET[1] + 16, TZ + 56), grid(0.7))
    pts, rad = compressor_volute(5.0)
    s.add(C.tube(pts[8:], rad[8:]))
    line = compressor_outlet_line()
    s.add(C.tube([tuple(line @ (k / 40)) for k in range(41)], [np.interp(k, (0, 16), (9.0, CH_OUTLET[1] / 2)) for k in range(41)]))
    s.soften(concave=2.0, convex=0.0, smooth=1.0)
    return s.solid(simplify=0.05)


def compressor_housing():
    c0, c1, cd, sx, r0, r1, sr = CH
    end, nose_od, bead_od, bore = CH_NOSE
    ood, obore, _ = CH_OUTLET
    oz, oend, obend = CH_SIDE_OUTLET
    tz, tout, tin = BOOST_T
    tyy = oend - tin
    bx, by, bz0, bz1, _ = wg_foot()
    body = compressor_skin()
    # milled and turned faces
    t_face = sx - ood / 2 - tout
    body = body - [cyl_x(125.0, c1, c1 + 20, TY, TZ), cyl_y(80.0, oend, oend + 20, sx, oz), cyl_x(24.0, t_face - 20, t_face, tyy, tz), cyl_z(26.0, bz0 - TOUCH, bz0 + 20, bx, by), cyl_x(120.0, c0 - 40.0, c0 - 11.0, TY, TZ)]
    # the inlet's mouth, turned: the hose's seat, its bead and a small chamfer
    prof = Polygon((end + 1.0, 0.0), (end, 1.0), (end, nose_od / 2 - 1.0), (end + 1.0, nose_od / 2), (end + 4.0, nose_od / 2), (end + 5.0, bead_od / 2), (end + 7.0, bead_od / 2), (end + 8.0, nose_od / 2), (c0 - 10.0, nose_od / 2), (c0 - 10.0, 0.0), align=None)
    axis = Plane(origin=(0, TY, TZ), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    body = body + revolve(axis * prof, Axis((0, TY, TZ), (1, 0, 0)))
    cut = [cyl_x(bore, end - 1, c1 - 4, TY, TZ), cyl_x(cd - 40, c1 - 20, c1 + 1, TY, TZ), cyl_x(M8.d + THREAD_DRAW, t_face - 1, sx - obore / 2 + 1, tyy, tz), cyl_z(M6.d + THREAD_DRAW, bz0 - 14.0, bz0 + 1.0, bx, by),
           Solid.make_cone(bore / 2, bore / 2 + 6.0, 8.0, Plane(origin=(end + 7.0, TY, TZ), z_dir=(-1, 0, 0)))]
    cut.append(cyl_y(obore, oend - 8.0, oend + 1, sx, oz))
    n_c, r_c, a_c = CH_CLAMP
    for k in range(n_c):
        p = turbo_point(a_c + 360.0 / n_c * k, r_c, 0)
        cut.append(cyl_x(M5.d + THREAD_DRAW, c1 - 6.0, c1 + 1, p[1], p[2]))       # the clamp bolts' tapped holes
    return one_casting(body - cut - compressor_core(), "compressor housing"), (t_face, tyy, tz)


def compressor_wheel():
    c0, c1, sx = CH[0], CH[1], CH[3]
    hub = Solid.make_cone(6, 20, 26, Plane(origin=(c0 + 2.0, TY, TZ), z_dir=(1, 0, 0)))
    body = hub + cyl_x(44, c0 + 28.0, c0 + 30.0, TY, TZ)
    for k in range(6):
        a = 360 / 6 * k
        blade = Box(22, 1.6, 18, align=MIN3)
        body += Pos(0, TY, TZ) * Rot(a, 0, 0) * Pos(sx, 0, 0) * Rot(0, 0, 18) * blade
    body -= cyl_x(8.1, c0 - 2, c1, TY, TZ)
    return one(body, "compressor wheel")


def turbine_wheel():
    x0 = TH_X[0]
    body = cyl_x(8, CH[0] - 6.0, x0 + 14.0, TY, TZ) + Solid.make_cone(26, 9, 24, Plane(origin=(x0 + 4.0, TY, TZ), z_dir=(1, 0, 0)))
    for k in range(9):
        a = 360 / 9 * k
        blade = Box(26, 1.4, 17, align=MIN3)
        body += Pos(0, TY, TZ) * Rot(a, 0, 0) * Pos(x0 + 18.0, 0, 0) * Rot(0, 0, -20) * blade
    return one(body, "turbine wheel and shaft")


def vband_clamp():
    """The V-band clamp round the turbine housing's and the bearing housing's flanges (his turbo, v8): the band with its
    latch's two blocks, the T-bolt and its nut. Returns (band, bolt, nut)."""
    fd, od, x0, x1, deg = VBAND
    band = ring_x(od, fd + 0.04, x0, x1, TY, TZ)
    u = (0.0, math.cos(math.radians(deg)), math.sin(math.radians(deg)))
    loc = Plane(origin=(0.5 * (x0 + x1), TY, TZ), x_dir=(1, 0, 0), z_dir=u).location
    r_l = od / 2 + 5.0
    for s in (-1, 1):
        band += loc * Pos(0, s * 8.5, r_l) * Box(x1 - x0 - 2.0, 8.0, 12.0)
    band -= loc * Pos(0, 0, r_l) * Rot(90, 0, 0) * Cylinder(3.3, 30.0)
    bolt = loc * Pos(0, -12.5 - TOUCH, r_l) * Rot(90, 0, 0) * fasteners.hex_bolt("M6", 30, threaded=False)
    nut = loc * Pos(0, 12.5 + TOUCH, r_l) * Rot(-90, 0, 0) * fasteners.hex_nut("M6")
    return one(band, "V-band clamp"), bolt, nut


def wg_foot():
    """The wastegate bracket's foot on the compressor housing's top: X, Y of its bolt, its underside and top, and the end
    of the leg it is bent from."""
    pr, pt, pv, (u0, u1), ll = WG_PLATE
    end = can_at((u0 + u1) / 2, pv - pt / 2, -ll)
    top = end.Z - 0.5
    return WG_FOOT[0], WG_FOOT[1], top - pt, top, end


DRAIN_TOP = TZ - 43.18      # [E] underside of the bearing housing's drain boss


def actuator():
    """The owner's can (v8: from the walk-round video): a drawn cup at the back, the crimped rim, the front cover tapering a
    little to its face, the face rising a little to a raised ring and a low boss in its middle, and the hose nipple
    pointing down the face. Returns (solid, the hose's end on the nipple, the nipple's direction)."""
    rb, lb, rr, lr, rc0, rc1, lc = CAN_SHAPE
    body = Pos(0, 0, TOUCH) * Cylinder(rb, lb - TOUCH, align=MIN3) + Pos(0, 0, lb) * Cylinder(rr, lr, align=MIN3)
    w0 = lb + lr - 0.5
    wf = w0 + lc                                                    # the face
    body += Solid.make_cone(rc0, rc1, lc, Plane(origin=(0, 0, w0), z_dir=(0, 0, 1)))
    body += Solid.make_cone(rc1 - 2.0, 14.0, 1.5, Plane(origin=(0, 0, wf - 0.01), z_dir=(0, 0, 1)))
    body += Pos(0, 0, wf + 1.4) * Cylinder(12.0, 1.6, align=MIN3)
    body += Solid.make_cone(9.0, 5.0, 2.5, Plane(origin=(0, 0, wf + 2.99), z_dir=(0, 0, 1)))
    nw = wf - 12.0
    body += Pos(0, rc0 - 4.0, nw) * Rot(-90, 0, 0) * Cylinder(3.0, 17.0, align=MIN3)    # the nipple, down the face
    return one(CAN_PLANE.location * body, "wastegate actuator"), can_at(0, rc0 + 1.5, nw), CAN_Y


def bracket():
    """The zinc plate the can is bolted to (v8): round the can's back, a tab reaching forward with the empty oblong hole,
    and a leg bent back from its lower edge to a foot on the compressor housing's top (the leg and foot are not seen)."""
    pr, pt, pv, (u0, u1), ll = WG_PLATE
    su, sv = SLOT_UV
    sw, sl = WG_SLOT
    face = hull(disc(0, 0, pr), disc(su, sv, 11.0), disc(u0 + 3.0, pv - 3.0, 3.0), disc(u1 - 3.0, pv - 3.0, 3.0))
    slot = hull(disc(su - (sl - sw) / 2, sv, sw / 2), disc(su + (sl - sw) / 2, sv, sw / 2))
    plate = Pos(0, 0, -pt) * extrude(face, amount=pt) - Pos(0, 0, -pt - 1) * extrude(slot, amount=pt + 2)
    plate += Pos((u0 + u1) / 2, pv - pt / 2, -(ll + pt) / 2) * Box(u1 - u0, pt, ll - pt)
    body = CAN_PLANE.location * plate
    bx, by, bz0, bz1, end = wg_foot()
    body += xy_plate(hull(disc(bx, by, 9.0), disc(end.X, end.Y, 8.0)), bz0, bz1)
    body -= cyl_z(M6.d + 0.5, bz0 - 1, bz1 + 1, bx, by)
    return one(body, "wastegate actuator bracket")


# ------------------------------- engine breather -------------------------------
def breather_cyclone():
    """ERR1471, the black plastic cyclone: an upright canister with a snap-on cap, a cone and drain spigot
    under it, an outlet stub on its front, and on the side toward the engine the inlet spigot that pushes
    into the rocker cover with an O ring, the sleeve for the one bolt beside it, and the web joining them.
    Returns (solid, Y of the sleeve's outer end, where the bolt's head sits)."""
    cx, cy, z0, z1, d, ztop, dcap = CYCLONE
    px, pz, pface, pd, pin = CYCLONE_PORT
    bx, bz, bface = CYCLONE_BOSS
    deg, sz, sod, sbore, slen = CYCLONE_STUB
    dod, dbore, dz = CYCLONE_DRAIN
    body = cyl_z(d, z0, z1, cx, cy) + cyl_z(d + 4.0, z0, z0 + 6.0, cx, cy)                # the body and the rim round its bottom
    body += Pos(cx, cy, z0 - 6.0) * Solid.make_cone(22.0, d / 2, 6.0)                     # steep cone: the head's ledge is just under it
    body += Pos(cx, cy, z0 - 16.0) * Solid.make_cone(dod / 2 + 2.0, 22.0, 10.0)
    body += cyl_z(dod, dz, z0 - 15.5, cx, cy)
    cap = cyl_z(dcap, z1 - 3.0, ztop, cx, cy)
    cap = fillet(cap.edges().group_by(Axis.Z)[-1], 4.0)
    cap -= cyl_z(dcap - 20.0, ztop - 1.2, ztop + 1, cx, cy)                               # the cap's sunk middle
    body += cap
    # toward the engine: inlet arm with its spigot, bolt sleeve, web
    body += cyl_y(pd + 3.2, cy + 20.0, pface - 2.7, px, pz) + cyl_y(pd + 6.4, pface - 4.5, pface - 2.7, px, pz) + cyl_y(pd, pface - 3.0, pface + pin, px, pz)
    sleeve_y0 = bface - (CYCLONE_BOLT[1] - 12.0)
    body += cyl_y(14.0, sleeve_y0, bface - TOUCH, bx, bz)
    body += Pos((px + bx) / 2, (sleeve_y0 + bface) / 2 - 4.0, bz) * Box(bx - px, bface - sleeve_y0 - 10.0, 5.0)
    # outlet stub on the front
    a = math.radians(deg)
    u = (math.cos(a), -math.sin(a))

    def at(r):
        return (cx + r * u[0], cy + r * u[1], sz)

    body += tube(Line(at(d / 2 - 8.0), at(d / 2 + 4.0)), sod + 6.0)                     # the moulded socket the outlet spigot pushes into
    body -= tube(Line(at(d / 2 - 6.0), at(d / 2 + 5.0)), sod + 0.1)
    body -= tube(Line(at(d / 2 - 12.0), at(d / 2)), sbore)
    body -= cyl_z(dbore, dz - 1, z0 - 8.0, cx, cy)                                        # drain bore
    body -= cyl_y(pd - 6.0, cy + 26.0, pface + pin + 1, px, pz)                           # inlet bore
    body -= cyl_y(hardware.metric(CYCLONE_BOLT[0]).clearance("medium"), sleeve_y0 - 1, bface + 1, bx, bz)
    body -= cyl_y(pd + 6.6, pface - 2.7, pface + 1.0, px, pz) - cyl_y(pd, pface - 4.0, pface + 2.0, px, pz)      # the O ring's room beside the sleeve
    body -= cyl_y(15.0, sleeve_y0 - 40.0, sleeve_y0, bx, bz)                              # scallop in the body's wall: room for the bolt's head and a socket
    stub = tube(Line(at(d / 2 - 5.9), at(d / 2 + slen)), sod, sbore) + tube(Line(at(d / 2 + slen - 7.0), at(d / 2 + slen - 3.0)), sod + 2.5, sbore)
    stub += tube(Line(at(d / 2 + 4.1), at(d / 2 + 6.0)), sod + 5.0, sbore)              # its collar against the socket
    return one(body, "breather cyclone"), sleeve_y0, one(stub, "breather cyclone outlet")


def hose_run(points, od, bore, radius):
    """A hose through the points with round bends."""
    return tube(FilletPolyline(*points, radius=radius), od, bore)


def worm_clip(p, axis, od, width=9.0):
    """A worm-drive hose clip: the band round a hose of outside diameter od at point p along axis, with its screw housing."""
    a = Vector(*axis).normalized()
    c = Vector(*p)
    band = tube(Line(tuple(c - a * (width / 2)), tuple(c + a * (width / 2))), od + 2.4, od + 0.1)
    side = a.cross(Vector(0, 0, 1))
    if side.length < 0.1:
        side = Vector(0, -1, 0)                                                            # on an upright hose the screw faces outboard
    side = side.normalized()
    plane = Plane(origin=tuple(c + side * (od / 2 + 3.6)), x_dir=tuple(a), z_dir=tuple(side))
    return band + plane * Box(width + 3.0, 7.0, 6.2)


def breather_hoses():
    """{name: shape} for the drain hose ERR1351 and the crankcase breather hose ERR3084 with their clips."""
    cx, cy, z0 = CYCLONE[0], CYCLONE[1], CYCLONE[2]
    od, bore, z_down, z_back, bend = DRAIN_HOSE
    ex, ey, ez = DRAIN_PIPE_END
    top = z0 - 18.0
    drain = routes.line(HERE, "breather drain hose", (cx, cy, top), (0, 0, -1), (ex, ey, ez - 18.0), (0, 0, -1), od, skip=("breather drain", "breather cyclone"), clear=1.5, cuffs=(31.0, 19.0))
    parts = {"breather drain hose": hoses.hose(drain, od, bore),
             "breather drain hose clip 1": worm_clip((cx, cy, top - 8.0), (0, 0, 1), od),
             "breather drain hose clip 2": worm_clip((ex, ey, ez - 11.0), (0, 0, 1), od)}
    od, bore, on, on_block = CRANK_HOSE
    bxp, byp, bzp = BLOCK_BREATHER_PIPE
    (qx, qy, qz), lean = COVER_BREATHER_PIPE
    run, z_over, bend = CRANK_HOSE_RUN
    out = Vector(0, -math.sin(math.radians(lean)), math.cos(math.radians(lean)))          # the cover pipe's direction, outboard
    end = Vector(qx, qy, qz)
    crank = routes.line(HERE, "crankcase breather hose", end - out * on, out, (bxp, byp, bzp - on_block), (0, 0, -1), od, skip=("crankcase breather",), clear=1.0, cuffs=(on - 3.0, on_block), min_radius=42.0)
    parts["crankcase breather hose"] = hoses.hose(crank, od, bore)
    parts["crankcase breather hose clip 1"] = worm_clip(tuple(end - out * (on - 5.0)), tuple(out), od)
    parts["crankcase breather hose clip 2"] = worm_clip((bxp, byp, bzp - on_block + 5.5), (0, 0, 1), od)
    return parts


def runner_path(x, s, dx=0.0):
    """Centre line of one runner: square out of its port, then up and out at a slant into the box's bottom.
    s: which way the pair's two runners splay (-1, +1, or 0 for the pair's middle)."""
    od, bend, ytop, into, splay = RUNNER
    return FilletPolyline((x + dx, F0 + 2.0, PZ), (x + dx, F1 + 6.0, PZ), (x + dx + s * splay, ytop, INLET[4] + into), radius=bend)


def section_plane(path, x_dir=(1, 0, 0)):
    return Plane(origin=path @ 0, x_dir=x_dir, z_dir=path % 0)


def yz_at(x, y, z):
    """A plane square to the engine's length at X = x, its own axes (Y, Z) from the point (y, z)."""
    return Plane(origin=(x, y, z), x_dir=(0, 1, 0), z_dir=(1, 0, 0))


def pillow(x0, x1, y0, y1, z0, z1, r_plan, r_top, r_bottom):
    """The box of a sand casting between x0 and x1: rounded corners in plan at both ends, soft edges along top and bottom."""
    body = xy_plate(Pos((x0 + x1) / 2, (y0 + y1) / 2) * RectangleRounded(x1 - x0, y1 - y0, r_plan), z0, z1)
    body = fillet(body.edges().group_by(Axis.Z)[-1], r_top)
    return fillet(body.edges().group_by(Axis.Z)[0], r_bottom)


def cast_box(x0, x1, y0, y1, z0, z1, r_plan, r_top, r_bottom):
    """v9: the box with its inboard top edge sloped off (BOX_SLOPE), square-ish corners, soft edges."""
    sy_, sz_ = BOX_SLOPE
    body = xy_plate(Pos((x0 + x1) / 2, (y0 + y1) / 2) * RectangleRounded(x1 - x0, y1 - y0, r_plan), z0, z1)
    off = Face(Wire.make_polygon([Vector(x0 - 5, y0 - 1.0, z1 - sz_ - sz_ / sy_), Vector(x0 - 5, y0 + sy_, z1), Vector(x0 - 5, y0 + sy_, z1 + 5), Vector(x0 - 5, y0 - 1.0, z1 + 5)], close=True))
    body = one(body - extrude(off, amount=x1 - x0 + 10, dir=(1, 0, 0)), "inlet box")
    try:
        out = fillet(body.edges().filter_by(lambda e: e.center().Z > z1 - 0.5), r_top)
        if out.is_valid and len(out.solids()) == 1:
            body = out
    except Exception:       # noqa: BLE001  (a finish)
        try:
            body = fillet(body.edges().filter_by(Axis.X).filter_by(lambda e: e.center().Z > z1 - 0.5), r_top)
        except Exception:   # noqa: BLE001
            print("   (the box's top edges were left sharp)")
    try:
        return fillet(body.edges().group_by(Axis.Z)[0], r_bottom)
    except Exception:       # noqa: BLE001
        print("   (the box's bottom edges were left sharp)")
        return body


def box_section(grow=0.0):
    """The box cut across, as (Y, Z): flat top, its inner edge sloped off, a short upright, then the inner wall leaning out and down
    to a flat underside (v11, from photos of the bare part)."""
    x0, x1, y0, y1, z0, z1 = INLET
    sy_, sz_ = BOX_SLOPE
    pts = [(y0 + sy_, z1), (y1, z1), (y1, z0 + 34.0), (y1 - 7.5, z0 + 27.0), (y1 - 10.5, z0), (y0 + 23.0, z0), (y0 + 5.0, z0 + 33.0), (y0 + 1.0, z0 + 37.0), (y0, z1 - sz_)]
    sk = Polygon(*pts, align=None)
    sk = fillet(sk.vertices(), 5.0)
    return offset(sk, grow, kind=Kind.ARC) if grow else sk


def along_x(sk, x0, x1):
    """A sketch drawn in (Y, Z) pushed along the engine."""
    return extrude(yz_at(x0, 0.0, 0.0) * sk, amount=x1 - x0, dir=(1, 0, 0))


def inlet_box(grow=0.0, r_plan=17.0):
    """The box as a solid: its section pushed along the engine, rounded in plan at both ends, the edges of the ends softened."""
    x0, x1, y0, y1, z0, z1 = INLET
    body = along_x(box_section(grow), x0 - grow, x1 + grow)
    plan = xy_plate(Pos((x0 + x1) / 2, (y0 + y1) / 2 + 0.5) * RectangleRounded(x1 - x0 + 2 * grow, y1 - y0 + 3.0 + 2 * grow, r_plan), z0 - 20.0, z1 + 20.0)
    body = one(body & plan, "inlet box")
    for size in ((6.0, 4.0, 2.5) if grow == 0.0 else ()):
        try:
            ends = [e for e in body.edges() if (e.center().X < x0 + 14.0 or e.center().X > x1 - 14.0) and (abs(e.center().Z - z1) < 0.6 or abs(e.center().Z - z0) < 0.6)]
            out = fillet(ends, size)
            if out.is_valid and len(out.solids()) == 1 and 0.9 * body.volume < out.volume < body.volume:
                return out.solids()[0]
        except Exception:       # noqa: BLE001  (a finish)
            pass
    return body


def outline_points(sketch, step=1.5):
    """The outline of a flat sketch as points, arcs cut into short steps."""
    out = []
    for e in sketch.faces()[0].outer_wire().order_edges():
        n = 1 if e.geom_type == GeomType.LINE else max(4, int(e.length / step))
        out += [(e.position_at(k / n).X, e.position_at(k / n).Y) for k in range(n)]
    return out


LEG = (57.0, 168.0)                     # [Ph] a leg's top sheet where it leaves the box: X from, to (front leg; the rear one mirrored)
HUMP = (25.5, 11.0, 192.0)              # [Ph] a runner outside: radius; its tail under the box: radius it ends at, how far out it runs


HEATER_RAIL = ((196.0, 101.5, 655.5), (-207.0, 103.0, 659.5), 13.5)     # the heater pipe behind the legs (cooling v8; 20 across), with 3.5 of air round it


def inlet_skin(voxel=0.9):
    """The inlet manifold as cast, with 2.5 of stock on its two flange faces."""
    x0, x1, y0, y1, z0, z1 = INLET
    sx, sy, sz, sod = SPIGOT
    s = C.Casting((x0 - 18, F0 - 4, 530), (sx + 4, y1 + 8, z1 + 8), voxel)
    # the box: its section, rounded in plan and along the edges of its ends
    sec = outline_points(box_section())
    s.add(C.both(C.prism("X", sec, x0, x1, round=9.0), C.prism("Z", [(x0, y0 - 20, 24), (x1, y0 - 20, 24), (x1, y1 + 1, 20), (x0, y1 + 1, 20)], z0 - 30, z1 + 20)))
    # the two legs
    for pair in IN_FLANGES:
        fl = outline_points(in_outline(pair))
        g = 1.0 if sum(PORTS_X[p] for p in pair) > 0 else -1.0
        lo, hi = sorted((g * LEG[0], g * LEG[1]))
        s.add(C.prism("Y", fl, F0 - 2.5, F1, draft=2.0, wide=-1, round=1.0))
        top = [(g * x, y, z) for x, z in ((94.0, 618.0), (120.0, 618.0), (162.0, 588.0), (55.0, 588.0), (60.0, 566.0), (156.0, 566.0)) for y in (F1 - 9.0, F1 - 1.0)]
        s.add(C.hull(top + [(x, y, z) for x in (lo, hi) for y, z in ((y0 + 0.8, z1 - BOX_SLOPE[1] - 4.0), (y0 + 22.0, z1 - 26.0), (y0 + 22.0, z0 + 10.0))], round=11.0), blend=8)
        xm = sum(PORTS_X[p] for p in pair) / 2
        for p in pair:
            side = 1 if PORTS_X[p] > xm else -1
            path = runner_path(PORTS_X[p], side)
            q = [path @ (k / 14) for k in range(15)]
            r, r_end, y_end = HUMP
            for a, b in zip(q[2:], q[3:]):
                s.add(C.capsule((a.X, a.Y, a.Z), (b.X, b.Y, b.Z), r), blend=9)
            e = q[-1]
            s.add(C.capsule((e.X, e.Y, e.Z - 1.0), (e.X + side * 3.0, y_end, z0 + r_end + 1.0), r, r_end), blend=12)
        b, _ = IN_FLANGES[pair]
        bx, bz = stud_xz(b)
        s.add(C.rod((bx, F1 - 2, bz), (bx, BOLT_SEAT_Y + 1, bz), 11.0, 10.0), blend=5)
    # ribs: a frame across the underside and up the inner wall between the legs
    band = outline_points(box_section(3.0))
    low = C.box(-400, 400, y0 - 8, y1 - 8, z0 - 6, z0 + 33)
    for x in UNDER_RIBS:
        s.add(C.both(C.prism("X", band, x - 3.4, x + 3.4), low), blend=2.5)
    for y in (y0 + 28.0, y1 - 15.0):
        s.add(C.box(UNDER_RIBS[-1], UNDER_RIBS[0], y - 3.4, y + 3.4, z0 - 3.0, z0 + 5), blend=2.5)
    # ribs along the top and the sloped edge, cleared round the badge pad; the pad
    nf, fw, fh, fm, fy0, fy1 = FINS
    bx, ba, bb, bh, bm = BADGE
    ym = (y0 + y1) / 2
    oval = lambda k: [(bx + (ba + k) * math.cos(t * math.pi / 40), ym + (bb + k) * math.sin(t * math.pi / 40)) for t in range(80)]
    gap = C.prism("Z", oval(bm), z1 - 1, z1 + 12)
    for k in range(nf):
        y = fy0 + (fy1 - fy0) * k / (nf - 1)
        s.add(C.less(C.prism("X", [(y - fw / 2 - 0.5, z1 - 2), (y + fw / 2 + 0.5, z1 - 2), (y + fw / 2 - 0.2, z1 + fh, 1.0), (y - fw / 2 + 0.2, z1 + fh, 1.0)], x0 + fm, x1 - fm, round=1.0), gap))
    tilt = math.atan2(BOX_SLOPE[1], BOX_SLOPE[0])
    for y in SLOPE_FINS:
        z = z1 - BOX_SLOPE[1] * (y0 + BOX_SLOPE[0] - y) / BOX_SLOPE[0]
        turn = lambda u, v: (y + u * math.cos(tilt) - v * math.sin(tilt), z + u * math.sin(tilt) + v * math.cos(tilt))
        s.add(C.prism("X", [(*turn(-fw / 2, -2),), (*turn(fw / 2, -2),), (*turn(fw / 2 - 0.2, fh), 1.0), (*turn(-fw / 2 + 0.2, fh), 1.0)], x0 + fm + 2, x1 - fm - 2, round=1.0))
    s.add(C.prism("Z", oval(0.0), z1 - 2, z1 + bh, round=0.8))
    # the front end: a flare into the hose spigot, the EGR valve's blank pad; the rear end: the drain plug's boss, a stub; the shield's bosses
    s.add(C.rod((x1 - 24, sy, sz), (x1 + 9, sy, sz), sod / 2 + 2.0, sod / 2 - 1.5), blend=6)
    ex, ey, ed, eh = EGR_PAD
    s.add(C.prism("Z", [(ex - 21, ey - 12, 6), (ex - 10, ey - 23, 6), (ex + 10, ey - 23, 6), (ex + 20, ey - 10, 6), (ex + 20, ey + 12, 6), (ex + 8, ey + 23, 6), (ex - 12, ey + 23, 6), (ex - 21, ey + 11, 6)], z0 - eh, z0 + 8, draft=4, wide=1, round=1.0), blend=3)
    s.add(C.rod((x0 - 13, y1 - 21, z0 + 20), (x0 + 12, y1 - 21, z0 + 20), 8.0, 9.0, round=1.0), C.rod((x0 - 4, *DRAIN_PLUG), (x0 + 16, *DRAIN_PLUG), 11.5, 13.0, round=1.0), blend=5)
    zt = SHIELD[4] + SHIELD[5] + TOUCH
    for q in SHIELD_SCREWS:
        s.add(C.rod((q[0], q[1], zt), (q[0], q[1], z0 + 8), 7.0, 11.0), blend=4)
    s.carve(C.rod(HEATER_RAIL[0], HEATER_RAIL[1], HEATER_RAIL[2]))              # room for the heater pipe that runs behind the legs
    s.soften(concave=3.5, convex=1.0, smooth=1.2)
    return s.solid(simplify=0.04)


def inlet_manifold():
    x0, x1, y0, y1, z0, z1 = INLET
    sx, sy, sz, sod = SPIGOT
    wall = BOX_R[3]
    body = inlet_skin()
    if len(body.solids()) != 1:
        raise RuntimeError("the inlet manifold's casting is not one piece")
    face = [box(-400, 400, F0 - 30, F0, 500, 760)] + [box(q[0] - 9, q[0] + 9, q[1] - 9, q[1] + 9, SHIELD[4] - 20, SHIELD[4] + SHIELD[5] + TOUCH) for q in SHIELD_SCREWS]
    face += [cyl_x(24.0, x0 - 20, x0 - 4.0, *DRAIN_PLUG)]
    body = body - face
    # the hose spigot, turned: a straight end with its bead
    rs = sod / 2
    prof = Polygon((x1 - 20.0, 0.0), (x1 - 20.0, rs), (sx - 9.0, rs), (sx - 8.0, SPIGOT_BEAD / 2), (sx - 6.0, SPIGOT_BEAD / 2), (sx - 5.0, rs), (sx, rs), (sx, 0.0), align=None)
    axis = Plane(origin=(0, sy, sz), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    body = body + revolve(axis * prof, Axis((0, sy, sz), (1, 0, 0)))
    # the casting number across the underside at the rear end (photo 01), read from below
    number = mirror(Text("HRC 2636", font_size=10.0, font_style=FontStyle.BOLD), about=Plane.YZ)
    body = body + C.raised(Pos(-178.0, 172.0) * Rot(0, 0, 90) * number, z0 - 0.9, z0 + 3.0)
    # hollow: the box's chamber and the spigot's bore
    body = body - [along_x(box_section(-wall), x0 + wall, x1 - wall), cyl_x(sod - 8.0, x1 - wall - 2.0, sx + 1, sy, sz)]
    # ports, bolts and studs, as v12 has them
    for pair in IN_FLANGES:
        for p in pair:
            xm = sum(PORTS_X[q] for q in pair) / 2
            path = runner_path(PORTS_X[p], 1 if PORTS_X[p] > xm else -1)
            body = body - [sweep(section_plane(path) * Circle(E.PORT_D["in"] / 2), path=path), cyl_y(E.PORT_D["in"], F0 - 1, F0 + 3, PORTS_X[p], PZ)]
        b, s = IN_FLANGES[pair]
        bx_, bz_ = stud_xz(b)
        sx_, sz_ = stud_xz(s)
        body = body - [cyl_y(M8.d + 1.0, F0 - 1, BOLT_SEAT_Y + 1, bx_, bz_), cyl_y(20, BOLT_SEAT_Y, BOLT_SEAT_Y + 80, bx_, bz_), cyl_y(M8.d + 1.0, F0 - 1, F1 + 1, sx_, sz_),
                       Pos(sx_, (F0 + F1) / 2, sz_ - 15) * Box(M8.d + 1.0, F1 - F0 + 2, 30), cyl_y(22, F1, F1 + 14, sx_, sz_)]
    body = body - [cyl_x(CORE_PLUG[2], x0 - 1, x0 + 8, *CORE_PLUG[:2]), cyl_x(12.1, x0 - 5, x0 + 14, *DRAIN_PLUG)] - [cyl_z(M5.d + THREAD_DRAW, SHIELD[4], z0 + 5, *q) for q in SHIELD_SCREWS]
    pieces = body.solids(50.0)
    if len(pieces) != 1:
        raise RuntimeError(f"the inlet manifold came out in {len(pieces)} pieces: {[round(p.volume) for p in pieces]}")
    return body.largest()


CORE_PLUG = (170.0, 652.0, 26.0) # [E] Y, Z on the rear end, diameter
DRAIN_PLUG = (141.0, 641.0)       # [E] low on the rear end, inboard (seller photos)
UNDER_RIBS = (112.0, 56.0, 0.0, -56.0)      # [Ph] the four ribs across the underside: X of each
SHIELD_SCREWS = ((-82.0, 203.0), (-140.0, 209.0))   # [Ph] on two bosses along the outer edge of the underside


def heat_shield():
    """The pressed plate that hangs from two bosses under the inlet manifold, outboard of the rear exhaust pipe (v11, photos): a tab under the
    bosses, then down with a gentle curve inward, its lower corners rounded."""
    x0, x1, y0, y1, zb, t = SHIELD
    zl = SHIELD_LOW
    outer = [Line((y1, zb + t / 2), (y0 + 3.0, zb + t / 2)), RadiusArc((y0 + 3.0, zb + t / 2), (y0, zb + t / 2 - 3.0), -3.0), Line((y0, zb + t / 2 - 3.0), (y0, zb - 30.0)), RadiusArc((y0, zb - 30.0), (y0 - 9.0, zl), 150.0)]
    path = Wire(outer)
    face = yz_at(x0, 0, 0) * make_face(offset(path, t / 2))
    body = extrude(face, amount=x1 - x0, dir=(1, 0, 0))
    keep = Plane(origin=(0, y0 - 40.0, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * (Pos((x0 + x1) / 2, (zb + 40.0 + zl) / 2) * RectangleRounded(x1 - x0, zb + 40.0 - zl, 24.0))
    body = body & extrude(keep, amount=120.0, both=True)
    for q in SHIELD_SCREWS:
        body -= cyl_z(M5.d + 1.0, zb - 2, zb + t + 2, *q)
    return one(body, "inlet heat shield")


T_FACE = (CH[3] - CH_OUTLET[0] / 2 - BOOST_T[1], CH_SIDE_OUTLET[1] - BOOST_T[2], BOOST_T[0])      # the boost T's face on the compressor's outlet


def g_exhaust(put):
    put("manifold gasket", gasket())
    put("exhaust manifold front", exhaust_pipe(1))
    put("exhaust manifold rear", exhaust_pipe(-1))
    n = 0
    for i, kind in enumerate(STUD_KIND):
        if kind != "M10 stud":
            continue
        n += 1
        x, z = stud_xz(i)
        w = fasteners.plain_washer("M10")
        put(f"exhaust manifold washer {n}", on_axis(w, (x, F1 + TOUCH, z), "+y"))
        put(f"exhaust manifold nut {n}", on_axis(fasteners.hex_nut("M10"), (x, F1 + TOUCH + w.bounding_box().max.Z + TOUCH, z), "+y"))

    put("turbine housing", turbine_housing())
    elbow, corners = outlet_elbow()
    put("turbo outlet elbow", elbow)
    jx, jt, jr, jd = ELBOW_JOINT
    for k, a in enumerate(JOINT_DEG, 1):
        q = turbo_point(a, jr, 0)
        put(f"turbo outlet elbow stud {k}", cyl_x(M10.d, jx - jt, jx + jt + 17.0, q[1], q[2]))
        put(f"turbo outlet elbow nut {k}", on_axis(fasteners.hex_nut("M10"), (jx + jt + 2 * TOUCH, q[1], q[2]), "+x"))
    for k, (u, v) in enumerate(corners, 1):
        put(f"down pipe stud {k}", cyl_z(M8.d, ELBOW[4] - DP_FLANGE[0] - 22, ELBOW[4] - 0.1, u, v))
    pipe, seal, under = down_pipe(corners)
    put("down pipe", pipe)
    put("down pipe gasket", seal)
    for k, (u, v) in enumerate(corners, 1):
        put(f"down pipe nut {k}", on_axis(fasteners.hex_nut("M8"), (u, v, under - TOUCH), "-z"))


def g_turbo(put):
    put("turbo bearing housing", bearing_housing())
    ch, t_face = compressor_housing()
    put("compressor housing", ch)
    put("compressor wheel", compressor_wheel())
    put("compressor wheel nut", on_axis(fasteners.hex_nut("M8"), (CH[0] + 1.98, TY, TZ), "-x"))
    put("turbine wheel and shaft", turbine_wheel())
    band, bolt, nut = vband_clamp()
    put("turbo V-band clamp", band)
    put("turbo V-band clamp bolt", bolt)
    put("turbo V-band clamp nut", nut)
    # the compressor's clamp bolts and plates round the back plate (they screw forward-facing into the housing's rim)
    n_c, r_c, a_c = CH_CLAMP
    for k in range(n_c):
        a = a_c + 360.0 / n_c * k
        q = turbo_point(a, r_c, 0)
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        tab = hull(disc(q[1] - 1 * u[0], q[2] - 1 * u[1], 4.5), disc(q[1] + 4 * u[0], q[2] + 4 * u[1], 4.5))
        plate = yz_plate(tab, BH[1] + TOUCH, BH[1] + 2.0) - cyl_x(M5.d + 0.5, BH[1], BH[1] + 3, q[1], q[2])
        put(f"turbo compressor clamp plate {k + 1}", plate)
        put(f"turbo compressor clamp bolt {k + 1}", on_axis(fasteners.hex_bolt("M5", 12, threaded=False), (BH[1] + 2.0 + TOUCH, q[1], q[2]), "+x"))


def g_wastegate(put):
    # wastegate
    can, nipple, n_dir = actuator()
    put("wastegate actuator", can)
    put("wastegate actuator bracket", bracket())
    bx, by, bz0, bz1, _ = wg_foot()
    put("wastegate actuator bracket bolt", on_axis(fasteners.hex_bolt("M6", 16, threaded=False), (bx, by, bz1 + TOUCH), "+z"))
    # the boost T in the back of the compressor's outlet: its branch points up (the wastegate hose), its run out the back
    # (the boost line)
    t_x, ty_, tz = T_FACE
    tx = t_x - 12.0                                 # the branch's axis
    tee = cyl_x(12, t_x - 20, t_x - TOUCH, ty_, tz) + cyl_x(M8.d, t_x - 1, t_x + 10, ty_, tz)
    tee += cyl_z(12, tz, tz + 10, tx, ty_) + cyl_z(6, tz + 10, tz + 24, tx, ty_)
    tee += cyl_x(10, t_x - 34, t_x - 20, ty_, tz) + cyl_x(11.5, t_x - 30, t_x - 28, ty_, tz)
    put("boost T", tee)
    # v8: the hose leaves the nipple down the can's face, drops behind the compressor and onto the T's branch
    h_line = routes.line(HERE, "wastegate hose", nipple, n_dir, (tx, ty_, tz + 13.0), (0, 0, -1), 11.0, skip=("wastegate", "boost T"), clear=2.0, cuffs=(12.0, 12.0), slack=0.02)
    put("wastegate hose", hoses.hose(h_line, 11.0, 6.2))
    put("wastegate hose clip 1", worm_clip(tuple(nipple + n_dir * 4.0), tuple(n_dir), 11.0, 6.0))
    put("wastegate hose clip 2", ring_z(14.0, 11.05, tz + 15, tz + 19, tx, ty_))


def g_oil(put):
    # oil feed: block adaptor, union nut, braided pipe with its banjo eye, bolt and washers
    fx, fz = E.TURBO_OIL_FEED_AT[0], ZC + E.TURBO_OIL_FEED_AT[1]
    face = 116.0                               # face of the block's boss round the hole (block v13: SKIRT_Y + 4)
    put("turbo oil feed adaptor", cyl_y(15.9, face - 11, face + TOUCH, fx, fz) + on_axis(fittings.hex_prism(22, 8 - TOUCH), (fx, face + TOUCH, fz), "+y")
        + cyl_y(12.0, face + 7, face + 20, fx, fz))
    put("turbo oil feed union nut", on_axis(fittings.union_nut("M12", 9.0), (fx, face + 8 + TOUCH, fz), "+y"))
    bj = fittings.banjo("M12")
    ox, _, otop = OIL_BOSS
    eye_z = otop + TOUCH + bj.washer_t + TOUCH + bj.eye_w / 2
    eye = Pos(ox, TY, eye_z) * fittings.banjo_eye("M12", pipe_d=9.0, tail=10.0, tail_deg=90)       # v8: the pipe leaves outboard
    feed = routes.line(HERE, "turbo oil feed pipe", (ox, TY + bj.eye_od / 2 + 9, eye_z), (0, 1, 0), (fx, face + 20.5, fz), (0, -1, 0), 9.0, skip=("turbo oil",), clear=1.0,
                       cuffs=(4.0, 8.0), min_radius=14.0, via=[((-10.0, 240.0, 445.0), 10.0), ((14.0, 232.0, 395.0), 12.0), ((30.0, 180.0, 330.0), 15.0)])      # a braided hose down the outboard side
    put("turbo oil feed pipe", hoses.hose(feed, 9.0) + eye)
    put("turbo oil feed washer 1", Pos(ox, TY, otop + TOUCH) * fittings.seal_washer("M12"))
    put("turbo oil feed washer 2", Pos(ox, TY, eye_z + bj.eye_w / 2 + TOUCH) * fittings.seal_washer("M12"))
    put("turbo oil feed banjo bolt", Pos(ox, TY, eye_z + bj.eye_w / 2 + TOUCH + bj.washer_t + TOUCH) * fittings.banjo_bolt("M12"))

    # oil drain: flange and gasket under the bearing housing, pipe down to the block's adaptor
    dx, dl, dw, ds = DRAIN_FLANGE
    gt = 0.8
    put("turbo oil drain gasket", Pos(dx, TY, DRAIN_TOP - TOUCH - gt / 2) * Box(dl, dw, gt)
        - cyl_z(10, 0, 1000, dx, TY) - cyl_z(M8.d + 0.5, 0, 1000, dx, TY - ds) - cyl_z(M8.d + 0.5, 0, 1000, dx, TY + ds))
    fl_top = DRAIN_TOP - 2 * TOUCH - gt
    drain_x, drain_z = E.TURBO_OIL_DRAIN_AT[0], ZC + E.TURBO_OIL_DRAIN_AT[1]
    dface = 98.0                               # face of the block's boss on the ledge
    path = FilletPolyline((dx, TY, fl_top - 1), (dx, TY, 395.0), (drain_x, 140.0, drain_z), (drain_x, dface + 20.5, drain_z), radius=[20.0, 14.0])
    drain = Pos(dx, TY, fl_top - 3.5) * Box(dl, dw, 7.0) + tube(path, 12.0)
    for s in (-1, 1):
        drain -= cyl_z(M8.d + 0.5, fl_top - 8, fl_top + 1, dx, TY + s * ds)
    put("turbo oil drain pipe", drain - cyl_z(9, fl_top - 8, fl_top + 1, dx, TY))
    for k, s in enumerate((-1, 1), 1):
        put(f"turbo oil drain bolt {k}", on_axis(fasteners.hex_bolt("M8", 20, threaded=False), (dx, TY + s * ds, fl_top - 7 - TOUCH), "-z"))
    put("turbo oil drain adaptor", cyl_y(15.9, dface - 12, dface + TOUCH, drain_x, drain_z) + on_axis(fittings.hex_prism(22, 8 - TOUCH), (drain_x, dface + TOUCH, drain_z), "+y")
        + cyl_y(14.0, dface + 7, dface + 20, drain_x, drain_z))
    put("turbo oil drain union nut", on_axis(fittings.union_nut("M14", 12.0), (drain_x, dface + 8 + TOUCH, drain_z), "+y"))


def g_egr(put):
    # EGR blanking plate, its bolts, his exhaust temperature probe and its cable (v8: on the flange's tilted face)
    fr, fb, fm, fp = EGR_FLANGE
    pt = EGR_PLATE_T
    loc = EGR_PLANE.location
    plate = Pos(0, 0, TOUCH) * extrude(egr_outline(), amount=pt - TOUCH) - Pos(0, 0, -1) * Cylinder(3.2, pt + 2, align=MIN3)
    for u in (-fb, fb):
        plate -= Pos(u, 0, -1) * Cylinder((M8.d + 0.5) / 2, pt + 2, align=MIN3)
    put("EGR blanking plate", loc * plate)
    for k, u in enumerate((-fb, fb), 1):
        put(f"EGR blanking plate screw {k}", loc * Pos(u, 0, pt + TOUCH) * fasteners.hex_bolt("M8", 20, threaded=False))
    put("exhaust temperature probe", loc * (Pos(0, 0, pt + TOUCH) * fittings.hex_prism(14, 10) + Pos(0, 0, -12.0) * Cylinder(3.0, pt + 12.0 + 34.0, align=MIN3)))
    c0, c1 = Vector(*egr_at(0, pt + 34.0 + TOUCH)), Vector(*egr_at(0, pt + 54.0))
    c_line = routes.line(HERE, "exhaust temperature probe cable", c0, c1 - c0, CABLE_END, CABLE_WAY, 5.0, skip=("exhaust temperature", "EGR"), clear=2.0, cuffs=(8.0, 6.0), min_radius=18.0)
    cable = hoses.hose(c_line, 5.0) + Plane(origin=CABLE_END, z_dir=CABLE_WAY).location * Pos(0, 0, -0.5) * Cylinder(4.5, 12.5, align=MIN3)      # its plug
    put("exhaust temperature probe cable", cable)


def g_inlet(put):
    # inlet manifold and its pieces
    put("inlet manifold", inlet_manifold())
    for k, pair in enumerate(IN_FLANGES, 1):
        b, s = IN_FLANGES[pair]
        bx, bz = stud_xz(b)
        put(f"inlet manifold bolt {k}", on_axis(fasteners.hex_bolt("M8", 85, threaded=False), (bx, BOLT_SEAT_Y + TOUCH, bz), "+y"))
        sx_, sz_ = stud_xz(s)
        w8 = fasteners.plain_washer("M8")
        put(f"inlet manifold washer {k}", on_axis(w8, (sx_, F1 + TOUCH, sz_), "+y"))
        put(f"inlet manifold nut {k}", on_axis(fasteners.hex_nut("M8"), (sx_, F1 + 2 * TOUCH + w8.bounding_box().max.Z, sz_), "+y"))
    x0 = INLET[0]
    xd = x0 - 4.0
    cup = cyl_x(CORE_PLUG[2] - 0.1, x0, x0 + 8, *CORE_PLUG[:2]) - cyl_x(CORE_PLUG[2] - 3.1, x0 - 1, x0 + 6.5, *CORE_PLUG[:2])
    put("inlet manifold core plug", cup)
    put("inlet manifold drain plug washer", ring_x(18.0, 12.4, xd - 1.5, xd - TOUCH, *DRAIN_PLUG))
    put("inlet manifold drain plug", on_axis(fasteners.hex_bolt("M12", 12, threaded=False), (xd - 1.5 - TOUCH, *DRAIN_PLUG), "-x"))
    put("inlet manifold heat shield", heat_shield())
    for k, p in enumerate(SHIELD_SCREWS, 1):
        put(f"inlet heat shield bolt {k}", on_axis(fasteners.hex_bolt("M5", 14, threaded=False), (p[0], p[1], SHIELD[4] - TOUCH), "-z"))


def g_boost(put):
    t_x, ty_, tz = T_FACE
    # boost hose (v9): a thin black rubber hose from the compensator's connection, which points inboard, back past the injector pipes, round
    # behind the head under the heat shield and down to the T on the compressor's outlet
    (px_, py_, pz_), d_ = BOOST_PORT
    d_ = Vector(*d_).normalized()
    port = Vector(px_, py_, pz_)
    under, back_x = BOOST_RUN
    p0 = t_x - 36.0
    lead = port + d_ * 26.0
    b_line = routes.line(HERE, "boost pipe", (p0, ty_, tz), (-1, 0, 0), port + d_ * 4.0, d_ * -1, BOOST_PIPE, skip=("boost",), clear=2.0, cuffs=(12.0, 16.0), min_radius=30.0, nodes=150,
                         via=[((-225.0, 262.0, 500.0), 20.0), ((back_x, 190.0, under), 15.0), ((back_x, 40.0, under + 2.0), 15.0)] + [(q, 15.0) for q in BOOST_VIA])
    put("boost pipe", hoses.hose(b_line, BOOST_PIPE) + cyl_x(12.0, p0 - 8, p0, ty_, tz))
    put("boost pipe T hose", ring_x(BOOST_HOSE[3], BOOST_HOSE[2], t_x - 46, t_x - 24, ty_, tz))
    at_port = Plane(origin=tuple(port), z_dir=tuple(d_)).location
    sleeve = at_port * (Cylinder(8.5, 23.0, align=MIN3).moved(Pos(0, 0, -13.0)) - Cylinder(6.2, 14.0, align=MIN3).moved(Pos(0, 0, -14.0)) - Cylinder(BOOST_PIPE / 2 + TOUCH, 40.0, align=MIN3).moved(Pos(0, 0, -5.0)))
    put("boost pipe hose", sleeve)
    put("boost pipe hose clip", at_port * (Cylinder(10.2, 5.0, align=MIN3) - Cylinder(8.55, 7.0, align=MIN3).moved(Pos(0, 0, -1.0))).moved(Pos(0, 0, -11.0)))


def g_breather(put):
    # engine breather: the cyclone on the rocker cover's pump side, its O ring and bolt, the two hoses and their clips
    cyclone, y_head, outlet = breather_cyclone()
    put("breather cyclone", cyclone)
    put("breather cyclone outlet", outlet)
    px, pz, pface, pd, _ = CYCLONE_PORT
    put("breather cyclone O-ring", Pos(px, pface - 1.35, pz) * Rot(90, 0, 0) * Torus(pd / 2 + 1.6, 1.25))
    put("breather cyclone bolt", on_axis(fasteners.hex_bolt(CYCLONE_BOLT[0], CYCLONE_BOLT[1], threaded=False), (CYCLONE_BOSS[0], y_head - TOUCH, CYCLONE_BOSS[1]), "-y"))
    for name, shape in breather_hoses().items():
        put(name, shape)


GROUPS = {"exhaust": g_exhaust, "turbo": g_turbo, "wastegate": g_wastegate, "oil": g_oil, "egr": g_egr, "inlet": g_inlet, "boost": g_boost, "breather": g_breather}


def build(folder, groups):
    for g in groups:
        parts = {}
        GROUPS[g](parts.__setitem__)
        for name, shape in parts.items():
            export.save(name, shape if isinstance(shape, (Solid, C.MeshSolid)) else one(shape, name), folder)


def assembly(folder):
    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"manifold gasket": "#7a6f5c", "exhaust manifold": "#5b5550", "exhaust manifold washer": "#c9ccd1", "exhaust manifold nut": "#c9a44a",
              "turbine housing": "#4a4642", "turbo bearing housing": "#8d9399", "compressor housing": "#c2c5c9", "compressor wheel": "#d8dade",
              "compressor wheel nut": "#c9a44a", "turbine wheel": "#6c7176", "turbo V-band clamp": "#c9ccd1", "down pipe stud": "#c9ccd1", "down pipe": "#7a5a4c", "down pipe gasket": "#8d9399", "down pipe nut": "#c9ccd1",
              "turbo outlet elbow": "#4a4642", "turbo outlet elbow stud": "#c9ccd1", "turbo outlet elbow nut": "#c9a44a",
              "turbo compressor clamp": "#c9ccd1",
              "wastegate": "#bfae6a", "wastegate actuator": "#c2a550", "wastegate actuator bracket": "#b4b8bc", "wastegate actuator bracket bolt": "#c9ccd1", "wastegate hose": "#1b1c1e", "wastegate hose clip": "#c9ccd1",
              "turbo oil feed pipe": "#9ea3a8", "turbo oil": "#c9a44a", "turbo oil drain pipe": "#8d9399", "turbo oil drain gasket": "#7a6f5c",
              "EGR blanking plate": "#5a4a3e", "EGR blanking plate screw": "#6a6c70", "exhaust temperature probe": "#c9ccd1", "exhaust temperature probe cable": "#1b1c1e",
              "inlet manifold": "#b9bcc0", "inlet manifold bolt": "#c9a44a", "inlet manifold washer": "#c9ccd1", "inlet manifold nut": "#c9a44a",
              "inlet manifold core plug": "#c9a44a", "inlet manifold drain plug": "#c9ccd1", "inlet manifold heat shield": "#d4d6d9",
              "inlet heat shield bolt": "#c9a44a", "boost pipe": "#1b1c1e", "boost T": "#c9a44a", "boost pipe T hose": "#1b1c1e",
              "boost pipe hose": "#1b1c1e", "boost pipe hose clip": "#c9ccd1",
              "breather cyclone": "#1b1c1e", "breather cyclone outlet": "#c9ccd1", "breather cyclone O-ring": "#3a3d40", "breather cyclone bolt": "#c9a44a",
              "breather drain hose": "#232527", "breather drain hose clip": "#c9ccd1",
              "crankcase breather hose": "#232527", "crankcase breather hose clip": "#c9ccd1"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "manifolds.fsass").write_text(json.dumps({"name": "300Tdi manifolds and turbo v15", "parts": rows}, indent=1))



def main(folder, args):
    groups = [a for a in args if a in GROUPS]
    if groups:
        build(folder, groups)
        return 0
    if "check" not in args:
        build(folder, GROUPS)
    assembly(folder)
    _, problems = export.check(folder)
    for label, other in OTHERS:
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE, sys.argv[1:]))
