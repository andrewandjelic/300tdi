"""300Tdi engine, section 8, version 9: injection pump, lift pump, injector pipes, spill return.

    python "engine_300tdi/08 fuel/v9/fuel.py"                 everything, then the checks
    python "engine_300tdi/08 fuel/v9/fuel.py" pump pipes      only those groups, no checks (groups: pump, bracket, lift, pipes)
    python "engine_300tdi/08 fuel/v9/fuel.py" check           only the checks

What changed from v7: the fuel lift pump and its place on the block.
    place           the block's face for it is a tall kite with a 20 x 44 slot, its studs 2.7 lower than v7 had them (tdi300.LIFT_PUMP_FACE_V16).
    pump            its lower casting is sculpted (partlib.casting): wedge-shaped body, neck and cone run into each other and into the flange.
                    A heavier forged arm; the pressed hand lever with its twist; the red cap on the lever's end is a part of its own (it shows on
                    the engines in photos 08, 21 and 22 of the block's folder).
Block v16 is the block it fits.

What changed in v7 (still in), from v6: the injection pump, its support bracket and the lift pump are redrawn from photos of the real bare parts.
Block v15 is the block it fits (lift pump face, breather cover with three tall posts); it no longer fits v14.
    injection pump  measured from seven photos of bare pumps solved together. The casting is about 68 wide, not 96; the governor cover's joint
                    is at 57 above the shaft, not 73. Now drawn: the flange with its triangular pockets, round body, stepped upper box with
                    ribs, machined pads and plugs, the tilted timing cylinder with a flat cover outside and a capped one inside, the black
                    distributor head as its own part, the governor cover as a stepped casting with lugs, posts and bosses, the boost
                    compensator with four ears on a rectangle.
    rear plate      a pressed plate square to the shaft on the head's back face, with its lifting eye (v6: a strip along the pump's side).
    bracket         a flat black plate on the breather cover's posts (tdi300.SIDE_BOLTS_FRONT_V15, numbers 1, 4 and 5), bent outward to the
                    rear plate: seen on the crate photo. v6's cast shape was a guess.
    lift pump       on tdi300.LIFT_PUMP_FACE_V15, 23 further out: diamond flange, six-sided opening, square body, crimped can, bent arm.
    pipes           not changed; they clear the moved lift pump.

Measured (about +/- 1.5 mm; +/- 4 across the pump where only one side was seen): what is marked [Ph]. Guesses: the insides, the ribs on the
block side, the cover's fourth screw, the bracket's outline, the lift pump's hand primer angle, and everything marked [E].

Kept where v6 had them on request, though the photos show them elsewhere:
    lean            41 degrees. The flange's three round holes give 37, the measured pump in the blue-floor photo 38. (PUMP_TURN)
    fuel inlet      on the outer side. Really on top at the front, block side: its port is drawn there, open (TRUE_INLET).
    fuel return     on the cover's block side. Really the big hollow bolt at the back (drawn, "pump overflow bolt").
    boost hose      starts beside the compensator. The real union is at the compensator's back; a short pipe, a guess, joins the two.
Open: the lift pump's can. By the 46 mm between its studs it should be about 86 across, on the engine photos it looks 65 to 73: drawn 76.
What versions 1 to 6 changed is in their own notes.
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
from partlib import casting as C, export, fasteners, features, fittings, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

TIMING_CASE = ENGINE / "05 timing case" / "v10"

# ----------------------------- PARAMETERS (mm) -----------------------------
# Injection pump, in its own frame: x forward from the flange's front face, y toward the block, z toward its top, the shaft on the x axis.
# [Ph] = measured in v7 from seven photos of bare pumps solved together (tools/partsolve.py; scale from the flange's three studs, 93 mm circle;
#        most points agree to 1 to 3 px per 1000, about +/- 1.5 mm; a point seen from one side only is +/- 4 across the pump)
PUMP_GASKET_T = 0.5         # [E] gasket ERR2023
PUMP_TURN = 8.0             # [P] v4: degrees the pump is turned further outward on its shaft than tdi300.INJ_PUMP_CANT. Kept on request; see the docstring
FLANGE_T = 16.0             # [Ph] flange thickness (v6: 11)
FLANGE_EAR = 11.0           # [Ph] metal round each stud hole
FLANGE_TOP = (33.0, 37.0)   # [Ph] the flange's straight top edge: half length, height
FLANGE_POCKET = (((25.9, 37.4), (12.4, 46.0), (7.2, 36.4)), 10.0)   # [Ph] the triangular pockets, one each side of every hole: corners (degrees from the hole, radius); depth [E]
PILOT = (60.0, 7.0, 50.0)   # pilot in the housing's 64 mm opening: diameter, length; the ring's inside [E]. The real one is 68 across [Ph]: section 5's opening would have to grow
NOSE = (46.0, 20.0, 19.0)   # [Ph+E] bearing tube inside the pilot: diameter, how far forward of the flange face, height of its flat top
SHAFT_D = 19.9              # [P] shaft where the hub sits (the hub's bore is 20); the nut's thread is drawn 13.9
BARREL = (66.0, -112.0)     # [Ph] round body behind the flange: diameter, where the square rear part starts
SIDE_PLUG = (-28.0, -4.0, -12.0, 10.0, 41.0, (-15.5, -0.5), 17.5, 47.5)     # [Ph] square pad with a plug on each side just behind the flange: x0, x1, z0, z1, face (y); plug: x, z, diameter, end (y)
HEXPAD = (((-69.0, 28.0), (-61.5, 24.0), (-60.0, -3.0), (-66.0, -13.0), (-90.0, -24.5), (-95.5, -20.0), (-97.0, 6.0), (-92.0, 15.0)), 35.0, (-79.5, 1.5))    # [Ph] six-sided pad on each side: corners (x, z), face (y), middle
REAR_PAD = (-140.0, -108.5, -24.5, 23.0, 36.0)   # [Ph] square rear part with the nameplate's pad: x0, x1, z0, z1, face (y)
GOV_BOX = (-140.0, -38.5, 52.0, 31.5, 57.0, 33.0)   # [Ph] upper box: back, front, top of its walls, half width; the governor cover's joint: height, half width
FRONT_STEP = (-41.0, -16.0, -36.5, 39.0, 28.0, 45.0)    # [Ph] step in front of the upper box: x0, x1, y0, y1, z0, z1
BELLY = ((-17.0, -20.0), (-26.0, -38.0), (-50.0, -58.0), (-62.0, -64.5), (-88.0, -64.0), (-104.0, -43.0), (-112.0, -40.0), (-112.0, -10.0))    # [Ph] casting that carries the timing cylinder: outline (x, z)
REAR_BOSS = (-128.0, -111.0, 22.0, -58.0)        # [Ph; width E] boss under the rear part: x0, x1, half width, bottom
HEAD_BLOCK = (-175.0, 70.0, -42.0, 39.0, 9.0)    # [Ph] distributor head: back face, width, bottom, top, corner radius (v6: -182, 76 x 86). tdi300.INJ_PUMP_LENGTH says 182 +/- 10
VALVE_END = -214.0          # where the delivery valves' threads end: v6's place, the injector pipes start there
VALVE = (19.0, 16.0, 14.5, 17.0, (-189.0, -192.0, -194.5, -202.0))   # [Ph] delivery valve holders: half spacing (a square of four), diameter at the head, diameter further back, hexagon across flats; x of: end of the first diameter, end of the step, start and end of the hexagon (then M12 x 1.5)
HEAD_PLUG = (38.0, 27.0, 22.0, (-177.5, -180.5, -190.0))   # [Ph] plug in the middle of the head: ring, neck, hexagon; x of the end of each
HEAD_SCREWS = ((-30.0, 29.5), (-30.0, -32.0), (30.0, -32.0))      # [Ph] black M6 screws that hold the head (y, z)
PLATE_SCREWS = ((31.0, 27.0), (31.0, -15.0))     # [Ph] the two M5 screws that also hold the rear plate (y, z)
PLATE_T = 4.0               # [P+E] rear plate, a pressed steel plate square to the shaft on the head's back face (v6 had it along the pump's side)
PLATE_EYE = (25.0, 111.0, 14.0, 17.0)            # [Ph] its lifting eye: y, z, outer radius, hole
PLATE_HOLES = ((54.0, 31.0), (43.0, -46.0))      # [Ph] its two holes for the support bracket (y, z)
PLATE_LOBE = 11.0           # [Ph] metal round each of them
# timing advance cylinder across the underside
TIMING = (-74.5, -47.5, 38.0, 39.0)              # [Ph] its axis (x, z), diameter, half length (face of its flanges)
TIMING_EAR = (20.3, 12.0, 7.5, "M6", 12)         # [Ph] cover screws: distance from the axis, how far their line is tilted (degrees, up toward the rear), ear radius, screw
TIMING_COVER = (19.5, 3.0)  # [Ph] covers: radius of the round middle, thickness
TIMING_CAP = (24.0, 53.0)   # [Ph] round cap of the cover on the block side: diameter, end (y)
NAMEPLATE = (-133.0, -115.0, -19.5, 18.0, 0.8)   # [Ph] plate on the rear pad's outer side: x0, x1, z0, z1, thickness
# governor cover [Ph]: its own casting, joint at z 57 (v6 had it at 73, and the cover 80 wide)
COVER_FLANGE = (-141.5, -37.5, 32.5, 67.0)       # joint flange: back, front, half width, top
COVER_FRONT = (-84.0, -39.0, 30.0, 82.0)         # low front part: back, front, half width, top
COVER_REAR = ((-140.0, -82.0, -32.0, 32.0, 78.0), (-139.0, -110.0, -21.5, 20.0, 104.0), (-120.0, -82.5, -24.0, 32.0, 104.0), (-132.0, -83.0, -16.0, 24.0, 111.0))    # rear part in steps: x0, x1, y0, y1, top
COVER_SHELF = (-156.0, -128.0, 15.0, 33.0, 61.0, 77.0)      # block that overhangs the back on the block side: x0, x1, y0, y1, z0, z1
COVER_LUGS = ((-53.0, -41.0, -43.0), (-93.0, -81.0, -43.0))      # two square lugs on the outer side (z 66 to 78): x0, x1, end (y)
COVER_LEDGE = (-95.0, -45.0, 44.0, 67.5, 80.5)   # ledge along the block side of the front part: x0, x1, end (y), z0, z1
COVER_BOSSES = ((-100.8, -35.0, 87.5, 17.0, 9.0), (-67.0, -38.0, 74.0, 18.5, 9.5), (-100.8, 39.0, 74.0, 13.0, 7.0))   # round bosses: x, end (y), z, diameter, hole or plug
COVER_WALL = 4.0            # [E]
GOV_SCREWS = ((-43.5, -25.0, 77.0), (-131.0, -27.0, 78.0), (-49.0, 37.0, 80.5), (-131.0, 27.5, 78.0))    # [Ph; the last E] the four cover screws: x, y, seat; M5
RAILS = ((-120.5, -113.5, 83.0), (-95.0, -88.0, 91.0), -34.0, -21.0, 105.0)  # [Ph] two posts on the outer side that carry the max-speed screw: x0, x1, foot of each; y0, y1, top
# boost compensator (LDA) [Ph: outside; his VE pump notes for the sizes he has: 70 mm diaphragm, M17 x 1 star wheel, cone 9 to 5 mm over
# about 10 mm about 1 mm off centre (drawn 0.5: it has to pass the 10 mm bore), 7 mm stroke; E: the rest of the inside]
LDA_X = -121.0                              # [Ph] its axis (y = 0) (v6: -118)
LDA_EARS = (33.0, 20.5, 7.0, "M5", 16)      # [Ph] four ears for the cover screws, on a rectangle longer along the pump: half length, half width, ear radius; cheese head screws (v6: a square)
LDA_BELL = ((0, 96.0), (22.0, 96.0), (22.0, 126.0), (24.5, 128.0), (28.0, 131.0), (31.5, 136.5), (35.0, 143.5), (37.5, 143.5), (37.5, 150.0), (0, 150.0))   # [Ph] outside of the bell, (radius, z)
LDA_CHAMBER = ((0, 120.0), (18.0, 120.0), (18.0, 126.0), (21.0, 130.0), (24.5, 134.0), (28.5, 139.5), (31.5, 144.0), (32.5, 147.0), (32.5, 151.0), (0, 151.0))                         # [E] spring chamber inside it
LDA_SLEEVE = (8.5, 118.0, 132.0)            # [C+E] threaded sleeve the star wheel runs on (M17 x 1): radius, from, to
LDA_COVER = ((32.5, 151.02), (37.5, 151.02), (37.5, 155.5), (35.0, 156.2), (24.0, 159.5), (15.5, 163.3), (14.5, 165.5), (13.0, 173.5), (10.05, 173.5), (10.05, 171.0),
             (4.05, 171.0), (4.05, 159.5), (12.0, 159.5), (22.0, 156.4), (32.5, 153.0))   # [Ph outside, E inside] upper cover: flange, dome, the boss with the stop screw's tapped hole (M8) under a plug
LDA_FLANGE_TOP = 155.5
LDA_UNION = (-3.0, 156.0, 17.0, -165.0)     # [Ph] boss for the boost pipe on the cover's rear: y, z, diameter, end (x)
LDA_PORT = (-118.0, 161.0, 56.0, 10.0, 5.0)   # where section 9's boost hose pushes on: x, z, end (y), outside, bore. v6's place exactly; the pipe that leads there is a guess
LDA_VENT = (-7.0, 123.0, -158.0, -172.0, 17.0)   # [Ph] black vent elbow on the bell's rear: y, z, start and end (x), diameter
LDA_DIAPHRAGM = ((3.1, 148.0), (22.6, 148.0), (25.5, 146.0), (27.6, 146.0), (30.6, 150.98), (36.0, 150.98), (36.0, 150.02), (31.3, 150.02), (28.4, 145.0),
                 (25.1, 145.0), (22.3, 147.0), (3.1, 147.0))   # [C: 70 mm; E] rubber, clamped between bell and cover, with its rolling bead
LDA_PLATES = (21.0, 145.48, 146.98, 148.02, 149.5)   # [E] diaphragm plates: radius; lower one from, to; upper one from, to
LDA_PIN = (5.0, 97.0, (100.0, 110.0), (4.5, 2.5), 0.5, 145.46, 154.6)   # sliding pin: shaft radius [E], bottom [E], control cone at rest (from, to), its radii [C], off centre [C+E], shoulder, top of its M6 end [E]
LDA_SPRING = (33.0, 2.8, 5)                 # [E] compression spring: outside, wire, turns (his bench: 10.7 N/mm)
LDA_STAR = (14.0, 123.02, 127.0, 12)        # [C: M17 x 1] star wheel (adjusting nut): radius, from, to, notches
LDA_SPACER = (7.5, 132.02)                  # [C: sets the 7 mm stroke] nylon stroke spacer on the sleeve: radius; bottom (its top is 7 mm under the lower plate)
LDA_STROKE = 7.0                            # [C] Bosch's test sheet for 0 460 414 098
LDA_STOP = ("M8", 16, 154.8)                # [E] stop screw (the rest stop at the top: "smoke screw"): set screw, length, where its tip is
LDA_GUIDE_PIN = (103.0, 2.5, 15.0)          # [E] guide pin across from the cone: z, radius, how far out it reaches from the pin's axis
LDA_PIN_BOSS = (11.0, 90.0)                 # [E] boss inside the cover round the pin's bore: radius, bottom
REVERSE_LEVER = (19.0, 88.0, 5.0, (28.0, 72.0))   # [E] reverse lever: pivot (x from the LDA axis, z), thickness, end of its lower arm
# throttle [Ph: shaft, springs, lever heights, tab, screws; the levers' outlines from the owner's kind of pump on the blue floor and in a crate, +/- 5]
THROTTLE = (-62.0, 14.0, 5.0, 64.0, 111.5, 127.0)   # throttle shaft: x, y, radius, bottom, top of the round part, top of its M8 end
SPRING_SEAT = (18.0, 84.0)                          # round seat on the cover for the two return springs: radius, top
THROTTLE_SPRINGS = ((33.0, 2.6, 5.0), (24.0, 2.0, 5.5))   # outer and inner return spring: outside, wire, turns
LEVER_PLATE = (105.0, 107.5, 13.0, (-80.0, -76.0, -34.0, -19.0, 95.0))   # lower plate: z from, to; hub radius; its tab (x0, x1, y0, y1, bottom)
THROTTLE_LEVER = (108.5, 111.5, ((-74.0, -35.0), (-60.0, -32.0), (-48.0, -23.0), (-42.0, -13.0), (-43.0, -8.0), (-50.0, -4.0), (-50.0, 22.0), (-41.0, 33.0), (-40.0, 41.0),
                  (-46.0, 51.0), (-44.0, 58.0), (-38.0, 63.0), (-42.0, 70.0), (-53.0, 69.0), (-62.0, 73.0), (-69.0, 69.0), (-68.0, 62.0), (-60.0, 56.0), (-65.0, 47.0),
                  (-79.0, 40.0), (-80.0, 20.0), (-79.0, 4.0), (-72.0, -7.0), (-76.0, -17.0), (-79.0, -28.0)))   # [P] upper lever: z from, to; outline (x, y) traced from the blue-floor photo, +/- 5
CABLE_STUD = (-47.0, 37.0, 3.0, 121.0, 4.5, 6.0)   # [Ph] cable stud: x, y; radius, top of its neck, barrel radius, barrel length
IDLE_SCREW = (-50.0, -13.0, "M6", 25, 91.0)      # [P] idle screw through the lever onto a post: x, y, size, length, tip
MAX_SCREW = ("M6", 60, -27.5, 99.5)              # [Ph] max-speed screw through the two posts against the plate's tab: size, length, y, z
FULL_LOAD_SCREW = (-12.0, 79.0, "M6", 40, 12.0, -164.0, -186.0)  # [Ph] full-load screw in a boss at the back: y, z, size, length, boss diameter, boss end (x), screw end (x)
OVERFLOW = (-8.0, 101.0, "M14", 19.0, -152.0)    # [Ph] the big hollow bolt at the back with its copper washer: y, z, size, boss diameter, boss end (x)
SOLENOID = (-154.0, 24.0, 6.0, 20.5, 22.5)       # [Ph] stop solenoid STC3254 on top of the head: x, hexagon across flats, hexagon length, body diameter, height over all
SOLENOID_BOOT = (7.0, 5.6, 10.0, 8.0)            # [P] rubber boot on its terminal: outside radius, inside radius, height, inside height
INLET = (-124.0, 34.0, 52.0)     # [E] inlet union on the outer side: x, z, face (y): v6's place. The photos show the inlet on top at (-22, 18, z 46): see the docstring
OUTLET = (-108.0, 91.0, 44.0)    # [E] return union on the governor cover's block side: x, z, face (y): v6's place. The photos show it at the back (OVERFLOW)
TRUE_INLET = (-24.5, 18.0, 46.0)     # [Ph] the real inlet's port on the front step: x, y, face (z)
BANJO = "M12"               # [E] both unions (M12 x 1.5 is the usual VE size); the catalogue has the same bolt and washer at both
FEED_PIPE = (8.0, 30.0, 70.0)   # [E] end of the car's feed pipe: diameter, how far it drops from the union, how far it runs back

# support bracket ERR6835 (engine coordinates): a flat black steel plate on the breather cover's three tall posts, bent outward to the pump's rear plate [P: the crate photo]
BRACKET_HOLES = (1, 4, 5)   # which of tdi300.SIDE_BOLTS_FRONT_V15 its bolts are in (counted from 0): the three with tall posts on the breather cover
BRACKET_POSTS = (-165.8, 17.5)   # the posts' tops (Y) and diameter: block v15's breather cover [measured on its STL]
BRACKET_T = 5.0             # [P+E] thickness of the plate
BRACKET_FOOT = 11.0         # [P+E] metal round each bolt
BRACKET_BOLT = 50           # [C] M8 x 50, flanged

# lift pump ERR5057, on the block's face from tdi300.LIFT_PUMP_FACE_V15 (heights are above its two studs; "out" is away from the block, from the pump's own flange face)
# [Ph] = measured from three photos of bare pumps solved together, scaled by the 46 mm between the studs
LIFT_FLANGE = (8.0, 10.7, (7.0, 27.0), (14.0, -29.5))    # [Ph] diamond flange: thickness [E], metal round each bolt; its flat top: half length, height; its round bottom: radius, height of that round's middle
LIFT_OPENING = ((-3.5, 19.5), (-15.5, 7.0), (-15.5, -12.0), (-10.0, -28.0), (10.0, -28.0), (15.5, -12.0), (15.5, 7.0), (3.5, 19.5))   # [Ph] six-sided opening in flange, gaskets and spacer (x, height)
LIFT_OUT = 40.0             # [Ph] the can's axis stands this far out from the flange
LIFT_PROFILE = ((0, 2), (13.5, 2), (13.5, 9), (17, 14), (28, 28), (32, 37), (35, 38), (37.5, 40), (38, 42.5), (37, 45), (32, 46.5), (30.5, 48), (30.5, 58), (28.5, 61.5),
                (19, 63), (17, 65.5), (13, 66.5), (11.8, 68), (11.5, 81.0), (10.3, 83.0), (0, 83.0))   # [Ph heights; widths a compromise, see the docstring] body and can turned about the upright axis: (radius, height)
LIFT_BODY = (13.5, 47.0, -26.0, 8.0)     # [Ph] square casting between the flange and the can: half width, how far out, bottom, top
LIFT_PIVOT = (28.0, 0.0, 15.0, 18.0)     # [Ph] the levers' pivot boss across the pump: out, height, diameter, half length
LIFT_HAND = (52.0, 12.0, 32.0, 1.6)      # [Ph; the angle E] hand primer on its rear end, a pressed strip: length, width, degrees below level, thickness
LIFT_CAP = (17.0, 5.0)                   # [Ph] red plastic cap on its end: length, radius
LIFT_STUBS = ((75.5, 46.0), (54.0, 60.0), 8.0)   # [Ph] the two pipe stubs pointing rearward: (height, how far back from the axis) of each; diameter
LIFT_ARM = (10.0, ((-34.0, -4.0), (-6.0, -10.0), (45.1, -17.6), (45.4, 4.2)), 11.0)   # [Ph shape; the end set to the eccentric] bent rod on the camshaft's eccentric: diameter, its points (inward from the flange, height), bend radius

# high pressure pipes and spill return
PIPE_D = 6.0                # [C] 6 mm steel pipe
PIPE_BEND = 20.0            # [E] bend radius of the pipes (v2: 12)
NUT_ON_INJ = 11.5           # [Ph] v9: and on the injectors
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
PIPE_PAIRS = (((-16.0, -246.0, 515.0), 25.0, 128.0, (2, (-1, 1), -16.0, 24.0, ((95.0, -184.0, 577.0), (99.0, -143.0, 672.0))), (1, (1, 1), -12.0, 24.0, ((139.0, -122.0, 684.0),))),
              ((-40.0, -244.0, 515.0), 155.0, 90.0, (3, (-1, -1), -40.0, 18.0, None), (4, (1, -1), -48.0, 18.0, None)))
#   v6: pipes 1 and 2 [P: bends crossed from the crate and blue-floor photos, +/- 15]: together from the gather point forward to the foot of the drop,
#   up in front of the lift pump, then each over to its own injector
PIPE_NECK = 18.0            # [E] bend radius of the neck over each injector
PIPE_GAP = 11.0             # [P+E] centre distance of the two pipes of a pair where the clips hold them
CLIP = (2.2, 10.0, 13.0, "M5", 10)   # [P+E] pipe clips, a steel strap folded round two pipes and pinched by a bolt: metal round each pipe, width, length of the pinched tab, its bolt
CLIP_AT = (24.0, 70.0)      # [P+E] where the two clips of each pair sit, along the side-by-side run from the gather point
SPILL = (7.5, 48.0, 16.0)   # [P+E] spill hose: diameter; where it leaves injector 1 for the pump: angle (degrees above the engine's length), length of that leg
# The hose between each two injectors [P for a hose that hangs between its banjos; E; and room for section 9's breather]:
#   "arch": it leaves both banjos upward at this angle (degrees above the engine's length), to this height up the injector line above
#           the banjos, bend radius. Between injectors 1 and 2 the crankcase breather hose leaves the rocker cover (top of the hose
#           about Z 668 there): the spill hose goes over it, its underside at Z 672.7.
#   "sag":  it leaves both banjos downward toward a low straight run: how far along the engine from each banjo the run starts, the
#           run's Y and Z, bend radius, and how far from each banjo's centre the hose stays in the eye's own plane (past the
#           washer and the bolt's head) before it turns out to the run. Between injectors 2 and 3 the cyclone breather's arm and
#           bolt sleeve run out from the rocker cover at Z 668 (undersides Z 656 and 661): the hose's top is at Z 651.3 or lower
#           under them (from X -45 to X 45).
SPILL_SPANS = (("over", 26.0, (-85.0, 694.5), 12.0, 14.0), ("over", 26.0, (-88.5, 697.2), 12.0, 14.0), ("over", 34.0, (-83.0, 690.0), 14.0, 14.0))
#   v9 [Ph]: all three arch upward, as in every photo: over the crankcase breather hose, over the cyclone breather's arm beside its hood (peaks near Z 710 and 725
#   in two photos of engines without the plastic top cover; here they are pressed down under it), and between cylinders 3 and 4. "over" is written like "sag", its run above the banjos.
#   v5: the banjos sit 16 mm further in and 10 mm higher on the more upright injectors, so each sag leaves its eye downward for 12 mm
#   (past the bolt's head) before it turns out to a run at Y -81 (v4: (-88.5, 646.0), bend 12, 9 in the eye's plane)
SPILL_TAIL = (58.0, (206.0, -150.0, 625.0), (26.0, 40.0, 11.0), 8.0)   # [P+E] (v9: it comes round close to the injector, clear of the cover's front lobe) its run down to the pump: straight length forward from the pump's union, a point it passes on the way up to the head, bend radii (at the pump, at that point, where it comes round in front of injector 1), how far in front of injector 1's hose leg it comes round
TOP_RISE = 20.0             # v4: how much v3's return union stood lower; only the spill hose's old line still uses it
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
LEAN = math.radians(E.INJECTOR_LEAN_V14)
BJ = fittings.banjo(BANJO)
BJ6 = fittings.banjo(E.INJECTOR_BANJO_V14[1])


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
    return Pos(cx, E.INJECTOR_Y, HF) * Rot(E.INJECTOR_LEAN_V14, 0, 0)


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
def tap(size):
    return hardware.metric(size).d + THREAD_DRAW


def xz(points, y0, y1):
    """Push an outline drawn as (x, z) corners across the pump from y0 to y1 (y0 < y1)."""
    return extrude(Plane(origin=(0, y1, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Polygon(*points, align=None), amount=y1 - y0, dir=(0, -1, 0))


def round_edges(body, axis, r, what):
    """Round a casting's edges that run along `axis`; the body as it was if none of the sizes works."""
    for k in (1.0, 0.7, 0.45):
        try:
            out = fillet(body.edges().filter_by(axis), r * k)
            if out.is_valid and len(out.solids()) == 1:
                return out
        except Exception:       # noqa: BLE001  (a finish, not a fit)
            pass
    print(f"   ({what}: its {r} mm round was left off)")
    return body


