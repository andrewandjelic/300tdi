"""300Tdi engine, section 4, version 10: cylinder head, gasket, head bolts, valve guides and seats, injectors, glow plugs, rocker cover, lifting brackets, engine top cover.

What changed from v9: the rocker cover and the injectors, from the owner's walk-round video of his engine
(2026-12-12, COLMAP point cloud aligned on the rocker cover screws and the pump access plate's bolts;
tools/videofit.py; picks in photo-depth-tools/out/video 8201) and his remark that the model's cover
"consistently gets wrong ... a little notch on the side of it, and the injector positions".
    injectors     lean 22.5 degrees toward the cam side (v9: 29.5; tdi300.INJECTOR_LEAN). The four pipe
                  nuts, triangulated from three frames above the engine and checked in a fourth, sit
                  at Y -62 to -64 (v9's: -90.5), just inside the mouths of the cover's scallops, as
                  in the photo of a crated engine; held at its nozzle hole, the injector reaches them
                  at 19.5 to 21 degrees. That much the model cannot take: the scallops can reach no
                  further in than Y -40 (below), and the injector must pass a scallop's apex where it
                  crosses the joint face, which needs 22.5. Its nuts now sit at Y -72.5 (9 mm out;
                  v9: 27). Something behind the scallop (the rocker gear, or the nozzle hole) is
                  likely a few mm off; the video cannot see inside. Clamps, studs, spill banjos and
                  pipes follow the injectors.
    scallops      the injector scallops in the joint outline (head and cover) reach 4 mm further in,
                  apex Y -40 (v9: -43.8), as far as the rocker shaft springs and rocker 2's arm allow
                  with the cover's 3 mm wall; both top views measure -34 to -41.
    manifold side the cover's wall stands 5 mm further out (outside face Y 37.3, flange 39.5; v9:
                  32.3 and 34.5), the video's points put it at 36 to 39. The ribbed top ends at Y 24
                  and drops onto a band that slopes out to the wall (points at Y 25 / Z top-7 and
                  Y 35.5 / Z top-15): the rounded band that runs along the side in every photo.
    notches       at each manifold-side head bolt (X 110, 0, -110) the wall steps in to a round
                  notch 7 mm deep (v9: a 2.5 mm flute 150 in radius): the "little notch on the
                  side". The video's points pull in by 3 to 4 mm there, averaged over 20 mm; the
                  sharp step shows in two frames from the manifold side and in both top views,
                  most plainly just behind the filler boss.
    filler boss   the neck now starts 16 mm below the top, so it stands on the band as a boss.
    engine top cover: its four pipe notches reach in to Y -56 (v9: -72): the pipes now rise
                  further inboard.

What changed from v8 to v9: the engine top cover only (ERR4632, catalogue rocker-cover 6), at the owner's
request: the black plastic cover his engine wears over the rocker cover and the inlet manifold (photos 7
and 11 of his engine; two photos of the bare part on the Rovers North listing PLX339, which replaces
ERR4632: https://www.roversnorth.com/parts/plx339_sound_deadening_engine_rocker_cover_300tdi). Not every
300Tdi has one, so the web viewer shows it only when its "Engine cover" button is on.
    engine top cover  three panels side by side, each rounded along its top: the ribbed "TDi" panel over
                  the rocker cover (the raised TDi is the rocker cover's own logo, larger), a recessed
                  plain band with the green Land Rover oval, and the ribbed "TURBOCHARGED / DIRECT
                  INJECTION" panel over the inlet manifold, whose skirt hangs down its outboard side.
                  Both words read from the front to the rear, their tops toward the pump side, as in
                  the photos. A collared hole for the filler cap at the front, four notches in the
                  pump-side edge that the injector pipes come up through (the bare part's underside
                  shows them), and a round socket under it over each rocker cover screw: how the cover
                  is held is reasoned, no photo shows it. Its size comes from the parts it covers and
                  clears (filler cap, injector pipes, breather cyclone, heater rail, inlet spigot,
                  dipstick handle), its proportions from the photos: +/- 10.
    badge         the oval as its own two parts: the green oval, and its rim and LAND ROVER in cream.

What changed in v8 (still in): the two lifting brackets, from the photo check of 2026-12-10 (tools/photocheck.py: the two lifting brackets, from the photo check of 2026-12-10 (tools/photocheck.py:
the model drawn through the fitted cameras of five photos of three rebuilt engines; see
reference/photos/registry.d). Nothing else moved.
    rear lifting bracket (new, ETC8036 and its two M8 x 25 flange bolts FS108256): a zinc plate
                  on the head's rear face, cam side, its foot upright on the face and the eye end
                  leaning 18 degrees back from upright, the eye beside the rocker cover's rear
                  cam-side corner. Two photos of one engine on a blue floor, 46 degrees apart, put
                  the eye's middle at X -257, Y -96, Z 655 (+/- 8); the crate and stand photos of
                  another engine agree on Y and put it 10 to 15 mm lower: drawn at Z 647, between.
                  The eye is an oval slot 28 x 34, its long way along the plate (36 on the
                  blue-floor engine, seen nearly square-on; nearly round on the crate engine). The plate's foot is inboard of the eye (both the crate photo
                  and the blue-floor photo show the tongue running down and inward from the eye).
                  Where its two bolts sit on the rear face (one above the other at Y -66, the
                  front bracket's heights) is an estimate: no photo shows them. One of the
                  blue-floor engines carries a big flat plate with a rectangular window bolted to
                  this bracket (a stand or transport plate, not on the crate engine): not drawn.
    front lifting bracket: stands nearly upright (its eye end rises at 74 degrees from level, the
                  eye's middle 22 mm above the bend; v7: 38 degrees and 28 mm), and the eye is an
                  oval slot 24 x 30 along the plate (v7: a round 26 hole). Drawn through the crate
                  photo's camera, v7's eye read as round where the real one is a wide oval, and
                  stood 8 to 18 mm too far back; the photo of the engine on a stand (a weaker
                  camera fit) had v7's eye at the right height. Its bolts did not move.
The head has two more tapped M8 holes, in its rear face for the rear bracket.

What changed from v6: the parts you see from above are drawn again from two sharp photos (a rebuilt
engine in its crate seen from above, and a cover in a Defender), because the rocker cover read as
stepped boxes. No bolt, bore, stud, port or outside face of the head moved; the rocker cover's
joint outline did, because the photos show v6's was wrong (see "outline").
    rocker cover  the real casting's character: nine ribs along the top at an even 10.4 mm (v6:
                  twenty fine ones), their sides drafted, the outer three on the cam side broken
                  by the injector scallops; a round land under each fixing, level with the rib
                  tops, that the ribs run into; the cast "TDi" in a plain panel that breaks the
                  sixth to eighth ribs, its T's bar on the sixth rib's line and running on over
                  the D, an i with its dot; a 6.5 mm shoulder; a short filler neck.
    breather      the breather pipe on the lobe between cylinders 1 and 2 leaves the middle of
                  the wall pointing outward and 15 degrees down, 18 mm across with a 13 mm bore
                  (v6: 14 mm, up at 40 degrees from the top edge), so the hose can leave
                  sideways under the spill return pipe and drop to the block's side cover. The
                  centre lobe carries what the cyclone breather (section 9) fits to: a 32 mm
                  port boss at X -7 with a 24.2 mm bore through the wall for its spigot, and a
                  20 mm boss at X 31 with an M6 hole 14 deep for its bolt, their faces level
                  (v6: one rounded knob at X -5 with a 5 mm hole).
    outline       the cover's manifold-side edge runs 12 to 13 mm inboard of the M12 head bolts'
                  centres, nearly straight, with a shallow flute beside each bolt (v6: 8 mm
                  further out, with a 30 mm bite at each bolt). The injector scallops are 4 mm
                  shallower, so the fourth rib passes them. Lobes between the scallops have
                  11 mm corners (v6: 5), the cam-side end corners 16, the manifold-side end
                  corners 22. The gasket follows. The oil filler moved 9 mm toward the cam side
                  with the edge: the cap reaches from the first scallop to over the edge, as in
                  both photos.
    fixings       the three cover screws are M8 hexagon screws on wide dished sealing washers
                  (v6: M6 on small washers; in the photos the hexagon is about half the washer).
    filler cap    the big yellow cap: eight lobes with wide hollows between them, a flat top with
                  a shallow dished centre and an oil can in it, a skirt round the neck. 85 mm
                  across, 20 tall.
    lifting bracket, front (new, ETC8031 and its two M8 x 20 flange bolts): a zinc plate on the
                  head's front face beside the thermostat housing, bent back over the corner of
                  the head, with the big lifting hole. Its place and shape are read from the
                  crate photo (the hole stands over the corner, just outboard of the front head
                  bolt); where its two bolts sit on the front face is an estimate.
    head          the joint face follows the cover's new outline, so the bolt shelf is wider and
                  the chamber's manifold-side wall is 7 mm further in (26.6; the valve spring
                  seats reach 25.8). The shelf's cast surface stands 1 mm above the machined
                  seats of the nine head bolts on it, so each sits in a round spot face. The cast
                  part number HRC2666 and the Land Rover oval stand on the shelf between the
                  head bolts, where both photos show them. Two tapped holes in the front face
                  for the lifting bracket.
    meshes        the cover is 25,000 triangles (v6: 196,000), the head 63,000 (119,000), the
                  injector springs a third of what they were.

What changed from v5: each injector is drawn as its parts (he asked for the detail of the injector
diagrams). ERR3339 is listed against Bosch 0 432 193 835, a two-spring nozzle holder opening at
201 to 211 bar. Outside it is the same cylinder as v5 (so the clamp and the pipes still fit);
inside, after Bosch's and VW's sectional drawings of that holder: holder body with its spring
chambers, the offset fuel drilling and the leak-off bore, edge filter in the inlet, nozzle nut,
nozzle body with the pressure chamber, needle, intermediate disc, stop sleeve, the strong lower
spring, guide piece, pressure pin, the weak upper spring and its shim. Every size inside the body
is an estimate (HOLDER in the parameters); no published drawing gives them. The part that was
"injector N" is now "injector body N" plus the parts inside it.

What changed in v5, for the fuel system (section 8; numbers in tdi300.py, section 8): the
injectors are drawn as the real ERR3339 is (a sharp seller's photo): a plain cylinder 17 mm
thick and 181 mm long with a 7 mm nozzle, a nozzle nut with a short hexagon, two flats for the
clamp's fork, a tapped hole for the spill pipe's banjo bolt facing outward, and the pipe thread
on top (v3 and v4 drew a stepped body 21 mm thick with two push-on leak-off pipes; the 300Tdi
has banjo bolts there [C]). The flats are 125 mm up from the tip, and the clamp is a flat plate
[P], so the sloping face each clamp stands on is 30 mm higher than before (118 up the injector
line, was 88) and the scallops in the cam side are that much shallower. The bore is 17.4.

What changed in v4 (still in), for the cooling system (section 7; numbers in tdi300.py, section 7):

the
head's front end has the thermostat housing's face: the water outlet from the jacket, four M8
holes round it (below the rocker chamber's floor, each in a boss inside the jacket), and a
tapped hole for the temperature gauge sender. Where exactly they sit is an estimate.

What changed in v3 (still in):

the shapes, drawn again from photos of the real parts.
    rocker cover  a rounded casting now: rounded corners in plan, a round between the walls and the
                  top, a thin joint flange, fine ribs along the top, the three bolt pads, "TDI"
                  cast in, the oil filler neck with a flared foot, and on the cam side the breather
                  pipe (lobe between cylinders 1 and 2) and a boss (centre lobe). The scallops for
                  the injectors are wider (34 mm, was 25): sellers' photos from above show them
                  about 0.38 of the cylinder spacing (40 mm), but pushrods 2 and 7 leave room for 34.
    injectors     long and slim, as the real Bosch two-stage injector is: 154 mm from nozzle tip to
                  the pipe thread (was 132), a collar, spanner hexagon, the two leak-off pipes and
                  the pipe thread on top. The clamp is a forged plate with round ends.
    head          the joint face follows the rocker cover's rounded outline, the cam-side corners
                  and the four bolt lugs are rounded, the rocker chamber has rounded corners.
    filler cap    round with a scalloped rim.
v2's parts list is unchanged (same part names).

    python "engine_300tdi/04 head/v7/head.py"

Everything is in the engine's shared coordinates (engine_300tdi/tdi300.py): X along the crank with
+ to the front, Y + to the left (manifold side), Z up. Heights in the parameter block are above the
head's bottom face. The generator ends by checking the parts against each other and against
every other section of the engine.

Where the numbers come from ([M] manual, [C] catalogue, [G] head gasket photo, [P] scaled from
photos, [E] estimate; the picks are in photo_trace.py in the v1 folder, shared ones in tdi300.py):
    bottom face   two square-on photos (LandyZone 285234 attachment 73320, and a seller's photo of a
                  new head): valve pockets, injector and glow plug holes, pushrod holes, the cam-side
                  edge with its four bolt lugs
    from above    a seller's photo of a bare head straight down: the rocker chamber, the pads the
                  pedestals stand on, the joint face with a scallop at each injector, the pushrod
                  holes in the chamber floor, the valve guides
    manifold side the manifold gasket (ports and eleven studs) and a seller's photo of that side
                  (heights of the ports, the bolt shelf)
    cam side      a seller's photo from above that side: injector bores in the scallops, glow plug
                  holes beside the lower head bolts
    catalogue     glow plug (Beru GV783: M10 x 1, 125 long, 26 seat to tip, 10 mm hex), injector
                  washer 16 x 7, head bolt sizes
    rocker cover  sellers' photos from above: outline, three fixings over pedestals 1, 3 and 5, oil
                  filler at the front on the manifold side; v7: a rebuilt engine in its crate from
                  above and a cover in a Defender (ribs, lettering, washers, cap, waves)
Still estimates: every wall thickness and the whole water jacket (drawn so the head weighs about
what a real one does), the shape of the ports inside, guide and seat insert sizes, the injector's
shape above the head and its clamp, the slope of the face each injector sits on, the height of the
rocker cover and what its three bolts screw into (they are drawn stopping short), the ends of the
head (thermostat housing face and rear plate are left for the cooling section), head dowels.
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
from partlib import export, fasteners, features, fittings, hardware  # noqa: E402
from partlib.features import box_at as box, cyl_x, cyl_y, cyl_z  # noqa: E402
import tdi300 as E  # noqa: E402
import fits  # noqa: E402

def _newest_finished():
    """(label, folder) of the newest version of every other section that has its assembly file (v8: found when run,
    since other sections change alongside this one)."""
    out = []
    for sec in sorted(d for d in ENGINE.iterdir() if d.is_dir() and d.name[:2].isdigit() and not d.name.startswith("04")):
        done = [v for v in sec.iterdir() if v.is_dir() and v.name[1:].isdigit() and any(v.glob("*.fsass"))]
        if done:
            v = max(done, key=lambda v: int(v.name[1:]))
            out.append((f"{sec.name[3:]} {v.name}", v))
    return tuple(out)


OTHERS = _newest_finished()

# ----------------------------- PARAMETERS (mm) -----------------------------
# outside of the casting
FACE_TOP = 84.0             # [P] top of the manifold face
CAM_WALL_Y = -92.0          # [P] cam-side edge of the bottom face between the bolt lugs, +/- 4
CAM_WALL_H = 56.0           # [E] that wall is upright to here, then slopes in to the rocker chamber
CAM_SLOPE_TOP = 74.0        # [E] where the slope meets the chamber's outer wall
LUG = (-118.0, 38.0, 30.0)  # [P] the four lugs for the lower head bolts: how far out, half width at the root, half width at the tip
# rocker chamber, as (Y of the manifold-side wall, Y of the cam-side wall, half width of each scallop, Y of its apex, radius round the manifold-side bolts)
CHAMBER_X = (-232.5, 231.5)  # [P] inside length of the rocker chamber
RAIL_X = (-240.5, 236.0)    # [P] outside length of its joint face
CAVITY = (26.6, -66.9, 19.0, -26.9, 22.0)     # [P] the chamber itself (the inside edge of the joint face): manifold-side wall (v6: 33.5; the valve spring seats reach 25.8), cam-side wall, scallop half width, scallop apex, bite round each head bolt
RAIL = (39.5, -74.3, 14.5, -40.0)             # [P] v10 (video): manifold-side edge 39.5 (v9: 34.5), scallop apex -40 (v9: -43.8; the rocker shaft springs stop it at -40). The outside edge of the joint face: manifold-side edge between the head bolts, cam-side edge, scallop half width, scallop apex
#   v7, from the crate photo: the manifold-side edge runs about 12 mm inboard of the M12 head bolts' centres, nearly straight (v6: 42.7 with a
#   30 mm bite at each bolt), and the scallops stop just outboard of the fourth rib (v6: apex at -39.8)
FLUTE = (7.0, 15.5)         # [P] v10: the notch in that edge at each head bolt: depth, radius (v9: a 2.5 mm flute, radius 150)
WAVE_R = 4.0                # [P] v10: round where each notch meets the straight edge (v9: 50)
SHOULDER = (24.0, (25.0, -7.0), (35.5, -15.0), 3.0, 6.0)   # [P video] v10, manifold side of the rocker cover: where its ribbed top ends (Y), two points on the
#   band that slopes out below it (Y, height below the top), round at the band's inner edge, round where it meets the wall
LOBE_R = 11.0               # [P] v7: corners of the lobes between the injector scallops (v6: 5 everywhere)
END_R = (16.0, 22.0)        # [P] v7: corners at the two ends: cam side, manifold side (the ribs end along this round in the photos)
CAST_R = 10.0               # [E] round on the cam-side corners of the casting, and at the foot and tip of each bolt lug (8)
PAD = (26.0, -8.0)          # [P] pedestal pads: width along the engine, and where they start (they run out to the cam-side wall)
JOINT_T = 2.0               # [E] rocker cover gasket, as fitted
# ports and valves
THROAT_UNDER = 2.9          # [E] port throat radius, less than the valve head by this much
THROAT_TOP = 8.0            # [E] the throat reaches this far above the port centre
POCKET = (5.0, 8.0)         # [E] seat insert: how much bigger than the valve head, and its depth
GUIDE = (14.0, 42.0, 6.0)   # [E] valve guide: diameter, height of its bottom end, how far it stands above the spring face
SLOT = (-76.2, 10.0, 15.0, 12.0)   # [P] slots in the face between each pair of pushrod holes: Y, along, across, depth [E]
PUSHROD_HOLE = 13.5         # [P] pushrod holes through the head
# water jacket [E]
JACKET_H = (14.0, 58.0)     # floor and roof
JACKET_Y = (-36.0, 66.0)    # cam side and manifold side
JACKET_X = (-232.0, 224.0)
JACKET_WALL = 4.5           # wall left round ports, bores and bolts inside the jacket
WATER_SLOTS = ((188.0, 59.0), (30.0, 59.0), (-30.0, 59.0), (-188.0, 59.0))   # [G] slots in the face, manifold side: 17 x 10
WATER_HOLES = ((112.0, -27.0), (0.0, -27.0), (-112.0, -27.0))                # [G] holes between the bores, cam side
CAM_SIDE_PLUG = (0.0, 28.0, 25.0)   # [P] core plug low in the middle of the cam side: X, height, diameter
# injectors
INJ_SEAT = 22.5             # [E] where the sealing washer sits, up the injector line from the head face: the nozzle (26.5 long) stands 2.5 out of the head face, less the washer
INJ_FACE = E.INJECTOR_CLAMP_FACE   # [P] the sloping face the bore comes out of and the clamp stands on, up that line (v1 to v4: 88)
INJ_BORE = E.INJECTOR_BORE  # [E] injector bore (v1 to v4: 21.4)
INJ_BODY = E.INJECTOR_D     # [P] injector body (v1 to v4: 21)
NOZZLE = (7.0, 2.5)         # [C] nozzle diameter (the washer is 16 x 7); how far it stands out of the head face [E]
WASHER = (16.0, 7.1, 1.5)   # [C] sealing washer ERR4621: outside, inside; thickness [E]
NOZZLE_NUT_AF = 14.5        # [P] hexagon at the bottom of the nozzle nut, across the flats (its corners just inside the body's 17 mm)
# inside the injector (v6): Bosch two-spring nozzle holder, as Bosch 0 432 193 835 [C: listed against ERR3339 as a dual-spring holder,
# opening 201 to 211 bar]. The layout is Bosch's / VW's sectional drawing of that holder; every size inside is an estimate [E],
# set so the parts fit the 17 mm body. Distances are from the nozzle tip, radii from the injector's axis.
HOLDER = {
    "lip": 36.0,                # top of the nozzle nut's solid lip (the nozzle's shoulder sits on it)
    "disc": (50.0, 55.0),       # intermediate disc between nozzle and holder body
    "collar r": 6.8,            # nozzle shoulder and intermediate disc (the nut's bore is 0.05 over)
    "spigot r": 7.0,            # holder body's end inside the nut (its thread drawn plain; the nut's is 0.05 over)
    "nut thread r": 7.05,
    "needle": (2.0, 3.0, (38.0, 41.0)),   # needle: stem radius, guide radius; the pressure chamber round it (from, to)
    "lower chamber": 4.6,       # bore for the stop sleeve, the strong spring and the guide piece
    "upper chamber": 4.1,       # bore for the pressure pin's collar, the weak spring and the shim
    "step": 84.0,               # where the lower chamber ends: the guide piece is pushed up against this step
    "chamber top": 113.0,       # end of the upper chamber; above it a 2 mm leak-off bore up to the banjo hole
    "stop sleeve": 58.5,        # top of the stop sleeve standing on the disc
    "guide": (78.0, 83.96),     # guide piece
    "pin": (86.0, 3.6),         # pressure pin: where its collar starts, the collar's radius
    "springs": ((1.6, 6), (1.2, 8)),   # wire and turns: the strong lower spring, the weak upper one
    "passage": (5.85, 0.65),    # offset fuel drilling: radius from the axis (at 45 degrees, clear of flats and banjo hole), its own radius
    "inlet": (162.0, 158.0),    # inlet bore with the edge filter from the top down to here; where the cross drilling meets the offset one
    "filter bore": 2.3,         # radius of the inlet bore (the edge filter is 0.05 under)
}
CLAMP = (24.0, 8.0, 19.0, 33.0)         # [E] injector clamp: width at the fork, thickness, stud distance from the injector, length
PIN_AT = CLAMP[3] - 5.5                 # [E] the roll pin under the clamp's heel, from the injector
CLAMP_STUD = hardware.metric("M8")       # [E] clamp stud and nut (manual: 25 Nm)
# glow plugs [C] Beru GV783, shape of the body [E]
GLOW_ENTRY = (24.0, -100.0, 48.0)   # [P] where each glow plug bore comes out: along the engine from the bore centre, Y, height
GLOW_TUBE = 5.0             # [E] heater tube diameter
GLOW_BODY = 9.0             # [E] body diameter above the thread
GLOW_STANDOUT = 4.0         # [E] how far the tip stands out of the head face
GLOW_HEX_AT = 100.0         # [E] where the hexagon starts, up the plug from the head face
GLOW_BORE = 10.6            # [E] bore the plug's body goes down (the thread is drawn plain)
# rocker cover (v7: drawn again from the crate photo and the Defender photo)
COVER_H = 45.0              # [E] height of the rocker cover above its gasket
COVER_FLANGE = (2.2, 4.0)   # [P] joint flange: how far it stands out of the walls, thickness
COVER_FILLET = 6.5          # [P] round between the walls and the top
RIB = (10.4, 4.8, 2.2, 20.0, -20.5)   # [P] ribs along the top: pitch, width at the foot, height, draft of their sides in degrees, Y of the middle one of the nine
#   crate photo, brightness across the top: nine ribs at an even pitch, rib a little narrower than the gap; the fixings sit 2 mm to the cam side of the middle rib
BOLT_PAD = (34.0, 2.2)      # [P] round land under each cover screw, level with the rib tops (the ribs run into it): diameter, height
LOGO = (-59.8, 28.0, 6.0)   # [P] the cast "TDi": X of the T's front end, letter height, thickness of the T's bar (which lies on the sixth rib's line and runs on over the D)
LOGO_GAP = (1.8, 4.5)       # [P] plain panel beyond the lettering: at the front, at the rear
COVER_WALL = 3.0            # [E] no thicker: pushrods 2 and 7 pass 1 mm inside the wall of a scallop
COVER_TOP = 4.0             # [E]
FILLER = (168.0, 2.0, 54.0, 40.0, 7.5)     # [P] oil filler: X, Y (v6: 11; in both photos the cap reaches from the scallop to over the manifold-side edge), neck diameter, bore, neck height
CAP = (85.0, 8, 4.5, 22.0, 20.0)           # [P] oil filler cap: across the lobes, lobes, depth of the hollows between them, their radius, height of the grip
WASHER_COVER = (24.0, 2.4)                 # [P] sealing washer under each cover screw: diameter, thickness
COVER_BOLT = hardware.metric("M8")       # [P] the three cover screws (ERR4834), over pedestals 1, 3 and 5: a 13 mm hexagon in the photos (v6: M6)
BREATHER = (-8.0, -62.0, 18.0, 13.0, 35.0, 105.0, 24.0)   # [P] breather pipe on the lobe between cylinders 1 and 2: X from the lobe's middle, Y where its axis starts (inside the cover),
#   outside diameter (the hose takes 25 mm clips), bore, length along the axis, lean from straight up, how far below the cover's top the axis starts.
#   v7: it points outward and 15 degrees down, out of the middle of the wall (v6: up at 40 degrees from the top edge, 14 mm). In the crate photo the hose
#   leaves the cover sideways and the leak-off line passes over it; pointing a little down, pipe and hose pass under section 8's spill return pipe
#   (Y -96 to -104, Z 669 to 676.5) with 4 mm to spare. Pointing up they would meet it, or the pipe would have to come out through the cover's top.
COVER_BOSS = (31.0, 26.0, 20.0, 12.0, 14.0)   # [P] boss on the centre lobe, cam side, for the cyclone breather's M6 x 55 bolt: X, height above the cover's bottom, diameter,
#   how far it stands out of the wall, depth of its tapped hole (v7: at X 31 with an M6 hole 14 deep on its axis; v6: at X -5 with a 5 mm hole 9 deep)
CYCLONE_PORT = (-7.0, 26.0, 32.0, 12.0, 24.2)  # [P] v7: the port on the same wall that the cyclone breather's 24 mm spigot pushes into: X, height above the cover's bottom,
#   boss diameter, how far it stands out of the wall (its face is level with the bolt boss's), bore (right through the wall into the cover)
# front lifting bracket ETC8031 (v7) [P crate photo, E]: a bent plate on the front face, manifold side of the thermostat housing
LIFT = {"y": 62.0, "w": 44.0, "t": 5.0,      # middle of the plate across the engine, its width, its thickness
        "foot": 51.0, "bend": 98.0,           # bottom of the foot and the bend, above the head's bottom face
        "lean": 74.0, "to hole": 22.0,        # the upper part rises toward the rear at this angle from level; bend to the lifting hole's middle
        #   (v8 [P photo check, crate photo]: 74 and 22; v7: 38 and 28, which faced the eye too far upward and put it 8 to 18 mm too far back)
        "hole": (24.0, 30.0), "bend r": 8.0,  # v8: the eye is an oval slot, across and along the plate (v7: a round hole 26)
        "bolts": (61.5, 81.5), "hole depth": 16.0}   # its two M8 x 20 flange bolts [C]: heights; depth of their tapped holes
# rear lifting bracket ETC8036 (v8) [P photo check 2026-12-10, E]: a zinc plate on the rear face, cam side. Its foot stands upright on the
#   face; above the bend it leans back; the eye stands beside the rocker cover's rear cam-side corner, outboard of the foot.
REAR_LIFT = {"t": 5.0,                        # plate thickness [E]
             "foot y": -66.0, "foot w": 40.0,  # middle of the foot across the engine [E, clear of head bolt 10's hole], its width [E]
             "foot": 44.0, "bend": 95.0,       # bottom of the foot and the bend, above the head's bottom face [E]
             "lean": 72.0,                     # the upper part rises toward the rear at this angle from level [P: the eye stands 10 mm behind the face]
             "eye": (-97.0, 647.0),            # Y and Z of the eye's middle [P: two blue-floor photos 46 degrees apart put it at Z 655 +/- 8 on one
             #   engine, the crate photo about 12 mm lower on another: drawn between]
             "eye w": 48.0, "hole": (28.0, 34.0),   # width of the eye end [P]; the oval slot, across and along the plate [P: 36 on the blue-floor engine, round on the crate's]
             "end": 1.0,                       # how far the round end's centre stands beyond the slot's centre, along the plate [P: 9 mm of plate beyond the slot]
             "bend r": 6.0,
             "bolts": (61.5, 81.5), "hole depth": 22.0}   # its two M8 x 25 flange bolts FS108256 [C]: heights [E: as the front bracket's]; tapped depth
# the bolt shelf (v7) [P both photos]: its cast surface stands a little above the machined seats of the head bolts, so each bolt sits in a round spot face
SHELF_SKIN = 1.0            # [E] how far the cast surface stands above the bolt seats
SPOT_FACE = 5.4             # [P] how much wider than the bolt's flange each spot face is
# cast marks on the bolt shelf (v7) [P both photos]: the part number between head bolts, the oval beside the next bolt
CAST_NO = ("HRC2666", 58.0, 42.2, 8.2, (52.0, 9.4, 1.0), 0.7)   # text, X and Y of its middle, letter size, its raised pad (length, width, height), how far the letters stand up
CAST_OVAL = (92.0, 64.6, 32.0, 16.0, 0.8)     # X, Y of the oval's middle, length, width, how far it stands up
# head bolts
THERMOSTAT_HOLE = 17.0          # [E] depth of the thermostat housing's four M8 holes (M8 x 25 bolts [C])
SENDER_HOLE = 12.1              # [E] tapped hole for the temperature gauge sender (drawn M12)
SPOT = {"M12": 28.0, "M10": 24.0}        # [E] spot face for each bolt head
# small parts added in v2
MANIFOLD_BOSS = {"M10": 19.0, "M8": 17.0}   # [E] metal left in the water jacket round each manifold stud hole
REAR_PLUG = (10.0, 36.0, 35.2, 9.0)      # core plug 524765 in the rear end face: Y [E], height [E], diameter [S], cup depth [E]
ROLL_PIN = (4.0, 6.0, 5.0)               # [C+E] roll pin ERR3468 under the heel of each injector clamp: diameter, length in the head, length in the clamp
GLOW_NUT = "M4"                          # [C] terminal nut NH104041, washers WA104002 and WE104001
EYELET = (9.0, 4.3, 0.8)                 # [E] ring terminal of the glow plug cable: outside, hole, thickness
CABLE = (4.0, 14.0, 34.0)                # [E] glow plug cable AMR2425: diameter, how far its run lies off the terminals, how far it runs on past plug 1 toward the front
# drawing allowances
RUN = 0.06                  # diametral clearance drawn on running fits
PRESS = 0.2                 # diametral clearance drawn where a part is really pressed in
THREAD_DRAW = 0.1           # a tapped hole is drawn this much over the bolt size
TOUCH = 0.02                # gap drawn between faces that really touch
# ---------------------------------------------------------------------------

HF = E.z(E.HEAD_FACE_H)
DECK = E.z(E.DECK_H)
X0, X1 = E.HEAD_REAR_X, E.HEAD_FRONT_X
LEAN = math.radians(E.FOLLOWER_LEAN)
INJ = math.radians(E.INJECTOR_LEAN)
FLOOR, SEAT_H, RAIL_H = E.SPRING_FLOOR_H, E.HEAD_BOLT_SEAT_H, E.ROCKER_RAIL_H
ROW_47 = [(x, y) for x, y, *_ in E.HEAD_BOLTS if abs(y - 47.0) < 1]
AL = 2.70


def zh(h):
    return HF + h


def _valid(body, what):
    if not body.is_valid or len(body.solids()) != 1:
        raise RuntimeError(f"step '{what}' left the part invalid ({len(body.solids())} solids)")


def join(body, pieces, what):
    before = body.volume
    for p in pieces if isinstance(pieces, (list, tuple)) else [pieces]:
        body = body + p
    print(f"   add {what:28s} +{(body.volume - before) / 1000:8.1f} cm3")
    _valid(body, what)
    return body


def cut(body, tools, what):
    before = body.volume
    body = body - tools
    removed = before - body.volume
    if removed < 1:
        raise RuntimeError(f"cut '{what}' removed nothing")
    print(f"   cut {what:28s} -{removed / 1000:8.1f} cm3")
    _valid(body, what)
    return body


def t3(v):
    return (v.X, v.Y, v.Z)


def rod(p0, p1, d):
    """Cylinder of diameter d from point p0 to point p1 (tuples or Vectors)."""
    a, b = Vector(*t3(p0)) if isinstance(p0, Vector) else Vector(*p0), Vector(*t3(p1)) if isinstance(p1, Vector) else Vector(*p1)
    v = b - a
    return Solid.make_cylinder(d / 2, v.length, Plane(origin=t3(a), z_dir=t3(v.normalized())))


def on_face(sketch, x0, length):
    """Push a sketch drawn as (engine Y, engine Z) along +X from x0."""
    return extrude(Plane(origin=(x0, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * sketch, amount=length, dir=(1, 0, 0))


def slab(sketch, h0, h1):
    """Push a sketch drawn as (engine X, engine Y) up from height h0 to h1 above the head face."""
    return extrude(Pos(0, 0, zh(h0)) * sketch, amount=h1 - h0, dir=(0, 0, 1))      # dir given: a clockwise outline would otherwise go down


def plan(xs, spec):
    """The rocker chamber's outline seen from above: a rectangle with a scallop taken out at each
    injector and a bite out round each head bolt of the manifold-side row."""
    y_man, y_cam, half, apex, bolt_r = spec
    sk = Pos((xs[0] + xs[1]) / 2, (y_man + y_cam) / 2) * Rectangle(xs[1] - xs[0], y_man - y_cam)
    yc = apex - half
    for cx in E.CYL_X:
        sk -= Pos(cx, yc) * Circle(half) + Pos(cx, (yc + y_cam - 6) / 2) * Rectangle(2 * half, yc - y_cam + 6)
    for bx, by in ROW_47:
        sk -= Pos(bx, by) * Circle(bolt_r)
    return sk


def smooth(sk, r):
    """Round every corner of a sketch, inside and outside, to radius r (true arcs)."""
    return offset(offset(offset(sk, -r, kind=Kind.ARC), 2 * r, kind=Kind.ARC), -r, kind=Kind.ARC)


def fillet_where(sk, test, r, count):
    """Round the corners of a sketch that pass test(vertex); there must be count of them."""
    vs = [v for v in sk.vertices() if test(v)]
    if len(vs) != count:
        raise RuntimeError(f"{len(vs)} corners found for a {r} mm round, {count} expected")
    out = fillet(vs, r)
    if len(out.faces()) != 1:
        raise RuntimeError(f"a {r} mm round broke the outline")
    return out


_OUTLINES = {}
FLANGE = {t_: fasteners.hex_flange_bolt(t_, 100, threaded=False).bounding_box().size.X for t_ in sorted({b[2] for b in E.HEAD_BOLTS})}   # flange diameter of each size of head bolt


def rail_outline():
    """Outside edge of the rocker cover joint, as the cover's flange and the head's joint face have it.
    v7: a nearly straight manifold-side edge with a shallow flute beside each head bolt, a scallop
    at each injector with round-ended lobes between, and full rounds at the four end corners."""
    if "rail" not in _OUTLINES:
        y_man, y_cam, half, apex = RAIL
        depth, fr = FLUTE
        x0, x1 = RAIL_X
        sk = Pos((x0 + x1) / 2, (y_man + y_cam) / 2) * Rectangle(x1 - x0, y_man - y_cam)
        yc = apex - half
        for cx in E.CYL_X:
            sk -= Pos(cx, yc) * Circle(half) + Pos(cx, (yc + y_cam - 6) / 2) * Rectangle(2 * half, yc - y_cam + 6)
        notched = [bx for bx, _ in ROW_47 if abs(bx) < 200]                    # v10: the three middle bolts (the end ones sit in the corners' rounds)
        for bx in notched:
            sk -= Pos(bx, y_man - depth + fr) * Circle(fr)
        inside = lambda v: x0 + 0.5 < v.X < x1 - 0.5
        sk = fillet_where(sk, lambda v: inside(v) and abs(v.Y - y_man) < 0.01, WAVE_R, 2 * len(notched))
        sk = fillet_where(sk, lambda v: inside(v) and abs(v.Y - y_cam) < 0.01, LOBE_R, 2 * len(E.CYL_X))
        sk = fillet_where(sk, lambda v: not inside(v) and v.Y < 0, END_R[0], 2)
        _OUTLINES["rail"] = fillet_where(sk, lambda v: not inside(v) and v.Y > 0, END_R[1], 2)
    return _OUTLINES["rail"]


def cavity_outline():
    if "cavity" not in _OUTLINES:
        _OUTLINES["cavity"] = smooth(plan(CHAMBER_X, CAVITY), 4.0)
    return _OUTLINES["cavity"]


def round_top(body, r):
    """Round the edges round the top face of an upright body; the body as it was if that fails."""
    try:
        out = fillet(body.edges().group_by(Axis.Z)[-1], r)
        if out.is_valid and len(out.solids()) == 1 and out.volume < body.volume:
            return out
    except Exception:           # noqa: BLE001  (the fillet is a finish, not a fit)
        pass
    print(f"   (a {r} mm round on a top edge was left off)")
    return body


def inj_frame(cx):
    """Frame of the injector of the cylinder at X = cx: origin at its nozzle hole in the head face,
    Z up the injector, -Y outward (toward the cam side) and down the face it sits on."""
    return Pos(cx, E.INJECTOR_Y, HF) * Rot(E.INJECTOR_LEAN, 0, 0)


def glow_line(i):
    """(tip hole, unit direction up the glow plug) for cylinder i (0 = front)."""
    dx, dy = E.GLOW_PLUG_HOLE[i]
    cx = E.CYL_X[i]
    side = 1 if dx > 0 else -1
    tip = Vector(cx + dx, dy, HF)
    out = Vector(cx + side * GLOW_ENTRY[0], GLOW_ENTRY[1], zh(GLOW_ENTRY[2]))
    return tip, (out - tip).normalized()


def pushrod_line(h):
    """Y of the pushrod line at height h above the head face."""
    return E.FOLLOWER_Y + (h + E.HEAD_GASKET_T) * math.tan(LEAN)


def port(i, grow=0.0):
    """The passage for valve i (0 = front): an upright throat over the valve and a straight duct out
    to the manifold face. grow makes it bigger all round (used to leave a wall inside the water jacket)."""
    vx, kind = E.VALVES[i]
    r_throat = E.VALVE_HEAD_D[kind] / 2 - THROAT_UNDER + grow
    r_duct = E.PORT_D[kind] / 2 + grow
    throat = cyl_z(2 * r_throat, zh(1.0 - grow), zh(E.PORT_H + THROAT_TOP + grow), vx, E.VALVE_Y)
    duct = rod((E.PORTS_X[i], E.HEAD_MANIFOLD_Y + 1, zh(E.PORT_H)), (vx, E.VALVE_Y - 4.0 - grow, zh(E.PORT_H - 3.0)), 2 * r_duct)
    return [throat, duct]


# ----------------------------------------------------------------------------- the casting
def cylinder_head():
    my = E.HEAD_MANIFOLD_Y
    outline = Polygon((my, zh(0)), (my, zh(FACE_TOP)), (my - 5, zh(SEAT_H)), (RAIL[0], zh(SEAT_H)), (RAIL[0], zh(RAIL_H)),
                      (RAIL[1], zh(RAIL_H)), (RAIL[1], zh(CAM_SLOPE_TOP)), (CAM_WALL_Y, zh(CAM_WALL_H)), (CAM_WALL_Y, zh(0)), align=None)
    corners = [v for v in outline.vertices() if v.X < RAIL[1] + 1 and zh(CAM_WALL_H) - 1 < v.Y < zh(CAM_SLOPE_TOP) + 1]
    if len(corners) != 2:
        raise RuntimeError("the two cam-side corners of the head's outline were not found")
    body = on_face(fillet(corners, CAST_R), X0, X1 - X0)
    lug_y, w0, w1 = LUG
    lugs = Pos((X0 + X1) / 2, CAM_WALL_Y + 15) * Rectangle(X1 - X0, 30)          # a strip inside the wall, so each lug's foot can be rounded into it
    lugs += [Polygon((bx - w1, lug_y), (bx + w1, lug_y), (bx + w0, CAM_WALL_Y + 2), (bx - w0, CAM_WALL_Y + 2), align=None) for bx, by, *_ in E.HEAD_BOLTS if by < -90]   # anticlockwise, or they do not merge with the strip
    if len(lugs.faces()) != 1:
        raise RuntimeError("the bolt lugs did not merge into one outline")
    body = join(body, round_top(slab(smooth(lugs, 8.0), 0, E.HEAD_BOLT_SEAT_LOW_H), 2.5), "lower bolt lugs")

    # ---- water jacket: a box, less a wall round everything that passes through it ----------
    jx, jy, jh = JACKET_X, JACKET_Y, JACKET_H
    jacket = box(jx[0], jx[1], jy[0], jy[1], zh(jh[0]), zh(jh[1]))
    keep = []
    for i in range(8):
        keep += port(i, JACKET_WALL)
        keep.append(cyl_z(GUIDE[0] + 10, zh(jh[0] - 1), zh(jh[1] + 1), E.VALVES[i][0], E.VALVE_Y))
    for x, y, thread, _ in E.HEAD_BOLTS:
        if jy[0] - 15 < y < jy[1] + 15:
            keep.append(cyl_z(hardware.metric(thread).d + 13, zh(jh[0] - 1), zh(jh[1] + 1), x, y))
    for i, cx in enumerate(E.CYL_X):
        keep.append(inj_frame(cx) * cyl_z(INJ_BORE + 2 * JACKET_WALL, -5, 120))
        tip, g = glow_line(i)
        keep.append(rod(tip - g * 5, tip + g * 110, GLOW_BORE + 2 * JACKET_WALL))
    keep += [cyl_y(MANIFOLD_BOSS[kind.split()[0]], my - 24, my + 1, x, zh(h)) for (x, h), kind in zip(E.MANIFOLD_STUDS_V2, E.MANIFOLD_FIXING_KIND)]
    keep += [cyl_x(17.0, X1 - 26, X1 + 1, y, zh(h)) for y, h in E.THERMOSTAT_BOLTS]                # bosses for the thermostat housing's bolts
    keep += [cyl_x(17.0, X1 - 26, X1 + 1, LIFT["y"], zh(h)) for h in LIFT["bolts"]]               # and for the front lifting bracket's (v7)
    for k in keep:
        jacket -= k
    solids = sorted(jacket.solids(), key=lambda s: -s.volume)
    jacket = [s for s in solids if s.volume > 2000]           # drop crumbs between the walls
    body = cut(body, jacket, "water jacket")

    # ---- rocker chamber ------------------------------------------------------------------------
    cavity = slab(cavity_outline(), FLOOR, RAIL_H + 2)
    pw, py = PAD
    for px in E.PEDESTAL_X:
        cavity -= box(px - pw / 2, px + pw / 2, CAVITY[1] - 2, py, zh(FLOOR - 1), zh(SEAT_H))
    body = cut(body, cavity, "rocker chamber")
    # outside: a scallop at each injector, down to the sloping face the injector sits on
    _, _, half, apex = RAIL
    scallops = []
    for cx in E.CYL_X:
        notch = slab(Pos(cx, apex - half) * Circle(half) + Pos(cx, (apex - half - 130) / 2) * Rectangle(2 * half, 130 - (half - apex)), 20, RAIL_H + 3)
        scallops.append(notch & (inj_frame(cx) * Pos(0, 0, INJ_FACE + 150) * Box(300, 700, 300)))
    body = cut(body, scallops, "injector scallops")
    body = cut(body, [cyl_z(30, zh(SEAT_H), zh(RAIL_H + 3), bx, by) for bx, by in ROW_47], "room for the upper bolt heads")
    # the joint face follows the cover's rounded outline: all round above the bolt shelf, and down to the slope at the corners of the cam-side lobes
    frame = Pos((X0 + X1) / 2, (RAIL[0] + RAIL[1]) / 2) * Rectangle(X1 - X0 + 4, RAIL[0] - RAIL[1] + 4) - rail_outline()
    lobes = frame & (Pos((RAIL_X[0] + RAIL_X[1]) / 2, RAIL[1] + LOBE_R / 2) * Rectangle(RAIL_X[1] - RAIL_X[0] - 2 * END_R[0] - 4, LOBE_R + 3))
    body = cut(body, [slab(frame, SEAT_H, RAIL_H + 3), slab(lobes, CAM_SLOPE_TOP, SEAT_H + 1)], "joint face outline")
    # the shelf's cast surface, with a machined spot face round each head bolt (v7)
    shelf = Pos((X0 + X1) / 2, (my - 5 - 0.8 + 11.5) / 2) * Rectangle(X1 - X0, my - 5 - 0.8 - 11.5) - rail_outline()   # from the corners' rounds out to the slope above the manifold face
    spots = [Pos(x, y) * Circle((FLANGE[thread] + SPOT_FACE) / 2) for x, y, thread, _ in E.HEAD_BOLTS if y > 20]
    body = join(body, slab(shelf - spots, SEAT_H - 0.2, SEAT_H + SHELF_SKIN), "cast surface of the bolt shelf")

    # ---- ports, valve seats and guides ---------------------------------------------------------
    body = cut(body, [p for i in range(8) for p in port(i)], "ports")
    body = cut(body, [cyl_z(E.VALVE_HEAD_D[k] + POCKET[0], zh(-1), zh(POCKET[1]), vx, E.VALVE_Y) for vx, k in E.VALVES], "seat insert pockets")
    body = cut(body, [cyl_z(GUIDE[0], zh(GUIDE[1] - 12), zh(FLOOR + 1), vx, E.VALVE_Y) for vx, _ in E.VALVES], "valve guide bores")

    # ---- pushrod holes and the slots between them ----------------------------------------------
    holes = [rod((fx, pushrod_line(-3), zh(-3)), (fx, pushrod_line(FLOOR + 3), zh(FLOOR + 3)), PUSHROD_HOLE) for fx in E.FOLLOWER_X]
    body = cut(body, holes, "pushrod holes")
    sy, sa, sb, sd = SLOT
    body = cut(body, [box(bx - sa / 2, bx + sa / 2, sy - sb / 2, sy + sb / 2, zh(-1), zh(sd)) for bx, by, *_ in E.HEAD_BOLTS if by < -90], "slots in the face")

    # ---- injectors and glow plugs --------------------------------------------------------------
    inj = []
    for cx in E.CYL_X:
        f = inj_frame(cx)
        inj += [f * cyl_z(INJ_BORE, INJ_SEAT, INJ_FACE + 30), f * cyl_z(NOZZLE[0] + 0.6, -3, INJ_SEAT + 1),
                f * Pos(0, -CLAMP[2], 0) * cyl_z(CLAMP_STUD.d + THREAD_DRAW, INJ_FACE - 14, INJ_FACE + 1),
                f * Pos(0, -PIN_AT, 0) * cyl_z(ROLL_PIN[0] + 0.04, INJ_FACE - ROLL_PIN[1] - 0.3, INJ_FACE + 1)]
    body = cut(body, inj, "injector bores")
    glow = []
    seat = E.GLOW_PLUG["seat to tip"] - GLOW_STANDOUT
    for i in range(4):
        tip, g = glow_line(i)
        glow += [rod(tip - g * 8, tip + g * (seat + 0.5), GLOW_TUBE + 0.6),         # started well below the face: the plug leans 60 degrees
                 rod(tip + g * seat, tip + g * 130, GLOW_BORE),
                 rod(tip + g * (GLOW_HEX_AT - 3), tip + g * 135, 16.0)]                     # pocket round the hexagon
    body = cut(body, glow, "glow plug bores")

    # ---- head bolts ------------------------------------------------------------------------------
    bolts = []
    for x, y, thread, _ in E.HEAD_BOLTS:
        seat_h = E.head_bolt_seat(y)
        bolts += [cyl_z(hardware.metric(thread).clearance("medium"), zh(-1), zh(seat_h + 1), x, y),
                  cyl_z(SPOT[thread], zh(seat_h), zh(seat_h + 26), x, y)]
    hd, _, hl = E.HEAD_DOWEL
    bolts += [cyl_z(hd + 0.04, zh(-1), zh(hl / 2 - E.HEAD_GASKET_T + 0.3), E.HEAD_BOLTS[k][0], E.HEAD_BOLTS[k][1]) for k in E.HEAD_DOWEL_BOLTS]   # ring dowel seats
    body = cut(body, bolts, "head bolt holes")

    # ---- water holes in the face, studs, pedestal studs, core plug --------------------------------
    half = (17.0 - 10.0) / 2
    water = [cyl_z(12.0, zh(-1), zh(jh[0] + 2), x, y) for x, y in WATER_HOLES]
    for x, y in WATER_SLOTS:
        water += [box(x - half, x + half, y - 5, y + 5, zh(-1), zh(jh[0] + 2)), cyl_z(10, zh(-1), zh(jh[0] + 2), x - half, y), cyl_z(10, zh(-1), zh(jh[0] + 2), x + half, y)]
    body = cut(body, water, "water holes in the face")
    m8 = hardware.metric("M8").d + THREAD_DRAW
    small = []
    for (x, h), kind in zip(E.MANIFOLD_STUDS_V2, E.MANIFOLD_FIXING_KIND):
        d = hardware.metric(kind.split()[0]).d
        small.append(cyl_y(d + THREAD_DRAW, my - E.MANIFOLD_STUD_IN * d - 3.0, my + 1, x, zh(h)))
    ry, rh, rd, _ = REAR_PLUG
    small.append(cyl_x(rd, X0 - 1, X0 + 14, ry, zh(rh)))
    small += [cyl_z(m8, zh(SEAT_H - 16), zh(SEAT_H + 1), px, E.ROCKER_SHAFT_Y) for px in E.PEDESTAL_X]
    px, ph, pd = CAM_SIDE_PLUG
    small.append(cyl_y(pd, CAM_WALL_Y - 1, CAM_WALL_Y + 12, px, zh(ph)))
    body = cut(body, small, "stud holes and core plug bore")
    # ---- front end: the thermostat housing's face ---------------------------------------------------
    ty, th, tw, tht = E.THERMOSTAT_PORT
    outlet = extrude(Plane(origin=(jx[1] - 4.0, ty, zh(th)), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * RectangleRounded(tw, tht, 8.0), amount=X1 - jx[1] + 5.0, dir=(1, 0, 0))
    sy, sh = E.HEAD_SENDER
    body = cut(body, [outlet] + [cyl_x(m8, X1 - THERMOSTAT_HOLE, X1 + 1, y, zh(h)) for y, h in E.THERMOSTAT_BOLTS] + [cyl_x(SENDER_HOLE, jx[1] - 3.0, X1 + 1, sy, zh(sh))],
               "thermostat face: outlet, bolt holes, sender hole")
    body = cut(body, [cyl_x(m8, X1 - LIFT["hole depth"], X1 + 1, LIFT["y"], zh(h)) for h in LIFT["bolts"]], "lifting bracket bolt holes")
    body = cut(body, [cyl_x(m8, X0 - 1, X0 + REAR_LIFT["hole depth"], REAR_LIFT["foot y"], zh(h)) for h in REAR_LIFT["bolts"]],
               "rear lifting bracket bolt holes")
    # ---- cast marks on the bolt shelf (v7): they read from the front to the rear, like the cover's lettering
    word, cx, cy, size, (pl, pw, ph), up = CAST_NO
    base = SEAT_H + SHELF_SKIN
    marks = [slab(Pos(cx, cy) * RectangleRounded(pl, pw, pw / 2 - 0.2), base - 0.4, base + ph),
             extrude(Pos(cx, cy, zh(base + ph - 0.3)) * Rot(0, 0, 180) * Text(word, font_size=size, font_style=FontStyle.BOLD), amount=up + 0.3, dir=(0, 0, 1))]
    ox, oy, ol, ow, up = CAST_OVAL
    oval = Ellipse(ol / 2, ow / 2) - Ellipse(ol / 2 - 1.1, ow / 2 - 1.1)
    oval += Pos(0, -3.0) * Rot(0, 0, 180) * Text("LAND", font_size=4.6, font_style=FontStyle.BOLD) + Pos(0, 3.0) * Rot(0, 0, 180) * Text("ROVER", font_size=4.6, font_style=FontStyle.BOLD)
    marks.append(extrude(Pos(ox, oy, zh(base - 0.4)) * oval, amount=up + 0.4, dir=(0, 0, 1)))
    body = join(body, marks, "cast part number and oval")
    return body


# ----------------------------------------------------------------------------- small parts
def gasket():
    x0, x1 = E.HEAD_REAR_X, E.BLOCK_FRONT_X
    body = box(x0, x1, -114.0, E.HEAD_MANIFOLD_Y, DECK + TOUCH, HF - TOUCH)
    z0, z1 = DECK - 1, HF + 1
    holes = [cyl_z(E.BORE + 1.5, z0, z1, cx, 0) for cx in E.CYL_X]
    holes += [cyl_z(hardware.metric(t).d + 2.0, z0, z1, x, y) for x, y, t, _ in E.HEAD_BOLTS]
    holes += [cyl_z(E.HEAD_DOWEL[0] + 0.5, z0, z1, E.HEAD_BOLTS[k][0], E.HEAD_BOLTS[k][1]) for k in E.HEAD_DOWEL_BOLTS]
    holes += [cyl_z(E.FOLLOWER_BORE + 1.5, z0, z1, fx, E.FOLLOWER_Y) for fx in E.FOLLOWER_X]
    holes += [cyl_z(12.5, z0, z1, x, y) for x, y in WATER_HOLES]
    half = 3.5
    for x, y in WATER_SLOTS:
        holes += [box(x - half, x + half, y - 5, y + 5, z0, z1), cyl_z(10, z0, z1, x - half, y), cyl_z(10, z0, z1, x + half, y)]
    body -= holes
    _valid(body, "gasket")
    return body


def seat_insert(kind):
    """Valve seat insert with its bottom at Z = 0 (the head face), axis on Z."""
    r, sd = E.VALVE_HEAD_D[kind] / 2, E.VALVE_STANDDOWN[kind]
    seat_h = 3.0 * math.tan(math.radians(E.VALVE_SEAT_ANGLE[kind]))       # the valve's seat face is 3 mm wide (valve gear SEAT_W)
    z_edge = sd + 1.6                                                      # top of the valve's rim (valve gear MARGIN)
    body = cyl_z(2 * r + POCKET[0] - PRESS, TOUCH, POCKET[1])
    body -= [cyl_z(2 * r + 1.2, -1, z_edge + 0.01), Pos(0, 0, z_edge + seat_h / 2) * Cone(r + 0.05, r - 3.0 + 0.05, seat_h),
             cyl_z(2 * (r - THROAT_UNDER), z_edge + seat_h - 0.01, POCKET[1] + 1)]
    _valid(body, "seat insert")
    return body


def injector():
    """Injector in its own frame (origin at the nozzle hole in the head face, Z up the injector):
    {name: shape}. The Bosch two-spring nozzle holder, part by part. Outside it is the plain
    cylinder of v5: nozzle, nozzle nut with a short hexagon, the body with two flats for the clamp's
    fork, the tapped hole for the spill pipe's banjo bolt facing outward (-Y), two spanner flats
    and the pipe thread. Inside, from the bottom: nozzle body and needle, intermediate disc, stop
    sleeve, the strong lower spring, the guide piece it pushes up against, the pressure pin that
    carries the weak upper spring's load down through all of them to the needle, the shim over that
    spring, and the edge filter in the inlet. Fuel runs from the inlet down an offset drilling
    through body, disc and nozzle to the pressure chamber round the needle; leak-off from both
    spring chambers runs up a small bore to the banjo hole. The clamp reaches outward (-Y) to its
    stud and on to its heel, which stands on the roll pin's boss."""
    nd, out = NOZZLE
    wo, wi, wt = WASHER
    s1 = INJ_SEAT + wt
    r = INJ_BODY / 2

    def up(from_tip):                                                           # a distance from the nozzle tip, as a height up the injector line
        return from_tip - E.INJECTOR_OUT

    def turned(points, what):
        """A part turned about the injector's axis: points are (radius, distance from the tip)."""
        shape = revolve(Plane.XZ * Polygon(*[(a, up(b)) for a, b in points], align=None), Axis.Z)
        _valid(shape, what)
        return shape

    def bore(rad, t0, t1):
        return cyl_z(2 * rad, up(t0), up(t1))

    if abs(up(E.INJECTOR_NOZZLE_L) - s1) > 0.01 or abs(out - E.INJECTOR_OUT) > 0.01:
        raise RuntimeError("the washer's seat no longer puts the nozzle nut's end where the injector has it")
    hex_top, nut_top, collar_top = E.INJECTOR_NUT                               # these three as distances from the tip
    thread0, td = E.INJECTOR_THREAD
    top = E.INJECTOR_L
    lip, disc0, disc1 = HOLDER["lip"], HOLDER["disc"][0], HOLDER["disc"][1]
    rc, rs, rt = HOLDER["collar r"], HOLDER["spigot r"], HOLDER["nut thread r"]
    ch1, ch2, step, ch_top = HOLDER["lower chamber"], HOLDER["upper chamber"], HOLDER["step"], HOLDER["chamber top"]
    pr, pa = HOLDER["passage"]                                                   # the offset fuel drilling: radius from the axis, its own radius
    px, py = pr * math.cos(math.radians(45)), pr * math.sin(math.radians(45))   # between the clamp flats (+/-X) and the banjo hole (-Y)

    # ---- holder body ------------------------------------------------------------------------------
    body = turned([(0, disc1 + TOUCH), (rs, disc1 + TOUCH), (rs, nut_top + TOUCH), (r - 0.7, nut_top + TOUCH), (r - 0.7, collar_top), (r, collar_top),
                   (r, thread0 - 1.0), (r - 1.0, thread0), (td / 2, thread0), (td / 2, top - 1.0), (td / 2 - 1.0, top), (0, top)], "injector body")
    f0, f1, across = E.INJECTOR_FLAT
    for side in (1, -1):                                                        # the flats the fork sits on, and two spanner flats under the thread
        body -= Pos(side * (across / 2 + 5.0), 0, (up(f0) + up(f1)) / 2) * Box(10.0, 30.0, f1 - f0)
        body -= Pos(side * (across / 2 + 5.5), 0, up(thread0) - 6.0) * Box(10.0, 30.0, 8.0)
    zb = up(E.INJECTOR_BANJO[0])
    body -= Pos(0, -(r - 0.8 + 5.0), zb) * Box(11.0, 10.0, 11.0)                 # spot face for the banjo's washer
    body -= cyl_y(hardware.metric(E.INJECTOR_BANJO[1]).d + THREAD_DRAW, -r - 1, -r + 9.0, 0, zb)
    zc, dc = up(E.INJECTOR_HOLES[0]), E.INJECTOR_HOLES[1]
    body -= [cyl_x(dc, r - 3.0, r + 1.0, 0, zc), cyl_y(dc, r - 3.0, r + 1.0, 0, zc)]   # the two small cross holes
    fin, fout = HOLDER["inlet"]
    body -= [bore(ch1, disc1 - 1, step), bore(ch2, step - 0.1, ch_top), bore(1.0, ch_top - 0.1, E.INJECTOR_BANJO[0]),   # spring chambers, leak-off bore
             bore(HOLDER["filter bore"], fin, top + 1),                                                                     # inlet with the edge filter
             rod((0, 0, up(fin + 0.5)), (px, py, up(fout)), 1.5),                                                           # inlet to the offset drilling
             Pos(px, py, 0) * cyl_z(2 * pa, up(disc1 - 1), up(fout + 0.6))]                                                 # the offset drilling, down to the disc
    _valid(body, "injector body")

    # ---- nozzle nut, nozzle, needle, intermediate disc -------------------------------------------
    s1_tip = E.INJECTOR_NOZZLE_L + TOUCH
    nut = turned([(nd / 2 + 0.1, s1_tip), (r - 2.5, s1_tip), (r - 1.5, s1_tip + 1.0), (r - 1.5, hex_top), (r, hex_top + 1.5),
                  (r, nut_top), (rt, nut_top), (rt, disc1), (rc + 0.05, disc1), (rc + 0.05, lip), (nd / 2 + 0.1, lip)], "nozzle nut")
    hexagon = Pos(0, 0, up(s1_tip)) * fittings.hex_prism(NOZZLE_NUT_AF, hex_top - s1_tip)   # its corners have to pass down the bore
    nut += hexagon - cyl_z(nd + 0.2, up(s1_tip) - 1, up(hex_top) + 1)
    _valid(nut, "nozzle nut")
    sac, guide_r, chamber = HOLDER["needle"]
    nozzle = turned([(0, 0), (1.2, 0), (nd / 2, 2.0), (nd / 2, lip + TOUCH), (rc - 0.5, lip + TOUCH), (rc, lip + 0.5), (rc, disc0 - 0.3), (rc - 0.2, disc0 - TOUCH),
                     (0, disc0 - TOUCH)], "nozzle body")
    c0, c1 = chamber
    nozzle -= [bore(sac + 0.05, 1.0, c0 + 0.5), bore(guide_r + 1.3, c0, c1), bore(guide_r + 0.05, c1 - 0.1, disc0 + 1),
               rod((px, py, up(disc0 + 0.5)), (2.2, 2.2, up(c0 + 1.5)), 1.2)]  # fuel drilling down to the pressure chamber
    _valid(nozzle, "nozzle body")
    needle = turned([(0, 1.05), (0.4, 1.05), (sac, 2.2), (sac, c0 + 0.6), (guide_r, c0 + 2.2), (guide_r, disc0 - 0.5), (1.5, disc0 - 0.05),
                     (1.5, disc0 + 2.98), (0, disc0 + 2.98)], "nozzle needle")   # its point blunted: a cone's apex on the outside leaves the mesh open
    disc = turned([(0, disc0 + TOUCH), (rc - 0.15, disc0 + TOUCH), (rc, disc0 + 0.15), (rc, disc1 - 0.15), (rc - 0.15, disc1 - TOUCH), (0, disc1 - TOUCH)],
                  "intermediate disc")                                         # small chamfers: the fuel hole's edge must not touch them
    disc -= [bore(2.3, disc0 - 1, disc1 + 1), Pos(px, py, 0) * cyl_z(2 * pa, up(disc0 - 1), up(disc1 + 1))]

    # ---- stop sleeve, springs, guide piece, pressure pin, shim, edge filter ----------------------
    s0, s_top = disc1 + TOUCH, HOLDER["stop sleeve"]
    g0, g1 = HOLDER["guide"]
    pin_top, collar = HOLDER["pin"]
    w1, w2 = HOLDER["springs"]
    parts = {"injector body": body, "injector nozzle nut": nut, "injector nozzle": nozzle, "injector needle": needle, "injector intermediate disc": disc}
    parts["injector stop sleeve"] = bore(ch1 - 0.05, s0, s_top) - bore(2.2, s0 - 1, s_top + 1)
    parts["injector lower spring"] = Pos(0, 0, up(s_top + TOUCH)) * features.coil_spring(2 * ch1 - 0.4, w1[0], g0 - s_top - 2 * TOUCH, w1[1])
    parts["injector guide piece"] = bore(ch1 - 0.05, g0, g1) - bore(2.15, g0 - 1, g1 + 1)
    parts["injector pressure pin"] = bore(2.0, disc0 + 3.02, pin_top) + bore(collar, pin_top - 0.01, pin_top + 2.5)
    parts["injector upper spring"] = Pos(0, 0, up(pin_top + 2.5 + TOUCH)) * features.coil_spring(2 * ch2 - 0.4, w2[0], ch_top - 1.0 - pin_top - 2.5 - 2 * TOUCH, w2[1])
    parts["injector shim"] = bore(ch2 - 0.1, ch_top - 1.0, ch_top - TOUCH)
    filt = bore(HOLDER["filter bore"] - 0.05, fin + 1.0, top - 1.0)
    for k in range(4):                                                          # the edge filter's four flats
        a = math.radians(45 + 90 * k)
        filt -= Pos(2.6 * math.cos(a), 2.6 * math.sin(a), up((fin + top) / 2)) * Rot(0, 0, 45 + 90 * k) * Box(1.6, 8.0, top - fin)
    parts["injector edge filter"] = filt
    for name, shape in parts.items():
        _valid(shape, name)
    parts["injector washer"] = cyl_z(wo, INJ_SEAT + TOUCH, s1) - cyl_z(wi, INJ_SEAT - 1, s1 + 1)
    cw, ct, cs, cl = CLAMP
    z0 = up(E.INJECTOR_FLAT[0]) + TOUCH                                          # the fork presses on the bottom ends of the flats
    plate = make_hull((Circle(cw / 2) + Pos(0, -cs) * Circle(9.5) + Pos(0, -PIN_AT) * Circle(6.5)).edges())     # forged: a round eye at the fork, a boss at the stud, a round heel
    slot = E.INJECTOR_FLAT[2] + 0.4
    plate -= (Circle(r + 0.25) & Rectangle(slot, 40)) + Pos(0, 10) * Rectangle(slot, 20)   # the fork is open away from the stud; its prongs lie on the flats
    plate &= Pos(0, -cl / 2 + 2.0) * Rectangle(cw + 2, cl + 4.0)                # its two prongs end just past the injector's middle
    clamp = extrude(Pos(0, 0, z0) * plate, amount=ct - 3 * TOUCH, dir=(0, 0, 1))
    try:
        clamp = fillet(clamp.edges().group_by(Axis.Z)[-1], 1.0)
    except Exception:           # noqa: BLE001
        print("   (the round on the injector clamp was left off)")
    clamp += Pos(0, -PIN_AT, 0) * cyl_z(9.0, INJ_FACE + TOUCH, z0 + 0.5)                 # heel that stands on the head
    pd, p_in, p_up = ROLL_PIN
    clamp -= [Pos(0, -cs, 0) * cyl_z(CLAMP_STUD.clearance("medium"), INJ_FACE - 1, z0 + ct + 1),
              Pos(0, -PIN_AT, 0) * cyl_z(pd + 0.3, INJ_FACE - 1, INJ_FACE + p_up + 0.5)]            # the roll pin in the head comes up into the heel
    _valid(clamp, "injector clamp")
    parts["injector clamp"] = clamp
    parts["injector roll pin"] = Pos(0, -PIN_AT, 0) * cyl_z(pd, INJ_FACE - p_in, INJ_FACE + p_up)
    parts["injector clamp stud"] = Pos(0, -cs, 0) * cyl_z(CLAMP_STUD.d, INJ_FACE - 12, z0 + ct + CLAMP_STUD.nut_m + 3)
    parts["injector clamp nut"] = Pos(0, -cs, z0 + ct) * fasteners.hex_nut(CLAMP_STUD.name)
    return parts


