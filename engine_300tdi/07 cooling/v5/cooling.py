"""300Tdi engine, section 7, version 5: the cooling system on the engine.

    python "engine_300tdi/07 cooling/v5/cooling.py"

What changed from v4: where the belt drive's pulleys are, from his walk-round video of 2026-12-12
(reconstructed with COLMAP, lined up with the model on the rocker cover screws and the pump gear's
access plate bolts, tools/videofit.py). v4 had moved the pulleys to his photos 8 and 9; each of
those was one photo with a camera fitted on a few points, loose by 27 to 33 px. The video sees the
belt drive from places up to 330 mm apart, and puts the water pump, the fan and the alternator
back near where v3 had them.
    water pump   shaft from (Y 150, 347 above the crank) to (177, 315): a circle fitted to the
                 pulley's rim in two frames (to within 2 px on its lower half). The pulley is 138
                 across at its rim (v4: 112, from the photos; v3 128). The ring, the pump's flange
                 and the bolts round it move with it; the arm to the water port and the tensioner
                 pad stay, as in v4.
    fan          the spindle on the front cover moves with timing case v8 from (-93, 199) to
                 (-101, 174): the hub's four bolts and the end of its threaded nose, each found in
                 four or five frames. Its bolts are on a 52 mm circle (v4: 48), the hub's flange 70
                 across (v4: 64).
    alternator   shaft from (228, 236) to (228, 200), its pivot bolt from (228, 309) to (238, 274):
                 the pivot bolt's end is seen in three frames from the manifold side (Z 528 to 538
                 on the alternator's middle plane), the pulley's face at the frame's edge in three
                 more (Z 425 to 437 on the belt's plane). The shaft is the least sure of the
                 pulleys, +/- 15. The pivot is drawn 10 further out and 6 lower than the video's
                 (228, 280), at (238, 274): at the video's place the alternator's front ear would sit in
                 the boss of the pump's ring bolt at 338 degrees (55 from the shaft, at (228, 295)). The
                 video's reading took the bolt to be in the alternator's middle plane (Y 228), so its Y
                 is the least sure part of it.
    steering     unchanged at (112, 147): the video agrees with it (a circle fitted to its face in
                 two frames gives (112, 153) +/- 6). v4's doubt (his photo 9 had it 35 mm higher)
                 is settled the other way.
Not changed: the thermostat housing, the elbow, the heater rail, the bypass.

What changed in v4 (still in, except the places above), from v3: where the belt drive's pulleys are, from the photo check of 2026-12-10 (the
owner's two photos of his own belt drive, and the other reference photos, each fitted to the
model's camera with tools/photocheck.py and the model drawn through it). His photos showed every
pulley on the manifold side higher and further in than v3 drew them, the thermostat housing's
plug on its manifold-side edge and the elbow's bend much tighter, and the heater rail angling out
toward the back. The places below are no longer tdi300's (only names were ever added there): each
is a parameter in this file, and ancillaries v3 reads them from here.
    water pump   shaft from (Y 177, 312 above the crank) to (150, 347), as measured on his engine;
                 the housing's ring, the pump's flange and the bolts round it move with it, and the
                 arm to the water port (which has not moved) and the tensioner pad stay. The
                 pulley is 112 across (v3: 128; measured 102 to 117). The other photo (a new engine
                 on a stand, its pump off) put the open bore only 15 to 20 mm higher and 10 mm in:
                 his photos are the authority here.
    fan          the fan pulley's spindle on the front cover moves with timing case v7 from
                 (-82, 181) to (-93, 199); hub, pulley, coupling and fan with it. The pulley is 158
                 across (v3: 151; measured 157 to 163).
    alternator   it now hangs from the pump housing as in his photo of it from the side: a long
                 bolt along the engine through two ears on the alternator's top and a lug cast on
                 the housing under the bottom hose's spigot (v3: a boss for a bolt through two feet
                 below it). The lug stands at (228, 310); the alternator below it (ancillaries v3).
                 The spigot now points straight out sideways (v3: 15 degrees down) so the lug fits
                 under it.
    steering     the frame round the power steering pump moves 11 mm in and 2 mm down with the pump
                 (to Y 112, 147). His photos put the pump's pulley about 35 mm higher still; it
                 cannot go there without moving the block's water port, whose three bolts would
                 then run through the pump's body (block v13 has the port at (83, 208), photo
                 estimate +/- 8). That disagreement is left open.
    bypass       its pipe stub on the pump housing moves 22 mm in (Y 70), clear of the ring's new
                 place; the hose is shorter.
    thermostat   the filler plug's boss moves 23 mm toward the manifold side and 10 mm forward, to
                 the housing's manifold-side edge (three photos agree; his engine has the black
                 hexagon plug, the Mahker engines a brass one with a slot), and the tower's top is
                 8 mm lower. The tower is 6 mm wider on that side to carry the boss.
    elbow        a tighter J: a 40 mm pipe (v3: 44) with a short cone off the flange, and its
                 return limb 6 mm higher and 14 mm further back, so the bend is round a 25 mm radius
                 and the elbow reaches 18 mm less far toward the cam side. The photos show it
                 tighter still (the bend's outside about 30 mm past the housing): with the
                 thermostat where it is and a pipe this size, a J cannot be shorter.
    heater rail  straight from (X 192, Y 86) at its front to (-258, 97) at its rear, at Z = 662:
                 its rear end is further out than its front, as the photos show (v3: Y 84 all
                 along). Section 9 v7 keeps the inlet manifold clear of exactly this pipe.

What changed in v3 (still in), from v2: how the parts look, from his photos of his own engine's front, the photo of
a new engine in its crate and photos of bare engines. Nothing another section fits to has moved:
the faces on the block and the head, every bolt there, the pump's and the fan's axes, the
pulleys' diameters and groove planes, the tensioner pad, the plane the two bypass stubs lie in.
    thermostat   v2 was a drum facing forward with the elbow on its front. The real housing (cast
                 HRC 2651) is an upright tower in front of the rocker cover's end: the filler
                 plug on a boss on top, a small hose spigot out of that boss toward the cam side,
                 the bypass pipe out of the manifold side, and the thermostat in its cam-side
                 face. The elbow (cast ERR 2500) bolts onto that face, curls round and comes back
                 under itself, so the top hose leaves toward the manifold side, low in front of
                 the tower, just above the belt tensioner. Its cast pipe is 44 mm thick with a
                 turned 39 mm end and a bead for the hose. The plug is the black plastic one with
                 a flange. The temperature sensor is low on the cam side, in the neck.
    pump housing round the pump it is a ring with a boss standing out at each of the five bolts
                 (v2: a plain drum), and the pump's flange and gasket follow it; the arm out to
                 the tensioner pad is a plate with a raised rim and a diagonal rib (two
                 three-cornered pockets), as cast; a web under the bottom hose spigot.
    pump         four webs from the bearing nose down to the flange.
    pulleys      pressed steel: the pump's and the fan's pulleys have a dished face (the bolted
                 middle sits back from the outer part). The fan hub's nose is threaded (M20, the
                 size the coupling's nut is drawn).
    fan          black plastic, eleven blades that widen toward the tip, twisted and cambered
                 (v2: flat cream paddles). The coupling has a wider front with 40 fine fins and
                 the bimetal strip across its middle.
    heater rail  new part: the plated steel pipe along the head between the rocker cover and the
                 inlet manifold, open at both ends, two welded tabs under it. It runs straight
                 at Y = 84, Z = 662, from X = -258 to 192 (it stops behind the head's front
                 lifting bracket), in the channel left between rocker cover v7 and the recast
                 inlet manifold of section 9 v6 (first drawn at Y = 105, where that manifold's
                 wall now is). What the tabs bolt to is not established, so it is drawn with air
                 all round it.
    meshes       the big castings are written with a coarser angle between triangles (0.25
                 against 0.1): v2's pump housing was 149 000 triangles, now 35 000.
The middle of v2's changes (still in): 7-groove poly-V pulleys in the belt's plane, the pump
housing as one casting with the power steering pump's frame and the alternator's boss, the bottom
hose spigot pointing out sideways.

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. Positions in
the parameter block are (Y, Z above the crank) seen from the front. The generator ends with
partlib's check of this folder and a check of its parts against the newest finished version of
every other section (and ancillaries v3).

What is in it (the catalogue's three cooling diagrams; lines in engine_300tdi/ledger)
    pump housing  ERR3736, the big casting on the block's front, manifold side: its back sits on
                  the three-cornered water port with the steel P gasket between, the water pump
                  bolts on its front, and it also carries the ancillary belt tensioner (round pad)
                  and the power steering pump (frame of four lugs); both come with section 10.
                  Its stud and nut and its M8 x 65 bolt.
    water pump    body with its long arm (the arm closes the housing's channel and reaches the
                  port: three of its eight bolts are M8 x 120 and go right through into the
                  block), rotor (shaft, impeller, three-bolt hub), gasket, pulley, pulley bolts.
    thermostat    housing on the head's front end with gasket and four bolts, thermostat, elbow
                  and two bolts, filler plug and O-ring, temperature sensor, the pipe the bypass
                  hose pushes onto; the temperature gauge sender in the head with its washer.
    bypass        the hose from the thermostat housing down to the pump housing, two clips, the
                  pipe stub in the pump housing.
    fan           the hub that runs on the front cover's spindle (part of the cover in the
                  catalogue), fan pulley and four bolts, viscous coupling, fan and four bolts.
    heater rail   the steel pipe along the head that the heater's hoses push onto (the
                  catalogue's "pipe assembly, engine coolant", most likely).
Not drawn: the ancillary belt, its tensioner, stud and nut (section 10, with the alternator and
the power steering pump the belt also runs round); the hose bracket ERR5259, the M8 x 130 bolt and
the second M8 nut of the pump group, the coolant pipe adaptor in the head, the two hose clips on
the front cover (nothing shows where they go); the thermostat switch (air conditioning).

Where the numbers come from ([C] catalogue, [P] scaled from photos, [E] estimate; the shared ones
are in tdi300.py, section 7). The catalogue gives every bolt's size and count and its drawings give
the order of the parts. Photos give the port on the block, the pump's keyhole shape and its eight
holes (gasket), where the pump, the tensioner pad and the power steering pump sit seen from the
front (one square-on photo, +/- 15 mm), and the look of the pump housing. Everything along the
engine (how far each part stands forward) is an estimate set so that the bolts' lengths work out
and the pulleys line up with the crank pulley; so is the whole inside of the housings, the
thermostat housing's shape beyond the catalogue drawing, and every size of the fan, the coupling
and the pulleys.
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
WATER_PUMP_AT = (177.0, 315.0)   # [V] water pump shaft: his walk-round video, the pulley's rim fitted in two frames, +/- 5 (v4 (150, 347) from photos 8 and 9; tdi300.WATER_PUMP (177, 312))
FAN_AT = (-101.0, 174.0)         # [V] fan pulley's spindle: the video, the hub's four bolts and its nose's end, +/- 3 across, +/- 6 up (v4 (-93, 199); tdi300.FAN_AXIS (-82, 181)); on the front cover by timing case v8
PAS_AT = (112.0, 147.0)          # [P+E] power steering pump shaft (tdi300.PAS_PUMP: (123, 149)); his photos have it near (110, 185): the block's water port is in the way
ALT_AT = (228.0, 200.0)          # [V] alternator shaft: the video, its pulley's face in three frames and its pivot bolt in three more, +/- 15 up (v4 (228, 236); tdi300.ALTERNATOR_AT (250, 180))
ALT_PIVOT = (238.0, 274.0)       # [V+E] the alternator's pivot bolt, along the engine under the bottom hose's spigot: its end in three frames of the video at (228, 280), moved 10 out and 6 down to clear the ring bolt's boss (v4 (228, 309) from his photo 10); the alternator hangs below it
PULLEY_D = {"water pump": 138.0, "fan": 158.0}   # [V+P] outside diameters: the water pump's rim in the video 139 (v4 112 from the photos, tdi300.AUX_PULLEYS 128); the fan's from the photos 157-163 (the video's rim agrees)
PAS_SHIFT = (PAS_AT[0] - E.PAS_PUMP[0], PAS_AT[1] - E.PAS_PUMP[1])

# pump housing
JOINT_X = 320.0             # [E] the housing's front face, where the pump bolts on (so the M8 x 120 bolts reach 19 mm into the block)
BODY_BACK_X = 270.0         # [E] back of the housing's main body (the column over the port goes on back to the block)
RING_R = 64.0               # [P] outside radius of the housing round the pump, over its bolt bosses (the spigot's length is measured from here)
RING_CORE = 53.0            # [P+E] its radius between the bosses (the cavity inside is 46)
RING_LOBE = 11.0            # [P+E] metal round each of the pump's five ring bolts
ARM_R = 34.0                # [P] half width of the arm where it leaves the ring
EAR_R = 12.0                # [E] metal round each of the port's three bolts
CAVITY = (92.0, 42.0)       # [E] pump cavity: diameter, depth
CHANNEL = (16.0, 13.0, 36.0)    # [E] channel from the cavity to the port: half width at the pump, at the port, depth
SPIGOT = (0.0, 44.0, 36.0, 45.0, 296.0)     # [P+E] (v4: straight out sideways, v3 345) bottom hose spigot: direction (degrees, 0 = toward +Y, 90 = up), outside, bore, length beyond the ring, X
STUB = (70.0, 288.0, 264.0, 26.0, 12.0)     # [E] (v4: Y 70, v3 92, clear of the ring's new place) bypass stub's boss on top of the arm: Y, X, bottom (Z above the crank), diameter, drilling
PAD = (66.0, 312.0, 322.0)  # [P+E] tensioner pad: diameter (no bigger: a front cover bolt's head is beside it), back, face
PAD_ARM = ((72.0, 226.0), 16.0, 22.0, 302.0, 316.0)   # [E] the arm out to it: where it leaves the body, half width there, half width at the pad, back, front
ARM_POCKET = (22.0, 5.0, 5.0, 4.5, 6.0)   # [P] the arm's two three-cornered pockets: where they start along the arm, the gap left before the pad, the rim's width, the diagonal rib's width, the floor's thickness
SPIGOT_WEB = (40.0, 30.0, 10.0)           # [E] web under the bottom hose spigot: how far round the ring it starts (degrees), how far along the spigot it reaches, thickness
FRAME = tuple((y + PAS_SHIFT[0], z + PAS_SHIFT[1]) for y, z in ((88.0, 118.0), (158.0, 112.0), (165.0, 186.0), (92.0, 180.0)))   # [E] four lugs round the power steering pump's shaft (v4: moved with it)
FRAME_X = (272.0, 296.0)    # [E] the lugs along the engine
FRAME_PLATE = 12.0          # [E] the frame's plate round each lug
FRAME_WINDOW = 33.0         # [E] radius of the round window in the frame
ALT_BOSS = ALT_PIVOT        # [P+E] the lug for the alternator's M8 x 125 bolt [C], between the two ears on the alternator's top (v3: a boss below it, between two feet)
ALT_BOSS_X = (240.0, 299.0) # [E]
ALT_LUG_D = 20.0            # [E] the lug's diameter (3 mm over the alternator's body, 6 under the spigot)
ALT_LUG_WEB = (330.0, 270.0)    # [E] the web that carries the lug: to the ring at this direction from the pump's shaft (degrees), from this X to the lug's front
LUG_D = 22.0                # [E]
FOOT_X = 262.0              # [E] front of the lug on the stud (stud M8 x 52: 12 in the block, the nut in front)
BOLT_LUG_X = 278.0          # [E] front of the lug of the M8 x 65 bolt (19 mm of it in the block)
SOFT = 3.0                  # [E] rounding of the housing's cast edges

# water pump
PUMP_GASKET_T = 0.5         # [E] gasket ERR3284
PUMP_FLANGE_T = 12.0        # [E]
RING_BOLTS = (55.0, (273.9, 338.4, 53.9, 151.9, 202.5))   # [P] the five M8 x 30 round the ring: radius, directions (degrees), off the gasket's holes (the last moved clear of the channel; v4: 202.5, v3 200.9, where its boss met the pump's arm in a sliver)
NOSE = (70.0, 46.0, 13.0, 16.0)   # [E] bearing nose: diameter at the flange, at the tip, length of the taper, length of the straight part
NOSE_WEBS = ((16.0, 103.0, 176.0, 306.0), 50.0, 19.0, 4.0)   # [E] webs from the nose down to the flange: directions (degrees, between the bolts), radius of their feet, how far up the nose they reach, thickness
SHAFT_D = 16.0              # [E]
IMPELLER = (80.0, 303.0, 3.0, 9.0, 6)   # [E] impeller: diameter, X of its back plate, plate thickness, vane height, vanes
HUB = (40.0, 9.0, 8.0, 372.0)   # [P] three-cornered hub: bolt circle, metal round each bolt, thickness, X of its front face
PUMP_PULLEY = PULLEY_D["water pump"]           # [P] pump pulley ERR3734, outside diameter

# fan drive
FAN_HUB = (36.0, 70.0, 52.0, 348.0, 362.0, 20.0, 392.0)   # [E+V] (v5: flange 70, bolt circle 52 from the video; v4 64, 48) hub on the cover's spindle: sleeve, flange, bolt circle, back, flange face, nose diameter, nose end
NOSE_THREAD = ("M20", 26.0, 21.0)   # [P+E] the nose is threaded for the coupling's nut: thread, its length back from the nose's end, the plain neck behind it
FAN_PULLEY = PULLEY_D["fan"]                   # [P] fan pulley ERR3735, outside diameter
RIB_DEPTH = 2.3             # [E] poly-V groove depth (as the crank pulley's)
RIM = (3.5, 1.5)            # [E] metal under the grooves; how far the rim runs past the belt each side
PUMP_DISH = (31.0, 41.0, 5.0)       # [P] the pump pulley's pressed face: flat round the bolts out to this radius, the step ends at this radius, how far forward the outer part sits
FAN_DISH = (36.0, 47.0, 7.0)        # [P] the same for the fan pulley
COUPLING = (124.0, 396.0, 424.0, 144.0, 404.0, 6.0, 40)    # [P+E] viscous coupling ERR2266: body diameter, back, front, fan flange diameter, flange back, flange thickness, cooling fins
COUPLING_FRONT = (55.0, 24.0, 6.0, 1.6)         # [P] its finned front: radius of the drum's front, where the fins start, their height, their thickness
FAN = (430.0, 11, 132.0)                        # [P+E] fan ERR2789: diameter, blades (counted on the catalogue drawing), bolt circle
FAN_BLADE = ((79.0, 58.0, 36.0, 4.0), (130.0, 80.0, 30.0, 3.2), (185.0, 96.0, 24.0, 2.8), (215.0, 90.0, 21.0, 2.6))   # [P+E] blade sections from the ring to the tip: radius, chord, pitch (degrees from the plane it turns in), thickness
FAN_CAMBER = 0.05                               # [E] how far a blade is bowed, as a part of its chord
FAN_RING = (76.0, 82.0, 402.0, 434.0)           # [E] the ring the blades stand on: inside radius, outside radius, back, front

# thermostat housing (heights above the head's bottom face)
TH_GASKET_T = 0.5           # [E] gasket ERR3490
TH_FLANGE_T = 10.5          # [E]
TH_NECK = (-20.0, 8.0, 246.0, 282.0, 22.0)      # [E] the neck from the flange up into the tower, between the four bolts: Y0, Y1, X0, X1, bottom
TH_TOWER = (240.0, 306.0, -44.0, 28.0, 70.0, 138.0, 11.0)   # [P+E] (v4: 6 wider toward the manifold side, top 8 lower) the tower: X0, X1, Y0, Y1, bottom, top, corner radius (about 64 wide in the photos, by the plug's hexagon; it stands in front of the rocker cover's end)
TH_JOINT = (274.0, 106.0, 62.0, 48.0, 2.0)      # [P+E] the thermostat's joint on the tower's cam-side face: X, height, pad diameter, chamber bore, how far the pad stands out
TH_EARS = (38.0, 32.0)      # [P+E] the elbow's two bolts: distance from the thermostat's axis, how far they lean from straight down and up (degrees; the low one forward, the high one back)
EAR_PAD = 10.5              # [E] metal round each of those bolts
TH_PLUG = (282.0, 13.0, 153.0, 40.0)            # [P] (v4: 23 toward the manifold side, 10 forward, 8 lower: on the tower's manifold-side edge) filler plug boss on top: X, Y, height of its top, diameter
TH_SPIGOT = (280.0, 147.0, -78.0, 16.0, 11.0)   # [P] (v4: 1 lower; any lower and it runs into the elbow's flange) small hose spigot out of the top toward the cam side: X, height, Y of its end, outside, bore
TH_STUB = (288.0, 100.0, 36.0)                  # [P+E] (v4: boss to Y 36, the tower being wider) bypass pipe on the manifold side: X, height, where its boss ends (Y)
TH_SENSOR = (270.0, 39.0, -34.0)                # [P+E] temperature sensor low on the cam side, in the neck: X, height, where its boss ends (Y)
THERMOSTAT = (54.0, 2.0, 36.0, 22.0)   # [E] thermostat ERR3291: flange, flange thickness, body, body length
ELBOW = (8.0, 40.0, 29.0, 328.0, 76.0, 16.0, 39.0, 10.0)   # [P+E] (v4: thinner pipe, shorter cone, return limb 10 higher and 2 further back: a tighter J; v3 44, 31, 330, 66, 43, 20) elbow ERR3737: flange thickness, the cast pipe's outside, bore, X of the limb that comes back, its height, Y of its end, bead diameter, length of the cone over the thermostat
ELBOW_END = (36.0, 30.0)    # [P+E] (v4: 36, v3 39) its turned end for the top hose: outside, length
ELBOW_ROOT = 52.0           # [E] the cone's diameter at the flange (inside the two bolt heads)

# heater rail
HEATER_RAIL = (16.0, 13.0, 86.0, 412.0, -258.0, 192.0)    # [P] outside, bore, Y at its front end, Z above the crank, X of its rear end, X of its front end (it stops 6 mm behind head v7's front lifting bracket, which starts at X = 198.6 and reaches Y = 84, Z = 661). It lies in the channel between the rocker cover (head v7: edge at Y = 32) and the inlet manifold's box (manifolds v6: inboard wall at Y = 98 from X -210 to 175), above the head's top (Z = 640) and its bolts
HEATER_RAIL_REAR_Y = 97.0  # [P] (v4) Y at its rear end: the pipe angles out toward the back (photo check 2026-12-10)
HEATER_TABS = ((-150.0, 120.0), 24.0, 28.0, 3.0, 6.6)     # [P+E] its two welded tabs: X of each, length along the pipe, reach toward the rocker cover from the pipe's axis, thickness, hole

# bypass
PIPE = (18.0, 14.0, 26.0)   # [E] the two pipe stubs: outside, bore, length standing out
HOSE = (26.0, 18.0, 12.0)   # [E] bypass hose ERR5099 (a moulded elbow): outside, bore, bend radius (v4: 12, v3 22; its riser is now 34 mm nearer the housing)
TH_PIPE_L = 14.0            # [E] (v4) how far the thermostat housing's bypass pipe stands out (the pump housing's stays PIPE's)
CLIP = (30.5, 8.0)          # [E] hose clips CN100308L: outside, width

THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
XB = E.BLOCK_FRONT_X
HF = E.z(E.HEAD_FACE_H)
M8, M10 = hardware.metric("M8"), hardware.metric("M10")
W, PORT, T = WATER_PUMP_AT, E.PUMP_PORT, E.BELT_TENSIONER_PAD
BACK = XB + E.P_GASKET_T                    # back face of the pump housing
PUMP_BACK = JOINT_X + PUMP_GASKET_T         # back face of the pump's flange
PUMP_FRONT = PUMP_BACK + PUMP_FLANGE_T
TH_BACK = E.HEAD_FRONT_X + TH_GASKET_T      # back face of the thermostat housing


def zr(rel):
    return ZC + rel


def zh(h):
    return HF + h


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
    radius, angles = RING_BOLTS
    return [polar(W, radius, a) for a in angles]


def ring_sketch(shrink=0.0):
    """The housing round the pump seen from the front: a ring with a boss standing out of it at
    each of the pump's five bolts, the inside corners rounded as cast; shrink makes it smaller all round."""
    sk = disc(W, RING_CORE) + [disc(b, RING_LOBE) for b in ring_bolts()]
    return offset(offset(sk, 4.0, kind=Kind.ARC), -4.0 - shrink, kind=Kind.ARC)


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
    if not (lip0 <= web_x and web_x + web_t <= lip1 and lip0 <= web_x + fwd and web_x + fwd + web_t <= lip1 and bore_r < r_flat <= r_step <= rin):
        raise RuntimeError("the pulley's web is not inside its rim")
    prof = [(lip0, rin), (lip0, ro - 1.0), (x0, ro)]
    for k in range(ribs):
        x = x0 + k * pitch
        prof += [(x + pitch / 2, ro - RIB_DEPTH), (x + pitch, ro)]
    prof += [(lip1, ro - 1.0), (lip1, rin)]
    if dish:
        prof += [(web_x + fwd + web_t, rin), (web_x + fwd + web_t, r_step), (web_x + web_t, r_flat), (web_x + web_t, bore_r), (web_x, bore_r), (web_x, r_flat), (web_x + fwd, r_step), (web_x + fwd, rin)]
    else:
        prof += [(web_x + web_t, rin), (web_x + web_t, bore_r), (web_x, bore_r), (web_x, rin)]
    return turned(prof, centre)


