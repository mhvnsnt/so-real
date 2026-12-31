#!/usr/bin/env python3
"""So Real v67 data lane — Muse Fringe.
Own parser only: reads cloned GTA VI mod data as plain text/JSON.
NEVER executes, imports, builds or runs any cloned code.
"""
import csv, json, pathlib, re
from collections import Counter

HOME = pathlib.Path.home()
B = HOME / "workspace/so-real-v66-gta6-pull/repos"
OUT = HOME / "workspace/so-real-v67"
OUT.mkdir(parents=True, exist_ok=True)

# HEADs obtained with `git -C <repo> rev-parse HEAD` at lane start (2026-12-30).
HEADS = {
 "open-all-interiors": ("f7cbb499376c43448f258f52e26b170f3a1dfcc2","https://github.com/AvixWinner/open-all-interiors.git"),
 "vi-interiors": ("172e2ae126670cec74400e5b0dcbadc0d6a357fd","https://github.com/PhialsBasement/vi-interiors.git"),
 "vice-living": ("3fe8df9a239a5c89b050db9094d85ba95bd2def7","https://github.com/pictoe/vice-living.git"),
 "leonida-outfitters": ("597b7e9f407794fe20122b2c9b797ff09f474658","https://github.com/SirReborn/leonida-outfitters.git"),
 "ExtendedShops": ("c3a253f70e0d388b6f21698c9b090878addb07b0","https://github.com/iMex6K/ExtendedShops.git"),
 "leonida-fashion": ("fe4c0b1cd36c16f3d8aac4459badba6a5d477778","https://github.com/morechaoskev/leonida-fashion.git"),
 "leonida-studio": ("732a041f98e1206088c31483776e6a4447db06bd","https://github.com/xuzxultue/leonida-studio.git"),
}
LICENSES = {
 "open-all-interiors": "GPL-3.0-or-later (LICENSE.txt; README 'Licence'). Lists sourced from rage.tools vi-data build xboxsx-930.",
 "vi-interiors": "GPL-3.0-or-later (LICENSE; README line 69). Release packs hold changed game models; repo itself does not.",
 "vice-living": "NO top-level licence for Vice Living's own work found in clone (plain failure). Nested: Kerosene MIT (kerosene/LICENSE, vice-living/LICENSE-Kerosene), VISE MIT, phone-kit MIT-or-Apache-2.0, ViceHook SDK MIT. Own homes/furniture/businesses code stated as Vice Living's own with no grant found -> counts/categories only here, no copied catalog.",
 "leonida-outfitters": "Source-available, NOT open source: Copyright (c) 2026 SirReborn, all rights reserved; may not reuse code or data without written permission (LICENSE + TERMS.md). Counts/claims only here.",
 "ExtendedShops": "PolyForm Strict 1.0.0, source-available not open source (LICENSE + docs/TERMS.md); generated headers forbid copying/porting to another project. Counts/categories only here.",
 "leonida-fashion": "GPL-3.0-or-later (LICENSE; README License section). Embedded Kerosene catalog data MIT (header in src/designs.txt); Appearance Menu parts GPL-3.0-or-later.",
 "leonida-studio": "NO top-level licence for Leonida Studio's own work found in clone (plain failure). Nested: wardrobe_index.json item list/categories Kerosene MIT, VISE MIT, openRAGE GPL-3.0, bcunpack GPL-3.0, three.js MIT.",
}
def txt(p): return p.read_text(errors="replace")
def datalines(p):
    return [l for l in txt(p).splitlines() if l.strip() and not l.lstrip().startswith("#")]
def pipe(p):
    return [l.split("|") for l in datalines(p)]

data = {"lane":"So Real v67 interiors/living/clothing data","signed":"Muse Fringe",
        "method":"own python text/JSON parsing only; no cloned code executed/built/run; no render; no scene files touched",
        "sources":{},"failures":[],"mapping":{}}
for name,(head,url) in HEADS.items():
    data["sources"][name]={"head":head,"origin":url,"license":LICENSES[name],
                           "clone_path":str(B/name)}

