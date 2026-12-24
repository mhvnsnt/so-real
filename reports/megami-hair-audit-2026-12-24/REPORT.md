# Megami hair/model audit — So Real trio (Dec 24, 2026)

Owner question: something wrong with Megami's hair in v26 trio; is that
her most upgraded model, why so many defects, what cleans it up?

## Answer plain
YES, most upgraded/default build is what v26 used:
`model-final-combine-v2-cdn.glb` sha256 bbb1ad54...af8 (Dec 24
skin/facing/spine fix on final-combine v2: GNM glam face, neck,
tattoos, taller, afro). NOT old megami-test (92k afro) and NOT
model-rigged (pre-afro Parvati, original clump hair + goggles).
But "most upgraded" is a COMBINE of every piece, and v26 rendered
every hair system in it at the same time. That stack is the defect.

## Hair stack found in the served GLB (all visible in v26)
| Layer | Verts | State |
|---|---|---|
| AngelAfro (dome+strands) | 872,502 | default afro, flat near-black material |
| Parvati clumps Hair.001 (25_Material40) | 26,493 | original pre-graft hair, still on |
| AngelHairStraight + blonde streak | 840 | alternate style, still on, hangs to shoulders |
| AngelHeadband | 72 | straight-style band, still on |
| AngelHairScalpCap | 480 | under-afro filler, keep |
| Goggles (headgear) | 3,510 | sits low over eyes (centre y1.55 vs eyes 1.60) |
| glam_lashes | 5,316 | bind y1.517-1.541 vs eyes 1.596-1.617: ~60mm low |
| Full strand Torso-6 | 380,706 | body strand hair, metallic 0.9 flat black |

Closeup eye-check (front, bind): the afro is a HOLLOW SHELL FLOATING
above a bald scalp — gap between forehead and afro fringe, inner
dome visible, side spikes. Brown Parvati clumps + goggles were
filling the gap, which is why v26 at distance looked seated. This
is the same defect owner rejected 2026-11-09 (bald head, afro
floating above scalp, oversized lashes) still present in final
combine. Eyes also read white (flat sclera/iris parts), lashes pale.
Afro measured: x +-0.158m (31.6cm wide, ~2.6x her 12cm face),
y 1.453-1.855 (40cm tall, bottom at chin level at the sides,
head top 1.684). Canon spec was ~2x head width, ears covered —
built bigger/taller than spec, rectangular silhouette, long side
points. Material AngelAfroMat/DomeMat: base colour 0.01/0.008/0.006,
roughness 0.9, NO texture, NO sheen/anisotropy: renders as a flat
black silhouette blob, face shadowed under it. That is why it reads
wrong next to Kiriko/Adri textured hair.

History (canon): Flora long waves+bangs = main default pick
2026-11-08; afro accepted 2026-11-09 (build12) as Angel option,
owner So Real order = newest build for tattoos+afro; straight v2
REJECTED displaced; glam face rejected 2026-11-09 then GNM face
combined owner order 2026-11-20 final combine, hair/face switchable.
Switchable was the design — v26 broke it by showing all switches on.

## Outfits/source inventory (pictures on sheet)
- A1 Shrine Regalia (in served GLB): yellow ribbed top + straps/
  shoulder pads, collar, belts, cargo bottoms, gauntlets, knee
  pads, green socks, brown boots, goggles. Top/Bottom/Gaunlet/Shoes
  meshes, textured Parvati maps. This is the v26 outfit.
- A2 Roses & Bows base default (owner pick 2026-11-08): pantie 3 +
  garter belt + stockings (bra removed), Sugar choker, Flora hair,
  black gauntlets, yellow tiger eyes. Pieces registered individually;
  composed single GLB export pending (OOM), NOT in served GLB.
  Original Megami.glb pieces: garter/bodystocking/top/bra bows/
  panties/socks/heels.
- A1-alt no-outfit variant on disk, not wired. Blend master holds
  Wearables 1/2/3 + Hair 2 alternate wardrobe (author-hidden).
- Hair options: Flora (default pick), Angel afro (So Real current),
  Angel straight+headband (rejected v2, rebuild owed), Parvati
  clumps+goggles (original). Only ONE at a time.
- Face: GNM glam bake v1 + flat teeth/gums/tongue/sclera/iris/pupil,
  474 morphs on body mesh (stripped in render copy only), lashes v8
  style approved, placement wrong (above).
- 0 shipped animations in any held Megami GLB; v26 gait authored.

## Cleanup applied in this proof (source-exact, reversible)
Afro-only mode: hide Parvati clumps, straight, headband, goggles,
lashes (all kept in source as switchable options, nothing deleted);
keep afro + scalp cap. That alone exposed floating shell (sheet
top-right). Reseat proof: afro -100mm down / -15mm forward seats on
scalp, face framed (sheet bottom-left). Remaining in reseat proof:
centre fringe notch/dome patch on forehead, side spikes at
shoulders, afro reads grey under strong fill (material/light pass
owed, black blob under scene sun), eyes white. Before/after same
camera, 1280x720 Cycles samples4 OIDN (above v20 floor),
render-only afro LOD 0.45 named, source GLB untouched. Trio scene
must apply reseat + exclusive hair switch before next render;
not yet applied to v26 scene.py (next lane, full 60f).

## Still needs (ranked)
1. Hair switch wiring in scene/game: afro / Flora / straight /
   Parvati+goggles exclusive, default per owner (Flora canon vs
   afro So Real — owner call), never stacked.
2. Lash re-fit onto her lid-margin curve (style approved, ~60mm
   low now) or keep off; goggles re-seat to forehead for Parvati
   mode, off in afro mode.
3. Afro reshape to spec (~2x head width, rounded, hairline fringe
   notch fix, side points trimmed) + strand material texture/sheen/
   anisotropy; collision vs face/shoulders (approx now).
4. Face light/material so face reads under afro at scene sun;
   GNM flat eye/teeth parts upgrade.
5. A2 Roses&Bows+Flora composed export in quiet window; outfit
   switch A1/A2 in trio scene.
6. Full 60f trio re-render with cleaned hair + owner verdict.

- Muse Fringe
