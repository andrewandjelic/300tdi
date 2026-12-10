"""300Tdi engine, section 4, version 2: cylinder head, gasket, head bolts, valve guides and seats, injectors, glow plugs, rocker cover.

What changed from v1: the parts the ledger (engine_300tdi/ledger) showed missing or wrong.
    studs     the eleven manifold fixings are seven M10 x 35 studs (exhaust manifold), two M8 x 25
              studs and two holes for M8 x 85 bolts (inlet manifold), as the catalogue lists them;
              v1 drew eleven M8 holes and no studs. Which hole is which is reasoned from where the
              ports lie (tdi300.MANIFOLD_FIXING_KIND). The nine studs are parts now.
    glow      the cable that links the four glow plugs (drawn as one bare lead with four ring
              terminals; its route is a guess) and each terminal's nut, plain washer and
              shakeproof washer (the last drawn as a second plain washer).
    plugs     the 35.2 mm core plug in the rear end face (a seller places it there; where on
              that face is a guess).
    pins      a roll pin under the heel of each injector clamp.
    dowels    seats in the bottom face, and larger holes in the gasket, for the two ring dowels
              that block v8 carries (which two bolts they sit round is a choice).
Still missing, because nothing shows where they go: three more M10 x 35 studs (the catalogue
lists ten in the head), the plug ETC5577 with its washer. Not drawn on purpose: the plastic top
cover ERR4632 (fitted to some engines only).

    python "engine_300tdi/04 head/v2/head.py"

Everything is in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up. Heights in the parameter block are above the
head's bottom face. The generator ends by checking the parts against each other, against block v6,
the crank train and valve gear v2.

Where the numbers come from ([M] manual, [C] catalogue, [G] head gasket photo, [P] scaled from
photos, [E] estimate; the picks are in photo_trace.py in the v1 folder, shared ones in tdi300.py):
    bottom face   two square-on photos (LandyZone 285234 attachment 73320, and a seller's photo of a
                  new head): valve pockets, injector and glow plug holes, pushrod holes, the cam-side
                  edge with its four bolt lugs
    from above    a seller's photo of a bare head straight down: the rocker chamber, the pads the
                  pedestals stand on, the joint face with a scallop at each injector, the pushrod
                  holes in the chamber floor, the valve guides
    manifold side the manifold gasket (ports and eleven studs) and a seller's photo of that side
                  (heights of the ports, the bolt shelf)
    cam side      a seller's photo from above that side: injector bores in the scallops, glow plug
                  holes beside the lower head bolts
    catalogue     glow plug (Beru GV783: M10 x 1, 125 long, 26 seat to tip, 10 mm hex), injector
                  washer 16 x 7, head bolt sizes
    rocker cover  sellers' photos from above: outline, three fixings over pedestals 1, 3 and 5, oil
                  filler at the front on the manifold side
Still estimates: every wall thickness and the whole water jacket (drawn so the head weighs about
what a real one does), the shape of the ports inside, guide and seat insert sizes, the injector's
shape above the head and its clamp, the slope of the face each injector sits on, the height of the
rocker cover and what its three bolts screw into (they are drawn stopping short), the ends of the
head (thermostat housing face and rear plate are left for the cooling section), head dowels.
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
VALVE_GEAR = ENGINE / "03 valve gear" / "v4"

# ----------------------------- PARAMETERS (mm) -----------------------------
# outside of the casting
FACE_TOP = 84.0             # [P] top of the manifold face
CAM_WALL_Y = -92.0          # [P] cam-side edge of the bottom face between the bolt lugs, +/- 4
CAM_WALL_H = 56.0           # [E] that wall is upright to here, then slopes in to the rocker chamber
CAM_SLOPE_TOP = 74.0        # [E] where the slope meets the chamber's outer wall
LUG = (-118.0, 38.0, 30.0)  # [P] the four lugs for the lower head bolts: how far out, half width at the root, half width at the tip
# rocker chamber, as (Y of the manifold-side wall, Y of the cam-side wall, half width of each scallop, Y of its apex, radius round the manifold-side bolts)
CHAMBER_X = (-232.5, 231.5)  # [P] inside length of the rocker chamber
RAIL_X = (-240.5, 236.0)    # [P] outside length of its joint face
CAVITY = (33.5, -66.9, 19.0, -26.9, 22.0)     # [P] the chamber itself (the inside edge of the joint face)
RAIL = (42.7, -74.3, 12.35, -37.3, 15.0)      # [P] the outside edge of the joint face
PAD = (26.0, -8.0)          # [P] pedestal pads: width along the engine, and where they start (they run out to the cam-side wall)
JOINT_T = 2.0               # [E] rocker cover gasket, as fitted
# ports and valves
THROAT_UNDER = 2.9          # [E] port throat radius, less than the valve head by this much
THROAT_TOP = 8.0            # [E] the throat reaches this far above the port centre
POCKET = (5.0, 8.0)         # [E] seat insert: how much bigger than the valve head, and its depth
GUIDE = (14.0, 42.0, 6.0)   # [E] valve guide: diameter, height of its bottom end, how far it stands above the spring face
SLOT = (-76.2, 10.0, 15.0, 12.0)   # [P] slots in the face between each pair of pushrod holes: Y, along, across, depth [E]
PUSHROD_HOLE = 13.5         # [P] pushrod holes through the head
# water jacket [E]
JACKET_H = (14.0, 58.0)     # floor and roof
JACKET_Y = (-36.0, 66.0)    # cam side and manifold side
JACKET_X = (-232.0, 224.0)
JACKET_WALL = 4.5           # wall left round ports, bores and bolts inside the jacket
WATER_SLOTS = ((188.0, 59.0), (30.0, 59.0), (-30.0, 59.0), (-188.0, 59.0))   # [G] slots in the face, manifold side: 17 x 10
WATER_HOLES = ((112.0, -27.0), (0.0, -27.0), (-112.0, -27.0))                # [G] holes between the bores, cam side
CAM_SIDE_PLUG = (0.0, 28.0, 25.0)   # [P] core plug low in the middle of the cam side: X, height, diameter
# injectors
INJ_SEAT = 21.5             # [E] where the sealing washer sits, up the injector line from the head face
INJ_FACE = 88.0             # [P] where the injector bore comes out, up that line (about 80 mm above the head face)
INJ_BORE = 21.4             # [P] injector bore
INJ_BODY = 21.0             # [P] injector body
NOZZLE = (7.0, 2.5)         # [C] nozzle diameter (the washer is 16 x 7); how far it stands out of the head face [E]
WASHER = (16.0, 7.1, 1.5)   # [C] sealing washer ERR4621: outside, inside; thickness [E]
INJ_TOP = (92.0, 100.0, 112.0, 118.0)   # [E] up the line: shoulder the clamp presses on, top of the clamp's neck, top of the body, top of the cap
CLAMP = (22.0, 8.0, 19.0, 28.0)         # [E] injector clamp: width, thickness, stud distance from the injector, length
CLAMP_STUD = hardware.metric("M8")       # [E] clamp stud and nut (manual: 25 Nm)
# glow plugs [C] Beru GV783, shape of the body [E]
GLOW_ENTRY = (24.0, -100.0, 48.0)   # [P] where each glow plug bore comes out: along the engine from the bore centre, Y, height
GLOW_TUBE = 5.0             # [E] heater tube diameter
GLOW_BODY = 9.0             # [E] body diameter above the thread
GLOW_STANDOUT = 4.0         # [E] how far the tip stands out of the head face
GLOW_HEX_AT = 100.0         # [E] where the hexagon starts, up the plug from the head face
GLOW_BORE = 10.6            # [E] bore the plug's body goes down (the thread is drawn plain)
# rocker cover
COVER_H = 45.0              # [E] height of the rocker cover above its gasket
COVER_WALL = 3.3            # [E]
COVER_TOP = 4.0             # [E]
FILLER = (168.0, 11.0, 54.0, 40.0, 14.0)   # [P] oil filler: X, Y, neck diameter, bore, neck height
COVER_BOLT = hardware.metric("M6")       # [E] the three cover bolts (ERR4834), over pedestals 1, 3 and 5 [P]
BREATHER = (-30.0, 24.0, 14.0, 18.0)     # [E] stub for the breather on the cam side: X, height above the gasket, diameter, length
# head bolts
SPOT = {"M12": 28.0, "M10": 24.0}        # [E] spot face for each bolt head
# small parts added in v2
MANIFOLD_BOSS = {"M10": 19.0, "M8": 17.0}   # [E] metal left in the water jacket round each manifold stud hole
REAR_PLUG = (10.0, 36.0, 35.2, 9.0)      # core plug 524765 in the rear end face: Y [E], height [E], diameter [S], cup depth [E]
ROLL_PIN = (4.0, 6.0, 5.0)               # [C+E] roll pin ERR3468 under the heel of each injector clamp: diameter, length in the head, length in the clamp
GLOW_NUT = "M4"                          # [C] terminal nut NH104041, washers WA104002 and WE104001
EYELET = (9.0, 4.3, 0.8)                 # [E] ring terminal of the glow plug cable: outside, hole, thickness
CABLE = (4.0, 14.0, 34.0)                # [E] glow plug cable AMR2425: diameter, how far its run lies off the terminals, how far it runs on past plug 1 toward the front
# drawing allowances
RUN = 0.06                  # diametral clearance drawn on running fits
PRESS = 0.2                 # diametral clearance drawn where a part is really pressed in
THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

HF = E.z(E.HEAD_FACE_H)
DECK = E.z(E.DECK_H)
X0, X1 = E.HEAD_REAR_X, E.HEAD_FRONT_X
LEAN = math.radians(E.FOLLOWER_LEAN)
INJ = math.radians(E.INJECTOR_LEAN)
FLOOR, SEAT_H, RAIL_H = E.SPRING_FLOOR_H, E.HEAD_BOLT_SEAT_H, E.ROCKER_RAIL_H
ROW_47 = [(x, y) for x, y, *_ in E.HEAD_BOLTS if abs(y - 47.0) < 1]
AL = 2.70


def zh(h):
    return HF + h


def _valid(body, what):
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError(f"step '{what}' left the part invalid ({len(body.solids())} solids)")


def join(body, pieces, what):
    before = body.volume
    for p in pieces if isinstance(pieces, (list, tuple)) else [pieces]:
        body = body + p
    print(f"   add {what:28s} +{(body.volume - before) / 1000:8.1f} cm3")
    _valid(body, what)
    return body


def cut(body, tools, what):
    before = body.volume
    body = body - tools
    removed = before - body.volume
    if removed < 1:
        raise RuntimeError(f"cut '{what}' removed nothing")
    print(f"   cut {what:28s} -{removed / 1000:8.1f} cm3")
    _valid(body, what)
    return body


def t3(v):
    return (v.X, v.Y, v.Z)


def rod(p0, p1, d):
    """Cylinder of diameter d from point p0 to point p1 (tuples or Vectors)."""
    a, b = Vector(*t3(p0)) if isinstance(p0, Vector) else Vector(*p0), Vector(*t3(p1)) if isinstance(p1, Vector) else Vector(*p1)
    v = b - a
    return Solid.make_cylinder(d / 2, v.length, Plane(origin=t3(a), z_dir=t3(v.normalized())))


def on_face(sketch, x0, length):
    """Push a sketch drawn as (engine Y, engine Z) along +X from x0."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=length, dir=(1, 0, 0))


