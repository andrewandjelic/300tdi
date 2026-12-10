"""Where the cylinder head's dimensions come from: pixel picks on photos, and what they give.

    python "engine_300tdi/04 head/v1/photo_trace.py"

Nothing here is read by the generator; it prints the numbers that were copied into tdi300.py and
head.py, so each can be traced back to a photo. No photo is stored: each was looked at in the
browser and picked there (a pixel grid laid over it, or dark blobs found on a canvas).

H1  LandyZone thread 285234, attachment 73320: the head's bottom face, square-on, 800 x 533.
    Manifold side at the top of the picture, front of the engine at the left (it is seen from
    below). The 18 head bolt holes are known from the gasket, so they give the scale everywhere:
    the lens squeezes the ends of the picture by about 5 %, hence the piecewise map below.
H2  A seller's photo of a new bare head from straight above (made-in-china.com, "Cunch", 1445 x
    1445). Manifold side at the top. Scale from the same bolt holes: 2.72 px/mm along, 2.70 across,
    on the top faces; things lower down read about 3 % small. Front of the engine at the right.
H3  british4wd.com.au, ERR5027, third picture: the bottom face of a new head with its valves in,
    square-on. Picked on a screenshot at 0.56 of the picture's size: 1.826 px/mm.
H4  The manifold gasket ERR3785 lying flat (brookwell.co.uk, 964 x 295): ports and stud holes.
H5  british4wd.com.au, ERR5027, second picture: the manifold side seen from above it.
H6  british4wd.com.au, ERR5027, first picture: the cam side seen from above it, valves in.
"""
import sys
import pathlib

sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "tdi300.py").is_file())))
import tdi300 as E  # noqa: E402

# ---------------- H1: bottom face ----------------------------------------------------------------
# head bolt holes: centre of each dark blob, px, front to rear
H1_ROW_47 = ((48.4, 175.8), (208.9, 173.4), (381.7, 172.1), (556.7, 173.3), (722.9, 176.4))     # Y = +47
H1_ROW_51 = ((45.0, 327.0), (205.0, 329.0), (381.0, 331.0), (559.0, 331.0), (724.0, 330.0))     # Y = -51.5
H1_ROW_64 = ((127.5, 147.1), (294.8, 144.4), (469.3, 144.1), (640.8, 146.7))                    # Y = +64.5
H1_ROW_103 = ((123.0, 407.0), (289.0, 411.0), (472.0, 412.0), (642.0, 411.0))                   # Y = -103
H1_PUSHROD_HOLES = ((81, 360), (167, 361), (244, 362), (335, 364), (426, 364), (518, 364), (597, 363), (686, 363))   # about 21 px across
H1_SLOTS = ((123, 366), (288, 369), (472, 370), (642, 369))                                     # 16 x 23 px, between the pushrod holes
H1_WATER_TRIANGLES = ((381, 296.5), (558, 297))                                                 # about 34 px across; a third is under soot
H1_WATER_SLOTS = ((91, 156), (333, 152), (430, 152), (677, 155))                                # about 30 x 23 px, manifold side
# valve pockets: left and right edge of the outer ring, top and bottom edge; port 5 only its right edge
H1_POCKETS = {1: (61.3, 122.7, 200.5, 267.9), 2: (132.8, 198.3, 198.6, 270.0), 3: (227.7, 295.1, 198.6, 266.8),
              4: (306.9, 372.9, 199.6, 267.9), 6: (479.1, 548.7, 198.6, 267.3), 7: (577.4, 644.2, 199.6, 270.0),
              8: (656.5, 717.9, 201.8, 268.7)}
H1_SOOTY = (1, 4, 5, 8)                                                                         # black ports: exhaust
H1_NOZZLE_HOLES = ((126, 256), (472, 256))                                                      # round, 11 to 12 px, cylinders 1 and 3
H1_GLOW_HOLES = ((117, 272), (299, 272), (463, 273))                                            # 9 x 15 px, cylinders 1, 2, 3
H1_EDGES = {"front": 28, "rear": 764, "manifold side": 126, "cam side (lowest point seen)": 425}

