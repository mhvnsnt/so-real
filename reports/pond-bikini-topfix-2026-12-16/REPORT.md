# Pond bikini top fix — 2026-12-16

Owner: bottom fitted perfect (tight, anatomy visible under cloth, no hanging
space) — kept EXACT, vertex-hash verified unchanged
(9c825f2342d56b7b6cd0f791a7688f33bd67ad0ab1d20aeddf4c172f52050d50 before=after).
Top was too round/circular, covering areolas perfectly; center connecting
strap missing/phasing inside breasts.

Fix (top only, shell-of-own-surface law):
- Cups rebuilt as true straight-edge triangles, smaller/sparse
  (x span 0.185–0.331 vs prior wider round cups, z 2.792–3.019),
  areola edge (pink) now visible around each triangle.
- Center connecting strap added: surface-following ribbon inner-cup to
  inner-cup across sternum, projected ON skin (median clearance 5.4mm),
  ends tucked into cup inner edges — no phasing inside breasts.
- Shoulder straps from triangle points + new side straps cup-to-back,
  all surface-following; underband rebuilt thinner.
- Clearance cups median 3.9mm flush; exact body weights, 66 shape keys,
  224-bone rig, body-hide under cups.
- Export preserve PASS: 19 meshes, 66 morphs, 6 images, 224 joints.
  GLB sha256 3f739f0aac07b07733dbf7af514bb9756d28cd1f58235a7bc6d8dc64f38c564d

Pictures front/side/back + bust closeups eye-checked. Defects plain:
T-pose bind pose; cup bottom edge squarish in closeup; hair bow behind torso.

## Update: real bikini construction + bob variant
- Cups gathered/ruched fabric on ONE underband string through bottom channel;
  string = center connector + side ties around back. Halter straps triangle
  apex -> around neck -> back tie. Cup side straps outer edge -> around ribs
  -> back connecting string. Underbust band front center segment.
  Not pasties, not perfect areola cover: pink areola peeks around triangles.
- Hair variant: mid-back bob cut at z=2.78 (under breast level), ponytail/bow
  removed in variant only, original hairstyle preserved in topfix blend/GLB.
  Bob back picture: thong back fully clear.
- GLB topfix sha256 48bae3db4dfa830f60330c7d4478094b1f1906c3621b260edef5273622228e0c
- GLB bob sha256 88e1d44af9884f9d804607c6cc90a0575ace4e99313d89c373d370277d62b05c
  Both export PASS 19 meshes/66 morphs/224 joints. Bottom hash unchanged.