def glow_plug():
    """Glow plug along Z, the head face at Z = 0 where its tube comes out (the tip is below)."""
    total, to_seat, hexsize = E.GLOW_PLUG["length"], E.GLOW_PLUG["seat to tip"], E.GLOW_PLUG["hex"]
    seat = to_seat - GLOW_STANDOUT
    top = total - GLOW_STANDOUT
    body = cyl_z(GLOW_TUBE, -GLOW_STANDOUT + 0.6, seat + 1) + Pos(0, 0, -GLOW_STANDOUT + 0.3) * Cone(1.6, GLOW_TUBE / 2, 0.6)
    body += Pos(0, 0, seat + 1.0) * Cone(GLOW_TUBE / 2, GLOW_BODY / 2, 2.0) + cyl_z(GLOW_BODY, seat + 2, GLOW_HEX_AT + 1)
    body += cyl_z(10.0, seat + 2, seat + 17)                                   # the M10 x 1 thread, drawn plain
    nut = fasteners.hex_nut("M6")                                              # a 10 mm hexagon, as on the plug
    if abs(hardware.metric("M6").hex_af - hexsize) > 0.01:
        raise RuntimeError("the glow plug's hexagon is no longer the M6 nut's size")
    body += Pos(0, 0, GLOW_HEX_AT) * nut + cyl_z(GLOW_BODY - 1.5, GLOW_HEX_AT - 1, top - 9) + cyl_z(4.0, top - 10, top)
    _valid(body, "glow plug")
    return body


