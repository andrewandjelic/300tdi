"""300Tdi engine, section 7, version 2: the cooling system on the engine.

    python "engine_300tdi/07 cooling/v2/cooling.py"

What changed from v1: the front end, so the ancillary belt (ancillaries v1) goes on.
    pulleys the pump's and the fan's pulleys are 7-groove poly-V pulleys (128 and 151 across), with
            their grooves in the belt's plane, the same as the crank pulley's (crank train v5).
            v1 had flat tracks of different widths, each at its own place along the engine.
    housing one casting, as sellers' photos of ERR3736 show it: the open frame the power steering
            pump's bracket bolts to is now a plate round four lugs with a window in the middle
            (v1 drew thin rods between the lugs), and it has a boss for the alternator's long bolt.
    spigot  the bottom hose spigot points out sideways, clear of the alternator.

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. Positions in
the parameter block are (Y, Z above the crank) seen from the front. The generator ends with
partlib's check of this folder and a check of its parts against block v11, crank train v4, valve
gear v4, head v4, timing case v4 and oil system v2 (block v11 and head v4 were made for this
section: the pump housing's port, the thermostat housing's face).

What is in it (the catalogue's three cooling diagrams; lines in engine_300tdi/ledger)
    pump housing  ERR3736, the big casting on the block's front, manifold side: its back sits on
                  the three-cornered water port with the steel P gasket between, the water pump
                  bolts on its front, and it also carries the ancillary belt tensioner (round pad)
                  and the power steering pump (frame of four lugs); both come with section 10.
                  Its stud and nut and its M8 x 65 bolt.
    water pump    body with its long arm (the arm closes the housing's channel and reaches the
                  port: three of its eight bolts are M8 x 120 and go right through into the
                  block), rotor (shaft, impeller, three-bolt hub), gasket, pulley, pulley bolts.
    thermostat    housing on the head's front end with gasket and four bolts, thermostat, elbow
                  and two bolts, filler plug and O-ring, temperature sensor, the pipe the bypass
                  hose pushes onto; the temperature gauge sender in the head with its washer.
    bypass        the hose from the thermostat housing down to the pump housing, two clips, the
                  pipe stub in the pump housing.
    fan           the hub that runs on the front cover's spindle (part of the cover in the
                  catalogue), fan pulley and four bolts, viscous coupling, fan and four bolts.
Not drawn: the ancillary belt, its tensioner, stud and nut (section 10, with the alternator and
the power steering pump the belt also runs round); the hose bracket ERR5259, the M8 x 130 bolt and
the second M8 nut of the pump group, the coolant pipe adaptor in the head, the two hose clips on
the front cover (nothing shows where they go); the thermostat switch (air conditioning).

Where the numbers come from ([C] catalogue, [P] scaled from photos, [E] estimate; the shared ones
are in tdi300.py, section 7). The catalogue gives every bolt's size and count and its drawings give
the order of the parts. Photos give the port on the block, the pump's keyhole shape and its eight
holes (gasket), where the pump, the tensioner pad and the power steering pump sit seen from the
front (one square-on photo, +/- 15 mm), and the look of the pump housing. Everything along the
engine (how far each part stands forward) is an estimate set so that the bolts' lengths work out
and the pulleys line up with the crank pulley; so is the whole inside of the housings, the
thermostat housing's shape beyond the catalogue drawing, and every size of the fan, the coupling
and the pulleys.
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
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

BLOCK = ENGINE / "01 block" / "v12"
CRANK_TRAIN = ENGINE / "02 crank and pistons" / "v5"
VALVE_GEAR = ENGINE / "03 valve gear" / "v4"
HEAD = ENGINE / "04 head" / "v6"
TIMING = ENGINE / "05 timing case" / "v5"
OIL = ENGINE / "06 oil system" / "v3"
FUEL = ENGINE / "08 fuel" / "v2"

# ----------------------------- PARAMETERS (mm) -----------------------------
# pump housing
JOINT_X = 320.0             # [E] the housing's front face, where the pump bolts on (so the M8 x 120 bolts reach 19 mm into the block)
BODY_BACK_X = 270.0         # [E] back of the housing's main body (the column over the port goes on back to the block)
RING_R = 64.0               # [P] outside radius of the housing round the pump
ARM_R = 34.0                # [P] half width of the arm where it leaves the ring
EAR_R = 12.0                # [E] metal round each of the port's three bolts
CAVITY = (92.0, 42.0)       # [E] pump cavity: diameter, depth
CHANNEL = (16.0, 13.0, 36.0)    # [E] channel from the cavity to the port: half width at the pump, at the port, depth
SPIGOT = (345.0, 44.0, 36.0, 45.0, 296.0)   # [P+E] bottom hose spigot: direction (degrees, 0 = toward +Y, 90 = up), outside, bore, length beyond the ring, X
STUB = (92.0, 288.0, 264.0, 26.0, 12.0)     # [E] bypass stub's boss on top of the arm: Y, X, bottom (Z above the crank), diameter, drilling
PAD = (66.0, 312.0, 322.0)  # [P+E] tensioner pad: diameter (no bigger: a front cover bolt's head is beside it), back, face
PAD_ARM = ((72.0, 226.0), 16.0, 22.0, 302.0, 316.0)   # [E] the arm out to it: where it leaves the body, half width there, half width at the pad, back, front
FRAME = ((88.0, 118.0), (158.0, 112.0), (165.0, 186.0), (92.0, 180.0))   # [E] four lugs round the power steering pump's shaft
FRAME_X = (272.0, 296.0)    # [E] the lugs along the engine
FRAME_PLATE = 12.0          # [E] the frame's plate round each lug
FRAME_WINDOW = 33.0         # [E] radius of the round window in the frame
ALT_BOSS = (E.ALTERNATOR_AT[0] + 72.0 * math.cos(math.radians(225.0)), E.ALTERNATOR_AT[1] + 72.0 * math.sin(math.radians(225.0)))   # [E] boss for the alternator's M8 x 125 bolt [C], between its two feet
ALT_BOSS_X = (240.0, 299.0) # [E]
LUG_D = 22.0                # [E]
FOOT_X = 262.0              # [E] front of the lug on the stud (stud M8 x 52: 12 in the block, the nut in front)
BOLT_LUG_X = 278.0          # [E] front of the lug of the M8 x 65 bolt (19 mm of it in the block)
SOFT = 3.0                  # [E] rounding of the housing's cast edges

# water pump
PUMP_GASKET_T = 0.5         # [E] gasket ERR3284
PUMP_FLANGE_T = 12.0        # [E]
RING_BOLTS = (55.0, (273.9, 338.4, 53.9, 151.9, 200.9))   # [P] the five M8 x 30 round the ring: radius, directions (degrees), off the gasket's holes (the last moved clear of the channel)
NOSE = (70.0, 46.0, 13.0, 16.0)   # [E] bearing nose: diameter at the flange, at the tip, length of the taper, length of the straight part
SHAFT_D = 16.0              # [E]
IMPELLER = (80.0, 303.0, 3.0, 9.0, 6)   # [E] impeller: diameter, X of its back plate, plate thickness, vane height, vanes
HUB = (40.0, 9.0, 8.0, 372.0)   # [P] three-cornered hub: bolt circle, metal round each bolt, thickness, X of its front face
PUMP_PULLEY = E.AUX_PULLEYS["water pump"]      # [P+E] pump pulley ERR3734, outside diameter

# fan drive
FAN_HUB = (36.0, 64.0, 48.0, 348.0, 362.0, 20.0, 392.0)   # [E] hub on the cover's spindle: sleeve, flange, bolt circle, back, flange face, nose diameter, nose end
FAN_PULLEY = E.AUX_PULLEYS["fan"]              # [P] fan pulley ERR3735, outside diameter
RIB_DEPTH = 2.3             # [E] poly-V groove depth (as the crank pulley's)
RIM = (3.5, 1.5)            # [E] metal under the grooves; how far the rim runs past the belt each side
COUPLING = (124.0, 396.0, 424.0, 144.0, 404.0, 6.0, 24)    # [E] viscous coupling ERR2266: body diameter, back, front, fan flange diameter, flange back, flange thickness, cooling fins
FAN = (430.0, 11, 62.0, 3.5, 32.0, 132.0)       # [P+E] fan ERR2789: diameter, blades (counted on the catalogue drawing), blade width, thickness, pitch (degrees), bolt circle
FAN_RING = (76.0, 82.0, 400.0, 430.0)           # [E] the ring the blades stand on: inside radius, outside radius, back, front

# thermostat housing (heights above the head's bottom face)
TH_GASKET_T = 0.5           # [E] gasket ERR3490
TH_FLANGE_T = 10.5          # [E]
TH_RISER = (-20.0, 8.0, 240.0, 282.0, 22.0)     # [E] the riser from the flange up to the thermostat: Y0, Y1, X0, X1, bottom
TH_CHAMBER = (-6.0, 100.0, 72.0, 250.0, 300.0, 60.0)   # [P+E] thermostat chamber: Y, height, outside, back, front face, bore
TH_EARS = (44.0, 135.0)     # [E] the elbow's two bolts: distance from the middle, direction (degrees; the other is opposite)
TH_PLUG = (272.0, 144.0, 34.0)   # [E] filler plug boss on top: X, height of its top, diameter
TH_STUB = (288.0, 92.0, 38.0)    # [E] bypass pipe on the manifold side: X, height, where its boss ends (Y)
TH_SENSOR = (270.0, 95.0, -48.0)   # [E] temperature sensor on the cam side: X, height, where its boss ends (Y)
THERMOSTAT = (58.0, 2.0, 36.0, 22.0)   # [E] thermostat ERR3291: flange, flange thickness, body, body length
ELBOW = (8.0, 64.0, 320.0, 38.0, 30.0, 335.0, 62.0, 10.0)   # [E] elbow ERR3737: flange thickness, dome diameter, dome front, pipe outside, pipe bore, X of the bend, Y of its end, how far the end is above the thermostat

# bypass
PIPE = (18.0, 14.0, 26.0)   # [E] the two pipe stubs: outside, bore, length standing out
HOSE = (26.0, 18.0, 22.0)   # [E] bypass hose ERR5099: outside, bore, bend radius
CLIP = (30.5, 8.0)          # [E] hose clips CN100308L: outside, width

THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
XB = E.BLOCK_FRONT_X
HF = E.z(E.HEAD_FACE_H)
M8, M10 = hardware.metric("M8"), hardware.metric("M10")
W, PORT, T = E.WATER_PUMP, E.PUMP_PORT, E.BELT_TENSIONER_PAD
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


def soft(body, r, back=True, front=True):
    """Round the edge loops at a prism's two ends (the ends along the engine); the body as it was if that fails."""
    try:
        groups = body.edges().group_by(Axis.X)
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