def rbox(x0, x1, y0, y1, z0, z1, r, axis=Axis.Z, top=0.0):
    """A box with the edges along `axis` rounded, and its top edges too if `top` is given."""
    body = round_edges(box(x0, x1, y0, y1, z0, z1), axis, r, "box") if r else box(x0, x1, y0, y1, z0, z1)
    return soft(body, top, axis=Axis.Z, low=False) if top else body


def grown(body, *pieces):
    """Add pieces one by one; each has to make the body bigger and leave one valid solid."""
    for n, p in enumerate(pieces):
        new = body + p
        if len(new.solids()) != 1 or not new.is_valid or new.volume < body.volume - 0.01:
            raise RuntimeError(f"piece {n} did not join the casting ({len(new.solids())} solids, {body.volume:.0f} -> {new.volume:.0f} mm3)")
        body = new
    return body


def flange_outline():
    """The three-eared flange as (y, z): round the housing's three studs, which sit turned a few degrees from the casting's own 30, 150 and 270."""
    studs = studs_in_pump_frame()
    off = sum(((math.degrees(math.atan2(z, y)) - a + 180) % 360) - 180 for (y, z), a in zip(studs, (30, 150, 270))) / 3
    ht, zt = FLANGE_TOP
    ears = [Pos(y, z) * Circle(FLANGE_EAR) for y, z in studs]
    return hull(*ears, Rot(0, 0, off) * Pos(0, zt - 5) * Rectangle(2 * ht, 10)), studs, off


