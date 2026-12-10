"""300Tdi engine, section 8, version 1: the fuel system on the engine.

    python "engine_300tdi/08 fuel/v1/fuel.py"

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up. The injection pump is drawn in its own
frame (x forward from the front face of its flange, z toward its top, y toward the block) and
then leaned outward on its shaft by tdi300.INJ_PUMP_CANT. The generator ends with partlib's check
of this folder and a check of its parts against block v11, crank train v4, valve gear v4, head
v5, timing case v5, oil system v2 and cooling v1 (head v5 and timing case v5 were made for this
section: the real injector's shape and the clamp face, the pump's mounting face).

What is in it (the catalogue's three fuel diagrams; lines in engine_300tdi/ledger)
    injection pump   Bosch VE: three-eared flange with slotted holes on the housing's three studs,
                     pilot and shaft into the hub that timing case v5 already has, housing with
                     the timing device across its underside, distributor head with four delivery
                     valves, governor cover with the throttle lever and its spring, the boost
                     compensator on top, the stop solenoid, and the steel plate on the block side
                     of the head that the support bracket bolts to. Its gasket, three nuts, the
                     harness bracket under one nut, the two banjo bolts with their copper washers.
    support bracket  ERR6835 with its three M8 x 50 bolts, drawn on the three spare holes of the
                     breather side cover (the cover has six holes and three bolts of its own, and
                     the catalogue gives this bracket three bolts in two lengths, 25 for the early
                     pressed bracket and 50 for the late cast one), two M8 x 20 screws and nuts to
                     the pump's plate.
    lift pump        ERR5057 on the block's cam side over its eccentric: flange, body, the pressed
                     top with its two pipe stubs, the arm that rides on the camshaft, the hand
                     primer; insulating block with a gasket each side; two M8 x 30 bolts.
    pipes            the four high pressure pipes with their union nuts, four pipe clips, the
                     spill return pipe (hose between four banjo eyes and on down to the pump),
                     its four banjo bolts and eight washers.
    car's pipe       only the end of the feed pipe from the fuel filter, so the inlet banjo bolt
                     has something to hold. The filter, the pipes to and from it and the return
                     to the tank belong to the car, not the engine, and are not drawn.
Not drawn: throttle potentiometer and EDC switch (EGR engines), fuel cut valve and its shear bolts
(immobiliser pumps), the cable clip, the throttle cable brackets on the pump (in the drawing but
not in the parts list), the boost pipe to the compensator (section 9).

Where the numbers come from ([C] catalogue, [P] scaled from photos, [E] estimate; the shared ones
are in tdi300.py, section 8). The catalogue gives every fixing's size and count. The pump's
proportions are off sellers' photos from four sides, scaled by its drive hub; how it leans and
how far forward it sits are from the three studs and one photo of an engine from the cam side.
The lift pump's shape is from sellers' photos and that engine photo. Estimates: every size inside
the pump's outline, where its unions are, the plate and the support bracket (no photo shows them
on the engine), the run of the four pipes (real ones are bent to equal lengths; these take the
shortest tidy route), where the clips sit, the sizes of the banjo fittings.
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
from partlib import export, fasteners, features, fittings, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

BLOCK = ENGINE / "01 block" / "v11"
CRANK_TRAIN = ENGINE / "02 crank and pistons" / "v4"
VALVE_GEAR = ENGINE / "03 valve gear" / "v4"
HEAD = ENGINE / "04 head" / "v5"
TIMING = ENGINE / "05 timing case" / "v5"
OIL = ENGINE / "06 oil system" / "v2"
COOLING = ENGINE / "07 cooling" / "v1"

# ----------------------------- PARAMETERS (mm) -----------------------------
# injection pump, in its own frame (x forward from the flange's front face, y toward the block, z toward its top)
PUMP_GASKET_T = 0.5         # [E] gasket ERR2023
FLANGE = (11.0, 40.0, 12.5, 7.0)   # [P+E] flange: thickness, radius of its middle, metal round each stud, half angle of each slot (degrees)
PILOT = (60.0, 7.0)         # [E] pilot in the housing's 64 mm opening: diameter, length
SEAL_BOSS = (36.0, 20.0)    # [E] boss round the shaft seal: diameter, how far forward of the flange face
SHAFT_D = 19.9              # [P] shaft where the hub sits (the hub's bore is 20); the nut's thread is drawn 13.9
NECK = (74.0, -32.0)        # [P+E] round neck behind the flange: diameter (the three nuts sit round it), where the housing proper starts
HOUSING = (-146.0, 96.0, -51.0, 53.0, 14.0)   # [P] housing: back end, width, bottom, top (the governor cover's joint), corner radius
SHIELD = (-64.0, -114.0, -22.0, 26.0, 3.0)    # [P] raised plate on the side that faces the block: x0, x1, z0, z1, height
TIMING_DEVICE = (-77.0, -60.0, 44.0, -52.0, 49.0, 3.0, 50.0)   # [P] timing device across the underside: x, z, diameter, outer end, inner end (y), cover thickness, cover diameter
HEAD_BLOCK = (-182.0, 76.0, 86.0, 12.0)       # [P] distributor head: back end, width, height, corner radius (the same as tdi300.INJ_PUMP_LENGTH)
VALVE = (19.0, 4.0, 17.0, 10.0, 6.0, 12.0)    # [P+E] delivery valve holders: half spacing (a square of four), collar, hexagon across flats, hexagon length, neck length, thread length (M12 x 1.5)
COVER = (-14.0, -144.0, 80.0, 89.0, 10.0, 5.0)   # [P] governor cover: front, back, width, top, corner radius, round on the top edge
LDA = (-118.0, 50.0, 89.0, 108.0, 114.0, 128.0, 144.0, 28.0, 154.0)   # [P] boost compensator: x, neck diameter, body diameter, top of the neck, bottom of the rim, top of the rim, top of the dome, cap diameter, top of the cap
THROTTLE = (-47.0, 8.0, 10.0, 22.0, 2.2, 17.0, 42.0, 25.0)   # [P+E] throttle shaft: x, y, diameter; spring outside, wire, length; lever length, lever direction (degrees from x toward y)
SOLENOID = (-163.0, 24.0, 9.0, 21.0, 27.0)    # [P+E] stop solenoid STC3254 on top of the head: x, hexagon across flats, hexagon length, body diameter, body length
PLATE = (-152.0, -176.0, 4.0, 112.0, -186.0, -72.0, -60.0, (-156.0, -176.0))   # [P+E] steel plate on the block side of the head: x0, x1, thickness, top, back of its foot, bottom, height of the two holes, their x
INLET = (-124.0, 34.0)      # [E] inlet union on the outer side of the housing: x, z
OUTLET = (-108.0, 71.0)     # [E] return union on the governor cover's block side: x, z
BANJO = "M12"               # [E] both unions (M12 x 1.5 is the usual VE size); the catalogue has the same bolt and washer at both
FEED_PIPE = (8.0, 30.0, 70.0)   # [E] end of the car's feed pipe: diameter, how far it drops from the union, how far it runs back

# support bracket ERR6835 (engine coordinates)
BRACKET_HOLES = (0, 1, 3)   # [E] which of the breather cover's six holes (numbered from 0 in the block's COVER_BOLTS) it bolts through: the three the cover's own bolts leave free
BRACKET_BOSS = (18.0, 28.0) # [E] its bosses: diameter, length (M8 x 50 [C]: 13 mm in the block)
BRACKET_WEB = 6.0           # [E] thickness of the web that joins them (it bridges the cover's dome)
BRACKET_ARM = (94.0, 438.0, 22.0, 20.0)   # [E] where the arm to the pump's plate leaves the web: X, Z, width, height
BRACKET_PAD = (8.0, -20.0)  # [E] the pad against the pump's plate: thickness (M8 x 20 [C] with a nut behind the plate), how far up the plate it reaches (z in the pump's frame)

# lift pump ERR5057 (engine coordinates; heights above the crank)
LIFT_FLANGE = (8.0, 11.0, 21.0, 186.0)   # [P+E] flange: thickness, metal round each bolt, radius of its middle, height of its middle
LIFT_AXIS_Y = -183.0        # [P] the upright body and top stand this far out
LIFT_NECK = 30.0            # [E] waist between the flange and the body (the bolt heads sit either side of it)
LIFT_PROFILE = ((0, 148), (9, 148), (17, 160), (22, 176), (22, 196), (33, 212), (33, 216), (37, 216), (37, 222), (35.5, 222), (35.5, 228), (33, 240),
                (26, 246), (20, 247), (20, 266), (17, 270), (0, 270))   # [P] body and top turned about the upright axis: (radius, height)
LIFT_STUBS = ((258.0, 50.0), (236.0, 60.0), 9.0)   # [P] the two pipe stubs pointing rearward: (height, how far back from the axis) of each; diameter
LIFT_ARM = (10.0, 8.0, -118.4)   # [E] arm on the camshaft's eccentric: width, thickness, where its tip is (Y)
LIFT_OPENING = (14.0, 34.0) # [E] opening for the arm in the gaskets and the insulating block: width, height

# high pressure pipes and spill return
PIPE_D = 6.0                # [C] 6 mm steel pipe
PIPE_BEND = 12.0            # [E] bend radius
NUT_ON = 10.0               # [E] how far each union nut is screwed on
# cylinder: (delivery valve as (y, z) signs in the pump's frame, X where it turns up, rail Y, rail Z)
PIPE_ROUTE = {1: ((1, 1), -43.0, -194.0, 604.0), 2: ((1, -1), -32.0, -184.0, 616.0), 3: ((-1, 1), -10.0, -184.0, 592.0), 4: ((-1, -1), -21.0, -194.0, 580.0)}   # [E]
PIPE_HOOK = ((-138.0, 712.0), 18.0)   # [E] the bend above each injector: (Y, Z) of its top corner; straight length into the nut
CLIP = (6.0, 8.0)           # [E] pipe clips: metal round each pipe, width
CLIP_AT = ((1, 2, "x", 25.0), (3, 4, "x", -39.0), (1, 2, "z", 540.0), (3, 4, "z", 540.0))   # [E] which two pipes each clip holds, on their run along the engine (at this X) or on their risers (at this Z)
SPILL = (7.5, 40.0, 26.0, 12.0)   # [P+E] spill hose: diameter, angle it leaves each banjo at (degrees above the engine's length), length of that leg, bend radius
SPILL_TAIL = (45.0, (190.0, -150.0, 640.0))   # [E] its run down to the pump: straight length forward from the pump's union, a point it passes

THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
HF = E.z(E.HEAD_FACE_H)
M6, M8 = hardware.metric("M6"), hardware.metric("M8")
CANT = math.radians(E.INJ_PUMP_CANT)
PX = E.INJ_PUMP_FACE_X - PUMP_GASKET_T      # front face of the pump's flange
PY, PZ = E.PUMP_AXIS[0], E.z(E.PUMP_AXIS[1])
PF = Pos(PX, PY, PZ) * Rot(E.INJ_PUMP_CANT, 0, 0)   # the pump's frame in the engine
LEAN = math.radians(E.INJECTOR_LEAN)
BJ = fittings.banjo(BANJO)
BJ6 = fittings.banjo(E.INJECTOR_BANJO[1])
if abs(HEAD_BLOCK[0] + E.INJ_PUMP_LENGTH) > 0.01:
    raise RuntimeError("the pump's length here and in tdi300.py no longer agree")


def load_block():
    """The block generator's own tables (the faces and holes on the cam side that this section bolts to)."""
    spec = importlib.util.spec_from_file_location("block_for_fuel", BLOCK / "block.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


B = load_block()


def zr(rel):
    return ZC + rel


def one(body, what):
    solids = body.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError(f"'{what}' is not one valid solid ({len(solids)} solids)")
    return solids[0]


def hull(*shapes):
    return make_hull((Sketch() + list(shapes)).edges())


def lsec(sketch, x0, x1):
    """Push a sketch drawn as (y, z) along x from x0 to x1 (x0 < x1)."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=x1 - x0, dir=(1, 0, 0))


def out_y(sketch, y_near, t):
    """Push a sketch drawn as (X, Z) outward (toward -Y) from y_near by t."""
    return extrude(Plane(origin=(0, y_near, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, amount=t, dir=(0, -1, 0))


def soft(body, r, axis=Axis.X, low=True, high=True):
    """Round the edge loops at a prism's two ends; the body as it was if that fails."""
    try:
        groups = body.edges().group_by(axis)
        edges = (list(groups[0]) if low else []) + (list(groups[-1]) if high else [])
        out = fillet(edges, r)
        if out.is_valid and len(out.solids()) == 1 and 0 < out.volume < body.volume:
            return out
    except Exception:           # noqa: BLE001  (a finish, not a fit)
        pass
    print(f"   (a {r} mm round was left off)")
    return body


def pump_to_engine(x, y, z):
    """A point of the pump's frame in engine coordinates."""
    return Vector(PX + x, PY + y * math.cos(CANT) - z * math.sin(CANT), PZ + y * math.sin(CANT) + z * math.cos(CANT))


def studs_in_pump_frame():
    """(y, z) of the housing's three studs in the pump's frame."""
    out = []
    for sy, sz in E.PUMP_STUDS:
        dy, dz = sy - E.PUMP_AXIS[0], sz - E.PUMP_AXIS[1]
        out.append((dy * math.cos(CANT) + dz * math.sin(CANT), -dy * math.sin(CANT) + dz * math.cos(CANT)))
    return out


def inj_point(x, y, z):
    """A point given in an injector's frame (y outward-down the clamp face, z up the injector), at engine X = x."""
    return Vector(x, E.INJECTOR_Y + y * math.cos(LEAN) - z * math.sin(LEAN), HF + y * math.sin(LEAN) + z * math.cos(LEAN))


def inj_frame(cx):
    return Pos(cx, E.INJECTOR_Y, HF) * Rot(E.INJECTOR_LEAN, 0, 0)


def up(from_tip):
    """A distance from the injector's nozzle tip, as a height up the injector line from the head face."""
    return from_tip - E.INJECTOR_OUT


def tube(points, d, radius):
    """A round bar of diameter d along the points, the corners bent to `radius`."""
    path = FilletPolyline(*[tuple(p) for p in points], radius=radius)
    return sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(d / 2), path)


