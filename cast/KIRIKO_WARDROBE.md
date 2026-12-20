# Kiriko wardrobe (owner updated 2026-12-19 18:12 CST)

## DEFAULT: textured source outfit
Red fox-ear visor mask / horn hat + bow + bikini bottoms, textures
attached (reports/kiriko-textured-outfit-2026-12-19/, landed 836d9ab).
Kiriko wears this in So Real by default unless owner says take off/switch.
Tattoos on skin under clothing, teal hair/bow kept. Bare-body default
law still applies elsewhere.

## SWAP OUTFIT: Thea Hail refit APPROVED v5 (owner approved 2026-12-19)
Blue/black/gold top, black bottoms + fishnets, knee boots, wristbands.
Owner 18:12 CST: "that counts I approve that... now she has that outfit
she can swap into and make sure when we put this outfit on her it's this
one this fixed one and this one replaces all those broken versions of
this outfit... she has her other outfit parts we could combine them or
swap them out but this is one outfit for her."

- Use ONLY approved v5: reports/kiriko-fishnet-patch-v5-2026-12-19/,
  landed so-real main 80e5f659, video sha256 124db919..., build_v5.py.
- REPLACES / SUPERSEDES all earlier broken versions: shell-fit v1
  c5148f1, collision v2 3018a6ce, hand collision v3 43e1a25c,
  self-collision v4 f7c025c4. Never load those in show/scene/casting.
  Old id thea-hail-refit-shellfit resolves to thea-hail-refit-approved-v5.
- Shell-fitted to her morphed surface, no gap/no clipping fit, body
  whole underneath, tattoos stay on skin under clothing (show through
  fishnet), character self-collision hands slide hips/thighs.
- Pieces are combinable/swappable with her other outfit parts (source
  mask/horn hat, bow, bikini bottoms) on owner word; as a set it is
  one complete outfit.
- Known defects approved as-is / still named: faint seam at hole edge
  back closeup, cup smaller than bust/underbust shows, boot heel
  patches, GLB attire-toggle export still owed.

Machine-readable: cast/kiriko_wardrobe.json (default_outfit +
swap_outfits, single source of truth for scene/cast loading).
Hole/tear repair method: docs/HOLE_FILL_STANDARD.md (owner approved).
