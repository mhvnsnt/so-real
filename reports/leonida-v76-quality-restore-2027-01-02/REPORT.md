# v76 quality-drop audit + restore — 2027-01-02

Owner question: why is quality dropping from most approved high-quality stuff?

## Root cause plain
Lanes kept proving one system in a standalone scene (v74/v75 empty street, aerial camera, low samples) and that proof replaced the combined approved frame. Nothing approved was deleted from the repo — it just stopped being in the picture. Standalone env proof presented as progress = regression V sees.

## Exact regressions v75 vs approved v35-v38/v50/v62
- Characters: trio absent (v50 street-level trio, hair/wardrobe/tattoos/sole contact)
- Cars: tiny distant + displaced sidewalk car (v50 glossy clearcoat nose-along-lane)
- Buildings: flat pastel, striped awning slabs (v62 grounded modules, v74 variants/doors/storefronts)
- Road/ground: empty wide asphalt, tan horizon end-of-world, no trees/lamps/props (v50 trees/lamps, v74 painted PBR)
- Sky/reflections: washed flat, nothing reflective (kloofendal HDRI 1.05 + glossy)
- Neon: clipped edges (v47 blade double-faced)
- Camera/grade: high aerial empty street, flat light (street-level trio warm grade)

## Restore
OPTIONS.json in this folder: highest approved per category = DEFAULT, standalone proof never the game.
Rendered combined trio+cars+street from approved base scene (v59 graft on v35/v37, megami-dec, SAMPLES=8, 1280x720, STILL DONE 90.5s), decode-verified, eye-checked side-by-side vs v75 in contact-sheet.jpg.

## Honest gaps
Neon BAR AZUL still mirrored in this base frame (v59 defect, v62/v74 blade fix not yet grafted into trio scene — next lane), left sidewalk texture noisy, samples 8 below v50 quality floor for final cuts. Trio/cars/sky/reflections restored in frame; building variety graft into trio scene still owed.

— Muse Cape
