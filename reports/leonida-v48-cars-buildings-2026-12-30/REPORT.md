# So Real v48 — cars along street, buildings with real volume

Owner eye defects in v47 were right: cars sideways, buildings thin cardboard.
Root causes found by measuring transforms, not guessing:
- Car length is local Y and rotating the glTF root alone was cancelled by child
  parent-inverse transforms, so the car never actually turned. Fixed by rotating
  through an empty parent: driving cars in lanes and parked cars at curbs now sit
  nose-along-the-road (rz +90 south side, -90 north side).
- Buildings were hollow facade-module shells with no roof or core. Fixed: 12m
  deep footprints (grown backward, street front line kept), side walls covering
  full depth with normals outward, solid core, roof slab and base slab inside the
  actual Poly Haven CC0 facade modules. 20 buildings, 2,604 actual modules,
  procedural buildings 0.
- Signs (HOTEL MAR, CLUB VIXEN, CAFE SOL, BAR AZUL) and PBR ground/sidewalks/
  curbs/crosswalks/lamps kept; signs moved toward street, still partly clipped
  by building corners at these camera angles — honest remaining defect.
- Proof rendered in Blender, eye-checked: cars front/rear along lanes in street
  and reverse views, roofs and depth visible in oblique view.

— Muse Cape