def slab(sketch, h0, h1):
    """Push a sketch drawn as (engine X, engine Y) up from height h0 to h1 above the head face."""
    return extrude(Pos(0, 0, zh(h0)) * sketch, amount=h1 - h0, dir=(0, 0, 1))      # dir given: a clockwise outline would otherwise go down


def plan(xs, spec):
    """The rocker chamber's outline seen from above: a rectangle with a scallop taken out at each
    injector and a bite out round each head bolt of the manifold-side row."""
    y_man, y_cam, half, apex, bolt_r = spec
    sk = Pos((xs[0] + xs[1]) / 2, (y_man + y_cam) / 2) * Rectangle(xs[1] - xs[0], y_man - y_cam)
    yc = apex - half
    for cx in E.CYL_X:
        sk -= Pos(cx, yc) * Circle(half) + Pos(cx, (yc + y_cam - 6) / 2) * Rectangle(2 * half, yc - y_cam + 6)
    for bx, by in ROW_47:
        sk -= Pos(bx, by) * Circle(bolt_r)
    return sk


def inj_frame(cx):
    """Frame of the injector of the cylinder at X = cx: origin at its nozzle hole in the head face,
    Z up the injector, -Y outward (toward the cam side) and down the face it sits on."""
    return Pos(cx, E.INJECTOR_Y, HF) * Rot(E.INJECTOR_LEAN, 0, 0)


