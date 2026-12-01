"""One geared motor driving both heads by round belts, with the belt-plane rule: a round belt only stays on a pulley if it leaves in
that pulley's plane. So each belt's run is square to the motor shaft and square to its head's axis: run || m x dv. For a shaft
direction m the two runs, seen along m, are two lines; the shaft must sit where they cross. Search m over the sphere."""
import os, math, json, sys, numpy as np
from scipy import ndimage
S = os.environ.get("ROOM_OUT", "/tmp/laser_room/")
d = np.load(S + "occ2.npz"); occ, xs, ys, zs = d["occ"], d["xs"], d["ys"], d["zs"]; H = 0.5
free1 = ~ndimage.binary_dilation(occ > 0, iterations=1)      # 0.5 clear
free2 = ~ndimage.binary_dilation(occ > 0, iterations=2)      # 1.0 clear
x0, y0, z0 = xs[0] - H / 2, ys[0] - H / 2, zs[0] - H / 2
def ok(p, f=free1):
    i, j, k = math.floor((p[0] - x0) / H), math.floor((p[1] - y0) / H), math.floor((p[2] - z0) / H)
    return 0 <= i < occ.shape[0] and 0 <= j < occ.shape[1] and 0 <= k < occ.shape[2] and f[i, j, k]
def unit(v): return v / np.linalg.norm(v)
def frame(dv):
    up = np.array([0, 0, 1.0]) if abs(dv[2]) < 0.9 else np.array([1.0, 0, 0])
    u = unit(np.cross(up, dv)); return u, np.cross(dv, u)
HW, HL = 8.0, 16.0
RP, RR = 2.0, 3.0          # [A] pulley groove radius, prism-barrel groove radius
BODY, SHAFT_MAX = 19.0, 9.0  # [A] Ø6 geared motor body; pulley sleeve length limit from the body face
HEADS = [((3.5, 31.0, 9.25), 326.25, 20.0), ((-5.5, 31.0, 21.25), 219.4, 10.0)]
heads = []
for c, azd, eld in HEADS:
    az, el = math.radians(azd), math.radians(eld); dv = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    u, v = frame(dv); heads.append((np.array(c), dv, u, v))
def in_head(h, p, m=0.5):
    c, dv, u, v = h; q = p - c
    return abs(q @ dv) <= HL / 2 + m and abs(q @ u) <= HW / 2 + m and abs(q @ v) <= HW / 2 + m

def v1_angles():
    P = np.array([6.0, 39.0, 6.5]); m = np.array([0, 0, -1.0]); out = []
    for c, dv, u, v in heads:
        R = c + dv * (HL / 2 - 3); s = unit(R - P)
        out.append((round(math.degrees(math.asin(abs(s @ m))), 1), round(math.degrees(math.asin(abs(s @ dv))), 1)))
    return out
print("v1 belts, degrees out of plane (motor pulley, head ring):", v1_angles())

def fib(n):
    i = np.arange(n) + 0.5; phi = np.arccos(1 - 2 * i / n); th = math.pi * (1 + 5 ** 0.5) * i
    return np.c_[np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)]
