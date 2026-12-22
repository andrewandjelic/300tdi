"""300Tdi engine, section 7, version 7: the cooling system on the engine.

    python "engine_300tdi/07 cooling/v7/cooling.py"                      everything, then the checks
    python "engine_300tdi/07 cooling/v7/cooling.py" pump thermostat      only those groups, no checks (groups: pump, water, thermostat, hose, fan)
    python "engine_300tdi/07 cooling/v7/cooling.py" check                only the checks

What changed from v6: only the fan drive, to suit the front cover drawn from the bare part (timing case v10).
    fan hub      its shaft runs in the bearing inside the cover's tower; a flange with four round lugs stands just
                 in front of the tower (X 391.5; v6: 362), found in two photos of the bare cover (90 to 95 in front of the
                 joint) and in the pulley's bolts in his video (X 399 to 404). The nose is thicker, 24 (v6: 20).
    fan pulley   its middle stands 13 in front of its rim, as in his video (v6: 7 behind the front of the rim). The belt runs where it did.
    coupling, fan  22 further forward, on the longer hub.
Everything else is v6's; its files are copied.

What changed in v6 (still in), from v5: the shapes and sizes at the front, from the geometry audit of 2026-12-21
(reference/photos/checks/geometry audit 2026-12-21/findings.md). His walk-round video's own point
cloud (COLMAP, lined up with the model on the rocker cover screws, the access plate bolts and, new,
seven head bolts) gives the thermostat housing, the elbow, the hoses and the tensioner to 1 to 3 mm;
his photo 8 gives the pulleys' true sizes from the shapes of their rims alone (0.5 px, scaled by the
164 mm crank pulley); the bare casting on the Mahker engine's stand gives the pump housing's shape.
    elbow        v2 to v5 had it curl down and back under itself. It lies level: out of the
                 housing's cam side, straight round to the front in a tight C, and back toward the
                 manifold side in front of the housing (its mouth's axis at X 355, 389 above the crank,
                 the cast pipe 47 to 50 thick), with a round lump under its cam-side corner.
    thermostat   the housing is a compact box, not a tower: 68 x 55 x 72, its front 7 further
                 forward (X 314), its top 10 higher; the lower front edge is well rounded. The plug is
                 smaller, the heater hose's spigot is a short stub at the front of the cam side
                 (v5: a 34 mm pipe out of the top), the elbow's bolts stand above and below it.
    bypass       a 32 mm hose (v5: 26) that leaves the housing toward the manifold side, rises a
                 little, runs 100 mm out and comes down on a stub on the water pump's shoulder at
                 (Y 147, X 302). v5 took it straight down beside the thermostat housing.
    pump housing the arm to the tensioner is a wide flat-topped shelf with a wall behind it and a truss
                 of thin ribs in front (v5: a flat plate with two pockets); a round body behind the
                 pump, the bottom hose's spigot 8 further back and 4 higher; the tensioner's pad moves
                 to (-19, 290) and 22 further back, so the tensioner's case can be as deep as it is.
    water pump   shaft from (177, 315) to (163, 309); pulley 118 over the ribs, 122 over its lips
                 (v5: 138: one arc of the rim read in two frames; the whole rim says otherwise).
    fan pulley   152 over the ribs, 156 over its lips (v5: 158).
    alternator   shaft from (228, 200) to (243, 196), pivot from (238, 274) to (233, 276): the video's
                 points on its body lie on a 59 mm circle about (247, 194), photo 8 has its pulley at
                 Y 241, the catalogue's belt drawing at (241, 201).
    pulleys      grooved pulleys have a lip each side of the belt.
    heater rail  20 thick (v5: 16), 6 to 15 further out, 3 to 7 lower, and 51 shorter at the rear.
    sender       the temperature sender stands in the head's bolt shelf (head v11), not in its front end.
Not changed: fan, coupling, fan hub, every other bolt in the block and the head.
Left out of the drawing: the big blue or black hoses.

What versions 2 to 5 changed, and where each number they set came from, is in v5's notes.

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. Positions in
the parameter block are (Y, Z above the crank) seen from the front. [V] = measured in his video,
[P] = from photos, [C] = catalogue, [E] = estimate.
"""
import json
import math
import pathlib
import sys

import trimesh

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
from build123d import *  # noqa: E402,F401,F403
from partlib import export, fasteners, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402