def pk_pulley(centre, od, web_x, web_t, bore_r):
    """Poly-V pulley on the axis along the engine through centre: grooves across the belt's width
    (tdi300.AUX_BELT_X0 to X1), a rim a little wider, a flat web from web_x to web_x + web_t."""
    ribs, pitch, _ = E.AUX_BELT
    x0, x1 = E.AUX_BELT_X0, E.AUX_BELT_X1
    ro = od / 2
    rin = ro - RIB_DEPTH - RIM[0]
    lip0, lip1 = x0 - RIM[1], x1 + RIM[1]
    if not (lip0 <= web_x and web_x + web_t <= lip1):
        raise RuntimeError("the pulley's web is not inside its rim")
    prof = [(lip0, rin), (lip0, ro - 1.0), (x0, ro)]
    for k in range(ribs):
        x = x0 + k * pitch
        prof += [(x + pitch / 2, ro - RIB_DEPTH), (x + pitch, ro)]
    prof += [(lip1, ro - 1.0), (lip1, rin), (web_x + web_t, rin), (web_x + web_t, bore_r), (web_x, bore_r), (web_x, rin)]
    return turned(prof, centre)


# ----------------------------------------------------------------------------- pump housing
def pump_housing_parts(parts):
    bolts3 = E.PUMP_PORT_BOLTS
    m8t, m8c = M8.d + THREAD_DRAW, M8.clearance("medium")
    # ---- outside ----------------------------------------------------------------------------------
    body = soft(at(W, 2 * RING_R, BODY_BACK_X, JOINT_X), SOFT + 1, front=False)
    body += soft(push(hull(disc(W, ARM_R), *[disc(b, EAR_R) for b in bolts3]), BODY_BACK_X, JOINT_X), SOFT + 1, front=False)
    body += push(hull(*[disc(b, EAR_R) for b in bolts3]), BACK, BODY_BACK_X + 1)                     # column over the port, back to the block
    ang, sd, sbore, slen, sx = SPIGOT
    u = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
    spigot_at = Plane(origin=(sx, W[0], zr(W[1])), x_dir=(1, 0, 0), z_dir=(0, u[0], u[1])).location
    body += spigot_at * (cyl_z(sd, 30.0, RING_R + slen) + cyl_z(sd + 3.5, RING_R + slen - 9.0, RING_R + slen - 5.0))
    sy, sxx, sz0, sdia, sdrill = STUB
    body += cyl_z(sdia, zr(sz0 - 14.0), zr(sz0 + 20.0), sxx, sy)                                     # boss for the bypass stub
    one(body, "pump housing body")
    pd, px0, px1 = PAD
    root, r0, r1, ax0, ax1 = PAD_ARM
    body += soft(push(hull(disc(root, r0), disc(T, r1)), ax0, ax1), SOFT)                            # arm out to the tensioner pad
    body += soft(at(T, pd, ax0, px1), 2.0, back=False)
    one(body, "pump housing with the tensioner pad")
    fx0, fx1 = FRAME_X
    foot, hb = E.P_GASKET_FOOT, E.PUMP_HOUSING_BOLT
    c = E.PAS_PUMP
    plate = push(hull(*[disc(p, FRAME_PLATE) for p in FRAME]), fx0, fx1 - 4.0)                     # the open frame: a plate round four lugs...
    window = at(c, 2 * FRAME_WINDOW, fx0 - 1, fx1)                                                  # the power steering pump's body sits in it
    frame = [soft(plate - window, 2.0)]                                                                 # ...with a window in the middle
    frame += [soft(at(p, LUG_D, fx0 if k else BACK + 12.0, fx1), 2.0) for k, p in enumerate(FRAME)]   # the first lug also reaches back to the two fixings below it
    frame += [push(hull(disc(FRAME[3], 9.0), disc(bolts3[1], 9.0), disc(bolts3[0], 9.0)), fx0, fx1 - 4.0)]          # up to the column over the port
    frame += [push(hull(disc(FRAME[2], 8.0), disc(polar(W, RING_R - 8.0, 262.0), 8.0)), fx0 + 2.0, fx1 - 4.0)]       # and to the ring
    frame += [soft(at(ALT_BOSS, LUG_D, *ALT_BOSS_X), 2.0), push(hull(disc(FRAME[1], 9.0), disc(ALT_BOSS, 9.0)), fx0, fx1 - 4.0)]   # the alternator's boss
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
            cyl_z(sdrill, zr(sz0 - 34.0), zr(sz0 + 21.0), sxx, sy),
            at(T, M10.d + THREAD_DRAW, ax0 - 1, px1 + 1)]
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
    stub = cyl_z(po, top - 12.0, top + pl, sxx, sy) - cyl_z(pb, top - 13.0, top + pl + 1, sxx, sy)
    # the boss was drilled smaller than the stub: open it out where the stub sits
    parts["coolant pump housing"] = one(parts["coolant pump housing"] - cyl_z(po + 0.04, top - 12.3, top + 1, sxx, sy), "coolant pump housing")
    parts["bypass pipe stub 1"] = one(stub, "bypass pipe stub")
    print(f"pump housing: back on the block at X = {BACK:.1f}, pump joint at {JOINT_X:.0f}; pump shaft at Y {W[0]:.0f}, {W[1]:.0f} above the crank; "
          f"tensioner pad at Y {T[0]:.0f}, {T[1]:.0f} up, facing forward at X = {px1:.0f}")
    return top + pl


