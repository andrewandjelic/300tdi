"""300Tdi engine, section 1: bare cylinder block, main bearing caps with their bolts, core plugs.

FIRST MASSING MODEL, superseded by v2. Its files were built on 2026-12-06 with the first
estimates (head face 262 above the crank, sump face -100); the shared tdi300.py has since been
corrected, so re-running this script no longer reproduces them.

    python "engine_300tdi/01 block/v1/block.py"

All parts are in the engine's shared coordinates (see engine_300tdi/tdi300.py): X along the
crank with + to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z.

Source marks on each value: [M] overhaul manual, [G] scaled from the head gasket photo,
[P] estimated from bare-block photos, [S] supplier listing, [E] engineering estimate.
What is NOT in this version: oil galleries and jets, engine mount pads, the bolt patterns of
the front, rear and sump faces, dowels, casting ribs and the small plugs on the left side.
"""
import json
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
DECK_RIGHT_Y = -114.0       # [G] head face edge, cam side (also the cam housing wall)
DECK_PLATE = 12.0           # [E] thickness of the head face over the water jacket
SHELF_T = 22.0              # [E] thickness of the head-face shelf over the cam followers
UPPER_RIGHT_Y = -62.0       # [E] recessed wall behind the follower towers
CAM_HOUSING_TOP = 38.0      # [E] top of the cam housing, above the cam axis
CAM_HOUSING_BOTTOM = 32.0   # [E] bottom of the cam housing bulge, below the cam axis
RIGHT_CASE_Y = -106.0       # [E] crankcase outer wall, cam side
LEFT_CASE_Y = 104.0         # [E] crankcase outer wall, manifold side
LEFT_SHELF_Z = 65.0         # [P] height above the crank axis where the left wall steps out
FLANGE_HALF_W = 116.0       # [E] half width of the sump flange
FLANGE_T = 10.0             # [E] sump flange thickness
CYL_WALL = 7.0              # [E] cylinder wall thickness
JACKET_DEPTH = 140.0        # [E] water jacket depth below the head face
JACKET_LEFT_Y = 66.0        # [E] inside face of the jacket, manifold side
JACKET_RIGHT_Y = -36.0      # [E] inside face of the jacket, cam side
JACKET_END = 58.0           # [E] jacket reach beyond the end bore centres
BOLT_BOSS_D = 22.0          # [E] head bolt boss diameter inside the jacket
CRANK_SWING = 96.0          # [E] radius cleared for crank webs and con rods
BORE_BOTTOM = 60.0          # [E] bottom of the cylinder bores, above the crank axis
MAIN_HOUSING = 68.3         # [E] main bearing housing bore (63.48 journal plus two shells)
MAIN_W = 26.0               # [E] width of main bearing webs 1 to 4
MAIN_W_REAR = 38.0          # [E] width of rear main web 5 (the manual only says it is wider)
CAP_H = 70.0                # [E] height of main caps 1 to 4
CAP_W = 130.0               # [E] width of the main caps
CAP_BOLT = hardware.metric("M14")   # [E] main cap bolt size (manual gives 133 Nm, no size)
CAP_BOLT_Y = 46.0           # [E] main cap bolts, distance each side of the crank axis
CAP_BOLT_L = 110.0          # [E] main cap bolt length under the head
CAM_BEARING_BORE = 52.0     # [E] cam bearing bore in the end webs
CAM_SHAFT_CLEAR = 40.0      # [E] cam tunnel diameter between the lobes
CAM_LOBE_CLEAR = 50.0       # [E] cam tunnel diameter at each lobe
CAM_LOBE_W = 22.0           # [E] length of each lobe pocket
TOWER_OD = 40.0             # [E] outside diameter of the cam follower towers
BOLT_COLUMN_OD = 20.0       # [E] head bolt columns between the follower towers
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
CORE_PLUG_PITCH = 122.0     # [P] spacing of the three core plugs along the left wall
CORE_PLUG_DROP = 89.0       # [P] core plug centres below the head face
CORE_PLUG_DEPTH = 10.0      # [E] core plug cup depth
CORE_PLUG_RECESS = 2.0      # [E] plug rim below the block surface
WINDOW_Z = 3.0              # [E] side openings, centre above the cam axis
WINDOW_H = 46.0             # [P] height of both side openings
WINDOW_REAR_X = -115.0      # [P] rear side opening, centre
WINDOW_REAR_W = 70.0        # [P] rear side opening, length
WINDOW_FRONT_X = 125.0      # [P] front side opening, centre
WINDOW_FRONT_W = 80.0       # [P] front side opening, length
PAD_RISE = 4.0              # [E] machined pads stand this far off the wall
PAD_BORDER = 11.0           # [E] pad width round each opening
LIFT_PUMP_X = 0.0           # [P] fuel lift pump opening, centre
LIFT_PUMP_HOLE = 32.0       # [E] fuel lift pump opening diameter
LIFT_PUMP_BOLT_X = 27.0     # [E] lift pump bolts, each side of its centre
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
DECK = E.z(E.DECK_H)
SUMP = E.z(E.SUMP_FACE)
CAMZ = E.z(E.CAM_Z)
X0, X1 = E.BLOCK_REAR_X, E.BLOCK_FRONT_X
CAM_TOP = CAMZ + CAM_HOUSING_TOP
# main bearings, front to rear: (centre X, width)
MAIN = [(X1 - MAIN_W / 2, MAIN_W), ((E.CYL_X[0] + E.CYL_X[1]) / 2, MAIN_W), (0.0, MAIN_W),
        ((E.CYL_X[2] + E.CYL_X[3]) / 2, MAIN_W), (X0 + MAIN_W_REAR / 2, MAIN_W_REAR)]
