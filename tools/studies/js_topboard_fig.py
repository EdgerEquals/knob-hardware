"""1 Dec, sweep item A7: the joystick top board's length. Plan view (panel frame) of the top board and what is on and under it, from
the cached model: each part's outline is its section at the given z.
  .venv/bin/python ../../tools/studies/js_topboard_fig.py <out.png>   (from cad/knob-param)"""
import os, sys, json
import numpy as np
import pyvista as pv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

idx = json.load(open(os.path.join(".cache-knob", "anim", "index.json")))["parts"]
PY = 40.63   # joystick axis, panel y (place_y)
SHOW = [("joystick: joystick top board", 30.5, "#2e7d32", 1.6), ("vertical board L", 20.0, "#6d4c41", 1.2), ("vertical board R", 20.0, "#6d4c41", 1.2),
        ("joystick: top-board socket", 28.0, "#8d6e63", 1.0), ("joystick: SW1 SKRHADE010 body", 32.0, "#1e88e5", 1.4),
        ("joystick: screen FPC socket", 31.5, "#f57c00", 1.0), ("joystick: guide screw", 31.8, "#455a64", 1.0),
        ("joystick: hold-down spring", 30.5, "#8e24aa", 1.0), ("case", 31.6, "#90a4ae", 0.8)]
fig, ax = plt.subplots(figsize=(11, 8.4), dpi=110)
for key, zc, col, lw in SHOW:
    for n in idx:
        if not n.startswith(key):
            continue
        z = np.load(idx[n]["mesh"]); P, T = z["P"], z["T"]
        s = pv.PolyData(P, np.hstack([np.full((len(T), 1), 3), T]).astype(np.int64)).slice(normal="z", origin=(0, 0, zc))
        if not s.lines.size:
            continue
        Q = s.points
        for a, b in s.lines.reshape(-1, 3)[:, 1:]:
            if Q[a, 1] > 22 and Q[b, 1] > 22:
                ax.plot([Q[a, 0], Q[b, 0]], [Q[a, 1], Q[b, 1]], color=col, lw=lw)
y_now, y_min = PY + 8.17, PY + 6.6
ax.axhspan(y_min, y_now, color="#ff9800", alpha=0.2)
ax.axhline(48.4, color="#6d4c41", ls=":", lw=1)
kw = dict(fontsize=10.5, arrowprops=dict(arrowstyle="-", lw=0.7))
ax.annotate("top board (green): +y end at y 48.8 (axis +8.17)", (0, 48.8), (-21, 52.2), **kw)
ax.annotate("could end about here (axis +6.6): the switch's corner\n+ 0.3 keep-out + the 1.0 shoulder", (-2, y_min), (-21, 43.0), **kw)
ax.annotate("vertical boards (brown) run to y 48.4 [Ed 3 Nov]:\ntheir +y tabs sit 1.2 under the board's end", (16, 47.5), (3.0, 52.2), **kw)
ax.annotate("switch (45°)", (0, 35.3), (-3.2, 33.6), fontsize=10.5)
ax.set_xlim(-22, 24); ax.set_ylim(23, 54); ax.set_aspect("equal")
ax.set_xlabel("x (mm, panel)"); ax.set_ylabel("y (mm, panel; joystick axis at 40.63)")
fig.text(0.01, 0.985, "Joystick top board length (sweep item A7), plan", fontsize=14, weight="bold", va="top")
fig.text(0.01, 0.955, "Orange: the 1.6 mm the board could lose at its +y end. Grey: the case and printed cradle at the shoulders (z 31.6).",
         fontsize=10.5, va="top")
fig.subplots_adjust(top=0.9, bottom=0.08)
fig.savefig(sys.argv[1])
print("wrote", sys.argv[1])
