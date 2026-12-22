"""300Tdi engine, section 7, version 9: the cooling system on the engine.

    python "engine_300tdi/07 cooling/v9/cooling.py"                      everything, then the checks (about 3 minutes; needs the graphics card)
    python "engine_300tdi/07 cooling/v9/cooling.py" pump thermostat      only those groups, no checks (groups: pump, water, thermostat, hose, fan, rail)
    python "engine_300tdi/07 cooling/v9/cooling.py" check                only the checks
    set CASTING_VOXEL=1.2 for a coarse, quick grid while shaping a casting

What changed from v8: the four castings are sculpted (castings.py, with partlib.casting) instead of built from CAD walls and fillets. This file cuts
the machined faces, bores and holes into them, where v8 had them. Every other part is v8's. Comparison: reference/photos/checks/redraw 2026-12-22/.
    pump housing     walls, ribs and columns with the die's draft, thickest at its parting line; every rib and wall line laid over seven photos through
                     their cameras: the alternator's hollow widens toward the back, the ribs from the port run up to the alternator's column, the front
                     lattice is a V with one branch, a web runs from the domed boss to the arm's top wall, the crescent behind the pad is a
                     shallow tray, the round face is 9 thick at its rim (14), the port's corners are round, two ears on the round face.
                     The spigot is slimmer and shorter (42.6 across, lip 45.6, end at Y 266; v8 46, 49, 270), the bypass boss smaller and lower.
    pump             three photos solved together again (bolts and shaft within 1.5 mm): the cover stands 3.5 in front of the bolt faces (v8 9), a gutter
                     with pads round it, a hollow round the nose, ribs at 49, 133, 210 and 315 degrees, the block with the weep hole; hollow behind.
    thermostat housing  smooth duct and box, hollows for the bolts' heads, the box reaching out to the elbow's joint, hollow inside.
    elbow            one swelling pipe out of the joint, two bosses melting into it, the raised band only underneath, a bead at the mouth.
Drawn differently from the photos, on purpose (all because of what stands next to them)
    - The front edge of the leg's wall beside the timing case leans in by up to 4.5, and its left column, inner bolt column and the pad are hollowed or
      flattened as in v8: the timing case's flange is there.
    - The larger hole in the pad is 11 in front (v8 13.5, the casting about 18): it would break out where the pad is flattened.
    - The photos of the bare thermostat housing put the elbow's joint, its bolts and the plug 5 to 6 lower above the flange's holes than the video does,
      and those of the bare elbow put its mouth 6 higher. The video's places are kept.
    - The corner that carries the small spigot stands 4.6 in front of the box (about 2 on the casting), or the spigot's seat would break out.
Guesses: the insides, the wall thicknesses nobody can see, the depth of the pump's hollow back.

What changed in v8 (still in), from v7: four parts redrawn from sellers' photos of the bare parts, and what bolts to them moved with them.
Each was measured by solving the cameras of several photos together ([P] below: good to about 2 mm in shape).
Comparisons: reference/photos/checks/redraw 2026-12-21/.
    pump housing (ERR3736)  the real casting: the round face and chamber, the arm with its floor, lattice in front and fan
                 of ribs behind, the port with three bolts, the spigot, and the deep leg with its columns, tab and the
                 hollow for the alternator. Eight photos, 21 holes. Its depth came out at 87.5 (the model has 87).
                 The port is about 20 higher than before, and the two bolts at the foot of the leg stand side by side.
                 tdi300 (..._V8) and block v15 follow; FRAME, FRAME_EXTRA, ALT_BOLT are for "10 ancillaries" v7.
    pump, gasket, bolts     follow the housing's joint: the ring bolts are not on one circle, the cover over the way to
                 the port is broad, the impeller is smaller (54; it would not fit the real chamber) [E].
    thermostat housing (ERR3479)  a flange with two holes and two open slots in a trapezoid, a wide mouth, a duct that
                 rises forward into the box, a black cap, screwed-in spigots. Five photos. The head's own front face shows
                 the same holes (tdi300 ..._V12, head v12).
    elbow (ERR3737)         a wider bend that falls 8 on its way to the mouth, two round bosses under it (v7: one), a lip at
                 the very end, bolts 69 apart (v7: 82).
    viscous coupling (ERR2266)    a wide shallow dish, 168 over the fins (v7: 144), finned on both faces, a 32 mm nut with a
                 collar, four bosses for the fan on the engine's side. Two photos for the shape, the crate photo for the size.
    fan          sits behind the coupling, bolted to those bosses (circle 83, v7: 132) with its bolts from the engine's side;
                 a round hub and broader blades.
    bypass       both spigots are 21.5 (v7: 26); the lower one stands 17 further back (X 285).
    new part     "thermostat housing small spigot"; nothing removed.

Drawn differently from the photos, on purpose
    - The tensioner pad's face is at X 300; on the casting it is at X 281. The stud and pulley in his video want 300. OPEN QUESTION.
    - The leg's wall beside the timing case leans (v9, above), and the bosses by the leg's inner bolt, the left column and
      the pad are flattened, all to clear the timing case's flange by 1; that flange is probably drawn about 5 % large.
    - The leg's two bolts stand 2.3 further out than measured, so the nut clears the same flange.
    - The two upper bosses of the leg are shaved by 2 to 3 so the window clears 46.5 round the steering pump.
Guesses: the front face of the coupling, the insides of the castings, wall thicknesses nobody can see, the impeller, what the
sensor in the thermostat housing screws into, which of the leg's two bolts is the stud. The fan is still 430 across; the crate
photo says nearer 450. The hollow for the alternator is centred at (228, 190); the model's alternator stands at (243, 196).

What changed in v7 (still in), from v6: the fan drive, to suit the front cover drawn from the bare part (timing case v10): the
hub's flange at X 391.5, a thicker nose (24), the fan pulley's middle 13 in front of its rim.
What changed in v6 (still in), from v5: places and sizes at the front from the geometry audit of 2026-12-21
(reference/photos/checks/geometry audit 2026-12-21/findings.md): the owner's walk-round video as a point cloud, 1 to 3 mm, and
his photo 8 for the pulleys. From it: water pump shaft (163, 309), alternator (243, 196), tensioner stud (-19, 290), the elbow's
mouth, the thermostat housing's front and top, pulley sizes, the lips each side of the belt, the heater rail, the sender.
What versions 2 to 5 changed, and where each number they set came from, is in v5's notes.

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. Positions in
the parameter block are (Y, Z above the crank) seen from the front. [V] = measured in his video,
[P] = from photos, [C] = catalogue, [E] = estimate.
"""
import json
import math
import pathlib
import sys
import time

import numpy as np
import trimesh

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
from build123d import *  # noqa: E402,F401,F403
from partlib import export, fasteners, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402


