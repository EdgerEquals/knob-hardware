# Violet scanner room study (1 Dec 2026)

Where a Risley scanner (405 nm module + two coreless motors with printed wedge prisms) could sit in the case so that every
direction it can throw lands on the glow coat or an opaque part, never on the clear faceplate, a clear wall or the knob's glass.
Run from `cad/knob-param` with the mesh cache built (`tools/assembly_anim.py cache`) and `ROOM_OUT` set to an output folder:

    ROOM_OUT=/tmp/room/ .venv/bin/python ../../tools/studies/laser_room/occ2.py            # occupancy grid, 0.5 mm, part per cell
    ROOM_OUT=/tmp/room/ .venv/bin/python ../../tools/studies/laser_room/search3.py W H L cone_deg y_min
    ROOM_OUT=/tmp/room/ .venv/bin/python ../../tools/studies/laser_room/fig3.py out.png '{"c":[x,y,z],"az":..,"el":..}' cone_deg title subtitle

The knob turns a full circle (its parts are swept), the dial over ±travel. `search3.py` treats the knob's glass tube as a stop;
the coat map on the walls (`coatmap.npz`, used by the figure) comes from the glow coat mesh. Result: `docs/img/laser-scanner-room.png`.

Small head + remote motor (1 Dec, Ed: "mount the motor wherever we can fit it and use a mechanical linkage to the prism"):
`search3.py 8 8 16 24 -60` for an 8 x 8 x 16 head, then `motor.py` for a Ø6 x 22 geared motor and a belt run beside the best
head (parallel to it, or standing on the board with a twisted belt). Figure: `HEAD_W=8 HEAD_L=16 MOTOR=15,8.5 fig3.py ...` ->
`docs/img/laser-head-belt.png`.

**Correction (1 Dec, evening).** The first runs said only the +x wall could be reached. That was a bug: `cell()` used `int()`,
which truncates toward zero, so rays heading to -x (or -y) ran 0.5 mm further past the wall before the coat test and always
failed it. Fixed (`math.floor`). The mirror image of the +x aim lands fully on the -x wall's coat. `pair3.py`-style search
(`figpair.py`, `docs/img/laser-two-heads.png`): two 8 x 8 x 16 heads under the joystick, +x head at (3.5, 31, 9.25) az 326 el 20,
-x head at (-5.5, 31, 21.25) az 219 el 10, crossing at different heights; each patch about 26 across. The first-pass figure
`laser-scanner-room.png` (motors in the head) predates the fix, so its "only other room" note is not reliable for -x / -y aims.

**One motor for both heads (1 Dec, Ed: "find room for the motor and the belt loop for both heads").** `motor2.py` tries a
Ø6 x 22 geared motor [A] at every free spot and direction, keeps those hidden from the front, at least 0.5 clear of every
part and both heads, with a clear straight belt run from its pulley to each head's prism ring: 673 fits. Picked: hanging
under the joystick top board on a clip, pulley at (6, 39, 6.5), shaft down, body z 6.5 to 28.5; a double pulley drives two
1 mm O-ring belts, 11.6 and 24.5 long. The pulley is 4.9 above the MCU. Figure: `MOTOR2=6,39,6.5,0,0,-1 NOTE2=... figpair.py`
-> `docs/img/laser-two-heads.png`. Not drawn [A]: the gearing inside each head that turns the two prisms at different
speeds from one belt.

**Position change (1 Dec, night): the belts above do not work as drawn.** A round belt stays on only if each run leaves its pulley
in that pulley's plane. `motor2.py` checked clearance, not that. Its runs leave the motor pulley 22.6° and 39.5° out of plane and
the head rings 44.8° and 60.3° out, so both belts would walk off. `motor3.py` / `motor4.py` apply the rule: each groove sits on
the shaft at its ring's height (so the run leaves the motor pulley square), and the run may lean at most TOL degrees out of the
ring's plane. Over the 52 head pairs that light both walls (`m4pairs.sh`, TOL 6, motor axis searched over the sphere and the
axis position on a 1 mm grid), every fit is the same spot: a Ø6 x 19 geared motor tilted 57°, lying in front of the joystick
pocket (y 22 to 26, seen through the faceplate). With `MIN_AX=35 TOL=90` (a worm on a cross shaft inside each head takes the
belt from any side) and `BODY=12` (a plain Ø6 x 12 motor, the worms doing the reduction) there are 416 fits, 257 of them
hidden in the pocket; every hidden one has at least one run 38° or more out of its head's ring plane, so a ring there would not do.
Shortest: motor lying along y under the top board, tip (-8.9, 26.9, 14.9), end (-5.3, 45.3, 11.3), belts 14.4 and 7.2.
Figure: `figbelt.py docs/img/laser-belt-plane.png layouts-belt-plane.json`.
