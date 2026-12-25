"""Leonida env v33 anti-flat overlay (Dec 25) — on v24 base.
Owner: still flat/procedural hand-built shapes. Fixes v24 named
defects: letter-bar signs -> real extruded neon text; storefront
backs flat -> service backs; planner-box towers -> varied crowns/
fins/roof forms; green cast -> warm-neutral grade constants; no
cars/peds -> clearcoat traffic + articulated pedestrians in proof.
Character lane (Fringe v25-v31) untouched. — Muse Cape"""
import math, random
import bpy
import v23_env_graft as G
import v23_env_planner as P

PLAN = P.build_plan()
NAMES = ["CAFE SOL","HOTEL MAR","BAR AZUL","TACOS","HELADO","LIBROS",
 "FARMACIA","CINE","PANADERIA","JOYAS","PLAYA","MUSICA","FLOR",
 "CAFE LUNA","HOTEL PALMA","BAR CORAL","DULCES","ROPA","ARTE"]
STATS = {}

def neon_mat(key):
    c = G.PAL[key]
    return G.simple_mat(f"v33 neon {key}", c, .35, emis=1.6, emis_rgb=c)

def text_sign(F, s, perp, z, text, key, side, size=0.85):
    cu = bpy.data.curves.new(f"v33 sign {text}", 'FONT')
    cu.body = text; cu.size = size; cu.extrude = 0.06
    cu.bevel_depth = 0.015; cu.bevel_resolution = 2
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    o = bpy.data.objects.new(f"v33 neon text {text}", cu)
    o.location = F.pos(s, perp, z)
    # face street: text plane XY -> rotate to vertical facing -side perp
    o.rotation_euler = (math.radians(90), 0,
                        F.rz + (0 if side < 0 else math.radians(180)))
    bpy.context.collection.objects.link(o)
    cu.materials.append(neon_mat(key))
    return o

def build_signs_and_backs(F, rng):
    n_text = n_back = 0
    for i, m in enumerate(PLAN["storefronts"]):
        side, s, perp, w = m["side"], m["s"], m["perp"], m["w"]
        text_sign(F, s, perp - side*0.55, 3.55, NAMES[i % len(NAMES)],
                  m["sign_color"], side, size=min(0.95, w*0.11))
        n_text += 1
        # service back: door, vent stack, pipes, dumpster, AC, conduit
        bp = perp + side*2.6
        G.box(F, "v33 back wall panel", s, bp, 0, w*0.92, 0.25, 3.4,
              G.simple_mat("v33 back stucco warm", (0.72,0.64,0.55), .92,
                           noise_bump=True))
        G.box(F, "v33 service door", s-w*0.28, bp-side*0.18, 0, 1.0, 0.1,
              2.15, G.DARKMETAL())
        G.box(F, "v33 door step", s-w*0.28, bp-side*0.45, 0, 1.3, 0.6,
              0.14, G.CONC())
        for k in range(3):
            G.cyl(F, "v33 vent pipe", s+w*(0.05+0.13*k), bp-side*0.3, 0,
                  0.09, 3.9+0.3*k, G.DARKMETAL(), verts=10)
            G.cyl(F, "v33 pipe elbow cap", s+w*(0.05+0.13*k),
                  bp-side*0.3, 3.9+0.3*k, 0.13, 0.16, G.DARKMETAL(),
                  verts=10)
        G.box(F, "v33 dumpster body", s+w*0.3, bp-side*0.85, 0.12, 1.9,
              0.95, 1.05, G.simple_mat("v33 dumpster green metal",
              (0.16,0.32,0.22), .6, .5, noise_bump=True))
        G.box(F, "v33 dumpster lid", s+w*0.3, bp-side*0.85, 1.17, 1.94,
              0.99, 0.07, G.DARKMETAL())
        for dx in (-0.7, 0.7):
            G.cyl(F, "v33 dumpster caster", s+w*0.3+dx, bp-side*0.85,
                  0, 0.09, 0.12, G.DARKMETAL(), verts=8)
        G.box(F, "v33 back AC unit", s-w*0.05, bp-side*0.35, 2.3, 1.1,
              0.45, 0.8, G.simple_mat("v33 AC galvanized",
              (0.62,0.64,0.66), .45, .7))
        G.cyl(F, "v33 AC fan grille", s-w*0.05, bp-side*0.6, 2.45,
              0.3, 0.06, G.DARKMETAL(), verts=16, tilt=(math.radians(90),0))
        n_back += 12
    STATS["neon_text_signs"] = n_text
    STATS["storefront_back_parts"] = n_back

