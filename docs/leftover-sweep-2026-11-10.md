# Leftover sweep (10 Nov 2026, model v0.55)

[Ed 12:05: "check that we haven't got anything left over ... from things we've changed"]. Four read-only sweeps (dial
mechanism; knob, case and assembly code; electronics and the KiCad boards; joystick) plus a scan for parameters nothing reads.
The sweep itself changed nothing; main findings were re-checked by hand (marked ✔). Ed then said yes to the safe part (B, C, D):
see **Done in v0.56** at the end. A (physical) goes to him one item at a time.

## A. Physical leftovers (in a made part or board): Ed's call, one at a time

1. **DONE (v0.57, joystick v0.10, main board v2.1) [Ed 14:44, "A: two springs, hooked from the back"]:** two springs on the joystick's axis at 1.8 N each (same 3.6 N, every tipping safety unchanged), one cross pin, one round Ø3.4 hole per side (`docs/img/js-holddown-options.png`). Ed asked about a pin through the vertical boards instead: once the stack is in, nothing can reach it, and one end of each spring has to be hooked after the joystick (front) and the stack (back) meet.
   Was: **Joystick hold-down spring holes overlap** ✔. The springs sit at y ±1.5 (`cad/joystick-param/jsparam/params.py:308`,
   `spr_xy`), moved from ±3.0 on 2 Nov 13:23 only to make room for the press-spring grub access holes. The grubs went in
   joystick v0.8; the springs stayed. The two Ø3.4 bores per side are 3.0 apart, so each pair is one figure-8 cut-out
   (3.4 × 6.4, 1.6 neck) on main board v2 (KiCad x 110.8–114.2, y 56.17–62.57, and the mirror) and on the joystick top board.
   The jumper's S2/S3 legs were also placed against the old grub line. Fix: springs to y ±2.0 (0.6 web) and move `jmp_y3`,
   or keep the slot.
