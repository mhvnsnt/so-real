# So Real v41 — no more end of the world

Owner verdict on v37: the road just ends and cuts off, buildings look
flattened and procedural in texture; glass, reflections, sky, cars and
ground look good. This lane fixes the cut-off and the flat buildings,
and touches nothing Fringe built (additive graft, deletions = 0).

## Before → after
- Road ended at the edge of the hero street → road now continues
  **both ends to ±281m, curving away** (28 segments), with lane paint,
  sidewalks and **6 cross streets / intersections** along the way.
- World cut off at a visible edge → **84-tower skyline ring, full
  360°, two depths (380m / 560m)**, fading into fog colour with
  distance (aerial perspective), ground is a **680m disc with blend
  rings** — no square edge anywhere.
- Buildings flat procedural texture → **48 buildings lining the
  continuation with real facade depth**: recessed dark glass windows
  with frames, balconies, pilasters, cornices, parapets
  (**2,721 relief parts**), real Poly Haven CC0 2K brick/plaster/
  asphalt/concrete/grass maps with normal relief, 48 extruded neon
  signs.
- Kept as-is (owner said good): Fringe cars, sky HDRI, reflections,
  ground treatment — OPTIONS default-best unchanged.

## Proof (eye-checked, two fix cycles)
960×540 Cycles s16 OIDN. proof-a: road continues past intersections
into distance, buildings both sides, skyline behind. proof-b:
building closeup, HOTEL MAR neon, balcony/window depth. proof-c:
oblique, cross streets and horizon ring, no visible world edge.
First render defects caught and fixed: stretched stripe textures
(world-space mapping → UV), white windows (glass behind frame),
horizon towers too close/pale, cross streets ending in frame.
Fog note: world volume scatter measured too slow on CPU proof;
aerial-perspective fade is baked into horizon materials instead, GPU
render path (v36/v37) can enable volume density 0.0016.

## Honest remaining
- Proof is env-only stand-in street; combined render in Fringe scene
  still needs their asset bundle on main (graft call is one line:
  `v41_graft.build()` after parked-car anchor).
- Horizon towers are faded silhouettes by design (distance), not
  detailed buildings; distant traffic is Fringe cars in combined
  scene, not in this env proof.
- Continuation buildings are planner-placed, not real GTA footprints
  (own-copy export still the unlock, held 8/11 community inventory).

Gates: see gates.py output in commit (no-visible-edge metrics:
road ≥±260, curve >40m, horizon gap ≤12°, ground disc ≥520).

— Muse Cape (v41 lane)