def x_extent(folder, name):
    import trimesh
    lo, hi = trimesh.load(str(folder / f"{name}.stl"), force="mesh").bounds
    return float(lo[0]), float(hi[0])


# ----------------------------------------------------------------------------- injection pump
def flange_outline(holes):
    ft, fr, er, half = FLANGE
    studs = studs_in_pump_frame()
    outline = hull(Circle(fr), *[Pos(y, z) * Circle(er) for y, z in studs])
    if holes:
        for y, z in studs:
            rad, mid = math.hypot(y, z), math.degrees(math.atan2(z, y))
            outline -= hull(*[Pos(rad * math.cos(math.radians(a)), rad * math.sin(math.radians(a))) * Circle(M8.clearance("medium") / 2)
                              for a in (mid - half, mid - half / 2, mid, mid + half / 2, mid + half)])
    return outline, studs


def pump_parts(parts):
    ft = FLANGE[0]
    hx1, hw, hz0, hz1, hr = HOUSING
    outline, studs = flange_outline(True)
    angles = sorted(round(math.degrees(math.atan2(z, y)) % 360) for y, z in studs)
    print(f"injection pump: leans {E.INJ_PUMP_CANT:.0f} degrees outward; its three ears are then at {angles} degrees in its own frame "
          f"(30, 150 and 270 for a pump standing upright)")

    # ---- body: flange, pilot, shaft, neck, housing, timing device, distributor head --------------
    hub_back, hub_front = (v - PX for v in x_extent(TIMING, "injection pump hub"))
    nut_front = x_extent(TIMING, "pump hub nut")[1] - PX
    body = soft(lsec(outline, -ft, 0), 1.5, high=False)
    body += cyl_x(PILOT[0], -1, PILOT[1]) + cyl_x(SEAL_BOSS[0], PILOT[1] - 1, SEAL_BOSS[1]) + cyl_x(SHAFT_D, SEAL_BOSS[1] - 1, hub_front)
    body += cyl_x(13.9, hub_front - 1, nut_front + 1.5)
    body += cyl_x(NECK[0], NECK[1] - 1, -ft + 1)
    body += soft(lsec(Pos(0, (hz0 + hz1) / 2) * RectangleRounded(hw, hz1 - hz0, hr), hx1, NECK[1]), 4.0)
    sx0, sx1, sz0, sz1, sh = SHIELD
    shield = extrude(Plane(origin=(0, hw / 2 - 1, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * (Pos((sx0 + sx1) / 2, (sz0 + sz1) / 2) * RectangleRounded(sx0 - sx1, sz1 - sz0, 10)),
                     amount=sh + 1, dir=(0, 1, 0))
    body += soft(shield, 1.5, axis=Axis.Y, low=False)
    tx, tz, td, ty0, ty1, tct, tcd = TIMING_DEVICE
    body += cyl_y(td, ty0, ty1, tx, tz) + cyl_y(tcd, ty0 - tct, ty0 + 1, tx, tz) + cyl_y(tcd, ty1 - 1, ty1 + tct, tx, tz)
    body += Pos(tx, ty1 + tct - 0.3, tz) * Rot(-90, 0, 0) * fittings.hex_prism(17.0, 6.0)                 # plug in the inner cover
    kx1, kw, kh, kr = HEAD_BLOCK
    body += soft(lsec(RectangleRounded(kw, kh, kr), kx1, hx1 + 1), 3.0, high=False)
    body += Pos(kx1 + 0.3, 0, 0) * Rot(0, -90, 0) * fittings.hex_prism(14.0, 6.5)                           # plug in the middle of the head
    ix, iz = INLET
    body += cyl_y(BJ.eye_od + 2, -hw / 2 - 4, -hw / 2 + 2, ix, iz)                                         # inlet boss
    sox = SOLENOID[0]
    body += cyl_z(SOLENOID[1] + 4, kh / 2 - 1, kh / 2 + 2, sox, 0)                                          # seat for the stop solenoid
    grip = BJ.bolt_length() - BJ.stack()
    body -= cyl_y(BJ.d + THREAD_DRAW, -hw / 2 - 5, -hw / 2 - 4 + grip + 1.5, ix, iz)
    parts["injection pump"] = PF * one(body, "injection pump")

    # ---- governor cover, boost compensator, throttle lever and spring ---------------------------
    cx0, cx1, cw, ctop, cr, cround = COVER
    cover = extrude(Pos((cx0 + cx1) / 2, 0, hz1 + TOUCH) * RectangleRounded(cx0 - cx1, cw, cr), amount=ctop - hz1 - TOUCH, dir=(0, 0, 1))
    cover = soft(cover, cround, axis=Axis.Z, low=False)
    thx, thy, thd, sod, swire, slen, llen, ldeg = THROTTLE
    boss_top = ctop + 3.0
    cover += cyl_z(thd + 8, ctop - 1, boss_top, thx, thy)
    for sx in (cx0 - 9, cx1 + 9):
        for sy in (-cw / 2 + 9, cw / 2 - 9):
            if math.hypot(sx - LDA[0], sy) > LDA[1] / 2 + 6 and math.hypot(sx - thx, sy - thy) > sod / 2 + 6:
                cover += cyl_z(9.0, ctop - 1, ctop + 2.5, sx, sy)                                            # cover screws
    ox, oz = OUTLET
    cover += cyl_y(BJ.eye_od + 2, cw / 2 - 2, cw / 2 + 4, ox, oz)                                           # return union's boss
    cover -= cyl_y(BJ.d + THREAD_DRAW, cw / 2 + 4 - grip - 1.5, cw / 2 + 5, ox, oz)
    parts["pump governor cover"] = PF * one(cover, "pump governor cover")

    lx, lneck, lbody, lz1, lz2, lz3, lz4, lcap, lz5 = LDA
    z0 = ctop + TOUCH
    profile = [(0, z0), (lneck / 2, z0), (lneck / 2, lz1), (lbody / 2 - 4.5, lz2), (lbody / 2, lz2), (lbody / 2, lz3), (lbody / 2 - 10.5, lz3),
               (lbody / 2 - 14.5, lz3 + 10), (lcap / 2 + 2, lz4), (lcap / 2, lz4), (lcap / 2, lz5), (0, lz5)]
    lda = revolve(Plane.XZ * Polygon(*profile, align=None), Axis.Z)
    for k in range(4):
        a = math.radians(45 + 90 * k)
        lda += cyl_z(7.0, lz3 - 1, lz3 + 2.5, (lbody / 2 - 5) * math.cos(a), (lbody / 2 - 5) * math.sin(a))  # the cover's four screws
    lda += cyl_x(10.0, -lbody / 2 - 14, -lbody / 2 + 20, 0, lz3 + 9) - cyl_x(5.0, -lbody / 2 - 15, -lbody / 2 - 4, 0, lz3 + 9)   # boost union, pointing back
    parts["pump boost compensator"] = PF * Pos(lx, 0, 0) * one(lda, "pump boost compensator")

    lever = cyl_z(thd, boss_top + TOUCH, boss_top + 22, thx, thy)
    ex, ey = thx + llen * math.cos(math.radians(ldeg)), thy + llen * math.sin(math.radians(ldeg))
    lever += extrude(Pos(0, 0, boss_top + 19) * hull(Pos(thx, thy) * Circle(9), Pos(ex, ey) * Circle(6)), amount=3, dir=(0, 0, 1))
    lever += cyl_z(7.0, boss_top + 21.5, boss_top + 30, ex, ey)                                             # ball stud for the cable
    parts["pump throttle lever"] = PF * one(lever, "pump throttle lever")
    parts["pump throttle spring"] = PF * Pos(thx, thy, boss_top + 1.0) * features.coil_spring(sod, swire, slen, 5)

    # ---- delivery valves, stop solenoid, the plate on the block side ----------------------------
    vs, vcollar, vaf, vhex, vneck, vthread = VALVE
    holder = Rot(0, -90, 0) * (cyl_z(vaf - 1.5, TOUCH, vcollar) + Pos(0, 0, vcollar - 0.2) * fittings.hex_prism(vaf, vhex + 0.2)
                                + cyl_z(14.0, vcollar + vhex - 0.5, vcollar + vhex + vneck) + cyl_z(BJ.d, vcollar + vhex + vneck - 0.5, vcollar + vhex + vneck + vthread))
    valve_end = kx1 - (vcollar + vhex + vneck + vthread)                # where each valve's thread ends, x in the pump's frame
    n = 0
    for sy in (1, -1):
        for sz in (1, -1):
            n += 1
            parts[f"pump delivery valve {n}"] = PF * Pos(kx1, sy * vs, sz * vs) * one(holder, "delivery valve")
    _, saf, shex, sd, sl = SOLENOID
    zs = kh / 2 + 2 + TOUCH
    sol = Pos(0, 0, zs) * fittings.hex_prism(saf, shex) + cyl_z(sd, zs + shex - 0.5, zs + shex + sl) + cyl_z(13.0, zs + shex + sl - 0.5, zs + shex + sl + 4)
    sol += cyl_z(4.0, zs + shex + sl + 3.5, zs + shex + sl + 11) + Pos(0, 0, zs + shex + sl + 5.5) * fittings.hex_prism(7.0, 3.0)
    parts["pump stop solenoid"] = PF * Pos(sox, 0, 0) * one(sol, "stop solenoid")

    px0, px1, pt, ptop, pfoot, pbot, phz, phx = PLATE
    y0 = kw / 2 + TOUCH
    plate = box(px1, px0, y0, y0 + pt, -kh / 2 - 4, ptop) + box(pfoot, hx1 - 1, y0, y0 + pt, pbot, -kh / 2 - 2)
    plate -= cyl_y(10.0, y0 - 1, y0 + pt + 1, (px0 + px1) / 2, ptop - 10)
    plate -= [cyl_y(M8.clearance("medium"), y0 - 1, y0 + pt + 1, x, phz) for x in phx]
    for z in (-8.0, 22.0):
        plate += Pos((px0 + px1) / 2, y0 + pt - 0.2, z) * Rot(-90, 0, 0) * fittings.hex_prism(10.0, 4.2)        # the two screws that hold it to the head
    parts["pump rear plate"] = PF * one(plate, "pump rear plate")

    # ---- gasket, nuts, harness bracket -----------------------------------------------------------
    plain, _ = flange_outline(False)
    gasket = plain - Circle(PILOT[0] / 2 + 1.0)
    for y, z in studs:
        gasket -= Pos(y, z) * Circle(M8.clearance("coarse") / 2)
    parts["injection pump gasket"] = PF * one(lsec(gasket, TOUCH, PUMP_GASKET_T - TOUCH), "pump gasket")
    nut = Rot(0, -90, 0) * fasteners.hex_nut("M8")
    by, bz = studs[1]                                                    # the outer stud carries the harness bracket
    rad = math.hypot(by, bz)
    far = (by + 26 * by / rad, bz + 26 * bz / rad)
    hb = hull(Pos(by, bz) * Circle(9), Pos(*far) * Circle(7)) - Pos(by, bz) * Circle(M8.clearance("medium") / 2) - Pos(*far) * Circle(3.2)
    parts["harness bracket"] = PF * one(lsec(hb, -ft - 2.0, -ft - TOUCH), "harness bracket")
    for k, (y, z) in enumerate(studs, 1):
        parts[f"injection pump nut {k}"] = PF * Pos(-ft - (2.0 if k == 2 else 0.0) - TOUCH, y, z) * nut
    stud_end = E.INJ_PUMP_FACE_X - 30.0 - PX
    print(f"   flange face at X = {PX:.1f}; the studs end {stud_end - NECK[1]:.1f} mm short of the housing proper; shaft through the hub (X {PX + hub_back:.1f} to {PX + hub_front:.1f}), "
          f"nut to {PX + nut_front:.1f}")

    # ---- the two unions: banjo bolt, washers ------------------------------------------------------
    washer = fittings.seal_washer(BANJO)
    wt, ew = BJ.washer_t, BJ.eye_w
    face = -hw / 2 - 4                                                   # inlet, on the outer side: the stack goes toward -y
    parts["pump banjo washer 1"] = PF * Pos(ix, face - TOUCH, iz) * Rot(90, 0, 0) * washer
    parts["pump banjo washer 2"] = PF * Pos(ix, face - wt - ew - 3 * TOUCH, iz) * Rot(90, 0, 0) * washer
    parts["pump inlet banjo bolt"] = PF * Pos(ix, face - 2 * wt - ew - 5 * TOUCH, iz) * Rot(90, 0, 0) * fittings.banjo_bolt(BANJO)
    eye_y = face - wt - ew / 2 - 2 * TOUCH
    fd, fdrop, fback = FEED_PIPE
    feed = Pos(ix, eye_y, iz) * Rot(90, 0, 0) * fittings.banjo_eye(BANJO)
    feed += tube([(ix, eye_y, iz - BJ.eye_od / 2 + 1.5), (ix, eye_y, iz - fdrop), (ix - fback, eye_y, iz - fdrop)], fd, PIPE_BEND)
    feed -= cyl_y(BJ.d + 0.3, eye_y - ew, eye_y + ew, ix, iz)
    parts["fuel feed pipe end"] = PF * one(feed, "fuel feed pipe end")
    face = cw / 2 + 4                                                    # return, on the cover's block side: the stack goes toward +y
    parts["pump banjo washer 3"] = PF * Pos(ox, face + TOUCH, oz) * Rot(-90, 0, 0) * washer
    parts["pump banjo washer 4"] = PF * Pos(ox, face + wt + ew + 3 * TOUCH, oz) * Rot(-90, 0, 0) * washer
    parts["pump return banjo bolt"] = PF * Pos(ox, face + 2 * wt + ew + 5 * TOUCH, oz) * Rot(-90, 0, 0) * fittings.banjo_bolt(BANJO)
    return valve_end, (ox, face + wt + ew / 2 + 2 * TOUCH, oz)


# ----------------------------------------------------------------------------- support bracket
def bracket_parts(parts):
    wx, wz = B.WINDOW_XS[0], zr(B.WINDOW_Z)
    y_face = B.FACE_Y - B.BREATHER_GASKET_T - B.BREATHER_PLATE_T          # outer face of the breather cover's flange
    if set(BRACKET_HOLES) & set(B.BREATHER_BOLTS):
        raise RuntimeError("the support bracket is on a hole that the breather cover's own bolt is in")
    holes = [(wx + B.COVER_BOLTS[k][0], wz + B.COVER_BOLTS[k][1]) for k in BRACKET_HOLES]
    bd, bl = BRACKET_BOSS
    y_out = y_face - bl
    ax, az, aw, ah = BRACKET_ARM
    web = out_y(hull(Pos(ax, az) * Circle(aw / 2 + 2), *[Pos(x, z) * Circle(bd / 2 + 1) for x, z in holes]), y_out + BRACKET_WEB, BRACKET_WEB)
    body = web
    for x, z in holes:
        body += cyl_y(bd, y_out, y_face - TOUCH, x, z)
    px0, px1, pt, ptop, pfoot, pbot, phz, phx = PLATE
    kw = HEAD_BLOCK[1]
    y0 = kw / 2 + pt + 2 * TOUCH                                          # the pad lies on the plate's block side
    padt, padtop = BRACKET_PAD
    pad = PF * box(pfoot, HOUSING[0] - 2, y0, y0 + padt, pbot, padtop)
    body += pad
    a = Plane(origin=(ax, y_out + 1.0, az), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Rectangle(aw, ah)      # the arm leaves the web beside the rear bolt's head, not over it
    arm_h = 20.0                                                         # it meets the pad above the two screw heads
    b = PF * (Plane(origin=((pfoot + HOUSING[0] - 2) / 2, y0 + padt - 1.0, padtop - 1.5 - arm_h / 2), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
              * Rectangle(HOUSING[0] - 2 - pfoot, arm_h))
    if padtop - 1.5 - arm_h < phz + M8.hex_ac / 2 + 1.0:
        raise RuntimeError("the bracket's arm comes down onto the heads of the two screws")
    body += loft([a, b])
    body -= [cyl_y(M8.clearance("medium"), y_out - 1, y_face + 1, x, z) for x, z in holes]
    body -= [PF * cyl_y(M8.clearance("medium"), y0 - 1, y0 + padt + 1, x, phz) for x in phx]
    parts["pump bracket"] = one(body, "pump bracket")
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt("M8", 50, threaded=False)                              # head outward
    reach = 50 - bl - B.BREATHER_PLATE_T - B.BREATHER_GASKET_T
    for k, (x, z) in enumerate(holes, 1):
        parts[f"pump bracket bolt {k}"] = Pos(x, y_out - TOUCH, z) * bolt
    screw = Rot(-90, 0, 0) * fasteners.hex_bolt("M8", 20, threaded=False)                                   # head toward the block
    nut = Rot(90, 0, 0) * fasteners.hex_nut("M8")
    for k, x in enumerate(phx, 1):
        parts[f"pump bracket screw {k}"] = PF * Pos(x, y0 + padt + TOUCH, phz) * screw
        parts[f"pump bracket nut {k}"] = PF * Pos(x, kw / 2 - TOUCH, phz) * nut
    print(f"support bracket: on holes {BRACKET_HOLES} of the breather cover, its bolts {reach:.1f} mm into the block (holes {B.SIDE_BOLT_DEPTH:.0f} deep)")


# ----------------------------------------------------------------------------- lift pump
def lift_pump_parts(parts):
    lx, face = B.LIFT_PUMP_X, B.FACE_Y
    zb, zs = zr(B.LIFT_PUMP_Z), zr(B.LIFT_PUMP_SLOT_Z)
    ft, er, mid_r, mid_h = LIFT_FLANGE
    g, sp = E.LIFT_PUMP_GASKET_T, E.LIFT_PUMP_SPACER
    bolts = [(lx + s * B.LIFT_PUMP_BOLT, zb) for s in (-1, 1)]
    outline = hull(Pos(lx, zr(mid_h)) * Circle(mid_r), *[Pos(x, z) * Circle(er) for x, z in bolts])
    ow, oh = LIFT_OPENING
    holed = outline - Pos(lx, zs) * RectangleRounded(ow, oh, 4)
    for x, z in bolts:
        holed -= Pos(x, z) * Circle(M8.clearance("medium") / 2)
    parts["lift pump gasket 1"] = one(out_y(holed, face - TOUCH, g - 2 * TOUCH), "lift pump gasket")
    parts["lift pump spacer"] = one(out_y(holed, face - g - TOUCH, sp - 2 * TOUCH), "lift pump spacer")
    parts["lift pump gasket 2"] = one(out_y(holed, face - g - sp - TOUCH, g - 2 * TOUCH), "lift pump gasket")
    yf = face - 2 * g - sp                                               # inner face of the pump's flange
    ya = LIFT_AXIS_Y
    body = soft(out_y(outline, yf - TOUCH, ft), 1.5, axis=Axis.Y, high=False)
    body += cyl_y(LIFT_NECK, ya, yf - ft + 1, lx, zr(mid_h))
    turned = revolve(Plane.XZ * Polygon(*LIFT_PROFILE, align=None), Axis.Z)
    body += Pos(lx, ya, ZC) * turned
    (h1, b1), (h2, b2), sd = LIFT_STUBS
    for h, back in ((h1, b1), (h2, b2)):
        body += cyl_x(sd, lx - back, lx - 8, ya, zr(h)) + cyl_x(sd + 1.6, lx - back + 3, lx - back + 6, ya, zr(h))
        body -= cyl_x(sd - 3.0, lx - back - 1, lx - back + 12, ya, zr(h))
    aw, at, tip = LIFT_ARM
    zc = E.z(E.CAMSHAFT_Z)
    body += box(lx - aw / 2, lx + aw / 2, ya + 5, tip, zc - at / 2, zc + at / 2)
    body += cyl_y(12.0, ya - 30, ya - 12, lx + 12, zr(170)) + tube([(lx + 12, ya - 26, zr(170)), (lx + 14, ya - 42, zr(166)), (lx + 14, ya - 46, zr(142))], 5.0, 6.0)   # hand primer
    body -= [cyl_y(M8.clearance("medium"), yf - ft - 1, yf + 1, x, z) for x, z in bolts]
    parts["fuel lift pump"] = one(body, "fuel lift pump")
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt("M8", 30, threaded=False)
    for k, (x, z) in enumerate(bolts, 1):
        parts[f"lift pump bolt {k}"] = Pos(x, yf - ft - TOUCH, z) * bolt
    reach = 30 - ft - 2 * g - sp
    ecc = E.CAMSHAFT_Y - 19.9 - 2.9
    print(f"lift pump: flange {yf - face:.1f} mm off the block's face, its bolts {reach:.1f} mm into the block; the arm's tip at Y = {tip:.1f}, "
          f"the eccentric comes out to {ecc:.1f}")
    return lx, ya


# ----------------------------------------------------------------------------- pipes
def pipe_parts(parts, valve_end, outlet_eye):
    vs = VALVE[0]
    nut = fittings.union_nut(BANJO, PIPE_D, clearance=0.3)               # M12 x 1.5 at both ends [C: 17 mm nuts]
    nl = BJ.nut_l
    top_thread = up(E.INJECTOR_L)                                        # end of the injector's thread, up its line
    nut_z = top_thread - NUT_ON
    (hy, hz), hstraight = PIPE_HOOK
    runs = {}
    for cyl, ((sy, sz), x_turn, ry, rz) in PIPE_ROUTE.items():
        cx = E.CYL_X[cyl - 1]
        f = inj_frame(cx)
        # the injector end: nut, the pipe's nipple inside it
        body = f * Pos(0, 0, nut_z) * nut + f * cyl_z(BJ.d - 1.4, top_thread + 0.2, nut_z + nl - 2.5)
        t0 = inj_point(cx, 0, top_thread + 0.5)
        t1 = inj_point(cx, 0, nut_z + nl + hstraight)
        # the pump end
        x_nut = valve_end + NUT_ON                                       # the nut's open end, in the pump's frame
        body += PF * Pos(x_nut, sy * vs, sz * vs) * Rot(0, -90, 0) * nut + PF * cyl_x(BJ.d - 1.4, x_nut - nl + 2.5, valve_end - 0.2, sy * vs, sz * vs)
        v0 = pump_to_engine(valve_end - 0.5, sy * vs, sz * vs)
        points = [v0, Vector(x_turn, v0.Y, v0.Z), Vector(x_turn, v0.Y, rz), Vector(x_turn, ry, rz), Vector(cx, ry, rz), Vector(cx, hy, hz), t1, t0]
        body += tube(points, PIPE_D, PIPE_BEND)
        parts[f"injector pipe {cyl}"] = one(body, f"injector pipe {cyl}")
        runs[cyl] = (v0, x_turn, ry, rz)
    cr, cwid = CLIP
    for k, (a, b, way, at) in enumerate(CLIP_AT, 1):
        (va, xa, ya, za), (vb, xb, yb, zb) = runs[a], runs[b]
        if way == "x":                                                   # on the runs along the engine
            clip = extrude(Plane(origin=(at - cwid / 2, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * hull(Pos(ya, za) * Circle(PIPE_D / 2 + cr), Pos(yb, zb) * Circle(PIPE_D / 2 + cr)),
                           amount=cwid, dir=(1, 0, 0))
            clip -= [cyl_x(PIPE_D + 0.2, at - cwid, at + cwid, y, z) for y, z in ((ya, za), (yb, zb))]
        else:                                                            # on the risers
            clip = extrude(Pos(0, 0, at - cwid / 2) * hull(Pos(xa, va.Y) * Circle(PIPE_D / 2 + cr), Pos(xb, vb.Y) * Circle(PIPE_D / 2 + cr)), amount=cwid, dir=(0, 0, 1))
            clip -= [cyl_z(PIPE_D + 0.2, at - cwid, at + cwid, x, y) for x, y in ((xa, va.Y), (xb, vb.Y))]
        parts[f"pipe clip {k}"] = one(clip, "pipe clip")

    # ---- spill return: a banjo eye on each injector, hose between them and on down to the pump ----
    hd, hang, hleg, hbend = SPILL
    r = E.INJECTOR_D / 2
    zb = up(E.INJECTOR_BANJO[0])
    wt, ew = BJ6.washer_t, BJ6.eye_w
    flat = -(r - 0.8)                                                    # the spot face on the injector, in its frame
    ye = flat - wt - ew / 2 - 2 * TOUCH
    ca, sa = math.cos(math.radians(hang)), math.sin(math.radians(hang))
    eye = Rot(90, 0, 0) * fittings.banjo_eye(E.INJECTOR_BANJO[1])
    washer = Rot(90, 0, 0) * fittings.seal_washer(E.INJECTOR_BANJO[1])
    bolt = Rot(90, 0, 0) * fittings.banjo_bolt(E.INJECTOR_BANJO[1])
    spill = None
    n = 0
    for i, cx in enumerate(E.CYL_X, 1):
        f = inj_frame(cx)
        ring = f * Pos(0, ye, zb) * eye
        spill = ring if spill is None else spill + ring
        parts[f"spill banjo bolt {i}"] = f * Pos(0, flat - 2 * wt - ew - 5 * TOUCH, zb) * bolt
        for y in (flat - TOUCH, flat - wt - ew - 3 * TOUCH):
            n += 1
            parts[f"spill washer {n}"] = f * Pos(0, y, zb) * washer
    start = BJ6.eye_od / 2 - 1.0
    for a, b in zip(E.CYL_X[:-1], E.CYL_X[1:]):                           # a is in front of b
        spill += tube([inj_point(a - start * ca, ye, zb + start * sa), inj_point(a - hleg * ca, ye, zb + hleg * sa),
                       inj_point(b + hleg * ca, ye, zb + hleg * sa), inj_point(b + start * ca, ye, zb + start * sa)], hd, hbend)
    ox, oy, oz = outlet_eye
    straight, via = SPILL_TAIL
    c1 = E.CYL_X[0]
    spill += PF * (Pos(ox, oy, oz) * Rot(-90, 0, 0) * fittings.banjo_eye(BANJO))
    spill += tube([pump_to_engine(ox + BJ.eye_od / 2 - 1.5, oy, oz), pump_to_engine(ox + straight, oy, oz), Vector(*via),
                   inj_point(c1 + hleg * ca, ye, zb + hleg * sa), inj_point(c1 + start * ca, ye, zb + start * sa)], hd, hbend)
    spill -= PF * cyl_y(BJ.d + 0.3, oy - BJ.eye_w, oy + BJ.eye_w, ox, oz)
    for cx in E.CYL_X:
        spill -= inj_frame(cx) * cyl_y(BJ6.d + 0.3, ye - ew, ye + ew, 0, zb)
    parts["spill return pipe"] = one(spill, "spill return pipe")
    top = inj_point(E.CYL_X[0], 0, nut_z + nl)
    print(f"pipes: union nut on each injector ends at Y = {top.Y:.1f}, Z = {top.Z:.1f}; delivery valves end at X = {PX + valve_end:.1f}; "
          f"spill banjos {up(E.INJECTOR_BANJO[0]):.1f} up the injector line")


def main(folder):
    parts = {}
    valve_end, outlet_eye = pump_parts(parts)
    bracket_parts(parts)
    lift_pump_parts(parts)
    pipe_parts(parts, valve_end, outlet_eye)

    coarse = ("injection pump", "pump boost compensator", "fuel lift pump", "pump bracket", "spill return pipe")
    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=0.03 if name in coarse or name.startswith("injector pipe") else 0.01)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"injection pump": "#b4b8bd", "pump governor cover": "#a9adb2", "pump boost compensator": "#c2c5c9", "pump throttle lever": "#c9a44a", "pump throttle spring": "#3d4246",
              "pump delivery valve": "#8d9399", "pump stop solenoid": "#2a2c2f", "pump rear plate": "#c9a44a", "injection pump gasket": "#6fa8a0",
              "injection pump nut": "#c9a44a", "harness bracket": "#8d9399", "pump banjo washer": "#c8743c", "pump inlet banjo bolt": "#c9ccd1",
              "pump return banjo bolt": "#c9ccd1", "fuel feed pipe end": "#8d9399", "pump bracket": "#b9bcc0", "pump bracket bolt": "#c9a44a",
              "pump bracket screw": "#c9a44a", "pump bracket nut": "#c9a44a", "fuel lift pump": "#c2c5c9", "lift pump gasket": "#6fa8a0",
              "lift pump spacer": "#3d3a36", "lift pump bolt": "#c9a44a", "injector pipe": "#c9ccd1", "pipe clip": "#1f2123", "spill return pipe": "#1f2123",
              "spill banjo bolt": "#c9ccd1", "spill washer": "#c8743c"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "fuel.fsass").write_text(json.dumps({"name": "300Tdi fuel v1", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in (("block v11", BLOCK), ("crank train v4", CRANK_TRAIN), ("valve gear v4", VALVE_GEAR), ("head v5", HEAD), ("timing case v5", TIMING),
                         ("oil system v2", OIL), ("cooling v1", COOLING)):
        if not other.is_dir() or not list(other.glob("*.stl")):
            print(f"\nagainst {label}: NOT CHECKED, {other} has no parts yet")
            problems.append(f"{label} not built")
            continue
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
