# Hole / tear fill standard (owner approved 2026-12-19 18:12 CST)

Owner: "we can keep using that way to fill in holes and stuff...
anytime we have tears or holes and stuff we can fix it" — approved on
Kiriko fishnet patch v5 (landed so-real main 80e5f659).

Use this for any garment tear/hole that is not in the source. Never
present a hole/tear that the source does not have; never fill with a
guessed-scale, indented, or illusion patch.

## Method (derived from surrounding garment, no guessed numbers)
1. Prove it is a real hole first: check opaque vs alpha-clip materials
   (forced alpha-clip punched fake holes in Kiriko v1), then geometry
   coverage — boundary edges / uncovered body faces in the zone,
   magenta/diag render if needed. Source tears stay; non-source go.
2. Coverage shell from the model's own body surface over the uncovered
   faces, plus tuck rings under the surrounding garment.
3. Same shell lift: measure surrounding garment verts' clearance over
   body, IDW-interpolate that lift field across the patch. Core sits
   flush at surrounding shell height, never indented into a crease;
   outer tuck rings taper under garment (no z-fight seam).
4. Shell smoothing (boundary fixed) so patch bridges folds like the
   garment, re-projected to at least the lift field along body normals.
5. Same pattern scale: UV from per-side affine fit on surrounding
   garment verts so net/pattern scale, orientation and phase continue
   across the seam. Gate: patch UV density vs surrounding ratio near
   1.0 (Kiriko v5 0.83, was ~1.9x off in v4 — fail that).
6. Exact body weights/skeleton, same material as surrounding garment,
   opaque unless source is alpha. Body whole underneath, never
   hide/delete skin. Tattoos/markings stay on skin under clothing.
7. Gates before showing: uncovered faces in zone = 0 (or named),
   clearance median matches surrounding, UV density ratio measured,
   eye-check closeup front/side/back at judging speed. Faint seam at
   the garment's own hole edge is named plainly if it remains.
8. Approved fixed version replaces all broken versions in wardrobe/
   registry; superseded versions marked do-not-use, old ids resolve
   to the approved one.

Reference implementation: reports/kiriko-fishnet-patch-v5-2026-12-19/
build_v5.py. Related: docs/SELF_COLLISION_STANDARD.md,
docs/HAND_BODY_COLLISION_STANDARD.md, docs/COLLISION_PHYSICS_STANDARD.md,
docs/SOURCE_EXACT_FIRST_TURN.md.
