"""300Tdi engine, section 8, version 5: the fuel system on the engine.

    python "engine_300tdi/08 fuel/v5/fuel.py"

What changed from v4: the injectors lean 20 degrees (tdi300.INJECTOR_LEAN; v4: 29.5), with section 4 v10, from the
owner's walk-round video (the four pipe nuts measured at Y -62 to -64). Everything that hangs on an injector follows
it: each pipe's union nut and the neck over the injector, the spill banjos, washers and bolts, and the spill hose
between them. The pump, the pipes' runs from the pump to their gather points, the clips, the lift pump and the feed
are as v4.

What changed from v3 to v4 (the photo check of 2026-12-10: the model drawn through the fitted cameras of photos of
rebuilt engines, with engine_300tdi/tools/photocheck.py):
    pump's lean     the injection pump is turned a further PUMP_TURN (8) degrees outward on its own shaft,
                    41 in all (v3: tdi300.INJ_PUMP_CANT, 33).
    pump's top      the governor cover stands TOP_RISE (20) mm further from the shaft: its walls are 20 mm
                    taller, and everything on it rises with it (the compensator, the throttle shaft,
                    springs, levers and screws, the full-load screw, the return union). The housing, the
                    flange, the shaft, the distributor head with its valves and the stop solenoid are as v3.
                    Its four screws are M5 x 40 (v3: 20) through the taller lugs.
                    Why both: the views of the engine in its crate and on its stand put the compensator 20
                    to 30 mm further out than v3 drew it, with the pump's gear (its shaft) where v3 has it;
                    the two views of the engine on the blue floor (58 to 71 degrees apart, so they give
                    depth) put the boost spigot and the throttle lever about 30 mm further out and 17 to 20
                    mm higher. A turn alone cannot do that: a 12 degree turn (tried first) moved the
                    compensator out 25 mm but 20 mm down, and both views then showed it too low. Turned 8
                    degrees with a top 20 mm taller, it moves about 29 mm out and 3 mm up.
    flange          drawn round the timing case's three studs as before, so its slotted holes stay on
                    them; its ears sit 3 to 6 degrees from an upright pump's pattern (30, 150, 270), inside
                    the slots' +/- 7.
    pipes           the four injector pipes, the spill hose's run down to the return union and the feed
                    pipe's end follow the turned pump. Above Z 600 every pipe and hose runs exactly as in v3
                    (section 9's breather is routed round them there): the injector pipes move only between
                    each delivery valve and its pair's gather point (Z 515), and the spill hose rejoins v3's
                    line at Z 570.
    support bracket its arm leaves the web 8 mm higher and 12 mm further forward and meets the pad 5 mm
                    higher, so it passes over its own screw heads and bolt 1's head; the web is cut round
                    the timing device's block-side cover, which the turned pump brings close to it.
Checked through the same cameras afterwards (pictures tagged s8v4b in reference/photos/checks): in the
pump-side view of the blue-floor engine the compensator's top is now about 5 mm off sideways and 12 mm low in
the picture, the throttle's cable stud 11 mm (v3: 34 and 36 mm); from above in the crate, sideways it is
within about 5 mm (v3: about 35), but the whole compensator still sits about 25 mm too far back along the
engine, as the pump does (below).
Not changed: where the pump sits along the engine (the blue floor views put its top 25 +/- 10 mm further
forward, the crate views 0 to 15 mm: left for a tape measurement of the engine), the lift pump (the views
disagree and it is mostly hidden), the compensator's own shape.

What changed from v2 to v3 (a pass over everything you see from outside, against photos of rebuilt engines: one in
a crate from above, one on a blue floor from both front corners, one in a Defender's engine bay):
    injector pipes   v2 ran them far out to the side in square loops. Now, as photographed, they run as
                     two pairs, 1 with 2 and 3 with 4. Each pipe leaves its delivery valve to the back
                     and turns up behind the pump; the two of a pair come together and climb side by
                     side on one long straight toward the head, over the lift pump. The pipe for the
                     nearer injector (2, 3) keeps that line to above its injector (pipe 2 with one
                     slight bend outward, to pass the breather's canister and stub); the other (1, 4)
                     leaves it after the clips on a second long straight. Each ends in a neck: over the
                     top and down the injector's own line into the union (bend radius 18, pipes 20;
                     v2: 12). Real pipes are all one length: these are within 5 % of each other (the
                     neck of pipe 2 stands a little higher to help). Which valve feeds which cylinder
                     is chosen so that no pipe crosses another (2 and 3 changed valves from v2); the
                     real order is not known.
    pipe clips       each is now a steel strap folded round two pipes and pinched by an M5 bolt, as in
                     the crate photo (v2: a black block): clips 1 and 2 hold pipes 1 and 2, clips 3
                     and 4 hold pipes 3 and 4, on the stretch where each pair runs side by side.
    spill return     the hoses between injectors 2, 3 and 4 hang between their banjos, and the one
                     between 1 and 2 is a higher arch (v2: three flat-topped humps): that is where
                     section 9's breather needs the room (the crankcase hose leaves the rocker cover
                     between injectors 1 and 2, the cyclone's arm between 2 and 3). The hose down to
                     the pump leaves the pump's union forward, climbs to the head's front corner and
                     comes round in front of injector 1 on wide bends.
    breather         nothing of the breather is drawn here (section 9), but the pipes and the spill
                     hose are routed clear of where its canister, stub, drain and hoses go.
The pump, its bracket and the lift pump are as v2: beside the photos their proportions, the compensator's
dome, the throttle lever and springs, the stop solenoid and the lift pump's dome read right. Their
positions are still to be checked against measurements of the engine (the crate photo suggests the pump's
head and the lift pump sit further forward than drawn).

What changed from v1 to v2 (he asked for the detail of the throttle linkage, the boost diaphragm and the
injectors; the injectors are in head v6): the pump's top is drawn part by part.
    governor cover   a hollow casting in two steps (low at the front where the throttle shaft
                     comes out, higher at the back), the compensator's bell rising out of its back
                     with the sleeve the star wheel runs on and the boss the sliding pin runs in,
                     the seat for the throttle springs, the lug for the max-speed screw, the pad
                     under the idle screw, the return union, the full-load screw and its locknut in
                     the back wall, four socket screws in lugs down its sides.
    compensator      after Bosch's sectional drawing of the VE pump's LDA, at rest: upper cover with
                     the boost connection, four cheese-head screws, the stop screw under a cap,
                     the diaphragm (with its rolling bead) between two plates and a nut on the
                     sliding pin's end, the compression spring on the star wheel (M17 x 1), the
                     nylon stroke spacer (7 mm stroke, Bosch's test sheet), the sliding pin with
                     its control cone 9 to 5 mm and 0.5 mm off centre, the guide pin that reads the
                     cone, the reverse lever on its pivot pin. Sizes he has measured or found for
                     his VE pump project are used (70 mm diaphragm, M17 x 1 star wheel, the cone);
                     the rest are estimates.
    throttle         after the genuine ERR4419 seller's photo and a photo on an engine: shaft, two
                     return springs on a round seat, the lower plate with the tab that the max-speed
                     screw stops, the cable lever with the idle screw's ear and the cable stud,
                     washer and nut, both adjusting screws with their locknuts.
    also             the timing device's end covers on flanges with two screws each, the nameplate,
                     the rubber boot on the stop solenoid.
Not drawn inside the pump: the governor (flyweights, levers, springs), the cam plate, plunger,
rollers, vane pump and the timing piston; the governor cover's inside is empty apart from the
compensator's guide pin and reverse lever.

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up. The injection pump is drawn in its own
frame (x forward from the front face of its flange, z toward its top, y toward the block) and
then leaned outward on its shaft by tdi300.INJ_PUMP_CANT plus PUMP_TURN (v4). The generator ends with
partlib's check of this folder and a check of its parts against block v13, crank train v6, valve gear
v4, head v8, timing case v7, oil system v5, cooling v4, manifolds v7 (the boost pipe) and ancillaries v3.

What is in it (the catalogue's three fuel diagrams; lines in engine_300tdi/ledger)
    injection pump   Bosch VE: three-eared flange with slotted holes on the housing's three studs,
                     pilot and shaft into the hub that timing case v7 has, housing with
                     the timing device across its underside, distributor head with four delivery
                     valves, governor cover with the throttle lever and its spring, the boost
                     compensator on top, the stop solenoid, and the steel plate on the block side
                     of the head that the support bracket bolts to. Its gasket, three nuts, the
                     harness bracket under one nut, the two banjo bolts with their copper washers.
    support bracket  ERR6835 with its three M8 x 50 bolts, drawn on the three spare holes of the
                     breather side cover (the cover has six holes and three bolts of its own, and
                     the catalogue gives this bracket three bolts in two lengths, 25 for the early
                     pressed bracket and 50 for the late cast one), two M8 x 20 screws and nuts to
                     the pump's plate.
    lift pump        ERR5057 on the block's cam side over its eccentric: flange, body, the pressed
                     top with its two pipe stubs, the arm that rides on the camshaft, the hand
                     primer; insulating block with a gasket each side; two M8 x 30 bolts.
    pipes            the four high pressure pipes with their union nuts, four pipe clips, the
                     spill return pipe (hose between four banjo eyes and on down to the pump),
                     its four banjo bolts and eight washers.
    car's pipe       only the end of the feed pipe from the fuel filter, so the inlet banjo bolt
                     has something to hold. The filter, the pipes to and from it and the return
                     to the tank belong to the car, not the engine, and are not drawn.
Not drawn: throttle potentiometer and EDC switch (EGR engines), fuel cut valve and its shear bolts
(immobiliser pumps), the cable clip, the throttle cable brackets on the pump (in the drawing but
not in the parts list), the boost pipe to the compensator (section 9).

Where the numbers come from ([C] catalogue, [P] scaled from photos, [E] estimate; the shared ones
are in tdi300.py, section 8). The catalogue gives every fixing's size and count. The pump's
proportions are off sellers' photos from four sides, scaled by its drive hub; how it leans and
how far forward it sits are from the three studs and one photo of an engine from the cam side.
The lift pump's shape is from sellers' photos and that engine photo. Estimates: every size inside
the pump's outline, where its unions are, the plate and the support bracket (no photo shows them
on the engine), the exact run of the four pipes (the photos give their character, not their
dimensions), where the clips sit, the sizes of the banjo fittings.
"""
import importlib.util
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

BLOCK = ENGINE / "01 block" / "v14"
CRANK_TRAIN = ENGINE / "02 crank and pistons" / "v6"
VALVE_GEAR = ENGINE / "03 valve gear" / "v4"
HEAD = ENGINE / "04 head" / "v10"
TIMING = ENGINE / "05 timing case" / "v7"
OIL = ENGINE / "06 oil system" / "v5"
COOLING = ENGINE / "07 cooling" / "v4"
MANIFOLDS = ENGINE / "09 manifolds" / "v7"
ANCILLARIES = ENGINE / "10 ancillaries" / "v4"

