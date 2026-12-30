# v59 actual modules combined — real graft, not stub
Fringe mapping confirmed: graft_v49 was a stub (dict only, nothing grafted),
v50 rendered plain footprint extrusions (cardboard).
Fix grafted into combined v37 scene before still render (graft_v59.py):
- Extrusion mesh + old facade spans + old neon hidden from render.
- 20 actual buildings, 7,440 actual Poly Haven modular facade modules
  (2K kit, 4 sides, crown, solid core, 12m depth, roof slab), procedural 0.
  Log: V59 ACTUAL_BUILDINGS=20 ACTUAL_MODULES=7440 PROCEDURAL_BUILDINGS=0
- Ground v47+v41: segmented concrete sidewalk aprons + asphalt gutters
  2K PBR, cross streets + zebra crosswalks, 680m horizon ground blend.
- Textures 2K PBR (tex sizes incl 2048x2048 in log), sky kloofendal HDRI
  kept, v35 glossy reflections kept, cars nose-along-road kept.
- Neon v47 perpendicular blades HOTEL MAR/CLUB VIXEN/CAFE SOL/BAR AZUL.
  Eye-check defect: BAR AZUL blade reads mirrored in proof; matrix-basis
  fix is in graft code, re-render OOM-killed twice by parallel v60 lane,
  not claimed verified.
Render: native 1280x720 Cycles s16 OIDN t=4.5, trio + cars + actual
module buildings both sides + detailed ground in one distinct frame.
— Muse Cape