WEB1_IN = MAIN[0][0] - MAIN[0][1] / 2       # inner face of the front wall
WEB5_IN = MAIN[4][0] + MAIN[4][1] / 2       # inner face of the rear wall
THREAD_DRAW = 0.1   # threads are not modelled: a tapped hole is drawn this much over the bolt size


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)


def xcyl(d, x0, x1, y, zz):
    """Cylinder of diameter d lying along X from x0 to x1."""
    return Pos((x0 + x1) / 2, y, zz) * Rot(0, 90, 0) * Cylinder(d / 2, x1 - x0)


def ycyl(d, y0, y1, x, zz):
    """Cylinder of diameter d lying along Y from y0 to y1."""
    return Pos(x, (y0 + y1) / 2, zz) * Rot(90, 0, 0) * Cylinder(d / 2, y1 - y0)


def zcyl(d, z0, z1, x, y):
    """Upright cylinder of diameter d from z0 to z1."""
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, z1 - z0)


def join(body, pieces, what):
    """Union one piece at a time and prove each one added material."""
    for p in pieces:
        before = body.volume
        body = body + p
        if body.volume - before < 1:
            raise RuntimeError(f"join '{what}' added nothing")
    return body


def cut(body, tools, what):
    """Subtract and prove material came off (a bad cutter cancels a cut without an error)."""
    before = body.volume
    body = body - tools
    removed = before - body.volume
    if removed < 1:
        raise RuntimeError(f"cut '{what}' removed nothing")
    print(f"   cut {what:26s} -{removed / 1000:9.1f} cm3")
    return body


def side_openings():
    """(centre X, length) of the two openings in the cam-side wall, rear then front."""
    return [(WINDOW_REAR_X, WINDOW_REAR_W), (WINDOW_FRONT_X, WINDOW_FRONT_W)]


