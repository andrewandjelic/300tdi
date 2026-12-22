"""Shared datum and dimensions for the Land Rover 300Tdi engine model.

Every section's generator (block, crank, head, timing case, ...) imports this file, so a
corrected measurement is changed here once and every part follows.

Coordinates (the same for every part of the engine):
    X  along the crankshaft, + toward the FRONT of the engine (timing belt end).
       X = 0 is the centre main bearing (No. 3), midway between cylinders 2 and 3. That
       bearing carries the thrust washers, so it is also where the crank is located endways.
    Y  across the engine, + toward the LEFT (manifold / turbo side, three big core plugs),
       - toward the RIGHT (camshaft, lift pump, vacuum pump, oil filter side).
       Left and right are as seen from the driver's seat, looking forward.
    Z  up. The crankshaft axis is at Z = CRANK_Z.

Where each number comes from is marked on its line:
    [M]  the factory overhaul manual LRL 0070ENG (engine data pages)
    [G]  scaled from a flat photo of the head gasket ERR5263, taking its fire ring as 92 mm
         inside diameter (Elring's figure); good to about +/- 2 mm
    [P]  traced from photos of bare blocks with tools/phototrace.py (camera fitted to the
         head-face holes, 1 to 2.5 px error); good to about +/- 5 mm, depth into the photo less
    [C]  maker's catalogue data (Mahle / Nural pistons, Glyco / King bearings)
    [E]  engineering estimate, no source yet
    [U]  the owner's own measurement
"""

import math

# ----------------------------- PARAMETERS (mm) -----------------------------
CRANK_Z = 250.0             # height of the crank axis above the viewer's grid (arbitrary; keeps the sump above Z = 0)

BORE = 90.47                # [M] cylinder bore, standard size
STROKE = 97.0               # [M] piston stroke (2495 cc with the bore above)
MAIN_JOURNAL = 63.48        # [M] crank main journal diameter (63.475 to 63.487)
CRANKPIN = 58.73            # [M] crank big-end journal diameter (58.725 to 58.744)
CRANK_NOSE = 38.0           # [U] crank nose diameter (owner's pulley bore)

BORE_PITCH_OUTER = 107.4    # [G] bore centre spacing, cylinders 1-2 and 3-4
BORE_PITCH_CENTRE = 114.4   # [G] bore centre spacing, cylinders 2-3 (wider: the centre main sits here)

DECK_H = 278.6              # [M+C] head face above the crank axis: 48.5 half stroke + 175.4 rod + 55.4 piston - 0.7 standout
SUMP_FACE = -88.0           # [P] sump face relative to the crank axis, +/- 6 (both side photos; clears the lower mount bosses)
BLOCK_FRONT_X = 232.0       # [P] front face of the block, from the centre main
BLOCK_REAR_X = -250.0       # [P] rear face of the block (flywheel housing joint), from the centre main

CAM_Y = -72.5               # [G] camshaft axis, across (under the pushrod holes in the gasket)
CAM_Z = 140.0               # [P] camshaft axis above the crank axis, +/- 10 (lift pump and side openings)
FOLLOWER_BORE = 33.0        # [G] cam follower guide bore in the block
MAIN_HOUSING = 67.71        # [C] main bearing housing bore in the block (67.703 to 67.716)
MAIN_SHELL_W = 24.53        # [C] main bearing shell width
ROD_LENGTH = 175.4          # [M] con rod length between centres (175.38 to 175.43)
PISTON_COMP_H = 55.4        # [C] piston compression height, pin centre to crown
# ---------------------------------------------------------------------------

# Cylinder 1 is at the front. Centres along X, front to rear.
CYL_X = (BORE_PITCH_CENTRE / 2 + BORE_PITCH_OUTER, BORE_PITCH_CENTRE / 2,
         -BORE_PITCH_CENTRE / 2, -BORE_PITCH_CENTRE / 2 - BORE_PITCH_OUTER)

# Cam follower (pushrod) positions along X, front to rear: two per cylinder. [G], the two
# inner pairs measured directly, the others taken from the edges of the gasket openings.
FOLLOWER_X = (196.4, 139.0, 86.0, 28.7, -28.7, -86.0, -139.0, -196.4)

# Head bolts as (X, Y, thread, length). 18 bolts, sizes by position [M: workshop manual
# tightening diagram], positions [G].
HEAD_BOLTS = tuple(
    [(x, 47.0, "M12", 140) for x in (217.5, 110.0, 0.0, -110.0, -217.5)]      # manifold side of the bores
    + [(x, -51.5, "M12", 140) for x in (220.5, 112.5, 0.0, -112.5, -220.5)]   # cam side of the bores
    + [(x, 64.5, "M10", 117) for x in (164.0, 55.0, -55.0, -164.0)]           # outer row, manifold side
    + [(x, -103.0, "M12", 100) for x in (168.5, 58.4, -58.4, -168.5)])        # outer row, cam side

# Main bearing centres along X, front to rear. [P] 2 to 4 sit midway between the bores [G]; 1 and
# 5 are read off two photos of the underside with the crank fitted (LandyZone thread 285234),
# with a camera fitted to the cap bolts of mains 2 to 4 (0.4 px): front +/- 3, rear +/- 5.
MAIN_X = (219.0, 110.9, 0.0, -110.9, -232.0)
CAP_BOLT_PITCH = 91.0       # [P] main cap bolts, spacing across the crank, +/- 2 (same photos)

# Sump joint, as (X, Y). [P] from the same two photos, +/- 4. 22 M8 bolts [M]: 14 down the sides
# and 2 at the rear corners go into the block, 1 into the rear main cap, 5 into the timing gear
# housing (3 across its front, 1 each side just ahead of the block's front face).
SUMP_SIDE_X = (167.0, 106.0, 44.5, -18.0, -80.5, -144.0, -210.5)
SUMP_BOLT_Y = 119.0
SUMP_BOLTS_BLOCK = tuple((x, s * SUMP_BOLT_Y) for x in SUMP_SIDE_X for s in (1, -1)) + ((-239.0, 79.0), (-239.0, -79.0))
SUMP_BOLT_REAR_CAP = (-239.0, 0.0)
SUMP_BOLTS_HOUSING = ((285.0, -72.0), (285.5, -4.0), (286.0, 64.0), (240.0, -119.0), (243.0, 116.0))

# Rear end of the crank and the rear oil seal housing. [P] from three photos of the rear of an
# engine with the flywheel off (LandyZone thread 190217), scaled by the crank flange diameter
# and cross-checked between the photos (2 to 4 px); positions +/- 3.
CRANK_FLANGE_D = 98.4       # [C] rear crank flange, where the oil seal runs (Elring 274.440 seal inner diameter)
CRANK_FLANGE_END_X = BLOCK_REAR_X - 29.3    # [P] rear end face of that flange, +/- 5
FLYWHEEL_BOLT_PCD = 84.2    # [P] eight flywheel bolts [M], equally spaced, +/- 2
REAR_SEAL_BOLTS = ((0.0, 83.0), (73.5, 39.5), (-73.5, 39.5), (84.0, -43.3), (-84.0, -43.3))   # (Y, Z above crank), five M8 [M: 5 bolts, 25 Nm]
FLYWHEEL_HOUSING_BOLTS = ((66.0, 122.0), (-110.0, 103.0), (128.0, 35.0), (-142.0, 34.0),
                          (136.0, -50.5), (-139.0, -51.0))          # (Y, Z above crank), the six seen from behind, as measured, +/- 8; more are hidden

