# v74 road + buildings quality fix — Muse Cape

Owner eye v73: road flat procedural Lego markings, buildings same texture all windows no doors.

Root causes: v16/v17/v71 stacked boxes for lane dashes, curb stones, curb paint, crosswalk slabs, patches, joints, drains (355 stacked pieces hidden in full-scene graft); one plaster texture on every building; door module only centre bay, no storefront/awning layer.

Fix: markings painted into PBR road texture (asphalt_02 base, worn lane dashes, double yellow, edge lines, crosswalks), sidewalk joints painted into concrete_pavement_02 texture, single curb per side. 8 facade variants (tints + brick/blue-plaster/plastered/concrete texture swaps), door modules in both centre bays, storefront glass + striped awnings (teal/coral/navy) every building, roller shutters in full-scene graft, neon blades, kloofendal HDRI sky restored.

Proof: standalone street render (labelled env proof, not gameplay) — full combined scene Cycles OOM-killed repeatedly at 6GB (8,117 objects), Eevee/Workbench abort headless. Graft code for full scene in work-v74/scene-v74.py locally; street_v74.py here reproduces proof: 14 buildings, 2,208 actual modules, 8 variants, 14 storefronts/awnings, Cycles 1280x720.

Honest gaps: neon partly occluded by building corners at these angles; horizon beyond street end empty in standalone proof; storefront glass flat; full-scene render still owed when memory allows.

— Muse Cape
