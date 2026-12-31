# So Real v70 taller real car asset — Muse Fringe

Date: 2026-12-31 (America/Chicago). Lane C. No scene edit, no render, no repo land in this lane.

## Verdict: USE — Luxury Seven-Seat SUV (vinish.dev), CC BY 4.0

- File: `luxury-seven-seat-suv-vinish.glb` in this folder
- Bytes: 10,526,816 (10.0 MB page-stated, exact match class)
- SHA-256: `63835a530d919ccc93b93c9f32143fc2f25506186eb8026f4fdf4dfaae8b51b4`
- Source page: https://vinish.dev/free-3d-models/premium-vehicles
- Download URL used: https://vinish-characters.pages.dev/premium-vehicles/luxury-suv.glb (HTTP 200)
- Licence: CC BY 4.0, credit embedded in GLB `asset.copyright`:
  "Luxury Seven-Seat SUV" by vinish.dev (https://vinish.dev/free-3d-models/), CC BY 4.0
  Credit must ship in scene credits/report. Commercial use allowed with credit.
- Inspected with own python GLB parser (nodes/accessors/materials/vertices), no Blender, no cloned code.

## Measured geometry (own parser, glTF Y-up, metres, floor y=0, front +Z)

- Overall: 2.354 wide x 1.848 tall x 5.165 long (page: 2.35 x 5.16 x 1.85)
- Nodes 42, meshes 33, materials 72, textures 24, animations 0 (rigid node transforms authored in scene)
- Triangles: 274,610 counted across LOD0+LOD1+LOD2+collision nodes; page states 183,103
  (LOD0 hero set). Scene lane: import LOD0 only (Body, Door_FL/FR/RL/RR, Bonnet, Tailgate,
  Wheel_FL/FR/RL/RR, Steering_Wheel), hide/delete *_LOD1/*_LOD2, keep COL_* as collision
  reference only (hide_render).
- Doors are separate hinge-pivot nodes with shipped open angles in extras:
  Door_FL pivot (0.956, 0.731, 0.953), open -62 deg about Y; Door_FR +62; Door_RL/RR -/+62.
  Front door aperture: y 0.425..1.719, z -0.185..0.970 (1.155 m long, top rail 1.719 m).
  Compare v69 CarConcept roof bow z~1.04 / roof underside 1.14 m: aperture gain ~+0.68 m.
- Steering_Wheel separate node, centre (0.410, 0.930, 0.340), rim bbox
  x 0.204..0.616, y 0.724..1.129, z 0.244..0.454. Driver side is +X in file space.
- Interior is real geometry in Body mesh by material: Seat_Cream / Seat_Insert_Cream
  (8,403 verts), Headliner, Carpet, Skin (door cards/dash), Pedal (x 0.275..0.493,
  y 0.46..0.58, z 0.829..0.891), Belt, Screens, Wood, Piano, Speaker.
- Driver seat (x 0.10..0.75): cushion top y~0.78-0.82 at z -0.2..0.2 (bolster max 0.825),
  backrest rises to y 1.246 at z -0.4..-0.2, headrest to 1.546 at z -0.6..-0.4.
- Headliner underside over driver: y min 1.681 at z -0.6..-0.2, 1.624 at z 0.0..0.2,
  max 1.786. Roof exterior top 1.848.
- Headroom cushion->headliner at seated head position (z~-0.35): ~1.68 - 0.80 = ~0.88 m,
  rising to ~0.98 m toward headrest z. Adri 1.76 m sitting height ~0.88 m upright;
  natural SUV recline 15-25 deg puts crown at ~0.80 + 0.88*cos(20deg) = ~1.63 m,
  hair top hs=1.0 ~1.66-1.68 m, under the 1.68-1.79 m headliner band. Feasible WITHOUT
  hair compression; exact-mesh gate in scene must prove zero hair/roof/seat penetration
  every frame (estimate here, not proof). If gate fails at hs=1.0, move pelvis forward/
  recline within natural range or pick VIP Luxury Van sibling — never compress hair.
- Wheels: 0.78 m diameter, centres z +1.47 / -1.70, x +/-0.85. Wheelbase 3.17 m.
- Collision nodes shipped: COL_Body_Lower (1.987 x 0.909 x 5.164, y 0.23..1.139),
  COL_Cabin (1.831 x 0.735 x 3.824, y 1.101..1.836), COL_Wheel_* x4. Use as vehicle
  OBB/composite bound reference (source-format composite bound, see wiring spec).

## Why this beats held alternatives

- Held CarConcept (Khronos CC BY, scene W/CarConcept.glb): centre-drive concept,
  roof underside 1.14 m, forced spine -54 deg + hair scale 0.34-0.65 in v69. Owner rejected.
- Held Poly Haven v63 pack: 25 models, no car (covered_car is covered, no interior/doors).
- 3DAssets.dev Raised Estate CC0 (2.058 x 1.754 x 4.942, door pivots, steering pivot,
  30.8k tris, no textures): good geometry fallback, but CDN download failed from this
  machine (empty reply, curl 52, http1.1 also 000) and material-colour-only quality is
  below hero. Page: https://3dassets.dev/assets/car-park-and-road-vehicle-fleet-raised-estate-640af0af
  Model: https://cdn.3dassets.dev/assets/32517/v1/model.glb — parent/browser lane can retry.
- Innerscene Family SUV CC0 (2.18 x 4.577 x 1.70, modelled cabin): download is JS-viewer
  gated, no direct GLB URL in static page. https://www.innerscene.com/tools/library/3d-parts/family-suv-white-with-interior-53c8af1b
- Mint CC0 cars: single mesh, no separable doors — rejected for entry.
- Rally Cars CC0 (kayquer, 89 cars, doors/interior nodes): low-poly retro, below hero — traffic filler only.

## Scene-lane integration notes (spec, not done here)

1. Replace DRIVE_CAR + traffic duplicates with this SUV (LOD0 only). Keep v15 clearcoat
   paint/glass shader law; Paint_Obsidian is base, GTA6 colours from v66 wiring re-apply
   per-car material copies. Glass/Glass_Dark keep see-through for entry proof, no alpha hack needed if camera outside open door.
2. Door_FL is driver door (+X side). Entry anchors: hinge (0.956,0.731,0.953),
   seat cushion centre ~(0.41,0.80,-0.05), steering centre (0.41,0.93,0.34),
   pedals (0.38,0.52,0.86). Map to GTA names: door_dside_f / seat_dside_f /
   steeringwheel / handle_dside_f (handle authored from door mesh, label authored).
3. Door open ratio 0..1 maps to 0..62 deg (shipped extras), UseDoorOscillation overshoot authored.
4. Adri hs=1.0 fixed whole entry/seated/exit. Hair compression banned (owner v69 reject).

— Muse Fringe
