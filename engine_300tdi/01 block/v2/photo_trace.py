"""The photo picks behind the [P] values of the v2 block, kept so they can be re-run or extended.

    python "engine_300tdi/01 block/v2/photo_trace.py"      (run from the project folder)

Photo R: lr4x4.com/topic/105008-my-300tdi-engine-rebuild/ (bare block, cam side, 1920 x 1440)
Photo L: hobsonindustries.co.uk STC1675 short engine (manifold side, 1024 x 682)
"known" lists pair a head-face hole (X, Y, Z above crank) with its pixel in the photo; the other
lists are pixels of features, projected onto the wall plane named in each heading.
"""
import sys, numpy as np
sys.path.insert(0, "engine_300tdi/tools")
import phototrace as pt
D = 278.6
# ---------------- photo R: lr4x4 bare block, cam side (1920x1440) ----------------
knownR = [((196.4, -72.5, D), (1568, 566.7)), ((139, -72.5, D), (1386, 559.5)), ((86, -72.5, D), (1214.5, 550.5)),
          ((28.7, -72.5, D), (1038, 545)), ((-28.7, -72.5, D), (854, 537)),
          ((58.4, -103, D), (1123, 606.5)), ((168.5, -103, D), (1498.4, 624)), ((-58.4, -103, D), (751.3, 587.5)),
          ((0, -51.5, D), (951, 505.6)), ((112.5, -51.5, D), (1295, 521.7)), ((220.5, -51.5, D), (1638.8, 537)),
          ((0, -27, D), (952.7, 467.5)), ((112, -27, D), (1286, 480)), ((164.6, 0, D), (1442, 451))]
rms, camR, _ = pt.fit(knownR, (1920, 1440))
print(f"R: rms {rms:.1f} px  f {camR.f:.0f}  camera {np.round(camR.position())}")
def show(cam, items, y):
    for name, uv in items:
        p, q = cam.on_plane(uv, y=y), cam.on_plane(uv, y=y + (10 if y < 0 else -10))
        print(f"   {name:30s} X {p[0]:7.1f}  Z {p[2]:7.1f}    (10 mm deeper: X {q[0]-p[0]:+5.1f} Z {q[2]-p[2]:+5.1f})")
print(" guide bolt bosses, Y=-104"); show(camR, [(f"boss {i+1}", uv) for i, uv in enumerate([(1576.7, 668), (1386.5, 663), (1213, 652), (1033, 641), (837.6, 633.6), (665.7, 622.6), (493.8, 611.6), (325.6, 611.6)])], -104)
print(" rear window, Y=-116"); show(camR, [("face TL", (385.6, 809)), ("face TR", (731.6, 834.8)), ("face BL", (422, 972)), ("face BR", (735, 992)),
    ("open TL", (455.8, 842)), ("open TR", (700, 853)), ("open BL", (464.6, 965)), ("open BR", (700, 972)),
    ("bolt", (406, 851)), ("bolt", (519.4, 834.8)), ("bolt", (717, 862.6)), ("bolt", (441, 959)), ("bolt", (592.6, 981)), ("bolt", (728, 966.4))], -116)
print(" lift pump, Y=-118"); show(camR, [("bolt rear", (841.3, 966.4)), ("bolt front", (986.3, 972.3)), ("slot top", (929, 922)), ("slot bottom", (929, 992))], -118)
print(" front window, Y=-116"); show(camR, [("face TL", (1123, 844)), ("face TR", (1463, 844)), ("face BL", (1123, 1019.5)), ("face BR", (1463, 1019.5)),
    ("open TL", (1172, 877)), ("open TR", (1445, 877)), ("open BL", (1172, 1001)), ("open BR", (1445, 1001)),
    ("hole", (1154.6, 876.8)), ("hole", (1317, 869.5)), ("hole", (1148.7, 991.7)), ("hole", (1243.8, 1019.5))], -116)
print(" oil filter face, Y=-112"); show(camR, [("hole TL", (1172, 1057.5)), ("hole TR", (1336.7, 1070.7)), ("big hole 1", (1251, 1070.7)), ("big hole 2", (1243.8, 1120.4)),
    ("hole BL", (1090, 1163.6)), ("hole BR", (1375.5, 1185.5)), ("top edge L", (1140, 1040)), ("top edge R", (1380, 1040)), ("bottom L", (1060, 1170)), ("bottom R", (1400, 1195))], -112)
