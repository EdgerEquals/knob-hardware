import os
"""Picture of a scanner fit: plan with the box and its ray fan, and the pattern on the side wall."""
import json, math, sys, numpy as np, pyvista as pv, vtk, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as Poly
S = os.environ.get("ROOM_OUT", "/tmp/laser_room/")
HW_, HL_ = float(os.environ.get("HEAD_W", 13)), float(os.environ.get("HEAD_L", 23))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "search3.py")).read().split("res = []")[0].replace("W, HH, L = [float(v) for v in sys.argv[1:4]]", "W, HH, L = HW_, 8.0, HL_")
     .replace("TH = math.radians(float(sys.argv[4]))", "TH = math.radians(float(sys.argv[3]))"))
fit = json.loads(sys.argv[2]); out = sys.argv[1]
c = np.array(fit["c"]); az, el = math.radians(fit["az"]), math.radians(fit["el"])
dv = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)]); u, v = frame(dv)
ex = c + dv * L / 2
rays = []
for t in np.linspace(0, TH, 9):
    for ph in np.radians(np.arange(0, 360, 10 if t > 0 else 360)):
        r = math.cos(t) * dv + math.sin(t) * (math.cos(ph) * u + math.sin(ph) * v)
        kd, q = march(ex, r); rays.append((kd, q))
cnt = {k: sum(1 for kd, _ in rays if kd == k) for k in ("coat", "opaque", "bad", "glass")}
cm_ = np.load(S + "coatmap.npz")
fig = plt.figure(figsize=(16, 9.2), dpi=105)
ax = fig.add_subplot(1, 2, 1)
kz = np.argmin(abs(zs - c[2])); A = occ[:, :, kz]
ax.imshow((A > 0).T, origin="lower", extent=[xs[0] - H / 2, xs[-1] + H / 2, ys[0] - H / 2, ys[-1] + H / 2], cmap="Greys", vmin=0, vmax=2.2, aspect="equal")
corners = [c + a * dv * L / 2 + b * u * W / 2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
ax.add_patch(Poly([p[:2] for p in corners], closed=True, fc="#7e57c2", ec="k", alpha=0.85))
if os.environ.get("MOTOR"):   # "angle_deg,offset": a geared motor parallel to the head, pulley level with the prism rings
    ang_, s_ = [float(t) for t in os.environ["MOTOR"].split(",")]
    perp = math.cos(math.radians(ang_)) * u + math.sin(math.radians(ang_)) * v
    pp_ = c + dv * (L / 2 - 3.0); m0 = pp_ + perp * s_
    mc = [m0 + a * dv + b * u * 3.0 for a, b in ((0, -1), (-22, -1), (-22, 1), (0, 1))]
    ax.add_patch(Poly([p_[:2] for p_ in mc], closed=True, fc="#ffb300", ec="k", alpha=0.9))
    ax.plot([pp_[0], m0[0]], [pp_[1], m0[1]], color="#d81b60", lw=2.0)
for kd, q in rays[::3]:
    ax.plot([ex[0], q[0]], [ex[1], q[1]], color={"coat": "#43a047", "opaque": "#9e9e9e", "bad": "#e53935", "glass": "#29b6f6"}[kd], lw=0.5, alpha=0.6)
ax.set_xlim(-24, 24); ax.set_ylim(-55, 51)
ax.set_title(f"1. Plan at z {c[2]:.1f}: grey = parts there; purple = the head ({W:g} x {HH:g} x {L:g} [A]);\n    lines = the beam's sweep (green: ends on glow coat); orange = motor, red = belt", loc="left", fontsize=11)
ax.set_xlabel("x (mm, panel)"); ax.set_ylabel("y (mm, panel)")
ax2 = fig.add_subplot(1, 2, 2)
side = 1 if np.mean([q[0] for kd, q in rays if kd == "coat"]) > 0 else -1
C = cm_["p"] if side > 0 else cm_["n"]
ax2.imshow(C.T, origin="lower", extent=[cm_["ys"][0], cm_["ys"][-1], cm_["zz"][0], cm_["zz"][-1]], cmap="Greens", vmin=0, vmax=3, aspect="equal")
P = np.array([q for kd, q in rays if kd == "coat" and abs(q[0]) > 21.5])
if len(P): ax2.plot(P[:, 1], P[:, 2], ".", color="#7e57c2", ms=4)
ax2.set_xlim(-55, 51); ax2.set_ylim(-2, 38)
ax2.set_title(f"2. The {'+' if side > 0 else '-'}x side wall from inside: green = glow coat;\n    purple = where the beam can land ({cnt['coat']} coat / {cnt['opaque']} opaque / {cnt['bad']} unsafe of {len(rays)})",
              loc="left", fontsize=11)
ax2.set_xlabel("y (mm, panel)"); ax2.set_ylabel("z (mm; main board front 0)")
fig.text(0.01, 0.985, sys.argv[4], fontsize=14, weight="bold", va="top")
fig.text(0.01, 0.95, sys.argv[5].replace("\\n", "\n"), fontsize=10.5, va="top")
fig.subplots_adjust(top=0.79, bottom=0.07, wspace=0.18)
fig.savefig(out); print("wrote", out, cnt)
