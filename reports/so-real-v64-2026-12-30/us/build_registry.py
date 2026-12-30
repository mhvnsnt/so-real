#!/usr/bin/env python3
"""So Real v64 connected GTA US registry builder - Muse Fringe.
City list/layout concept only for Project Eagle originals; no assets downloaded.
Anchors are real-world city centres the fictional city is based on / named for.
Project Eagle original anchors are name-inferred proxies, labelled as such.
"""
import json, math, pathlib
SCALE=225
ORIGIN_LAT, ORIGIN_LON = 39.0, -98.0
CELL_M=512.0
# id,name,anchor,lat,lon,games,era,source,kind,notes
C=[
 ("liberty_city","Liberty City","New York City, NY",40.7128,-74.0060,["GTA III","GTA LCS","GTA IV","GTA EFLC","GTA Chinatown Wars"],"1998/2001/2008-09","canon","major","III/LCS island version and IV HD version same anchor; Liberty City Preservation Project (IV->V/FiveM) noted, no assets pulled here"),
 ("alderney","Alderney","Newark / northern New Jersey",40.7357,-74.1724,["GTA IV","GTA EFLC"],"2008-09","canon","major","State/city across river from Liberty City"),
 ("vice_city","Vice City","Miami, FL",25.7617,-80.1918,["GTA Vice City","GTA VCS","GTA VI"],"1984/1986/2026","canon","major","Leonida capital in VI era"),
 ("vice_beach","Vice Beach","Miami Beach, FL",25.7907,-80.1300,["GTA VI"],"2026","canon_leonida","district","Leonida"),
 ("leonida_keys","Leonida Keys","Key Largo / Florida Keys, FL",25.0865,-80.4473,["GTA VI"],"2026","canon_leonida","region","Leonida"),
 ("grassrivers","Grassrivers","Everglades, FL",25.8517,-80.8910,["GTA VI"],"2026","canon_leonida","region","Leonida wetlands"),
 ("port_gellhorn","Port Gellhorn","Panama City, FL",30.1766,-85.8055,["GTA VI"],"2026","canon_leonida","town","Leonida panhandle coast"),
 ("ambrosia","Ambrosia","Clewiston / Lake Okeechobee sugar country, FL",26.7537,-80.9331,["GTA VI"],"2026","canon_leonida","town","Leonida interior"),
 ("mount_kalaga","Mount Kalaga","northern Leonida highlands proxy (Tallahassee uplands, FL)",30.4383,-84.2807,["GTA VI"],"2026","canon_leonida","region","Anchor is proxy; exact real counterpart not confirmed"),
 ("los_santos","Los Santos","Los Angeles, CA",34.0522,-118.2437,["GTA San Andreas","GTA V","GTA Online"],"1992/2013-present","canon","major","SA and HD versions same anchor"),
 ("san_fierro","San Fierro","San Francisco, CA",37.7749,-122.4194,["GTA San Andreas"],"1992","canon","major",""),
 ("las_venturas","Las Venturas","Las Vegas, NV",36.1699,-115.1398,["GTA San Andreas"],"1992","canon","major",""),
 ("paleto_bay","Paleto Bay","Morro Bay / San Simeon coast, CA",35.3658,-120.8499,["GTA V","GTA Online"],"2013-present","canon","town","Blaine County"),
 ("sandy_shores","Sandy Shores","Desert Shores / Salton Sea, CA",33.4150,-116.0380,["GTA V","GTA Online"],"2013-present","canon","town","Blaine County"),
 ("grapeseed","Grapeseed","Central Valley farm towns, CA",35.3733,-119.0187,["GTA V","GTA Online"],"2013-present","canon","town","Anchor Bakersfield proxy"),
 ("chumash","Chumash","Malibu, CA",34.0259,-118.7798,["GTA V","GTA Online"],"2013-present","canon","town",""),
 ("angel_pine","Angel Pine","mountain towns west of Los Angeles proxy, CA",34.4483,-119.2429,["GTA San Andreas"],"1992","canon","town","Whetstone; anchor Ojai proxy"),
 ("dillimore","Dillimore","Redlands / San Bernardino foothills proxy, CA",34.0556,-117.1825,["GTA San Andreas"],"1992","canon","town","Red County"),
 ("palomino_creek","Palomino Creek","Riverside County proxy, CA",33.9533,-117.3962,["GTA San Andreas"],"1992","canon","town","Red County"),
 ("montgomery","Montgomery","Inland Empire proxy, CA",34.0633,-117.6500,["GTA San Andreas"],"1992","canon","town","Red County"),
 ("blueberry","Blueberry","Central Valley proxy, CA",36.7378,-119.7871,["GTA San Andreas"],"1992","canon","town","Flint County; anchor Fresno proxy"),
 ("fort_carson","Fort Carson","Barstow / Mojave proxy, CA",34.8958,-117.0173,["GTA San Andreas"],"1992","canon","town","Bone County"),
 ("el_quebrados","El Quebrados","Mojave desert towns proxy, CA/NV",35.1469,-115.4731,["GTA San Andreas"],"1992","canon","town","Tierra Robada"),
 ("bayside","Bayside","Marin / Sausalito, CA",37.8591,-122.4853,["GTA San Andreas"],"1992","canon","town","Tierra Robada, across bay from San Fierro"),
 ("carcer_city","Carcer City","Detroit, MI (also Cleveland influence)",42.3314,-83.0458,["Manhunt","mentioned GTA III/IV/V","Project Eagle list"],"2003","rockstar_universe","major","Not a playable GTA map; anchor is commonly cited basis, labelled approx"),
 ("bullworth","Bullworth","New England proxy (Concord, NH)",43.2081,-71.5376,["Bully","Project Eagle list"],"2006","rockstar_universe","town","Fictional New England town; no canonical real anchor"),
 ("cottonmouth","Cottonmouth","New Orleans, LA (approx)",29.9511,-90.0715,["Manhunt 2","Project Eagle list"],"2007","rockstar_universe","major","Basis approx; also Tampa influence cited"),
 ("anywhere_city","Anywhere City","Chicago, IL (placement proxy only)",41.8781,-87.6298,["GTA 2","Project Eagle list"],"2013 (GTA2 near-future)","rockstar_universe","major","Fictional, no canonical real anchor; proxy only for connected-US layout, do not treat as canon"),
 # Project Eagle originals - concept/list only, NO assets, stolen-work controversy noted in report
 ("capital_city","Capital City","Washington, DC",38.9072,-77.0369,["Project Eagle original"],"concept","project_eagle_original","major","Name-inferred anchor; concept only"),
 ("windy_bay","Windy Bay","Chicago, IL",41.8781,-87.6298,["Project Eagle original"],"concept","project_eagle_original","major","Name-inferred anchor (Windy City); concept only. Shares proxy anchor with Anywhere City - layout must offset in build"),
 ("peachtree","Peachtree","Atlanta, GA",33.7490,-84.3880,["Project Eagle original"],"concept","project_eagle_original","major","Name-inferred anchor; concept only"),
 ("jackalope","Jackalope","Dallas, TX (Texas proxy)",32.7767,-96.7970,["Project Eagle original"],"concept","project_eagle_original","major","Name-inferred Texas anchor, exact city unconfirmed; concept only"),
 ("bison_city","Bison","Denver, CO (plains/Front Range proxy)",39.7392,-104.9903,["Project Eagle original"],"concept","project_eagle_original","major","Name-inferred anchor, exact city unconfirmed; concept only"),
 ("frostwater","Frostwater","Minneapolis, MN",44.9778,-93.2650,["Project Eagle original"],"concept","project_eagle_original","major","Name-inferred northern anchor; concept only"),
 ("san_dario","San Dario","San Antonio, TX",29.4241,-98.4936,["Project Eagle original"],"concept","project_eagle_original","major","Name-inferred anchor; concept only"),
 ("new_dublin","New Dublin","Boston, MA",42.3601,-71.0589,["Project Eagle original"],"concept","project_eagle_original","major","Name-inferred anchor; concept only"),
 ("rose_city","Rose City","Portland, OR",45.5152,-122.6784,["Project Eagle original"],"concept","project_eagle_original","major","Name-inferred anchor (City of Roses); concept only"),
]
def hav(lat1,lon1,lat2,lon2):
    R=6371.0088; p=math.radians
    dlat,dlon=p(lat2-lat1),p(lon2-lon1)
    a=math.sin(dlat/2)**2+math.cos(p(lat1))*math.cos(p(lat2))*math.sin(dlon/2)**2
    return 2*R*math.asin(math.sqrt(a))
