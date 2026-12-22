"""photo | model through the same camera, for chosen section folders. photoside.py out key:x0:y0:x1:y1 ... -- folder folder ..."""
import sys, math, pathlib, numpy as np
from concurrent.futures import ThreadPoolExecutor
E = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(E/"tools"))
import photocheck as pc; from phototrace import _rot; import vtk; from vtk.util.numpy_support import vtk_to_numpy; from PIL import Image
out, *r = sys.argv[1:]; k = r.index("--"); views, pins = r[:k], r[k+1:]; reg = pc.registry()
secs = {pathlib.PurePosixPath(p).parts[0] for p in pins}; fos = [f for f in pc.newest_folders([]) if f.parent.name not in secs] + [E/p for p in pins]
cols, parts = {}, []
for fo in fos: cols.update(pc.colours(fo)); parts += sorted(fo.glob("*.stl"))
def load(p): a = vtk.vtkSTLReader(); a.SetFileName(str(p)); n = vtk.vtkPolyDataNormals(); n.SetInputConnection(a.GetOutputPort()); n.SetFeatureAngle(35); n.Update(); return n.GetOutput()
ren = vtk.vtkRenderer(); ren.SetBackground(1,1,1); win = vtk.vtkRenderWindow(); win.SetOffScreenRendering(1); win.SetMultiSamples(4); win.AddRenderer(ren); acts = []
for p, pd in zip(parts, ThreadPoolExecutor(6).map(load, parts)):
    m = vtk.vtkPolyDataMapper(); m.SetInputData(pd); a = vtk.vtkActor(); a.SetMapper(m); h = cols.get(p.stem, "#aeb3b9").lstrip("#"); q = a.GetProperty(); q.SetColor(*(int(h[i:i+2],16)/255 for i in (0,2,4))); q.SetAmbient(.3); q.SetDiffuse(.75); q.SetSpecular(.15); ren.AddActor(a); acts.append(a)
ims = []
for v in views:
    key, *b = v.split(":"); b = [int(x) for x in b]; e = reg[key]; cam = pc.camera_of(e); W, H = cam.size; win.SetSize(W, H)
    hide = tuple(e.get("hide", [])) + ("engine top cover",) + (("=fan", "viscous coupling", "fan bolt") if ("his" in key or "8201" in key) else ())
    for a, p in zip(acts, parts): a.SetVisibility(0 if pc.hidden(p.stem, hide) else 1)
    R, eye = _rot(cam.p[:3]), cam.position(); c = ren.GetActiveCamera(); c.SetPosition(*eye); c.SetFocalPoint(*(eye + R.T @ np.array([0,0,400.]))); c.SetViewUp(*(-(R.T @ np.array([0,1.,0])))); c.SetViewAngle(math.degrees(2*math.atan(H/2/cam.f))); c.SetClippingRange(20, 6000); win.Render()
    g = vtk.vtkWindowToImageFilter(); g.SetInput(win); g.ReadFrontBufferOff(); g.Update(); mod = Image.fromarray(vtk_to_numpy(g.GetOutput().GetPointData().GetScalars()).reshape(H, W, -1)[::-1].copy())
    ph = pc.load_photo(e).convert("RGB"); b = b if len(b) == 4 else (0, 0, W, H); s = min(950/(b[2]-b[0]), 1000/(b[3]-b[1])); sz = (int((b[2]-b[0])*s), int((b[3]-b[1])*s)); row = Image.new("RGB", (sz[0]*2+8, sz[1]), "white"); row.paste(ph.crop(b).resize(sz, Image.LANCZOS), (0,0)); row.paste(mod.crop(b).resize(sz, Image.LANCZOS), (sz[0]+8,0)); ims.append(row)
s = Image.new("RGB", (max(i.width for i in ims), sum(i.height+8 for i in ims)), "white"); y = 0
for i in ims: s.paste(i, (0,y)); y += i.height+8
s.save(out); print(out, s.size)
