"""300Tdi engine, section 1, version 3: detailed cylinder block with main caps and plugs.

    python "engine_300tdi/01 block/v3/block.py"

What changed from v2: the front face, the rear face and the sump face.
    front   the flange that reaches out on the cam side to carry the timing gear housing, its bolt
            holes, the cam thrust plate bolts, the oil passage with its two holes, two slotted
            gallery plugs and the coolant port, read off a frame of a bare block standing in
            daylight (youtube -1bp6PvSngU, 35:14) with the camshaft and front main bearing centres
            as the two fixed points; about +/- 8 mm. A second video (unDBifHsR_Y, 15:00) agrees on
            heights; both put the cam 158 to 162 mm from the crank, which supports CAM_Z.
    sump    bolt holes split as a real sump has them (8 down each side, 3 across each end) from a
            top view of a 300Tdi sump, pitch about 54 mm; the three at the front belong to the
            timing gear housing and the middle rear one to the rear main cap
    rear    five holes for the rear oil seal housing, laid out from a product photo of that housing
            (three in the block, two in the rear main cap). No photo of the bare rear face was
            found, so the flywheel housing bolt pattern is still missing.

What changed from v1: the head face is at its sourced height, and the two long sides are no
longer plain walls. Their openings, flanges, plugs, pads, ledges and mounting bosses are placed
where two photos of real blocks put them, read off with tools/phototrace.py:
    right (cam) side   lr4x4.com "My 300tdi engine rebuild", bare block, 1920 px
    left side          Hobson Industries STC1675 short engine, 1024 px
Positions along the block and heights from those photos are good to about 5 mm; how far each
feature stands out from the wall is judged by eye.

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank
with + to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. Heights in
the tables below are relative to the crank axis.

Source marks: [M] manual, [C] maker's catalogue, [G] head gasket photo, [P] traced from the side
photos, [S] supplier listing, [E] estimate.
Still not real: rib pattern (representative, not traced rib by rib), the flywheel housing bolt
pattern, which front holes are housing bolts and which are dowels or accessory fixings (thirteen
holes were seen, the manual says ten bolts), oil drillings, cam tunnel internals.
"""
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(next(p for p in HERE.parents if (p / "tdi300.py").is_file())))
from build123d import *  # noqa: E402,F401,F403
from partlib import export, fasteners, features, hardware  # noqa: E402
import tdi300 as E  # noqa: E402

