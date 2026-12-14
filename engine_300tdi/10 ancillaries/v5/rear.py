"""300Tdi engine, section 10 v4, the parts at the back of the engine and on the cam side's rear opening:
the flywheel housing, the starter motor and the brake vacuum pump. Read by ancillaries.py (v4 and v5), which
saves the parts, colours them and checks them against every other section.

Shared coordinates (tdi300.py): X along the crank, + to the front; Y + to the manifold side; Z up; the
crank's axis at Z = CRANK_Z. (Y, Z above the crank) is a place seen from the front.

What is drawn, and where the numbers come from ([C] catalogue, [P] photos, [E] estimate)
    flywheel housing   ERR4723, cast aluminium: a 12 mm front wall bolted to the block's rear face with a
                       D-shaped opening round the rear oil seal housing; a bell round the flywheel and
                       its ring gear; a rim at the back with nine studs for the gearbox's bell housing;
                       a round boss high on the manifold side that the starter's nose goes into; a
                       lobe on the cam side over the camshaft's rear end; ribs round the bottom of the
                       bell and a boss at its bottom for the wading plug. Shape from sellers' photos of
                       ERR4723 / HRC2491 from both sides and LandyZone 190217's photos from behind; the
                       six bolts from behind are where those photos show their heads
                       (tdi300.FLYWHEEL_HOUSING_BOLTS); the six from the front, the studs, the ribs and
                       every size are estimates.
    starter motor      NAD500210, a Bosch gear-reduction starter (12 V, 2.2 kW, 9-tooth pinion, 92 mm
                       spigot [C, sellers' listings]) drawn as its parts: the drive end housing (nose,
                       spigot, flange, the lever's chamber, a wall with a bush, the gear chamber), the
                       drive (pinion, sleeve, roller clutch) and its front bush, the output shaft with
                       the planet carrier, three planets, the gear ring and its bush, the yoke with six
                       magnets, the armature and commutator, the brush box with four brush guides,
                       brushes and springs, the end cover and its bush, two through bolts, the solenoid
                       with its plunger, terminals and the link to the motor, the engagement lever,
                       and the fixings (two M10 x 30 bolts and a nut on the housing's M10 x 25 stud).
                       Its axis is 196 from the crank's (where a 9-tooth pinion meets the 103-tooth
                       ring gear at module 3.5) at STARTER_AXIS's angle; the pinion at rest is just
                       in front of the ring gear. Every size inside is an estimate.
    vacuum pump        ERR3539 on the cam side's rear opening (the block's WINDOW_XS[1]): a cast flange
                       over the opening on four of its six holes (the catalogue lists five bolts: the
                       breather drain hose and pipe, both estimates, run over the two front holes), a body
                       standing out from it, a round cover with ribs and six screws, two hose
                       spigots low on the cover's face and a small nipple on the body; the plunger
                       inside the block reaching to just short of the camshaft's eccentric
                       (tdi300.VACUUM_LOBE_X), its spring; the gasket ERR2027, the harness bracket
                       ERC9404 under the top bolt. Sizes from sellers' photos, all estimates.
"""
import math

from build123d import *  # noqa: F401,F403
from partlib import fasteners, hardware
from partlib.features import coil_spring, cyl_y, cyl_z
import tdi300 as E

ZC = E.CRANK_Z
M5, M8, M10 = hardware.metric("M5"), hardware.metric("M8"), hardware.metric("M10")
THREAD_DRAW = 0.1
TOUCH = 0.02

# ----------------------------- flywheel housing ERR4723 -----------------------------
FH_FACE = E.BLOCK_REAR_X - TOUCH    # its front face, on the block's rear face
FH_WALL = 12.0                      # [E] the front wall
FH_BACK = FH_FACE - FH_WALL         # back face of the front wall (inside the bell)
FH_RIM = (-318.0, 10.0, 209.0)      # [P+E] the rim the gearbox bolts to: its rear face (about level with the flywheel's clutch face, -313), thickness, radius
FH_BELL = (192.0, 200.0)            # [E] the bell: inside radius (8 outside the ring gear's teeth), outside radius
FH_FRONT_R = 204.0                  # [E] the front wall's radius
FH_OPENING = (116.0, -66.0)         # [P+E] the D-shaped opening in the front wall: radius of its top, its flat bottom (the rear oil seal housing reaches 110 from the crank)
FH_RIBS = (-160.0, -135.0, -110.0, -70.0, -45.0, -20.0)   # [P] ribs along the outside of the bell, round its bottom: directions (0 = manifold side, 90 = up)
FH_STUDS = ((0.0, 55.0, 100.0, 140.0, 180.0, 220.0, 255.0, 290.0, 325.0), 214.0, 9.5)   # [C+E] the gearbox studs TE110061L (nine): directions, radius, their bosses on the rim
FH_STUD = (30.0, 7.0)               # [C+E] M10 x 30: length, how far into the rim
FH_WADING = (-292.0, 13.0, "M12", 16)   # [E] wading plug UYP500090 at the bell's bottom: X, its boss's radius, thread, length
FH_CAM = ((-94.9, 179.1), 34.0, 24.0, 5.0)   # [P+E] the lobe on the cam side over the camshaft's rear end: centre (the cam's axis), radius, the pocket in its face (radius, depth)
FH_FRONT_SEAT = E.BLOCK_REAR_X + 14.0   # the block's flange's front face (block REAR_FLANGE_T): seat of the bolts from the front
FH_BRACKETS = (0, 3)                # [E] the two harness brackets ERC9404 (with a washer each) go under these two of the bolts from the front, reaching outward past the flange's edge (where is not known)

