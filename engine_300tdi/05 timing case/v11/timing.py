"""300Tdi engine, section 5, version 11: timing gear housing, belt, gears, tensioner, idler, front cover and front oil seals.

    python "engine_300tdi/05 timing case/v11/timing.py"            everything, then the checks
    python "engine_300tdi/05 timing case/v11/timing.py" cover      only the front cover with its bolts, bearing, seal and the plate over the pump gear, no checks
    python "engine_300tdi/05 timing case/v11/timing.py" housing    only the housing casting, no checks
    (CASTING_COARSE=1 in the environment: a quick coarse grid while shaping)

What changed from v10: the two castings are sculpted (skin.py, partlib.casting): ribs that melt into walls, drafted posts, soft pockets; the machined
faces, bores and holes are cut into them exactly as before. No hole, bore, axis or mating face moved. Every other part is v10's.
    cover      read off a photo of its front and one of its back laid flat by the bolt holes. The raised face runs round the pump as an arc, so the
               flange has flat corners at bolts 1 and 13; ribs and fins 3.2 mm at their edge, thicker at the root; the hollow boss is a cone with a
               machined ring and a small tube for the thread; a round stub on the top edge; the caster's three sunken hexagons and arrow. Behind:
               a deep ring round the pump opening, the wide cone under the tower, the hollow of the tensioner's dome, four webs in the hollow
               boss, the drain pocket behind the wading plug's hole, the casting number HRC 2914.
    housing    read off three photos of it from behind, on the block (block/08, 23, 25). The platform on top is a frame 60 mm wide (v10: 54) whose
               edge drops in two straight slopes to the middle; its rear wall is a deep beam, and under that is a recess crossed by three ribs;
               a second recess with one rib lies below the pump. The far end is well rounded behind. Below, a front and a rear plate with an open
               channel and one rib between them run down to a foot like an open box (v10: loose bars and wedges). The cover bolts' lugs are half
               round with domed ends. Three small blind holes in the pump's ring.
    not moved  the photos put some things elsewhere, and they were left: the pump's axis about 15 mm further out and 5 higher, the housing's bolts 1
               and 2 about 14 mm further out and 7 to 13 higher, the platform's top 8 to 10 mm lower (299 above the crank, not 308).
    guesses    how deep the two recesses are, the thickness of the walls, everything inside the tray but the outline (no photo of it bare).

What changed in v10 (still in, but for the castings' surfaces), from v9: the front cover (ERR7146) is drawn again from photos of the bare part. Five photos
(four of the front, one of the back; reference/photos/front cover) were solved together for their cameras
on the fourteen bolt holes, 1 to 3 px in 1000, and the features measured through them.
    face       nearly flat, 10.5 mm off the joint, with a step 2 mm higher over the camshaft gear and the
               tensioner (v6 to v9 had a deck 24 mm high with a 45 degree shoulder: wrong; nothing inside
               needs the room, only the tensioner bolt stands proud of the joint, under the round dome).
    tower      a flared root 108 across, a plain cylinder 49 across up to 84 mm off the joint (v9: a cone that
               ended at 49), eight tall fins that run on as thin ribs. The bearing sits in it (the
               catalogue: the cover "includes the fan pulley bearing"); the fan hub's shaft (cooling v7) runs in that.
    bulge      the big hollow boss between holes 10, 11 and 14, 44 mm tall, with a tapped hole on top.
    pump       the opening has a raised ring with three ears for the bolts, and the plate has the same three ears; its bolts are the catalogue's M8 x 25 (v9: M6 x 12).
    rim        a thin flange with a rounded shoulder; recessed corners at holes 7 and 8; the wading plug's boss.
    bolts      which length goes where is read off a photo of the cover with its bolts laid out, and fits
               the catalogue's counts: 1 = 25; 4, 5, 7, 11, 12 = 35; 6, 13 = 40; 2, 9 = 50; 3, 8 = 100;
               10, 14 = 110. Post heights from the photos: 9, 14, 13.5, 24.5, 13, 23 mm for those lengths (the 40s look 1 mm taller in the photos; hole 6 is right behind the crank pulley).
    scale      in the photos the fan tower, the pump opening and the dome all lie about 5 % further from the crank
               than the belts, the gears and his photo 8 put them, so the pattern of the joint's bolt holes (traced from a
               photo, +/- 5) is probably that much too large. The holes stay (the housing, the gasket and the
               block share them); the features stand on the gears' and the fan's own axes, others scaled by 0.95.
What changed in the housing (ERR4664): the ribbed platform on top, which v1 to v9 left out (two photos: a new engine in its
crate, a bare engine on a blue floor), and the joint's outline, a real arc at the far end and fuller over the camshaft gear.
The other parts are v9's.

What changed in v9 (still in, but for the cover), from v8 (the geometry audit of 2026-12-21: his walk-round video and the blue-floor photos):
only the front cover's face over the pump gear.
    plate      a plain flat black disc 78 across (v8: 82 with three ears and a raised middle), its
               three bolts on a 39.7 mm circle, so each stands on the disc's edge in a half notch, on
               a small round boss of the cover (v8: 46.5; the video's circle through the three bolts).
    cover      the round land under the plate ends just outside it (v8: 70 radius, a big flat disc that
               hid the ribs), so the ribs run right up to the plate as they do on the real cover, with two
               more of them. The opening under the plate is 64 across (v8: 70), to leave metal at the bolts.
Everything else is v8's; its files are copied.

What changed in v8 (still in), from v7 (his walk-round video of 2026-12-12, reconstructed with COLMAP and lined up
with the model on the rocker cover screws and the pump gear's access plate bolts; tools/videofit.py):
only the fan pulley's tower on the front cover, again.
    fan tower  its spindle moves from (Y -93, 199 above the crank) to (Y -101, 174). The fan hub's
               four bolts and the end of its threaded nose, each found in four or five frames
               from 330 mm apart, put the hub's axis at Y -101 +/- 3, 174 +/- 6 above the crank,
               and the pulley's rim agrees. v7 had followed two single photos whose camera fits
               were loose; the video shows the water pump, the fan and the alternator all lower
               than those photos said (cooling v5). The tower now stands almost on the camshaft
               gear's centre (8 mm off it), on the land over that gear. The cover's ribs radiate
               from the tower's new place.
Nothing else moved. Checked against the newest finished version of every other section.

What changed in v7 (still in), from v6: the fan tower moved to (-93, 199) from the photo check
of 2026-12-10 (undone by v8 above).

What changed in v6 (still in), from v5: the outside of the front cover, for the look of the real casting (his two
photos of his own engine from the front, the photo of a new engine in its crate, the two photos of
a bare engine on a blue floor). Nothing inside moved, and no interface: the joint, all fourteen
bolts and where their heads seat, the fan pulley's spindle, the crank opening and its seal, the
pump opening and its three bolts are where they were.
    cover     v5 was a flat lid 11 mm deep with flat strips for ribs. The real cover has depth:
              it stands well forward over the pump gear and the camshaft gear and drops back
              round the crank, where the pulley's rim runs close to it. Now a raised deck
              (24 mm above the joint) covers the upper part, with a 45 degree shoulder down to
              the edge, a rounded edge where the shoulder meets the deck, and a dish round the
              crank with a flank that eases off toward the deck. A low round land stands over
              each of the two big gears; the plate over the pump gear sits on one, the fan
              pulley's tower stands on the other (its spindle is where it was). The 110 mm bolt
              inside the outline sits in a pocket in the deck. The ribs run the same lines as
              before but now follow the surface: across the deck, down the shoulder to the bolt
              posts, down the dish's flank and over the low face. How high the deck really
              stands is an estimate: the bolt lengths (the 50 mm bolts' posts are 26 mm above
              the joint) and the photos' wide shoulder both ask for depth.
    plate     the plate over the pump gear is black pressed steel with a raised middle, as on
              his engine and the new engine (v5: a flat bright disc).
    gone      the round pad in front of the timing tensioner (it would lie in the dish's flank).
Checked against block v13, crank train v5, valve gear v4, head v7, oil system v4, fuel v3 and
ancillaries v1 (cooling v3 checks itself against this folder).

What changed in v5 (still in), for the fuel system (section 8): the face the injection pump bolts to is
level with the housing's back (tdi300.INJ_PUMP_FACE_X), a low pad instead of a drum standing
14 mm behind it. A photo of a rebuilt engine from the cam side shows the pump's flange close up
against the housing, and the pump's own shaft (flange face to hub, sellers' photos) only reaches
the gear from there. The three studs are set 9 mm into the housing (was 12, the wall is thinner
here now). (v5 itself was checked against block v11 and head v5.)

What changed in v4 (still in), from v3: the two castings are redrawn to look like the real ones (sellers' photos of
a new housing ERR4664 from both sides and of a new cover ERR7146; LandyZone 90479, 90481, 92518).
    housing   its floor is against the block: 2 mm in front of the gasket's plane, with the gasket
              face a raised land (v1 to v3 had the floor 13 mm forward, standing off the block on
              its bolt bosses with a gap behind it). The tray is 57 mm deep, as the photos show.
              Rounded inside where the floor meets the wall, true round bolt lugs and columns,
              the cast oil passage as a rounded ridge, feet that run up into the wall. The
              injection pump's mounting face stands 14 mm behind the gasket plane on a drum (the
              photo of the back shows it proud; how far is an estimate).
    bolts     the housing bolts sit as their lengths ask: the 25s on the floor and the thin
              lugs, the 35s on low bosses, the two 80s on columns almost as tall as the tray.
    cover     a dished cover with a rounded edge, a post under every bolt head, and the ribbed
              tower in front of the camshaft that carries the fan pulley's bearing.

What changed in v3 (still in), all in the housing and all for the oil system (section 6; the numbers are
in tdi300.py, section 6, and the pump's own parts are in "06 oil system"):
    pump      the rotor pocket is 85 mm across (was 76) and 2.6 mm off the crank's centre, as a
              rotor pump's has to be; the pump body stops 3 mm short of the housing's back face,
              where the seven-screw cover plate goes on (v2 had a round recess); seven screw holes.
    relief    a column beside the pump body with the relief valve's bore, plug end down.
    inlet     a chamber under the pump body, open to the sump (the floor of the belt case bulges
              6 mm forward round it), with a boss for the bore the pick-up pipe pushes into and
              the hole for its one bolt.
    sump      the five sump bolt holes are deeper (the M8 x 16 screws reach 12 mm in).

What changed in v2 (still in): what the parts ledger (engine_300tdi/ledger) showed missing or wrong. The
catalogue gives the parts and how many; which hole takes which bolt is NOT in any source found,
so the tables HOUSING_BOLT_L and COVER_BOLT_L are choices that fit the geometry.
    bolts     housing bolts are 2 x 80, 3 x 35 and 5 x 25 mm (v1: all 30 or 35); cover bolts are
              1 x 25, 5 x 35, 2 x 40, 2 x 50, 2 x 100 and 2 x 110 (v1: 25, 100 and 110 only). Only
              four cover bolts go through into the block (v1: five). The housing and the cover
              have lugs, columns and pockets to suit each length.
    camshaft  the gear is held as the catalogue draws it, and exactly like the injection pump's
              (it is the same gear, ERR3545): a hub behind the gear on the camshaft's nose,
              located by a dowel pin; a retaining plate (ERR2216) in front; three screws through
              plate and gear into the hub. v1 had the hub's flange in front and a key.
    pins      two locating pins between housing and block (the catalogue has four; where the
              other two go is not known) and two between cover and housing.
    small     the gasket under the pump access plate, the sealing washer round the cover bolt
              inside the housing, the washer under the tensioner bolt.

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side, which is the viewer's right from the front), Z up,
crank axis at Z = CRANK_Z. The 2D tables below are (Y, Z above the crank). The generator ends with
partlib's check of this folder and with a check of its parts against the other sections' newest
folders (named in the first lines of the code).

What is in it
    housing   the aluminium timing gear housing (the manual's "timing belt rear cover"): a tray
              bolted to the block's front face that carries the crank and camshaft seals, the
              tensioner, the idler, the injection pump (on three studs, behind its far end) and,
              round the crank, the body of the oil pump. Its gasket, ten bolts and pump studs.
    drive     crank gear (24 teeth) with its O-ring, camshaft gear and injection pump gear (48
              each) with their hubs, bolts and plates, the 118-tooth belt, the tensioner and the
              idler. The belt is laid round the gears as a real one lies: the generator turns the
              tensioner on its eccentric until the belt is exactly 118 teeth long, and every gear
              tooth sits in a belt gap. CRANK_DEG turns the whole drive.
    cover     the front cover with its gasket, fourteen bolts, the dust seal round the crank
              pulley and the plate over the injection pump gear.

Where the numbers come from (tdi300.py marks: [M] manual, [C] catalogue, [P] photo, [U] owner, [E] estimate)
    manual    10 housing bolts, 14 cover bolts, 3 pump nuts, which seal is where, how each gear is held
    catalogue belt 118 teeth x 9.525 mm x 30 mm; crank seal 57 x 71 x 9.5; tensioner pulley 64.5 x 35
    photos    photo_trace.py in the v1 folder: gear and pulley positions, housing outline, every bolt
              position, pump opening, pads, the cover's bosses. +/- 5 mm.
Still not real: every wall thickness and every size along the engine (how deep the housing and
the cover are, where the belt runs, gear widths); the rib patterns (in the right places, not
counted); tooth shape (a plain trapezoid); the tensioner (drawn as an eccentric on its bolt with
an arm for the torque wrench: the manual gives the method, the catalogue's drawing shows a pulley
on a plate with a square hole, and its bolt and the idler's stud are not the catalogue's lengths);
the oil pump pocket, relief valve bore and inlet (sizes are estimates; the pump parts are in section 6);
which bolt length goes in which hole (see above); what the fan hub and the belt tensioner on
the cover look like (bosses only).
"""
import importlib.util
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
ENGINE = next(p for p in HERE.parents if (p / "tdi300.py").is_file())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ENGINE))
sys.path.insert(0, str(ENGINE / "tools"))
from build123d import *  # noqa: E402,F401,F403
from shapely.geometry import LineString, Point as SPoint, Polygon as SPolygon  # noqa: E402
from shapely.ops import unary_union  # noqa: E402
from partlib import casting, export, fasteners, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402
import skin  # noqa: E402

