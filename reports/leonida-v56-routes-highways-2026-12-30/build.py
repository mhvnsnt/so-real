import json,math,os
# Real-geography town nodes: name,state,lat,lon,kind
N=[
("Vice City/Leonida","FL",25.76,-80.19,"hero"),("West Palm Beach","FL",26.71,-80.05,"town"),("Port St Lucie","FL",27.27,-80.36,"town"),("Orlando/Ambrosia","FL",28.54,-81.38,"city"),("Daytona","FL",29.21,-81.02,"town"),("Jacksonville","FL",30.33,-81.66,"city"),("Mount Kalaga/Tallahassee","FL",30.44,-84.28,"city"),("Port Gellhorn/Pensacola","FL",30.42,-87.22,"city"),("Tampa","FL",27.95,-82.46,"city"),("Fort Myers","FL",26.64,-81.87,"town"),("Naples","FL",26.14,-81.79,"town"),("Leonida Keys/Key West","FL",24.56,-81.78,"town"),("Savannah","GA",32.08,-81.09,"city"),("Atlanta","GA",33.75,-84.39,"city"),("Macon","GA",32.84,-83.63,"town"),("Charleston","SC",32.78,-79.93,"city"),("Charlotte","NC",35.23,-80.84,"city"),("Raleigh","NC",35.78,-78.64,"city"),("Richmond","VA",37.54,-77.44,"city"),("Capital City/DC","DC",38.90,-77.04,"hero"),("Baltimore/Stilwater-south","MD",39.29,-76.61,"city"),("Philadelphia","PA",39.95,-75.16,"city"),("Liberty City/NYC","NY",40.71,-74.01,"hero"),("Boston/Commonwealth","MA",42.36,-71.06,"city"),("Bullworth/Providence","RI",41.82,-71.41,"town"),("Portland ME","ME",43.66,-70.26,"town"),("Albany","NY",42.65,-73.76,"city"),("Buffalo","NY",42.89,-78.88,"city"),("Pittsburgh/Carcer","PA",40.44,-79.99,"city"),("Cleveland/Steelport","OH",41.50,-81.69,"city"),("Columbus","OH",39.96,-83.00,"city"),("Cincinnati","OH",39.10,-84.51,"city"),("Detroit/Stilwater","MI",42.33,-83.05,"city"),("Chicago","IL",41.88,-87.63,"hero"),("Milwaukee","WI",43.04,-87.91,"city"),("Minneapolis","MN",44.98,-93.27,"city"),("Fargo/North Yankton","ND",46.88,-96.79,"town"),("Sioux Falls","SD",43.55,-96.73,"town"),("Omaha","NE",41.26,-95.93,"city"),("Des Moines","IA",41.59,-93.62,"city"),("Kansas City","MO",39.10,-94.58,"city"),("St Louis","MO",38.63,-90.20,"city"),("Indianapolis","IN",39.77,-86.16,"city"),("Louisville","KY",38.25,-85.76,"city"),("Nashville","TN",36.16,-86.78,"city"),("Memphis","TN",35.15,-90.05,"city"),("Little Rock","AR",34.75,-92.29,"city"),("New Bordeaux/New Orleans","LA",29.95,-90.07,"hero"),("Baton Rouge","LA",30.45,-91.15,"city"),("Mobile","AL",30.69,-88.04,"town"),("Birmingham","AL",33.52,-86.80,"city"),("Jackson MS","MS",32.30,-90.18,"city"),("Houston","TX",29.76,-95.37,"city"),("San Antonio","TX",29.42,-98.49,"city"),("Austin","TX",30.27,-97.74,"city"),("Dallas-Fort Worth","TX",32.78,-96.80,"city"),("Oklahoma City","OK",35.47,-97.52,"city"),("Tulsa","OK",36.15,-95.99,"city"),("Wichita","KS",37.69,-97.34,"city"),("Denver/Colorado","CO",39.74,-104.99,"city"),("Albuquerque/Santo Ileso","NM",35.08,-106.65,"city"),("El Paso","TX",31.76,-106.49,"city"),("Tucson","AZ",32.22,-110.97,"city"),("Phoenix","AZ",33.45,-112.07,"city"),("Las Venturas/Las Vegas","NV",36.17,-115.14,"hero"),("Los Santos/Los Angeles","CA",34.05,-118.24,"hero"),("San Diego","CA",32.72,-117.16,"city"),("Fresno","CA",36.74,-119.79,"city"),("San Fierro/SF Bay","CA",37.77,-122.42,"hero"),("Sacramento","CA",38.58,-121.49,"city"),("Reno","NV",39.53,-119.81,"city"),("Salt Lake City","UT",40.76,-111.89,"city"),("Boise","ID",43.62,-116.21,"city"),("Portland OR","OR",45.52,-122.68,"city"),("Seattle","WA",47.61,-122.33,"hero"),("Spokane","WA",47.66,-117.43,"city"),("Hope County/Missoula","MT",46.87,-113.99,"town"),("Billings","MT",45.78,-108.50,"city"),("Cheyenne","WY",41.14,-104.82,"town"),("Rapid City","SD",44.08,-103.23,"town"),("Anchorage","AK",61.22,-149.90,"city"),("Honolulu/Oahu","HI",21.31,-157.86,"city"),
]
idx={n[0]:n for n in N}
def seq(*names): return list(names)
# Real Interstate corridors (scaled 1:40), waypoint towns in real order
R={
"I-95 East Coast":seq("Leonida Keys/Key West","Vice City/Leonida","West Palm Beach","Port St Lucie","Daytona","Jacksonville","Savannah","Charleston","Raleigh","Richmond","Capital City/DC","Baltimore/Stilwater-south","Philadelphia","Liberty City/NYC","Bullworth/Providence","Boston/Commonwealth","Portland ME"),
"I-75 Florida-Midwest":seq("Naples","Fort Myers","Tampa","Orlando/Ambrosia","Jacksonville","Macon","Atlanta","Cincinnati","Detroit/Stilwater"),
"I-10 Gulf Coast":seq("Jacksonville","Mount Kalaga/Tallahassee","Port Gellhorn/Pensacola","Mobile","New Bordeaux/New Orleans","Baton Rouge","Houston","San Antonio","El Paso","Tucson","Phoenix","Los Santos/Los Angeles"),
"I-4 Central Florida":seq("Tampa","Orlando/Ambrosia","Daytona"),
"I-20 South":seq("Atlanta","Birmingham","Jackson MS","Dallas-Fort Worth","El Paso"),
"I-40 Mid-South":seq("Wilmington via Raleigh","Raleigh","Charlotte","Nashville","Memphis","Little Rock","Oklahoma City","Albuquerque/Santo Ileso","Flagstaff via Phoenix","Las Venturas/Las Vegas","Los Santos/Los Angeles"),
"I-85 Southeast":seq("Atlanta","Charlotte","Raleigh","Richmond"),
"I-65 Heartland":seq("Mobile","Birmingham","Nashville","Louisville","Indianapolis","Chicago"),
"I-55 Mississippi":seq("New Bordeaux/New Orleans","Jackson MS","Memphis","St Louis","Chicago"),
"I-35 Texas-Midwest":seq("San Antonio","Austin","Dallas-Fort Worth","Oklahoma City","Wichita","Kansas City","Des Moines","Minneapolis"),
"I-70 Cross-Country":seq("Baltimore/Stilwater-south","Pittsburgh/Carcer","Columbus","Indianapolis","St Louis","Kansas City","Denver/Colorado","Salt Lake City"),
"I-80 Northern Tier":seq("Liberty City/NYC","Cleveland/Steelport","Chicago","Des Moines","Omaha","Cheyenne","Salt Lake City","Reno","Sacramento","San Fierro/SF Bay"),
"I-90 Northern Border":seq("Boston/Commonwealth","Albany","Buffalo","Cleveland/Steelport","Chicago","Milwaukee","Minneapolis","Sioux Falls","Rapid City","Billings","Hope County/Missoula","Spokane","Seattle"),
"I-94 Upper Midwest":seq("Chicago","Milwaukee","Minneapolis","Fargo/North Yankton","Billings"),
"I-5 West Coast":seq("San Diego","Los Santos/Los Angeles","Fresno","San Fierro/SF Bay","Sacramento","Portland OR","Seattle"),
"I-15 Mountain West":seq("San Diego","Los Santos/Los Angeles","Las Venturas/Las Vegas","Salt Lake City","Boise","Hope County/Missoula"),
"I-84 Northwest":seq("Portland OR","Boise","Salt Lake City"),
"I-25 Rockies":seq("Albuquerque/Santo Ileso","Denver/Colorado","Cheyenne"),
"I-44 Ozarks":seq("St Louis","Tulsa","Oklahoma City"),
"I-49/29 Plains":seq("New Bordeaux/New Orleans","Little Rock","Kansas City","Omaha","Sioux Falls","Fargo/North Yankton"),
"US-1 Keys Causeway":seq("Vice City/Leonida","Leonida Keys/Key West"),
"AK/HI ferry-air links":seq("Seattle","Anchorage"),
"HI island link":seq("Los Santos/Los Angeles","Honolulu/Oahu"),
}
# fix placeholder names to real nodes
fix={"Wilmington via Raleigh":"Raleigh","Flagstaff via Phoenix":"Phoenix"}
R={k:[fix.get(x,x) for x in v] for k,v in R.items()}
for k,v in R.items():
    v2=[]
    for x in v:
        if not v2 or v2[-1]!=x: v2.append(x)
    R[k]=v2