# ----------------------------- PARAMETERS (mm) -----------------------------
# injection pump, in its own frame (x forward from the flange's front face, y toward the block, z toward its top)
PUMP_GASKET_T = 0.5         # [E] gasket ERR2023
PUMP_TURN = 8.0             # [P] v4: degrees the pump is turned further outward on its shaft than tdi300.INJ_PUMP_CANT (the photo check of 2026-12-10)
TOP_RISE = 20.0             # [P] v4: the governor cover and everything on it (compensator, throttle, return union) stand this much further from the shaft:
                            #     the cover's walls are this much taller; housing, flange, shaft, distributor head and solenoid are as v3
FLANGE = (11.0, 40.0, 12.5, 7.0)   # [P+E] flange: thickness, radius of its middle, metal round each stud, half angle of each slot (degrees)
PILOT = (60.0, 7.0)         # [E] pilot in the housing's 64 mm opening: diameter, length
SEAL_BOSS = (36.0, 20.0)    # [E] boss round the shaft seal: diameter, how far forward of the flange face
SHAFT_D = 19.9              # [P] shaft where the hub sits (the hub's bore is 20); the nut's thread is drawn 13.9
NECK = (74.0, -32.0)        # [P+E] round neck behind the flange: diameter (the three nuts sit round it), where the housing proper starts
HOUSING = (-146.0, 96.0, -51.0, 53.0, 14.0)   # [P] housing: back end, width, bottom, top (the governor cover's joint), corner radius
SHIELD = (-64.0, -114.0, -22.0, 26.0, 3.0)    # [P] raised plate on the side that faces the block: x0, x1, z0, z1, height
TIMING_DEVICE = (-77.0, -60.0, 44.0, -52.0, 49.0, 3.0, 50.0)   # [P] timing device across the underside: x, z, diameter, outer end, inner end (y), cover thickness, cover diameter
HEAD_BLOCK = (-182.0, 76.0, 86.0, 12.0)       # [P] distributor head: back end, width, height, corner radius (the same as tdi300.INJ_PUMP_LENGTH)
VALVE = (19.0, 4.0, 17.0, 10.0, 6.0, 12.0)    # [P+E] delivery valve holders: half spacing (a square of four), collar, hexagon across flats, hexagon length, neck length, thread length (M12 x 1.5)
COVER = (-14.0, -144.0, 80.0, 89.0, 10.0, 5.0)   # v1's governor cover (front, back, width, top, corner radius, round): v2 keeps its footprint
# governor cover v2 [P: the genuine ERR4419 seller's photo; E: heights and walls]: a hollow casting in two steps, low at the front where
# the throttle shaft comes out, higher at the back where the boost compensator's bell rises out of it (Bosch's sectional drawing)
GOV_FRONT = (-14.0, -80.0, 84.0)            # front part: x from, x to, top
GOV_REAR = (-80.0, -144.0, 96.0)            # rear part: x from, x to, top
GOV_WALL = 4.0                              # [E]
GOV_SCREWS = ((-38.0, 45.0), (-38.0, -45.0), (-132.0, 45.0), (-132.0, -45.0))   # [P] the four cover screws, in lugs outside the side walls (the front pair behind the neck)
GOV_SCREW = ("M5", 40, 12.0, 62.0)          # [E] socket head screws: size, length; lug diameter, lug top   # v4: 40 long (v3: 20), through the cover's taller lugs
# boost compensator (LDA) [Bosch's sectional drawing for the layout; his VE pump notes for the sizes he has: 70 mm diaphragm,
# M17 x 1 star wheel, cone 9 to 5 mm over about 10 mm about 1 mm off centre (drawn 0.5: it has to pass the 10 mm bore), 7 mm stroke]
LDA_X = -118.0                              # [P] its axis (y = 0)
LDA_BELL = ((0, 94.0), (22.0, 94.0), (22.0, 100.0), (40.0, 124.0), (44.0, 124.0), (44.0, 130.0), (0, 130.0))   # [P+E] outside of the bell, (radius, z)
LDA_CHAMBER = ((0, 100.0), (18.0, 100.0), (36.0, 126.0), (36.0, 131.0), (0, 131.0))                         # [E] spring chamber inside it
LDA_SLEEVE = (8.5, 99.0, 112.0)             # [C+E] threaded sleeve the star wheel runs on (M17 x 1): radius, from, to
LDA_EARS = (46.0, 6.0, "M5", 12)            # [P] four ears for the cover screws: radius, ear radius; cheese head screws
LDA_COVER = ((36.0, 131.02), (44.0, 131.02), (44.0, 137.0), (40.0, 137.0), (16.0, 146.0), (13.0, 146.0), (13.0, 152.0), (4.05, 152.0), (4.05, 143.0),
             (14.0, 143.0), (36.0, 134.0))  # [P+E] upper cover, (radius, z): flange, dome, the boss with the stop screw's tapped hole (M8)
LDA_PORT = (141.0, 34.0, 56.0, 10.0, 5.0)   # [P+E] boost connection pointing back: z, from radius, to radius, outside, bore
LDA_DIAPHRAGM = ((3.1, 128.0), (25.8, 128.0), (29.2, 126.0), (31.6, 126.0), (34.4, 130.98), (43.0, 130.98), (43.0, 130.02), (35.0, 130.02), (32.4, 125.0),
                 (28.8, 125.0), (26.2, 127.0), (3.1, 127.0))   # [C: 70 mm working diameter] rubber, clamped between bell and cover, with its rolling bead
LDA_PLATES = (24.0, 125.48, 126.98, 128.02, 129.5)   # [E] diaphragm plates: radius; lower one from, to; upper one from, to
LDA_PIN = (5.0, 77.0, (80.0, 90.0), (4.5, 2.5), 0.5, 125.46, 134.6)   # sliding pin: shaft radius [E], bottom [E], control cone at rest (from, to), its radii [C], off centre [C+E], shoulder, top of its M6 end [E]
LDA_SPRING = (33.0, 2.8, 5)                 # [E] compression spring: outside, wire, turns (his bench: 10.7 N/mm)
LDA_STAR = (14.0, 103.02, 107.0, 12)        # [C: M17 x 1] star wheel (adjusting nut): radius, from, to, notches
LDA_SPACER = (7.5, 112.02)                  # [C: sets the 7 mm stroke] nylon stroke spacer on the sleeve: radius; bottom (its top is 7 mm under the lower plate)
LDA_STROKE = 7.0                            # [C] Bosch's test sheet for 0 460 414 098
LDA_STOP = ("M8", 16, 134.8)                # [E] stop screw (the rest stop at the top: "smoke screw"): set screw, length, where its tip is
LDA_GUIDE_PIN = (83.0, 2.5, 15.0)           # [E] guide pin across from the cone: z, radius, how far out it reaches from the pin's axis
LDA_PIN_BOSS = (11.0, 70.0)                 # [E] boss inside the cover round the pin's bore: radius, bottom
REVERSE_LEVER = (19.0, 68.0, 5.0, (30.0, 58.0))   # [E] reverse lever: pivot (x from the LDA axis, z), thickness, end of its lower arm
FULL_LOAD_SCREW = (20.0, 72.0, "M6", 27.0)  # [P+E] full-load screw through the back wall, with its locknut: y, z, size, length
# throttle [P: the ERR4419 photo and an engine photo; E: sizes]
THROTTLE = (-45.0, 6.0, 5.0, 62.0, 109.5, 121.0)   # throttle shaft: x, y, radius, bottom, top of the round part, top of its M8 end
SPRING_SEAT = (20.0, 83.0, 88.0)            # round seat on the cover for the two return springs: radius, from, to
THROTTLE_SPRINGS = ((38.0, 2.8, 4.5), (26.0, 2.0, 5))   # outer and inner return spring: outside, wire, turns
LEVER_PLATE = (104.0, 106.5, 12.0, (-54.0, -21.0), 6.0, (-57.0, -55.0, -26.0, -16.0, 86.0))   # lower plate: z from, to; hub radius; end of its arm, end radius; its tab (x0, x1, y0, y1, bottom)
THROTTLE_LEVER = (106.52, 109.5, 11.0, 42.0, 25.0, 6.0, (24.0, 200.0))   # cable lever: z from, to; hub radius; arm length, direction (degrees from x toward y), end radius; idle screw (radius, direction)
IDLE_SCREW = ("M6", 31, 86.02, 2.0)         # idle screw: size, length, its tip (on a pad on the cover), pad height
MAX_SCREW = ("M6", 22, 90.0, (-80.0, -70.2), 14.0)   # max-speed screw against the plate's tab: size, length, z, lug (x from, to), lug diameter
BALL_STUD = (3.0, 100.5, 113.5, 4.5, 6.0)   # cable stud on the lever's end: radius, bottom, top of its neck, barrel radius, barrel length
TIMING_FLANGE = (23.0, 30.0, 6.0, 6.0, "M5", 8)    # [P] the timing device's end covers: radius, ears at +/- this along x, ear radius, flange thickness; screws
NAMEPLATE = (-95.0, -55.0, 5.0, 25.0, 0.8)  # [P] riveted plate on the housing's outer side: x0, x1, z0, z1, thickness
SOLENOID_BOOT = (9.0, 6.6, 16.0, 13.0)      # [P] rubber boot on the stop solenoid's terminal: outside radius, inside radius, height, inside height
SOLENOID = (-163.0, 24.0, 9.0, 21.0, 27.0)    # [P+E] stop solenoid STC3254 on top of the head: x, hexagon across flats, hexagon length, body diameter, body length
PLATE = (-152.0, -176.0, 4.0, 112.0, -186.0, -72.0, -60.0, (-156.0, -176.0))   # [P+E] steel plate on the block side of the head: x0, x1, thickness, top, back of its foot, bottom, height of the two holes, their x
INLET = (-124.0, 34.0)      # [E] inlet union on the outer side of the housing: x, z
OUTLET = (-108.0, 71.0)     # [E] return union on the governor cover's block side: x, z
BANJO = "M12"               # [E] both unions (M12 x 1.5 is the usual VE size); the catalogue has the same bolt and washer at both
FEED_PIPE = (8.0, 30.0, 70.0)   # [E] end of the car's feed pipe: diameter, how far it drops from the union, how far it runs back

# support bracket ERR6835 (engine coordinates)
BRACKET_HOLES = (0, 1, 3)   # [E] which of the breather cover's six holes (numbered from 0 in the block's COVER_BOLTS) it bolts through: the three the cover's own bolts leave free
BRACKET_BOSS = (18.0, 28.0) # [E] its bosses: diameter, length (M8 x 50 [C]: 13 mm in the block)
BRACKET_WEB = 6.0           # [E] thickness of the web that joins them (it bridges the cover's dome)
BRACKET_ARM = (106.0, 446.0, 22.0, 20.0)  # [E] where the arm to the pump's plate leaves the web: X, Z, width, height (v3: 94, 438; v4 moves it up and
                                          #     forward so the arm still passes over its two screw heads with the pump turned further)
BRACKET_PAD = (8.0, -15.0)  # [E] the pad against the pump's plate: thickness (M8 x 20 [C] with a nut behind the plate), how far up the plate it reaches (z in the pump's frame;
                            #     v3: -20; v4 raises it 5 so the arm passes over its own screw heads with the pump turned further; the plate's lower
                            #     screw head, at -8, is just above it)
BRACKET_ROOM = 3.0          # [E] v4: the web is cut round the pump's timing device (its block-side cover, plug and screws) with this much room