# ---- section 2: crankshaft, rods, pistons, flywheel, crank pulley ---------------------------------
PISTON_D = 90.395           # [M] piston diameter, standard size
PISTON_STANDOUT = 0.7       # [M] crown above the block face at top centre (0.8 max; 0.60 and 0.72 are chalked on two crowns in a rebuild photo)
PISTON_LENGTH = 94.0        # [E] crown to bottom of skirt: as long as fits above the bore bottom at bottom centre
GUDGEON_PIN_D = 30.16       # [M] gudgeon pin (30.156 to 30.162), fully floating
BOWL_D = 47.0               # [P] combustion bowl in the crown, +/- 3 (pistons seen from above in the block, scaled by the bore)
BOWL_OFFSET_Y = -8.0        # [P] bowl centre from the bore centre, toward the cam / injector side, +/- 3
BOWL_DEPTH = 18.0           # [E]
MAIN_JOURNAL_L = 33.0       # [P] main journal length between crank cheeks, +/- 2 (photo of a new crankshaft)
CRANKPIN_L = 33.5           # [P] crankpin length between cheeks, +/- 2; big-end end float is 0.15 to 0.35 [M]
ROD_BOLT_PITCH = 76.0       # [P] big-end bolts, read 73 +/- 3 off the underside photo; drawn at 76 so a wall is left beside the bore
CRANK_SEAT_D = 45.0         # [P] step on the crank nose that the timing gear seats on (the owner's photos gave "about 45")
CRANK_SEAT_END_X = 259.0    # [P] front end of that step, +/- 5
CRANK_FRONT_X = 345.0       # [P] front end of the crank nose, +/- 8
CRANK_KEY_W = 6.0           # [U] nose keys (two in line), from the keyway in the owner's old pulley
PULLEY_HUB_L = 48.0         # [U] crank pulley hub length (owner's old pulley)
PULLEY_D = 175.0            # [P] crank pulley outside diameter, +/- 8 (seller's photo, scaled by the 38 mm bore)
PULLEY_BOLT = ("M20", 55)   # [S] one owner's report: M20 x 1.5, 54 to 55 under the head; manual: 80 Nm + 90 degrees
FLYWHEEL_D = 342.0          # [P] flywheel body, +/- 5 (seller's photo, scaled by the flywheel bolt circle)
FLYWHEEL_T = 34.0           # [E] overall thickness, set so the mass comes to the 21 kg a seller quotes
FLYWHEEL_RECESS_D = 147.0   # [P] recess on the clutch side that the eight bolts sit in, +/- 5
FLYWHEEL_BORE = 40.4        # [P] centre hole, which sits on a boss on the crank
RING_GEAR = (3.5, 103)      # [P] module and teeth: about 368 over the tips and 10.9 mm tooth pitch in the photo; +/- 4 teeth
CLUTCH_COVER_PCD = 314.0    # [P] six M8 cover bolts [S] and three dowels [S], +/- 10

# Camshaft bearings along X as block v1 to v4 drew them. SUPERSEDED by CAM_BEARING_X below (the
# rear bearing is under cylinder 4, not in the rear wall); kept so those versions still build.
CAM_JOURNAL_X = (BLOCK_FRONT_X - 13.0, BORE_PITCH_CENTRE / 2, -BORE_PITCH_CENTRE / 2, BLOCK_REAR_X + 19.0)

# ---- section 3: camshaft, followers, pushrods, rockers, valves ------------------------------------
# CAM_Y and CAM_Z above are WRONG and are kept only so block v1 to v4 still build. They assumed
# upright followers and took heights from a photo shot from above. What the photos of section 3
# show instead (LandyZone thread 285234 and sellers' photos of bare heads, 2026-12-06):
#   - looking straight down on a bare head, the valve guides are at Y = +8.3 (the valve heads at
#     +9.2 on the head face, so the valves are upright), the rocker pedestal studs at Y = -22.8,
#     and the pushrod holes in the floor of the rocker chamber at about Y = -58, while the same
#     holes in the head face are at Y = -72.6. So each pushrod leans inward as it rises;
#   - the rocker is short: pad 31.6 mm from the shaft, screw about 22 mm the other side;
#   - the manual's lifts (cam 6.81, valve 9.67) fix the lean: with the pushrod line through those
#     points, the valve gear generator gives 9.67 mm at the valve when the lean is 12.7 degrees;
#   - the follower guides sit at the very top of their bores (guide bolts 15 mm below the head
#     face, brass slides visible from above), so the cam is high: the stack of roller, slide and
#     pushrod seat puts its axis about 97 mm down the follower line;
#   - seen level from the side, the side openings and the lift pump are centred about 97 mm
#     below the head face, which is the same height.
# Two photos of the timing gears suggest the cam is nearer the crank (about 185 mm against the
# 207 mm this gives); they were taken close and at an angle, so the follower evidence was kept.
HEAD_GASKET_T = 1.4         # [S] two-hole gasket ERR5262, the one for 0.61 to 0.70 mm piston standout [M]
HEAD_FACE_H = DECK_H + HEAD_GASKET_T    # bottom face of the cylinder head above the crank axis
FOLLOWER_Y = -72.5          # [G] where each follower axis crosses the block's head face (pushrod holes in the gasket)
FOLLOWER_LEAN = 12.7        # [P+M] degrees the follower and pushrod line leans toward the bores as it rises (the photos allow 12 to 13.7)
CAM_DROP = 97.0             # [P] from that point down the follower line to the cam axis, +/- 8
CAM_AXIS_Y = FOLLOWER_Y - CAM_DROP * math.sin(math.radians(FOLLOWER_LEAN))     # -93.8
CAM_AXIS_Z = DECK_H - CAM_DROP * math.cos(math.radians(FOLLOWER_LEAN))         # 184.0 above the crank axis
CAM_JOURNAL_D = 49.0        # [P] all four journals, +/- 1.5 (camshaft photographed side-on, scaled by the lobe spacing)
CAM_BEARING_X = (218.0, 57.3, -57.3, -167.7)     # [P] front bearing in the front wall, the others between the two lobes of cylinders 2, 3 and 4
CAM_BEARING_W = (28.0, 22.0, 22.0, 22.0)         # [P] bearing lengths, +/- 3 (the inner ones just fit between the follower bores)
CAM_BASE_D = 32.5           # [P] lobe base circle, +/- 1.5
CAM_SHAFT_D = 30.0          # [P] shaft between the lobes
CAM_LOBE_W = 19.5           # [P] width of each valve lobe
CAM_LIFT = {"in": 6.81, "ex": 7.06}              # [M] cam lift
VALVE_LIFT = {"in": 9.67, "ex": 9.97}            # [M] valve lift (ratio 1.42)
# Valve timing in crank degrees. NOT confirmed for the 300Tdi: the figures usually quoted for the Tdi [E].
VALVE_TIMING = {"in": (16.0, 42.0), "ex": (51.0, 13.0)}   # inlet opens BTDC, closes ABDC; exhaust opens BBDC, closes ATDC
FIRING_ORDER = (1, 3, 4, 2)                      # [M]
LIFT_PUMP_ECC_X = 2.0       # [P] lift pump eccentric on the cam (between the lobes of cylinders 2 and 3)
VACUUM_LOBE_X = -114.3      # [P] vacuum pump lobe (between cylinders 3 and 4: the pump is on the REAR side opening)
THRUST_PLATE_BOLT_PITCH = 70.0   # [P] the two thrust plate bolts, either side of the cam
CAM_GEAR_TEETH = 48         # [P] counted on a photo of the timing gears (for section 5)

