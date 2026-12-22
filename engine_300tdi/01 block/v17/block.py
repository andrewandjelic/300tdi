"""300Tdi engine, section 1, version 17: cylinder block, main caps, plugs, dowels, the rear oil seal housing and the breather cover.

    python "engine_300tdi/01 block/v17/block.py"

What changed from v15: the whole outside of the casting is sculpted (skin.py, partlib.casting) from large photos of bare 300Tdi blocks, so
ribs, bosses and walls melt into each other with cast radii. Every machined face, bore and hole is still cut here, exactly.
    manifold side   new: the ribbed wall with its pockets, the zigzag rib, the slanted ribs over the sump rail, the stepped box at the front, the
                    two-hole pads (their faces are 30 further out than v15 had them), the rear lifting pad, two round-nosed lugs.
    pump side       pockets between raised ribs, slanted ribs, corner blocks with their large holes; closed towers round the two slots in the head face.
    mounts          the engine mount bosses are 15 to 18 higher up and 9 to 12 further out than v15 had them.
    ends            the front flange flares out of the body with webs; the rear end steps in beside cylinder 4.
    core plugs      all six are placed now: two are in the rear face, behind the camshaft and level with the front one (photos 08 and 15).
    blanking plugs  the catalogue's three rubber camshaft blanking plugs (ERR5034): in the three small holes along the cam housing's top.
    not plugs       v15's "jacket plug" 1 to 3 and "skirt plug" are tapped bosses on the real block: the four parts are gone, the holes are tapped.
    [E] still: the rear flange round the flywheel housing's bolts, the depth of the pockets.
The block has no STEP file: it is a mesh.

What changed in v15 (still in), from v14: the injection pump side, the front face's fixings and the breather cover, from photos of bare blocks (two solved
together, 1 to 3 px per 1000; reference/photos/bare parts/block) and of the bare coolant pump housing and side cover.
    openings   the two side openings' bolt pattern is 97 x 52.5 (v14: 106 x 54), the rear one's the front one's upside down.
    lift pump  its face stands 23 further out on a diamond-shaped boss, 4 lower.
    cam side   the cam housing is round-shouldered; a buttress under every follower guide bolt; a flat number pad over the lift
               pump; the oil filter's face is a skeleton with pockets; thicker ribs; lugs round the sump screws instead of a plain rail.
    front      the coolant pump housing's port is 20 higher and four-sided, its two lower fixings 23 and 80 lower: measured on the bare
               housing (tdi300, *_V8 names).
    rear       lugs round the flywheel housing's bolts instead of a wide flange [E: no photo shows the rear end's sides well].
    breather cover   redrawn from two photos of the bare part (ERR4706): a pocketed plate, a square dome, three tall posts and three plain holes; its
               own three M8 x 25 bolts go in the plain ones.
    Not checked: the manifold side below the ledge, and the sump rail's width.

What changed in v14 (still in), from v13, all on the rear face and all for the flywheel housing (ancillaries v4; numbers in
tdi300.py, "section 10 v4"):
    holes    the six tapped holes for the housing's bolts from behind (FLYWHEEL_HOUSING_BOLTS) are
             20 deep, for the M10 x 30 that come through the housing's 12 mm wall (v13: 12). Where
             the flange stands free of the crankcase they come out through its front.
    bolts    six clearance holes through the flange for the six M10 x 35 that go in from the
             front into the housing (FLYWHEEL_HOUSING_FRONT_BOLTS: where they are is a choice, no
             photo shows them).
    dowels   a 15 mm counterbore round two of the holes from behind for the ring dowels FRC2482
             (the catalogue's drawing has two on the rear face; which two is a choice).

What changed in v13 (still in), for the turbo (manifolds and turbo v1; numbers in tdi300.py, "manifolds and turbo"):
    plug     the large hex plug on the manifold side's skirt (v3 to v12's "gallery plug") is left
             out: the turbo's oil feed adaptor (ETC8820) screws into that M16 hole in its place. That
             this is where the feed comes from is a reading of the catalogue and photos, not a
             sighting. The hole and its boss have not changed.

What changed in v12 (still in), both for the dipstick (oil system v3; numbers in tdi300.py, "dipstick"):
    boss     the round boss low on the manifold side's skirt, which v3 to v11 drew with a blind
             20 mm hole and no known use, is where the dipstick tube goes in (the owner's photos).
             It is now a boss leaning up and out along the drilling (in place of the flat round
             pad), with a counterbore for the tube's end and its O-ring, and the drilling on
             through the skirt into the crankcase.
             Where the boss is on the skirt has not moved; the drilling's angle is an estimate.
    bracket  a boss with a tapped M8 hole on the side wall at the front, for the screw of the
             tube's bracket.

What changed in v11 (still in), all on the front face and all for the cooling system (section 7; numbers in
tdi300.py, section 7):
    port     the water pump housing's port: an ear at the top of the front face on the manifold
             side, with a three-cornered opening, a passage into the water jacket and three M8
             holes (LandyZone 90481 and 92518 show it beside the timing case). v2 to v10 drew a
             plain lug there, 9 mm proud; the ear's face is level with the front face.
    plug     the round 44 mm hole beside it, which v7 to v10 called the water port, is not where
             the pump's water goes in. The photos show something pressed into it: it is drawn
             with a core plug now (a new part; whether it is one of the catalogue's six is open).
    holes    two more tapped holes for the pump housing: its stud and its M8 x 65 bolt.

What changed in v10 (still in): the casting's finish, nothing else (same parts, same holes, same faces).
    corners  the rounded corners of the block's cross-section, of the front flange and of the
             rear flange are true arcs now (v2 to v9 drew each as six flats).
    ribs     every rib has a rounded top.
    bosses   bosses, pads and the belt along the skirt have a rounded outer rim, and the faces
             built from several pieces (side opening faces, two-bolt flanges) are one shape with
             blended corners.

What changed in v9 (still in), all for the oil system (section 6; numbers in tdi300.py, section 6):
    jets     four tapped holes for the piston cooling jets' banjo bolts, in the underside of
             main bearing webs 2 and 4, outside the caps on the cam side (where exactly is an
             estimate: the catalogue only shows that they bolt up from below).
    pick-up  the two bolts of main cap 4 have a tapped hole in the head, for the bolts of the
             oil pick-up pipe's bracket (the catalogue's two "setscrews" ERR3419).
    holes    the four holes of the oil filter adaptor's face and the holes of the two oil drain
             flanges are deeper, to take the catalogue's bolts. The oil filter adaptor's face is
             9 mm lower, clear of the foot of the cam housing above it.

What changed in v8 (still in): the parts the ledger (engine_300tdi/ledger) showed missing. The catalogue says
they exist and how many; its drawing shows roughly where; sizes are estimates (tdi300.py, "gaps
filled from the parts ledger").
    dowels   a ring dowel round each main cap bolt (10), and two in the head face round head
             bolts 1 and 10 (which two holes carry them is a choice, not a finding).
    T seals  the two side seals of the rear main cap, in a groove down each side of the cap; they
             stand 0.8 mm proud at the sump face, as the manual leaves them.
    gaskets  under the rear oil seal housing (the housing, seal and bolts moved back by its
             thickness), and a washer under the coolant drain plug.
    breather the cover on the front side opening of the cam side, from sellers' photos of ERR4706:
             six-hole plate, a dome, the outlet pipe pointing up; its gasket, the baffle behind it
             on one bolt, and the cover's three bolts (which three of the six holes is a choice;
             the others are thought to carry the injection pump's bracket). The bolt holes of both
             side openings are M8, as the catalogue's bolts are (v5 to v7 drew M6).
    front    one cover bolt fewer goes through into the block (the catalogue has four long cover
             bolts, not five): joint hole 5 is now the hole of a locating pin, and a second pin
             hole is added (tdi300.HOUSING_DOWELS).
Still missing, because nothing shows where they are: three of the six core plugs ERC4996, one of
the two gallery plugs ETC4922, the three camshaft blanking plugs ERR5034 (a rubber plug, perhaps
the small cup plugs drawn here as "jacket plug"), the second oil way plug, the two 15 mm ring
dowels (they come with the flywheel housing).

What changed in v7 (still in), both from section 5 (timing case; picks in "05 timing case/v1/photo_trace.py"):
    cam     the camshaft is 5 mm further down the follower line: 202.7 mm from the crank, not
            206.5. The timing belt (118 teeth) only closes round the gears at that distance, and
            the one sharp photo of the belt run agrees (tdi300.CAM_DROP2). The cam chest, the
            bearings and the thrust plate bolts moved with it; the follower bores did not.
    front   the front face is traced again from photos of the timing gear housing on the block
            and of its gasket lying on the bare face. The flange on the cam side reaches 44 mm
            further out (to Y = -205), the fifteen M8 holes are the ten housing bolts and the
            five long cover bolts (tdi300.HOUSING_BOLTS and friends, so block and housing cannot
            drift apart), each in a boss where it would otherwise come out in the water jacket,
            the oil hole to the housing moved, and the water port is 18 mm further over.
            v2 to v6 had read this face off one video frame.

What changed in v6 (still in): the depth of the head bolt holes. Section 4 found where the bolts seat
in the head, so each hole is now as deep as its bolt reaches plus 4 mm: 52 mm for the fourteen
M12, 29 mm for the four M10 (v5 had 40 mm for all, a guess).

What changed in v5 (still in): the cam side, which was wrong in v1 to v4. Section 3 (camshaft and valve gear) showed
that the pushrods lean 12.7 degrees and the followers sit at the very top of the block, so the
camshaft is higher and further out than v1 to v4 had it (reasons and sources: tdi300.py, section 3).
    cam     axis at Y = -93.8, 184.0 above the crank (was -72.5, 140). Four bearings: one in the
            front wall, the others under cylinders 2, 3 and 4 (the rear one was drawn in the rear
            wall). The cam runs in an open chest, not a close tunnel.
    bores   the follower bores lean 12.7 degrees, in line with the pushrods, and open into the chest.
    side    the cam housing is 14 mm further out and reaches up to the shelf under the head face;
            the two side openings, the lift pump and the oil filter head face are about 30 mm
            higher. Read off a level photo of the bare cam side (LandyZone thread 285234,
            attachment 73314), scaled by the follower spacing, heights taken from the row of guide
            bolt holes; +/- 6 mm. v2 to v4 had taken them from a photo shot from above.
    front   the cam thrust plate bolts moved with the cam. One gallery plug that v3 read off a
            video frame sat where a thrust plate bolt goes and is left out; the front face needs
            tracing again round the new cam position (section 5 will do it with the timing case).
Not re-traced: engine mount bosses and ribs on the cam side below the housing.

What changed in v4 (still in): the sump face, the main caps and the rear face, from photos of real
engines; the rear oil seal housing, its seal and bolts as parts.

What changed in v3 and v2 (still in): the front face from a video frame of a bare block, and the
two long sides from calibrated photos (lr4x4.com rebuild thread, Hobson Industries short engine).

All parts are in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank
with + to the front, Y + to the left (manifold side), Z up, crank axis at Z = CRANK_Z. Heights in
the tables below are relative to the crank axis.

Source marks: [M] manual, [C] maker's catalogue, [G] head gasket photo, [P] traced from photos,
[S] supplier listing, [E] estimate.
Still not real: rib pattern (representative), the outline of the rear flange outside the seal
housing land (hidden by the flywheel housing in every photo), how deep the rear recess and the
sump-face holes are, cap heights, which front holes are bolts and which dowels, oil drillings,
the inside of the cam chest.
"""
import json
import math
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "partlib").is_dir())
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(next(p for p in HERE.parents if (p / "tdi300.py").is_file())))
from build123d import *  # noqa: E402,F401,F403
from partlib import casting, export, fasteners, features, hardware  # noqa: E402
import tdi300 as E  # noqa: E402
import skin  # noqa: E402  (this folder)