# lift pump ERR5057 (engine coordinates; heights above the crank)
LIFT_FLANGE = (8.0, 11.0, 21.0, 186.0)   # [P+E] flange: thickness, metal round each bolt, radius of its middle, height of its middle
LIFT_AXIS_Y = -183.0        # [P] the upright body and top stand this far out
LIFT_NECK = 30.0            # [E] waist between the flange and the body (the bolt heads sit either side of it)
LIFT_PROFILE = ((0, 148), (9, 148), (17, 160), (22, 176), (22, 196), (33, 212), (33, 216), (37, 216), (37, 222), (35.5, 222), (35.5, 228), (33, 240),
                (26, 246), (20, 247), (20, 266), (17, 270), (0, 270))   # [P] body and top turned about the upright axis: (radius, height)
LIFT_STUBS = ((258.0, 50.0), (236.0, 60.0), 9.0)   # [P] the two pipe stubs pointing rearward: (height, how far back from the axis) of each; diameter
LIFT_ARM = (10.0, 8.0, -118.4)   # [E] arm on the camshaft's eccentric: width, thickness, where its tip is (Y)
LIFT_OPENING = (14.0, 34.0) # [E] opening for the arm in the gaskets and the insulating block: width, height

# high pressure pipes and spill return
PIPE_D = 6.0                # [C] 6 mm steel pipe
PIPE_BEND = 20.0            # [E] bend radius of the pipes (v2: 12)
NUT_ON = 10.0               # [E] how far each union nut is screwed on
# The four pipes [P for the character: the crate photo from above and the Defender photo; E for every number]. They run as two
# pairs, 1 with 2 and 3 with 4. Each pipe goes back out of its valve and turns up behind the pump; the two of a pair come together
# at the pair's gather point and climb side by side, in clips, on one long straight toward the head. The "direct" pipe of the pair
# (2, 3: the injectors nearest the pump) keeps that line all the way up to above its injector; the "long" one (1, 4) leaves it
# after the clips and takes a second straight to its own injector. Each ends in a neck: over the top and down the injector's line
# into the union.
# pair: (gather point of the direct pipe, where the long pipe lies beside it (degrees round the run: 0 = to the right of travel,
#        90 = below, 180 = to the left), length the two run side by side,
#        direct pipe: (cylinder, its delivery valve as (y, z) signs in the pump's frame, X where it turns up, straight length above
#        the injector's thread before the neck bends, a point its line is bent through on the way up or None), long pipe: the same
#        without the point)
# Section 9's cyclone breather stands between the two pairs (canister 74 across at X -7, Y -144, from Z 606 up, its outlet stub
# forward at Z 652): pipe 2 is bent through a point outboard of the stub, and the back pair stands far enough back, that every
# pipe passes the canister, its cap and the stub by 5 mm or more.
# v5: pipe 2's point moves forward to X 52 (v4: 31). Its neck now stands further in over the more upright injector, and from X 31
# its climb crossed section 9 v7's outlet stub (X 12 to 45, Z 676 to 702): from X 52 it passes the stub's front end.
PIPE_PAIRS = (((-16.0, -246.0, 515.0), 25.0, 90.0, (2, (-1, 1), -16.0, 33.0, (52.0, -179.0, 650.0)), (1, (1, 1), -12.0, 28.0)),
              ((-40.0, -244.0, 515.0), 155.0, 90.0, (3, (-1, -1), -40.0, 18.0, None), (4, (1, -1), -48.0, 18.0)))
PIPE_NECK = 18.0            # [E] bend radius of the neck over each injector
PIPE_GAP = 11.0             # [P+E] centre distance of the two pipes of a pair where the clips hold them
CLIP = (2.2, 10.0, 13.0, "M5", 10)   # [P+E] pipe clips, a steel strap folded round two pipes and pinched by a bolt: metal round each pipe, width, length of the pinched tab, its bolt
CLIP_AT = (24.0, 70.0)      # [P+E] where the two clips of each pair sit, along the side-by-side run from the gather point
SPILL = (7.5, 30.0, 24.0)   # [P+E] spill hose: diameter; where it leaves injector 1 for the pump: angle (degrees above the engine's length), length of that leg
# The hose between each two injectors [P for a hose that hangs between its banjos; E; and room for section 9's breather]:
#   "arch": it leaves both banjos upward at this angle (degrees above the engine's length), to this height up the injector line above
#           the banjos, bend radius. Between injectors 1 and 2 the crankcase breather hose leaves the rocker cover (top of the hose
#           about Z 668 there): the spill hose goes over it, its underside at Z 672.7.
#   "sag":  it leaves both banjos downward toward a low straight run: how far along the engine from each banjo the run starts, the
#           run's Y and Z, bend radius, and how far from each banjo's centre the hose stays in the eye's own plane (past the
#           washer and the bolt's head) before it turns out to the run. Between injectors 2 and 3 the cyclone breather's arm and
#           bolt sleeve run out from the rocker cover at Z 668 (undersides Z 656 and 661): the hose's top is at Z 651.3 or lower
#           under them (from X -45 to X 45).
SPILL_SPANS = (("arch", 45.0, 21.0, 15.0), ("sag", 16.0, (-81.0, 646.5), 8.0, 12.0), ("sag", 16.0, (-81.0, 646.5), 8.0, 12.0))
#   v5: the banjos sit 16 mm further in and 10 mm higher on the more upright injectors, so each sag leaves its eye downward for 12 mm
#   (past the bolt's head) before it turns out to a run at Y -81 (v4: (-88.5, 646.0), bend 12, 9 in the eye's plane)
SPILL_TAIL = (58.0, (206.0, -150.0, 625.0), (26.0, 40.0, 14.0), 16.0)   # [P+E] its run down to the pump: straight length forward from the pump's union, a point it passes on the way up to the head, bend radii (at the pump, at that point, where it comes round in front of injector 1), how far in front of injector 1's hose leg it comes round
SPILL_REJOIN_Z = 570.0      # v4: below this height the hose down to the turned pump leaves v3's line (above it, v3's route is kept exactly)
SPILL_REJOIN_BEND = 30.0    # v4: bend radius where it rejoins

THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
HF = E.z(E.HEAD_FACE_H)
M6, M8 = hardware.metric("M6"), hardware.metric("M8")
CANT_DEG = E.INJ_PUMP_CANT + PUMP_TURN
CANT = math.radians(CANT_DEG)
PX = E.INJ_PUMP_FACE_X - PUMP_GASKET_T      # front face of the pump's flange
PY, PZ = E.PUMP_AXIS[0], E.z(E.PUMP_AXIS[1])
PF = Pos(PX, PY, PZ) * Rot(CANT_DEG, 0, 0)          # the pump's frame in the engine
PT = PF * Pos(0, 0, TOP_RISE)                       # v4: the frame of the pump's top (governor cover, compensator, throttle, return union): lifted
LEAN = math.radians(E.INJECTOR_LEAN)
BJ = fittings.banjo(BANJO)
BJ6 = fittings.banjo(E.INJECTOR_BANJO[1])
if abs(HEAD_BLOCK[0] + E.INJ_PUMP_LENGTH) > 0.01:
    raise RuntimeError("the pump's length here and in tdi300.py no longer agree")


def load_block():
    """The block generator's own tables (the faces and holes on the cam side that this section bolts to)."""
    spec = importlib.util.spec_from_file_location("block_for_fuel", BLOCK / "block.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


B = load_block()


def zr(rel):
    return ZC + rel


def one(body, what):
    solids = body.solids()
    if len(solids) != 1 or not solids[0].is_valid:
        raise RuntimeError(f"'{what}' is not one valid solid ({len(solids)} solids)")
    return solids[0]


def hull(*shapes):
    return make_hull((Sketch() + list(shapes)).edges())


def lsec(sketch, x0, x1):
    """Push a sketch drawn as (y, z) along x from x0 to x1 (x0 < x1)."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=x1 - x0, dir=(1, 0, 0))


def out_y(sketch, y_near, t):
    """Push a sketch drawn as (X, Z) outward (toward -Y) from y_near by t."""
    return extrude(Plane(origin=(0, y_near, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sketch, amount=t, dir=(0, -1, 0))


def soft(body, r, axis=Axis.X, low=True, high=True):
    """Round the edge loops at a prism's two ends; the body as it was if that fails."""
    try:
        groups = body.edges().group_by(axis)
        edges = (list(groups[0]) if low else []) + (list(groups[-1]) if high else [])
        out = fillet(edges, r)
        if out.is_valid and len(out.solids()) == 1 and 0 < out.volume < body.volume:
            return out
    except Exception:           # noqa: BLE001  (a finish, not a fit)
        pass
    print(f"   (a {r} mm round was left off)")
    return body


def pump_to_engine(x, y, z):
    """A point of the pump's frame in engine coordinates."""
    return Vector(PX + x, PY + y * math.cos(CANT) - z * math.sin(CANT), PZ + y * math.sin(CANT) + z * math.cos(CANT))


def studs_in_pump_frame():
    """(y, z) of the housing's three studs in the pump's frame."""
    out = []
    for sy, sz in E.PUMP_STUDS:
        dy, dz = sy - E.PUMP_AXIS[0], sz - E.PUMP_AXIS[1]
        out.append((dy * math.cos(CANT) + dz * math.sin(CANT), -dy * math.sin(CANT) + dz * math.cos(CANT)))
    return out


def inj_point(x, y, z):
    """A point given in an injector's frame (y outward-down the clamp face, z up the injector), at engine X = x."""
    return Vector(x, E.INJECTOR_Y + y * math.cos(LEAN) - z * math.sin(LEAN), HF + y * math.sin(LEAN) + z * math.cos(LEAN))


def inj_frame(cx):
    return Pos(cx, E.INJECTOR_Y, HF) * Rot(E.INJECTOR_LEAN, 0, 0)


def up(from_tip):
    """A distance from the injector's nozzle tip, as a height up the injector line from the head face."""
    return from_tip - E.INJECTOR_OUT


def tube(points, d, radius):
    """A round bar of diameter d along the points, the corners bent to `radius`."""
    path = FilletPolyline(*[tuple(p) for p in points], radius=radius)
    return sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(d / 2), path)


def x_extent(folder, name):
    import trimesh
    lo, hi = trimesh.load(str(folder / f"{name}.stl"), force="mesh").bounds
    return float(lo[0]), float(hi[0])


# ----------------------------------------------------------------------------- injection pump
def flange_outline(holes):
    ft, fr, er, half = FLANGE
    studs = studs_in_pump_frame()
    outline = hull(Circle(fr), *[Pos(y, z) * Circle(er) for y, z in studs])
    if holes:
        for y, z in studs:
            rad, mid = math.hypot(y, z), math.degrees(math.atan2(z, y))
            outline -= hull(*[Pos(rad * math.cos(math.radians(a)), rad * math.sin(math.radians(a))) * Circle(M8.clearance("medium") / 2)
                              for a in (mid - half, mid - half / 2, mid, mid + half / 2, mid + half)])
    return outline, studs


def turned(points, what):
    """A part turned about the pump frame's z axis: points are (radius, z)."""
    return one(revolve(Plane.XZ * Polygon(*points, align=None), Axis.Z), what)