BLOCK = ENGINE / "01 block" / "v13"

# ----------------------------- PARAMETERS (mm) -----------------------------
CRANK_DEG = 0.0             # crank angle shown, 0 to 720 (keep it the same as the crank train's and the valve gear's)
# timing gear housing
FLOOR = (234.5, 240.5)      # [P] the wall behind the gears: its back and front surface along the engine. The back is 2 mm in front of the gasket's plane (the photo of the back: the gasket face is a low raised land)
WALL_T = 6.0                # [E] outer wall of the tray
WALL_IN = 1.0               # [P] the wall's outer face is this far inside the line of the cover bolts: the bolts are in lugs outside it
LAND_W = 7.0                # [P] width of the raised gasket land round the edge of the back
RAIL_OUT = 7.5              # [P] the cover joint face reaches this far outside the line of its bolt holes
RAIL_IN = 6.5               # [P] and this far inside
LUG_D = 18.0                # [P] lug round each joint hole
LUG_L = 30.0                # [E] length of those lugs back from the joint (the 35 to 50 mm cover bolts go up to 24 mm into them)
CORNER_R = 10.0             # [P] corners of the outline
PUMP_END_R = 101.0          # [P] the far end is an arc round the pump shaft
BAND_W = 16.0               # [P] width of the face that sits on the block (the gasket's width)
BOSS_D = 20.0               # [E] bosses round the housing bolts
COLUMN_D = 17.0             # [E] columns the long cover bolts pass through
HOUSING_BOLT_L = (35, 25, 25, 35, 35, 25, 25, 80, 80, 25)   # [C+E] length of housing bolts 1 to 10: the catalogue has 2 x 80, 3 x 35, 5 x 25; which is where is a choice (the two long ones on the low lugs each side of the crank, where its drawing shows one, and where their heads clear the cover joint)
HOUSING_SEAT = {25: FLOOR[1], 35: FLOOR[1] + 10.0, 80: FLOOR[1] + 55.0}   # [E] where each length's head seats along the engine: on the floor or a thin lug, on a low boss, on a tall column (each reaches 16.5 into the block)
HOUSING_PIN_IN = (6.0, 8.0)  # [E] the housing's locating pins: how far into the block, how far into the housing
RIB_T = 4.0                 # [P] ribs on the floor of the tray
RIB_H = 5.0                 # [E] their height
PUMP_BORE = 64.0            # [P] opening the injection pump's nose comes through
PUMP_RING_D = 102.0         # [P] raised ring round that opening
PUMP_RING_H = 3.0           # [E]
PUMP_FACE_X = E.INJ_PUMP_FACE_X   # [P] where its face is along the engine: level with the housing's back (v1 to v4: 218.5, on a drum 14 mm behind the gasket plane)
PUMP_STUD_L = (30.0, 9.0)   # [C+E] pump studs TE108061 (M8 x 30): length standing out of the back, length in the housing
CAM_BOSS_D = 84.0           # [P] boss that holds the camshaft seal (the photo shows 67 at its mouth)
CAM_BOSS_X = 256.0          # [E] its front face
CAM_PAD = (124.0, 52.0, 246.5, 3.0)       # [P] oval pad round the foot of that boss (the photos show the seal in an oblong surround): across, height, front face, how far its middle is above the cam axis
THRUST_POCKET = (116.0, 44.0, 242.5)      # [E] pocket in the back under that pad for the camshaft's thrust plate and its two bolt heads: across, height, how far forward it reaches
CRANK_BOSS_D = 86.0         # [P] boss that holds the crank seal (78 at its mouth)
CRANK_BOSS_X = 263.0        # [E] its front face
OIL_PUMP_BODY_D = 112.0     # [P] oil pump body round the crank, on the back of the housing (the cover plate is about 110 across)
OIL_PUMP_POCKET = E.OIL_PUMP_POCKET  # [E] rotor pocket: diameter, depth (tdi300, section 6)
OIL_PUMP_PLATE_T = E.OIL_PUMP_PLATE[1]   # [E] the pump body stops this far short of the housing's back face: the cover plate's thickness
IDLER_PAD_D = 42.0          # [P] machined pad the idler stands on
TENSIONER_PAD_D = 46.0      # [P] pad the tensioner sits on (an oval 50 x 57 in the photo; round here, kept clear of the bolt beside it)
PAD_X = 258.0               # [E] face of both pads
SUMP_FLANGE_T = 12.0        # [E] thickness of the housing's part of the sump joint
SUMP_HOLE_DEPTH = 13.5      # [E] depth of the five sump bolt holes in the housing (right through its two feet)
OIL_PASSAGE = ((-164.9, 48.7), (-125.0, 46.0), (-114.0, 26.3), (-52.0, 12.0))   # [P] cast oil passage on the floor of the tray (bend moved 6 mm to clear the bolt above it; the last point joins it to the pump body)
OIL_PASSAGE_D = 14.0        # [P] its width
OIL_PASSAGE_UP = 1.5        # [P] its middle is this far in front of the floor: a rounded ridge, as in the photo
KIDNEY = ((-166.0, 60.0), (-167.9, 78.7), (-159.0, 95.2), (-141.6, 104.0), E.FRONT_OIL_PORT)   # [P] kidney slot in the back face: the oil way into the block
KIDNEY_W = 13.0             # [P]
# how the face on the block runs, as lines the band follows (through the bolts that hold it)
BAND_LEFT = (E.HOUSING_BOLTS[0], (-160.0, 226.0), E.HOUSING_BOLTS[1], (-188.0, 168.0), E.COVER_BOLT_INSIDE, (-192.0, 105.0), E.COVER_JOINT_HOLES[9],
             (-178.0, 24.0), E.HOUSING_BOLTS[7], E.HOUSING_BOLTS[9], E.COVER_JOINT_HOLES[7], (-84.0, -82.0))
BAND_RIGHT = (E.HOUSING_BOLTS[0], E.COVER_JOINT_HOLES[2], (-6.0, 196.0), E.HOUSING_BOLTS[6], E.COVER_JOINT_HOLES[4], E.HOUSING_BOLTS[2], (46.0, 70.0),
              (78.0, 12.0), E.HOUSING_BOLTS[8], (98.0, -82.0))
TONGUE = ((-190.0, 122.0), (-130.0, 136.0), (-112.0, 136.0), (-60.0, 112.0), (-58.0, 92.0), (-112.0, 50.0), (-150.0, 32.0), (-190.0, 60.0))   # [P] the gasket's inner tongue round three bolts and the kidney
# ribs on the floor of the tray, as lines [P, representative]
RIBS = (((-94.9, 179.1), (-123.2, 245.2)), ((-94.9, 179.1), (-40.0, 236.0)), ((-94.9, 179.1), (-24.0, 172.0)), ((-94.9, 179.1), (-8.0, 84.1)),
        ((-94.9, 179.1), (-69.3, 99.0)), ((-94.9, 179.1), (-118.6, 117.4)), ((-94.9, 179.1), (-177.3, 198.4)), ((-94.9, 179.1), (-100.0, 275.0)),
        ((-24.0, 172.0), (33.4, 143.6)), ((-24.0, 172.0), (-23.3, 242.9)), ((-69.3, 99.0), (-8.0, 84.1)), ((-118.6, 117.4), (-81.9, 54.7)),
        ((-114.9, 62.9), (-118.6, 117.4)), ((-185.0, 141.0), (-177.3, 198.4)), ((-185.0, 141.0), (-186.8, 69.5)), ((0.0, 0.0), (-8.0, 84.1)),
        ((0.0, 0.0), (-81.9, 54.7)), ((0.0, 0.0), (50.0, 46.0)), ((0.0, 0.0), (-52.0, -66.0)), ((0.0, 0.0), (40.0, -60.0)), ((38.4, 94.5), (-8.0, 84.1)))
