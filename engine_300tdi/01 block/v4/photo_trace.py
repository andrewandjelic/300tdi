"""Where block v4's sump-face and rear-face numbers come from: the picked pixels and the camera fits.

    python "engine_300tdi/01 block/v4/photo_trace.py"

It prints every traced position and writes cameras.json (the fitted viewpoints, so render.py can
show the model from where each photo was taken). Nothing here is needed to build the block: the
results were copied by hand into tdi300.py and block.py.

Photos (pixels are of the full-size picture):
    U1  LandyZone thread 285234 "Defender 90 300Tdi Engine Rebuild", attachment "Crank in block"
        (90478), 533 x 800: the sump face square on, crank and main caps fitted, front at the top
    U2  same thread, "Oil pickup and return" (90495), 533 x 800: the same with the pickup fitted
    R1  LandyZone thread 190217 "300tdi rear crank oil seal how to", IMG-20120607-00302, 1600 x 1200:
        rear of the engine, flywheel off, new seal housing pushed on (no bolts yet)
    R2  same thread, IMG-20120607-00301: the same with the seal housing off
    R3  same thread, IMG-20120607-00304: the whole flywheel housing, seal housing bolted up
    (R1 to R3 are in engine_300tdi/reference/rear face/.)

Method
    Underside: a camera is fitted to the six cap bolts of mains 2 to 4, whose spacing along the
    engine is known from the head gasket (110.9 mm). The spacing across the engine is not known,
    so it is tried from 84 to 98 mm; 91 fits best by a clear margin for any lens. Other pixels
    are then projected onto the sump face. U2 is fitted to the rail holes found in U1.
    Rear: the only catalogue size in view is the crank flange the seal runs on, 98.4 mm. R1 is
    fitted to the eight flywheel bolt holes (equally spaced, circle unknown), the flange rim and
    the left-right symmetry of the seal housing. R2 and R3 are then fitted to that bolt pattern,
    which checks it twice more. A flat round thing seen at an angle fits two mirror-image camera
    positions; the camera is held above and to the right of the crank, which is where it was
    (the far wall of each bolt hole shows on its lower left).
    No lens data came with the photos, so each fit is repeated for a short, middling and long
    lens; the results move by 1 to 2 mm.
"""
import json
import pathlib
import sys

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
import tdi300 as E  # noqa: E402
from phototrace import fit, look_at, solve_bounded  # noqa: E402

CAMERAS = {}


def remember(name, cam, size, x_offset=0.0):
    """Keep a fitted viewpoint in engine coordinates (Z absolute) for render.py."""
    eye, ahead = cam.ray((size[0] / 2, size[1] / 2))
    _, up_px = cam.ray((size[0] / 2, size[1] / 2 - 100))
    up = up_px - ahead * np.dot(up_px, ahead) / np.dot(ahead, ahead)
    shift = np.array([x_offset, 0.0, E.CRANK_Z])
    CAMERAS[name] = {"position": list(np.round(eye + shift, 1)), "target": list(np.round(eye + shift + 500 * ahead / np.linalg.norm(ahead), 1)),
                     "up": list(np.round(up / np.linalg.norm(up), 4)),
                     "angle": round(float(2 * np.degrees(np.arctan(size[1] / 2 / cam.f))), 2)}


# =============================================================== underside
U_SIZE = (533, 800)
MAIN_STEP = (E.CYL_X[0] + E.CYL_X[1]) / 2          # mains 2 and 4 from the centre main [G]
Z_HEADS, Z_SUMP = -75.0, E.SUMP_FACE               # cap bolt heads [E], sump face
U1_CAPS = {2: ((200.8, 274.2), (353.6, 264.4)), 3: ((214.0, 461.9), (362.4, 448.2)), 4: ((225.3, 636.7), (370.7, 622.0))}
U1_CAP1 = ((187.6, 80.8), (342.8, 73.5))
U1 = {  # dark-blob centres found in the picture itself, then checked by eye
    "L1": (58.9, 185.1), "L2": (69.4, 295.5), "L3": (78.9, 403.3), "L4": (86.9, 508.5), "L5": (96.3, 610.8), "L6": (102.1, 710.9),
    "R1": (475.4, 154.4), "R2": (477.9, 262.3), "R3": (480.9, 367.0), "R4": (483.7, 470.8), "R5": (488.2, 570.0),
    "R6": (489.4, 669.5), "R7": (493.3, 766.1),
    "small hole front L": (82.8, 81.8), "small hole front R": (444.2, 58.5),
    "large hole front L": (111.7, 123.6), "large hole front R": (421.6, 102.9),
    "large hole rear L": (164.3, 786.7), "large hole rear R": (448.7, 758.1),
    "oil return port": (135.9, 471.3), "oil return bolt a": (133.2, 434.5), "oil return bolt b": (139.1, 501.9),
    "mouth edge L": (88.0, 180.0), "mouth edge L 2": (98.0, 294.0), "mouth edge R": (463.0, 294.0),
    "rail outer L": (45.0, 250.0), "rail outer R": (509.0, 294.0), "mouth front edge": (110.0, 152.0),
    "block front face": (50.0, 61.0),
}
U2_RAIL = {"L1": (58.0, 252.9), "L2": (68.2, 348.7), "L3": (76.9, 440.5), "L4": (84.7, 529.2), "L5": (92.8, 614.5), "L6": (99.2, 697.7),
           "R1": (417.9, 231.6), "R2": (419.1, 323.1), "R3": (422.4, 412.4), "R4": (424.1, 499.8), "R5": (424.0, 585.5),
           "R6": (425.7, 665.0), "R7": (428.0, 741.8)}
