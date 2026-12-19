# Kiriko default outfit set (2026-12-19)

Owner 03:18 CST: textured source outfit (red fox-ear visor mask/horn
hat + bow + bikini bottoms, textures attached) is Kiriko's DEFAULT in
the So Real show unless he says take off/switch. Thea Hail shell-fit
refit (most upgraded/fixed only, collision v2 over shell-fit v1, never
broken version) attached as swappable alternate. Bare-body default law
still applies elsewhere.

Verified: Kiriko-textured.glb landed 836d9ab, manifest read back from
origin (58,383,256 B, sha256 61350ac1...ffd48, 3 parts hash-listed);
mask base_D atlas relinked source texture, bow source textured, panty
reference-matched red labelled. Tattoos on skin under clothing.

Wired: cast/kiriko_wardrobe.json (default_outfit=source-textured,
single source of truth), cast/KIRIKO_WARDROBE.md, CAST.md default line.

Proof: textured sway video + atlas stills in
reports/kiriko-textured-outfit-2026-12-19/proof/. Kiriko-next-to-Adri
together video still owed: local so-real clone failed an execution-risk
check in this lane, so its GLB chunks were not loaded/rendered here;
needs owner go-ahead to process that clone or an uncontended lane with
a clean checkout. Alternate defects named in wardrobe json.
