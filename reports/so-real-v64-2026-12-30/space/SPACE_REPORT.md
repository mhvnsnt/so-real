# So Real v64 lane A SPACE — ISS + EVA/spacewalk system — Muse Fringe

Date 2026-12-30. Owner direction: pull/wire the GTA6 spacewalk (Zenith) mod,
progress not same angle. No repo push from this lane; parent lands.

## Zenith: exact state, plain

Zenith by felipe (@elfu__) for the unofficial GTA6 PC port — runway to
orbit to ISS-like station (pads 01/02) to zero-G EVA to reentry — is **WIP
with NO public download and NO GitHub**. Sources:
underported.com/stories/gta-6-spaceship-mod-zenith/ and
gtavi-mods.net/guides/gta-6-zenith-spaceship-orbit-mod/. Nothing was
downloaded under the Zenith name; no fake copy was pulled. Zenith is used
here as flow reference only. What is built below is real: a real NASA ISS
model and real orbital mechanics, wired in-house so So Real has the
station/EVA segment Zenith promises, without waiting on an unreleased mod.

## Station: real NASA ISS, verified

- Source: https://science.nasa.gov/resource/international-space-station-3d-model/
  (page saved as `nasa_page.html`). Credit: NASA Visualization Technology
  Applications and Development (VTAD). NASA public domain.
- File: `ISS_stationary.glb` — **44,495,916 bytes = 42.43 MiB**, exact match
  to the page's stated "glTF File (42.43 MB)".
- SHA256 `26dba905b4b7555edbcb0c5f5a61b5c18659f5166076ab27dbb0e64025759fca`,
  MD5 `1df5318dcc9f4310be1587fb5c3c6589`. glTF 2.0 binary, declared length
  equals file length.
- Inspected: 132 nodes, 131 meshes, 343 primitives, 247,547 triangles
  (247,529 in Blender), 28 materials, 26 embedded textures (mostly
  1024x1024), 0 animations/skins.
- Real scale in metres: Blender world span **111.99 x 58.84 x 69.04 m**
  (real ISS truss is 109 m). Drop-in at 1 unit = 1 m.
- Named nodes carry the real modules: Zarya (FGB), Zvezda (SM), Pirs
  Docking Compartment and Airlock, Poisk (MRM-2), Rassvet (MRM-1), plus
  `panel_01..08` solar array wings as separate nodes, so array rotation
  and airlock EVA egress points can be wired by name.

## EVA / zero-G physics: `eva_sim.py`, 10/10 numeric gates pass

Real relative orbital mechanics, not arcade float: Clohessy-Wiltshire
equations in the station LVLH frame (x radial, y along-track, z
cross-track), RK4 integration. Orbit: 408 km altitude, period 92.58 min,
velocity 7,668.1 m/s. EVA parameters (labelled sim assumptions): suited
mass 225 kg, SAFER-class thrust 7 N, accel cap 0.0311 m/s2.
Full numbers in `eva_results.json`; rerun `python3 eva_sim.py` (exit 0).

| Scenario | Result | Gate |
|---|---|---|
| Thruster impulse | 2 s burn dv 0.062222 m/s, matches F*dt/m analytic to <1e-9 | PASS |
| CW bounded drift | no-drift initial conditions stay bounded, max range 20.00 m over 1 orbit, returns to [10.00, 0.02, 5.00] m | PASS |
| Tethered EVA | push-off 0.66 m/s, tension-only spring-damper (L0 10 m, k 80 N/m, c 14 N s/m): max distance 10.80 m at t=7.3 s, never escapes; kinetic energy 48.9 J -> 21.8 J over 300 s; slack phase has zero tether force (tether cannot push) | PASS x3 |
| Docking approach | from [2, -30, 1.5] m closing 0.35 m/s, PD (kp 0.0025, kd 0.10) with thrust saturation: captured (\|err\|<5 cm, \|v\|<2 cm/s) at t=170.6 s, overshoot past port plane 0.000 m, peak speed 0.574 m/s, total dv 0.811 m/s | PASS x2 |
| Station-keeping | uncontrolled CW drift reaches 208.6 m in one orbit (final y -208.5 m) — holding position genuinely requires thrust; PD hold keeps max range 20.82 m, final offset ~0 m, dv cost 0.779 m/s per orbit | PASS x2 |
| Attitude tumble kill | \|omega\| 0.245 rad/s killed to <0.005 rad/s in 2.92 s at 1.2 N m thruster couple, inertia 18 kg m2 | PASS |