U2 = {"housing front a": (121.2, 57.2), "housing front b": (230.8, 53.0), "housing front c": (336.2, 48.6),
      "housing corner L": (49.4, 133.7), "housing corner R": (414.1, 116.8), "small hole front L": (79.2, 165.5),
      "small hole front R": (389.8, 149.8), "large hole front L": (103.6, 201.3), "large hole front R": (370.6, 186.9),
      "L7": (109.9, 782.3), "large hole rear L": (154.0, 757.5), "large hole rear R": (391.0, 736.8),
      "rear corner bolt R": (378.4, 785.0)}
U2_REAR_CAP = ((215.2, 787.6), (335.0, 774.8))


def underside():
    print("UNDERSIDE (X along the engine, Y across, on the sump face)")

    def known(pitch):
        k = []
        for i, (left, right) in U1_CAPS.items():
            x = (3 - i) * MAIN_STEP
            k += [((x, -pitch / 2, Z_HEADS), left), ((x, pitch / 2, Z_HEADS), right)]   # picture left is the cam side
        return k

    world = None
    for f in (650.0, 900.0, 1260.0):                       # 18, 25 and 35 mm on the camera the thread's other photos name
        start = np.array([np.pi, 0, 0, 0, 0, f / 1.7])
        trials = [(p, fit(known(p), U_SIZE, f0=f, free_f=False, start=start)) for p in np.arange(84.0, 99.0)]
        pitch, (rms, cam, _) = min(trials, key=lambda t: t[1][0])
        c1 = [cam.on_plane(uv, z=Z_HEADS) for uv in U1_CAP1]
        print(f"  lens {f:.0f} px: cap bolt pitch {pitch:.0f} mm fits best ({rms:.2f} px; 87 mm gives "
              f"{dict(trials)[87.0][0]:.1f}, 95 mm {dict(trials)[95.0][0]:.1f}); front main at X {np.mean([c[0] for c in c1]):.1f}, "
              f"its bolts {c1[1][1] - c1[0][1]:.1f} apart")
        if f == 900.0:
            rms, cam, _ = fit(known(E.CAP_BOLT_PITCH), U_SIZE, f0=f, free_f=False, start=start)
            world = {k: cam.on_plane(uv, z=Z_SUMP) for k, uv in U1.items()}
            remember("underside U1", cam, U_SIZE)
    for k, q in world.items():
        print(f"    U1 {k:20s} X {q[0]:7.1f}  Y {q[1]:7.1f}")
    print("    side pitch, cam side:", np.round(-np.diff([world[f"L{i}"][0] for i in range(1, 7)]), 1),
          " manifold side:", np.round(-np.diff([world[f"R{i}"][0] for i in range(1, 8)]), 1))
    k2 = [((world[k][0], world[k][1], Z_SUMP), uv) for k, uv in U2_RAIL.items()]
    rms, cam2, _ = fit(k2, U_SIZE, f0=900.0, free_f=False, start=np.array([np.pi, 0, 0, 0, 0, 900 / 1.45]))
    print(f"  U2 fitted to the 13 rail holes of U1: {rms:.2f} px")
    for k, uv in U2.items():
        q = cam2.on_plane(uv, z=Z_SUMP)
        print(f"    U2 {k:20s} X {q[0]:7.1f}  Y {q[1]:7.1f}")
    rc = [cam2.on_plane(uv, z=Z_HEADS) for uv in U2_REAR_CAP]
    print(f"    U2 rear cap bolts at X {rc[0][0]:.1f} and {rc[1][0]:.1f}, {rc[1][1] - rc[0][1]:.1f} apart "
          f"(U1 puts the one it shows at about -227); tdi300.MAIN_X[4] = {E.MAIN_X[4]}")


