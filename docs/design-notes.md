# Knob module: design notes (current: CAD v0.18, 1 Nov 2026)

A short summary of the current design. The parametric model in `cad/knob-param/` is the source of truth for
dimensions. Values marked [A] are assumptions that still need checking with calipers or on a prototype.
Renders: `cad/assemblies/knob-stack-v0.18/` (preview, clean section + iso, plan view, `check.json`); v0.17 kept in
`cad/assemblies/knob-stack-v0.17/`. Current-state sheet (knob, joystick, main PCB, 10HP case): `cad/assemblies/state-2026-11-01/sheet.png`.
Top-screen joystick stack: `cad/assemblies/joystick-v0.1/` (see `docs/top-screen-joystick.md`).

## Glass sleeve (Ed, 1 Nov 2026)

The see-through band of the main knob is a bought borosilicate 3.3 tube, not printed PETG. `knob_od` is the measured sleeve OD, nominal **42.0** (the screen still needs at least Ø41.641). Nominal wall **2.15** mm, inside the bought **2.0–2.3** band, so the nominal bore is **Ø37.70** and the thick-wall bore is **Ø37.40**. The cut length is the visible band, **38.95 mm** (z 5.05 to 44.00), not the 20 mm starting guess. Ends are chamfered 0.26 mm for the fire polish.

Printed caps glue into that bore on one datum. The spigot is fitted to the minor bore, **Ø36.80** = (ID − 0.50 ovality) / 2 − 0.20, so the tight axis is **0.20 mm** of glue and the loose axis is **0.45 mm** (0.20 + ovality/2). A round tube at the measured ID would use **0.25 mm**, inside the 0.20–0.30 band; the oval is what opens the loose side. The lower cap carries the 54T ring and the bottom thrust race; a clear land outside a 1 mm nylon hoop is the light path up into the glass (0.15 mm of clear entry at the race). The upper cap stays inside the bore: it carries the 45° race and does not cover the glass top face. That rim stays bare so the light leaves the wall and enters the dial above it. Both plugs enter 4.30 mm. The land under the groove stays **1.00 mm**.

The 12 VCSELs and 12 RGB LEDs sit on the **back** of the main PCB and fire up through holes on the thrust pitch (r 19.79), in the gaps between the balls. The clear race stays part of the cradle, flat on the PCB front, with no pockets. Land under the balls stays 1.00 mm. Two VCSEL holes, about 86° and 278° (nearly opposite), take a hollow clear pin: the bore is the Ø0.62 aperture, so those two still emit. 86° is a round fit (hole Ø1.71), 278° is a radial slot 2.57 mm long. The other 22 holes are open at Ø0.62. `em_reverse` and `em_holes` are in `cad_constraints.json`. KiCad is not edited. The race annulus is only 2.2 mm wide, so the material beside a pin hole is 0.24 mm, under the 0.5 mm SLA feature floor.

The tube has to absorb OD ±0.6, wall ±0.2 and 0.5 mm ovality. Stacked, the bore can be **Ø36.20**. That still clears the ring tips (Ø34.79, 0.71 mm radially, against a Ø36.50 skirt on the old printed knob) and the cans inside the sleeve (outermost r 16.75). The lower cap flange is still the measured OD, so on the oval minor axis (Ø41.50) that flange stands 0.25 mm proud of the glass, and that minor axis is 0.14 mm under the screen minimum.

Case opening, from `cad_constraints.json`: nominal hole **Ø42.80** (`knob_od` + 2 × 0.40). If the plate is cut before the tube is measured, the hole has to clear OD + 0.6, **Ø43.40**. The old hole was Ø42.45. A collar or seal on this OD has to live with ±0.6 mm and 0.5 mm ovality; nothing in this tree is a seal. The joystick carrier, still on the old place, loses the 0.175 mm of radius and is about **0.10 mm** off the knob instead of 0.275 mm.

## Faceplate (Ed)

`knob_proud = 18.0` mm is the height of the knob screen top above the faceplate front. The screen top is `z_glass`
(56.8). The faceplate front is **38.8 mm** above the main-PCB front (z = 0). Thickness is **2.5 mm**, the case
resin wall, so the back face is at 36.3. Both are in `cad_constraints.json` (`faceplate_z`, `faceplate_t`) for
`sub/case-v01`. The knob shell top stays at 52.5, which is 13.7 mm above the plate.

The old layout constant put the panel front at 20.2. This plate is 18.6 mm further from the PCB. On joystick
v0.4 the plate was derived at 45.98 (bezel under a screen 5 mm below the knob shell). Measured to the screen
top, that plate left the glass 10.82 mm proud. The new plate is **7.18 mm closer to the PCB** than that one.

Joystick v0.1 in this tree follows the plate: screen top 38.8, daughterboard at 27.10 (was 8.5). The soldered
J2 socket stays the 8.5 mm FG part. A printed extender of 18.6 mm fills up to the board, and the stem keeps
its 1.35 mm of air under the carrier. Hold-down springs grow from about 42 mm to about **60 mm**.

The 35 mm standoff does not fit the new plate. Joystick v0.4 raises the daughterboard on four **XHHD DTTZ3033**
male-female standoffs, hex H3 × M2 × **35+4**, LCSC C50377642. The 35 mm body is the riser. Keeping the same
1.28 mm of air under the carrier, the body has to be **27.82 mm**. The 35 mm part is 7.18 mm too long: the
stem would stand 5.9 mm through the carrier. A 30 mm body is still about 2.2 mm long. The Samtec TSW-103-20-T-S
mating pin (25.91 mm) enters the 11 mm H11 socket by 4.45 mm at a 35 mm riser, which is inside the 3.5–6.5 mm
window, and by 11.63 mm at 27.82 mm, which is not. The 35 mm body and the -20 pin are a pair. No replacement
catalogue number is assigned here. The main PCB was not edited.

## Low noise: fixed-frequency supplies (Ed, 8 Nov 2026)