def glow_plug_wiring():
    """The cable that links the four glow plugs, and each terminal's nut and two washers: {name: shape}.
    Each plug's terminal pin carries, from its shoulder outward: the cable's ring terminal, a plain
    washer, a shakeproof washer (drawn plain) and the nut. The cable itself runs along the engine
    a little above the row of terminals."""
    parts = {}
    cd, off, tail = CABLE
    eo, ei, et = EYELET
    s0 = E.GLOW_PLUG["length"] - GLOW_STANDOUT - 9.0 + TOUCH          # the shoulder under the terminal pin, up the plug from the head face
    washer, nut = fasteners.plain_washer(GLOW_NUT), fasteners.hex_nut(GLOW_NUT)
    wt = washer.bounding_box().max.Z
    ring = cyl_z(eo, 0, et) - cyl_z(ei, -1, et + 1) + box(ei / 2 + 0.4, off + 0.8, -2.5, 2.5, 0, et)
    cable, ends = None, []
    for i in range(4):
        tip, g = glow_line(i)
        out = Vector(0, 0, 1)
        u = (out - g * g.dot(out)).normalized()                       # square to the plug, pointing up (outward and down would run into the head bolt lugs)
        frame = Plane(origin=t3(tip + g * s0), x_dir=t3(u), z_dir=t3(g)).location
        piece = frame * ring
        cable = piece if cable is None else cable + piece
        ends.append(tip + g * (s0 + et / 2) + u * off)
        s1 = s0 + et + TOUCH
        up = Plane(origin=t3(tip), z_dir=t3(g)).location
        parts[f"glow plug washer {i + 1}"] = up * Pos(0, 0, s1) * washer
        parts[f"glow plug lock washer {i + 1}"] = up * Pos(0, 0, s1 + wt + TOUCH) * washer
        parts[f"glow plug nut {i + 1}"] = up * Pos(0, 0, s1 + 2 * (wt + TOUCH)) * nut
    ym, zm = sum(e.Y for e in ends) / 4, sum(e.Z for e in ends) / 4       # the terminals are within a millimetre of one line along the engine
    if max(math.hypot(e.Y - ym, e.Z - zm) for e in ends) > cd / 2 - 0.5:
        raise RuntimeError("the four glow plug terminals are no longer near one line along the engine")
    xs = [e.X for e in ends]
    cable += cyl_x(cd, min(xs) - 4.0, max(xs) + tail, ym, zm)
    _valid(cable, "glow plug cable")
    parts["glow plug cable"] = cable
    return parts