# =============================================================== rear
R_SIZE = (1600, 1200)
FLANGE_R = E.CRANK_FLANGE_D / 2
PXMM = 3.5                       # rough picture scale, to weigh mm errors against pixel errors
EYE_LO, EYE_HI = [-900, -450, 0, -150, -150, -0.7], [-150, 0, 500, 150, 150, 0.7]   # camera behind, right of and above the crank
# flywheel bolt holes, going round anticlockwise in the picture from the upper left one, with a weight
R1_HOLES = [((668.8, 513.1), 1), ((663.1, 621.9), 1), ((736.9, 711.5), 1), ((852.3, 732.3), 1),
            ((945.8, 674.6), 1), ((954.6, 566.9), 1), ((878.5, 473.1), 0.4), ((760.0, 452.7), 0.4)]   # last two are half hidden by the seal
R1_RIM = [(631.2, 600.0), (651.5, 662.3), (693.8, 716.2), (755.4, 748.8), (832.3, 758.5), (638.1, 539.2), (666.9, 489.2)]
R1_HOUSING = {"top": (796.0, 295.5), "UL": (519.5, 438.0), "UR": (1092.0, 502.5), "LL": (507.0, 719.5), "LR": (1104.5, 798.0)}
R2_HOLES = [((555.8, 384.5), 1), ((562.1, 493.6), 1), ((640.9, 574.8), 1), ((752.1, 593.6), 1),
            ((836.4, 533.6), 1), ((841.8, 426.4), 1), ((759.1, 331.5), 1), ((638.5, 315.5), 1)]
R2_RIM = [(530.0, 351.7), (519.6, 414.2), (525.8, 476.7), (550.8, 530.8), (596.7, 572.5)]
R2_BLOCK_HOLES = {"top": (706.3, 117.9), "UL": (471.7, 264.2), "LR": (998.8, 566.3)}     # the other two hold guide pins
R2_SLOT_CORNERS = ((502.9, 405.8), (955.0, 441.3))        # small square reliefs where the rear cap slot meets the joint face
R2 = {"hole level with crank, cam side": (1030.0, 437.1), "hole level with crank, manifold side": (432.1, 399.6),
      "tab top": (709.0, 78.4), "tab left edge": (677.4, 117.9), "tab right edge": (745.8, 117.9),
      "upper lug tip": (1044.6, 280.8), "middle lug tip": (1088.3, 435.0), "lower lug tip": (1059.0, 572.5),
      "between upper and middle lug": (988.0, 351.7), "between middle and lower lug": (1009.0, 497.5),
      "lowest machined face seen a": (934.0, 662.0), "lowest machined face seen b": (396.7, 609.2)}
R3_HEADS = {"top": (778.5, 353.0), "UL": (627.9, 425.8), "UR": (936.1, 465.2), "LL": (617.9, 592.4), "LR": (949.7, 651.5)}
R3_HOLES = [(683.0, 492.4), (680.0, 563.6), (721.8, 618.2), (790.6, 636.4), (846.1, 598.5), (851.2, 530.3), (807.3, 468.2), (734.5, 451.5)]
R3 = {"upper, manifold side": (630.0, 248.2), "upper, cam side (large socket head)": (1033.0, 330.0),
      "cam side": (1096.7, 508.8), "lower, cam side": (1072.4, 696.7), "manifold side": (517.9, 430.0),
      "lower, manifold side": (514.8, 596.7)}
SEAL = dict(zip(("top", "UL", "UR", "LL", "LR"), E.REAR_SEAL_BOLTS))


def ring(cam, holes, x, r, phase):
    """Pixel errors of eight equally spaced holes on a circle of radius r in the plane X = x."""
    out = []
    for k, (uv, w) in enumerate(holes):
        a = phase - k * np.pi / 4
        out += list(w * (cam.project(np.array([x, r * np.cos(a), r * np.sin(a)]))[0] - np.array(uv)))
    return out