VALVE_ORDER = "EIIEEIIE"    # [P] front to rear, read off a head face: sooty small ports are exhaust
VALVE_X_OFFSET = 23.5       # [P] each valve from its bore centre, along the engine, +/- 2: 23.4 seen from above, 24.9 from below; an open valve has to clear the bore
VALVE_Y = 8.8               # [P] valve line, toward the manifold side of the bore centres (9.2 at the face, 8.3 at the guide tops)
VALVE_HEAD_D = {"in": 38.9, "ex": 36.5}          # [M] 38.75 to 39.05 and 36.35 to 36.65
VALVE_STEM_D = {"in": 7.9675, "ex": 7.95}        # [M] 7.960 to 7.975 and 7.940 to 7.960
VALVE_STANDDOWN = {"in": 0.95, "ex": 1.0}        # [M] head below the head face: 0.81 to 1.09 and 0.86 to 1.14
VALVE_SEAT_ANGLE = {"in": 30.0, "ex": 45.0}      # [M] from the plane of the head face
VALVE_LENGTH = 116.5        # [C] AE's figure for the 200Tdi inlet valve; none found for the 300Tdi, +/- 3
VALVE_CLEARANCE = 0.2       # [M] rocker pad to valve stem cap, cold
SPRING_FITTED_L = 40.3      # [M] single spring, length fitted (21 kg)
SPRING_FREE_L = 46.28       # [M]
ROCKER_SHAFT_Y = -22.8      # [P] the shaft is over the pedestal studs
ROCKER_SHAFT_H = 124.0      # [E] shaft axis above the head face: set so the rocker ratio comes to 1.42 with the pad on the valve
ROCKER_SHAFT_D = 19.0       # [P] +/- 1.5 (sellers' photos of the assembly, scaled by the valve spacing)
PEDESTAL_X = (218.0, 110.5, 0.0, -110.5, -218.0)  # [P] five pedestals: one each end, three between the cylinders
PEDESTAL_PAD_H = 106.0      # [E] the pads the pedestals stand on, above the head face (where the 140 mm head bolts seat)

# Valves front to rear: (X, "in" or "ex").
VALVES = tuple((cx + s * VALVE_X_OFFSET, "in" if VALVE_ORDER[2 * i + k] == "I" else "ex")
               for i, cx in enumerate(CYL_X) for k, s in enumerate((1, -1)))


# ---- section 4: cylinder head ---------------------------------------------------------------------
# Heights are above the head's bottom face. Picks and working are in "04 head/v1/photo_trace.py".
PEDESTAL_PAD_H_V1 = PEDESTAL_PAD_H   # what valve gear v1 used (106, a guess); SUPERSEDED by HEAD_BOLT_SEAT_H
HEAD_FRONT_X = 237.0        # [P] front end of the head, +/- 5 (232 on the bottom face in one photo, 242 seen from above in another)
HEAD_REAR_X = -245.0        # [P] rear end, +/- 3
HEAD_MANIFOLD_Y = 78.0      # [G] manifold face (the same as the block's head face edge)
HEAD_BOLT_SEAT_H = 90.5     # [P] where the fourteen long bolts seat (M12 x 140 and M10 x 117): the shelf on the manifold side and the
                            #     pads in the rocker chamber, +/- 5 (seller's photo of the manifold side, scaled by the manifold studs)
HEAD_BOLT_SEAT_LOW_H = 59.5  # [Ph] where the four M12 x 100 on the cam-side edge seat: three photos of a bare head solved together, 588 to 592 absolute (head v12; v1 to v11: 50.5, an estimate)
ROCKER_RAIL_H = 110.0       # [P] rocker cover joint face, +/- 4: about 2 mm below the valve spring caps in a seller's photo, and it has
                            #     to pass under the rocker shaft, which crosses the joint at each injector scallop
SPRING_FLOOR_H = 66.65      # floor of the rocker chamber where the spring seats sit: follows from the valve length and the spring
PORT_PITCH = 54.7           # [P] the eight ports are evenly spaced on the manifold face (53.7 off the manifold gasket; 54.7 puts each port
                            #     midway between the head bolts of the outer row, 27 mm from each)
PORT_H = 44.0               # [P] port centres above the head face, +/- 4
PORT_D = {"in": 36.0, "ex": 34.0}   # [P] about 40 in the gasket; the ports themselves have to leave a wall to the head bolts each side
PORTS_X = tuple(PORT_PITCH * (3.5 - k) for k in range(8))            # front to rear; the same E I I E E I I E order as the valves
MANIFOLD_STUDS = (tuple((sx * x, PORT_H + 32.6) for x in (170.7, 106.0, 38.2) for sx in (1, -1))
                  + ((219.0, PORT_H - 31.0), (-219.0, PORT_H - 31.0), (113.5, PORT_H - 24.0), (-113.5, PORT_H - 24.0), (0.0, PORT_H - 31.0)))   # [P] eleven M8 studs: (X, height)
INJECTOR_Y = -4.5           # [P] injector nozzle hole in the head face, from the bore centre toward the cam side (on the bore centre along the engine)
INJECTOR_LEAN = 22.5        # [P video + E] degrees the injector leans toward the cam side as it rises (head v10, fuel v5; 2026-12-13). The owner's
                            #     walk-round video puts the four pipe nuts at Y -62 to -64, Z 686 to 690 (three frames from above, checked in a
                            #     fourth): from the nozzle hole that is 19.5 to 21 degrees. But the rocker cover's scallop can reach no further in
                            #     than Y -40 (the rocker shaft springs and rocker 2's arm sit behind it), and the injector must pass that apex
                            #     where it crosses the joint face: 22.5 is the least lean that does, and leaves the nuts at Y -72.5, 9 mm out
                            #     (v9: 27). Head v1 to v9 and fuel v1 to v4: 29.5 (27 from the hole in the face and the bore mouth seen from above).
GLOW_PLUG_HOLE = ((5.5, -16.0), (-4.0, -16.0), (5.5, -16.0), (-4.0, -16.0))   # [P] glow plug tip hole in the face, cylinder 1 to 4: along the engine and across, from the bore centre
GLOW_PLUG = {"thread": "M10x1", "length": 125.0, "seat to tip": 26.0, "hex": 10.0}   # [C] Beru GV783 = Land Rover ETC8847
HEAD_BOLT_HOLE_SPARE = 4.0  # [E] the block's holes are this much deeper than the bolts reach