def turned(points, what):
    """A part turned about the pump frame's z axis: points are (radius, z)."""
    return one(revolve(Plane.XZ * Polygon(*points, align=None), Axis.Z), what)


def lda_ear_at():
    a, b = LDA_EARS[:2]
    return [(a, b), (-a, b), (-a, -b), (a, -b)]


def lda_flange(z0, z1):
    """The compensator's flange: round, with four ears on a rectangle."""
    er = LDA_EARS[2]
    sk = Circle(LDA_BELL[7][0]) + hull(*[Pos(x, y) * Circle(er) for x, y in lda_ear_at()])
    return extrude(Pos(0, 0, z0) * sk, amount=z1 - z0, dir=(0, 0, 1))


def governor_parts(parts):
    """The governor cover: joint flange, low front part with the throttle's seat, rear part in three steps with the compensator's bell on it,
    square lugs and a ledge on its sides, round bosses, the two posts for the max-speed screw, the bosses at its back. Its four screws,
    the full-load screw and its locknut, the hollow overflow bolt and its washer."""
    zj = GOV_BOX[4] + TOUCH
    fb, ff, fw, ft = COVER_FLANGE
    x0, x1, w, top = COVER_FRONT
    ox, oz, oface = OUTLET
    cover = rbox(fb, ff, -fw, fw, zj, ft, 5.0)
    front = rbox(x0 - 4, x1, -w, w, ft - 2, top, 4.0, top=1.5)
    # a sloping facet on the front face's outer half, with a crease running down from the top to the middle of the joint flange [Ph]
    facet = xz([(x1 + 0.1, ft + 2), (x1 - 14.0, ft + 16.1), (x1 + 0.1, ft + 16.1)], -40.0, 8.0)
    facet &= extrude(Pos(0, 0, ft) * Polygon((x1 + 0.1, 6.0), (x1 - 14.0, -13.4), (x1 - 14.0, -40.0), (x1 + 0.1, -40.0), align=None), amount=20.0, dir=(0, 0, 1))
    front -= facet
    steps = [rbox(a, b, c, d, ft - 2, e, 5.0, top=1.5) for a, b, c, d, e in COVER_REAR]
    cover = grown(cover, front, *steps)
    cover = grown(cover, *[rbox(a, b, y, -20.0, ft - 1, 78.0, 1.5) for a, b, y in COVER_LUGS])
    a, b, y1, z0, z1 = COVER_LEDGE
    cover = grown(cover, rbox(a, b, 20.0, y1, z0, z1, 3.0))
    for k, (gx, gy, seat) in enumerate(GOV_SCREWS):
        if k != 2:                                                          # the third goes through the ledge
            cover = grown(cover, cyl_z(12.0, zj, seat, gx, gy))
    cover = grown(cover, *[rbox(r0, r1, RAILS[2], RAILS[3], rz, RAILS[4], 1.0) for r0, r1, rz in RAILS[:2]], rbox(*COVER_SHELF, 2.0))
    for bx, by, bz, bd, hole in COVER_BOSSES:
        s = 1 if by > 0 else -1
        cover = grown(cover, cyl_y(bd, *sorted((s * 15.0, by)), bx, bz))
        cover -= cyl_y(hole, *sorted((by - s * (11.0 if bx > -80 else 1.2), by + s)), bx, bz)
    cover = grown(cover, cyl_y(BJ.eye_od + 2, 20.0, oface, ox, oz))                                          # return union's boss
    fy, fz, fsize, flen, fbd, fbe, fse = FULL_LOAD_SCREW
    vy, vz, vsize, vbd, vbe = OVERFLOW
    ly, lz, l0, l1, ld = LDA_VENT
    cover = grown(cover, cyl_x(fbd, fbe, -125.0, fy, fz), cyl_x(vbd, vbe, -125.0, vy, vz))                   # full-load screw's boss, overflow's boss
    # the compensator's bell and its flange, and the hexagon the vent elbow sits on
    bell = Pos(LDA_X, 0, 0) * one(revolve(Plane.XZ * Polygon(*LDA_BELL, align=None), Axis.Z), "bell")
    cover = grown(cover, bell, Pos(LDA_X, 0, 0) * lda_flange(LDA_BELL[6][1], LDA_BELL[8][1]),
                  cyl_x(14.0, -150.0, LDA_X - 12.0, ly, lz), Pos(-149.0, ly, lz) * Rot(0, -90, 0) * fittings.hex_prism(17.0, -l0 - 149.0))
    # block with a tapped hole beside the bell, over the block-side end of the lever's sweep [Ph]
    cover = grown(cover, rbox(-98.0, -86.0, 6.0, 22.0, 100.0, 126.0, 1.5))
    cover -= cyl_x(5.0, -96.0, -85.0, 14.0, 118.0)
    tx, ty, tr, tb = THROTTLE[:4]
    sr, st = SPRING_SEAT
    ix, iy, _, _, itip = IDLE_SCREW
    cover = grown(cover, cyl_z(2 * sr, top - 1, st, tx, ty), cyl_z(8.0, ft + 1, itip - TOUCH, ix, iy), rbox(-45.0, -40.5, 5.0, 13.0, top - 4, 92.0, 0.6))    # spring seat, idle screw's post, the spring's stop post
    # hollow it
    t = COVER_WALL
    cover -= box(x0 - 8, x1 - 10, -20.0, 24.0, zj - 1, top - t)                                               # under the throttle, clear of the screws
    cover -= box(-136.0, x0 - 2, -19.0, 21.0, zj - 1, 78.0 - t) + box(-134.0, -87.0, -18.0, 15.0, 72.0, 98.0) + box(-117.0, -87.0, -18.0, 21.0, 72.0, 98.0) + box(-134.0, -87.0, -12.5, 12.5, 96.0, 107.0)
    cover -= Pos(LDA_X, 0, 0) * revolve(Plane.XZ * Polygon(*LDA_CHAMBER, align=None), Axis.Z)
    pr, pb = LDA_PIN_BOSS
    lr, s0, s1 = LDA_SLEEVE
    cover = grown(cover, cyl_z(2 * pr, pb, 113.0, LDA_X, 0), cyl_z(2 * lr, s0, s1, LDA_X, 0))                # boss round the sliding pin; sleeve for the star wheel (M17 x 1, drawn plain)
    # holes
    gz, gr, gout = LDA_GUIDE_PIN
    msize, mlen, my, mz = MAX_SCREW
    grip = BJ.bolt_length() - BJ.stack()
    cover -= [cyl_z(2 * LDA_PIN[0] + 0.1, pb - 2, LDA_CHAMBER[-1][1], LDA_X, 0),                             # the sliding pin's bore
              cyl_x(2 * gr + 0.1, LDA_X + 2, LDA_X + pr + 1, 0, gz),                                         # the guide pin's
              cyl_x(4.0, -160.0, LDA_X - 14.0, ly, lz + 1.5),                                               # vent under the diaphragm
              cyl_z(2 * tr + 0.1, tb - 1, st + 1, tx, ty),                                                  # throttle shaft
              cyl_x(tap(msize), RAILS[0][0] - 1, RAILS[1][1] + 1, my, mz),                                  # max-speed screw
              cyl_x(tap(fsize), fbe - 1, -120.0, fy, fz),                                                   # full-load screw
              cyl_x(tap(vsize), vbe - 1, vbe + 13.0, vy, vz),                                               # overflow bolt
              cyl_y(tap(BANJO), oface - grip - 1.5, oface + 1, ox, oz)]                                      # return union
    cover -= [cyl_z(tap(LDA_EARS[3]), LDA_BELL[6][1] - 1, LDA_BELL[8][1] + 1, LDA_X + ex, ey) for ex, ey in lda_ear_at()]
    screw = fasteners.socket_head_screw("M5", 25)
    for k, (gx, gy, seat) in enumerate(GOV_SCREWS, 1):
        cover -= cyl_z(hardware.metric("M5").clearance("medium"), zj - 1, seat + 1, gx, gy) + cyl_z(9.4, seat, seat + 30.0, gx, gy)
        parts[f"pump governor cover screw {k}"] = PF * Pos(gx, gy, seat + TOUCH) * screw
    px, pz, _, _ = REVERSE_LEVER
    cover -= [cyl_y(4.1, *sorted((s * 10.0, s * 24.0)), LDA_X + px, pz) for s in (-1, 1)]                     # the reverse lever's pivot pin, in the side walls
    parts["pump governor cover"] = PF * one(cover, "pump governor cover")

    parts["pump full load screw"] = PF * Pos(fse, fy, fz) * Rot(0, -90, 0) * fasteners.set_screw(fsize, flen)
    parts["pump full load screw nut"] = PF * Pos(fbe - TOUCH, fy, fz) * Rot(0, -90, 0) * fasteners.hex_nut(fsize)
    V = fittings.banjo(vsize)
    parts["pump overflow washer"] = PF * Pos(vbe - TOUCH, vy, vz) * Rot(0, -90, 0) * fittings.seal_washer(vsize)
    head = vbe - V.washer_t - 13.0
    bolt = cyl_x(V.d, head - 0.5, vbe + 11.0, vy, vz) + Pos(head, vy, vz) * Rot(0, -90, 0) * fittings.hex_prism(V.hex_af, 8.0)
    parts["pump overflow bolt"] = PF * one(bolt, "overflow bolt")


