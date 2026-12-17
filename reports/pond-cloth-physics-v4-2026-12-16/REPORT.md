# Pond bikini cloth physics v4 — more collision, less sticky — 2026-12-17

Owner question: how to get more collision detection and less sticky against
the skin, unless something is actually making it sticky.

Plain answer: yes, something was making it sticky. v3 still had a rest-hug
term pulling contact cloth back to its rest shape every substep and tangential
friction keeping only 0.30 of slide motion. That is glue, not fabric. v4
removes both for fabric and adds real collision layers instead, so cloth is
held by elastic pre-tension, seam anchors and collision — not adhesion.

## Collision stack v4 (all new or upgraded vs v3)
1. **Exact body-mesh collision** (new, C): point-triangle closest distance on
   the full tsuyu mesh (36,958 tris, uniform-grid broad phase), near-skin
   particles pushed to their fabric thickness offset. No SDF grid error at
   the skin. 1,807,594 corrections over the clip.
2. **Cloth self-collision** (new, C spatial hash, 60Hz): layers cannot pass
   through each other (cup over strap, panel fold, untied drop onto band);
   authored neighbours excluded by rest distance. 213,526 pairs resolved.
3. **Speculative CCD** (new): fast particles whose swept midpoint penetrates
   skin are clamped there, so pulls cannot tunnel cloth through the body.
   47,579 clamps.
4. **Finer SDF broad phase**: 12mm grid (was 20mm), cached to disk.
5. **Per-particle thickness offset**: fabric half-thickness per piece instead
   of one flat clearance, so collision holds cloth on skin without inflating
   shell pieces off the body.
6. **CCD substeps**: 16 substeps/frame at 15fps (240Hz), 5 constraint
   iterations each.

## Less sticky
- **Rest hug = 0, shape memory = 0** for fabric presets. Recovery comes only
  from elastic pre-tension (shells 7% shrink, straps 16%) through the
  constraint network plus seam anchors (cup outer seams and panel side seams
  added — stitch search had found 0 cup/side-strap pairs, free cup sides
  collapsed without a seam tie).
- **Low tangential friction**: swim preset keeps 0.85 of slide motion per
  contact substep (v3: 0.30). Normal direction (peel) is free.
- **Fabric presets** (`--preset`): swim (friction 0.85), cotton (0.75,
  thicker, stiffer bend), satin (0.97, near-frictionless), sticky (0.30 +
  rest hug 0.030 — the glue/slime behaviour kept as its own material option,
  per owner). Presets also set stretch/compression/bend stiffness,
  pre-tension and thickness scale.

## Video
pond-cloth-physics-v4.mp4 — 19.3s, 540x960, 15fps, captions per beat,
bob default hair. sha256 962be0c7d343701fc5de9084346d32cb276250ab6d46012e3e6752543a62fcb3
Contact sheet eye-checked every beat: rest flush; panel pull side fabric
tension; snap back; cups down straps connected; cups up peel; back G-string
pull out; butt poke; untie halter straps fall; hard pull.
Metrics: rest panel skin med 5mm / cup 4mm; cups snap back to 8mm mean
displacement after pull-down; G-string pull-out 286mm mean displacement,
snap back to 48mm; skin_min -2.8mm (authored inner shell layer), ~60/9474
particles below thickness at any metric point.

## Defects plain
- T-pose, grab ring instead of hand, low-res upscaled render (every 3rd
  frame rendered, interpolated; shared-CPU load).
- Cups elongate at peak pull; panel bottom bunches into a knot after
  snap-back; grab-edge strain spikes on tiny edges (same as v3).
- Tear stitches held 9/9 (caption: hard pull).
- Body collision mesh is the rest body; jiggle/squish displacement is
  visual only, collision does not follow it.
- Self-collision runs 60Hz, mesh narrow phase every 2nd substep (120Hz);
  SDF + CCD run every substep (240Hz).
