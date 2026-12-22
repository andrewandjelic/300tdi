"""The oil filter adaptor ERR2317 as it leaves the mould, sculpted with partlib.casting; oil_system.py cuts the machined faces, bores and holes afterwards.

Places are (X along the engine, out from the gasket's outer face, height above the crank), mm. [Ph] Read off photos of the bare part
(reference/photos/bare parts/oil filter adaptor) laid flat with their solved cameras: the head's face and its pocket from 05 and 07, the back
from 03, the foot of the oil passage from 07; the rest by comparing with 01 to 04. Good to about 2.
"""
import math

from partlib import casting as C

HEAD_FRONT = ((70.0, 45.0), (84.0, 42.4), (100.0, 41.0), (136.0, 40.2, 5), (136.0, 76.0, 9), (100.0, 77.5))                                    # [Ph] the head's front lobe, with the switch in it: (X, height)
HEAD_POCKET = ((98.5, 45.0, 3), (103.0, 53.5, 3), (110.5, 67.0, 2.5), (114.6, 67.6, 2), (116.4, 60.5, 4), (120.5, 55.2, 5), (132.2, 53.6, 2.5), (132.6, 44.8, 3))   # [Ph] the three-cornered pocket between cap, switch and ring
BOWL = ((-3.0, 0), (-3.0, 33.5), (6.0, 33.0, 4), (11.5, 28.0, 6), (18.0, 16.5, 3), (18.0, 0))                       # [Ph] inside of the ring the filter seals on: (height over its rim, radius)
BOWL_WALL = ((-3.0, 0), (-3.0, 37.0), (6.5, 37.0, 4), (13.0, 32.0, 6), (22.0, 18.0, 3), (22.0, 0))                  # the pocket in the head stops at this: 3.5 to 4 of wall over the bowl
DISH = ((-2.0, 0), (-2.0, 43.0), (8.5, 43.0, 2), (10.5, 39.0, 4), (19.0, 33.0, 8), (28.0, 18.0, 4), (28.0, 0))      # [Ph] its outside