def compensator_parts(parts):
    """The boost compensator (LDA) on the bell: upper cover with the boss for the boost pipe at its rear and the stop screw under a plug,
    four cover screws, the diaphragm between two plates on the sliding pin's end with its nut, the compression spring on the star wheel,
    the nylon stroke spacer, the sliding pin with its control cone (off centre), the guide pin that reads the cone, the reverse lever on
    its pivot pin. Drawn at rest (no boost). The boost pipe: a banjo at the rear, as on the real pump, and a short pipe to where section
    9's hose starts. The black vent elbow on the bell's rear."""
    f = PF * Pos(LDA_X, 0, 0)
    uy, uz, ud, uend = LDA_UNION
    U = fittings.banjo("M10")
    ue = uend - LDA_X
    cover = grown(turned(LDA_COVER, "compensator cover"), lda_flange(LDA_COVER[0][1], LDA_FLANGE_TOP) - cyl_z(65.0, 150.0, 160.0),
                  cyl_x(ud, ue, -31.5, uy, uz + 0.5) - cyl_z(90.0, 140.0, LDA_COVER[0][1]))
    cover -= [cyl_x(tap("M10"), ue - 1, ue + 11.0, uy, uz), cyl_x(5.0, ue + 5, -20.0, uy, uz)]
    cover -= [cyl_z(hardware.metric(LDA_EARS[3]).clearance("medium"), LDA_COVER[0][1] - 1, 175.0, x, y) for x, y in lda_ear_at()]
    cover -= [cyl_z(9.6, LDA_FLANGE_TOP, 175.0, x, y) for x, y in lda_ear_at()]
    parts["pump compensator cover"] = f * one(cover, "compensator cover")
    screw = fasteners.cheese_head_screw(LDA_EARS[3], LDA_EARS[4])
    for k, (x, y) in enumerate(lda_ear_at(), 1):
        parts[f"pump compensator screw {k}"] = f * Pos(x, y, LDA_FLANGE_TOP + TOUCH) * screw
    parts["pump compensator cap"] = f * one(soft(cyl_z(2 * LDA_COVER[8][0] - 0.1, LDA_COVER[9][1] + TOUCH, LDA_COVER[8][1] - 0.4), 0.4, axis=Axis.Z, low=False), "compensator cap")
    ssize, slen, stip = LDA_STOP
    parts["pump compensator stop screw"] = f * Pos(0, 0, stip + slen) * fasteners.set_screw(ssize, slen)

    # the boost pipe's banjo on the rear boss, and the pipe round to section 9's hose
    px, pz, py1, pod, pbore = LDA_PORT
    parts["pump boost pipe washer 1"] = PF * Pos(uend - TOUCH, uy, uz) * Rot(0, -90, 0) * fittings.seal_washer("M10")
    eye_x = uend - U.washer_t - U.eye_w / 2 - 2 * TOUCH
    parts["pump boost pipe washer 2"] = PF * Pos(uend - U.washer_t - U.eye_w - 3 * TOUCH, uy, uz) * Rot(0, -90, 0) * fittings.seal_washer("M10")
    parts["pump boost pipe bolt"] = PF * Pos(uend - 2 * U.washer_t - U.eye_w - 5 * TOUCH, uy, uz) * Rot(0, -90, 0) * fittings.banjo_bolt("M10")
    run_y = 34.5
    pipe = Pos(eye_x, uy, uz) * Rot(0, -90, 0) * fittings.banjo_eye("M10")
    pipe += tube([(eye_x, uy + U.eye_od / 2 - 1.2, uz), (eye_x, run_y, pz + 1.0), (px, run_y, pz), (px, py1, pz)], 7.0, 6.0)
    pipe += cyl_y(pod, py1 - 14.5, py1, px, pz) + cyl_y(pod + 2.0, py1 - 4.0, py1 - 2.0, px, pz)             # the end the hose pushes on, as v6 had it
    pipe -= cyl_y(pbore, py1 - 12.0, py1 + 1, px, pz)
    parts["pump boost pipe"] = PF * one(pipe, "boost pipe")
    ly, lz, l0, l1, ld = LDA_VENT
    vent = soft(cyl_x(ld, l1, l0 - TOUCH, ly, lz), 1.5)
    vent += extrude(Plane(origin=(l1 + 6.0, ly - 3.0, lz - 1.5), z_dir=(0, -0.9, -0.44)) * Circle(3.2), amount=30.0)
    parts["pump compensator vent elbow"] = PF * one(vent, "vent elbow")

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
    parts["pump compensator lever pin"] = f * cyl_y(4.0, -23.5, 23.5, px, pz)
    print(f"boost compensator: diaphragm plane z {LDA_DIAPHRAGM[5][1]:.1f}, stroke {LDA_STROKE:.1f} to the spacer; the guide pin meets the cone {touch_at:.2f} "
          f"from the pin's axis at rest and {off + cr1 + (cr0 - cr1) * max(0.0, 1 - (gz - c0 + LDA_STROKE) / (c1 - c0)):.2f} at full boost")