print(" oval port, Y=-110"); show(camR, [("centre", (931, 1115)), ("bolt rear", (874, 1115)), ("bolt front", (987, 1120))], -110)
print(" lower bosses and edges, Y=-108"); show(camR, [("boss", (654.8, 1163.6)), ("boss", (925.4, 1184)), ("boss small", (1008, 1180)),
    ("low boss", (468, 1268)), ("low boss", (668, 1272)), ("low boss", (929, 1288.7)), ("low boss", (1346, 1275.5)),
    ("step rear", (450, 1152)), ("step mid", (700, 1160)), ("step front", (1150, 1203)),
    ("bottom rear", (500, 1268)), ("bottom mid", (900, 1285)), ("bottom front", (1300, 1303)),
    ("belt crest rear", (450, 790)), ("belt crest front", (1100, 775)), ("front ear outer", (1690, 1100)), ("front ear bottom", (1640, 1270))], -108)
# ---------------- photo L: Hobson short engine, manifold side (1024x682) ----------------
knownL = [((217.5, 47, D), (269.5, 149.5)), ((110, 47, D), (401, 148.8)), ((0, 47, D), (533.8, 149.5)), ((-110, 47, D), (668.8, 149.5)), ((-217.5, 47, D), (803.8, 150)),
          ((188, 59, D), (303.8, 152.5)), ((30, 59, D), (491, 153.8)), ((-30, 59, D), (572.5, 153.8)), ((-188, 59, D), (767.5, 153.8)),
          ((164, 64.5, D), (330, 155.5)), ((55, 64.5, D), (464.5, 155.5)), ((-55, 64.5, D), (601, 155.5)), ((-164, 64.5, D), (737.5, 155.5)),
          ((164.6, 0, D), (345, 134.4)), ((57.2, 0, D), (470.9, 133)), ((-57.2, 0, D), (604.3, 135.3)), ((-164.6, 0, D), (732.5, 135.3)),
          ((139, -72.5, D), (382.5, 112.5)), ((86, -72.5, D), (445, 111)), ((-28.7, -72.5, D), (573.8, 112.5)), ((-86, -72.5, D), (635, 111)),
          ((-139, -72.5, D), (697.5, 111)), ((-196.4, -72.5, D), (760, 111))]
for f0 in (1400.0, 2500.0, 4000.0):
    rms, camL, res = pt.fit(knownL, (1024, 682), f0=f0)
    print(f"L (start f {f0:.0f}): rms {rms:.2f} px  f {camL.f:.0f}  camera {np.round(camL.position())}")
o, d = camL.ray((185, 427.4))
print("   crank nose pixel ray passes Y=0 at Z =", round(float((o + (0 - o[1]) / d[1] * d)[2]), 1), " X =", round(float((o + (0 - o[1]) / d[1] * d)[0]), 1))
print(" upper wall, Y=+78"); show(camL, [("core plug 1", (384.5, 266.8)), ("core plug 2", (533.6, 267.3)), ("core plug 3", (683.9, 267.9)),
    ("deck edge", (500, 157.8)), ("rim lower edge", (500, 176)), ("front pad top", (324, 211)), ("front pad bottom", (324, 248)), ("rear pad top", (736, 211)), ("rear pad bottom", (736, 248)),
    ("small plug", (439, 288)), ("hex plug", (382, 336)), ("small plug", (441.4, 345.5)), ("small plug", (516.5, 338.6)), ("round boss", (682.8, 336)),
    ("front lug top", (241, 166)), ("front lug bottom", (241, 251)), ("lower front edge", (263, 300)), ("rear edge", (837, 300)), ("ledge top", (500, 365))], 78)
print(" lower skirt, Y=+100"); show(camL, [("ledge bottom", (500, 410)), ("turbo drain flange", (531.8, 386.5)), ("big hex plug", (478.6, 450.3)),
    ("stud boss", (530.8, 475.3)), ("stud boss", (663.8, 477)), ("2-hole pad a", (328.6, 482)), ("2-hole pad b", (355, 482)), ("boss big hole", (432, 490)),
    ("round plug", (575.6, 525)), ("low pad a", (333, 560.4)), ("low pad b", (360.5, 560.4)), ("low lug", (396.7, 547.7)), ("low boss", (531, 554.5)), ("low boss", (662.6, 556.7)),
    ("bottom edge mid", (500, 568)), ("bottom edge rear", (700, 570)), ("front edge low", (263, 480)), ("rear edge low", (838, 480))], 100)
for yy in (90, 100, 110):
    p = camL.on_plane((500, 568), y=yy); print(f"   bottom edge if wall at Y={yy}: Z {p[2]:.1f}")