2. **DONE (v0.58) [Ed, "B: remove it"]:** no collar (`collar_h_mult` 0); the glass fits tight only through the 2.5 plate; case 3.3 g lighter; the coat stays out of the knob hole; `collar_r` still sets the joystick flange's limit. 329 / 329 pass.
   Was: **Knob collar under the faceplate** ✔. A Ø47.4 × 7.5 tube round the knob hole (`case/parts/shell.py:235`,
   `case/params.py:241`, `collar_h_mult` × the corner-screw Ø). Added in v0.1 for the labyrinth and the knob bolts; both
   gone (knob bolts removed 2 Nov, `knob_bolt_n=0`). The glass now runs 10 mm (not the faceplate's 2.5) through a bore with
   0.20 radial air. It also sets the joystick cradle flange's −y edge (`jsparam/params.py:1071`). Fix: `collar_h_mult=0`.
   Related: two hole clearances (`knob_rad_clear` 0.20 built; `knob_hole_clear` 0.4 exported, read by nothing).
3. **KEPT (it is needed) [Ed: "are you sure that grub screw is not needed?"]:** its v0.22b job went with the v0.25 split, but it is the only height adjustment of the dial's lower part, so it sets the Hall bar's gap over H3 (0.30, min 0.29) against about ±0.39 RSS of print stack. The sweep's "lost its job" was wrong on that. Set: up until the dial turns free, then 3/4 turn. Its range (±0.25) is shorter than that stack: open question. **Closed 26 Nov [Ed "A"], v0.59 + main board v2.2:** M2 x 3 running down into a Ø2.4 hole in the board, ±0.50 (`docs/design-notes.md`).
   Was: **Dial detent pedestal grub and its Ø1.6 hole through the main board.** v0.22b job: "turn until the detent spoke just
   lifts off the knob race". The v0.25 dial split removed that ("the train-vs-race stack the pedestal grub was set against
   no longer fights the race"). Left: a ±0.25 height trim before bonding. Fix if unwanted: fixed pedestal, drop the grub,
   tapped hole, board hole (`sp_access_d`) and four rows.
4. **DONE 26 Nov, v0.60 ([A] tidy, reported; `docs/img/hall-rib-root.png`): root at z 3.85, the v0.15 spoke gone, the part +0.08 mm³, margin 2.17x → 2.29x.** Was: **Hall rib root still stepped round the removed thrust cage** ✔ (`tb_on=False` since 2 Nov). r 4.06–4.94 the rib's
   underside stays at z 4.61 (`ha_rib_z_cage`). Run it at z 3.85 like the rest: stiffness 2.17x → 2.29x. The v0.15 Hall
   spoke is now inside the rib bar a 1.1 mm³ sliver; it can go too.
5. **LEFT AS IS [Ed 26 Nov "A"]** (`docs/img/detent-spoke.png`: filling it fits but only takes the in-plane deflection 9.5 → 6.1 µm under the detent's 1.32 N). Was: **Detent spoke step-up** at r 8.7 still clears centring-spring anchor post 2 (gone since v0.31). Harmless.
6. **DONE 26 Nov [Ed "A"], joystick v0.11 + knob v0.61: the flange runs into the side wall; the glow coat stops 0.20 under it (`docs/top-screen-joystick.md`).** Was: **Joystick cradle in the case** takes its height from the v0.8 bead (a 0.42 riser) and its plan from gasket-era rules;
   it leaves a 0.85 slot between the flange and the case's side wall. Unsure; Ed decides whether the flange joins the wall.
7. **LEFT AS IS [Ed 1 Dec "A"]** (`docs/img/js-topboard.png`: it could lose 1.6 at +y, but its end roofs the vertical boards' +y tabs and the strip is spare room on the top board). Was: **Joystick top board length** still from the vertical boards' span + `tb_y_over`; the sockets end at y +2.78, the
   board at +8.17. Unsure (the switch and shoulder may need about +6.6).
8. **DONE 1 Dec, v0.62 [Ed 1 Dec "A": the violet scanner stays, so the coat stays]: the top lip gets no coat on purpose (the top board passes over x ±18.15 and the corner posts take the ends; at most a 0.5 strip would be left, and v0.61 drew it only to cut it all away); the coat's joystick-hole cut starts where the case's does (`z_joy_cut0`); on the bottom lip any strip under 1.0 between two cuts is left off too (`case/params.py` `lip_coat_gaps`), which removes the 0.10 sliver at x 9.6 between the jack-unit post and the link-flex lane. New case row: narrowest bottom-lip strip 6.18 ≥ 1.0. The violet drive itself is open (belt-plane rule, `tools/studies/laser_room/README.md`).** Earlier, ON HOLD 1 Dec [Ed]: the glow coat only matters if a violet light stays. Ed is weighing the options (study `docs/img/laser-scanner-room.png`, `tools/studies/laser_room/`): (1) motors + wedge prisms under the joystick, a 17 x 11 patch on the +x wall only; (2) coils + mirror on a leaf spring (Ed's idea; bench test first); (3) shape-memory wire; (4) piezo strip; (5) a wedge riding on the knob; (6) a fixed pattern splitter; (7) violet LEDs lighting coat patches. If none: drop the dial board's 405 nm diode, the parked scanner and the coat. The red VCSEL power light stays [Ed 1 Dec "A"]; the 12 red ring VCSELs went on 8 Nov (v0.52, RGB LEDs now). Was: **Glow coat** is cut over the whole joystick-hole outline from `z_ledge0` (from before the 4 Nov partial cut); the top
   lip has none. Bottom lip keeps a 0.10 sliver between two cuts.

## B. Model mistakes that can hide a problem (no made part changes)

- **Dial travel ±10.74° is computed from the v0.17 ear detent's radius** ✔ (`interface.py:629-641`): changing any of its
  dead inputs (`bt_rows`, `bt_row_pitch`, `fan_clear`, `bt_ball`) moves the stops, magnets and Hall sensors. Pin it at
  10.7388 [Ed 4 Nov 15:46 kept ±10.74].
- **Glue-gap row compares the loose-side gap with itself** ✔ (`main_knob/checks.py:34`): 0.45 against itself; the band is
  0.20–0.30. Needs a loose-side limit from Ed.
- **Three real caps missing from the board proxy** (C20–C22, skipped as the old 716 driver, `electronics/parts/pcb.py:77-83`).
- **Jack power board → lower board stacks drawn at x ±1.3, not ±11.15** ✔ (`case/parts/shell.py:529` reuses `hx`); their
  keep-outs in both boards' part envelopes are in the wrong place too.
- **BOM / colours:** the dial's lower part matches `r"spring"` ✔ → listed as a bought spring, no print STEP, steel in the
  viewer; the jack lower board listed as jacks; "PCB front parts" matches no BOM rule; the EE-SX1321 listed as the old
  encoder daughterboard; stale descriptions (link flex, spring contacts).
- **`build.py --full` imports the v0.11 board STEP**; the old `kicad/export_pcb_proxy.py` writes the same
  `pcb_proxy.json` the model reads (old board, old frame).
- **KNOWN clash list** still accepts two v0.11/v0.13 clashes (would hide a recurrence).
- **Case preview** reads `parts["back TFT window"]` (not built): `build.py --sub case --preview` should crash.
- The case still reads the old `cad_constraints.json` (v0.18): knob top (still right) and the 716 pads / old rod pad as
  back keep-outs (harmless today).

## C. Superseded files still wired in

- Screen adapter v0.4 (replaced by the Ø12 rod-link board in v0.24) is still in `fab_export.py` BOARDS.
- Joystick daughterboard v0.1/v0.4 pack (standoffs, 1x3 headers) and main board v0.11 pack: both say READY TO QUOTE.
  `docs/manufacturing-pcbway.md:28,35-37` too. Keep `joystick-daughterboard/geom.json` (the model reads it).

## D. Code tidy (no geometry)

- Unread params (scan): interface `z_motor_pinion, hub_gear_min, skirt_clear, det_r_frac, ot_keep_r`; electronics
  `hall_z`; control_dial `carr_steel`; base_drive `fm_ear, saddle_later`; optics `rl_phase_deg`; case `joystick_commit,
  resin_face_rough, finish_front, finish_other, scr_t, scr_below_knob, bz_max, roof_pad, mirror_tilt, cover_rho, rear_clear,
  jack_nut`; assembly `vb_buckle_margin`.
- Dead options: the lever `sl_*` (still read by `stop_blocks()` which returns None), cushions `cu_*` (now broken: TypeError),
  the v0.30 hanger `dt_hang_*`, the ear/fan placement and detent-column search (can raise for a part that doesn't exist),
  cradle pegs, `fm_keepout`, press springs / grubs / inserts / standoffs / 2x5 headers / v0.7 contacts in the joystick,
  the encoder riser, TFT / scanner aliases, PETG seal and ring-magnet branches, `drv_*`.
- Rows that can't fail or test removed parts: "split detent: train centred" (0 ≤ 0), "material under the cup-boss bore",
  "cradle web after the bridge cut" (vs itself), "cover depth" (vs itself), knob bolt tip (0 bolts), "post stands above the
  thread" (inserts), top light strip, two rows on the v0.36 link lane, about 15 case rows equal by construction, and in the
  joystick: FPC vs PCB slot, switch opening in the plate, socket-screw heads / dowels (empty lists), standoff symmetry, and
  the "no removed part" rows. Misnamed: "fan vs detent springs / grubs", "Hall arm / fan vs cradle, detent blocks, track".
- 18 BOM rules match no part; assembly steps back2, feel, feel-strap, feel-pin are empty; `^encoder (daughterboard|header)`
  in step "back".
- Stale text: comments and docstrings for the lever, cushions, thrust carrier, hanger, "springs lifted above the detent
  block" (they are at z 10.5 beside it), "H7B0", "716 strap", AGENTS.md, `docs/top-screen-joystick.md` (no v0.8/v0.9).

## Checked and clean

Main board v2: every hole and cut has its mating part in v0.55 (hold-down spring slots, H1 rod, H2 encoder bearing, M1
relief and tabs, MP1/MP2 posts, J2/J3 legs, 12 LED cut-outs, windows A–E, J4 Tag-Connect); no grub, standoff, dowel, riser
or encoder-slot holes; rule areas current; one single-pad net (RING_DOUT, expected); BOM has no removed parts. Link flex
pin map matches on all three boards. Jack unit and USB-C boards match the model. Built parts: no hanger, stop blocks,
plate-level posts, cushion or compression-spring pockets, thrust groove, cradle track grooves, fan, ears, TFT pocket or
scanner shelf; every case cut-out has a part in or through it; every part sits in exactly one assembly step.

## Done in v0.56 (Ed: "A: yes, do it")

Proof of no change to a made part: every one of the 171 knob parts was snapshotted (volume and box) before and after, and
the only differences are the intended ones (the jack stacks now at x ±11.15 with their keep-outs, and C20–C22 back in the
board's back parts). Check rows: 336 → 331, every remaining value unchanged; 331 / 331 pass, no clashes.

- **B:** travel fixed at 10.7388° [Ed 4 Nov 15:46] (perturbing the old ear's numbers now moves no part; `bt_ball` and
  `fan_r0_frac` still matter, they are the live train balls and the rib's full-width radius); C20–C22 in the proxy (the skip
  only applies with `feel_on`); the stacks' `hx` bug; parts-list and colour rules (the dial's lower part is PA-12, jack lower
  board, stacks, front parts, EE-SX1321, inserts, link flex, spring contacts; joystick rules kept, the viewer colours use them);
  `--full` stops with a message until v2 has a STEP; KNOWN emptied; the case preview no longer needs the TFT window; the case no
  longer reads `cad_constraints.json` (its rod pad comes from the v2 proxy). The glue-gap row is left for Ed (a limit to set).
- **C:** `electronics/kicad/superseded/` holds main PCB v0.11, screen adapter v0.4, joystick daughterboard v0.4 and the v0.16b
  pipeline (README says do not quote; the two old READMEs now say SUPERSEDED). `fab_export.py` no longer builds the adapter.
  `docs/manufacturing-pcbway.md` and `AGENTS.md` updated.
- **D:** removed: unread params (`z_motor_pinion, hub_gear_min, skirt_clear, det_r_frac, ot_keep_r, hall_z, carr_steel, fm_ear,
  joystick_commit, scr_t, scr_below_knob, bz_t, bz_max, roof_pad, cover_rho, rear_clear, jack_nut, vb_buckle_margin, sw_push,
  boss_wall_mult, pcb_margin`), the cushion-magnet option (it no longer built), the never-built cradle pegs, the case's
  unused `press_travel` / `fp_rebate`, under_pcb's unused board-outline import, a switched-off check block. Rows removed:
  "train centred" (0 ≤ 0), "material under the cup-boss bore" (no cup), "boss clears the knob hole" (v0.2 bosses); gated:
  the riser row (now only with the riser) and the knob-bolt tip row (only with bolts). Renamed to what they measure: the
  Hall arm vs cradle, the dial vs detent spring / grub / pedestal, the detent block mount, "cover over the screw head".
  Stale comments and docstrings corrected.
- **Kept on purpose:** code behind the version flags (the lever, stop blocks and v0.30 hanger with `es_on` / `hs_slot` off,
  the v0.16–v0.21 fan, ears and arc detent, the thrust carrier) still rebuilds those versions; parked options keep theirs
  (`feel_on` Q27 with the riser, driver and feel steps; `cc_on`; the scanner and optics); Ed's finish notes
  (`finish_front`, `finish_other`, `resin_face_rough`). The old ear/fan placement still computes the rib's full-width radius.
  The case's section sheet still imports across subs (`build.py --contract` reported that before the sweep too).
- **Joystick model:** tidied on its own branch (see its commit).