# ---- section 5: timing gear housing, belt, gears, tensioner, idler, front cover -------------------
# Picks and working are in "05 timing case/v1/photo_trace.py". Positions are (Y, Z above the crank).
# The belt settles how far the camshaft is from the crank. It has 118 teeth; laid round the gears
# and the two pulleys as the one sharp photo shows them, it comes out the right length when the
# camshaft is 200 to 203.5 mm from the crank, and that photo scaled by the camshaft gear's own
# diameter gives 203.4. Sections 1 and 3 had 206.5 (CAM_DROP 97 +/- 8, from the follower stack).
# So the camshaft goes 5 mm further down the follower line. CAM_DROP, CAM_AXIS_Y and CAM_AXIS_Z
# above are kept as block v5 / v6 and valve gear v1 / v2 used them; everything newer uses these.
CAM_DROP2 = 102.0           # [P+C] from the head face down the follower line to the cam axis, +/- 3 (belt length and gear scale)
CAMSHAFT_Y = FOLLOWER_Y - CAM_DROP2 * math.sin(math.radians(FOLLOWER_LEAN))     # -94.9
CAMSHAFT_Z = DECK_H - CAM_DROP2 * math.cos(math.radians(FOLLOWER_LEAN))         # 179.1 above the crank axis: 202.7 from it
BELT_TEETH = 118            # [C] timing belt ERR1092 (Gates 5467XS, Dayco 94566)
BELT_PITCH = 9.525          # [C] tooth pitch (3/8 in): 1124 mm round the pitch line
BELT_W = 30.0               # [C] belt width
BELT_PLD = 0.686            # [E] pitch line above the gear's tooth tips (the usual figure for belts of this pitch)
CRANK_GEAR_TEETH = 24       # [P] half the camshaft gear's 48 (CAM_GEAR_TEETH)
PUMP_GEAR_TEETH = 48        # [P] the injection pump gear is the same size as the camshaft's
PUMP_AXIS = (-260.1, 185.1)        # [P] injection pump shaft, +/- 3: 165 mm from the camshaft, almost level with it
IDLER_AXIS = (-8.0, 84.1)          # [P] fixed idler (on a stud, between camshaft and crank on the tight side), +/- 3
TENSIONER_BOLT = (-81.9, 54.7)     # [P] tensioner bolt (slack side, between crank and pump), +/- 3
TENSIONER_D = 64.5          # [C+P] tensioner pulley: INA 532 0136 10 is 64.5 x 35; 65 in the photo
IDLER_D = 60.0              # [P] idler pulley, +/- 1.5: 8 % smaller than the tensioner in the photo
CRANK_SEAL = (57.0, 71.0, 9.5)     # [C] crank front oil seal ERR4575, stamped 57-71-9.5: it runs on the crank gear's collar
CAM_SEAL = (45.0, 62.0, 8.0)       # [P] camshaft oil seal ERR3356: about 62 outside and 8 wide (owner's seal), on the 45 mm land
CRANK_PULLEY_HUB_D = 76.0   # [U] owner's old crank pulley: 38 bore, 48 long, 76 outside (the part the front cover's seal runs on)
TIMING_GASKET_T = 0.5       # [E] both timing case gaskets
BELT_X = CRANK_FRONT_X - PULLEY_HUB_L - 16.75    # middle of the belt along the engine: the crank gear ends where the pulley hub starts
HOUSING_JOINT_X = BLOCK_FRONT_X + 66.0           # [P] the housing's cover joint face, +/- 6: its tray is 55 to 65 deep in the photo
# The thirteen bolt holes round the cover joint, clockwise from the top left seen from the front,
# and the fourteenth cover bolt, which goes through a boss inside the housing. [P] +/- 5.
COVER_JOINT_HOLES = ((-300.7, 282.6), (-154.0, 281.5), (-23.3, 242.9), (5.2, 191.6), (33.4, 143.6), (51.5, 59.6), (41.4, -70.5),
                     (-86.7, -48.4), (-138.1, 14.1), (-186.8, 69.5), (-266.6, 98.3), (-353.0, 150.7), (-355.7, 223.2))    # 2, 3 and 11 moved 3 to 4 mm outward so the joint clears the belt on the two big gears
COVER_BOLT_INSIDE = (-185.0, 141.0)    # (-193.5, 143.6) off the housing photo, (-184.6, 138.5) off the gasket; its boss has to stand in the gap between the two big gears
COVER_BOLTS_TO_BLOCK = (3, 5, 8, 10)             # [P] joint holes (numbered from 1) whose bolts go right through into the block: the gasket has a hole there
# The ten bolts that hold the housing to the block [M: 10 bolts, 25 Nm]. The first six have their
# heads inside the housing, behind the belt; the last four are on lugs outside it. [P] +/- 5.
HOUSING_BOLTS = ((-123.2, 245.2), (-177.3, 198.4), (38.4, 94.5), (-114.9, 62.9), (-118.6, 117.4), (-69.3, 99.0),
                 (40.9, 169.1), (-157.8, -4.4), (94.7, -59.5), (-119.5, -30.1))    # the last is seen only through the gasket; 4 mm further out, so its head clears the housing wall
PUMP_STUDS = ((-241.0, 226.3), (-306.7, 179.1), (-232.7, 149.8))    # [P] the three studs the injection pump hangs on [M: 3 nuts], 93 mm circle
FRONT_OIL_PORT = (-130.0, 98.0)                  # [P] oil hole in the block's front face at the end of the kidney slot in the gasket, +/- 8

# ---- gaps filled from the parts ledger (2026-12-07): block v8, valve gear v4, head v2, timing case v2 ----
# The parts catalogue (ledger/catalogue.txt) says what exists and how many [C]; its exploded
# drawings (parts.jaguarlandroverclassic.com, Defender 300Tdi) show roughly where [D]. No source
# gave a size or an exact place for these, so every size here is [E] and the places marked [E]
# are choices, not findings.
MAIN_CAP_DOWEL = (16.0, 12.6, 12.0)     # [C+D] ring dowel 501593, two per main cap round its bolts (10 off): outside, inside, length [E], half in the block
HEAD_DOWEL = (16.0, 12.6, 12.0)         # [C] ring dowel ETC8352, head to block, 2 off ([M] "2 locating dowels are fitted in cylinder block"): outside, inside, length [E]
HEAD_DOWEL_BOLTS = (0, 9)               # [E] the head bolts (numbered from 0 in HEAD_BOLTS) the two dowels are drawn round: front on the manifold side, rear on the cam side
REAR_SEAL_GASKET_T = 0.5                # [C] gasket ERR6811 between the rear oil seal housing and the block; thickness [E]
T_SEAL = (5.0, 4.0, 9.0, 1.5)           # [C+M] side seal ERR913 in each side of the rear main cap: stem width, stem depth, bar width, bar thickness [E]
SIDE_COVER_THREAD = "M8"                # [C] bolts of the two cover faces on the cam side (breather cover FS108256, vacuum pump FS108207); v5 to v7 drew M6
CAM_SHOULDER_X = BLOCK_FRONT_X + 25.0   # [E] where the camshaft's nose starts (the front end of its seal land): 1 mm in front of the seal, so the gear hub's flange fits behind the gear as the pump's does
CAM_NOSE_END_X = CAM_SHOULDER_X + 11.5  # [E] front end of the nose, inside the hub
CAM_DOWEL = (5.0, 18.0, CAM_SHOULDER_X - 5.5, CAM_SHOULDER_X + 4.5)   # [C+D] dowel pin ERR4709 between camshaft and hub: diameter, distance from the axis, back end, front end [E]
CAM_GEAR_BOLT = ("M12", 45)             # [C] camshaft gear bolt BX112091 with special washer BDU1496L (to 1996; M12 x 40 without the washer after)
COVER_BOLTS_THROUGH = (3, 8, 10)        # [C+E] joint holes whose bolts go through into the block: the catalogue has four long cover bolts (2 x 100, 2 x 110), and one of them is the bolt inside
HOUSING_DOWELS = ((33.4, 143.6), (-178.0, 24.0))   # [E] two of the four pins 6395L, housing to block: the first where the gasket shows a hole at joint hole 5, the second a choice
HOUSING_DOWEL = (8.0, 14.0)             # [E] their diameter and length
# The eleven manifold fixings of MANIFOLD_STUDS, by what the catalogue fits there: seven M10 x 35
# studs with nuts (13, 14: the exhaust manifold), two M8 x 25 studs with nuts (6, 8) and two
# M8 x 85 bolts (7) for the inlet manifold. Which hole takes which is [E], from where the exhaust
# ports (1, 4, 5, 8) and the inlet ports lie.
MANIFOLD_FIXING_KIND = ("M10 stud", "M10 stud", "M8 bolt", "M8 bolt", "M10 stud", "M10 stud", "M10 stud", "M10 stud", "M8 stud", "M8 stud", "M10 stud")
MANIFOLD_STUD_OUT = {"M10 stud": 35.0, "M8 stud": 25.0}     # [C] TE110071 and TE108052: the length that stands out of the head
# MANIFOLD_STUDS had the two outer studs of the upper row at X = +/-170.7, 6.7 mm from the head bolts at
# +/-164: an M10 stud cannot be there. They are moved out to +/-176.5 (the trace is +/- 5), which leaves a
# 2 mm wall to the bolt hole. Head v2 and everything after it use this table.
MANIFOLD_STUDS_V2 = tuple(((176.5 if x > 0 else -176.5), h) if abs(abs(x) - 170.7) < 0.01 else (x, h) for x, h in MANIFOLD_STUDS)
MANIFOLD_STUD_IN = 1.5                  # [E] and the length in the head, in diameters