# ----------------------------- PARAMETERS (mm) -----------------------------
DECK_LEFT_Y = 78.0          # [G] head face edge, manifold side
DECK_RIGHT_Y = -114.0       # [G] head face edge, cam side
RIM_H = 15.0                # [P] depth of the thick rim under the head face, manifold side
LEFT_WALL_Y = 73.0          # [E] manifold-side wall between the ribs
LEDGE_TOP_Z = 99.0          # [P] top of the sloping ledge on the manifold side
LEDGE_BOTTOM_Z = 67.0       # [P] bottom of that ledge, where the crankcase skirt starts
SKIRT_Y = 104.0             # [E] crankcase skirt outer face, each side of the crank
FLANGE_HALF_W = 112.0       # [E] half width of the sump flange
FLANGE_T = 12.0             # [E] sump flange thickness
CAM_FACE_Y = -114.0         # [E] outer face of the cam housing
CAM_HOUSING_TOP_Z = 192.0   # [P] top of the cam housing face
CAM_HOUSING_BOTTOM_Z = 100.0  # [P] bottom of the cam housing face
UPPER_RIGHT_Y = -84.0       # [E] recessed wall behind the follower towers
SHELF_FACE_Y = -104.0       # [P] face under the head-face lip that takes the follower guide bolts
SHELF_T = 22.0              # [E] thickness of the head face over the followers
LIP_T = 8.0                 # [E] thickness of the head-face lip, cam side
DECK_PLATE = 12.0           # [E] thickness of the head face over the water jacket
CYL_WALL = 7.0              # [E] cylinder wall thickness
JACKET_DEPTH = 160.0        # [P] water jacket depth below the head face (its floor is at the drain plug)
JACKET_LEFT_Y = 61.0        # [E] inside face of the jacket, manifold side
JACKET_RIGHT_Y = -36.0      # [E] inside face of the jacket, cam side
JACKET_END = 58.0           # [E] jacket reach beyond the end bore centres
BOLT_BOSS_D = 22.0          # [E] head bolt boss diameter inside the jacket
CRANK_SWING = 94.0          # [E] radius cleared for crank webs and con rods
BORE_BOTTOM = 88.0          # [C] bottom of the bores above the crank axis (piston skirt at bottom centre)
MAIN_W = 26.0               # [E] width of main bearing webs 1 to 4 (shells are 24.53 [C])
MAIN_W_REAR = 38.0          # [E] width of rear main web 5 (the manual only says it is wider)
CAP_H = 70.0                # [E] height of main caps 1 to 4
CAP_W = 130.0               # [E] width of the main caps
CAP_BOLT = hardware.metric("M14")   # [E] main cap bolt size (manual gives 133 Nm, no size)
CAP_BOLT_Y = 46.0           # [E] main cap bolts, distance each side of the crank axis
CAP_BOLT_L = 110.0          # [E] main cap bolt length under the head
CAM_BEARING_BORE = 48.0     # [E] cam bearing bore in the block
CAM_BEARING_W = 22.0        # [E] length of the two inner cam bearings (24 would end exactly on a follower bore)
CAM_SHAFT_CLEAR = 40.0      # [E] cam tunnel diameter between lobes
CAM_LOBE_CLEAR = 50.0       # [E] cam tunnel diameter at each lobe
CAM_LOBE_W = 22.0           # [E] length of each lobe pocket
TOWER_OD = 42.0             # [E] outside diameter of the cam follower towers
BOLT_COLUMN_OD = 21.0       # [E] head bolt columns on the cam side
GUIDE_BOLT_Z = 263.5        # [P] follower guide bolts, height above the crank axis
HEAD_BOLT_DEPTH = 40.0      # [E] depth of the head bolt holes
WATER_SLOT_Y = 59.0         # [G] water slots in the head face, manifold side
WATER_SLOT_L = 17.0         # [G] water slot length
WATER_SLOT_W = 10.0         # [G] water slot width
WATER_HOLE_Y = -27.0        # [G] water holes between the bores, cam side
WATER_HOLE_D = 12.0         # [G] drawn round; triangular and about 18 across in the gasket
NOTCH_X = 113.0             # [G] slots in the cam-side edge of the head face, each side of centre
NOTCH_W = 11.0              # [G] slot width
NOTCH_DEPTH = 20.0          # [G] slot depth in from the edge
CORE_PLUG_D = 52.2          # [S] core plug ERC4996
CORE_PLUG_PITCH = 123.0     # [P] spacing of the three core plugs (traced at 123.0, -0.5, -123.4)
CORE_PLUG_Z = 187.6         # [P] core plug centres above the crank axis
CORE_PLUG_DEPTH = 10.0      # [E] core plug cup depth
SMALL_PLUG_D = 19.5         # [P] small cup plugs low on the manifold side
WINDOW_X = 126.0            # [P] side openings, each side of centre (traced -125 and +126.5)
WINDOW_Z = 148.5            # [P] side openings, centre height
WINDOW_W = 88.0             # [P] side opening length
WINDOW_H = 60.0             # [P] side opening height
WINDOW_FACE_W = 116.0       # [P] cover face length
WINDOW_FACE_H = 80.0        # [P] cover face height
PAD_RISE = 4.0              # [E] machined faces stand this far off the cam housing
LIFT_PUMP_X = -5.0          # [P] fuel lift pump flange centre
LIFT_PUMP_Z = 129.0         # [P] lift pump bolt height
LIFT_PUMP_BOLT = 25.5       # [P] lift pump bolts, each side of the flange centre
OIL_PORT_X = -3.5           # [P] two-bolt oval port under the lift pump
OIL_PORT_Z = 40.0           # [P] its height
SUMP_BOLT_Y = 106.0         # [E] sump bolt rows, each side of the crank axis
FRONT_FLANGE_T = 14.0       # [E] thickness of the front flange that reaches out on the cam side
SEAL_HOUSING_PCD = 116.0    # [E] rear oil seal housing bolt circle
# ---------------------------------------------------------------------------

# ---- traced tables: (X, Z above crank, ...) ----------------------------------------------------
COVER_BOLTS = ((-53, 27), (53, 27), (-53, -27), (53, -27), (0, 35), (-10, -37))   # [P] six per cover, from its centre
OIL_FILTER_FACE = ((74, 97), (159, 97), (179, 13), (47, 13))                      # [P] corners of the face under the front opening
OIL_FILTER_BOLTS = ((86, 84), (146, 83), (59, 19), (169, 17.5))                   # [P]
OIL_FILTER_PORTS = ((115, 80, 14.0), (115, 51, 11.0))                             # [P] X, Z, diameter [E]
MOUNT_RIGHT = ((-117, -5), (-6, -6), (-119, -74), (-6, -74))                      # [P] engine mount bosses, cam side
MOUNT_LEFT = ((2.7, 5), (-111.2, 5), (3.4, -74), (-112.3, -74))                   # [P] engine mount bosses, manifold side
PAD_LEFT_FRONT = (159, 183, 203.5, 236)                                           # [P] X0, X1, Z0, Z1 of the machined pad
PAD_LEFT_REAR = (-174, -154, 205.5, 237)                                          # [P]
SMALL_PLUGS = ((78.4, 168.7), (78.3, 116.4), (14.5, 123.4))                       # [P] small cup plugs
BLIND_BOSS = (-124.5, 127.2)                                                      # [P] round boss, plug not visible
DRAIN_PLUG = (128.5, 124.7)                                                       # [P] hex plug at the jacket floor (coolant drain ERC9410)
TURBO_DRAIN = (1.0, 89.5)                                                         # [P] two-bolt flange on the ledge
GALLERY_PLUG = (47.2, 28.3)                                                       # [P] large hex plug on the skirt
SKIRT_PLUG = (-35.9, -44.3, 24.0)                                                 # [P] X, Z, diameter of the cup plug low on the skirt
TWO_HOLE_PADS = ((156, 179.5, -5), (156, 181, -74))                               # [P] hole X, hole X, Z
BIG_HOLE_BOSS = (88.9, -11.5)                                                     # [P] boss with a large hole
LOW_LUG = (122.7, -71)                                                            # [P]
FRONT_LUG = (200, 274)                                                            # [P] Z range of the lug at the top front, manifold side
# ---- front face, as (Y, Z above crank): read off the video frame ---------------------------------
FRONT_EAR = ((-80, 238, 4), (-104, 236, 8), (-120, 214, 10), (-160, 160, 14), (-161, 116, 12), (-151, 50, 12),
             (-136, -6, 12), (-92, -52, 12), (-70, -56, 4))                       # [P] outline of the cam-side flange, corner radius
