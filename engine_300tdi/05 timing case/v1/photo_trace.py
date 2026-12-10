"""Where the timing case numbers come from: the picks made on photos, and what they give.

    python "engine_300tdi/05 timing case/v1/photo_trace.py"

Nothing here builds a part. It records the pixel positions read off each photo (viewed in the
browser with a pixel grid over it; no photo is stored in the project) and turns them into engine
coordinates: Y across (+ to the manifold side, which is the viewer's right when looking at the
front of the engine), Z up from the crank axis. timing.py and tdi300.py carry the results.

Photos
    T1  twinwoods4x4.com, "300TDI Cambelt & Timing Belt Kit" listing, IMG_5596 (1920 x 1440): the
        belt run with the front cover off, in the vehicle, taken from about 340 mm away. The
        only sharp one. The belt is slack and part off the pump gear, so only the gears and the
        two pulleys are read from it, not the belt's line.
    A   LandyZone thread 285234, attachment 90481 "rear timing cover fitted" (622 x 492): the
        timing gear housing bolted to the block, nothing in it, from the front.
    B   same thread, 90480 "block timing cover packing" (499 x 510): the housing gasket lying on
        the block's front face, crank and camshaft fitted, taken from below.
    F   same thread, 92518 "timing cover" (800 x 533): the front cover fitted, crank pulley on.
    G   same thread, 92517 "timing belt" (800 x 533): belt fitted (same engine as A, B and F).

How the scale was settled
    Every photo is taken at some angle, and they disagree by up to 8 % on how far the crank is
    from the camshaft compared with how far the camshaft is from the pump. What does not depend
    on the camera:
      - the gears: 48 teeth at 9.525 mm pitch is 145.5 mm on the pitch line, 144.2 over the tips;
      - T1 and G both show a gap of about 20 mm between the camshaft gear and the pump gear, so
        their centres are 166 mm apart (+/- 3);
      - the belt has 118 teeth, 1124 mm. timing.py lays the belt round the gears and pulleys and
        reports how far the tensioner has to sit from where the photo shows it.
    In T1 the camshaft is 203.4 mm from the crank when scaled by the camshaft gear's own diameter
    (less if the crank gear's front flange, which the pick was made on, stands proud of the other
    gears). Laid out at that scale, a belt round the gears and pulleys is 1130 mm; with the crank
    pick moved 3 mm for the proud flange it is 1124.0, the real belt. Sections 1 and 3 had put the
    camshaft at 206.5 mm (follower stack, +/- 8), which makes the belt 14 mm too long. So the
    camshaft was moved 5 mm down the follower line: 202.7 mm from the crank (tdi300.CAM_DROP2).
    The earlier doubt (two low photos that suggested 185 mm) is settled too: those were G and one
    like it, where the crank nose points at the camera and hides where its gear is.
    Each of A, B and F is then fitted to the engine with a straight-line (affine) map through
    points whose engine positions are already known. The fits leave 3 to 8 mm, which is the
    accuracy of everything below.
"""
import math

import numpy as np

K = (0.0, 0.0)                      # crank axis
C = (-94.9, 179.1)                  # camshaft axis (tdi300.CAMSHAFT_Y, CAMSHAFT_Z)
PITCH = 9.525
GEAR_TIP_D = 48 * PITCH / math.pi - 2 * 0.686

# ---- T1 ------------------------------------------------------------------------------------------
T1 = {"crank gear front flange (centre of the disc)": (1612, 1299), "camshaft gear (centre of the tooth-tip circle)": (1177, 531),
      "pump hub nut": (457, 525), "left pulley (tensioner)": (1249, 1071), "right pulley (idler)": (1567, 934)}
T1_CAM_GEAR_TIPS = (620.7, 630.5)   # the tooth-tip circle across and up-down, px
T1_GEAR_GAP = 101                   # px between the tooth tips of the pump gear and the camshaft gear
T1_PULLEY_D = {"left pulley (tensioner)": 285, "right pulley (idler)": 262}     # px over the front rim
# ---- A -------------------------------------------------------------------------------------------
A_ANCHOR = {"crank seal": (470, 379), "camshaft seal": (345, 151), "pump opening": (153, 146), "idler stud": (461, 263), "tensioner bolt hole": (362, 304)}
A_RAIL = [(98, 22), (275, 22.7), (432, 68.4), (469.4, 128.3), (504.7, 189.1), (528.7, 296.4), (520, 464), (365, 440), (301.3, 361.5), (241, 292),
          (144.2, 253.9), (38.4, 193.4), (33.2, 100.3)]                          # the thirteen holes round the cover joint, clockwise from the top left
A_BOLTS = {"housing bolt, above the camshaft": (313, 64), "housing bolt, between the gears": (249, 126), "housing bolt, right": (512, 252),
           "housing bolt, by the tensioner": (328, 298), "outside lug, right": (513, 156), "outside lug, lower left": (278, 386),
           "outside lug, lower right": (584, 448), "empty boss, left (the long cover bolt)": (231, 197), "empty boss": (322, 228),
           "empty boss, right of it": (382, 250)}
