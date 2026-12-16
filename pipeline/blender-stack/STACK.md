# Blender stack — clothing, cloth, rigging, materials, character, mod-tool architecture
Blender 5.3.1 local. Owner framing: mirror/mod tool attachable on top of named commercial bases; pull named material, no paid without money word.

## Ranked free/open wired
1. Native shell fitter (ours, proven Pond): body-surface shell, normal offset ~3.9mm, exact weights+morphs, body-hide, landmarks pelvic floor/mons/hip/bust/underbust. WWE2K/GTA method.
2. Blender native Cloth + Geometry Nodes XPBD (5.2+ experimental): pinning, sewing springs, self-collision, pressure. Tight pieces skinned shell, loose/straps cloth sim.
3. MPFB2 (GPL, assets CC0/CC-BY) cloned 2323214: parametric humans, Rigify/Mixamo rigs, clothes/hair/material library, expressions/visemes.
4. BlenRig (GPL) cloned 24ef3de: film rig, facial, auto skinning, alongside original bones never strip.
5. VRM Addon (MIT option) cloned 7add7ed: springBone interchange hair/cloth/jiggle, humanoid rig.
6. TexTools (GPL) cloned 89cb4cf: UV, baking, texel density for patterns/materials.
7. Rigify+CloudRig (bundled/GPL): control rig alongside DEF skeleton.
8. Diffeomorphic DAZ importer (GPL, held in repos): Genesis morphs/FACS bridge.
9. Cloth Lab free GPL-3 (slohero.com/tools/blender/en/): patterns, garment extraction from painted body regions, sewing, wrinkles — evaluate install, Blender 4.5+/5.2 tearing.
10. Garment Tool / Simply Cloth Studio 2 / Marvelous Designer / CLO / Auto-Rig Pro / Substance: PAID, not bought, ranked only. Simply Cloth ~$36-46 wraps native solver; Marvelous/CLO pattern-industry standard for layered costumes.

## Materials
BlenderKit free tier, ambientCG/Poly Haven CC0 PBR, Layer Painter, procedural node groups; 2K26 material/shader/texture sets pulled as named mod material into library with recolor/pattern/image slots per piece.

## Mod-tool architecture
Core fitter + cut definitions portable JSON -> per-model shell regeneration from her surface/landmarks -> weights/morphs copied -> validator gates -> Godot Jolt/spring/IK runtime. Attachable layer over any base game/show; standalone export glTF/FBX/USD.

Sources: vfxrendering.com/best-cloth-simulation-for-blender, extensions.blender.org/add-ons/mpfb, slohero.com/tools/blender/en