def newest(section, at_least=None):
    """The newest finished version folder of a section (one that has a .fsass), or the named one."""
    if at_least:
        return ENGINE / section / at_least
    done = [v for v in (ENGINE / section).iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
    return max(done, key=lambda v: int(v.name[1:])) if done else None


OTHERS = ["01 block", "02 crank and pistons", "03 valve gear", "04 head", "05 timing case", "06 oil system", "08 fuel", "09 manifolds", "10 ancillaries"]

# ----------------------------- PARAMETERS (mm) -----------------------------
# where the belt drive's parts are, seen from the front as (Y, Z above the crank): v4 moves them from tdi300's places
# to the owner's photos (photo check 2026-12-10); ancillaries v3 reads these
WATER_PUMP_AT = (163.0, 309.0)   # [V+P] water pump shaft: his photo 8, squared up on six pulley rims, (162.8, 308.6) +/- 2; the video (164 to 172, 306 to 317); v5 (177, 315)
FAN_AT = (-101.0, 174.0)         # [V] fan pulley's spindle: the video, the hub's four bolts and its nose's end, +/- 3 across, +/- 6 up (v4 (-93, 199); tdi300.FAN_AXIS (-82, 181)); on the front cover by timing case v8
PAS_AT = (112.0, 147.0)          # [P+E] power steering pump shaft (tdi300.PAS_PUMP: (123, 149)); his photos have it near (110, 185): the block's water port is in the way
ALT_AT = (243.0, 196.0)          # [V+P] alternator shaft: points on its body in the video (247, 194), its pulley in photo 8 Y 241, the belt drawing (241, 201); v5 (228, 200)
PULLEY_D = {"water pump": 118.0, "fan": 152.0}   # [P] over the ribs: rims 121.6 and 155.6 in photo 8, less the lips
PULLEY_LIP = 1.9                  # [P+E] how far the lips each side of the belt stand above the ribs
PAS_SHIFT = (PAS_AT[0] - E.PAS_PUMP[0], PAS_AT[1] - E.PAS_PUMP[1])

# the pump housing's own bolt pattern, measured on the bare casting (seven photos solved together on 14 holes, 1 px per 1000; its frame hung on
# the pump's shaft, the tensioner's stud and the steering bracket's four holes, which agree to 3 mm); tdi300's PUMP_PORT... and "10 ancillaries" follow these
FRAME = ((49.4, 159.9), (164.0, 110.2), (155.4, 179.3), (79.0, 191.1))   # [P] the four tapped holes of the steering pump's bracket: left, lower right, upper right, upper left (the order v7 had them in)
FRAME_X = (233.0, 320.0)    # [P] the leg along the engine: its back on the block's plane, its machined front level with the pump's joint
FRAME_EXTRA = (181.1, 125.4)     # [P] the fifth tapped hole, beside the lower right one
PORT_BOLTS = ((63.6, 211.7), (105.7, 211.0), (85.3, 260.2))    # [P] the water port's three bolts into the block (tdi300 v7: (63, 191), (108, 189), (79, 241))
PORT = (85.5, 226.0)        # [P] the middle of the port's opening (v7: (83, 208))
LEG_BOLTS = ((67.5, 61.1), (109.7, 60.3))      # [P] the leg's two bolts into the block: the M8 x 52 stud, the M8 x 65 bolt (which is which: a guess); measured 2.3 further in, moved so the nut clears the timing case's lug
LEG_FRONT_X = 278.0         # [P] where those two columns end in front (45 thick there)
ALT_BOLT = (221.1, 265.8)   # [P] the column for the alternator's long bolt

# pump housing: all [P], read off the bare casting's photos through the solved cameras (within about 2 mm), unless marked
JOINT_X = 320.0             # its front face, where the pump bolts on (measured 87.5 in front of its back; the model has 87)
RING_BOLTS = ((165.3, 242.2), (213.7, 288.4), (197.7, 348.7), (125.7, 347.1), (118.3, 282.8))    # the five M8 x 30 round the pump: not on one circle (v7 had them on one, up to 18 degrees off)
RING = (57.0, 9.2, 14.0)    # the round face: radius, radius of the bosses round its bolts, its thickness
PORT_CORNER = (71.5, 250.5, 8.0)     # the corner of the port's flange that has no bolt, and its radius
PORT_R = 9.2                # metal round each of the port's bolts
PORT_MOUTH = ((90.0, 250.0), (72.0, 250.0), (69.5, 243.0), (69.5, 221.0), (75.0, 212.0), (96.0, 211.5), (103.0, 221.0), (98.5, 234.5))    # the four-sided opening, narrow end up
NECK = (152.0, 244.6)       # corner of the joint face between the port and the lowest ring bolt
BORE = (39.5, 313.0, 30.5, 299.0, 23.8, 268.0)   # the pump's chamber: radius of the shallow step, its floor, the cone's radius there, the cone's end, the radius behind it, the chamber's back
CHANNEL = ((92.7, 247.5), (82.0, 250.0), (72.5, 246.0), (74.5, 213.0), (95.0, 212.0), (97.5, 216.0), (113.5, 224.4), (186.0, 275.0), (163.0, 309.0), (138.7, 282.2))   # the way from the port to the chamber: it runs into the chamber's lower edge
CHANNEL_X = 308.0           # [E] its floor
DRUM = (28.0, 269.0)        # the round body behind the pump: radius, back
SPIGOT = (284.5, -5.0, 42.6, 35.0, 266.0, 45.6)     # [Ph] bottom hose spigot, straight out to the manifold side: X, height from the pump's shaft, outside, bore, its end (Y), the lip (v8: 46, 36, 270, 49: too fat and too long in four photos)
SPIGOT_LUG = ((214.0, 316.0), (214.0, 335.0), (219.0, 337.0), (247.0, 329.5), (247.0, 316.0)), 279.0, 287.5   # the flat lug standing on it
STUB = (150.0, 285.0, 356.0, 30.0, 14.0)     # bypass stub's boss on the pump's shoulder: Y, X, its top (above the crank), diameter, drilling (v7: (147, 302) from the video)
STUB_BOSS = 347.5          # [Ph] the boss itself is lower than that: its top
STUB_L = 18.0               # [E] how far its pipe stands out of the boss (the hose bends right above it)
TENSIONER_AT = (-19.0, 290.0)     # [V] the tensioner's stud: the nut and the round case in the video, +/- 2 (the casting has it within 3)
PAD = (82.0, 274.0, 300.0)  # [P; face V] tensioner pad: diameter (v7: 62), back of its plate, face. On the casting the face is at X 281, but the stud and pulley in the video want 300: open question
PAD_CUT = 268.0             # [E] nothing of the tensioner's own cup below this height: the timing case's top corner is there (read by "10 ancillaries")
PAD_HOLES = ((-34.9, 265.1, 10.0, 11.0, 9.0, 233.0), (-22.1, 321.0, 8.5, 11.0, 11.0, 270.0))    # its two through holes, each in a column: Y, Z, column's radius, hole in front, hole behind, column's back (the first is 18 wide in front on the casting: it would break out where the pad is flattened)
ARM_TOP = ((139.0, 322.5), (-19.0, 328.0))      # middle of the arm's top wall, from the pump to the pad
ARM_LOW = ((68.0, 208.9), (-8.0, 252.5))        # middle of its lower wall, from the port to the pad
ARM_FLOOR = (273.0, 278.0)  # the plate between them, with ribs in front and behind
ARM_BACK = 266.0            # back edge of the top wall and of the pad's round end
ARM_T = 6.0                 # thickness of the arm's top wall
FRONT_RIBS = (((122.0, 321.5), (15.0, 266.0)), ((80.0, 262.0), (13.0, 317.5)), ((74.0, 263.0), (14.0, 261.0)))   # the lattice in front of the plate
PINS = ((27.2, 322.7), (52.7, 286.2), (15.6, 240.5))     # ejector marks: small round pins on the lattice
BACK_RIBS = (((84.0, 256.0), (64.5, 323.0), 276.0, 234.0, 268.0), ((86.0, 256.0), (109.0, 321.5), 276.0, 234.0, 268.0), ((88.0, 258.0), (168.0, 312.0), 310.0, 234.0, 268.0),
             ((90.0, 256.0), (217.0, 266.0), 312.0, 234.0, 247.5), ((108.0, 214.0), (171.0, 236.0), 316.0, 234.0, 253.0), ((62.0, 208.0), (46.5, 163.0), 316.0, 234.0, 234.0),
             ((78.0, 256.0), (-19.0, 290.0), 276.0, 234.0, 258.0), ((73.0, 251.0), (10.0, 262.0), 276.0, 234.0, 237.0))   # the fan of ribs behind, from the port: from, to, front edge, back edge at each end
HOLLOW = (227.9, 190.2, 65.6, 6.0, 253.0)       # the hollow for the alternator's body: centre, radius, thickness of its wall, the wall's back edge
PIN = (143.0, 95.5, 3.6, 300.0)      # the round rib on the leg's lower wall: Y, Z, radius, front
TAB = ((161.0, 166.0), (149.8, 150.0), (136.7, 139.5), (135.5, 126.5), (145.0, 101.0), (160.0, 112.0), (174.7, 126.8), (176.0, 137.0), (166.0, 160.0)), 254.0, 262.0, (147.5, 132.0, 12.0)   # the flat tab inside the window: outline, back, front, hole
LETTERS = ("HRC2502", 7.5, 45.0, 294.5)      # the casting number on the back of the arm's floor: height of the letters, place (Y, Z above the crank)
STEERING_R = 46.5           # room for the steering pump round PAS_AT, in front of the tab
TAPPED = 25.0               # [E] depth of the tapped holes in the leg
# keep-outs, 1 mm off the timing case v10: from X, to X, outline (Y, Z above the crank). Its flange is drawn a little large; the casting is flattened where it would touch
CLEAR = ((232.0, 289.0, ((45.0, 126.8), (55.3, 111.9), (61.7, 93.3), (61.5, 88.7), (57.0, 72.0), (61.6, 63.0), (61.9, 59.5), (72.7, 40.0), (45.0, 40.0))),     # by the leg's inner bolt and wall
         (232.0, 249.8, ((39.9, 180.0), (44.1, 179.5), (47.9, 177.4), (50.6, 174.1), (51.8, 169.9), (51.2, 165.5), (49.8, 162.7), (47.7, 160.6), (43.7, 147.1), (44.3, 142.6), (43.0, 136.0), (20.0, 136.0), (20.0, 190.0), (22.3, 190.0))),   # by the left column's back end
         (289.0, 321.0, ((49.7, 135.0), (61.1, 118.6), (63.7, 113.7), (69.1, 97.9), (70.1, 91.5), (69.3, 85.9), (61.7, 63.5), (61.0, 54.3), (63.6, 40.0), (45.0, 40.0), (45.0, 135.0))),     # the front cover, by the same wall
         (232.0, 321.0, ((-70.0, 275.0), (-38.4, 259.2), (-26.5, 254.0), (-21.0, 254.0), (-17.8, 252.8), (-14.5, 249.6), (-12.3, 244.0), (-9.2, 235.0), (-70.0, 235.0))))   # under the tensioner pad

ALT_PIVOT = ALT_BOSS = ALT_BOLT   # the alternator's bolt, under the names "10 ancillaries" reads
ALT_BOSS_X = (247.0, 320.0) # that column along the engine
ARM_R, EAR_R = 34.0, PORT_R      # read by "10 ancillaries": the pump's arm round its shaft (v7's half width), metal round the port's bolts

# water pump
PUMP_GASKET_T = 0.5         # [E] gasket ERR3284
PUMP_FLANGE_T = 12.0        # [E]
SHAFT_D = 16.0              # [E]
IMPELLER = (54.0, 308.0, 3.0, 9.0, 6)   # [E] impeller: diameter (v7: 80, too big for the real chamber), X of its back plate, plate thickness, vane height, vanes
HUB = (40.0, 9.0, 8.0, 372.0)   # [P] three-cornered hub: bolt circle, metal round each bolt, thickness, X of its front face
PUMP_PULLEY = PULLEY_D["water pump"]           # [P] pump pulley ERR3734, outside diameter

# fan drive
FAN_HUB = (20.0, 17.0, 9.5, 52.0, 342.0, 385.0, 391.5, 24.0, 411.0)   # [V+Ph] the fan hub: shaft, radius of its middle, radius of its four lugs, bolt circle, shaft's back end, flange's back, flange's front, nose diameter, nose's end
NOSE_THREAD = ("M24", 14.0, 23.6)   # [V+E] the nose is threaded for the coupling's nut: thread, its length back from the nose's end, the plain neck behind it
FAN_PULLEY = PULLEY_D["fan"]                   # [P] fan pulley ERR3735, outside diameter
RIB_DEPTH = 2.3             # [E] poly-V groove depth (as the crank pulley's)
RIM = (3.5, 1.5)            # [E] metal under the grooves; how far the rim runs past the belt each side
PUMP_DISH = (31.0, 41.0, 5.0)       # [P] the pump pulley's pressed face: flat round the bolts out to this radius, the step ends at this radius, how far forward the outer part sits
FAN_DISH = (54.0, 60.0, -13.0)      # [V] the same for the fan pulley: its middle stands forward of the rim
# viscous coupling ERR2266: solved from two sellers' photos (rim, neck, collar and bolt holes, 2 px per 1000); its size from the crate photo's fitted camera. Heights are toward the engine from the rim's plane
COUPLING_X = 449.0          # [P] the plane of its rim along the engine: the collar just clears the fan pulley; the crate photo has it at 452
COUPLING_R = 84.0           # [P] radius over the fins (v7: 72 over a plain flange). The nut's 32 mm hexagon and the M8 holes come out right at this size
COUPLING_BODY = ((24.0, 0.0), (24.0, 19.2), (36.0, 19.2), (36.0, 24.3), (34.5, 25.8), (17.0, 33.0), (9.0, 37.0), (5.5, 50.0), (1.0, 81.0), (1.0, 84.0), (-2.0, 84.0), (-3.0, 75.0), (-10.0, 66.0), (-15.5, 62.0), (-17.5, 60.0), (-17.5, 24.0), (-20.0, 22.0), (-20.0, 0.0))    # [P; the front E] the dish turned round the axis: (height, radius)
COUPLING_FINS = (72, 2.0)   # [P] fins round each face (73 to 77 counted), their thickness
FIN_LONG = ((4.0, 29.0), (17.5, 30.5), (18.0, 45.0), (13.0, 60.0), (2.8, 84.0), (-0.5, 84.0))      # [P+E] every second fin on the engine's side reaches the neck...
FIN_SHORT = ((3.0, 49.0), (15.0, 52.0), (13.0, 60.0), (2.8, 84.0), (-0.5, 84.0))                    # ...the others stop half way
FIN_FRONT = ((-1.0, 84.0), (-10.5, 84.0), (-13.5, 81.5), (-18.5, 65.0), (-18.5, 61.0), (-8.0, 61.0))   # [P crate, E] the fins over the rim on the radiator's side
COUPLING_BOSS = (41.5, 25.7, 9.5, 22.0)          # [P] the four bosses for the fan's bolts: radius of their circle, height, radius, height of the web to the neck
COUPLING_BARS = (62.0, 22.0, 4.5, 17.0)          # [P] three raised bars across the fins: radius, length, width, height
COUPLING_NUT = (53.3, 43.5, 34.0, 15.6, 32.0, 14.6)   # [P] the nut on its shaft: end of the collar, collar to hexagon, hexagon's end (heights), collar's radius, across flats, the shaft's radius
COUPLING_COIL = (5.0, 11.0, 3.0)                 # [P crate, E] the bimetal coil in the middle of the front: inside, outside radius, thickness
FAN = (430.0, 11, 2 * COUPLING_BOSS[0])          # [P+E] fan ERR2789: diameter (the crate photo says nearer 450), blades (counted on the catalogue drawing), bolt circle
FAN_BLADE = ((66.0, 62.0, 38.0, 4.0, -9.0), (110.0, 74.0, 34.0, 3.4, -4.0), (160.0, 86.0, 30.0, 3.0, 0.0), (215.0, 94.0, 26.0, 2.6, 0.0))   # [P+E] blade sections from the hub to the tip: radius, chord, pitch (degrees from the plane it turns in), thickness, how far forward of the blades' middle plane
FAN_BLADE_X = 427.0                              # [P] that middle plane (crate photo: the outer blade spans 411 to 446)
FAN_CAMBER = 0.05                                # [E] how far a blade is bowed, as a part of its chord
FAN_RING = (63.5, 68.0, 406.0, 431.5)            # [P+E] the round hub the blades stand on: inside radius, outside radius, back, front
FAN_PLATE = (31.0, 4.0)                          # [E] its plate on the coupling's bosses: hole, thickness

# thermostat housing ERR3479 (heights above the head's bottom face): five photos solved together on 13 points, placed by his video ([V]: the box's faces, the mouth) and by the holes in the head
TH_GASKET_T = 0.5           # [E] gasket ERR3490
TH_FLANGE_T = 8.5           # [P] its flange (7.8 measured)
TH_BOLTS = E.THERMOSTAT_BOLTS_V12            # [P] the four holes (Y, height), a trapezoid on the head and on the housing alike; v7 had a small rectangle
TH_OUTLET = E.THERMOSTAT_OUTLET_V12          # [P] the head's water outlet, and the flange's wide mouth
TH_LUG_R = 10.0             # [P] metal round each bolt (the front lifting bracket stands right beside)
TH_SLOT = 9.0               # [P] the two lower bolts sit in slots, open downward: width
TH_BOX = (250.0, 314.0, -15.0, 35.0, 149.5)  # [V+P] the box: X0, X1, Y0, Y1, top (v7: 251, 314, -22, 32.5, 154)
TH_DUCT = (3.5, 4.0, (-15.0, 33.0, 52.0))      # [P+E] the duct wraps the mouth: how far outside it, the walls' thickness; higher up it is as wide as this: Y0, Y1, from this height
TH_JOINT = (282.0, 117.5, 31.0, 44.0, -22.5) # [P+V] the elbow's joint on the cam side: X, height, radius of its round face, chamber bore, where the face is (Y)
TH_EARS = 34.5              # [P] the elbow's two bolts, straight above and below its middle (68 apart; v7: 82)
EAR_PAD = 10.0              # [P] metal round each of those bolts
TH_RIDGE = (1.0, 160.0)     # [P] the ridge on top that carries the upper one: from the joint to this Y, its height
TH_PLUG = (283.0, 13.0, 156.5, 34.0)         # [V+P] filler plug boss on top: X, Y, height of its top, diameter
TH_SPIGOT = (312.0, 144.5, -40.0, 10.0, 6.5, 14.0)   # [P; end V] the small screwed-in spigot at the front of the cam side: X, height, Y of its end, outside (v7: 19), bore, hexagon across flats
TH_STUB = (282.0, 112.0, 45.0, 31.0, 24.0, 8.0)      # [P+V] bypass spigot on the manifold side: X, height, where its boss ends (Y), the boss's diameter, hexagon across flats, its length
TH_PIPE_L = 33.0            # [P] how far that spigot stands out of the boss, hexagon included
TH_SENSOR = (255.3, 43.0, -28.5, 9.0, 10.0) # [P] the lump across the duct for the temperature sensor: X, height, its face (Y), radius, where it ends inside the duct's front (Y)
THERMOSTAT = (52.0, 2.0, 36.0, 22.0)   # [E] thermostat ERR3291: flange, flange thickness, body, body length

# thermostat elbow ERR3737: two photos of the bare elbow solved together; the mouth is where the video has it
ELBOW = (8.0, 48.0, 44.0, 34.0)        # [P+V] flange thickness, the chamber over the thermostat, the cast pipe outside, inside
ELBOW_PATH = ((285.0, -46.0, 117.5), (355.0, -46.0, 111.5), (355.0, 22.0, 109.5), 33.0)      # [P+V] the pipe's middle (X, Y, height): out of the chamber, round a wide bend, to the mouth; the bend's radius (v7: 26, all at one height)
ELBOW_BOSSES = ((346.0, -59.5), (307.8, -58.0), 82.0, 32.0, 14.0, 10.5)      # [Ph; v8 with the first from the video: (346.5, -61), (307, -60), 80] the two round bosses under the bend: (X, Y) of each, height of their faces, diameter, their blind holes: diameter, depth

# heater rail
HEATER_RAIL = (20.0, 17.0, (196.0, 101.5, 405.5), (-207.0, 103.0, 409.5))    # [V] outside, bore, its front end and its rear end (X, Y, Z above the crank): circles fitted to the video's points in seven slices; v5: 16 thick, 6 to 15 further in, 51 longer at the rear

HEATER_TABS = ((-186.0, 178.0), 20.0, 19.0, 3.0, 6.6)     # [P+E] its two welded tabs: X of each, length along the pipe, reach toward the rocker cover from the pipe's axis, thickness, hole

# bypass
PIPE = (21.5, 15.5, 26.0)   # [P+E] the two pipe stubs: outside (v7: 26), bore, length standing out
HOSE = (32.0,)              # [V] bypass hose ERR5099, a moulded bend: outside
BEAD = (2.0, 7.0, 1.6)      # [P] the bead near each spigot's end that holds the hose: from the end, to, how much wider
HOSE_BENDS = (412.0, 92.0, 20.0)     # [V] the two corners its middle turns at: height of the first, straight above the pump's stub; Y of the second, straight out from the housing's stub; the bends' radius
CLIP = (36.4, 9.0)          # [E] hose clips CN100308L: outside, width

THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
XB = E.BLOCK_FRONT_X
HF = E.z(E.HEAD_FACE_H)
M8, M10 = hardware.metric("M8"), hardware.metric("M10")
W, T = WATER_PUMP_AT, TENSIONER_AT
BACK = XB + E.P_GASKET_T                    # back face of the pump housing
PUMP_BACK = JOINT_X + PUMP_GASKET_T         # back face of the pump's flange
PUMP_FRONT = PUMP_BACK + PUMP_FLANGE_T
TH_BACK = E.HEAD_FRONT_X + TH_GASKET_T      # back face of the thermostat housing


def zr(rel):
    return ZC + rel


def zh(h):
    return HF + h


def castings():
    """The sculpted rough castings (they need the graphics card, so they are only loaded when a casting is built)."""
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import castings as made
    return made


def numbers():
    """This file's numbers, for castings.py."""
    import types
    return types.SimpleNamespace(**globals())


def whole(body, what):
    """The one piece of a sculpted casting after its cuts; a crumb a cut leaves loose is dropped, a real second piece is an error."""
    pieces = body.solids(30.0)
    if len(pieces) != 1:
        raise RuntimeError(f"'{what}' came out in {len(pieces)} pieces: {[(round(p.volume), [round(v) for v in p.m.bounding_box()]) for p in pieces]}")
    return body.largest()


def one(body, what):
    solids = body.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError(f"'{what}' is not one valid solid ({len(solids)} solids)")
    return solids[0]


def disc(p, r):
    """Circle of radius r at (Y, Z above the crank), for a sketch seen from the front."""
    return Pos(p[0], p[1]) * Circle(r)


def hull(*shapes):
    return make_hull((Sketch() + list(shapes)).edges())


def push(sketch, x0, x1):
    """Push a sketch drawn as (Y, Z above the crank) along the engine from x0 to x1."""
    return extrude(Plane(origin=(x0, 0, ZC), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=x1 - x0, dir=(1, 0, 0))


def at(p, d, x0, x1):
    """Cylinder along the engine on the axis through p = (Y, Z above the crank)."""
    return cyl_x(d, x0, x1, p[0], zr(p[1]))


def polar(p, r, deg):
    return (p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg)))