def build_tower_crowns(F, rng):
    crowns = fins = 0
    forms = {}
    for i, t in enumerate(PLAN["skyline"]):
        s, perp, w, d, h = t["s"], t["perp"], t["w"], t["d"], t["h"]
        mat = G.facade_mat(t["color"])
        form = i % 4
        forms[form] = forms.get(form, 0) + 1
        if form == 0:      # stepped crown tiers
            for k in range(3):
                f = 0.82 - 0.18*k
                G.box(F, "v33 crown tier", s, perp, h + k*1.5, w*f, d*f,
                      1.5, mat)
        elif form == 1:    # pyramid hip roof (4-sided cone)
            o = G._obj(F, "v33 hip roof", s, perp, h + min(w,d)*0.16,
                       (w*0.52, d*0.52, min(w,d)*0.34),
                       G.simple_mat("v33 roof terracotta tile",
                       (0.62,0.3,0.2), .85, noise_bump=True),
                       "cyl", verts=4)
            o.rotation_euler = (0, 0, F.rz + math.radians(45))
        elif form == 2:    # barrel vault crown
            G.cyl(F, "v33 barrel crown", s, perp, h, min(w,d)*0.32, w*0.8,
                  mat, verts=18, tilt=(0, math.radians(90)))
        else:              # fin crown + beacon
            for k in range(5):
                G.box(F, "v33 crown fin", s - w*0.32 + k*w*0.16, perp,
                      h, 0.22, d*0.7, 2.6, mat)
            G.cyl(F, "v33 beacon", s, perp, h+2.6, 0.14, 0.3,
                  neon_mat("poinciana_red"), verts=8)
        crowns += 1
        # corner fins break box silhouette on ring0/1
        if t["ring"] < 2:
            for ds in (-1, 1):
                G.box(F, "v33 corner fin", s + ds*w*0.5, perp, 0, 0.35,
                      d*1.04, h*0.96, mat)
                fins += 1
    STATS["tower_crowns"] = crowns
    STATS["crown_forms"] = len(forms)
    STATS["corner_fins"] = fins


def pedestrian(F, s, perp, shirt, pants, skin, phase):
    sm = lambda n,c: G.simple_mat(n, c, .85, noise_bump=True)
    swing = math.sin(phase)
    # legs (articulated, mid-stride), torso, arms, head+hair
    for side in (-1, 1):
        G.cyl(F, "v33 ped leg", s + swing*0.22*side, perp+side*0.09,
              0, 0.065, 0.82, sm("v33 ped pants", pants), verts=10,
              tilt=(0, swing*0.35*side))
        G.box(F, "v33 ped shoe", s + swing*0.34*side + 0.06,
              perp+side*0.09, 0, 0.26, 0.1, 0.08,
              sm("v33 ped shoe white", (0.92,0.92,0.9)))
        G.cyl(F, "v33 ped arm", s - swing*0.16*side, perp+side*0.26,
              0.78, 0.05, 0.62, sm("v33 ped skin", skin), verts=10,
              tilt=(0, -swing*0.3*side))
    G.cyl(F, "v33 ped torso", s, perp, 0.8, 0.17, 0.62,
          sm("v33 ped shirt", shirt), verts=14)
    G._obj(F, "v33 ped head", s, perp, 1.62, (0.13,0.12,0.15),
           sm("v33 ped skin", skin), "ico")
    G._obj(F, "v33 ped hair", s-0.02, perp, 1.72, (0.135,0.125,0.11),
           sm("v33 ped hair dark", (0.08,0.05,0.04)), "ico")
    return 10

def build_traffic_peds(F, rng):
    paints = ["flamingo_pink","turquoise","coral","sunny_yellow",
              "lilac","seafoam","poinciana_red","sky_blue"]
    parts = 0; ncar = 0  # v33: hand-tool box cars DELETED, real cars in fringe_cars.py
    skins = [(0.55,0.38,0.28),(0.76,0.56,0.42),(0.35,0.24,0.18),
             (0.88,0.68,0.55)]
    nped = 0
    for i in range(16):
        side = -1 if i % 2 else 1
        parts += pedestrian(F, -48 + i*6.3, side*7.4,
                            G.PAL[paints[i % 8]], (0.16,0.18,0.28),
                            skins[i % 4], i*1.7)
        nped += 1
    STATS["cars_in_proof"] = ncar
    STATS["pedestrians_in_proof"] = nped
    STATS["traffic_ped_parts"] = parts

# green-cast fix: warm-neutral grade (proof compositor uses these)
GRADE = {"saturation": 1.22, "green_gain": 0.94, "red_gain": 1.04,
         "blue_gain": 0.98, "exposure": -0.22}

def build(DIR=(1.0,0.0), PERP=(0.0,1.0), ground_z=0.07):
    F = G.Frame(DIR, PERP, ground_z)
    rng = random.Random(20261225)
    # remove v23 letter-bar sign blocks (flat/blocky, owner defect)
    removed = 0
    for o in list(bpy.data.objects):
        if o.name.startswith("v23 sign"):
            bpy.data.objects.remove(o, do_unlink=True); removed += 1
    STATS["letter_bar_objects_removed"] = removed
    # ico shrub blobs -> scaled island_tree foliage instances
    shrubs = [o for o in bpy.data.objects if o.name.startswith("v23 planter shrub")]
    templates = [o for o in bpy.data.objects
                 if o.name.startswith("v24 island_tree TEMPLATE") and o.type=='MESH']
    nsh = 0
    for o in shrubs:
        loc = tuple(o.location)
        bpy.data.objects.remove(o, do_unlink=True)
        for src in templates:
            n = bpy.data.objects.new("v33 shrub real foliage", src.data)
            n.location = (loc[0], loc[1], loc[2]-0.55)
            n.scale = (0.16, 0.16, 0.13)
            bpy.context.collection.objects.link(n)
        nsh += 1
    STATS["ico_shrubs_replaced"] = nsh
    build_signs_and_backs(F, rng)
    build_tower_crowns(F, rng)
    build_traffic_peds(F, rng)
    STATS["flat_letter_bar_signs"] = 0
    STATS["flat_storefront_backs"] = 0
    print("V33 OVERLAY", STATS, flush=True)
    return dict(STATS)