def throttle_parts(parts):
    """Throttle shaft, two return springs on their seat, the lower plate with the tab the max-speed screw stops, the upper cable lever with
    its three lobes, the idle screw through it, the cable stud, washer and nut, the max-speed screw in its two posts, locknuts."""
    tx, ty, tr, tb, ttop, tend = THROTTLE
    shaft = cyl_z(2 * tr, tb, ttop, tx, ty) + cyl_z(hardware.metric("M8").d, ttop - 0.02, tend, tx, ty)
    parts["pump throttle shaft"] = PF * one(shaft, "throttle shaft")
    s1 = SPRING_SEAT[1]
    z0, z1, hub, (bx0, bx1, by0, by1, bz) = LEVER_PLATE
    for name, (od, wire, turns) in zip(("pump throttle spring", "pump throttle inner spring"), THROTTLE_SPRINGS):
        parts[name] = PF * Pos(tx, ty, s1 + TOUCH) * features.coil_spring(od, wire, z0 - s1 - 2 * TOUCH, turns)
    ix, iy, isize, ilen, itip = IDLE_SCREW
    hole_i = hardware.metric(isize).d + THREAD_DRAW
    plate = extrude(Pos(0, 0, z0) * (hull(Pos(tx, ty) * Circle(hub), Pos((bx0 + bx1) / 2 + 3, (by0 + by1) / 2) * Rectangle(bx1 - bx0 + 6, by1 - by0))
                                     + hull(Pos(tx, ty) * Circle(hub), Pos(ix, iy) * Circle(6.5)) + hull(Pos(tx, ty) * Circle(hub), Pos(tx, ty + 20.5) * Rectangle(11, 4.0))),
                    amount=z1 - z0, dir=(0, 0, 1))
    plate += box(bx0, bx1, by0, by1, bz, z1)                                         # the tab the max-speed screw stops, bent down
    plate += box(tx - 5.5, tx + 5.5, ty + 19.5, ty + 22.5, 96.0, z1)                  # the one on the block side [Ph]
    plate -= [cyl_z(2 * tr + 0.1, z0 - 1, z1 + 1, tx, ty), cyl_z(hole_i, z0 - 1, z1 + 1, ix, iy)]
    parts["pump throttle lever plate"] = PF * one(plate, "lever plate")
    l0, l1, corners = THROTTLE_LEVER
    ax, ay, br, bn, bbr, bbl = CABLE_STUD
    outline = Polygon(*corners, align=None)
    for r in (3.0, 2.0, 1.2):
        try:
            outline = fillet(outline.vertices(), r)
            break
        except Exception:       # noqa: BLE001  (a finish, not a fit)
            pass
    lever = extrude(Pos(0, 0, l0) * outline, amount=l1 - l0, dir=(0, 0, 1))
    lever -= [cyl_z(4.5, l0 - 1, l1 + 1, x, y) for x, y in ((-55.0, 63.0), (-68.0, -26.0), (-62.0, 45.0))]
    lever -= [cyl_z(2 * tr + 0.1, l0 - 1, l1 + 1, tx, ty), cyl_z(hole_i, l0 - 1, l1 + 1, ix, iy), cyl_z(2 * br + 0.2, l0 - 1, l1 + 1, ax, ay)]
    parts["pump throttle lever"] = PF * one(lever, "throttle lever")
    washer = fasteners.plain_washer("M8")
    wt = washer.bounding_box().max.Z
    parts["pump throttle washer"] = PF * Pos(tx, ty, l1 + TOUCH) * washer
    parts["pump throttle nut"] = PF * Pos(tx, ty, l1 + wt + 2 * TOUCH) * fasteners.hex_nut("M8")
    nut6 = fasteners.hex_nut("M6")
    n6 = nut6.bounding_box().max.Z
    stud = cyl_z(2 * br, l0 - n6 - 1.0, bn, ax, ay) + cyl_z(9.0, l1 + TOUCH, l1 + 2.0, ax, ay)
    stud += soft(cyl_z(2 * bbr, bn - 0.02, bn + bbl, ax, ay), 1.0, axis=Axis.Z)
    parts["pump throttle cable stud"] = PF * one(stud, "cable stud")
    parts["pump throttle cable stud nut"] = PF * Pos(ax, ay, l0 - n6 - TOUCH) * nut6
    parts["pump idle screw"] = PF * Pos(ix, iy, itip + ilen) * fasteners.set_screw(isize, ilen)
    parts["pump idle screw nut"] = PF * Pos(ix, iy, l1 + TOUCH) * nut6
    msize, mlen, my, mz = MAX_SCREW
    mtip = bx0 - TOUCH
    parts["pump max speed screw"] = PF * Pos(mtip - mlen, my, mz) * Rot(0, -90, 0) * fasteners.set_screw(msize, mlen)
    parts["pump max speed screw nut"] = PF * Pos(RAILS[0][0] - TOUCH, my, mz) * Rot(0, -90, 0) * fasteners.hex_nut(msize)


def timing_outline(extra=0.0):
    """The diamond cover's outline as (x, z), and its two screws."""
    tx, tz, _, _ = TIMING
    d, tilt, er, _, _ = TIMING_EAR
    ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
    at = [(tx + d * ca, tz - d * sa), (tx - d * ca, tz + d * sa)]
    return hull(Pos(tx, tz) * Circle(TIMING_COVER[0] + extra), *[Pos(x, z) * Circle(er + extra) for x, z in at]), at


def timing_cover_parts(parts):
    """The timing cylinder's two covers, two screws each: a flat diamond plate outside, on the block side one with a round cap and four ribs."""
    tx, tz, _, half = TIMING
    r, t = TIMING_COVER
    size, length = TIMING_EAR[3:]
    sk, at = timing_outline()
    sk -= [Pos(x, z) * Circle(hardware.metric(size).clearance("medium") / 2) for x, z in at]
    parts["pump timing cover outer"] = PF * one(soft(out_y(sk, -half - TOUCH, t - TOUCH), 0.7, axis=Axis.Y, high=False), "timing cover")
    cd, cend = TIMING_CAP
    inner = out_y(sk, half + t, t - TOUCH)
    ribs = [Pos(tx, 0, tz) * Rot(0, a, 0) * box(-r + 1.5, r - 1.5, half + t - 0.5, half + t + 5.0, -1.5, 1.5) for a in (12.0, 78.0, 124.0)]
    inner = grown(inner, soft(cyl_y(cd, half + t - 0.5, cend, tx, tz), 2.0, axis=Axis.Y, low=False), *ribs)
    inner -= [cyl_y(10.6, half + t, cend, x, z) for x, z in at]
    parts["pump timing cover inner"] = PF * one(inner, "timing cover")
    screw = fasteners.socket_head_screw(size, length)
    for k, (x, z) in enumerate(at, 1):
        parts[f"pump timing cover screw {k}"] = PF * Pos(x, -half - t - TOUCH, z) * Rot(90, 0, 0) * screw          # head outward, -y
        parts[f"pump timing cover screw {k + 2}"] = PF * Pos(x, half + t + TOUCH, z) * Rot(-90, 0, 0) * screw      # head toward the block


def boost_port():
    """(end, direction) of the compensator's boost connection in the engine: section 9's boost hose pushes onto it. v6's place exactly."""
    x, z, y1 = LDA_PORT[:3]
    a, b = pump_to_engine(x, 0.0, z), pump_to_engine(x, y1, z)
    return b, (b - a).normalized()


def pipe_starts():
    """What pipe_parts needs from the pump: where the delivery valves end, the return union's eye (both in the pump's frame). v6's places exactly."""
    return VALVE_END, (OUTLET[0], OUTLET[2] + BJ.washer_t + BJ.eye_w / 2 + 2 * TOUCH, OUTLET[1])


def pump_body(hub_front, nut_front):
    """The aluminium housing with its shaft, as one casting."""
    ft = FLANGE_T
    sk, studs, off = flange_outline()
    body = soft(lsec(sk, -ft, 0), 1.5, high=False)
    # ---- the round body, the casting under it, the square rear part, the upper box, the step in front of it ----
    bd, bx = BARREL
    rx0, rx1, rz0, rz1, ry = REAR_PAD
    ux0, ux1, uz, uy, zj, jy = GOV_BOX
    sx0, sx1, sy0, sy1, sz0, sz1 = FRONT_STEP
    body = grown(body, cyl_x(bd, bx, -ft + 1))
    belly = xz(BELLY, -26.0, 26.0)
    body = grown(body, soft(belly, 3.0, axis=Axis.Y))
    body = grown(body, rbox(rx0, rx1 + 1, -31.5, 31.5, -39.0, 30.0, 6.0, axis=Axis.X))
    body = grown(body, rbox(ux0, ux1, -uy, uy, 10.0, uz + 1, 4.0))
    body = grown(body, rbox(ux0 - 1.5, ux1 + 1.0, -jy, jy, uz, zj, 5.0))
    body = grown(body, rbox(sx0, sx1, sy0, sy1, sz0, sz1, 4.0, top=1.5))
    ridge = lsec(Polygon((-13.0, 40.0), (13.0, 40.0), (8.0, 56.0), (-8.0, 56.0), align=None), sx0, -15.0)          # the ridge the front plug is in [Ph]
    body = grown(body, ridge)
    # ---- the timing cylinder with the flange its covers sit on ----
    tx, tz, td, half = TIMING
    tsk, at = timing_outline(1.2)
    body = grown(body, cyl_y(td, -half, half, tx, tz), out_y(tsk, -half + 7.0, 7.0), out_y(tsk, half, 7.0))
    # ---- machined pads, both sides ----
    corners, hy, (hx, hz) = HEXPAD
    px0, px1, pz0, pz1, py, (qx, qz), qd, qend = SIDE_PLUG
    bx0, bx1, bw, bz0 = REAR_BOSS
    for s in (-1, 1):
        pad = xz(corners, *sorted((s * 10.0, s * hy)))
        body = grown(body, soft(pad, 1.0, axis=Axis.Y, low=s < 0, high=s > 0))
        if s < 0:
            body -= cyl_y(18.0, -hy - 1, -hy + 1.5, hx, hz)                                                          # a shallow round recess outside
        else:
            dish = Pos(hx, hy - 6.0, hz) * Rot(-90, 0, 0) * Cone(10.0, 16.0, 6.01, align=(Align.CENTER, Align.CENTER, Align.MIN))     # a dish on the block side
            body -= dish
        body = grown(body, rbox(rx0, rx1, *sorted((s * 20.0, s * ry)), rz0, rz1, 2.0, axis=Axis.Y))
        body = grown(body, rbox(px0, px1, *sorted((s * 20.0, s * py)), pz0, pz1, 2.0, axis=Axis.Y))
        body = grown(body, cyl_y(13.0, *sorted((s * 20.0, s * 28.5)), -34.0, -31.0))                               # flat disc low on the front
        body = grown(body, cyl_y(12.0, *sorted((s * 15.0, s * (bw + 1.0))), (bx0 + bx1) / 2, -46.0) + rbox(bx0, bx1, *sorted((0, s * bw)), bz0, -30.0, 5.0, axis=Axis.Y))
        for x, z, d in ((-99.0, 45.5, 12.5), (-82.5, 45.5, 12.5), (-90.0, 33.0, 13.0)):                              # flat cast discs under the joint
            body = grown(body, cyl_y(d, *sorted((s * 20.0, s * (uy + (2.0 if z > 40 else 0.8)))), x, z))
        # ribs: what is left standing between shallow pockets [Ph on the outer side; the block side the same]
        for x0, x1, z0, z1 in ((-75.5, -61.5, 46.0, 51.0), (-58.5, -45.5, 46.0, 51.0), (-75.5, -61.5, 34.5, 41.0), (-58.5, -45.5, 34.5, 41.0)):
            body -= box(x0, x1, *sorted((s * (uy - 2.5), s * (uy + 5))), z0, z1)
    # block side: the plug in its ring, as on the photos; outside, the inlet union takes that place
    body = grown(body, cyl_y(27.0, 20.0, 40.0, -113.0, 34.7))
    body -= cyl_y(21.0, 37.0, 41.0, -113.0, 34.7)
    body = grown(body, cyl_y(16.0, 36.0, 41.5, -113.0, 34.7), cyl_y(19.0, 30.0, 42.0, qx, qz))
    ix, iz, iface = INLET
    body = grown(body, cyl_y(27.0, -40.0, -20.0, ix, iz), cyl_y(BJ.eye_od + 2, -iface, -20.0, ix, iz))
    body = grown(body, rbox(rx0 + 2.0, bx0 + 3, -13.0, 13.0, -55.0, -34.0, 4.0, axis=Axis.Y))                          # the smaller lobe behind it
    # outer side: the big plug behind the flange, with its hexagon hole
    body -= cyl_y(22.0, -py - 1, -py + 1.0, qx, qz)
    plug = soft(cyl_y(qd, -qend, -py + 6, qx, qz), 0.8, axis=Axis.Y, high=False) - Pos(qx, -qend - 0.1, qz) * Rot(-90, 0, 0) * extrude(RegularPolygon(4.0, 6, major_radius=False), amount=4.0)
    body = grown(body, plug)
    # ---- the front plug in the ridge, the real inlet's port ----
    fp = Pos(-16.0, -0.5, 43.0) * Rot(0, 90, 0) * (fittings.hex_prism(17.0, 9.0) + cyl_z(12.0, 8.5, 11.0) - Pos(0, 0, 7.0) * extrude(RegularPolygon(2.5, 6, major_radius=False), amount=5.0))
    body = grown(body, fp)
    ex, ey, ez = TRUE_INLET
    body = grown(body, cyl_z(17.0, ez - 4, ez, ex, ey))
    body -= cyl_z(tap(BANJO), ez - 11.0, ez + 1, ex, ey)
    body -= cyl_z(tap("M6"), sz1 - 14.0, sz1 + 1, -22.0, -20.0)
    # ---- front of the flange: triangular pockets, stud holes, the pilot ring, the bearing tube with its webs, the shaft ----
    tri, depth = FLANGE_POCKET
    for a in (30 + off, 150 + off, 270 + off):
        for m in (-1, 1):
            p = [(r * math.cos(math.radians(a + m * w)), r * math.sin(math.radians(a + m * w))) for w, r in tri]
            wire = Polygon(*p, align=None)
            body -= lsec(fillet(wire.vertices(), 1.6), -depth, 1.0)
    pd, pl, pin = PILOT
    nd, nl, nt = NOSE
    ring = lsec(Circle(pd / 2) - Circle(pin / 2), -1, pl)
    body -= cyl_x(pin, -5.0, 1.0)
    tube_ = cyl_x(nd, -6.0, nl) - box(-7, nl + 1, -40, 40, nt, 40)
    webs = [Rot(a, 0, 0) * box(-5.5, pl - 2.0, -2.0, 2.0, nd / 2 - 6, pin / 2 + 1.0) for a in (60, 120, 180, 240, 300)]
    body = grown(body, ring, tube_, *webs, box(-5.5, pl - 1.0, -8.0, 8.0, nt - 4, pin / 2 + 0.5), cyl_x(SHAFT_D, nl - 1, hub_front), cyl_x(13.9, hub_front - 1, nut_front + 1.5))
    # ---- holes ----
    body -= [cyl_x(M8.clearance("medium"), -ft - 1, 1.0, y, z) for y, z in studs]
    spot = [cyl_x(18.5, -ft - 26.0, -ft, y, z) for y, z in studs]                                                   # room for the nuts behind the ears
    body -= spot
    body -= [cyl_z(tap("M5"), zj - 14, zj + 1, gx, gy) for gx, gy, _ in GOV_SCREWS if abs(gy) < 30]
    for x, z in at:
        body -= [cyl_y(tap(TIMING_EAR[3]), *sorted((s * (half + 1), s * (half - 11))), x, z) for s in (-1, 1)]
    grip = BJ.bolt_length() - BJ.stack()
    body -= cyl_y(tap(BANJO), -iface - 1, -iface + grip + 1.5, ix, iz)
    return one(body, "injection pump"), studs