# ----------------------------- PARAMETERS (mm) -----------------------------
DECK_LEFT_Y = 78.0          # [G] head face edge, manifold side
DECK_RIGHT_Y = -114.0       # [G] head face edge, cam side
RIM_H = 15.0                # [P] depth of the thick rim under the head face, manifold side
LEFT_WALL_Y = 73.0          # [E] manifold-side wall between the ribs
LEDGE_TOP_Z = 99.0          # [P] top of the sloping ledge on the manifold side
LEDGE_BOTTOM_Z = 67.0       # [P] bottom of that ledge, where the crankcase skirt starts
MOUTH_HALF_W = 105.5        # [P] half width of the crankcase mouth at the sump face
SKIRT_Y = 112.0             # [P+E] crankcase skirt outer face: the mouth plus a 6.5 mm wall
FLANGE_HALF_W = 133.0       # [P] half width of the sump flange
FLANGE_T = 12.0             # [E] sump flange thickness
CAM_FACE_Y = -128.0         # [E] outer face of the cam housing: the cam chest plus a 7 mm wall
CAM_ROUND = (26.0, 24.0)    # [Ph] rounding of the cam housing's bottom and top shoulders
CAM_HOUSING_TOP_Z = 234.0   # [P] top of the cam housing face (the cover faces reach 230)
CAM_HOUSING_BOTTOM_Z = 126.0  # [P] bottom of the cam housing face
SHELF_FACE_Y = -104.0       # [P] face under the head-face lip that takes the follower guide bolts
SHELF_T = 22.0              # [E] thickness of the head face over the followers
SHELF_BOTTOM_Z = 250.0      # [E] where the shelf face meets the slope down to the cam housing
DECK_EDGE_Y = -101.0        # [Ph] cam-side edge of the head face between the bolt columns (v14: a straight 8 mm lip out to -114)
GUIDE_COLUMN = (31.0, 240.0)   # [Ph] column round each follower guide bolt, flush with its seat: diameter, where it starts above the crank
DECK_PLATE = 12.0           # [E] thickness of the head face over the water jacket
CYL_WALL = 7.0              # [E] cylinder wall thickness
JACKET_DEPTH = 160.0        # [P] water jacket depth below the head face (its floor is at the drain plug)
JACKET_LEFT_Y = 61.0        # [E] inside face of the jacket, manifold side
JACKET_RIGHT_Y = -36.0      # [E] inside face of the jacket, cam side
JACKET_END = 58.0           # [E] jacket reach beyond the end bore centres
BOLT_BOSS_D = 22.0          # [E] head bolt boss diameter inside the jacket
CRANK_SWING = 94.0          # [E] radius cleared for crank webs and con rods
BORE_BOTTOM = 88.0          # [C] bottom of the bores above the crank axis (piston skirt at bottom centre)
MAIN_W = 26.0               # [E] width of main bearing webs 1 to 4 (shells are 24.53 [C])
MAIN_W_REAR = 36.0          # [P] width of rear main web 5: its centre is 18 mm from the rear face
CAP_H = 66.0                # [E] height of main caps 1 to 4
CAP_W = 118.0               # [P] width of main caps 1 to 4
REAR_CAP_W = 135.0          # [P] width of the rear main cap (its slot corners show on the rear face)
CAP_BOLT = hardware.metric("M12")   # [P] main cap bolt size, judged from the 12-point heads (manual: 133 Nm, no size)
CAP_BOLT_Y = E.CAP_BOLT_PITCH / 2   # [P] main cap bolts, distance each side of the crank axis
CAP_BOLT_L = 100.0          # [E] main cap bolt length under the head
CAP_PAD_STEP = 4.0          # [E] how far the bolt pads and the centre pad stand above the rest of a cap
CAP_WAIST = 3.5             # [P] how much narrower caps 1 to 4 are between the pads, each face
CAM_BEARING_BORE = 52.0     # [E] cam bearing bore in the block: the journal plus a 1.5 mm shell
CAM_CHEST_D = 56.0          # [E] diameter of the cam chest between the bearing webs
CAM_REAR_END_X = -214.0     # [P] rear end of the cam chest, just behind the last lobe
GUIDE_SEAT = 67.5           # [E] depth of each follower bore down its line (v5 and v6: 1.5 mm above the cam chest; the chest is now 5 mm lower)
ROLLER_SLOT = (14.5, 30.0, 86.0)   # [E] slot from each bore into the chest for the roller: along the engine, across, how far down the line
BOLT_COLUMN_OD = 27.0       # [Ph] head bolt columns on the cam side
GUIDE_BOLT_Z = 263.5        # [P] follower guide bolts, height above the crank axis
WATER_SLOT_Y = 59.0         # [G] water slots in the head face, manifold side
WATER_SLOT_L = 17.0         # [G] water slot length
WATER_SLOT_W = 10.0         # [G] water slot width
WATER_HOLE_Y = -27.0        # [G] water holes between the bores, cam side
WATER_HOLE_D = 12.0         # [G] drawn round; triangular and about 18 across in the gasket
NOTCH_X = 113.0             # [G] slots in the cam-side edge of the head face, each side of centre
NOTCH_W = 11.0              # [G] slot width
NOTCH_DEPTH = 20.0          # [G] slot depth in from the edge
CORE_PLUG_D = 52.2          # [S] core plug ERC4996
CORE_PLUG_PITCH = 123.0     # [P] spacing of the three core plugs (traced at 123.0, -0.5, -123.4)
CORE_PLUG_Z = 187.6         # [P] core plug centres above the crank axis
CORE_PLUG_DEPTH = 10.0      # [E] core plug cup depth
SMALL_PLUG_D = 19.5         # [P] small cup plugs low on the manifold side
WINDOW_XS = E.SIDE_OPENING_X_V15          # [Ph] centres of the front and rear side openings
WINDOW_Z = E.SIDE_OPENING_Z_V15           # [Ph] their centre height
WINDOW_FACE_W, WINDOW_FACE_H, WINDOW_W, WINDOW_H = E.SIDE_OPENING_FACE_V15     # [Ph] machined frame, opening
PAD_RISE = 4.0              # [E] machined faces stand this far off the cam housing
LIFT_PUMP_FACE_Y, LIFT_PUMP_X, LIFT_PUMP_Z, LIFT_PUMP_BOLT = E.LIFT_PUMP_FACE_V16      # [Ph] face, flange centre, stud height, half the studs' spacing
BUTTRESS = (27.0, 226.0, 250.0, -98.5)   # [Ph] buttress under each follower guide bolt: diameter, from, to (above the crank), Y of its axis
NUMBER_PAD = (-48.0, 56.0)  # [Ph] flat pad on the cam housing's top shoulder over the lift pump: X from, to
OIL_PORT_X = -3.5           # [P] two-bolt oval port under the lift pump
OIL_PORT_Z = 62.0           # [P] its height
FRONT_FLANGE_T = 14.0       # [E] thickness of the front flange that reaches out on the cam side
REAR_FLANGE_T = 14.0        # [E] thickness of the flange the flywheel housing bolts to
FRONT_GUSSETS = ((232.0, -164.0), (196.0, -188.0), (140.0, -196.0), (84.0, -196.0), (22.0, -184.0))    # [Ph] height above the crank, how far out each reaches
REAR_LUG = 14.0             # [E] radius of the lugs round the flywheel housing's bolts
REAR_RECESS = 3.0           # [E] how far the cast face sits below the machined land on the rear face
REAR_APERTURE_R = 110.0     # [P] the cast face is drawn inside the flywheel housing opening only (all the photos show)
REAR_LAND_R = 80.0          # [P] radius of the machined land round the crank
REAR_LUG_R = 15.5           # [P] radius of the lugs round the holes on that land
REAR_LAND_BOTTOM = -62.0    # [P] below this the rear face is machined right across
SIDE_HOLE_Y = 88.7          # [P] the two holes level with the crank on the rear face
SIDE_HOLE_D = 9.0           # [P] their diameter (one looks 13, the other 7; the light differs)
WALL_TAP = 5.0              # [E] depth of tapped holes into the thin crankcase skirt below the crank
SEAL_PLATE_T = 8.0          # [E] rear oil seal housing, thickness at the bolt lugs
SEAL_BORE = 112.0           # [P] bore that holds the seal, +/- 6
SEAL_COLLAR_H = 14.0        # [E] how far the seal collar stands off the plate
SEAL_COLLAR_WALL = 6.0      # [E] collar wall thickness
SEAL_BOTTOM = -62.0         # [P] flat bottom edge of the housing, above the crank axis
SEAL_L = 10.0               # [E] length of the seal itself
SUMP_HOLE_DEPTH = 14.0      # [E] depth of the sump bolt holes
T_SEAL_PROUD = 0.8          # [M] the side seals are cut off this far proud of the rear cap at the sump face
DRAIN_WASHER = (24.0, 1.5)  # [E] washer AFU1882L under the coolant drain plug: diameter, thickness
SIDE_BOLT_DEPTH = 18.0      # [E] depth of the M8 holes round the two side openings
BREATHER_GASKET_T = 0.8     # [E] gasket ERR2026 under the breather cover
BREATHER_PLATE_T = 8.0      # [E] thickness of the breather cover's flange
BREATHER_DOME = (60.0, 58.0, 23.0, 3.5, 1.0)   # [P] its dome: along the engine, height, how far it stands out, wall, how far its middle is above the opening's
BREATHER_PIPE = (-24.0, 18.0, 13.0, 32.0)      # [P] outlet pipe, pointing up: where along the engine from the cover's middle, outside, bore, length above the dome
BREATHER_BOLTS = (0, 2, 3)  # [E] which three of the six holes (numbered from 0 in COVER_BOLTS) take the cover's own bolts
BREATHER_BOLT_L = 25        # [C] FS108256
BAFFLE = (68.0, 52.0, 1.5)  # [E] baffle ERR874 inside the opening: along the engine, height, thickness
BAFFLE_BOLT_L = 25          # [C] 79027
# ---------------------------------------------------------------------------