def glow_line(i):
    """(tip hole, unit direction up the glow plug) for cylinder i (0 = front)."""
    dx, dy = E.GLOW_PLUG_HOLE[i]
    cx = E.CYL_X[i]
    side = 1 if dx > 0 else -1
    tip = Vector(cx + dx, dy, HF)
    out = Vector(cx + side * GLOW_ENTRY[0], GLOW_ENTRY[1], zh(GLOW_ENTRY[2]))
    return tip, (out - tip).normalized()


def pushrod_line(h):
    """Y of the pushrod line at height h above the head face."""
    return E.FOLLOWER_Y + (h + E.HEAD_GASKET_T) * math.tan(LEAN)


def port(i, grow=0.0):
    """The passage for valve i (0 = front): an upright throat over the valve and a straight duct out
    to the manifold face. grow makes it bigger all round (used to leave a wall inside the water jacket)."""
    vx, kind = E.VALVES[i]
    r_throat = E.VALVE_HEAD_D[kind] / 2 - THROAT_UNDER + grow
    r_duct = E.PORT_D[kind] / 2 + grow
    throat = cyl_z(2 * r_throat, zh(1.0 - grow), zh(E.PORT_H + THROAT_TOP + grow), vx, E.VALVE_Y)
    duct = rod((E.PORTS_X[i], E.HEAD_MANIFOLD_Y + 1, zh(E.PORT_H)), (vx, E.VALVE_Y - 4.0 - grow, zh(E.PORT_H - 3.0)), 2 * r_duct)
    return [throat, duct]


