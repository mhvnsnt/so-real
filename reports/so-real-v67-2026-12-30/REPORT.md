# So Real v67 — interiors/living/clothing data, Dani/Lilith restored, dance/drive, full60 — Muse Fringe

Date: 2026-12-30 (America/Chicago). Base: v66 main `46012965`.

## Interiors / living / clothing (actual GTA VI mod data, parsed own python, cloned code never executed)
Detail `INTERIORS_LIVING_CLOTHING.md` / `interiors_living_clothing.json` (425K, 10 count assertions pass).
- open-all-interiors: 1,745 interior spots, 737 places with interiors.
- vi-interiors: 8 authored enterable interiors, 36 rooms, 258 openings, 7,406 placed items.
- vice-living parsed: 176 homes for sale, 8 motels, 35 hideout businesses, 6 clothing-store branches, 95 interior looks + 91 parts, 2,818 street clothes, 1,337 salon/tattoo, 101 outfit looks. README 125 homes/613 businesses/4,681 furniture = release-only, not in clone, not claimed parsed.
- leonida-studio: 6,311 wardrobe items / 43 categories (31 clothing + 12 cosmetic) = So Real wardrobe-slot taxonomy.
- leonida-fashion: 3,017 designs, 6,430 colour variants, 95 brands.
- ExtendedShops/outfitters: aggregates/claims only (PolyForm Strict / source-available, catalog reference only).
Mapping: 737-place list = district storefront spine; enterable template rooms/openings/items; home acts fridge/stove/coffee/tv/wardrobe = eat/sleep/live wiring; 43 slots + salon sub-slots into wardrobe.

## Dani / Lilith restored (were missing since v37, swept broken symlinks)
Real held GLBs: dani_vega.glb (57MB) + dani_vega_attires.glb gear fitted (Bra/Panties/Shorts/Top/Shoes, duplicate body/hair/lashes dropped), lilith_textured.glb (50MB, wings, decimate 0.12 body 4,061 verts). No shipped Walk_Loop in these copies, so shipped KirikoWalk G8 curves retargeted via KIR_MAP Rigify names (30 bones each), own phase/speed (Dani 1.15 m/s, Lilith 1.05), facing=velocity, gait phase from travelled distance. PEDAVOID-GATE pass: min clearance 120.9mm, capsule r0.25 GTA standard_female, 20 prop colliders, Dani steers around hydrant lane perp 9.6→9.04 at t2.5. Eye-checked stills: Dani clothed background walking, Lilith winged behind.

## Dance / drive
- Dance: DANCE=1 upper-body club layer (arms/torso beat groove, legs keep approved walk), authored layer vs GTA dance dict targets (1,311 names wired v66), no GTA clip claimed. Still proof `still-v67-dance.png`, layer subtle at beat trough, named.
- Drive: traffic cars drive lane with suspension/brake in full60 (GTA colours v66), drive action dict targets 3,982 wired. Trio seated drive pose not yet authored, owed plain.

## Proof
Full60: 60 frames, 5.0s, native 1280x720, 12fps, SAMPLES2 ATHR0.08 BOUNCES6 OIDN TEXCAP2048 QUALITYGATE pass (above v20 floor), CRF16. Stills SAMPLES4. Self-collision exact Kiriko +4.0mm / Megami -3.8mm contact / Adri +19.1mm, sole-lock kept, trio walks unchanged approved, Megami Flora+A2 locked, no floating panels.

## Defects plain
Slab background buildings; SAMPLES2 full60 not 32 (Kaggle owed); dance layer subtle/authored not GTA clip; trio drive pose owed; interiors/living/clothing data wired as catalog/mapping, enterable interior geometry not yet built in scene; Dani retarget walk not her original Walk_Loop; Lilith wings scale from 5.98m bbox; barrel/cone props missing guarded; temporary CC0 city never claimed GTA; readable GTA install 0 held; mod clones not executed.

Ranked next: 1) enterable interior anchored to storefront mass; 2) wardrobe 43-slot UI on trio secondary outfits; 3) trio drive enter/seat/steer/exit; 4) club dance full60 segment; 5) Kaggle SAMPLES32/24-30fps.

— Muse Fringe