def lda_ears(r_ear, z0, z1):
    rad, er = LDA_EARS[0], LDA_EARS[1]
    return [cyl_z(2 * r_ear, z0, z1, LDA_X + rad * math.cos(math.radians(45 + 90 * k)), rad * math.sin(math.radians(45 + 90 * k))) for k in range(4)]


def governor_parts(parts, grip):
    """The governor cover: a hollow casting in two steps with the compensator's bell rising out of
    its back; the boss inside for the sliding pin, the sleeve the star wheel runs on, the seat for
    the throttle's springs, the lug for the max-speed screw, the pad under the idle screw, the
    union for the return, the boss for the full-load screw, four screw bosses down the sides. Its
    four screws, the full-load screw and its locknut."""
    hz1 = HOUSING[3] - TOP_RISE                         # the housing's top, in the lifted frame: the cover's walls reach down to it
    cw, cr = COVER[2], COVER[4]
    fx0, fx1, ftop = GOV_FRONT
    rx0, rx1, rtop = GOV_REAR
    t = GOV_WALL

    def block(x0, x1, z0, top, width, radius):
        sk = Pos((x0 + x1) / 2, 0) * RectangleRounded(abs(x0 - x1), width, radius)
        return extrude(Pos(0, 0, z0) * sk, amount=top - z0, dir=(0, 0, 1))

    cover = soft(block(fx0, fx1 - t, hz1 + TOUCH, ftop, cw, cr), 4.0, axis=Axis.Z, low=False)
    cover += soft(block(rx0, rx1, hz1 + TOUCH, rtop, cw, cr), 4.0, axis=Axis.Z, low=False)
    cover += Pos(LDA_X, 0, 0) * revolve(Plane.XZ * Polygon(*LDA_BELL, align=None), Axis.Z)               # the compensator's bell
    cover += lda_ears(LDA_EARS[1], LDA_BELL[3][1], LDA_BELL[5][1])
    tx, ty, tr = THROTTLE[:3]
    sr, s0, s1 = SPRING_SEAT
    cover += cyl_z(2 * sr, s0, s1, tx, ty)                                                                 # seat for the two return springs
    ir, ideg = THROTTLE_LEVER[6]
    ix, iy = tx + ir * math.cos(math.radians(ideg)), ty + ir * math.sin(math.radians(ideg))
    cover += cyl_z(10.0, ftop - 1, IDLE_SCREW[2] - TOUCH, ix, iy)                                         # pad under the idle screw
    msize, _, mz, (lx0, lx1), ld = MAX_SCREW
    my = (LEVER_PLATE[5][2] + LEVER_PLATE[5][3]) / 2
    cover += cyl_x(ld, lx0 - 2, lx1, my, mz)                                                              # lug for the max-speed screw
    ox, oz = OUTLET
    cover += cyl_y(BJ.eye_od + 2, cw / 2 - 2, cw / 2 + 4, ox, oz)                                         # return union's boss
    fy, fz, fsize, flen = FULL_LOAD_SCREW
    cover += cyl_x(12.0, rx1 - 3, rx1 + 1, fy, fz)                                                        # boss for the full-load screw
    # hollow it
    cover -= block(NECK[1] - 2, fx1 - 6, hz1 - 1, ftop - t, cw - 2 * t, cr - t) + block(rx0 - t, rx1 + t, hz1 - 1, rtop - t, cw - 2 * t, cr - t)   # solid over the neck
    cover -= Pos(LDA_X, 0, 0) * revolve(Plane.XZ * Polygon(*LDA_CHAMBER, align=None), Axis.Z)
    # inside
    pr, pb = LDA_PIN_BOSS
    cover += cyl_z(2 * pr, pb, rtop - t + 1, LDA_X, 0)                                                     # boss round the sliding pin
    lr, l0, l1 = LDA_SLEEVE
    cover += cyl_z(2 * lr, l0, l1, LDA_X, 0)                                                              # sleeve for the star wheel (M17 x 1, drawn plain)
    sd, sl, bd, btop = GOV_SCREW
    for gx, gy in GOV_SCREWS:
        cover += cyl_z(bd, hz1 + TOUCH, btop, gx, gy)
    # holes
    gz, gr, gout = LDA_GUIDE_PIN
    cover -= [cyl_z(2 * LDA_PIN[0] + 0.1, pb - 2, LDA_CHAMBER[3][1], LDA_X, 0),                          # the sliding pin's bore
              cyl_x(2 * gr + 0.1, LDA_X + 2, LDA_X + pr + 1, 0, gz),                                       # the guide pin's
              cyl_y(3.0, 15.0, 30.0, LDA_X, 108.0),                                                       # vent under the diaphragm
              cyl_z(2 * tr + 0.1, THROTTLE[3] - 1, s1 + 1, tx, ty),                                       # throttle shaft
              cyl_x(hardware.metric(msize).d + THREAD_DRAW, fx1 - 6, lx1 + 1, my, mz),                    # max-speed screw
              cyl_x(hardware.metric(fsize).d + THREAD_DRAW, rx1 - 4, rx1 + 6, fy, fz),                    # full-load screw
              cyl_y(BJ.d + THREAD_DRAW, cw / 2 + 4 - grip - 1.5, cw / 2 + 5, ox, oz)]                     # return union
    rad = LDA_EARS[0]
    cover -= [cyl_z(hardware.metric(LDA_EARS[2]).d + THREAD_DRAW, LDA_BELL[3][1] - 1, LDA_BELL[5][1] + 1,
                    LDA_X + rad * math.cos(math.radians(45 + 90 * k)), rad * math.sin(math.radians(45 + 90 * k))) for k in range(4)]
    cover -= [cyl_z(hardware.metric(sd).clearance("medium"), hz1 - 1, btop + 1, gx, gy) for gx, gy in GOV_SCREWS]
    px, pz, _, _ = REVERSE_LEVER
    cover -= [cyl_y(4.1, s * (cw / 2 - t - 1), s * (cw / 2 - 1.5), LDA_X + px, pz) for s in (-1, 1)]  # the reverse lever's pivot pin, in the side walls
    parts["pump governor cover"] = PT * one(cover, "pump governor cover")

    screw = fasteners.socket_head_screw(sd, sl)
    for k, (gx, gy) in enumerate(GOV_SCREWS, 1):
        parts[f"pump governor cover screw {k}"] = PT * Pos(gx, gy, btop + TOUCH) * screw
    fl = fasteners.set_screw(fsize, flen)                                                                  # top at Z = 0: turned so its tip points forward
    tip = rx1 + 12.0
    parts["pump full load screw"] = PT * Pos(tip - flen, fy, fz) * Rot(0, -90, 0) * fl
    parts["pump full load screw nut"] = PT * Pos(rx1 - 3 - TOUCH, fy, fz) * Rot(0, -90, 0) * fasteners.hex_nut(fsize)


def compensator_parts(parts):
    """The boost compensator (LDA) on the bell: upper cover with the boost connection and the stop
    screw under a cap, four cover screws, the diaphragm between two plates on the sliding pin's
    end with its nut, the compression spring on the star wheel, the nylon stroke spacer, the
    sliding pin with its control cone (off centre), the guide pin that reads the cone, the
    reverse lever on its pivot pin. Drawn at rest (no boost)."""
    f = PT * Pos(LDA_X, 0, 0)
    cover = turned(LDA_COVER, "compensator cover")
    rad = LDA_EARS[0]
    for k in range(4):
        a = math.radians(45 + 90 * k)
        cover += cyl_z(2 * LDA_EARS[1], LDA_COVER[0][1], LDA_COVER[2][1], rad * math.cos(a), rad * math.sin(a))
    pz, p0, p1, pod, pbore = LDA_PORT
    cover += cyl_x(pod, -p1, -p0, 0, pz) + cyl_x(pod + 2.0, -p1 + 2.0, -p1 + 4.0, 0, pz)                 # boost connection, its barb
    cover -= cyl_x(pbore, -p1 - 1, -25.0, 0, pz)
    cover -= [cyl_z(hardware.metric(LDA_EARS[2]).clearance("medium"), LDA_COVER[0][1] - 1, LDA_COVER[2][1] + 1, rad * math.cos(math.radians(45 + 90 * k)),
                    rad * math.sin(math.radians(45 + 90 * k))) for k in range(4)]
    parts["pump compensator cover"] = f * one(cover, "compensator cover")
    screw = fasteners.cheese_head_screw(LDA_EARS[2], LDA_EARS[3])
    for k in range(4):
        a = math.radians(45 + 90 * k)
        parts[f"pump compensator screw {k + 1}"] = f * Pos(rad * math.cos(a), rad * math.sin(a), LDA_COVER[2][1] + TOUCH) * screw
    boss_top = LDA_COVER[6][1]
    parts["pump compensator cap"] = f * one(soft(cyl_z(2 * LDA_COVER[5][0], boss_top + TOUCH, boss_top + 4.0), 0.8, axis=Axis.Z, low=False), "compensator cap")
    ssize, slen, stip = LDA_STOP
    parts["pump compensator stop screw"] = f * Pos(0, 0, stip + slen) * fasteners.set_screw(ssize, slen)

    parts["pump compensator diaphragm"] = f * turned(LDA_DIAPHRAGM, "diaphragm")
    pr, l0, l1, u0, u1 = LDA_PLATES
    shaft_r, bottom, (c0, c1), (cr0, cr1), off, shoulder, stud_top = LDA_PIN
    stud = hardware.metric("M6")
    parts["pump compensator lower plate"] = f * (cyl_z(2 * pr, l0, l1) - cyl_z(stud.d + 0.2, l0 - 1, l1 + 1))
    parts["pump compensator upper plate"] = f * (cyl_z(2 * pr, u0, u1) - cyl_z(stud.d + 0.2, u0 - 1, u1 + 1))
    parts["pump compensator nut"] = f * Pos(0, 0, u1 + TOUCH) * fasteners.hex_nut("M6")
    sod, swire, sturns = LDA_SPRING
    star_r, st0, st1, notches = LDA_STAR
    parts["pump compensator spring"] = f * Pos(0, 0, st1 + TOUCH) * features.coil_spring(sod, swire, shoulder - st1 - TOUCH, sturns)
    star = cyl_z(2 * star_r, st0, st1)
    for k in range(notches):
        a = 360.0 * k / notches
        star -= Rot(0, 0, a) * Pos(star_r, 0, (st0 + st1) / 2) * Box(3.0, 2.4, st1 - st0 + 2)
    star -= cyl_z(2 * LDA_SLEEVE[0] + 0.1, st0 - 1, st1 + 1)
    parts["pump compensator star wheel"] = f * one(star, "star wheel")
    spr, sp0 = LDA_SPACER
    sp1 = l0 - LDA_STROKE - TOUCH
    if sp1 - sp0 < 2:
        raise RuntimeError("the stroke spacer has come out too thin")
    parts["pump compensator spacer"] = f * (cyl_z(2 * spr, sp0, sp1) - cyl_z(2 * shaft_r + 0.3, sp0 - 1, sp1 + 1))

    pin = cyl_z(2 * shaft_r, c1 + 2.0, shoulder) + Pos(0, 0, c1 - 0.5) * Cone(cr1 - 0.1, shaft_r, 2.5, align=(Align.CENTER, Align.CENTER, Align.MIN))
    pin += Pos(off, 0, 0) * (cyl_z(2 * cr0, bottom, c0) + Pos(0, 0, c0) * Cone(cr0, cr1, c1 - c0, align=(Align.CENTER, Align.CENTER, Align.MIN)))
    pin += cyl_z(stud.d, shoulder - 0.02, stud_top)
    parts["pump compensator pin"] = f * one(pin, "sliding pin")
    gz, gr, gout = LDA_GUIDE_PIN
    tip_r, tip_l = 1.0, 1.5                                                          # the guide pin's end is pointed, so it reads the cone at its own height
    touch_at = off + cr0 - (cr0 - cr1) * (gz - tip_r - c0) / (c1 - c0)               # the cone's surface at the bottom of that point
    guide = cyl_x(2 * gr, touch_at + tip_l - 0.01, gout, 0, gz)
    guide += Pos(touch_at + TOUCH, 0, gz) * Rot(0, 90, 0) * Cone(tip_r, gr, tip_l, align=(Align.CENTER, Align.CENTER, Align.MIN))
    parts["pump compensator guide pin"] = f * one(guide, "guide pin")
    px, pz, pt, (ax, az) = REVERSE_LEVER
    sk = Pos(px, pz) * Circle(5.5) + Pos((gout + TOUCH + px + 2.0) / 2, (pz - 2 + gz + 3) / 2) * Rectangle(px + 2.0 - gout - TOUCH, gz + 3 - pz + 2)
    sk += hull(Pos(px, pz) * Circle(4.0), Pos(ax, az) * Circle(3.0))
    sk -= Pos(px, pz) * Circle(2.05)
    parts["pump compensator reverse lever"] = f * one(out_y(sk, pt / 2, pt), "reverse lever")
    cw = COVER[2]
    parts["pump compensator lever pin"] = f * cyl_y(4.0, -(cw / 2 - GOV_WALL / 2), cw / 2 - GOV_WALL / 2, px, pz)
    print(f"boost compensator: diaphragm plane z {LDA_DIAPHRAGM[5][1]:.1f}, stroke {LDA_STROKE:.1f} to the spacer; the guide pin meets the cone {touch_at:.2f} "
          f"from the pin's axis at rest and {off + cr1 + (cr0 - cr1) * max(0.0, 1 - (gz - c0 + LDA_STROKE) / (c1 - c0)):.2f} at full boost")