# ----------------------------------------------------------------------------- the casting
def cylinder_head():
    my = E.HEAD_MANIFOLD_Y
    outline = Polygon((my, zh(0)), (my, zh(FACE_TOP)), (my - 5, zh(SEAT_H)), (RAIL[0], zh(SEAT_H)), (RAIL[0], zh(RAIL_H)),
                      (RAIL[1], zh(RAIL_H)), (RAIL[1], zh(CAM_SLOPE_TOP)), (CAM_WALL_Y, zh(CAM_WALL_H)), (CAM_WALL_Y, zh(0)), align=None)
    body = on_face(outline, X0, X1 - X0)
    lug_y, w0, w1 = LUG
    lugs = [slab(Polygon((bx - w0, CAM_WALL_Y + 2), (bx + w0, CAM_WALL_Y + 2), (bx + w1, lug_y), (bx - w1, lug_y), align=None), 0, E.HEAD_BOLT_SEAT_LOW_H)
            for bx, by, *_ in E.HEAD_BOLTS if by < -90]
    body = join(body, lugs, "lower bolt lugs")

    # ---- water jacket: a box, less a wall round everything that passes through it ----------
    jx, jy, jh = JACKET_X, JACKET_Y, JACKET_H
    jacket = box(jx[0], jx[1], jy[0], jy[1], zh(jh[0]), zh(jh[1]))
    keep = []
    for i in range(8):
        keep += port(i, JACKET_WALL)
        keep.append(cyl_z(GUIDE[0] + 10, zh(jh[0] - 1), zh(jh[1] + 1), E.VALVES[i][0], E.VALVE_Y))
    for x, y, thread, _ in E.HEAD_BOLTS:
        if jy[0] - 15 < y < jy[1] + 15:
            keep.append(cyl_z(hardware.metric(thread).d + 13, zh(jh[0] - 1), zh(jh[1] + 1), x, y))
    for i, cx in enumerate(E.CYL_X):
        keep.append(inj_frame(cx) * cyl_z(INJ_BORE + 2 * JACKET_WALL, -5, 120))
        tip, g = glow_line(i)
        keep.append(rod(tip - g * 5, tip + g * 110, GLOW_BORE + 2 * JACKET_WALL))
    keep += [cyl_y(MANIFOLD_BOSS[kind.split()[0]], my - 24, my + 1, x, zh(h)) for (x, h), kind in zip(E.MANIFOLD_STUDS_V2, E.MANIFOLD_FIXING_KIND)]
    for k in keep:
        jacket -= k
    solids = sorted(jacket.solids(), key=lambda s: -s.volume)
    jacket = [s for s in solids if s.volume > 2000]           # drop crumbs between the walls
    body = cut(body, jacket, "water jacket")

    # ---- rocker chamber ------------------------------------------------------------------------
    cavity = slab(plan(CHAMBER_X, CAVITY), FLOOR, RAIL_H + 2)
    pw, py = PAD
    for px in E.PEDESTAL_X:
        cavity -= box(px - pw / 2, px + pw / 2, CAVITY[1] - 2, py, zh(FLOOR - 1), zh(SEAT_H))
    body = cut(body, cavity, "rocker chamber")
    # outside: a scallop at each injector, down to the sloping face the injector sits on
    _, _, half, apex, _ = RAIL
    scallops = []
    for cx in E.CYL_X:
        notch = slab(Pos(cx, apex - half) * Circle(half) + Pos(cx, (apex - half - 130) / 2) * Rectangle(2 * half, 130 - (half - apex)), 20, RAIL_H + 3)
        scallops.append(notch & (inj_frame(cx) * Pos(0, 0, INJ_FACE + 150) * Box(300, 700, 300)))
    body = cut(body, scallops, "injector scallops")
    body = cut(body, [cyl_z(30, zh(SEAT_H), zh(RAIL_H + 3), bx, by) for bx, by in ROW_47], "room for the upper bolt heads")

    # ---- ports, valve seats and guides ---------------------------------------------------------
    body = cut(body, [p for i in range(8) for p in port(i)], "ports")
    body = cut(body, [cyl_z(E.VALVE_HEAD_D[k] + POCKET[0], zh(-1), zh(POCKET[1]), vx, E.VALVE_Y) for vx, k in E.VALVES], "seat insert pockets")
    body = cut(body, [cyl_z(GUIDE[0], zh(GUIDE[1] - 12), zh(FLOOR + 1), vx, E.VALVE_Y) for vx, _ in E.VALVES], "valve guide bores")

    # ---- pushrod holes and the slots between them ----------------------------------------------
    holes = [rod((fx, pushrod_line(-3), zh(-3)), (fx, pushrod_line(FLOOR + 3), zh(FLOOR + 3)), PUSHROD_HOLE) for fx in E.FOLLOWER_X]
    body = cut(body, holes, "pushrod holes")
    sy, sa, sb, sd = SLOT
    body = cut(body, [box(bx - sa / 2, bx + sa / 2, sy - sb / 2, sy + sb / 2, zh(-1), zh(sd)) for bx, by, *_ in E.HEAD_BOLTS if by < -90], "slots in the face")

    # ---- injectors and glow plugs --------------------------------------------------------------
    inj = []
    for cx in E.CYL_X:
        f = inj_frame(cx)
        inj += [f * cyl_z(INJ_BORE, INJ_SEAT, INJ_FACE + 30), f * cyl_z(NOZZLE[0] + 0.6, -3, INJ_SEAT + 1),
                f * Pos(0, -CLAMP[2], 0) * cyl_z(CLAMP_STUD.d + THREAD_DRAW, INJ_FACE - 14, INJ_FACE + 1),
                f * Pos(0, -(CLAMP[3] - 2.0), 0) * cyl_z(ROLL_PIN[0] + 0.04, INJ_FACE - ROLL_PIN[1] - 0.3, INJ_FACE + 1)]
    body = cut(body, inj, "injector bores")
    glow = []
    seat = E.GLOW_PLUG["seat to tip"] - GLOW_STANDOUT
    for i in range(4):
        tip, g = glow_line(i)
        glow += [rod(tip - g * 8, tip + g * (seat + 0.5), GLOW_TUBE + 0.6),         # started well below the face: the plug leans 60 degrees
                 rod(tip + g * seat, tip + g * 130, GLOW_BORE),
                 rod(tip + g * (GLOW_HEX_AT - 3), tip + g * 135, 16.0)]                     # pocket round the hexagon
    body = cut(body, glow, "glow plug bores")

    # ---- head bolts ------------------------------------------------------------------------------
    bolts = []
    for x, y, thread, _ in E.HEAD_BOLTS:
        seat_h = E.head_bolt_seat(y)
        bolts += [cyl_z(hardware.metric(thread).clearance("medium"), zh(-1), zh(seat_h + 1), x, y),
                  cyl_z(SPOT[thread], zh(seat_h), zh(seat_h + 26), x, y)]
    hd, _, hl = E.HEAD_DOWEL
    bolts += [cyl_z(hd + 0.04, zh(-1), zh(hl / 2 - E.HEAD_GASKET_T + 0.3), E.HEAD_BOLTS[k][0], E.HEAD_BOLTS[k][1]) for k in E.HEAD_DOWEL_BOLTS]   # ring dowel seats
    body = cut(body, bolts, "head bolt holes")

    # ---- water holes in the face, studs, pedestal studs, core plug --------------------------------
    half = (17.0 - 10.0) / 2
    water = [cyl_z(12.0, zh(-1), zh(jh[0] + 2), x, y) for x, y in WATER_HOLES]
    for x, y in WATER_SLOTS:
        water += [box(x - half, x + half, y - 5, y + 5, zh(-1), zh(jh[0] + 2)), cyl_z(10, zh(-1), zh(jh[0] + 2), x - half, y), cyl_z(10, zh(-1), zh(jh[0] + 2), x + half, y)]
    body = cut(body, water, "water holes in the face")
    m8 = hardware.metric("M8").d + THREAD_DRAW
    small = []
    for (x, h), kind in zip(E.MANIFOLD_STUDS_V2, E.MANIFOLD_FIXING_KIND):
        d = hardware.metric(kind.split()[0]).d
        small.append(cyl_y(d + THREAD_DRAW, my - E.MANIFOLD_STUD_IN * d - 3.0, my + 1, x, zh(h)))
    ry, rh, rd, _ = REAR_PLUG
    small.append(cyl_x(rd, X0 - 1, X0 + 14, ry, zh(rh)))
    small += [cyl_z(m8, zh(SEAT_H - 16), zh(SEAT_H + 1), px, E.ROCKER_SHAFT_Y) for px in E.PEDESTAL_X]
    px, ph, pd = CAM_SIDE_PLUG
    small.append(cyl_y(pd, CAM_WALL_Y - 1, CAM_WALL_Y + 12, px, zh(ph)))
    body = cut(body, small, "stud holes and core plug bore")
    return body