# ----------------------------------------------------------------------------- water pump
def pump_parts(parts):
    bolts3 = E.PUMP_PORT_BOLTS
    m8c = M8.clearance("medium")
    nd0, nd1, ntaper, nlen = NOSE
    flange = at(W, 2 * RING_R - 3.0, PUMP_BACK, PUMP_FRONT) + push(hull(disc(W, ARM_R - 1.5), *[disc(b, EAR_R - 1.5) for b in bolts3]), PUMP_BACK, PUMP_FRONT)
    body = soft(one(flange, "pump flange"), 2.0, back=False)
    nose_tip = PUMP_FRONT + ntaper + nlen
    body += turned([(PUMP_FRONT - 1, 0), (PUMP_FRONT - 1, nd0 / 2), (PUMP_FRONT, nd0 / 2), (PUMP_FRONT + ntaper, nd1 / 2), (nose_tip - 1.5, nd1 / 2), (nose_tip, nd1 / 2 - 1.5), (nose_tip, 0)], W)
    cw0, cw1, _ = CHANNEL
    body += push(hull(disc(W, cw0 + 7.0), disc(PORT, cw1 + 7.0)), PUMP_FRONT - 1, PUMP_FRONT + 5.0)   # the rib along the arm, over the channel
    body -= [at(W, SHAFT_D + 1.0, PUMP_BACK - 1, nose_tip + 1)] + [at(b, m8c, PUMP_BACK - 1, PUMP_FRONT + 6.0) for b in list(bolts3) + ring_bolts()]
    body -= [at(b, 21.0, PUMP_FRONT, PUMP_FRONT + 6.5) for b in list(bolts3) + ring_bolts()]          # spot faces through the rib for the bolts' heads
    parts["coolant pump"] = one(body, "coolant pump")
    gasket = at(W, 2 * RING_R - 3.0, JOINT_X + TOUCH, PUMP_BACK - TOUCH) + push(hull(disc(W, ARM_R - 1.5), *[disc(b, EAR_R - 1.5) for b in bolts3]), JOINT_X + TOUCH, PUMP_BACK - TOUCH)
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
    pulley = pk_pulley(W, pdia, web0, pt, SHAFT_D / 2 + 2.0) - [at(p, M8.clearance("medium"), web0 - 1, web0 + pt + 1) for p in studs]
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
def thermostat_parts(parts):
    m8c = M8.clearance("medium")
    head_x = E.HEAD_FRONT_X
    bolts = [(y, E.HEAD_FACE_H + h) for y, h in E.THERMOSTAT_BOLTS]                     # as (Y, Z above the crank)
    ty, th, tw, tht = E.THERMOSTAT_PORT
    outline = hull(*[disc(b, 10.0) for b in bolts])
    port = Pos(ty, E.HEAD_FACE_H + th) * RectangleRounded(tw, tht, 8.0)
    gasket = push(outline, head_x + TOUCH, TH_BACK - TOUCH) - [push(port, head_x - 1, TH_BACK + 1)] - [at(b, M8.clearance("coarse"), head_x - 1, TH_BACK + 1) for b in bolts]
    parts["thermostat housing gasket"] = one(gasket, "thermostat housing gasket")

    cy, ch, cod, cx0, cx1, cbore = TH_CHAMBER
    centre = (cy, E.HEAD_FACE_H + ch)
    ry0, ry1, rx0, rx1, rh0 = TH_RISER
    flange_x = TH_BACK + TH_FLANGE_T
    body = soft(push(outline, TH_BACK, flange_x), 2.0, back=False)
    riser = Box(rx1 - rx0, ry1 - ry0, ch - rh0)
    riser = fillet(riser.edges().filter_by(Axis.Z), 6.0)
    body += Pos((rx0 + rx1) / 2, (ry0 + ry1) / 2, zh((rh0 + ch) / 2)) * riser
    chamber = at(centre, cod, cx0, cx1)
    body += fillet(chamber.edges().group_by(Axis.X)[0], 10.0)
    ear_r, ear_dir = TH_EARS
    ears = [polar(centre, ear_r, ear_dir), polar(centre, ear_r, ear_dir + 180.0)]
    body += push(hull(*[disc(p, 9.5) for p in ears]), cx1 - 20.0, cx1)
    px, ptop, pdia = TH_PLUG
    body += cyl_z(pdia, zh(ch), zh(ptop), px, cy)
    sx, sh, sy1 = TH_STUB
    body += cyl_y(22.0, cy, sy1, sx, zh(sh))
    nx, nh, ny1 = TH_SENSOR
    body += cyl_y(22.0, ny1, cy, nx, zh(nh))
    one(body, "thermostat housing outside")
    tfl, tft, tbody, tlen = THERMOSTAT
    po, pb, pl = PIPE
    cuts = [at(centre, cbore, cx0 + 5.0, cx1 + 1), at(centre, tfl + 1.0, cx1 - tft - 0.1, cx1 + 1),
            push(Pos(ty, E.HEAD_FACE_H + th) * RectangleRounded(ry1 - ry0 - 9.0, tht, 6.0), TH_BACK - 1, rx0 + 22.0),      # narrower than the head's outlet: it has to stay inside the riser's walls
            Pos((rx0 + 8.0 + rx1 - 5.0) / 2, (ry0 + ry1) / 2, zh((th - tht / 2 + ch) / 2)) * Box(rx1 - 5.0 - rx0 - 8.0, ry1 - ry0 - 9.0, ch - th + tht / 2),
            cyl_z(20.1, zh(ch), zh(ptop) + 1, px, cy),
            cyl_y(po + 0.04, sy1 - 12.0, sy1 + 1, sx, zh(sh)), cyl_y(pb, cy, sy1 + 1, sx, zh(sh)),
            cyl_y(12.1, ny1 - 1, cy, nx, zh(nh))]
    cuts += [at(b, m8c, TH_BACK - 1, flange_x + 1) for b in bolts] + [at(p, M8.d + THREAD_DRAW, cx1 - 19.0, cx1 + 1) for p in ears]
    body -= cuts
    parts["thermostat housing"] = one(body, "thermostat housing")
    for k, b in enumerate(bolts, 1):
        parts[f"thermostat housing bolt {k}"] = bolt_from_front("M8", 25, b, flange_x + TOUCH)

    # thermostat: flange in the housing's recess, wax capsule behind, a little frame in front
    x_f = cx1 - tft
    stat = at(centre, tfl, x_f + TOUCH, cx1 - TOUCH) + at(centre, tbody, x_f - tlen, x_f + 1) + at(centre, 12.0, x_f - tlen - 8.0, x_f - tlen + 1) + at(centre, 22.0, cx1 - 1, cx1 + 7.0)
    stat += [Pos(cx1 + 5.0, cy, zr(centre[1])) * Rot(a, 0, 0) * Box(3.0, 40.0, 4.0) for a in (0,)]
    parts["thermostat"] = one(stat, "thermostat")

    # elbow: flange with two ears, a dome over the thermostat, the outlet turning to the manifold side
    eft, edome, edome_x, epo, epb, ebend_x, eend_y, erise = ELBOW
    e0 = cx1 + TOUCH
    elbow = soft(push(hull(disc(centre, cod / 2), *[disc(p, 9.5) for p in ears]), e0, e0 + eft), 1.5, back=False)
    dome = at(centre, edome, e0 + eft - 1, edome_x)
    elbow += fillet(dome.edges().group_by(Axis.X)[-1], 9.0)
    zc = zr(centre[1])
    path = FilletPolyline((e0 + eft, cy, zc), (ebend_x, cy, zc), (ebend_x, eend_y, zc + erise), radius=24.0)
    elbow += sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(epo / 2), path)
    end = Plane(origin=path @ 1, z_dir=path % 1).location
    elbow += end * (cyl_z(epo + 3.0, -9.0, -5.0))
    one(elbow, "elbow outside")
    inner = FilletPolyline((e0 - 1, cy, zc), (ebend_x, cy, zc), (ebend_x, eend_y + 1.0, zc + erise + erise / (eend_y - cy)), radius=24.0)
    elbow -= [sweep(Plane(origin=inner @ 0, z_dir=inner % 0) * Circle(epb / 2), inner), at(centre, edome - 10.0, e0 - 1, edome_x - 5.0)]
    elbow -= [at(p, m8c, e0 - 1, e0 + eft + 1) for p in ears]
    parts["thermostat elbow"] = one(elbow, "thermostat elbow")
    for k, p in enumerate(ears, 1):
        parts[f"thermostat elbow bolt {k}"] = bolt_from_front("M8", 25, p, e0 + eft + TOUCH)

    # filler plug and O-ring on top, sensor on the cam side, pipe stub on the manifold side
    top = zh(ptop)
    parts["thermostat housing plug O-ring"] = Pos(px, cy, top + 1.2) * Torus(11.5, 1.2 - TOUCH)
    parts["thermostat housing plug"] = one(Pos(px, cy, top + 2.4) * fasteners.hex_bolt("M20", 12, threaded=False), "plug")
    sensor = Rot(90, 0, 0) * (fasteners.hex_bolt("M12", 12, threaded=False) + cyl_z(15.0, 7.0, 24.0) + cyl_z(6.3, 23.0, 31.0))
    parts["temperature sensor"] = one(Pos(nx, ny1 - TOUCH, zh(nh)) * sensor, "temperature sensor")
    stub = cyl_y(po, sy1 - 12.0 + TOUCH, sy1 + pl, sx, zh(sh)) - cyl_y(pb, sy1 - 13.0, sy1 + pl + 1, sx, zh(sh))
    parts["bypass pipe stub 2"] = one(stub, "bypass pipe stub")

    # the temperature gauge sender in the head's front end, with its copper washer
    gy, gh = E.HEAD_SENDER
    g = (gy, E.HEAD_FACE_H + gh)
    parts["temperature sender washer"] = at(g, 18.0, head_x + TOUCH, head_x + 1.5) - at(g, 12.3, head_x - 1, head_x + 2.5)
    sender = Rot(0, 90, 0) * (fasteners.hex_bolt("M12", 12, threaded=False) + cyl_z(14.0, 7.0, 16.0) + cyl_z(4.0, 15.0, 24.0))
    parts["temperature sender"] = one(Pos(head_x + 1.5 + TOUCH, g[0], zr(g[1])) * sender, "temperature sender")
    print(f"thermostat housing: flange on the head's front end {TH_BACK:.1f} to {flange_x:.1f}, thermostat at Y {cy:.0f}, {ch:.0f} above the head's bottom face, "
          f"facing forward at X = {cx1:.0f}; elbow outlet toward the manifold side")
    return (sx, sy1 + pl, zh(sh))