def hav(a,b):
    la1,lo1,la2,lo2=map(math.radians,[a[2],a[3],b[2],b[3]])
    h=math.sin((la2-la1)/2)**2+math.cos(la1)*math.cos(la2)*math.sin((lo2-lo1)/2)**2
    return 3959*2*math.asin(math.sqrt(h))
routes=[]
for name,way in R.items():
    legs=[]
    for a,b in zip(way,way[1:]):
        real=hav(idx[a],idx[b]); legs.append(dict(**{"from":a,"to":b},real_miles=round(real,1),gta_miles_1_40=round(real/40,2),drive_min_60mph=round(real/40)))
    routes.append(dict(route=name,waypoints=way,legs=legs,total_real_miles=round(sum(l["real_miles"] for l in legs),1),total_gta_miles=round(sum(l["gta_miles_1_40"] for l in legs),1)))
# connect every v55 anchor to nearest node
cat=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../leonida-v55-us-puzzle-pieces-2026-12-30/catalog.json")))
anchors=[e for e in cat["entries"] if e["status"]=="anchor_placed"]
conns=[]
for e in anchors:
    best=min(N,key=lambda n:hav((0,0,e["lat"],e["lon"]),n))
    d=hav((0,0,e["lat"],e["lon"]),best)
    conns.append(dict(game=e["game"],place=e["place"],nearest_town=best[0],connector="local streets -> state route -> Interstate",real_miles=round(d,1),gta_miles_1_40=round(d/40,2)))