# ---- traced tables: (X, Z above crank, ...) ----------------------------------------------------
COVER_BOLTS_AT = (E.SIDE_BOLTS_FRONT_V15, E.SIDE_BOLTS_REAR_V15)                # [Ph] six per opening, from its centre
COVER_BOLTS = COVER_BOLTS_AT[0]
OIL_FILTER_FACE = ((74, 118), (159, 118), (179, 34), (47, 34))                    # [P] corners of the face under the front opening (v4 shape, 30 higher). v9: all three tables 9 mm lower (the trace is +/- 6), so that the adaptor's flange clears the foot of the cam housing above it
OIL_FILTER_BOLTS = ((86, 105), (146, 104), (59, 40), (169, 38.5))                 # [P]
OIL_FILTER_POCKETS = (((78, 94), (99, 94), (99, 58), (66, 58)), ((131, 94), (150, 94), (161, 58), (131, 58)), ((72, 49), (157, 49), (160, 41.5), (69, 41.5)))    # [Ph] X, Z
OIL_FILTER_PORTS = ((115, 101, 14.0), (115, 72, 11.0))                            # [P] X, Z, diameter [E]
MOUNT_RIGHT = ((-117, -5), (-6, -6), (-119, -74), (-6, -74))                      # [P] engine mount bosses, cam side
MOUNT_LEFT = ((2.7, 5), (-111.2, 5), (3.4, -74), (-112.3, -74))                   # [P] engine mount bosses, manifold side
PAD_LEFT_FRONT = (159, 183, 203.5, 236)                                           # [P] X0, X1, Z0, Z1 of the machined pad
PAD_LEFT_REAR = (-174, -154, 205.5, 237)                                          # [P]
SMALL_PLUGS = ((78.4, 168.7), (78.3, 116.4), (14.5, 123.4))                       # [P] small cup plugs
BLIND_BOSS = (-124.5, 127.2)                                                      # [P] round boss, plug not visible
DRAIN_PLUG = (128.5, 124.7)                                                       # [P] hex plug at the jacket floor (coolant drain ERC9410)
TURBO_DRAIN = (1.0, 89.5)                                                         # [P] two-bolt flange on the ledge
GALLERY_PLUG = (47.2, 28.3)                                                       # [P] large hex plug on the skirt
SKIRT_PLUG = (-35.9, -44.3, 24.0)                                                 # [P] X, Z, diameter of the cup plug low on the skirt
TWO_HOLE_PADS = ((156, 179.5, -5), (156, 181, -74))                               # [P] hole X, hole X, Z
BIG_HOLE_BOSS = E.DIPSTICK_BOSS_AT                                                # [P] boss with a large hole: the dipstick tube's (v12)
LOW_LUG = (122.7, -71)                                                            # [P]
FRONT_LUG = (200, 274)                                                            # [P] Z range of the lug at the top front, manifold side
# ---- front face, as (Y, Z above crank): read off the video frame ---------------------------------
FRONT_EAR = ((-80, 262, 4), (-126, 260, 10), (-168, 238, 12), (-192, 206, 14), (-205, 150, 16), (-203, 64, 16), (-191, 12, 14),
             (-168, -18, 12), (-122, -42, 12), (-96, -62, 10), (-70, -64, 4))    # [P] outline of the cam-side flange, corner radius: the housing gasket's edge plus 3 mm
HOUSING_BOLTS = E.timing_holes_in_block_v8()                                      # [P] ten housing bolts and four long cover bolts, all M8
HOUSING_HOLE_DEPTH = 28.0                                                         # [E] the long cover bolts go 26 mm in
HOUSING_BOSS_D = 18.0                                                             # [E] boss round a hole that would otherwise break into the water jacket
THRUST_PLATE_BOLTS = tuple((E.CAMSHAFT_Y + s * E.THRUST_PLATE_BOLT_PITCH / 2, E.CAMSHAFT_Z) for s in (-1, 1))   # [P] either side of the cam
FRONT_OIL_HOLE = (E.FRONT_OIL_PORT[0], E.FRONT_OIL_PORT[1], 12.0)                 # [P] Y, Z, diameter [E]
FRONT_PLUGS = ((-45, 89, 15.0),)                                                  # [P] slotted gallery plug: Y, Z, diameter (v4 had a second at (-54, 188), where a thrust plate bolt goes)
COOLANT_PORT = (18.4, 219.0, 44.0)                                                # [P] round port into the jacket behind the water pump: Y, Z, diameter (48 in the photo; 44 leaves a wall to the head bolt)
# ---- sump face, as (X, Y): read off the underside photos [P +/- 4] ---------------------------------
CORNER_HOLES = ((197.5, -89.0, 18.5), (199.5, 86.0, 18.5), (-196.0, -88.0, 16.0), (-200.5, 89.0, 16.0))   # X, Y, diameter: one large hole in each corner boss
CORNER_BOSS_FRONT = 180.0                                                         # the front corner bosses reach back to here
CORNER_BOSS_REAR = -180.0                                                         # the rear ones reach forward to here
CORNER_BOSS_H = 30.0                                                              # [E] their height above the sump face
FRONT_SMALL_HOLES = ((220.0, -102.0), (223.0, 100.0))                             # 8 mm holes beside the front cap (not sump bolts: 22 are accounted for without them)
OIL_RETURN = (2.0, -91.0, 20.0, 19.0)                                             # X, Y, half bolt spacing, port diameter: flange for the oil return pipe
RAIL_STEPS = ((182.0, 232.0, -150.0, -132.0), (100.0, 185.0, 132.0, 143.0))       # X0, X1, Y0, Y1: where the sump face is wider than the rail [P rough]
# ---- rear face, as (Y, Z above crank) ------------------------------------------------------------
REAR_FLANGE = ((-133, E.SUMP_FACE, 0), (-152, E.SUMP_FACE + 22, 8), (-152, 52, 10), (-128, 78, 10), (-128, 112, 12),
               (-100, 138, 12), (78, 138, 12), (100, 112, 12), (128, 78, 10), (152, 52, 10),
               (152, E.SUMP_FACE + 22, 8), (133, E.SUMP_FACE, 0))                 # [E] outline with corner radius: drawn to carry the traced bolts
REAR_TAB = (9.5, 70.0)                                                            # [P] half width of the tab that carries the top seal housing bolt, and where it starts
SEAL_HOUSING_OUTLINE = ((-11, 94, 8), (11, 94, 8), (24, 76, 10), (84, 50, 11), (95, -30, 8), (96, SEAL_BOTTOM, 10),
                        (-96, SEAL_BOTTOM, 10), (-95, -30, 8), (-84, 50, 11), (-24, 76, 10))   # [P] outline of the seal housing with corner radius

ZC = E.CRANK_Z
FRONT_RECESS = ((-152, 218), (-112, 232), (-60, 226), (-8, 205), (22, 178), (24, 60), (-10, 20), (-60, -30), (-96, -44), (-150, -20), (-176, 12), (-187, 66), (-188, 148), (-177, 194))   # [Ph] inside edge of the land: Y, height
FRONT_ISLAND = ((-114.9, 62.9), (-69.3, 99.0), (-118.6, 117.4), (-100.0, 40.0))   # [Ph] the raised pad round the oil holes
FRONT_RECESS_DEPTH = 4.0    # [E] about 8 on the real one; the model's front wall is only 9 thick over the water jacket
BLANKING = (7.0, 13.5, 2.6, 9.0)           # [Ph+E] camshaft blanking plugs ERR5034 (three [C]; photo 23 shows two in place): stem, head, head's thickness, length in the hole
REAR_PLUG_D = (CORE_PLUG_D, COOLANT_PORT[2])         # [S], and as the front one (drawn 44, see COOLANT_PORT): bores of the two plugs in the rear face
REAR_PLUG_AT = (COOLANT_PORT[0], E.CRANK_Z + COOLANT_PORT[1])   # [Ph] the second one is level with the front one (photo 15: 113 to the side of the camshaft's, a little higher)
M12_D = hardware.metric("M12").d + 0.1               # engine mount bosses' holes
DECK = E.z(E.DECK_H)
SUMP = E.z(E.SUMP_FACE)
CAMY, CAMZ = E.CAMSHAFT_Y, E.z(E.CAMSHAFT_Z)
LEAN = math.radians(E.FOLLOWER_LEAN)
X0, X1 = E.BLOCK_REAR_X, E.BLOCK_FRONT_X
MAIN = [(x, MAIN_W_REAR if i == 4 else MAIN_W) for i, x in enumerate(E.MAIN_X)]
WEB1_IN = MAIN[0][0] - MAIN[0][1] / 2
WEB5_IN = MAIN[4][0] + MAIN[4][1] / 2
THREAD_DRAW = 0.1   # threads are not modelled: a tapped hole is drawn this much over the bolt size
FIT = 0.04          # a pressed dowel's hole is drawn this much over the dowel
M6, M8, M10, M16 = (hardware.metric(n) for n in ("M6", "M8", "M10", "M16"))
XS = X0 - E.REAR_SEAL_GASKET_T                      # back face of the rear oil seal housing's gasket
FACE_Y = CAM_FACE_Y - PAD_RISE                      # machined faces of the side openings
SIDE = hardware.metric(E.SIDE_COVER_THREAD)
if abs(MAIN[0][0] + MAIN_W / 2 - X1) > 0.5 or abs(MAIN[4][0] - MAIN_W_REAR / 2 - X0) > 0.5:
    raise RuntimeError("the end main bearing webs no longer finish on the end faces of the block")


def zr(rel):
    return ZC + rel


def box(x0, x1, y0, y1, z0, z1):
    return Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(abs(x1 - x0), abs(y1 - y0), abs(z1 - z0))


def xcyl(d, x0, x1, y, zz):
    return Pos((x0 + x1) / 2, y, zz) * Rot(0, 90, 0) * Cylinder(d / 2, abs(x1 - x0))


def ycyl(d, y0, y1, x, zz):
    return Pos(x, (y0 + y1) / 2, zz) * Rot(90, 0, 0) * Cylinder(d / 2, abs(y1 - y0))


def zcyl(d, z0, z1, x, y):
    return Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, abs(z1 - z0))


def dipstick_axis():
    """The dipstick drilling: the middle of its boss's face and the unit direction into the engine."""
    b = Vector(*E.DIPSTICK_DIR).normalized()
    pad = Vector(E.DIPSTICK_BOSS_AT[0], SKIRT_Y + 4, zr(E.DIPSTICK_BOSS_AT[1]))      # where the face of v11's round pad was
    return pad - b * E.DIPSTICK_BOSS[2], b


def shoulder(x):
    """A camshaft blanking plug's seat on the cam housing's sloping top: its middle and the unit direction into the engine."""
    return Vector(x, -115.0, zr(224.3)), Vector(0, 1, -1).normalized()


def blanking_plug(x):
    """[Ph] v16: rubber plug ERR5034 in one of the three small holes over the camshaft: a stem with a lip, and a flat round head."""
    q, d = shoulder(x)
    sd, hd, ht, sl = BLANKING
    body = along(q, d, hd, -ht, -0.02)
    body = fillet(body.edges().filter_by(GeomType.CIRCLE).sort_by(lambda e: (e.center() - q).dot(d))[0], 1.0)
    return body + along(q, d, sd, -1.0, sl)


def tup(v):
    return (v.X, v.Y, v.Z)


def along(p, b, d, t0, t1):
    """Cylinder of diameter d on the line p + t b, from t0 to t1."""
    a = p + b * t0
    return Solid.make_cylinder(d / 2, t1 - t0, Plane(origin=tup(a), z_dir=tup(b)))


