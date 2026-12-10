"""The engine's explode animation, rendered frame by frame, made into an MP4 and a GIF.

    python engine_300tdi/tools/explode_animation.py [--size 1920x1080] [--fps 50] [--test 6]
                                                    [--gif-width 1280] [--gif-fps 25] [--frames DIR]

Lap 1: a fixed three-quarter view; the engine slowly comes apart, holds, and goes back together.
Lap 2: the camera closes in on the engine, which turns once round while it comes apart, the
       camera backing off as it spreads; it closes up again and the camera eases back out to lap 1's
       view, so the GIF loops without a jump.

The explosion is the web viewer's (andrewandjelic.com/300tdi), from explode_layout.py: sections move
away from the engine's centre, parts away from their section's centre, and any part still inside a
bigger one slides clear of it along the shortest way out. Parts are drawn from the full-detail STL files in
engine.fsass, in their Workshop colours, with feature edges like partlib.look.picture.

Writes  engine_300tdi/animation/300tdi explode <W>p<fps>.mp4  and  300tdi explode.gif
Frames go to the scratch folder given by --frames (PNG, deleted only by hand).
"""
import argparse
import json
import math
import os
import pathlib
import shutil
import subprocess
import sys
import time

import numpy as np
import trimesh

ENGINE = pathlib.Path(__file__).resolve().parent.parent
PROJECT = ENGINE.parent
OUT = ENGINE / "animation"
FFMPEG = os.environ.get("FFMPEG") or shutil.which("ffmpeg") or r"F:\Programs\ffmpeg\bin\ffmpeg.exe"
VIEW_DIR = np.array([1.0, 0.9, 0.55])     # the hero view: front-left, above (X forward, Y left, Z up)
FOV = 24.0                                 # vertical view angle, degrees
MARGIN = 0.92                              # the widest frame uses this much of the picture


def smooth(u):
    u = min(max(u, 0.0), 1.0)
    return u * u * u * (u * (u * 6 - 15) + 10)


def timeline(fps):
    """[(k explode 0..1, azimuth turn 0..1, z zoom 0 close..1 wide, wide view)] for every frame. The wide
    view is "fixed" (lap 1's one view, fitted tightly round the whole explosion from that side) or "spin"
    (wide enough for every side, while lap 2 turns); they only change over while the camera is close in."""
    frames = []
    def seg(seconds, fn, lap):
        n = round(seconds * fps)
        for i in range(n):
            r = fn(i / n)
            frames.append(r if lap is None else (*r, lap, "fixed"))
    seg(0.6, lambda u: (0.0, 0.0), 1.0)          # lap 1: one fixed view, wide enough for the whole explosion
    seg(5.0, lambda u: (smooth(u), 0.0), 1.0)
    seg(1.2, lambda u: (1.0, 0.0), 1.0)
    seg(4.0, lambda u: (1.0 - smooth(u), 0.0), 1.0)
    seg(0.8, lambda u: (0.0, 0.0), 1.0)
    def lap2(u):                                  # lap 2: close in, then turn once while it comes apart
        k = 0.0 if u < 0.08 else smooth((u - 0.08) / 0.34) if u < 0.42 else 1.0 if u < 0.58 else \
            1.0 - smooth((u - 0.58) / 0.34) if u < 0.92 else 0.0
        z = 1.0 - smooth(u / 0.08) if u < 0.08 else k if u < 0.92 else smooth((u - 0.92) / 0.08)
        return k, smooth(u), z, "fixed" if u < 0.08 or u >= 0.92 else "spin"
    seg(14.0, lap2, None)
    return frames


def load_parts():
    fs = json.loads((ENGINE / "engine.fsass").read_text(encoding="utf-8"))
    parts = []
    for p in fs["parts"]:
        if pathlib.Path(p["path"]).stem.startswith("engine top cover"):     # the owner's plastic cover: not in the stock engine's animation
            continue
        m = trimesh.load(PROJECT / p["path"], force="mesh")
        section = pathlib.Path(p["path"]).parts[1]
        lo, hi = m.bounds
        try:
            hull = m.convex_hull.vertices
        except Exception:
            hull = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])])
        parts.append(dict(name=pathlib.Path(p["path"]).stem, section=section, path=p["path"], mesh=m, colour=p["color"], lo=lo, hi=hi,
                          centre=(lo + hi) / 2, hull=hull))
    return parts


def explode_offsets(parts):
    """Each part's offset at full explosion, the web viewer's layout (explode_layout.py). Returns the
    centre of the assembled engine and the centre of the fully exploded one."""
    import explode_layout
    off = explode_layout.layout(parts, PROJECT, meshes={p["path"]: p["mesh"] for p in parts}, report=True)
    for p, o in zip(parts, off):
        p["offset"] = o
    lo = np.min([p["lo"] for p in parts], axis=0)
    hi = np.max([p["hi"] for p in parts], axis=0)
    elo = np.min([p["lo"] + p["offset"] for p in parts], axis=0)
    ehi = np.max([p["hi"] + p["offset"] for p in parts], axis=0)
    return (lo + hi) / 2, (elo + ehi) / 2