# ---- open-all-interiors (GPL) ----
row_re = re.compile(r'\{"((?:[^"\\]|\\.)*)",(-?[\d.]+),(-?[\d.]+),(-?[\d.]+),(-?[\d.]+),(-?[\d.]+)\}')
interiors=[]
for fn,group in [("open_access_interiors.luau","unique_named"),
                 ("open_access_interiors2.luau","unique_unnamed+instanced+placement"),
                 ("open_access_interiors3.luau","repeated_building_copies")]:
    rows=[{"name":m.group(1),"x":float(m.group(2)),"y":float(m.group(3)),"z":float(m.group(4)),
           "bx":float(m.group(5)),"by":float(m.group(6)),"group":group,"file":fn}
          for m in row_re.finditer(txt(B/"open-all-interiors/scripts/lib"/fn))]
    interiors += rows
places=[{"hash":m.group(1),"name":m.group(2)} for m in
        re.finditer(r'\{(0x[0-9A-Fa-f]+),"((?:[^"\\]|\\.)*)"\}',
                    txt(B/"open-all-interiors/scripts/lib/open_access_places.luau"))]
kw = {"food_drink":r"restaurant|cafe|coffee|bar\b|grill|diner|pizza|burger|taco|sushi|bakery|club|liquor",
      "retail_shop":r"store|shop|mart|mall|boutique|outfitter|thrift|pawn|jewel|pharmacy|gas station|247",
      "lodging_home":r"motel|hotel|house|apartment|condo|trailer|safehouse|mansion|inn\b",
      "services":r"barber|salon|tattoo|nail|gym|clinic|hospital|bank|office|garage|auto"}
kw_counts={k:sum(1 for p in places if re.search(v,p["name"],re.I)) for k,v in kw.items()}
data["open_all_interiors"]={
 "interior_spots_total":len(interiors),
 "by_group":dict(Counter(i["group"] for i in interiors)),
 "unique_interior_names":len({i["name"] for i in interiors}),
 "places_with_interiors":len(places),
 "unique_place_names":len({p["name"] for p in places}),
 "readme_claim_story_flag_cleared":733,
 "left_alone_on_purpose":["Leonida State Prison","Dept. Of Corrections","Jason's House","Watson Bay Safehouse"],
 "place_name_keyword_counts_overlap_allowed":kw_counts,
 "interiors":interiors,"places":places}

# ---- vi-interiors (GPL) ----
vi=[]
for p in sorted((B/"vi-interiors/interiors").glob("*.json")):
    d=json.loads(txt(p)); items=d.get("items",[])
    vi.append({"file":p.name,"name":d.get("name"),"author":d.get("author"),
      "description":d.get("description"),"origin":d.get("origin"),"outside":d.get("outside"),
      "heading":d.get("heading"),"tested":d.get("tested"),
      "rooms":len(d.get("rooms",[])),"openings":len(d.get("openings",[])),
      "doorways":len(d.get("doorways",[])),"items":len(items),
      "unique_item_models":len({i.get("model") for i in items}),
      "item_models":sorted({i.get("model") for i in items if i.get("model")})})
layouts={p.name:len(json.loads(txt(p))) for p in sorted((B/"vi-interiors/layouts").glob("*.json"))}
data["vi_interiors"]={"interiors":vi,"interior_count":len(vi),
  "total_rooms":sum(v["rooms"] for v in vi),"total_openings":sum(v["openings"] for v in vi),
  "total_items":sum(v["items"] for v in vi),
  "unique_item_models_all":len({m for v in vi for m in v["item_models"]}),
  "test_layouts":layouts,
  "note":"8 authored add-on interiors only in clone; the 176-home catalogue Vice Living references is the separate vi-interiors-win mod, not this repo."}

# ---- vice-living (no top licence -> aggregates) ----
VL=B/"vice-living/vice-living/data"
def agg_pipe(fn, idxs):
    rows=pipe(VL/fn); out={"rows":len(rows)}
    for label,i in idxs.items():
        out[label]=dict(Counter(r[i] for r in rows if len(r)>i).most_common())
    return out,rows
