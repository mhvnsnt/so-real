import json,os,struct,glob,hashlib
B=os.path.expanduser('~/workspace/so-real-world-wardrobe-v38')
P=os.path.expanduser('~/workspace/universal-walk-leonida-v37/work/pack')
inv={}
for p in sorted(glob.glob(P+'/**/*.glb',recursive=True)):
 d=open(p,'rb').read(); ln=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+ln])
 inv[os.path.relpath(p,P)]={"bytes":len(d),"sha256":hashlib.sha256(d).hexdigest(),
  "meshes":[m.get('name') for m in j.get('meshes',[])],
  "skins":len(j.get('skins',[])),"max_joints":max([len(s.get('joints',[])) for s in j.get('skins',[])]+[0]),
  "animations":[a.get('name') for a in j.get('animations',[])],
  "materials":[m.get('name') for m in j.get('materials',[])],
  "morph_targets":sum(len(m.get('primitives',[{}])[0].get('targets',[])) for m in j.get('meshes',[]))}
json.dump(inv,open(B+'/inventory.json','w'),indent=1)

slots=["hair","makeup","top","bra","bottom","underwear","hosiery","shoes","gloves","jewelry","hat_mask","accessory"]
def outfit(name,status,items): return {"name":name,"status":status,"slots":{s:items.get(s) for s in slots}}
reg={
 "pack":"So Real world+wardrobe v38","date":"2026-12-27","signed":"Muse Fringe",
 "law":["default outfits LOCKED never overwritten","fixes build on secondary outfit only","one hair system at a time, never stacked","single body skeleton drives conforming clothing/hair","no guessed offsets, no per-part own-armature fit, no broken exporter","source weights/hierarchy untouched unless measured refit gated","every swap eye-checked front/side/back + walk/idle before approved"],
 "characters":{
  "kiriko":{"base":"Genesis 8 female (Kiriko-textured.glb, 624 joints, 703 morph targets in pack)",
   "default_outfit":outfit("Kiriko source default","LOCKED_APPROVED",{"hair":"teal source hair","hat_mask":"red fox-ear visor mask","underwear":"source panty","makeup":"source face/tattoos"}),
   "secondary_outfit":outfit("Kiriko fix/swap","SECONDARY_BUILD",{"hair":"teal source hair","hat_mask":"red fox-ear visor mask","top":"ADD: fitted top (conform, morph-follow)","bra":"ADD: fitted bra (conform, morph-follow)","underwear":"source panty","makeup":"source face/tattoos"}),
   "alternates":["Thea Hail refit approved v5 (swappable, not default)"]},
  "adri":{"base":"Adri-served.glb 727 joints, Hair1 source rig",
   "default_outfit":outfit("Adri rainbow default","LOCKED_APPROVED",{"hair":"Hair1 brown wavy source-exact","top":"rainbow top","bottom":"rainbow pants","makeup":"source face"}),
   "secondary_outfit":outfit("Adri fix/swap","SECONDARY_BUILD",{"hair":"Hair1 brown wavy source-exact","top":"rainbow top","bottom":"rainbow pants"}),
   "alternates":["rainbow hair option"]},
  "megami":{"base":"Megami served build 469-joint parts skeleton, Flora+A2 locked Dec24-25",
   "default_outfit":outfit("Megami A2 Roses and Bows","LOCKED_APPROVED",{"hair":"Flora waves+bangs","underwear":"Roses&Bows pantie","hosiery":"Roses&Bows stockings+garter","gloves":"black gauntlets","jewelry":"Sugar choker","makeup":"tiger amber eyes + refit lashes"}),
   "secondary_outfit":outfit("Megami top/bra fix","SECONDARY_BUILD",{"hair":"Flora waves+bangs","top":"FIX/ADD: fitted top over A2 base","bra":"FIX/ADD: fitted bra","underwear":"Roses&Bows pantie","hosiery":"Roses&Bows stockings+garter","gloves":"black gauntlets","jewelry":"Sugar choker","makeup":"tiger amber eyes + refit lashes"}),
   "alternates":["A1 Shrine Regalia MEG_OUTFIT=a1","afro MEG_HAIR=afro (reseat+sheen, exclusive)"]}},
 "genesis_sliders":{"registry_held":"718-entry universal G8/G9 dial registry (stance_walk_dials.json Dec23)",
  "categories":["body shape","face shape","breast/hip/waist","height/proportions","expression","pose ERC (Feet Twist, Legs Out, Arms Up Down, Hand Grasp, asymmetry)"],
  "rule":"slider change => clothing/hair morph-follow refit + hand/foot target refit + gates rerun; sliders never create stance/walk"},
 "makeup_system":{"slots":["foundation","blush","eyeshadow","eyeliner","lashes","lipstick","brows","tattoo","eye_color"],
  "method":"texture/decal layers on source UV, lashes geometry refit measured to eye line (v37 gate <18mm), never baked into skin texture"},
 "fit_pipeline_industry":[
  "1 source garment on same Genesis generation, bind pose matched",
  "2 conform: single body skeleton, part-bone->body-bone rest transform (DAZ Transfer Utility / Generation Bridge equivalent)",
  "3 weight transfer barycentric from body surface, smoothing at seams, straps flush",
  "4 morph follow: garment morphs generated per body slider delta",
  "5 clearance shell measured: 2-6mm body garments, straps flush, no tube, no skin hiding/deleting",
  "6 collision: cloth vs body SDF/BVH, self-collision exact mesh, hair roots pinned + lag + wind",
  "7 gates: penetration 0 at bind/idle/walk extremes, sole-lock +4.0mm, hair seat, facing=velocity",
  "8 eye-check front/side/back closeup, owner approval before default"],
 "exporter_rules":["glTF 2.0, one skin per character assembly","joint names unique, no name-collision remap (v28 Flora head/Head lesson)","weights normalized, max 4 influences","morph target names preserved","no guessed scale/offset transforms","round-trip reimport + gate rerun before land","broken exporter output labelled UNUSED, never presented"],
 "gta_6m_exact_state":"No readable GTA VI install/RPF in hand; Xbox copy encrypted, no PC. Held: saves/layout/catalogue/schema only, 0 RAGE/meshes/clips. FiveM/GTA V documented systems (navmesh peds, blocking objects, RVO) already wired v25. Pipeline ready for own-copy readable export (SixNG/OpenVI/vicerpf) - no pirated/leaked files used or claimed."}