PUMP_RIBS = (8, 52.0, 96.0)     # round the pump opening: how many, from what radius, to what radius
# belt and gears
BELT_BACK = 1.35            # [E] back of the belt above its pitch line
TOOTH = (6.0, 3.8, 3.3)     # [E] belt tooth: width at the root, width at the tip, height
GROOVE_PLAY = 0.25          # [E] a gear's groove is this much wider each side than the belt tooth
GROOVE_DEEP = 0.35          # [E] and this much deeper
GEAR_W = 31.0               # [E] width of the toothed face of the two big gears
RIM_T = 7.0                 # [P] thickness of the big gears' rims under the teeth
WEB_T = 5.25                # [E] their webs, at the back of the rim
CRANK_FLANGE = (79.0, 1.5)  # [P] the crank gear's two guide flanges: diameter, thickness
CRANK_COLLAR_X = 252.0      # [E] back end of the crank gear's collar, which the oil seal runs on
CRANK_ORING = (20.7, 1.55)  # [P] O-ring ERR4710 between the nose and the gear: ring radius, section radius (about 37.5 x 45)
CAM_HUB = (80.0, 50.0, 30.0)  # [C+E] camshaft gear hub ERR3756: flange behind the gear, the part through the gear, the nose through the plate
HUB_BOLT_R = 28.5           # [P] the three screws through each big gear into its hub: 27 on the camshaft's and 30 on the pump's in the photo, and they are the same gear
CAM_WASHER = (34.0, 5.0)    # [P] washer under the camshaft gear bolt
CAM_BOLT = E.CAM_GEAR_BOLT   # [C] camshaft gear bolt, M12 x 45 (manual: 80 Nm)
PUMP_HUB = (84.0, 8.0, 30.0, 20.0)   # [P] injection pump hub: flange diameter, thickness, boss, bore
PUMP_PLATE = (82.0, 4.0)    # [P] retaining plate ERR2216 in front of each big gear: 84 across on the pump's, 76 on the camshaft's in the photo, and they are the same part
PUMP_BOLT_R = HUB_BOLT_R    # the three screws through the gear's slots
PUMP_NUT = "M14"            # [E] hub nut
PIN_NOTCH = (10.0, 36.0)    # [P] notch in the plate for the timing pin: width, how far out
# tensioner and idler
PULLEY_W = 35.0             # [C] width of both pulleys
ECC = 5.0                   # [E] the tensioner pulley's centre is this far from its bolt
TENSIONER_SLEEVE = (30.0, 290.0)     # [E] the fixed sleeve the pulley turns on: diameter, front end
TENSIONER_PLATE = (38.0, 2.5, 42.0, 12.7, -100.0)   # [E] backplate: diameter, thickness, arm length, square hole, arm direction (degrees from +Y)
TENSIONER_BOLT = ("M10", 50)         # [E] (manual: 45 Nm; the catalogue's early bolt is 65 long, which does not fit this sleeve and pad)
TENSIONER_WASHER = (24.0, 3.0)       # [C+E] washer ERR900 under that bolt (early tensioner): diameter, thickness
IDLER_SLEEVE = (28.0, 40.0, 3.0, 284.0)   # [E] idler sleeve: diameter, flange diameter, flange thickness, front end
IDLER_STUD = (10.0, 247.0, 296.0)    # [E] idler stud: diameter, back end, front end
DISH = (47.0, 289.0)        # [P] both pulleys are dished at the front: diameter, where the dish starts
# front cover
HOUSING_PLATFORM = (-291.0, -95.0, 236.0, 290.0, 308.0)   # [P] the ribbed mounting platform on top of the housing (the air conditioning's bracket bolts on it): Y from, to, X from, to (its four holes are set out from these; the frame itself is skin.BEAM), its top above the crank
PLATFORM_ENDS = (23.0, 171.5, 42.0, 14.0, 22.0)   # [P] its solid ends: how wide, the four holes' spacing across and along the engine, the slot between each pair
COVER_FLANGE_T = 5.5        # [P] thickness of the cover's thin joint flange
COVER_FACE = 10.5           # [P] the cover's face above the joint
COVER_STEP = 2.0            # [P] how much higher the face is over the camshaft gear and the tensioner
COVER_STEP_R = (86.0, 28.0)  # [P] that area: radius round the camshaft, radius round the tensioner bolt, joined by straight sides
COVER_WALL = 3.5            # [E]
COVER_OUT = 2.0             # [P] the wall's foot is this far outside the line of the bolts
COVER_BOLT_L = {1: 25, 2: 50, 3: 100, 4: 35, 5: 35, 6: 40, 7: 35, 8: 100, 9: 50, 10: 110, 11: 35, 12: 35, 13: 40, 14: 110}   # [P+C] length of each cover bolt (14 = the one inside), off a photo of the cover with its bolts laid out
COVER_LUG = {25: 9.0, 35: 14.0, 40: 13.5, 50: 24.5, 100: 13.0, 110: 23.0}   # [P] height of the cover's post under each length of bolt, +/- 1
COVER_POST_D = {3: 17.5, 4: 17.5, 5: 17.5}   # [P] diameter of the posts; the others are 20
COVER_PINS = ((57.5, 26.9), (-226.7, 83.9))   # [E] the two pins ERR3286 between cover and housing: on the joint, midway between two bolts
COVER_PIN = (6.0, 5.0, 4.5)  # [E] their diameter, length in the housing, length in the cover
ACCESS_GASKET_T = 0.5       # [E] gasket ERR7250 under the pump access plate
CRANK_NOSE_BOSS = (104.0, 318.0)     # [P] raised ring round the crank pulley hub: diameter, front face (19.5 off the joint)
CRANK_FACE_R = 66.0         # [P] round the crank, toward holes 7 and 6, the face ends on this radius; outside it is the thin flange
DUST_SEAL = (E.CRANK_PULLEY_HUB_D, 95.0, 8.0)   # [U+E] seal ERR4576 round the pulley hub: inside, outside, width
ACCESS_HOLE_D = 64.0        # [P] opening over the injection pump gear
ACCESS_RING = (77.0, 13.0, 18.0)     # [P] raised ring round it: diameter, height above the joint, diameter of its three ears
ACCESS_PLATE = (74.5, 2.5, 40.5, 17.0)   # [P+V] its plate, black pressed steel: diameter, thickness, bolt circle radius, diameter of its three ears
ACCESS_BOLT_ANGLES = (163.0, 41.0, -83.0)   # [P] where its three bolts are, degrees from +Y
ACCESS_BOLT = ("M8", 25)    # [C] FS108256, flanged
FAN_BOSS = (-101.0, 174.0)  # [V] the fan pulley's axis (cooling's FAN_AT)
FAN_TOWER = (54.0, 24.5, 35.0, 84.0)     # [P] the tower: radius of its flared root, of its cylinder, height where the flare ends, height of its top, above the joint
FAN_TOWER_IN = (51.5, 26.0, 24.5)        # [Ph] hollow under it: radius at the face, radius of the flat the bearing's bore starts in, height of that flat (v10: 47, 25, 23)
FAN_BEARING = (35.6, 20.0, 42.0, 82.5)   # [P+E] the bearing: outside (17.8 radius in the photo of the back), shaft, its back and front above the joint
TOWER_FIN_TOP = 71.0        # [P] where a fin's sloping edge meets the cylinder, above the joint
RIB_TOP = 14.5              # [P] top of the ribs above the joint
RIB_W = (8.0, 5.0)          # [P] a rib's width at the face, at its top
# fins of the tower: the point each runs toward, where its slope ends (from the tower's axis), whether a rib goes on from there (None: the fin runs out to nothing on the face)
TOWER_FINS = (((-138.1, 14.1), 54.0, True), ((51.5, 59.6), 67.0, True), ((-185.0, 141.0), 78.0, False), ((-154.0, 281.5), 71.0, True),
              ((-287.0, 281.0), 84.0, True), (E.PUMP_AXIS, 84.0, True), ((5.2, 191.6), 88.0, None), ((-23.3, 242.9), 80.0, None))
COVER_RIBS = (((-185.0, 141.0), (-126.6, 64.0)), ((-154.0, 281.5), (-229.5, 211.8)), ((-185.0, 141.0), (-187.0, 180.0)),     # [P] 14 to the long rib to 9; 2 to the pump ring's ear; 14 to the rib from the pump ring to the tower
              (E.PUMP_AXIS, (-300.7, 282.6)), (E.PUMP_AXIS, (-355.7, 223.2)), (E.PUMP_AXIS, (-353.0, 150.7)), ((-255.2, 145.0), (-266.6, 98.3)), ((-255.2, 145.0), (-232.0, 121.0)))
BULGE = ((-214.0, 103.0), 39.0, 14.0, 41.0, "M10", 22.0)   # [P] the hollow boss: centre, radius at the face, at its top, height above the joint, its tapped hole and depth
TENSIONER_DOME = (16.5, 21.5, 5.0)       # [P] the dome over the tensioner bolt: radius, height above the joint, rounding
WADING_PLUG = (-46.0, 14.0, 7.5, -48.0, 12.0)   # [P] boss for the wading plug under the crank: Y, radius, how far in front of the joint its axis is, its top above the crank, hole
CAST_MARKS = ((-29.0, 95.0), (-10.0, 77.5), (7.0, 85.0), ((-19.3, 101.2), (-10.9, 94.1), (-2.9, 86.3)))   # [P] a small tab of the higher face under the rib to hole 6, with three little hexagons on it
CAST_NO = (("HRC", -65.0, 7.5, 4.0), ("2914", -66.0, -5.0, 4.0))     # [Ph] the casting number on the cover's back: words, Y, height, turned by (degrees)
EJECTOR = ((-257.0, 240.0), 15.0)         # [Ph] the faint circle an ejector pin left on the face above the pump: place, diameter
# drawing allowances
RUN = 0.06                  # diametral clearance drawn on running fits
PRESS = 0.2                 # diametral clearance drawn where a part is really pressed in
THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
LIP = 0.3                   # a seal's lip is drawn this much clear of what it runs on
# ---------------------------------------------------------------------------

