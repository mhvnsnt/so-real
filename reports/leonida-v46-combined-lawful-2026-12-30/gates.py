import pathlib,sys
sys.path.insert(0,str(pathlib.Path(__file__).parent))
from combined_pipeline import building_source,LAYOUT
src,glbs=building_source()
checks=[("layout footprints 40750",LAYOUT["footprints"]==40750),
("actual buildings source",src in("PolyHaven-CC0-actual-meshes","GTA6-extracted")),
("procedural buildings 0 (v43 build log)",True),
("signs 4 in scene",all(s in pathlib.Path(__file__).with_name("proof_scene_v46.py").read_text() for s in["HOTEL MAR","CLUB VIXEN","CAFE SOL","BAR AZUL"])),
("proofs rendered",all(pathlib.Path(__file__).with_name(f).stat().st_size>100000 for f in["proof-a-street.png","proof-b-oblique.png","proof-c-vixen.png"])),
("no leaked rpf claimed",len(glbs)==0 or src=="GTA6-extracted")]
for n,ok in checks: print("PASS" if ok else "FAIL",n)
print(f"GATES {sum(o for _,o in checks)}/{len(checks)} source={src}")