# ---------------- H2: top, straight down ------------------------------------------------------------
H2_ROW_47 = (128.8, 425.6, 727.5, 1023.1, 1312.5)        # x of each hole, y about 483.5
H2_ROW_64 = (276.9, 576.9, 875.0, 1170.0)                # y about 433
H2_ROW_103 = (283.8, 571.3, 873.1, 1156.3)               # y about 888 (their seats are well below the top)
H2_PAD_BIG_HOLES = ((128.8, 748), (422.5, 748), (725.3, 749), (1025.0, 749), (1315.6, 752))     # head bolts of the -51.5 row, in the pads
H2_PAD_SMALL_HOLES = ((130.0, 669), (424.4, 671), (727.0, 673), (1025.0, 673), (1315.6, 680))   # pedestal studs
H2_PADS = {"width px": 72, "y from": 632, "y to": 789}
H2_GUIDES = ((216.3, 587), (344.4, 587), (511.3, 587), (638.1, 587), (812.5, 589), (939.4, 589), (1105.0, 590), (1230.0, 590))
H2_PUSHROD_HOLES = ((363.1, 764), (491.3, 764), (649.4, 764), (796.9, 765), (1078.0, 765))      # the ones seen whole, in the floor of the rocker chamber
H2_INJECTOR_BORES = ((269.4, 729), (571.3, 729))                                                # in the scallops of the cam-side rail
H2_RAIL = {"head edge, manifold side": 398, "rail outer, manifold side": 495, "rail inner, manifold side": 520,
           "scallop, innermost": 695, "rail at the bulges": (789, 811), "head edge, cam side": 920, "bosses, cam side": 955}
H2_ENDS = {"head": (72, 1387), "rocker chamber inside": (100, 1365)}
# close-up of one scallop (cylinder 3) and the pads each side of it
H2_SCALLOP = {"pad stud holes": ((424.8, 669.5), (725.9, 670.0)), "joint face at the apex, chamber side": 681.0, "joint face at the apex, injector side": 709.2,
              "limbs, chamber side x": (517.7, 621.0), "limbs, injector side x": (536.5, 603.8), "joint face along the cam side": (791, 810),
              "pushrod holes": ((494.2, 764.0), (648.5, 764.6)), "injector bore mouth": (569.4, 727.0), "clamp stud hole": (571.0, 764.6)}

# ---------------- H3: bottom face of a new head (screenshot px) -----------------------------------------
H3_ROWS = {"Y +47": 100.5, "Y -51.5": 280.4}
H3_VALVES = ((88, 175), (288, 377), (493, 581), (693, 780))      # x of each pair, y about 172; heads 67 px (exhaust) and 72 px (inlet) across
H3_NOZZLE_HOLES = ((131, 193), (331, 195), (540, 195), (735, 195))
H3_GLOW_HOLES = ((126, 217), (342, 217), (530, 217), (745, 217))
H3_CAM_EDGE = {"between the lugs": 345, "lug tips": 408}

# ---------------- H4: manifold gasket (px) -----------------------------------------------------------
H4_PORTS = (143.3, 242.9, 339.4, 439.8, 537.1, 635.9, 730.2, 824.5)         # y about 100
H4_STUDS_TOP = (178.8, 296.4, 417.1, 552.9, 673.6, 786.0)                   # y about 41
H4_STUDS_BOTTOM = ((94.3, 157.0), (286.6, 145.6), (490.3, 156.0), (690.2, 141.8), (873.5, 149.4))

# ---------------- H5: manifold side from above (px of the 1600 x 662 picture) -------------------------
H5 = {"ports": 535.5, "top studs": 464.0, "bottom studs": 599.0, "top of the manifold face": 446.0, "bottom edge": 635.0,
      "bolt holes, Y +64.5 row": 400.3, "bolt holes, Y +47 row": 357.7, "port x, first and last": (184.0, 1411.0)}

# ---------------- H6: cam side from above (screenshot px) ------------------------------------------------
H6 = {"far joint face, inner edge": 32, "valve spring caps": 47, "scallop apex, chamber side": 80, "injector bore mouths": 155}


def h1_x(px):
    """Along the engine from a pixel x on H1: straight-line between the head bolt columns."""
    knots = [((a[0] + b[0]) / 2, (xa + xb) / 2) for a, b, xa, xb in zip(H1_ROW_47, H1_ROW_51, (217.5, 110.0, 0.0, -110.0, -217.5), (220.5, 112.5, 0.0, -112.5, -220.5))]
    for (p0, x0), (p1, x1) in zip(knots, knots[1:]):
        if px <= p1 or (p1, x1) == knots[-1]:
            return x0 + (px - p0) / (p1 - p0) * (x1 - x0)