ZC = E.CRANK_Z
XB = E.BLOCK_FRONT_X
BACK = XB + E.TIMING_GASKET_T               # back face of the housing
JOINT = E.HOUSING_JOINT_X                   # its cover joint face
COVER0 = JOINT + E.TIMING_GASKET_T          # the cover's joint face
K = (0.0, 0.0)
C = (E.CAMSHAFT_Y, E.CAMSHAFT_Z)
P = E.PUMP_AXIS
ID = E.IDLER_AXIS
TB = E.TENSIONER_BOLT
HOLES = E.COVER_JOINT_HOLES
LONG = tuple(HOLES[n - 1] for n in E.COVER_BOLTS_THROUGH)
R48 = E.CAM_GEAR_TEETH * E.BELT_PITCH / 2 / math.pi
R24 = E.CRANK_GEAR_TEETH * E.BELT_PITCH / 2 / math.pi
BX0, BX1 = E.BELT_X - E.BELT_W / 2, E.BELT_X + E.BELT_W / 2
GX0, GX1 = E.BELT_X - GEAR_W / 2, E.BELT_X + GEAR_W / 2
CRANK_GEAR_FRONT = E.CRANK_FRONT_X - E.PULLEY_HUB_L       # the pulley hub starts here
M6, M8, M10, M12 = (hardware.metric(n) for n in ("M6", "M8", "M10", "M12"))
BLOCK_HOLES = E.timing_holes_in_block_v8()
PIN0, PIN1 = XB - HOUSING_PIN_IN[0], XB + HOUSING_PIN_IN[1]     # the housing's locating pins along the engine
AL = 2.70


def zr(rel):
    return ZC + rel


def _valid(body, what):
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError(f"step '{what}' left the part invalid ({len(body.solids())} solids)")


def join(body, pieces, what):
    before = body.volume
    for p in pieces if isinstance(pieces, (list, tuple)) else [pieces]:
        body = body + p
    print(f"   add {what:30s} +{(body.volume - before) / 1000:8.1f} cm3")
    if body.volume < before - 1.0:
        raise RuntimeError(f"step '{what}' lost material: the union went wrong")
    _valid(body, what)
    return body


def cut(body, tools, what):
    before = body.volume
    body = body - tools
    removed = before - body.volume
    if removed < 1:
        raise RuntimeError(f"cut '{what}' removed nothing")
    print(f"   cut {what:30s} -{removed / 1000:8.1f} cm3")
    _valid(body, what)
    return body


def on_face(sketch, x0, length):
    """Push a sketch drawn as (engine Y, engine Z) along +X from x0."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=length, dir=(1, 0, 0))


def at(p, d, x0, x1):
    """Cylinder along the engine at the point p = (Y, Z above the crank)."""
    return cyl_x(d, x0, x1, p[0], zr(p[1]))


def sketch(shape):
    """A shapely shape in (Y, Z above the crank) as a build123d sketch in (Y, absolute Z)."""
    shape = shape.simplify(0.02)
    out = None
    for poly in (shape.geoms if hasattr(shape, "geoms") else [shape]):
        if poly.is_empty or poly.area < 0.5:
            continue
        s = Polygon(*[(y, zr(v)) for y, v in list(poly.exterior.coords)[:-1]], align=None)
        for hole in poly.interiors:
            s -= Polygon(*[(y, zr(v)) for y, v in list(hole.coords)[:-1]], align=None)
        out = s if out is None else out + s
    return out


def ext(shape, x0, x1):
    """A shapely shape pushed along the engine from x0 to x1."""
    return on_face(sketch(shape), x0, x1 - x0)


def disc(p, d):
    return SPoint(p).buffer(d / 2, quad_segs=16)


def strip(points, w):
    return LineString(points).buffer(w / 2, quad_segs=6)


def polar(centre, r, deg):
    return (centre[0] + r * math.cos(math.radians(deg)), centre[1] + r * math.sin(math.radians(deg)))


# ----------------------------------------------------------------------------- outline and belt
def outline_points():
    h = HOLES
    # v10: the far end follows the photo of the cover's back as a real arc (v9: five straight sides), and the line bulges
    # out over the camshaft gear between holes 2 and 3 and a little between holes 5 and 6
    def arc(a0, a1, r0, r1, n):
        return [polar(P, r0 + (r1 - r0) * k / (n + 1), a0 + (a1 - a0) * k / (n + 1)) for k in range(1, n + 1)]
    about = lambda p: (math.degrees(math.atan2(p[1] - P[1], p[0] - P[0])) % 360, math.hypot(p[0] - P[0], p[1] - P[1]))     # noqa: E731
    a12, r12 = about(h[11])
    a13, r13 = about(h[12])
    return [h[0], h[1], (-132.0, 283.5), (-112.0, 281.5), (-88.0, 274.5), (-64.0, 262.5), (-42.0, 251.5), h[2], h[3], h[4], (55.5, 112.0), (62.4, 91.5), h[5], (63.5, -5.8), (66.0, E.SUMP_FACE + RAIL_OUT),
            (-80.0, E.SUMP_FACE + RAIL_OUT), h[7], h[8], h[9], h[10]] + [polar(P, PUMP_END_R - 2.0, a) for a in (236.0, 226.0, 216.0, 207.0)] + [h[11]] + arc(a12, a13, r12, r13, 4) + [h[12]] + arc(a13, 122.0, r13, PUMP_END_R, 3)


def smooth(sk, r):
    """Round every corner of a flat sketch, inside and outside ones, with true arcs of radius r."""
    return offset(offset(offset(sk, -r, kind=Kind.ARC), 2 * r, kind=Kind.ARC), -r, kind=Kind.ARC)


def outline_sketch(grow=0.0, corner=None):
    """The same line as outline(), as a build123d sketch in (Y, Z above the crank) with true arcs,
    grown (or, if negative, shrunk) by `grow` and its corners rounded to at least `corner`."""
    sk = smooth(Polygon(*outline_points(), align=None), CORNER_R)
    if grow:
        sk = offset(sk, grow, kind=Kind.ARC)
    return smooth(sk, corner) if corner else sk


def outline():
    """The line the cover joint's bolt holes lie on, as a closed shape with rounded corners."""
    pts = outline_points()
    shape = SPolygon(pts)
    if not shape.is_valid:
        raise RuntimeError("the housing outline crosses itself")
    return shape.buffer(-CORNER_R, quad_segs=8).buffer(2 * CORNER_R, quad_segs=8).buffer(-CORNER_R, quad_segs=8)


def belt_run(tensioner):
    """The belt's pitch line round the crank gear, idler, camshaft gear, pump gear and tensioner
    (in that order: counter-clockwise seen from the front, which is against the way it travels).
    Returns its length and its pieces: ("arc", centre, radius, start angle, sweep, side, s0) and
    ("line", p0, p1, inward normal, s0), where s0 is the distance round the belt at which each starts."""
    back = BELT_BACK + TOUCH
    pulleys = [(K, R24, 1), (ID, E.IDLER_D / 2 + back, -1), (C, R48, 1), (P, R48, 1), (tensioner, E.TENSIONER_D / 2 + back, -1)]
    n = len(pulleys)
    psi = []
    for i in range(n):
        (a, ra, sa), (b, rb, sb) = pulleys[i], pulleys[(i + 1) % n]
        d = math.hypot(b[0] - a[0], b[1] - a[1])
        psi.append(math.atan2(b[1] - a[1], b[0] - a[0]) + math.acos((sb * rb - sa * ra) / d))
    pieces, s = [], 0.0
    for i in range(n):
        c, r, side = pulleys[i]
        if side > 0:
            start, sweep = psi[i - 1] + math.pi, (psi[i] - psi[i - 1]) % (2 * math.pi)
        else:
            start, sweep = psi[i - 1], -((psi[i - 1] - psi[i]) % (2 * math.pi))
        pieces.append(("arc", c, r, start, sweep, side, s))
        s += r * abs(sweep)
        nrm = (math.cos(psi[i]), math.sin(psi[i]))
        c2, r2, side2 = pulleys[(i + 1) % n]
        p0 = (c[0] - side * r * nrm[0], c[1] - side * r * nrm[1])
        p1 = (c2[0] - side2 * r2 * nrm[0], c2[1] - side2 * r2 * nrm[1])
        pieces.append(("line", p0, p1, nrm, s))
        s += math.hypot(p1[0] - p0[0], p1[1] - p0[1])
    return s, pieces


def piece_length(piece):
    return piece[2] * abs(piece[4]) if piece[0] == "arc" else math.hypot(piece[2][0] - piece[1][0], piece[2][1] - piece[1][1])


def belt_point(pieces, total, s):
    """Point on the pitch line a distance s round the belt, and the unit normal toward the inside of the loop."""
    s %= total
    for piece in pieces:
        length = piece_length(piece)
        if s <= piece[-1] + length + 1e-9:
            u = s - piece[-1]
            if piece[0] == "arc":
                _, c, r, start, sweep, side, _ = piece
                a = start + sweep * u / length
                er = (math.cos(a), math.sin(a))
                return (c[0] + r * er[0], c[1] + r * er[1]), (-side * er[0], -side * er[1])
            _, p0, p1, nrm, _ = piece
            t = u / length
            return (p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t), nrm
    raise RuntimeError("belt point out of range")


def set_tensioner():
    """Turn the tensioner on its eccentric until the belt is exactly its own length. Of the two
    positions that fit, take the one where turning it further in tightens the belt."""
    want = E.BELT_TEETH * E.BELT_PITCH
    f = lambda deg: belt_run(polar(TB, ECC, deg))[0] - want
    lengths = [f(d) + want for d in range(0, 360, 5)]
    roots = []
    for d in range(0, 360, 5):
        a, b = f(d), f(d + 5)
        if a == 0 or a * b < 0:
            lo, hi = d, d + 5
            for _ in range(50):
                mid = (lo + hi) / 2
                if f(lo) * f(mid) <= 0:
                    hi = mid
                else:
                    lo = mid
            roots.append((lo + hi) / 2)
    if not roots:
        raise RuntimeError(f"the belt does not fit: turning the tensioner gives {min(lengths):.1f} to {max(lengths):.1f} mm, the belt is {want:.1f}")
    return roots[0], (min(lengths), max(lengths))


def belt_shape(pieces, total, shift):
    """The belt's cross-section as a shapely shape, and the angle of one tooth on each gear."""
    base, tip, height = TOOTH
    land = E.BELT_PLD
    outer = []
    for piece in pieces:
        if piece[0] == "arc":
            steps = max(6, int(abs(math.degrees(piece[4])) / 2.5))
            ss = [piece[-1] + piece_length(piece) * k / steps for k in range(steps)]
        else:
            ss = [piece[-1]]
        for s in ss:
            (y, v), (ny, nv) = belt_point(pieces, total, s)
            outer.append((y - ny * BELT_BACK, v - nv * BELT_BACK))
    inner = []
    for k in range(E.BELT_TEETH):
        s = shift + k * E.BELT_PITCH
        for ds, depth in ((-base / 2, land), (-tip / 2, land + height), (tip / 2, land + height), (base / 2, land),
                          (base / 2 + (E.BELT_PITCH - base) / 2, land)):
            (y, v), (ny, nv) = belt_point(pieces, total, s + ds)
            inner.append((y + ny * depth, v + nv * depth))
    shape = SPolygon(outer, [inner])
    if not shape.is_valid:
        raise RuntimeError("the belt's outline crosses itself")
    phase = {}
    for name, centre in (("crank", K), ("cam", C), ("pump", P)):
        piece = next(p for p in pieces if p[0] == "arc" and p[1] == centre)
        first = math.ceil((piece[-1] - shift) / E.BELT_PITCH)                       # first tooth on this gear
        phase[name] = piece[3] + (shift + first * E.BELT_PITCH - piece[-1]) / piece[2]
    return shape, phase


