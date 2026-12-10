"""300Tdi engine, section 4, version 6: cylinder head, gasket, head bolts, valve guides and seats, injectors, glow plugs, rocker cover.

What changed from v5: each injector is drawn as its parts (he asked for the detail of the injector
diagrams). ERR3339 is listed against Bosch 0 432 193 835, a two-spring nozzle holder opening at
201 to 211 bar. Outside it is the same cylinder as v5 (so the clamp and the pipes still fit);
inside, after Bosch's and VW's sectional drawings of that holder: holder body with its spring
chambers, the offset fuel drilling and the leak-off bore, edge filter in the inlet, nozzle nut,
nozzle body with the pressure chamber, needle, intermediate disc, stop sleeve, the strong lower
spring, guide piece, pressure pin, the weak upper spring and its shim. Every size inside the body
is an estimate (HOLDER in the parameters); no published drawing gives them. The part that was
"injector N" is now "injector body N" plus the parts inside it.

What changed in v5, for the fuel system (section 8; numbers in tdi300.py, section 8): the
injectors are drawn as the real ERR3339 is (a sharp seller's photo): a plain cylinder 17 mm
thick and 181 mm long with a 7 mm nozzle, a nozzle nut with a short hexagon, two flats for the
clamp's fork, a tapped hole for the spill pipe's banjo bolt facing outward, and the pipe thread
on top (v3 and v4 drew a stepped body 21 mm thick with two push-on leak-off pipes; the 300Tdi
has banjo bolts there [C]). The flats are 125 mm up from the tip, and the clamp is a flat plate
[P], so the sloping face each clamp stands on is 30 mm higher than before (118 up the injector
line, was 88) and the scallops in the cam side are that much shallower. The bore is 17.4.

What changed in v4 (still in), for the cooling system (section 7; numbers in tdi300.py, section 7):

the
head's front end has the thermostat housing's face: the water outlet from the jacket, four M8
holes round it (below the rocker chamber's floor, each in a boss inside the jacket), and a
tapped hole for the temperature gauge sender. Where exactly they sit is an estimate.

What changed in v3 (still in):

the shapes, drawn again from photos of the real parts.
    rocker cover  a rounded casting now: rounded corners in plan, a round between the walls and the
                  top, a thin joint flange, fine ribs along the top, the three bolt pads, "TDI"
                  cast in, the oil filler neck with a flared foot, and on the cam side the breather
                  pipe (lobe between cylinders 1 and 2) and a boss (centre lobe). The scallops for
                  the injectors are wider (34 mm, was 25): sellers' photos from above show them
                  about 0.38 of the cylinder spacing (40 mm), but pushrods 2 and 7 leave room for 34.
    injectors     long and slim, as the real Bosch two-stage injector is: 154 mm from nozzle tip to
                  the pipe thread (was 132), a collar, spanner hexagon, the two leak-off pipes and
                  the pipe thread on top. The clamp is a forged plate with round ends.
    head          the joint face follows the rocker cover's rounded outline, the cam-side corners
                  and the four bolt lugs are rounded, the rocker chamber has rounded corners.
    filler cap    round with a scalloped rim.
v2's parts list is unchanged (same part names).

    python "engine_300tdi/04 head/v6/head.py"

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
from partlib import export, fasteners, features, fittings, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

BLOCK = ENGINE / "01 block" / "v11"
CRANK_TRAIN = ENGINE / "02 crank and pistons" / "v4"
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
RAIL = (42.7, -74.3, 14.5, -39.8, 15.0)       # [P] the outside edge of the joint face (scallops: sellers' photos of the rocker cover from above)
JOINT_R = 5.0               # [P] corners of the joint face's outline, on the head and on the cover
CAST_R = 10.0               # [E] round on the cam-side corners of the casting, and at the foot and tip of each bolt lug (8)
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
INJ_SEAT = 22.5             # [E] where the sealing washer sits, up the injector line from the head face: the nozzle (26.5 long) stands 2.5 out of the head face, less the washer
INJ_FACE = E.INJECTOR_CLAMP_FACE   # [P] the sloping face the bore comes out of and the clamp stands on, up that line (v1 to v4: 88)
INJ_BORE = E.INJECTOR_BORE  # [E] injector bore (v1 to v4: 21.4)
INJ_BODY = E.INJECTOR_D     # [P] injector body (v1 to v4: 21)
NOZZLE = (7.0, 2.5)         # [C] nozzle diameter (the washer is 16 x 7); how far it stands out of the head face [E]
WASHER = (16.0, 7.1, 1.5)   # [C] sealing washer ERR4621: outside, inside; thickness [E]
NOZZLE_NUT_AF = 14.5        # [P] hexagon at the bottom of the nozzle nut, across the flats (its corners just inside the body's 17 mm)
# inside the injector (v6): Bosch two-spring nozzle holder, as Bosch 0 432 193 835 [C: listed against ERR3339 as a dual-spring holder,
# opening 201 to 211 bar]. The layout is Bosch's / VW's sectional drawing of that holder; every size inside is an estimate [E],
# set so the parts fit the 17 mm body. Distances are from the nozzle tip, radii from the injector's axis.
HOLDER = {
    "lip": 36.0,                # top of the nozzle nut's solid lip (the nozzle's shoulder sits on it)
    "disc": (50.0, 55.0),       # intermediate disc between nozzle and holder body
    "collar r": 6.8,            # nozzle shoulder and intermediate disc (the nut's bore is 0.05 over)
    "spigot r": 7.0,            # holder body's end inside the nut (its thread drawn plain; the nut's is 0.05 over)
    "nut thread r": 7.05,
    "needle": (2.0, 3.0, (38.0, 41.0)),   # needle: stem radius, guide radius; the pressure chamber round it (from, to)
    "lower chamber": 4.6,       # bore for the stop sleeve, the strong spring and the guide piece
    "upper chamber": 4.1,       # bore for the pressure pin's collar, the weak spring and the shim
    "step": 84.0,               # where the lower chamber ends: the guide piece is pushed up against this step
    "chamber top": 113.0,       # end of the upper chamber; above it a 2 mm leak-off bore up to the banjo hole
    "stop sleeve": 58.5,        # top of the stop sleeve standing on the disc
    "guide": (78.0, 83.96),     # guide piece
    "pin": (86.0, 3.6),         # pressure pin: where its collar starts, the collar's radius
    "springs": ((1.6, 6), (1.2, 8)),   # wire and turns: the strong lower spring, the weak upper one
    "passage": (5.85, 0.65),    # offset fuel drilling: radius from the axis (at 45 degrees, clear of flats and banjo hole), its own radius
    "inlet": (162.0, 158.0),    # inlet bore with the edge filter from the top down to here; where the cross drilling meets the offset one
    "filter bore": 2.3,         # radius of the inlet bore (the edge filter is 0.05 under)
}
CLAMP = (24.0, 8.0, 19.0, 33.0)         # [E] injector clamp: width at the fork, thickness, stud distance from the injector, length
PIN_AT = CLAMP[3] - 5.5                 # [E] the roll pin under the clamp's heel, from the injector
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
COVER_FLANGE = (2.5, 3.5)   # [E] joint flange: how far it stands out of the walls, thickness
COVER_FILLET = 7.0          # [P] round between the walls and the top
RIB = (5.6, 2.4, 1.2, 0.6)  # [P] ribs along the top: pitch, width, height, round on their top edges (a fuller round leaves the mesh open)
BOLT_PAD = (24.0, 1.5)      # [P] pad under each cover bolt: diameter, height above the top
LETTERS = ("TDI", -62.0, -15.0, 30.0, 70.0, 32.0)   # [P] cast-in lettering: text, X, Y, size, and the plain panel round it (along, across)
COVER_WALL = 3.0            # [E] no thicker: pushrods 2 and 7 pass 1 mm inside the wall of a scallop
COVER_TOP = 4.0             # [E]
FILLER = (168.0, 11.0, 54.0, 40.0, 14.0)   # [P] oil filler: X, Y, neck diameter, bore, neck height
COVER_BOLT = hardware.metric("M6")       # [E] the three cover bolts (ERR4834), over pedestals 1, 3 and 5 [P]
BREATHER = (-8.0, -62.0, 14.0, 9.5, 30.0, 40.0)   # [P] breather pipe on the lobe between cylinders 1 and 2: X from the lobe's middle, Y, diameter, bore, length, degrees it leans outward
COVER_BOSS = (-5.0, 26.0, 20.0, 12.0)    # [P] boss on the centre lobe, cam side: X, height above the gasket, diameter, how far it stands out
# head bolts
THERMOSTAT_HOLE = 17.0          # [E] depth of the thermostat housing's four M8 holes (M8 x 25 bolts [C])
SENDER_HOLE = 12.1              # [E] tapped hole for the temperature gauge sender (drawn M12)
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


def smooth(sk, r):
    """Round every corner of a sketch, inside and outside, to radius r (true arcs)."""
    return offset(offset(offset(sk, -r, kind=Kind.ARC), 2 * r, kind=Kind.ARC), -r, kind=Kind.ARC)


def rail_outline():
    """Outside edge of the rocker cover joint, as the cover's flange and the head's joint face have it."""
    return smooth(plan(RAIL_X, RAIL), JOINT_R)


def cavity_outline():
    return smooth(plan(CHAMBER_X, CAVITY), 4.0)


def round_top(body, r):
    """Round the edges round the top face of an upright body; the body as it was if that fails."""
    try:
        out = fillet(body.edges().group_by(Axis.Z)[-1], r)
        if out.is_valid and len(out.solids()) == 1 and out.volume < body.volume:
            return out
    except Exception:           # noqa: BLE001  (the fillet is a finish, not a fit)
        pass
    print(f"   (a {r} mm round on a top edge was left off)")
    return body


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
    corners = [v for v in outline.vertices() if v.X < RAIL[1] + 1 and zh(CAM_WALL_H) - 1 < v.Y < zh(CAM_SLOPE_TOP) + 1]
    if len(corners) != 2:
        raise RuntimeError("the two cam-side corners of the head's outline were not found")
    body = on_face(fillet(corners, CAST_R), X0, X1 - X0)
    lug_y, w0, w1 = LUG
    lugs = Pos((X0 + X1) / 2, CAM_WALL_Y + 15) * Rectangle(X1 - X0, 30)          # a strip inside the wall, so each lug's foot can be rounded into it
    lugs += [Polygon((bx - w1, lug_y), (bx + w1, lug_y), (bx + w0, CAM_WALL_Y + 2), (bx - w0, CAM_WALL_Y + 2), align=None) for bx, by, *_ in E.HEAD_BOLTS if by < -90]   # anticlockwise, or they do not merge with the strip
    if len(lugs.faces()) != 1:
        raise RuntimeError("the bolt lugs did not merge into one outline")
    body = join(body, round_top(slab(smooth(lugs, 8.0), 0, E.HEAD_BOLT_SEAT_LOW_H), 2.5), "lower bolt lugs")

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
    keep += [cyl_x(17.0, X1 - 26, X1 + 1, y, zh(h)) for y, h in E.THERMOSTAT_BOLTS]                # bosses for the thermostat housing's bolts
    for k in keep:
        jacket -= k
    solids = sorted(jacket.solids(), key=lambda s: -s.volume)
    jacket = [s for s in solids if s.volume > 2000]           # drop crumbs between the walls
    body = cut(body, jacket, "water jacket")

    # ---- rocker chamber ------------------------------------------------------------------------
    cavity = slab(cavity_outline(), FLOOR, RAIL_H + 2)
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
    # the joint face follows the cover's rounded outline: all round above the bolt shelf, and down to the slope at the corners of the cam-side lobes
    frame = Pos((X0 + X1) / 2, (RAIL[0] + RAIL[1]) / 2) * Rectangle(X1 - X0 + 4, RAIL[0] - RAIL[1] + 4) - rail_outline()
    lobes = frame & (Pos((RAIL_X[0] + RAIL_X[1]) / 2, RAIL[1] + JOINT_R / 2) * Rectangle(RAIL_X[1] - RAIL_X[0] - 16, JOINT_R + 3))
    body = cut(body, [slab(frame, SEAT_H, RAIL_H + 3), slab(lobes, CAM_SLOPE_TOP, SEAT_H + 1)], "joint face outline")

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
                f * Pos(0, -PIN_AT, 0) * cyl_z(ROLL_PIN[0] + 0.04, INJ_FACE - ROLL_PIN[1] - 0.3, INJ_FACE + 1)]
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
    # ---- front end: the thermostat housing's face ---------------------------------------------------
    ty, th, tw, tht = E.THERMOSTAT_PORT
    outlet = extrude(Plane(origin=(jx[1] - 4.0, ty, zh(th)), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * RectangleRounded(tw, tht, 8.0), amount=X1 - jx[1] + 5.0, dir=(1, 0, 0))
    sy, sh = E.HEAD_SENDER
    body = cut(body, [outlet] + [cyl_x(m8, X1 - THERMOSTAT_HOLE, X1 + 1, y, zh(h)) for y, h in E.THERMOSTAT_BOLTS] + [cyl_x(SENDER_HOLE, jx[1] - 3.0, X1 + 1, sy, zh(sh))],
               "thermostat face: outlet, bolt holes, sender hole")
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
    {name: shape}. The Bosch two-spring nozzle holder, part by part. Outside it is the plain
    cylinder of v5: nozzle, nozzle nut with a short hexagon, the body with two flats for the clamp's
    fork, the tapped hole for the spill pipe's banjo bolt facing outward (-Y), two spanner flats
    and the pipe thread. Inside, from the bottom: nozzle body and needle, intermediate disc, stop
    sleeve, the strong lower spring, the guide piece it pushes up against, the pressure pin that
    carries the weak upper spring's load down through all of them to the needle, the shim over that
    spring, and the edge filter in the inlet. Fuel runs from the inlet down an offset drilling
    through body, disc and nozzle to the pressure chamber round the needle; leak-off from both
    spring chambers runs up a small bore to the banjo hole. The clamp reaches outward (-Y) to its
    stud and on to its heel, which stands on the roll pin's boss."""
    nd, out = NOZZLE
    wo, wi, wt = WASHER
    s1 = INJ_SEAT + wt
    r = INJ_BODY / 2

    def up(from_tip):                                                           # a distance from the nozzle tip, as a height up the injector line
        return from_tip - E.INJECTOR_OUT

    def turned(points, what):
        """A part turned about the injector's axis: points are (radius, distance from the tip)."""
        shape = revolve(Plane.XZ * Polygon(*[(a, up(b)) for a, b in points], align=None), Axis.Z)
        _valid(shape, what)
        return shape

    def bore(rad, t0, t1):
        return cyl_z(2 * rad, up(t0), up(t1))

    if abs(up(E.INJECTOR_NOZZLE_L) - s1) > 0.01 or abs(out - E.INJECTOR_OUT) > 0.01:
        raise RuntimeError("the washer's seat no longer puts the nozzle nut's end where the injector has it")
    hex_top, nut_top, collar_top = E.INJECTOR_NUT                               # these three as distances from the tip
    thread0, td = E.INJECTOR_THREAD
    top = E.INJECTOR_L
    lip, disc0, disc1 = HOLDER["lip"], HOLDER["disc"][0], HOLDER["disc"][1]
    rc, rs, rt = HOLDER["collar r"], HOLDER["spigot r"], HOLDER["nut thread r"]
    ch1, ch2, step, ch_top = HOLDER["lower chamber"], HOLDER["upper chamber"], HOLDER["step"], HOLDER["chamber top"]
    pr, pa = HOLDER["passage"]                                                   # the offset fuel drilling: radius from the axis, its own radius
    px, py = pr * math.cos(math.radians(45)), pr * math.sin(math.radians(45))   # between the clamp flats (+/-X) and the banjo hole (-Y)

    # ---- holder body ------------------------------------------------------------------------------
    body = turned([(0, disc1 + TOUCH), (rs, disc1 + TOUCH), (rs, nut_top + TOUCH), (r - 0.7, nut_top + TOUCH), (r - 0.7, collar_top), (r, collar_top),
                   (r, thread0 - 1.0), (r - 1.0, thread0), (td / 2, thread0), (td / 2, top - 1.0), (td / 2 - 1.0, top), (0, top)], "injector body")
    f0, f1, across = E.INJECTOR_FLAT
    for side in (1, -1):                                                        # the flats the fork sits on, and two spanner flats under the thread
        body -= Pos(side * (across / 2 + 5.0), 0, (up(f0) + up(f1)) / 2) * Box(10.0, 30.0, f1 - f0)
        body -= Pos(side * (across / 2 + 5.5), 0, up(thread0) - 6.0) * Box(10.0, 30.0, 8.0)
    zb = up(E.INJECTOR_BANJO[0])
    body -= Pos(0, -(r - 0.8 + 5.0), zb) * Box(11.0, 10.0, 11.0)                 # spot face for the banjo's washer
    body -= cyl_y(hardware.metric(E.INJECTOR_BANJO[1]).d + THREAD_DRAW, -r - 1, -r + 9.0, 0, zb)
    zc, dc = up(E.INJECTOR_HOLES[0]), E.INJECTOR_HOLES[1]
    body -= [cyl_x(dc, r - 3.0, r + 1.0, 0, zc), cyl_y(dc, r - 3.0, r + 1.0, 0, zc)]   # the two small cross holes
    fin, fout = HOLDER["inlet"]
    body -= [bore(ch1, disc1 - 1, step), bore(ch2, step - 0.1, ch_top), bore(1.0, ch_top - 0.1, E.INJECTOR_BANJO[0]),   # spring chambers, leak-off bore
             bore(HOLDER["filter bore"], fin, top + 1),                                                                     # inlet with the edge filter
             rod((0, 0, up(fin + 0.5)), (px, py, up(fout)), 1.5),                                                           # inlet to the offset drilling
             Pos(px, py, 0) * cyl_z(2 * pa, up(disc1 - 1), up(fout + 0.6))]                                                 # the offset drilling, down to the disc
    _valid(body, "injector body")

    # ---- nozzle nut, nozzle, needle, intermediate disc -------------------------------------------
    s1_tip = E.INJECTOR_NOZZLE_L + TOUCH
    nut = turned([(nd / 2 + 0.1, s1_tip), (r - 2.5, s1_tip), (r - 1.5, s1_tip + 1.0), (r - 1.5, hex_top), (r, hex_top + 1.5),
                  (r, nut_top), (rt, nut_top), (rt, disc1), (rc + 0.05, disc1), (rc + 0.05, lip), (nd / 2 + 0.1, lip)], "nozzle nut")
    hexagon = Pos(0, 0, up(s1_tip)) * fittings.hex_prism(NOZZLE_NUT_AF, hex_top - s1_tip)   # its corners have to pass down the bore
    nut += hexagon - cyl_z(nd + 0.2, up(s1_tip) - 1, up(hex_top) + 1)
    _valid(nut, "nozzle nut")
    sac, guide_r, chamber = HOLDER["needle"]
    nozzle = turned([(0, 0), (1.2, 0), (nd / 2, 2.0), (nd / 2, lip + TOUCH), (rc - 0.5, lip + TOUCH), (rc, lip + 0.5), (rc, disc0 - 0.3), (rc - 0.2, disc0 - TOUCH),
                     (0, disc0 - TOUCH)], "nozzle body")
    c0, c1 = chamber
    nozzle -= [bore(sac + 0.05, 1.0, c0 + 0.5), bore(guide_r + 1.3, c0, c1), bore(guide_r + 0.05, c1 - 0.1, disc0 + 1),
               rod((px, py, up(disc0 + 0.5)), (2.2, 2.2, up(c0 + 1.5)), 1.2)]  # fuel drilling down to the pressure chamber
    _valid(nozzle, "nozzle body")
    needle = turned([(0, 1.05), (0.4, 1.05), (sac, 2.2), (sac, c0 + 0.6), (guide_r, c0 + 2.2), (guide_r, disc0 - 0.5), (1.5, disc0 - 0.05),
                     (1.5, disc0 + 2.98), (0, disc0 + 2.98)], "nozzle needle")   # its point blunted: a cone's apex on the outside leaves the mesh open
    disc = turned([(0, disc0 + TOUCH), (rc - 0.15, disc0 + TOUCH), (rc, disc0 + 0.15), (rc, disc1 - 0.15), (rc - 0.15, disc1 - TOUCH), (0, disc1 - TOUCH)],
                  "intermediate disc")                                         # small chamfers: the fuel hole's edge must not touch them
    disc -= [bore(2.3, disc0 - 1, disc1 + 1), Pos(px, py, 0) * cyl_z(2 * pa, up(disc0 - 1), up(disc1 + 1))]

    # ---- stop sleeve, springs, guide piece, pressure pin, shim, edge filter ----------------------
    s0, s_top = disc1 + TOUCH, HOLDER["stop sleeve"]
    g0, g1 = HOLDER["guide"]
    pin_top, collar = HOLDER["pin"]
    w1, w2 = HOLDER["springs"]
    parts = {"injector body": body, "injector nozzle nut": nut, "injector nozzle": nozzle, "injector needle": needle, "injector intermediate disc": disc}
    parts["injector stop sleeve"] = bore(ch1 - 0.05, s0, s_top) - bore(2.2, s0 - 1, s_top + 1)
    parts["injector lower spring"] = Pos(0, 0, up(s_top + TOUCH)) * features.coil_spring(2 * ch1 - 0.4, w1[0], g0 - s_top - 2 * TOUCH, w1[1])
    parts["injector guide piece"] = bore(ch1 - 0.05, g0, g1) - bore(2.15, g0 - 1, g1 + 1)
    parts["injector pressure pin"] = bore(2.0, disc0 + 3.02, pin_top) + bore(collar, pin_top - 0.01, pin_top + 2.5)
    parts["injector upper spring"] = Pos(0, 0, up(pin_top + 2.5 + TOUCH)) * features.coil_spring(2 * ch2 - 0.4, w2[0], ch_top - 1.0 - pin_top - 2.5 - 2 * TOUCH, w2[1])
    parts["injector shim"] = bore(ch2 - 0.1, ch_top - 1.0, ch_top - TOUCH)
    filt = bore(HOLDER["filter bore"] - 0.05, fin + 1.0, top - 1.0)
    for k in range(4):                                                          # the edge filter's four flats
        a = math.radians(45 + 90 * k)
        filt -= Pos(2.6 * math.cos(a), 2.6 * math.sin(a), up((fin + top) / 2)) * Rot(0, 0, 45 + 90 * k) * Box(1.6, 8.0, top - fin)
    parts["injector edge filter"] = filt
    for name, shape in parts.items():
        _valid(shape, name)
    parts["injector washer"] = cyl_z(wo, INJ_SEAT + TOUCH, s1) - cyl_z(wi, INJ_SEAT - 1, s1 + 1)
    cw, ct, cs, cl = CLAMP
    z0 = up(E.INJECTOR_FLAT[0]) + TOUCH                                          # the fork presses on the bottom ends of the flats
    plate = make_hull((Circle(cw / 2) + Pos(0, -cs) * Circle(9.5) + Pos(0, -PIN_AT) * Circle(6.5)).edges())     # forged: a round eye at the fork, a boss at the stud, a round heel
    slot = E.INJECTOR_FLAT[2] + 0.4
    plate -= (Circle(r + 0.25) & Rectangle(slot, 40)) + Pos(0, 10) * Rectangle(slot, 20)   # the fork is open away from the stud; its prongs lie on the flats
    plate &= Pos(0, -cl / 2 + 2.0) * Rectangle(cw + 2, cl + 4.0)                # its two prongs end just past the injector's middle
    clamp = extrude(Pos(0, 0, z0) * plate, amount=ct - 3 * TOUCH, dir=(0, 0, 1))
    try:
        clamp = fillet(clamp.edges().group_by(Axis.Z)[-1], 1.0)
    except Exception:           # noqa: BLE001
        print("   (the round on the injector clamp was left off)")
    clamp += Pos(0, -PIN_AT, 0) * cyl_z(9.0, INJ_FACE + TOUCH, z0 + 0.5)                 # heel that stands on the head
    pd, p_in, p_up = ROLL_PIN
    clamp -= [Pos(0, -cs, 0) * cyl_z(CLAMP_STUD.clearance("medium"), INJ_FACE - 1, z0 + ct + 1),
              Pos(0, -PIN_AT, 0) * cyl_z(pd + 0.3, INJ_FACE - 1, INJ_FACE + p_up + 0.5)]            # the roll pin in the head comes up into the heel
    _valid(clamp, "injector clamp")
    parts["injector clamp"] = clamp
    parts["injector roll pin"] = Pos(0, -PIN_AT, 0) * cyl_z(pd, INJ_FACE - p_in, INJ_FACE + p_up)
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