# ----------------------------- starter motor NAD500210 -----------------------------
SA_R, SA_DEG = E.STARTER_AXIS
SA = (SA_R * math.cos(math.radians(SA_DEG)), SA_R * math.sin(math.radians(SA_DEG)))   # its axis, (Y, Z above the crank)
ST_SEAT = -256.0                    # [E] the flange's back face, on the housing's pad (the pinion then rests 1.8 in front of the ring gear)
ST_FLANGE = (5.5, 47.0, 12.0)       # [E] the flange: thickness, radius of its middle, radius of the ear round each hole
ST_HOLES = ((126.0, "bolt"), (-54.0, "bolt"), (36.0, "stud"))   # [E] the three fixings round the axis (0 = manifold side, 90 = up): two bolts, the housing's stud
ST_HOLE_R = 55.0                    # [E] their radius (the spigot is 46)
ST_BOSS = (70.0, -300.0, -296.0)    # [E] the housing's boss round the starter: radius, back end, how deep the nose's bore goes
ST_SOL = (75.0, 66.5)               # [E] the solenoid: direction round the motor (0 = manifold side, 90 = up), distance between the axes
ST_TB = ((120.0, 240.0), 45.5)      # [E] the two through bolts: directions from the solenoid's, radius
ST_NOSE = (-263.0, -261.0, 20.0, 46.0)   # [C+E] the nose's end, the spigot's back end, the nose boss's radius, the spigot's (92 across)
ST_PINION = (-277.5, 14.0)          # [E] pinion at rest: its back face, width (the ring gear's 14)
ST_X = (-250.5, -240.0, -226.0, -218.0, -205.0, -110.0, -92.0)   # [E] along the starter: flange front, start of the solenoid's bulge, the wall (back, front), housing / yoke, yoke / end cover, end cover's lugs

# ----------------------------- vacuum pump ERR3539 -----------------------------
VP_WINDOW = (-112.5, 181.5, -132.0)     # the block's rear side opening: X, height above the crank, its machined face's Y (block v14: WINDOW_XS[1], WINDOW_Z, FACE_Y)
VP_COVER_BOLTS = ((-53, 27), (53, 27), (-53, -27), (53, -27), (0, 40), (-10, -40))   # block v14's COVER_BOLTS
VP_USED = (0, 2, 4, 5)                  # [C+E] the holes the pump's bolts use; the bracket goes under the top one (4). The catalogue lists five bolts (FS108207L), but the model's breather drain hose and pipe (both estimates) run down over the two front holes, so only four are drawn
VP_AXIS = (E.VACUUM_LOBE_X, E.CAMSHAFT_Z)   # the plunger's axis: over the camshaft's eccentric
VP_GASKET = 0.6                         # [E] ERR2027
VP_FLANGE = (10.0, 10.0)                # [E] the flange: thickness, radius round each bolt hole (the flange is their hull)
VP_BODY = (27.0, -204.0, 50.0, 6.0)     # [P+E] body: radius, Y of its outer end, radius of the flange the cover sits on, its thickness
VP_COVER = (-232.0, 6, 46.0, 3.0, 45.0)   # [P+E] the cover: Y of its face, ribs on the face (one between each two screws), their outer radius, height, radius of the six screws
VP_SPIGOTS = (((-18.0, -22.0), (18.0, -22.0)), 20.0, 14.0, 30.0)   # [P+E] the two hose spigots on the cover's face: where from the axis (X, Z), outside, barb, length
VP_PLUNGER = (-118.0, 6.0, 10.0)        # [E] the plunger's tip (the eccentric reaches -116.9), radius of its tip, of its rod
VP_BRACKET = (2.0, 20.0, 28.5, 22.0)    # [E] ERC9404 under the top bolt: thickness, width, how far it rises above the bolt, the tab bent out at its top


