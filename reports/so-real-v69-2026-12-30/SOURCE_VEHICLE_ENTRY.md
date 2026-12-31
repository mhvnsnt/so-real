# So Real v69 — vehicle entry/exit source inventory — Muse Fringe

Date: 2026-12-31 (America/Chicago). Machine-readable twin: `vehicle_entry_sources.json` (same folder).
Law: names/counts/anchors/parameters only. No decompiled Rockstar code copied. Nothing cloned was
executed/built/run; own-python text/JSON parsing only. No pirated/leaked retail.
**Readable GTA install held: 0** (Xbox encrypted, per v65/v66/v68 reports). No GTA clip/mesh/fragment
is in the scene from this lane; this is the parameter/anchor/naming source the scene lane builds on.

## Plain truth: held vs not held

HELD (exact, in clones on disk):
- GTA6 native name tables: SparkIV `natives.json` 4,721 entries/61 namespaces (32 confirmed /
  89 likely / 4,600 guess) + gta6-hash-database `natives.tsv` 6,831 rows. Vehicle-entry subset
  (37 rows with confidence) in JSON.
- GTA5 native DB exact hashes/signatures/comments: alloc8or `natives.json` (34 vehicle-entry
  natives in JSON); citizenfx/natives markdown mirror also held (v63).
- GTA5 anim dictionary/clip NAMES: **new sparse clone** DurtyFree/gta-v-data-dumps
  `animDictsCompact.json` — 20,179 dicts / 269,414 clips; `enter_exit` = 450 dicts / 3,995 clips.
- GTA5 vehicle bones + dimensions: same clone `vehicles.json` — 921 vehicles, `Bones[]`,
  `DimensionsMin/Max`, `BoundingCenter`, `BoundingSphereRadius`, `LayoutId`, `Seats`.
- GTA6 anim NAMES: GTA6-StringsDatabase `anim.txt` 83,224 names; `gameplay@vehicles@car@`
  3,982 names split by phase (below). No clip data, no durations.
- Bounds FORMAT/parameterisation: GTA6 `bounds_format.md`, GTA6-Asset-Info `13-collision.md`,
  CodeWalker `Bounds.cs`, ragekit `bounds.h`.

NOT HELD (do not claim):
- Any readable GTA5/GTA6 install; any `.yft`/`.zft` vehicle fragment (door hinge limits in
  degrees, seat/door bone transforms, collision composite children all live there).
- Stock `vehiclelayouts.meta` file itself (CodeWalker held copy is an 888-byte Xml stub;
  schema/stock fields below are from a public guide, labelled web).
- Ped capsule radius/height engine values. Door full-open angle in degrees.
  GTA6 entry clip durations/root motion. Per-layout IK offsets (one default offset, web).

New pull this lane: `DurtyFree/gta-v-data-dumps` https://github.com/DurtyFree/gta-v-data-dumps
HEAD `b65684e00f689fdec405c5f1055322c802d3c895`, shallow sparse clone (depth 1, blob-filtered,
only `animDictsCompact.json` + `vehicles.json` + `README.md` checked out, 29.4 MB),
`~/workspace/so-real-v69/repos/gta-v-data-dumps`. No LICENSE at root — names/counts reference
only, do not redistribute the data files. Data as of GTA V v3717.0 (Online 1.72) per README.
Everything else below was already held in v63/v65/v66/v68 clones (searched first).

## Seat and door indices (exact, held)

Seats: `-2` any/first-free passenger, `-1` driver, `0` front passenger, `1` rear left,
`2` rear right, `3` outside left / extra, `4` outside right / extra.
Source: held GTA5 `natives.json` comments on TASK_ENTER_VEHICLE / SET_PED_INTO_VEHICLE /
TASK_WARP_PED_INTO_VEHICLE (alloc8or, HEAD `424fb51b089049a9fbcebcc641500b1d44d255b4`,
`~/workspace/so-real-v63-modstack/repos/gta5-nativedb-data/natives.json`, no licence, reference
only). GTA6 same `-1/0/1/2/-2` per docs.gtafactory.com/guides/vehicles/ (web, not held).