# ----------------------------------------------------------------------------- small parts
def gasket():
    x0, x1 = E.HEAD_REAR_X, E.BLOCK_FRONT_X
    body = box(x0, x1, -114.0, E.HEAD_MANIFOLD_Y, DECK + TOUCH, HF - TOUCH)
    z0, z1 = DECK - 1, HF + 1
    holes = [cyl_z(E.BORE + 1.5, z0, z1, cx, 0) for cx in E.CYL_X]
    holes += [cyl_z(hardware.metric(t).d + 2.0, z0, z1, x, y) for x, y, t, _ in E.HEAD_BOLTS]
    holes += [cyl_z(E.HEAD_DOWEL[0] + 0.5, z0, z1, E.HEAD_BOLTS[k][0], E.HEAD_BOLTS[k][1]) for k in E.HEAD_DOWEL_BOLTS]
    holes += [cyl_z(E.FOLLOWER_BORE + 1.5, z0, z1, fx, E.FOLLOWER_Y) for fx in E.FOLLOWER_X]
    holes += [cyl_z(12.5, z0, z1, x, y) for x, y in WATER_HOLES]
    half = 3.5
    for x, y in WATER_SLOTS:
        holes += [box(x - half, x + half, y - 5, y + 5, z0, z1), cyl_z(10, z0, z1, x - half, y), cyl_z(10, z0, z1, x + half, y)]
    body -= holes
    _valid(body, "gasket")
    return body


def seat_insert(kind):
    """Valve seat insert with its bottom at Z = 0 (the head face), axis on Z."""
    r, sd = E.VALVE_HEAD_D[kind] / 2, E.VALVE_STANDDOWN[kind]
    seat_h = 3.0 * math.tan(math.radians(E.VALVE_SEAT_ANGLE[kind]))       # the valve's seat face is 3 mm wide (valve gear SEAT_W)
    z_edge = sd + 1.6                                                      # top of the valve's rim (valve gear MARGIN)
    body = cyl_z(2 * r + POCKET[0] - PRESS, TOUCH, POCKET[1])
    body -= [cyl_z(2 * r + 1.2, -1, z_edge + 0.01), Pos(0, 0, z_edge + seat_h / 2) * Cone(r + 0.05, r - 3.0 + 0.05, seat_h),
             cyl_z(2 * (r - THROAT_UNDER), z_edge + seat_h - 0.01, POCKET[1] + 1)]
    _valid(body, "seat insert")
    return body