def pump_parts(parts):
    hub_back, hub_front = (v - PX for v in x_extent(TIMING_CASE, "injection pump hub"))
    nut_front = x_extent(TIMING_CASE, "pump hub nut")[1] - PX
    body, studs = pump_body(hub_front, nut_front)
    angles = sorted(round(math.degrees(math.atan2(z, y)) % 360) for y, z in studs)
    print(f"injection pump: leans {CANT_DEG:.0f} degrees outward; its three ears are then at {angles} degrees in its own frame (the real flange has them at 30, 150 and 270)")
    parts["injection pump"] = PF * body
    governor_parts(parts)
    compensator_parts(parts)
    throttle_parts(parts)
    timing_cover_parts(parts)
    parts["pump housing screw"] = PF * Pos(-22.0, -20.0, FRONT_STEP[5] + TOUCH) * fasteners.socket_head_screw("M6", 12)
    nx0, nx1, nz0, nz1, nt = NAMEPLATE
    face = -REAR_PAD[4]
    plate_n = box(nx0, nx1, face - nt, face - TOUCH, nz0, nz1)
    plate_n += [cyl_y(2.4, face - nt - 0.5, face - nt + 0.1, (nx0 + nx1) / 2 + a, z) for a, z in ((5.0, nz1 - 3), (-5.0, nz0 + 3))]                 # its rivets
    parts["pump nameplate"] = PF * one(plate_n, "nameplate")

    # ---- the black distributor head, its screws, the plug in its middle, the delivery valves ----------
    kx1, kw, kz0, kz1, kr = HEAD_BLOCK
    kx0 = REAR_PAD[0] - TOUCH
    head = soft(lsec(Pos(0, (kz0 + kz1) / 2) * RectangleRounded(kw, kz1 - kz0, kr), kx1, kx0), 2.0, high=False)
    sox, saf, shex, sd, sh = SOLENOID
    head = grown(head, cyl_z(saf, kz1 - 4, kz1 + 1.5, sox, 0))
    parts["pump distributor head"] = PF * one(head, "distributor head")
    r0, r1, raf, (e0, e1, e2) = HEAD_PLUG
    plug = cyl_x(r0, e0, kx1 - TOUCH) + cyl_x(r1, e1, e0 + 0.5) + Pos(e1 + 0.3, 0, 0) * Rot(0, -90, 0) * fittings.hex_prism(raf, e1 + 0.3 - e2)
    vs, vd, vd2, vaf, (v0, v1, v2, v3) = VALVE
    holes = [cyl_x(vd + 0.6, e0 - 1, kx1 + 1, sy * vs, sz * vs) for sy in (-1, 1) for sz in (-1, 1)]
    parts["pump distributor plug"] = PF * one(plug - holes, "distributor plug")
    holder = cyl_x(vd, v0, kx1 - TOUCH) + cyl_x(vd2, v1, v0 + 0.5) + cyl_x(vd, v2, v1 + 0.01) + Pos(v2 + 0.2, 0, 0) * Rot(0, -90, 0) * fittings.hex_prism(vaf, v2 + 0.2 - v3)
    holder += cyl_x(BJ.d, VALVE_END, v3 + 0.5)
    n = 0
    for sy in (1, -1):
        for sz in (1, -1):
            n += 1
            parts[f"pump delivery valve {n}"] = PF * Pos(0, sy * vs, sz * vs) * one(holder, "delivery valve")
    black, gold = fasteners.socket_head_screw("M6", 12), fasteners.socket_head_screw("M5", 16)
    head_cut = [cyl_x(6.4, kx1 - 1, kx1 + 13.0, y, z) for y, z in HEAD_SCREWS] + [cyl_x(5.4, kx1 - 1, kx1 + 13.0, y, z) for y, z in PLATE_SCREWS]
    parts["pump distributor head"] = PF * one(head - head_cut, "distributor head")
    for k, (y, z) in enumerate(HEAD_SCREWS, 1):
        parts[f"pump head screw {k}"] = PF * Pos(kx1 - TOUCH, y, z) * Rot(0, -90, 0) * black
    for k, (y, z) in enumerate(PLATE_SCREWS, 1):
        parts[f"pump rear plate screw {k}"] = PF * Pos(kx1 - PLATE_T - 2 * TOUCH, y, z) * Rot(0, -90, 0) * gold

    # ---- stop solenoid with its terminal and boot -----------------------------------------------------
    zs = kz1 + 1.5 + TOUCH
    sol = cyl_z(sd, zs, zs + 3.0) + Pos(0, 0, zs + 2.9) * fittings.hex_prism(saf, shex, both=True) + cyl_z(sd, zs + 2.9 + shex - 0.2, zs + 17.0)
    sol += cyl_z(13.0, zs + 16.5, zs + 19.0) + cyl_z(4.0, zs + 18.5, zs + 25.0) + Pos(0, 0, zs + 19.0 - 0.01) * fittings.hex_prism(7.0, 3.0)
    parts["pump stop solenoid"] = PF * Pos(sox, 0, 0) * one(sol, "stop solenoid")
    bo, bi, bh, bih = SOLENOID_BOOT
    zb0 = zs + 19.0 + TOUCH
    boot = cyl_z(2 * bo, zb0, zb0 + bh) - cyl_z(2 * bi, zb0 - 1, zb0 + bih)
    boot += cyl_x(4.0, -bo - 22.0, -bo + 1.0, 0, zb0 + 4.0)                         # the wire, out toward the back
    parts["pump stop solenoid boot"] = PF * Pos(sox, 0, 0) * one(boot, "solenoid boot")

    # ---- the pressed steel plate on the back of the head: lifting eye, two holes for the support bracket ----
    ey, ez, er, eh = PLATE_EYE
    (my, mz), (ly, lz) = PLATE_HOLES
    lb = PLATE_LOBE
    sk = hull(Pos(ey, ez) * Circle(er), Pos(38.5, 77.0) * Rectangle(25.0, 2.0))
    sk += Polygon((23.5, 40.0), (23.5, -30.0), (8.0, -44.0), (-34.0, -44.0), (-6.0, -60.0), (ly, lz - lb + 0.2), (50.0, -40.0), (50.0, 10.0), (51.0, 44.0), (51.0, 78.0), (26.0, 78.0), align=None)
    sk += hull(Pos(my, mz) * Circle(lb), Pos(45.0, mz) * Rectangle(8.0, 32.0)) + hull(Pos(ly, lz) * Circle(lb + 0.5), Pos(40.0, lz + 14.0) * Rectangle(18.0, 4.0))
    sk -= [Pos(sy * vs, sz * vs) * Circle(vd / 2 + 0.7) for sy in (-1, 1) for sz in (-1, 1)] + [Circle(r0 / 2 + 0.6)]
    sk -= [Pos(ey, ez) * Circle(eh / 2), *[Pos(y, z) * Circle(M8.clearance("medium") / 2) for y, z in PLATE_HOLES],
           *[Pos(y, z) * Circle(2.75) for y, z in PLATE_SCREWS], hull(Pos(*HEAD_SCREWS[2]) * Circle(6.5), Pos(HEAD_SCREWS[2][0] - 9, HEAD_SCREWS[2][1] - 1) * Circle(6.5))]
    plate = lsec(sk, kx1 - PLATE_T - TOUCH, kx1 - TOUCH)
    parts["pump rear plate"] = PF * max(plate.solids(), key=lambda s: s.volume)
    if len(plate.solids()) > 1:
        print("   (rear plate: loose slivers dropped:", [round(s.volume) for s in plate.solids()], ")")

    # ---- gasket, nuts, harness bracket -----------------------------------------------------------
    plain, _, _ = flange_outline()
    gasket = plain - Circle(PILOT[0] / 2 + 1.0)
    for y, z in studs:
        gasket -= Pos(y, z) * Circle(M8.clearance("coarse") / 2)
    parts["injection pump gasket"] = PF * one(lsec(gasket, TOUCH, PUMP_GASKET_T - TOUCH), "pump gasket")
    nut = Rot(0, -90, 0) * fasteners.hex_nut("M8")
    by, bz = studs[1]                                                    # the outer stud carries the harness bracket
    rad = math.hypot(by, bz)
    far = (by + 26 * by / rad, bz + 26 * bz / rad)
    hb = hull(Pos(by, bz) * Circle(9), Pos(*far) * Circle(7)) - Pos(by, bz) * Circle(M8.clearance("medium") / 2) - Pos(*far) * Circle(3.2)
    parts["harness bracket"] = PF * one(lsec(hb, -FLANGE_T - 2.0, -FLANGE_T - TOUCH), "harness bracket")
    for k, (y, z) in enumerate(studs, 1):
        parts[f"injection pump nut {k}"] = PF * Pos(-FLANGE_T - (2.0 if k == 2 else 0.0) - TOUCH, y, z) * nut
    stud_end = E.INJ_PUMP_FACE_X - 30.0 - PX
    print(f"   flange face at X = {PX:.1f}; the studs stand {-FLANGE_T - stud_end:.1f} mm out of the flange's back (an M8 nut is 6.8); shaft through the hub "
          f"(X {PX + hub_back:.1f} to {PX + hub_front:.1f}), nut to {PX + nut_front:.1f}")

    # ---- the two unions: banjo bolt, washers ------------------------------------------------------
    washer = fittings.seal_washer(BANJO)
    wt, ew = BJ.washer_t, BJ.eye_w
    ix, iz, iface = INLET
    face = -iface                                                        # inlet, on the outer side: the stack goes toward -y
    parts["pump banjo washer 1"] = PF * Pos(ix, face - TOUCH, iz) * Rot(90, 0, 0) * washer
    parts["pump banjo washer 2"] = PF * Pos(ix, face - wt - ew - 3 * TOUCH, iz) * Rot(90, 0, 0) * washer
    parts["pump inlet banjo bolt"] = PF * Pos(ix, face - 2 * wt - ew - 5 * TOUCH, iz) * Rot(90, 0, 0) * fittings.banjo_bolt(BANJO)
    eye_y = face - wt - ew / 2 - 2 * TOUCH
    fd, fdrop, fback = FEED_PIPE
    feed = Pos(ix, eye_y, iz) * Rot(90, 0, 0) * fittings.banjo_eye(BANJO)
    feed += tube([(ix, eye_y, iz - BJ.eye_od / 2 + 1.5), (ix, eye_y, iz - fdrop), (ix - fback, eye_y, iz - fdrop)], fd, PIPE_BEND)
    feed -= cyl_y(BJ.d + 0.3, eye_y - ew, eye_y + ew, ix, iz)
    parts["fuel feed pipe end"] = PF * one(feed, "fuel feed pipe end")
    ox, oz, face = OUTLET                                                # return, on the cover's block side: the stack goes toward +y
    parts["pump banjo washer 3"] = PF * Pos(ox, face + TOUCH, oz) * Rot(-90, 0, 0) * washer
    parts["pump banjo washer 4"] = PF * Pos(ox, face + wt + ew + 3 * TOUCH, oz) * Rot(-90, 0, 0) * washer
    parts["pump return banjo bolt"] = PF * Pos(ox, face + 2 * wt + ew + 5 * TOUCH, oz) * Rot(-90, 0, 0) * fittings.banjo_bolt(BANJO)
    lda, ldd = boost_port()
    print(f"   section 9's boost hose: the connection's end is at X {lda.X:.1f}, Y {lda.Y:.1f}, Z {lda.Z:.1f}, pointing ({ldd.X:.2f}, {ldd.Y:.2f}, {ldd.Z:.2f}) (v6: 114.0, -323.5, 593.3)")