HOUSING_BOLTS = ((-97, 221), (-152, 160), (-152, 87), (-142, 24), (-117.5, -24), (-85, -29), (-70, -40),
                 (42, 145), (37, 118), (30, 80), (51, 54), (34, 28), (-8, 198),
                 (-92, 79), (-51, 69), (-89, 32))                                 # [P] M8 holes seen on the face (bolts and dowels not told apart)
THRUST_PLATE_BOLTS = ((-106.5, 139), (-38.5, 139))                                # [P] 34 mm either side of the cam
FRONT_OIL_HOLE = (-97, 57, 14.0)                                                  # [P] Y, Z, diameter
FRONT_PLUGS = ((-54, 188, 18.0), (-45, 89, 15.0))                                 # [P] slotted gallery plugs: Y, Z, diameter
COOLANT_PORT = (36, 206, 44.0)                                                    # [P] round port into the jacket behind the water pump: Y, Z, diameter (traced 39, 45; nudged clear of the jacket wall)
# ---- sump face: bolt positions along X for each side row [P from a sump photo, +/- 15] -----------
SUMP_SIDE_X = (209, 143, 89, 35, -19, -73, -127, -181)
SUMP_REAR = ((-238, 78), (-238, -78))                                             # [E] the two outer rear holes; the middle one is in the rear cap
SEAL_HOUSING_DEG = (90, 30, 150, -12, 192)                                        # [E] rear oil seal housing bolts, angle round the crank

ZC = E.CRANK_Z
DECK = E.z(E.DECK_H)
SUMP = E.z(E.SUMP_FACE)
CAMZ = E.z(E.CAM_Z)
X0, X1 = E.BLOCK_REAR_X, E.BLOCK_FRONT_X
MAIN = [(X1 - MAIN_W / 2, MAIN_W), ((E.CYL_X[0] + E.CYL_X[1]) / 2, MAIN_W), (0.0, MAIN_W),
        ((E.CYL_X[2] + E.CYL_X[3]) / 2, MAIN_W), (X0 + MAIN_W_REAR / 2, MAIN_W_REAR)]
WEB1_IN = MAIN[0][0] - MAIN[0][1] / 2
WEB5_IN = MAIN[4][0] + MAIN[4][1] / 2
THREAD_DRAW = 0.1   # threads are not modelled: a tapped hole is drawn this much over the bolt size
M6, M8, M10, M16 = (hardware.metric(n) for n in ("M6", "M8", "M10", "M16"))


def zr(rel):
    return ZC + rel


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))


def xcyl(d, x0, x1, y, zz):
    return Pos((x0 + x1) / 2, y, zz) * Rot(0, 90, 0) * Cylinder(d / 2, abs(x1 - x0))


def ycyl(d, y0, y1, x, zz):
    return Pos(x, (y0 + y1) / 2, zz) * Rot(90, 0, 0) * Cylinder(d / 2, abs(y1 - y0))


def zcyl(d, z0, z1, x, y):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, abs(z1 - z0))


def rrect_y(xc, zc, w, h, r, y0, y1):
    """Rounded rectangle w x h (corner radius r) in the X-Z plane, as pieces spanning y0..y1."""
    return [box(xc - w / 2 + r, xc + w / 2 - r, y0, y1, zc - h / 2, zc + h / 2),
            box(xc - w / 2, xc + w / 2, y0, y1, zc - h / 2 + r, zc + h / 2 - r)] + \
           [ycyl(2 * r, y0, y1, xc + sx * (w / 2 - r), zc + sz * (h / 2 - r)) for sx in (-1, 1) for sz in (-1, 1)]


def obround_y(xc, zc, half, d_mid, d_end, y0, y1):
    """Two-bolt flange in the X-Z plane: a disc in the middle, an ear each side, a web between."""
    return [ycyl(d_mid, y0, y1, xc, zc), ycyl(d_end, y0, y1, xc - half, zc), ycyl(d_end, y0, y1, xc + half, zc),
            box(xc - half, xc + half, y0, y1, zc - d_end / 2, zc + d_end / 2)]


def rib(xa, za, xb, zb, y0, y1, t=6.0):
    """Straight rib on a side wall from (xa, za) to (xb, zb), t thick, spanning y0..y1."""
    length = math.hypot(xb - xa, zb - za)
    ang = math.degrees(math.atan2(zb - za, xb - xa))
    return Pos((xa + xb) / 2, (y0 + y1) / 2, (za + zb) / 2) * Rot(0, -ang, 0) * Box(length, abs(y1 - y0), t)