def injector():
    """Injector in its own frame (origin at the nozzle hole in the head face, Z up the injector):
    {name: shape}. The clamp reaches outward (-Y) to its stud."""
    nd, out = NOZZLE
    shoulder, neck_top, body_top, cap_top = INJ_TOP
    wo, wi, wt = WASHER
    s1 = INJ_SEAT + wt
    body = cyl_z(nd, -out, s1 + 1) + Pos(0, 0, -out - 1.0) * Cone(1.5, nd / 2, 2.0)
    body += cyl_z(INJ_BODY, s1 + TOUCH, shoulder) + cyl_z(16.0, shoulder - 1, neck_top + 1) + cyl_z(INJ_BODY, neck_top, body_top)
    body += cyl_z(17.0, body_top - 1, cap_top) + cyl_z(12.0, cap_top - 1, cap_top + 12)             # cap and the pipe union on top
    _valid(body, "injector")
    parts = {"injector": body}
    parts["injector washer"] = cyl_z(wo, INJ_SEAT + TOUCH, s1) - cyl_z(wi, INJ_SEAT - 1, s1 + 1)
    cw, ct, cs, cl = CLAMP
    z0 = shoulder + TOUCH
    clamp = box(-cw / 2, cw / 2, -cl, 0.0, z0, z0 + ct - 3 * TOUCH)                                             # a fork: its two prongs end level with the injector's middle
    clamp -= [cyl_z(16.5, z0 - 1, z0 + ct + 1),
              Pos(0, -cs, 0) * cyl_z(CLAMP_STUD.clearance("medium"), z0 - 1, z0 + ct + 1)]
    clamp += box(-cw / 2, cw / 2, -cl, -cl + 4.0, INJ_FACE + TOUCH, z0 + 0.5)                       # heel that stands on the head
    pd, p_in, p_up = ROLL_PIN
    clamp -= Pos(0, -(cl - 2.0), 0) * cyl_z(pd + 0.3, INJ_FACE - 1, INJ_FACE + p_up + 0.5)           # the roll pin in the head comes up into the heel
    _valid(clamp, "injector clamp")
    parts["injector clamp"] = clamp
    parts["injector roll pin"] = Pos(0, -(cl - 2.0), 0) * cyl_z(pd, INJ_FACE - p_in, INJ_FACE + p_up)
    parts["injector clamp stud"] = Pos(0, -cs, 0) * cyl_z(CLAMP_STUD.d, INJ_FACE - 12, z0 + ct + CLAMP_STUD.nut_m + 3)
    parts["injector clamp nut"] = Pos(0, -cs, z0 + ct) * fasteners.hex_nut(CLAMP_STUD.name)
    return parts


def glow_plug():
    """Glow plug along Z, the head face at Z = 0 where its tube comes out (the tip is below)."""
    total, to_seat, hexsize = E.GLOW_PLUG["length"], E.GLOW_PLUG["seat to tip"], E.GLOW_PLUG["hex"]
    seat = to_seat - GLOW_STANDOUT
    top = total - GLOW_STANDOUT
    body = cyl_z(GLOW_TUBE, -GLOW_STANDOUT + 0.6, seat + 1) + Pos(0, 0, -GLOW_STANDOUT + 0.3) * Cone(1.6, GLOW_TUBE / 2, 0.6)
    body += Pos(0, 0, seat + 1.0) * Cone(GLOW_TUBE / 2, GLOW_BODY / 2, 2.0) + cyl_z(GLOW_BODY, seat + 2, GLOW_HEX_AT + 1)
    body += cyl_z(10.0, seat + 2, seat + 17)                                   # the M10 x 1 thread, drawn plain
    nut = fasteners.hex_nut("M6")                                              # a 10 mm hexagon, as on the plug
    if abs(hardware.metric("M6").hex_af - hexsize) > 0.01:
        raise RuntimeError("the glow plug's hexagon is no longer the M6 nut's size")
    body += Pos(0, 0, GLOW_HEX_AT) * nut + cyl_z(GLOW_BODY - 1.5, GLOW_HEX_AT - 1, top - 9) + cyl_z(4.0, top - 10, top)
    _valid(body, "glow plug")
    return body


