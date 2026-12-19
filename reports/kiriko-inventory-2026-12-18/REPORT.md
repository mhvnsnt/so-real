# Kiriko inventory — outfits, clothes, tattoos, hairstyle (2026-12-18)

Owner direction: keep her tattoos and that hairstyle. Both are source, kept as-is.

## Short answer
Kiriko (Kimiko v151, Genesis 8 Female, SultryRenders "Kiriko Blacked") does **not**
come with a full outfit in her served files. What she comes with:

## Source blend objects (kiriko_bare.blend census)
Visible: Kiriko Mesh (body, 20,516 verts, 414 shape keys), Kiriko Hair Mesh
(217,516 verts), Kiriko Eyebrowns Mesh (18,680), Genesis 8 Female Eyelashes (464).
Hidden in source (hide_render + hide_viewport): **Mask** (1,017 verts, material
Helmet-1) and **PS Panty Mesh** (596 verts, 267 shape keys, collection
"Underwear Blacked", material Panty-1). Those two are her only source clothing
pieces. No top, dress, pants, shoes, or full outfit in the source.

## Served / in-hand GLBs
- physics-playground `examples/kiriko/Kiriko.glb` 5,286,424 B sha256 69cbf08e…:
  4 meshes (body, hair, brows, lashes), 0 morphs, KirikoIdle 2.5s + KirikoWalk
  1.33s, 246 joints. No clothes. Kiriko_full.glb is byte-identical duplicate;
  the distinct 39.3 MB full-textured build is not in repo (recovery owed).
- `kiriko-tattooed.glb` 28,691,468 B sha256 b4acdfc9…: same 4 meshes + idle/walk,
  tattoos composited back (below). This is the one used in alive clips.
- `Kiriko-complete.glb` 57,744,244 B (lane5 work): 6 meshes — adds PS Panty_596
  and Mask-3, materials Panty-1 + Helmet-1, no animations. Proves panty/mask
  export; not yet the animated show build.

## Tattoos (keep — owner likes them)
DAZ LIE multiply overlays in material node groups, dropped by glTF export, restored
by compositing onto diffuse maps exactly as the node groups do. Overlay files:
Side-Tattoo, Chest-Blacked, Neck-Breeder, Left Breast-Spades, Torso-Tribal,
Pubic-Arrows, Ass-QoS/White-Black, MTT QoS, Arm floral/band/fist, Left Leg-Band,
R Thigh-Tribal. Visible in picture: right thigh tribal down to shin, left thigh
band, left breast spades ring, neck band, side/rib, arm floral + wrist band.
Any re-export must composite these overlays or tattoos vanish again.

## Hairstyle (keep)
Teal/green hair, high top tuft/ponytail spike with white bow (material Bow-1),
side locks, swept fringe. Mesh "Kiriko FInal Hair" 217,796 verts in GLB,
materials Main-1 / Bow-1 / HairA-1 / HairB-1, textures hair_D/hair_N/hairA_RGBA/
hairB_RGBA. Brows and lashes are separate meshes. Hair is source-seated; do not
reposition by guess (Adri hair law: source hierarchy exact).

## Not source — do not confuse
The blue/black/gold top, black bottoms, fishnet tights, black boots and wristbands
in `kiriko-2k26-thea-hail-refit-front.png` are **actual WWE 2K26 Thea Hail parts
refit onto her** (Dec 15, XXXSL 811ce47b/f76f5e87), because she has no own outfit.
Defects recorded: boots patchy at shin/ankle, fishnet shows through, idle pose
clips attire (bind-pose captures only), not counted clean in-engine.

## Rig / keys / animations
246 Genesis joints (125 face bones: jaw, lips, brows, eyelids, eyes, tongue),
physics bones lBreast/rBreast/lEar/rEar. Original blend: 707 keys recorded
(410 body correctives, 250 anatomy, 16 face) + Rigify 624; census of bare blend
shows 414 body keys + 267 panty keys + 11 brow/lash keys. GLBs carry 0 morphs —
re-export with keys still owed. Clips: KirikoIdle, KirikoWalk only.

## Pictures
- kiriko-inventory-sheet.jpg — labelled sheet, eye-checked
- kiriko-tattoos-hair-front.png — source body, tattoos + hair (base body default)
- kiriko-2k26-thea-hail-refit-front.png — refit outfit, NOT source
- kiriko-face-hair.png — face/hair close

## Next
1. Animated show build = tattooed GLB + PS Panty + Mask wired as toggleable
   source pieces, keys re-exported, tattoos composited.
2. Recover distinct 39.3 MB full-textured build or close that gap on record.
3. Outfit for show use comes from fitted library/2K parts per standing rule,
   labelled as refit, never claimed as hers.
