import os, math, sys, json, numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as Poly
S = os.environ.get("ROOM_OUT", "/tmp/laser_room/")
HW_, HL_ = 8.0, 16.0
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "search3.py")).read().split("res = []")[0]
     .replace("W, HH, L = [float(v) for v in sys.argv[1:4]]", "W, HH, L = HW_, 8.0, HL_").replace("TH = math.radians(float(sys.argv[4]))", "TH = math.radians(24)"))
heads = [((3.5, 31.0, 9.25), 326.25, 20.0, "#7e57c2"), ((-5.5, 31.0, 21.25), 219.4, 10.0, "#00897b")]
cm_ = np.load(S + "coatmap.npz")
fig = plt.figure(figsize=(16, 10), dpi=105)
ax = fig.add_subplot(1, 3, 1)
kz = np.argmin(abs(zs - 15)); A = occ[:, :, kz]
ax.imshow((A > 0).T, origin="lower", extent=[xs[0] - H / 2, xs[-1] + H / 2, ys[0] - H / 2, ys[-1] + H / 2], cmap="Greys", vmin=0, vmax=2.2, aspect="equal")
hits = {}
for c, azd, eld, col in heads:
    c = np.array(c); az, el = math.radians(azd), math.radians(eld)
    dv = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)]); u, v = frame(dv)
    corners = [c + a * dv * L / 2 + b * u * W / 2 for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    ax.add_patch(Poly([p[:2] for p in corners], closed=True, fc=col, ec="k", alpha=0.85))
    ax.text(c[0], c[1], f"z {c[2]:.0f}", ha="center", va="center", fontsize=9, color="w")
    ex = c + dv * L / 2; pts = []
    for t in np.linspace(0, TH, 9):
        for ph in np.radians(np.arange(0, 360, 10 if t > 0 else 360)):
            r = math.cos(t) * dv + math.sin(t) * (math.cos(ph) * u + math.sin(ph) * v)
            kd, q = march(ex, r); pts.append((kd, q))
            if t == TH or t == 0: ax.plot([ex[0], q[0]], [ex[1], q[1]], color=col, lw=0.5, alpha=0.6)
    hits[col] = pts
    print(col, {k: sum(1 for kd, _ in pts if kd == k) for k in ("coat", "opaque", "bad", "glass")})
if os.environ.get("MOTOR2"):   # "x,y,z,mx,my,mz": pulley point and shaft direction of one Ø6 x 22 motor driving both heads
    t_ = [float(a) for a in os.environ["MOTOR2"].split(",")]; mp, mm = np.array(t_[:3]), np.array(t_[3:]) / np.linalg.norm(t_[3:])
    tail = mp - mm * 22
    if abs(mm[2]) > 0.9:
        ax.add_patch(plt.Circle(mp[:2], 3.0, fc="#ffb300", ec="k", zorder=5))
    else:
        uu = np.cross([0, 0, 1.0], mm); uu /= np.linalg.norm(uu)
        ax.add_patch(Poly([q[:2] for q in (mp + uu * 3, tail + uu * 3, tail - uu * 3, mp - uu * 3)], closed=True, fc="#ffb300", ec="k", zorder=5))
    for c, azd, eld, col in heads:
        c = np.array(c); az, el = math.radians(azd), math.radians(eld)
        dv = np.array([math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)])
        R = c + dv * (L / 2 - 3.0); ax.plot([mp[0], R[0]], [mp[1], R[1]], color="#d81b60", lw=2.2, zorder=6)
    ax.text(mp[0] + 3.5, mp[1] + 1.5, f"motor\n(z {min(mp[2], tail[2]):.0f}-{max(mp[2], tail[2]):.0f})", fontsize=8.5, zorder=7)
ax.set_xlim(-24, 24); ax.set_ylim(-55, 51); ax.set_xlabel("x (mm, panel)"); ax.set_ylabel("y (mm, panel)")
ax.set_title("1. Plan (parts at z 15 in grey): two heads under\n    the joystick, one low, one high, crossing", loc="left", fontsize=11)
for k, (side, key) in enumerate(((-1, "n"), (1, "p"))):
    a2 = fig.add_subplot(2, 3, 2 + 3 * k if False else (2 if k == 0 else 5)) if False else fig.add_subplot(2, 2, 2 + 2 * k)
    a2.imshow(cm_[key].T, origin="lower", extent=[cm_["ys"][0], cm_["ys"][-1], cm_["zz"][0], cm_["zz"][-1]], cmap="Greens", vmin=0, vmax=3, aspect="equal")
    for col, pts in hits.items():
        P = np.array([q for kd, q in pts if kd == "coat" and q[0] * side > 21.5])
        if len(P): a2.plot(P[:, 1], P[:, 2], ".", color=col, ms=4)
    a2.set_xlim(-55, 51); a2.set_ylim(-2, 38); a2.set_xlabel("y (mm, panel)"); a2.set_ylabel("z (mm)")
    a2.set_title(f"{2 + k}. The {'left (-x)' if side < 0 else 'right (+x)'} side wall from inside; green = glow coat", loc="left", fontsize=11)
fig.text(0.01, 0.985, "Both walls: two small laser heads under the joystick, crossing at different heights", fontsize=14, weight="bold", va="top")
fig.text(0.01, 0.95, "Each head [A] 8 x 8 x 16 (a 405 nm Ø6 x 10 module and two geared wedge prisms), sweep ±24°. Every direction of each sweep lands on the glow coat.\n" +
         os.environ.get("NOTE2", "Each patch about 26 across. The motor (one for both, on one O-ring loop) is not placed yet.").replace("\\n", "\n"), fontsize=10.5, va="top")
fig.subplots_adjust(top=0.84, bottom=0.06, wspace=0.15, hspace=0.3)
fig.savefig(sys.argv[1]); print("wrote", sys.argv[1])