MESH = {"cylinder head": (0.04, 0.2), "rocker cover": (0.03, 0.2), "engine top cover": (0.05, 0.2), "oil filler cap": (0.02, 0.2),     # mesh fineness, by the beginning of a part's name: (tolerance in mm, angle in radians)
        "injector upper spring": (0.01, 0.25), "injector lower spring": (0.01, 0.25)}                 # v7: the springs were 115,000 to 164,000 triangles each


def mesh_of(name):
    return next((v for k, v in MESH.items() if name.startswith(k)), (0.01, 0.1))


COVER_BOLTS_AT = (0, 2, 4)      # the three cover bolts are over these pedestals


def logo_strokes():
    """The cast "TDi" as flat outlines in its own frame: u along the reading direction, v up the
    letters, the origin at the bottom left. As the casting has it: the T's bar is as thin as a rib
    and runs on over the D; the D is a rounded block with a small counter under that bar and a
    notch at its foot beside the T; the i has a square dot. Returns (list of sketches, length)."""
    _, h, bar = LOGO
    under = h - bar

    def block(u0, u1, v0, v1, r=1.0):
        return Pos((u0 + u1) / 2, (v0 + v1) / 2) * RectangleRounded(u1 - u0, v1 - v0, r)

    d0, d1 = 23.1, 68.0                                                         # the D's front and rear
    tee = block(0, d1, under, h) + block(8.6, 21.9, 0, under + 1.0)
    dee = Pos((d0 + d1) / 2, (under + 1.0) / 2) * Rectangle(d1 - d0, under + 1.0)
    dee = fillet_where(dee, lambda v: v.X > d1 - 0.1 and v.Y < 0.1, 7.0, 1)   # the round of the D, at its foot
    dee -= Pos(d0 + 4.0, 2.0) * Rectangle(8.4, 6.0)                              # the notch beside the T
    counter = Pos((38.2 + 57.6) / 2, (5.7 + under) / 2) * RectangleRounded(57.6 - 38.2, under - 5.7, 3.0)
    letters = tee + dee - counter
    eye = [block(72.7, 87.0, 0, 17.0), block(75.0, 89.0, 22.7, h)]
    return [letters] + eye, 89.0