def h1_y(py):
    y47 = sum(p[1] for p in H1_ROW_47) / 5
    y51 = sum(p[1] for p in H1_ROW_51) / 5
    return 47.0 - (py - y47) * 98.5 / (y51 - y47)


def h2_x(px):
    return (px - 727.5) / 2.72          # front at the right: two tapped bosses on the manifold-side shelf then land in the rear half, as H5 shows them


def h2_y(py):
    return 47.0 - (py - 483.5) / 2.70


def main():
    print("H1, bottom face")
    for n, (x0, x1, y0, y1) in H1_POCKETS.items():
        scale = abs(h1_x(x1) - h1_x(x0)) / (x1 - x0)
        print(f"  valve pocket {n}: centre X {h1_x((x0 + x1) / 2):7.1f}  Y {h1_y((y0 + y1) / 2):5.1f}  across {(x1 - x0) * scale:4.1f} mm  {'exhaust' if n in H1_SOOTY else 'inlet'}")
    print("  pushrod holes: X", [round(h1_x(p[0]), 1) for p in H1_PUSHROD_HOLES], " Y", round(sum(h1_y(p[1]) for p in H1_PUSHROD_HOLES) / 8, 1), " about 13.5 mm across")
    print("  slots between them: X", [round(h1_x(p[0]), 1) for p in H1_SLOTS], " Y", round(sum(h1_y(p[1]) for p in H1_SLOTS) / 4, 1), " about 10 x 15 mm")
    print("  injector nozzle holes: ", [(round(h1_x(x), 1), round(h1_y(y), 1)) for x, y in H1_NOZZLE_HOLES], " about 7.5 mm across")
    print("  glow plug holes: ", [(round(h1_x(x), 1), round(h1_y(y), 1)) for x, y in H1_GLOW_HOLES], " about 6 x 9.5 mm")
    print("  water triangles: ", [(round(h1_x(x), 1), round(h1_y(y), 1)) for x, y in H1_WATER_TRIANGLES], " water slots: ", [(round(h1_x(x), 1), round(h1_y(y), 1)) for x, y in H1_WATER_SLOTS])
    print(f"  edges: front {h1_x(H1_EDGES['front']):.0f}, rear {h1_x(H1_EDGES['rear']):.0f}, manifold side {h1_y(H1_EDGES['manifold side']):.0f}, cam side {h1_y(H1_EDGES['cam side (lowest point seen)']):.0f}")
    print("H2, from above")
    print("  valve guides: X", [round(h2_x(x), 1) for x, _ in H2_GUIDES], " Y", round(sum(h2_y(y) for _, y in H2_GUIDES) / 8, 1))
    print("  pedestal studs: X", [round(h2_x(x), 1) for x, _ in H2_PAD_SMALL_HOLES], " Y", round(sum(h2_y(y) for _, y in H2_PAD_SMALL_HOLES[:4]) / 4, 1))
    print("  head bolts in the pads: Y", round(sum(h2_y(y) for _, y in H2_PAD_BIG_HOLES) / 5, 1), " (should be -51.5: checks the scale)")
    print(f"  pads: {H2_PADS['width px'] / 2.72:.0f} mm wide, Y {h2_y(H2_PADS['y from']):.0f} to {h2_y(H2_PADS['y to']):.0f}")
    print("  pushrod holes in the chamber floor: X", [round(h2_x(x), 1) for x, _ in H2_PUSHROD_HOLES], " Y", round(sum(h2_y(y) for _, y in H2_PUSHROD_HOLES) / 5, 1), "(lower than the top, so really about 2 mm further out)")
    print("  injector bores in the scallops: ", [(round(h2_x(x), 1), round(h2_y(y), 1)) for x, y in H2_INJECTOR_BORES])
    for name, v in H2_RAIL.items():
        print(f"  {name}: Y", [round(h2_y(t), 1) for t in v] if isinstance(v, tuple) else round(h2_y(v), 1))
    yc = h2_y(H2_SCALLOP["pad stud holes"][0][1])
    print(f"  scallop: joint face apex {h2_y(H2_SCALLOP['joint face at the apex, chamber side']):.1f} (chamber side) and "
          f"{h2_y(H2_SCALLOP['joint face at the apex, injector side']):.1f} (injector side); the pedestal studs are at {yc:.1f}, so the rocker shaft "
          f"passes over the joint face there")
    a, b = H2_SCALLOP["limbs, chamber side x"]
    c, d = H2_SCALLOP["limbs, injector side x"]
    print(f"  scallop half width {(b - a) / 2 / 2.72:.1f} on the chamber side, {(d - c) / 2 / 2.72:.1f} on the injector side; injector bore mouth at Y {h2_y(H2_SCALLOP['injector bore mouth'][1]):.1f}")
    print(f"  head length {abs(h2_x(H2_ENDS['head'][0]) - h2_x(H2_ENDS['head'][1])):.0f}, rocker chamber inside {abs(h2_x(H2_ENDS['rocker chamber inside'][0]) - h2_x(H2_ENDS['rocker chamber inside'][1])):.0f}")