import collections
C = collections.Counter()
res = []
ring = [np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, 2 * math.pi, 12, endpoint=False)]
FS = [float(f) for f in os.environ.get("RING_F", "5,3,1").split(",")]
for m in fib(int(os.environ.get("NDIR", "6000"))):
    if m[2] < -1e-9 or (abs(m[2]) < 1e-9 and m[0] < 0): continue      # m and -m: same axis; the body side is tried both ways
    e1, e2 = frame(m)
    for fA in FS:
        for fB in FS:
            R = [h[0] + h[1] * f for h, f in ((heads[0], fA), (heads[1], fB))]
            s = []
            bad = False
            for h in heads:
                x = np.cross(m, h[1])
                if np.linalg.norm(x) < 0.2: bad = True; break
                s.append(unit(x))
            if bad: continue
            # 2D intersection in the plane square to m
            a1, b1 = np.array([R[0] @ e1, R[0] @ e2]), np.array([s[0] @ e1, s[0] @ e2])
            a2, b2 = np.array([R[1] @ e1, R[1] @ e2]), np.array([s[1] @ e1, s[1] @ e2])
            Mx = np.c_[b1, -b2]
            if abs(np.linalg.det(Mx)) < 0.15: continue
            al, be = np.linalg.solve(Mx, a2 - a1)
            Q = a1 + al * b1
            tA, tB = R[0] @ m, R[1] @ m
            Ls = [abs(al), abs(be)]
            C['geom'] += 1
            if min(Ls) < 7 or max(Ls) > 32: continue
            C['len'] += 1
            if abs(tA - tB) < 1.8: continue
            C['sep'] += 1
            sleeve = abs(tA - tB) + 2.0
            if sleeve > SHAFT_MAX: continue
            C['sleeve'] += 1
            base = Q[0] * e1 + Q[1] * e2
            G = [base + tA * m, base + tB * m]
            for side in (1, -1):              # body beyond the upper (side=1) or lower groove
                t_face = (max(tA, tB) + 1.0) if side == 1 else (min(tA, tB) - 1.0)
                t_tip = (min(tA, tB) - 1.0) if side == 1 else (max(tA, tB) + 1.0)
                good = True
                body_pts = []
                for t in np.linspace(0, BODY, 10):
                    for rr in (0.0, 3.0):
                        for cs in (ring if rr else [np.zeros(2)]):
                            q = base + (t_face + side * t) * m + rr * (cs[0] * e1 + cs[1] * e2)
                            if any(in_head(h, q) for h in heads) or not ok(q): good = False; break
                        if not good: break
                    if not good: break
                if not good: continue
                C['body'] += 1
                for t in np.linspace(t_tip, t_face, 5):          # pulley sleeve, flanges r 2.6
                    for cs in ring:
                        q = base + t * m + 2.6 * (cs[0] * e1 + cs[1] * e2)
                        if any(in_head(h, q) for h in heads) or not ok(q): good = False; break
                    if not good: break
                if not good: continue
                C['pulley'] += 1
                strands = []
                for k in range(2):
                    h = heads[k]; sk = s[k]
                    if (R[k] - G[k]) @ sk < 0: sk = -sk
                    wp = unit(np.cross(m, sk)); wr = unit(np.cross(h[1], sk))
                    if wp @ wr < 0: wr = -wr
                    for sg in (1, -1):
                        p0, p1 = G[k] + sg * RP * wp, R[k] + sg * RR * wr
                        strands.append((k, p0, p1))
                        for f in np.linspace(0.0, 1.0, 25):
                            q = p0 + (p1 - p0) * f
                            if in_head(h, q, 0.0): continue      # into its own head through the belt window
                            if in_head(heads[1 - k], q) or not ok(q, free2): good = False; break
                            if f > 0.15:                            # clear of the motor body
                                w = q - base; tq = w @ m
                                if (side == 1 and tq > t_face - 0.2) or (side == -1 and tq < t_face + 0.2):
                                    if np.linalg.norm(w - tq * m) < 3.0 + 0.8: good = False; break
                        if not good: break
                    if not good: break
                if not good: continue
                C['belts'] += 1
                # belts A and B clear of each other
                dmin = 99
                for (ka, a0, a1_) in strands[:2]:
                    for (kb, c0, c1) in strands[2:]:
                        for f in np.linspace(0.1, 1, 12):
                            pa = a0 + (a1_ - a0) * f
                            for g in np.linspace(0.1, 1, 12):
                                dmin = min(dmin, np.linalg.norm(pa - (c0 + (c1 - c0) * g)))
                if dmin < 1.5: continue
                mm = m * side   # body direction from the pulley
                hidden = all(abs(q[0]) <= 14.5 and q[1] >= 26.5 for q in (base + (t_face + side * BODY) * m, base + t_face * m, G[0], G[1]))
                res.append(dict(G=[g.round(2).tolist() for g in G], base=base.round(3).tolist(), m=m.round(4).tolist(), body_dir=mm.round(4).tolist(),
                                t_face=round(t_face, 2), t_tip=round(t_tip, 2), belts=[round(x, 1) for x in Ls], f=[fA, fB],
                                sleeve=round(sleeve, 1), hidden=hidden, dmin=round(dmin, 2),
                                tilt=round(math.degrees(math.acos(abs(m[2]))), 1)))
print(dict(C))
print(len(res), "fits;", sum(r["hidden"] for r in res), "hidden")
res.sort(key=lambda r: (not r["hidden"], r["sleeve"], sum(r["belts"])))
for r in res[:15]: print(r)
json.dump(res, open(S + "motor3.json", "w"))
