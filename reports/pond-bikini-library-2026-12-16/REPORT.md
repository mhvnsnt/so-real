# Pond bikini library expansion — 2026-12-16
Owner: save the 6 options, any color, even more strappier/sparser sets,
two-tone/patterns/textures/materials, WWE 2K26 + open/retail industry
materials, all tops/bottoms swappable/interchangeable, fit every model
perfectly no matter morph/body change.

## Saved + new (18 sets total on Pond)
Original 6 kept unchanged: pond-bikini-options blend + manifest
(1 micro-triangle perfect-V, 2 teardrop Brazilian, 3 bandeau tanga,
4 halter G-string, 5 scoop tie-side cheeky, 6 micro string).
12 NEW in pond-bikini-library.blend, TOPnn/BOTnn separate collections:
7 crisscross wrap two-tone pink/black, 8 caged multi-strap silver stripes
metallic, 9 slingshot monokini iridescent, 10 harness leopard,
11 lace-up front polka dots, 12 wrap waist-ties camo, 13 keyhole checker,
14 asym one-shoulder two-tone orange/purple, 15 double-strap teal/yellow
stripes, 16 cutout bandeau mesh-net, 17 metallic gold micro double-strap,
18 velvet-sheen purple crisscross.
Researched vocabulary: crisscross/wrap, caged, slingshot monokini,
harness, lace-up, keyhole, asym, cutout, suspender (Wikipedia bikini
variants + strappy/cutout guides).

## Any color / patterns / materials
Every set material is a shader: pattern node (stripes, dots, checker,
leopard voronoi, camo noise, two-tone split, mesh-net, iridescent
fresnel, metallic, velvet sheen) feeding a 2-color mix. Recolor any set
any colors: work/recolor.py SET COLOR1 [COLOR2], palette 20 named colors
in library-manifest.json or raw r,g,b. Proof: set07 in green/yellow,
gold/burgundy, sky/white on proof-sheet.jpg.
WWE 2K26 held material route recorded: Thea Hail brassiere/tights parts +
pictures in xxxsl-2k-cas-decode, Alexa/Thea fitted per body earlier;
2K creator material/color system (xxxsl-creator-material-color) is the
per-piece Material+Color+logo model this mirrors: cut x pattern x color1
x color2 x finish (metallic/roughness/sheen) all independent axes.
Open/retail: procedural Blender shader library (no licence limits),
image textures can drop into the same MixRGB slot per piece.

## Interchangeable
TOP07-18 and BOT07-18 toggle independently: any top with any bottom
(12x12 new + original 6 = 18x18 combos on Pond). Proof mixes on
proof-sheet: TOP07+BOT17, TOP16+BOT09, TOP10+BOT15, TOP13+BOT08.

## Fit every model, any morph
Permanent shell method: garment = her own morphed surface offset along
normals (median clearance 3.9mm shells, straps 5-7mm, measured per piece
in manifest), exact vertex weights + ALL 67 shape keys copied per-vertex,
same rig, body-hide underneath, surface-following straps. Morph proof:
BellyInflate 0.85 + NipplesErect 1.0 dialed on body AND garment keys,
cloth follows belly exactly, no hanging space (proof-sheet).
Per-model: cut definitions are portable region/landmark params
(pelvic floor, mons taper, hip crest, bust apex, underbust); shell is
regenerated from each girl's own surface, so every body/morph fits.
This is the WWE 2K/GTA authored-data system: shared skeleton, shared
morph targets on garment, shell clearance, body-hide, cloth sim only
loose parts.

Defects plain: T-pose bind; patterns subtle at full-body distance;
basis anatomy protrusion under panels is the known anatomy-correction
item; shell edges faceted closeup; Cycles pictures (Godot hung earlier).