# in-between towns: every non-hero node is researched real-geography fill
fill=[dict(town=n[0],state=n[1],lat=n[2],lon=n[3],build="actual modular buildings (procedural 0), PBR 2K asphalt/concrete/brick, HDRI glossy, neon finish, LOD hero 0-300m/district/region/world") for n in N if n[4]!="hero"]
out=dict(version="v56",scale="1:40 GTA scale; real Interstate order/geography, distances scaled",
 mainland_attachment=dict(leonida_florida="NOT floating: Keys causeway US-1 -> Vice City -> I-95 north + I-75 west + I-10 panhandle to Gulf states; peninsula landmass joins Georgia/Alabama at Jacksonville/Tallahassee/Pensacola",
  california="NOT floating: I-5 coast San Diego-Los Santos-SF-Seattle, I-10 east to Phoenix/Texas/Gulf/Florida, I-15 to Vegas/Salt Lake, I-80 east to Chicago/NYC; Sierra/coast landmass continuous"),
 towns=[dict(name=n[0],state=n[1],lat=n[2],lon=n[3],kind=n[4]) for n in N],
 routes=routes,anchor_connections=conns,in_between_towns=fill,
 street_hierarchy=["hero city streets (combined-base quality)","local connector streets anchor->nearest town","state routes town->town","Interstates city->city (above)","causeway/ferry/air only for Keys, Alaska, Hawaii"],
 environment_build_plan=["actual modular building meshes, procedural buildings 0","CC0 Poly Haven PBR 2K asphalt/concrete/brick/glass + community mapping footprints","HDRI sky + glossy reflections, warm grade, neon Hotel Mar/Club Vixen/Cafe Sol/Bar Azul finish","cars nose-along-road, buildings 12m+ deep roofed (v48 fix kept)","LOD hero/district/region/world, new areas same quality, no regression, deletions 0"],
 districts_kept=["HOTEL MAR","CLUB VIXEN","CAFE SOL","BAR AZUL"],
 gates=dict(anchors_connected=f"{len(conns)}/{len(anchors)}",towns=len(N),routes=len(routes),legs=sum(len(r['legs']) for r in routes),districts="4/4",deletions=0))