COVER_BOLTS_AT = (0, 2, 4)      # the three cover bolts are over these pedestals


def rocker_cover():
    """Rocker cover standing on its gasket: a rounded shell with a joint flange, ribs along the top,
    three bolt pads, cast-in letters, the oil filler neck, and on the cam side the breather pipe and
    a boss. Returns (cover, gasket)."""
    h0, top = RAIL_H + JOINT_T, RAIL_H + JOINT_T + COVER_H
    fl, ft = COVER_FLANGE
    rail = rail_outline()
    walls = smooth(offset(rail, -fl, kind=Kind.ARC), COVER_FILLET + 1.5)
    body = fillet(slab(walls, h0, top).edges().group_by(Axis.Z)[-1], COVER_FILLET)
    body += slab(rail, h0, h0 + ft)
    _valid(body, "rocker cover shell")

    fx, fy, fd, fbore, fh = FILLER
    bolts = [(E.PEDESTAL_X[k], E.ROCKER_SHAFT_Y) for k in COVER_BOLTS_AT]
    word, tx, ty, tsize, tw, th = LETTERS
    pitch, rw, rh, rr = RIB
    pad_d, pad_h = BOLT_PAD
    field = offset(walls, -(COVER_FILLET + 1.5), kind=Kind.ARC)                 # the flat of the top
    field -= [Pos(x, y) * Circle(pad_d / 2 + 2.5) for x, y in bolts] + [Pos(fx, fy) * Circle(fd / 2 + 6.0), Pos(tx, ty) * RectangleRounded(tw, th, 4.0)]
    n = int((RAIL[0] - RAIL[1]) / pitch) + 1
    bars = [Pos((RAIL_X[0] + RAIL_X[1]) / 2, RAIL[1] + pitch / 2 + k * pitch) * Rectangle(RAIL_X[1] - RAIL_X[0], rw) for k in range(n)]
    strips = Sketch() + bars
    ribs = []
    for face in (strips & field).faces():
        if face.area < 12.0:
            continue
        rib = extrude(Pos(0, 0, zh(top - 0.6)) * face, amount=rh + 0.6, dir=(0, 0, 1))
        try:
            rib = fillet(rib.edges().group_by(Axis.Z)[-1], rr)
        except Exception:       # noqa: BLE001
            pass
        ribs.append(rib)
    print(f"   {len(ribs)} ribs on the rocker cover")
    body = join(body, ribs, "ribs along the top")
    letters = extrude(Pos(tx, ty, zh(top - 0.6)) * Rot(0, 0, 180) * Text(word, font_size=tsize, font_style=FontStyle.BOLD), amount=rh + 0.6, dir=(0, 0, 1))
    body = join(body, list(letters.solids()), "letters")
    body = join(body, [cyl_z(pad_d, zh(top - 1), zh(top + pad_h), x, y) for x, y in bolts], "bolt pads")
    neck = cyl_z(fd, zh(top - COVER_FILLET - 2), zh(top + fh), fx, fy) + Pos(fx, fy, zh(top + 1.5)) * Cone(fd / 2 + 4.5, fd / 2, 5.0)
    body = join(body, neck, "oil filler neck")

    bx, by, bd, bbore, bl, lean = BREATHER
    lobe = (E.CYL_X[0] + E.CYL_X[1]) / 2
    pipe = Plane(origin=(lobe + bx, by, zh(top - 6.0)), x_dir=(1, 0, 0), z_dir=(0, -math.sin(math.radians(lean)), math.cos(math.radians(lean)))).location
    body = join(body, pipe * (cyl_z(bd, -10, bl) + cyl_z(bd + 1.8, bl - 7.0, bl - 4.0)), "breather pipe")
    kx, kh, kd, kout = COVER_BOSS
    wall_y = RAIL[1] + fl
    boss = cyl_y(kd, wall_y - kout, wall_y + 2.0, kx, zh(h0 + kh))
    body = join(body, fillet(boss.edges().group_by(Axis.Y)[0], 5.0), "boss on the centre lobe")

    hollow = slab(offset(walls, -COVER_WALL, kind=Kind.ARC), h0 - 1, top - COVER_TOP)
    body = cut(body, [hollow, cyl_z(fbore, zh(top - COVER_TOP - 1), zh(top + fh + 1), fx, fy), pipe * cyl_z(bbore, -30, bl + 1),
                      cyl_y(5.0, wall_y - kout - 1, wall_y - kout + 9.0, kx, zh(h0 + kh))]
               + [cyl_z(COVER_BOLT.clearance("medium"), zh(top - COVER_TOP - 1), zh(top + pad_h + 1), x, y) for x, y in bolts], "inside of the rocker cover")
    band = slab(rail - cavity_outline(), RAIL_H + TOUCH, h0 - TOUCH)
    _valid(band, "rocker cover gasket")
    return body, band