def proj(lat,lon):
    x_km=(lon-ORIGIN_LON)*111.320*math.cos(math.radians(ORIGIN_LAT))
    y_km=(lat-ORIGIN_LAT)*110.574
    return x_km*1000/SCALE, y_km*1000/SCALE
cities=[]
for cid,name,anchor,lat,lon,games,era,source,kind,notes in C:
    x,y=proj(lat,lon); cx,cy=math.floor(x/CELL_M),math.floor(y/CELL_M)
    cities.append({"id":cid,"name":name,"real_world_anchor":anchor,"lat":lat,"lon":lon,
      "games":games,"era":era,"source":source,"kind":kind,"notes":notes,
      "playable_1_225":{"x_m":round(x,1),"y_m":round(y,1),"x_km":round(x/1000,3),"y_km":round(y/1000,3)},
      "streaming_cell":{"cell_size_playable_m":CELL_M,"cell_size_real_km":round(CELL_M*SCALE/1000,1),
        "cell":[cx,cy],"cell_id":f"{cx},{cy}",
        "neighbours_3x3":[f"{cx+dx},{cy+dy}" for dx in(-1,0,1) for dy in(-1,0,1)]}})
by={c["id"]:c for c in cities}
ROUTES=[
 ("I-10","Los Santos to Vice City (southern tier)",["los_santos","sandy_shores","san_dario","cottonmouth","port_gellhorn","grassrivers","vice_city"]),
 ("I-95","Vice City to Liberty City (east coast)",["vice_city","peachtree","capital_city","liberty_city","new_dublin"]),
 ("I-80","San Fierro to Liberty City (northern tier)",["san_fierro","bison_city","frostwater","windy_bay","carcer_city","liberty_city"]),
 ("I-5","San Fierro to Los Santos (west coast)",["rose_city","san_fierro","bayside","blueberry","los_santos","sandy_shores"]),
 ("I-15","Los Santos to Las Venturas",["los_santos","fort_carson","las_venturas","bison_city"]),
 ("I-75","Vice City to Carcer City via Peachtree",["vice_city","ambrosia","peachtree","carcer_city"]),
 ("I-90","Windy Bay to New Dublin via Liberty",["frostwater","windy_bay","carcer_city","liberty_city","new_dublin","bullworth"]),
 ("I-35","San Dario to Frostwater via Jackalope",["san_dario","jackalope","frostwater"]),
 ("US-101","Rose City to Los Santos coast",["rose_city","san_fierro","paleto_bay","chumash","los_santos"]),
 ("Leonida-A1A","Leonida Keys to Port Gellhorn",["leonida_keys","vice_beach","vice_city","grassrivers","ambrosia","mount_kalaga","port_gellhorn"]),
 ("SA-loop","San Andreas loop LS-SF-LV",["los_santos","angel_pine","san_fierro","bayside","el_quebrados","las_venturas","fort_carson","los_santos"]),
]
routes=[]
for rid,name,stops in ROUTES:
    segs=[]; total=0
    for a,b in zip(stops,stops[1:]):
        A,B=by[a],by[b]; d=hav(A["lat"],A["lon"],B["lat"],B["lon"]); total+=d
        segs.append({"from":a,"to":b,"real_km":round(d,1),"real_mi":round(d*0.621371,1),
                     "playable_km":round(d/SCALE,3),"playable_mi":round(d*0.621371/SCALE,3)})
    routes.append({"id":rid,"name":name,"stops":stops,"segments":segs,
      "total_real_km":round(total,1),"total_real_mi":round(total*0.621371,1),
      "total_playable_km":round(total/SCALE,3),"total_playable_mi":round(total*0.621371/SCALE,3),
      "playable_drive_min_at_25mps":round(total*1000/SCALE/25/60,1),
      "note":"Straight-line haversine between city anchors, not road mileage; road route will be longer"})