street,street_rows=agg_pipe("clothes-street.txt",{"by_kind":0,"by_who":3})
salon,salon_rows=agg_pipe("salon.txt",{"by_category":0,"by_who":3})
looks,look_rows=agg_pipe("looks.txt",{"by_who":1,"by_kind":3})
looks["pieces_per_look_min"]=min(len(r[4].split(",")) for r in look_rows)
looks["pieces_per_look_max"]=max(len(r[4].split(",")) for r in look_rows)
vihomes,vih_rows=agg_pipe("vi-homes.txt",{"by_kind":1,"by_region":4,"by_district":3})
prices=[int(r[14]) for r in vih_rows if len(r)>15 and r[14].isdigit()]
vihomes["price_min"]=min(prices); vihomes["price_max"]=max(prices)
motels,mot_rows=agg_pipe("motels.txt",{"by_district":3,"by_region":4})
motels["night_price_min"]=min(int(r[14]) for r in mot_rows); motels["night_price_max"]=max(int(r[14]) for r in mot_rows)
hide,hide_rows=agg_pipe("hideouts.txt",{"by_kind":5,"by_crew":4})
stores,store_rows=agg_pipe("stores.txt",{"by_stock_type":5})
stores["store_names"]=sorted({r[0] for r in store_rows})
stores["kinds_listed_union"]=sorted({k for r in store_rows if len(r)>6 for k in r[6].split(";") if k})
int_rows=pipe(VL/"interiors.txt")
int_agg={"rows":len(int_rows),"by_row_type":dict(Counter(r[0] for r in int_rows)),
  "layouts":sorted({r[1] for r in int_rows if len(r)>1 and r[0] in ("look","part","sets")}),
  "looks":sum(1 for r in int_rows if r[0]=="look"),
  "parts":sum(1 for r in int_rows if r[0]=="part"),
  "part_groups":dict(Counter(r[2] for r in int_rows if r[0]=="part" and len(r)>2))}
acts=pipe(VL/"acts.txt")
designs_ready=sorted(p.stem for p in (VL/"designs-ready").glob("*.txt"))
# Kerosene wardrobe catalog embedded (MIT part)
wc=txt(B/"vice-living/kerosene/src/wardrobe_catalog.inc")
cats=re.findall(r'\{"([^"]+)",\s*([01]),\s*"[^"]*",\s*"[^"]*"\}',wc.split("kItems")[0])
data["vice_living"]={
 "readme_claims_not_in_clone_as_data":{"homes":125,"motel_rooms":8,"garages":140,"businesses":613,
   "vehicles":361,"furniture":4681,"clothes":"7900+","pets":56,"build_pieces_empty_lots":454,
   "furniture_departments":22,"whole_home_looks":95,"whole_home_look_homes":120,"vi_interiors_win_extra_homes":176},
 "parsed_from_clone":{
  "vi_homes":vihomes,"motels":motels,"hideouts_businesses":hide,"clothes_stores":stores,
  "interior_looks_parts":int_agg,"street_clothes":street,"salon_tattoos":salon,"outfit_looks":looks,
  "home_acts":{"rows":len(acts),"kinds":sorted({r[0].strip() for r in acts}),
               "dictionaries":len({r[2] for r in acts if len(r)>2})},
  "lamps_models":len(datalines(VL/"lamps.txt")),
  "own_picture_frames":len(pipe(VL/"own-pictures.txt")),
  "built_in_beds_seats":len(pipe(VL/"built-in.txt")),
  "mess_set_layouts":len(pipe(VL/"mess-sets.txt")),
  "ready_made_designs":designs_ready,
  "shared_homes_list_json_entries":len(json.loads(txt(B/"vice-living/shared-homes/list.json"))),
  "kerosene_wardrobe_catalog_mit":{"categories":len(cats),
     "clothing_categories":sum(1 for _,g in cats if g=="0"),
     "cosmetic_categories":sum(1 for _,g in cats if g=="1"),
     "category_names":[c for c,_ in cats],
     "header_claim_items":6311}},
 "missing_from_clone":["homes.txt (125 homes)","furniture.txt (4,681 pieces)","locations/business list (613)",
   "garages.txt (140)","living.txt","objects.txt"],
 "missing_note":"Those catalogs are read at runtime from the release data folder; they are not in this clone. README numbers above are claims, not parsed counts."}
