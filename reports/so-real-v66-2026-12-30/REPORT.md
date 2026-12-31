# So Real v66 — actual GTA VI mods pulled + GTA VI data wired, proof — Muse Fringe

Date: 2026-12-30 (America/Chicago). Base: v65 main `d8a53076`.

## Pulled: 38 NEW actual GTA VI repos beyond v65's 18
Shallow clones held local `~/workspace/so-real-v66-gta6-pull/repos/` (1,627 MB, 38 dirs), nothing executed/built/run, registry + HEADs/licenses in `PULL_REPORT.md` / `pull_registry.json`. Headlines: interiors (open-all-interiors 733, vi-interiors + vi-interiors-win), living world (vice-living 125 homes/613 businesses/4,133 furniture, enRAGE, vcOS), clothing/shops (Leonida Outfitters 24k, ExtendedShops 27.8k, Leonida Fashion/Studio), map/POI (Journey 7,612 POIs, Rich-Presence 160 regions/2,051 places), traffic/police (Kronos True Traffic, SorryOfficer, LPDFR), weather/lighting (Dynamic Weather Seasons, VarIable Weather, Golden Hour), vehicles/flight/emotes (Shiftworks, SuperGTA, LeonidaFPV, VI-Emotes), trainers (Menyoo DX12, MenyooVI, VITrainer, Riptide), asset tools (SixNG, OpenVI, LeonidaWalker).
Zenith spacewalk: still unreleased WIP, no download/GitHub — not faked. SuperGTA/LeonidaFPV are separate actual flight mods.
Failures exact: Zockernext/leonida-patrol repo not found; ZBGC/Real-Florida-Overhaul clone failed twice, not held (Real-South-Florida held).
License warnings: GPL copyleft; Outfitters source-available, ExtendedShops PolyForm Strict, Bank-Heist custom = catalog reference only; no-license-root = no code reuse without permission.

## Wired: actual GTA VI data into scene_v66.py
Detail `WIRING_REPORT.md` / `wiring.json` / `validate_output.txt` (VALIDATE ALL PASS). Counts parsed own python, cloned code never executed, bulk dumps not redistributed: peds 2,714, vehicles 327, weapons 112, pickups 768, animDicts 70,119, pedCapsules 108, vehicleColors 151.
- Trio capsule `standard_female` Radius 0.25 wired (`PED_CAPSULE_R` 0.30 authored → 0.25), nav `standard_ped` registered; exact-mesh self-collision unchanged (Kiriko +4.0mm, Adri +19.1mm, Megami −3.8mm contact).
- GTA vehicle colours on all 5 cars: red #E20606, blue #4C75B7, green #47783C, pink #86446E, yellow #D78E10.
- Anim action map 16 actions with exact dict-name counts (eat 1,068, sleep 268, dance 1,311, talk 231, drive car 3,982…) — names/targets only, never claimed as GTA clips held.

## Proof
`angles/still-v66-wired.png` new low front-diagonal angle, 1280×720 SAMPLES8 OIDN TEXCAP2048 QUALITYGATE pass, eye-checked: GTA-colour cars on wet road, trio fronts readable, no floating panels. Rejected first framing kept local, not landed.

## Defects plain
Trio small at this width; slab background buildings; SAMPLES8 not 32; blue paint mottled; yellow car out of frame; Dani/Lilith missing so capsule avoidance unproven in motion; still not full60; temporary CC0 city never claimed GTA; mod clones not executed (owner go-ahead to run/build); readable GTA install 0 held.

Ranked next: 1) interiors/living-world anchored to building mass; 2) clothing/shop catalogs into wardrobe; 3) Dani/Lilith restore + avoidance motion proof; 4) eat/sleep/dance/talk authored on trio rigs vs dict targets; 5) full60 SAMPLES32 Kaggle.

— Muse Fringe