def rounded(points, n=6):
    """Polygon [(y, z, corner radius)] -> [(y, z)] with the marked corners rounded."""
    out = []
    for i, (by, bz, r) in enumerate(points):
        if r <= 0:
            out.append((by, bz))
            continue
        ay, az, _ = points[i - 1]
        cy, cz, _ = points[(i + 1) % len(points)]
        u = (ay - by, az - bz)
        v = (cy - by, cz - bz)
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = (u[0] / lu, u[1] / lu), (v[0] / lv, v[1] / lv)
        half = math.acos(max(-1.0, min(1.0, u[0] * v[0] + u[1] * v[1]))) / 2
        t = min(r / math.tan(half), 0.45 * lu, 0.45 * lv)
        r = t * math.tan(half)
        bis = (u[0] + v[0], u[1] + v[1])
        lb = math.hypot(*bis)
        c = (by + bis[0] / lb * r / math.sin(half), bz + bis[1] / lb * r / math.sin(half))
        a0 = math.atan2(bz + u[1] * t - c[1], by + u[0] * t - c[0])
        a1 = math.atan2(bz + v[1] * t - c[1], by + v[0] * t - c[0])
        da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [(c[0] + r * math.cos(a0 + da * k / n), c[1] + r * math.sin(a0 + da * k / n)) for k in range(n + 1)]
    return out


def _valid(body, what):
    """Stop at the first step that breaks the solid, so the cause is named."""
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError(f"step '{what}' left the block invalid ({len(body.solids())} solids)")


def join(body, pieces, what):
    """Union one piece at a time; say how much was added."""
    before = body.volume
    for p in pieces:
        body = body + p
    print(f"   add {what:26s} +{(body.volume - before) / 1000:9.1f} cm3")
    _valid(body, what)
    return body


def cut(body, tools, what):
    """Subtract and prove material came off (a bad cutter cancels a cut without an error)."""
    before = body.volume
    body = body - tools
    removed = before - body.volume
    if removed < 1:
        raise RuntimeError(f"cut '{what}' removed nothing")
    print(f"   cut {what:26s} -{removed / 1000:9.1f} cm3")
    _valid(body, what)
    return body