def filler_cap(z):
    """Oil filler cap standing on the neck's top at height z: round, with a scalloped rim."""
    fx, fy, fd, fbore, fh = FILLER
    rim = smooth(Circle(fd / 2 + 7.0) - [Rot(0, 0, a) * Pos(fd / 2 + 9.0, 0) * Circle(4.0) for a in range(0, 360, 36)], 4.5)       # corners rounder than the top's round, or the mesh opens
    cap = round_top(extrude(Pos(fx, fy, z + TOUCH) * rim, amount=11.0, dir=(0, 0, 1)), 3.0)
    cap += cyl_z(fbore - 1.0, z - 12.0, z + 1.0, fx, fy)
    _valid(cap, "oil filler cap")
    return cap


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
    top = zh(RAIL_H + JOINT_T + COVER_H + BOLT_PAD[1])
    parts["oil filler cap"] = filler_cap(zh(RAIL_H + JOINT_T + COVER_H + FILLER[4]))
    cbolt = fasteners.hex_bolt(COVER_BOLT.name, 8, threaded=False)
    for k, pxk in enumerate((E.PEDESTAL_X[k] for k in COVER_BOLTS_AT), 1):
        parts[f"rocker cover bolt {k}"] = Pos(pxk, E.ROCKER_SHAFT_Y, top + 1.5) * cbolt
        parts[f"rocker cover bolt washer {k}"] = cyl_z(14.0, top + TOUCH, top + 1.5, pxk, E.ROCKER_SHAFT_Y) - cyl_z(COVER_BOLT.clearance("close"), top - 1, top + 3, pxk, E.ROCKER_SHAFT_Y)

    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=0.03 if name in ("cylinder head", "rocker cover") else 0.01)

    kg = lambda name, density: parts[name].volume / 1e6 * density
    print(f"\nmass check: bare head {kg('cylinder head', AL):.1f} kg in aluminium (sellers list 13 to 18 kg for a head complete with valves), "
          f"rocker cover {kg('rocker cover', AL):.2f} kg, injector {sum(kg(n, 7.85) for n in parts if n.startswith('injector') and n.endswith(' 1') and 'clamp' not in n and 'washer' not in n and 'roll pin' not in n) * 1000:.0f} g "
          f"(its body {kg('injector body 1', 7.85) * 1000:.0f} g), glow plug {kg('glow plug 1', 7.85) * 1000:.0f} g")
    print(f"head {X1 - X0:.0f} long, {E.HEAD_MANIFOLD_Y - LUG[0]:.0f} wide over the bolt lugs, joint face {RAIL_H:.0f} above the bottom face, "
          f"rocker cover top {RAIL_H + JOINT_T + COVER_H:.0f}")

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"cylinder head": "#b9bcc0", "head gasket": "#3d4246", "head bolt": "#2f3134", "valve guide": "#c8a24a", "inlet seat insert": "#8d9399",
              "exhaust seat insert": "#8d9399", "injector": "#6f757c", "injector washer": "#c8743c", "injector clamp": "#55595e",
              "injector nozzle nut": "#8d9399", "injector nozzle": "#c9a44a", "injector needle": "#d5d8dc", "injector intermediate disc": "#b9bcc0",
              "injector stop sleeve": "#b9bcc0", "injector lower spring": "#3d4246", "injector upper spring": "#55595e", "injector guide piece": "#b9bcc0",
              "injector pressure pin": "#d5d8dc", "injector shim": "#c9a44a", "injector edge filter": "#c9ccd1",
              "injector clamp stud": "#c9ccd1", "injector clamp nut": "#c9ccd1", "glow plug": "#c9a44a", "head core plug": "#c9a44a",
              "head rear core plug": "#c9a44a", "manifold stud": "#55595e", "injector roll pin": "#2f3134", "glow plug nut": "#c9ccd1",
              "glow plug washer": "#d5d8dc", "glow plug lock washer": "#8d9399", "glow plug cable": "#1f2123",
              "rocker cover": "#a9adb2", "rocker cover gasket": "#1f2123", "oil filler cap": "#d9b53c", "rocker cover bolt": "#c9ccd1"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "head.fsass").write_text(json.dumps({"name": "300Tdi cylinder head v6", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in (("block v11", BLOCK), ("crank train v4", CRANK_TRAIN), ("valve gear v4", VALVE_GEAR)):
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