def newest(section, at_least=None):
    """The newest finished version folder of a section (one that has a .fsass), or the named one."""
    if at_least:
        return ENGINE / section / at_least
    done = [v for v in (ENGINE / section).iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
    return max(done, key=lambda v: int(v.name[1:])) if done else None


OTHERS = ["01 block", "02 crank and pistons", "03 valve gear", "04 head", "05 timing case", "06 oil system", "08 fuel", "09 manifolds", "10 ancillaries"]

# ----------------------------- PARAMETERS (mm) -----------------------------
# where the belt drive's parts are, seen from the front as (Y, Z above the crank): v4 moves them from tdi300's places
# to the owner's photos (photo check 2026-12-10); ancillaries v3 reads these
WATER_PUMP_AT = (163.0, 309.0)   # [V+P] water pump shaft: his photo 8, squared up on six pulley rims, (162.8, 308.6) +/- 2; the video (164 to 172, 306 to 317); v5 (177, 315)
FAN_AT = (-101.0, 174.0)         # [V] fan pulley's spindle: the video, the hub's four bolts and its nose's end, +/- 3 across, +/- 6 up (v4 (-93, 199); tdi300.FAN_AXIS (-82, 181)); on the front cover by timing case v8
PAS_AT = (112.0, 147.0)          # [P+E] power steering pump shaft (tdi300.PAS_PUMP: (123, 149)); his photos have it near (110, 185): the block's water port is in the way
ALT_AT = (243.0, 196.0)          # [V+P] alternator shaft: points on its body in the video (247, 194), its pulley in photo 8 Y 241, the belt drawing (241, 201); v5 (228, 200)
ALT_PIVOT = (233.0, 276.0)       # [V+E] its pivot bolt: the video (224 to 228, 272 to 280), moved out to clear the ring bolt's boss; v5 (238, 274)
PULLEY_D = {"water pump": 118.0, "fan": 152.0}   # [P] over the ribs: rims 121.6 and 155.6 in photo 8, less the lips
PULLEY_LIP = 1.9                  # [P+E] how far the lips each side of the belt stand above the ribs
PAS_SHIFT = (PAS_AT[0] - E.PAS_PUMP[0], PAS_AT[1] - E.PAS_PUMP[1])

# pump housing
JOINT_X = 320.0             # [E] the housing's front face, where the pump bolts on (so the M8 x 120 bolts reach 19 mm into the block)
BODY_BACK_X = 270.0         # [E] back of the housing's main body (the column over the port goes on back to the block)
RING_R = 64.0               # [P] outside radius of the housing round the pump, over its bolt bosses (the spigot's length is measured from here)
RING_CORE = 53.0            # [P+E] its radius between the bosses (the cavity inside is 46)
RING_LOBE = 11.0            # [P+E] metal round each of the pump's five ring bolts
ARM_R = 34.0                # [P] half width of the arm where it leaves the ring
EAR_R = 12.0                # [E] metal round each of the port's three bolts
CAVITY = (92.0, 42.0)       # [E] pump cavity: diameter, depth
CHANNEL = (16.0, 13.0, 36.0)    # [E] channel from the cavity to the port: half width at the pump, at the port, depth
SPIGOT = (0.0, 44.0, 36.0, 45.0, 288.0)     # [V] bottom hose spigot: direction (degrees, 0 = toward +Y), outside, bore, length beyond the ring, X (the hose on it is centred at X 289 in the video)
SPIGOT_UP = 4.0             # [V] its axis above the pump's shaft (313 in the video)
STUB_L = 18.0               # [E] how far its pipe stands out of the boss (the hose bends right above it)
STUB = (147.0, 302.0, 346.0, 34.0, 14.0)    # [V] bypass stub's boss on the pump's shoulder, just behind the joint: Y, X, bottom (Z above the crank), diameter, drilling
TENSIONER_AT = (-19.0, 290.0)     # [V] the tensioner's stud: the nut and the round case in the video, +/- 2 (tdi300.BELT_TENSIONER_PAD (-10, 285))
PAD = (62.0, 286.0, 300.0)  # [V+E] tensioner pad: diameter, back, face (the stud M10 x 75 ends at X 363 in the video)
PAD_CUT = 268.0             # [E] nothing of the pad below this height: the timing case's top corner is there
SHELF = ((3.0, 336.0), (132.0, 340.0), 9.0, 281.0, 317.0)      # [V+P] the arm's flat-topped shelf: its two ends as (Y, Z), half its height, back, front
WALL = (281.0, 288.0)       # [P+E] the wall behind the ribs, between shelf, pad and water port
TRUSS = ((16.0, 330.0), (62.0, 286.0), (112.0, 334.0))          # [P] nodes of the ribs: under the shelf, in the middle (a round boss), under the shelf again
RIB_T, RIB_X = 6.0, 313.0   # [P+E] the ribs: thickness, front edge
REAR_BODY = (66.0, 122.0, 226.0, 281.0, 311.0)    # [P+E] the round body behind the pump: diameter, from Y, to Y, X, Z above the crank
SPIGOT_TAB = (16.0, 26.0, 5.0)            # [P] the flat tab on top of the spigot's root: along Y, along X, thickness
SPIGOT_WEB = (40.0, 30.0, 10.0)           # [E] web under the bottom hose spigot: how far round the ring it starts (degrees), how far along the spigot it reaches, thickness
FRAME = tuple((y + PAS_SHIFT[0], z + PAS_SHIFT[1]) for y, z in ((88.0, 118.0), (158.0, 112.0), (165.0, 186.0), (92.0, 180.0)))   # [E] four lugs round the power steering pump's shaft (v4: moved with it)
FRAME_X = (272.0, 296.0)    # [E] the lugs along the engine
FRAME_PLATE = 12.0          # [E] the frame's plate round each lug
FRAME_WINDOW = 33.0         # [E] radius of the round window in the frame
ALT_BOSS = ALT_PIVOT        # [P+E] the lug for the alternator's M8 x 125 bolt [C], between the two ears on the alternator's top (v3: a boss below it, between two feet)
ALT_BOSS_X = (240.0, 299.0) # [E]
ALT_LUG_D = 20.0            # [E] the lug's diameter (3 mm over the alternator's body, 6 under the spigot)
ALT_LUG_WEB = (330.0, 270.0)    # [E] the web that carries the lug: to the ring at this direction from the pump's shaft (degrees), from this X to the lug's front
LUG_D = 22.0                # [E]
FOOT_X = 262.0              # [E] front of the lug on the stud (stud M8 x 52: 12 in the block, the nut in front)
BOLT_LUG_X = 278.0          # [E] front of the lug of the M8 x 65 bolt (19 mm of it in the block)
SOFT = 3.0                  # [E] rounding of the housing's cast edges

# water pump
PUMP_GASKET_T = 0.5         # [E] gasket ERR3284
PUMP_FLANGE_T = 12.0        # [E]
RING_BOLTS = (55.0, (273.9, 338.4, 53.9, 151.9, 202.5))   # [P] the five M8 x 30 round the ring: radius, directions (degrees), off the gasket's holes (the last moved clear of the channel; v4: 202.5, v3 200.9, where its boss met the pump's arm in a sliver)
NOSE = (70.0, 46.0, 13.0, 16.0)   # [E] bearing nose: diameter at the flange, at the tip, length of the taper, length of the straight part
NOSE_WEBS = ((16.0, 103.0, 176.0, 306.0), 50.0, 19.0, 4.0)   # [E] webs from the nose down to the flange: directions (degrees, between the bolts), radius of their feet, how far up the nose they reach, thickness
SHAFT_D = 16.0              # [E]
IMPELLER = (80.0, 303.0, 3.0, 9.0, 6)   # [E] impeller: diameter, X of its back plate, plate thickness, vane height, vanes
HUB = (40.0, 9.0, 8.0, 372.0)   # [P] three-cornered hub: bolt circle, metal round each bolt, thickness, X of its front face
PUMP_PULLEY = PULLEY_D["water pump"]           # [P] pump pulley ERR3734, outside diameter

# fan drive
FAN_HUB = (20.0, 17.0, 9.5, 52.0, 342.0, 385.0, 391.5, 24.0, 411.0)   # [V+Ph] the fan hub: shaft, radius of its middle, radius of its four lugs, bolt circle, shaft's back end, flange's back, flange's front, nose diameter, nose's end
NOSE_THREAD = ("M24", 14.0, 23.6)   # [V+E] the nose is threaded for the coupling's nut: thread, its length back from the nose's end, the plain neck behind it
FAN_PULLEY = PULLEY_D["fan"]                   # [P] fan pulley ERR3735, outside diameter
RIB_DEPTH = 2.3             # [E] poly-V groove depth (as the crank pulley's)
RIM = (3.5, 1.5)            # [E] metal under the grooves; how far the rim runs past the belt each side
PUMP_DISH = (31.0, 41.0, 5.0)       # [P] the pump pulley's pressed face: flat round the bolts out to this radius, the step ends at this radius, how far forward the outer part sits
FAN_DISH = (54.0, 60.0, -13.0)      # [V] the same for the fan pulley: its middle stands forward of the rim
COUPLING = (124.0, 418.0, 446.0, 144.0, 426.0, 6.0, 40)    # [P+E] viscous coupling ERR2266: body diameter, back, front, fan flange diameter, flange back, flange thickness, cooling fins
COUPLING_FRONT = (55.0, 24.0, 6.0, 1.6)         # [P] its finned front: radius of the drum's front, where the fins start, their height, their thickness
FAN = (430.0, 11, 132.0)                        # [P+E] fan ERR2789: diameter, blades (counted on the catalogue drawing), bolt circle
FAN_BLADE = ((79.0, 58.0, 36.0, 4.0), (130.0, 80.0, 30.0, 3.2), (185.0, 96.0, 24.0, 2.8), (215.0, 90.0, 21.0, 2.6))   # [P+E] blade sections from the ring to the tip: radius, chord, pitch (degrees from the plane it turns in), thickness
FAN_CAMBER = 0.05                               # [E] how far a blade is bowed, as a part of its chord
FAN_RING = (76.0, 82.0, 424.0, 456.0)           # [E] the ring the blades stand on: inside radius, outside radius, back, front

# thermostat housing (heights above the head's bottom face)
TH_GASKET_T = 0.5           # [E] gasket ERR3490
TH_FLANGE_T = 10.5          # [E]
TH_NECK = (-20.0, 8.0, 246.0, 272.0, 22.0)      # [E] the neck from the flange up into the housing, between the four bolts: Y0, Y1, X0, X1, bottom
TH_TOWER = (251.0, 314.0, -22.0, 32.5, 82.0, 154.0, 9.0)    # [V] the housing: X0, X1, Y0, Y1, bottom, top, corner radius (front face X 314, top 434 above the crank, manifold side Y 32)
TH_FRONT_R = 20.0           # [P+E] rounding of its lower front edge
TH_JOINT = (285.0, 109.5, 60.0, 44.0, 0.5)      # [V+E] the elbow's joint on the cam side: X, height, pad diameter, chamber bore, how far the pad stands out
TH_EARS = (41.0, 0.0)       # [V+E] the elbow's two bolts: distance from the thermostat's axis, lean from straight up and down (the upper one is seen at X 292, 435 above the crank)
EAR_PAD = 10.5              # [E] metal round each of those bolts
TH_PLUG = (285.0, 12.0, 156.0, 36.0)            # [V] filler plug boss on top: X, Y, height of its top, diameter
TH_SPIGOT = (311.0, 146.5, -44.0, 19.0, 14.0)   # [V+E] heater hose spigot at the front of the cam side: X, height, Y of its end, outside, bore
TH_STUB = (283.0, 111.0, 37.0)                  # [V] bypass pipe on the manifold side: X, height, where its boss ends (Y)
TH_SENSOR = (259.0, 39.0, -34.0)                # [P+E] temperature sensor low on the cam side, in the neck: X, height, where its boss ends (Y)
THERMOSTAT = (52.0, 2.0, 36.0, 22.0)   # [E] thermostat ERR3291: flange, flange thickness, body, body length
ELBOW = (8.0, 50.0, 47.0, 34.0, -49.0, 355.0, 26.0, 22.0)   # [V] elbow ERR3737: flange thickness, the chamber over the thermostat, the cast pipe outside, inside, Y of the limb that runs forward, X of the limb that comes back, bend radius, Y of its mouth
ELBOW_END = (40.0, 31.0, 43.0)    # [V+E] its turned end for the top hose: outside, length, the bead
ELBOW_LUMP = (347.0, -58.0, 33.0, 360.0)     # [V] the round lump under its cam-side corner: X, Y, diameter, bottom (Z above the crank)

# heater rail
HEATER_RAIL = (20.0, 17.0, (196.0, 101.5, 405.5), (-207.0, 103.0, 409.5))    # [V] outside, bore, its front end and its rear end (X, Y, Z above the crank): circles fitted to the video's points in seven slices; v5: 16 thick, 6 to 15 further in, 51 longer at the rear

HEATER_TABS = ((-186.0, 178.0), 20.0, 19.0, 3.0, 6.6)     # [P+E] its two welded tabs: X of each, length along the pipe, reach toward the rocker cover from the pipe's axis, thickness, hole

# bypass
PIPE = (26.0, 20.0, 26.0)   # [V+E] the two pipe stubs: outside, bore, length standing out
HOSE = (32.0,)              # [V] bypass hose ERR5099, a moulded bend: outside
HOSE_BENDS = (412.0, 68.0, 20.0)     # [V] the two corners its middle turns at: height of the first, straight above the pump's stub; Y of the second, straight out from the housing's stub; the bends' radius
TH_PIPE_L = 14.0            # [E] (v4) how far the thermostat housing's bypass pipe stands out (the pump housing's stays PIPE's)
CLIP = (36.4, 9.0)          # [E] hose clips CN100308L: outside, width

THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
XB = E.BLOCK_FRONT_X
HF = E.z(E.HEAD_FACE_H)
M8, M10 = hardware.metric("M8"), hardware.metric("M10")
W, PORT, T = WATER_PUMP_AT, E.PUMP_PORT, TENSIONER_AT
BACK = XB + E.P_GASKET_T                    # back face of the pump housing
PUMP_BACK = JOINT_X + PUMP_GASKET_T         # back face of the pump's flange
PUMP_FRONT = PUMP_BACK + PUMP_FLANGE_T
TH_BACK = E.HEAD_FRONT_X + TH_GASKET_T      # back face of the thermostat housing


def zr(rel):
    return ZC + rel


def zh(h):
    return HF + h


def one(body, what):
    solids = body.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError(f"'{what}' is not one valid solid ({len(solids)} solids)")
    return solids[0]


def disc(p, r):
    """Circle of radius r at (Y, Z above the crank), for a sketch seen from the front."""
    return Pos(p[0], p[1]) * Circle(r)


def hull(*shapes):
    return make_hull((Sketch() + list(shapes)).edges())


def push(sketch, x0, x1):
    """Push a sketch drawn as (Y, Z above the crank) along the engine from x0 to x1."""
    return extrude(Plane(origin=(x0, 0, ZC), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=x1 - x0, dir=(1, 0, 0))


def at(p, d, x0, x1):
    """Cylinder along the engine on the axis through p = (Y, Z above the crank)."""
    return cyl_x(d, x0, x1, p[0], zr(p[1]))


def polar(p, r, deg):
    return (p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg)))