Doors: `0` door_dside_f, `1` door_dside_r, `2` door_pside_f, `3` door_pside_r, `4` bonnet,
`5` boot. Source: held GTA5 SET_VEHICLE_DOOR_SHUT comment enum
(`VEH_EXT_DOOR_DSIDE_F/DSIDE_R/PSIDE_F/PSIDE_R/BONNET/BOOT`). GTA6 same order
(0 FL / 1 RL / 2 FR / 3 RR / 4 hood / 5 trunk, gtafactory web).
**Warning:** some FiveM guides and ox_target list `1=pside_f, 2=dside_r` — that contradicts
the held native enum. Do not use that order.

## Task natives

GTA5 (held exact): TASK_ENTER_VEHICLE `0xC20E50AA46D09CA8`
`(ped, vehicle, timeout, seat, speed, flag, overrideEntryClipsetName)` — speed 1.0 walk /
2.0 run; flag 1 normal, 3 teleport to vehicle, 16 teleport directly into; clipset usually 0.
TASK_LEAVE_VEHICLE `0xD3DBCE61A490BE02` flags: 0/1 normal exit closes door, 16 teleport
outside door kept closed, 64 normal slower, 256 normal does not close door, 4160 throw self out.
TASK_OPEN_VEHICLE_DOOR `0x965791A9A488A062` `(ped, vehicle, timeOut, seat, speed)` opens
nearest door to that seat (may pick the closer other-side door).
SET_PED_INTO_VEHICLE `0xF75B0D629E1C063D`, TASK_WARP_PED_INTO_VEHICLE `0x9A7D091411C5F684`,
TASK_SHUFFLE_TO_NEXT_VEHICLE_SEAT `0x7AA80209BDA643EB`,
GET_ENTRY_POINT_POSITION `0xC0572928C0ABFDA3` `(vehicle, doorId) -> Vector3`,
GET_VEHICLE_DOOR_ANGLE_RATIO `0xFE3F9C29F7B32BD5` float 0 shut..1 open,
SET_VEHICLE_DOOR_OPEN `0x7C65DAC73C35C862`, SET_VEHICLE_DOOR_SHUT `0x93D9BD300D7789E5`,
SET_VEHICLE_DOOR_CONTROL `0xF2BFA0430F0A0FCB` `(vehicle, doorId, speed, angle)`,
GET_PED_IN_VEHICLE_SEAT `0xBB40DD2270B65366`, IS_VEHICLE_SEAT_FREE `0x22AC59A870E6A669`,
GET_ENTITY_BONE_INDEX_BY_NAME `0xFB71170B7E76ACBA`,
GET_WORLD_POSITION_OF_ENTITY_BONE `0x44A8FCB8ED227738`,
GET_MODEL_DIMENSIONS `0x03E8D3D5F549087A` (size = max-min, Y is length),
SET_IK_TARGET `0xC32779C16FCEECD9`
`(ped, ikIndex, entity, bone, offsetX/Y/Z, p7, blendInMs, blendOutMs)`.
Full 34 with signatures/comments in JSON `gta5_natives`.

GTA6 (held name tables, confidence matters; SparkIV HEAD
`3fed303633f9daab31a381cc20557f0a1636d7d8` GPL-3.0,
`data/names/gtavi/natives.json`; hash-db HEAD `35ce734666acf316bfef1e82190b55a6ce314ad4` MIT,
`data/natives/natives.tsv`):
- TASK_ENTER_VEHICLE primary `0xB92F63573DF1AF55` **likely** — 1,183 calls in 214 story
  scripts, `(ped, vehicle, timeout 20000 or -1, seat -1.., speed 1.0/2.0, flags 1/513/1025)`.
  Second candidate `0x3020D780C1CFFDD7` likely, 4 arg slots, 2 calls, "task type 50" — not primary.