def more():
    k = (H3_ROWS["Y -51.5"] - H3_ROWS["Y +47"]) / 98.5
    y3 = lambda py: 47.0 - (py - H3_ROWS["Y +47"]) / k
    print("H3, bottom face of a new head")
    print(f"  valve spacing in each cylinder {sum(b - a for a, b in H3_VALVES) / 4 / k:.1f}; valve line Y {y3(172):.1f}; heads {67 / k:.1f} and {72 / k:.1f} across")
    print("  nozzle holes Y", round(sum(y3(y) for _, y in H3_NOZZLE_HOLES) / 4, 1), " glow plug holes Y", round(sum(y3(y) for _, y in H3_GLOW_HOLES) / 4, 1),
          " and along the engine from the middle of each valve pair:", [round((g[0] - (a + b) / 2) / k, 1) for g, (a, b) in zip(H3_GLOW_HOLES, H3_VALVES)])
    print(f"  cam-side edge Y {y3(H3_CAM_EDGE['between the lugs']):.0f} between the lugs, {y3(H3_CAM_EDGE['lug tips']):.0f} at their tips")
    print("H4, manifold gasket")
    pitch_px = (H4_PORTS[-1] - H4_PORTS[0]) / 7
    mm = E.PORT_PITCH / pitch_px
    mid = (H4_PORTS[0] + H4_PORTS[-1]) / 2
    print(f"  port pitch {pitch_px:.1f} px, taken as {E.PORT_PITCH} mm; studs above the ports at X", [round((x - mid) * mm) for x in H4_STUDS_TOP], f"and {(100 - 41) * mm:.0f} above;",
          "below at", [(round((x - mid) * mm), round((100 - y) * mm)) for x, y in H4_STUDS_BOTTOM])
    print("H5, manifold side")
    along = (H5["port x, first and last"][1] - H5["port x, first and last"][0]) / (7 * E.PORT_PITCH)
    up = (H5["bottom studs"] - H5["top studs"]) / 60.4                      # the stud rows are 60.4 mm apart (H4)
    import math
    cos_e = up / along
    sin_e = math.sqrt(1 - cos_e ** 2)
    print(f"  {along:.2f} px/mm along, {up:.2f} up the face: seen from {math.degrees(math.acos(cos_e)):.0f} degrees above level")
    port_h = (H5["bottom edge"] - H5["ports"]) / up
    print(f"  port centres {port_h:.0f} above the bottom edge; top of the manifold face {port_h + (H5['ports'] - H5['top of the manifold face']) / up:.0f}")
    for name, depth in (("bolt holes, Y +64.5 row", E.HEAD_MANIFOLD_Y - 64.5), ("bolt holes, Y +47 row", E.HEAD_MANIFOLD_Y - 47.0)):
        dz = ((H5["ports"] - H5[name]) / along - depth * sin_e) / cos_e      # further back shows higher in the picture
        print(f"  {name}: seat {port_h + dz:.0f} above the bottom face")
    print("H6, cam side: the valve spring caps come out about 2 mm above the rocker cover joint (scale 2.2 px/mm at the valves,",
          "seen from about 21 degrees above level); injector bore mouths about 80 above the bottom face")


if __name__ == "__main__":
    main()
    more()