## Wiring: `eva_wiring.json`

State machine ready to port into the game: DOCKED -> DEPARTURE ->
STATION_KEEPING -> EVA_TETHERED (egress at named airlock node) -> EVA_FREE
(SAFER + tumble-kill) -> DOCKING_APPROACH (PD, saturation, capture gate
5 cm / 2 cm/s) -> DOCKED; REENTRY named as not yet built. Includes
controller gains, tether parameters, Godot porting notes (fixed-dt physics
in station LVLH frame, tether rope visual driven by slack state, solar
wings driven by node name).

## Render still: `still-v64-iss-earth.png`

1280x720, Cycles 16 samples, OIDN, AgX. SHA256
`ee2b23b5486de77df656a93428beebbecb635d5e6f96cc303f394cc0f28605d9`.
Script: `render_iss.py`. Eye-checked by me: full 112 m truss, all eight
solar wings, module stack and radiators read clearly, sun glint on the
starboard arrays, Earth limb with atmosphere rim below, black space above.
First render had Earth filling the whole frame; fixed by moving Earth back
so the limb and space read, then re-rendered and re-checked.

Backdrop, labelled honestly: ISS geometry/materials are the unmodified
NASA model. Earth is a sphere with the real NASA Blue Marble texture
(`earth_blue_marble.jpg`, 3840x1920, land_shallow_topo, SHA256
`2259add157c46894faab34646ec1a4cb3c3bd3ca9de4753300a58899ef2fbdf6`, pulled
via Wikimedia Commons after eoimages.gsfc.nasa.gov returned empty replies;
original credit Reto Stockli / NASA GSFC). Atmosphere is a fresnel rim
shader, not a texture. Space is plain black — no star texture is held, so
none was faked. The v63 held HDRI (daytime pure sky) was deliberately not
used; it would be wrong for orbit.

## Defects and gaps, plain

- Zenith itself remains unreleased; this lane is flow parity, not the mod.
- Runway ascent and reentry segments are not built yet (station/EVA
  segment first, finish-first). REENTRY state is in the wiring as a named
  gap.
- No EMU/SAFER suit model held yet; astronaut-in-suit is the next real
  pull (NASA 3D resources), not a hand-built substitute. Cast-in-suit is
  an owner call.
- Still backdrop limits: Blue Marble has no clouds, Earth detail is soft
  at the limb at 3840 px, atmosphere rim band reads slightly thick/pale,
  no stars. ISS model textures are 1K, visible on close zoom.
- Sim is translational + simple attitude; no contact dynamics against
  handrails, no suit joint limits, no thermal/power model. Tether is a
  single spring-damper, not a segmented rope with wrap/contact.

## Files in this lane

- `ISS_stationary.glb` (44,495,916 bytes, SHA256 above)
- `earth_blue_marble.jpg` (NASA Blue Marble, 3840x1920)
- `eva_sim.py`, `eva_results.json` (10/10 gates pass)
- `eva_wiring.json` (state machine + controllers + porting notes)
- `render_iss.py`, `render_iss.log`, `still-v64-iss-earth.png`
- `nasa_page.html` (source page provenance), `SPACE_REPORT.md` (this file)

Ranked next: (1) pull real NASA EMU suit model and put a suited figure on
the tether in-engine; (2) port `eva_sim.py` equations into the So Real
scene with the ISS at real scale and fly the docking approach playable;
(3) ascent/reentry segments for full Zenith flow parity; (4) cloud layer +
starfield from real NASA imagery for the backdrop.

— Muse Fringe