# ----------------------------------------------------------------------------- bypass hose
def hose_parts(parts, stub_top, th_stub):
    ho, hb, bend = HOSE
    sy, sxx, sz0, _, _ = STUB
    po, pb, pl = PIPE
    tx, ty_end, tz = th_stub
    if abs(tx - sxx) > 0.01:
        raise RuntimeError("the two bypass stubs are no longer in one plane across the engine")
    z0, y1 = stub_top - pl + 6.0, ty_end - pl + 6.0                      # the hose covers each stub up to 6 mm from its boss
    path = FilletPolyline((sxx, sy, z0), (sxx, sy, tz), (sxx, y1, tz), radius=bend)
    hose = sweep(Plane(origin=path @ 0, z_dir=path % 0) * (Circle(ho / 2) - Circle(po / 2 + TOUCH)), path)
    parts["bypass hose"] = one(hose, "bypass hose")
    cd, cw = CLIP
    parts["bypass hose clip 1"] = cyl_z(cd, z0 + 5.0, z0 + 5.0 + cw, sxx, sy) - cyl_z(ho + 2 * TOUCH, z0 + 4.0, z0 + 6.0 + cw, sxx, sy)
    parts["bypass hose clip 2"] = cyl_y(cd, y1 + 5.0, y1 + 5.0 + cw, tx, tz) - cyl_y(ho + 2 * TOUCH, y1 + 4.0, y1 + 6.0 + cw, tx, tz)