[Ed 15:45 asked for a noise sweep; Q39 = A at 15:59]. Write-up and ranking: `docs/noise-sweep-2026-11-08.md`,
`docs/img/noise-sweep.png`.
- Every buck in the module is a **TPS62933F** (forced continuous: fixed frequency at every load, no light-load bursts),
  LCSC C5219272: the jack board's 3.3 V (U6, swapped from the TPS62933DRLR, same footprint) and board L's 5 V and 3.3 V.
- Switching frequencies about 1-2 MHz, "well out of the audio band" (50-100 x 20 kHz), and set apart so no two
  converters or their harmonics meet within the audio band (the boost's 600 kHz x 2 = the jack 3.3 V's 1.2 MHz today);
  values with step 3. The 1220's PWM at 100 kHz.
- **Q38 = A [Ed 16:04]:** board L makes 5 V and 3.3 V with two TPS62933F bucks, both straight from 15 V; the 3.3 V always on,
  the 5 V switched by the H743 (5V_EN). The motor's and the LEDs' noise on 5 V never rides into the 3.3 V.
- **Q40 = A [Ed 16:07]:** the H743 measures against a **TI REF3430 3.0 V reference** on VREF+ (LCSC C2156866), not the
  3.3 V supply. CV in reads ±12 V as 0.23-2.95 V (11.3k feedback); audio out x -3.32 (still ±5 V); audio in x -0.28 round VMID.
  The firmware reads the 3.3 V through the VBAT channel to correct the Halls, ladder and NTC (they stay on the 3.3 V).
- **Q41 = A [Ed 16:11]:** link flex pin 24 is **AGND_SENSE**, the jack lower board's analog ground (one 0R tie at its TLV9064),
  read by the H743's ADC2 at the same instant as ADC1 reads a CV in or the audio in, and subtracted. Flex grounds 8 → 7.