A_PUMP_STUDS = [(175, 92), (97, 155), (187, 190)]
A_SIZES = {"pump opening": 79, "raised ring round it": 127, "recess round that": 183, "camshaft seal housing": 83, "idler pad": 52,
           "tensioner pad, across": 62, "tensioner pad, up-down": 71, "spacer on the crank nose": 94, "crank seal housing": 97}   # px
A_EDGES = {"bottom edge, left end": (349, 480), "bottom edge, right end": (560, 483), "rail, right of the crank": (545, 380), "rail corner, top": (300, 22),
           "rail corner, right": (541, 255), "oil passage, start": (268, 318), "oil passage, bend": (318, 312), "oil passage, end": (330, 345)}
# ---- B -------------------------------------------------------------------------------------------
B_MATCH = [((276, 369), K), ((142.9, 128.8), C)]        # crank: the main cap joint line; camshaft: midway between the thrust plate bolts
B_HOLES = {"top left (slave stud in it)": (116, 40), "left 1": (46, 100), "left 2": (29, 183), "left 3": (28, 275), "left 4": (57, 374), "left 5": (116, 402),
           "left 6 (larger)": (149, 433), "top": (233, 68), "right 1": (322, 133), "right 2": (322, 169), "right 3": (322, 227), "lower right": (400, 444),
           "tongue 1": (112, 201), "tongue 2": (177, 224), "tongue 3": (112, 276)}
B_TO_A = {"top left (slave stud in it)": "housing bolt, above the camshaft", "left 1": "housing bolt, between the gears",
          "left 2": "empty boss, left (the long cover bolt)", "left 3": 10, "left 4": "outside lug, lower left", "left 6 (larger)": 8, "top": 3,
          "right 1": "outside lug, right", "right 2": 5, "right 3": "housing bolt, right", "lower right": "outside lug, lower right",
          "tongue 1": "empty boss", "tongue 2": "empty boss, right of it", "tongue 3": "housing bolt, by the tensioner"}
B_OTHER = {"oil hole at the end of the kidney slot": (100.6, 236), "thrust plate bolt, left": (95.6, 127.9), "thrust plate bolt, right": (190.2, 129.6),
           "kidney slot a": (50, 262), "kidney slot b": (62, 240), "kidney slot c": (85, 228)}
B_OUTER = [(110, 30), (190, 40), (252, 62), (315, 118), (333, 128), (335, 235), (375, 345), (412, 440), (415, 470), (480, 470), (480, 492),
           (160, 482), (100, 420), (45, 385), (16, 280), (17, 185), (35, 100), (60, 62)]
# ---- F -------------------------------------------------------------------------------------------
F_BOLTS = {1: (143.8, 53), 2: (324.7, 52.1), 3: (467.5, 101.5), 4: (500.5, 157.4), 5: (530.7, 210), 13: (83.8, 136.8), 12: (104.4, 231.5),
           11: (217, 282.4), 10: (308.6, 313), 9: (364.5, 366.6), 8: (417.1, 425.2)}       # cover bolts, numbered as the rail holes of A
F_INSIDE_BOLT = (293.5, 228.3)       # the fourteenth cover bolt, inside the outline
F_OTHER = {"pump access plate, centre": (199.7, 168.8), "access plate bolt a": (147, 156), "access plate bolt b": (234.9, 131.3), "access plate bolt c": (211.1, 220.1),
           "fan hub, centre": (405.7, 168.8), "belt tensioner pulley on the cover": (268.3, 281.9), "round boss between that and the crank": (410, 313),
           "crank pulley bolt": (520.2, 386.3)}
F_SIZES = {"access plate": 92, "fan hub bolt circle": 67, "pulley on the cover": 75}       # px


def affine(pairs):
    a = np.array([[x, y, 1.0] for (x, y), _ in pairs])
    b = np.array([d for _, d in pairs])
    return np.linalg.lstsq(a, b, rcond=None)[0]


def put(m, p):
    return tuple(round(float(v), 1) for v in np.array([p[0], p[1], 1.0]) @ m)