def gear_shape(teeth, phase):
    """Outline of a gear about its own axis, with a groove at angle `phase` and every pitch from it."""
    rp = teeth * E.BELT_PITCH / 2 / math.pi
    base, tip, height = TOOTH
    ro = rp - E.BELT_PLD - 0.05
    rb = rp - E.BELT_PLD - height - GROOVE_DEEP
    ab, at_ = (base / 2 + GROOVE_PLAY) / rp, (tip / 2 + GROOVE_PLAY) / rp
    pts = []
    for j in range(teeth):
        a = phase + 2 * math.pi * j / teeth
        pts += [(ro * math.cos(a - ab), ro * math.sin(a - ab)), (rb * math.cos(a - at_), rb * math.sin(a - at_)),
                (rb * math.cos(a + at_), rb * math.sin(a + at_)), (ro * math.cos(a + ab), ro * math.sin(a + ab))]
    return SPolygon(pts)


def gear_blank(teeth, phase, centre, x0, x1):
    """A toothed cylinder on the axis through `centre`."""
    shape = gear_shape(teeth, phase)
    s = Polygon(*[(centre[0] + y, zr(centre[1]) + v) for y, v in list(shape.exterior.coords)[:-1]], align=None)
    return on_face(s, x0, x1 - x0)


def spin(centre, deg):
    """Location that turns a part built about the X axis by deg (clockwise seen from the front for a positive crank angle) and puts it on the axis through centre."""
    return Pos(0, centre[0], zr(centre[1])) * Rot(deg, 0, 0)


# ----------------------------------------------------------------------------- housing
def face_on_block():
    """The face that sits on the block (and so the gasket): a band through the bolts, the tongue, the feet."""
    pieces = [strip(BAND_LEFT, BAND_W), strip(BAND_RIGHT, BAND_W), SPolygon(TONGUE)] + [disc(h, BOSS_D) for h in BLOCK_HOLES + E.HOUSING_DOWELS]
    return unary_union(pieces)


def block_face():
    """The block's front face, as a shape in (Y, Z above the crank): the gasket land round the
    housing's edge is only drawn where there is block behind it. From the block generator's own numbers."""
    spec = importlib.util.spec_from_file_location("block_for_timing_case", BLOCK / "block.py")
    b = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(b)
    dh, sf = E.DECK_H, E.SUMP_FACE
    core = SPolygon([(b.DECK_LEFT_Y, dh), (b.LEFT_WALL_Y, dh - b.RIM_H - 5), (b.LEFT_WALL_Y, b.LEDGE_TOP_Z), (b.SKIRT_Y, b.LEDGE_BOTTOM_Z),
                     (b.SKIRT_Y, sf + b.FLANGE_T + 8), (b.FLANGE_HALF_W, sf + b.FLANGE_T), (b.FLANGE_HALF_W, sf), (-b.FLANGE_HALF_W, sf),
                     (-b.FLANGE_HALF_W, sf + b.FLANGE_T), (-b.SKIRT_Y, sf + b.FLANGE_T + 8), (-b.SKIRT_Y, b.CAM_HOUSING_BOTTOM_Z - 10),
                     (b.CAM_FACE_Y, b.CAM_HOUSING_BOTTOM_Z), (b.CAM_FACE_Y, b.CAM_HOUSING_TOP_Z), (b.SHELF_FACE_Y, b.SHELF_BOTTOM_Z),
                     (b.SHELF_FACE_Y, dh - b.LIP_T), (b.DECK_RIGHT_Y, dh - b.LIP_T), (b.DECK_RIGHT_Y, dh)])
    ear = SPolygon([(y, v) for y, v, _ in b.FRONT_EAR])
    return core.union(ear).buffer(-1.5)


def housing(out):
    """The housing: the rough casting from skin.py, then what is machined on it, cut exactly: the faces on the block, the cover, the sump and the
    platform, the seats of its bolts, the oil pump's pocket, the seals' and the pump's bores, every hole."""
    tray2 = out.buffer(-WALL_IN, quad_segs=16)                      # outer face of the tray's wall
    land2 = tray2.difference(tray2.buffer(-LAND_W)).intersection(block_face())    # the gasket land round the edge, where the block is behind it
    face2 = unary_union([face_on_block(), land2]).buffer(0.01).buffer(-0.01)
    face2 = unary_union([g for g in (face2.geoms if hasattr(face2, "geoms") else [face2]) if g.area > 30.0])      # no slivers of land at the block's edges
    inside_bolts, outside_bolts = E.HOUSING_BOLTS[:6], E.HOUSING_BOLTS[6:]
    if any(tray2.buffer(-BOSS_D / 2).contains(SPoint(b)) for b in outside_bolts) or not all(tray2.contains(SPoint(b)) for b in inside_bolts):
        raise RuntimeError("the housing bolts are no longer six inside the tray and four outside it")
    seats = list(zip(E.HOUSING_BOLTS, (HOUSING_SEAT[n] for n in HOUSING_BOLT_L)))
    if any(b in inside_bolts and seat > FLOOR[1] + 20 for b, seat in seats):
        raise RuntimeError("a long housing bolt is inside the tray, where the belt runs")
    body = skin.housing(sys.modules[__name__], out, face2, seats, inside_bolts, 1.5 if os.environ.get("CASTING_COARSE") else 0.9)
    print(f"   rough casting {body.volume / 1000:.0f} cm3")

    sump, top = zr(E.SUMP_FACE), zr(HOUSING_PLATFORM[4])
    pump_back = BACK + OIL_PUMP_PLATE_T                   # the cover plate goes on here
    rx, ry, rbore, rcol = E.RELIEF_VALVE
    rz0, rz1 = E.RELIEF_VALVE_Z
    bx0, bx1, by0, by1, _ = E.OIL_INLET_BOSS
    ix, iy, ibore, iface = E.OIL_INLET
    everywhere = (-420.0, 200.0)
    # ---- faces
    faces = [box(BACK - 20, BACK, *everywhere, zr(-120), zr(340)), box(JOINT, JOINT + 20, *everywhere, zr(-120), zr(340)), box(200, 330, *everywhere, sump - 20, sump),
             box(200, 330, HOUSING_PLATFORM[0] - 5, HOUSING_PLATFORM[1] + 5, top, top + 20),
             at(K, CRANK_BOSS_D + 6.0, CRANK_BOSS_X, CRANK_BOSS_X + 8.0), at(C, CAM_BOSS_D + 6.0, CAM_BOSS_X, CAM_BOSS_X + 8.0),
             at(ID, IDLER_PAD_D + 6.0, PAD_X, PAD_X + 8.0), at(TB, TENSIONER_PAD_D + 6.0, PAD_X, PAD_X + 8.0),
             box(bx0 - 4, bx1 + 3, by0 - 2, by1 + 2, zr(iface) - 6, zr(iface)), box(pump_back - 1, rx + rcol / 2 + 0.6, ry - rcol / 2 - 1, ry + rcol / 2 + 1, zr(rz0) - 6, zr(rz0))]
    faces += [at(b, BOSS_D + 2.0, seat, seat + 13.0) for b, seat in seats]
    faces.append(cyl_z(20.4, zr(rz0) - 16.0, zr(rz0), rx, ry))                 # room for the relief valve plug's head
    body = cut(body, faces, "machined faces and bolt seats")

    m8t, m8c = M8.d + THREAD_DRAW, M8.clearance("medium")
    seal_x0 = CAM_BOSS_X - E.CAM_SEAL[2]
    crank_seal_x0 = CRANK_BOSS_X - E.CRANK_SEAL[2]
    pd, pdepth = OIL_PUMP_POCKET
    rotor_axis = polar(K, E.OIL_PUMP_ECC, E.OIL_PUMP_ECC_DIR)       # the outer rotor's centre
    # ---- the oil pump and its ways, the seals' bores
    count, sr, ssize, slen, sa0 = E.OIL_PUMP_SCREWS
    plug = hardware.metric(E.RELIEF_PLUG[0])
    oil = [at(K, E.OIL_PUMP_PLATE[0] + 1.5, BACK - 1, pump_back), at(rotor_axis, pd, BACK, pump_back + pdepth), at(K, E.CRANK_SEAL[0] + 3.0, BACK, CRANK_BOSS_X + 1), at(K, E.CRANK_SEAL[1], crank_seal_x0, CRANK_BOSS_X + 1)]
    oil += [at(polar(K, sr, sa0 + 360.0 * k / count), hardware.metric(ssize).d + THREAD_DRAW, BACK, BACK + slen + 1.5) for k in range(count)]
    oil += [cyl_z(rbore, zr(rz0) - 1, zr(rz1), rx, ry), cyl_z(plug.d + THREAD_DRAW, zr(rz0) - 1, zr(rz0) + E.RELIEF_PLUG[1] + 1.0, rx, ry),
            cyl_z(ibore, zr(iface) - 1, zr(E.OIL_PUMP_ECC * math.sin(math.radians(E.OIL_PUMP_ECC_DIR)) - math.sqrt((pd / 2) ** 2 - iy ** 2)) + 3.0, ix, iy),
            cyl_z(M8.d + THREAD_DRAW, zr(iface) - 1, zr(iface) + 14.0, ix, E.OIL_INLET_BOLT_Y), ext(strip(KIDNEY, KIDNEY_W), BACK - 1, FLOOR[0] + 3)]
    body = cut(body, oil, "oil pump pocket and ways, crank seal bore")
    body = cut(body, [at(C, E.CAM_SEAL[1], seal_x0, CAM_BOSS_X + 1), at(C, E.CAM_SEAL[0] + 5.0, FLOOR[0] - 1, CAM_BOSS_X)], "camshaft seal bore")
    tp_w, tp_h, tp_x = THRUST_POCKET
    pad_up = CAM_PAD[3]
    pocket2 = LineString([(C[0] - (tp_w - tp_h) / 2, C[1] + pad_up), (C[0] + (tp_w - tp_h) / 2, C[1] + pad_up)]).buffer(tp_h / 2, quad_segs=16)
    body = cut(body, ext(pocket2, BACK - 1, tp_x), "pocket for the camshaft thrust plate")
    # ---- the injection pump's opening, studs and the three small holes in its ring
    windows = unary_union([strip([polar(P, 42.0, a + d) for d in range(-16, 17, 4)], 9.0) for a in (100.0, 220.0, 340.0)])
    ra, rr, rd, rdeep = skin.RING_HOLES
    pump = [at(P, PUMP_BORE, PUMP_FACE_X - 1, FLOOR[1] + PUMP_RING_H + 12)] + [at(s, m8t, PUMP_FACE_X - 1, PUMP_FACE_X + PUMP_STUD_L[1] + 1.0) for s in E.PUMP_STUDS]
    pump += [at(polar(P, rr, a), rd, PUMP_FACE_X - 1, PUMP_FACE_X + rdeep) for a in ra] + [ext(windows, FLOOR[1] + 0.5, FLOOR[1] + PUMP_RING_H + 12)]
    body = cut(body, pump, "pump opening, stud holes")
    # ---- bolts, pins
    holes = [at(ID, IDLER_STUD[0] + THREAD_DRAW, FLOOR[0] + 1, PAD_X + 1), at(TB, M10.d + THREAD_DRAW, FLOOR[0] - 1, PAD_X + 1)] + [at(b, m8c, BACK - 1, seat + 1) for b, seat in seats]
    pd_, p_in, _ = COVER_PIN
    holes += [at(d, E.HOUSING_DOWEL[0] + 0.04, BACK - 1, PIN1 + 0.3) for d in E.HOUSING_DOWELS] + [at(q, pd_ + 0.04, JOINT - p_in - 0.3, JOINT + 1) for q in COVER_PINS]
    holes += [at(h, m8c, BACK - 1, JOINT + 1) for h in LONG + (E.COVER_BOLT_INSIDE,)] + [at(h, m8t, JOINT - LUG_L + 2, JOINT + 1) for h in HOLES if h not in LONG]
    holes += [cyl_z(m8t, sump - 1, sump + SUMP_HOLE_DEPTH, x, y) for x, y in E.SUMP_BOLTS_HOUSING]
    y0, y1, x0, x1, _ = HOUSING_PLATFORM
    _, across, along, _, _ = PLATFORM_ENDS
    holes += [cyl_z(M10.d + THREAD_DRAW, top - 22.0, top + 1.0, (x0 + x1) / 2 + sx * along / 2, (y0 + y1) / 2 + sy * across / 2) for sx in (-1, 1) for sy in (-1, 1)]
    body = cut(body, holes, "bolt, pin and stud holes")
    if len(body.solids()) != 1:
        raise RuntimeError(f"the housing is in {len(body.solids())} pieces: {[round(q.volume, 1) for q in body.solids()]}")
    return body.largest(), face2, joint_face(out)