def dipstick_boss():
    """The boss round the dipstick drilling, its face square to the drilling, the face's rim rounded."""
    p0, b = dipstick_axis()
    boss = along(p0, b, E.DIPSTICK_BOSS[0], 0.0, E.DIPSTICK_BOSS[1])
    rim = min(boss.edges().filter_by(GeomType.CIRCLE), key=lambda e: (e.center() - p0).length)
    return fillet([rim], SOFT)


def on_follower_line(a):
    """(Y, Z) of the point a mm down the follower line from the block's head face (negative = above)."""
    return E.FOLLOWER_Y - a * math.sin(LEAN), DECK - a * math.cos(LEAN)


def lcyl(d, a0, a1, x):
    """Cylinder of diameter d along the follower line of the follower at X = x, from a0 to a1 mm down it."""
    y, zz = on_follower_line((a0 + a1) / 2)
    return Pos(x, y, zz) * Rot(-E.FOLLOWER_LEAN, 0, 0) * Cylinder(d / 2, abs(a1 - a0))


SOFT = 1.5          # [E] round on the outer rim of bosses and pads
RIB_ROUND = 2.4     # [E] round on each side of a rib's top (ribs are 6 thick)


def on_wall(sketch, xc, zc, y0, y1):
    """Push a sketch drawn in the X-Z plane (centred on xc, zc; it must be the same upside down) from y0 to y1."""
    plane = Plane(origin=(xc, min(y0, y1), zc), x_dir=(1, 0, 0), z_dir=(0, 1, 0))
    return extrude(plane * sketch, amount=abs(y1 - y0), dir=(0, 1, 0))


def rrect_y(xc, zc, w, h, r, y0, y1):
    """Rounded rectangle w x h (corner radius r) in the X-Z plane, spanning y0..y1 (a list of one piece)."""
    return [on_wall(RectangleRounded(w, h, r), xc, zc, y0, y1)]


def obround_y(xc, zc, half, d_mid, d_end, y0, y1):
    """Two-bolt flange in the X-Z plane: a disc in the middle, an ear each side, a web between,
    the corners between them blended (a list of one piece)."""
    sk = Circle(d_mid / 2) + Pos(-half, 0) * Circle(d_end / 2) + Pos(half, 0) * Circle(d_end / 2) + Rectangle(2 * half, d_end)
    sk = offset(offset(sk, 3.0, kind=Kind.ARC), -3.0, kind=Kind.ARC)
    if len(sk.faces()) != 1:
        raise RuntimeError("a two-bolt flange did not come out as one outline")
    return [on_wall(sk, xc, zc, y0, y1)]


def rib(xa, za, xb, zb, y0, y1, t=6.0):
    """Straight rib on a side wall from (xa, za) to (xb, zb), t thick, spanning y0..y1, with a
    rounded top (the top is the side away from the engine's middle)."""
    length = math.hypot(xb - xa, zb - za)
    ang = math.degrees(math.atan2(zb - za, xb - xa))
    bar = Box(length, abs(y1 - y0), t)
    top = bar.edges().filter_by(Axis.X).group_by(Axis.Y)[-1 if y0 + y1 > 0 else 0]
    bar = fillet(top, min(RIB_ROUND, t / 2 - 0.3, abs(y1 - y0) - 0.2))
    return Pos((xa + xb) / 2, (y0 + y1) / 2, (za + zb) / 2) * Rot(0, -ang, 0) * bar


def soften(pieces, r=SOFT):
    """Round the outer rim of each boss or pad on a side wall (the end away from the engine's
    middle). A piece that will not take the round is left as it was."""
    done, left = [], 0
    for p in pieces:
        try:
            centre = p.center()
            q = fillet(p.edges().group_by(Axis.Y)[-1 if centre.Y > 0 else 0], r)
            if q.is_valid and len(q.solids()) == 1 and 0 < q.volume < p.volume:
                done.append(q)
                continue
        except Exception:           # noqa: BLE001  (a finish, not a fit)
            pass
        left += 1
        done.append(p)
    if left:
        print(f"   ({left} of {len(pieces)} pieces kept a sharp rim)")
    return done


def arc_face(points, place):
    """Face with true arcs at the marked corners: points [(y, z, corner radius)], place(y, z) -> the 3D point."""
    groups = []
    for i in range(len(points)):
        (ay, az, _), (cy, cz, _) = points[i - 1], points[(i + 1) % len(points)]
        trio = [(ay, az, 0), points[i], (cy, cz, 0)]
        groups.append(rounded(trio, n=2)[1:4] if points[i][2] > 0 else [(points[i][0], points[i][1])])
    edges = []
    for k, g in enumerate(groups):
        if len(g) == 3:
            edges.append(Edge.make_three_point_arc(*[Vector(*place(*q)) for q in g]))
        nxt = groups[(k + 1) % len(groups)][0]
        if math.dist(g[-1], nxt) > 1e-6:
            edges.append(Edge.make_line(Vector(*place(*g[-1])), Vector(*place(*nxt))))
    return Face(Wire(edges))


def rounded(points, n=6):
    """Polygon [(y, z, corner radius)] -> [(y, z)] with the marked corners rounded."""
    out = []
    for i, (by, bz, r) in enumerate(points):
        if r <= 0:
            out.append((by, bz))
            continue
        ay, az, _ = points[i - 1]
        cy, cz, _ = points[(i + 1) % len(points)]
        u = (ay - by, az - bz)
        v = (cy - by, cz - bz)
        lu, lv = math.hypot(*u), math.hypot(*v)
        u, v = (u[0] / lu, u[1] / lu), (v[0] / lv, v[1] / lv)
        half = math.acos(max(-1.0, min(1.0, u[0] * v[0] + u[1] * v[1]))) / 2
        t = min(r / math.tan(half), 0.45 * lu, 0.45 * lv)
        r = t * math.tan(half)
        bis = (u[0] + v[0], u[1] + v[1])
        lb = math.hypot(*bis)
        c = (by + bis[0] / lb * r / math.sin(half), bz + bis[1] / lb * r / math.sin(half))
        a0 = math.atan2(bz + u[1] * t - c[1], by + u[0] * t - c[0])
        a1 = math.atan2(bz + v[1] * t - c[1], by + v[0] * t - c[0])
        da = (a1 - a0 + math.pi) % (2 * math.pi) - math.pi
        out += [(c[0] + r * math.cos(a0 + da * k / n), c[1] + r * math.sin(a0 + da * k / n)) for k in range(n + 1)]
    return out


def _valid(body, what):
    """Stop at the first step that breaks the solid, so the cause is named."""
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError(f"step '{what}' left the block invalid ({len(body.solids())} solids)")


def join(body, pieces, what):
    """Union one piece at a time; say how much was added."""
    before = body.volume
    for p in pieces:
        body = body + p
    print(f"   add {what:26s} +{(body.volume - before) / 1000:9.1f} cm3")
    _valid(body, what)
    return body


def cut(body, tools, what):
    """Subtract and prove material came off (a bad cutter cancels a cut without an error)."""
    before = body.volume
    body = body - tools
    removed = before - body.volume
    if removed < 1:
        raise RuntimeError(f"cut '{what}' removed nothing")
    print(f"   cut {what:26s} -{removed / 1000:9.1f} cm3")
    _valid(body, what)
    return body


