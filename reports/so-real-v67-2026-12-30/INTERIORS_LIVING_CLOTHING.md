# So Real v67 — Interiors / Living / Clothing data lane

Signed: **Muse Fringe**. Own Python text/JSON parsing only
(`parse_interiors_living_clothing.py`); no cloned code was executed, built or run.
No render, no scene files touched, nothing landed/pushed.
Machine-readable catalog: `interiors_living_clothing.json` (validated: JSON reloads,
10 count assertions pass, all >0 where data exists).

## Sources, HEADs, licences

| Repo | HEAD (`git -C rev-parse HEAD`) | Licence |
|---|---|---|
| open-all-interiors | `f7cbb499376c43448f258f52e26b170f3a1dfcc2` | GPL-3.0-or-later. Lists from rage.tools vi-data, build xboxsx-930 |
| vi-interiors | `172e2ae126670cec74400e5b0dcbadc0d6a357fd` | GPL-3.0-or-later |
| vice-living | `3fe8df9a239a5c89b050db9094d85ba95bd2def7` | **No top-level licence for its own work found** (plain failure). Nested Kerosene MIT, VISE MIT, phone-kit MIT-or-Apache-2.0 |
| leonida-outfitters | `597b7e9f407794fe20122b2c9b797ff09f474658` | Source-available, all rights reserved, no reuse of code/data without written permission |
| ExtendedShops | `c3a253f70e0d388b6f21698c9b090878addb07b0` | PolyForm Strict 1.0.0, source-available; headers forbid copying/porting tables |
| leonida-fashion | `fe4c0b1cd36c16f3d8aac4459badba6a5d477778` | GPL-3.0-or-later; embedded Kerosene catalog MIT |
| leonida-studio | `732a041f98e1206088c31483776e6a4447db06bd` | **No top-level licence for its own work found** (plain failure). Wardrobe index = Kerosene MIT; VISE MIT; openRAGE/bcunpack GPL-3.0 |

Licence consequence applied here: full parsed lists in the JSON for the GPL/MIT-catalog
repos; counts/categories only for vice-living (own work, no grant), leonida-outfitters
and ExtendedShops (no-reuse terms).

## Exact parsed counts

