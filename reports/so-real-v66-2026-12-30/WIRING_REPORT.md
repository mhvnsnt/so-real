# So Real v66 lane B — actual GTA6 data wired in — Muse Fringe

Source: DurtyFree `gta-vi-data-dumps` (build 1.0.2.1 reference) already held at
`~/workspace/so-real-v65-gta6-mods/repos/gta-vi-data-dumps/`. Parsed with my own
python (`build_wiring.py`); cloned code never executed. Licence unclear, so this
lane lands counts/categories + mapped values only — bulk raw dumps are not
copied (`wiring.json` is ~25KB against ~17MB of dumps; source SHA-256s recorded
in `wiring.json:source_file_hashes`). No GTA meshes/clips/textures are held or
claimed; scene assets stay the v65 CC0/CarConcept stand-ins, trio
Kiriko/Adri/Megami (Flora + A2 locked), floating facade panels still removed,
wet ground/reflections and self-collision gates untouched.

## Catalog counts (exact, from the dumps)

| Catalog | Count | Categories that matter to So Real |
|---|---|---|
| peds.json | 2,714 (331 with ModelName) | capsule `standard_player_male` 1,498 / `standard_female` 924; nav `standard_ped` 2,453; gesture `gen_female` 451 / `gen_male` 787; affluence average 2,536 / rich 110 / poor 59; size PS_MEDIUM 2,517 |
| vehicles.json | 327 | type car 233, boat 31, bike 20, heli 12, plane 11, bicycle 7, train 9, quad 3, canoe 1; class utility 42, sedan 34, boat 32, pickup 24, SUV 19, motorcycle 19, muscle 15, van/coupe 14, sport 13, super 7; Sunday-driving allowed 283, joyriding 284 |
| weapons.json | 112 (+79 ammo) | Unarmed 53, Longarm 30, Shortarm 16, Melee 12; melee 11, vehicle weapons 8, shotgun/SMG/sports 7 each, pistol 6 — catalog only, no fake guns added to the street |
| pickups.json | 768 (14 named, 754 unnamed) | named: 7 ammo, health, money, grenade, molotov, generic, custom_script, reward_ammo; collection radius median 1.5m (named ammo 1.0m, health/money 1.35m) |
| animDicts.json | 70,119 unique | gameplay 38,992, ambient 22,463, scripted 3,260, cin 2,611, recordings 1,551 |
| pedCapsules.json | 108 (57 named) | human: standard_female / standard_player_female / standard_male / standard_player_male |
| pedNavCapabilities.json | 22 (9 named) | standard_ped is the human set |
| vehicleColors.json | 151 | blue 33, red 21, green 19, grey 17, white 12, yellow 11, brown 9, pink/beige 8, silver 6, orange/black 2; prefix dark 16 / light 12 / bright 6; alpha 255×138, 0×11, 251×2 |

## Trio + ped collision/avoidance wiring (values, not labels)

- Trio capsule = `standard_female` (used by 924 peds): Radius 0.25, RadiusRunning
  0.25, RadiusCrouched 0.45, RadiusInCover 0.15, RadiusMobilePhone 0.54,
  RadiusWeaponBlocked 0.5, HeadHeight 0.74, KneeHeight 0.2, CapsuleZOffset −0.75,
  Mass 77.69, ProbeRadius 0.1. Player variant `standard_player_female` differs
  only in soft/boat/fallthrough bounds, FPS head blocker 0.19 vs 0.125, Mass 97.
- Trio nav = `standard_ped` (2,453 peds): PathFindRadius 0.25, MaxClimbHeight 4,
  MaxDropHeight 100. Climb/drop registered as catalog values, NOT applied
  literally — sidewalk ground/curb safety clamps stay (100m drop allowance
  would be wrong on this street). Gesture set `gen_female` (451 peds).
- Scene change landed in `scene_v66.py`: `PED_CAPSULE_R` 0.30 (authored v25
  estimate) → **0.25** (standard_female Radius = standard_ped PathFindRadius).
  Trio spacing 0.85m − 2×0.25 capsule = 0.35m capsule gap between neighbours.
- GTA capsule is ped-vs-world/ped-vs-ped bound only; exact-mesh hand/forearm
  self-collision gates remain scene authority, unchanged.
- Honest limit: Dani/Lilith ped GLBs are missing/swept (v65 log `PED MISSING`),
  so avoidance currently runs with zero background peds. Radius wiring is proven
  in code + validate, not by a ped dodging a hydrant in the still.

## Vehicle colours wired onto the 5 scene cars

Colours are `#AARRGGBB` in the dump; RGB converted sRGB→linear for Blender
Paint 1 (Paint 2 secondary at 0.55×). Per-car material copies, shared paints
never mutated.