xs=[c["playable_1_225"]["x_m"] for c in cities]; ys=[c["playable_1_225"]["y_m"] for c in cities]
reg={"meta":{"title":"So Real connected GTA United States registry","version":"v64 lane B","author":"Muse Fringe",
  "scale":"1:225","scale_denominator":SCALE,"playable_band_note":"Midpoint of v39 1:200-1:250 playable band",
  "projection":"equirectangular about 39N,-98; x east, y north, playable metres",
  "origin":{"lat":ORIGIN_LAT,"lon":ORIGIN_LON},
  "streaming_cell_playable_m":CELL_M,
  "project_eagle_note":"City list/layout concept only from projecteaglemod.games/world/map as relayed; NO Project Eagle assets downloaded. Stolen-work controversy claims noted - do not pull its assets.",
  "liberty_preservation_note":"Liberty City Preservation Project GTA IV->GTA V/FiveM noted as route for Liberty City; no assets pulled in this lane.",
  "counts":{"cities":len(cities),
    "canon":sum(c["source"].startswith("canon") for c in cities),
    "rockstar_universe":sum(c["source"]=="rockstar_universe" for c in cities),
    "project_eagle_originals":sum(c["source"]=="project_eagle_original" for c in cities),
    "routes":len(routes),
    "unique_streaming_cells":len({c["streaming_cell"]["cell_id"] for c in cities})},
  "playable_extent_m":{"x_min":round(min(xs),1),"x_max":round(max(xs),1),"y_min":round(min(ys),1),"y_max":round(max(ys),1),
    "width_km":round((max(xs)-min(xs))/1000,2),"height_km":round((max(ys)-min(ys))/1000,2)}},
 "cities":cities,"routes":routes}
out=pathlib.Path(__file__).with_name("gta_us_registry.json")
out.write_text(json.dumps(reg,indent=2)+"\n")
print(json.dumps(reg["meta"],indent=2))
for r in routes: print(r["id"],r["total_real_mi"],"real mi ->",r["total_playable_km"],"playable km,",r["playable_drive_min_at_25mps"],"min @25m/s")
# spot checks
for a,b in [("los_santos","vice_city"),("vice_city","liberty_city"),("san_fierro","liberty_city"),("san_fierro","los_santos")]:
    A,B=by[a],by[b]; d=hav(A["lat"],A["lon"],B["lat"],B["lon"])
    print(f"direct {a}->{b}: {d:.1f} km / {d*0.621371:.1f} mi real, {d/SCALE:.2f} km playable")
