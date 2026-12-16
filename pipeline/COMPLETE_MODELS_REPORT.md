# So Real — Complete Models Pipeline Fix (2026-12-15)

Owner order: fix whatever makes files come through incomplete, permanently, all models complete, into repo.

## Root cause (permanent fix in pipeline/)
1. Apply-modifiers export zeroes shape keys (Adri 1464→0, Kiriko 707→0, Build-A-Bod 277→0).
2. Morphs stripped for size; capture copy shipped as master.
3. Hidden/collection-excluded hair/outfits never export.
4. Colour maps lost in DAZ material-graph conversion (Mae, Ryusan, Kiriko tattoos).
5. Primitive-summed counting hid unique-morph loss.
6. Meshopt applied to already-stripped files, never validated.
7. Scale/squash + rig thinning, no height check.
Fix: export_preserve.py hard-codes export_apply=False, morphs on, un-excludes collections, rewires colour graphs, keeps all bones/textures; validate_glb.py fails any morph/mesh/image/colour/joint drop or height ratio outside 0.98–1.02. Capture copies only via explicit --capture-copy suffix.

## Re-exported complete (41 GLBs + Adri piece set)
Batch1 (15): Mae 353 keys/31 imgs, Da'ree 36/88, Daldri 46/32, Qhala 86/14, Essi 111/20, Poppy 123/25, O'rn 24/54, Vielra 219/35, DesertGobbo 2/15, Grussy 2/10, Lizzy 47/29, Hara 321/42, Matara 21/51, Juniper 43/81, Reptilian 0/8.
Batch2: Adri body 556 unique keys + dress/bottom/hair1/hair2/wardrobe pieces, Kiriko 414 tattooed, Megami 476 tattoos+afro, Tobi 55 female anatomy, Pond 66, Rahkasa 98, Ryusan 64 colours fixed, Scarlett 17, Astra 242 (untextured source), Madelyn/BuildABod/Conduit/Chunli/Melanie/Kasumi served-original exact (morph source blends not in releases, fetch owed).
Batch3 (11): Menajerii 516 keys/80 imgs (was 0/0), Chatur 98/7, Succubus 170/60, BioFemale 410 (0 imgs, DAZ material wiring owed), MrSmith 138/24, Baigo 11/7, Kirill 2/19, Lestya 2/12, Jessy 45/7 outfits restored, Spooki 0/1 shirt restored, Lae'zel 8 meshes layers separate 0 textures.
Audit/fetch owed: Studio Female (CC0 base by design), Wolf womens (Sketchfab CC BY rigged original), Wolf werewolf, Yeah boy/Yeah-Chan source hunt, Madelyn 153, Build-A-Bod 277, Conduit/Chun-li/Melanie/Kasumi intake blends, original Daldri 106.
Duplicates: Kiriko-full byte-identical duplicate; Qhala_complete NOT duplicate (poorer, retire name).
Excluded: Quaternius, KayKit, Pantera, Mariposa, Silvertongue.

GLBs in so-real release complete-models-v1; manifests/hashes in repo. Defects per batch reports.