- **Q42 = A [Ed 16:35, "remove or rearrange things so that we don't have the problem"]:** the jack unit has two grounds.
  **QGND** (the sleeves, the DAC, its reference and VMID, the audio output's reference) runs on its own stack pins (2 in the
  first stacks, 2 in the second) and meets **GND** (USB-C, eFuse, posts, boost, OLED, flex) at one 0R on the lower board, so no
  supply current flows between the sleeves and the CV circuits. Flex pin 24 carries QGND (Q41's sense line). No parts added.
- **Q43 = A [Ed 18:58]:** the rod link (the dial's 5 V and data on the rod, the brass tube the return) is a bias tee at each end:
  DC through a choke, a Manchester code at MHz through a capacitor, a fast comparator to receive. The dial's draw stays steady, so
  nothing on the 5 V follows the data. Dial end on the fixed rod-link board (room measured); main end on TIM1 (PA10, PE11).

## Violet scanner drive and the glow coat, v0.62 (Ed, 1 Dec 2026)

Ed 1 Dec "A": the violet light stays (two small Risley heads under the joystick, one motor), so the glow coat stays and sweep A8
is done in v0.62: no top-lip coat (the top board's pass and the corner posts leave at most a 0.5 strip), the coat's joystick cut
starts where the case's does, and no bottom-lip strip under 1.0 between cuts (the 0.10 sliver at x 9.6 goes).
Position change the same night: the 1 Dec belt runs (`docs/img/laser-two-heads.png`) leave the pulleys 23° to 60° out of plane,
so round belts would walk off. With the belt-plane rule (`docs/img/laser-belt-plane.png`): A, a worm in each head, lets a plain
Ø6 x 12 motor hide in the joystick pocket; B, a belt ring round each head, has one motor spot only, tilted 57° in front of the
pocket and seen through the faceplate. The heads and motor are not in the model until Ed picks.

## Leftover sweep A4-A6, v0.60 and v0.61 (26 Nov 2026)

v0.60 ([A] tidy, A4): the Hall arm rib's root runs at z 3.85 like the rest (no thrust cage since 2 Nov); the v0.15 spoke inside
the rib goes. The dial's lower part gains 0.08 mm³; rib margin 2.17x → 2.29x (`docs/img/hall-rib-root.png`). A5 [Ed "A"]: the
detent spoke's step-up stays (`docs/img/detent-spoke.png`). v0.61 [Ed "A", A6]: joystick v0.11, the printed cradle's flange
runs into the case side wall (no 0.85 notch); the glow coat stops 0.20 under it (`docs/top-screen-joystick.md`).

## Pedestal grub travel, v0.59 and main board v2.2 (Ed, 26 Nov 2026)

The pedestal grub is the only trim on the Hall bar's gap over H3 before the dish is bonded, and the untrimmed print stack under
it is about ±0.39 RSS [A]; it only moved ±0.25 (stopped on the board below, out of thread above in the 3.5 plate). [Ed 26 Nov,
"A"]: the main board's key hole becomes a Ø2.4 clearance hole so the grub runs down into the board: M2 x 3 (was M2 x 2), pocket
2.0 deep (was 1.5), block 0.5 off its floor (was 0.25): **±0.50**, 1.5 of thread and 1.0 of guide at every setting. The hole and
grub sit at r 13.1 (was 13.5) on the detent line, so the hole keeps 0.25 from the OLED tracks; no track moved
(`v2/grub_hole_v022.py`, DRC 0 / 0, pack v2.2). Picture: `docs/img/pedestal-grub-travel.png`. Ed's alternative, the plate raised
round the grub, was looked at first: the block would need taller walls round it and only its inside has room (outside 0.45 to
the detent block, the ends 0.6 and 1.1 to the swept Hall spoke and idler pinion 2; `docs/img/pedestal-room.png`). **Tight:**
±0.50 against ±0.39 is 0.11 spare, the most a 3.5 plate gives with 1.5 of thread and 1.0 of guide.

## Leftover sweep, v0.56 and v0.57 (Ed, 10 Nov 2026)

`docs/leftover-sweep-2026-11-10.md`. v0.56: the safe fixes (model mistakes, superseded boards archived in
`electronics/kicad/superseded/`, dead code and checks; no made part changed). v0.57: joystick v0.10, two hold-down springs on
the axis (1.8 N each) through one round hole per side in main board v2.1 (`docs/top-screen-joystick.md`, v0.10). v0.58: no knob collar under the faceplate (the glass's tight fit is the 2.5 plate only).

## Hall arm rib slopes past the spring column, v0.55 (Ed, 10 Nov 2026)

[Ed 11:23 asked whether the arm holding the springs' pin needs to be so long and stand past where the springs join it; then
chose A, the taper]. Picture: `docs/img/hall-arm-rib.png` (`tools/studies/hall_arm_rib_fig.py`).
- **Length stays.** The arm runs to r 16.7 for the five Hall magnets (r 5.7-15.7, the outer one as far out as the knob ring
  allows). The centring springs only use it at the column, r 8.
- **Height past the column goes.** The rib's top stays at z 9.0 to r 9.4 (0.2 past the column), then slopes straight down to
  the magnet bar's top, z 5.9, at the tip (`ha_rib_taper`). The full height was there for the 2 N in-plane stiffness check,
  and its outer part added little (bending is largest at the root): margin 2.19x -> 2.17x (2x rule), 58 mm³ of PA-12 off the
  arm's tip. Nothing else on the arm changes. 336 / 336 gap checks pass, no clashes.

## Main board routed (9 Nov 2026)

KiCad DRC 0 / 0 on 6 layers (`docs/img/main-board-routed.png`; plan notes in `docs/main-board-pass-plan-2026-11-07.md`, step 3).
Laid before the router, locked: the link flex's ribbon [Ed 09:31 "Y"] with each flex pad's stub to its own via, VSYS on In2,
the USB pair, and an escape via for each chip pin or filter pad the router could not reach [Ed 16:4x "A"]. Then Freerouting
1.9.0 with ground left to the planes, and `electronics/kicad/patch_router.py` for the last few. The slow I2C / MIDI / interrupt
lines left their ribbon and go round on the inner layers (100-160 mm) [A]; the analog lines keep their In3 ribbon.
Model v0.54 checks the routed board: its parts on both faces, holes and rod pad come from `export_proxy.py`; 336 / 336 gap
checks pass, no clashes.

## Main board: 6 layers (Ed, 9 Nov 2026, Q45)

[Ed 9 Nov 09:24 "B"]. Picture: `docs/img/layers-q45.png`. Routing trials of the first placement (Freerouting 1.9.0, 12 passes,
ground left to the planes): 4 layers left 41 connections, 6 layers with two ground planes 27 (8 of each are ground pads still
without a via). Stack: **front, In1 ground, In2, In3, In4 ground, back**; the analog lines run between two grounds. The tight
spot either way is the link flex's lines going up the 2.5 mm strip beside window D. [C] PCBWay prices it in the pre-quote.

## Ring lights v0.53: 12, turned along the ring (Ed, 8 Nov 2026, Q44)

[Ed 19:37 "12"]. Picture: `docs/img/ring-pads-q44.png`. Found while setting up the main board's placement: the SK6812MINI-E's
leads leave its two short ends, so its pads sit 2.0-3.4 mm out from its centre along the 3.2 mm body (Keebio-Parts, MIT, and
marbastlib, CERN-OHL-P, agree [S]). Along the radius (v0.52) the outer pads landed in windows A, B, C, E or off the board edge at 3
and 9 o'clock (36 of 96).
- **12 SK6812MINI-E every 30°**, the body turned along the ring, in **3.0 × 3.4 cut-outs** (radial × tangential), the first at 15° in the
  mechanism frame (`em_n` 6, `em_phase` 15), so the panel's 3 and 9 o'clock fall in the middle of a web (the side tracks past
  window D go there). Every pad on the board, 3.1 mm between neighbours.
- Webs between cut-outs 6.21 mm (were 1.76): the ~40 tracks that cross the ring get room on the inner layers.
- The pegs turn with the cut-outs: 10 light pegs 3.00 wide in 3.40, sites 1 and 7 locate (0.1 a side tangentially).
- Full white is 0.43 A on the ring's 5 V (12 x 36 mA [S]).
- Checks v0.53: 335 / 335, 0 unexpected clashes.

## Ring lights v0.52 (Ed, 8 Nov 2026)

[Ed 13:35-14:02]. Picture: `docs/img/race-section-v052-led.png` (cut through an LED site).
- **24 SK6812MINI-E** (reverse-mount RGB, LCSC C5149201) every 15° on r 19.84, soldered on the main board's back with the body
  recessed in a **3.4 × 3.0 cut-out** (radial × tangential) [A: from the body + 0.1 a side; set from the maker's footprint drawing].
  Lens 0.71 under the board front [A: leads halfway up]. One data line through the chain; brightness capped in firmware.
- **The race floor is solid** clear resin (no light bores). A **clear peg** (0.5 deep) hangs from the race into every cut-out, 0.21 over
  the LED's lens: it carries each LED's light up into the race. Sites 1 and 13 (opposite) are the **locating pegs**: 0.1 a side
  tangentially, so they stop the race turning; the other 22 are 0.2 clear all round. The encoder bearing still centres the cradle.
  The two hollow pins and their board holes are gone.
- Board left between neighbouring cut-outs: 1.76 mm (2-3 tracks cross the ring through each web).
- Tight: at 6 o'clock the cut-out's outer edge is 0.06 short of the clear OLED's edge on the board (no clash; the OLED rests on board
  beyond it). A 7.5° phase shift of the ring would open that up, if wanted at placement.
- **The red VCSEL** is the **power light**: board front at (0.6, 25.6), 12 o'clock above the knob, straight up through the clear case;
  a frosted (matte) disc printed on the case's inside face over it is the dot [A, case print feature].
- The MCU in the model is now the STM32H743VIT6 (Q33 = A), same LQFP100 body.
- Checks v0.52: 335 / 335, 0 unexpected clashes.

## Thrust race v0.51 (Ed, 8 Nov 2026)

Supersedes the Ø2 figures below. [Ed 13:18 / 13:26] smaller balls, since all three kinds are sold at the smaller size, and the clear
race widened into the room it has (studies: `tools/studies/race_envelope.py`, `race_widen_sketch.py`; pictures
`docs/img/race-section-v050.png` → `race-section-v051.png`, `race-widen-proposal.png`).
- **Balls:** 40 load balls Ø1.5 316 stainless (123bearing BA-1.50-316-INOX [S]), 4 Grade 25 ruby Ø1.5 (Thermo Scientific via Fisher,
  US$66.50 / 5 [S]), 44 glass spacers Cospheric precision soda-lime 1.21 ±0.02 (1 g ≈ 400, US$282.08 [S]). Precision glass now:
  at this size sieved glass will not hold the window. 44 pairs on r 19.84.
- **Knob's track** (the cap groove): 0.35 / 0.36 a side beside the groove (was 0.10 / 0.11).
- **Clear race** (bottom track, in the cradle): floor under the groove **1.20** (was 1.00; the ball sits lower and the knob drops
  0.05). Foot **r 17.5-21.2** (3.7 wide, was 2.2), flat top 0.3 under the knob instead of knife edges up to the ball equator.
  Nearest: encoder bearing 0.50, knob parts and case 0.32, clear OLED 0.38.
- Tried and not taken: a 2 mm floor with Ø2 balls. The knob would rise 1 mm and the idler caps meet the control dial's detent arm
  (0.028 mm spare); it would need the control dial raised too.
- Checks v0.51: 334 / 334, 0 unexpected clashes. Race web beside the two pin holes 0.24 → 0.99; detent arm slack 0.328 → 0.377.

## Bottom thrust land (Ed, 1 Nov 2026)

The face under the Ø2 load balls is clear resin (UTR-8100), not an insert, so the laser still comes up through it.
`ot_land_min = 1.0` is the resin from the PCB front to the bottom of the groove. It was **0.95 mm** (ball centre at
`skirt_gap` 2.0, groove radius 1.05). The ball equator stays on the knob underside, so the underside moves to **2.05**
and the land is **1.00 mm**. Apex `hb_mid` 3.50 → 3.55, ring top 5.00 → 5.05, pinion band up 0.05. Radial ring wall
stays 2.20 and the cradle clearance stays 0.5.

## v0.18 gear train (Ed, 1 Nov 2026)

PCBWay makes the parts: MJF PA-12 for every gear, SLA clear resin for the caps. The Kingtech 1.39" screen is unchanged in this pass, so the knob stays **Ø41.65**.

- **All gears are nylon** (PA-12 MJF). The two motor pinions keep the Tempero 0.5M-12T and RW m0.6 14T tooth forms, printed rather than bought in brass. Spur backlash is 0.10 mm total, split half on each member. Herringbone backlash is 0.10 mm shared.
- **25° herringbone**, normal module **0.67 mm** (the coarsest that still clears the 1220, keeps a 12-tooth pinion, and a ≥1.0 mm ring wall). Transverse module 0.739. Normal pressure angle 20°. Stub addendum 0.80 so the 12T tip stays above the MJF floor. Internal ring **51T**, split into two axial halves with a 0.40 mm gap at the apex (z 3.5); a herringbone cannot drop in axially. Pinion tip thickness **0.626 mm** (floor 0.50). Ring wall **1.14 mm**. Virtual teeth 16.1; the floor Ed set is 12, and 12 meets it. MJF ±0.25 mm is larger than the 0.10 backlash, so the mesh is tuned on the part.
- **Centres.** Encoder / idler centre distance **14.42 mm** (was 15.25, the KiCad H2 press). Skirt ID Ø36.63. The committed STEP's H2 is drilled at the new axis in `--full` only; the KiCad board still has the old hole.
- **Feel train.** Nylon 12T m0.5 × printed 44T m0.5 on the 150° idler, then 51/12. Overall **(44/12)×(51/12) = 15.58:1**. The 716 stays shaft-down; the pinion is under the PCB. Thinnest nylon spur tip **0.384 mm** (the 12T; floor 0.30).
- **Hub.** Nylon 14T m0.6 × 22T, ratio **1.571**, centre distance 10.80 against the KiCad motor at 10.75 (0.05 mm tight, inside the 0.10 backlash). Tip Ø9.36 on the pinion, Ø14.16 on the hub gear.
- **Axial load** stays on the flat outer thrust race. The pinions locate the knob radially.
- **Clear resin caps** (PCBWay UTR-8100), separate prints, stepped Fresnel rings (disk 0.40 mm, up to 3 rings 0.16 mm high by 0.42 mm wide). They press or snap on a free face or hub. The model leaves 0.04 mm radial and 0.02 mm axial so the press is not a clash. Nearest cap-to-neighbour gap **0.43 mm** (feel-pinion cap vs the 44T).

| Gear | Teeth | Tip Ø | Shaft / pin | Cap |
| --- | --- | --- | --- | --- |
| Hub gear | 22T m0.6 straight | 14.16 | dial tube, bore Ø8.62 | no — the top face is the knob web |
| Motor pinion | 14T m0.6 straight, nylon | 9.36 | Ø3 with a flat (1220) | no — 0.50 mm under the web, less than a cap plus 0.30 clearance |
| Internal ring | 51T 25° herringbone, two halves | 36.63 inner | — | no — the knob body sits on the top face |
| Encoder pinion | 12T 25° herringbone | 9.94 | Ø2 shaft | yes, Ø6.70 on a Ø2.7 pip on the top face |
| Idler 1 | 12T 25° herringbone | 9.94 | Ø1.5 pin, head Ø3.5×0.5 | yes, Ø6.70, bore clears the head |
| Idler 2 (compound small gear) | 12T 25° herringbone | 9.94 | same pin | yes, Ø6.70 |
| Compound spur | 44T m0.5 | 22.80 | Ø1.5 pin | no — 0.30 mm to the PCB parts above and to the encoder rim below |
| Feel pinion | 12T m0.5 straight, nylon | 6.80 | Ø2 shaft | yes, Ø4.35 on the free underside |

Eight toothed wheels. Four take a cap. The two Risley motors are not in this pass; their caps are the wedge prisms in the optics round.

## v0.17 changes (Ed, 1 Nov 2026)

Ed's markup of the v0.16b plan (yellow) was the skinny cradle around the top gears. The cuts below only open those ligaments.

- **Lip wall 1.2 mm** [Ed], three 0.4 mm nozzle lines, thickened outward. Knob OD derives to **Ø41.65** (minimum 41.641). Far-side wall 1.205, wall outside the COF-bend pocket 1.205, near side 2.24. A check requires printed lip walls ≥ 1.0 mm.
- The bottom ring stays **75T** [Ed: clear the existing ring; the encoder stays on the H2 press]. The extra OD is skirt wall (2.58 mm from tip to OD). Skirt ID Ø36.50.
- **Dial travel ±10°** at the detents [Ed]. The hard stop is derived a ball-bore-play past that: **±10.61°**. Hall curvature follows: g = 1.06 °/mm, radial pitch stays 2.5, magnet radii 6.6–16.6. Poles stay N/S/N/S/N. Middle sensor stays the TMAG5273A2, the other four TMAG5253BA3. Fields still pass: TMAG5253 peak |Bz| 46.0 mT (≤ 72), TMAG5273 worst axis 83.9 mT (≤ 119.7), angle noise 0.004° rms.
- **Cushion magnets removed.** Spring-ball detents latch at the centre and at both ends. They sit inboard of the pinion tips (r 9.45, ±40° from the Hall arm): at ±10° the old fan-wing seat between the Hall window and the pinions has no overlap. Hard stops kept.
- **Hall-arm rib** [Ed]: width 3.0 at the hub to 5.2 at the hammerhead (r 13.85), on to r 17. Top at the lever top (z 6.8). Bottom stays z 4.6 over the thrust cage and drops to z 3.8 beyond r 4.95. In-plane tip deflection under 2 N at r 15.5, PA12 E 1.7 GPa: **0.060 mm** (limit 0.07).
- **Cradle:** no big cut. The ligaments where the 54° and 150° idler pockets break the OD are opened at the narrowest point with R0.5 fillets, leaving a 1.2 mm web round each pin. The feel pinion is no longer in that plane (it moved under the PCB), so that bridge went away with the pocket. The Hall window is one smooth offset of the swept bar, even clearance, not the old stepped zig-zag.
- **Outer thrust** [Ed]: flat horizontal race, no 45° faces. Ø1.5 steel balls on r 19.54, between a torus groove in the skirt underside and a carrier printed as part of the cradle (located on the centre-tube clamp and the existing encoder Ø5 press; no new PCB holes). The carrier skips 124–137°, the C20–C22/U20 keep-out. Floor under the seat is 1.0 mm. Radial land in the skirt wall is **0.51 mm** — see open items. The 45° cone race between knob and dial is unchanged; this race takes the vertical clamp load, and the pinions locate the knob radially.
- **Screen carrier** [Ed]: the Ø2×1 magnet and steel disc are two Ø3×1 N52 magnets facing each other (attracting), one in the carrier and one in the dial shoulder, at 90°, opposite the Ø1 pin at 270°. Stray field at H3 is 0.016 mT.
- **Feel second stage** [Ed] (left out since v0.49, Q27), no extra shaft. The 716 stays at 102°, shaft down. The 150° idler (the one away from the 1220) is a compound gear: its 14T stays in the 75T ring, and a printed 32T m0.5 gear on the same pin, under the PCB, is driven by a **KHK DS0.5-15** POM pinion (Duracon, bore Ø2, face 3, hub Ø4.5×4). Brass alternate: KHK BSS0.5-15A, bore Ø3. Overall ratio **(32/15)×(75/14) = 11.43:1**. Centre distance is 0.015 mm tight of nominal, inside the tooth-backlash relief. The 716 shaft stick-out to the bottom of the pinion is **12.2 mm**.
- **Encoder:** (v0.49: back on the main board, no riser, Q27) the compound gear occupies the old disc depth, so the disc and the EE-SX1321 drop **3.6 mm**. The sensor sits on a small daughterboard (0.8 mm) on a header and two standoffs. CAD proxy only. KiCad is not done: see open items.

## v0.16b changes (Ed, 1 Nov 2026)
- **Relative knob-vs-dial sensor removed** (duplicate of the encoder + Hall row): no ring magnet in the knob, no
  TMAG5273 board or pocket in the dial. The code is kept behind `rel_sensor` (False).
- **Middle Hall-row sensor (H3) is now a 3D TMAG5273A2** (SOT-23-6), the other four stay TMAG5253. Pitch 2.5 kept.
- **Hall magnets alternate N/S/N/S/N** (`hv_pol`, face down toward the sensors).
- The SOT-23-6 is 1.45 tall against 0.4 for the X2SON, so the magnet bar went up 0.15 (faces at z 1.75):
  0.30 air gap over the TMAG5273, 1.35 over the TMAG5253s.
- Fields: TMAG5253 peak |Bz| 45.7 mT (57% of ±80; was 57.6). TMAG5273 at a 1.10 element gap: |Bz| ≤ 83.6,
  |Bx|,|By| ≤ 29.0 mT. That saturates the ±80 mT A1, so the **A2 (±133 mT)** is specified (63%).
  Angle noise is still 0.002° rms worst case.

## Product
- A standalone motorised-knob MIDI + CV controller in Eurorack, **10HP** (50.5 mm), one knob unit in the upper
  half of the 3U panel. It grows into a node of a larger system later (rear bus + clock connector reserved).
- Panel, top to bottom: the top screen on its joystick carrier, then the dial (bezel/control dial around the big
  motorised knob, a round screen in the centre), then a clear layered optical panel with a 2.0" 320×240 IPS TFT
  mounted on the main PCB behind it (air gap, not bonded), then three stereo jacks and a USB-C in one row.
- Jacks (Thonkiconn stereo): J1 tip dial CV out / ring bezel CV out; J2 tip CV in (the motor follows it) / ring
  gate out (button); J3 tip motor-voice audio in / ring motor-texture audio out. No jack switches role.
- USB-C carries MIDI and PD power (9–15 V negotiated). Dual input with the Eurorack bus (the bus has priority
  when racked), ±12 V generated for CV on USB power, and USB ground isolation away from the audio path.
- Optical panel: a laminate (AR glass, etched mask, phosphor zones) edge-lit by recessed 365 nm UV LEDs, driven
  by linear constant-current (no PWM). The screens show an *analogy* of the parameter being changed.

## Motor, feel and sensing
- **v0.49 [Ed 6 Nov 19:33, Q27 = A]: no feel motor.** Danny's bench test of the motors (6 Nov): the 1220 coreless has very
  little backlash, just enough that the encoder sees the hand's direction inside it before the motor takes over, and the hand does
  not feel it because pushing the dial takes a little effort anyway. The cheaper N30 has much more and would need the feel motor.
  So the 716, its open saddle, its pinion and the 39T compound gear are left out; the model keeps them behind `feel_on` (False;
  True brings them back, e.g. with the N30). Idler 1 is a plain idler again. The EE-SX1321 is back on the main board's back as on
  main PCB v0.11 [Ed 19:42], no riser board or header. The back keeps its v0.48 depth (`rear_hold`, Q28 [Ed 7 Nov] = B). The KiCad main board still has M2 / U20 / C20-C22 until the main-board pass regenerates it
  (`design.py` already follows `feel_on`).
- **Main motor:** a 1220 coreless planetary (N30 as a parameter swap), offset from the dial axis and soldered to
  the main PCB by its tabs. Its 19T pinion drives the 24T knob hub gear (m0.5, ratio 1.263).
  The design is motor-agnostic: the encoder reads the dial, not the motor, and boot calibration learns
  backlash and speed as ratios.
- **Electronic clutch (no mechanical slip clutch):** the motor assists the direction the hand moves, using
  the encoder plus gearbox backlash, so the hand can lead. Current sensing plus a thermal probe drop it to
  freewheel on a sustained stall, and the screen says why.
- **Motor voice:** a switchable mode in which audio is modulated onto the motor drive and recorded back through
  back-EMF sensing and a contact mic. A bypassable filter keeps the normal mode quiet.
- **Feel motor (v0.16; left out since v0.49, `feel_on`):** a 716 coreless, axial and inverted (shaft down) inside the base cradle at 102°,
  between the bottom-ring idlers at 54° and 150°. It has its own 22T pinion into the 75T bottom internal ring
  (ratio 3.41). It is held by an **open saddle clamp**: an inboard seat (2 bands + spine onto a cradle rib) and an
  outboard strap (2 × 1.2 mm C-bands, ears + M1 screw). Most of the can stays open for airflow.
- **Position encoder:** a 14T pinion in the bottom ring drives a shaft (2 × F682ZZ) through the PCB to a plain
  disc with a vertical slotted rim, read by an Omron **EE-SX1321** on the PCB back (main PCB v0.11, 1 Nov 2026; it
  replaces the discontinued EE-SX1131). The old big-gear rim teeth were removed in v0.16 because nothing meshed with them.
  - EE-SX1321 (datasheet): body 5.1 × 4 × 4, slot 2.0 ±0.2 wide and 2.8 deep, optical axis 1.0 below the open face, two
    0.3 × 1.0 detector apertures 0.8 apart along the slot. Pins: 1 anode, 2 + 3 cathode, 4 E2, 5 E1, 6 collector
    (common). Net map: 1 ENC_LED (220R to 3V3, IF ≈ 10 mA), 2/3 GND, 6 +3V3, 5 ENC_A, 4 ENC_B (10k loads to GND).
  - Fit: the 1.2 rim sits in the 2.0 slot with 0.4 a side (0.3 at the slot's −0.2 tolerance), its tip 0.6 short of the
    slot floor; 119 windows at 1.067 pitch put the 0.8 aperture spacing at 3/4 period (quadrature). The disc face
    clears the sensor's open face by 0.30. The model uses the 1321 body (`under_pcb` `sens.body_x` 5.1).

## Stack (centre)
- **Fixed centre:** a brass 5×3 stock tube on the dial axis, knurled at the dial end. A printed square flange
  is bonded to the PCB. An M1.6 rod with a sleeve and nuts down the middle is the **centre bolt**: it clamps the
  stack (adapter board → tube → PCB).
- **Rod VBUS pad (v0.16):** the bottom nut clamps straight onto an enlarged B.Cu pad, Ø11.48 sized from the
  clearances in the model. There is no washer. In KiCad (main PCB v0.11, H1 B.Cu ring).
- **Dial-centre link:** one PTFE wire down the tube carries power and data (single-wire, LIN/1-Wire style),
  with the brass tube as the ground return. A CH32V003 on the adapter board behind the centre screen splits
  them. No slip ring, no wireless.
- **Adapter cup removed (v0.16):** the centre bolt clamps the adapter board directly. The board doubles as the
  dial's up-stop with 0.3 mm of free lift. The 45° ball race carries the knob's up-load into the dial. The race
  and hub did not move.

## Knob size (v0.16)
- The knob grows only as much as it has to: it must clear the AMOLED FPC/COF bend and leave a printable lip wall
  of **0.8 mm (2 × 0.4 nozzle lines)** all round.
  - Minimum Ø40.841, rounded up to **Ø40.85**.
  - The bottom ring goes 73T → **75T**.
- The screen sits 0.515 mm off-centre to balance the walls.
  - Lip wall: 0.805 far side, 0.805 outside the bend pocket, 1.84 near side.
  - The lip is a **closed ring**. The bend sits in a blind pocket that is open to the top.

## Screen carrier cartridge (v0.16)
- The centre screen and carrier lift out as one cartridge.
- Location: a Ø1 locating pin at 270°.
- Hold-down: a Ø2×1 N52 magnet in the dial at 90° (r 15) pulls on a Ø2×0.5 steel disc in the carrier.
- Removal: a suction cup.
- v0.16b: with the dial TMAG5273 gone, the nearest 3D sensor is H3 on the PCB, about 50 mm away. The stray field
  there is 0.004 mT, which is negligible.

## Control dial: Hall arm, detents, centring (v0.16)
- **Travel:** ±5°, latching. Overtravel of 0.5° runs onto magnet cushions, so the hard stop is at ±5.5°.
- **Hall vernier:** the arm comes straight off the dial hub through a wide cradle window.
  - 5 magnets (N/S/N/S/N) over 4 TMAG5253 + 1 TMAG5273A2 (middle, H3) on the PCB at **2.5 mm pitch**, r 6.6–16.6.
  - Peak field 45.7 mT against ±80 mT at the TMAG5253s; 83.6 mT against ±133 mT at the TMAG5273A2 (v0.16b).
- **Fan:** the arm widens into a sector toward the perimeter (r 13.85–17.25, ±38°). This spreads the detents.
- **Detents:** two top-loaded spring-ball detents at ±26.8° from the arm (r 15.55). Each is a Ø1.5 ball,
  a 1.4×3 spring (0.8 preload) and an M2×2 grub screw (±0.6 adjustment). They sit in bosses bridged over the fan
  and latch into dimples in the arm at 0 / ±5°.
- **Ball track:** Ø1 balls (2 per detent) in grooves in both the cradle plate and the underside of the arm.
  They take the detent press-down load.
- **Centring:** two tangential **non-magnetic extension springs** on a lever at 276°, on the side away from the
  Hall window, hooked to posts on the cradle. The old Ø10 centring magnet is gone.
- **Cushions:** 3 × Ø1.5×0.5 N52 magnets, set to repel, give a soft end before the flush hard stop. Stray field
  at the nearest Hall sensor is ≤ 1.67 mT (2.1% of range).

## Relative knob-vs-dial sensor (v0.16, REMOVED in v0.16b)
- A diametric N52 ring magnet, Ø21/Ø19×0.5 (0.24 g), sits flush in the underside of the **main knob** web.
- A TMAG5273 3D Hall sensor faces down on a 4×6×0.6 board that **turns with the control dial**. The board sits
  in a generous pocket through the dial web at r 10 so it is easy to assemble.
- The sensor reads the relative angle of the knob against the dial.
  - At the nominal 1.50 mm element gap the field is 34 mT (42% of ±80 mT).
  - With the dial lifted to its stop (1.20 mm gap) it is 48 mT (60%).
- The board needs its signals carried over the screen service strap. The screen-adapter board no longer
  carries U3.

## Check status (v0.18)
- **105/105 gap checks PASS, 0 clashes** on the proxy. Owner split: main_knob 17, control_dial 17, base_drive 18, under_pcb 2, electronics 2, assembly 49. The AGENTS.md tally is taken from `cad/assemblies/knob-stack-v0.18/check.json`.
- The two glue-band rows pass against the minor-bore spigot (tight 0.20 mm, loose 0.45 mm). The Hall inner pad clears the thrust cage by 0.30 mm (cage OD 8.58; 8.60 was 0.295 mm). The keep-out blank sits inside the groove, the 1220 collar is trimmed through the cradle plate, and the feel saddle is cut clear of that collar.
- `UNDER PROCESS TOLERANCE`: outer thrust balls vs bottom ring 0.050 < 0.251. The row still passes.
- Current-state sheet: `cad/assemblies/state-2026-11-01/sheet.png`. Parked work: `cad/knob-param/PARKED.md`.
- Swept samples are −10.75°, −10°, 0, +10°, +10.75°.

## Check status (v0.17)
- **62/62 gap checks PASS, 0 clashes** on the proxy and on `--full` (committed main-PCB STEP). Owner split: main_knob 3, control_dial 17, base_drive 11, under_pcb 2, electronics 2, assembly 27. The AGENTS.md tally is taken from `cad/assemblies/knob-stack-v0.17/check.json`.
- Swept samples are −10.61°, −10°, 0, +10°, +10.61°. Centring springs follow the lever pin; track balls roll at half the dial angle.
- The contract check passes.
- `--full` drills the two new NPTHs into the committed STEP so the 716 shaft and the compound pin are not a false clash; the KiCad board does not have those holes yet.

## Check status (v0.16b)
- 54/54 gap checks PASS (the two dial-TMAG5273 rows are replaced by the TMAG5273 air-gap and field rows).
- The contract check passes.
- No known clashes: the PCB / motor proxy clash (4.24 mm³) is gone now that the proxy carries the KiCad M1 Ø3.2 relief
  (`electronics/kicad/knob-main-pcb/pcb_proxy.json`). `build.py` and `build.py --full` both give 54/54 PASS.

## Open items
- **Optics and materials round is next** (gear round is in v0.18). No laser bodies, mounts, or coats are in the CAD yet. The Risley caps will be the printed wedges, each no wider than its motor.
  - **Lasers, two types only. No green lasers.**
    1. One Civillaser 405 nm violet 1 mW dot module, body **Φ8×31 mm**, 2.8–5.2 V, under 55 mA, no TTL pin. A second module is a bench spare and is not modelled. The G4 pulses the fitted module with one supply MOSFET. The Risley scanner is that one beam through two wedge prisms, each prism spun by its own small motor. The beam lands on Shimicoat green strontium aluminate (Bibra Lake, Perth): a light coat on the dial lid, a heavier coat on the enclosure walls.
    2. Twelve 665 nm red SMD VCSELs under the clear SLA bearing carrier (JNJOPTO JNJ-V-2835CW-665003-S-D1, LCSC C42375664), alternating with 12 addressable RGB LEDs (one chain, one data pin). One red VCSEL on at a time, shared hardware current limit, one low-side MOSFET each, driven directly by the G4. LCSC lists Vf 2.5–2.8 V, threshold 4 mA, 16% efficiency, and no optical-power curve, so the first articles have to be measured and the set current dropped if the output is over 1 mW.
  - Knob shells stay see-through. The carrier is clear SLA, standard finish, not frosted and not polished. Every beam ends on a glow, fluorescent, or diffusing surface. Class 1/2 at ≤1 mW, default off, stall cut-off. When the round starts, the one fitted violet module and its mount are modelled at Φ8×31 mm. The spare is not.
  - **Race vs clear resin.** Seat floor under the Ø1.5 balls is 1.0 mm. Radial land is 0.48 mm a side, under a clear-resin wall. Thicken the land to at least 1.0 mm, or fit a hard insert that still lets light through to the balls, before that race is resin.
- **MCU (decided, board not changed).** The module MCU is the shared STM32 G4 on the bottom board (FDCAN, spine clock, USB-C PD on UCPD). The CH32V003 on the screen adapter only bridges the one data-over-power line down the brass tube. No lighting MCU and no selector chip. One violet supply MOSFET, so the pin list is **62** including SWD. STM32G474 LQFP64 has 52 I/O and does not fit. **STM32G474VET6, LQFP100, 86 I/O** does (Quad-SPI, 3× FDCAN, USB, UCPD, 512 KB flash, 128 KB SRAM), with about 24 pins spare. The panels have their own GRAM, so the G4 is not short of RAM.
  - **Power, every load switchable and off by default** (motor currents still assumed). Idle, loads off: about **8 mA**. Typical, one screen modest, Hall and encoder on, one red VCSEL, LED chain dim, motors and the violet module off: about **110 mA**. Peak, both screens bright, main motor moving, feel and both Risley motors spinning, one red VCSEL, the one violet module on (under 55 mA), LEDs under a firmware cap: about **0.65 A**. The 1220 stall and a full-white LED chain (about 0.7 A by itself) are what the firmware and the motor driver have to keep down.
  - **Race vs clear resin.** The seat floor under the Ø1.5 thrust balls is 1.0 mm (`ot_floor`, set by `print_wall_min`). The radial land beside that groove is **0.48 mm** a side (`ot_land`). PCBWay SLA is usually held to about a 0.8 mm wall, with 1.0 mm the comfortable figure; their clear-resin page does not publish a separate number. The 1.0 mm floor is on that line. The 0.48 mm land is not. Clear resin is also brittle and wears under a steel ball, so the rolling surface should not be bare resin at this land. Next round: thicken the land to at least 1.0 mm, or drop in a hard insert (steel or PA12) that leaves a clear path so the light still reaches the balls. Until one of those is done, the race is not a clear-resin part.
- **Dial screen, next knob round (not switched yet).** Kingtech 1.39" RM69330 stays the model in this pass. Next: DWO DO0132FMST01, 1.32" round AMOLED, 466×466, CO5300, QSPI (IM1 high, IM0 low), one 3.3 V rail and PWR_EN, no 1.8 V regulator or level shifters. FPC header Panasonic AXE630124, 30-pin 0.4 mm, same as the joystick's DO0164FMST05; socket AXE530127 (LCSC C425103). DWO's page also lists touch (FT3168) and 600 nit; touch is not adopted here. Outline about Ø36.35 and active area about Ø33.55 are Ed's figures — the 2D drawing is not in the tree. With the current 1.2 mm lip, a 0.8 mm bend and an assumed 12 mm ledge, the lip balancer lands near **Ø39.7**, so Ø39.5 is only there if the bend or the ledge is smaller. **Assumed until the drawing is in:** FPC tail length, width, thickness and stiffener, where the 0.8 mm bend is measured, ledge width, and module thickness.
- **KiCad for v0.17 (not done):**
  - Main PCB: NPTH for the 716 shaft at the 102° axis (Ø1.6) and for the compound idler pin at 150° (Ø1.8). The proxy and the `--full` STEP have these holes as a CAD drill only.
  - Replace the EE-SX1321 footprint with a header for the encoder daughterboard. New board: small riser, 0.8 mm, the EE-SX1321, a 1×6 2.54 mm header and two standoffs, dropped 3.6 mm so the slot meets the rim. Schematic, footprint, fab pack.
  - Hall row pitch and the 2.5 mm spacing are unchanged; no Hall footprint move.
- **716 shaft:** the catalogue pinion needs **12.2 mm** of shaft below the can. A stock 716 shaft is shorter. Needs a long-shaft variant or a pressed extension. The pinion bore is Ø2, so the Ø1 shaft also needs a Ø2/Ø1 sleeve.
- **Thrust land:** the Ø1.5 groove in the 75T skirt wall has **0.51 mm** of radial land each side. The lip wall is 1.2 mm; this land is not. A smaller ball or a local skirt thickening would fix it.
- **Centring hardware moved** so ±10° fits: lever at 296° (was 276°), spring hook-to-hook 2.6 mm (was 4.5), lever width 1.6 mm (was 2.4), anchors above the lever. Worth a check on the real spring.
- **Detents** are inboard (r 9.45) because the fan wings cannot hold ±10°. Confirm the feel is what Ed wants there.
- **KiCad (1 Nov 2026, v0.16b, still the boards in the tree):** main PCB v0.11 and screen adapter v0.4 match v0.16b (Hall row, rod pad, 716 lead pads +
  DRV8837, joystick J2/holes/slot/keep-out; U3 removed from the adapter). Main PCB v0.11 is **READY TO QUOTE**: U2 is
  now the EE-SX1321 (LCSC C469128) and J2 the FG FG-PM2.54-2-03P-H8.5 (LCSC C42391433); routed, ERC 0 / DRC 0, every
  BOM line has an LCSC part. Still open: the MCU section (J10 is a placeholder test-pad field with an assumed pin-out),
  the 1220 driver, and the adapter's display-tail wiring / VCC regulator (adapter is placed, not routed).
- TMAG5273 Hall-element height (0.65 above the PCB) is assumed. Check it against the TI drawing.
- v0.17 puts the dial back to ±10° (hard stop ±10.61°). The old ±5.5° question is closed.
- Inside the closed lip, about 0.9 mm of the bend pocket shows at −X.
- Spring sourcing: the detent springs and the extension springs must be non-magnetic (stainless 316 or
  phosphor bronze).
- Motor depth and the final feel come from tests with the real motors.

## Top-screen joystick v0.1 (1 Nov 2026)
See `docs/top-screen-joystick.md` and `cad/joystick-param/`. The carrier centre is board (25.25, 21.1) and knob frame (0, 31.8).
The carrier slid toward the knob clears the live knob OD (Ø41.65) by 0.275, short of the 0.5 target. `place_y` is still the v0.1 figure that cleared Ø40.85 by 0.675, and it was not moved. The main PCB v0.11 carries the J2 socket (FG FG-PM2.54-2-03P-H8.5),
the spring/pin holes, the FPC slot and the base keep-out (listed in that doc).
