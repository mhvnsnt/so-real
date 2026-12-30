import pathlib
p=pathlib.Path(__file__).parent
scene=(p/"proof_scene_v47.py").read_text();builder=(p/"v43_actual_buildings.py").read_text()
checks=[("blade signs perpendicular double-sided","blade_" in scene and "math.radians(90)+flip" in scene),
("4 signs kept",all(s in scene for s in["HOTEL MAR","CLUB VIXEN","CAFE SOL","BAR AZUL"])),
("ground real PBR asphalt+concrete+grass",all(s in scene for s in["asphalt_02","concrete_pavement_02","leafy_grass"])),
("sidewalk curb crosswalk lamps",all(s in scene for s in["sidewalk","curb","crosswalk","lamp"])),
("expanded 20 buildings specs",builder.count(",0),")+builder.count(",math.pi)")>=20),
("procedural buildings 0","PROCEDURAL_BUILDINGS=0" in builder),
("proofs rendered HD",all((p/f).exists() and (p/f).stat().st_size>150000 for f in["proof-a-street.png","proof-b-oblique.png","proof-c-reverse.png"]))]
for n,ok in checks:print("PASS" if ok else "FAIL",n)
print(f"GATES {sum(o for _,o in checks)}/{len(checks)}")
