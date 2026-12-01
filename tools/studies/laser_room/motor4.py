"""One geared motor, two round belts, belt-plane rule with a small tolerance. Grooves sit at the height (along the shaft) of their
head's ring, so each belt leaves the motor pulley in its plane exactly; at the head the run may lean TOL degrees out of the ring's
plane. Search: shaft direction m over the sphere x axis position on a 1 mm grid in the plane square to m."""
import os, math, json, collections, numpy as np
from scipy import ndimage
S = os.environ.get("ROOM_OUT", "/tmp/laser_room/")
d = np.load(os.environ.get("OCC", S + "occ2.npz")); occ, xs, ys, zs = d["occ"], d["xs"], d["ys"], d["zs"]; H = 0.5
free1 = ~ndimage.binary_dilation(occ > 0, iterations=1)
free2 = ~ndimage.binary_dilation(occ > 0, iterations=2)
x0, y0, z0 = xs[0] - H / 2, ys[0] - H / 2, zs[0] - H / 2
def ok(p, f=free1):
    i, j, k = math.floor((p[0] - x0) / H), math.floor((p[1] - y0) / H), math.floor((p[2] - z0) / H)
    return 0 <= i < occ.shape[0] and 0 <= j < occ.shape[1] and 0 <= k < occ.shape[2] and f[i, j, k]
def unit(v): return v / np.linalg.norm(v)
def frame(dv):
    up = np.array([0, 0, 1.0]) if abs(dv[2]) < 0.9 else np.array([1.0, 0, 0])
    u = unit(np.cross(up, dv)); return u, np.cross(dv, u)
HW, HL = 8.0, 16.0
RP, RR = 2.0, 3.0
BODY, SHAFT_MAX = float(os.environ.get("BODY", "19")), float(os.environ.get("SHAFT_MAX", "9"))
MIN_AX = math.radians(float(os.environ.get("MIN_AX", "0")))   # worm input: the belt must cross the head axis at least this steeply
TOL = math.radians(float(os.environ.get("TOL", "5")))
HEADS = json.loads(os.environ.get("HEADS", "[[[3.5,31.0,9.25],326.25,20.0],[[-5.5,31.0,21.25],219.4,10.0]]"))
heads = []
for c, azd, eld in HEADS:
    az, el = math.radians(azd), math.radians(eld); dv = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    u, v = frame(dv); heads.append((np.array(c, float), dv, u, v))
def in_head(h, p, m=0.5):
    c, dv, u, v = h; q = p - c
    return abs(q @ dv) <= HL / 2 + m and abs(q @ u) <= HW / 2 + m and abs(q @ v) <= HW / 2 + m
def fib(n):
    i = np.arange(n) + 0.5; phi = np.arccos(1 - 2 * i / n); th = math.pi * (1 + 5 ** 0.5) * i
    return np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]