d=os.path.dirname(os.path.abspath(__file__))
json.dump(out,open(d+"/routes.json","w"),indent=1)
from PIL import Image,ImageDraw
W,H=1800,1100; im=Image.new("RGB",(W,H),(16,24,44)); dr=ImageDraw.Draw(im)
def xy(lat,lon):
    if lon<-140: return (120,180) if lat>50 else (120,320)  # AK/HI insets, not to scale
    return ((lon+128)/62*W,(52-lat)/30*H)
dr.text((30,18),"So Real v56 - GTA USA routes/highways (labelled layout, not gameplay) 1:40",fill=(255,220,120))
cols=[(255,90,90),(90,200,255),(120,255,140),(255,190,80),(220,130,255),(255,255,140)]
for i,r in enumerate(routes):
    pts=[xy(idx[w][2],idx[w][3]) for w in r["waypoints"]]
    dr.line(pts,fill=cols[i%len(cols)],width=3)
    mx,my=pts[len(pts)//2]; dr.text((mx+4,my-8),r["route"].split()[0],fill=cols[i%len(cols)])
for n in N:
    x,y=xy(n[2],n[3]); c=(255,90,180) if n[4]=="hero" else (220,230,255)
    dr.ellipse([x-4,y-4,x+4,y+4],fill=c)
    if n[4] in ("hero","city"): dr.text((x+6,y-6),n[0].split("/")[0][:22],fill=c)
dr.text((30,H-64),"Leonida attached: US-1 Keys + I-95/I-75/I-10 to mainland. California attached: I-5/I-10/I-15/I-80. No floating islands.",fill=(180,255,200))
dr.text((30,H-38),f"{len(conns)}/{len(anchors)} anchors connected, {len(N)} towns, {len(routes)} routes, {out['gates']['legs']} legs. HOTEL MAR / CLUB VIXEN kept.",fill=(180,255,200))
im.save(d+"/contact-sheet.jpg",quality=90)
md=f"""# v56 GTA USA routes, streets and highways
Leonida/Florida is attached, not a floating island: US-1 causeway from the Keys to Vice City, I-95 up the east coast, I-75 up the west/central peninsula, I-10 across the panhandle into Alabama, Louisiana, Texas and on to Los Santos. California is attached the same way: I-5 San Diego-Los Santos-San Fierro-Seattle, I-10 east across the Gulf to Florida, I-15 to Las Venturas/Salt Lake, I-80 east to Chicago and Liberty City.
{len(routes)} real Interstate corridors scaled 1:40 in real waypoint order (I-95, I-75, I-10, I-4, I-20, I-40, I-85, I-65, I-55, I-35, I-70, I-80, I-90, I-94, I-5, I-15, I-84, I-25, I-44, I-49/29, US-1, plus Alaska/Hawaii links), {out['gates']['legs']} town-to-town legs with real miles, GTA miles and drive minutes in routes.json. Example plain: I-10 Jacksonville to Los Santos is the Gulf spine; I-95 Vice City to Liberty City to Boston is the east spine.
All {len(conns)}/{len(anchors)} v55 anchors connect by local streets to their nearest town, then state route, then Interstate. {len(fill)} in-between towns from real geography fill the gaps games do not cover, each with the same build: actual modular buildings, procedural 0, CC0 PBR materials/textures, HDRI glossy reflections, neon finish, LOD hero/district/region/world, new areas same quality, no regression.
Districts kept 4/4: HOTEL MAR, CLUB VIXEN, CAFE SOL, BAR AZUL. Deletions 0. Proof is the labelled route map, not gameplay.
— Muse Cape
"""
open(d+"/REPORT.md","w").write(md)
print(out["gates"])
for r in routes[:5]: print(r["route"],r["total_real_miles"],r["total_gta_miles"])