# ----------------------------------------------------------------------------- support bracket
def bracket_parts(parts):
    """A flat steel plate on the breather cover's three tall posts, bent outward at its rear edge to run along the front of the pump's rear plate."""
    top, post_d = BRACKET_POSTS
    t = BRACKET_T
    holes = [(E.SIDE_OPENING_X_V15[0] + E.SIDE_BOLTS_FRONT_V15[k][0], zr(E.SIDE_OPENING_Z_V15 + E.SIDE_BOLTS_FRONT_V15[k][1])) for k in BRACKET_HOLES]
    x0 = PX + HEAD_BLOCK[0] + TOUCH                                       # front face of the pump's rear plate
    y0 = top - TOUCH
    mid, low = (pump_to_engine(0, y, z) for y, z in PLATE_HOLES)
    ends = [Pos(x0 + 7.0, z) * Circle(7.0) for z in (418.0, 486.0)]
    foot = out_y(hull(*[Pos(x, z) * Circle(BRACKET_FOOT) for x, z in holes], *ends) + Pos(x0 + 4.0, 452.0) * Rectangle(8.0, 82.0), y0, t)
    foot -= Pos(118.0, 0, 431.0) * Rot(90, 0, 0) * Cylinder(14.0, 600.0)      # a round opening over the cover's dome [E]
    wing = Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * hull(Pos(mid.Y, mid.Z) * Circle(12.0), Pos(low.Y, low.Z) * Circle(12.0), Pos(y0 - 1.0, 452.0) * Rectangle(2.0, 82.0))
    body = grown(foot, extrude(wing, amount=t, dir=(1, 0, 0)))
    for dx, dy, sizes in ((0.0, 0.0, (6.0, 4.5, 3.0)), (t, -t, (3.0, 2.0, 1.0))):                            # the bend: outside and inside of the corner
        for r in sizes:
            try:
                new = fillet([e for e in body.edges().filter_by(Axis.Z) if abs(e.center().X - x0 - dx) < 0.05 and abs(e.center().Y - y0 - dy) < 0.05], r)
                if new.is_valid and len(new.solids()) == 1:
                    body = new
                    break
            except Exception:       # noqa: BLE001  (a finish, not a fit)
                pass
        else:
            print("   (one side of the bracket's bend is drawn sharp)")
    body -= PF * box(HEAD_BLOCK[0] - 1, HEAD_BLOCK[0] + 20, 0, HEAD_BLOCK[1] / 2 + 1.5, HEAD_BLOCK[2] - 1.5, HEAD_BLOCK[3])      # clear of the distributor head
    body -= [cyl_y(M8.clearance("medium"), y0 - t - 1, y0 + 1, x, z) for x, z in holes]
    body -= [cyl_x(M8.clearance("medium"), x0 - 1, x0 + t + 1, p.Y, p.Z) for p in (mid, low)]
    parts["pump bracket"] = one(body, "pump bracket")
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt("M8", BRACKET_BOLT, threaded=False)                    # head outward
    for k, (x, z) in enumerate(holes, 1):
        parts[f"pump bracket bolt {k}"] = Pos(x, y0 - t - TOUCH, z) * bolt
    screw = Rot(0, -90, 0) * fasteners.hex_flange_bolt("M8", 20, threaded=False)                            # head behind the pump's plate
    nut = Rot(0, 90, 0) * fasteners.hex_nut("M8")
    for k, p in enumerate((mid, low), 1):
        parts[f"pump bracket screw {k}"] = Pos(x0 - PLATE_T - 3 * TOUCH, p.Y, p.Z) * screw
        parts[f"pump bracket nut {k}"] = Pos(x0 + t + TOUCH, p.Y, p.Z) * nut
    print(f"support bracket: on the breather cover's posts at {[(round(x, 1), round(z - ZC, 1)) for x, z in holes]} (X, above the crank), its M8 x {BRACKET_BOLT} bolts "
          f"{BRACKET_BOLT - t - (-132.0 - top):.1f} mm into the block (holes 18 deep)")


# ----------------------------------------------------------------------------- lift pump
def lift_pump_parts(parts):
    """The fuel lift pump: kite-shaped flange with a six-sided opening, a wedge-shaped casting with the levers' pivot across it that runs up into a cone, the
    crimped rim, the pressed can with its cap and two pipe stubs, the hand lever, the forged arm to the camshaft; two gaskets, the spacer, two bolts."""
    face, lx, zb, half = E.LIFT_PUMP_FACE_V16
    ft = LIFT_FLANGE[0]
    g, sp = E.LIFT_PUMP_GASKET_T, E.LIFT_PUMP_SPACER
    z0 = zr(zb)
    at = Pos(lx, z0)
    bolts = [(lx + s * half, z0) for s in (-1, 1)]
    outline = at * hull(*[Pos(x, v) * Circle(r - 0.4) for x, v, r in E.LIFT_PUMP_OUTLINE_V16])
    opening = at * Polygon(*LIFT_OPENING, align=None)
    opening -= [at * Pos(s * half, 0) * Circle(8.6) for s in (-1, 1)]
    holes = [Pos(x, z) * Circle(M8.clearance("medium") / 2) for x, z in bolts]
    holed = outline - opening - holes
    parts["lift pump gasket 1"] = one(out_y(holed, face - TOUCH, g - 2 * TOUCH), "lift pump gasket")
    parts["lift pump spacer"] = one(out_y(holed, face - g - TOUCH, sp - 2 * TOUCH), "lift pump spacer")
    parts["lift pump gasket 2"] = one(out_y(holed, face - g - sp - TOUCH, g - 2 * TOUCH), "lift pump gasket")
    yf = face - 2 * g - sp                                               # inner face of the pump's flange
    ya = yf - LIFT_OUT
    # the casting, sculpted: flange, wedge, neck, cone (heights from the studs)
    s = C.Casting((lx - 48, ya - 46, z0 - 48), (lx + 48, yf + 3, z0 + 50), 0.7)
    circles = [(lx + x, z0 + v, r - 0.4) for x, v, r in E.LIFT_PUMP_OUTLINE_V16]
    from scipy.spatial import ConvexHull
    import numpy as np
    P = np.array([(x + r * math.cos(k * math.pi / 24), z + r * math.sin(k * math.pi / 24)) for x, z, r in circles for k in range(48)])
    s.add(C.prism("Y", [tuple(P[k]) for k in ConvexHull(P).vertices], yf - ft, yf + 2))
    bw, bout, b0, b1 = LIFT_BODY
    y1, y2 = yf - ft + 2, yf - bout
    s.add(C.hull([(lx + a * w, y, z0 + v) for a in (-1, 1) for w, y, v in ((bw + 2.5, y1, b0 - 3), (bw + 2.5, y1, 15), (bw - 1, y2, b0 + 4), (bw - 1, y2, 4), (bw - 1, ya, 16), (bw, yf - 20, b0 - 1))], round=3.0), blend=4)
    s.add(C.rod((lx, ya, z0 + 2), (lx, ya, z0 + 16), 14.5, 16.0), blend=5)
    s.add(C.rod((lx, ya, z0 + 11), (lx, ya, z0 + 36), 16.0, 35.0), C.rod((lx, ya, z0 + 35), (lx, ya, z0 + 41), 35.0, 35.8), blend=4)
    s.add(C.hull([(lx + a * 7, y, z0 + v) for a in (-1, 1) for y, v in ((yf - 3, 26), (yf - 3, 5), (ya + 8, 26), (ya + 8, 5))], round=2.0), blend=5)             # web from the flange's top to the cone
    pout, ph, pd, pl = LIFT_PIVOT
    s.add(C.rod((lx - pl + 1, yf - pout, z0 + ph), (lx + pl - 1, yf - pout, z0 + ph), pd / 2 + 1.2, round=1.0), blend=2.5)
    s.add(C.rod((lx - 17, ya + 8, z0 + 14), (lx - 17, ya + 8, z0 + 27), 4.5), C.rod((lx + bw - 2, yf - pout - 13, z0 - 2), (lx + bw + 2, yf - pout - 13, z0 - 2), 3.2), blend=1.5)
    s.soften(concave=2.0, convex=0.9)
    body = s.solid(simplify=0.02).largest()
    body = body - box(lx - 60, lx + 60, yf - TOUCH, yf + 10, z0 - 70, z0 + 70)
    body = body + Pos(lx, ya, z0) * one(revolve(Plane.XZ * Polygon(*((0, 36.5),) + LIFT_PROFILE[6:], align=None), Axis.Z), "lift pump can")
    (h1, k1), (h2, k2), sd = LIFT_STUBS
    for h, back in ((h1, k1), (h2, k2)):
        body = body + [cyl_x(sd, lx - back, lx - 6, ya, z0 + h), cyl_x(sd + 2.5, lx - back + 28.0 - (0 if h > 70 else -11.0), lx - 8, ya, z0 + h)]
        body = body - cyl_x(sd - 2.0, lx - back - 1, lx - back + 14, ya, z0 + h)
    # the pivot pin, and the hand lever on its rear end: a pressed strip, its end twisted flat, a red cap on it
    body = body + cyl_x(9.0, lx - pl - 3.0, lx + pl + 1.0, yf - pout, z0 + ph)
    hl, hw, hdeg, ht = LIFT_HAND
    place = Pos(lx - pl - 1.0, yf - pout, z0 + ph) * Rot(hdeg, 0, 0)     # local: -y out along the lever, z across it, x its thickness
    strip = Pos(-(hl * 0.3), 0) * Rectangle(hl * 0.6, hw) + Circle(hw / 2 + 2.0)
    lever = place * extrude(Plane(origin=(0, 0, 0), x_dir=(0, 1, 0), z_dir=(-1, 0, 0)) * strip, amount=ht, dir=(-1, 0, 0))
    a = loft([Plane(origin=(-ht / 2, -hl * d, 0), x_dir=(math.sin(math.radians(q)), 0, math.cos(math.radians(q))), z_dir=(0, -1, 0)) * Rectangle(w, ht) for d, q, w in ((0.59, 0.0, hw), (0.70, 25.0, hw - 1), (0.82, 62.0, hw - 2.5), (0.92, 85.0, hw - 4), (1.0, 88.0, hw - 5))])
    body = body + [lever, place * a, place * Pos(-ht - 0.4, -hl * 0.33, 0) * Box(1.6, 9.0, 3.4)]
    cl, cr = LIFT_CAP
    cap = Pos(-ht / 2, -hl - cl / 2 + 11.0, 0) * Rot(90, 0, 0) * Cylinder(cr, cl)
    cap = fillet(cap.edges().filter_by(GeomType.CIRCLE), 2.0)
    parts["fuel lift pump lever cap"] = C.MeshSolid((C.to_manifold(place * cap) - C.to_manifold(place * a).minkowski_sum(C.to_manifold(Box(0.06, 0.06, 0.06)))).as_original())
    # the opening, then the arm in it
    body = body - out_y(opening, yf + 1, ft - 1.0)
    body = body - box(lx - bw + 3.5, lx + bw - 3.5, yf - 34.0, yf, z0 + b0 + 5.0, z0 + b1 - 4.0)
    ad, points, bend = LIFT_ARM
    arm = tube([(lx, yf + d, z0 + h) for d, h in points], ad, bend)
    body = body + arm
    body = body - [cyl_y(M8.clearance("medium"), yf - ft - 1, yf + 1, x, z) for x, z in bolts] - [cyl_y(19.5, yf - ft - 14, yf - ft, x, z) for x, z in bolts]     # seats for the bolts' flanges
    parts["fuel lift pump"] = body.largest()
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt("M8", 30, threaded=False)
    for k, (x, z) in enumerate(bolts, 1):
        parts[f"lift pump bolt {k}"] = Pos(x, yf - ft - TOUCH, z) * bolt
    ecc = E.CAMSHAFT_Y - 19.9 - 2.9
    print(f"lift pump: on the block's v16 face at Y {face:.1f}, its flange {face - yf:.1f} further out, its can's axis at Y {ya:.1f}; its bolts {30 - ft - 2 * g - sp:.1f} mm into the block; "
          f"the arm's side toward the camshaft at Y {yf + points[-1][0] + ad / 2:.1f}, the eccentric comes out to {ecc:.1f}")
    return lx, ya