def cylinder_block():
    dh, sf = E.DECK_H, E.SUMP_FACE
    shelf_under = DECK - SHELF_T
    face_y0 = FACE_Y
    low_y0, low_y1 = -SKIRT_Y - 6, -SKIRT_Y + 1
    rim_y, sk0, sk1 = DECK_LEFT_Y, SKIRT_Y - 1, SKIRT_Y + 5
    plug_x = (CORE_PLUG_PITCH, 0.0, -CORE_PLUG_PITCH)
    dsx, dsz, dsy = E.DIPSTICK_SCREW
    er, eback = E.PUMP_PORT_EAR
    y2, v2 = E.PUMP_LEG_BOLTS_V8[1]
    # ---- the rough casting (skin.py), then its machined faces planed off -----------------------
    body = skin.rough_casting(1.6 if os.environ.get("BLOCK_COARSE") else 1.2, front_flange=list(FRONT_EAR), front_t=FRONT_FLANGE_T,
                              rear_lugs=tuple(E.FLYWHEEL_HOUSING_BOLTS) + tuple(E.FLYWHEEL_HOUSING_FRONT_BOLTS), rear_t=REAR_FLANGE_T,
                              port_ear=(skin.hull2([(y, v, er) for y, v in E.PUMP_PORT_BOLTS_V8] + [(60.0, 215.0, er)]), eback),
                              leg_lug=(skin.hull2([(y2, v2, 12.0), (y2 - 28.0, v2, 16.0)]), 30.0))
    print(f"   rough casting {body.volume / 1000:.0f} cm3")
    far = 40.0
    face = [box(X0 - far, X1 + far, -300, 300, DECK, DECK + far), box(X0 - far, X1 + far, -300, 300, SUMP - far, SUMP),
            box(X1, X1 + far, -300, 300, SUMP - 2, DECK + 2), box(X0 - far, X0, -300, 300, SUMP - 2, DECK + 2),
            box(X0 - 2, X0 + 8.0, -160, -46.5, zr(136), zr(235))]                                    # the pad round the plug behind the camshaft stands 8 in from the rear face
    for wx in WINDOW_XS:
        face.append(box(wx - 66, wx + 66, FACE_Y - 20, FACE_Y, zr(WINDOW_Z - 52), zr(WINDOW_Z + 52)))
    face.append(box(LIFT_PUMP_X - 60, LIFT_PUMP_X + 60, LIFT_PUMP_FACE_Y - 20, LIFT_PUMP_FACE_Y, zr(135), zr(212)))
    face.append(extrude(arc_face([(x, v, 7.0) for x, v in ((72, 127), (162, 127), (185, 27.5), (41, 27.5))], lambda x, v: (x, low_y0 - 20, zr(v))), amount=20.0, dir=(0, 1, 0)))
    face += [ycyl(27, -120, SHELF_FACE_Y - 2.5, fx, zr(GUIDE_BOLT_Z)) for fx in E.FOLLOWER_X]         # the guide bolts' seats
    face += [ycyl(37, skin.MOUNT_FACE_R - 15, skin.MOUNT_FACE_R, x, zr(v)) for x, v in skin.MOUNTS] + [ycyl(2 * r + 3, y - 15, y, x, zr(v)) for x, v, y, r in skin.SMALL_R]
    face += [on_wall(offset(make_hull((Sketch() + [Circle(15), Pos(-22, 0) * Circle(10.5), Pos(22, 0) * Circle(10.5)]).edges()), 5.0), OIL_PORT_X, zr(OIL_PORT_Z), low_y0 - 20, low_y0)]
    face += [ycyl(37, skin.MOUNT_FACE_L, skin.MOUNT_FACE_L + 15, x, zr(v)) for x, v in skin.MOUNTS_L]
    x, v, y, r = skin.SMALL_L
    face.append(ycyl(2 * r + 3, y, y + 15, x, zr(v)))
    face += [ycyl(27, y, y + 15, x, zr(v)) for x, v, y in skin.TAPPED_L]
    face += [box(125, 212, 146, 165, zr(-20), zr(30)), box(100, 196, 149, 165, SUMP - 2, zr(-40)), box(198, 228, 112, 130, zr(184), zr(222))]
    face += [ycyl(33, DECK_LEFT_Y, DECK_LEFT_Y + 15, DRAIN_PLUG[0], zr(DRAIN_PLUG[1])), ycyl(24, dsy, dsy + 15, dsx, zr(dsz)), ycyl(50, sk1 - 1, sk1 + 15, GALLERY_PLUG[0], zr(GALLERY_PLUG[1])),
             box(TURBO_DRAIN[0] - 18, TURBO_DRAIN[0] + 18, 98, 115, zr(66), zr(108))]
    face += [xcyl(31, X0 + REAR_FLANGE_T, X0 + REAR_FLANGE_T + 13, y, zr(v)) for y, v in E.FLYWHEEL_HOUSING_FRONT_BOLTS]
    face += [along(q, d, 16.0, -8.0, 0.0) for q, d in (shoulder(x) for x in skin.SHOULDER_HOLES)]      # seats of the camshaft blanking plugs
    p0, b = dipstick_axis()
    face.append(along(p0, b, 36.0, -40.0, 0.0))                                                     # room round the dipstick boss's face
    body = cut(body, face, "machined faces")
    if export.detail():                                                                             # the casting number stands up on the pump side
        num = Plane(origin=(-118.0, -102.0, zr(76.0)), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * Text("HRC 2552/B", 15.0, font_style=FontStyle.BOLD)
        body = join(body, [extrude(num, amount=5.8)], "casting number")

    # ---- cylinders and water jacket ---------------------------------------------------------
    body = cut(body, [zcyl(E.BORE, zr(BORE_BOTTOM), DECK + 1, cx, 0) for cx in E.CYL_X], "cylinder bores")
    jz0, jz1 = DECK - JACKET_DEPTH, DECK - DECK_PLATE
    jacket = box(E.CYL_X[3] - JACKET_END, E.CYL_X[0] + JACKET_END, JACKET_RIGHT_Y, JACKET_LEFT_Y, jz0, jz1)
    jacket -= [zcyl(E.BORE + 2 * CYL_WALL, jz0 - 1, jz1 + 1, cx, 0) for cx in E.CYL_X]
    jacket -= [zcyl(BOLT_BOSS_D, jz0 - 1, jz1 + 1, x, y) for x, y, *_ in E.HEAD_BOLTS if y > 0]
    jacket -= [xcyl(HOUSING_BOSS_D, X1 - 36, X1, y, zr(v)) for y, v in E.PUMP_PORT_BOLTS_V8]                 # bosses for the pump port's bolts
    jacket -= [xcyl(HOUSING_BOSS_D, X1 - HOUSING_HOLE_DEPTH - 5, X1, y, zr(v)) for y, v in HOUSING_BOLTS]    # bosses for the timing case bolts
    body = cut(body, jacket, "water jacket")

    # ---- crankcase ---------------------------------------------------------------------------
    body = cut(body, box(WEB5_IN, WEB1_IN, -MOUTH_HALF_W, MOUTH_HALF_W, SUMP - 1, ZC), "crankcase below crank")
    faces = [WEB1_IN] + [v for x, w in MAIN[1:4] for v in (x + w / 2, x - w / 2)] + [WEB5_IN]
    bays = [(faces[i + 1], faces[i]) for i in range(0, len(faces), 2)]
    body = cut(body, [xcyl(2 * CRANK_SWING, a, b, 0, ZC) for a, b in bays], "crank bays")
    body = cut(body, [box(WEB1_IN - 0.3, X1 + 1, -CAP_W / 2, CAP_W / 2, SUMP - 1, ZC),
                      box(X0 - 1, WEB5_IN + 0.3, -REAR_CAP_W / 2, REAR_CAP_W / 2, SUMP - 1, ZC)], "end cap slots")
    # bosses inside the mouth, flush with the sump face: one in each corner and the oil return flange
    swing = xcyl(2 * CRANK_SWING, X0, X1, 0, ZC)
    ox, oy, ohalf, _ = OIL_RETURN
    inside = [box(CORNER_BOSS_FRONT, WEB1_IN + 1, s * 70, s * (MOUTH_HALF_W + 1), SUMP, SUMP + CORNER_BOSS_H) - swing for s in (-1, 1)]
    inside += [box(WEB5_IN - 1, CORNER_BOSS_REAR, s * 70, s * (MOUTH_HALF_W + 1), SUMP, SUMP + CORNER_BOSS_H) - swing for s in (-1, 1)]
    inside += [zcyl(30, SUMP, SUMP + 25, ox + s * ohalf, oy) for s in (-1, 1)]
    inside.append(box(ox - ohalf, ox + ohalf, oy - 15, oy + 15, SUMP, SUMP + 25))
    inside.append(box(ox - ohalf - 15, ox + ohalf + 15, -MOUTH_HALF_W - 1, oy, SUMP, SUMP + 25))
    body = join(body, inside, "bosses inside the mouth")
    body = cut(body, xcyl(E.MAIN_HOUSING, X0 - 1, X1 + 1, 0, ZC), "main bearing bore")
    tap = CAP_BOLT_L - CAP_H + 5
    body = cut(body, [zcyl(CAP_BOLT.d + THREAD_DRAW, ZC - 0.5, ZC + tap, x, s * CAP_BOLT_Y)
                      for x, _ in MAIN for s in (-1, 1)], "main cap bolt holes")
    dd, _, dl = E.MAIN_CAP_DOWEL
    body = cut(body, [zcyl(dd + FIT, ZC - 0.5, ZC + dl / 2 + 0.3, x, s * CAP_BOLT_Y) for x, _ in MAIN for s in (-1, 1)], "main cap dowel seats")
    jet = hardware.metric(E.JET_BOLT[0])
    body = cut(body, [zcyl(jet.d + THREAD_DRAW, ZC - 0.5, ZC + E.JET_HOLE_DEPTH, E.MAIN_X[w] + s * E.JET_X, jy) for w in E.JET_WEBS for s, jy in zip((1, -1), E.JET_Y)],
               "piston cooling jet bolt holes")
    body = join(body, [dipstick_boss()], "dipstick boss")                                           # v12: after the crankcase, so it also closes round the drilling inside

    # ---- cam chest, bearings and follower bores -----------------------------------------------
    webs = [(x - w / 2, x + w / 2) for x, w in zip(E.CAM_BEARING_X, E.CAM_BEARING_W)]              # front to rear
    if abs(webs[0][1] - X1) > 0.5:
        raise RuntimeError("the front cam bearing no longer ends on the front face of the block")
    ends = [webs[0][0]] + [v for a, b in webs[1:] for v in (b, a)] + [CAM_REAR_END_X]
    chest = [xcyl(CAM_CHEST_D, ends[i + 1], ends[i], CAMY, CAMZ) for i in range(0, len(ends), 2)]
    body = cut(body, chest, "cam chest")
    body = cut(body, [xcyl(CAM_BEARING_BORE, a - 0.5, b + (1 if i == 0 else 0.5), CAMY, CAMZ) for i, (a, b) in enumerate(webs)],
               "cam bearing bores")
    body = cut(body, [lcyl(E.FOLLOWER_BORE, -12, GUIDE_SEAT, fx) for fx in E.FOLLOWER_X], "follower bores")
    sw, sa, sd = ROLLER_SLOT
    sy, sz = on_follower_line((GUIDE_SEAT - 3 + sd) / 2)
    body = cut(body, [Pos(fx, sy, sz) * Rot(-E.FOLLOWER_LEAN, 0, 0) * Box(sw, sa, sd - GUIDE_SEAT + 3) for fx in E.FOLLOWER_X], "roller slots")
    gy = on_follower_line((E.DECK_H - GUIDE_BOLT_Z) / math.cos(LEAN))[0]                            # bore axis at the guide bolts
    body = cut(body, [ycyl(M6.d + THREAD_DRAW, SHELF_FACE_Y - 4, gy - E.FOLLOWER_BORE / 2 + 2, fx, zr(GUIDE_BOLT_Z))
                      for fx in E.FOLLOWER_X], "guide bolt holes")

    # ---- cam-side openings and their bolt holes ----------------------------------------------
    y_out = face_y0 - 1
    side = []
    y_in = CAMY - CAM_CHEST_D / 2 + 1                                                               # just through the wall into the chest
    for wx in WINDOW_XS:
        side += rrect_y(wx, zr(WINDOW_Z), WINDOW_W, WINDOW_H, 10, y_out, y_in)
    sx0, sx1, sv0, sv1 = E.LIFT_PUMP_SLOT_V16                                                      # v16: 20 x 44, round at the top (v15: 13 x 32)
    lever = arc_face([(sx0, sv0, 4.0), (sx1, sv0, 4.0), (sx1, sv1, 9.5), (sx0, sv1, 9.5)], lambda x, v: (x, LIFT_PUMP_FACE_Y - 1, zr(v)))
    side.append(extrude(lever, amount=y_in + 4 - LIFT_PUMP_FACE_Y + 1, dir=(0, 1, 0)))
    side.append(box(-133.0, -96.0, y_out, -115.5, zr(158.0), zr(199.0)))                            # v15: room for the vacuum pump's plunger foot, just into the cam chest
    body = cut(body, side, "side openings")
    studs = [ycyl(M8.d + THREAD_DRAW, LIFT_PUMP_FACE_Y - 1, LIFT_PUMP_FACE_Y + 22, LIFT_PUMP_X + s * LIFT_PUMP_BOLT, zr(LIFT_PUMP_Z)) for s in (-1, 1)]
    for wx, pattern in zip(WINDOW_XS, COVER_BOLTS_AT):
        studs += [ycyl(SIDE.d + THREAD_DRAW, y_out, face_y0 + SIDE_BOLT_DEPTH, wx + bx, zr(WINDOW_Z + bz)) for bx, bz in pattern]
    # v15: pockets in the oil filter's face, which leave a frame, a middle column with the two ports and a cross rib
    for poly in OIL_FILTER_POCKETS:
        sk = arc_face([(x, v, 5.0) for x, v in poly], lambda x, v: (x, low_y0 - 1.0, zr(v)))
        studs.append(extrude(sk, amount=6.0, dir=(0, 1, 0)))
    studs += [ycyl(M10.d + THREAD_DRAW, low_y0 - 1, low_y0 + E.OIL_FILTER_BOLT_DEPTH, x, zr(v)) for x, v in OIL_FILTER_BOLTS]
    studs += [ycyl(d, low_y0 - 1, low_y0 + 24, x, zr(v)) for x, v, d in OIL_FILTER_PORTS]
    studs += [ycyl(12, low_y0 - 1, low_y0 + 12, OIL_PORT_X, zr(OIL_PORT_Z))]
    studs += [ycyl(M8.d + THREAD_DRAW, low_y0 - 1, low_y0 + E.DRAIN_BOLT_DEPTH, OIL_PORT_X + s * 22, zr(OIL_PORT_Z)) for s in (-1, 1)]
    studs += [ycyl(M12_D, skin.MOUNT_FACE_R - 1, skin.MOUNT_FACE_R + 16, x, zr(v)) for x, v in skin.MOUNTS]
    studs += [ycyl(d, y - 1, y + 14, x, zr(v)) for (x, v, y, _), d in zip(skin.SMALL_R, (M6.d + THREAD_DRAW, M8.d + THREAD_DRAW))]
    studs += [ycyl(d, -140, -107, x, zr(v)) for x, v, d in skin.CORNER_HOLES_R]
    studs += [along(q, d, BLANKING[0] + 0.1, -12.0, 9.5) for q, d in (shoulder(x) for x in skin.SHOULDER_HOLES)]
    body = cut(body, studs, "cam-side tapped holes")

    # ---- manifold-side holes -----------------------------------------------------------------
    left = [ycyl(CORE_PLUG_D, JACKET_LEFT_Y - 1, rim_y + 8, px, zr(CORE_PLUG_Z)) for px in plug_x]
    left += [ycyl(M8.d + THREAD_DRAW, y - 16, y + 1, x, zr(v)) for x, v, y in skin.TAPPED_L]
    left.append(ycyl(M8.d + THREAD_DRAW, 95, 113, 202.8, zr(202.6)))
    left.append(ycyl(M16.d + THREAD_DRAW, JACKET_LEFT_Y - 1, rim_y + 1, DRAIN_PLUG[0], zr(DRAIN_PLUG[1])))
    left.append(ycyl(16, 72, 99, TURBO_DRAIN[0], zr(TURBO_DRAIN[1])))
    left.append(ycyl(M16.d + THREAD_DRAW, sk1 - 13, sk1, GALLERY_PLUG[0], zr(GALLERY_PLUG[1])))
    left += [ycyl(M12_D, skin.MOUNT_FACE_L - 16, skin.MOUNT_FACE_L + 1, x, zr(v)) for x, v in skin.MOUNTS_L]
    left += [ycyl(M10.d + THREAD_DRAW, y - 24, y + 1, x, zr(v)) for x, v, y in ((173.0, 8.0, 146), (151.0, 8.0, 146), (173.0, -68.0, 149), (149.5, -68.0, 149))]
    left.append(ycyl(M8.d + THREAD_DRAW, 130, 150, 117.0, zr(-57.0)))
    p0, b = dipstick_axis()                                                                         # v12: the dipstick's counterbore and drilling (v11: a blind 20 mm hole)
    cb_d, cb_depth, bore_d = E.DIPSTICK_BORE
    left += [along(p0, b, cb_d, -2.0, cb_depth), along(p0, b, bore_d, cb_depth - 1.0, 75.0)]
    left.append(ycyl(M8.d + THREAD_DRAW, dsy - 15.0, dsy + 1.0, dsx, zr(dsz)))                      # v12: the tube bracket's screw
    left.append(ycyl(M8.d + THREAD_DRAW, skin.SMALL_L[2] - 14, skin.SMALL_L[2] + 1, skin.SMALL_L[0], zr(skin.SMALL_L[1])))
    body = cut(body, left, "manifold-side holes")

    # ---- head face ---------------------------------------------------------------------------
    body = cut(body, [zcyl(hardware.metric(t).d + THREAD_DRAW, DECK - E.head_bolt_reach(y, length) - E.HEAD_BOLT_HOLE_SPARE, DECK + 1, x, y)
                      for x, y, t, length in E.HEAD_BOLTS], "head bolt holes")
    hd, _, hl = E.HEAD_DOWEL
    body = cut(body, [zcyl(hd + FIT, DECK - hl / 2 - 0.3, DECK + 1, E.HEAD_BOLTS[k][0], E.HEAD_BOLTS[k][1]) for k in E.HEAD_DOWEL_BOLTS], "head dowel seats")
    water, half = [], (WATER_SLOT_L - WATER_SLOT_W) / 2
    for sx in (188.0, 30.0, -30.0, -188.0):                                                         # [G]
        water += [box(sx - half, sx + half, WATER_SLOT_Y - WATER_SLOT_W / 2, WATER_SLOT_Y + WATER_SLOT_W / 2, jz1 - 1, DECK + 1),
                  zcyl(WATER_SLOT_W, jz1 - 1, DECK + 1, sx - half, WATER_SLOT_Y),
                  zcyl(WATER_SLOT_W, jz1 - 1, DECK + 1, sx + half, WATER_SLOT_Y)]
    water += [zcyl(WATER_HOLE_D, jz1 - 1, DECK + 1, hx, WATER_HOLE_Y) for hx in (112.0, 0.0, -112.0)]   # [G]
    body = cut(body, water, "water holes")
    sw2, sy2 = skin.SLOT
    slots = [extrude(Plane(origin=(0, 0, DECK - 45.0)) * (Pos(x, (sy2 - 84.0) / 2) * RectangleRounded(sw2, -84.0 - sy2, 3.0)), amount=46.0, dir=(0, 0, 1)) for x in skin.TOWER_X]
    body = cut(body, slots, "slots in the towers")

    # ---- sump face ---------------------------------------------------------------------------
    m8d = M8.d + THREAD_DRAW
    body = cut(body, [zcyl(m8d, SUMP - 1, SUMP + SUMP_HOLE_DEPTH, x, y) for x, y in E.SUMP_BOLTS_BLOCK], "sump bolt holes")
    under = [zcyl(d, SUMP - 1, SUMP + 20, x, y) for x, y, d in CORNER_HOLES]
    under += [zcyl(8.0, SUMP - 1, SUMP + 14, x, y) for x, y in FRONT_SMALL_HOLES]
    under.append(zcyl(OIL_RETURN[3], SUMP - 1, SUMP + 22, ox, oy))
    under += [zcyl(m8d, SUMP - 1, SUMP + E.DRAIN_BOLT_DEPTH, ox + s * ohalf, oy) for s in (-1, 1)]
    body = cut(body, under, "other sump face holes")

    # ---- front face ----------------------------------------------------------------------------
    m6d = M6.d + THREAD_DRAW
    front = [xcyl(m8d, X1 - HOUSING_HOLE_DEPTH, X1 + 1, y, zr(v)) for y, v in HOUSING_BOLTS]
    front += [xcyl(m6d, X1 - 8, X1 + 1, y, zr(v)) for y, v in THRUST_PLATE_BOLTS]
    front += [xcyl(d + 0.2, X1 - 8, X1 + 1, y, zr(v)) for y, v, d in FRONT_PLUGS]
    front.append(xcyl(COOLANT_PORT[2], X1 - 12, X1 + 1, COOLANT_PORT[0], zr(COOLANT_PORT[1])))
    if any(math.hypot(y - COOLANT_PORT[0], v - COOLANT_PORT[1]) < COOLANT_PORT[2] / 2 + HOUSING_BOSS_D / 2 for y, v in HOUSING_BOLTS):
        raise RuntimeError("a timing case bolt boss stands in the water port")
    front.append(xcyl(FRONT_OIL_HOLE[2], X1 - FRONT_FLANGE_T + 1, X1 + 1, FRONT_OIL_HOLE[0], zr(FRONT_OIL_HOLE[1])))   # stops inside the flange: its edge lies on the skirt face
    front += [xcyl(E.HOUSING_DOWEL[0] + FIT, X1 - 6.3, X1 + 1, y, zr(v)) for y, v in E.HOUSING_DOWELS]                 # the timing gear housing's locating pins go 6 mm in
    body = cut(body, front, "front face holes")
    body = cut(body, front_recess(), "cast recess in the front face")
    # the water pump housing's port: a three-cornered opening in the ear, a passage back into the jacket, three bolt holes; and the housing's two other fixings
    px, pz = E.PUMP_PORT_V8
    face = E.PUMP_PORT_FACE_X
    mouth = make_hull((Sketch() + [Pos(px + dy, pz + dv) * Circle(5.0) for dy, dv in ((-11.0, -14.0), (11.0, -14.0), (8.0, 14.5), (-8.0, 14.5))]).edges())     # four-sided, narrow end up
    a, b = Vector(face + 1.0, px, zr(pz)), Vector(E.CYL_X[0] + JACKET_END - 17.0, JACKET_LEFT_Y - 11.0, zr(pz + 6.0))
    pump = [extrude(Plane(origin=(face - 8.0, 0, ZC), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * mouth, amount=9.0, dir=(1, 0, 0)),
            Solid.make_cylinder(E.PUMP_PORT_D / 2, (b - a).length, Plane(origin=a, z_dir=(b - a).normalized()))]
    pump += [xcyl(m8d, face - E.PUMP_PORT_HOLE_DEPTH, face + 1, y, zr(v)) for y, v in E.PUMP_PORT_BOLTS_V8]
    pump += [xcyl(m8d, X1 - E.BLOCK_FRONT_HOLE_DEPTH, X1 + 1, y, zr(v)) for y, v in E.PUMP_LEG_BOLTS_V8]
    body = cut(body, pump, "water pump port and fixings")

    # ---- rear face -----------------------------------------------------------------------------
    body = cut(body, rear_recess(), "rear face recess")
    hollow = extrude(Plane(origin=(X0 - 1, 0, ZC), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * (Pos(-4, 157) * RectangleRounded(92, 66, 12.0)), amount=11.0, dir=(1, 0, 0))
    hollow -= [box(X0 - 2, X0 + 12, y - 3, y + 3, zr(120), zr(195)) for y in (-26, 4, 30)]                                                       # [E] ribs in the hollow above the seal
    body = cut(body, hollow, "hollow in the rear face")
    body = cut(body, [xcyl(REAR_PLUG_D[0], X0 + 8 - 1, X0 + 8 + 9, CAMY, CAMZ), xcyl(REAR_PLUG_D[1], X0 - 1, X0 + 9, *REAR_PLUG_AT)], "rear core plugs' bores")
    rear = [xcyl(m8d, X0 - 1, X0 + 19, y, zr(v)) for y, v in E.REAR_SEAL_BOLTS]                    # 19 deep: the M8 x 25 bolts reach 16.5 in
    rear += [xcyl(SIDE_HOLE_D, X0 - 1, X0 + 14, s * SIDE_HOLE_Y, ZC) for s in (-1, 1)]
    rear += [xcyl(M10.d + THREAD_DRAW, X0 - 1, X0 + E.FLYWHEEL_HOUSING_BOLT_DEPTH, y, zr(v)) for y, v in E.FLYWHEEL_HOUSING_BOLTS]   # v14: 20 deep (v13: 12)
    rear += [xcyl(M10.clearance("medium"), X0 - 1, X0 + REAR_FLANGE_T + 1, y, zr(v)) for y, v in E.FLYWHEEL_HOUSING_FRONT_BOLTS]   # v14: the bolts from the front
    dowel_od, _, dowel_l = E.FLYWHEEL_HOUSING_DOWEL
    for k in E.FLYWHEEL_HOUSING_DOWELS:                                                                  # v14: the ring dowels' counterbores
        y, v = E.FLYWHEEL_HOUSING_BOLTS[k]
        rear.append(xcyl(dowel_od + FIT, X0 - 1, X0 + dowel_l / 2, y, zr(v)))
    rear += [box(X0 - 1, X0 + 6, s * REAR_CAP_W / 2, s * (REAR_CAP_W / 2 + 4), ZC - 1, ZC + 3) for s in (-1, 1)]   # relief in each corner of the cap slot
    body = cut(body, rear, "rear face holes")
    return body


def front_recess():
    """Cutter for the cast part of the front face, set back behind the machined land that the timing gear housing's gasket sits on.
    [Ph] photos 27 and 28: a land all round the flange, the top and the manifold side; islands round the camshaft and the oil holes."""
    sk = make_face(Polyline(*[(y, v) for y, v in FRONT_RECESS], close=True).edges())
    sk = offset(offset(sk, -10.0, kind=Kind.ARC), 10.0, kind=Kind.ARC)
    islands = [Pos(CAMY, CAMZ - ZC) * Circle(41.0), make_hull((Sketch() + [Pos(y, v) * Circle(15.0) for y, v in FRONT_ISLAND]).edges()), Circle(76.0)]
    islands += [Pos(y, v) * Circle(12.0) for y, v in tuple(HOUSING_BOLTS) + tuple(E.HOUSING_DOWELS) + tuple(E.PUMP_LEG_BOLTS_V8) + THRUST_PLATE_BOLTS + tuple((y, v) for y, v, _ in FRONT_PLUGS)]
    for piece in islands:
        sk -= piece
    return extrude(Plane(origin=(X1 - FRONT_RECESS_DEPTH, 0, ZC), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sk, amount=FRONT_RECESS_DEPTH + 1.0, dir=(1, 0, 0))


def rear_recess():
    """Cutter that sets the cast part of the rear face back from the machined land. Drawn in the
    plane of the rear face (across = engine Y, up = Z above the crank), then pushed into the block."""
    top = REAR_APERTURE_R + 1
    cast = Circle(REAR_APERTURE_R) & Pos(0, (top + REAR_LAND_BOTTOM) / 2) * Rectangle(2 * top, top - REAR_LAND_BOTTOM)
    land = [Circle(REAR_LAND_R), Pos(0, REAR_LAND_BOTTOM / 2) * Rectangle(REAR_CAP_W + 9, -REAR_LAND_BOTTOM)]
    land += [Pos(y, v) * Circle(REAR_LUG_R) for y, v in E.REAR_SEAL_BOLTS[1:]]
    land += [Pos(s * SIDE_HOLE_Y, 0) * Circle(REAR_LUG_R) for s in (-1, 1)]
    half, start = REAR_TAB
    ty, tz = E.REAR_SEAL_BOLTS[0]
    land += [Pos(ty, tz + 0.5) * Circle(half + 1), Pos(ty, (start + tz) / 2) * Rectangle(2 * half, tz - start)]
    for piece in land:
        cast -= piece
    plane = Plane(origin=(X0 - 1, 0, ZC), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
    return extrude(plane * cast, amount=REAR_RECESS + 1, dir=(1, 0, 0))


def cup(d, depth, x, y_open, zz):
    """Cup plug in the manifold-side wall: open side at y_open facing +Y."""
    return Pos(x, y_open - depth, zz) * Rot(-90, 0, 0) * features.cup_plug(d - 0.1, depth)    # 0.05 clear per side, really a press fit


def main_cap(i):
    """Main bearing cap i (0 = front). Caps 1 to 4 are bars with a raised pad at each bolt and one
    in the middle (where the number is stamped), narrower between the pads. The rear cap is a
    plain block that fills its slot down to the sump face, because it carries the side seals [M]
    and the middle rear sump bolt."""
    x, w = MAIN[i]
    rear = i == len(MAIN) - 1
    if not rear:
        return bar_cap(x, w)
    h = -E.SUMP_FACE if rear else CAP_H
    cw = REAR_CAP_W if rear else CAP_W
    body = box(x - w / 2, x + w / 2, -cw / 2, cw / 2, ZC - h, ZC)
    if not rear:
        low = body.edges().filter_by(Axis.X).filter_by(lambda e: abs(e.center().Z - (ZC - h)) < 1e-6)
        body = chamfer(low, 6)
    body -= xcyl(E.MAIN_HOUSING, x - w / 2 - 1, x + w / 2 + 1, 0, ZC)
    body -= [zcyl(CAP_BOLT.clearance("medium"), ZC - h - 1, ZC + 1, x, s * CAP_BOLT_Y) for s in (-1, 1)]
    dd, _, dl = E.MAIN_CAP_DOWEL
    body -= [zcyl(dd + FIT, ZC - dl / 2 - 0.3, ZC + 1, x, s * CAP_BOLT_Y) for s in (-1, 1)]         # ring dowel seats
    if rear:
        body -= [zcyl(CAP_BOLT.hex_ac + 10, ZC - h - 1, ZC - CAP_H, x, s * CAP_BOLT_Y) for s in (-1, 1)]
        sx, sy = E.SUMP_BOLT_REAR_CAP
        body -= zcyl(M8.d + THREAD_DRAW, SUMP - 1, SUMP + SUMP_HOLE_DEPTH, sx, sy)
        sw, sd, bw, bt = E.T_SEAL                                                                   # a T-shaped groove down each side for the side seal
        for s in (-1, 1):
            body -= [box(x - bw / 2, x + bw / 2, s * (cw / 2 - bt), s * (cw / 2 + 1), ZC - h - 1, ZC + 1),
                     box(x - sw / 2, x + sw / 2, s * (cw / 2 - bt - sd), s * (cw / 2 - bt + 0.5), ZC - h - 1, ZC + 1)]
        if not body.is_valid or len(body.solids()) != 1:
            raise RuntimeError("the rear main cap is not one valid solid")
    else:
        y0, y1 = 9.0, CAP_BOLT_Y - 16.5                                   # between the centre pad and a bolt pad
        for s in (-1, 1):
            body -= box(x - w / 2 - 1, x + w / 2 + 1, s * y0, s * y1, ZC - h - 1, ZC - h + CAP_PAD_STEP)
            body -= [box(x + e * (w / 2 - CAP_WAIST), x + e * (w / 2 + 1), s * y0, s * y1, ZC - h - 1, ZC - 40) for e in (-1, 1)]
    return body


def bar_cap(x, w):
    """Caps 1 to 4, sculpted (v17): an iron bar with a raised pad at each bolt and one in the middle, a waist between them; its joint face,
    bore, bolt pads and the faces beside the bearing are machined."""
    y0, y1 = 9.0, CAP_BOLT_Y - 16.5                                       # between the centre pad and a bolt pad
    skin_ = skin.bar_cap(x, w, CAP_W / 2, (ZC - CAP_H, ZC), (y0, y1), CAP_PAD_STEP, CAP_WAIST)
    cuts = [box(x - 60, x + 60, -100, 100, ZC, ZC + 10), box(x - 60, x + 60, -100, 100, ZC - CAP_H - 10, ZC - CAP_H)]          # joint face, the pads' tops
    cuts += [box(x + e * w / 2, x + e * (w / 2 + 10), -100, 100, ZC - 60, ZC + 10) for e in (-1, 1)]
    cuts += [xcyl(E.MAIN_HOUSING, x - w / 2 - 5, x + w / 2 + 5, 0, ZC)]
    dd, _, dl = E.MAIN_CAP_DOWEL
    for s in (-1, 1):
        cuts += [zcyl(CAP_BOLT.clearance("medium"), ZC - CAP_H - 5, ZC - 5, x, s * CAP_BOLT_Y), zcyl(dd + FIT, ZC - dl / 2 - 0.3, ZC + 5, x, s * CAP_BOLT_Y)]
        cuts += [zcyl(CAP_BOLT.clearance("medium"), ZC - 6, ZC + 5, x, s * CAP_BOLT_Y)]
    return skin_ - cuts


def seal_housing():
    """Rear oil seal housing: a flat aluminium plate on five bolts with a collar that holds the seal."""
    plate = extrude(arc_face(list(SEAL_HOUSING_OUTLINE), lambda y, v: (XS - SEAL_PLATE_T, y, zr(v))),
                    amount=SEAL_PLATE_T, dir=(1, 0, 0))
    collar_od = SEAL_BORE + 2 * SEAL_COLLAR_WALL
    collar = xcyl(collar_od, XS - SEAL_PLATE_T - SEAL_COLLAR_H, XS - SEAL_PLATE_T + 1, 0, ZC)
    collar -= box(XS - 60, XS + 1, -collar_od, collar_od, zr(SEAL_BOTTOM) - collar_od, zr(SEAL_BOTTOM))     # the collar is cut flat with the bottom edge
    body = plate + collar
    body -= xcyl(SEAL_BORE, XS - 60, XS + 1, 0, ZC)
    body -= [xcyl(M8.clearance("medium"), XS - 60, XS + 1, y, zr(v)) for y, v in E.REAR_SEAL_BOLTS]
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError("seal housing is not one valid solid")
    return body


def seal_housing_gasket():
    """Gasket between the seal housing and the block: the housing's outline, open round the crank."""
    body = extrude(arc_face(list(SEAL_HOUSING_OUTLINE), lambda y, v: (XS + 0.02, y, zr(v))),
                   amount=E.REAR_SEAL_GASKET_T - 0.04, dir=(1, 0, 0))
    body -= xcyl(SEAL_BORE + 4.0, XS - 1, X0 + 1, 0, ZC)
    body -= [xcyl(M8.clearance("coarse"), XS - 1, X0 + 1, y, zr(v)) for y, v in E.REAR_SEAL_BOLTS]
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError("seal housing gasket is not one valid solid")
    return body


def seal():
    """The seal itself, drawn as a plain ring between the housing bore and the crank flange."""
    x1 = XS - SEAL_PLATE_T - 1
    return xcyl(SEAL_BORE - 0.1, x1 - SEAL_L, x1, 0, ZC) - xcyl(E.CRANK_FLANGE_D, x1 - SEAL_L - 1, x1 + 1, 0, ZC)


def ring_z(d, bore, z0, z1, x, y):
    return zcyl(d, z0, z1, x, y) - zcyl(bore, z0 - 1, z1 + 1, x, y)


def t_seal(side):
    """Side seal of the rear main cap (side = +1 manifold side, -1 cam side): T-shaped, its bar
    against the wall of the block's slot, from the joint face down to just proud of the sump face."""
    x, w = MAIN[-1]
    sw, sd, bw, bt = E.T_SEAL
    edge = side * REAR_CAP_W / 2
    z0, z1, g = SUMP - T_SEAL_PROUD, ZC - 0.05, 0.03
    bar = box(x - bw / 2 + g, x + bw / 2 - g, edge - side * (bt - g), edge - side * g, z0, z1)
    stem = box(x - sw / 2 + g, x + sw / 2 - g, edge - side * (bt + sd - g), edge - side * (bt - 0.2), z0, z1)
    body = bar + stem
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError("T seal is not one valid solid")
    return body


def breather_parts():
    """The breather on the front side opening of the cam side: {name: shape}. Seen from outside the
    cover is a six-hole plate with a dome over the opening and an outlet pipe pointing up; behind
    it a gasket, and a baffle plate inside the opening held to a boss in the dome by one bolt."""
    wx, wz = WINDOW_XS[0], zr(WINDOW_Z)
    y_g = FACE_Y - BREATHER_GASKET_T                    # outer face of the gasket
    y_p = y_g - BREATHER_PLATE_T                        # outer face of the flange
    dl, dh, dout, wall, dup = BREATHER_DOME
    px, pod, pid, plen = BREATHER_PIPE
    y_d = y_p - dout                                    # outer face of the dome
    holes = [(wx + bx, wz + bz) for bx, bz in COVER_BOLTS]
    def slab(x0, x1, z0, z1, rad, ya, yb):                # a rounded block on the cover, from its middle; ya is the outer face
        sk = Pos((x0 + x1) / 2, (z0 + z1) / 2) * RectangleRounded(x1 - x0, z1 - z0, rad)
        return extrude(Plane(origin=(wx, ya, wz), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * sk, amount=yb - ya, dir=(0, 1, 0))
    fw, fh = WINDOW_FACE_W / 2, WINDOW_FACE_H / 2
    dx0, dx1, dz0, dz1 = -dl / 2 + 3.0, dl / 2 + 3.0, dup - dh / 2, dup + dh / 2
    y_pipe = (y_d + y_p) / 2 + 1.0
    xp = wx + dx0 + (pod + 8.0) / 2
    top = wz + fh - 2.0
    cover = skin.side_cover((wx, wz), (y_g, y_p, y_d), (fw, fh), (dx0, dx1, dz0, dz1), (xp, y_pipe, pod, top), [(hx, hz, n not in BREATHER_BOLTS, 3.0 if n == 3 else 0.0) for n, (hx, hz) in enumerate(holes)])
    planed = [box(wx - 100, wx + 100, y_g - 0.02, y_g + 10, wz - 100, wz + 100)]                              # the mating face; the posts' and bosses' tops
    planed += [ycyl(22.0, y_d - 12.0, y_d - 2.0, hx, hz) if n not in BREATHER_BOLTS else ycyl(18.5, y_p - 6.0 - (3.0 if n == 3 else 0.0), y_p - (3.0 if n == 3 else 0.0), hx, hz) for n, (hx, hz) in enumerate(holes)]
    cover = cover - planed
    marks = [ycyl(10.0, y_d - 0.35, y_d + 1.0, wx + x, wz + dz1 - 12.0) - ycyl(8.6, y_d - 1.0, y_d + 2.0, wx + x, wz + dz1 - 12.0) for x in (dx0 + 14.0, dx1 - 13.0)]     # two round ejector marks
    cover = cover + marks + [zcyl(pod, top - 6, top + plen, xp, y_pipe), zcyl(pod + 2.5, top + plen - 5, top + plen - 1, xp, y_pipe)]
    cavity = slab(dx0 + wall, dx1 - wall, dz0 + wall, dz1 - wall, 6.0, y_d + wall, y_g + 1)
    boss_y1 = FACE_Y + 0.6                              # the baffle's boss reaches just inside the opening
    cover = (cover - cavity) + ycyl(16.0, y_d + wall - 0.5, boss_y1, wx, wz + dup)
    cover = cover - ([zcyl(pid, wz + dz1 - wall - 3.0, top + plen + 1, xp, y_pipe), ycyl(M8.d + THREAD_DRAW, y_d + wall + 1.5, boss_y1 + 1, wx, wz + dup)]
                     + [ycyl(SIDE.clearance("medium"), y_d - 3.0, y_g + 1, hx, hz) for hx, hz in holes])
    if len(cover.solids()) != 1:
        raise RuntimeError("breather cover is not one valid solid")
    parts = {"breather cover": cover}
    gasket = rrect_y(wx, wz, WINDOW_FACE_W, WINDOW_FACE_H, 12, y_g + 0.02, FACE_Y - 0.02)
    g = gasket[0]
    for piece in gasket[1:]:
        g += piece
    opening = rrect_y(wx, wz, WINDOW_W, WINDOW_H, 10, y_g - 1, FACE_Y + 1)
    for piece in opening:
        g -= piece
    g -= [ycyl(SIDE.clearance("coarse"), y_g - 1, FACE_Y + 1, hx, hz) for hx, hz in holes]
    if not g.is_valid or len(g.solids()) != 1:
        raise RuntimeError("breather cover gasket is not one valid solid")
    parts["breather cover gasket"] = g
    bl, bh, bt = BAFFLE
    baffle = box(wx - bl / 2, wx + bl / 2, boss_y1 + 0.02, boss_y1 + bt, wz + dup - bh / 2, wz + dup + bh / 2)
    baffle -= ycyl(M8.clearance("medium"), boss_y1 - 1, boss_y1 + bt + 1, wx, wz + dup)
    parts["breather baffle"] = baffle
    parts["breather baffle bolt"] = Pos(wx, boss_y1 + bt + 0.02, wz + dup) * Rot(-90, 0, 0) * fasteners.hex_bolt("M8", BAFFLE_BOLT_L, threaded=False)   # head inside the block
    bolt = Rot(90, 0, 0) * fasteners.hex_flange_bolt(E.SIDE_COVER_THREAD, BREATHER_BOLT_L, threaded=False)                                            # head outward
    for n, k in enumerate(BREATHER_BOLTS, 1):
        parts[f"breather cover bolt {n}"] = Pos(holes[k][0], y_p - (3.0 if k == 3 else 0.0) - 0.02, holes[k][1]) * bolt
    return parts


def main(folder):
    if "cover" in sys.argv[1:]:                                     # only the breather cover and its pieces, no checks
        for name, shape in breather_parts().items():
            export.save(name, shape, folder)
        return 0
    print("cylinder block:")
    export.save("cylinder block", cylinder_block(), folder, tolerance=0.05)
    if "block" in sys.argv[1:]:
        return 0
    bolt = Rot(180, 0, 0) * fasteners.hex_flange_bolt(CAP_BOLT.name, CAP_BOLT_L, threaded=False)   # the real ones are 12-point
    n = 0
    dd, di, dl = E.MAIN_CAP_DOWEL
    for i, (x, _) in enumerate(MAIN):
        export.save(f"main cap {i + 1}", main_cap(i), folder)
        for s in (1, -1):
            n += 1
            placed = Pos(x, s * CAP_BOLT_Y, ZC - CAP_H) * bolt
            if i == E.PICKUP_CAP:                                   # tapped hole in the head for the pick-up pipe's bracket
                low = placed.bounding_box().min.Z
                placed = placed - zcyl(M6.d + THREAD_DRAW, low - 1, low + E.PICKUP_BOLT_HOLE, x, s * CAP_BOLT_Y)
            export.save(f"main cap bolt {n}", placed, folder)
            export.save(f"main cap dowel {n}", ring_z(dd, di, ZC - dl / 2, ZC + dl / 2, x, s * CAP_BOLT_Y), folder)
    hd, hi, hl = E.HEAD_DOWEL
    for n, k in enumerate(E.HEAD_DOWEL_BOLTS, 1):
        export.save(f"head dowel {n}", ring_z(hd, hi, DECK - hl / 2, DECK + hl / 2, E.HEAD_BOLTS[k][0], E.HEAD_BOLTS[k][1]), folder)
    export.save("T seal 1", t_seal(1), folder)
    export.save("T seal 2", t_seal(-1), folder)
    for i, px in enumerate((CORE_PLUG_PITCH, 0.0, -CORE_PLUG_PITCH), 1):
        export.save(f"core plug {i}", cup(CORE_PLUG_D, CORE_PLUG_DEPTH, px, DECK_LEFT_Y - 2, zr(CORE_PLUG_Z)), folder)
    for i, x in enumerate(sorted(skin.SHOULDER_HOLES, reverse=True), 1):
        export.save(f"camshaft blanking plug {i}", blanking_plug(x), folder)
    export.save("core plug 4", Pos(X0 + 8 + 8.5, CAMY, CAMZ) * Rot(0, -90, 0) * features.cup_plug(REAR_PLUG_D[0] - 0.1, 8.0), folder)                       # v16: behind the camshaft
    export.save("core plug 5", Pos(X0 + 8.5, *REAR_PLUG_AT) * Rot(0, -90, 0) * features.cup_plug(REAR_PLUG_D[1] - 0.1, 8.0), folder)                       # v16: level with the front one
    hexplug = Rot(-90, 0, 0) * fasteners.hex_bolt("M16", 12, threaded=False)      # head toward +Y; size [E]
    wd, wt = DRAIN_WASHER
    export.save("coolant drain plug washer", ycyl(wd, DECK_LEFT_Y + 0.02, DECK_LEFT_Y + wt, DRAIN_PLUG[0], zr(DRAIN_PLUG[1]))
                - ycyl(M16.d + 0.5, DECK_LEFT_Y - 1, DECK_LEFT_Y + wt + 1, DRAIN_PLUG[0], zr(DRAIN_PLUG[1])), folder)
    export.save("coolant drain plug", Pos(DRAIN_PLUG[0], DECK_LEFT_Y + wt + 0.02, zr(DRAIN_PLUG[1])) * hexplug, folder)
    # v13: no "gallery plug" here: the turbo's oil feed adaptor (manifolds and turbo v1) takes the hole
    export.save("block front core plug", Pos(X1 - 9.0, COOLANT_PORT[0], zr(COOLANT_PORT[1])) * Rot(0, 90, 0) * features.cup_plug(COOLANT_PORT[2] - 0.1, 8.0), folder)   # open side to the front
    for i, (y, v, d) in enumerate(FRONT_PLUGS, 1):                                  # slotted plugs, drawn as plain discs just below the face
        export.save(f"front gallery plug {i}", xcyl(d, X1 - 7, X1 - 1, y, zr(v)), folder)

    export.save("rear oil seal housing", seal_housing(), folder)
    export.save("rear oil seal housing gasket", seal_housing_gasket(), folder)
    export.save("rear oil seal", seal(), folder)
    sbolt = Rot(0, -90, 0) * fasteners.hex_flange_bolt("M8", 25, threaded=False)    # head toward the rear; [C] FS108256, M8 x 25 flanged
    for i, (y, v) in enumerate(E.REAR_SEAL_BOLTS, 1):
        export.save(f"seal housing bolt {i}", Pos(XS - SEAL_PLATE_T, y, zr(v)) * sbolt, folder)
    for name, shape in breather_parts().items():
        export.save(name, shape, folder)

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"cylinder block": "#5d6166", "main cap": "#8b9096", "main cap bolt": "#c9ccd1", "core plug": "#c9a44a", "camshaft blanking plug": "#26282b",
              "block front core plug": "#c9a44a", "coolant drain plug": "#c9ccd1", "gallery plug": "#c9ccd1", "front gallery plug": "#c9a44a",
              "rear oil seal housing": "#b4b8bd", "rear oil seal": "#e9e6dc", "seal housing bolt": "#c9ccd1",
              "main cap dowel": "#d5d8dc", "head dowel": "#d5d8dc", "T seal": "#2a2c2f", "rear oil seal housing gasket": "#6fa8a0",
              "coolant drain plug washer": "#c8743c", "breather cover": "#b4b8bd", "breather cover gasket": "#6fa8a0",
              "breather baffle": "#8d9399", "breather baffle bolt": "#c9a44a", "breather cover bolt": "#c9a44a"}
    parts = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
              "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
              "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "block.fsass").write_text(json.dumps({"name": "300Tdi block v17", "parts": parts}, indent=1))

    rows, problems = export.check(folder)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