data["failures"].append("vice-living: homes/furniture/business/garage catalogs absent from clone (release-only data); only README claims + parsed vi-homes/motels/hideouts/stores/interiors/clothes/salon/looks/acts are exact.")
data["failures"].append("vice-living + leonida-studio: no top-level licence found for the mod's own work.")

# ---- leonida-outfitters (restricted -> claims + parsed stubs) ----
readme=txt(B/"leonida-outfitters/README.md")
data["leonida_outfitters"]={
 "readme_claims":{"npc_clothing_pieces":"24000+","full_outfits":3100,"salon_looks":"2800+",
   "tattoos":"1500+","world_outfit_places":530,
   "versions":["Wardrobe Studio (pause-menu free store + furnished studio room)",
               "Immersive (game stores, per-branch stock, own Ocean Beach store)",
               "Immersive + Pause Menu"]},
 "parsed_from_clone":{"salon_slot_kinds":["brows","lashes","body hair","armpit hair","leg hair","lips",
   "eyeliner","eyeshadow","blush","brow color","contacts","freckles"],
   "wearkinds_table_rows":0,"salonslots_item_rows":0,"tattoooverlap_rows":0},
 "missing_note":"SOURCE.md: setup/recipe piece lists/names/prices/outfits and real salonslots/wearkinds/eyerows/tattoooverlap tables are zip-only, empty stubs in repo. No catalog parseable from clone."}
data["failures"].append("leonida-outfitters: real clothing/outfit/salon/tattoo catalogs are zip-only per SOURCE.md; clone has empty stubs, so only README claims are reported.")

# ---- ExtendedShops (PolyForm Strict -> aggregates) ----
ES=B/"ExtendedShops"
def csv_agg(rel, cols):
    with open(ES/rel, newline="", errors="replace") as f:
        rows=list(csv.DictReader(f))
    out={"rows":len(rows)}
    for c in cols: out[f"by_{c}"]=dict(Counter(r[c] for r in rows).most_common())
    return out
shop_items=csv_agg("docs/styles/shop_items.csv",["kind"])
npc_styles=csv_agg("docs/styles/npc_styles.csv",["kind","shop"])
gen={}
for fn in ["garment_groups.hpp","npc_garments.hpp","garment_racks.hpp","appearance_items.hpp"]:
    t=txt(ES/"src/generated"/fn)
    gen[fn]={"declared_array_sizes":{m.group(1):int(m.group(2)) for m in
             re.finditer(r'\b(k\w+)\[(\d+)\]\s*=',t)},
             "declared_counts":{m.group(1):int(m.group(2)) for m in
             re.finditer(r'\b(k\w*Count)\s*=\s*(\d+)',t)}}
store_names=[l.split("\t")[-1] for l in datalines(ES/"tools/store_names.tsv")]
data["extended_shops"]={
 "readme_claims":{"npc_styles":"6400+","npc_clothing_pieces":"27800+","play_as_characters":"200+"},
 "shop_types_from_notes":["Barber (Jason)","Barber, hair and make-up (Lucia)","Tattoo studio (Lucia)",
   "Tattoo studio (Jason)","Nail salon","Clothing stores"],
 "parsed_aggregates":{"shop_items_csv":shop_items,"npc_styles_csv":npc_styles,
   "generated_headers":gen,
   "store_style_rows":len(datalines(ES/"docs/styles/store_styles.txt")),
   "item_type_names":len(datalines(ES/"tools/item_names/type_names.tsv")),
   "store_area_name_translations":len(store_names)},
 "note":"Aggregates only: PolyForm Strict + header notice forbid copying/porting its tables into another project."}