# ----------------------------------------------------------------------------- pipes
def pipe_parts(parts, valve_end, outlet_eye):
    vs = VALVE[0]
    nut = fittings.union_nut(BANJO, PIPE_D, clearance=0.3)               # M12 x 1.5 at both ends [C: 17 mm nuts]
    nl = BJ.nut_l
    top_thread = up(E.INJECTOR_L_V14)                                        # end of the injector's thread, up its line
    nut_z = top_thread - NUT_ON_INJ
    t_inj = E.INJECTOR_THREAD_V14[1]                                       # v9: a 17 mm nut on the injector's own, larger thread
    inj_nut = cyl_z(16.4, 0, 2.5) + Pos(0, 0, 2.49) * fittings.hex_prism(17.0, BJ.nut_l - 2.5) - cyl_z(t_inj + 0.3, -1, BJ.nut_l - 3.0) - cyl_z(PIPE_D + 0.2, -1, BJ.nut_l + 1)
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
        body = f * Pos(0, 0, nut_z) * inj_nut + f * cyl_z(BJ.d - 1.4, top_thread + 0.2, nut_z + nl - 2.5)          # the injector end: nut, the pipe's nipple inside it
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
        (cd, (syd, szd), xrd, std, via), (cl, (syl, szl), xrl, stl, vial) = direct, longer
        gd = Vector(*gather)
        bent = [Vector(*p) for p in via] if via else []
        bent_l = [Vector(*p) for p in vial] if vial else []
        body_d, v0d, t0d = ends(cd, syd, szd)
        body_l, v0l, t0l = ends(cl, syl, szl)
        qd, turn_d = neck_corner(E.CYL_X[cd - 1], bent[-1] if bent else gd, std)
        run = ((bent[0] if bent else qd) - gd).normalized()              # the line the pair climbs on
        right = Vector(run.Y, -run.X, 0).normalized()
        below = right.cross(run) * (1 if right.cross(run).Z < 0 else -1)
        off = right * math.cos(math.radians(beside)) + below * math.sin(math.radians(beside))
        gl = gd + off * PIPE_GAP
        hl = gl + run * shared
        ql, turn_l = neck_corner(E.CYL_X[cl - 1], bent_l[-1] if bent_l else hl, stl)
        for cyl, body, points, turn in ((cd, body_d, [v0d, Vector(xrd, v0d.Y, v0d.Z), gd, *bent, qd, t0d], turn_d),
                                        (cl, body_l, [v0l, Vector(xrl, v0l.Y, v0l.Z), gl, hl, *bent_l, ql, t0l], turn_l)):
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
    zb = up(E.INJECTOR_BANJO_V14[0])
    wt, ew = BJ6.washer_t, BJ6.eye_w
    flat = -(r - 0.8)                                                    # the spot face on the injector, in its frame
    ye = flat - wt - ew / 2 - 2 * TOUCH
    ca, sa = math.cos(math.radians(hang)), math.sin(math.radians(hang))
    eye = Rot(90, 0, 0) * fittings.banjo_eye(E.INJECTOR_BANJO_V14[1])
    washer = Rot(90, 0, 0) * fittings.seal_washer(E.INJECTOR_BANJO_V14[1])
    bolt = Rot(90, 0, 0) * fittings.banjo_bolt(E.INJECTOR_BANJO_V14[1])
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
          f"spill banjos {up(E.INJECTOR_BANJO_V14[0]):.1f} up the injector line")


GROUPS = {"pump": pump_parts, "bracket": bracket_parts, "lift": lift_pump_parts, "pipes": lambda parts: pipe_parts(parts, *pipe_starts())}


def build(folder, groups):
    parts = {}
    for g in groups:
        GROUPS[g](parts)
    coarse = ("injection pump", "pump governor cover", "pump compensator cover", "pump distributor head", "fuel lift pump", "pump bracket", "spill return pipe")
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



def assembly(folder):
    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"injection pump": "#b4b8bd", "pump distributor head": "#26282b", "pump distributor plug": "#7d8288", "pump head screw": "#1f2123", "pump rear plate screw": "#c9a44a",
              "pump housing screw": "#5d5648", "pump overflow bolt": "#8f959b", "pump overflow washer": "#c8743c", "pump boost pipe": "#8d9399", "pump boost pipe bolt": "#c9ccd1",
              "pump boost pipe washer": "#c8743c", "pump compensator vent elbow": "#1f2123", "pump governor cover": "#a9adb2", "pump governor cover screw": "#c9a44a", "pump full load screw": "#c9a44a",
              "pump compensator cover": "#c2c5c9", "pump compensator screw": "#c9b27a", "pump compensator cap": "#cfc6a8", "pump compensator stop screw": "#2f3134",
              "pump compensator diaphragm": "#1f2123", "pump compensator lower plate": "#8d9399", "pump compensator upper plate": "#8d9399",
              "pump compensator nut": "#c9ccd1", "pump compensator spring": "#3d4246", "pump compensator star wheel": "#c9a44a", "pump compensator spacer": "#e8e2d0",
              "pump compensator pin": "#d5d8dc", "pump compensator guide pin": "#d5d8dc", "pump compensator reverse lever": "#8d9399", "pump compensator lever pin": "#55595e",
              "pump throttle shaft": "#8d9399", "pump throttle inner spring": "#55595e", "pump throttle lever plate": "#c9a44a", "pump throttle washer": "#c9ccd1",
              "pump throttle nut": "#c9ccd1", "pump throttle cable stud": "#c9ccd1", "pump idle screw": "#c9a44a", "pump max speed screw": "#c9a44a",
              "pump timing cover": "#9aa0a4", "pump timing cover screw": "#c9a44a", "pump nameplate": "#1f2123", "pump stop solenoid boot": "#1f2123",
              "pump throttle lever": "#c9a44a", "pump throttle spring": "#3d4246",
              "pump delivery valve": "#8d9399", "pump stop solenoid": "#a3a196", "pump rear plate": "#b5ad8c", "injection pump gasket": "#6fa8a0",
              "injection pump nut": "#c9a44a", "harness bracket": "#8d9399", "pump banjo washer": "#c8743c", "pump inlet banjo bolt": "#c9ccd1",
              "pump return banjo bolt": "#c9ccd1", "fuel feed pipe end": "#8d9399", "pump bracket": "#232528", "pump bracket bolt": "#c9a44a",
              "pump bracket screw": "#c9a44a", "pump bracket nut": "#c9a44a", "fuel lift pump": "#c2c5c9", "fuel lift pump lever cap": "#c8262b", "lift pump gasket": "#6fa8a0",
              "lift pump spacer": "#3d3a36", "lift pump bolt": "#c9a44a", "injector pipe": "#c9ccd1", "pipe clip": "#b9b08a", "spill return pipe": "#1f2123",
              "spill banjo bolt": "#c9ccd1", "spill washer": "#c8743c"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "fuel.fsass").write_text(json.dumps({"name": "300Tdi fuel v9", "parts": rows}, indent=1))



def main(folder, args):
    groups = [a for a in args if a in GROUPS]
    if groups:
        build(folder, groups)
        return 0
    if "check" not in args:
        build(folder, GROUPS)
    assembly(folder)
    _, problems = export.check(folder)
    for sec in sorted(d for d in ENGINE.iterdir() if d.is_dir() and d.name[:2].isdigit() and not d.name.startswith("08")):
        done = [v for v in sec.iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
        if done:
            other = max(done, key=lambda v: int(v.name[1:]))
            print(f"\nagainst {sec.name} {other.name}:")
            problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE, sys.argv[1:]))