def cylinder_block():
    # ---- outside: one cross-section pushed along the crank axis -------------------------
    outline = [(DECK_LEFT_Y, DECK),                               # head face, manifold edge
               (DECK_LEFT_Y, ZC + LEFT_SHELF_Z + 12),
               (LEFT_CASE_Y, ZC + LEFT_SHELF_Z - 6),              # wall steps out to the crankcase
               (LEFT_CASE_Y, SUMP + FLANGE_T),
               (FLANGE_HALF_W, SUMP + FLANGE_T),
               (FLANGE_HALF_W, SUMP),                             # sump face
               (-FLANGE_HALF_W, SUMP),
               (-FLANGE_HALF_W, SUMP + FLANGE_T),
               (RIGHT_CASE_Y, SUMP + FLANGE_T),
               (RIGHT_CASE_Y, CAMZ - CAM_HOUSING_BOTTOM - 10),
               (DECK_RIGHT_Y, CAMZ - CAM_HOUSING_BOTTOM),         # cam housing bulge
               (DECK_RIGHT_Y, CAM_TOP),
               (UPPER_RIGHT_Y, CAM_TOP),                          # recess where the towers stand
               (UPPER_RIGHT_Y, DECK - SHELF_T),
               (DECK_RIGHT_Y, DECK - SHELF_T),                    # shelf of the head face
               (DECK_RIGHT_Y, DECK)]
    section = Face(Wire.make_polygon([(X0, y, zz) for y, zz in outline]))
    body = extrude(section, amount=X1 - X0, dir=(1, 0, 0))
    bb = body.bounding_box()
    if abs(bb.min.X - X0) > 0.01 or abs(bb.max.X - X1) > 0.01:
        raise RuntimeError("block section was pushed the wrong way")

    # ---- added bosses ------------------------------------------------------------------
    body = join(body, [zcyl(TOWER_OD, CAM_TOP - 1, DECK - SHELF_T + 1, fx, E.CAM_Y)
                       for fx in E.FOLLOWER_X], "follower towers")
    body = join(body, [zcyl(BOLT_COLUMN_OD, CAM_TOP - 1, DECK - SHELF_T + 1, x, y)
                       for x, y, _ in E.HEAD_BOLTS if y < UPPER_RIGHT_Y], "head bolt columns")
    wz = CAMZ + WINDOW_Z
    pad_y0, pad_y1 = DECK_RIGHT_Y - PAD_RISE, DECK_RIGHT_Y + 1
    pads = [box(wx - ww / 2 - PAD_BORDER, wx + ww / 2 + PAD_BORDER, pad_y0, pad_y1,
                wz - WINDOW_H / 2 - PAD_BORDER, wz + WINDOW_H / 2 + PAD_BORDER)
            for wx, ww in side_openings()]
    lp = LIFT_PUMP_BOLT_X - 8
    pads += [box(LIFT_PUMP_X - lp, LIFT_PUMP_X + lp, pad_y0, pad_y1, CAMZ - 19, CAMZ + 19),
             ycyl(38, pad_y0, pad_y1, LIFT_PUMP_X - lp, CAMZ), ycyl(38, pad_y0, pad_y1, LIFT_PUMP_X + lp, CAMZ)]
    body = join(body, pads, "side pads")

    # ---- cylinders and water jacket ----------------------------------------------------
    body = cut(body, [zcyl(E.BORE, ZC + BORE_BOTTOM, DECK + 1, cx, 0) for cx in E.CYL_X], "cylinder bores")
    jz0, jz1 = DECK - JACKET_DEPTH, DECK - DECK_PLATE
    jacket = box(E.CYL_X[3] - JACKET_END, E.CYL_X[0] + JACKET_END, JACKET_RIGHT_Y, JACKET_LEFT_Y, jz0, jz1)
    jacket -= [zcyl(E.BORE + 2 * CYL_WALL, jz0 - 1, jz1 + 1, cx, 0) for cx in E.CYL_X]
    jacket -= [zcyl(BOLT_BOSS_D, jz0 - 1, jz1 + 1, x, y) for x, y, _ in E.HEAD_BOLTS if y > 0]
    body = cut(body, jacket, "water jacket")

    # ---- crankcase ---------------------------------------------------------------------
    body = cut(body, box(WEB5_IN, WEB1_IN, -CRANK_SWING, CRANK_SWING, SUMP - 1, ZC), "crankcase below crank")
    faces = [WEB1_IN] + [v for x, w in MAIN[1:4] for v in (x + w / 2, x - w / 2)] + [WEB5_IN]
    bays = [(faces[i + 1], faces[i]) for i in range(0, len(faces), 2)]         # (rear, front) of each bay
    body = cut(body, [xcyl(2 * CRANK_SWING, a, b, 0, ZC) for a, b in bays], "crank bays")
    notch = [box(WEB1_IN - 0.3, X1 + 1, -CAP_W / 2, CAP_W / 2, SUMP - 1, ZC),
             box(X0 - 1, WEB5_IN + 0.3, -CAP_W / 2, CAP_W / 2, SUMP - 1, ZC)]
    body = cut(body, notch, "end cap slots")
    body = cut(body, xcyl(MAIN_HOUSING, X0 - 1, X1 + 1, 0, ZC), "main bearing bore")
    tap = CAP_BOLT_L - CAP_H + 5
    body = cut(body, [zcyl(CAP_BOLT.d + THREAD_DRAW, ZC - 0.5, ZC + tap, x, s * CAP_BOLT_Y)
                      for x, _ in MAIN for s in (-1, 1)], "main cap bolt holes")

    # ---- camshaft tunnel and followers -------------------------------------------------
    cam = [xcyl(CAM_SHAFT_CLEAR, WEB5_IN - 0.3, WEB1_IN + 0.3, E.CAM_Y, CAMZ),
           xcyl(CAM_BEARING_BORE, WEB1_IN - 0.3, X1 + 1, E.CAM_Y, CAMZ),        # front bearing, open to the front
           xcyl(CAM_BEARING_BORE, X0 + 8, WEB5_IN + 0.3, E.CAM_Y, CAMZ)]        # rear bearing, blind
    cam += [xcyl(CAM_LOBE_CLEAR, fx - CAM_LOBE_W / 2, fx + CAM_LOBE_W / 2, E.CAM_Y, CAMZ) for fx in E.FOLLOWER_X]
    body = cut(body, cam, "cam tunnel")
    body = cut(body, [zcyl(E.FOLLOWER_BORE, CAMZ, DECK + 1, fx, E.CAM_Y) for fx in E.FOLLOWER_X], "follower bores")

    # ---- cam-side openings: two windows and the lift pump ------------------------------
    y_out = pad_y0 - 1
    side = [box(wx - ww / 2, wx + ww / 2, y_out, E.CAM_Y, wz - WINDOW_H / 2, wz + WINDOW_H / 2)
            for wx, ww in side_openings()]
    side.append(ycyl(LIFT_PUMP_HOLE, y_out, E.CAM_Y, LIFT_PUMP_X, CAMZ))
    body = cut(body, side, "side openings")
    m6, m8 = hardware.metric("M6"), hardware.metric("M8")
    studs = [ycyl(m8.d + THREAD_DRAW, y_out, pad_y0 + 16, LIFT_PUMP_X + s * LIFT_PUMP_BOLT_X, CAMZ) for s in (-1, 1)]
    for wx, ww in side_openings():
        studs += [ycyl(m6.d + THREAD_DRAW, y_out, pad_y0 + 14, wx + sx * (ww / 2 + PAD_BORDER / 2),
                       wz + sz * (WINDOW_H / 2 + PAD_BORDER / 2)) for sx in (-1, 1) for sz in (-1, 1)]
    body = cut(body, studs, "side cover bolt holes")

    # ---- head face ---------------------------------------------------------------------
    body = cut(body, [zcyl(hardware.metric(t).d + THREAD_DRAW, DECK - HEAD_BOLT_DEPTH, DECK + 1, x, y)
                      for x, y, t in E.HEAD_BOLTS], "head bolt holes")
    water = []
    half = (WATER_SLOT_L - WATER_SLOT_W) / 2
    for sx in (188.0, 30.0, -30.0, -188.0):                                    # [G]
        water += [box(sx - half, sx + half, WATER_SLOT_Y - WATER_SLOT_W / 2, WATER_SLOT_Y + WATER_SLOT_W / 2,
                      jz1 - 1, DECK + 1),
                  zcyl(WATER_SLOT_W, jz1 - 1, DECK + 1, sx - half, WATER_SLOT_Y),
                  zcyl(WATER_SLOT_W, jz1 - 1, DECK + 1, sx + half, WATER_SLOT_Y)]
    water += [zcyl(WATER_HOLE_D, jz1 - 1, DECK + 1, hx, WATER_HOLE_Y) for hx in (112.0, 0.0, -112.0)]   # [G]
    body = cut(body, water, "water holes")
    body = cut(body, [box(s * NOTCH_X - NOTCH_W / 2, s * NOTCH_X + NOTCH_W / 2, DECK_RIGHT_Y - 1,
                          DECK_RIGHT_Y + NOTCH_DEPTH, DECK - SHELF_T - 1, DECK + 1) for s in (-1, 1)], "edge slots")

    # ---- core plug bores in the manifold-side wall -------------------------------------
    body = cut(body, [ycyl(CORE_PLUG_D, JACKET_LEFT_Y - 1, DECK_LEFT_Y + 1, px, DECK - CORE_PLUG_DROP)
                      for px in core_plug_x()], "core plug bores")
    return body