def rear():
    print("\nREAR (Y across, Z above the crank; x = 0 on the END of the crank flange, + toward the block)")
    cam_of = lambda p, f: look_at(p[0:3], [0.0, p[3], p[4]], p[5], f, R_SIZE)

    def r1(p, f):
        cam = cam_of(p, f)
        res = ring(cam, R1_HOLES, 0.0, p[6], p[7])
        res += [PXMM * (np.hypot(*cam.on_plane(uv, x=0.0)[1:]) - FLANGE_R) for uv in R1_RIM]
        h = {k: cam.on_plane(uv, x=p[8]) for k, uv in R1_HOUSING.items()}
        res += [PXMM * v for v in (h["top"][1], h["UL"][1] + h["UR"][1], h["UL"][2] - h["UR"][2],
                                   h["LL"][1] + h["LR"][1], h["LL"][2] - h["LR"][2])]
        return np.array(res), cam, h

    for f in (1200.0, 1450.0, 1700.0):
        rms, p = solve_bounded(lambda q: r1(q, f)[0], EYE_LO + [30, 0, -10], EYE_HI + [55, np.pi / 4, 40])
        _, cam, h = r1(p, f)
        eye = cam.position()
        print(f"  R1 lens {f:.0f} px: {rms:.2f} px; flywheel bolt circle {2 * p[6]:.1f}; camera {np.degrees(np.arctan2(np.hypot(eye[1], eye[2]), -eye[0])):.0f} deg off the crank axis; "
              + "; ".join(f"{k} ({q[1]:.1f}, {q[2]:.1f})" for k, q in h.items()))
    print("     adopted, made symmetrical:", E.REAR_SEAL_BOLTS, " flywheel bolt circle", E.FLYWHEEL_BOLT_PCD)
    print("     the fit puts the housing's bolt faces 10 mm or more behind the flange end, at the limit it was given;")
    print("     that depth is weakly held, and each 10 mm of it moves the heights by about 4 mm")

    rb = E.FLYWHEEL_BOLT_PCD / 2

    def r2(p, f):
        cam = cam_of(p, f)
        res = ring(cam, R2_HOLES, 0.0, rb, p[6])
        res += [0.5 * PXMM * (np.hypot(*cam.on_plane(uv, x=0.0)[1:]) - FLANGE_R) for uv in R2_RIM]
        for k, uv in R2_BLOCK_HOLES.items():
            res += list(cam.project(np.array([p[7], *SEAL[k]]))[0] - np.array(uv))
        a, b = (cam.on_plane(uv, x=p[7]) for uv in R2_SLOT_CORNERS)
        res += [PXMM * (a[2] - 1.5), PXMM * (b[2] - 1.5), PXMM * (a[1] + b[1])]     # both at the joint face, either side of the crank
        return np.array(res), cam

    for f in (1200.0, 1450.0, 1700.0):
        rms, p = solve_bounded(lambda q: r2(q, f)[0], EYE_LO + [0, 5], EYE_HI + [np.pi / 4, 60])
        _, cam = r2(p, f)
        a, b = (cam.on_plane(uv, x=p[7]) for uv in R2_SLOT_CORNERS)
        print(f"  R2 lens {f:.0f} px: {rms:.2f} px; flange end {p[7]:.1f} mm behind the block's rear face; rear cap slot {a[1] - b[1]:.1f} wide")
        if f == 1450.0:
            for k, uv in R2.items():
                q = cam.on_plane(uv, x=p[7])
                print(f"    R2 {k:38s} Y {q[1]:7.1f}  Z {q[2]:7.1f}")
            remember("rear R2", cam, R_SIZE, x_offset=E.BLOCK_REAR_X - p[7])

    gap = E.BLOCK_REAR_X - E.CRANK_FLANGE_END_X                # flange end behind the rear face
    x_heads = gap - 13.0                                       # seal housing bolt heads [E]

    def r3(p, f):
        cam = look_at(p[0:3], [0.0, p[3], p[4]], p[5], f, R_SIZE)
        res = ring(cam, [(uv, 1) for uv in R3_HOLES], 0.0, rb, p[6])
        for k, uv in R3_HEADS.items():
            res += list(cam.project(np.array([x_heads, *SEAL[k]]))[0] - np.array(uv))
        return np.array(res), cam

    for f in (1200.0, 1450.0, 1700.0):
        rms, p = solve_bounded(lambda q: r3(q, f)[0], [-1500, -600, -100, -150, -150, -0.7, 0], [-150, 300, 700, 150, 150, 0.7, np.pi / 4])
        _, cam = r3(p, f)
        print(f"  R3 lens {f:.0f} px: {rms:.2f} px on the same pattern. Flywheel housing bolts (heads taken 20 mm behind the block face):")
        for k, uv in R3.items():
            q = cam.on_plane(uv, x=gap - 20.0)
            print(f"    R3 {k:38s} Y {q[1]:7.1f}  Z {q[2]:7.1f}")
    print("     adopted:", E.FLYWHEEL_HOUSING_BOLTS)


if __name__ == "__main__":
    underside()
    rear()
    (HERE / "cameras.json").write_text(json.dumps(CAMERAS, indent=1))
    print("\nwrote cameras.json:", ", ".join(CAMERAS))