def adaptor(f, voxel):
    """The rough casting, 2 of stock on every machined face. f: the oil system's module."""
    s_, ft = f.CASTING_SHIFT, f.ADAPTOR_FLANGE_T
    fx, fz, fo = f.FILTER_AT
    cx, cz, joint = f.CAP_AT[0], f.CAP_AT[1], f.CAP_AT[2] + s_
    root = f.BLOCK_BOTTOM + s_
    sx, sz = f.SWITCH_AT
    Y, Z = f.out_y, f.zr

    def P(x, o, h):
        return (x, Y(o), Z(h))

    def flat(points, o0, o1, **k):
        """An outline (X, height) pushed outward from o0 to o1."""
        return C.prism("Y", [(p[0], Z(p[1]), *p[2:]) for p in points], Y(o0), Y(o1), **k)

    def rod(a, b, r0, r1=None, **k):
        return C.rod(P(*a), P(*b), r0, r1, **k)

    def web(points, t, **k):
        """A thin plate through 3D points (X, out, height): its middle plane given, t thick along the axis named in k."""
        a = "xoh".index(k.get("across"))
        return C.hull([P(*(q + (d if i == a else 0.0) for i, q in enumerate(p))) for p in points for d in (-t / 2, t / 2)], round=t * 0.35)

    s = C.Casting((30, Y(joint + 6), Z(8)), (190, Y(-4), Z(124)), voxel)
    # ---- flange, and what stands on it: column, neck, trunk, square oil passage
    s.add(flat([(*p, f.ADAPTOR_R) for p in f.ADAPTOR_FACE], -2.0, ft - 0.06, round=1.6, draft=1.0, wide=1, exact=Y(0.0)))
    nx0, nx1, nz = f.NECK
    low = fz + 2.6                                                          # the neck's underside lies a little above the ring's face
    s.add(flat([(nx0, low), (nx1, low), (nx1 - 2, nz, 5), (nx0 + 2, nz, 5)], ft - 4, fo - 6, draft=3, wide=1, exact=Y(ft)), blend=5)
    s.add(rod((cx, ft - 4, cz), (cx, root + 4, cz), 21.5, 19.5), blend=6)
    s.add(C.hull([P(x, o, h) for x, h in ((cx, 50), (cx, 76), (124, 74), (124, 48)) for o in (ft - 2, root + 4)], round=6.0), blend=5)
    px0, px1, pz, po_top, po_low = f.PASSAGE
    side = C.prism("X", [(Y(o), Z(h), *r) for o, h, *r in ((ft - 4, 56), (ft - 4, pz), (po_top + s_, pz - 2.5, 9), (po_low + s_, 86, 14), (po_low + s_, 56))], px0 - 6, px1 + 6)
    s.add(C.both(side, flat([(px0, 54), (px0, pz + 1, 5), (px1 + 0.5, pz + 1, 12), (px1 + 0.5, 54)], ft - 5, 90, draft=1.5, wide=1, exact=Y(ft)), 3.0), blend=4)
    # ---- the head under cap and switch
    (b1x, b1z), (b2x, b2z) = f.CAP_BOLTS_AT
    discs = [(b1x, b1z, 9.8), (b2x, b2z, 9.8), (69.5, 66.5, 10.0), (cx, cz, 20.0)]
    from scipy.spatial import ConvexHull
    import numpy as np
    q = np.array([(x + r * math.cos(k * math.pi / 30), h + r * math.sin(k * math.pi / 30)) for x, h, r in discs for k in range(60)])
    s.add(flat([tuple(q[k]) for k in ConvexHull(q).vertices], root, joint + 2, round=3.0), blend=3)
    s.add(flat(HEAD_FRONT, root + 4, joint + 2, round=3.0), blend=3)
    # ---- the dished ring the filter seals on
    s.add(C.both(C.turned(P(fx, fo, fz), P(fx, fo, fz + 1), DISH), flat([(0, 0), (230, 0), (230, 130), (0, 130)], ft + 0.5, 200)), blend=4)
    # ---- ports and webs
    rx, rz, ro, rod_, _, _ = f.REAR_PORT
    qx, qz, qo, qod, _, _ = f.FRONT_PORT
    s.add(rod((rx - 2, ro + s_, rz), (cx + 14, ro + s_, rz), rod_ / 2 - 0.3, rod_ / 2 + 0.8), blend=4)
    s.add(rod((qx + 2, qo + s_, qz), (112, qo + s_, qz), qod / 2 - 0.3, qod / 2 + 1.0), blend=4)
    qq = qo + s_
    for w in (web([(120, ft - 2, qz), (163, ft - 2, qz), (qx - 0.5, qq - 5, qz), (120, qq - 5, qz)], 4.0, across="h"),                                     # flange to the front port
              web([(120, joint - 1, sz), (sx + 9.5, joint - 1, sz), (sx + 14, joint - 19, sz), (qx - 5, qq + 7, sz + 2), (120, qq + 7, sz + 2)], 4.2, across="h"),    # front port to the switch
              web([(118, qq, 74), (146.5, qq, 68), (fx + 35, qq, fz + 8), (118, qq, 44)], 4.2, across="o"),                                               # front port to the ring
              web([(cx, joint - 14, rz - 1), (64, joint - 16, rz - 1), (rx + 2.5, ro + s_ + 14, rz - 1), (cx, ro + s_ + 14, rz - 1)], 5.0, across="h"),            # head to the rear port
              web([(66, ft - 2, 66), (cx, ft - 2, 66), (cx, ro + s_, 66), (62, ro + s_ - 10, 66)], 4.5, across="h")):                                      # flange to the rear port, underneath
        s.add(w, blend=2.0)
    # ---- hollows: the bowl with the stub's boss in it, the pocket in the head, the windows in the back, room for the bolts' heads
    s.carve(C.turned(P(fx, fo, fz), P(fx, fo, fz + 1), BOWL))
    bd, bh = f.RING_STUB[:2]
    s.add(rod((fx, fo, fz + bh), (fx, fo, fz + 22), bd / 2, bd / 2 + 1.2), blend=2.5)
    s.carve(C.less(flat(HEAD_POCKET, joint - 21, joint + 8, draft=-3, round=2.0), C.turned(P(fx, fo, fz), P(fx, fo, fz + 1), BOWL_WALL), 1.5))
    for x, h in f.B.OIL_FILTER_BOLTS:
        s.carve(rod((x, ft - 0.06, h), (x, ft + 22, h), 12.1, 12.6))
    big, left, right, middle, small = f.WINDOWS
    for pts, deep in ((big, ft - 4.0), (((95, 37.0), (95, 57), (130, 55), (130, 37.0)), fo - 33.5 - 3.5), (left, ft - 4.5), (right, ft - 4.5), (middle, 46.0), (small, 44.0)):
        s.carve(flat([(*p, 3.0) for p in pts], deep, -6, draft=3.0, wide=1, exact=Y(0.0), round=2.0))
    s.soften(concave=1.8, convex=0.8, smooth=0.8)
    return s.solid(simplify=0.03)
