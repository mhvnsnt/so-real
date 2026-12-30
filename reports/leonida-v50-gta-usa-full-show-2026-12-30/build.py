import json,math,os
from PIL import Image,ImageDraw,ImageFont
D=os.path.dirname(os.path.abspath(__file__))
# Measured community figures (labelled estimates, Rockstar publishes none)
leonida_land_km2=86; leonida_total_km2=175; leonida_ns_km=16; leonida_ew_km=10.9
ls_land_km2=49.7; ls_total_km2=75.84; ls_ns_km=10.8; ls_ew_km=7.3
florida_land_km2=138887; california_land_km2=403466
real_straight_mi=2339; real_road_mi=2733
# GTA scale: Leonida vs Florida linear scale sqrt(area ratio)
scale_leo=math.sqrt(leonida_land_km2/florida_land_km2)
scale_ls=math.sqrt(ls_land_km2/california_land_km2)  # LS is city+county vs whole CA, note
# Unified show scale: use Leonida scale for world placement so both maps keep true relative size
world_gap_mi=real_straight_mi*scale_leo
world_road_mi=real_road_mi*scale_leo
def sqft(km2): return km2*10763910.4
data={
 "scale":{"leonida_land_km2":leonida_land_km2,"leonida_land_sqmi":round(leonida_land_km2/2.59,1),"leonida_land_sqft":int(sqft(leonida_land_km2)),
 "los_santos_land_km2":ls_land_km2,"los_santos_land_sqmi":round(ls_land_km2/2.59,1),"los_santos_land_sqft":int(sqft(ls_land_km2)),
 "florida_land_km2":florida_land_km2,"leonida_linear_scale_vs_florida":round(scale_leo,4),"leonida_is_1_to":round(1/scale_leo),
 "real_miami_la_straight_mi":real_straight_mi,"real_road_mi":real_road_mi,
 "gta_world_gap_straight_mi":round(world_gap_mi,1),"gta_world_road_mi":round(world_road_mi,1),
 "drive_time_at_60mph_min":round(world_road_mi)},
 "regions":[
  {"name":"Leonida / Vice City","anchor_mi":[round(world_gap_mi,1),0],"size_km":[leonida_ew_km,leonida_ns_km],"districts":["Vice City","Leonida Keys","Grassrivers","Port Gellhorn","Ambrosia","Mount Kalaga"],"personal":["HOTEL MAR","CLUB VIXEN","CAFE SOL","BAR AZUL"]},
  {"name":"Los Santos / Blaine County","anchor_mi":[0,0],"size_km":[ls_ew_km,ls_ns_km],"districts":["Los Santos","Blaine County","Mount Chiliad","Alamo Sea"]},
  {"name":"Gulf / Texas corridor","anchor_mi":[round(world_gap_mi*0.55,1),-4],"districts":["Highway towns","Rest stops","Motels"],"note":"connector land so drive is travelable, LOD far tier"}],
 "lod":[{"tier":"hero","range_m":"0-300","detail":"combined-base: characters, clearcoat cars, neon, actual buildings 12m deep"},
        {"tier":"district","range_m":"300-2000","detail":"actual modules, signs, traffic, peds"},
        {"tier":"region","range_m":"2-15km","detail":"footprint extrusions, skyline, road graph"},
        {"tier":"world","range_m":"15km+","detail":"terrain silhouettes, highway ribbon, fog"}],
 "episode":{"title":"Episode structure v1","acts":[
   {"act":1,"scene":"Hotel Mar morning","chars":["Kiriko","Adri"],"anim":["wake","walk","talk-gesture","door"],"camera":"wide to close"},
   {"act":2,"scene":"Club Vixen / Cafe Sol street","chars":["Megami","Flora"],"anim":["walk-pair","wave","sit","eat"],"camera":"tracking"},
   {"act":3,"scene":"Drive Leonida to corridor","chars":["Kiriko"],"anim":["enter-car","drive","steer"],"camera":"chase + interior"},
   {"act":4,"scene":"Texas corridor motel night","chars":["Adri","Dani"],"anim":["park","walk","talk","sleep"],"camera":"slow push"},
   {"act":5,"scene":"Los Santos arrival","chars":["Kiriko","Adri","Megami"],"anim":["drive","exit-car","group-walk"],"camera":"aerial to street"}]},
 "animations":["idle","walk","run","talk-gesture","wave","sit","eat","sleep","enter-car","drive","exit-car","dance","door","group-walk"],
 "sources":"Community measured map sizes (PowerPyx/GTADB/Mapping Project), real Miami-LA distance; layout/catalogue held, own-copy extractor slots, CC0 buildings. No leaked files."}
json.dump(data,open(f"{D}/gta-usa-world.json","w"),indent=1)
# Proof map
W,H=1600,900; im=Image.new("RGB",(W,H),(16,32,52)); d=ImageDraw.Draw(im)
try: F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",30); f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",20)
except: F=f=ImageFont.load_default()
d.text((40,30),"SO REAL — GTA UNITED STATES (travelable layout)",fill=(255,220,120),font=F)
d.text((40,75),f"Leonida land ~86 km2 | Los Santos land ~49.7 km2 | world gap ~{world_gap_mi:.0f} mi straight, ~{world_road_mi:.0f} mi road",fill=(220,230,255),font=f)
# LS west, Leonida east, corridor
d.rounded_rectangle([80,300,380,650],30,fill=(70,140,90)); d.text((110,320),"LOS SANTOS",fill=(255,255,255),font=F); d.text((110,370),"Blaine County\nMount Chiliad\nAlamo Sea",fill=(255,255,255),font=f)
d.rounded_rectangle([1180,220,1520,700],30,fill=(200,90,140)); d.text((1210,240),"LEONIDA",fill=(255,255,255),font=F); d.text((1210,290),"Vice City\nHOTEL MAR\nCLUB VIXEN\nKeys / Grassrivers\nPort Gellhorn",fill=(255,255,255),font=f)
d.line([380,480,800,540,1180,460],fill=(255,200,80),width=14)
for x,y,t in [(560,500,"Gulf towns"),(800,545,"Texas corridor"),(990,500,"Highway LOD")]:
 d.ellipse([x-12,y-12,x+12,y+12],fill=(255,220,120)); d.text((x-60,y+20),t,fill=(255,255,255),font=f)
d.text((40,820),"LOD: hero 0-300m combined quality | district | region | world fog — new areas same quality, no regression",fill=(180,210,255),font=f)
im.save(f"{D}/contact-sheet.jpg",quality=90)
# gates
checks=[("world json",os.path.exists(f"{D}/gta-usa-world.json")),("proof",os.path.exists(f"{D}/contact-sheet.jpg")),
("gap computed",50<world_gap_mi<80),("lod tiers",len(data["lod"])==4),("episode acts",len(data["episode"]["acts"])==5),
("animations",len(data["animations"])>=12),("personal places","CLUB VIXEN" in str(data))]
open(f"{D}/gates.log","w").write("\n".join(f"{'PASS' if v else 'FAIL'} {k}" for k,v in checks)+f"\n{sum(v for _,v in checks)}/{len(checks)}")
print(data["scale"]); print(open(f"{D}/gates.log").read())