def throttle_parts(parts):
    """Throttle shaft, two return springs on their seat, the lower plate with the tab the max-speed
    screw stops, the cable lever with the idle screw's ear, the cable stud, washer and nut, both
    adjusting screws with their locknuts."""
    tx, ty, tr, tb, ttop, tend = THROTTLE
    shaft = cyl_z(2 * tr, tb, ttop, tx, ty) + cyl_z(hardware.metric("M8").d, ttop - 0.02, tend, tx, ty)
    parts["pump throttle shaft"] = PT * one(shaft, "throttle shaft")
    s1 = SPRING_SEAT[2]
    z0, z1, hub, (ex, ey), er, (bx0, bx1, by0, by1, bz) = LEVER_PLATE
    for name, (od, wire, turns) in zip(("pump throttle spring", "pump throttle inner spring"), THROTTLE_SPRINGS):
        parts[name] = PT * Pos(tx, ty, s1 + TOUCH) * features.coil_spring(od, wire, z0 - s1 - 2 * TOUCH, turns)
    plate = extrude(Pos(0, 0, z0) * hull(Pos(tx, ty) * Circle(hub), Pos(ex, ey) * Circle(er)), amount=z1 - z0, dir=(0, 0, 1))
    plate += box(bx0, bx1, by0, by1, bz, z1)                                         # the tab, bent down
    plate -= cyl_z(2 * tr + 0.1, z0 - 1, z1 + 1, tx, ty)
    parts["pump throttle lever plate"] = PT * one(plate, "lever plate")
    l0, l1, lhub, llen, ldeg, lend, (ir, ideg) = THROTTLE_LEVER
    ax, ay = tx + llen * math.cos(math.radians(ldeg)), ty + llen * math.sin(math.radians(ldeg))
    ix, iy = tx + ir * math.cos(math.radians(ideg)), ty + ir * math.sin(math.radians(ideg))
    outline = hull(Pos(tx, ty) * Circle(lhub), Pos(ax, ay) * Circle(lend)) + hull(Pos(tx, ty) * Circle(lhub - 2), Pos(ix, iy) * Circle(6.0))
    lever = extrude(Pos(0, 0, l0) * outline, amount=l1 - l0, dir=(0, 0, 1))
    lever -= [cyl_z(2 * tr + 0.1, l0 - 1, l1 + 1, tx, ty), cyl_z(6.1, l0 - 1, l1 + 1, ix, iy), cyl_z(6.2, l0 - 1, l1 + 1, ax, ay)]
    parts["pump throttle lever"] = PT * one(lever, "throttle lever")
    washer = fasteners.plain_washer("M8")
    wt = washer.bounding_box().max.Z
    parts["pump throttle washer"] = PT * Pos(tx, ty, l1 + TOUCH) * washer
    parts["pump throttle nut"] = PT * Pos(tx, ty, l1 + wt + 2 * TOUCH) * fasteners.hex_nut("M8")
    br, bb, bn, bbr, bbl = BALL_STUD
    stud = cyl_z(2 * br, bb, bn) + cyl_z(10.0, l1 + TOUCH, l1 + 2.0)
    stud += soft(cyl_z(2 * bbr, bn - 0.02, bn + bbl), 1.0, axis=Axis.Z)
    parts["pump throttle cable stud"] = PT * Pos(ax, ay, 0) * one(stud, "cable stud")
    nut6 = fasteners.hex_nut("M6")
    n6 = nut6.bounding_box().max.Z
    parts["pump throttle cable stud nut"] = PT * Pos(ax, ay, l0 - n6 - TOUCH) * nut6
    isize, ilen, itip, _ = IDLE_SCREW
    parts["pump idle screw"] = PT * Pos(ix, iy, itip + ilen) * fasteners.set_screw(isize, ilen)
    parts["pump idle screw nut"] = PT * Pos(ix, iy, l1 + TOUCH) * nut6
    msize, mlen, mz, (lx0, lx1), _ = MAX_SCREW
    my = (by0 + by1) / 2
    mtip = bx0 - TOUCH
    parts["pump max speed screw"] = PT * Pos(mtip - mlen, my, mz) * Rot(0, -90, 0) * fasteners.set_screw(msize, mlen)
    parts["pump max speed screw nut"] = PT * Pos(lx1 + TOUCH, my, mz) * Rot(0, 90, 0) * fasteners.hex_nut(msize)
    if lx1 + TOUCH + n6 > mtip - 1.0:
        raise RuntimeError("the max-speed screw's locknut runs into the plate's tab")


def timing_cover_parts(parts):
    """The timing device's two end covers on their flanges, two screws each; the plug in the inner one."""
    tx, tz, td, ty0, ty1, tct, tcd = TIMING_DEVICE
    fl_r, fl_ear, fl_er, fl_t, fsize, flen = TIMING_FLANGE
    oval = hull(Pos(tx, tz) * Circle(fl_r), Pos(tx - fl_ear, tz) * Circle(fl_er), Pos(tx + fl_ear, tz) * Circle(fl_er))
    oval -= [Pos(tx + s * fl_ear, tz) * Circle(hardware.metric(fsize).clearance("medium") / 2) for s in (-1, 1)]
    outer = out_y(oval, ty0 - TOUCH, tct - TOUCH)
    inner = out_y(oval, ty1 + tct, tct - TOUCH)
    inner += Pos(tx, ty1 + tct - 0.3, tz) * Rot(-90, 0, 0) * fittings.hex_prism(17.0, 6.0)                   # the plug in the inner cover
    parts["pump timing cover outer"] = PF * one(soft(outer, 0.8, axis=Axis.Y, high=False), "timing cover")
    parts["pump timing cover inner"] = PF * one(inner, "timing cover")
    screw = fasteners.socket_head_screw(fsize, flen)
    for k, s in enumerate((-1, 1), 1):
        parts[f"pump timing cover screw {k}"] = PF * Pos(tx + s * fl_ear, ty0 - tct - TOUCH, tz) * Rot(90, 0, 0) * screw          # head outward, -y
        parts[f"pump timing cover screw {k + 2}"] = PF * Pos(tx + s * fl_ear, ty1 + tct + TOUCH, tz) * Rot(-90, 0, 0) * screw     # head toward the block


