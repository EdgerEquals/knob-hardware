import os
"""Occupancy grid of the case interior in front of the main board (panel frame), from the anim cache meshes.
Static parts as they are; main_knob parts swept a full turn (annulus per z layer); control_dial parts swept over ±travel."""
import json, math, sys, time, numpy as np, pyvista as pv
idx = json.load(open(".cache-knob/anim/index.json"))["parts"]
H = 0.5
xs = np.arange(-22.75 + H / 2, 22.75, H); ys = np.arange(-53.6 + H / 2, 49.7, H); zs = np.arange(0.0 + H / 2, 36.3, H)
X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
occ = np.zeros(X.shape, np.int16); NAMES = []
TR = 10.738823720349224
def mesh(n):
    z = np.load(idx[n]["mesh"]); P, T = z["P"], z["T"]
    return pv.PolyData(P, np.hstack([np.full((len(T), 1), 3), T]).astype(np.int64))
def inside(m, pts):
    if not len(pts): return np.zeros(0, bool)
    sel = pv.PolyData(pts).select_enclosed_points(m, tolerance=1e-6, check_surface=False)
    return sel["SelectedPoints"].astype(bool)
t0 = time.time()
for n, v in idx.items():
    b = v["bb"]
    if b[5] < 0 or b[2] > 36.3: continue
    sub = v.get("sub", "")
    m = mesh(n); NAMES.append(n); pid = len(NAMES)
    if sub == "main_knob":     # full turn: annulus r_min..r_max per z layer from the mesh points (+0.3)
        P = m.points; r = np.hypot(P[:, 0], P[:, 1])
        for k, zc in enumerate(zs):
            s = m.slice(normal="z", origin=(0, 0, zc))
            if not s.n_points: continue
            rr = np.hypot(s.points[:, 0], s.points[:, 1])
            R = np.hypot(X[:, :, k], Y[:, :, k])
            msk = (R >= rr.min() - 0.3) & (R <= rr.max() + 0.3) & (occ[:, :, k] == 0)
            occ[:, :, k][msk] = pid
        continue
    angs = [0.0] if sub != "control_dial" else list(np.linspace(-TR, TR, 7))
    lab = pid
    for a in angs:
        mm = m.copy()
        if a: mm.rotate_z(a, point=(0, 0, 0), inplace=True)
        bb = mm.bounds
        ix = (xs >= bb[0] - H) & (xs <= bb[1] + H); iy = (ys >= bb[2] - H) & (ys <= bb[3] + H); iz = (zs >= bb[4] - H) & (zs <= bb[5] + H)
        if not (ix.any() and iy.any() and iz.any()): continue
        sl = np.ix_(ix, iy, iz)
        pts = np.c_[X[sl].ravel(), Y[sl].ravel(), Z[sl].ravel()]
        ins = inside(mm, pts).reshape(X[sl].shape)
        blk = occ[sl]; blk[ins & (blk == 0)] = lab; occ[sl] = blk
    print(f"{time.time() - t0:7.1f}s {n[:60]}", flush=True)
np.savez_compressed(os.environ.get("ROOM_OUT", "/tmp/laser_room/") + "occ2.npz", occ=occ, xs=xs, ys=ys, zs=zs, names=np.array(NAMES))
print("free fraction", (occ == 0).mean(), len(NAMES))
