"""One Ø6 x 22 geared motor driving both heads by two O-ring belts from one shaft (a double pulley)."""
import os, math, json, numpy as np
from scipy import ndimage
S = os.environ.get("ROOM_OUT", "/tmp/laser_room/")
d = np.load(S + "occ2.npz"); occ, xs, ys, zs = d["occ"], d["xs"], d["ys"], d["zs"]; H = 0.5
free = ~ndimage.binary_dilation(occ > 0, iterations=1)
x0, y0, z0 = xs[0] - H / 2, ys[0] - H / 2, zs[0] - H / 2
def ok(p):
    i, j, k = math.floor((p[0] - x0) / H), math.floor((p[1] - y0) / H), math.floor((p[2] - z0) / H)
    return 0 <= i < occ.shape[0] and 0 <= j < occ.shape[1] and 0 <= k < occ.shape[2] and free[i, j, k]
def frame(dv):
    up = np.array([0, 0, 1.0]) if abs(dv[2]) < 0.9 else np.array([1.0, 0, 0])
    u = np.cross(up, dv); u /= np.linalg.norm(u); return u, np.cross(dv, u)
HW, HL = 8.0, 16.0
heads = []
for c, azd, eld in (((3.5, 31.0, 9.25), 326.25, 20.0), ((-5.5, 31.0, 21.25), 219.4, 10.0)):
    az, el = math.radians(azd), math.radians(eld); dv = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
    u, v = frame(dv); c = np.array(c); heads.append((c, dv, u, v, c + dv * (HL / 2 - 3.0)))
def in_heads(p, m=0.5):
    for c, dv, u, v, _ in heads:
        q = p - c
        if abs(q @ dv) <= HL / 2 + m and abs(q @ u) <= HW / 2 + m and abs(q @ v) <= HW / 2 + m: return True
    return False
dirs = [np.array(t, float) for t in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))] + [h[1] for h in heads] + [-h[1] for h in heads]
ring = np.array([[math.cos(a), math.sin(a)] for a in np.linspace(0, 2 * math.pi, 10, endpoint=False)])
res = []
for X in np.arange(-14, 14.1, 1.0):
    for Y in np.arange(24, 48.1, 1.0):
        for Z in np.arange(3.5, 27.1, 1.0):
            p = np.array([X, Y, Z])                     # pulley (shaft tip)
            if in_heads(p, 3.5): continue
            for m in dirs:
                m = m / np.linalg.norm(m); mu, mv = frame(m)
                good = True
                for t in np.linspace(0, 22, 12):        # body back from the pulley
                    for rr in (0.0, 3.3):
                        for cs in (ring if rr else [[0, 0]]):
                            q = p - m * t + rr * (cs[0] * mu + cs[1] * mv)
                            if in_heads(q) or not ok(q): good = False; break
                        if not good: break
                    if not good: break
                if not good: continue
                Ls = []
                for c, dv, u, v, R in heads:            # belt run to each prism ring
                    seg = R - p; Lb = np.linalg.norm(seg)
                    if Lb < 8 or Lb > 35: good = False; break
                    s1 = seg / Lb; n1 = np.cross(s1, m if abs(s1 @ m) < 0.95 else mu); n1 /= np.linalg.norm(n1)
                    for f in np.linspace(0.15, 0.85, 15):
                        for off in (-2.5, 2.5):
                            q = p + seg * f + n1 * off
                            if not in_heads(q, 0.0) and not ok(q): good = False; break
                        if not good: break
                    if not good: break
                    Ls.append(Lb)
                if good: res.append(dict(p=p.tolist(), m=m.round(3).tolist(), belts=[round(x, 1) for x in Ls],
                                         hidden=bool(Y >= 26.5 and abs(X) <= 14.5)))
print(len(res), "motor spots;", sum(r["hidden"] for r in res), "hidden under the joystick top board")
res.sort(key=lambda r: (not r["hidden"], sum(r["belts"])))
for r in res[:12]: print(r)
json.dump(res, open(S + "motor2.json", "w"))