def pump_parts(parts):
    ft = FLANGE[0]
    hx1, hw, hz0, hz1, hr = HOUSING
    outline, studs = flange_outline(True)
    angles = sorted(round(math.degrees(math.atan2(z, y)) % 360) for y, z in studs)
    print(f"injection pump: leans {CANT_DEG:.0f} degrees outward; its three ears are then at {angles} degrees in its own frame "
          f"(30, 150 and 270 for a pump standing upright)")

    # ---- body: flange, pilot, shaft, neck, housing, timing device, distributor head --------------
    hub_back, hub_front = (v - PX for v in x_extent(TIMING, "injection pump hub"))
    nut_front = x_extent(TIMING, "pump hub nut")[1] - PX
    body = soft(lsec(outline, -ft, 0), 1.5, high=False)
    body += cyl_x(PILOT[0], -1, PILOT[1]) + cyl_x(SEAL_BOSS[0], PILOT[1] - 1, SEAL_BOSS[1]) + cyl_x(SHAFT_D, SEAL_BOSS[1] - 1, hub_front)
    body += cyl_x(13.9, hub_front - 1, nut_front + 1.5)
    body += cyl_x(NECK[0], NECK[1] - 1, -ft + 1)
    body += soft(lsec(Pos(0, (hz0 + hz1) / 2) * RectangleRounded(hw, hz1 - hz0, hr), hx1, NECK[1]), 4.0)
    sx0, sx1, sz0, sz1, sh = SHIELD
    shield = extrude(Plane(origin=(0, hw / 2 - 1, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * (Pos((sx0 + sx1) / 2, (sz0 + sz1) / 2) * RectangleRounded(sx0 - sx1, sz1 - sz0, 10)),
                     amount=sh + 1, dir=(0, 1, 0))
    body += soft(shield, 1.5, axis=Axis.Y, low=False)
    tx, tz, td, ty0, ty1, tct, tcd = TIMING_DEVICE
    body += cyl_y(td, ty0, ty1, tx, tz)
    fl_r, fl_ear, fl_er, fl_t, _, _ = TIMING_FLANGE
    oval = hull(Pos(tx, tz) * Circle(fl_r), Pos(tx - fl_ear, tz) * Circle(fl_er), Pos(tx + fl_ear, tz) * Circle(fl_er))
    body += out_y(oval, ty0 + fl_t, fl_t) + out_y(oval, ty1, fl_t)                                         # a flange at each end for its cover
    for y0, y1 in ((ty0 - 1, ty0 + 5.5), (ty1 - 5.5, ty1 + 1)):
        body -= [cyl_y(hardware.metric(TIMING_FLANGE[4]).d + THREAD_DRAW, y0, y1, tx + s * fl_ear, tz) for s in (-1, 1)]
    for gx, gy in GOV_SCREWS:                                                                              # tapped holes for the governor cover's screws
        body -= cyl_z(hardware.metric(GOV_SCREW[0]).d + THREAD_DRAW, hz1 - 12, hz1 + 1, gx, gy)
    kx1, kw, kh, kr = HEAD_BLOCK
    body += soft(lsec(RectangleRounded(kw, kh, kr), kx1, hx1 + 1), 3.0, high=False)
    body += Pos(kx1 + 0.3, 0, 0) * Rot(0, -90, 0) * fittings.hex_prism(14.0, 6.5)                           # plug in the middle of the head
    ix, iz = INLET
    body += cyl_y(BJ.eye_od + 2, -hw / 2 - 4, -hw / 2 + 2, ix, iz)                                         # inlet boss
    sox = SOLENOID[0]
    body += cyl_z(SOLENOID[1] + 4, kh / 2 - 1, kh / 2 + 2, sox, 0)                                          # seat for the stop solenoid
    grip = BJ.bolt_length() - BJ.stack()
    body -= cyl_y(BJ.d + THREAD_DRAW, -hw / 2 - 5, -hw / 2 - 4 + grip + 1.5, ix, iz)
    parts["injection pump"] = PF * one(body, "injection pump")

    # ---- governor cover with the compensator's bell, the compensator, the throttle -----------------
    governor_parts(parts, grip)
    compensator_parts(parts)
    throttle_parts(parts)
    timing_cover_parts(parts)
    nx0, nx1, nz0, nz1, nt = NAMEPLATE
    plate_n = box(nx0, nx1, -hw / 2 - nt, -hw / 2 - TOUCH, nz0, nz1)
    plate_n += [cyl_y(3.0, -hw / 2 - nt - 0.6, -hw / 2 - nt + 0.1, x, (nz0 + nz1) / 2) for x in (nx0 + 3.5, nx1 - 3.5)]   # its two rivets
    parts["pump nameplate"] = PF * one(plate_n, "nameplate")

    # ---- delivery valves, stop solenoid, the plate on the block side ----------------------------
    vs, vcollar, vaf, vhex, vneck, vthread = VALVE
    holder = Rot(0, -90, 0) * (cyl_z(vaf - 1.5, TOUCH, vcollar) + Pos(0, 0, vcollar - 0.2) * fittings.hex_prism(vaf, vhex + 0.2)
                                + cyl_z(14.0, vcollar + vhex - 0.5, vcollar + vhex + vneck) + cyl_z(BJ.d, vcollar + vhex + vneck - 0.5, vcollar + vhex + vneck + vthread))
    valve_end = kx1 - (vcollar + vhex + vneck + vthread)                # where each valve's thread ends, x in the pump's frame
    n = 0
    for sy in (1, -1):
        for sz in (1, -1):
            n += 1
            parts[f"pump delivery valve {n}"] = PF * Pos(kx1, sy * vs, sz * vs) * one(holder, "delivery valve")
    _, saf, shex, sd, sl = SOLENOID
    zs = kh / 2 + 2 + TOUCH
    sol = Pos(0, 0, zs) * fittings.hex_prism(saf, shex) + cyl_z(sd, zs + shex - 0.5, zs + shex + sl) + cyl_z(13.0, zs + shex + sl - 0.5, zs + shex + sl + 4)
    sol += cyl_z(4.0, zs + shex + sl + 3.5, zs + shex + sl + 11) + Pos(0, 0, zs + shex + sl + 5.5) * fittings.hex_prism(7.0, 3.0)
    parts["pump stop solenoid"] = PF * Pos(sox, 0, 0) * one(sol, "stop solenoid")
    bo, bi, bh, bih = SOLENOID_BOOT
    zb0 = zs + shex + sl + TOUCH                                         # on the body's top face
    boot = cyl_z(2 * bo, zb0, zb0 + bh) - cyl_z(2 * bi, zb0 - 1, zb0 + bih)
    boot += cyl_x(5.0, -bo - 14.0, -bo + 1.5, 0, zb0 + bih - 2.5)                   # the wire, out toward the back
    parts["pump stop solenoid boot"] = PF * Pos(sox, 0, 0) * one(boot, "solenoid boot")

    px0, px1, pt, ptop, pfoot, pbot, phz, phx = PLATE
    y0 = kw / 2 + TOUCH
    plate = box(px1, px0, y0, y0 + pt, -kh / 2 - 4, ptop) + box(pfoot, hx1 - 1, y0, y0 + pt, pbot, -kh / 2 - 2)
    plate -= cyl_y(10.0, y0 - 1, y0 + pt + 1, (px0 + px1) / 2, ptop - 10)
    plate -= [cyl_y(M8.clearance("medium"), y0 - 1, y0 + pt + 1, x, phz) for x in phx]
    for z in (-8.0, 22.0):
        plate += Pos((px0 + px1) / 2, y0 + pt - 0.2, z) * Rot(-90, 0, 0) * fittings.hex_prism(10.0, 4.2)        # the two screws that hold it to the head
    parts["pump rear plate"] = PF * one(plate, "pump rear plate")

    # ---- gasket, nuts, harness bracket -----------------------------------------------------------
    plain, _ = flange_outline(False)
    gasket = plain - Circle(PILOT[0] / 2 + 1.0)
    for y, z in studs:
        gasket -= Pos(y, z) * Circle(M8.clearance("coarse") / 2)
    parts["injection pump gasket"] = PF * one(lsec(gasket, TOUCH, PUMP_GASKET_T - TOUCH), "pump gasket")
    nut = Rot(0, -90, 0) * fasteners.hex_nut("M8")
    by, bz = studs[1]                                                    # the outer stud carries the harness bracket
    rad = math.hypot(by, bz)
    far = (by + 26 * by / rad, bz + 26 * bz / rad)
    hb = hull(Pos(by, bz) * Circle(9), Pos(*far) * Circle(7)) - Pos(by, bz) * Circle(M8.clearance("medium") / 2) - Pos(*far) * Circle(3.2)
    parts["harness bracket"] = PF * one(lsec(hb, -ft - 2.0, -ft - TOUCH), "harness bracket")
    for k, (y, z) in enumerate(studs, 1):
        parts[f"injection pump nut {k}"] = PF * Pos(-ft - (2.0 if k == 2 else 0.0) - TOUCH, y, z) * nut
    stud_end = E.INJ_PUMP_FACE_X - 30.0 - PX
    print(f"   flange face at X = {PX:.1f}; the studs end {stud_end - NECK[1]:.1f} mm short of the housing proper; shaft through the hub (X {PX + hub_back:.1f} to {PX + hub_front:.1f}), "
          f"nut to {PX + nut_front:.1f}")

    # ---- the two unions: banjo bolt, washers ------------------------------------------------------
    washer = fittings.seal_washer(BANJO)
    wt, ew = BJ.washer_t, BJ.eye_w
    face = -hw / 2 - 4                                                   # inlet, on the outer side: the stack goes toward -y
    parts["pump banjo washer 1"] = PF * Pos(ix, face - TOUCH, iz) * Rot(90, 0, 0) * washer
    parts["pump banjo washer 2"] = PF * Pos(ix, face - wt - ew - 3 * TOUCH, iz) * Rot(90, 0, 0) * washer
    parts["pump inlet banjo bolt"] = PF * Pos(ix, face - 2 * wt - ew - 5 * TOUCH, iz) * Rot(90, 0, 0) * fittings.banjo_bolt(BANJO)
    eye_y = face - wt - ew / 2 - 2 * TOUCH
    fd, fdrop, fback = FEED_PIPE
    feed = Pos(ix, eye_y, iz) * Rot(90, 0, 0) * fittings.banjo_eye(BANJO)
    feed += tube([(ix, eye_y, iz - BJ.eye_od / 2 + 1.5), (ix, eye_y, iz - fdrop), (ix - fback, eye_y, iz - fdrop)], fd, PIPE_BEND)
    feed -= cyl_y(BJ.d + 0.3, eye_y - ew, eye_y + ew, ix, iz)
    parts["fuel feed pipe end"] = PF * one(feed, "fuel feed pipe end")
    cw = COVER[2]
    ox, oz = OUTLET
    face = cw / 2 + 4                                                    # return, on the cover's block side: the stack goes toward +y
    parts["pump banjo washer 3"] = PT * Pos(ox, face + TOUCH, oz) * Rot(-90, 0, 0) * washer          # v4: on the lifted cover
    parts["pump banjo washer 4"] = PT * Pos(ox, face + wt + ew + 3 * TOUCH, oz) * Rot(-90, 0, 0) * washer
    parts["pump return banjo bolt"] = PT * Pos(ox, face + 2 * wt + ew + 5 * TOUCH, oz) * Rot(-90, 0, 0) * fittings.banjo_bolt(BANJO)
    old = math.radians(E.INJ_PUMP_CANT)

    def at_v3(x, y, z):
        return Vector(PX + x, PY + y * math.cos(old) - z * math.sin(old), PZ + y * math.sin(old) + z * math.cos(old))
    port_z, _, port_r1 = LDA_PORT[0], LDA_PORT[1], LDA_PORT[2]
    for what, (x, y, z) in (("compensator's top (cap)", (LDA_X, 0.0, max(z for _, z in LDA_COVER))),
                            ("boost spigot's end (it points back)", (LDA_X - port_r1, 0.0, port_z)),
                            ("throttle lever's cable stud", (THROTTLE[0] + THROTTLE_LEVER[3] * math.cos(math.radians(THROTTLE_LEVER[4])),
                                                             THROTTLE[1] + THROTTLE_LEVER[3] * math.sin(math.radians(THROTTLE_LEVER[4])), BALL_STUD[2]))):
        a, b = at_v3(x, y, z), pump_to_engine(x, y, z + TOP_RISE)
        print(f"   {what}: X {b.X:.1f}, Y {b.Y:.1f}, Z {b.Z:.1f} (v3: Y {a.Y:.1f}, Z {a.Z:.1f}; moved Y {b.Y - a.Y:+.1f}, Z {b.Z - a.Z:+.1f})")
    lda = pump_to_engine(LDA_X - LDA_PORT[2], 0.0, LDA_PORT[0] + TOP_RISE)
    print(f"   section 9's boost hose: the spigot's end is at X {lda.X:.1f}, Y {lda.Y:.1f}, Z {lda.Z:.1f}, pointing straight back (-X); "
          f"outside {LDA_PORT[3]:.0f}, barb at {LDA_PORT[2] - 4:.0f} to {LDA_PORT[2] - 2:.0f} from the compensator's axis")
    return valve_end, (ox, face + wt + ew / 2 + 2 * TOUCH, oz + TOP_RISE)


# ----------------------------------------------------------------------------- support bracket
def bracket_parts(parts):
    wx, wz = B.WINDOW_XS[0], zr(B.WINDOW_Z)
    y_face = B.FACE_Y - B.BREATHER_GASKET_T - B.BREATHER_PLATE_T          # outer face of the breather cover's flange
    if set(BRACKET_HOLES) & set(B.BREATHER_BOLTS):
        raise RuntimeError("the support bracket is on a hole that the breather cover's own bolt is in")
    holes = [(wx + B.COVER_BOLTS[k][0], wz + B.COVER_BOLTS[k][1]) for k in BRACKET_HOLES]
    bd, bl = BRACKET_BOSS
    y_out = y_face - bl
    ax, az, aw, ah = BRACKET_ARM
    web = out_y(hull(Pos(ax, az) * Circle(aw / 2 + 2), *[Pos(x, z) * Circle(bd / 2 + 1) for x, z in holes]), y_out + BRACKET_WEB, BRACKET_WEB)
    body = web
    for x, z in holes:
        body += cyl_y(bd, y_out, y_face - TOUCH, x, z)
    px0, px1, pt, ptop, pfoot, pbot, phz, phx = PLATE
    kw = HEAD_BLOCK[1]
    y0 = kw / 2 + pt + 2 * TOUCH                                          # the pad lies on the plate's block side
    padt, padtop = BRACKET_PAD
    pad = PF * box(pfoot, HOUSING[0] - 2, y0, y0 + padt, pbot, padtop)
    body += pad
    a = Plane(origin=(ax, y_out + 1.0, az), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Rectangle(aw, ah)      # the arm leaves the web beside the rear bolt's head, not over it
    arm_h = 20.0                                                         # it meets the pad above the two screw heads
    b = PF * (Plane(origin=((pfoot + HOUSING[0] - 2) / 2, y0 + padt - 1.0, padtop - 1.5 - arm_h / 2), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
              * Rectangle(HOUSING[0] - 2 - pfoot, arm_h))
    if padtop - 1.5 - arm_h < phz + M8.hex_ac / 2 + 1.0:
        raise RuntimeError("the bracket's arm comes down onto the heads of the two screws")
    body += loft([a, b])
    body -= [cyl_y(M8.clearance("medium"), y_out - 1, y_face + 1, x, z) for x, z in holes]
    body -= [PF * cyl_y(M8.clearance("medium"), y0 - 1, y0 + padt + 1, x, phz) for x in phx]
    # v4: turned further outward, the pump's underside comes inboard; its timing device's block-side cover, the plug in it and its
    # two screw heads would reach the web beside the front bolts, so the web is cut round them
    tx, tz, td, ty0, ty1, tct, tcd = TIMING_DEVICE
    fl_r, fl_ear, fl_er, fl_t, _, _ = TIMING_FLANGE
    room = BRACKET_ROOM
    notch = hull(Pos(tx, tz) * Circle(max(fl_r, tcd / 2) + room), *[Pos(tx + s * fl_ear, tz) * Circle(fl_er + room) for s in (-1, 1)])
    body -= PF * out_y(notch, ty1 + tct + 12.0, tct + 15.0)
    parts["pump bracket"] = one(body, "pump bracket")
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt("M8", 50, threaded=False)                              # head outward
    reach = 50 - bl - B.BREATHER_PLATE_T - B.BREATHER_GASKET_T
    for k, (x, z) in enumerate(holes, 1):
        parts[f"pump bracket bolt {k}"] = Pos(x, y_out - TOUCH, z) * bolt
    screw = Rot(-90, 0, 0) * fasteners.hex_bolt("M8", 20, threaded=False)                                   # head toward the block
    nut = Rot(90, 0, 0) * fasteners.hex_nut("M8")
    for k, x in enumerate(phx, 1):
        parts[f"pump bracket screw {k}"] = PF * Pos(x, y0 + padt + TOUCH, phz) * screw
        parts[f"pump bracket nut {k}"] = PF * Pos(x, kw / 2 - TOUCH, phz) * nut
    print(f"support bracket: on holes {BRACKET_HOLES} of the breather cover, its bolts {reach:.1f} mm into the block (holes {B.SIDE_BOLT_DEPTH:.0f} deep)")


# ----------------------------------------------------------------------------- lift pump
def lift_pump_parts(parts):
    lx, face = B.LIFT_PUMP_X, B.FACE_Y
    zb, zs = zr(B.LIFT_PUMP_Z), zr(B.LIFT_PUMP_SLOT_Z)
    ft, er, mid_r, mid_h = LIFT_FLANGE
    g, sp = E.LIFT_PUMP_GASKET_T, E.LIFT_PUMP_SPACER
    bolts = [(lx + s * B.LIFT_PUMP_BOLT, zb) for s in (-1, 1)]
    outline = hull(Pos(lx, zr(mid_h)) * Circle(mid_r), *[Pos(x, z) * Circle(er) for x, z in bolts])
    ow, oh = LIFT_OPENING
    holed = outline - Pos(lx, zs) * RectangleRounded(ow, oh, 4)
    for x, z in bolts:
        holed -= Pos(x, z) * Circle(M8.clearance("medium") / 2)
    parts["lift pump gasket 1"] = one(out_y(holed, face - TOUCH, g - 2 * TOUCH), "lift pump gasket")
    parts["lift pump spacer"] = one(out_y(holed, face - g - TOUCH, sp - 2 * TOUCH), "lift pump spacer")
    parts["lift pump gasket 2"] = one(out_y(holed, face - g - sp - TOUCH, g - 2 * TOUCH), "lift pump gasket")
    yf = face - 2 * g - sp                                               # inner face of the pump's flange
    ya = LIFT_AXIS_Y
    body = soft(out_y(outline, yf - TOUCH, ft), 1.5, axis=Axis.Y, high=False)
    body += cyl_y(LIFT_NECK, ya, yf - ft + 1, lx, zr(mid_h))
    turned = revolve(Plane.XZ * Polygon(*LIFT_PROFILE, align=None), Axis.Z)
    body += Pos(lx, ya, ZC) * turned
    (h1, b1), (h2, b2), sd = LIFT_STUBS
    for h, back in ((h1, b1), (h2, b2)):
        body += cyl_x(sd, lx - back, lx - 8, ya, zr(h)) + cyl_x(sd + 1.6, lx - back + 3, lx - back + 6, ya, zr(h))
        body -= cyl_x(sd - 3.0, lx - back - 1, lx - back + 12, ya, zr(h))
    aw, at, tip = LIFT_ARM
    zc = E.z(E.CAMSHAFT_Z)
    body += box(lx - aw / 2, lx + aw / 2, ya + 5, tip, zc - at / 2, zc + at / 2)
    body += cyl_y(12.0, ya - 30, ya - 12, lx + 12, zr(170)) + tube([(lx + 12, ya - 26, zr(170)), (lx + 14, ya - 42, zr(166)), (lx + 14, ya - 46, zr(142))], 5.0, 6.0)   # hand primer
    body -= [cyl_y(M8.clearance("medium"), yf - ft - 1, yf + 1, x, z) for x, z in bolts]
    parts["fuel lift pump"] = one(body, "fuel lift pump")
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt("M8", 30, threaded=False)
    for k, (x, z) in enumerate(bolts, 1):
        parts[f"lift pump bolt {k}"] = Pos(x, yf - ft - TOUCH, z) * bolt
    reach = 30 - ft - 2 * g - sp
    ecc = E.CAMSHAFT_Y - 19.9 - 2.9
    print(f"lift pump: flange {yf - face:.1f} mm off the block's face, its bolts {reach:.1f} mm into the block; the arm's tip at Y = {tip:.1f}, "
          f"the eccentric comes out to {ecc:.1f}")
    return lx, ya


# ----------------------------------------------------------------------------- pipes
def pipe_parts(parts, valve_end, outlet_eye):
    vs = VALVE[0]
    nut = fittings.union_nut(BANJO, PIPE_D, clearance=0.3)               # M12 x 1.5 at both ends [C: 17 mm nuts]
    nl = BJ.nut_l
    top_thread = up(E.INJECTOR_L)                                        # end of the injector's thread, up its line
    nut_z = top_thread - NUT_ON
    axis = Vector(0, -math.sin(LEAN), math.cos(LEAN))                    # up the injector

    def neck_corner(cx, coming_from, straight):
        """The corner of the neck, up the injector's line, for a pipe that arrives in a straight line from `coming_from`."""
        q = inj_point(cx, 0, top_thread + straight + PIPE_NECK)
        for _ in range(30):                                              # the corner's height depends on the bend, the bend on the corner
            bend = math.acos(-(q - coming_from).normalized().dot(axis))
            q = inj_point(cx, 0, top_thread + straight + PIPE_NECK * math.tan(bend / 2))
        return q, math.degrees(bend)

    def ends(cyl, sy, sz):
        """The two unions of a pipe, and where its centre line starts and ends."""
        cx = E.CYL_X[cyl - 1]
        f = inj_frame(cx)
        body = f * Pos(0, 0, nut_z) * nut + f * cyl_z(BJ.d - 1.4, top_thread + 0.2, nut_z + nl - 2.5)          # the injector end: nut, the pipe's nipple inside it
        x_nut = valve_end + NUT_ON                                       # the nut's open end, in the pump's frame
        body += PF * Pos(x_nut, sy * vs, sz * vs) * Rot(0, -90, 0) * nut + PF * cyl_x(BJ.d - 1.4, x_nut - nl + 2.5, valve_end - 0.2, sy * vs, sz * vs)
        return body, pump_to_engine(valve_end - 0.5, sy * vs, sz * vs), inj_point(cx, 0, top_thread + 0.5)

    cr, cwid, ctab, bsize, blen = CLIP
    cro = PIPE_D / 2 + cr
    clamp = Pos(0, 0, -cwid / 2) * extrude(hull(Circle(cro), Pos(PIPE_GAP, 0) * Circle(cro)), amount=cwid)   # z along the pipes, x from one pipe to the other
    clamp += box(PIPE_GAP + 2.0, PIPE_GAP + cro + ctab, -1.6, 1.6, -cwid / 2, cwid / 2)                       # the two ends of the strap, pinched together
    clamp -= [cyl_z(PIPE_D + 0.2, -cwid, cwid, x, 0) for x in (0, PIPE_GAP)]
    bx = PIPE_GAP + cro + ctab - 5.5
    clamp += Pos(bx, 1.55, 0) * Rot(-90, 0, 0) * fasteners.hex_bolt(bsize, blen, threaded=False) + Pos(bx, -1.55, 0) * Rot(90, 0, 0) * fasteners.hex_nut(bsize)
    clamp = one(clamp, "pipe clip")

    lengths, clip_no = {}, 0
    for gather, beside, shared, direct, longer in PIPE_PAIRS:
        (cd, (syd, szd), xrd, std, via), (cl, (syl, szl), xrl, stl) = direct, longer
        gd = Vector(*gather)
        bent = [Vector(*via)] if via else []
        body_d, v0d, t0d = ends(cd, syd, szd)
        body_l, v0l, t0l = ends(cl, syl, szl)
        qd, turn_d = neck_corner(E.CYL_X[cd - 1], bent[-1] if bent else gd, std)
        run = ((bent[0] if bent else qd) - gd).normalized()              # the line the pair climbs on
        right = Vector(run.Y, -run.X, 0).normalized()
        below = right.cross(run) * (1 if right.cross(run).Z < 0 else -1)
        off = right * math.cos(math.radians(beside)) + below * math.sin(math.radians(beside))
        gl = gd + off * PIPE_GAP
        hl = gl + run * shared
        ql, turn_l = neck_corner(E.CYL_X[cl - 1], hl, stl)
        for cyl, body, points, turn in ((cd, body_d, [v0d, Vector(xrd, v0d.Y, v0d.Z), gd, *bent, qd, t0d], turn_d),
                                        (cl, body_l, [v0l, Vector(xrl, v0l.Y, v0l.Z), gl, hl, ql, t0l], turn_l)):
            path = FilletPolyline(*[tuple(p) for p in points], radius=[PIPE_BEND] * (len(points) - 3) + [PIPE_NECK])
            body += sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(PIPE_D / 2), path)
            parts[f"injector pipe {cyl}"] = one(body, f"injector pipe {cyl}")
            lengths[cyl] = path.length
            top = max(((path @ (k / 300)).Z, (path @ (k / 300)).Y) for k in range(301))
            print(f"   pipe {cyl}: {path.length:.0f} mm; its neck turns {turn:.0f} deg and tops out at Z {top[0] + PIPE_D / 2:.1f} (Y {top[1]:.1f}); "
                  f"most inboard at Y {max((path @ (k / 300)).Y for k in range(301)) + PIPE_D / 2:.1f}")
        for s in CLIP_AT:                                                # the clips: the direct pipe in one eye, the long one in the other
            clip_no += 1
            parts[f"pipe clip {clip_no}"] = Plane(origin=gd + run * s, x_dir=off, z_dir=run) * clamp
        print(f"   pair {cd}+{cl}: side by side for {shared:.0f} mm from X {gd.X:.0f}, Y {gd.Y:.0f}, Z {gd.Z:.0f} toward ({run.X:+.2f}, {run.Y:+.2f}, {run.Z:+.2f}); "
              f"pipe {cl} leaves the line at X {hl.X:.0f}, Y {hl.Y:.0f}, Z {hl.Z:.0f}")
    mean = sum(lengths.values()) / 4
    print(f"pipes: mean length {mean:.0f} mm, shortest {min(lengths.values()) / mean - 1:+.1%}, longest {max(lengths.values()) / mean - 1:+.1%}")

    # ---- spill return: a banjo eye on each injector, hose between them and on down to the pump ----
    hd, hang, hleg = SPILL
    r = E.INJECTOR_D / 2
    zb = up(E.INJECTOR_BANJO[0])
    wt, ew = BJ6.washer_t, BJ6.eye_w
    flat = -(r - 0.8)                                                    # the spot face on the injector, in its frame
    ye = flat - wt - ew / 2 - 2 * TOUCH
    ca, sa = math.cos(math.radians(hang)), math.sin(math.radians(hang))
    eye = Rot(90, 0, 0) * fittings.banjo_eye(E.INJECTOR_BANJO[1])
    washer = Rot(90, 0, 0) * fittings.seal_washer(E.INJECTOR_BANJO[1])
    bolt = Rot(90, 0, 0) * fittings.banjo_bolt(E.INJECTOR_BANJO[1])
    spill = None
    n = 0
    for i, cx in enumerate(E.CYL_X, 1):
        f = inj_frame(cx)
        ring = f * Pos(0, ye, zb) * eye
        spill = ring if spill is None else spill + ring
        parts[f"spill banjo bolt {i}"] = f * Pos(0, flat - 2 * wt - ew - 5 * TOUCH, zb) * bolt
        for y in (flat - TOUCH, flat - wt - ew - 3 * TOUCH):
            n += 1
            parts[f"spill washer {n}"] = f * Pos(0, y, zb) * washer
    start = BJ6.eye_od / 2 - 1.0
    for (a, b), (kind, *how) in zip(zip(E.CYL_X[:-1], E.CYL_X[1:]), SPILL_SPANS):   # a is in front of b
        if kind == "arch":
            angle, height, bend = how
            cb, sb = math.cos(math.radians(angle)), math.sin(math.radians(angle))
            leg = height / sb
            span = [inj_point(a - start * cb, ye, zb + start * sb), inj_point(a - leg * cb, ye, zb + leg * sb),
                    inj_point(b + leg * cb, ye, zb + leg * sb), inj_point(b + start * cb, ye, zb + start * sb)]
        else:
            along, (y_low, z_low), bend, in_plane = how
            across = Vector(0, math.cos(LEAN), math.sin(LEAN))           # across a banjo eye

            def leave(cx, low):
                """Out of the eye at cx toward the low run, but in the eye's own plane."""
                centre = inj_point(cx, ye, zb)
                u = (low - across * (low - centre).dot(across) - centre).normalized()
                return [centre + u * start, centre + u * in_plane]

            la, lb = Vector(a - along, y_low, z_low), Vector(b + along, y_low, z_low)
            span = leave(a, la) + [la, lb] + leave(b, lb)[::-1]
        path = FilletPolyline(*[tuple(q) for q in span], radius=bend)
        spill += sweep(Plane(origin=path @ 0, z_dir=path % 0) * Circle(hd / 2), path)
        zs = [(path @ (k / 400)).Z for k in range(401)]
        print(f"   spill hose between X {a:.0f} and {b:.0f} ({kind}): top Z {max(zs) + hd / 2:.1f}, lowest underside Z {min(zs) - hd / 2:.1f}, "
              f"underside at mid-span Z {(path @ 0.5).Z - hd / 2:.1f} (Y {(path @ 0.5).Y:.1f})")
    ox, oy, oz = outlet_eye
    straight, via, tail_bend, lead = SPILL_TAIL
    c1 = E.CYL_X[0]
    spill += PF * (Pos(ox, oy, oz) * Rot(-90, 0, 0) * fittings.banjo_eye(BANJO))
    # v4: the pump's return union has moved with the turned pump, but above Z 600 the hose must run exactly as in v3 (section 9's
    # breather is routed round it): it rejoins v3's line to the head at a point below Z 600, so the bend at `via` is v3's
    old = math.radians(E.INJ_PUMP_CANT)
    oz3 = oz - TOP_RISE                                                  # v3's union stood TOP_RISE lower on its cover
    s3 = Vector(PX + ox + straight, PY + oy * math.cos(old) - oz3 * math.sin(old), PZ + oy * math.sin(old) + oz3 * math.cos(old))
    v = Vector(*via)
    rejoin = s3 + (v - s3) * ((SPILL_REJOIN_Z - s3.Z) / (v.Z - s3.Z))
    spill += tube([pump_to_engine(ox + BJ.eye_od / 2 - 1.5, oy, oz), pump_to_engine(ox + straight, oy, oz), rejoin, v,
                   inj_point(c1 + (hleg + lead) * ca, ye, zb + (hleg + lead) * sa), inj_point(c1 + start * ca, ye, zb + start * sa)], hd,
                  [tail_bend[0], SPILL_REJOIN_BEND, tail_bend[1], tail_bend[2]])
    print(f"   spill hose from the pump: rejoins v3's line at X {rejoin.X:.1f}, Y {rejoin.Y:.1f}, Z {rejoin.Z:.1f}")
    spill -= PF * cyl_y(BJ.d + 0.3, oy - BJ.eye_w, oy + BJ.eye_w, ox, oz)
    for cx in E.CYL_X:
        spill -= inj_frame(cx) * cyl_y(BJ6.d + 0.3, ye - ew, ye + ew, 0, zb)
    parts["spill return pipe"] = one(spill, "spill return pipe")
    top = inj_point(E.CYL_X[0], 0, nut_z + nl)
    print(f"pipes: union nut on each injector ends at Y = {top.Y:.1f}, Z = {top.Z:.1f}; delivery valves end at X = {PX + valve_end:.1f}; "
          f"spill banjos {up(E.INJECTOR_BANJO[0]):.1f} up the injector line")


def main(folder):
    parts = {}
    valve_end, outlet_eye = pump_parts(parts)
    bracket_parts(parts)
    lift_pump_parts(parts)
    pipe_parts(parts, valve_end, outlet_eye)

    coarse = ("injection pump", "pump governor cover", "pump compensator cover", "fuel lift pump", "pump bracket", "spill return pipe")
    springs = ("pump throttle spring", "pump throttle inner spring", "pump compensator spring")   # wound wire: meshed coarser, which keeps each under 80k triangles (v2: 195k each)
    for name, shape in parts.items():
        if name in springs:
            tol, ang = 0.03, 0.25
        elif name == "injection pump":
            tol, ang = 0.03, 0.13
        elif name in coarse or name.startswith("injector pipe"):
            tol, ang = 0.03, 0.1
        else:
            tol, ang = 0.01, 0.1
        export.save(name, shape, folder, tolerance=tol, angular_tolerance=ang)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"injection pump": "#b4b8bd", "pump governor cover": "#a9adb2", "pump governor cover screw": "#c9a44a", "pump full load screw": "#c9a44a",
              "pump compensator cover": "#c2c5c9", "pump compensator screw": "#c9ccd1", "pump compensator cap": "#d9b53c", "pump compensator stop screw": "#2f3134",
              "pump compensator diaphragm": "#1f2123", "pump compensator lower plate": "#8d9399", "pump compensator upper plate": "#8d9399",
              "pump compensator nut": "#c9ccd1", "pump compensator spring": "#3d4246", "pump compensator star wheel": "#c9a44a", "pump compensator spacer": "#e8e2d0",
              "pump compensator pin": "#d5d8dc", "pump compensator guide pin": "#d5d8dc", "pump compensator reverse lever": "#8d9399", "pump compensator lever pin": "#55595e",
              "pump throttle shaft": "#8d9399", "pump throttle inner spring": "#55595e", "pump throttle lever plate": "#c9a44a", "pump throttle washer": "#c9ccd1",
              "pump throttle nut": "#c9ccd1", "pump throttle cable stud": "#c9ccd1", "pump idle screw": "#c9a44a", "pump max speed screw": "#c9a44a",
              "pump timing cover": "#a9adb2", "pump timing cover screw": "#c9a44a", "pump nameplate": "#1f2123", "pump stop solenoid boot": "#1f2123",
              "pump throttle lever": "#c9a44a", "pump throttle spring": "#3d4246",
              "pump delivery valve": "#8d9399", "pump stop solenoid": "#2a2c2f", "pump rear plate": "#c9a44a", "injection pump gasket": "#6fa8a0",
              "injection pump nut": "#c9a44a", "harness bracket": "#8d9399", "pump banjo washer": "#c8743c", "pump inlet banjo bolt": "#c9ccd1",
              "pump return banjo bolt": "#c9ccd1", "fuel feed pipe end": "#8d9399", "pump bracket": "#b9bcc0", "pump bracket bolt": "#c9a44a",
              "pump bracket screw": "#c9a44a", "pump bracket nut": "#c9a44a", "fuel lift pump": "#c2c5c9", "lift pump gasket": "#6fa8a0",
              "lift pump spacer": "#3d3a36", "lift pump bolt": "#c9a44a", "injector pipe": "#c9ccd1", "pipe clip": "#b9b08a", "spill return pipe": "#1f2123",
              "spill banjo bolt": "#c9ccd1", "spill washer": "#c8743c"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "fuel.fsass").write_text(json.dumps({"name": "300Tdi fuel v5", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in (("block v14", BLOCK), ("crank train v6", CRANK_TRAIN), ("valve gear v4", VALVE_GEAR), ("head v10", HEAD), ("timing case v7", TIMING),
                         ("oil system v5", OIL), ("cooling v4", COOLING), ("manifolds v7", MANIFOLDS), ("ancillaries v4", ANCILLARIES)):
        if not other.is_dir() or not list(other.glob("*.stl")):
            print(f"\nagainst {label}: NOT CHECKED, {other} has no parts yet")
            problems.append(f"{label} not built")
            continue
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