| Scene car | Was | GTA colour (HexHash) | RGB | Audio name |
|---|---|---|---|---|
| traffic near lane | Carmine | 0x12FDE855 | #E20606 | bright red |
| traffic far lane | Pearl | 0xA7729F46 | #4C75B7 | blue |
| traffic near lane 2 | Graphite | 0x00167241 | #47783C | bright green |
| parked s=−11 | Graphite | 0x49F6E197 | #86446E | pink |
| parked2 s=−24 | Pearl | 0x5C82F7FD | #D78E10 | yellow |

## Anim dict names → show actions (exact names, strict token counts)

Dict **names** only are held — no GTA clip data — so each row is a target spec
for own-rig authoring/retarget search, never playable GTA animation. Counts are
strict token membership (e.g. `dance` token, not `club` scenery; drive = the
`gameplay@vehicles@car@` family, not golf `driver`).

| Show action | Dicts | Female-named | Exact representative |
|---|---|---|---|
| eat | 1,068 | 253 | `ambient@iteminteraction@eat@multibite@bag@lefthand@female@1h` |
| drink | 3,187 | 1,422 | `ambient@iteminteraction@drink@bottle@lefthand@female@mid` |
| sleep | 268 | 34 | `ambient@scenarios@characters@lucia@buddy@lying@bed@sleep@female_a@base` |
| dance | 1,311 | 727 | `mega_female_character@lucia@special@dance@solo` |
| talk/conversation | 231 | 3 | `gameplay@locomotion@female_character@lucia@normal@standing@conversation@var_01@idle` |
| phone | 2,057 | 897 | `ambient@scenarios@characters@lucia@buddy@lying@sofa@ch1@rside@armrest@phone@female_a@base` |
| gesture | 389 | 97 | `gameplay@gestures@amb@female@common@silent@standing` |
| walk | 4,474 | 996 | `gameplay@locomotion@female_character@lucia@sexy@walk` |
| jog/run/sprint | 3,525 | 485 | `gameplay@locomotion@female_character@lucia@jog@run` |
| sit | 8,358 | 3,896 | `ambient@scenarios@sit@bench@he_female_a@base` |
| idle | 10,070 | 2,953 | `mega_female_generic@normal@standing@idle` |
| swim | 1,208 | 155 | `ambient@scenarios@swim@atedgeofpool@deepend@faceup@female_a@average@base` |
| drive (car family) | 3,982 | 35 | `gameplay@vehicles@car@enter@suv@default@front_left@buddy@female_01` |
| steer | 354 | 0 | `gameplay@vehicles@car@in_seat@suv@default@front_left@normal@steer@l_hand` |

Full map (16 actions incl. bed_lying, vehicle_all 12,665) in `wiring.json:anim_action_map`.

## Proof still (new angle, not a repeat)

`angles/still-v66-wired.png` — CAMMODE `wired`, low front-diagonal across the
wet road (not v65 aerial/reverse), t=2.5, 1280×720, SAMPLES 8, OIDN,
TEXCAP 2048, QUALITYGATE pass, render 265.8s. Eye-checked: blue GTA-colour car
foreground right, bright-red car mid-right, bright-green car far right, pink
parked car partly behind red; trio walking on the sidewalk left with faces/
fronts readable; wet asphalt reflections, manhole, hydrant, lamp, trees,
trash can in frame; **no floating facade panels**. Self-collision gates same
as v65 (Kiriko exact +4.0mm, Adri +19.1mm, Megami exact −3.8mm contact band).
First wired attempt framed the trio but no cars — kept honest as
`angles/still-v66-wired-v1-nocars-REJECTED.png`, camera widened and re-rendered.
Defects in still: trio small at this width, slab buildings (v65 defect), blue
paint reads mottled/marble under the clearcoat, yellow parked2 out of frame.

## Files / validate

- `wiring.json` — registry (catalogs, trio/ped mapping, car colours, anim map, source hashes)
- `build_wiring.py` — own parser that generates it; `patch_scene.py` — v65→v66 scene patch
- `scene_v66.py` + `render66.sh` — wired scene + render (1280×720, SAMPLES 8, OIDN, TEXCAP 2048)
- `validate.py` + `validate_output.txt` — independent re-check against dumps: **ALL PASS**
  (counts, category sums, capsule/nav values, colour records, every representative
  dict name exists, source hashes, scene patch presence, no bulk copy)
- Not landed to GitHub — parent lands.

## Defects / next, ranked

1. District still thinner without facade spans; slab buildings, SAMPLES 8 not 32,
   stills not full-60 — unchanged from v65, not hidden by this lane.
2. Dani/Lilith missing: restore ped GLBs so wired 0.25 capsule avoidance is
   proven in motion, then add background peds from the 924 standard_female pool spec.
3. Anim names are specs only: author/retarget eat/sleep/dance/talk on trio rigs
   against the exact dict targets above; do not claim GTA clips.
4. Vehicle catalog (327) is spawn/class spec only until real vehicle meshes are
   held; colours are the wired part today. Same for weapons/pickups: registered,
   not faked into the scene.

— Muse Fringe