def cylinder_block():
    dh, sf = E.DECK_H, E.SUMP_FACE
    # ---- outside section, pushed along the crank axis (heights relative to the crank) ----
    outline = rounded([
        (DECK_LEFT_Y, dh, 0), (DECK_LEFT_Y, dh - RIM_H, 2), (LEFT_WALL_Y, dh - RIM_H - 5, 3),
        (LEFT_WALL_Y, LEDGE_TOP_Z, 14), (SKIRT_Y, LEDGE_BOTTOM_Z, 14),
        (SKIRT_Y, sf + FLANGE_T + 8, 4), (FLANGE_HALF_W, sf + FLANGE_T, 2), (FLANGE_HALF_W, sf, 0),
        (-FLANGE_HALF_W, sf, 0), (-FLANGE_HALF_W, sf + FLANGE_T, 2), (-SKIRT_Y, sf + FLANGE_T + 8, 4),
        (-SKIRT_Y, CAM_HOUSING_BOTTOM_Z - 10, 10), (CAM_FACE_Y, CAM_HOUSING_BOTTOM_Z, 10),
        (CAM_FACE_Y, CAM_HOUSING_TOP_Z, 12), (UPPER_RIGHT_Y, CAM_HOUSING_TOP_Z + 14, 12),
        (UPPER_RIGHT_Y, dh - SHELF_T, 4), (SHELF_FACE_Y, dh - SHELF_T, 0), (SHELF_FACE_Y, dh - LIP_T, 0),
        (DECK_RIGHT_Y, dh - LIP_T, 0), (DECK_RIGHT_Y, dh, 0)])
    section = Face(Wire.make_polygon([(X0, y, zr(v)) for y, v in outline]))
    body = extrude(section, amount=X1 - X0, dir=(1, 0, 0))
    bb = body.bounding_box()
    if abs(bb.min.X - X0) > 0.01 or abs(bb.max.X - X1) > 0.01:
        raise RuntimeError("block section was pushed the wrong way")

    # ---- cam side: towers, bolt columns, guide bolt bosses, faces ---------------------------
    shelf_under = DECK - SHELF_T
    body = join(body, [zcyl(TOWER_OD, zr(CAM_HOUSING_TOP_Z) - 2, shelf_under + 1, fx, E.CAM_Y)
                       for fx in E.FOLLOWER_X], "follower towers")
    body = join(body, [zcyl(BOLT_COLUMN_OD, zr(CAM_HOUSING_TOP_Z) - 2, DECK - LIP_T + 0.5, x, y)
                       for x, y, *_ in E.HEAD_BOLTS if y < SHELF_FACE_Y + 5], "head bolt columns")
    body = join(body, [ycyl(13, SHELF_FACE_Y - 2.5, SHELF_FACE_Y + 1, fx, zr(GUIDE_BOLT_Z))
                       for fx in E.FOLLOWER_X], "guide bolt bosses")
    face_y0, face_y1 = CAM_FACE_Y - PAD_RISE, CAM_FACE_Y + 1
    pads = []
    for s in (-1, 1):
        pads += rrect_y(s * WINDOW_X, zr(WINDOW_Z), WINDOW_FACE_W, WINDOW_FACE_H, 12, face_y0, face_y1)
    pads += obround_y(LIFT_PUMP_X, zr(LIFT_PUMP_Z + 2), LIFT_PUMP_BOLT, 44, 20, face_y0, face_y1)
    body = join(body, pads, "cover and lift pump faces")
    low_y0, low_y1 = -SKIRT_Y - 6, -SKIRT_Y + 1
    ofa = Face(Wire.make_polygon([(x, low_y0, zr(v)) for x, v in OIL_FILTER_FACE]))
    ofa = extrude(ofa, amount=low_y1 - low_y0, dir=(0, 1, 0))
    lows = [ofa] + obround_y(OIL_PORT_X, zr(OIL_PORT_Z), 22, 26, 20, low_y0, low_y1)
    lows += [ycyl(26, -SKIRT_Y - 5, low_y1, x, zr(v)) for x, v in MOUNT_RIGHT]
    lows.append(box(X0 + 14, X1 - 14, -SKIRT_Y - 4, low_y1, zr(-9), zr(-1)))                        # belt at crank height
    for xa, za, xb, zb in ((-215, -1, -215, 90), (205, -1, 205, 90), (-62, -1, -62, 90), (38, 50, 38, 90),
                           (-170, 90, -142, 4), (-100, 90, -132, 4), (-62, 60, -30, 62)):           # representative ribs [E]
        lows.append(rib(xa, zr(za), xb, zr(zb), -SKIRT_Y - 4, low_y1))
    body = join(body, lows, "cam-side skirt details")

    # ---- manifold side: plug bosses, ribs, pads, ledge and skirt details ---------------------
    wall_in, rim_y = LEFT_WALL_Y - 1, DECK_LEFT_Y
    plug_x = (CORE_PLUG_PITCH, 0.0, -CORE_PLUG_PITCH)
    up = [ycyl(72, wall_in, rim_y, px, zr(CORE_PLUG_Z)) for px in plug_x]
    rim_z = E.DECK_H - RIM_H
    for px in plug_x:                                                                               # rib under each plug
        up.append(rib(px, zr(LEDGE_TOP_Z - 4), px, zr(CORE_PLUG_Z - 30), wall_in, rim_y))
    for mx in (CORE_PLUG_PITCH / 2, -CORE_PLUG_PITCH / 2):                                          # Y ribs between plugs
        up.append(rib(mx, zr(LEDGE_TOP_Z - 4), mx, zr(205), wall_in, rim_y))
        up.append(rib(mx, zr(203), mx - 30, zr(rim_z + 2), wall_in, rim_y))
        up.append(rib(mx, zr(203), mx + 30, zr(rim_z + 2), wall_in, rim_y))
    for ex in (196, -205):                                                                          # end ribs
        up.append(rib(ex, zr(LEDGE_TOP_Z - 4), ex, zr(rim_z + 2), wall_in, rim_y))
    for x0p, x1p, z0p, z1p in (PAD_LEFT_FRONT, PAD_LEFT_REAR):
        up.append(box(x0p, x1p, wall_in, rim_y + 1.5, zr(z0p), zr(z1p)))
    up += [ycyl(30, wall_in, rim_y, x, zr(v)) for x, v in SMALL_PLUGS + (BLIND_BOSS, DRAIN_PLUG)]
    up.append(box(X1 - 4, X1 + 9, 58, rim_y, zr(FRONT_LUG[0]), zr(FRONT_LUG[1])))                  # lug at the top front
    body = join(body, up, "manifold-side wall details")
    sk0, sk1 = SKIRT_Y - 1, SKIRT_Y + 5
    lo = obround_y(TURBO_DRAIN[0], zr(TURBO_DRAIN[1]), 22, 32, 20, 80, 98)
    lo.append(ycyl(40, sk0, sk1 - 1, GALLERY_PLUG[0], zr(GALLERY_PLUG[1])))
    lo += [ycyl(26, sk0, sk1, x, zr(v)) for x, v in MOUNT_LEFT]
    for xa, xb, zp in TWO_HOLE_PADS:
        lo.append(box(xa - 11, xb + 11, sk0, sk1 - 1, zr(zp) - 11, zr(zp) + 11))
    lo.append(ycyl(34, sk0, sk1 - 1, BIG_HOLE_BOSS[0], zr(BIG_HOLE_BOSS[1])))
    lo.append(ycyl(SKIRT_PLUG[2] + 8, sk0, sk1 - 1, SKIRT_PLUG[0], zr(SKIRT_PLUG[1])))
    lo.append(ycyl(22, sk0, sk1 - 1, LOW_LUG[0], zr(LOW_LUG[1])))
    for xa, za, xb, zb in ((2.7, 5, -54, -62), (-111.2, 5, -54, -62), (-111.2, 5, -168, -62), (2.7, 5, 60, -62),
                           (-220, 40, -220, -70), (215, 40, 215, -70)):                             # representative ribs [E]
        lo.append(rib(xa, zr(za), xb, zr(zb), sk0, sk1 - 1.5))
    body = join(body, lo, "manifold-side skirt details")

    # ---- flanges for the timing case and the flywheel housing [E: outline not traced] --------
    ear = Face(Wire.make_polygon([(X1 - FRONT_FLANGE_T, y, zr(v)) for y, v in rounded(list(FRONT_EAR))]))
    ends = [extrude(ear, amount=FRONT_FLANGE_T, dir=(1, 0, 0)),                                     # cam-side flange for the timing gear housing
            box(X0, X0 + 14, -SKIRT_Y - 14, SKIRT_Y + 14, SUMP, zr(112))]                           # flywheel housing flange [E]
    body = join(body, ends, "end flanges")

    # ---- cylinders and water jacket ---------------------------------------------------------
    body = cut(body, [zcyl(E.BORE, zr(BORE_BOTTOM), DECK + 1, cx, 0) for cx in E.CYL_X], "cylinder bores")
    jz0, jz1 = DECK - JACKET_DEPTH, DECK - DECK_PLATE
    jacket = box(E.CYL_X[3] - JACKET_END, E.CYL_X[0] + JACKET_END, JACKET_RIGHT_Y, JACKET_LEFT_Y, jz0, jz1)
    jacket -= [zcyl(E.BORE + 2 * CYL_WALL, jz0 - 1, jz1 + 1, cx, 0) for cx in E.CYL_X]
    jacket -= [zcyl(BOLT_BOSS_D, jz0 - 1, jz1 + 1, x, y) for x, y, *_ in E.HEAD_BOLTS if y > 0]
    body = cut(body, jacket, "water jacket")

    # ---- crankcase ---------------------------------------------------------------------------
    body = cut(body, box(WEB5_IN, WEB1_IN, -CRANK_SWING, CRANK_SWING, SUMP - 1, ZC), "crankcase below crank")
    faces = [WEB1_IN] + [v for x, w in MAIN[1:4] for v in (x + w / 2, x - w / 2)] + [WEB5_IN]
    bays = [(faces[i + 1], faces[i]) for i in range(0, len(faces), 2)]
    body = cut(body, [xcyl(2 * CRANK_SWING, a, b, 0, ZC) for a, b in bays], "crank bays")
    body = cut(body, [box(WEB1_IN - 0.3, X1 + 1, -CAP_W / 2, CAP_W / 2, SUMP - 1, ZC),
                      box(X0 - 1, WEB5_IN + 0.3, -CAP_W / 2, CAP_W / 2, SUMP - 1, ZC)], "end cap slots")
    body = cut(body, xcyl(E.MAIN_HOUSING, X0 - 1, X1 + 1, 0, ZC), "main bearing bore")
    tap = CAP_BOLT_L - CAP_H + 5
    body = cut(body, [zcyl(CAP_BOLT.d + THREAD_DRAW, ZC - 0.5, ZC + tap, x, s * CAP_BOLT_Y)
                      for x, _ in MAIN for s in (-1, 1)], "main cap bolt holes")

    # ---- camshaft tunnel and followers -------------------------------------------------------
    jx = E.CAM_JOURNAL_X
    cam = [xcyl(CAM_SHAFT_CLEAR, WEB5_IN - 0.3, WEB1_IN + 0.3, E.CAM_Y, CAMZ),
           xcyl(CAM_BEARING_BORE, WEB1_IN - 0.3, X1 + 1, E.CAM_Y, CAMZ),                            # front bearing, open to the front
           xcyl(CAM_BEARING_BORE, X0 + 8, WEB5_IN + 0.3, E.CAM_Y, CAMZ)]                            # rear bearing, blind
    cam += [xcyl(CAM_BEARING_BORE, x - CAM_BEARING_W / 2, x + CAM_BEARING_W / 2, E.CAM_Y, CAMZ) for x in jx[1:3]]
    cam += [xcyl(CAM_LOBE_CLEAR, fx - CAM_LOBE_W / 2, fx + CAM_LOBE_W / 2, E.CAM_Y, CAMZ) for fx in E.FOLLOWER_X]
    body = cut(body, cam, "cam tunnel")
    body = cut(body, [zcyl(E.FOLLOWER_BORE, CAMZ, DECK + 1, fx, E.CAM_Y) for fx in E.FOLLOWER_X], "follower bores")
    body = cut(body, [ycyl(M6.d + THREAD_DRAW, SHELF_FACE_Y - 4, E.CAM_Y - E.FOLLOWER_BORE / 2 + 2, fx, zr(GUIDE_BOLT_Z))
                      for fx in E.FOLLOWER_X], "guide bolt holes")

    # ---- cam-side openings and their bolt holes ----------------------------------------------
    y_out = face_y0 - 1
    side = []
    for s in (-1, 1):
        side += rrect_y(s * WINDOW_X, zr(WINDOW_Z), WINDOW_W, WINDOW_H, 10, y_out, E.CAM_Y)
    side.append(box(LIFT_PUMP_X + 2 - 6.5, LIFT_PUMP_X + 2 + 6.5, y_out, E.CAM_Y, zr(116), zr(150)))    # lift pump lever slot
    body = cut(body, side, "side openings")
    studs = [ycyl(M8.d + THREAD_DRAW, y_out, face_y0 + 16, LIFT_PUMP_X + s * LIFT_PUMP_BOLT, zr(LIFT_PUMP_Z)) for s in (-1, 1)]
    for s in (-1, 1):
        studs += [ycyl(M6.d + THREAD_DRAW, y_out, face_y0 + 14, s * WINDOW_X + bx, zr(WINDOW_Z + bz)) for bx, bz in COVER_BOLTS]
    studs += [ycyl(M10.d + THREAD_DRAW, low_y0 - 1, low_y0 + 14, x, zr(v)) for x, v in OIL_FILTER_BOLTS]
    studs += [ycyl(d, low_y0 - 1, low_y0 + 24, x, zr(v)) for x, v, d in OIL_FILTER_PORTS]
    studs += [ycyl(12, low_y0 - 1, low_y0 + 12, OIL_PORT_X, zr(OIL_PORT_Z))]
    studs += [ycyl(M8.d + THREAD_DRAW, low_y0 - 1, low_y0 + 12, OIL_PORT_X + s * 22, zr(OIL_PORT_Z)) for s in (-1, 1)]
    studs += [ycyl(M10.d + THREAD_DRAW, -SKIRT_Y - 6, -SKIRT_Y + 7, x, zr(v)) for x, v in MOUNT_RIGHT]
    body = cut(body, studs, "cam-side tapped holes")

    # ---- manifold-side holes -----------------------------------------------------------------
    left = [ycyl(CORE_PLUG_D, JACKET_LEFT_Y - 1, rim_y + 1, px, zr(CORE_PLUG_Z)) for px in plug_x]
    left += [ycyl(SMALL_PLUG_D, JACKET_LEFT_Y - 1, rim_y + 1, x, zr(v)) for x, v in SMALL_PLUGS]
    left.append(ycyl(14, rim_y - 8, rim_y + 1, BLIND_BOSS[0], zr(BLIND_BOSS[1])))
    left.append(ycyl(M16.d + THREAD_DRAW, JACKET_LEFT_Y - 1, rim_y + 1, DRAIN_PLUG[0], zr(DRAIN_PLUG[1])))
    left.append(ycyl(16, 72, 99, TURBO_DRAIN[0], zr(TURBO_DRAIN[1])))
    left += [ycyl(M8.d + THREAD_DRAW, 86, 99, TURBO_DRAIN[0] + s * 22, zr(TURBO_DRAIN[1])) for s in (-1, 1)]
    left.append(ycyl(M16.d + THREAD_DRAW, sk1 - 13, sk1, GALLERY_PLUG[0], zr(GALLERY_PLUG[1])))
    left += [ycyl(M10.d + THREAD_DRAW, sk1 - 12, sk1 + 1, x, zr(v)) for x, v in MOUNT_LEFT]
    for xa, xb, zp in TWO_HOLE_PADS:
        left += [ycyl(M8.d + THREAD_DRAW, sk1 - 12, sk1, x, zr(zp)) for x in (xa, xb)]
    left.append(ycyl(20, sk1 - 10, sk1, BIG_HOLE_BOSS[0], zr(BIG_HOLE_BOSS[1])))
    left.append(ycyl(SKIRT_PLUG[2], sk1 - 9, sk1, SKIRT_PLUG[0], zr(SKIRT_PLUG[1])))
    body = cut(body, left, "manifold-side holes")

    # ---- head face ---------------------------------------------------------------------------
    body = cut(body, [zcyl(hardware.metric(t).d + THREAD_DRAW, DECK - HEAD_BOLT_DEPTH, DECK + 1, x, y)
                      for x, y, t, _ in E.HEAD_BOLTS], "head bolt holes")
    water, half = [], (WATER_SLOT_L - WATER_SLOT_W) / 2
    for sx in (188.0, 30.0, -30.0, -188.0):                                                         # [G]
        water += [box(sx - half, sx + half, WATER_SLOT_Y - WATER_SLOT_W / 2, WATER_SLOT_Y + WATER_SLOT_W / 2, jz1 - 1, DECK + 1),
                  zcyl(WATER_SLOT_W, jz1 - 1, DECK + 1, sx - half, WATER_SLOT_Y),
                  zcyl(WATER_SLOT_W, jz1 - 1, DECK + 1, sx + half, WATER_SLOT_Y)]
    water += [zcyl(WATER_HOLE_D, jz1 - 1, DECK + 1, hx, WATER_HOLE_Y) for hx in (112.0, 0.0, -112.0)]   # [G]
    body = cut(body, water, "water holes")
    body = cut(body, [box(s * NOTCH_X - NOTCH_W / 2, s * NOTCH_X + NOTCH_W / 2, DECK_RIGHT_Y - 1,
                          DECK_RIGHT_Y + NOTCH_DEPTH, shelf_under - 1, DECK + 1) for s in (-1, 1)], "edge slots")

    # ---- sump face ---------------------------------------------------------------------------
    sump = [(x, s * SUMP_BOLT_Y) for x in SUMP_SIDE_X for s in (-1, 1)] + list(SUMP_REAR)
    body = cut(body, [zcyl(M8.d + THREAD_DRAW, SUMP - 1, SUMP + 16, x, y) for x, y in sump], "sump bolt holes")

    # ---- front face ----------------------------------------------------------------------------
    m8d, m6d = M8.d + THREAD_DRAW, M6.d + THREAD_DRAW
    in_jacket_zone = lambda y, v: JACKET_RIGHT_Y - 8 < y and v > E.DECK_H - JACKET_DEPTH - 8      # thin wall in front of the water
    front = [xcyl(m8d, X1 - (8 if in_jacket_zone(y, v) else 16), X1 + 1, y, zr(v)) for y, v in HOUSING_BOLTS]
    front += [xcyl(m6d, X1 - 8, X1 + 1, y, zr(v)) for y, v in THRUST_PLATE_BOLTS]
    front += [xcyl(d + 0.2, X1 - 8, X1 + 1, y, zr(v)) for y, v, d in FRONT_PLUGS]
    front.append(xcyl(COOLANT_PORT[2], X1 - 12, X1 + 1, COOLANT_PORT[0], zr(COOLANT_PORT[1])))
    front.append(xcyl(FRONT_OIL_HOLE[2], X1 - FRONT_FLANGE_T + 1, X1 + 1, FRONT_OIL_HOLE[0], zr(FRONT_OIL_HOLE[1])))   # stops inside the flange: its edge lies on the skirt face
    body = cut(body, front, "front face holes")

    # ---- rear face: the oil seal housing bolts that land on the block ------------------------------
    rear = [xcyl(m8d, X0 - 1, X0 + 10, y, zr(v)) for y, v in seal_housing_bolts() if not in_rear_cap(y, v)]
    body = cut(body, rear, "rear seal housing holes")
    return body