def oil_can():
    """The oil can cast on the filler cap, as a flat outline 24 units long, its middle at the origin."""
    can = Polygon((-7, -5), (7, -5), (8, 1), (2, 3), (-6, 3), align=None)                 # the body
    can += Polygon((7, -1), (13, 4), (12, 5.2), (6.5, 1.5), align=None)                   # the spout
    can += Pos(-8.5, -0.5) * (RectangleRounded(6.0, 6.5, 1.5) - RectangleRounded(3.2, 3.7, 0.8))   # the handle
    can += Pos(13.2, 0.6) * Ellipse(0.9, 1.5)                                              # the drop
    return can


def shoulder_cutter(ztop, y_wall):
    """v10: f(grow) -> a prism along the whole cover that takes the manifold side's top corner off down to the
    sloping band (SHOULDER), grown by `grow` toward the inside (the hollow keeps the wall's thickness under it)."""
    ys, (ya, za), (yb, zb), r_in, r_out = SHOULDER
    k = (zb - za) / (yb - ya)
    z_at = lambda y: ztop + za + k * (y - ya)
    yw = y_wall + 0.4                                                           # the band runs out just beyond the wall
    pts = [(ys, ztop + 25), (ys, z_at(ys)), (yw, z_at(yw)), (yw, ztop - 30), (yw + 30, ztop - 30), (yw + 30, ztop + 25)]
    x0, x1 = RAIL_X[0] - 8, RAIL_X[1] + 8

    def make(grow):
        face = Face(Wire.make_polygon([Vector(0, y, z) for y, z in pts], close=True))
        inner = face.vertices().sort_by_distance(Vector(0, ys, z_at(ys)))[0]
        face = fillet([inner], r_in)
        outer = face.vertices().sort_by_distance(Vector(0, yw, z_at(yw)))[0]
        face = fillet([outer], r_out)
        if grow:
            face = offset(face, grow, kind=Kind.ARC)
        return Pos(x0, 0, 0) * extrude(face, amount=x1 - x0, dir=(1, 0, 0))
    return make