def joint_face(out):
    """The face where housing and cover meet: the rail round the edge and a lug at each cover bolt."""
    rail2 = out.buffer(RAIL_OUT, quad_segs=16).difference(out.buffer(-RAIL_IN, quad_segs=16))
    return rail2.union(unary_union([disc(h, LUG_D) for h in HOLES]))


# ----------------------------------------------------------------------------- gears
def crank_gear(phase):
    """Built in place. Collar for the oil seal at the back, a guide flange each side of the teeth."""
    fd, ft = CRANK_FLANGE
    x0, x1 = BX0 - 0.25, CRANK_GEAR_FRONT - ft
    body = gear_blank(E.CRANK_GEAR_TEETH, phase, K, x0, x1)
    body += at(K, fd, x0 - ft, x0) + at(K, fd, x1, CRANK_GEAR_FRONT - TOUCH) + at(K, E.CRANK_SEAL[0], CRANK_COLLAR_X, x0 - ft + 0.5)
    _valid(body, "crank gear blank")
    nose_r = E.CRANK_NOSE / 2
    key = spin(K, -CRANK_DEG) * box(E.CRANK_SEAT_END_X + 3.5, CRANK_GEAR_FRONT + 1, -E.CRANK_KEY_W / 2 - 0.05, E.CRANK_KEY_W / 2 + 0.05, 0, nose_r + 2.7)
    pullers = [spin(K, -CRANK_DEG + 90 + 180 * k) * cyl_x(5.0, CRANK_GEAR_FRONT - 8, CRANK_GEAR_FRONT + 1, 0, 27.0) for k in range(2)]
    body -= [at(K, E.CRANK_NOSE + RUN, CRANK_COLLAR_X - 1, CRANK_GEAR_FRONT + 1), at(K, E.CRANK_SEAT_D + RUN, CRANK_COLLAR_X - 1, E.CRANK_SEAT_END_X + 3.5), key] + pullers
    _valid(body, "crank gear")
    return body


def big_gear(phase, centre, hole_d, slots=False, turn=0.0):
    """Toothed rim with a flat web at its back: the camshaft gear, or the pump gear with three slots."""
    rim_id = 2 * (R48 - E.BELT_PLD - TOOTH[2] - GROOVE_DEEP - RIM_T)
    body = gear_blank(E.CAM_GEAR_TEETH, phase, centre, GX0, GX1)
    cuts = [at(centre, rim_id, GX0 + WEB_T, GX1 + 1), at(centre, hole_d, GX0 - 1, GX1 + 1)]
    if slots:
        for k in range(3):
            arc = strip([polar(centre, PUMP_BOLT_R, turn + 120 * k + d) for d in range(-12, 13, 4)], M8.clearance("medium"))
            cuts.append(ext(arc, GX0 - 1, GX0 + WEB_T + 1))
    else:
        cuts += [at(polar(centre, HUB_BOLT_R, turn + 120 * k), M8.d + THREAD_DRAW, GX0 - 1, GX0 + WEB_T + 1) for k in range(3)]
    body -= cuts
    _valid(body, "big gear")
    return body


def cam_hub(turn):
    """Hub of the camshaft gear, as the catalogue draws it: a flange behind the gear's web that the
    three screws go into, a boss through the gear, a nose through the plate in front. It sits on
    the camshaft's nose against the shoulder, where a dowel pin locates it; the gear bolt and its
    washer press on the front of the nose. turn: the camshaft's own angle."""
    fd, md, nd = CAM_HUB
    x0 = E.CAM_SHOULDER_X + TOUCH
    x1 = GX0 - TOUCH                                     # the gear's web sits on the flange
    front = GX0 + WEB_T + PUMP_PLATE[1] + 1.0
    body = at(C, fd, x0, x1) + at(C, md, x1 - 1, GX0 + WEB_T) + at(C, nd, GX0 + WEB_T - 1, front)
    dd, dr, _, d1 = E.CAM_DOWEL
    cuts = [at(C, 28.0 + RUN, x0 - 1, E.CAM_NOSE_END_X + 0.5), at(C, M12.clearance("medium"), x0 - 1, front + 1),
            spin(C, turn) * cyl_x(dd + 0.04, x0 - 1, d1 + 0.5, 0, dr)]
    cuts += [at(polar(C, HUB_BOLT_R, turn + 90 + 120 * k), M8.d + THREAD_DRAW, x0 + 0.6, x1 + 1) for k in range(3)]
    body -= cuts
    _valid(body, "camshaft gear hub")
    return body, front


def pump_hub(turn):
    fd, ft, bd, bore = PUMP_HUB
    x1 = GX0 - TOUCH                                     # the gear's web sits on the flange
    front = GX0 + WEB_T + PUMP_PLATE[1] + 1.0
    body = at(P, fd, x1 - ft, x1) + at(P, 50.0, x1 - 1, GX0 + WEB_T) + at(P, bd, GX0 + WEB_T - 1, front)
    body -= [at(P, bore, x1 - ft - 1, front + 1)] + [at(polar(P, PUMP_BOLT_R, turn + 120 * k), M8.d + THREAD_DRAW, x1 - ft + 1, x1 + 1) for k in range(3)]
    _valid(body, "pump hub")
    return body, front


def gear_plate(centre, turn):
    """Retaining plate in front of a big gear (the same part on the camshaft's and on the pump's)."""
    pd, pt = PUMP_PLATE
    x0 = GX0 + WEB_T + TOUCH
    body = at(centre, pd, x0, x0 + pt)
    notch = polar(centre, PIN_NOTCH[1], turn + 60)
    body -= [at(centre, PUMP_HUB[2] + 1.0, x0 - 1, x0 + pt + 1), at(notch, PIN_NOTCH[0], x0 - 1, x0 + pt + 1),
             ext(strip([notch, polar(centre, PIN_NOTCH[1] + 12, turn + 60)], PIN_NOTCH[0]), x0 - 1, x0 + pt + 1)]
    body -= [at(polar(centre, PUMP_BOLT_R, turn + 120 * k), M8.clearance("medium"), x0 - 1, x0 + pt + 1) for k in range(3)]
    _valid(body, "gear plate")
    return body, x0 + pt


# ----------------------------------------------------------------------------- tensioner and idler
def pulley(centre, d, sleeve_d):
    """A plain pulley for the back of the belt, dished at the front, turning on a fixed sleeve."""
    x0, x1 = E.BELT_X - PULLEY_W / 2, E.BELT_X + PULLEY_W / 2
    body = at(centre, d, x0, x1) - at(centre, sleeve_d + RUN, x0 - 1, x1 + 1) - at(centre, DISH[0], DISH[1], x1 + 1)
    _valid(body, "pulley")
    return body


def tensioner_hub(centre):
    """The part of the tensioner that does not turn: a backplate with an arm for the torque wrench and
    the sleeve the pulley runs on. The bolt hole is off the sleeve's centre, so turning the hub
    about its bolt moves the pulley into the belt."""
    pd, pt, arm, square, direction = TENSIONER_PLATE
    sd, front = TENSIONER_SLEEVE
    x0 = PAD_X + TOUCH
    tab = polar(centre, arm, direction)
    plate2 = unary_union([disc(centre, pd), strip([centre, tab], 16.0), disc(tab, 24.0)])
    body = ext(plate2, x0, x0 + pt) + at(centre, sd, x0 + pt - 0.5, front)
    hole = Pos(E.BELT_X, tab[0], zr(tab[1])) * Rot(direction, 0, 0) * Box(100, square, square)
    body -= [at(TB, M10.clearance("medium"), x0 - 1, front + 1), hole]
    _valid(body, "tensioner hub")
    return body


def idler_hub():
    sd, fd, ft, front = IDLER_SLEEVE
    x0 = PAD_X + TOUCH
    body = at(ID, fd, x0, x0 + ft) + at(ID, sd, x0 + ft - 0.5, front) - at(ID, IDLER_STUD[0] + 0.5, x0 - 1, front + 1)
    _valid(body, "idler hub")
    return body


# ----------------------------------------------------------------------------- front cover
def up(h):
    """A height above the joint as X along the engine."""
    return COVER0 + h


def poly2(*pts):
    return Polygon(*pts, align=None)


def step_area(tab):
    """The higher part of the face, as a shapely shape: round the camshaft gear and the tensioner, and the small tab (an outline, or None for the hollow behind it)."""
    s = unary_union([disc(C, 2 * COVER_STEP_R[0]), disc(TB, 2 * COVER_STEP_R[1])]).convex_hull
    if tab is None:
        return s
    from partlib.casting import outline as rounded
    return s.union(SPolygon([tuple(q) for q in rounded(tab)]))


def cast_text(words, y, h, size, x, up, turn=0.0, front=True):
    """Raised cast letters on a face across the engine: the middle of the line at (Y, height above the crank), read from the front or from the back."""
    import numpy as np
    flat = casting.raised(Rot(0, 0, turn) * Text(words, font_size=size, font_style=FontStyle.BOLD), -0.4, up)
    rows = [[0, 0, 1, x], [1, 0, 0, y], [0, 1, 0, zr(h)]] if front else [[0, 0, -1, x], [-1, 0, 0, y], [0, 1, 0, zr(h)]]
    return casting.MeshSolid(flat.m.transform(np.array(rows, float)))