# ----------------------------- helpers -----------------------------
def zr(v):
    return ZC + v


def one(body, what):
    solids = body.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError(f"'{what}' is not one valid solid ({len(solids)} solids)")
    return solids[0]


def hull(*shapes):
    return make_hull((Sketch() + list(shapes)).edges())


def push(sketch, x0, x1):
    """A sketch drawn as (Y, Z above the crank), pushed along the engine from x0 to x1 (x0 < x1)."""
    return extrude(Plane(origin=(x0, 0, ZC), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=x1 - x0, dir=(1, 0, 0))


def push_y(sketch, y0, y1):
    """A sketch drawn as (X, Z above the crank), pushed across the engine from y0 out to y1 (y1 < y0, toward the cam side)."""
    return extrude(Plane(origin=(0, y0, ZC), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, amount=y0 - y1, dir=(0, -1, 0))


def at(p, d, x0, x1):
    """Cylinder along the engine on the axis through p = (Y, Z above the crank)."""
    return Pos((x0 + x1) / 2, p[0], zr(p[1])) * Rot(0, 90, 0) * Cylinder(d / 2, abs(x1 - x0))


def turned(points, centre):
    """Solid of revolution about the axis along the engine through centre: points are (X, radius)."""
    plane = Plane(origin=(0, centre[0], zr(centre[1])), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return revolve(plane * Polygon(*points, align=None), Axis((0, centre[0], zr(centre[1])), (1, 0, 0)))


def polar(p, r, deg):
    return (p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg)))


# the starter's own frame: X along the engine, local +Y toward the solenoid
LOC = Pos(0, SA[0], zr(SA[1])) * Rot(ST_SOL[0], 0, 0)


def rev(points):
    """In the starter's frame: solid of revolution about its axis, points (X, radius)."""
    return revolve(Plane.XY * Polygon(*points, align=None), Axis.X)


def push_l(sketch, x0, x1):
    """In the starter's frame: a sketch (local Y, local Z) pushed along the axis from x0 to x1."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=x1 - x0, dir=(1, 0, 0))


def lp(deg, r):
    """A point (local Y, local Z) at local direction deg (0 = toward the solenoid), radius r."""
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def sector(r0, r1, a0, a1, n=10):
    outer = [lp(a0 + (a1 - a0) * i / n, r1) for i in range(n + 1)]
    inner = [lp(a1 - (a1 - a0) * i / n, r0) for i in range(n + 1)]
    return Polygon(*(outer + inner), align=None)


def starter_holes_global():
    return [(polar(SA, ST_HOLE_R, g), kind) for g, kind in ST_HOLES]


def flange_sketch_global(grow=0.0):
    _, body_r, ear_r = ST_FLANGE
    return hull(Pos(*SA) * Circle(body_r + grow), *[Pos(*p) * Circle(ear_r + grow) for p, _ in starter_holes_global()])


# ----------------------------- flywheel housing -----------------------------
def housing_parts(parts):
    x0, rim_t, rim_r = FH_RIM
    rim_x1 = x0 + rim_t
    r_in, r_out = FH_BELL
    body = turned([(x0, 0), (x0, rim_r), (rim_x1, rim_r), (rim_x1, r_out), (FH_BACK - 3, r_out), (FH_BACK, FH_FRONT_R),
                   (FH_FACE, FH_FRONT_R), (FH_FACE, 0)], (0, 0))
    boss_r, boss_x0, bore_x0 = ST_BOSS
    body += at(SA, 2 * boss_r, boss_x0, FH_FACE)
    cam, cam_r, pocket_r, pocket_d = FH_CAM
    body += at(cam, 2 * cam_r, FH_BACK, FH_FACE)
    ribs = Sketch() + [Pos(*polar((0, 0), r_out + 3, a)) * Rot(0, 0, a) * Rectangle(10, 7) for a in FH_RIBS]
    body += push(ribs, rim_x1 - TOUCH, FH_BACK)
    angles, stud_r, stud_boss = FH_STUDS
    body += [at(polar((0, 0), stud_r, a), 2 * stud_boss, x0, rim_x1) for a in angles]
    wx, wr, wthread, wlen = FH_WADING
    body += cyl_z(2 * wr, zr(-r_out - 12), zr(-r_in - 2), wx, 0)

    cuts = [turned([(x0 - 5, 0), (x0 - 5, r_in), (FH_BACK, r_in), (FH_BACK, 0)], (0, 0))]   # inside of the bell
    d_r, d_bottom = FH_OPENING
    cuts.append(push(Circle(d_r) + Pos(0, d_bottom / 2) * Rectangle(2 * d_r, -d_bottom), FH_BACK - 1, FH_FACE + 1))
    cuts.append(push(flange_sketch_global(1.0), ST_SEAT, FH_FACE + 1))                       # the starter's flange's pocket
    cuts.append(at(SA, 2 * (ST_NOSE[3] + 0.6), bore_x0, FH_FACE + 1))                        # the starter's nose
    for p, kind in starter_holes_global():
        cuts.append(at(p, M10.d + THREAD_DRAW, ST_SEAT - (28 if kind == "bolt" else 14), ST_SEAT + 1))
    cuts += [at(p, M10.clearance("medium"), FH_BACK - 1, FH_FACE + 1) for p in E.FLYWHEEL_HOUSING_BOLTS]
    cuts += [at(p, M10.d + THREAD_DRAW, FH_BACK - 1, FH_FACE + 1) for p in E.FLYWHEEL_HOUSING_FRONT_BOLTS]
    dowel_od, dowel_id, dowel_l = E.FLYWHEEL_HOUSING_DOWEL
    cuts += [at(E.FLYWHEEL_HOUSING_BOLTS[k], dowel_od + 0.2, FH_FACE - dowel_l / 2 - 0.5, FH_FACE + 1) for k in E.FLYWHEEL_HOUSING_DOWELS]
    cuts += [at(polar((0, 0), stud_r, a), M10.d + THREAD_DRAW, x0 - 1, x0 + FH_STUD[1] + 0.5) for a in angles]
    cuts.append(cyl_z(12.0 + THREAD_DRAW, zr(-r_out - 13), zr(-r_in + 2), wx, 0))
    cuts.append(at(cam, 2 * pocket_r, FH_FACE - pocket_d, FH_FACE + 1))
    for c in cuts:
        body -= c
    parts["flywheel housing"] = one(body, "flywheel housing")

    # six bolts from behind (heads inside the bell, on the front wall's back face): M10 x 30 [C: FS110306, six]
    for i, (y, v) in enumerate(E.FLYWHEEL_HOUSING_BOLTS, 1):
        parts[f"flywheel housing bolt {i}"] = Pos(FH_BACK, y, zr(v)) * Rot(0, -90, 0) * fasteners.hex_flange_bolt("M10", 30, threaded=False)
    # six from the front, through the block's flange into the front wall: M10 x 35 [C: FB110071L, six]
    bt, bw, _, _ = VP_BRACKET
    washer_t = 2.2
    for i, (y, v) in enumerate(E.FLYWHEEL_HOUSING_FRONT_BOLTS):
        seat = FH_FRONT_SEAT
        if i in FH_BRACKETS:
            n = FH_BRACKETS.index(i) + 1
            s = 1.0 if y > 0 else -1.0                                                                 # outward, past the flange's edge
            strip = hull(Pos(y, v) * Circle(11.0), Pos(y + s * 36, v) * Rectangle(12, bw)) - Pos(y, v) * Circle(M10.clearance("medium") / 2)
            bracket = push(strip, seat + TOUCH, seat + bt)
            bracket += Pos(seat + 11 + TOUCH, y + s * (42 - bt / 2), zr(v)) * Box(22, bt, bw)          # the tab bent forward at its end
            bracket -= Pos(seat + 14, y + s * (42 - bt / 2), zr(v)) * Box(8, bt + 2, 5)                 # slot for a cable tie
            parts[f"flywheel housing harness bracket {n}"] = one(bracket, "harness bracket")
            parts[f"flywheel housing bracket washer {n}"] = Pos(seat + bt + TOUCH, y, zr(v)) * Rot(0, 90, 0) * fasteners.plain_washer("M10")
            seat += bt + washer_t + 2 * TOUCH
        parts[f"flywheel housing front bolt {i + 1}"] = Pos(seat, y, zr(v)) * Rot(0, 90, 0) * fasteners.hex_flange_bolt("M10", 35, threaded=False)
    # ring dowels FRC2482 (the block's catalogue, two), half in the block, half in the housing
    for n, k in enumerate(E.FLYWHEEL_HOUSING_DOWELS, 1):
        parts[f"flywheel housing dowel {n}"] = turned([(FH_FACE - dowel_l / 2, dowel_id / 2), (FH_FACE - dowel_l / 2, dowel_od / 2),
                                                       (FH_FACE + dowel_l / 2, dowel_od / 2), (FH_FACE + dowel_l / 2, dowel_id / 2)], E.FLYWHEEL_HOUSING_BOLTS[k])
    # the gearbox studs, chamfered at both ends
    length, into = FH_STUD
    for n, a in enumerate(angles, 1):
        p = polar((0, 0), stud_r, a)
        a0, a1 = x0 + into, x0 + into - length
        parts[f"flywheel housing stud {n}"] = turned([(a1, 0), (a1, 4.2), (a1 + 0.8, 5.0), (a0 - 0.8, 5.0), (a0, 4.2), (a0, 0)], p)
    # wading plug, its head under the boss
    parts["flywheel housing wading plug"] = Pos(wx, 0, zr(-r_out - 12)) * Rot(180, 0, 0) * fasteners.hex_bolt(wthread, wlen, threaded=False)


# ----------------------------- starter motor -----------------------------
def starter_parts(parts):
    fl_t, body_r, ear_r = ST_FLANGE
    nose_end, spigot_x0, nose_r, spigot_r = ST_NOSE
    fl_front, bulge_x0, wall0, wall1, yoke0, yoke1, lug1 = ST_X
    sol_dir, sol_off = ST_SOL
    sol = (sol_off, 0.0)                                   # the solenoid's axis in the starter's frame
    holes_l = [(lp(g - sol_dir, ST_HOLE_R), kind) for g, kind in ST_HOLES]
    tb_dirs, tb_r = ST_TB
    tbs = [lp(a, tb_r) for a in tb_dirs]
    p = {}

    # drive end housing: nose, spigot, flange, the lever's chamber with the solenoid's bulge, the wall, the gear chamber
    seat = ST_SEAT + TOUCH
    h = rev([(nose_end, 0), (nose_end, nose_r), (spigot_x0, nose_r), (spigot_x0, spigot_r), (seat, spigot_r), (seat, 42.0),
             (yoke0, 42.0), (yoke0, 0)])
    h += push_l(hull(Circle(body_r), *[Pos(*q) * Circle(ear_r) for q, _ in holes_l]), seat, fl_front)
    h += push_l(hull(Circle(42.0), Pos(*sol) * Circle(22.0)), bulge_x0, wall1 - 4)
    h += [push_l(Pos(*q) * Circle(6.5), wall1 + 2, yoke0) for q in tbs]
    h -= rev([(nose_end - 1, 0), (nose_end - 1, 13.0), (fl_front, 13.0), (fl_front, 0)])                 # the nose's bore (front bush, drive sleeve)
    h -= push_l(Circle(38.0), fl_front, wall0)                                                            # the lever's chamber
    h -= push_l(hull(Circle(38.0), Pos(*sol) * Circle(18.0)), bulge_x0 + 2, wall0)
    h -= rev([(wall0 - 1, 0), (wall0 - 1, 10.0), (wall1 + 1, 10.0), (wall1 + 1, 0)])                      # bush seat in the wall
    h -= push_l(Circle(38.0), wall1, yoke0 + 1)                                                           # the gear chamber
    h -= push_l(Pos(*sol) * Circle(12.0), wall0 - 1, wall1 - 3)                                          # the plunger's way through to the lever
    h -= [push_l(Pos(*q) * Circle(M10.clearance("medium") / 2), ST_SEAT - 1, fl_front + 1) for q, _ in holes_l]
    h -= [push_l(Pos(*q) * Circle(M5.d / 2 + 0.05), wall1 + 5.5, yoke0 + 1) for q in tbs]
    p["starter motor drive end housing"] = one(h, "drive end housing")

    # drive STC1244: pinion, sleeve through the nose, roller clutch, the collar the lever's fork sits behind
    pin_x0, pin_w = ST_PINION
    drive = Pos(pin_x0 + pin_w / 2, 0, 0) * Rot(0, 90, 0) * fasteners.spur_gear(3.5, 9, pin_w, bore=14.6)
    drive += rev([(pin_x0 + pin_w - 0.1, 7.3), (pin_x0 + pin_w - 0.1, 9.5), (-246.0, 9.5), (-246.0, 30.0), (-234.0, 30.0), (-234.0, 22.0),
                  (-230.0, 22.0), (-230.0, 7.3)])
    p["starter motor drive"] = one(drive, "drive")
    p["starter motor front bush"] = rev([(nose_end + 0.5, 9.6), (nose_end + 0.5, 12.95), (ST_SEAT - 0.5, 12.95), (ST_SEAT - 0.5, 9.6)])
    # output shaft with the planet carrier and its three pins
    shaft = rev([(pin_x0 + 1.0, 0), (pin_x0 + 1.0, 7.0), (wall1 + 0.1, 7.0), (wall1 + 0.1, 28.0), (wall1 + 4.0, 28.0), (wall1 + 4.0, 0)])
    shaft += [push_l(Pos(*lp(a, 17.0)) * Circle(3.5), wall1 + 3.9, wall1 + 16.0) for a in (30.0, 150.0, 270.0)]
    p["starter motor output shaft"] = one(shaft, "output shaft")
    p["starter motor bush 1"] = rev([(wall0 + 0.5, 7.05), (wall0 + 0.5, 9.95), (wall1 - 0.5, 9.95), (wall1 - 0.5, 7.05)])
    for n, a in enumerate((30.0, 150.0, 270.0), 1):
        q = lp(a, 17.0)
        p[f"starter motor planet {n}"] = Pos(wall1 + 4.2 + 5.5, *q) * Rot(0, 90, 0) * fasteners.spur_gear(1.0, 19, 11.0, bore=7.2)
    p["starter motor gear ring"] = rev([(wall1 + 4.05, 28.0), (wall1 + 4.05, 34.0), (wall1 + 21.0, 34.0), (wall1 + 21.0, 9.05),
                                         (wall1 + 16.5, 9.05), (wall1 + 16.5, 28.0)])
    p["starter motor bush 2"] = rev([(wall1 + 16.7, 6.05), (wall1 + 16.7, 9.0), (wall1 + 20.8, 9.0), (wall1 + 20.8, 6.05)])

    # yoke, magnets, armature, commutator
    p["starter motor yoke"] = rev([(yoke0 + TOUCH, 37.0), (yoke0 + TOUCH, 40.5), (yoke1, 40.5), (yoke1, 37.0)])
    for n in range(6):
        p[f"starter motor magnet {n + 1}"] = push_l(sector(31.5, 36.9, n * 60 + 7.5, n * 60 + 52.5), -196.0, -122.0)
    p["starter motor armature"] = rev([(wall1 + 4.2, 0), (wall1 + 4.2, 6.0), (-193.0, 6.0), (-193.0, 30.5), (-125.0, 30.5), (-125.0, 6.0),
                                       (-79.5, 6.0), (-79.5, 0)])
    p["starter motor commutator"] = rev([(-120.0, 6.05), (-120.0, 17.0), (-97.0, 17.0), (-97.0, 6.05)])

    # brush box STC1246 (a plate round the commutator's end), its four guides STC1247, brushes and springs STC1254
    p["starter motor brush box"] = rev([(-99.0, 20.0), (-99.0, 36.0), (-96.0, 36.0), (-96.0, 20.0)])
    for n, a in enumerate((45.0, 135.0, 225.0, 315.0), 1):
        turn = Rot(a, 0, 0)
        guide = Pos(-107.5 - TOUCH / 2, 24.75, 0) * Box(16.98, 12.5, 11.0) - Pos(-108.0, 24.25, 0) * Box(14.0, 11.6, 9.0)
        p[f"starter motor brush guide {n}"] = one(turn * guide, "brush guide")
        p[f"starter motor brush {n}"] = turn * (Pos(-108.0, 21.55, 0) * Box(12.0, 8.9, 8.0))
        p[f"starter motor brush spring {n}"] = turn * (Pos(-108.0, 26.35, 0) * Rot(-90, 0, 0) * coil_spring(7.0, 0.9, 3.4, 3))

    # end cover and its bush STC1251
    cover = rev([(yoke1 + TOUCH, 0), (yoke1 + TOUCH, 40.5), (lug1, 40.5), (-84.0, 26.0), (-82.0, 12.0), (-76.0, 12.0), (-76.0, 0)])
    cover += [push_l(Pos(*q) * Circle(6.5), yoke1 + TOUCH, lug1) for q in tbs]
    cover -= rev([(yoke1 - 1, 0), (yoke1 - 1, 37.0), (-93.0, 37.0), (-86.0, 24.0), (-86.0, 9.0), (-78.0, 9.0), (-78.0, 0)])
    cover -= [push_l(Pos(*q) * Circle(2.8), yoke1 - 1, lug1 + 1) for q in tbs]
    p["starter motor end cover"] = one(cover, "end cover")
    p["starter motor rear bush"] = rev([(-85.5, 6.05), (-85.5, 8.95), (-78.5, 8.95), (-78.5, 6.05)])
    for n, q in enumerate(tbs, 1):
        p[f"starter motor through bolt {n}"] = Pos(lug1, *q) * Rot(0, 90, 0) * fasteners.hex_bolt("M5", 120, threaded=False)

    # solenoid STC3715 with its plunger, the engagement lever, terminals and the link to the motor
    sol_body = rev([(wall1 - 4 + TOUCH, 8.3), (wall1 - 4 + TOUCH, 24.0), (-140.0, 24.0), (-140.0, 22.0), (-128.0, 22.0), (-128.0, 0),
                    (-180.0, 0), (-180.0, 8.3)])
    p["starter motor solenoid"] = Pos(0, *sol) * sol_body
    p["starter motor solenoid plunger"] = Pos(0, *sol) * rev([(wall0 - 0.3, 0), (wall0 - 0.3, 8.0), (-181.0, 8.0), (-181.0, 0)])
    lever = push_l(hull(Circle(26.0), Pos(*sol) * Circle(10.0)) - Circle(10.0), wall0 - 3.5, wall0 - 0.5)
    p["starter motor engagement lever"] = one(lever, "lever")
    bat, mot = (sol[0] + 10.0, 0.0), (sol[0] - 10.0, 0.0)
    p["starter motor battery terminal"] = one(Pos(0, *bat) * rev([(-128.0 + TOUCH, 0), (-128.0 + TOUCH, 6.5), (-124.0, 6.5), (-124.0, 4.0),
                                                                    (-112.0, 4.0), (-112.0, 0)]), "battery terminal")
    p["starter motor battery terminal nut"] = Pos(-122.0, *bat) * Rot(0, 90, 0) * fasteners.hex_nut("M8")
    p["starter motor motor terminal"] = one(Pos(0, *mot) * rev([(-128.0 + TOUCH, 0), (-128.0 + TOUCH, 5.0), (-125.0, 5.0), (-125.0, 2.5),
                                                                  (-117.0, 2.5), (-117.0, 0)]), "motor terminal")
    link = push_l(hull(Pos(*mot) * Circle(5.0), Pos(41.2 + 6, 0) * Rectangle(12, 10)) - Pos(*mot) * Circle(2.6), -125.0 + TOUCH, -123.0)
    p["starter motor link"] = one(link, "link")

    for name, shape in p.items():
        parts[name] = LOC * shape

    # fixings, in the engine's frame: two M10 x 30 (FS110306), the housing's M10 x 25 stud (TE110051L) and its nut (FN110046)
    n = 0
    for q, kind in starter_holes_global():
        if kind == "bolt":
            n += 1
            parts[f"starter motor bolt {n}"] = Pos(fl_front, q[0], zr(q[1])) * Rot(0, 90, 0) * fasteners.hex_flange_bolt("M10", 30, threaded=False)
        else:
            parts["flywheel housing starter stud"] = turned([(ST_SEAT - 11, 0), (ST_SEAT - 11, 4.2), (ST_SEAT - 10.2, 5.0), (ST_SEAT + 13.2, 5.0),
                                                  (ST_SEAT + 14, 4.2), (ST_SEAT + 14, 0)], q)
            parts["starter motor nut"] = Pos(fl_front + TOUCH, q[0], zr(q[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M10")


# ----------------------------- vacuum pump -----------------------------
def vacuum_parts(parts):
    wx, wz, face = VP_WINDOW
    ax, az = VP_AXIS
    holes = [(wx + bx, wz + bz) for bx, bz in VP_COVER_BOLTS]
    used = [holes[k] for k in VP_USED]
    y_g = face - VP_GASKET                          # gasket's outer face
    fl_t, ear = VP_FLANGE
    y_f = y_g - fl_t                                # the flange's outer face
    body_r, y_body, ring_r, ring_t = VP_BODY
    y_face, ribs, rib_r, rib_h, screw_r = VP_COVER

    outline = hull(Pos(wx, wz) * RectangleRounded(96.0, 76.0, 12.0), *[Pos(*q) * Circle(ear) for q in used])   # covers the opening, ears round the bolts
    gasket = push_y(outline - Pos(wx, wz) * RectangleRounded(84.0, 64.0, 10.0) - [Pos(*q) * Circle(M8.clearance("coarse") / 2) for q in used],
                    face - TOUCH, y_g + TOUCH)
    parts["vacuum pump gasket"] = one(gasket, "vacuum pump gasket")

    pump = push_y(outline, y_g, y_f)
    pump += cyl_y(2 * body_r, y_body, y_f + 1, ax, zr(az))
    pump += cyl_y(2 * ring_r, y_body, y_body + ring_t, ax, zr(az))
    pump += cyl_z(9.0, zr(az) + body_r - 3, zr(az) + body_r + 14, ax - 12, -170.0)                     # the small nipple on top of the body
    pump += cyl_z(11.0, zr(az) + body_r + 9, zr(az) + body_r + 11, ax - 12, -170.0)                     # the nipple's barb
    pump -= cyl_z(4.0, zr(az) + body_r - 8, zr(az) + body_r + 15, ax - 12, -170.0)
    pump -= cyl_y(2 * (VP_PLUNGER[2] + 1), y_g + 1, -150.0, ax, zr(az))                                # the plunger's guide
    pump -= cyl_y(36.0, -150.0, y_body + 0.01, ax, zr(az))                                              # the spring's chamber
    pump -= [cyl_y(M8.clearance("medium"), y_g + 1, y_f - 1, q[0], zr(q[1])) for q in used]
    pump -= [cyl_y(M5.d + THREAD_DRAW, y_body - 1, y_body + 5, ax + screw_r * math.cos(math.radians(a)), zr(az + screw_r * math.sin(math.radians(a))))
             for a in range(0, 360, 60)]
    parts["vacuum pump"] = one(pump, "vacuum pump")

    cover = cyl_y(2 * ring_r, y_face, y_body - TOUCH, ax, zr(az))
    cover += cyl_y(28.0, y_face - rib_h - 1, y_face + 1, ax, zr(az))                                     # the boss in its middle
    for i in range(ribs):
        a = 360.0 / ribs * (i + 0.5)
        cover += Pos(ax, y_face - rib_h / 2 + 0.5, zr(az)) * Rot(0, -a, 0) * Pos((rib_r + 11) / 2, 0, 0) * Box(rib_r - 11, rib_h + 1, 5.0)
    (sp, sod, sbarb, slen) = VP_SPIGOTS
    for dx, dz in sp:
        cover += cyl_y(sod, y_face - 10, y_face + 1, ax + dx, zr(az + dz))
        cover += cyl_y(sbarb, y_face - slen, y_face - 9, ax + dx, zr(az + dz))
        cover += cyl_y(sbarb + 3, y_face - slen + 4, y_face - slen + 7, ax + dx, zr(az + dz))
        cover -= cyl_y(sbarb - 6, y_face - slen - 1, y_face + 6, ax + dx, zr(az + dz))
    cover -= [cyl_y(M5.clearance("medium"), y_face - 1, y_body + 1, ax + screw_r * math.cos(math.radians(a)), zr(az + screw_r * math.sin(math.radians(a))))
              for a in range(0, 360, 60)]
    parts["vacuum pump cover"] = one(cover, "vacuum pump cover")
    for n, a in enumerate(range(0, 360, 60), 1):
        x, z = ax + screw_r * math.cos(math.radians(a)), az + screw_r * math.sin(math.radians(a))
        parts[f"vacuum pump cover screw {n}"] = Pos(x, y_face, zr(z)) * Rot(90, 0, 0) * fasteners.cheese_head_screw("M5", 30)

    tip, foot_r, rod_r = VP_PLUNGER
    plunger = cyl_y(2 * foot_r, tip - 6, tip, ax, zr(az)) + cyl_y(2 * rod_r, -152.0, tip - 5.9, ax, zr(az))   # a slim tip: the window only just opens into the cam chest
    plunger += cyl_y(32.0, -152.0, -150.1, ax, zr(az))
    parts["vacuum pump plunger"] = one(plunger, "vacuum pump plunger")
    spring_l = (-152.05) - (y_body + 0.06)
    parts["vacuum pump spring"] = Pos(ax, -152.05, zr(az)) * Rot(90, 0, 0) * coil_spring(30.0, 2.5, spring_l, 6)

    bt, bw, rise, tab = VP_BRACKET
    for n, (k, q) in enumerate(zip(VP_USED, used), 1):
        seat = y_f
        if k == 4:
            strip = hull(Pos(*q) * Circle(10.0), Pos(q[0], q[1] + rise) * Rectangle(bw, 3)) - Pos(*q) * Circle(M8.clearance("medium") / 2)
            bracket = push_y(strip, y_f - TOUCH, y_f - bt)
            bracket += Pos(q[0], y_f - bt / 2 - tab / 2 + bt / 2, zr(q[1] + rise + 1.5 - bt / 2)) * Box(bw, tab, bt)
            bracket -= Pos(q[0], y_f - tab + 6, zr(q[1] + rise)) * Box(8, 5, 10)
            parts["vacuum pump harness bracket"] = one(bracket, "vacuum pump harness bracket")
            seat = y_f - bt - TOUCH
        parts[f"vacuum pump bolt {n}"] = Pos(q[0], seat, zr(q[1])) * Rot(90, 0, 0) * fasteners.hex_flange_bolt("M8", 20, threaded=False)