# ----------------------------------------------------------------------------- pump housing
def pump_housing_parts(parts):
    bolts3 = E.PUMP_PORT_BOLTS
    m8t, m8c = M8.d + THREAD_DRAW, M8.clearance("medium")
    # ---- outside ----------------------------------------------------------------------------------
    body = soft(push(ring_sketch(), BODY_BACK_X, JOINT_X), SOFT + 1, front=False)
    body += soft(push(hull(disc(W, ARM_R), *[disc(b, EAR_R) for b in bolts3]), BODY_BACK_X, JOINT_X), SOFT + 1, front=False)
    body += push(hull(*[disc(b, EAR_R) for b in bolts3]), BACK, BODY_BACK_X + 1)                     # column over the port, back to the block
    ang, sd, sbore, slen, sx = SPIGOT
    u = (math.cos(math.radians(ang)), math.sin(math.radians(ang)))
    spigot_at = Plane(origin=(sx, W[0], zr(W[1])), x_dir=(1, 0, 0), z_dir=(0, u[0], u[1])).location
    body += spigot_at * (cyl_z(sd, 30.0, RING_R + slen) + cyl_z(sd + 3.5, RING_R + slen - 9.0, RING_R + slen - 5.0))
    sy, sxx, sz0, sdia, sdrill = STUB
    body += cyl_z(sdia, zr(sz0 - 14.0), zr(sz0 + 20.0), sxx, sy)                                     # boss for the bypass stub
    one(body, "pump housing body")
    pd, px0, px1 = PAD
    root, r0, r1, ax0, ax1 = PAD_ARM
    body += soft(push(hull(disc(root, r0), disc(T, r1)), ax0, ax1), SOFT)                            # arm out to the tensioner pad
    body += soft(at(T, pd, ax0, px1), 2.0, back=False)
    one(body, "pump housing with the tensioner pad")
    wa, wreach, wt = SPIGOT_WEB                                                                      # a web under the bottom hose spigot, down to the ring
    v = (u[1], -u[0])                                                                                # square to the spigot, on its lower side
    under = sd / 2 - 3.0
    web = hull(disc(polar(W, RING_CORE - 3.0, ang - wa), 3.0),
               disc((W[0] + (RING_R + wreach) * u[0] + under * v[0], W[1] + (RING_R + wreach) * u[1] + under * v[1]), 3.0),
               disc((W[0] + (RING_R - 6.0) * u[0] + under * v[0], W[1] + (RING_R - 6.0) * u[1] + under * v[1]), 3.0))
    body += push(web, sx - wt / 2, sx + wt / 2)
    one(body, "pump housing with the spigot's web")
    fx0, fx1 = FRAME_X
    foot, hb = E.P_GASKET_FOOT, E.PUMP_HOUSING_BOLT
    c = PAS_AT
    plate = push(hull(*[disc(p, FRAME_PLATE) for p in FRAME]), fx0, fx1 - 4.0)                     # the open frame: a plate round four lugs...
    window = at(c, 2 * FRAME_WINDOW, fx0 - 1, fx1)                                                  # the power steering pump's body sits in it
    frame = [soft(plate - window, 2.0)]                                                                 # ...with a window in the middle
    frame += [soft(at(p, LUG_D, fx0 if k else BACK + 12.0, fx1), 2.0) for k, p in enumerate(FRAME)]   # the first lug also reaches back to the two fixings below it
    frame += [push(hull(disc(FRAME[3], 9.0), disc(bolts3[1], 9.0), disc(bolts3[0], 9.0)), fx0, fx1 - 4.0)]          # up to the column over the port
    frame += [push(hull(disc(FRAME[2], 8.0), disc(polar(W, RING_R - 8.0, 262.0), 8.0)), fx0 + 2.0, fx1 - 4.0)]       # and to the ring
    web_dir, web_x0 = ALT_LUG_WEB                                                                    # the alternator's lug, under the bottom hose's spigot, on a web from the ring
    frame += [soft(at(ALT_BOSS, ALT_LUG_D, *ALT_BOSS_X), 2.0), push(hull(disc(ALT_BOSS, 8.0), disc(polar(W, RING_CORE - 4.0, web_dir), 9.0)), web_x0, ALT_BOSS_X[1])]
    frame += [soft(at(foot, LUG_D, BACK, FOOT_X), 2.0, back=False), soft(at(hb, LUG_D, BACK, BOLT_LUG_X), 2.0, back=False)]
    frame += [push(hull(disc(foot, 7.0), disc(FRAME[0], 7.0)), BACK + 12.0, FOOT_X - 2.0), push(hull(disc(hb, 7.0), disc(FRAME[0], 7.0)), BACK + 12.0, BOLT_LUG_X - 2.0),
              push(hull(disc(hb, 7.0), disc(bolts3[0], 7.0)), BACK, BODY_BACK_X - 6.0)]
    for piece in frame:
        body += piece
    one(body, "pump housing outside")
    # the arm to the pad is a plate with a raised rim and one diagonal rib: two three-cornered pockets in its front
    p0, pgap, prim, prib, pfloor = ARM_POCKET
    along = (T[0] - root[0], T[1] - root[1])
    length = math.hypot(*along)
    p1 = length - pd / 2 - pgap
    w0, w1 = r0 + (r1 - r0) * p0 / length - prim, r0 + (r1 - r0) * p1 / length - prim
    quad = Polygon((p0, -w0), (p1, -w1), (p1, w1), (p0, w0), align=None)
    rib = Pos((p0 + p1) / 2, 0) * Rot(0, 0, math.degrees(math.atan2(w0 + w1, p1 - p0))) * Rectangle(2 * length, prib)
    pockets = quad - rib
    try:
        rounded = fillet(pockets.vertices(), 2.0)
        if len(rounded.faces()) == 2:
            pockets = rounded
    except Exception:           # noqa: BLE001  (a finish, not a fit)
        pass
    pockets = Pos(root[0], root[1]) * Rot(0, 0, math.degrees(math.atan2(along[1], along[0]))) * pockets
    before = body.volume
    body -= push(pockets, ax0 + pfloor, ax1 + 1)
    one(body, "pump housing with the arm's pockets")
    print(f"   the arm's pockets: {(before - body.volume) / 1000:.1f} cm3 out of its front, a floor {pfloor:.0f} mm thick left")

    # ---- inside -----------------------------------------------------------------------------------
    cd, cdepth = CAVITY
    cw0, cw1, chd = CHANNEL
    cuts = [at(W, cd, JOINT_X - cdepth, JOINT_X + 1), push(hull(disc(W, cw0), disc(PORT, cw1)), JOINT_X - chd, JOINT_X + 1),
            at(PORT, E.PUMP_PORT_D, BACK - 1, JOINT_X - chd + 1),
            spigot_at * cyl_z(sbore, 20.0, RING_R + slen + 1),
            cyl_z(sdrill, zr(sz0 - 12.0), zr(sz0 + 21.0), sxx, sy),          # (v4: stops above the water port's bolt, the stub being further in)
            at(T, M10.d + THREAD_DRAW, ax0 - 1, px1 + 1)]
    cuts += [at(b, m8c, BACK - 1, JOINT_X + 1) for b in bolts3]
    cuts += [at(b, m8t, JOINT_X - 20.0, JOINT_X + 1) for b in ring_bolts()]
    cuts += [at(p, m8t, fx1 - 16.0, fx1 + 1) for p in FRAME]
    cuts += [at(ALT_BOSS, m8c, ALT_BOSS_X[0] - 1, ALT_BOSS_X[1] + 1), at(hb, 20.0, BOLT_LUG_X + TOUCH, fx1 + 1)]   # the alternator's bolt; room for the M8 x 65's head under the plate
    cuts += [at(foot, m8c, BACK - 1, FOOT_X + 1), at(hb, m8c, BACK - 1, BOLT_LUG_X + 1)]
    body -= cuts
    parts["coolant pump housing"] = one(body, "coolant pump housing")

    # ---- P gasket, stud, nut, bolt ----------------------------------------------------------------
    mouth = hull(*[disc((PORT[0] + 0.42 * (y - PORT[0]), PORT[1] + 0.42 * (v - PORT[1])), 4.5) for y, v in bolts3])
    gasket = push(hull(*[disc(b, 10.0) for b in bolts3]), XB + TOUCH, BACK - TOUCH) + push(hull(disc(bolts3[0], 8.0), disc(foot, 8.0)), XB + TOUCH, BACK - TOUCH)
    gasket -= [push(mouth, XB - 1, BACK + 1)] + [at(b, M8.clearance("coarse"), XB - 1, BACK + 1) for b in bolts3 + (foot, hb)]
    parts["P gasket"] = one(gasket, "P gasket")
    stud_in = 12.0
    parts["pump housing stud"] = at(foot, M8.d, XB - stud_in, XB - stud_in + 52.0)
    parts["pump housing stud nut"] = Pos(FOOT_X + TOUCH, foot[0], zr(foot[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M8")
    parts["pump housing bolt"] = bolt_from_front("M8", 65, hb, BOLT_LUG_X + TOUCH)
    # the pipe stub the bypass hose pushes onto
    po, pb, pl = PIPE
    top = zr(sz0 + 20.0)
    stub = cyl_z(po, top - 12.0, top + pl, sxx, sy) - cyl_z(pb, top - 13.0, top + pl + 1, sxx, sy)
    # the boss was drilled smaller than the stub: open it out where the stub sits
    parts["coolant pump housing"] = one(parts["coolant pump housing"] - cyl_z(po + 0.04, top - 12.3, top + 1, sxx, sy), "coolant pump housing")
    parts["bypass pipe stub 1"] = one(stub, "bypass pipe stub")
    print(f"pump housing: back on the block at X = {BACK:.1f}, pump joint at {JOINT_X:.0f}; pump shaft at Y {W[0]:.0f}, {W[1]:.0f} above the crank; "
          f"tensioner pad at Y {T[0]:.0f}, {T[1]:.0f} up, facing forward at X = {px1:.0f}")
    return top + pl


# ----------------------------------------------------------------------------- water pump
def pump_parts(parts):
    bolts3 = E.PUMP_PORT_BOLTS
    m8c = M8.clearance("medium")
    nd0, nd1, ntaper, nlen = NOSE
    flange = push(ring_sketch(1.5), PUMP_BACK, PUMP_FRONT) + push(hull(disc(W, ARM_R - 1.5), *[disc(b, EAR_R - 1.5) for b in bolts3]), PUMP_BACK, PUMP_FRONT)
    body = soft(one(flange, "pump flange"), 2.0, back=False)
    nose_tip = PUMP_FRONT + ntaper + nlen
    body += turned([(PUMP_FRONT - 1, 0), (PUMP_FRONT - 1, nd0 / 2), (PUMP_FRONT, nd0 / 2), (PUMP_FRONT + ntaper, nd1 / 2), (nose_tip - 1.5, nd1 / 2), (nose_tip, nd1 / 2 - 1.5), (nose_tip, 0)], W)
    cw0, cw1, _ = CHANNEL
    body += push(hull(disc(W, cw0 + 7.0), disc(PORT, cw1 + 7.0)), PUMP_FRONT - 1, PUMP_FRONT + 5.0)   # the rib along the arm, over the channel
    wangles, wfoot, wup, wthick = NOSE_WEBS                                                          # webs from the nose down to the flange, between the bolts
    centre = (0, W[0], zr(W[1]))
    tri = Plane(origin=centre, x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Polygon((PUMP_FRONT - 0.5, nd1 / 2 - 2.0), (PUMP_FRONT - 0.5, wfoot), (PUMP_FRONT + wup, nd1 / 2 - 2.0), align=None)
    web = extrude(tri, amount=wthick / 2, both=True)                                                 # standing straight up from the pump's axis
    body += [Pos(*centre) * Rot(a - 90.0, 0, 0) * Pos(-centre[0], -centre[1], -centre[2]) * web for a in wangles]
    one(body, "pump with the nose's webs")
    body -= [at(W, SHAFT_D + 1.0, PUMP_BACK - 1, nose_tip + 1)] + [at(b, m8c, PUMP_BACK - 1, PUMP_FRONT + 6.0) for b in list(bolts3) + ring_bolts()]
    body -= [at(b, 21.0, PUMP_FRONT, PUMP_FRONT + 6.5) for b in list(bolts3) + ring_bolts()]          # spot faces through the rib for the bolts' heads
    parts["coolant pump"] = one(body, "coolant pump")
    gasket = push(ring_sketch(1.5), JOINT_X + TOUCH, PUMP_BACK - TOUCH) + push(hull(disc(W, ARM_R - 1.5), *[disc(b, EAR_R - 1.5) for b in bolts3]), JOINT_X + TOUCH, PUMP_BACK - TOUCH)
    gasket -= [at(W, CAVITY[0], JOINT_X - 1, PUMP_BACK + 1), push(hull(disc(W, cw0), disc(PORT, cw1)), JOINT_X - 1, PUMP_BACK + 1)]
    gasket -= [at(b, M8.clearance("coarse"), JOINT_X - 1, PUMP_BACK + 1) for b in list(bolts3) + ring_bolts()]
    parts["coolant pump gasket"] = one(gasket, "coolant pump gasket")

    # rotor: shaft, impeller behind the body, hub in front of the nose
    idia, ix, it, ivane, nvanes = IMPELLER
    pcd, hr, ht, hx = HUB
    rotor = at(W, SHAFT_D, ix - 6.0, hx) + at(W, 24.0, ix - 6.0, ix + it + ivane) + at(W, idia, ix + ivane, ix + ivane + it)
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


def thermostat_parts(parts):
    m8c = M8.clearance("medium")
    head_x = E.HEAD_FRONT_X
    bolts = [(y, E.HEAD_FACE_H + h) for y, h in E.THERMOSTAT_BOLTS]                     # as (Y, Z above the crank)
    ty, th, tw, tht = E.THERMOSTAT_PORT
    outline = hull(*[disc(b, 10.0) for b in bolts])
    port = Pos(ty, E.HEAD_FACE_H + th) * RectangleRounded(tw, tht, 8.0)
    gasket = push(outline, head_x + TOUCH, TH_BACK - TOUCH) - [push(port, head_x - 1, TH_BACK + 1)] - [at(b, M8.clearance("coarse"), head_x - 1, TH_BACK + 1) for b in bolts]
    parts["thermostat housing gasket"] = one(gasket, "thermostat housing gasket")

    flange_x = TH_BACK + TH_FLANGE_T
    ny0, ny1, nx0, nx1, nh0 = TH_NECK
    bx0, bx1, by0, by1, bh0, bh1, br = TH_TOWER
    jx, jh, jd, jbore, jproud = TH_JOINT
    jy = by0 - jproud                                                                   # the joint face the elbow bolts to
    er, ea = TH_EARS
    ears = [(jx + er * math.sin(math.radians(ea)), jh - er * math.cos(math.radians(ea))),      # as (X, height): the front one, low
            (jx - er * math.sin(math.radians(ea)), jh + er * math.cos(math.radians(ea)))]      # the back one, high
    joint_sk = hull(Pos(jx, jh) * Circle(jd / 2), *[Pos(*e) * Circle(EAR_PAD) for e in ears])
    px, py, ptop, pdia = TH_PLUG
    gx, gh, gy1, god, gbore = TH_SPIGOT
    sx, sh, sy1 = TH_STUB
    nx, nh, nys = TH_SENSOR

    # ---- outside: flange on the head, a neck up between the four bolts, the tower -------------
    body = soft(push(outline, TH_BACK, flange_x), 2.0, back=False)
    neck = Box(nx1 - nx0, ny1 - ny0, bh0 + 4.0 - nh0)
    neck = fillet(neck.edges().filter_by(Axis.Z), 6.0)
    neck = fillet(neck.edges().group_by(Axis.Z)[0], 3.0)
    body += Pos((nx0 + nx1) / 2, (ny0 + ny1) / 2, zh((nh0 + bh0 + 4.0) / 2)) * neck
    body += box(TH_BACK + 0.5, flange_x, by0 + 6.0, by1 - 6.0, zh(64.0), zh(bh0 + 2.0))         # the flange's top runs up into the tower's back
    tower = Box(bx1 - bx0, by1 - by0, bh1 - bh0)
    tower = fillet(tower.edges().filter_by(Axis.Z), br)
    tower = fillet(tower.edges().group_by(Axis.Z)[-1], 7.0)
    tower = fillet(tower.edges().group_by(Axis.Z)[0], 4.0)
    body += Pos((bx0 + bx1) / 2, (by0 + by1) / 2, zh((bh0 + bh1) / 2)) * tower
    one(body, "thermostat tower")
    body += push_y(joint_sk, by0 + 14.0, jy)                                                 # the pad the elbow bolts to, with its two ears
    boss = cyl_z(pdia, zh(bh1 - 8.0), zh(ptop), px, py)                                      # the filler plug's boss on top
    body += fillet(boss.edges().group_by(Axis.Z)[-1], 2.5)
    body += cyl_y(god + 7.0, by0, py - pdia / 2 + 1.0, gx, zh(gh))                           # the lump along the top that the small spigot comes out of (v4: it stops at the plug's boss, which is now beside it)
    body += cyl_y(god, gy1, by0 + 1.0, gx, zh(gh)) + cyl_y(god + 2.4, gy1 + 5.0, gy1 + 8.0, gx, zh(gh))   # the spigot, with a bead for its hose
    body += cyl_y(24.0, by1 - 6.0, sy1, sx, zh(sh))                                          # boss for the bypass pipe
    body += cyl_y(18.0, nys, ny0 + 4.0, nx, zh(nh))                                          # boss for the sensor, low in the neck
    body += box(bx1 - 1.0, bx1 + 0.8, by0 + 14.0, by1 - 12.0, zh(bh0 + 8.0), zh(bh0 + 16.0))     # the two raised pads the casting numbers stand on
    body += box(bx1 - 1.0, bx1 + 0.8, by1 - 30.0, by1 - 12.0, zh(bh0 + 19.0), zh(bh0 + 26.0))
    one(body, "thermostat housing outside")

    # ---- inside ---------------------------------------------------------------------------------
    tfl, tft, tbody, tlen = THERMOSTAT
    po, pb, pl = PIPE
    cuts = [push(Pos(ty, E.HEAD_FACE_H + th) * RectangleRounded(ny1 - ny0 - 9.0, tht, 6.0), TH_BACK - 1, nx0 + 20.0),      # from the head's outlet into the neck (narrower than the outlet: it stays inside the neck's walls)
            box(nx0 + 6.0, nx1 - 5.0, ny0 + 4.5, ny1 - 4.5, zh(th - tht / 2), zh(jh)),                                     # up the neck into the tower
            cyl_y(jbore, jy - 1.0, by1 - 12.0, jx, zh(jh)),                                                              # the thermostat's chamber, open to the cam side
            cyl_y(tfl + 1.0, jy - 1.0, jy + tft + 0.1, jx, zh(jh)),                                                      # the recess its flange sits in
            cyl_z(20.1, zh(jh), zh(ptop) + 1, px, py),                                                                   # the filler plug's hole
            cyl_y(gbore, gy1 - 1.0, py, gx, zh(gh)),                                                                     # the small spigot, into the plug's hole
            cyl_y(po + 0.04, sy1 - 12.0, sy1 + 1, sx, zh(sh)), cyl_y(pb, by1 - 14.0, sy1 + 1, sx, zh(sh)),              # the bypass pipe's seat and its drilling into the chamber
            cyl_y(12.1, nys - 1, ny0 + 6.0, nx, zh(nh))]                                                                 # the sensor's hole into the neck
    cuts += [at(b, m8c, TH_BACK - 1, flange_x + 1) for b in bolts]
    cuts += [cyl_y(M8.d + THREAD_DRAW, jy - 1.0, jy + 19.0, ex, zh(eh)) for ex, eh in ears]
    body -= cuts
    parts["thermostat housing"] = one(body, "thermostat housing")
    for k, b in enumerate(bolts, 1):
        parts[f"thermostat housing bolt {k}"] = bolt_from_front("M8", 25, b, flange_x + TOUCH)

    # thermostat: its flange in the recess, the wax capsule inside the tower, a little bridge on the elbow's side
    zj = zh(jh)
    stat = cyl_y(tfl, jy + TOUCH, jy + tft, jx, zj) + cyl_y(tbody, jy + tft - 1.0, jy + tft + tlen, jx, zj) + cyl_y(12.0, jy + tft + tlen - 1.0, jy + tft + tlen + 8.0, jx, zj)
    stat += cyl_y(22.0, jy - 7.0, jy + 1.0, jx, zj) + Pos(jx, jy - 5.0, zj) * Box(4.0, 3.0, 34.0)
    parts["thermostat"] = one(stat, "thermostat")

    # elbow: a flange with two ears on the tower's cam-side face, a cone over the thermostat, then the
    # pipe curls round (down and forward) and comes back under itself to end toward the manifold side
    eft, epo, epb, lx, lh, ley, ebead, cone_l = ELBOW
    e0 = jy - TOUCH
    yc = e0 - eft                                                                             # the flange's outer face
    zl = zh(lh)
    elbow = soft(push_y(joint_sk, e0, yc), 1.5, front=False, axis=Axis.Y)             # the edge round its outer face (the lower Y end)
    elbow += Pos(jx, yc - cone_l / 2 + 0.5, zj) * Rot(90, 0, 0) * Cone(ELBOW_ROOT / 2, epo / 2 + 0.4, cone_l + 1.0)   # (v4: 0.4 over the pipe at its end, so the two surfaces do not meet edge to edge)
    yb = yc - cone_l + 2.0                                                                    # the pipe starts inside the cone's end
    apart = math.hypot(lx - jx, zl - zj)                                                      # how far apart the two limbs are
    bend = apart / 2 - 1.5
    yfar = yb - bend - 0.5                                                                    # (v4: 0.5, v3 3: as tight as the fillet allows)
    end_d, end_l = ELBOW_END
    path = FilletPolyline((jx, yb, zj), (jx, yfar, zj), (lx, yfar, zl), (lx, ley - end_l + 4.0, zl), radius=bend)
    elbow += sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(epo / 2), path)
    elbow += cyl_y(end_d, ley - end_l, ley, lx, zl) + cyl_y(ebead, ley - 10.0, ley - 6.0, lx, zl)   # the turned end, and the bead the top hose seals behind
    one(elbow, "elbow outside")
    inner = FilletPolyline((jx, yb + 3.0, zj), (jx, yfar, zj), (lx, yfar, zl), (lx, ley + 1.0, zl), radius=bend)
    elbow -= [sweep(Plane(origin=inner @ 0, z_dir=inner % 0) * Circle(epb / 2), inner),
              Pos(jx, (e0 + 1.0 + yc - cone_l) / 2, zj) * Rot(90, 0, 0) * Cone(ELBOW_ROOT / 2 - 4.0, epb / 2 - 0.5, e0 + 1.0 - (yc - cone_l))]   # (v4: ends 0.5 inside the bore, not on it)
    elbow -= [cyl_y(m8c, yc - 1.0, e0 + 1.0, ex, zh(eh)) for ex, eh in ears]
    parts["thermostat elbow"] = one(elbow, "thermostat elbow")
    for k, (ex, eh) in enumerate(ears, 1):
        parts[f"thermostat elbow bolt {k}"] = bolt_from_cam_side("M8", 25, ex, eh, yc - TOUCH)
    far = yfar - epo / 2

    # filler plug (black plastic, a hexagon on a flange) and its O-ring on top; the sensor low on the cam side; the bypass pipe on the manifold side
    top = zh(ptop)
    parts["thermostat housing plug O-ring"] = Pos(px, py, top + 1.2) * Torus(11.5, 1.2 - TOUCH)
    plug = fasteners.hex_bolt("M20", 12, threaded=False) + cyl_z(pdia - 4.0, 0.0, 2.6)
    parts["thermostat housing plug"] = one(Pos(px, py, top + 2.4) * plug, "plug")
    sensor = Rot(90, 0, 0) * (fasteners.hex_bolt("M12", 12, threaded=False) + cyl_z(15.0, 7.0, 24.0) + cyl_z(6.3, 23.0, 31.0))
    parts["temperature sensor"] = one(Pos(nx, nys - TOUCH, zh(nh)) * sensor, "temperature sensor")
    stub = cyl_y(po, sy1 - 12.0 + TOUCH, sy1 + TH_PIPE_L, sx, zh(sh)) - cyl_y(pb, sy1 - 13.0, sy1 + TH_PIPE_L + 1, sx, zh(sh))
    parts["bypass pipe stub 2"] = one(stub, "bypass pipe stub")

    # the temperature gauge sender in the head's front end, with its copper washer
    gy, gh2 = E.HEAD_SENDER
    g = (gy, E.HEAD_FACE_H + gh2)
    parts["temperature sender washer"] = at(g, 18.0, head_x + TOUCH, head_x + 1.5) - at(g, 12.3, head_x - 1, head_x + 2.5)
    sender = Rot(0, 90, 0) * (fasteners.hex_bolt("M12", 12, threaded=False) + cyl_z(14.0, 7.0, 16.0) + cyl_z(4.0, 15.0, 24.0))
    parts["temperature sender"] = one(Pos(head_x + 1.5 + TOUCH, g[0], zr(g[1])) * sender, "temperature sender")
    print(f"thermostat housing: flange on the head's front end {TH_BACK:.1f} to {flange_x:.1f}; tower X {bx0:.0f} to {bx1:.0f}, Y {by0:.0f} to {by1:.0f}, "
          f"{bh0:.0f} to {bh1:.0f} above the head's bottom face, plug boss to {ptop:.0f}; thermostat in its cam-side face (Y = {jy:.0f}) at X {jx:.0f}, {jh:.0f} up")
    print(f"elbow: out to Y = {far:.0f} on the cam side, back under itself at X {lx:.0f}, {lh:.0f} up, mouth at Y = {ley:.0f} facing the manifold side "
          f"(lowest point Z = {zl - epo / 2:.0f}; the belt tensioner's body ends at 566)")
    return (sx, sy1 + TH_PIPE_L, zh(sh))


# ----------------------------------------------------------------------------- bypass hose
def hose_parts(parts, stub_top, th_stub):
    ho, hb, bend = HOSE
    sy, sxx, sz0, _, _ = STUB
    po, pb, pl = PIPE
    tx, ty_end, tz = th_stub
    if abs(tx - sxx) > 0.01:
        raise RuntimeError("the two bypass stubs are no longer in one plane across the engine")
    z0, y1 = stub_top - pl + 6.0, ty_end - TH_PIPE_L + 6.0               # the hose covers each stub up to 6 mm from its boss
    path = FilletPolyline((sxx, sy, z0), (sxx, sy, tz), (sxx, y1, tz), radius=bend)
    hose = sweep(Plane(origin=path @ 0, z_dir=path % 0) * (Circle(ho / 2) - Circle(po / 2 + TOUCH)), path)
    parts["bypass hose"] = one(hose, "bypass hose")
    cd, cw = CLIP
    parts["bypass hose clip 1"] = cyl_z(cd, z0 + 5.0, z0 + 5.0 + cw, sxx, sy) - cyl_z(ho + 2 * TOUCH, z0 + 4.0, z0 + 6.0 + cw, sxx, sy)
    parts["bypass hose clip 2"] = cyl_y(cd, y1 + 5.0, y1 + 5.0 + cw, tx, tz) - cyl_y(ho + 2 * TOUCH, y1 + 4.0, y1 + 6.0 + cw, tx, tz)


# ----------------------------------------------------------------------------- fan drive
def fan_blade():
    """One blade, standing along +Y from the fan's axis (taken as the X axis through the origin),
    lofted through FAN_BLADE's sections. Seen from the front the fan turns clockwise, as the
    crank does, so a blade standing along +Y is moving toward -Z: its leading edge is toward -Z
    and forward, which is what sends the air back over the engine."""
    faces, n = [], 10
    for r, chord, pitch, thick in FAN_BLADE:
        p = math.radians(pitch)
        cx, cz = math.sin(p), -math.cos(p)          # along the chord, from the trailing edge to the leading edge, as (X, Z)
        nx, nz = math.cos(p), math.sin(p)           # square to it, toward the front
        up, low = [], []
        for k in range(n + 1):
            s = -chord / 2 + chord * k / n
            bow = FAN_CAMBER * chord * (1.0 - (2.0 * s / chord) ** 2)
            half = thick / 2 * (0.3 + 0.7 * math.sin(math.pi * k / n))
            up.append((s * cx + (bow + half) * nx, r, s * cz + (bow + half) * nz))
            low.append((s * cx + (bow - half) * nx, r, s * cz + (bow - half) * nz))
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
    sleeve, fl_d, pcd, x0, x_fl, nose_d, nose_x = FAN_HUB
    thread, t_len, neck_d = NOSE_THREAD
    spindle_d, spindle_tip = 22.0, 359.5                                  # the front cover's spindle (timing case v6)
    t0 = nose_x - t_len                                                   # where the nose's thread starts
    hub = turned([(x0, 0), (x0, sleeve / 2), (x_fl - 5.0, sleeve / 2), (x_fl - 5.0, fl_d / 2), (x_fl, fl_d / 2), (x_fl, neck_d / 2), (t0 + 1.0, neck_d / 2), (t0 + 1.0, 0)], F)
    try:                                                                  # the nose: a real thread from partlib (the coupling's nut is drawn on it)
        rod = Pos(nose_x, F[0], zr(F[1])) * Rot(0, 90, 0) * fasteners.set_screw(thread, t_len, threaded=True)
        hub = one(hub + rod, "fan hub with its threaded nose")
    except Exception as err:    # noqa: BLE001  (a finish, not a fit)
        print(f"   (fan hub: plain nose, the thread could not be joined on: {err})")
        hub = hub + at(F, nose_d, t0, nose_x)
    holes = [polar(F, pcd / 2, 45.0 + 90.0 * k) for k in range(4)]
    hub -= [at(F, spindle_d + 0.1, x0 - 1, spindle_tip + 0.3)] + [at(p, M8.d + THREAD_DRAW, x_fl - 6.0, x_fl + 1) for p in holes]
    parts["fan hub"] = one(hub, "fan hub")

    pdia, pt = FAN_PULLEY, 3.5
    web0 = x_fl + TOUCH
    pulley = pk_pulley(F, pdia, web0, pt, neck_d / 2 + 0.5, dish=FAN_DISH) - [at(p, M8.clearance("medium"), web0 - 1, web0 + pt + 1) for p in holes]
    parts["fan pulley"] = one(pulley, "fan pulley")
    for k, p in enumerate(holes, 1):
        parts[f"fan pulley bolt {k}"] = bolt_from_front("M8", 12, p, web0 + pt + TOUCH)

    # viscous coupling: a nut on the hub's nose, a drum with a flange the fan bolts to, and a finned front with the bimetal strip across it
    bd, bx0, bx1, fld, flx, flt, fins = COUPLING
    rf, fin_r0, fin_h, fin_t = COUPLING_FRONT
    nut = Pos(0, F[0], zr(F[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M20")      # the real nut is bigger (a 32 mm spanner by owners' accounts); M20 is the largest in partlib's table
    nut_m = nut.bounding_box().max.X
    nut_x = bx0 - nut_m + 1.0
    body = Pos(nut_x, 0, 0) * nut + turned([(bx0, 0), (bx0, bd / 2 - 6.0), (bx0 + 6.0, bd / 2), (flx + flt, bd / 2), (flx + flt, rf), (bx1 - 3.0, rf), (bx1, rf - 3.0), (bx1, 0)], F)
    body += at(F, fld, flx, flx + flt) + at(F, 2 * (fin_r0 - 3.0), bx1 - 1, bx1 + fin_h + 2.0)        # the fan's flange; the boss in the middle of the front
    span = rf - 3.5 - (fin_r0 - 5.0)
    body += [Pos(bx1 + fin_h / 2 - 0.5, F[0], zr(F[1])) * Rot(360.0 * k / fins, 0, 0) * Pos(0, fin_r0 - 5.0 + span / 2, 0) * Box(fin_h + 1.0, span, fin_t) for k in range(fins)]   # each fin starts inside the middle boss
    body += Pos(bx1 + fin_h + 2.6, F[0], zr(F[1])) * Rot(35.0, 0, 0) * Box(2.2, 2 * fin_r0 - 12.0, 7.0)      # the bimetal strip that works the valve
    fan_bolts = [polar(F, FAN[2] / 2, 90.0 * k) for k in range(4)]
    body -= [at(F, nose_d + 0.2, nut_x - 1, nose_x + 0.5)] + [at(p, M8.d + THREAD_DRAW, flx - 1, flx + flt + 1) for p in fan_bolts]
    parts["viscous coupling"] = one(body, "viscous coupling")

    # fan: a plate bolted to the coupling's flange, a ring, the blades
    fdia, nblades, _ = FAN
    r_in, r_out, rx0, rx1 = FAN_RING
    plate_x = flx + flt + TOUCH
    fan = at(F, 2 * r_out, rx0, rx1) - at(F, 2 * r_in, rx0 - 1, rx1 + 1)
    fan += at(F, 2 * r_in + 2.0, plate_x, plate_x + 4.0) - at(F, bd + 1.5, plate_x - 1, plate_x + 5.0)
    blade = fan_blade()
    xm = (rx0 + rx1) / 2
    fan += [Pos(xm, F[0], zr(F[1])) * Rot(360.0 * k / nblades, 0, 0) * blade for k in range(nblades)]
    fan -= [at(p, M8.clearance("medium"), plate_x - 1, plate_x + 5.0) for p in fan_bolts]
    parts["fan"] = one(fan, "fan")
    for k, p in enumerate(fan_bolts, 1):
        parts[f"fan bolt {k}"] = bolt_from_front("M8", 16, p, plate_x + 4.0 + TOUCH, flanged=False)
    bb = parts["fan"].bounding_box()
    print(f"fan: {2 * FAN_BLADE[-1][0]:.0f} across, {nblades} blades, {bb.min.X:.0f} to {bb.max.X:.0f} along the engine (the crank pulley ends at 383, the tensioner pulley's bolt at 393)")


# ----------------------------------------------------------------------------- heater rail
def heater_rail_parts(parts):
    """The plated steel pipe that lies along the head between the rocker cover and the inlet
    manifold: open at both ends (the heater's hoses push on), two tabs welded under it. v4: it runs
    straight but not square to the engine, its rear end further out than its front."""
    od, bore, y, zrel, xr, xf = HEATER_RAIL
    yr = HEATER_RAIL_REAR_Y
    xs, tl, reach, tt, hole = HEATER_TABS
    z = zr(zrel)
    run, side = xf - xr, yr - y
    length = math.hypot(run, side)
    turn = math.degrees(math.atan2(side, run))                     # drawn along X from the front end, then turned about the upright through it
    x0 = xf - length
    rail = cyl_x(od, x0, xf, y, z) + cyl_x(od + 2.4, x0 + 6.0, x0 + 9.5, y, z) + cyl_x(od + 2.4, xf - 9.5, xf - 6.0, y, z)      # the pipe, a bead near each end
    tab_x = [xf - (xf - x) * length / run for x in xs]
    for x in tab_x:
        tab = Box(tl, reach + 3.0, tt)
        tab = fillet(tab.edges().filter_by(Axis.Z).group_by(Axis.Y)[0], 5.0)                 # round the free end's corners
        rail += Pos(x, y - reach / 2 + 1.5, z - od / 2 + 1.5 - tt / 2) * tab
    rail -= [cyl_x(bore, x0 - 1, xf + 1, y, z)] + [cyl_z(hole, z - od / 2 - tt - 1.0, z - od / 2 + 2.0, x, y - reach + 8.0) for x in tab_x]
    rail = Pos(xf, y, 0) * Rot(0, 0, -turn) * Pos(-xf, -y, 0) * rail
    parts["heater rail"] = one(rail, "heater rail")
    bb = parts["heater rail"].bounding_box()
    print(f"heater rail: {od:.0f} mm pipe at Z = {z:.0f} ({zrel:.0f} above the crank), straight from (X {xf:.0f}, Y {y:.0f}) to (X {xr:.0f}, Y {yr:.0f}), "
          f"{turn:.2f} degrees off square; drawn X {bb.min.X:.1f} to {bb.max.X:.1f}, Y {bb.min.Y:.1f} to {bb.max.Y:.1f}")


# ----------------------------------------------------------------------------- assembly
def main(folder):
    parts = {}
    stub_top = pump_housing_parts(parts)
    pump_parts(parts)
    th_stub = thermostat_parts(parts)
    hose_parts(parts, stub_top, th_stub)
    fan_parts(parts)
    heater_rail_parts(parts)

    coarse = ("coolant pump housing", "coolant pump", "fan", "fan hub", "viscous coupling", "thermostat housing", "thermostat elbow", "thermostat housing plug O-ring")
    for name, shape in parts.items():
        if name in ("coolant pump", "thermostat elbow"):      # v4: these two came out open (not watertight) with the coarse setting
            export.save(name, shape, folder, tolerance=0.02, angular_tolerance=0.15)
        elif name in coarse:          # the big castings: their many small rounded edges would otherwise make very heavy meshes (v2's pump housing was 149 000 triangles)
            export.save(name, shape, folder, tolerance=0.03, angular_tolerance=0.25)
        else:
            export.save(name, shape, folder, tolerance=0.01)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"coolant pump housing": "#b4b8bd", "P gasket": "#7d838a", "pump housing stud": "#c9ccd1", "pump housing stud nut": "#c9a44a", "pump housing bolt": "#c9a44a",
              "coolant pump": "#a3a7ac", "coolant pump gasket": "#6fa8a0", "coolant pump rotor": "#8d9399", "coolant pump pulley": "#26282b",
              "coolant pump pulley bolt": "#c9a44a", "coolant pump bolt": "#c9a44a", "coolant pump long bolt": "#c9a44a",
              "thermostat housing": "#b9bcc0", "thermostat housing gasket": "#6fa8a0", "thermostat housing bolt": "#c9a44a", "thermostat": "#c8a24a",
              "thermostat elbow": "#aeb3b9", "thermostat elbow bolt": "#c9a44a", "thermostat housing plug": "#2a2c2f", "thermostat housing plug O-ring": "#1f2123",
              "temperature sensor": "#3f8f5a", "temperature sender": "#c8a24a", "temperature sender washer": "#c8743c",
              "bypass pipe stub": "#c9ccd1", "bypass hose": "#1f2123", "bypass hose clip": "#c9ccd1",
              "fan hub": "#b3a070", "fan pulley": "#26282b", "fan pulley bolt": "#c9a44a", "viscous coupling": "#c3c6ca", "fan": "#1b1c1e", "fan bolt": "#c9a44a",
              "heater rail": "#d3d6da"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "cooling.fsass").write_text(json.dumps({"name": "300Tdi cooling v5", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    others = [newest(s) for s in OTHERS]
    anc3 = ENGINE / "10 ancillaries" / "v5"     # v5: the ancillaries that read this version
    if anc3.is_dir() and any(anc3.glob("*.stl")) and anc3 not in others:
        others = [o for o in others if o is None or o.parent.name != "10 ancillaries"] + [anc3]
    for other in others:
        if other is None:
            continue
        label = f"{other.parent.name} {other.name}"
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