def turned(points, centre):
    """Solid of revolution about the axis along the engine through centre: points are (X, radius)."""
    plane = Plane(origin=(0, centre[0], zr(centre[1])), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return revolve(plane * Polygon(*points, align=None), Axis((0, centre[0], zr(centre[1])), (1, 0, 0)))


def soft(body, r, back=True, front=True, axis=Axis.X):
    """Round the edge loops at a prism's two ends (the ends along the engine, or along another axis); the body as it was if that fails."""
    try:
        groups = body.edges().group_by(axis)
        edges = (list(groups[0]) if back else []) + (list(groups[-1]) if front else [])
        out = fillet(edges, r)
        if out.is_valid and len(out.solids()) == 1 and 0 < out.volume < body.volume:
            return out
    except Exception:           # noqa: BLE001  (a finish, not a fit)
        pass
    return body


def bolt_from_front(size, length, p, seat_x, flanged=True):
    """A bolt along the engine with its head to the front, the underside of the head at seat_x."""
    make = fasteners.hex_flange_bolt if flanged else fasteners.hex_bolt
    return Pos(seat_x, p[0], zr(p[1])) * Rot(0, 90, 0) * make(size, length, threaded=False)


def ring_bolts():
    radius, angles = RING_BOLTS
    return [polar(W, radius, a) for a in angles]


def ring_sketch(shrink=0.0):
    """The housing round the pump seen from the front: a ring with a boss standing out of it at
    each of the pump's five bolts, the inside corners rounded as cast; shrink makes it smaller all round."""
    sk = disc(W, RING_CORE) + [disc(b, RING_LOBE) for b in ring_bolts()]
    return offset(offset(sk, 4.0, kind=Kind.ARC), -4.0 - shrink, kind=Kind.ARC)


def pk_pulley(centre, od, web_x, web_t, bore_r, dish=None):
    """Pressed-steel poly-V pulley on the axis along the engine through centre: grooves across the
    belt's width (tdi300.AUX_BELT_X0 to X1), a rim a little wider, a web from web_x to
    web_x + web_t where it is bolted. dish = (flat radius, step radius, forward): the web is flat
    out to the first radius, then steps forward in a cone, and its outer part sits that far forward."""
    ribs, pitch, _ = E.AUX_BELT
    x0, x1 = E.AUX_BELT_X0, E.AUX_BELT_X1
    ro = od / 2
    rin = ro - RIB_DEPTH - RIM[0]
    lip0, lip1 = x0 - RIM[1], x1 + RIM[1]
    r_flat, r_step, fwd = dish if dish else (rin, rin, 0.0)
    if not (lip0 <= web_x and (fwd < 0 or web_x + web_t <= lip1) and lip0 <= web_x + fwd and web_x + fwd + web_t <= lip1 and bore_r < r_flat <= r_step <= rin):
        raise RuntimeError("the pulley's web is not inside its rim")
    rl, side = ro + PULLEY_LIP, 0.3                          # a lip each side of the belt, clear of its edges
    prof = [(lip0, rin), (lip0, rl - 0.4), (lip0 + 0.4, rl), (x0 - side, rl), (x0 - side, ro), (x0, ro)]
    for k in range(ribs):
        x = x0 + k * pitch
        prof += [(x + pitch / 2, ro - RIB_DEPTH), (x + pitch, ro)]
    prof += [(x1 + side, ro), (x1 + side, rl), (lip1 - 0.4, rl), (lip1, rl - 0.4), (lip1, rin)]
    if dish:
        prof += [(web_x + fwd + web_t, rin), (web_x + fwd + web_t, r_step), (web_x + web_t, r_flat), (web_x + web_t, bore_r), (web_x, bore_r), (web_x, r_flat), (web_x + fwd, r_step), (web_x + fwd, rin)]
    else:
        prof += [(web_x + web_t, rin), (web_x + web_t, bore_r), (web_x, bore_r), (web_x, rin)]
    return turned(prof, centre)


# ----------------------------------------------------------------------------- pump housing
def pump_housing_parts(parts):
    bolts3 = E.PUMP_PORT_BOLTS
    m8t, m8c = M8.d + THREAD_DRAW, M8.clearance("medium")
    # ---- outside ----------------------------------------------------------------------------------
    body = soft(push(ring_sketch(), BODY_BACK_X, JOINT_X), SOFT + 1, front=False)
    body += soft(push(hull(disc(W, ARM_R), *[disc(b, EAR_R) for b in bolts3]), BODY_BACK_X, JOINT_X), SOFT + 1, front=False)
    body += push(hull(*[disc(b, EAR_R) for b in bolts3]), BACK, BODY_BACK_X + 1)                     # column over the port, back to the block
    ang, sd, sbore, slen, sx = SPIGOT
    u = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
    spigot_at = Plane(origin=(sx, W[0], zr(W[1] + SPIGOT_UP)), x_dir=(1, 0, 0), z_dir=(0, u[0], u[1])).location
    body += spigot_at * (cyl_z(sd, 30.0, RING_R + slen) + cyl_z(sd + 3.5, RING_R + slen - 9.0, RING_R + slen - 5.0))
    sy, sxx, sz0, sdia, sdrill = STUB
    rbd, rb0, rb1, rbx, rbz = REAR_BODY                                                               # the round body behind the pump, the spigot's root
    rear = cyl_y(rbd, rb0, rb1, rbx, zr(rbz))
    body += soft(rear, 8.0, axis=Axis.Y)
    tab_y, tab_x, tab_t = SPIGOT_TAB
    body += box(sx - 2.0, sx - 2.0 + tab_x, W[0] + RING_R - 4.0, W[0] + RING_R - 4.0 + tab_y, zr(W[1] + SPIGOT_UP + sd / 2 - 3.0), zr(W[1] + SPIGOT_UP + sd / 2 + tab_t))
    body += cyl_z(sdia, zr(sz0 - 16.0), zr(sz0 + 20.0), sxx, sy)                                     # boss for the bypass stub, on the pump's shoulder
    one(body, "pump housing body")
    pd, px0, px1 = PAD
    (sa, sb, shalf, shx0, shx1), (wx0, wx1) = SHELF, WALL
    n1, n2, n3 = TRUSS
    port3 = bolts3[2]
    keep = at(T, 86.0, px1 - 0.5, JOINT_X + 40.0)                                                    # room for the tensioner's round case, in front of the pad
    shelf = soft(push(hull(disc(sa, shalf), disc(sb, shalf)), shx0, shx1), 2.0)
    body += push(hull(disc(T, pd / 2 - 6.0), disc(sa, shalf), disc(sb, shalf), disc(port3, EAR_R), disc(bolts3[0], EAR_R)), wx0, wx1) - box(wx0 - 1, wx1 + 1, T[0] - 60, T[0] + 60, zr(150.0), zr(PAD_CUT))
    body += shelf - keep
    body += (soft(at(T, pd, px0, px1), 2.0, back=False) - box(px0 - 1, px1 + 1, T[0] - 60, T[0] + 60, zr(150.0), zr(PAD_CUT)))
    for p, r in ((n1, 6.0), (n2, 8.0), (n3, 6.0)):                                                   # the ribs' nodes: round bosses, as cast
        body += at(p, 2 * r, wx0 + 1.0, RIB_X + 1.5) - keep
    for p, r in ((T, n2), (n1, n2), (n2, n3), (n2, port3), (n1, T)):
        body += push(hull(disc(p, RIB_T / 2), disc(r, RIB_T / 2)), wx0 + 1.0, RIB_X) - keep
    one(body, "pump housing with the tensioner pad")
    wa, wreach, wt = SPIGOT_WEB                                                                      # a web under the bottom hose spigot, down to the ring
    v = (u[1], -u[0])                                                                                # square to the spigot, on its lower side
    under = sd / 2 - 3.0
    web = hull(disc(polar(W, RING_CORE - 3.0, ang - wa), 3.0),
               disc((W[0] + (RING_R + wreach) * u[0] + under * v[0], W[1] + (RING_R + wreach) * u[1] + under * v[1]), 3.0),
               disc((W[0] + (RING_R - 6.0) * u[0] + under * v[0], W[1] + (RING_R - 6.0) * u[1] + under * v[1]), 3.0))
    body += push(web, sx - wt / 2, sx + wt / 2)
    one(body, "pump housing with the spigot's web")
    fx0, fx1 = FRAME_X
    foot, hb = E.P_GASKET_FOOT, E.PUMP_HOUSING_BOLT
    c = PAS_AT
    plate = push(hull(*[disc(p, FRAME_PLATE) for p in FRAME]), fx0, fx1 - 4.0)                     # the open frame: a plate round four lugs...
    window = at(c, 2 * FRAME_WINDOW, fx0 - 1, fx1)                                                  # the power steering pump's body sits in it
    frame = [soft(plate - window, 2.0)]                                                                 # ...with a window in the middle
    frame += [soft(at(p, LUG_D, fx0 if k else BACK + 12.0, fx1), 2.0) for k, p in enumerate(FRAME)]   # the first lug also reaches back to the two fixings below it
    frame += [push(hull(disc(FRAME[3], 9.0), disc(bolts3[1], 9.0), disc(bolts3[0], 9.0)), fx0, fx1 - 4.0)]          # up to the column over the port
    frame += [push(hull(disc(FRAME[2], 8.0), disc(polar(W, RING_R - 8.0, 262.0), 8.0)), fx0 + 2.0, fx1 - 4.0)]       # and to the ring
    web_dir, web_x0 = ALT_LUG_WEB                                                                    # the alternator's lug, under the bottom hose's spigot, on a web from the ring
    frame += [soft(at(ALT_BOSS, ALT_LUG_D, *ALT_BOSS_X), 2.0), push(hull(disc(ALT_BOSS, 8.0), disc(polar(W, RING_CORE - 4.0, web_dir), 9.0)), web_x0, ALT_BOSS_X[1])]
    frame += [soft(at(foot, LUG_D, BACK, FOOT_X), 2.0, back=False), soft(at(hb, LUG_D, BACK, BOLT_LUG_X), 2.0, back=False)]
    frame += [push(hull(disc(foot, 7.0), disc(FRAME[0], 7.0)), BACK + 12.0, FOOT_X - 2.0), push(hull(disc(hb, 7.0), disc(FRAME[0], 7.0)), BACK + 12.0, BOLT_LUG_X - 2.0),
              push(hull(disc(hb, 7.0), disc(bolts3[0], 7.0)), BACK, BODY_BACK_X - 6.0)]
    for piece in frame:
        body += piece
    one(body, "pump housing outside")
    # ---- inside -----------------------------------------------------------------------------------
    cd, cdepth = CAVITY
    cw0, cw1, chd = CHANNEL
    cuts = [at(W, cd, JOINT_X - cdepth, JOINT_X + 1), push(hull(disc(W, cw0), disc(PORT, cw1)), JOINT_X - chd, JOINT_X + 1),
            at(PORT, E.PUMP_PORT_D, BACK - 1, JOINT_X - chd + 1),
            spigot_at * cyl_z(sbore, 20.0, RING_R + slen + 1),
            cyl_z(sdrill, zr(sz0 - 14.0), zr(sz0 + 21.0), sxx, sy),          # into the pump's cavity
            at(T, M10.d + THREAD_DRAW, wx0 - 6, px1 + 1)]
    cuts += [at(b, m8c, BACK - 1, JOINT_X + 1) for b in bolts3]
    cuts += [at(b, m8t, JOINT_X - 20.0, JOINT_X + 1) for b in ring_bolts()]
    cuts += [at(p, m8t, fx1 - 16.0, fx1 + 1) for p in FRAME]
    cuts += [at(ALT_BOSS, m8c, ALT_BOSS_X[0] - 1, ALT_BOSS_X[1] + 1), at(hb, 20.0, BOLT_LUG_X + TOUCH, fx1 + 1)]   # the alternator's bolt; room for the M8 x 65's head under the plate
    cuts += [at(foot, m8c, BACK - 1, FOOT_X + 1), at(hb, m8c, BACK - 1, BOLT_LUG_X + 1)]
    body -= cuts
    parts["coolant pump housing"] = one(body, "coolant pump housing")

    # ---- P gasket, stud, nut, bolt ----------------------------------------------------------------
    mouth = hull(*[disc((PORT[0] + 0.42 * (y - PORT[0]), PORT[1] + 0.42 * (v - PORT[1])), 4.5) for y, v in bolts3])
    gasket = push(hull(*[disc(b, 10.0) for b in bolts3]), XB + TOUCH, BACK - TOUCH) + push(hull(disc(bolts3[0], 8.0), disc(foot, 8.0)), XB + TOUCH, BACK - TOUCH)
    gasket -= [push(mouth, XB - 1, BACK + 1)] + [at(b, M8.clearance("coarse"), XB - 1, BACK + 1) for b in bolts3 + (foot, hb)]
    parts["P gasket"] = one(gasket, "P gasket")
    stud_in = 12.0
    parts["pump housing stud"] = at(foot, M8.d, XB - stud_in, XB - stud_in + 52.0)
    parts["pump housing stud nut"] = Pos(FOOT_X + TOUCH, foot[0], zr(foot[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M8")
    parts["pump housing bolt"] = bolt_from_front("M8", 65, hb, BOLT_LUG_X + TOUCH)
    # the pipe stub the bypass hose pushes onto
    po, pb, pl = PIPE
    top = zr(sz0 + 20.0)
    stub = cyl_z(po, top - 12.0, top + STUB_L, sxx, sy) - cyl_z(pb, top - 13.0, top + STUB_L + 1, sxx, sy)
    # the boss was drilled smaller than the stub: open it out where the stub sits
    parts["coolant pump housing"] = one(parts["coolant pump housing"] - cyl_z(po + 0.04, top - 12.3, top + 1, sxx, sy), "coolant pump housing")
    parts["bypass pipe stub 1"] = one(stub, "bypass pipe stub")
    print(f"pump housing: back on the block at X = {BACK:.1f}, pump joint at {JOINT_X:.0f}; pump shaft at Y {W[0]:.0f}, {W[1]:.0f} above the crank; "
          f"tensioner pad at Y {T[0]:.0f}, {T[1]:.0f} up, facing forward at X = {px1:.0f}")


# ----------------------------------------------------------------------------- water pump
def pump_parts(parts):
    bolts3 = E.PUMP_PORT_BOLTS
    m8c = M8.clearance("medium")
    nd0, nd1, ntaper, nlen = NOSE
    flange = push(ring_sketch(1.5), PUMP_BACK, PUMP_FRONT) + push(hull(disc(W, ARM_R - 1.5), *[disc(b, EAR_R - 1.5) for b in bolts3]), PUMP_BACK, PUMP_FRONT)
    body = soft(one(flange, "pump flange"), 2.0, back=False)
    nose_tip = PUMP_FRONT + ntaper + nlen
    body += turned([(PUMP_FRONT - 1, 0), (PUMP_FRONT - 1, nd0 / 2), (PUMP_FRONT, nd0 / 2), (PUMP_FRONT + ntaper, nd1 / 2), (nose_tip - 1.5, nd1 / 2), (nose_tip, nd1 / 2 - 1.5), (nose_tip, 0)], W)
    cw0, cw1, _ = CHANNEL
    body += push(hull(disc(W, cw0 + 7.0), disc(PORT, cw1 + 7.0)), PUMP_FRONT - 1, PUMP_FRONT + 5.0)   # the rib along the arm, over the channel
    wangles, wfoot, wup, wthick = NOSE_WEBS                                                          # webs from the nose down to the flange, between the bolts
    centre = (0, W[0], zr(W[1]))
    tri = Plane(origin=centre, x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Polygon((PUMP_FRONT - 0.5, nd1 / 2 - 2.0), (PUMP_FRONT - 0.5, wfoot), (PUMP_FRONT + wup, nd1 / 2 - 2.0), align=None)
    web = extrude(tri, amount=wthick / 2, both=True)                                                 # standing straight up from the pump's axis
    body += [Pos(*centre) * Rot(a - 90.0, 0, 0) * Pos(-centre[0], -centre[1], -centre[2]) * web for a in wangles]
    one(body, "pump with the nose's webs")
    body -= [at(W, SHAFT_D + 1.0, PUMP_BACK - 1, nose_tip + 1)] + [at(b, m8c, PUMP_BACK - 1, PUMP_FRONT + 6.0) for b in list(bolts3) + ring_bolts()]
    body -= [at(b, 21.0, PUMP_FRONT, PUMP_FRONT + 6.5) for b in list(bolts3) + ring_bolts()]          # spot faces through the rib for the bolts' heads
    parts["coolant pump"] = one(body, "coolant pump")
    gasket = push(ring_sketch(1.5), JOINT_X + TOUCH, PUMP_BACK - TOUCH) + push(hull(disc(W, ARM_R - 1.5), *[disc(b, EAR_R - 1.5) for b in bolts3]), JOINT_X + TOUCH, PUMP_BACK - TOUCH)
    gasket -= [at(W, CAVITY[0], JOINT_X - 1, PUMP_BACK + 1), push(hull(disc(W, cw0), disc(PORT, cw1)), JOINT_X - 1, PUMP_BACK + 1)]
    gasket -= [at(b, M8.clearance("coarse"), JOINT_X - 1, PUMP_BACK + 1) for b in list(bolts3) + ring_bolts()]
    parts["coolant pump gasket"] = one(gasket, "coolant pump gasket")

    # rotor: shaft, impeller behind the body, hub in front of the nose
    idia, ix, it, ivane, nvanes = IMPELLER
    pcd, hr, ht, hx = HUB
    rotor = at(W, SHAFT_D, ix - 6.0, hx) + at(W, 24.0, ix - 6.0, ix + it + ivane) + at(W, idia, ix + ivane, ix + ivane + it)
    for k in range(nvanes):
        vane = Box(ivane + 1.0, idia / 2 - 14.0, 3.0)
        rotor += Pos(ix + ivane / 2, W[0], zr(W[1])) * Rot(360.0 * k / nvanes + 15.0, 0, 0) * Pos(0, 12.0 + (idia / 2 - 14.0) / 2, 0) * Rot(25.0, 0, 0) * vane
    studs = [polar(W, pcd / 2, 90.0 + 120.0 * k) for k in range(3)]
    rotor += push(hull(*[disc(p, hr) for p in studs]), hx - ht, hx)
    rotor -= [at(p, M8.d + THREAD_DRAW, hx - ht - 1, hx + 1) for p in studs]
    parts["coolant pump rotor"] = one(rotor, "coolant pump rotor")

    # pulley: bolted to the hub's front, its grooves in the belt's plane
    pdia, pt = PUMP_PULLEY, 3.5
    web0 = hx + TOUCH
    pulley = pk_pulley(W, pdia, web0, pt, SHAFT_D / 2 + 2.0, dish=PUMP_DISH) - [at(p, M8.clearance("medium"), web0 - 1, web0 + pt + 1) for p in studs]
    parts["coolant pump pulley"] = one(pulley, "coolant pump pulley")
    for k, p in enumerate(studs, 1):
        parts[f"coolant pump pulley bolt {k}"] = bolt_from_front("M8", 12, p, web0 + pt + TOUCH)
    for k, p in enumerate(ring_bolts(), 1):
        parts[f"coolant pump bolt {k}"] = bolt_from_front("M8", 30, p, PUMP_FRONT + TOUCH)
    for k, p in enumerate(bolts3, 1):
        parts[f"coolant pump long bolt {k}"] = bolt_from_front("M8", 120, p, PUMP_FRONT + TOUCH)
    print(f"water pump: flange {PUMP_BACK:.1f} to {PUMP_FRONT:.1f}, pulley grooves {E.AUX_BELT_X0:.1f} to {E.AUX_BELT_X1:.1f} (the belt's plane); "
          f"the three M8 x 120 reach {XB - (PUMP_FRONT - 120):.1f} into the block, the five M8 x 30 {JOINT_X - (PUMP_FRONT - 30):.1f} into the housing")


# ----------------------------------------------------------------------------- thermostat housing
def push_y(sketch, y0, y1):
    """Push a sketch drawn as (X, height above the head's bottom face) across the engine, from y0 toward the cam side to y1."""
    return extrude(Plane(origin=(0, y0, HF), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, amount=y0 - y1, dir=(0, -1, 0))


def bolt_from_cam_side(size, length, x, h, seat_y):
    """A flanged bolt across the engine with its head toward the cam side, the underside of the head at seat_y."""
    return Pos(x, seat_y, zh(h)) * Rot(90, 0, 0) * fasteners.hex_flange_bolt(size, length, threaded=False)


def thermostat_parts(parts):
    m8c = M8.clearance("medium")
    head_x = E.HEAD_FRONT_X
    bolts = [(y, E.HEAD_FACE_H + h) for y, h in E.THERMOSTAT_BOLTS]                     # as (Y, Z above the crank)
    ty, th, tw, tht = E.THERMOSTAT_PORT
    outline = hull(*[disc(b, 10.0) for b in bolts])
    port = Pos(ty, E.HEAD_FACE_H + th) * RectangleRounded(tw, tht, 8.0)
    gasket = push(outline, head_x + TOUCH, TH_BACK - TOUCH) - [push(port, head_x - 1, TH_BACK + 1)] - [at(b, M8.clearance("coarse"), head_x - 1, TH_BACK + 1) for b in bolts]
    parts["thermostat housing gasket"] = one(gasket, "thermostat housing gasket")

    flange_x = TH_BACK + TH_FLANGE_T
    ny0, ny1, nx0, nx1, nh0 = TH_NECK
    bx0, bx1, by0, by1, bh0, bh1, br = TH_TOWER
    jx, jh, jd, jbore, jproud = TH_JOINT
    jy = by0 - jproud                                                                   # the joint face the elbow bolts to
    er, ea = TH_EARS
    ears = [(jx + er * math.sin(math.radians(ea)), jh - er * math.cos(math.radians(ea))),      # as (X, height): the front one, low
            (jx - er * math.sin(math.radians(ea)), jh + er * math.cos(math.radians(ea)))]      # the back one, high
    joint_sk = hull(Pos(jx, jh) * Circle(jd / 2), *[Pos(*e) * Circle(EAR_PAD) for e in ears])
    px, py, ptop, pdia = TH_PLUG
    gx, gh, gy1, god, gbore = TH_SPIGOT
    sx, sh, sy1 = TH_STUB
    nx, nh, nys = TH_SENSOR

    # ---- outside: flange on the head, a neck up between the four bolts, the tower -------------
    body = soft(push(outline, TH_BACK, flange_x), 2.0, back=False)
    neck = Box(nx1 - nx0, ny1 - ny0, bh0 + 4.0 - nh0)
    neck = fillet(neck.edges().filter_by(Axis.Z), 6.0)
    neck = fillet(neck.edges().group_by(Axis.Z)[0], 3.0)
    body += Pos((nx0 + nx1) / 2, (ny0 + ny1) / 2, zh((nh0 + bh0 + 4.0) / 2)) * neck
    body += box(TH_BACK + 0.5, flange_x, by0 + 6.0, by1 - 6.0, zh(64.0), zh(bh0 + 2.0)) + box(TH_BACK + 0.5, bx0 + 3.0, by0 + 6.0, by1 - 6.0, zh(70.0), zh(bh0 + 2.0))         # the flange's top runs up into the tower's back
    tower = Box(bx1 - bx0, by1 - by0, bh1 - bh0)
    low_front = [e for e in tower.edges().group_by(Axis.Z)[0] if abs(e.center().X - (bx1 - bx0) / 2) < 0.01]
    tower = fillet(low_front, TH_FRONT_R)
    tower = fillet([e for e in tower.edges().filter_by(Axis.Z)], br)
    tower = fillet(tower.edges().group_by(Axis.Z)[-1], 5.0)
    body += Pos((bx0 + bx1) / 2, (by0 + by1) / 2, zh((bh0 + bh1) / 2)) * tower
    one(body, "thermostat tower")
    body += push_y(joint_sk, by0 + 14.0, jy)                                                 # the pad the elbow bolts to, with its two ears
    boss = cyl_z(pdia, zh(bh1 - 8.0), zh(ptop), px, py)                                      # the filler plug's boss on top
    body += fillet(boss.edges().group_by(Axis.Z)[-1], 2.5)
    body += cyl_y(god + 1.0, by0, py + 6.0, gx, zh(gh))                           # the lump along the top that the small spigot comes out of (v4: it stops at the plug's boss, which is now beside it)
    body += cyl_y(god, gy1, by0 + 1.0, gx, zh(gh)) + cyl_y(god + 2.4, gy1 + 5.0, gy1 + 8.0, gx, zh(gh))   # the spigot, with a bead for its hose
    body += cyl_y(33.0, by1 - 6.0, sy1, sx, zh(sh))                                          # boss for the bypass pipe
    body += cyl_y(18.0, nys, ny0 + 4.0, nx, zh(nh))                                          # boss for the sensor, low in the neck
    body += box(bx1 - 1.0, bx1 + 0.8, by0 + 14.0, by1 - 12.0, zh(bh0 + 24.0), zh(bh0 + 31.0))     # the two raised pads the casting numbers stand on
    body += box(bx1 - 1.0, bx1 + 0.8, by1 - 30.0, by1 - 12.0, zh(bh0 + 34.0), zh(bh0 + 41.0))
    one(body, "thermostat housing outside")

    # ---- inside ---------------------------------------------------------------------------------
    tfl, tft, tbody, tlen = THERMOSTAT
    po, pb, pl = PIPE
    cuts = [push(Pos(ty, E.HEAD_FACE_H + th) * RectangleRounded(ny1 - ny0 - 9.0, tht, 6.0), TH_BACK - 1, nx0 + 20.0),      # from the head's outlet into the neck (narrower than the outlet: it stays inside the neck's walls)
            box(nx0 + 6.0, nx1 - 5.0, ny0 + 4.5, ny1 - 4.5, zh(th - tht / 2), zh(jh)),                                     # up the neck into the tower
            cyl_y(jbore, jy - 1.0, by1 - 12.0, jx, zh(jh)),                                                              # the thermostat's chamber, open to the cam side
            cyl_y(tfl + 1.0, jy - 1.0, jy + tft + 0.1, jx, zh(jh)),                                                      # the recess its flange sits in
            cyl_z(20.1, zh(jh), zh(ptop) + 1, px, py),                                                                   # the filler plug's hole
            cyl_y(gbore, gy1 - 1.0, by0 + 14.0, gx, zh(gh)),                                                                     # the small spigot, into the plug's hole
            cyl_y(po + 0.04, sy1 - 12.0, sy1 + 1, sx, zh(sh)), cyl_y(pb, by1 - 14.0, sy1 + 1, sx, zh(sh)),              # the bypass pipe's seat and its drilling into the chamber
            cyl_y(12.1, nys - 1, ny0 + 6.0, nx, zh(nh))]                                                                 # the sensor's hole into the neck
    cuts += [at(b, m8c, TH_BACK - 1, flange_x + 1) for b in bolts]
    cuts += [cyl_y(M8.d + THREAD_DRAW, jy - 1.0, jy + 19.0, ex, zh(eh)) for ex, eh in ears]
    body -= cuts
    parts["thermostat housing"] = one(body, "thermostat housing")
    for k, b in enumerate(bolts, 1):
        parts[f"thermostat housing bolt {k}"] = bolt_from_front("M8", 25, b, flange_x + TOUCH)

    # thermostat: its flange in the recess, the wax capsule inside the tower, a little bridge on the elbow's side
    zj = zh(jh)
    stat = cyl_y(tfl, jy + TOUCH, jy + tft, jx, zj) + cyl_y(tbody, jy + tft - 1.0, jy + tft + tlen, jx, zj) + cyl_y(12.0, jy + tft + tlen - 1.0, jy + tft + tlen + 8.0, jx, zj)
    stat += cyl_y(22.0, jy - 7.0, jy + 1.0, jx, zj) + Pos(jx, jy - 5.0, zj) * Box(4.0, 3.0, 34.0)
    parts["thermostat"] = one(stat, "thermostat")

    # elbow: a flange with two ears on the housing's cam side, a round chamber over the thermostat, and the
    # cast pipe: forward, then round to the manifold side in front of the housing, all at one height
    eft, ech, epo, epb, ely, elx, bend, ley = ELBOW
    end_d, end_l, ebead = ELBOW_END
    e0 = jy - TOUCH
    yc = e0 - eft                                                                             # the flange's outer face
    elbow = soft(push_y(joint_sk, e0, yc), 1.5, front=False, axis=Axis.Y)
    def domed(d, y_end, y0, r):                                                               # a round chamber with a domed end (a ball does not mesh closed)
        c = cyl_y(d, y_end, y0, jx, zj)
        return fillet(c.edges().group_by(Axis.Y)[0], r)

    elbow += domed(ech, ely - ech / 2, yc + 1.0, ech / 2 - 1.5)
    one(elbow, "elbow chamber")
    path = FilletPolyline((jx - 2.0, ely, zj), (elx, ely, zj), (elx, ley - end_l + 3.0, zj), radius=bend)
    elbow += sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(epo / 2), path)
    one(elbow, "elbow pipe")
    elbow += cyl_y(end_d, ley - end_l, ley, elx, zj) + cyl_y(ebead, ley - 10.0, ley - 6.0, elx, zj)   # the turned end, and the bead the top hose seals behind
    ux, uy, ud, uz = ELBOW_LUMP
    lump = cyl_z(ud, zr(uz), zj - 4.0, ux, uy)
    elbow += fillet(lump.edges().group_by(Axis.Z)[0], 11.0)
    one(elbow, "elbow outside")
    inner = FilletPolyline((jx, ely, zj), (elx, ely, zj), (elx, ley + 1.0, zj), radius=bend)
    elbow -= [sweep(Plane(origin=inner @ 0, z_dir=inner % 0) * Circle(epb / 2), inner), domed(ech - 9.0, ely - ech / 2 + 4.5, e0 + 1.0, ech / 2 - 6.0)]
    elbow -= [cyl_y(m8c, yc - 1.0, e0 + 1.0, ex, zh(eh)) for ex, eh in ears]
    parts["thermostat elbow"] = one(elbow, "thermostat elbow")
    for k, (ex, eh) in enumerate(ears, 1):
        parts[f"thermostat elbow bolt {k}"] = bolt_from_cam_side("M8", 25, ex, eh, yc - TOUCH)

    # filler plug (black plastic, a hexagon on a flange) and its O-ring on top; the sensor low on the cam side; the bypass pipe on the manifold side
    top = zh(ptop)
    parts["thermostat housing plug O-ring"] = Pos(px, py, top + 1.2) * Torus(11.5, 1.2 - TOUCH)
    plug = fasteners.hex_bolt("M18", 12, threaded=False) + cyl_z(pdia - 3.0, 0.0, 2.6) + cyl_z(20.0, -11.0, 1.0)
    plug -= Pos(0, 0, plug.bounding_box().max.Z) * Box(17.0, 3.2, 6.0)                                          # the slot across its hexagon
    parts["thermostat housing plug"] = one(Pos(px, py, top + 2.4) * plug, "plug")
    sensor = Rot(90, 0, 0) * (fasteners.hex_bolt("M12", 12, threaded=False) + cyl_z(15.0, 7.0, 24.0) + cyl_z(6.3, 23.0, 31.0))
    parts["temperature sensor"] = one(Pos(nx, nys - TOUCH, zh(nh)) * sensor, "temperature sensor")
    stub = cyl_y(po, sy1 - 12.0 + TOUCH, sy1 + TH_PIPE_L, sx, zh(sh)) - cyl_y(pb, sy1 - 13.0, sy1 + TH_PIPE_L + 1, sx, zh(sh))
    parts["bypass pipe stub 2"] = one(stub, "bypass pipe stub")

    # the temperature sender upright in the head's bolt shelf, with its copper washer
    gx_, gy_ = E.HEAD_SENDER_TOP
    gz = HF + E.HEAD_BOLT_SEAT_H + 0.4 + TOUCH                                            # the spot face head v11 has for it
    parts["temperature sender washer"] = cyl_z(20.0, gz, gz + 1.5, gx_, gy_) - cyl_z(12.3, gz - 1, gz + 2.5, gx_, gy_)
    sender = fasteners.hex_bolt("M12", 12, threaded=False) + cyl_z(14.0, 7.0, 15.0) + cyl_z(9.0, 14.0, 21.0) + cyl_z(4.0, 20.0, 27.0)
    parts["temperature sender"] = one(Pos(gx_, gy_, gz + 1.5 + TOUCH) * sender, "temperature sender")
    print(f"thermostat housing: flange on the head's front end {TH_BACK:.1f} to {flange_x:.1f}; tower X {bx0:.0f} to {bx1:.0f}, Y {by0:.0f} to {by1:.0f}, "
          f"{bh0:.0f} to {bh1:.0f} above the head's bottom face, plug boss to {ptop:.0f}; thermostat in its cam-side face (Y = {jy:.0f}) at X {jx:.0f}, {jh:.0f} up")
    bb = parts["thermostat elbow"].bounding_box()
    print(f"elbow: X {bb.min.X:.0f} to {bb.max.X:.0f}, Y {bb.min.Y:.0f} to {bb.max.Y:.0f}, {bb.min.Z - ZC:.0f} to {bb.max.Z - ZC:.0f} above the crank; mouth's axis at X {elx:.0f}, {zj - ZC:.0f} up")


# ----------------------------------------------------------------------------- bypass hose
def hose_parts(parts):
    ho, = HOSE
    sy, sxx, sz0, _, _ = STUB
    po, pb, pl = PIPE
    tx, th, ty = TH_STUB
    z0, y1, tz = zr(sz0 + 20.0 + 6.0), ty + 6.0, zh(th)                  # the hose covers each stub up to 6 mm from its boss
    up, out_y, bend = HOSE_BENDS
    path = FilletPolyline((sxx, sy, z0), (sxx, sy, zr(up)), (tx, out_y, tz), (tx, y1, tz), radius=bend)
    start = Plane(origin=path @ 0, z_dir=path % 0)
    hose = one(sweep(start * Circle(ho / 2), path), "bypass hose outside") - sweep(start * Circle(po / 2 + TOUCH), path)
    parts["bypass hose"] = one(hose, "bypass hose")
    cd, cw = CLIP
    parts["bypass hose clip 1"] = cyl_z(cd, z0 + 3.0, z0 + 3.0 + cw, sxx, sy) - cyl_z(ho + 2 * TOUCH, z0 + 2.0, z0 + 4.0 + cw, sxx, sy)
    parts["bypass hose clip 2"] = cyl_y(cd, y1 + 4.0, y1 + 4.0 + cw, tx, tz) - cyl_y(ho + 2 * TOUCH, y1 + 3.0, y1 + 5.0 + cw, tx, tz)
    bb = parts["bypass hose"].bounding_box()
    print(f"bypass hose: Y {bb.min.Y:.0f} to {bb.max.Y:.0f}, up to {bb.max.Z - ZC:.0f} above the crank")


# ----------------------------------------------------------------------------- fan drive
def fan_blade():
    """One blade, standing along +Y from the fan's axis (taken as the X axis through the origin),
    lofted through FAN_BLADE's sections. Seen from the front the fan turns clockwise, as the
    crank does, so a blade standing along +Y is moving toward -Z: its leading edge is toward -Z
    and forward, which is what sends the air back over the engine."""
    faces, n = [], 10
    for r, chord, pitch, thick in FAN_BLADE:
        p = math.radians(pitch)
        cx, cz = math.sin(p), -math.cos(p)          # along the chord, from the trailing edge to the leading edge, as (X, Z)
        nx, nz = math.cos(p), math.sin(p)           # square to it, toward the front
        up, low = [], []
        for k in range(n + 1):
            s = -chord / 2 + chord * k / n
            bow = FAN_CAMBER * chord * (1.0 - (2.0 * s / chord) ** 2)
            half = thick / 2 * (0.3 + 0.7 * math.sin(math.pi * k / n))
            up.append((s * cx + (bow + half) * nx, r, s * cz + (bow + half) * nz))
            low.append((s * cx + (bow - half) * nx, r, s * cz + (bow - half) * nz))
        faces.append(Face(Wire([Spline(*up), Line(up[-1], low[-1]), Spline(*low[::-1]), Line(low[0], up[0])])))
    for ruled in (False, True):                     # a smooth blade if that works, straight between the sections if not
        try:
            blade = loft(faces, ruled=ruled)
            if blade.is_valid and len(blade.solids()) == 1 and blade.volume > 0:
                return blade.solids()[0]
        except Exception:       # noqa: BLE001
            pass
    raise RuntimeError("the fan blade could not be made")


def fan_parts(parts):
    F = FAN_AT
    shaft, mid_r, lug_r, pcd, x0, x_back, x_fl, nose_d, nose_x = FAN_HUB
    thread, t_len, neck_d = NOSE_THREAD
    t0 = nose_x - t_len                                                   # where the nose's thread starts
    holes = [polar(F, pcd / 2, 45.0 + 90.0 * k) for k in range(4)]
    star = disc(F, mid_r)
    for p in holes:
        star += hull(disc(p, lug_r), disc(F, lug_r - 1.0))
    hub = turned([(x0, 0), (x0, shaft / 2 - 0.6), (x0 + 0.6, shaft / 2), (x_back + 0.5, shaft / 2), (x_back + 0.5, neck_d / 2), (t0 + 1.0, neck_d / 2), (t0 + 1.0, 0)], F) + push(star, x_back, x_fl)
    try:                                                                  # the nose: a real thread from partlib (the coupling's nut is drawn on it)
        rod = Pos(nose_x, F[0], zr(F[1])) * Rot(0, 90, 0) * fasteners.set_screw(thread, t_len, threaded=True)
        hub = one(hub + rod, "fan hub with its threaded nose")
    except Exception as err:    # noqa: BLE001  (a finish, not a fit)
        print(f"   (fan hub: plain nose, the thread could not be joined on: {err})")
        hub = hub + at(F, nose_d, t0, nose_x)
    hub -= [at(p, M8.d + THREAD_DRAW, x_back - 1.0, x_fl + 1) for p in holes]
    parts["fan hub"] = one(hub, "fan hub")

    pdia, pt = FAN_PULLEY, 3.5
    web0 = x_fl + TOUCH
    pulley = pk_pulley(F, pdia, web0, pt, neck_d / 2 + 0.5, dish=FAN_DISH) - [at(p, M8.clearance("medium"), web0 - 1, web0 + pt + 1) for p in holes]
    parts["fan pulley"] = one(pulley, "fan pulley")
    for k, p in enumerate(holes, 1):
        parts[f"fan pulley bolt {k}"] = bolt_from_front("M8", 12, p, web0 + pt + TOUCH)

    # viscous coupling: a nut on the hub's nose, a drum with a flange the fan bolts to, and a finned front with the bimetal strip across it
    bd, bx0, bx1, fld, flx, flt, fins = COUPLING
    rf, fin_r0, fin_h, fin_t = COUPLING_FRONT
    nut = Pos(0, F[0], zr(F[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M24")      # the real nut takes a 32 mm spanner by owners' accounts; this one is 36
    nut_m = nut.bounding_box().max.X
    nut_x = bx0 - nut_m + 1.0
    body = Pos(nut_x, 0, 0) * nut + turned([(bx0, 0), (bx0, bd / 2 - 6.0), (bx0 + 6.0, bd / 2), (flx + flt, bd / 2), (flx + flt, rf), (bx1 - 3.0, rf), (bx1, rf - 3.0), (bx1, 0)], F)
    body += at(F, fld, flx, flx + flt) + at(F, 2 * (fin_r0 - 3.0), bx1 - 1, bx1 + fin_h + 2.0)        # the fan's flange; the boss in the middle of the front
    span = rf - 3.5 - (fin_r0 - 5.0)
    body += [Pos(bx1 + fin_h / 2 - 0.5, F[0], zr(F[1])) * Rot(360.0 * k / fins, 0, 0) * Pos(0, fin_r0 - 5.0 + span / 2, 0) * Box(fin_h + 1.0, span, fin_t) for k in range(fins)]   # each fin starts inside the middle boss
    body += Pos(bx1 + fin_h + 2.6, F[0], zr(F[1])) * Rot(35.0, 0, 0) * Box(2.2, 2 * fin_r0 - 12.0, 7.0)      # the bimetal strip that works the valve
    fan_bolts = [polar(F, FAN[2] / 2, 90.0 * k) for k in range(4)]
    body -= [at(F, nose_d + 0.2, nut_x - 1, nose_x + 0.5)] + [at(p, M8.d + THREAD_DRAW, flx - 1, flx + flt + 1) for p in fan_bolts]
    parts["viscous coupling"] = one(body, "viscous coupling")

    # fan: a plate bolted to the coupling's flange, a ring, the blades
    fdia, nblades, _ = FAN
    r_in, r_out, rx0, rx1 = FAN_RING
    plate_x = flx + flt + TOUCH
    fan = at(F, 2 * r_out, rx0, rx1) - at(F, 2 * r_in, rx0 - 1, rx1 + 1)
    fan += at(F, 2 * r_in + 2.0, plate_x, plate_x + 4.0) - at(F, bd + 1.5, plate_x - 1, plate_x + 5.0)
    blade = fan_blade()
    xm = (rx0 + rx1) / 2
    fan += [Pos(xm, F[0], zr(F[1])) * Rot(360.0 * k / nblades, 0, 0) * blade for k in range(nblades)]
    fan -= [at(p, M8.clearance("medium"), plate_x - 1, plate_x + 5.0) for p in fan_bolts]
    parts["fan"] = one(fan, "fan")
    for k, p in enumerate(fan_bolts, 1):
        parts[f"fan bolt {k}"] = bolt_from_front("M8", 16, p, plate_x + 4.0 + TOUCH, flanged=False)
    bb = parts["fan"].bounding_box()
    print(f"fan: {2 * FAN_BLADE[-1][0]:.0f} across, {nblades} blades, {bb.min.X:.0f} to {bb.max.X:.0f} along the engine (the crank pulley ends at 383, the tensioner pulley's bolt at 393)")


# ----------------------------------------------------------------------------- heater rail
def heater_rail_parts(parts):
    """The plated steel pipe that lies along the head between the rocker cover and the inlet manifold: open at both ends
    (the heater's hoses push on), two small tabs welded under it. What the tabs bolt to is not established."""
    od, bore, (x0, y0, z0), (x1, y1, z1) = HEATER_RAIL
    xs, tl, reach, tt, hole = HEATER_TABS
    a, b = Vector(x0, y0, zr(z0)), Vector(x1, y1, zr(z1))
    length = (b - a).length
    along = Plane(origin=tuple(a), z_dir=tuple((b - a).normalized())).location
    rail = along * (cyl_z(od, 0, length) + cyl_z(od + 2.4, 6.0, 9.5) + cyl_z(od + 2.4, length - 9.5, length - 6.0))
    for x in xs:
        p = a + (b - a) * ((x - x0) / (x1 - x0))
        tab = Box(tl, reach + 3.0, tt)
        tab = fillet(tab.edges().filter_by(Axis.Z).group_by(Axis.Y)[0], 5.0)
        rail += Pos(x, p.Y - reach / 2 + 1.5, p.Z - od / 2 + 2.0 - tt / 2) * tab
        rail -= cyl_z(hole, p.Z - od / 2 - 4.0, p.Z - od / 2 + 3.0, x, p.Y - reach + 6.5)
    rail -= along * cyl_z(bore, -1, length + 1)
    parts["heater rail"] = one(rail, "heater rail")
    print(f"heater rail: {od:.0f} mm pipe, {length:.0f} long")


# ----------------------------------------------------------------------------- assembly
GROUPS = {"pump": pump_housing_parts, "water": pump_parts, "thermostat": thermostat_parts, "hose": hose_parts, "fan": fan_parts, "rail": heater_rail_parts}
COARSE = ("coolant pump housing", "coolant pump", "fan", "fan hub", "viscous coupling", "thermostat housing", "thermostat elbow", "thermostat housing plug O-ring")


def build(folder, groups):
    """Build the named groups and write their parts. The groups do not depend on each other: they can run side by side."""
    for g in groups:
        parts = {}
        GROUPS[g](parts)
        for name, shape in parts.items():
            if name in ("coolant pump", "thermostat elbow", "bypass hose"):      # these come out open (not watertight) at some settings: take the first that closes
                for tol, ang in ((0.02, 0.15), (0.015, 0.12), (0.03, 0.2), (0.01, 0.1), (0.05, 0.25), (0.008, 0.08)):
                    export.save(name, shape, folder, tolerance=tol, angular_tolerance=ang)
                    if trimesh.load(folder / f"{name}.stl").is_watertight:
                        break
                else:
                    raise RuntimeError(f"{name}: no mesh setting gave a closed surface")
            elif name in COARSE:          # the big castings: their many small rounded edges would otherwise make very heavy meshes
                export.save(name, shape, folder, tolerance=0.03, angular_tolerance=0.25)
            else:
                export.save(name, shape, folder, tolerance=0.01)


def assembly(folder):
    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"coolant pump housing": "#b4b8bd", "P gasket": "#7d838a", "pump housing stud": "#c9ccd1", "pump housing stud nut": "#c9a44a", "pump housing bolt": "#c9a44a",
              "coolant pump": "#a3a7ac", "coolant pump gasket": "#6fa8a0", "coolant pump rotor": "#8d9399", "coolant pump pulley": "#26282b",
              "coolant pump pulley bolt": "#c9a44a", "coolant pump bolt": "#c9a44a", "coolant pump long bolt": "#c9a44a",
              "thermostat housing": "#b9bcc0", "thermostat housing gasket": "#6fa8a0", "thermostat housing bolt": "#c9a44a", "thermostat": "#c8a24a",
              "thermostat elbow": "#aeb3b9", "thermostat elbow bolt": "#c9a44a", "thermostat housing plug": "#2a2c2f", "thermostat housing plug O-ring": "#1f2123",
              "temperature sensor": "#3f8f5a", "temperature sender": "#c8a24a", "temperature sender washer": "#c8743c",
              "bypass pipe stub": "#c9ccd1", "bypass hose": "#1f2123", "bypass hose clip": "#c9ccd1",
              "fan hub": "#b3a070", "fan pulley": "#26282b", "fan pulley bolt": "#c9a44a", "viscous coupling": "#c3c6ca", "fan": "#1b1c1e", "fan bolt": "#c9a44a",
              "heater rail": "#d3d6da"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "cooling.fsass").write_text(json.dumps({"name": "300Tdi cooling v7", "parts": rows}, indent=1))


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
        if other is not None and "alone" not in args:
            print(f"\nagainst {other.parent.name} {other.name}:")
            problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE, sys.argv[1:]))