- SET_PED_INTO_VEHICLE `0xEE3A097B6582F6EB` **confirmed** live 2026-11-26 (SparkIV lists it
  under VEHICLE; hash-db's PED `0x61E3F9C208A4F29D` is listing-guess — use confirmed).
- TASK_LEAVE_VEHICLE `0x5B6F41FD2C24319E` guess, TASK_LEAVE_ANY_VEHICLE `0xC090DDB8AFB2AB20`
  guess, TASK_OPEN_VEHICLE_DOOR `0x5B775F9D69A86E56` guess,
  TASK_SHUFFLE_TO_NEXT_VEHICLE_SEAT `0x4259BC148557FDF6` guess,
  TASK_ENTER_TRANSPORT `0x77D63490511C522F` guess (AITRANSPORT struct-block variant).
- GET_VEHICLE_DOOR_ANGLE_RATIO `0x098A5D55219FEBD4` guess (model-verified),
  SET_VEHICLE_DOOR_OPEN `0x5B98DBEDAAF31C6D`, SET_VEHICLE_DOOR_SHUT `0xE02F15F695C3DB46`,
  SET_VEHICLE_DOOR_CONTROL `0x457EB1302A80EF14`, GET_NUMBER_OF_VEHICLE_DOORS
  `0x187C68171888220C`, _GET_ENTRY_POINT_POSITION `0xBB2C8FCDBC316DF1` guess.
- GET_ENTITY_BONE_INDEX_BY_NAME `0x3893EDB145357016` likely (constants incl. seat_pside_f,
  seat_dside_f, boot), GET_WORLD_POSITION_OF_ENTITY_BONE `0xCB97E35A7D305AF1` guess,
  GET_MODEL_DIMENSIONS `0x2FAB58182347222A` guess, SET_IK_TARGET `0x903113263CD8863E` guess.
- Conflicts flagged, not silently picked: GET_PED_IN_VEHICLE_SEAT `0x011502588BA7C4E6` likely
  vs `0x8F49AC9944BF22DD` guess; IS_VEHICLE_SEAT_FREE `0xB24186B0315E971B` likely vs
  `0x355B131B1FAD3E4E` guess; TASK_WARP_PED_INTO_VEHICLE `0x45C3A922203A309E` likely
  (hash-db also tags the confirmed SET_PED hash as warp — wrong per SparkIV live test).

GTA6 behaviour parameters (web, docs.gtafactory.com/guides/vehicles/, checked 2026-12-31,
not a held clone): TASK_ENTER_VEHICLE timeout `-1` or >0 ms, `0` aborts immediately;
flags 0 walk-in, 1 resume after bump, 8 jack occupant (observed warp from 6 m in VI),
9 = 1+8, 16 warp, 4096 passenger uses own seat's door; speed 1.0/2.0; mod-typical timeouts
8,000–18,000 ms. TASK_LEAVE_VEHICLE flag 0, 6-arg form with zeroed 16-byte handle 4th;
GTA5 bail flag 4160 does nothing special in VI; TASK_LEAVE_ANY_VEHICLE(ped,0,0) plain exit.
Door ratio thresholds used by mods: open >= 0.28, closed <= 0.08 (anti-chatter).
Lock states 0–20: 0/1 unlocked, 2 locked, 5/7/20 immobilizer, 7 locked-but-damageable
triggers smash-window/forced-entry/hotwire inside TASK_ENTER_VEHICLE.
GET_NUMBER_OF_VEHICLE_DOORS counts hood+trunk (2-door cars report 2–4, 4-door 5–6).

## Anim dictionaries / clip names

GTA5 held names (DurtyFree clone above; `veh@` 785 dicts, `anim@veh@` 664 dicts):
- `veh@std@ds@enter_exit` 25 clips: jack_dead_perp, d_close_out_no_door, d_open_out_no_door,
  jack_base_perp, get_out, jack_base_victim, get_in_combat, d_force_entry, d_close_in_near,
  jack_to_stand, d_open_out_high, d_open_out, dead_fall_out, jack_dead_victim, get_out_to_run,
  get_out_jacked_dead, jump_out, d_open_out_combat, d_locked, d_close_in, get_out_jacked,
  get_in, d_close_out, through_windscreen, shuffle_seat.
- `veh@std@ps@enter_exit` 24 (adds get_in_jack, no get_out_jacked_dead),
  `veh@std@rds@enter_exit` 20, `veh@std@rps@enter_exit` 21,
  `veh@low@front_ds@enter_exit` 24, `veh@low@front_ps@enter_exit` 23,
  `veh@van@ds@enter_exit` 24, `veh@truck@ds@enter_exit` 19.
- Female variants are a reduced 6-clip set: `veh@std@ds@female@enter_exit` /
  `veh@std@ps@female@enter_exit` = d_open_out, d_close_out, d_close_out_no_door, get_out,
  get_in, d_open_out_no_door (rest falls back to std). Same for low front female.
- Phase vocabulary: d_open_out[_high|_combat|_no_door] -> get_in[_combat|_jack] ->
  d_close_in[_near] -> (in seat) -> d_open_out -> get_out[_to_run] -> d_close_out;
  plus d_locked, d_force_entry, shuffle_seat, jump_out, dead_fall_out, through_windscreen,
  jack_* perp/victim pairs.
- Durations: NOT in held dump. Web only (gta.mics.dev, truck dict): d_open_out 1.4 s,
  get_in 1.9 s, d_close_in 1.2 s, get_out 2.2 s, d_close_out 1.6 s, d_locked 1.7 s,
  d_force_entry 5.7 s, shuffle_seat 2.6 s, jump_out 3.8 s. Timing scale only:
  full entry ≈ 4.5 s, exit ≈ 3.8 s. Sedan std durations unverified.

GTA6 held names (StringsDatabase HEAD `8ec34cfc71df772dc5436ec969787a5c115fc74f`,
custom all-rights-reserved, names reference only,
`GTA6/ArchiveItems/anim.txt`): GTA6 does **not** use `veh@std@ds@enter_exit` naming
(only 3 `enter_exit` strings, all scripted fence scenes). Taxonomy is
`gameplay@vehicles@car@{align|enter|exit|in_seat|jack}@<layout>@<variant>@<seat>@<state>@<door-state>`.
Car total 3,982: in_seat 1,409, exit 1,398, align 480, enter 390, jack 282, interactions 22.
Standard layout: align 74, enter 37, exit 188, in_seat 197. Examples:
`gameplay@vehicles@car@align@standard@default@front_left@normal@door`,
`...@enter@standard@default@front_left@normal` (+ `@skirt`, `@crouching`, `@injured`,
`@buddy@female_01/male_01`, `@normal@narrow_door`, rear_left/rear_right),
`...@exit@standard@default@front_left@action@door`,
`...@in_seat@standard@default@front_left@normal@base` (+ steer l_hand/r_hand/two_hand,
shuffles@to_front_right). So GTA6 entry is explicitly three phases: **align -> enter -> in_seat**,
exit separate. Full standard lists in JSON.

## Bone / anchor names (held counts)

From `vehicles.json` Bones[] across 921 GTA5 vehicles (name + BoneId + presence count;
transforms NOT in dump): chassis 916 (id 0), chassis_dummy 916 (39433), bodyshell 905 (60113),
seat_dside_f 813 (20012), steeringwheel 779 (20285), seat_pside_f 766 (59562),
door_dside_f 752 (60963), door_pside_f 719 (35346), handle_dside_f 717 (49152),
handle_pside_f 696 (23407), bonnet 575 (42990), boot 504 (31608), seat_dside_r 331 (20120),
seat_pside_r 321 (59446), door_dside_r 275 (61071), door_pside_r 266 (35230),
handle_dside_r 249 (49132), handle_pside_r 243 (23419), seat_dside_r1..r6 / seat_pside_r1..r6
(buses), pedal_l/pedal_r only 10 each (3339/3249). No `pedal_gas` bone exists in the dump.
Reference sedan (stanier, LAYOUT_STANDARD, 4 seats): size 2.0205 x 5.4463 x 1.4622 m,
DimensionsMin (-1.015,-2.923,-0.614) Max (1.005,2.523,0.848), BoundingCenter
(0,-0.193,0.187), BoundingSphereRadius 2.930; relevant bone indices chassis 0,
door_dside_f 1, door_dside_r 4, door_pside_f 11, door_pside_r 14, boot 19, bonnet 26,
seat_dside_f 29, seat_pside_f 30, seat_dside_r 31, seat_pside_r 32, steeringwheel 66.
Layout counts top: LAYOUT_STANDARD 84, LAYOUT_LOW 67, LAYOUT_LOW_RESTRICTED 47,
LAYOUT_TRUCK 33, LAYOUT_STD_EXITFIXUP 25, LAYOUT_VAN 20 (full list in JSON).

## Layout schema, seat/door binding, IK targets

Stock `LAYOUT_STANDARD` (web guide nilo3d.com/guides/vehiclelayouts-meta-explained/,
not held): Seats SEAT_STANDARD_FRONT_LEFT/RIGHT + SEAT_ANIM_STANDARD_FRONT_LEFT/RIGHT;
EntryPoints ENTRY_POINT_STANDARD_FRONT_LEFT/RIGHT + ENTRY_POINT_ANIM_STANDARD_FRONT_LEFT/RIGHT;
LayoutFlags `StreamAnims UseDoorOscillation UseLeanSteerAnims UseSteeringWheelIk`;
AnimRateSet `STD_LOW_ANIM_RATE_SET`; HandsUpClipSetId `busted_vehicle_std`;
**SteeringWheelOffset (0, 0.35, 0.32)**.
SEAT_STANDARD_FRONT_LEFT: SeatBoneName seat_dside_f, ShuffleLink SEAT_STANDARD_FRONT_RIGHT,
RearSeatLink SEAT_STANDARD_REAR_LEFT, DefaultCarTask TASK_DRIVE_WANDER, SeatFlags IsFrontSeat,
HairScale -0.275. ENTRY_POINT_STANDARD_FRONT_LEFT: DoorBoneName door_dside_f,
DoorHandleBoneName handle_dside_f, WindowId FRONT_LEFT, VehicleSide SIDE_LEFT,
AccessableSeats [SEAT_STANDARD_FRONT_LEFT], VehicleExtraPointsInfo EXTRA_VEHICLE_POINTS_STD_LEFT,
Flags BlockJackReactionUntilJackerIsReady. (Tag spelling `AccessableSeats` is real.)
2-door cars reach rear seats through the front door via RearSeatLink; doorless seats use
warp entry (`MPWarpInOut`).

IK hand/foot targets: stock-credible parameter is `UseSteeringWheelIk` flag +
SteeringWheelOffset above + steeringwheel bone. A public custom-layout example
(fivemcar.net guide, web, illustrative not verified stock) lists IKSettings:
BONETAG_L_HAND -> steeringwheel IK_STEERING_WHEEL_LEFT, BONETAG_R_HAND -> steeringwheel
IK_STEERING_WHEEL_RIGHT, BONETAG_R_FOOT -> pedal_gas IK_PEDAL_GAS (pedal_gas unverified,
see bone counts), BONETAG_L_FOOT -> seat_dside_f IK_FOOT_REST. Use as naming vocabulary only.

## Collision: ped capsule, vehicle bounds (format held, values not)

Bound types GTA5 (held CodeWalker `Bounds.cs:101-113`, HEAD
`485d56bec00262ed7fa472261cce7bbc6202b96e`, `~/workspace/so-real-ground-v62/tools/codewalker/`):
0 Sphere, 1 Capsule, 3 Box, 4 Geometry, 8 GeometryBVH, 10 Composite, 12 Disc, 13 Cylinder,
15 Cloth. GTA6 renumbers (held `gta6-reverse-engineering/docs/bounds_format.md`, HEAD
`3512ba99dcf9e6929a14ba02bf9b637fb635d096`, GPL-3.0): 0 sphere (radius +0x14),
1 capsule axis Y (radius = margin +0x2C, length from box), 2 tapered capsule
(+0x70 radius1, radius2, length), 3 box, 4 geometry, 5 BVH geometry, 6 composite,
9 cylinder axis Y, 13 box-as-8-corners, 14 cylinder variant. Fragments use 0,1,2,3,4,6,9,13,14.
Capsule parameterisation (held CodeWalker `Bounds.cs:630-634`): radius = Margin, segment
endpoints = SphereCenter ± (0, SphereRadius-Margin, 0), axis Y in bound-local space.
ragekit (held, HEAD `9d4110ef0fce900787aaeccb52b67fa5402ff41b`, MIT, `include/ragekit/bounds.h`):
capsule half-height field at +0x70 (`phBoundCapsule::m_CapsuleHalfHeight`), default margin 0.04.
Vehicle collision = composite bound of child primitives/geometry per fragment part
(door/bonnet/boot/wheels separate children, own transforms, type+include flags;
GTA6 child flags 16 B = u64 type + u64 include). Inside geometry bounds, polygon primitives:
triangle 0, sphere 1, capsule 2 (v0,v1,radius), box 3, cylinder 4
(held GTA6-Asset-Info `formats/13-collision.md`, HEAD `9f5bd4e01aa020ba0baf5f3372ad69b90a6e5107`).
Per-vehicle dimension/bounding-sphere values held for 921 GTA5 cars (above); composite
children/transforms NOT held (needs .yft, readable install 0).
**Ped capsule values NOT held** in any clone. Only web approximation: a GTA6 mod's analytic
pass used vertical capsule z+0.10..z+1.65, radius 0.32 m (author-chosen,
github.com/5TXdYWK/VI-Katana) — label authored approximation, never GTA exact.

## Scene-lane recipe (parameters to build with)

1. Anchors: door_dside_f hinge, handle_dside_f reach, seat_dside_f sit, steeringwheel hands;
   mirror pside; rear door_dside_r/seat_dside_r. Door order 0/1/2/3 = dside_f/dside_r/pside_f/pside_r.
2. Phases (GTA6 taxonomy + GTA5 clip vocabulary): align (walk to entry point beside door) ->
   d_open_out (door ratio 0->1, ~1.4 s) -> enter/get_in (~1.9 s, root entry->seat, duck,
   female/skirt variant) -> d_close_in (~1.2 s, ratio 1->0 from inside) -> in_seat base +
   steering IK. Exit: d_open_out -> get_out (~2.2 s) -> d_close_out (~1.6 s) -> walk away.
   Walk speed parameter 1.0, run 2.0.
3. Door swing is ratio 0..1 only in source; full-open degrees not held — author from the
   So Real car geometry (typical sedan front door reads ~60–70°) and label authored.
   Stock flag UseDoorOscillation: slight overshoot/oscillation on open/close.
4. Collision gate: ped capsule authored r≈0.32 m, segment z 0.10..1.65 rel sole (scaled to
   model height), must clear sill/roof rail/door aperture; door panel bound sweeps its hinge
   arc — ped stands outside the sweep until ratio is high, then steps in. Zero penetration
   capsule vs door panel/roof/sill every frame.
5. Seated: pelvis at seat bone; R foot pedal area, L foot footrest; hands on steeringwheel
   rim via IK, SteeringWheelOffset (0,0.35,0.32) as starting offset, verify on So Real interior.
6. Entry point position = beside door bone, outside door sweep, facing seat (GET_ENTRY_POINT_POSITION
   is the engine query; scene lane authors the offset from door/seat anchors).

## Sources

Held clones cited with HEAD/path/license inline above and per-row in JSON. Web (not held):
docs.gtafactory.com/guides/vehicles/ (GTA6 flags/doors/locks/thresholds),
nilo3d.com/guides/vehiclelayouts-meta-explained/ (stock LAYOUT_STANDARD),
fivemcar.net/blog/fivem-vehiclelayouts-meta-guide (IKSettings example; door table flagged wrong),
gta.mics.dev truck enter_exit durations, github.com/5TXdYWK/VI-Katana capsule approximation.
Prior reports read: v68 DECOMP_REPORT.md/REPORT.md/decomp_wiring.json/registry.json,
v66 PULL report (REPORT.md), v65 REPORT.md (registry), v63 REGISTRY.md.

— Muse Fringe

## ADDENDUM 2026-12-31 (background held-clone scan proc_61a06799f068 completed; correction)

The broad text scan of all held clones finished after the main report. It surfaced
held material the targeted extraction missed. Correction to "NOT held" above:
**GTA6 ped capsule values ARE held exact.**

- Source: DurtyFree/gta-vi-data-dumps (already held in v65 pull),
  HEAD `0c7751eb0e3a77bf7210c0adc2ef0124833d6d8b`, no LICENSE at root
  (names/parameters reference only, do not redistribute data files),
  game build 1.0.2.1 per README, file
  `~/workspace/so-real-v65-gta6-mods/repos/gta-vi-data-dumps/pedCapsules.json`
  (108 capsule records: 56 named incl. animals + 52 unnamed).
- Human capsules (all four identical radius set):
  `standard_male` 0x6EE4E672, `standard_female`, `standard_player_male`,
  `standard_player_female`:
  - Radius **0.25 m**, RadiusRunning 0.25, RadiusCrouched 0.45,
    RadiusInCover 0.15, RadiusCrouchedinCover 0.2, RadiusMobilePhone 0.54,
    RadiusFPSHeadBlocker 0.125, RadiusWeaponBlocked 0.5, RadiusSwimming 0,
    RadiusSliding 0.35, RadiusSlidingInto 0.5
  - HeadHeight male **0.82** / female **0.74** (offset above root),
    KneeHeight 0.2, CapsuleZOffset **-0.75**, GroundToRootOffset **1.0**,
    ProbeRadius 0.1, GroundOffsetExtend 0.3, ForwardBlockerMaxExtension 0.35
  - Mass male/player 97 kg, standard_female 77.69 kg
  - Reading: root sits 1.0 m above ground; capsule segment runs
    root-0.75 (=0.25 m above ground) up to HeadHeight above root
    (male 1.82 m, female 1.74 m above ground), radius 0.25 m.
    Scene lane: use r=0.25 segment z 0.25..1.82 (male) as source-exact,
    replacing the authored r≈0.32 web approximation in the recipe above.
- Same repo `animDicts.json` (names list) corroborates the GTA6 anim counts
  from GTA6-StringsDatabase exactly: car@align 480, car@enter 390,
  car@exit 1,398. `vehicles.json` (327 vehicles) carries Layout names only
  (e.g. layout_car_sports ×26, layout_truck ×5, layout_van ×4) — no bone
  names/transforms, so the GTA6 bone-transform gap stands.
  `doorTunings.json` is map/prop doors (BarnDoor, DefaultStandard, garage,
  sliding…), not vehicle doors — no vehicle door angle data.
- GTA5 native missed in main table: **SET_PED_CAPSULE**
  `0x364DF566EC833DE2` (jhash 0xB153E1B9), `void SET_PED_CAPSULE(Ped ped, float value)`,
  overrides ped collision capsule radius for current tick, must be called
  every tick, 0.001 allows warping through some objects. Held:
  alloc8or natives.json `/PED/0x364DF566EC833DE2` and citizenfx-natives
  `PED/SetPedCapsule.md` (v63 modstack). Useful for entry: shrink capsule
  during get_in/get_out phases instead of disabling collision.

Still NOT held after scan: door full-open degrees, seat/door bone transforms,
any .yft/.zft fragment, stock vehiclelayouts.meta, GTA6 clip durations/root
motion, per-layout IK offsets beyond SteeringWheelOffset default.

— Muse Fringe