# ---- section 6: oil system (block v9, crank train v4, timing case v3, oil system v1) ---------------
# Sources: [M] overhaul manual text (7 pump cover screws, relief spring 68 mm free, 22 sump bolts,
# pick-up pipe held by one bolt to the housing and by bolts into main cap bolts, jets on banjo bolts
# with a non-return valve); [D] the catalogue's exploded drawings; [P] photos (LandyZone thread
# 285234: pump cover 90063 and 90494, pick-up and return pipe 90495, sump 90496, jet 90477; sellers'
# photos of the rotors, the sump and the filter adaptor). No source gave a size: all sizes are [E].
OIL_PUMP_LOBES = 8                      # [P] teeth on the inner rotor (sellers' photos of rotor set STC3407); the outer ring has one more
OIL_PUMP_ECC = 2.6                      # [E] the outer rotor's centre is this far from the crank axis ...
OIL_PUMP_ECC_DIR = -90.0                # [E] ... in this direction, degrees from +Y toward +Z: straight down
OIL_PUMP_POCKET = (85.0, 14.0)          # [E] rotor pocket in the timing gear housing: diameter, depth (the inner rotor sits on the crank's 45 mm step, so the set is bigger than the 76 that timing case v1 and v2 drew)
OIL_PUMP_PLATE = (111.0, 3.0, 48.0)     # [P+E] pump cover plate on the back of the pump body, seven-sided with a screw in each corner [P]: across the corners, thickness, hole for the crank
OIL_PUMP_SCREWS = (7, 49.5, "M5", 12, 154.3)  # [M: 7 screws] count, radius, size [E], length [E], angle of the first (degrees from +Y; set so the relief valve bore passes between two screws)
RELIEF_VALVE = (244.5, -56.0, 11.0, 17.6)     # [D+E] relief valve in the housing, pointing straight down with its plug at the bottom [D]: X, Y, bore, diameter of the column it is in
RELIEF_VALVE_Z = (-62.0, 6.0)           # [E] the bore runs from the plug face up to here (above the crank axis); short enough that the 68 mm spring [M] is compressed
RELIEF_PLUG = ("M12", 10)               # [M: threaded plug, 17 Nm] size [E] and length under the head
OIL_INLET = (243.0, 10.0, 13.0, -64.0)  # [M+E] pump inlet the pick-up pipe pushes into, on the bottom of the pump body: X, Y, bore, height of its face
OIL_INLET_BOLT_Y = 28.0                 # [M: one bolt] where the bolt of the pick-up pipe's flange is
OIL_INLET_BOSS = (236.0, 250.0, 0.0, 38.0, -45.0)   # [E] the boss both are in: X0, X1, Y0, Y1, top
OIL_INLET_CHAMBER = (-72.0, 52.0, -47.0, 256.0, 2.0)   # [E] the chamber under the pump body that the pick-up pipe comes up into, open to the sump: Y0, Y1, roof, how far forward it reaches (it bulges 6 mm into the floor of the belt case), wall
JET_WEBS = (1, 3)                       # [C+E] main bearing webs (numbered from 0 in MAIN_X) that carry the piston cooling jets: two each, one for the cylinder in front and one for the cylinder behind (the catalogue has one part for cylinders 1 and 3 and its mirror image for 2 and 4)
JET_Y = (-84.0, -96.0)                  # [E] the jets' bolts, across the engine, for the jet in front of the web and the one behind it (staggered so the two bolt heads clear each other): on the underside of the web, outside the main cap, on the cam side (the pick-up pipe runs down the other side)
JET_X = 6.5                             # [E] and along the engine, each side of the web's middle
JET_BOLT = ("M8", 22)                   # [P+E] banjo bolt ETC5592 (the manual: 17 Nm)
JET_HOLE_DEPTH = 14.0                   # [E] depth of its hole in the block
PICKUP_CAP = 3                          # [M+P] the main cap (numbered from 0) whose two bolts carry the pick-up pipe's bracket: the strainer sits under cap 4 in the photo. Its bolts are the two "setscrews" ERR3419, with a tapped hole in the head
PICKUP_BOLT = ("M6", 16)                # [C] FS106161
PICKUP_BOLT_HOLE = 15.0                 # [E] depth of that tapped hole
OIL_FILTER_BOLT_DEPTH = 22.0            # [E] depth of the four M10 holes of the oil filter adaptor's face (its M10 x 30 bolts [C] reach 19 in)
DRAIN_BOLT_DEPTH = 17.0                 # [E] depth of the M8 holes of the two oil drain flanges on the block (their M8 x 20 bolts [C] reach 15 in)
SUMP_SEALANT_T = 0.9                    # [M+E] the sump is sealed with a bead of sealant, no gasket [C]; drawn as a gap this thick (the rear cap's side seals stand 0.8 proud into it [M])


def timing_holes_in_block_v8():
    """The tapped M8 holes the timing case needs in the block's front face from block v8 on."""
    return HOUSING_BOLTS + tuple(COVER_JOINT_HOLES[n - 1] for n in COVER_BOLTS_THROUGH) + (COVER_BOLT_INSIDE,)


def timing_holes_in_block():
    """Every M8 hole the timing case needs in the block's front face: (Y, Z above the crank)."""
    return HOUSING_BOLTS + tuple(COVER_JOINT_HOLES[n - 1] for n in COVER_BOLTS_TO_BLOCK) + (COVER_BOLT_INSIDE,)


def head_bolt_seat(y):
    """Height above the head face at which the head bolt at this Y seats."""
    return HEAD_BOLT_SEAT_LOW_H if y < -90 else HEAD_BOLT_SEAT_H


def head_bolt_reach(y, length):
    """How far the head bolt at this Y goes into the block."""
    return length - head_bolt_seat(y) - HEAD_GASKET_T


def z(rel):
    """Height in the shared coordinates of a level given relative to the crank axis."""
    return CRANK_Z + rel