json.dump(reg,open(B+'/wardrobe_registry.json','w'),indent=1)

acts={}
def A(name,loc,props,ik,anim,needs): acts[name]={"location":loc,"props":props,"ik_targets":ik,"animation_source":anim,"needs_effect":needs,"blend":"idle<->action smootherstep, foot lock, facing=velocity"}
A("eat","cafe/diner table",["plate","fork","cup"],["hand_to_mouth","seated pelvis"],"seated eat clip slot + finger grasp dial","hunger+")
A("sleep","bedroom bed",["bed","blanket"],["lying pelvis","head pillow"],"lie down/sleep/wake clips","energy+")
A("interact_talk","anywhere",["phone optional"],["gaze","gesture hands"],"talk gesture partials + lip/blink","social+")
A("drive","car driver seat",["CarConcept + traffic cars"],["hands wheel 9-3","feet pedals","seated"],"enter/exit/drive clips, wheel steering IK","travel")
A("club_dance","club floor",["DJ booth","lights"],["full body rhythm","hair lag"],"dance clips per personality, beat sync","fun+")
A("sit","bench/chair",["bench"],["seated pelvis","feet floor"],"sit/stand clips","rest")
A("walk_run","street navmesh",[],["foot IK ground sensing"],"trio walk templates locked v34","travel")
A("shop_clothes","clothing store",["wardrobe mirror"],["try-on pose"],"wardrobe swap UI slots above","outfit")
A("makeup_mirror","bathroom/studio",["mirror","brush"],["hand to face"],"makeup apply partial","look")
A("hair_style","salon",["chair","mirror"],["head still"],"hair swap exclusive","look")
A("swim","pool/beach",["water"],["full body"],"swim clips, cloth wet material","fun+")
A("phone","anywhere",["phone"],["hand ear/screen","gaze"],"phone partials","social")
A("workout","gym",["weights"],["hands grip","feet plant"],"lift clips","fitness")
A("cook","kitchen",["pan","stove"],["hand pan","stir"],"cook partials","hunger+")
A("shower_bath","bathroom",["tub"],["seated/standing"],"wash partials, hair wet","hygiene+")
world={"pack":"So Real world actions v38","signed":"Muse Fringe","actions":acts,
 "systems":{"needs":["hunger","energy","hygiene","fun","social"],"nav":"navmesh + RVO ped/prop avoidance v25","traffic":"car cruise/brake/accel/suspension/brake flare v15","collision":"exact-mesh self + prop capsules + foot IK sole-lock","camera":"front hemisphere faces readable, GTA-style follow","day_cycle":"HDRI sun, neon night signs v37"},
 "honest":"Action graph + slots wired as data; eat/sleep/drive/dance clips themselves not yet authored/rendered - next proof is one action scene (club dance or drive) full60."}
json.dump(world,open(B+'/world_actions.json','w'),indent=1)
print("built",len(inv),"glb",len(acts),"actions")
