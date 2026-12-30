# So Real v52 — cloth universal attach

Plain bake vs runtime answer: Runtime simulation is the default and is NOT baked into the model. Baking freezes one movement into the mesh/cache and breaks swaps. Bake only after a shot/model is approved and fixed, as a render cache fallback. Attach stays live in the scene.

Inventory stacking with MetaCloth/NeDO/TinyNeDO: Kiriko wardrobe registry, Fringe v38 swappable secondary top/bra, Megami GLB body, Adri hair-collision/cloth technique, Kiriko/Adri/Megami/Flora cast, v50 cloth config. Not cloth: cars, facades, trees.

Wired: universal attach (cloth_attach.py + cloth-attach.json) — runtime simulation NOT baked, +4.0mm offset frame-synced, per-garment collision proxy inflated from body mesh, TinyNeDO portable / MetaCloth-NeDO UE5 solver slots, baked cache fallback only for approved fixed shots. Wardrobe defaults unchanged, deletions 0, combined base quality kept.

Gates: config parses, offset=4.0 asserted, attach smoke PASS.

— Muse Cape