# ----------------------------------------------------------------------------- section 7: cooling
# Positions are (Y, Z above the crank) seen from the front unless they say otherwise. Sources: the
# catalogue's drawings (coolant pump, thermostat housing, cooling fan); LandyZone 90481 and 92518
# (the block's front with the timing case on: the three-cornered water port on an ear at the top,
# manifold side); a square-on photo of a 300Tdi's front with the timing cover off and the ancillary
# pulleys on (scaled by the timing gears, +/- 15 mm for parts that stand nearer the camera);
# sellers' photos of the pump housing ERR3736 and of the two gaskets side by side.
PUMP_PORT = (83.0, 208.0)               # [P] middle of the water port the pump housing feeds, +/- 8
PUMP_PORT_BOLTS = ((63.0, 191.0), (108.0, 189.0), (79.0, 241.0))    # [P] its three M8 holes: 45, 52 and 60 mm apart (45, 54, 55 on the pump gasket, scaled by its ring)
PUMP_PORT_FACE_X = BLOCK_FRONT_X        # [E] the port's face is level with the block's front face: the steel P gasket is flat and also lies on that face (block v2 to v10 drew a lug 9 mm proud here)
PUMP_PORT_EAR = (12.0, 26.0)            # [E] metal round each of those holes; thickness of the ear
PUMP_PORT_D = 22.0                      # [E] the passage from the port into the water jacket
PUMP_PORT_HOLE_DEPTH = 24.0             # [E] depth of the three holes (M8 x 120 bolts [C] through pump and housing)
P_GASKET_T = 1.0                        # [C+E] P gasket PET100790 ("distance piece"): steel
P_GASKET_FOOT = (74.0, 84.0)            # [E] lower end of the gasket's leg: the M8 x 52 stud [C]
PUMP_HOUSING_BOLT = (66.0, 140.0)       # [E] the M8 x 65 bolt [C] of the pump housing
# The same places measured on the bare pump housing (seven photos solved together with the pump shaft, the tensioner's stud and the steering
# pump's place as anchors, leftover misfit up to 3 mm; December 2026; its bolt spacing checked on a photo of an engine with the bare
# housing on it). They replace the four above from block v15, cooling v8 and ancillaries v7 on; cooling v8 holds the same numbers.
PUMP_PORT_V8 = (85.5, 226.0)            # [Ph] middle of the water port, a four-sided opening with its narrow end up, about 28 to 34 wide, 39 high
PUMP_PORT_BOLTS_V8 = ((63.6, 211.7), (105.7, 211.0), (85.3, 260.2))     # [Ph] its three bolts
PUMP_LEG_BOLTS_V8 = ((67.5, 61.1), (109.7, 60.3))    # [Ph] the leg's two fixings on the block: the M8 stud and the M8 x 65 bolt (which is which is a guess)
# The two side openings on the injection pump side and the lift pump's face, from two photos of bare blocks solved together (1 to 3 px per
# 1000, December 2026); they replace block v14's WINDOW_XS, COVER_BOLTS, LIFT_PUMP_Z and LIFT_PUMP_SLOT_Z from block v15 on. (X, Z above the crank)
SIDE_OPENING_X_V15 = (122.5, -115.0)    # [Ph] middle of the front opening (breather cover) and of the rear one (vacuum pump)
SIDE_OPENING_Z_V15 = 180.8              # [Ph]
SIDE_OPENING_FACE_V15 = (118.0, 97.0, 82.0, 63.0)    # [Ph] machined frame: length, height; opening: length, height
SIDE_BOLTS_FRONT_V15 = ((-48.5, 26.3), (48.5, 26.3), (-48.5, -26.3), (48.5, -26.3), (3.5, 38.0), (-13.0, -38.0))    # [Ph] six M8 holes from its middle, +/- 1.5
SIDE_BOLTS_REAR_V15 = ((-48.5, 26.3), (48.5, 26.3), (-48.5, -26.3), (48.5, -26.3), (-13.0, 38.0), (3.5, -38.0))     # [Ph] the same pattern upside down
LIFT_PUMP_FACE_V15 = (-155.0, 2.0, 188.0, 23.0, 178.0)   # [Ph] the lift pump's face: Y (23 further out than the side openings' faces), X, height of its two studs, half their spacing, height of the lever's slot
LIFT_PUMP_FACE_V16 = (-155.0, 1.3, 185.3, 22.7)   # [Ph] v16: the same, read on its own face in photos 23 and 09 (they agree to 1 mm): Y, X, height of the studs, half their spacing
LIFT_PUMP_OUTLINE_V16 = ((-22.7, 0.0, 10.5), (22.7, 0.0, 10.5), (0.0, 16.2, 11.0), (0.0, -28.5, 13.8))   # [Ph] the face's outline: circles (X, height from the studs, radius) with straight tangents
LIFT_PUMP_SLOT_V16 = (-8.6, 11.6, 157.0, 201.0)   # [Ph] the slot the pump's arm goes in through: X from, to, height from, to (v15: 13 x 32)
BLOCK_FRONT_HOLE_DEPTH = 22.0           # [E] depth of those two tapped holes in the block's front face
WATER_PUMP = (177.0, 312.0)             # [P] water pump shaft, +/- 15: beside the head, outside the block's width
BELT_TENSIONER_PAD = (-10.0, 285.0)     # [P] round pad on the pump housing that carries the ancillary belt tensioner (the tensioner comes with section 10)
PAS_PUMP = (123.0, 149.0)               # [P] power steering pump shaft, in the frame of the pump housing (the pump comes with section 10)
ALTERNATOR_AT = (250.0, 180.0)          # [P] alternator shaft, +/- 20 (section 10)
FAN_AXIS = (-82.0, 181.0)               # [P] the fan runs on the front cover's spindle (timing case v4 FAN_BOSS)
THERMOSTAT_BOLTS = ((-32.0, 20.0), (20.0, 20.0), (-32.0, 58.0), (20.0, 58.0))   # [E] (Y, height above the head's bottom face): four M8 x 25 [C] in the head's front end; below the rocker chamber's floor, clear of the head bolts
THERMOSTAT_PORT = (-6.0, 39.0, 28.0, 26.0)   # [E] the head's water outlet inside them: Y, height, width, height of the opening
# The head's front face as the photo of a bare head shows it (reference/photos/bare parts/head/05.jpg) and the bare thermostat housing's flange confirms
# (spacing +/- 2 mm, place +/- 4 mm); from head v12 and cooling v8 on. (Y, height above the head's bottom face)
THERMOSTAT_BOLTS_V12 = ((-29.0, 18.5), (35.0, 18.5), (-29.0, 62.5), (35.0, 81.0))      # [Ph] a trapezoid, higher on the manifold side
THERMOSTAT_OUTLET_V12 = ((-24.0, 21.0), (28.0, 21.0), (28.0, 67.0), (21.0, 78.0), (14.0, 76.0), (-6.0, 65.0), (-19.0, 56.0), (-24.0, 47.0))   # [Ph] the water outlet, corners well rounded
FRONT_PAD_V12 = ((-41.0, 8.0), (37.0, 8.0), (45.0, 15.0), (47.0, 38.0), (53.0, 44.0), (77.0, 45.0), (77.0, 62.0), (67.0, 73.0), (66.0, 85.0),
                 (52.0, 89.0), (25.0, 88.0), (8.0, 82.0), (-21.0, 78.0), (-36.0, 69.0), (-41.0, 57.0))     # [Ph] the raised machined pad round both, which also carries the front lifting bracket
FRONT_LIFT_BOLTS_V12 = ((58.0, 81.0), (70.5, 55.5))                     # [Ph] the front lifting bracket's two holes
HEAD_SENDER = (62.0, 38.0)              # [E] temperature gauge sender ERR2081 in the head's front end: Y, height (the catalogue lists it with the head; where is not known)
HEAD_SENDER_TOP = (-18.0, 63.0)         # [V] (head v11, cooling v6; 2026-12-21) where it really is: upright in the bolt shelf, X, Y (his walk-round video; also on the Mahker engine). HEAD_SENDER above is the older versions' guess
COOLANT_ADAPTOR = (-188.5, 62.0)        # [V] the coolant pipe adaptor 624091, the heater hose's tail, upright in the shelf near its rear end: X, Y