def turned(points, centre):
    """Solid of revolution about the axis along the engine through centre: points are (X, radius)."""
    plane = Plane(origin=(0, centre[0], zr(centre[1])), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    return revolve(plane * Polygon(*points, align=None), Axis((0, centre[0], zr(centre[1])), (1, 0, 0)))


def soft(body, r, back=True, front=True, axis=Axis.X):
    """Round the edge loops at a prism's two ends (the ends along the engine, or along another axis); the body as it was if that fails."""
    try:
        groups = body.edges().group_by(axis)
        edges = (list(groups[0]) if back else []) + (list(groups[-1]) if front else [])
        out = fillet(edges, r)
        if out.is_valid and len(out.solids()) == 1 and 0 < out.volume < body.volume:
            return out
    except Exception:           # noqa: BLE001  (a finish, not a fit)
        pass
    return body


def bolt_from_front(size, length, p, seat_x, flanged=True):
    """A bolt along the engine with its head to the front, the underside of the head at seat_x."""
    make = fasteners.hex_flange_bolt if flanged else fasteners.hex_bolt
    return Pos(seat_x, p[0], zr(p[1])) * Rot(0, 90, 0) * make(size, length, threaded=False)


def ring_bolts():
    return list(RING_BOLTS)


def poly(points):
    """A flat outline drawn as (Y, Z above the crank)."""
    return Polygon(*points, align=None)


def joint_sketch(shrink=0.0):
    """The joint of pump and housing seen from the front: the round face with a boss at each bolt, the
    neck, the port's four-sided flange; inside corners rounded as cast; shrink makes it smaller all round."""
    b1, b2, b3 = PORT_BOLTS
    sk = disc(W, RING[0]) + [disc(b, RING[1]) for b in RING_BOLTS]
    sk += hull(*[disc(b, PORT_R) for b in PORT_BOLTS], disc(PORT_CORNER[:2], PORT_CORNER[2]))
    sk += hull(disc(b2, PORT_R), disc(b3, PORT_R), disc(RING_BOLTS[4], RING[1]), disc(NECK, PORT_R))
    return offset(offset(sk, 3.0, kind=Kind.ARC), -3.0 - shrink, kind=Kind.ARC)


def waterway(grow=0.0):
    """The opening in that joint: the chamber's step and the way to the port."""
    sk = disc(W, BORE[0]) + poly(CHANNEL)
    return offset(offset(sk, -2.0, kind=Kind.ARC), 2.0 + grow, kind=Kind.ARC)


def pk_pulley(centre, od, web_x, web_t, bore_r, dish=None):
    """Pressed-steel poly-V pulley on the axis along the engine through centre: grooves across the
    belt's width (tdi300.AUX_BELT_X0 to X1), a rim a little wider, a web from web_x to
    web_x + web_t where it is bolted. dish = (flat radius, step radius, forward): the web is flat
    out to the first radius, then steps forward in a cone, and its outer part sits that far forward."""
    ribs, pitch, _ = E.AUX_BELT
    x0, x1 = E.AUX_BELT_X0, E.AUX_BELT_X1
    ro = od / 2
    rin = ro - RIB_DEPTH - RIM[0]
    lip0, lip1 = x0 - RIM[1], x1 + RIM[1]
    r_flat, r_step, fwd = dish if dish else (rin, rin, 0.0)
    if not (lip0 <= web_x and (fwd < 0 or web_x + web_t <= lip1) and lip0 <= web_x + fwd and web_x + fwd + web_t <= lip1 and bore_r < r_flat <= r_step <= rin):
        raise RuntimeError("the pulley's web is not inside its rim")
    rl, side = ro + PULLEY_LIP, 0.3                          # a lip each side of the belt, clear of its edges
    prof = [(lip0, rin), (lip0, rl - 0.4), (lip0 + 0.4, rl), (x0 - side, rl), (x0 - side, ro), (x0, ro)]
    for k in range(ribs):
        x = x0 + k * pitch
        prof += [(x + pitch / 2, ro - RIB_DEPTH), (x + pitch, ro)]
    prof += [(x1 + side, ro), (x1 + side, rl), (lip1 - 0.4, rl), (lip1, rl - 0.4), (lip1, rin)]
    if dish:
        prof += [(web_x + fwd + web_t, rin), (web_x + fwd + web_t, r_step), (web_x + web_t, r_flat), (web_x + web_t, bore_r), (web_x, bore_r), (web_x, r_flat), (web_x + fwd, r_step), (web_x + fwd, rin)]
    else:
        prof += [(web_x + web_t, rin), (web_x + web_t, bore_r), (web_x, bore_r), (web_x, rin)]
    return turned(prof, centre)


# ----------------------------------------------------------------------------- pump housing
def pump_housing_parts(parts):
    m8t, m8c = M8.d + THREAD_DRAW, M8.clearance("medium")
    b1, b2, b3 = PORT_BOLTS
    F0, F1 = FRAME_X
    pad_d, pad_back, pad_face = PAD
    sx, sup, sod, sbore, send, slip = SPIGOT
    sz = zr(W[1] + sup)
    sy, sxx, stop, sdia, sdrill = STUB
    port = hull(*[disc(b, PORT_R) for b in PORT_BOLTS], disc(PORT_CORNER[:2], PORT_CORNER[2]))
    body = castings().pump_housing(numbers())
    # ---- machined: the joint and the columns' front ends, the port and the leg's feet, the pad, spot faces, the ends of the two pipes
    faces = [box(F1, F1 + 9.0, -90, 300, zr(20.0), zr(390.0)), box(F0 - 9.0, F0, -90, 300, zr(20.0), zr(390.0)), at(T, pad_d + 3.0, pad_face, pad_face + 9.0)]
    faces += [at(p, 21.0, LEG_FRONT_X, LEG_FRONT_X + 6.0) for p in LEG_BOLTS]
    faces += [at(ALT_BOLT, 25.0, ALT_BOSS_X[0] - 6.0, ALT_BOSS_X[0]), at(FRAME_EXTRA, 23.0, ALT_BOSS_X[0] - 6.0, ALT_BOSS_X[0]), cyl_z(29.0, zr(STUB_BOSS), zr(STUB_BOSS) + 6.0, sxx, sy), box(sxx, sxx + 16.0, sy - 14.3, sy + 14.3, zr(STUB_BOSS), zr(STUB_BOSS) + 6.0), cyl_y(slip + 6.0, send, send + 30.0, sx, sz)]
    # ---- bored and drilled
    r0, x1, r1, x2, r2, x3 = BORE
    cuts = [turned([(x3 + 5.0, 0), (x3 + 5.0, r2), (x2, r2), (x1, r1), (x1, r0), (F1 + 1, r0), (F1 + 1, 0)], W)]
    cuts += [cyl_y(sbore, W[0], send + 1, sx, sz), cyl_z(sdrill, zr(W[1] + 10.0), zr(stop) + 1, sxx, sy), cyl_z(PIPE[0] + 0.04, zr(stop) - 12.3, zr(stop) + 1, sxx, sy)]
    cuts += [at(T, M10.d + THREAD_DRAW, pad_back - 6.0, pad_face + 1)]
    for (hy_, hz_, cr, d_front, d_back, x0) in PAD_HOLES:
        cuts += [at((hy_, hz_), d_back, x0 - 9, pad_face + 1), at((hy_, hz_), d_front, pad_face - 14.0, pad_face + 1)]
    cuts += [at(b, m8c, BACK - 1, F1 + 1) for b in PORT_BOLTS] + [at(b, m8t, F1 - 22.0, F1 + 1) for b in RING_BOLTS]
    cuts += [at(p, m8t, F1 - TAPPED, F1 + 1) for p in FRAME] + [at(FRAME_EXTRA, m8t, ALT_BOSS_X[0] - 1, F1 + 1), at(ALT_BOLT, m8c, ALT_BOSS_X[0] - 1, F1 + 1)]
    cuts += [at(p, m8c, BACK - 1, LEG_FRONT_X + 1) for p in LEG_BOLTS] + [at(TAB[3][:2], TAB[3][2], TAB[1] - 1, TAB[2] + 1)]
    cuts += [at(PAS_AT, 2 * STEERING_R, TAB[2] + 1.0, F1 + 1)]                                         # room for the steering pump: shaves the two upper columns a little
    cuts += [push(poly(outline), xa, xb) for xa, xb, outline in CLEAR]
    body = whole(body - faces - cuts, "coolant pump housing")
    txt, tall, ly, lz = LETTERS
    body = body + castings().lettering(Text(txt, font_size=tall), (ARM_FLOOR[0], ly, zr(lz)), (0, -1, 0), (-1, 0, 0))
    parts["coolant pump housing"] = whole(body, "coolant pump housing")

    # ---- P gasket, stud, nut, bolt ----------------------------------------------------------------
    stem = hull(disc(LEG_BOLTS[0], 8.0), disc((b1[0] + 5.0, b1[1]), 8.0))
    gasket = push(port, XB + TOUCH, BACK - TOUCH) + push(stem, XB + TOUCH, BACK - TOUCH)
    gasket -= [push(offset(poly(PORT_MOUTH), 0.5), XB - 1, BACK + 1)] + [at(b, M8.clearance("coarse"), XB - 1, BACK + 1) for b in PORT_BOLTS + LEG_BOLTS[:1]]
    gasket -= [push(poly(outline), xa - 1, xb) for xa, xb, outline in CLEAR[:2]]
    parts["P gasket"] = one(gasket, "P gasket")
    parts["pump housing stud"] = at(LEG_BOLTS[0], M8.d, XB - 12.0, XB + 52.0)                          # a stud's catalogue length does not count the end in the block
    nut = Rot(0, 90, 0) * fasteners.hex_nut("M8")
    if nut.bounding_box().size.Y > nut.bounding_box().size.Z:                                         # a flat, not a corner, toward the timing case
        nut = Rot(30, 0, 0) * nut
    parts["pump housing stud nut"] = Pos(LEG_FRONT_X + TOUCH, LEG_BOLTS[0][0], zr(LEG_BOLTS[0][1])) * nut
    parts["pump housing bolt"] = bolt_from_front("M8", 65, LEG_BOLTS[1], LEG_FRONT_X + TOUCH)
    po, pb, pl = PIPE                                                                                 # the pipe stub the bypass hose pushes onto
    top = zr(stop)
    stub = cyl_z(po, top - 12.0, top + STUB_L, sxx, sy) - cyl_z(pb, top - 13.0, top + STUB_L + 1, sxx, sy)
    b0, b1_, bd = BEAD
    stub += cyl_z(po + bd, top + STUB_L - b1_, top + STUB_L - b0, sxx, sy) - cyl_z(pb + 1.0, top, top + STUB_L, sxx, sy)
    parts["bypass pipe stub 1"] = one(stub, "bypass pipe stub")
    lo, hi = body.trimesh().bounds
    print(f"pump housing: X {lo[0]:.1f} to {hi[0]:.1f}, Y {lo[1]:.0f} to {hi[1]:.0f}, {lo[2] - ZC:.0f} to {hi[2] - ZC:.0f} above the crank; pump shaft at Y {W[0]:.0f}, {W[1]:.0f}; "
          f"tensioner pad at Y {T[0]:.0f}, {T[1]:.0f} up, facing forward at X = {pad_face:.0f}")


# ----------------------------------------------------------------------------- water pump
def pump_parts(parts):
    bolts3 = PORT_BOLTS
    m8c = M8.clearance("medium")
    made = castings()
    body = made.pump_body(numbers())
    holes = list(bolts3) + ring_bolts()
    # ---- machined: the joint, the bolts' seats; bored: the shaft, the bolts, the weep hole into the nose
    dy, _, dout, _, dx, dd = made.PUMP_DRAIN
    cuts = [box(PUMP_BACK - 9.0, PUMP_BACK, 30, 250, zr(180.0), zr(390.0)), at(W, SHAFT_D + 1.0, PUMP_BACK - 1, made.PUMP_NOSE[2] + 1)]
    cuts += [at(b, 19.2, PUMP_FRONT, PUMP_FRONT + 4.0) for b in holes] + [at(b, m8c, PUMP_BACK - 1, PUMP_FRONT + 3.0) for b in holes]
    cuts += [cyl_z(dd, zr(W[1] + 12.0), zr(W[1] + dout + 2.0), dx, dy)]
    parts["coolant pump"] = whole(body - cuts, "coolant pump")
    gasket = push(joint_sketch(1.0) - waterway(0.5), JOINT_X + TOUCH, PUMP_BACK - TOUCH)
    gasket -= [at(b, M8.clearance("coarse"), JOINT_X - 1, PUMP_BACK + 1) for b in list(bolts3) + ring_bolts()]
    parts["coolant pump gasket"] = one(gasket, "coolant pump gasket")

    # rotor: shaft, impeller behind the body, hub in front of the nose
    idia, ix, it, ivane, nvanes = IMPELLER
    pcd, hr, ht, hx = HUB
    rotor = at(W, SHAFT_D, ix - 6.0, hx + 2.0) + at(W, 24.0, ix - 6.0, ix + it + ivane) + at(W, idia, ix + ivane, ix + ivane + it)
    for k in range(nvanes):
        vane = Box(ivane + 1.0, idia / 2 - 14.0, 3.0)
        rotor += Pos(ix + ivane / 2, W[0], zr(W[1])) * Rot(360.0 * k / nvanes + 15.0, 0, 0) * Pos(0, 12.0 + (idia / 2 - 14.0) / 2, 0) * Rot(25.0, 0, 0) * vane
    studs = [polar(W, pcd / 2, 90.0 + 120.0 * k) for k in range(3)]
    rotor += push(hull(*[disc(p, hr) for p in studs]), hx - ht, hx)
    rotor -= [at(p, M8.d + THREAD_DRAW, hx - ht - 1, hx + 1) for p in studs]
    parts["coolant pump rotor"] = one(rotor, "coolant pump rotor")

    # pulley: bolted to the hub's front, its grooves in the belt's plane
    pdia, pt = PUMP_PULLEY, 3.5
    web0 = hx + TOUCH
    pulley = pk_pulley(W, pdia, web0, pt, SHAFT_D / 2 + 2.0, dish=PUMP_DISH) - [at(p, M8.clearance("medium"), web0 - 1, web0 + pt + 1) for p in studs]
    parts["coolant pump pulley"] = one(pulley, "coolant pump pulley")
    for k, p in enumerate(studs, 1):
        parts[f"coolant pump pulley bolt {k}"] = bolt_from_front("M8", 12, p, web0 + pt + TOUCH)
    for k, p in enumerate(ring_bolts(), 1):
        parts[f"coolant pump bolt {k}"] = bolt_from_front("M8", 30, p, PUMP_FRONT + TOUCH)
    for k, p in enumerate(bolts3, 1):
        parts[f"coolant pump long bolt {k}"] = bolt_from_front("M8", 120, p, PUMP_FRONT + TOUCH)
    print(f"water pump: flange {PUMP_BACK:.1f} to {PUMP_FRONT:.1f}, pulley grooves {E.AUX_BELT_X0:.1f} to {E.AUX_BELT_X1:.1f} (the belt's plane); "
          f"the three M8 x 120 reach {XB - (PUMP_FRONT - 120):.1f} into the block, the five M8 x 30 {JOINT_X - (PUMP_FRONT - 30):.1f} into the housing")


# ----------------------------------------------------------------------------- thermostat housing
def push_y(sketch, y0, y1):
    """Push a sketch drawn as (X, height above the head's bottom face) across the engine, from y0 toward the cam side to y1."""
    return extrude(Plane(origin=(0, y0, HF), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, amount=y0 - y1, dir=(0, -1, 0))


def bolt_from_cam_side(size, length, x, h, seat_y):
    """A flanged bolt across the engine with its head toward the cam side, the underside of the head at seat_y."""
    return Pos(x, seat_y, zh(h)) * Rot(90, 0, 0) * fasteners.hex_flange_bolt(size, length, threaded=False)


def hexagon(af, y0, y1, x, h):
    """The hexagon of a screwed-in spigot, across the engine."""
    return push_y(Pos(x, h) * RegularPolygon(af / 2, 6, major_radius=False), max(y0, y1), min(y0, y1))


def thermostat_parts(parts):
    m8c = M8.clearance("medium")
    head_x, flange_x = E.HEAD_FRONT_X, TH_BACK + TH_FLANGE_T
    bolts = [(y, E.HEAD_FACE_H + h) for y, h in TH_BOLTS]                                # as (Y, Z above the crank): the two lower ones first
    low, high = bolts[:2], bolts[2:]
    mouth = offset(offset(poly([(y, E.HEAD_FACE_H + h) for y, h in TH_OUTLET]), -5.0, kind=Kind.ARC), 5.0, kind=Kind.ARC)
    face = hull(*[disc(b, TH_LUG_R) for b in high], *[disc((b[0], b[1] + 5.0), TH_LUG_R - 1.0) for b in low]) + [disc(b, TH_LUG_R) for b in low]
    face = offset(offset(face, 2.5, kind=Kind.ARC), -2.5, kind=Kind.ARC)
    slots = [Pos(b[0], b[1] - 12.0) * Rectangle(TH_SLOT, 24.0) + disc(b, TH_SLOT / 2) for b in low]
    holes = [disc(b, m8c / 2) for b in high] + slots
    gasket = push(face - holes - mouth, head_x + TOUCH, TH_BACK - TOUCH)
    parts["thermostat housing gasket"] = one(gasket, "thermostat housing gasket")

    bx0, bx1, by0, by1, btop = TH_BOX
    jx, jh, jr, jbore, jy = TH_JOINT
    ears = [(jx, jh - TH_EARS), (jx, jh + TH_EARS)]                                      # as (X, height): the lower, the upper
    px, py, ptop, pdia = TH_PLUG
    gx, gh, gy1, god, gbore, ghex = TH_SPIGOT
    sx, sh, sy1, sdia, shex, shl = TH_STUB
    nx, nh, nys, nr, ny1 = TH_SENSOR

    body = castings().thermostat_housing(numbers())
    tfl, tft, tbody, tlen = THERMOSTAT
    po, pb, _ = PIPE
    # ---- machined: the flange, the elbow's joint, the faces of the bosses and the bolts' seats
    cuts = [box(TH_BACK - 9.0, TH_BACK, -90, 90, zh(-20.0), zh(190.0)), box(flange_x + 2.0, bx1 + 40.0, jy - 30.0, jy, zh(TH_BOLTS[2][1] + TH_LUG_R - 0.4), zh(190.0)),
            cyl_z(pdia + 0.8, zh(ptop), zh(ptop) + 9.0, px, py), cyl_y(sdia + 6.0, sy1, sy1 + 9.0, sx, zh(sh)), cyl_y(23.4, nys - 9.0, nys, nx, zh(nh)) - box(TH_BACK - 1.0, flange_x, nys - 10.0, nys + 1.0, zh(20.0), zh(70.0)), cyl_y(18.0, by0 - 12.0, by0 - 1.5, gx, zh(gh))]
    cuts += [at(b, 18.8, flange_x, flange_x + 12.0) for b in bolts]                                             # the seats, and room for the bolts' heads and a socket
    # ---- bored and drilled
    cuts += [cyl_y(jbore, jy - 1.0, by1 - 5.0, jx, zh(jh)),                                                     # the thermostat's chamber, open to the cam side
             cyl_y(tfl + 1.0, jy - 1.0, jy + tft + 0.1, jx, zh(jh)),                                            # the recess its flange sits in
             cyl_z(20.1, zh(jh), zh(ptop) + 1, px, py),                                                         # the filler plug's hole
             cyl_y(god, by0 - 3.0, by0 + 10.0, gx, zh(gh)), cyl_y(gbore, by0 - 3.0, by0 + 16.0, gx, zh(gh)), box(gx - 12.0, gx, by0 + 13.5, by0 + 18.0, zh(gh - 3.2), zh(gh + 2.0)),     # the small spigot's seat and its way into the box
             cyl_y(po + 0.04, sy1 - 12.0, sy1 + 1, sx, zh(sh)), cyl_y(pb, by1 - 8.0, sy1 + 1, sx, zh(sh)),      # the bypass spigot's seat and its drilling into the chamber
             cyl_y(12.1, nys - 1, nys + 17.0, nx, zh(nh))]                                                     # the sensor's hole into the duct
    cuts += [push(h, TH_BACK - 1, flange_x + 1) for h in holes]
    cuts += [cyl_y(M8.d + THREAD_DRAW, jy - 1.0, jy + 15.5, ex, zh(eh)) for ex, eh in ears]
    # ---- the casting number on its front, raised in a shallow panel, and the die's number above it
    made = castings()
    first, second, (pl, pw, pd) = made.TH_NUMBERS
    front = Plane(origin=(bx1, 0, HF), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    cuts += [extrude(front * (Pos(first[2], first[3]) * SlotOverall(pl, pw)), amount=pd, both=True)]
    body = body - cuts
    for (txt, tall, ly, lh), sunk in ((first, pd), (second, 0.0)):
        body = body + made.lettering(Text(txt, font_size=tall), (bx1 - sunk, ly, zh(lh)), (0, 1, 0), (1, 0, 0), height=0.7)
    parts["thermostat housing"] = whole(body, "thermostat housing")
    for k, b in enumerate(bolts, 1):
        parts[f"thermostat housing bolt {k}"] = bolt_from_front("M8", 25, b, flange_x + TOUCH)

    # thermostat: its flange in the recess, the wax capsule inside the box, a little bridge on the elbow's side
    zj = zh(jh)
    stat = cyl_y(tfl, jy + TOUCH, jy + tft, jx, zj) + cyl_y(tbody, jy + tft - 1.0, jy + tft + tlen, jx, zj) + cyl_y(12.0, jy + tft + tlen - 1.0, jy + tft + tlen + 8.0, jx, zj)
    stat += cyl_y(22.0, jy - 7.0, jy + 1.0, jx, zj) + Pos(jx, jy - 5.0, zj) * Box(4.0, 3.0, 34.0)
    parts["thermostat"] = one(stat, "thermostat")

    # elbow: the same face with its two ears, and the cast pipe: out to the cam side, round a wide bend and back to the manifold
    # side in front of the housing, falling a little on the way
    eft = ELBOW[0]
    e0 = jy - TOUCH
    yc = e0 - eft                                                                             # the flange's outer face
    elx, ley, _ = ELBOW_PATH[2]                                                               # the mouth
    zm = zh(ELBOW_PATH[2][2])
    bossa, bossb, bh, bdia, bhole, bdeep = ELBOW_BOSSES
    elbow = castings().thermostat_elbow(numbers())
    cuts = [box(jx - 60.0, jx + 32.6, e0, e0 + 40.0, zh(60.0), zh(180.0)), box(elx - 30.0, elx + 40.0, ley, ley + 30.0, zh(70.0), zh(150.0))]
    cuts += [cyl_y(m8c, yc - 5.0, e0 + 1.0, ex, zh(eh)) for ex, eh in ears] + [cyl_y(19.0, yc - 14.0, yc - 4.0, ex, zh(eh)) for ex, eh in ears]
    for x, y in (bossa, bossb):                                                               # the blind holes in the two bosses, with a drill's point
        cuts += [cyl_z(bhole, zh(bh) - 1.0, zh(bh + bdeep), x, y) + Pos(x, y, zh(bh + bdeep)) * Cone(bhole / 2, 0.5, 3.6, align=(Align.CENTER, Align.CENTER, Align.MIN))]
    txt, tall, tx, ty, _ = made.EL_LETTERS
    elbow = (elbow - cuts) + made.elbow_letters(numbers(), Pos(tx, ty) * Text(txt, font_size=tall))
    parts["thermostat elbow"] = whole(elbow, "thermostat elbow")
    for k, (ex, eh) in enumerate(ears, 1):
        parts[f"thermostat elbow bolt {k}"] = bolt_from_cam_side("M8", 25, ex, eh, yc - 4.0 - TOUCH)

    # filler plug (black plastic, a hexagon on a wide cap) and its O-ring on top; the sensor low on the cam side; the two screwed-in spigots
    top = zh(ptop)
    parts["thermostat housing plug O-ring"] = Pos(px, py, top + 1.2) * Torus(11.5, 1.2 - TOUCH)
    plug = fasteners.hex_bolt("M18", 12, threaded=False)
    plug = Pos(0, 0, 4.5) * (plug - Pos(0, 0, -30.0) * Box(60, 60, 60) - Pos(0, 0, 7.5 + 20.0) * Box(60, 60, 40)) + cyl_z(pdia, -2.35, 5.0) - cyl_z(27.0, -3.0, 0.0) + cyl_z(20.0, -11.0, 1.0)      # the cap's skirt hides the O-ring
    plug -= Pos(0, 0, plug.bounding_box().max.Z) * Box(17.0, 3.2, 6.0)                                          # the slot across its hexagon
    parts["thermostat housing plug"] = one(Pos(px, py, top + 2.4) * plug, "plug")
    sensor = Rot(90, 0, 0) * (Rot(0, 0, 30.0) * fasteners.hex_bolt("M12", 12, threaded=False) + cyl_z(15.0, 7.0, 24.0) + cyl_z(6.3, 23.0, 31.0))
    parts["temperature sensor"] = one(Pos(nx, nys - TOUCH, zh(nh)) * sensor, "temperature sensor")
    y1 = sy1 + TH_PIPE_L
    stub = cyl_y(po, sy1 - 12.0 + TOUCH, y1, sx, zh(sh)) + hexagon(shex, sy1 + TOUCH, sy1 + shl, sx, sh) - cyl_y(pb, sy1 - 13.0, y1 + 1, sx, zh(sh))
    b0, b1, bd = BEAD
    stub += cyl_y(po + bd, y1 - b1, y1 - b0, sx, zh(sh)) - cyl_y(pb + 1.0, y1 - 10.0, y1, sx, zh(sh))
    parts["bypass pipe stub 2"] = one(stub, "bypass pipe stub")
    small = cyl_y(god - 0.04, gy1, by0 + 9.5, gx, zh(gh)) + cyl_y(god + 1.6, gy1 + 5.0, gy1 + 8.0, gx, zh(gh)) + hexagon(ghex, by0 - 9.5, by0 - 1.5 - TOUCH, gx, gh) - cyl_y(gbore, gy1 - 1.0, by0 + 10.0, gx, zh(gh))
    parts["thermostat housing small spigot"] = one(small, "small spigot")

    # the temperature sender upright in the head's bolt shelf, with its copper washer
    gx_, gy_ = E.HEAD_SENDER_TOP
    gz = HF + E.HEAD_BOLT_SEAT_H + 0.4 + TOUCH                                            # the spot face head v11 has for it
    parts["temperature sender washer"] = cyl_z(20.0, gz, gz + 1.5, gx_, gy_) - cyl_z(12.3, gz - 1, gz + 2.5, gx_, gy_)
    sender = fasteners.hex_bolt("M12", 12, threaded=False) + cyl_z(14.0, 7.0, 15.0) + cyl_z(9.0, 14.0, 21.0) + cyl_z(4.0, 20.0, 27.0)
    parts["temperature sender"] = one(Pos(gx_, gy_, gz + 1.5 + TOUCH) * sender, "temperature sender")
    print(f"thermostat housing: flange on the head's front end {TH_BACK:.1f} to {flange_x:.1f}; box X {bx0:.0f} to {bx1:.0f}, Y {by0:.0f} to {by1:.0f}, top {btop:.0f} above the head's bottom face; thermostat in its cam-side face (Y = {jy:.1f}) at X {jx:.0f}, {jh:.1f} up")
    lo, hi = parts["thermostat elbow"].trimesh().bounds
    print(f"elbow: X {lo[0]:.0f} to {hi[0]:.0f}, Y {lo[1]:.0f} to {hi[1]:.0f}, {lo[2] - ZC:.0f} to {hi[2] - ZC:.0f} above the crank; mouth's axis at X {elx:.0f}, {zm - ZC:.0f} up")


# ----------------------------------------------------------------------------- bypass hose
def hose_parts(parts):
    ho, = HOSE
    sy, sxx, stop, _, _ = STUB
    po, pb, pl = PIPE
    tx, th, ty = TH_STUB[:3]
    z0, y1, tz = zr(stop + 4.0), ty + TH_STUB[5] + 3.0, zh(th)           # the hose covers each spigot down to a few mm from its boss or hexagon
    up, out_y, bend = HOSE_BENDS
    path = FilletPolyline((sxx, sy, z0), (sxx, sy, zr(up)), (tx, out_y, tz), (tx, y1, tz), radius=bend)
    start = Plane(origin=path @ 0, z_dir=path % 0)
    hose = one(sweep(start * Circle(ho / 2), path), "bypass hose outside") - sweep(start * Circle(po / 2 + TOUCH), path)
    b0, b1, bd = BEAD
    hose -= [cyl_z(po + bd + 2 * TOUCH, zr(stop) + STUB_L - b1 - TOUCH, zr(stop) + STUB_L - b0 + TOUCH, sxx, sy), cyl_y(po + bd + 2 * TOUCH, ty + TH_PIPE_L - b1 - TOUCH, ty + TH_PIPE_L - b0 + TOUCH, tx, tz)]
    parts["bypass hose"] = one(hose, "bypass hose")
    cd, cw = CLIP
    parts["bypass hose clip 1"] = cyl_z(cd, z0 + 3.0, z0 + 3.0 + cw, sxx, sy) - cyl_z(ho + 2 * TOUCH, z0 + 2.0, z0 + 4.0 + cw, sxx, sy)
    parts["bypass hose clip 2"] = cyl_y(cd, y1 + 4.0, y1 + 4.0 + cw, tx, tz) - cyl_y(ho + 2 * TOUCH, y1 + 3.0, y1 + 5.0 + cw, tx, tz)
    bb = parts["bypass hose"].bounding_box()
    print(f"bypass hose: Y {bb.min.Y:.0f} to {bb.max.Y:.0f}, up to {bb.max.Z - ZC:.0f} above the crank")


# ----------------------------------------------------------------------------- fan drive
def fan_blade():
    """One blade, standing along +Y from the fan's axis (taken as the X axis through the origin),
    lofted through FAN_BLADE's sections. Seen from the front the fan turns clockwise, as the
    crank does, so a blade standing along +Y is moving toward -Z: its leading edge is toward -Z
    and forward, which is what sends the air back over the engine."""
    faces, n = [], 10
    for r, chord, pitch, thick, ahead in FAN_BLADE:
        p = math.radians(pitch)
        cx, cz = math.sin(p), -math.cos(p)          # along the chord, from the trailing edge to the leading edge, as (X, Z)
        nx, nz = math.cos(p), math.sin(p)           # square to it, toward the front
        up, low = [], []
        for k in range(n + 1):
            s = -chord / 2 + chord * k / n
            bow = FAN_CAMBER * chord * (1.0 - (2.0 * s / chord) ** 2)
            half = thick / 2 * (0.3 + 0.7 * math.sin(math.pi * k / n))
            up.append((ahead + s * cx + (bow + half) * nx, r, s * cz + (bow + half) * nz))
            low.append((ahead + s * cx + (bow - half) * nx, r, s * cz + (bow - half) * nz))
        faces.append(Face(Wire([Spline(*up), Line(up[-1], low[-1]), Spline(*low[::-1]), Line(low[0], up[0])])))
    for ruled in (False, True):                     # a smooth blade if that works, straight between the sections if not
        try:
            blade = loft(faces, ruled=ruled)
            if blade.is_valid and len(blade.solids()) == 1 and blade.volume > 0:
                return blade.solids()[0]
        except Exception:       # noqa: BLE001
            pass
    raise RuntimeError("the fan blade could not be made")


def fan_parts(parts):
    F = FAN_AT
    shaft, mid_r, lug_r, pcd, x0, x_back, x_fl, nose_d, nose_x = FAN_HUB
    thread, t_len, neck_d = NOSE_THREAD
    t0 = nose_x - t_len                                                   # where the nose's thread starts
    holes = [polar(F, pcd / 2, 45.0 + 90.0 * k) for k in range(4)]
    star = disc(F, mid_r)
    for p in holes:
        star += hull(disc(p, lug_r), disc(F, lug_r - 1.0))
    hub = turned([(x0, 0), (x0, shaft / 2 - 0.6), (x0 + 0.6, shaft / 2), (x_back + 0.5, shaft / 2), (x_back + 0.5, neck_d / 2), (t0 + 1.0, neck_d / 2), (t0 + 1.0, 0)], F) + push(star, x_back, x_fl)
    try:                                                                  # the nose: a real thread from partlib (the coupling's nut is drawn on it)
        rod = Pos(nose_x, F[0], zr(F[1])) * Rot(0, 90, 0) * fasteners.set_screw(thread, t_len, threaded=True)
        hub = one(hub + rod, "fan hub with its threaded nose")
    except Exception as err:    # noqa: BLE001  (a finish, not a fit)
        print(f"   (fan hub: plain nose, the thread could not be joined on: {err})")
        hub = hub + at(F, nose_d, t0, nose_x)
    hub -= [at(p, M8.d + THREAD_DRAW, x_back - 1.0, x_fl + 1) for p in holes]
    parts["fan hub"] = one(hub, "fan hub")

    pdia, pt = FAN_PULLEY, 3.5
    web0 = x_fl + TOUCH
    pulley = pk_pulley(F, pdia, web0, pt, neck_d / 2 + 0.5, dish=FAN_DISH) - [at(p, M8.clearance("medium"), web0 - 1, web0 + pt + 1) for p in holes]
    parts["fan pulley"] = one(pulley, "fan pulley")
    for k, p in enumerate(holes, 1):
        parts[f"fan pulley bolt {k}"] = bolt_from_front("M8", 12, p, web0 + pt + TOUCH)

    # viscous coupling: a wide shallow dish, finned on both faces; its nut screws onto the hub's nose; the fan bolts to four bosses on the engine's side
    cx = lambda pts: [(COUPLING_X - h, r) for h, r in pts]                                 # (height toward the engine, radius) to (X, radius)
    body = one(turned(cx(COUPLING_BODY), F), "coupling body")
    count, ft = COUPLING_FINS
    side = Plane(origin=(0, F[0], zr(F[1])), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    axis = Axis((0, F[0], zr(F[1])), (1, 0, 0))
    fin = {k: extrude(side * Polygon(*cx(p), align=None), amount=ft / 2, both=True) for k, p in (("long", FIN_LONG), ("short", FIN_SHORT), ("front", FIN_FRONT))}
    br, bh, brad, bweb = COUPLING_BOSS
    step = 360.0 / count
    boss_at = [45.0 + 90.0 * k for k in range(4)]
    for k in range(count):
        a = (k + 0.5) * step                                                               # directions from +Y toward +Z; a fin is drawn standing straight up
        kind = "long" if k % 2 else "short"
        if kind == "long" and min(abs((a - b + 180) % 360 - 180) for b in boss_at) < 14.0:
            kind = "short"                                                                 # the bosses stand where these would run
        body += fin[kind].rotate(axis, a - 90.0) + fin["front"].rotate(axis, a - 90.0)
    fan_bolts = [polar(F, br, a) for a in boss_at]
    body += [at(p, 2 * brad, COUPLING_X - bh, COUPLING_X - 2.0) for p in fan_bolts]
    body += [push(hull(disc(polar(F, 28.0, a), brad - 2.0), disc(polar(F, br, a), brad - 2.0)), COUPLING_X - bweb, COUPLING_X - 6.0) for a in boss_at]
    qr, ql, qw, qh = COUPLING_BARS
    body += [push(Pos(F[0], F[1]) * Rot(0, 0, a) * Pos(qr, 0) * RectangleRounded(qw, ql, 1.5), COUPLING_X - qh, COUPLING_X - 3.0) for a in (90.0, 210.0, 330.0)]
    one(body, "coupling with its fins")
    n0, n1, n2, ncol, naf, nneck = COUPLING_NUT
    body += at(F, 2 * nneck, COUPLING_X - n2 - 1.0, COUPLING_X - 20.0)                     # the shaft end that carries the nut
    body += push(Pos(F[0], F[1]) * RegularPolygon(naf / 2, 6, major_radius=False), COUPLING_X - n1, COUPLING_X - n2)      # a special nut (32 across flats, with a collar): no catalogue nut has this shape
    body += at(F, 2 * ncol, COUPLING_X - n0, COUPLING_X - n1 + 1.0)
    ci, co, ct = COUPLING_COIL
    front = COUPLING_X - COUPLING_BODY[-1][0]
    body += at(F, 2 * co, front - 0.5, front + ct) - at(F, 2 * co - 3.0, front, front + ct + 1) + (at(F, 2 * co - 5.0, front - 0.5, front + ct) - at(F, 2 * ci, front, front + ct + 1))   # two turns of the coil
    body -= [at(F, nose_d + 0.2, COUPLING_X - n0 - 1, nose_x + 0.5)] + [at(p, M8.d + THREAD_DRAW, COUPLING_X - bh - 1, COUPLING_X - bh + 15.0) for p in fan_bolts]
    parts["viscous coupling"] = one(body, "viscous coupling")

    # fan: behind the coupling's dish; a plate bolted to the four bosses from the engine's side, a round hub, the blades
    fdia, nblades, _ = FAN
    r_in, r_out, rx0, rx1 = FAN_RING
    hole, pt_ = FAN_PLATE
    plate_x = COUPLING_X - bh - TOUCH                                                      # its front, on the bosses
    fan = at(F, 2 * r_out, rx0, rx1) - at(F, 2 * r_in, rx0 - 1, rx1 + 1)
    fan += at(F, 2 * r_in + 2.0, plate_x - pt_, plate_x) - at(F, 2 * hole, plate_x - pt_ - 1, plate_x + 1)
    blade = fan_blade()
    fan += [Pos(FAN_BLADE_X, F[0], zr(F[1])) * Rot(360.0 * k / nblades, 0, 0) * blade for k in range(nblades)]
    fan -= at(F, 2 * r_in - 0.5, rx0 - 20.0, plate_x - pt_ - 0.5) + at(F, 2 * r_in - 0.5, plate_x + 0.5, rx1 + 20.0)      # the blades' roots do not reach inside the hub
    fan -= [at(p, M8.clearance("medium"), plate_x - pt_ - 1, plate_x + 1) for p in fan_bolts]
    parts["fan"] = one(fan, "fan")
    for k, p in enumerate(fan_bolts, 1):
        parts[f"fan bolt {k}"] = Pos(plate_x - pt_ - TOUCH, p[0], zr(p[1])) * Rot(0, -90, 0) * fasteners.hex_bolt("M8", 16, threaded=False)
    bb = parts["fan"].bounding_box()
    print(f"fan: {2 * FAN_BLADE[-1][0]:.0f} across, {nblades} blades, {bb.min.X:.0f} to {bb.max.X:.0f} along the engine (the crank pulley ends at 383, the tensioner pulley's bolt at 393)")


# ----------------------------------------------------------------------------- heater rail
def heater_rail_parts(parts):
    """The plated steel pipe that lies along the head between the rocker cover and the inlet manifold: open at both ends
    (the heater's hoses push on), two small tabs welded under it. What the tabs bolt to is not established."""
    od, bore, (x0, y0, z0), (x1, y1, z1) = HEATER_RAIL
    xs, tl, reach, tt, hole = HEATER_TABS
    a, b = Vector(x0, y0, zr(z0)), Vector(x1, y1, zr(z1))
    length = (b - a).length
    along = Plane(origin=tuple(a), z_dir=tuple((b - a).normalized())).location
    rail = along * (cyl_z(od, 0, length) + cyl_z(od + 2.4, 6.0, 9.5) + cyl_z(od + 2.4, length - 9.5, length - 6.0))
    for x in xs:
        p = a + (b - a) * ((x - x0) / (x1 - x0))
        tab = Box(tl, reach + 3.0, tt)
        tab = fillet(tab.edges().filter_by(Axis.Z).group_by(Axis.Y)[0], 5.0)
        rail += Pos(x, p.Y - reach / 2 + 1.5, p.Z - od / 2 + 2.0 - tt / 2) * tab
        rail -= cyl_z(hole, p.Z - od / 2 - 4.0, p.Z - od / 2 + 3.0, x, p.Y - reach + 6.5)
    rail -= along * cyl_z(bore, -1, length + 1)
    parts["heater rail"] = one(rail, "heater rail")
    print(f"heater rail: {od:.0f} mm pipe, {length:.0f} long")


# ----------------------------------------------------------------------------- assembly
GROUPS = {"pump": pump_housing_parts, "water": pump_parts, "thermostat": thermostat_parts, "hose": hose_parts, "fan": fan_parts, "rail": heater_rail_parts}
COARSE = ("coolant pump housing", "coolant pump", "fan", "fan hub", "viscous coupling", "thermostat housing", "thermostat elbow", "thermostat housing plug O-ring")


def weld(path):
    """Close a mesh that is only open because the same corner was written twice, less than 0.004 mm apart: join those
    corners and drop the triangles that have no area or lie back to back. True if it is closed then and its volume is unchanged."""
    m = trimesh.load(path)
    _, first, inv = np.unique(np.round(m.vertices / 0.004).astype(np.int64), axis=0, return_index=True, return_inverse=True)
    f = inv.ravel()[m.faces]
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 2] != f[:, 0])]
    _, ix, count = np.unique(np.sort(f, axis=1), axis=0, return_inverse=True, return_counts=True)
    w = trimesh.Trimesh(m.vertices[first], f[count[ix.ravel()] == 1], process=False)
    if not (w.is_watertight and w.is_winding_consistent and abs(w.volume - m.volume) < 1e-5 * abs(m.volume) + 0.5):
        return False
    w.export(path)
    return trimesh.load(path).is_watertight


def build(folder, groups):
    """Build the named groups and write their parts. The groups do not depend on each other: they can run side by side."""
    for g in groups:
        parts = {}
        GROUPS[g](parts)
        for name, shape in parts.items():
            first = (0.03, 0.25) if name in COARSE else (0.01, 0.1)               # the big castings: their many small rounded edges would otherwise make very heavy meshes
            for tol, ang in (first, (0.02, 0.15), (0.015, 0.12), (0.03, 0.2), (0.012, 0.1), (0.05, 0.25), (0.008, 0.08), (0.04, 0.3), (0.025, 0.18)):
                export.save(name, shape, folder, tolerance=tol, angular_tolerance=ang)
                if trimesh.load(folder / f"{name}.stl").is_watertight or weld(folder / f"{name}.stl"):             # some come out open at some settings: take the first that closes
                    break
            else:
                raise RuntimeError(f"{name}: no mesh setting gave a closed surface")


def assembly(folder):
    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"coolant pump housing": "#b4b8bd", "P gasket": "#7d838a", "pump housing stud": "#c9ccd1", "pump housing stud nut": "#c9a44a", "pump housing bolt": "#c9a44a",
              "coolant pump": "#a3a7ac", "coolant pump gasket": "#6fa8a0", "coolant pump rotor": "#8d9399", "coolant pump pulley": "#26282b",
              "coolant pump pulley bolt": "#c9a44a", "coolant pump bolt": "#c9a44a", "coolant pump long bolt": "#c9a44a",
              "thermostat housing": "#b9bcc0", "thermostat housing gasket": "#6fa8a0", "thermostat housing bolt": "#c9a44a", "thermostat": "#c8a24a",
              "thermostat elbow": "#aeb3b9", "thermostat elbow bolt": "#c9a44a", "thermostat housing plug": "#2a2c2f", "thermostat housing plug O-ring": "#1f2123", "thermostat housing small spigot": "#c9ccd1",
              "temperature sensor": "#3f8f5a", "temperature sender": "#c8a24a", "temperature sender washer": "#c8743c",
              "bypass pipe stub": "#c9ccd1", "bypass hose": "#1f2123", "bypass hose clip": "#c9ccd1",
              "fan hub": "#b3a070", "fan pulley": "#26282b", "fan pulley bolt": "#c9a44a", "viscous coupling": "#c3c6ca", "fan": "#1b1c1e", "fan bolt": "#c9a44a",
              "heater rail": "#d3d6da"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "cooling.fsass").write_text(json.dumps({"name": "300Tdi cooling v9", "parts": rows}, indent=1))


def main(folder, args):
    groups = [a for a in args if a in GROUPS]
    if groups:
        build(folder, groups)
        return 0
    if "check" not in args:
        build(folder, GROUPS)
    assembly(folder)
    _, problems = export.check(folder)
    for other in [newest(s) for s in OTHERS]:
        if other is not None and "alone" not in args:
            print(f"\nagainst {other.parent.name} {other.name}:")
            problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE, sys.argv[1:]))
