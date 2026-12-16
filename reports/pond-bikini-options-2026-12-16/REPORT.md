# Sparse bikini cut options + how WWE 2K / GTA fit clothes — 2026-12-16

Owner ask: real-life examples of sparse/small bikini cuts, tops and bottoms
and sets, more options (not replacing the perfect Pond bottom), industry
assets, fitted to every model, and explain how WWE 2K/GTA do it.

## Real-life cut vocabulary (researched)
Sources: berlook.com minimal styles guide, catonie.com minimal coverage
guide, unijoyswimwear.com micro bikini types, mlybikini.com bikini types.
- Tops: sliding/fixed triangle (small panels on neck string), micro
  triangle (tiny panels), teardrop (narrow point top, fuller bottom),
  bandeau (narrow horizontal band), halter (straps to neck, deep-V),
  scoop/balconette (wide shallow cup), crisscross/keyhole, string.
- Bottoms defined by rise + leg cut + rear coverage: cheeky (~50-60%
  rear), Brazilian (high hip, V rear, ~30-40%), tanga (thin rear strip,
  fuller sides), thong (strip in crack), G-string (fine string back,
  tiny front panel), tie-side (adjustable hip ties, construction not cut),
  high-cut/high-leg (straps rise up hip V taper), micro front.
- Fabric: elastane ~18%+ gives micro cuts recovery to stay put; in 3D
  that is authored clearance + weights, not stretch simulation.

## Options built on Pond (additional, perfect bottom kept as set 1)
Eye-checked sheet `options-sheet.jpg`, fronts all 6, side/back sets 1+4:
1. Micro triangle + perfect V thong (green, fitfix bottom params unchanged)
2. Teardrop + Brazilian high-cut (red)
3. Bandeau + tanga (orange)
4. Halter deep-V + G-string (blue)
5. Scoop + tie-side cheeky (pink, hip bow tails)
6. Micro string + micro front (black, thinnest panels/strings)
All flush: shell clearance median 3.9mm, straps 5.2-6.1mm, bottoms tight
with anatomy showing under cloth, no hanging crotch space (side proof).
Blend: work/pond-bikini-options.blend (6 collections, toggle per set),
manifest work/options-manifest.json with per-piece clearance.
Defects plain: T-pose bind pose; flat colour materials (retexture-ready);
shell edges faceted in closeup; bandeau shows nipple form through shell
because shell follows her surface exactly.

## Industry assets already held (tried/recorded, not re-bought)
- Mei Micro_Bikini, Vicki brabikini/gstringbikini: tried on Pond, rejected
  by eye (jewel-string no panel; lace/transparent crumple).
- Mandy undiesgstring bottom, Adri Bra top: actual parts used in skimpy
  round; Adri green Bra+Pantie set is her source outfit.
- WWE 2K26 Thea Hail / Alexa attires fitted per body in XXXSL rounds.
- Pond own suit/belt/mask/goggles/gloves/boots separate pieces.
Rule stays: own source outfits first, actual 2K parts fitted per body,
shell-cut options like these as extra wardrobe, never hand-tooled tubes.

## How WWE 2K / GTA actually fit clothes (and how we did Pond)
Owner's instinct is right: it is per-model, and the body and garment both
"know" the fit. No auto-sensor magic at runtime; it is authored data:
1. One shared skeleton. Every garment is a skinned mesh weighted to the
   same bones as the body, so it bends exactly where the body bends.
2. Body morphs are shared. CAS body sliders (2K26: full-body morphing,
   40+ body templates, chest/arm/stomach morphs) drive morph targets /
   bone scales; garment meshes carry the SAME morph targets, so when the
   body gets thicker the shirt grows with it, vertex for vertex.
3. Garment authored as a shell offset from the base body surface with a
   small authored clearance, exactly our Pond method: copy her surface in
   the garment region, offset along normals (3.9mm), copy exact vertex
   weights and all 66 shape keys. That is why anatomy shows through the
   cloth and there is no hanging space: the cloth IS her surface, lifted.
4. Body-hide: body faces under opaque clothing are hidden/shrunk
   (our -0.004u hide shell) so skin never pokes through in animation.
5. Per-body templates: GTA/2K author each clothing item against the
   standard body (and per-character variants for named characters);
   fit differences come from morphs, not re-fitting per outfit at runtime.
6. Cloth/hair sim only on loose parts (skirts, jackets, hair chains);
   tight pieces are pure skinned shell, no simulation needed.
7. Landmarks, not guesses: pelvic floor, mons taper, hip crest, bust
   apex, underbust. Our earlier failure measured thigh-top as crotch;
   correct landmark heights are what make bottoms sit flush.
So fitting every model = run the same shell pipeline per model: detect
her landmarks, apply cut region definitions, shell+weights+morphs+hide.
Cut definitions are portable; the shell is regenerated from each girl's
own surface, so every body gets a perfect fit automatically.