def layout():
    """Gear and pulley centres from T1, in the frame set by the crank and the camshaft."""
    k, c = T1["crank gear front flange (centre of the disc)"], T1["camshaft gear (centre of the tooth-tip circle)"]
    px = math.hypot(c[0] - k[0], c[1] - k[1])
    by_gear = GEAR_TIP_D / (sum(T1_CAM_GEAR_TIPS) / 2)
    print(f"T1: camshaft to crank {px:.0f} px = {px * by_gear:.1f} mm scaled by the camshaft gear ({1 / by_gear:.3f} px/mm); the model has {math.hypot(*C):.1f}")
    print(f"T1: gap between the two big gears {T1_GEAR_GAP * by_gear:.1f} mm, so pump to camshaft {GEAR_TIP_D + T1_GEAR_GAP * by_gear:.1f} mm")
    s = math.hypot(*C) / px
    e1 = ((c[0] - k[0]) / px, (c[1] - k[1]) / px)                 # along crank -> camshaft, image
    e2 = (e1[1], -e1[0])                                          # toward the pump side, image (y is down)
    f1 = (C[0] / math.hypot(*C), C[1] / math.hypot(*C))
    f2 = (-f1[1], f1[0])
    out = {}
    for name, p in T1.items():
        d = (p[0] - k[0], p[1] - k[1])
        along, across = (d[0] * e1[0] + d[1] * e1[1]) * s, (d[0] * e2[0] + d[1] * e2[1]) * s
        out[name] = (round(along * f1[0] + across * f2[0], 1), round(along * f1[1] + across * f2[1], 1))
        print(f"T1: {name:48s} {out[name]}")
    for name, d in T1_PULLEY_D.items():
        print(f"T1: {name} is {d * by_gear:.1f} mm over its front rim (nearer the camera than the gears, so a little less)")
    ang = math.degrees(math.atan2(T1["pump hub nut"][1] - c[1], T1["pump hub nut"][0] - c[0]) - math.atan2(k[1] - c[1], k[0] - c[0]))
    print(f"T1: angle crank - camshaft - pump {ang % 360:.1f} degrees (A gives 118.6)")
    return out


def main():
    t1 = layout()
    pump, idler, tensioner = t1["pump hub nut"], t1["right pulley (idler)"], t1["left pulley (tensioner)"]
    print(f"\nused: pump {pump}, idler {idler}, tensioner {tensioner}: T1, turned and scaled so its crank and camshaft land on the model's")

    ma = affine(list(zip(A_ANCHOR.values(), (K, C, pump, idler, tensioner))))
    print("\nA fitted through five centres; what is left at each:")
    for (name, p), want in zip(A_ANCHOR.items(), (K, C, pump, idler, tensioner)):
        got = put(ma, p)
        print(f"   {name:22s} {got}  wanted {want}")
    sx, sy = math.hypot(*ma[0]), math.hypot(*ma[1])
    print(f"   {sx:.3f} mm per px across, {sy:.3f} up-down")
    rail = [put(ma, p) for p in A_RAIL]
    print("A: cover joint holes 1 to 13:", rail)
    bolts = {name: put(ma, p) for name, p in A_BOLTS.items()}
    for name, p in bolts.items():
        print(f"A: {name:42s} {p}")
    studs = [put(ma, p) for p in A_PUMP_STUDS]
    cy, cz = sum(p[0] for p in studs) / 3, sum(p[1] for p in studs) / 3
    print("A: pump studs", studs, "centre", (round(cy, 1), round(cz, 1)), "on a circle of", round(2 * sum(math.hypot(p[0] - cy, p[1] - cz) for p in studs) / 3, 1), "mm")
    for name, d in A_SIZES.items():
        print(f"A: {name:28s} {d * (sx + sy) / 2:.0f} mm")
    for name, p in A_EDGES.items():
        print(f"A: {name:28s} {put(ma, p)}")

    pairs = list(B_MATCH)
    for name, key in B_TO_A.items():
        pairs.append((B_HOLES[name], rail[key - 1] if isinstance(key, int) else bolts[key]))
    mb = affine(pairs)
    print("\nB fitted through the crank, the camshaft and fourteen holes that A also shows; what is left:")
    for (p, want), name in zip(pairs, ["crank", "camshaft"] + list(B_TO_A)):
        got = put(mb, p)
        print(f"   {name:30s} {got}  A says {want}  ({math.hypot(got[0] - want[0], got[1] - want[1]):.0f} mm)")
    print("B: the one hole A does not show (left 5):", put(mb, B_HOLES["left 5"]))
    for name, p in B_OTHER.items():
        print(f"B: {name:40s} {put(mb, p)}")
    print("B: gasket outline:", [put(mb, p) for p in B_OUTER])

    pairs = [(p, rail[n - 1]) for n, p in F_BOLTS.items()] + [(F_INSIDE_BOLT, bolts["empty boss, left (the long cover bolt)"])]
    mf = affine(pairs)
    print("\nF fitted through eleven cover bolts and the one inside the outline; what is left:")
    for p, want in pairs:
        got = put(mf, p)
        print(f"   {got}  wanted {want}  ({math.hypot(got[0] - want[0], got[1] - want[1]):.0f} mm)")
    fx, fy = math.hypot(*mf[0]), math.hypot(*mf[1])
    for name, p in F_OTHER.items():
        print(f"F: {name:40s} {put(mf, p)}")
    for name, d in F_SIZES.items():
        print(f"F: {name:28s} {d * (fx + fy) / 2:.0f} mm")


if __name__ == "__main__":
    main()
