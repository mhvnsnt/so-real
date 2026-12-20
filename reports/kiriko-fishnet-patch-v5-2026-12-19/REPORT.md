# Kiriko v5 — fishnet patch same scale, same shell lift (2026-12-19)

Owner order: v4 patch nets were a different scale and indented instead of
filling the hole at the same shell, lift and scale as the surrounding garment.

## Measured v4 defect
- Patch UV density median 1.22 UV/m vs surrounding tights 0.65 UV/m: nets
  ~1.9x too small.
- Patch offset 4.0mm vs surrounding tights clearance median 6.5mm: indented
  step below the garment shell, sinking into the glute-fold crease.

## Fix (derived from surrounding garment, no guessed scale/lift)
- Lift field: IDW interpolation of surrounding tights verts' measured
  clearance over body (sample median 6.41mm), core raised to sit flush with
  the surrounding shell instead of indented; outer tuck rings taper under
  the garment so no coincident z-fight seam.
- Light shell smoothing (4 laplacian passes, boundary fixed) so the patch
  bridges the fold like the garment, re-projected to the lift field.
- UV: per-leg affine (x,z)->uv fit on surrounding tights verts, so net
  scale/orientation continue across the seam. Patch UV density 0.461 UV/m
  vs surrounding 0.554 UV/m, ratio 0.83 (was ~1.9x off in v4).
- Exact body weights, tattoos stay on skin underneath, body whole, opaque
  garment materials, hair source-seated, self-collision solver retained
  (60 frames, max residual hand penetration 9 verts on swing frames).

## Video
kiriko-fishnet-patch-v5.mp4, 5.0s, 360x450, native 12fps, 60 real frames,
sha256 124db919... Back pelvis closeup idle/walk, back walk, front hands/hips.
Eye-checked stills + contact sheet: nets same diamond scale as surrounding,
patch flush at shell lift, no indentation, no small-net patch region.

## Defects plain
- Faint seam line remains at the garment hole edge in back closeup (the
  tights' own missing-coverage boundary); patch no longer indented or
  scale-mismatched, but the edge is not invisible.
- Small-net strip at centre crack is original garment geometry/UV, not patch.
- Coverage gate counts 13/5230 zone faces >12mm from garment surface at the
  raised shell lift (metric counts raised shell distance; no visible hole
  in eye-check).
- Top cup still smaller than bust, underbust shows; boot heel patches remain.
- XXXSL not landed (repo over size quota, previously verified).

Next ranked: 1) seam-edge feather/retopo to erase hole-edge line,
2) cup coverage + boot heel, 3) flesh indent + finger curl on contact.