### Interiors
- **open-all-interiors: 1,745 interior spots** (1,096 unique-named + 261
  unnamed/instanced/placement + 388 repeated-building copies), 961 unique interior
  names, each with x/y/z + room-centre offset in the JSON. **737 places with
  interiors** (735 unique names, hash+name in JSON); README says the story
  "unavailable" flag is cleared on 733, leaving 4 alone on purpose (Leonida State
  Prison, Dept. Of Corrections, Jason's House, Watson Bay Safehouse).
  Place-name keyword buckets (overlap allowed): lodging/home 66, retail/shop 53,
  services 52, food/drink 35.
- **vi-interiors: 8 authored enterable interiors** — Asylum, Bayou house, Church,
  Farmhouse, Hotel (15 rooms, 162 openings, 5,466 items), Motel (14 rooms, 927
  items), Orchard house, Suburb house. Totals: 36 rooms, 258 openings, **7,406
  placed items**; per-interior rooms/openings/items/model lists in JSON.
  2 test layouts (24 + 3 items). This is the enterable-building template
  (rooms/openings/doorways/items JSON, real doors, no loading screen).
- **vice-living interior furnishing: 95 whole-home looks + 91 swappable parts**
  (curtains 17, walls 11, floors 9+9, kitchen 7, carpet 7, worktops 6, …) across
  14 layouts, 88 "as it came" home states, 9 ready-made designs (After Hours,
  Arcade Den, Beach House, Coral Cove, Family House, House with a Garden,
  Neon Nights, Palm House, Starter House), 582 lamp models, 32 own-picture
  frames, 3 built-in beds/seats, 11 mess-set layouts.

### Homes / businesses / living
- **vice-living parsed: 176 VI-Interiors-Windows homes for sale** (150 houses,
  14 trailers, 4 houseboats, 3 stilt houses, 3 cabins, 2 mansions; price
  13,000–795,000), **8 motel rooms** (45–350/night), **35 hideout businesses**
  (7 smuggling, 4 stash houses, 3 each chop shop / drug lab / pill trade / drug
  trade / stolen goods / exotic animals, 2 weed farms, 1 each car export, gun
  running, mushroom farm, laundry), **6 clothing-store branches** (Alpha Sports
  ×2, This/That ×2, Aline's Thrift Store, Slinger) with per-branch stock kinds,
  **36 home-act rows / 18 act kinds** (fridge, fridge+, stove, coffee, sink, tv,
  wardrobe, safe, lamp, benchpress, bike, dumbbell, treadmill, trunk open/shut…)
  with game clip dictionaries and stand distances.
- **README claims NOT parseable from this clone** (release-only data files
  `homes.txt`, `furniture.txt`, business locations, `garages.txt`, `living.txt`,
  `objects.txt` are absent): 125 homes, 140 garages, 613 businesses, 361 vehicles,
  **4,681 furniture pieces in 22 departments**, 454 empty-lot build pieces,
  56 pets, 7,900+ clothes. Plain failure: those catalogs are not in the clone,
  so those numbers are claims, not parsed counts.
- shared-homes/list.json is empty (0 entries).

### Clothing / wardrobe / shops
- **Canonical slot taxonomy: 43 categories** (31 clothing + 12 cosmetic), identical
  in the Kerosene catalog inside vice-living and in leonida-studio's index:
  T-Shirts & Tops, Shirts, Sweatshirts, Hoodies, Jackets & Coats, Vests & Gilets,
  Bras & Bikini Tops, Bodysuits & Swimsuits, Dresses & Jumpsuits, Coveralls &
  Unitards, Pants, Shorts, Skirts, Bikini Bottoms & Leggings, Leggings, Shoes,
  Socks, Hats & Caps, Helmets, Masks, Glasses, Headphones & Earbuds, Necklaces &
  Chains, Watches, Bracelets, Rings, Gloves, Bags, Body Armor, Outfits &
  Uniforms, Other + Hairstyles, Hair Color, Facial Hair, Facial Hair & Brow Color,
  Eyebrows, Makeup, Nails, Tattoos, Piercings & Earrings, Grills, Chest Hair, Other.
- **leonida-studio: 6,311 wardrobe items** in those 43 categories (top:
  T-Shirts & Tops 1,082; Shoes 884; Tattoos 826; Pants 397; Hats & Caps 388;
  Glasses 333; Shorts 297; Shirts 237). Item names are read from the player's own
  game, not in the repo. Texture slots: DiffuseTex / SpecularTex / BumpTex.
- **leonida-fashion: 3,017 designs, 6,430 colour variants**, 261 wardrobe page
  rows (234 unique subpages), 95 brands in `brands.rs` (README claims 90 brand
  pages), bodies w 1,486 / m 1,389 / a 138 / M 4. Saved outfits, persistent look,
  brand browse, anyone's look, body-shape sliders, layered chains/tops.
  README claims 2,432 people + 261 animals to turn into.
- **vice-living clothing parsed: 2,818 street-clothes pieces** (29 kinds; hats
  646, tees 327, glasses 290, pants 281, shoes 257…), **1,337 salon/tattoo items**
  (tattoos 788, hairstyles 208, hair colour 158, nails 103…), **101 whole outfit
  looks** (51 M / 50 F; Laid Back 21, Beach 16, Streetwear 15, Smart 14, Sporty
  13, Night Out 12, Work and Outdoors 10; 3–8 pieces each).
- **ExtendedShops aggregates: 1,466 shop style items** (tattoos 826, hairstyles
  232, nails 111, hair colours 79, make-up 69, piercings 51, creative hair 45,
  facial hair 43, grillz 10), **1,629 NPC styles**, generated tables declare
  29,823 NPC garments in 1,793 model groups / 7 looks (Casual, Sport, Swim,
  Going Out, Work, Street, Story), 143 garment kinds, 220 rack shelves, 1,270
  store racks, 160 clothing stock lists, 4,580 appearance items. Shop types:
  Barber (Jason), Barber+make-up (Lucia), Tattoo (Jason/Lucia), Nail salon,
  Clothing stores. README claims 6,400+ NPC styles, 27,800+ NPC clothing pieces,
  200+ play-as characters. Tables not copied (licence).
- **leonida-outfitters: no catalog parseable from clone** — SOURCE.md says the
  piece lists/names/prices/outfits (`setup/recipe/`) and the real
  salonslots/wearkinds/eyerows/tattoooverlap tables are zip-only; repo stubs are
  empty (0 rows). README claims: 24,000+ NPC clothing pieces, 3,100 full outfits,
  2,800+ salon looks, 1,500+ tattoos, 530 world outfit places; three versions
  (pause-menu studio / immersive in-store / both) and its own Ocean Beach store.
  Parsed salon sub-slot kinds: brows, lashes, body/armpit/leg hair, lips,
  eyeliner, eyeshadow, blush, brow color, contacts, freckles.

## Mapping to So Real

- **District storefronts:** the 737-place list is the address spine (name+hash per
  enterable place) for naming/typing district frontage; vice-living's 6-branch
  pattern gives each storefront a counter trigger + its own stock-kind list
  (not one global shop); ExtendedShops/outfitters split storefront types into
  barber / tattoo / nails / clothing with per-character menus and per-branch
  stock plus one flagship; vi-interiors' 8 JSON interiors are the template for
  making district buildings enterable (rooms, openings, doorways, placed items).
- **Wardrobe slots:** adopt the 43-category taxonomy as So Real wardrobe slots;
  fashion's pages/designs/variants/brands drive the wardrobe UI (page per slot,
  design rows, colour variants, brand filter, saved outfits, layers);
  outfitters' 12 salon sub-slots keep brows/lashes/lips/etc. from overwriting
  makeup/hair; ExtendedShops' 7 looks + rack kinds organise clothing-store racks
  (counts only, licence).
- **World actions:**
  - *Eat:* acts.txt fridge/stove/coffee kinds with clip dictionaries, prop models
    (sandwich/beer) and stand distance; food need on top.
  - *Sleep:* 8 motel rooms with nightly prices + home beds / wake-at-home;
    bed interact + time skip + wake point.
  - *Drive:* 140-garage claim + chop-shop/car-export hideouts; garage-door
    park/retrieve pattern for district parking.
  - *Club dance:* party-at-home guests dance/drink + club businesses inside the
    613 claim. Plain gap: no explicit club-dance clip table in these 7 clones.
  - *Shop:* counter browse (stores.txt) + rack/kind sorting + immersive branch
    stock/prices + brand pages; buy → equip into wardrobe slot → saved outfit.
  - *Live:* 95 interior looks / 91 parts / 9 ready designs / 582 lamps / mess
    sets = furnished-apartment states for So Real homes.

## Failures, plain

1. vice-living homes (125), furniture (4,681), businesses (613), garages (140)
   catalogs are release-only data, absent from the clone — claims only.
2. leonida-outfitters real catalogs are zip-only per its SOURCE.md — claims only.
3. vice-living and leonida-studio have no top-level licence for their own work.
4. No club-dance clip table in any of the 7 clones.
5. ExtendedShops/outfitters tables were not copied into the JSON (no-reuse
   licences); aggregates/categories only.

— Muse Fringe