# ---- section 8: fuel (injection pump, lift pump, injector pipes, spill return) ---------------------
# Sources: the catalogue's drawings (injection pump, injectors and pipes, fuel pump); a square-on
# photo of a rebuilt engine from the cam side (LR4x4 forum, "Odd 300Tdi injection pump problem":
# pump, lift pump, injectors, spill rail, clamps all in place, pipes off); sellers' photos of the
# pump ERR4046 / ERR4419 from four sides, of the injector ERR3339 (one sharp one), the clamp
# ERR3780, the lift pump ERR5057, the four pipes and the spill rail MJN100910.
# The injector is a plain pencil-shaped cylinder (head v1 to v4 drew it stepped, 21 mm thick):
# everything below is measured along it from the nozzle tip, off the sharp photo, scaled by the
# 7 mm nozzle the sealing washer fits [C]. +/- 5 % on the lengths.
INJECTOR_D = 17.0                       # [P] body and nozzle nut
INJECTOR_LEAN_V14 = 19.5                # [Ph + V] the lean from head v14 and fuel v9 on (INJECTOR_LEAN, 22.5, is what head v10 to v13 and fuel v5 to v8 had). The pipes enter their
#   nuts at Y -61 +/- 1, 166 to 170 above the head's face, in four photos of two engines, and the walk-round video has the nuts at Y -62 to -64. The
#   joint face is 20 higher than those versions had it, so the injector passes the scallop's end (Y -40) well further out.
INJECTOR_L = 181.0                      # [P] nozzle tip to the end of the pipe thread
INJECTOR_L_V14 = 179.0                  # [Ph] head v14, fuel v9: measured again along a seller's photo (its 7 mm nozzle and 17 mm body give the scale):
INJECTOR_BANJO_V14 = (152.3, "M6")      #   length, spill hole,
INJECTOR_THREAD_V14 = (164.5, 14.0)     #   where the pipe thread starts and its diameter (twice the nozzle's)
INJECTOR_NOZZLE_L = 26.5                # [P] nozzle standing out of the nozzle nut (the sealing washer sits against the nut's end)
INJECTOR_NUT = (35.0, 66.5, 69.5)       # [P] nozzle nut: end of its hexagon, its top end, top of the collar above it
INJECTOR_HOLES = (94.0, 4.5)            # [P] two small cross holes in the body: where, diameter
INJECTOR_FLAT = (125.0, 147.0, 13.0)    # [P] the two flats the clamp's fork sits on: from, to, width across them [E]
INJECTOR_BANJO = (157.0, "M6")          # [P+C] tapped hole for the spill pipe's banjo bolt ("banjo bolt, 6 mm"): where; it faces outward on the engine
INJECTOR_THREAD = (170.5, 12.0)         # [P] where the pipe thread starts; M12 x 1.5 (17 mm union nuts)
INJECTOR_OUT = 2.5                      # [E] how far the nozzle tip stands out of the head face (head v1 to v4: NOZZLE)
INJECTOR_CLAMP_FACE = 118.0             # [P] the head's sloping face under each clamp, up the injector line from the head face. The clamp is a
                                        #     flat plate [P] with its fork on the injector's flats and its heel on the roll pin, so this face is
                                        #     just under the flats; head v1 to v4 had it at 88 (INJ_FACE), from a photo taken from above
INJECTOR_BORE = 17.4                    # [E] the head's bore for it
# Injection pump: Bosch VE on three studs behind the timing gear housing. Its own shape and sizes
# are in "08 fuel/v1/fuel.py"; here is how it sits on the engine.
INJ_PUMP_FACE_X = BLOCK_FRONT_X + 0.5   # [P] the housing's face the pump flange bolts to: level with the housing's back. Timing case v1 to v4 had it
                                        #     14 mm further back on a drum (PUMP_FACE_X 218.5); the engine photo shows the flange close up against the
                                        #     housing, and the pump's own shaft (flange to hub, sellers' photos) fits the gear only this far forward
INJ_PUMP_CANT = 33.0                    # [P] degrees the pump leans outward (its top away from the block), +/- 6: 37 from the three studs against the
                                        #     flange's own pattern (one ear straight down when the pump is upright), 28 from the engine photo
INJ_PUMP_LENGTH = 182.0                 # [P] flange face to the back of the distributor head, +/- 10 (delivery valves stand another 30 out)
LIFT_PUMP_SPACER = 12.0                 # [D+E] insulating block between the lift pump and the engine, a gasket each side (the drawing; thickness set so the M8 x 30 bolts [C] fit the block's holes)
LIFT_PUMP_GASKET_T = 0.8                # [E]


# ---- dipstick (block v12, oil system v3; 2026-12-08) ------------------------------------------------
# From two photos the owner sent: one of a 300Tdi's manifold side from below (the tube coming down
# past the alternator to the block, its bracket screwed to the block), matched to block v11 by the
# front core plug and the coolant drain plug under it; and one of a new engine from above (the
# yellow handle just behind the water pump housing, beside the front of the inlet manifold). The
# tube goes into the round boss low on the skirt that block v3 to v11 drew as a "boss with a large
# hole" (BIG_HOLE_BOSS in the block's tables); in the photo it is behind a bracket, so that it is this
# boss is a reading, not a sighting. The drilling's direction and everything inside are estimates.
DIPSTICK_BOSS_AT = (88.9, -11.5)        # [P] X, height of the boss on the skirt (block v11's BIG_HOLE_BOSS)
DIPSTICK_DIR = (-0.25, -0.40, -0.88)    # [E] the drilling, from the boss into the engine: back, in, down (the stick ends in the sump's well, clear of the crank and the pick-up pipe)
DIPSTICK_BOSS = (28.0, 40.0, 12.0)      # [E] the boss round the drilling: diameter, length along it, how far its face stands out along it from v11's pad face (the pad is gone in v12)
DIPSTICK_BORE = (15.8, 22.0, 9.0)       # [E] counterbore for the tube and its O-ring: diameter, depth; the drilling on into the crankcase
DIPSTICK_TUBE = (12.0, 1.5, 18.0)       # [E] tube ERR4697: outside, wall, how far it goes into the counterbore
DIPSTICK_CLIP = (207.0, 132.0, 165.0)   # [P+E] X, Y, height where the tube's bracket holds it
DIPSTICK_SCREW = (207.0, 153.0, 84.0)   # [P+E] the bracket's M8 x 16 screw [C]: X, height, face of its boss on the block
DIPSTICK_TOP = ((220.0, 142.0, 250.0), (222.0, 146.0, 365.0))   # [P] the tube's last bend and its top end (X, Y, height): behind the water pump housing, beside the head's front end
DIPSTICK_TIP = -180.0                   # [E] height of the stick's tip: in the sump's well, 32 below the shallow floor
DIPSTICK_MARKS = (-132.0, -142.0)       # [E] full and add-oil marks on the stick: the oil 16 and 6 mm over the shallow floor



# ---- ancillary belt drive (crank train v5, cooling v2, ancillaries v1) -----------------------------
# The pulleys stay where section 7 put them (WATER_PUMP, BELT_TENSIONER_PAD, PAS_PUMP, ALTERNATOR_AT,
# FAN_AXIS). The catalogue's belt drawing ST3468, scaled so its belt is 1580 mm, puts the injection
# pump's gear 314 mm from the crank (the model has 319), so the drawing is to scale, and it agrees
# with those places to within 20 mm. The drawing also shows the route: the power steering pump is
# driven by the belt's flat back (its pulley ERR3733 is smooth in sellers' photos), like the
# tensioner's pulley; every other pulley has grooves.
CRANK_PULLEY_OD = 164.0                 # [C] ERR2220 as IJS 17-1227: 164 across, 38 bore, 7 grooves
AUX_PULLEYS = {"water pump": 128.0, "fan": 151.0, "power steering": 124.0, "tensioner": 76.0, "alternator": 49.0}   # [P+C] outside diameters: fan as section 7 (the drawing agrees); water pump and power steering between the photo and the drawing, no bigger than their 13 cm boxes; tensioner as the drawing; alternator [C] (STC3202, the later 49 mm pulley)
TENSIONER_ARM = (72.0, 20.6)            # [P] the automatic tensioner's arm, pivot to pulley: length, direction as drawn (degrees from +Y toward +Z); ancillaries v1 turns it to where the belt is its catalogue length
AUX_BELT = (7, 3.56, 1580.0)            # [C] ERR5911 = Dayco 7PK1580: ribs, rib pitch, effective length (ERR3287, 1595 mm, goes with the early 61 mm alternator pulley)
AUX_BELT_CORD = (1.0, 2.0)              # [E] the belt's cord line (where its length is measured) beyond a grooved pulley's outside, beyond a smooth pulley the belt's back runs on
AUX_BELT_X1 = CRANK_FRONT_X + 36.0      # [E] front edge of the belt: 2 mm behind the front of the crank pulley's rim, so the ribs are at the rim's front (the damper ring behind them): the water pump's long bolts fix how far forward its pulley can be
AUX_BELT_X0 = AUX_BELT_X1 - AUX_BELT[0] * AUX_BELT[1]