def front_cover(out, joint2):
    """The cover: the rough casting from skin.py (thin flange, rounded shoulder, low step, posts, finned tower, hollow boss, thin ribs), then what
    is machined on it, cut exactly: the joint face, the seats of the bolts, the faces and bores of the tower, the crank ring and the pump ring."""
    body = skin.cover(sys.modules[__name__], out, 1.3 if os.environ.get("CASTING_COARSE") else 0.7)
    print(f"   rough casting {body.volume / 1000:.0f} cm3")
    F, ht = FAN_BOSS, FAN_TOWER[3]
    hub_d, seal_d, seal_w = DUST_SEAL
    m8c = M8.clearance("medium")
    bod, _, bx0, _ = FAN_BEARING
    hh = FAN_TOWER_IN[2]
    bc, _, _, bh, bthread, bdeep = BULGE
    tr, th, nose = skin.BULGE_TOP
    wy, wr, wx, wtop, whole = WADING_PLUG
    ears = [polar(P, ACCESS_PLATE[2], a) for a in ACCESS_BOLT_ANGLES]
    rd, rh, ed = ACCESS_RING
    # ---- faces
    pump_face = unary_union([disc(P, rd + 1.5)] + [strip([polar(P, 25.0, a), polar(P, ACCESS_PLATE[2] + 8.0, a)], ed + 4.0) for a in ACCESS_BOLT_ANGLES]).intersection(disc(P, 106.0))
    faces = [box(COVER0 - 10, COVER0, -400, 100, zr(-110), zr(310)), box(COVER0 - 10, up(60), -400, 100, zr(-110), zr(E.SUMP_FACE)),
             ext(pump_face, up(rh), up(rh + 9.0)), at(K, CRANK_NOSE_BOSS[0] + 6.0, CRANK_NOSE_BOSS[1], CRANK_NOSE_BOSS[1] + 6.0), at(F, 62.0, up(ht), up(ht + 8.0)),
             at(bc, 2 * tr + 5.0, up(th), up(th + 20.0)) - at(bc, 2 * nose, up(th - 1.0), up(th + 21.0)), at(bc, 2 * nose + 2.0, up(bh), up(bh + 5.0))]
    faces += [at(h, 23.0 if n == 1 else 21.4, up(COVER_LUG[COVER_BOLT_L[n]]), up(COVER_LUG[COVER_BOLT_L[n]] + 13.0)) for n, h in enumerate(HOLES + (E.COVER_BOLT_INSIDE,), 1)]
    body = cut(body, faces, "machined faces and bolt seats")
    # ---- bores and holes
    mouth = Plane(origin=(up(bh) + 0.01, bc[0], zr(bc[1])), z_dir=(-1, 0, 0)) * Cone(hardware.metric(bthread).d / 2 + 1.4, hardware.metric(bthread).d / 2, 1.4, align=(Align.CENTER, Align.CENTER, Align.MIN))
    cuts = [at(K, hub_d + 4.0, COVER0 - 1, CRANK_NOSE_BOSS[1] + 1), at(K, seal_d, CRANK_NOSE_BOSS[1] - seal_w, CRANK_NOSE_BOSS[1] + 1),
            at(P, ACCESS_HOLE_D, COVER0 - 1, up(40.0)), at(F, bod - 3.0, up(hh) - 3, up(ht) + 1), at(F, bod, up(bx0), up(ht) + 1), mouth]
    cuts += [at(e, M8.d + THREAD_DRAW, COVER0 - 1, up(rh) + 1) for e in ears]
    cuts += [at(h, m8c, COVER0 - 1, up(40.0)) for h in HOLES + (E.COVER_BOLT_INSIDE,)]
    cuts += [at(q, COVER_PIN[0] + 0.04, COVER0 - 1, COVER0 + COVER_PIN[2] + 0.3) for q in COVER_PINS]
    cuts += [cyl_z(whole, zr(E.SUMP_FACE) - 1.0, zr(wtop - 12.0), up(wx), wy), at(bc, hardware.metric(bthread).d + THREAD_DRAW, up(bh - bdeep), up(bh) + 1)]
    body = cut(body, cuts, "openings, bores, bolt holes")
    # ---- the caster's marks: three sunken hexagons with a number in each, an arrow, and the casting number on the back
    top = up(COVER_FACE + COVER_STEP)
    hexes = [extrude(Plane(origin=(top - 0.9, y, zr(z)), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * RegularPolygon(4.0, 6), amount=3.0, dir=(1, 0, 0)) for y, z in CAST_MARKS[3]]
    body = cut(body, hexes, "caster's hexagons")
    for (y, z), n in zip(CAST_MARKS[3], ("1", "11", "13")):
        body = body + cast_text(n, y, z, 4.4, top - 0.9, 0.7, turn=-38.0)
    arrow = Plane(origin=(top - 0.6, -44.0, zr(92.0)), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * (Rot(0, 0, -48.0) * Polygon((-6, -1.8), (0, -1.8), (0, -4.4), (3.4, -4.4), (6, 0), (3.4, 4.4), (0, 4.4), (0, 1.8), (-6, 1.8), align=None))
    body = body + extrude(arrow, amount=1.5, dir=(1, 0, 0))
    (ey, eh), ed_ = EJECTOR
    body = body - (at((ey, eh), ed_, up(COVER_FACE - 0.35), up(COVER_FACE + 4.0)) - at((ey, eh), ed_ - 1.3, up(COVER_FACE - 1.0), up(COVER_FACE + 5.0)))
    inside = up(COVER_FACE - COVER_WALL)
    for words, y, h, turn in CAST_NO:
        body = body + cast_text(words, y, h, 9.5, inside, 0.9, turn=turn, front=False)
    if len(body.solids()) != 1:
        raise RuntimeError(f"the front cover is in {len(body.solids())} pieces: {[round(q.volume, 1) for q in body.solids()]}")
    return body.largest()


def access_plate():
    """The plate over the pump gear with its three ears, and the gasket under it: (plate, gasket, front of the plate)."""
    pd, pt, br, ed = ACCESS_PLATE
    g0 = up(ACCESS_RING[1]) + TOUCH
    x0 = g0 + ACCESS_GASKET_T
    ears = [polar(P, br, a) for a in ACCESS_BOLT_ANGLES]
    flat = unary_union([disc(P, pd)] + [disc(e, ed) for e in ears]).buffer(2.5, quad_segs=8).buffer(-2.5, quad_segs=8)
    body = ext(flat, x0, x0 + pt) - [at(e, M8.clearance("medium"), x0 - 1, x0 + pt + 1) for e in ears]
    _valid(body, "access plate")
    ring2 = flat.difference(unary_union([disc(P, ACCESS_HOLE_D)] + [disc(e, M8.clearance("coarse")) for e in ears]))
    gasket = ext(ring2, g0, x0 - TOUCH)
    _valid(gasket, "access plate gasket")
    return body, gasket, x0 + pt


def fan_bearing():
    """The fan pulley's bearing, pressed in the cover's tower: two races with a recessed seal at each end."""
    od, bore, b0, b1 = FAN_BEARING
    F = FAN_BOSS
    body = ring(F, od - PRESS, bore + RUN, up(b0) + TOUCH, up(b1))
    for x0, x1 in ((up(b0) - 1, up(b0) + 1.0), (up(b1) - 1.0, up(b1) + 1)):
        body -= ring(F, od - 5.0, bore + 5.0, x0, x1)
    _valid(body, "fan pulley bearing")
    return body


def cover_parts(out, joint2):
    """The front cover and everything that sits on it, as {name: shape}."""
    parts = {"front cover": front_cover(out, joint2), "fan pulley bearing": fan_bearing()}
    reach = {}
    for n, h in enumerate(HOLES + (E.COVER_BOLT_INSIDE,), 1):
        length = COVER_BOLT_L[n]
        through = h in LONG or n == 14
        if through != (length >= 100):
            raise RuntimeError(f"cover bolt {n} is {length} long, which does not suit its hole")
        seat = COVER0 + COVER_LUG[length]
        reach[n] = length - (seat - (XB if through else JOINT))
        parts[f"front cover bolt {n}"] = bolt_x(fasteners.hex_flange_bolt, "M8", length, h, seat + TOUCH)
    print("      cover bolts reach into the block (3, 8, 10, 14) or the housing: " + ", ".join(f"{n}: {r:.1f}" for n, r in reach.items()))
    hub_d, seal_d, seal_w = DUST_SEAL
    parts["front cover dust seal"] = ring(K, seal_d - PRESS, hub_d + LIP, CRANK_NOSE_BOSS[1] - seal_w + TOUCH, CRANK_NOSE_BOSS[1])
    parts["pump access plate"], parts["access plate gasket"], front = access_plate()
    for k, a in enumerate(ACCESS_BOLT_ANGLES, 1):
        parts[f"access plate bolt {k}"] = bolt_x(fasteners.hex_flange_bolt, ACCESS_BOLT[0], ACCESS_BOLT[1], polar(P, ACCESS_PLATE[2], a), front + TOUCH)
    return parts


def ring(centre, od, bore, x0, x1):
    return at(centre, od, x0, x1) - at(centre, bore, x0 - 1, x1 + 1)


def bolt_x(kind, size, length, p, x_head):
    """Bolt along the engine, head to the front, the underside of its head at x_head."""
    return Pos(x_head, p[0], zr(p[1])) * Rot(0, 90, 0) * kind(size, length, threaded=False)


# ----------------------------------------------------------------------------- the cover on its own
def cover_only(folder):
    """Rebuild the front cover and what sits on it, on the joint as the housing has it."""
    out = outline()
    for name, shape in cover_parts(out, joint_face(out)).items():
        export.save(name, shape, folder, tolerance=0.03 if name == "front cover" else 0.01)


# ----------------------------------------------------------------------------- assembly
def main(folder):
    parts = {}
    theta = CRANK_DEG % 720
    out = outline()

    # ---- belt: set the tensioner, lay the belt, read off where the gear teeth have to be -----
    deg, (lmin, lmax) = set_tensioner()
    tn = polar(TB, ECC, deg)
    total, pieces = belt_run(tn)
    shift = -R24 * math.radians(theta)                       # the belt moves clockwise seen from the front
    belt2, phase = belt_shape(pieces, total, shift)
    print(f"belt: {total:.2f} mm = {total / E.BELT_PITCH:.3f} teeth with the tensioner turned to {deg:.1f} degrees (its travel takes the belt from {lmin:.1f} to {lmax:.1f} mm)")
    wraps = {"crank gear": pieces[0], "idler": pieces[2], "camshaft gear": pieces[4], "pump gear": pieces[6], "tensioner": pieces[8]}
    print("      wrap: " + ", ".join(f"{name} {abs(math.degrees(p[4])):.0f} deg" for name, p in wraps.items())
          + f"; teeth in mesh: crank {abs(pieces[0][4]) * R24 / E.BELT_PITCH:.1f}, camshaft {abs(pieces[4][4]) * R48 / E.BELT_PITCH:.1f}, pump {abs(pieces[6][4]) * R48 / E.BELT_PITCH:.1f}")
    clear = out.buffer(-RAIL_IN).difference(unary_union([disc(h, LUG_D) for h in HOLES]))
    gap = clear.exterior.distance(SPolygon(belt2.exterior.coords))
    if not clear.contains(SPolygon(belt2.exterior.coords)):
        raise RuntimeError("the belt runs through the housing's wall")
    print(f"      nearest the belt comes to the housing's joint flange or a bolt lug: {gap:.1f} mm")
    parts["timing belt"] = ext(belt2, BX0, BX1)

    # ---- housing ----------------------------------------------------------------------------
    print("timing gear housing:")
    body, face2, joint2 = housing(out)
    parts["timing gear housing"] = body
    holes = unary_union([disc(h, M8.clearance("coarse")) for h in BLOCK_HOLES] + [disc(d, E.HOUSING_DOWEL[0] + 0.5) for d in E.HOUSING_DOWELS] + [strip(KIDNEY, KIDNEY_W)])
    parts["housing gasket"] = ext(face2.difference(holes), XB, BACK)
    for i, (b, length) in enumerate(zip(E.HOUSING_BOLTS, HOUSING_BOLT_L), 1):
        parts[f"housing bolt {i}"] = bolt_x(fasteners.hex_flange_bolt, "M8", length, b, HOUSING_SEAT[length] + TOUCH)
    print("      housing bolts reach into the block: " + ", ".join(f"{i}: {length - (HOUSING_SEAT[length] - XB):.1f}" for i, length in enumerate(HOUSING_BOLT_L, 1)))
    for i, d in enumerate(E.HOUSING_DOWELS, 1):
        parts[f"housing locating pin {i}"] = at(d, E.HOUSING_DOWEL[0], PIN0 + 0.05, PIN1 - 0.05)
    for i, s in enumerate(E.PUMP_STUDS, 1):
        parts[f"injection pump stud {i}"] = at(s, M8.d, PUMP_FACE_X - PUMP_STUD_L[0], PUMP_FACE_X + PUMP_STUD_L[1])
    sx0 = CRANK_BOSS_X - E.CRANK_SEAL[2]
    parts["crankshaft front oil seal"] = ring(K, E.CRANK_SEAL[1] - PRESS, E.CRANK_SEAL[0] + LIP, sx0 + TOUCH, CRANK_BOSS_X)
    parts["camshaft oil seal"] = ring(C, E.CAM_SEAL[1] - PRESS, E.CAM_SEAL[0] + LIP, CAM_BOSS_X - E.CAM_SEAL[2] + TOUCH, CAM_BOSS_X)

    # ---- gears --------------------------------------------------------------------------------
    parts["crankshaft gear"] = crank_gear(phase["crank"])
    major, minor = CRANK_ORING
    parts["crank gear O-ring"] = Pos(E.CRANK_SEAT_END_X + minor + 0.2, 0, ZC) * Rot(0, 90, 0) * Torus(major, minor)
    cam_turn = -theta / 2                                        # the camshaft and the pump turn at half crank speed, the same way
    parts["camshaft gear"] = big_gear(phase["cam"], C, CAM_HUB[1] + RUN, slots=True, turn=cam_turn + 90)
    hub, hub_front = cam_hub(cam_turn)
    parts["camshaft gear hub"] = hub
    cplate, cplate_front = gear_plate(C, cam_turn + 90)
    parts["camshaft gear plate"] = cplate
    for k in range(3):
        parts[f"camshaft gear hub bolt {k + 1}"] = bolt_x(fasteners.hex_bolt, "M8", 16, polar(C, HUB_BOLT_R, cam_turn + 90 + 120 * k), cplate_front + TOUCH)
    wd, wt = CAM_WASHER
    parts["camshaft gear washer"] = ring(C, wd, hardware.metric(CAM_BOLT[0]).clearance("medium"), hub_front + TOUCH, hub_front + wt)
    parts["camshaft gear bolt"] = bolt_x(fasteners.hex_bolt, CAM_BOLT[0], CAM_BOLT[1], C, hub_front + wt + TOUCH)
    parts["injection pump gear"] = big_gear(phase["pump"], P, 50.0 + RUN, slots=True, turn=cam_turn + 30)
    phub, phub_front = pump_hub(cam_turn + 30)
    parts["injection pump hub"] = phub
    plate, plate_front = gear_plate(P, cam_turn + 30)
    parts["pump gear plate"] = plate
    for k in range(3):
        parts[f"pump gear bolt {k + 1}"] = bolt_x(fasteners.hex_bolt, "M8", 16, polar(P, PUMP_BOLT_R, cam_turn + 30 + 120 * k), plate_front + TOUCH)
    parts["pump hub nut"] = Pos(phub_front + TOUCH, P[0], zr(P[1])) * Rot(0, 90, 0) * fasteners.hex_nut(PUMP_NUT)

    # ---- tensioner and idler ----------------------------------------------------------------
    parts["tensioner pulley"] = pulley(tn, E.TENSIONER_D, TENSIONER_SLEEVE[0])
    parts["tensioner hub"] = tensioner_hub(tn)
    twd, twt = TENSIONER_WASHER
    parts["tensioner washer"] = ring(TB, twd, M10.clearance("medium"), TENSIONER_SLEEVE[1] + TOUCH, TENSIONER_SLEEVE[1] + twt)
    parts["tensioner bolt"] = bolt_x(fasteners.hex_flange_bolt, TENSIONER_BOLT[0], TENSIONER_BOLT[1], TB, TENSIONER_SLEEVE[1] + twt + TOUCH)
    parts["idler pulley"] = pulley(ID, E.IDLER_D, IDLER_SLEEVE[0])
    parts["idler hub"] = idler_hub()
    parts["idler stud"] = at(ID, IDLER_STUD[0], IDLER_STUD[1], IDLER_STUD[2])
    wx = IDLER_SLEEVE[3] + TOUCH
    parts["idler washer"] = ring(ID, 20.0, IDLER_STUD[0] + 0.5, wx, wx + 2.0)
    parts["idler nut"] = Pos(wx + 2.0 + TOUCH, ID[0], zr(ID[1])) * Rot(0, 90, 0) * fasteners.hex_nut("M10")

    # ---- front cover ------------------------------------------------------------------------
    print("front cover:")
    parts.update(cover_parts(out, joint2))
    gasket_holes = unary_union([disc(h, M8.clearance("coarse")) for h in HOLES] + [disc(q, COVER_PIN[0] + 0.5) for q in COVER_PINS])
    parts["front cover gasket"] = ext(joint2.difference(gasket_holes), JOINT, COVER0)
    parts["front cover sealing washer"] = ring(E.COVER_BOLT_INSIDE, COLUMN_D, M8.clearance("medium"), JOINT + TOUCH, COVER0 - TOUCH)
    for i, q in enumerate(COVER_PINS, 1):
        parts[f"front cover pin {i}"] = at(q, COVER_PIN[0], JOINT - COVER_PIN[1], COVER0 + COVER_PIN[2])

    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=0.03 if name in ("timing gear housing", "front cover", "timing belt") else 0.01)

    kg = lambda name, density: parts[name].volume / 1e6 * density
    lo, hi = parts["timing gear housing"].trimesh().bounds
    print(f"\nhousing {hi[1] - lo[1]:.0f} wide, {hi[2] - lo[2]:.0f} tall, {hi[0] - lo[0]:.1f} deep, {kg('timing gear housing', AL):.2f} kg in aluminium; "
          f"front cover {kg('front cover', AL):.2f} kg; camshaft gear {kg('camshaft gear', 7.85):.2f} kg; crank gear {kg('crankshaft gear', 7.85) * 1000:.0f} g")
    print(f"camshaft {math.hypot(*C):.1f} mm from the crank, pump {math.hypot(P[0] - C[0], P[1] - C[1]):.1f} from the camshaft; belt runs from X = {BX0:.2f} to {BX1:.2f}")

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"timing gear housing": "#b9bcc0", "housing gasket": "#6fa8a0", "housing bolt": "#c9a44a", "injection pump stud": "#c9ccd1",
              "crankshaft front oil seal": "#5a3a2a", "camshaft oil seal": "#1f2123", "timing belt": "#1b1c1e", "crankshaft gear": "#6f757c",
              "crank gear O-ring": "#1f2123", "camshaft gear": "#b08d3c", "camshaft gear hub": "#c9ccd1", "camshaft gear hub bolt": "#c9a44a",
              "camshaft gear washer": "#c9ccd1", "camshaft gear bolt": "#8d9399", "injection pump gear": "#8d9399", "injection pump hub": "#c9ccd1",
              "pump gear plate": "#d5d8dc", "pump gear bolt": "#c9a44a", "pump hub nut": "#c9a44a", "tensioner pulley": "#3d4246", "tensioner hub": "#c9ccd1",
              "tensioner bolt": "#7a9cc9", "idler pulley": "#3d4246", "idler hub": "#c9ccd1", "idler stud": "#c9ccd1", "idler washer": "#c9ccd1",
              "idler nut": "#c9a44a", "front cover": "#a9adb2", "front cover gasket": "#6fa8a0", "front cover bolt": "#c9a44a",
              "front cover dust seal": "#1f2123", "pump access plate": "#1e1f21", "access plate bolt": "#c9a44a",
              "housing locating pin": "#d5d8dc", "camshaft gear plate": "#d5d8dc", "tensioner washer": "#c9ccd1", "front cover sealing washer": "#c8743c",
              "front cover pin": "#d5d8dc", "fan pulley bearing": "#c9ccd1", "access plate gasket": "#6fa8a0"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "timing case.fsass").write_text(json.dumps({"name": "300Tdi timing case v11", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    def newest(section):        # the newest finished version of a section (one with a .fsass)
        done = [v for v in (ENGINE / section).iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
        return max(done, key=lambda v: int(v.name[1:])) if done else None
    checks = [newest(s) for s in ("01 block", "02 crank and pistons", "03 valve gear", "04 head", "06 oil system", "07 cooling", "08 fuel", "09 manifolds", "10 ancillaries")]
    for label, other in [(f"{o.parent.name} {o.name}", o) for o in checks if o is not None]:
        if not other.is_dir() or not list(other.glob("*.stl")):
            print(f"\nagainst {label}: NOT CHECKED, {other} has no parts yet")
            problems.append(f"{label} not built")
            continue
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    if "housing" in sys.argv[1:]:                  # only the housing casting, no checks
        export.save("timing gear housing", housing(outline())[0], HERE, tolerance=0.03)
        sys.exit(0)
    sys.exit(cover_only(HERE) if "cover" in sys.argv[1:] else main(HERE))
