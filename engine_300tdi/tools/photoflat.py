"""A photo laid flat on a plane of the engine, with a mm grid: for reading ribs, pockets and outlines straight off it.

    python tools/photoflat.py picks.json photo.jpg out.png X|Y|Z value a0 a1 b0 b1 [scale=6] [step=10] [gamma=1]

picks.json has been solved with tools/partsolve.py. X, Y or Z = value is the plane; a0 a1 b0 b1 the window in the other two axes
(Y,Z  X,Z  X,Y), in the model's own mm. Give a0 > a1 to see it from the other side.
Only things that lie IN that plane are in the right place: a rib 10 mm nearer the camera is shifted (parallax). Read each feature on
its own plane, and check one feature whose place is known (a bolt hole) on every picture before trusting the rest.
"""
import pathlib
import sys

import cv2
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import partsolve as ps


def main(a):
    picks, name, out, axis, value, *win = a[:9]
    value, a0, a1, b0, b1 = map(float, (value, *win))
    scale, step, gamma = (float(a[k]) if len(a) > k else v for k, v in ((9, 6), (10, 10), (11, 1)))
    d, cams = ps.cameras(pathlib.Path(picks))
    im = np.array(ps.photo(d, name))
    size = (im.shape[1], im.shape[0])
    W, H = int(abs(a1 - a0) * scale), int(abs(b1 - b0) * scale)
    u, v = np.meshgrid(np.arange(W), np.arange(H))
    A, B = a0 + (a1 - a0) * u / W, b1 + (b0 - b1) * v / H
    C = np.full_like(A, value)
    X = np.stack({"X": (C, A, B), "Y": (A, C, B), "Z": (A, B, C)}[axis], -1)
    q = ps.project(cams[name], X.reshape(-1, 3), size).astype(np.float32).reshape(H, W, 2)
    r = 255 * (cv2.remap(im, q[..., 0], q[..., 1], cv2.INTER_CUBIC) / 255.0) ** gamma
    lo, hi = np.percentile(r, 1), np.percentile(r, 99.3)
    r = np.clip((r - lo) * 255 / max(hi - lo, 1), 0, 255).astype(np.uint8).copy()
    for lo_, hi_, put in ((min(a0, a1), max(a0, a1), lambda t: int((t - a0) / (a1 - a0) * W)), (min(b0, b1), max(b0, b1), lambda t: int((b1 - t) / (b1 - b0) * H))):
        across = lo_ == min(a0, a1) and hi_ == max(a0, a1) and put(a0) == 0
        for t in np.arange(np.ceil(lo_ / step) * step, hi_ + 1e-6, step):
            k, main_ = put(t), abs(t / (5 * step) - round(t / (5 * step))) < 1e-6
            c = (255, 60, 60) if main_ else (255, 200, 0)
            cv2.line(r, (k, 0) if across else (0, k), (k, H) if across else (W, k), c, 1)
            cv2.putText(r, f"{t:.0f}", (k + 2, 11) if across else (2, k - 2), 0, .4, (0, 255, 255), 1, cv2.LINE_AA)
    cv2.imwrite(out, r[..., ::-1])
    print(out, (W, H))


if __name__ == "__main__":
    main(sys.argv[1:])