def glow_plug_wiring():
    """The cable that links the four glow plugs, and each terminal's nut and two washers: {name: shape}.
    Each plug's terminal pin carries, from its shoulder outward: the cable's ring terminal, a plain
    washer, a shakeproof washer (drawn plain) and the nut. The cable itself runs along the engine
    a little above the row of terminals."""
    parts = {}
    cd, off, tail = CABLE
    eo, ei, et = EYELET
    s0 = E.GLOW_PLUG["length"] - GLOW_STANDOUT - 9.0 + TOUCH          # the shoulder under the terminal pin, up the plug from the head face
    washer, nut = fasteners.plain_washer(GLOW_NUT), fasteners.hex_nut(GLOW_NUT)
    wt = washer.bounding_box().max.Z
    ring = cyl_z(eo, 0, et) - cyl_z(ei, -1, et + 1) + box(ei / 2 + 0.4, off + 0.8, -2.5, 2.5, 0, et)
    cable, ends = None, []
    for i in range(4):
        tip, g = glow_line(i)
        out = Vector(0, 0, 1)
        u = (out - g * g.dot(out)).normalized()                       # square to the plug, pointing up (outward and down would run into the head bolt lugs)
        frame = Plane(origin=t3(tip + g * s0), x_dir=t3(u), z_dir=t3(g)).location
        piece = frame * ring
        cable = piece if cable is None else cable + piece
        ends.append(tip + g * (s0 + et / 2) + u * off)
        s1 = s0 + et + TOUCH
        up = Plane(origin=t3(tip), z_dir=t3(g)).location
        parts[f"glow plug washer {i + 1}"] = up * Pos(0, 0, s1) * washer
        parts[f"glow plug lock washer {i + 1}"] = up * Pos(0, 0, s1 + wt + TOUCH) * washer
        parts[f"glow plug nut {i + 1}"] = up * Pos(0, 0, s1 + 2 * (wt + TOUCH)) * nut
    ym, zm = sum(e.Y for e in ends) / 4, sum(e.Z for e in ends) / 4       # the terminals are within a millimetre of one line along the engine
    if max(math.hypot(e.Y - ym, e.Z - zm) for e in ends) > cd / 2 - 0.5:
        raise RuntimeError("the four glow plug terminals are no longer near one line along the engine")
    xs = [e.X for e in ends]
    cable += cyl_x(cd, min(xs) - 4.0, max(xs) + tail, ym, zm)
    _valid(cable, "glow plug cable")
    parts["glow plug cable"] = cable
    return parts


def rocker_cover():
    """Rocker cover standing on its gasket, with the oil filler neck, three bolt bosses, ribs and a
    breather stub. Returns (cover, gasket)."""
    h0 = RAIL_H + JOINT_T
    inner = (RAIL[0] - COVER_WALL, RAIL[1] + COVER_WALL, RAIL[2] + COVER_WALL, RAIL[3] + COVER_WALL, RAIL[4] + COVER_WALL)
    shell = slab(plan(RAIL_X, RAIL), h0, h0 + COVER_H)
    fx, fy, fd, fbore, fh = FILLER
    body = shell + cyl_z(fd, zh(h0 + COVER_H - 2), zh(h0 + COVER_H + fh), fx, fy)
    body += [cyl_z(16.0, zh(h0 + COVER_H - 1), zh(h0 + COVER_H + 2), px, E.ROCKER_SHAFT_Y) for px in (E.PEDESTAL_X[0], E.PEDESTAL_X[2], E.PEDESTAL_X[4])]
    body += [box(-222, 125, y - 1.2, y + 1.2, zh(h0 + COVER_H - 1), zh(h0 + COVER_H + 1.5)) for y in (30, 20, 0, -10)]      # ribs along the top
    bx, bh, bd, bl = BREATHER
    body += cyl_y(bd, RAIL[1] - bl, RAIL[1] + 2, bx, zh(h0 + bh))
    _valid(body, "rocker cover outside")
    hollow = slab(plan((CHAMBER_X[0], CHAMBER_X[1]), inner), h0 - 1, h0 + COVER_H - COVER_TOP)
    body = cut(body, [hollow, cyl_z(fbore, zh(h0 + COVER_H - COVER_TOP - 1), zh(h0 + COVER_H + fh + 1), fx, fy),
                      cyl_y(bd - 5, RAIL[1] - bl - 1, RAIL[1] + COVER_WALL + 1, bx, zh(h0 + bh))]
               + [cyl_z(COVER_BOLT.clearance("medium"), zh(h0 + COVER_H - COVER_TOP - 1), zh(h0 + COVER_H + 3), px, E.ROCKER_SHAFT_Y)
                  for px in (E.PEDESTAL_X[0], E.PEDESTAL_X[2], E.PEDESTAL_X[4])], "inside of the rocker cover")
    band = slab(plan(RAIL_X, RAIL) - plan(CHAMBER_X, CAVITY), RAIL_H + TOUCH, h0 - TOUCH)
    _valid(band, "rocker cover gasket")
    return body, band