def seal_housing_bolts():
    """(Y, Z above crank) of the five rear oil seal housing bolts."""
    r = SEAL_HOUSING_PCD / 2
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in SEAL_HOUSING_DEG]


def in_rear_cap(y, v):
    return v < 0 and abs(y) < CAP_W / 2


def cup(d, depth, x, y_open, zz):
    """Cup plug in the manifold-side wall: open side at y_open facing +Y."""
    return Pos(x, y_open - depth, zz) * Rot(-90, 0, 0) * features.cup_plug(d - 0.1, depth)    # 0.05 clear per side, really a press fit


def main_cap(i):
    """Main bearing cap i (0 = front). The rear cap fills its slot down to the sump face,
    because it carries the side seals [M]."""
    x, w = MAIN[i]
    rear = i == len(MAIN) - 1
    h = -E.SUMP_FACE if rear else CAP_H
    body = box(x - w / 2, x + w / 2, -CAP_W / 2, CAP_W / 2, ZC - h, ZC)
    if not rear:
        low = body.edges().filter_by(Axis.X).filter_by(lambda e: abs(e.center().Z - (ZC - h)) < 1e-6)
        body = chamfer(low, 6)
    body -= xcyl(E.MAIN_HOUSING, x - w / 2 - 1, x + w / 2 + 1, 0, ZC)
    body -= [zcyl(CAP_BOLT.clearance("medium"), ZC - h - 1, ZC + 1, x, s * CAP_BOLT_Y) for s in (-1, 1)]
    if rear:
        body -= [zcyl(CAP_BOLT.hex_ac + 6, ZC - h - 1, ZC - CAP_H, x, s * CAP_BOLT_Y) for s in (-1, 1)]
        body -= [xcyl(M8.d + THREAD_DRAW, X0 - 1, X0 + 10, y, zr(v)) for y, v in seal_housing_bolts() if in_rear_cap(y, v)]
        body -= zcyl(M8.d + THREAD_DRAW, SUMP - 1, SUMP + 14, X0 + 12, 0)          # middle rear sump bolt
    return body


