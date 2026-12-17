# Pond cloth v7 combined — 2026-12-17
Owner verdict v6: too stiff, not stretching/pulling away, worse than v4.
Combine: v4 base (stretch, low friction, exact mesh+self collision, CCD)
+ v6 strain/area/LRA tuned looser per material, strain cap as safety only.
Swim: cap 1.85 (v6 1.30), 3 iters once/substep (v6 8x2), area 0.22
0.32-2.8 (v6 0.55, 0.45-1.85), LRA geo*2.3+70mm (v6 *1.45+20mm).
Grab grip harder 0.92 (v4/v6 0.80), same pull distances as v4 in video,
final hard pull x1.3. Bob default. Video 19.3s 540x960 sha256 3a740448...
Presets: swim cotton satin denim leather mesh latex sticky, each own
strain cap/area/LRA/friction/bend/thickness (denim cap1.25 stiff,
latex cap2.20, mesh 2.00, swim 1.85). Shear separate via area constraint.

Same pull distance comparison (disp mean, skin med):
- Panel t3: v4 .072/13mm, v6 .052/10mm, v7 .068/12mm
- Cups down t6.8: v4 .131/130mm, v6 .051/31mm, v7 .106/98mm
- G-string t13: v4 .286/237mm, v6 .135/57mm, v7 .262/194mm
- Strain max panel: v4 20.3, v6 2.6, v7 8.0; hard pull v4 28.1, v7 8.7
Pull-away restored near v4, extreme stretch spikes cut ~60-70% vs v4.

Harder pull test (sim, pull-scale 1.35, grip 0.97): panel disp .074,
cups .113/102mm, g-string .291/214mm, strain p99 2.3-3.2 max 9.1,
tear stitches held 9/9, no explosion/NaN. More force = more travel,
fabric holds; tear still not triggering (threshold/seam work owed).

Defects plain eye-checked: panel bottom bunches into knot after snap,
cups elongate spiky with small holes at peak pull, hole visible panel
hard-pull final beat, T-pose, grab ring not hand, low-res upscale,
tear stitches held 9/9. Not denim-stiff anymore; not hole-free yet.
Next: dense stitch mesh + remeshing + seam tear points (audit gaps).