# ----------------------------------------------------------------------------- fan drive
def fan_parts(parts):
    F = E.FAN_AXIS
    sleeve, fl_d, pcd, x0, x_fl, nose_d, nose_x = FAN_HUB
    spindle_d, spindle_tip = 22.0, 359.5                                  # the front cover's spindle (timing case v4)
    hub = turned([(x0, 0), (x0, sleeve / 2), (x_fl - 5.0, sleeve / 2), (x_fl - 5.0, fl_d / 2), (x_fl, fl_d / 2), (x_fl, nose_d / 2), (nose_x - 1.5, nose_d / 2), (nose_x, nose_d / 2 - 1.5), (nose_x, 0)], F)
    holes = [polar(F, pcd / 2, 45.0 + 90.0 * k) for k in range(4)]
    hub -= [at(F, spindle_d + 0.1, x0 - 1, spindle_tip + 0.3)] + [at(p, M8.d + THREAD_DRAW, x_fl - 6.0, x_fl + 1) for p in holes]
    parts["fan hub"] = one(hub, "fan hub")

    pdia, pt = FAN_PULLEY, 3.5
    web0 = x_fl + TOUCH
    pulley = pk_pulley(F, pdia, web0, pt, nose_d / 2 + 1.0) - [at(p, M8.clearance("medium"), web0 - 1, web0 + pt + 1) for p in holes]
    parts["fan pulley"] = one(pulley, "fan pulley")
    for k, p in enumerate(holes, 1):
        parts[f"fan pulley bolt {k}"] = bolt_from_front("M8", 12, p, web0 + pt + TOUCH)

    # viscous coupling: a nut on the hub's nose, a finned drum, a flange the fan bolts to
    bd, bx0, bx1, fld, flx, flt, fins = COUPLING
    nut = Pos(0, F[0], zr(F[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M20")      # the real nut is bigger (a 32 mm spanner by owners' accounts); M20 is the largest in partlib's table
    nut_m = nut.bounding_box().max.X
    nut_x = bx0 - nut_m + 1.0
    rf = bd / 2 - 12.0                                                   # the drum is smaller in front of the fan's flange, so the fan's bolt heads have room
    body = Pos(nut_x, 0, 0) * nut + turned([(bx0, 0), (bx0, bd / 2 - 6.0), (bx0 + 6.0, bd / 2), (flx + flt, bd / 2), (flx + flt, rf), (bx1 - 3.0, rf), (bx1, rf - 3.0), (bx1, 0)], F)
    body += at(F, fld, flx, flx + flt) + at(F, 40.0, bx1 - 1, bx1 + 8.0)
    for k in range(fins):
        body += Pos(bx1 + 2.5, F[0], zr(F[1])) * Rot(360.0 * k / fins, 0, 0) * Pos(0, (17.0 + rf - 4.0) / 2, 0) * Box(7.0, rf - 4.0 - 17.0, 2.0)     # each fin starts inside the middle boss
    fan_bolts = [polar(F, FAN[5] / 2, 90.0 * k) for k in range(4)]
    body -= [at(F, nose_d + 0.2, nut_x - 1, nose_x + 0.5)] + [at(p, M8.d + THREAD_DRAW, flx - 1, flx + flt + 1) for p in fan_bolts]
    parts["viscous coupling"] = one(body, "viscous coupling")

    # fan: a plate bolted to the coupling's flange, a ring, the blades
    fdia, nblades, bw, bt, pitch, _ = FAN
    r_in, r_out, rx0, rx1 = FAN_RING
    plate_x = flx + flt + TOUCH
    fan = at(F, 2 * r_out, rx0, rx1) - at(F, 2 * r_in, rx0 - 1, rx1 + 1)
    fan += at(F, 2 * r_in + 2.0, plate_x, plate_x + 4.0) - at(F, bd + 1.5, plate_x - 1, plate_x + 5.0)
    span = fdia / 2 - r_out + 3.0
    blade = Box(bt, span, bw)
    blade = fillet(blade.edges().filter_by(Axis.X).group_by(Axis.Y)[-1], 16.0)             # round the tip's two corners
    xm = (rx0 + rx1) / 2
    for k in range(nblades):
        fan += Pos(xm, F[0], zr(F[1])) * Rot(360.0 * k / nblades, 0, 0) * Pos(0, r_out - 3.0 + span / 2, 0) * Rot(0, pitch, 0) * blade
    fan -= [at(p, M8.clearance("medium"), plate_x - 1, plate_x + 5.0) for p in fan_bolts]
    parts["fan"] = one(fan, "fan")
    for k, p in enumerate(fan_bolts, 1):
        parts[f"fan bolt {k}"] = bolt_from_front("M8", 16, p, plate_x + 4.0 + TOUCH, flanged=False)
    bb = parts["fan"].bounding_box()
    print(f"fan: {fdia:.0f} across, {nblades} blades, {bb.min.X:.0f} to {bb.max.X:.0f} along the engine (the crank pulley ends at 383)")


# ----------------------------------------------------------------------------- assembly
def main(folder):
    parts = {}
    stub_top = pump_housing_parts(parts)
    pump_parts(parts)
    th_stub = thermostat_parts(parts)
    hose_parts(parts, stub_top, th_stub)
    fan_parts(parts)

    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=0.03 if name in ("coolant pump housing", "fan", "viscous coupling", "thermostat housing") else 0.01)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"coolant pump housing": "#b4b8bd", "P gasket": "#7d838a", "pump housing stud": "#c9ccd1", "pump housing stud nut": "#c9a44a", "pump housing bolt": "#c9a44a",
              "coolant pump": "#a3a7ac", "coolant pump gasket": "#6fa8a0", "coolant pump rotor": "#8d9399", "coolant pump pulley": "#2f3134",
              "coolant pump pulley bolt": "#c9a44a", "coolant pump bolt": "#c9a44a", "coolant pump long bolt": "#c9a44a",
              "thermostat housing": "#b9bcc0", "thermostat housing gasket": "#6fa8a0", "thermostat housing bolt": "#c9a44a", "thermostat": "#c8a24a",
              "thermostat elbow": "#aeb3b9", "thermostat elbow bolt": "#c9a44a", "thermostat housing plug": "#2a2c2f", "thermostat housing plug O-ring": "#1f2123",
              "temperature sensor": "#3f8f5a", "temperature sender": "#c8a24a", "temperature sender washer": "#c8743c",
              "bypass pipe stub": "#c9ccd1", "bypass hose": "#1f2123", "bypass hose clip": "#c9ccd1",
              "fan hub": "#8d9399", "fan pulley": "#2f3134", "fan pulley bolt": "#c9a44a", "viscous coupling": "#b9bcc0", "fan": "#e6e2d3", "fan bolt": "#c9a44a"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "cooling.fsass").write_text(json.dumps({"name": "300Tdi cooling v2", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in (("block v12", BLOCK), ("crank train v5", CRANK_TRAIN), ("valve gear v4", VALVE_GEAR), ("head v6", HEAD), ("timing case v5", TIMING),
                         ("oil system v3", OIL), ("fuel v2", FUEL)):
        if not other.is_dir() or not list(other.glob("*.stl")):
            print(f"\nagainst {label}: NOT CHECKED, {other} has no parts yet")
            problems.append(f"{label} not built")
            continue
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