def main(folder):
    print("cylinder block:")
    export.save("cylinder block", cylinder_block(), folder, tolerance=0.05)
    bolt = Rot(180, 0, 0) * fasteners.hex_bolt(CAP_BOLT.name, CAP_BOLT_L, threaded=False)
    n = 0
    for i, (x, _) in enumerate(MAIN):
        export.save(f"main cap {i + 1}", main_cap(i), folder)
        for s in (1, -1):
            n += 1
            export.save(f"main cap bolt {n}", Pos(x, s * CAP_BOLT_Y, ZC - CAP_H) * bolt, folder)
    for i, px in enumerate((CORE_PLUG_PITCH, 0.0, -CORE_PLUG_PITCH), 1):
        export.save(f"core plug {i}", cup(CORE_PLUG_D, CORE_PLUG_DEPTH, px, DECK_LEFT_Y - 2, zr(CORE_PLUG_Z)), folder)
    for i, (x, v) in enumerate(SMALL_PLUGS, 1):
        export.save(f"jacket plug {i}", cup(SMALL_PLUG_D, 6, x, DECK_LEFT_Y - 1.5, zr(v)), folder)
    export.save("skirt plug", cup(SKIRT_PLUG[2], 7, SKIRT_PLUG[0], SKIRT_Y + 3, zr(SKIRT_PLUG[1])), folder)
    hexplug = Rot(-90, 0, 0) * fasteners.hex_bolt("M16", 12, threaded=False)      # head toward +Y; size [E]
    export.save("coolant drain plug", Pos(DRAIN_PLUG[0], DECK_LEFT_Y, zr(DRAIN_PLUG[1])) * hexplug, folder)
    export.save("gallery plug", Pos(GALLERY_PLUG[0], SKIRT_Y + 4, zr(GALLERY_PLUG[1])) * hexplug, folder)
    for i, (y, v, d) in enumerate(FRONT_PLUGS, 1):                                  # slotted plugs, drawn as plain discs just below the face
        export.save(f"front gallery plug {i}", xcyl(d, X1 - 7, X1 - 1, y, zr(v)), folder)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"cylinder block": "#5d6166", "main cap": "#8b9096", "main cap bolt": "#c9ccd1", "core plug": "#c9a44a",
              "jacket plug": "#c9a44a", "skirt plug": "#c9a44a", "coolant drain plug": "#c9ccd1", "gallery plug": "#c9ccd1", "front gallery plug": "#c9a44a"}
    parts = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
              "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
              "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "block.fsass").write_text(json.dumps({"name": "300Tdi block v3", "parts": parts}, indent=1))

    rows, problems = export.check(folder)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