def rocker_cover():
    """Rocker cover standing on its gasket: a rounded shell with a joint flange, nine ribs along the
    top that run into a round land under each of the three fixings, the cast "TDi" in its plain
    panel, the oil filler neck, and on the cam side the breather pipe and the port and bolt boss
    for the cyclone breather. Returns (cover, gasket)."""
    h0, top = RAIL_H + JOINT_T, RAIL_H + JOINT_T + COVER_H
    fl, ft = COVER_FLANGE
    rail = rail_outline()
    walls = offset(rail, -fl, kind=Kind.ARC)
    body = fillet(slab(walls, h0, top).edges().group_by(Axis.Z)[-1], COVER_FILLET)
    body += slab(rail, h0, h0 + ft)
    _valid(body, "rocker cover shell")
    shoulder = shoulder_cutter(zh(top), RAIL[0] - fl)
    body = cut(body, [shoulder(0.0)], "rocker cover shoulder, manifold side")
    try:                                                                        # round the top's edge above the drop
        edge = body.edges().filter_by(Axis.X).filter_by(lambda e: abs(e.center().Y - SHOULDER[0]) < 0.3 and abs(e.center().Z - zh(top)) < 0.3)
        rounded = fillet(edge, 1.5)
        if rounded.is_valid and len(rounded.solids()) == 1:
            body = rounded
    except Exception:           # noqa: BLE001  (a finish)
        print("   (the 1.5 mm round along the top's edge was left off)")

    fx, fy, fd, fbore, fh = FILLER
    bolts = [(E.PEDESTAL_X[k], E.ROCKER_SHAFT_Y) for k in COVER_BOLTS_AT]
    pitch, rw, rh, draft, mid = RIB
    pad_d, pad_h = BOLT_PAD
    sink = 0.6                                                                  # how far the ribs and letters go into the top, so they join it

    def raised(face, taper=draft):
        """A rib or a letter: the outline pushed up from just under the top, its sides drafted."""
        try:
            out = extrude(Pos(0, 0, zh(top - sink)) * face, amount=rh + sink, dir=(0, 0, 1), taper=taper)
            if out.is_valid and out.volume > 0:
                return out
        except Exception:       # noqa: BLE001  (the draft is a finish)
            pass
        return extrude(Pos(0, 0, zh(top - sink)) * face, amount=rh + sink, dir=(0, 0, 1))

    rib_y = [mid + (k - 4) * pitch for k in range(9)]
    # the lettering reads from the front to the rear, tops toward the cam side; the T's bar lies on the sixth rib's line
    lx, lh, bar = LOGO
    strokes, length = logo_strokes()
    base_y = rib_y[5] - bar / 2 + lh                                            # the foot of the letters, toward the manifold side
    place = Pos(lx, base_y) * Rot(0, 0, 180)
    px0, px1 = lx - length - LOGO_GAP[1], lx + LOGO_GAP[0]
    py0, py1 = rib_y[5] - rw / 2 - 0.6, rib_y[8] - rw / 2 - 0.4                 # from beside the fifth rib to beside the ninth
    if base_y > py1 - 2.0:
        raise RuntimeError("the lettering no longer fits between the fifth and the ninth rib")
    panel = Pos((px0 + px1) / 2, (py0 + py1) / 2) * Rectangle(px1 - px0, py1 - py0)

    flat = offset(walls, -(COVER_FILLET + 0.5), kind=Kind.ARC)                  # the flat of the top
    field = flat - panel - Pos(fx, fy) * Circle(fd / 2 + 4.0)
    bars = Sketch() + [Pos((RAIL_X[0] + RAIL_X[1]) / 2, y) * Rectangle(RAIL_X[1] - RAIL_X[0], rw) for y in rib_y]
    ribs = []
    for face in (bars & field).faces():
        if face.area < 30.0:
            continue
        for r in (1.0, 0.5):
            try:
                rounded = fillet(face.vertices(), r)
                if len(rounded.faces()) == 1 and rounded.area > 0.8 * face.area:
                    face = rounded.faces()[0]
                    break
            except Exception:   # noqa: BLE001  (a stub too short for the round keeps its square ends)
                pass
        ribs.append(raised(face))
    print(f"   {len(ribs)} lengths of rib on the rocker cover, in nine rows")
    letters = [raised(place * s, 12.0) for s in strokes]
    lands = [slab((Pos(x, y) * Circle(pad_d / 2)) & offset(walls, -1.0, kind=Kind.ARC), top - COVER_FILLET - 1, top + pad_h) for x, y in bolts]
    before = body.volume
    body = body + ribs + letters + lands
    body += cyl_z(fd, zh(top - 16.0), zh(top + fh), fx, fy) + Pos(fx, fy, zh(top - 0.5)) * Cone(fd / 2 + 3.5, fd / 2, 4.0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    print(f"   add {'ribs, letters, lands, neck':28s} +{(body.volume - before) / 1000:8.1f} cm3")
    _valid(body, "ribs, letters, lands, neck")

    bx, by, bd, bbore, bl, lean, below = BREATHER
    lobe = (E.CYL_X[0] + E.CYL_X[1]) / 2
    axis = Vector(0, -math.sin(math.radians(lean)), math.cos(math.radians(lean)))
    start = Vector(lobe + bx, by, zh(top - below))
    pipe = Plane(origin=t3(start), x_dir=(1, 0, 0), z_dir=t3(axis)).location
    body = join(body, pipe * (cyl_z(bd, -10, bl) + cyl_z(bd + 1.8, bl - 7.0, bl - 4.0)), "breather pipe")
    end = start + axis * bl
    print(f"   breather pipe: end centre X {end.X:.1f}, Y {end.Y:.1f}, Z {end.Z:.1f}; axis (0, {axis.Y:.3f}, {axis.Z:.3f}); outside diameter {bd:.0f}, bore {bbore:.0f}")
    kx, kh, kd, kout, kdeep = COVER_BOSS
    wall_y = RAIL[1] + fl
    boss = cyl_y(kd, wall_y - kout, wall_y + 9.0, kx, zh(h0 + kh))               # long enough to meet the wall where the lobe's corner rounds away from it
    body = join(body, fillet(boss.edges().group_by(Axis.Y)[0], 2.0), "bolt boss on the centre lobe")
    print(f"   bolt boss on the centre lobe: face centre X {kx:.1f}, Y {wall_y - kout:.1f}, Z {zh(h0 + kh):.1f}; diameter {kd:.0f}; tapped M6, {kdeep:.0f} deep along +Y")
    qx, qh, qd, qout, qbore = CYCLONE_PORT
    port = cyl_y(qd, wall_y - qout, wall_y + 2.0, qx, zh(h0 + qh))
    body = join(body, fillet(port.edges().group_by(Axis.Y)[0], 1.0), "cyclone port on the centre lobe")
    print(f"   cyclone port on the centre lobe: face centre X {qx:.1f}, Y {wall_y - qout:.1f}, Z {zh(h0 + qh):.1f}; boss diameter {qd:.0f}; bore {qbore:.1f} through the wall")

    hollow = slab(offset(walls, -COVER_WALL, kind=Kind.ARC), h0 - 1, top - COVER_TOP) - shoulder(COVER_WALL)
    body = cut(body, [hollow, cyl_z(fbore, zh(top - COVER_TOP - 1), zh(top + fh + 1), fx, fy), pipe * cyl_z(bbore, -30, bl + 1),
                      cyl_y(hardware.metric("M6").d + THREAD_DRAW, wall_y - kout - 1, wall_y - kout + kdeep, kx, zh(h0 + kh)),
                      cyl_y(qbore, wall_y - qout - 1, wall_y + COVER_WALL + 2.0, qx, zh(h0 + qh))]
               + [cyl_z(COVER_BOLT.clearance("medium"), zh(top - COVER_TOP - 1), zh(top + pad_h + 1), x, y) for x, y in bolts], "inside of the rocker cover")
    band = slab(rail - cavity_outline(), RAIL_H + TOUCH, h0 - TOUCH)
    _valid(band, "rocker cover gasket")
    return body, band


def filler_cap(z):
    """Oil filler cap on the neck's top at height z: eight lobes with wide hollows between them, a
    flat top with a shallow dished centre and the oil can cast in it, a skirt round the neck and a
    plug in its bore."""
    fx, fy, fd, fbore, fh = FILLER
    d, n, dip, rc, h = CAP
    rim = Circle(d / 2) - [Rot(0, 0, 360.0 / n * (k + 0.5)) * Pos(d / 2 + rc - dip, 0) * Circle(rc) for k in range(n)]
    rim = offset(offset(rim, -5.0, kind=Kind.ARC), 5.0, kind=Kind.ARC)          # round the lobes' tips
    if len(rim.faces()) != 1:
        raise RuntimeError("the filler cap's outline came apart")
    grip = round_top(extrude(Pos(fx, fy, z + TOUCH) * rim, amount=h, dir=(0, 0, 1)), 3.0)
    dish = d - 2 * dip - 20.0
    grip -= cyl_z(dish, z + TOUCH + h - 1.5, z + h + 1, fx, fy)                                      # the dished centre
    grip += extrude(Pos(fx, fy, z + h - 1.6) * Rot(0, 0, 150) * scale(oil_can(), by=1.4), amount=0.9, dir=(0, 0, 1))
    cap = grip + (cyl_z(d - 2 * dip - 6.0, z - 3.5, z + TOUCH + 1, fx, fy) - cyl_z(fd + 1.0, z - 4.5, z + TOUCH, fx, fy))
    cap += cyl_z(fbore - 1.0, z - 9.0, z + TOUCH + 1, fx, fy)
    _valid(cap, "oil filler cap")
    return cap


def cover_washer():
    """Dished sealing washer of a cover screw, its underside at Z = 0."""
    d, t_ = WASHER_COVER
    hole = COVER_BOLT.clearance("close")
    prof = Polygon((hole / 2, 0), (d / 2, 0), (d / 2, t_ * 0.45), (d / 2 - 3.0, t_), (hole / 2, t_), align=None)
    return revolve(Plane.XZ * prof, Axis.Z)


def lifting_bracket():
    """Front lifting bracket ETC8031 in place, and its two bolts: {name: shape}. A flat plate on the
    head's front face that bends back over the corner of the head; the lifting hole is in its round end."""
    y, w, t_ = LIFT["y"], LIFT["w"], LIFT["t"]
    a = math.radians(LIFT["lean"])
    px = X1 + TOUCH + t_ / 2
    zb = zh(LIFT["bend"])
    d = Vector(-math.cos(a), 0, math.sin(a))                                   # up the bent part, toward the rear
    n = Vector(math.sin(a), 0, math.cos(a))                                    # square to it
    hole_c = Vector(px, y, zb) + d * LIFT["to hole"]
    tip = hole_c + d * (w / 2)
    path = FilletPolyline((px, y, zh(LIFT["foot"])), (px, y, zb), t3(tip), radius=LIFT["bend r"])
    plate = sweep(Plane(origin=(px, y, zh(LIFT["foot"])), x_dir=(0, 1, 0), z_dir=(0, 0, 1)) * Rectangle(w, t_), path=path)
    frame = Plane(origin=t3(hole_c), x_dir=t3(d), z_dir=t3(n)).location
    corners = Pos(w / 4 + 1, 0, 0) * Box(w / 2 + 2, w + 2, 4 * t_) - Cylinder(w / 2, 4 * t_)
    plate -= frame * corners
    hw, hl = LIFT["hole"]
    plate -= frame * extrude(SlotCenterToCenter(hl - hw, hw), amount=2 * t_, both=True)        # v8: the eye is an oval slot along the plate
    plate -= [cyl_x(hardware.metric("M8").clearance("medium"), px - t_, px + t_, y, zh(h)) for h in LIFT["bolts"]]
    plate = fillet(plate.edges().filter_by(Axis.X).group_by(Axis.Z)[0], 6.0)   # the foot's two bottom corners
    _valid(plate, "front lifting bracket")
    parts = {"front lifting bracket": plate}
    bolt = Rot(0, 90, 0) * fasteners.hex_flange_bolt("M8", 20, threaded=False)
    for k, h in enumerate(LIFT["bolts"], 1):
        parts[f"front lifting bracket bolt {k}"] = Pos(px + t_ / 2 + TOUCH, y, zh(h)) * bolt
    return parts


def rear_lifting_bracket():
    """Rear lifting bracket ETC8036 in place, and its two bolts: {name: shape} (v8). A plate whose foot stands on the
    head's rear face; above the bend it leans back, and the tongue runs out to the eye beside the rocker cover's rear
    cam-side corner. Drawn as a plate swept along its bend line, cut to the tongue's outline seen from the rear."""
    R = REAR_LIFT
    t_ = R["t"]
    a = math.radians(R["lean"])
    px = X0 - TOUCH - t_ / 2                                               # middle of the foot's thickness
    zf, zb = zh(R["foot"]), zh(R["bend"])
    ey, ez = R["eye"]
    d = Vector(-math.cos(a), 0, math.sin(a))                               # up the leaning part, toward the rear
    n = Vector(-math.sin(a), 0, -math.cos(a))                              # square to it, the rear face's side
    s_eye = (ez - zb) / d.Z                                                # along the leaning part to the eye's middle
    eye = Vector(px, ey, zb) + d * s_eye
    top = eye + d * (R["end"] + R["eye w"] / 2 + 2)
    path = FilletPolyline((px, 0, zf), (px, 0, zb), (top.X, 0, top.Z), radius=R["bend r"])
    span = (min(ey - R["eye w"] / 2, R["foot y"] - R["foot w"] / 2) - 2, max(ey + R["eye w"] / 2, R["foot y"] + R["foot w"] / 2) + 2)
    slab_ = sweep(Plane(origin=((px, (span[0] + span[1]) / 2, zf)), x_dir=(0, 1, 0), z_dir=(0, 0, 1)) * Rectangle(span[1] - span[0], t_),
                  path=Pos(0, (span[0] + span[1]) / 2, 0) * path)
    # the tongue's outline seen from the rear (Y across, Z up): the foot, the round eye end, and the hull between them
    end_z = ez + (R["end"]) * d.Z
    foot = Rectangle(R["foot w"], zb - zf, align=(Align.CENTER, Align.MIN))
    outline = Pos(R["foot y"], zf) * foot
    outline = make_hull((outline + Pos(ey, end_z) * Circle(R["eye w"] / 2)).edges())
    outline = fillet(outline.vertices().group_by(Axis.Y)[0], 6.0)     # the foot's two bottom corners
    prism = extrude(Plane(origin=(px - 40, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0)) * outline, amount=80)     # local x = Y, local y = Z
    plate = slab_ & prism
    hw, hl = R["hole"]
    frame = Plane(origin=t3(eye), x_dir=t3(d), z_dir=t3(n)).location
    plate -= frame * extrude(SlotCenterToCenter(hl - hw, hw), amount=2 * t_, both=True)
    plate -= [cyl_x(hardware.metric("M8").clearance("medium"), px - t_, px + t_, R["foot y"], zh(h)) for h in R["bolts"]]
    _valid(plate, "rear lifting bracket")
    parts = {"rear lifting bracket": plate}
    bolt = Rot(0, -90, 0) * fasteners.hex_flange_bolt("M8", 25, threaded=False)          # head to the rear, shank forward into the head
    for k, h in enumerate(R["bolts"], 1):
        parts[f"rear lifting bracket bolt {k}"] = Pos(px - t_ / 2 - TOUCH, R["foot y"], zh(h)) * bolt
    return parts


# ----------------------------------------------------------------------------- engine top cover (v9)
# ERR4632, the black plastic cover over the rocker cover and the inlet manifold (on the owner's engine; not on
# every 300Tdi). Shaped from his photos 7 and 11 and the two photos of the bare part on the Rovers North listing
# PLX339 (it replaces ERR4632); sized from the parts it must clear. Heights are absolute Z.
TOP_COVER_X = -246.0                        # [P] its rear end (outer face)
TOP_COVER_Y = (-97.0, 20.0, 85.0, 228.0)    # [P] pump-side edge; TDi panel | recessed band; band | manifold panel; manifold-side skirt (outer faces)
TOP_COVER_TOPS = (704.0, 698.0, 701.0)      # [P+E] tops of the TDi panel, the band and the manifold panel (the band lies lowest in photo 7)
TOP_COVER_FRONTS = (234.0, 214.0, 200.0)    # [P] their front ends (photo 11: the manifold panel stops behind the filler cap's collar)
TOP_COVER_BOTTOMS = (686.0, 686.0, 668.0)   # [E] bottom edges of their skirts: the manifold panel's hangs over the inlet manifold's top
TOP_COVER_INBOARD_CUT = 115.0               # [E] inboard of this the cover stops at the higher bottom edge (the heater rail runs under it)
TOP_COVER_FRONT_SKIRT = 682.0               # [E] the manifold panel's front skirt stops here, over the inlet manifold's spigot
TOP_COVER_NOSE = (25.0, 690.5)              # [E] over its front this far, inboard of the heater rail, the cover's edges stop here: the rocker cover's
                                            #   front screw land and the filler neck's foot are just below
TOP_COVER_WALL = 3.0                        # [E] plastic wall
TOP_COVER_ROUND = (8.0, 12.0)               # [P] rounds: along the top edges, at the corners in plan
TOP_COVER_NOTCH = (36.0, -56.0, 6.0)        # v10: in to -56 (v9: -72), the pipes rise further inboard        # [P] the four notches the injector pipes come up through (photo 11, the bare part's underside): width, how far in, corner round
TOP_COVER_COLLAR = (89.0, 105.0, 3.5, 2.0)  # [P] the filler hole, and the collar round it: outside diameter, height above the panel, lip below the panel's
                                            #   underside (short: the front cover screw's head and the rocker cover's ribs are just below)
TOP_COVER_RIB = (8.5, 3.0, 1.8)             # [P] ribs along the panels: pitch, width, height
TOP_COVER_TDI = (-80.0, -40.0, 34.0)        # [P] the raised "Tdi" (plain bold letters, not the rocker cover's logo): middle X, middle Y, letter height
TOP_COVER_FRAME = (7.0, 6.0, 2.2)           # [P] the raised frame round each block of lettering: margin along, margin across, width
TOP_COVER_WORDS = (-70.0, 150.0, 11.0, 5.0, 200.0)   # [P] "TURBOCHARGED / DIRECT INJECTION": middle X, middle Y, letter height, gap between the lines, length of the longer line
TOP_COVER_BADGE = (-20.0, 52.0, 76.0, 40.0, 2.0, 1.0)   # [P] green Land Rover oval on the band: X, Y, length, width, thickness, depth of its seat in the band
TOP_COVER_SOCKET = (27.0, 33.0, 698.2)      # [E] round socket under the cover over each rocker cover screw: inside, outside, bottom; how the cover is held is reasoned (no photo shows it)


def _zbox(x0, x1, y0, y1, z0, z1, r_plan=0.0, r_top=0.0):
    """A box with absolute corners, its corners in plan rounded and its top edges rounded."""
    sk = Pos((x0 + x1) / 2, (y0 + y1) / 2) * (RectangleRounded(x1 - x0, y1 - y0, r_plan) if r_plan > 0 else Rectangle(x1 - x0, y1 - y0))
    b = extrude(Pos(0, 0, z0) * sk, amount=z1 - z0)
    if r_top > 0:
        try:
            b2 = fillet(b.edges().group_by(Axis.Z)[-1], r_top)
            if b2.is_valid:
                b = b2
        except Exception:       # noqa: BLE001  (a panel too narrow for the round keeps square edges)
            pass
    return b


def top_cover():
    """The engine top cover as three panels side by side: the ribbed "TDi" panel over the rocker cover, a
    recessed plain band with the badge, and the ribbed "TURBOCHARGED DIRECT INJECTION" panel over the inlet
    manifold. Each panel reaches a top round's width into its neighbour, so the steps between them are rounded.
    Returns {name: shape}."""
    w = TOP_COVER_WALL
    rt, rp = TOP_COVER_ROUND
    y0, ya, yb, y1 = TOP_COVER_Y
    xr = TOP_COVER_X
    spans = [(y0, ya + rt), (ya - rt, yb + rt), (yb - rt, y1)]
    outer, inner = [], []
    for (p0, p1), top, front, bot in zip(spans, TOP_COVER_TOPS, TOP_COVER_FRONTS, TOP_COVER_BOTTOMS):
        outer.append(_zbox(xr, front, p0, p1, bot, top, rp, rt))
        inner.append(_zbox(xr + w, front - w, p0 + w, p1 - w, bot - 1.0, top - w, rp - w, rt - w))
    body = outer[0] + outer[1] + outer[2]
    body -= inner[0] + inner[1] + inner[2]
    _valid(body, "top cover shell")
    # the skirts stop higher inboard (heater rail) and at the manifold panel's front (inlet spigot)
    body -= _zbox(xr - 5, 300, y0 - 5, TOP_COVER_INBOARD_CUT, 600, TOP_COVER_BOTTOMS[0] - 0.01)
    body -= _zbox(TOP_COVER_FRONTS[2] - 15, 300, y0 - 5, y1 + 5, 600, TOP_COVER_FRONT_SKIRT)
    body -= _zbox(TOP_COVER_FRONTS[0] - TOP_COVER_NOSE[0], 300, y0 - 5, TOP_COVER_INBOARD_CUT, 600, TOP_COVER_NOSE[1])
    _valid(body, "top cover skirts")

    # ribs along the two outer panels, broken round the lettering and the filler collar
    pitch, rw, rh = TOP_COVER_RIB
    fx, fy = FILLER[0], FILLER[1]
    hole, collar, ch, clip = TOP_COVER_COLLAR
    tx, ty, th = TOP_COVER_TDI
    wx, wy, wh, wgap, wlen = TOP_COVER_WORDS
    fm_a, fm_c, fw = TOP_COVER_FRAME

    def _word(text, height, length=None):
        """Bold capitals scaled to a letter height (and a length, if given), centred on the origin, reading
        from the front to the rear with their tops toward the pump side (photo 11)."""
        tx_ = Text(text, font_size=height * 1.35, font_style=FontStyle.BOLD)
        bb_ = tx_.bounding_box()
        tx_ = scale(tx_, by=((length / bb_.size.X) if length else height / bb_.size.Y, height / bb_.size.Y, 1))
        bb_ = tx_.bounding_box()
        return Rot(0, 0, 180) * (Pos(-(bb_.min.X + bb_.max.X) / 2, -(bb_.min.Y + bb_.max.Y) / 2) * tx_), bb_.size.X

    tdi_sk, tdi_len = _word("Tdi", th)
    frames = [(tx, ty, tdi_len + 2 * fm_a, th + 2 * fm_c, TOP_COVER_TOPS[0]),
              (wx, wy, wlen + 2 * fm_a, 2 * wh + wgap + 2 * fm_c, TOP_COVER_TOPS[2])]
    keep_out = [Pos(fx, fy) * Circle(collar / 2 + 4.0)] + [Pos(cx_, cy_) * Rectangle(l_ + 2.0, w_ + 2.0) for cx_, cy_, l_, w_, _z in frames]
    ribs = []
    for (r0, r1), top, front in (((y0 + rt + 3.0, ya - 2.0), TOP_COVER_TOPS[0], TOP_COVER_FRONTS[0]),
                                 ((yb + 3.0, y1 - rt - 3.0), TOP_COVER_TOPS[2], TOP_COVER_FRONTS[2])):
        n = int((r1 - r0) // pitch) + 1
        field = Pos((xr + front) / 2, (r0 + r1) / 2) * Rectangle(front - xr - 2 * (rt + 6.0), r1 - r0 + rw)
        for k in keep_out:
            field -= k
        bars = Sketch() + [Pos((xr + front) / 2, r0 + i * pitch) * Rectangle(front - xr, rw) for i in range(n)]
        for face in (bars & field).faces():
            if face.area < 25.0:
                continue
            ribs.append(extrude(Pos(0, 0, top - 0.4) * face, amount=rh + 0.4))
    print(f"   {len(ribs)} lengths of rib on the engine top cover")
    # the raised lettering, each block in a raised frame on a plain patch (photo 11): both read from the front to
    # the rear, their tops toward the pump side, so "TURBOCHARGED" is the line nearer the pump side
    letters = [extrude(Pos(tx, ty, TOP_COVER_TOPS[0] - 0.4) * tdi_sk, amount=rh + 0.6)]
    for word, dy in (("TURBOCHARGED", -(wh + wgap) / 2), ("DIRECT INJECTION", (wh + wgap) / 2)):
        sk, _l = _word(word, wh, wlen)
        letters.append(extrude(Pos(wx, wy + dy, TOP_COVER_TOPS[2] - 0.4) * sk, amount=rh + 0.6))
    lines = [extrude(Pos(cx_, cy_, z_ - 0.4) * (Rectangle(l_, w_) - Rectangle(l_ - 2 * fw, w_ - 2 * fw)), amount=rh + 0.4)
             for cx_, cy_, l_, w_, z_ in frames]
    # the filler collar and the sockets over the rocker cover's screws
    c0 = TOP_COVER_TOPS[0] - w - clip
    collar_ring = Pos(fx, fy, c0) * Cylinder(collar / 2, TOP_COVER_TOPS[0] + ch - c0, align=(Align.CENTER, Align.CENTER, Align.MIN))
    sin, sout, sbot = TOP_COVER_SOCKET
    sockets = [Pos(E.PEDESTAL_X[k], E.ROCKER_SHAFT_Y, sbot) * Cylinder(sout / 2, TOP_COVER_TOPS[0] - w + 0.5 - sbot, align=(Align.CENTER, Align.CENTER, Align.MIN))
               for k in COVER_BOLTS_AT]
    body = body + ribs + letters + lines + [collar_ring] + sockets
    _valid(body, "top cover ribs, lettering, collar, sockets")
    holes = [Pos(fx, fy, 600) * Cylinder(hole / 2, 200, align=(Align.CENTER, Align.CENTER, Align.MIN))]
    holes += [Pos(E.PEDESTAL_X[k], E.ROCKER_SHAFT_Y, sbot - 1) * Cylinder(sin / 2, TOP_COVER_TOPS[0] - w - sbot + 1, align=(Align.CENTER, Align.CENTER, Align.MIN))
              for k in COVER_BOLTS_AT]
    bx, by_, bl, bw, bt, bseat = TOP_COVER_BADGE
    holes.append(Pos(bx, by_, TOP_COVER_TOPS[1] - bseat) * extrude(Ellipse(bl / 2 + 0.5, bw / 2 + 0.5), amount=bseat + 1.0))   # the badge's seat
    nw, nin, nr = TOP_COVER_NOTCH
    for cx in E.CYL_X:
        holes.append(extrude(Pos(0, 0, 600) * (Pos(cx, (y0 - 20.0 + nin) / 2) * RectangleRounded(nw, nin - (y0 - 20.0), nr)), amount=200))
    body = cut(body, holes, "filler hole, socket bores, injector pipe notches")

    # the badge: a green oval with its rim and LAND ROVER raised in cream
    z0 = TOP_COVER_TOPS[1] - bseat + 0.05                                      # the badge stands in its seat
    oval = Pos(bx, by_, z0) * extrude(Ellipse(bl / 2, bw / 2), amount=bt)
    rim = Ellipse(bl / 2, bw / 2) - Ellipse(bl / 2 - 1.6, bw / 2 - 1.6)
    words = Pos(0, -bw * 0.13) * Rot(0, 0, 180) * Text("LAND", font_size=bw * 0.28, font_style=FontStyle.BOLD) \
        + Pos(0, bw * 0.17) * Rot(0, 0, 180) * Text("ROVER", font_size=bw * 0.28, font_style=FontStyle.BOLD)
    script = Pos(bx, by_, z0 + 0.1) * extrude(rim + words, amount=bt + 0.5)      # the letters reach down through the oval
    script += Pos(bx, by_, z0) * extrude(Ellipse(bl / 2 - 0.8, bw / 2 - 0.8), amount=0.2)     # to a thin plate under it, so the lettering is one piece
    gap = Pos(bx, by_, z0 + 0.2) * extrude(offset(rim + words, 0.15), amount=bt)                 # the oval stands 0.15 clear of them all round
    green = sorted((oval - gap - Pos(bx, by_, z0 - 0.1) * extrude(Ellipse(bl / 2, bw / 2), amount=0.3)).solids(), key=lambda s_: -s_.volume)
    for island in green[1:]:                                                    # the oval left inside the letters' counters goes with the lettering,
        script += Pos(0, 0, -0.15) * island                                     # down onto its plate
    return {"engine top cover": body, "engine top cover badge": green[0], "engine top cover badge lettering": script}


# ----------------------------------------------------------------------------- assembly
def main(folder):
    parts = {}
    print("cylinder head:")
    parts["cylinder head"] = cylinder_head()
    parts["head gasket"] = gasket()
    n = 0
    for x, y, thread, length in E.HEAD_BOLTS:
        n += 1
        parts[f"head bolt {n}"] = Pos(x, y, zh(E.head_bolt_seat(y))) * fasteners.hex_flange_bolt(thread, length, threaded=False)
    for i, (vx, kind) in enumerate(E.VALVES, 1):
        guide = cyl_z(GUIDE[0] - PRESS, zh(GUIDE[1]), zh(FLOOR + GUIDE[2] - TOUCH), vx, E.VALVE_Y) - cyl_z(E.VALVE_STEM_D[kind] + RUN, zh(GUIDE[1] - 1), zh(FLOOR + GUIDE[2] + 1), vx, E.VALVE_Y)
        parts[f"valve guide {i}"] = guide
        parts[f"{'inlet' if kind == 'in' else 'exhaust'} seat insert {i}"] = Pos(vx, E.VALVE_Y, HF) * seat_insert(kind)
    inj = injector()
    plug = glow_plug()
    for i, cx in enumerate(E.CYL_X):
        for name, shape in inj.items():
            parts[f"{name} {i + 1}"] = inj_frame(cx) * shape
        tip, g = glow_line(i)
        parts[f"glow plug {i + 1}"] = Plane(origin=t3(tip), z_dir=t3(g)).location * plug
    px, ph, pd = CAM_SIDE_PLUG
    parts["head core plug"] = Pos(px, CAM_WALL_Y + 10, zh(ph)) * Rot(90, 0, 0) * features.cup_plug(pd - 0.1, 9.0)
    ry, rh, rd, rdepth = REAR_PLUG
    parts["head rear core plug"] = Pos(X0 + rdepth + 0.5, ry, zh(rh)) * Rot(0, -90, 0) * features.cup_plug(rd - 0.1, rdepth)       # open side to the rear
    n = 0
    for (x, h), kind in zip(E.MANIFOLD_STUDS_V2, E.MANIFOLD_FIXING_KIND):
        if kind.endswith("stud"):
            n += 1
            d = hardware.metric(kind.split()[0]).d
            parts[f"manifold stud {n}"] = cyl_y(d, E.HEAD_MANIFOLD_Y - E.MANIFOLD_STUD_IN * d, E.HEAD_MANIFOLD_Y + E.MANIFOLD_STUD_OUT[kind], x, zh(h))
    parts.update(glow_plug_wiring())
    cover, band = rocker_cover()
    parts["rocker cover"] = cover
    parts["rocker cover gasket"] = band
    top = zh(RAIL_H + JOINT_T + COVER_H + BOLT_PAD[1])
    parts["oil filler cap"] = filler_cap(zh(RAIL_H + JOINT_T + COVER_H + FILLER[4]))
    cbolt = fasteners.hex_bolt(COVER_BOLT.name, 8, threaded=False)
    washer = cover_washer()
    for k, pxk in enumerate((E.PEDESTAL_X[k] for k in COVER_BOLTS_AT), 1):
        parts[f"rocker cover bolt {k}"] = Pos(pxk, E.ROCKER_SHAFT_Y, top + WASHER_COVER[1] + 2 * TOUCH) * cbolt
        parts[f"rocker cover bolt washer {k}"] = Pos(pxk, E.ROCKER_SHAFT_Y, top + TOUCH) * washer
    parts.update(lifting_bracket())
    parts.update(rear_lifting_bracket())
    print("engine top cover:")
    parts.update(top_cover())

    for name, shape in parts.items():
        export.save(name, shape, folder, tolerance=mesh_of(name)[0], angular_tolerance=mesh_of(name)[1])

    kg = lambda name, density: parts[name].volume / 1e6 * density
    print(f"\nmass check: bare head {kg('cylinder head', AL):.1f} kg in aluminium (sellers list 13 to 18 kg for a head complete with valves), "
          f"rocker cover {kg('rocker cover', AL):.2f} kg, injector {sum(kg(n, 7.85) for n in parts if n.startswith('injector') and n.endswith(' 1') and 'clamp' not in n and 'washer' not in n and 'roll pin' not in n) * 1000:.0f} g "
          f"(its body {kg('injector body 1', 7.85) * 1000:.0f} g), glow plug {kg('glow plug 1', 7.85) * 1000:.0f} g")
    print(f"head {X1 - X0:.0f} long, {E.HEAD_MANIFOLD_Y - LUG[0]:.0f} wide over the bolt lugs, joint face {RAIL_H:.0f} above the bottom face, "
          f"rocker cover top {RAIL_H + JOINT_T + COVER_H:.0f}")

    rel = folder.resolve().relative_to(ROOT).as_posix()
    colour = {"cylinder head": "#b9bcc0", "head gasket": "#3d4246", "head bolt": "#2f3134", "valve guide": "#c8a24a", "inlet seat insert": "#8d9399",
              "exhaust seat insert": "#8d9399", "injector": "#6f757c", "injector washer": "#c8743c", "injector clamp": "#55595e",
              "injector nozzle nut": "#8d9399", "injector nozzle": "#c9a44a", "injector needle": "#d5d8dc", "injector intermediate disc": "#b9bcc0",
              "injector stop sleeve": "#b9bcc0", "injector lower spring": "#3d4246", "injector upper spring": "#55595e", "injector guide piece": "#b9bcc0",
              "injector pressure pin": "#d5d8dc", "injector shim": "#c9a44a", "injector edge filter": "#c9ccd1",
              "injector clamp stud": "#c9ccd1", "injector clamp nut": "#c9ccd1", "glow plug": "#c9a44a", "head core plug": "#c9a44a",
              "head rear core plug": "#c9a44a", "manifold stud": "#55595e", "injector roll pin": "#2f3134", "glow plug nut": "#c9ccd1",
              "glow plug washer": "#d5d8dc", "glow plug lock washer": "#8d9399", "glow plug cable": "#1f2123",
              "rocker cover": "#a9adb2", "rocker cover gasket": "#1f2123", "oil filler cap": "#f2c11a", "rocker cover bolt": "#c9ccd1",
              "rocker cover bolt washer": "#d5d8dc", "front lifting bracket": "#c3c7cc", "front lifting bracket bolt": "#c9ccd1",
              "rear lifting bracket": "#c9c08a", "rear lifting bracket bolt": "#c9ccd1",
              "engine top cover": "#26282b", "engine top cover badge": "#1f5c3a", "engine top cover badge lettering": "#e3d7a8"}
    rows = [{"path": f"{rel}/{p.name}", "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 1,
             "color": next(c for k, c in sorted(colour.items(), key=lambda kv: -len(kv[0])) if p.stem.startswith(k)),
             "visible": True} for p in sorted(folder.glob("*.stl"))]
    (folder / "head.fsass").write_text(json.dumps({"name": "300Tdi cylinder head v10", "parts": rows}, indent=1))

    _, problems = export.check(folder)
    for label, other in OTHERS:
        print(f"\nagainst {label}:")
        problems += fits.between(folder, other)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(HERE))