# ---- manifolds and turbo (section 9 v1; 2026-12-10) -------------------------------------------------
# From the factory drawings (JLR Classic catalogue: manifolds, turbocharger; the 300Tdi manual's
# exhaust manifold figures RR4213 and RR4214) and a drawing of the exhaust manifold with its turbo:
# the Garrett T250-04's turbine housing is cast with the middle of the exhaust manifold and bolts
# straight onto exhaust ports 4 and 5 (three of the seven M10 studs); the pipes from ports 1 and 8
# push into it from the front and the back. The turbo hangs under it with its shaft along the
# engine, the turbine to the front (its outlet turns down to the three-stud down-pipe flange) and
# the compressor to the back (its inlet faces back, to the air filter hose). The inlet manifold
# ERR3481 is a long ribbed box above the exhaust, on two twin-port runners. Positions are [E]
# unless marked.
MANIFOLD_GASKET_T = 1.2                 # [E] ERR3785, one sheet for all eight ports
EXHAUST_PIPE_LINE = (130.0, 280.0)      # [E] Y, height above the crank of the two exhaust pipes' straight runs: under the inlet runners' bends, outboard of their lower studs' nuts
EXHAUST_PIPE_LINE_V9 = (166.0, 324.0)   # [V] (manifolds v9, 2026-12-21) where they really run: level with the ports; circles fitted to the video's points on both pipes (Y 161 to 168, 324)
TURBO_AXIS = (160.0, 190.0)             # [P+E] Y, height above the crank of the turbo's shaft (RR4213: under the middle of the exhaust manifold)
TURBO_TURBINE_X = 0.0                   # [P+E] the turbine wheel under the middle of ports 4 and 5
INLET_PLENUM = (-232.0, 195.0, 104.0, 174.0, 362.0, 432.0)   # [P+E] the inlet manifold's box: X from, to; Y from, to; height from, to (above the crank)
INLET_NECK = (228.0, 210.0, 405.0, 62.0)  # [P+E] its intake spigot: X of its end, Y, height above the crank, outside diameter: outboard of the dipstick's handle (his photo from above)
TURBO_OIL_FEED_AT = (47.2, 28.3)        # [P] X, height: the turbo's oil feed adaptor goes into the hex-plugged hole on the skirt (block v3 to v12's "gallery plug"; block v13 leaves the plug out). A reading, not a sighting
TURBO_OIL_DRAIN_AT = (1.0, 89.5)        # [P] X, height: the drain pipe's adaptor goes into the middle of the two-bolt boss on the ledge (block's TURBO_DRAIN)

# ---- manifolds and turbo, section 9 v2 (2026-12-10) -------------------------------------------------
# v1 drew the inlet manifold as a narrow box against the head on four thin runners. Four seller photos of
# ERR3481 (casting HRC2636; scaled by the flanges' port spacing), the catalogue drawing and a photo of a
# clean engine show a wide box with lengthwise fins and the oval badge on TOP, standing outboard of the
# head over the exhaust, on two legs; each leg is two runners rising at a slant from a twin-port flange
# (a hole at its top for the M8 x 85 bolt, an open slot at its bottom for the stud). The intake spigot
# points forward out of the front end. His own photo of the turbo shows the wastegate can above the
# compressor, not under it.
INLET_BOX_V2 = (-212.0, 198.0, 120.0, 234.0, 376.0, 442.0)   # [P+E] the box: X from, to; Y from, to; height from, to (above the crank). About 410 long and 114 wide on top (photos from above, +/- 10); its side 40 to 50 tall in a photo square to the flanges, and the runners rise about 55 from the ports to its bottom
INLET_SPIGOT_V2 = (232.0, 190.0, 414.0, 51.0)  # [P+E] intake spigot out of the box's front end along +X: X of its end, Y, height above the crank, outside diameter (a 40-60 mm hose clip on it in the clean engine photo)

# ---- section 9 v6: the inlet manifold again, from photos of whole engines from above and from the front (a crated engine, two
# rebuilt engines on a stand, one in a Defender). Against the rocker cover in those photos the box is about as wide as the cover,
# its inboard wall is some 20 mm from the head's manifold face (the heater rail just fits between), its sides are about 48 tall,
# and the finned top is only three quarters of the length: the front quarter is a neck tapering to the hose spigot, whose
# outboard side carries straight on from the box's outboard wall. The V2 values above stay for the versions that used them.
INLET_BOX_V3 = (-205.0, 160.0, 98.0, 220.0, 394.0, 442.0)   # [P] the finned box: X from, to; Y from, to; height from, to (above the crank), +/- 8
INLET_SPIGOT_V3 = (236.0, 190.0, 408.0, 57.0)   # [P] hose spigot along +X: X of its end, Y, height above the crank, outside diameter (about half the box's width in the photos)
INLET_NECK_V3 = 198.0                            # [P] X where the tapered neck has become the round spigot

# ---- section 10 v4, the back of the engine: flywheel housing, starter, vacuum pump (2026-12-12) ------------
# The flywheel housing ERR4723 is a cast bell bolted to the block's rear face before the flywheel goes on:
# a front wall with a D-shaped opening round the rear oil seal housing, a bell round the flywheel, gearbox
# studs on its rim, and a round boss high on the manifold side that the starter's nose goes through
# (sellers' photos of ERR4723 / HRC2491 from both sides, LandyZone 190217's rear photos, a photo of an
# engine on a stand with the flywheel fitted). The catalogue lists twelve bolts to the block, six M10 x 30
# and six M10 x 35; six heads show inside the bell in the rear photos (FLYWHEEL_HOUSING_BOLTS).
FLYWHEEL_HOUSING_BOLT_DEPTH = 20.0      # [E] (block v14) the six tapped holes for the bolts from behind: an M10 x 30 through the housing's 12 mm wall reaches 18 in (block v13: 12 deep). Where the flange stands free of the crankcase they come out through its front
FLYWHEEL_HOUSING_FRONT_BOLTS = ((134.0, -20.0), (126.0, 66.0), (93.0, 104.0), (-138.0, -22.0), (-137.0, 8.0), (-128.0, 62.0))   # [E] (Y, Z above crank) the six M10 x 35 that are not seen from behind: drawn from the front, through the block's flange into the housing, where the flange stands free of the crankcase (found from slices of the block: room for the head in front, 26 from the bolts from behind, clear of the starter). No photo shows them
FLYWHEEL_HOUSING_DOWELS = (2, 3)        # [E] which two of FLYWHEEL_HOUSING_BOLTS go through the ring dowels FRC2482 (the block's drawing has two on the rear face; which two is a choice)
FLYWHEEL_HOUSING_DOWEL = (15.0, 10.6, 12.0)   # [C+E] ring dowel FRC2482: outside (catalogue: 15.0), inside, length [E]; half in the block, half in the housing
STARTER_AXIS = (196.0, 36.0)            # [C+P] the starter's axis: its distance from the crank's (the 103-tooth ring gear and the 9-tooth pinion at module 3.5 mesh at 196), and its direction, degrees up from the manifold side (+Y): 36, from LandyZone 190217's rear photo fitted to the six traced housing bolts (+/- 5)
