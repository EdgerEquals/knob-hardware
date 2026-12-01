import os
"""Search the case interior for a spot for a Risley violet scanner: box W x H x L (beam along L, out of the front face), every ray in
the scan cone must end on the glow coat or an opaque part (never on clear resin / the faceplate / a wall without coat)."""
import json, math, sys, numpy as np, pyvista as pv, vtk
from scipy import ndimage
S = os.environ.get("ROOM_OUT", "/tmp/laser_room/")
d = np.load(S + "occ2.npz"); occ, xs, ys, zs, N = d["occ"], d["xs"], d["ys"], d["zs"], list(d["names"])
H = 0.5; x0, y0, z0 = xs[0] - H / 2, ys[0] - H / 2, zs[0] - H / 2
W, HH, L = [float(v) for v in sys.argv[1:4]]          # envelope
TH = math.radians(float(sys.argv[4]))                 # cone half-angle
lab = {n: i + 1 for i, n in enumerate(N)}
GLASS = lab["knob glass sleeve"]; CASE = lab["case"]; COAT = lab["glow coat (inside walls)"]
CLEAR = {CASE} | {lab[n] for n in N if "(printed)" in n}
idx = json.load(open(".cache-knob/anim/index.json"))["parts"]
z = np.load(idx["glow coat (inside walls)"]["mesh"]); cm = pv.PolyData(z["P"], np.hstack([np.full((len(z["T"]), 1), 3), z["T"]]).astype(np.int64))
imp = vtk.vtkImplicitPolyDataDistance(); imp.SetInput(cm)
free = occ == 0
solid = ~free
free_m = ~ndimage.binary_dilation(solid, iterations=1)          # 0.5 mm margin
edt = ndimage.distance_transform_edt(free_m) * H
def cell(p):
    return math.floor((p[0] - x0) / H), math.floor((p[1] - y0) / H), math.floor((p[2] - z0) / H)   # floor: int() truncated toward 0 and let -x / -y rays run 0.5 past the wall
def inb(i, j, k): return 0 <= i < occ.shape[0] and 0 <= j < occ.shape[1] and 0 <= k < occ.shape[2]
def march(p, dvec):
    """-> 'coat' | 'opaque' | 'bad', end point"""
    q = np.array(p, float)
    for _ in range(1200):
        q = q + dvec * 0.25
        if q[2] >= 36.2: return "bad", q                       # faceplate (clear)
        if q[2] <= 0.2: return "opaque", q                     # main board
        i, j, k = cell(q)
        if not inb(i, j, k):                                    # past the inside of a wall
            return ("coat" if abs(imp.EvaluateFunction(q)) < 0.8 else "bad"), q
        o = occ[i, j, k]
        if o == 0: continue
        if o == GLASS: return "glass", q
        if o == COAT: return "coat", q
        if o in CLEAR:
            return ("coat" if abs(imp.EvaluateFunction(q)) < 0.8 else "bad"), q
        return "opaque", q
    return "bad", q
def frame(dvec):
    up = np.array([0, 0, 1.0]) if abs(dvec[2]) < 0.9 else np.array([1.0, 0, 0])
    u = np.cross(up, dvec); u /= np.linalg.norm(u); v = np.cross(dvec, u)
    return u, v
# cone rays (Risley: any direction within TH)
cone = [(0.0, 0.0)] + [(r * TH, a) for r in (1 / 3, 2 / 3, 1.0) for a in np.radians(np.arange(0, 360, 30))]
res = []
cand = np.argwhere(edt >= min(W, HH) / 2)
cand = cand[(cand[:, 0] % 3 == 0) & (cand[:, 1] % 3 == 0) & (cand[:, 2] % 3 == 0) & (ys[cand[:, 1]] > float(sys.argv[5]))]
print("candidate centres", len(cand), flush=True)
for (i, j, k) in cand:
    c = np.array([xs[i], ys[j], zs[k]])
    for el in np.radians((-10, 0, 10, 20, 30)):
        for az in np.radians(np.arange(0, 360, 11.25)):
            dv = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
            u, v = frame(dv)
            ok = True
            for a in np.linspace(-L / 2, L / 2, 9):
                for b in np.linspace(-W / 2, W / 2, 5):
                    for e in np.linspace(-HH / 2, HH / 2, 3):
                        q = c + a * dv + b * u + e * v
                        ii, jj, kk = cell(q)
                        if not inb(ii, jj, kk) or not free_m[ii, jj, kk]: ok = False; break
                    if not ok: break
                if not ok: break
            if not ok: continue
            ex = c + dv * L / 2
            kinds, ends = [], []
            for (t, ph) in cone:
                r = math.cos(t) * dv + math.sin(t) * (math.cos(ph) * u + math.sin(ph) * v)
                kd, q = march(ex, r); kinds.append(kd); ends.append(q)
            if "bad" in kinds: continue
            nc = kinds.count("coat")
            E = np.array([e for e, kd in zip(ends, kinds) if kd == "coat"])
            spread = float(np.max(np.linalg.norm(E - E.mean(0), axis=1))) if len(E) > 1 else 0.0
            res.append(dict(c=c.round(2).tolist(), az=round(math.degrees(az), 1), el=round(math.degrees(el), 1), coat=nc, n=len(kinds),
                            spread=round(spread, 1)))
print("fits that are safe:", len(res))
res.sort(key=lambda r: (-r["coat"], -r["spread"]))
json.dump(res, open(S + f"search3_{int(W)}x{int(HH)}x{int(L)}_{int(math.degrees(TH))}.json", "w"))
for r in res[:25]: print(r)