ring = [np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
C = collections.Counter(); res = []
FS = [float(f) for f in os.environ.get("RING_F", "5,3").split(",")]
box = np.array([[-15.0, 26.5, 2.0], [15.0, 48.0, 30.0]]) if os.environ.get("HIDDEN_ONLY", "1") == "1" else np.array([[-22.0, 0.0, 2.0], [22.0, 49.0, 35.0]])
for m in fib(int(os.environ.get("NDIR", "2000"))):
    if m[2] < 0: continue
    e1, e2 = frame(m)
    for fA in FS:
        for fB in FS:
            R = [heads[0][0] + heads[0][1] * fA, heads[1][0] + heads[1][1] * fB]
            tA, tB = R[0] @ m, R[1] @ m
            if abs(tA - tB) < 1.8 or abs(tA - tB) + 2.0 > SHAFT_MAX: continue
            C["sep"] += 1
            # axis positions: in-plane grid around the hidden pocket's projection
            corners = np.array([[box[i][0], box[j][1], box[k][2]] for i in (0, 1) for j in (0, 1) for k in (0, 1)])
            pe1, pe2 = corners @ e1, corners @ e2
            g1, g2 = np.meshgrid(np.arange(pe1.min(), pe1.max(), 1.0), np.arange(pe2.min(), pe2.max(), 1.0), indexing="ij")
            B = g1.ravel()[:, None] * e1 + g2.ravel()[:, None] * e2      # base points (m-coord 0)
            good = np.ones(len(B), bool); Ls = []
            for k, (h, Rk, tk) in enumerate(zip(heads, R, (tA, tB))):
                Gk = B + tk * m
                v = Rk - Gk; L = np.linalg.norm(v, axis=1); sv = v / L[:, None]
                good &= (L >= 7) & (L <= 32) & (np.abs(sv @ h[1]) <= math.sin(TOL)) & (np.abs(sv @ h[1]) <= math.cos(MIN_AX))
                Ls.append(L)
            C["ang"] += int(good.sum())
            for idx in np.nonzero(good)[0]:
                base = B[idx]; G = [base + tA * m, base + tB * m]
                for side in (1, -1):
                    t_face = (max(tA, tB) + 1.0) if side == 1 else (min(tA, tB) - 1.0)
                    t_tip = (min(tA, tB) - 1.0) if side == 1 else (max(tA, tB) + 1.0)
                    okk = True
                    for t in np.linspace(0, BODY, 10):
                        for rr in (0.0, 3.0):
                            for cs in (ring if rr else [np.zeros(2)]):
                                q = base + (t_face + side * t) * m + rr * (cs[0] * e1 + cs[1] * e2)
                                if any(in_head(hh, q) for hh in heads) or not ok(q): okk = False; break
                            if not okk: break
                        if not okk: break
                    if not okk: continue
                    C["body"] += 1
                    for t in np.linspace(t_tip, t_face, 5):
                        for cs in ring:
                            q = base + t * m + 2.6 * (cs[0] * e1 + cs[1] * e2)
                            if any(in_head(hh, q) for hh in heads) or not ok(q): okk = False; break
                        if not okk: break
                    if not okk: continue
                    C["pulley"] += 1
                    strands = []
                    for k in range(2):
                        h = heads[k]; sk = unit(R[k] - G[k])
                        wp = unit(np.cross(m, sk)); wr = unit(np.cross(h[1], sk))
                        if wp @ wr < 0: wr = -wr
                        for sg in (1, -1):
                            p0, p1 = G[k] + sg * RP * wp, R[k] + sg * RR * wr
                            strands.append((k, p0, p1))
                            for f in np.linspace(0.0, 1.0, 25):
                                q = p0 + (p1 - p0) * f
                                if in_head(h, q, 0.0): continue
                                if in_head(heads[1 - k], q) or not ok(q, free2): okk = False; break
                                if f > 0.15:
                                    w = q - base; tq = w @ m
                                    if (side == 1 and tq > t_face - 0.2) or (side == -1 and tq < t_face + 0.2):
                                        if np.linalg.norm(w - tq * m) < 3.8: okk = False; break
                            if not okk: break
                        if not okk: break
                    if not okk: continue
                    C["belts"] += 1
                    dmin = 99
                    for (_, a0, a1) in strands[:2]:
                        for (_, c0, c1) in strands[2:]:
                            for f in np.linspace(0.1, 1, 10):
                                pa = a0 + (a1 - a0) * f
                                for g in np.linspace(0.1, 1, 10):
                                    dmin = min(dmin, np.linalg.norm(pa - (c0 + (c1 - c0) * g)))
                    if dmin < 1.5: continue
                    ang = [round(math.degrees(math.asin(abs(unit(R[k] - G[k]) @ heads[k][1]))), 1) for k in range(2)]
                    tip = base + t_tip * m; top = base + (t_face + side * BODY) * m
                    res.append(dict(base=base.round(3).tolist(), m=m.round(4).tolist(), side=side, t_face=round(t_face, 2), t_tip=round(t_tip, 2),
                                    G=[g.round(2).tolist() for g in G], R=[r.round(2).tolist() for r in R], f=[fA, fB],
                                    belts=[round(float(np.linalg.norm(R[k] - G[k])), 1) for k in range(2)], ring_deg=ang,
                                    sleeve=round(abs(tA - tB) + 2, 1), dmin=round(dmin, 2), tip=tip.round(2).tolist(), end=top.round(2).tolist(),
                                    tilt=round(math.degrees(math.acos(abs(m[2]))), 1)))
print(dict(C)); print(len(res), "fits")
res.sort(key=lambda r: (max(r["ring_deg"]), r["sleeve"], sum(r["belts"])))
for r in res[:12]: print(r)
json.dump(res, open(S + f"motor4_tol{os.environ.get('TOL', '5')}.json", "w"))