# ----------------------------------------------------------------------------- assembly
def main(folder):
    parts = {}
    print("cylinder head:")
    parts["cylinder head"] = cylinder_head()
    parts["head gasket"] = gasket()
    n = 0
    for x, y, thread, length in E.HEAD_BOLTS:
        n += 1
        parts[f"head bolt {n}"] = Pos(x, y, zh(E.head_bolt_seat(y))) * fasteners.hex_flange_bolt(thread, length, threaded=False)
    for i, (vx, kind) in enumerate(E.VALVES, 1):
        guide = cyl_z(GUIDE[0] - PRESS, zh(GUIDE[1]), zh(FLOOR + GUIDE[2] - TOUCH), vx, E.VALVE_Y) - cyl_z(E.VALVE_STEM_D[kind] + RUN, zh(GUIDE[1] - 1), zh(FLOOR + GUIDE[2] + 1), vx, E.VALVE_Y)
        parts[f"valve guide {i}"] = guide
        parts[f"{'inlet' if kind == 'in' else 'exhaust'} seat insert {i}"] = Pos(vx, E.VALVE_Y, HF) * seat_insert(kind)
    inj = injector()
    plug = glow_plug()
    for i, cx in enumerate(E.CYL_X):
        for name, shape in inj.items():
            parts[f"{name} {i + 1}"] = inj_frame(cx) * shape
        tip, g = glow_line(i)
        parts[f"glow plug {i + 1}"] = Plane(origin=t3(tip), z_dir=t3(g)).location * plug
    px, ph, pd = CAM_SIDE_PLUG
    parts["head core plug"] = Pos(px, CAM_WALL_Y + 10, zh(ph)) * Rot(90, 0, 0) * features.cup_plug(pd - 0.1, 9.0)
    ry, rh, rd, rdepth = REAR_PLUG
    parts["head rear core plug"] = Pos(X0 + rdepth + 0.5, ry, zh(rh)) * Rot(0, -90, 0) * features.cup_plug(rd - 0.1, rdepth)       # open side to the rear
    n = 0
    for (x, h), kind in zip(E.MANIFOLD_STUDS_V2, E.MANIFOLD_FIXING_KIND):
        if kind.endswith("stud"):
            n += 1
            d = hardware.metric(kind.split()[0]).d
            parts[f"manifold stud {n}"] = cyl_y(d, E.HEAD_MANIFOLD_Y - E.MANIFOLD_STUD_IN * d, E.HEAD_MANIFOLD_Y + E.MANIFOLD_STUD_OUT[kind], x, zh(h))
    parts.update(glow_plug_wiring())
    cover, band = rocker_cover()
    parts["rocker cover"] = cover
    parts["rocker cover gasket"] = band
    top = zh(RAIL_H + JOINT_T + COVER_H + 2)
    fx, fy, fd, fbore, fh = FILLER
    cap = cyl_z(fd + 6, top + fh - 2 + TOUCH, top + fh + 10, fx, fy) + cyl_z(fbore - 1.0, top + fh - 14, top + fh, fx, fy) + box(fx - 20, fx + 20, fy - 5, fy + 5, top + fh + 9, top + fh + 16)
    _valid(cap, "oil filler cap")
    parts["oil filler cap"] = cap
    cbolt = fasteners.hex_bolt(COVER_BOLT.name, 8, threaded=False)
    for k, pxk in enumerate((E.PEDESTAL_X[0], E.PEDESTAL_X[2], E.PEDESTAL_X[4]), 1):
        parts[f"rocker cover bolt {k}"] = Pos(pxk, E.ROCKER_SHAFT_Y, top + 1.5) * cbolt
        parts[f"rocker cover bolt washer {k}"] = cyl_z(14.0, top + TOUCH, top + 1.5, pxk, E.ROCKER_SHAFT_Y) - cyl_z(COVER_BOLT.clearance("close"), top - 1, top + 3, pxk, E.ROCKER_SHAFT_Y)

    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=0.03 if name in ("cylinder head", "rocker cover") else 0.01)

    kg = lambda name, density: parts[name].volume / 1e6 * density
    print(f"\nmass check: bare head {kg('cylinder head', AL):.1f} kg in aluminium (sellers list 13 to 18 kg for a head complete with valves), "
          f"rocker cover {kg('rocker cover', AL):.2f} kg, injector {kg('injector 1', 7.85) * 1000:.0f} g, glow plug {kg('glow plug 1', 7.85) * 1000:.0f} g")
    print(f"head {X1 - X0:.0f} long, {E.HEAD_MANIFOLD_Y - LUG[0]:.0f} wide over the bolt lugs, joint face {RAIL_H:.0f} above the bottom face, "
          f"rocker cover top {RAIL_H + JOINT_T + COVER_H:.0f}")

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"cylinder head": "#b9bcc0", "head gasket": "#3d4246", "head bolt": "#2f3134", "valve guide": "#c8a24a", "inlet seat insert": "#8d9399",
              "exhaust seat insert": "#8d9399", "injector": "#6f757c", "injector washer": "#c8743c", "injector clamp": "#55595e",
              "injector clamp stud": "#c9ccd1", "injector clamp nut": "#c9ccd1", "glow plug": "#c9a44a", "head core plug": "#c9a44a",
              "head rear core plug": "#c9a44a", "manifold stud": "#55595e", "injector roll pin": "#2f3134", "glow plug nut": "#c9ccd1",
              "glow plug washer": "#d5d8dc", "glow plug lock washer": "#8d9399", "glow plug cable": "#1f2123",
              "rocker cover": "#a9adb2", "rocker cover gasket": "#1f2123", "oil filler cap": "#d9b53c", "rocker cover bolt": "#c9ccd1"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "head.fsass").write_text(json.dumps({"name": "300Tdi cylinder head v2", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in (("block v8", BLOCK), ("the crank train", CRANK_TRAIN), ("valve gear v4", VALVE_GEAR)):
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
