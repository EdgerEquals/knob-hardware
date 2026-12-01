"""Belt-plane figure: the 1 Dec belt runs against the rule a round belt needs (it must leave each pulley in that pulley's plane),
and the one-motor layouts that keep it. Plan (x-y, parts at z 15 in grey) and front elevation (x-z, parts at y 31 in grey) per layout.
  ROOM_OUT=<folder with occ2.npz>/ python figbelt.py out.png layouts.json"""
import os, sys, json, math, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
S = os.environ.get("ROOM_OUT", "/tmp/laser_room/")
d = np.load(S + "occ2.npz"); occ, xs, ys, zs = d["occ"], d["xs"], d["ys"], d["zs"]
L = json.load(open(sys.argv[2]))
HW, HL = 8.0, 16.0
def unit(v): v = np.asarray(v, float); return v / np.linalg.norm(v)
def frame(dv):
    up = np.array([0, 0, 1.0]) if abs(dv[2]) < 0.9 else np.array([1.0, 0, 0])
    u = unit(np.cross(up, dv)); return u, np.cross(dv, u)
def head(c, azd, eld):
    az, el = math.radians(azd), math.radians(eld)
    dv = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)]); u, v = frame(dv)
    P = [np.array(c) + a * dv * HL / 2 + b * u * HW / 2 + e * v * HW / 2 for a in (-1, 1) for b in (-1, 1) for e in (-1, 1)]
    return dv, np.array(P)
def hull2(P):
    P = sorted(map(tuple, P))
    def half(pts):
        h = []
        for p in pts:
            while len(h) >= 2 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h
    lo, up = half(P), half(P[::-1]); return np.array(lo[:-1] + up[:-1])
def cyl_pts(a, b, r, n=16):
    ax = unit(np.asarray(b) - np.asarray(a)); u, v = frame(ax)
    return np.array([np.asarray(p) + r * (math.cos(t) * u + math.sin(t) * v) for p in (a, b) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)])
COL = ["#7b4fc4", "#1d9a8a"]
n = len(L)
fig, axs = plt.subplots(2, n, figsize=(5.2 * n, 10.5), gridspec_kw=dict(height_ratios=[1.25, 1]))
if n == 1: axs = axs.reshape(2, 1)
kz = int(np.argmin(abs(zs - 15))); jy = int(np.argmin(abs(ys - 31)))
for col, lay in enumerate(L):
    for row, (i0, i1, bg, ext) in enumerate(((0, 1, occ[:, :, kz].T > 0, [xs[0], xs[-1], ys[0], ys[-1]]),
                                             (0, 2, occ[:, jy, :].T > 0, [xs[0], xs[-1], zs[0], zs[-1]]))):
        ax = axs[row, col]
        ax.imshow(np.where(bg, 0.62, 1.0), cmap="gray", vmin=0, vmax=1, origin="lower", extent=ext, interpolation="nearest")
        for k, (c, azd, eld) in enumerate(lay["heads"]):
            dv, P = head(c, azd, eld)
            ax.add_patch(Polygon(hull2(P[:, [i0, i1]]), closed=True, fc=COL[k], ec="k", lw=0.8, alpha=0.85, zorder=3))
        M = lay["motor"]
        tip, end = np.array(M["tip"]), np.array(M["end"])
        face = np.array(M.get("face", tip))
        ax.add_patch(Polygon(hull2(cyl_pts(face, end, 3.0)[:, [i0, i1]]), closed=True, fc="#f5a800", ec="k", lw=0.8, zorder=4))
        ax.add_patch(Polygon(hull2(cyl_pts(tip, face if np.linalg.norm(face - tip) > 0.3 else tip + unit(end - tip) * 1.5, 2.5)[:, [i0, i1]]),
                             closed=True, fc="#c06000", ec="k", lw=0.6, zorder=5))
        for k, (g, r) in enumerate(zip(M["G"], M["R"])):
            ax.plot([g[i0], r[i0]], [g[i1], r[i1]], color="#d0104c", lw=2.2, zorder=6)
            if row == 0 and "deg" in lay:
                mid = (np.array(g) + np.array(r)) / 2
                ax.text(mid[i0] + 0.8, mid[i1] + 0.8, lay["deg"][k], fontsize=8.5, color="#a0003a", weight="bold", zorder=8,
                        bbox=dict(fc="white", ec="none", alpha=0.75, pad=0.6))
        if row == 0:
            ax.set_xlim(-24, 24); ax.set_ylim(14, 50); ax.set_ylabel("y (mm, panel)")
            ax.set_title(lay["title"], fontsize=10.5, loc="left")
            ax.axhline(26.5, color="k", lw=0.6, ls=":"); ax.text(-23.5, 26.9, "front edge of the joystick pocket", fontsize=7)
        else:
            ax.set_xlim(-24, 24); ax.set_ylim(0, 37); ax.set_ylabel("z (mm), seen from the front (grey: parts at y 31)")
            ax.axhline(30, color="k", lw=0.6, ls=":"); ax.text(-23.5, 30.4, "joystick top board", fontsize=7)
            ax.set_title(lay.get("note", ""), fontsize=9.5, loc="left")
        ax.set_xlabel("x (mm, panel)"); ax.set_aspect("equal")
fig.suptitle(os.environ.get("TITLE", "Round belts: each run must leave its pulley in that pulley's plane"), x=0.01, ha="left", fontsize=14, weight="bold")
fig.text(0.01, 0.945, os.environ.get("SUB", "").replace("\\n", "\n"), fontsize=10.5, va="top")
fig.subplots_adjust(top=0.86, bottom=0.05, left=0.05, right=0.99, wspace=0.18, hspace=0.18)
fig.savefig(sys.argv[1], dpi=110); print("wrote", sys.argv[1])