# ---- leonida-fashion (GPL) ----
des=datalines(B/"leonida-fashion/src/designs.txt")
pages=[l for l in des if l.startswith("@")]; designs=[l for l in des if not l.startswith("@")]
variants=sum(max(0,len(l.split("|"))-2) for l in designs)
brands=re.findall(r'\(\s*"([^"]+)",\s*"([^"]*)"\s*\)',
                  txt(B/"leonida-fashion/src/brands.rs").split("BRANDS")[1].split("];")[0])
models=datalines(B/"leonida-fashion/src/models.txt")
def packed(fn, hexlen):
    total=0; entries=0
    for l in datalines(B/"leonida-fashion/src"/fn):
        if "|" in l:
            entries+=1; total+=len(l.split("|",1)[1].strip())//hexlen
    return {"entries":entries,"packed_hashes":total}
data["leonida_fashion"]={
 "readme_claims":{"brands":90,"people_to_turn_into":2432,"animals":261},
 "wardrobe_pages":sorted({p[1:].split("|")[1] for p in pages if "|" in p[1:]}),
 "wardrobe_page_rows":len(pages),
 "wardrobe_places":sorted({p[1:].split("|")[0] for p in pages}),
 "wardrobe_page_count":len({p[1:].split("|")[1] for p in pages if "|" in p[1:]}),
 "designs":len(designs),"design_colour_variants":variants,
 "design_body_letters":dict(Counter(l.split("|")[0][0] for l in designs)),
 "brands_in_brands_rs":len(brands),"brand_names":[b for b,_ in brands],
 "models_txt_lines":len(models),
 "cuts":packed("cuts.txt",16),"made_by_brand_pieces":packed("made_by.txt",8),
 "features":["saved outfits","look persists","browse by brand","anyone's look","body-shape sliders",
             "tattoos of anyone","layered chains/tops","search by type/colour"]}

# ---- leonida-studio (wardrobe index MIT) ----
idx=json.loads(txt(B/"leonida-studio/app/data/wardrobe_index.json"))
cat_counts=Counter(); who_counts=Counter()
for item in idx["items"]:
    cat_counts[idx["categories"][item[1]][0]]+=1; who_counts[item[2]]+=1
data["leonida_studio"]={
 "wardrobe_index_source":idx["source"],
 "categories":len(idx["categories"]),
 "clothing_categories":sum(1 for _,g in idx["categories"] if g==0),
 "cosmetic_categories":sum(1 for _,g in idx["categories"] if g==1),
 "category_names":[c for c,_ in idx["categories"]],
 "items":len(idx["items"]),"items_by_category":dict(cat_counts.most_common()),
 "items_by_who_code":dict(who_counts),
 "who_code_note":"third field per item is a wearer code in the index (values as-is; names are read from the player's own game per source note)",
 "texture_slots":["DiffuseTex","SpecularTex","BumpTex"],
 "note":"Design-your-own-clothes studio: catalogue builder + wardrobe texture replacement; item names not in repo."}

