# Cloth + soft-body lane (from owner link summary)

Sources as summarised, no invented post details: MetaCloth UE5.8; NeDO GPU cloth + reduced FEM soft tissue CPU two-way feedback, 8.7/5.4/1.9% less movement, offline 120Hz, +4mm offset/frame sync anti-clipping; TinyNeDO open-source 22KB GPU cloth/hair for UE5/Godot/Three.

## Wiring into So Real
- Characters/wardrobe (Fringe v38 secondary top/bra swappable): cloth layer = TinyNeDO-style GPU cloth slot (open-source, engine-portable to our Blender/Godot/Three path), soft-tissue feedback slot documented for UE5.8 MetaCloth/NeDO when engine build runs there.
- Anti-clipping: +4.0mm offset, frame-synced — matches Kee +4.0mm rule already in project. Config in cloth-softbody.json, gate-checked.
- Hair: TinyNeDO cloth/hair slot per character (Kiriko/Adri/Megami/Flora).
- Offline bake target 120Hz for episode cuts, realtime preview lower rate.
- Movement damping targets recorded: 8.7/5.4/1.9% less movement tiers as reference values to measure against, not claimed achieved.

Status: slots + config wired, measurement owed in-engine. No quality regression: wardrobe defaults unchanged, cloth is additive layer.

— Muse Cape
