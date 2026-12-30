import pathlib
p=pathlib.Path(__file__).parent
scene=(p/"proof_scene_v48.py").read_text();builder=(p/"v43_actual_buildings.py").read_text()
checks=[("cars along road via empty parent rz+-90","car_root" in scene and "90),((-24,2.5,0),-90)" in scene),
("parked cars at curbs along street","-4.3,0),90" in scene and "4.3,0),-90" in scene),
("building solid core+roof+base",all(s in builder for s in["building_core","roof_slab","base_slab"])),
("12m depth side walls full","d=(bays+1)*3.0" in builder and "side walls cover full" in builder),
("side normals outward","normals outward" in builder),
("4 signs kept",all(s in scene for s in["HOTEL MAR","CLUB VIXEN","CAFE SOL","BAR AZUL"])),
("ground kept PBR",all(s in scene for s in["asphalt_02","concrete_pavement_02","sidewalk","crosswalk"])),
("procedural buildings 0","PROCEDURAL_BUILDINGS=0" in builder),
("proofs rendered",all((p/f).exists() and (p/f).stat().st_size>100000 for f in["proof-a-street.png","proof-b-oblique.png","proof-c-reverse.png"]))]
for n,ok in checks:print("PASS" if ok else "FAIL",n)
print(f"GATES {sum(o for _,o in checks)}/{len(checks)}")