# ---- mapping to So Real ----
data["mapping"]={
 "district_storefronts":[
  "open-all-interiors places list (737) is the storefront/address spine: name+hash per enterable place; keyword buckets size food/retail/lodging/services frontage for the district block.",
  "vice-living stores.txt pattern: counter trigger radius + stock kinds per branch (Alpha Sports x2, This/That x2, Aline's Thrift, Slinger) -> So Real shopfronts get per-branch kind lists, not one global shop.",
  "ExtendedShops/outfitters shop-type split (barber/tattoo/nails/clothing, per-lead trees) -> separate So Real storefront types with own menus; immersive per-branch stock + one flagship store (Ocean Beach pattern).",
  "vi-interiors 8 authored interiors = enterable-interior template (rooms/openings/doorways/items JSON) for making district buildings enterable with real doors, no loading screen."],
 "wardrobe_slots":[
  "Canonical slot taxonomy = 43 categories (31 clothing + 12 cosmetic) shared by Kerosene catalog (vice-living), leonida-studio index and vice-living street/salon kinds; use as So Real wardrobe slots verbatim as category names.",
  "leonida-fashion pages/designs/variants + brands -> wardrobe UI: page per slot, design rows, colour variants, brand filter, saved outfits, layers (chain over tee under jacket).",
  "outfitters salon slot kinds (brows/lashes/body hair/lips/eyeliner/eyeshadow/blush/contacts/freckles) -> cosmetic sub-slots that must not overwrite makeup/hair slots.",
  "ExtendedShops garment kinds/racks/looks (Casual/Sport/Swim/Going Out/Work/Street/Story) -> rack organisation + look tabs in clothing storefronts; counts only, tables not copied (licence)."],
 "world_actions":{
  "eat":"vice-living acts.txt fridge/stove/coffee kinds with game clip dictionaries + prop models (sandwich/beer) and stand distance; needs system (food) on top.",
  "sleep":"motels (8 parsed, nightly price) + homes/beds (built-in beds, wake-at-home) + tent/motorhome/boat claims; sleep = bed interact + time skip + wake point.",
  "drive":"garages claim 140 + hideout chop shop/car export kinds; garage door park/retrieve pattern for district parking/garage storefronts.",
  "club_dance":"hideout/business kinds + party-at-home (guests dance/drink) + club businesses in the 613 claim; dance floor = business interior with party act set. No explicit club-dance clip table in these 7 clones (plain gap).",
  "shop":"stores.txt counter browse + ExtendedShops rack/kind sorting + outfitters immersive branch stock/prices + fashion brand pages; buy -> wardrobe slot equip + saved outfit.",
  "live":"interior looks/parts (entity-set furnishings per layout), ready-made designs (9), lamps (582 models), own pictures, mess/tidy sets -> furnished-home states for So Real apartments."}}

# ---- validation ----
checks=[]
def chk(name,cond):
    checks.append({"check":name,"pass":bool(cond)}); assert cond, name
chk("open interiors >0", data["open_all_interiors"]["interior_spots_total"]>0)
chk("open places ==737", data["open_all_interiors"]["places_with_interiors"]==737)
chk("vi interiors ==8", data["vi_interiors"]["interior_count"]==8)
chk("vice vi-homes >0", data["vice_living"]["parsed_from_clone"]["vi_homes"]["rows"]>0)
chk("vice motels ==8", data["vice_living"]["parsed_from_clone"]["motels"]["rows"]==8)
chk("vice street clothes >0", street["rows"]>0)
chk("extended shop_items >0", shop_items["rows"]>0)
chk("fashion designs >0", data["leonida_fashion"]["designs"]>0)
chk("studio items >0", data["leonida_studio"]["items"]>0)
chk("studio categories ==43", data["leonida_studio"]["categories"]==43)
data["validation"]=checks

(OUT/"interiors_living_clothing.json").write_text(json.dumps(data,indent=1,ensure_ascii=False))
# reload proof
reloaded=json.loads((OUT/"interiors_living_clothing.json").read_text())
assert reloaded["open_all_interiors"]["interior_spots_total"]==len(interiors)
print("OK json reload; checks",len(checks))
print(json.dumps({
 "open_spots":len(interiors),"open_places":len(places),
 "vi":len(vi),"vi_items":data["vi_interiors"]["total_items"],
 "vice_vihomes":vihomes["rows"],"motels":motels["rows"],"hideouts":hide["rows"],
 "street":street["rows"],"salon":salon["rows"],"looks":looks["rows"],
 "int_looks":int_agg["looks"],"int_parts":int_agg["parts"],"lamps":len(datalines(VL/"lamps.txt")),
 "acts":len(acts),"ext_shop_items":shop_items["rows"],"ext_npc_styles":npc_styles["rows"],
 "fashion_pages":len(pages),"fashion_designs":len(designs),"fashion_variants":variants,
 "fashion_brands":len(brands),"studio_items":len(idx["items"])},indent=1))
