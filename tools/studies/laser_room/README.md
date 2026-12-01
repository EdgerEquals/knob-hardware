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