def core_plug_x():
    return (CORE_PLUG_PITCH, 0.0, -CORE_PLUG_PITCH)


def core_plug(px):
    """Cup plug in the left wall, open side out, rim just below the surface."""
    plug = features.cup_plug(CORE_PLUG_D - 0.1, CORE_PLUG_DEPTH)      # drawn 0.05 clear per side, really a press fit
    return Pos(px, DECK_LEFT_Y - CORE_PLUG_RECESS - CORE_PLUG_DEPTH, DECK - CORE_PLUG_DROP) * Rot(-90, 0, 0) * plug


def main_cap(i):
    """Main bearing cap i (0 = front). The rear cap fills its slot down to the sump face,
    because it carries the side seals and the sump gasket runs across it [M]."""
    x, w = MAIN[i]
    rear = i == len(MAIN) - 1
    h = -E.SUMP_FACE if rear else CAP_H
    body = box(x - w / 2, x + w / 2, -CAP_W / 2, CAP_W / 2, ZC - h, ZC)
    if not rear:
        low = body.edges().filter_by(Axis.X).filter_by(lambda e: abs(e.center().Z - (ZC - h)) < 1e-6)
        body = chamfer(low, 6)
    body -= xcyl(MAIN_HOUSING, x - w / 2 - 1, x + w / 2 + 1, 0, ZC)
    body -= [zcyl(CAP_BOLT.clearance("medium"), ZC - h - 1, ZC + 1, x, s * CAP_BOLT_Y) for s in (-1, 1)]
    if rear:   # bolt heads sit in counterbores at the same height as on the other caps
        body -= [zcyl(CAP_BOLT.hex_ac + 6, ZC - h - 1, ZC - CAP_H, x, s * CAP_BOLT_Y) for s in (-1, 1)]
    return body


def main(folder):
    print("cylinder block:")
    export.save("cylinder block", cylinder_block(), folder, tolerance=0.05)
    bolt = Rot(180, 0, 0) * fasteners.hex_bolt(CAP_BOLT.name, CAP_BOLT_L, threaded=False)   # head down, shank up
    n = 0
    for i, (x, _) in enumerate(MAIN):
        export.save(f"main cap {i + 1}", main_cap(i), folder)
        for s in (1, -1):
            n += 1
            export.save(f"main cap bolt {n}", Pos(x, s * CAP_BOLT_Y, ZC - CAP_H) * bolt, folder)
    for i, px in enumerate(core_plug_x(), 1):
        export.save(f"core plug {i}", core_plug(px), folder)

    # colours for the viewer: open "block.fsass" to see iron, steel and brass apart
    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"cylinder block": "#6f7479", "main cap": "#8b9096", "main cap bolt": "#c9ccd1", "core plug": "#c9a44a"}
    parts = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
              "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
              "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "block.fsass").write_text(json.dumps({"name": "300Tdi block v1", "parts": parts}, indent=1))

    rows, problems = export.check(folder)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