def camera_at(focal, turn, dist):
    """Camera position for a turn (0..1 of a full circle about the vertical through the focal point)."""
    a = math.atan2(VIEW_DIR[1], VIEW_DIR[0]) + 2 * math.pi * turn
    horiz = math.hypot(VIEW_DIR[0], VIEW_DIR[1])
    d = np.array([math.cos(a) * horiz, math.sin(a) * horiz, VIEW_DIR[2]])
    d /= np.linalg.norm(d)
    return focal + d * dist


def fit_distance(parts, k, focal, turn, aspect):
    """Smallest camera distance at which every part's convex hull sits inside MARGIN of the picture."""
    return fit_points(np.vstack([p["hull"] + p["offset"] * k for p in parts]), focal, turn, aspect)


def fit_tight(pts, focal, turn, aspect):
    """Focal point and distance that frame these points as tightly as MARGIN allows from one side: the
    picture's middle is moved to the middle of what is seen."""
    f = np.asarray(focal, dtype=float).copy()
    for _ in range(6):
        dist = fit_points(pts, f, turn, aspect)
        fwd = f - camera_at(f, turn, 1.0)
        fwd /= np.linalg.norm(fwd)
        right = np.cross(fwd, [0, 0, 1.0]); right /= np.linalg.norm(right)
        up = np.cross(right, fwd)
        rel = pts - f
        depth = dist + rel @ fwd
        ax, ay = (rel @ right) / depth, (rel @ up) / depth
        f = f + right * (ax.max() + ax.min()) / 2 * dist + up * (ay.max() + ay.min()) / 2 * dist
    return f, fit_points(pts, f, turn, aspect)


def fit_points(pts, focal, turn, aspect):
    fwd = focal - camera_at(focal, turn, 1.0)
    fwd /= np.linalg.norm(fwd)
    right = np.cross(fwd, [0, 0, 1.0]); right /= np.linalg.norm(right)
    up = np.cross(right, fwd)
    rel = pts - focal
    x, y, z = rel @ right, rel @ up, rel @ fwd
    t = math.tan(math.radians(FOV / 2)) * MARGIN
    # point at depth (dist + z) must satisfy |y| <= t (dist + z) and |x| <= t * aspect * (dist + z)
    need = np.maximum(np.abs(y) / t - z, np.abs(x) / (t * aspect) - z)
    return float(need.max())


def build_scene(parts, size):
    import vtk
    from vtk.util import numpy_support as ns
    vtk.vtkObject.GlobalWarningDisplayOff()
    ren = vtk.vtkRenderer()
    ren.SetBackground(1, 1, 1)
    actors = []
    for p in parts:
        m = p["mesh"]
        pts = vtk.vtkPoints()
        pts.SetData(ns.numpy_to_vtk(np.ascontiguousarray(m.vertices, dtype=np.float64), deep=True))
        cells = vtk.vtkCellArray()
        cells.SetData(3, ns.numpy_to_vtkIdTypeArray(m.faces.astype(np.int64).ravel(), deep=True))
        poly = vtk.vtkPolyData()
        poly.SetPoints(pts)
        poly.SetPolys(cells)
        normals = vtk.vtkPolyDataNormals()
        normals.SetInputData(poly)
        normals.SetFeatureAngle(35)
        normals.SplittingOn()
        mapper = vtk.vtkPolyDataMapper()
        mapper.SetInputConnection(normals.GetOutputPort())
        actor = vtk.vtkActor()
        actor.SetMapper(mapper)
        prop = actor.GetProperty()
        prop.SetColor(*(int(p["colour"][i:i + 2], 16) / 255 for i in (1, 3, 5)))
        prop.SetAmbient(0.22)
        prop.SetDiffuse(0.7)
        prop.SetSpecular(0.25)
        prop.SetSpecularPower(25)
        ren.AddActor(actor)
        edges = vtk.vtkFeatureEdges()
        edges.SetInputData(poly)
        edges.SetFeatureAngle(40)
        edges.BoundaryEdgesOn()
        edges.ManifoldEdgesOff()
        edges.NonManifoldEdgesOff()
        em = vtk.vtkPolyDataMapper()
        em.SetInputConnection(edges.GetOutputPort())
        em.ScalarVisibilityOff()
        ea = vtk.vtkActor()
        ea.SetMapper(em)
        ea.GetProperty().SetColor(0.12, 0.12, 0.12)
        ea.GetProperty().SetLineWidth(1.0)
        ren.AddActor(ea)
        actors.append((actor, ea))
    win = vtk.vtkRenderWindow()
    win.SetOffScreenRendering(1)
    win.SetMultiSamples(8)
    win.SetSize(*size)
    win.AddRenderer(ren)
    return vtk, ns, ren, win, actors


