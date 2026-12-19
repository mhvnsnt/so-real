# Collision physics standard — hair/body/clothes/environment (2026-12-18)

Owner order: industry/retail/commercial collision for everything so
nothing clips through anything; real objects in real space. GTA VI/RAGE
itself is not held (Save Garage holds no engine/meshes/animations — plain
limit, labelled). The retail METHOD is wired instead:

## Retail method (RAGE/Euphoria, UE Chaos, PhysX, Jolt XPBD, Marvelous/Vellum)
1. **Bone colliders auto-fitted to the skin mesh** (UE Physics Asset
   method): capsules on limb/neck segments, ellipsoids on head/chest/
   pelvis, radii fitted from verts weighted to each bone (p97, shrunk
   0.92 so natural rest contact is not pushed off). Updated every frame
   from live bone transforms — colliders follow breathing/sway/turns.
2. **Clothes = expanded body colliders** (+10mm fabric offset) so hair
   rests ON clothing, not in it. Cloth itself: XPBD strain-limited shell
   with body-mesh+SDF+CCD collision (Pond v5/v7 lane), seam tear points,
   per-material presets. No body-hide deletion; body stays whole.
3. **Hair = guide chains** (Jolt/PhysX/TressFX method): roots pinned at
   scalp (source seat untouched), lag+wind composed on source pose,
   every joint constraint-projected out of body/clothes/other-character/
   environment colliders with 12mm thickness, iterated root->tip.
   Head collider enforced from segment>=2 so scalp roots keep source seat.
4. **Environment colliders:** ground plane, building/sidewalk AABBs,
   moving car AABB; road/ground height from real Leonida grid in world
   lane (feet sole clearance measured, v3: 0.004m).
5. **Other characters are colliders too** — no interpenetration between
   girls; unique cast, no clones.
6. **Measured gate, not eyeball-only:** BVH signed-distance sampling of
   hair verts vs evaluated skin mesh, clothes vs skin, hair vs clothes;
   feet min-z vs ground; joint penetration before/after solve logged
   every 12 frames. Report worst mm plainly; nonzero is named, not hidden.

## Known limits (named)
- Capsule/ellipsoid colliders approximate skin; BVH gate catches residual.
- Hair cards can still cut sharp corners between joints (retail trade).
- Strand-vs-strand self-collision not in this lane (retail games skip it
  for guide hair; cloth self-collision exists in Pond cloth lane).
- No GTA VI meshes/engine held; authored street/car labelled stand-ins.

## v7 additions (2026-12-19, owner: hair collides with face/shoulders/body/scalp + all objects, all girls)
7. **Face colliders:** forehead, cheek L/R, jaw, nose ellipsoids fitted by
   partitioning head-weighted skin verts, anchored to head bone, 4-6mm
   strand thickness so hair rests/slides ON the face, never through it.
   Enforced from guide-chain segment 1 (roots pinned at source seat).
8. **Scalp collider:** skull ellipsoid (top/back partition), enforced from
   segment 2 so the approved source seat/root zone is never moved; no scalp
   shell/illusion, no manual offsets, ever.
9. **Shoulders:** clavicle capsules (neck->shoulder) + shoulder caps + neck
   capsule, so strands drape over the shoulder line instead of cutting it.
10. **Segment sampling:** joint head/midpoint/tail all projected (cards cut
    fewer corners), 7 solver passes, chest/pelvis ellipsoids tightened to
    measured torso (no min-radius inflation), clothes offset +7mm.
11. **Kiriko (no hair bones):** measured vertex push-out vs the same
    colliders in evaluated pose via shape key, capped 30mm, neighbour
    smoothed, scalp-root zone pinned, source hair never reseated. Plainly
    not a strand sim; full strand rig is the upgrade path.
12. **All girls:** this standard applies to Adri, Kiriko, Pond and Megami.
    Pond hair/cloth lane and Megami carry the same face/scalp/shoulder/
    body/object colliders when their scenes are next built; not faked here.
13. **Region gate:** penetration count + max depth before vs after solve,
    split face/scalp/shoulder/body/object, for Adri guide joints and
    Kiriko hair vertices, plus BVH hair-vs-skin sampling. Nonzero residual
    is named plainly.