def main():
    global MARGIN
    ap = argparse.ArgumentParser()
    ap.add_argument("--size", default="1920x1080")
    ap.add_argument("--fps", type=int, default=50)
    ap.add_argument("--test", type=int, default=0, help="render only this many frames, spread over the timeline")
    ap.add_argument("--gif-width", type=int, default=1280)
    ap.add_argument("--gif-fps", type=int, default=25)
    ap.add_argument("--frames", default=str(OUT / "frames"))
    ap.add_argument("--name", default="300tdi explode", help="start of the output files' names")
    ap.add_argument("--margin", type=float, default=MARGIN, help="share of the picture the widest frame fills (0.97 = just in frame)")
    ap.add_argument("--encode-only", action="store_true", help="skip rendering: make the MP4 and GIF from the frames there")
    args = ap.parse_args()
    MARGIN = args.margin
    W, H = (int(v) for v in args.size.split("x"))
    frames_dir = pathlib.Path(args.frames)
    frames_dir.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(exist_ok=True)

    if args.encode_only:
        return encode(args, frames_dir, H)
    t0 = time.time()
    parts = load_parts()
    c0, c1 = explode_offsets(parts)
    focal_at = lambda k: c0 + (c1 - c0) * k      # the camera looks at the middle of what is on screen
    focal = c0
    print(f"{len(parts)} parts loaded in {time.time() - t0:.0f} s")
    aspect = W / H
    d_far = max(fit_distance(parts, 1.0, focal_at(1.0), a / 36, aspect) for a in range(36))
    d_near = max(fit_distance(parts, 0.0, c0, a / 36, aspect) for a in range(36)) * 1.04
    both = np.vstack([p["hull"] + p["offset"] * k for p in parts for k in (0.0, 1.0)])
    f_fixed, d_fixed = fit_tight(both, c1, 0.0, aspect)       # lap 1's view: assembled and apart, just in frame
    wide = {"fixed": (f_fixed, d_fixed), "spin": (c1, d_far)}
    print(f"camera distance: {d_near:.0f} mm assembled, {d_fixed:.0f} mm for lap 1, {d_far:.0f} mm fully apart while turning")

    vtk, ns, ren, win, actors = build_scene(parts, (W, H))
    from PIL import Image
    cam = ren.GetActiveCamera()
    cam.SetViewAngle(FOV)
    cam.SetFocalPoint(*focal)
    cam.SetViewUp(0, 0, 1)
    print(f"scene built in {time.time() - t0:.0f} s")

    tl = timeline(args.fps)
    picks = range(len(tl)) if not args.test else sorted({round(i * (len(tl) - 1) / (args.test - 1)) for i in range(args.test)})
    t1 = time.time()
    for n, i in enumerate(picks):
        if not args.test and (frames_dir / f"f{i:05d}.png").exists():
            continue                              # already rendered by an earlier run
        k, turn, z, view = tl[i]
        for p, (a, e) in zip(parts, actors):
            off = p["offset"] * k
            a.SetPosition(*off)
            e.SetPosition(*off)
        f_wide, d_wide = wide[view]
        dist = d_near + (d_wide - d_near) * z
        focal = c0 + (f_wide - c0) * z
        cam.SetPosition(*camera_at(focal, turn, dist))
        cam.SetFocalPoint(*focal)
        cam.SetViewUp(0, 0, 1)
        ren.ResetCameraClippingRange()
        win.Render()
        grab = vtk.vtkWindowToImageFilter()
        grab.SetInput(win)
        grab.Update()
        img = grab.GetOutput()
        arr = ns.vtk_to_numpy(img.GetPointData().GetScalars()).reshape(H, W, -1)[::-1, :, :3]
        border = np.concatenate([arr[0].reshape(-1, 3), arr[-1].reshape(-1, 3), arr[:, 0].reshape(-1, 3), arr[:, -1].reshape(-1, 3)])
        if (border < 250).any():
            print(f"  frame {i}: something touches the picture's edge")
        Image.fromarray(np.ascontiguousarray(arr)).save(frames_dir / f"f{i:05d}.png", compress_level=1)
        if n % 50 == 0:
            el = time.time() - t1
            print(f"  frame {i} ({n + 1} of {len(picks)}), {el / (n + 1):.2f} s a frame")
    print(f"{len(picks)} frames in {time.time() - t1:.0f} s")
    if args.test:
        return
    encode(args, frames_dir, H)


def encode(args, frames_dir, H):
    mp4 = OUT / f"{args.name} {H}p{args.fps}.mp4"
    subprocess.run([FFMPEG, "-y", "-v", "error", "-framerate", str(args.fps), "-i", str(frames_dir / "f%05d.png"),
                    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(mp4)], check=True)
    gif = OUT / f"{args.name}.gif"
    flt = (f"fps={args.gif_fps},scale={args.gif_width}:-1:flags=lanczos,split[a][b];"
           f"[a]palettegen=max_colors=256:stats_mode=full[p];[b][p]paletteuse=dither=sierra2_4a")
    subprocess.run([FFMPEG, "-y", "-v", "error", "-framerate", str(args.fps), "-i", str(frames_dir / "f%05d.png"),
                    "-filter_complex", flt, "-loop", "0", str(gif)], check=True)
    for f in (mp4, gif):
        print(f"{f.name}: {f.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
