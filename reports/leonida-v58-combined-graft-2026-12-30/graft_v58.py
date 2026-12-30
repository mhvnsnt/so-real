"""So Real v58 combined graft, no halfway — Muse Fringe.
v48 buildings (actual Poly Haven facade modules, 12m deep solid core/roof,
procedural 0) + v47 ground (PBR sidewalks/curbs/crosswalks/lamps) +
v41 road (continuation both ends curving, cross streets, horizon ring,
ground blend rings) + v47 perpendicular blade neon, grafted INTO the
combined v35/v37 hero scene (HDRI sky/reflections, clearcoat cars, trio).
All standalone-proof coords (s=along street, perp=across) transformed into
hero street frame DIR/PERP. Additive only, deletions 0.
Sources: Cape v41 79341b5c, v47 c8130d35, v48 de52ac96, v49 68c8c3c."""
import bpy, json, math, os, random
from mathutils import Vector, Matrix
random.seed(58)
_mats = {}

def build(DIR, PERP, W, ground_z=2.51):
    BASE_ANG = math.atan2(DIR[1], DIR[0])
    def XY(s, p): return (DIR[0]*s + PERP[0]*p, DIR[1]*s + PERP[1]*p)
    made = {"buildings":0,"modules":0,"road":0,"cross":0,"horizon":0,
            "ground":0,"neon":0,"lamps":0}
    def mat(name, color, rough=0.85, emit=None, coat=0.0):
        if name in _mats: return _mats[name]
        m = bpy.data.materials.new(name); m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*color, 1)
        b.inputs["Roughness"].default_value = rough
        if coat:
            b.inputs["Coat Weight"].default_value = coat
            b.inputs["Coat Roughness"].default_value = 0.22
        if emit:
            b.inputs["Emission Color"].default_value = (*emit, 1)
            b.inputs["Emission Strength"].default_value = 4.0
        _mats[name] = m; return m
    def pbr(name, texdir, base, repeat, rough_scale=1.0, coat=0.0, tint=1.0):
        # v47 PBR ground: real Poly Haven diffuse/rough/normal, UV repeat
        if name in _mats: return _mats[name]
        m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
        b = nt.nodes["Principled BSDF"]
        tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (repeat, repeat, repeat)
        nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
        def img(suffix, cs="sRGB"):
            p = os.path.join(texdir, f"{base}_{suffix}.jpg")
            if not os.path.exists(p): return None
            t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(p)
            t.image.colorspace_settings.name = cs
            nt.links.new(mp.outputs["Vector"], t.inputs["Vector"]); return t
        d = img("Diffuse")
        if d:
            if tint != 1.0:
                mix = nt.nodes.new("ShaderNodeMixRGB"); mix.blend_type = "MULTIPLY"
                mix.inputs[0].default_value = 1; mix.inputs[2].default_value = (tint,)*3+(1,)
                nt.links.new(d.outputs["Color"], mix.inputs[1])
                nt.links.new(mix.outputs["Color"], b.inputs["Base Color"])
            else:
                nt.links.new(d.outputs["Color"], b.inputs["Base Color"])
        r = img("Rough", "Non-Color")
        if r: nt.links.new(r.outputs["Color"], b.inputs["Roughness"])
        n = img("nor_gl", "Non-Color")
        if n:
            nm = nt.nodes.new("ShaderNodeNormalMap")
            nt.links.new(n.outputs["Color"], nm.inputs["Color"])
            nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
        if coat:
            b.inputs["Coat Weight"].default_value = coat
            b.inputs["Coat Roughness"].default_value = 0.22
        _mats[name] = m; return m
    def box(name, s, p, z, dims, material, rz=0.0):
        bpy.ops.mesh.primitive_cube_add(location=(*XY(s, p), z))
        o = bpy.context.object; o.name = name; o.dimensions = dims
        o.rotation_euler = (0, 0, BASE_ANG + rz)
        if material: o.data.materials.append(material)
        return o

    TEX = os.path.join(W, "assets"); TEX2 = os.path.join(W, "tex2")
    asphalt = pbr("v58 asphalt PBR wet", TEX, "asphalt", 24, coat=0.4, tint=0.55)
    concrete = pbr("v58 concrete PBR", TEX, "concrete", 18)
    grass = pbr("v58 grass PBR", TEX, "grass", 30, tint=0.7)
    paint_y = mat("v58 paint yellow", (0.9, 0.75, 0.25), 0.7)
    paint_w = mat("v58 paint white", (0.92, 0.92, 0.9), 0.7)
    curb_m = mat("v58 curb", (0.55, 0.55, 0.52), 0.9)
    gz = ground_z

    # ---- v41 road continuation both ends curving + cross streets ----
    plan = json.load(open(os.path.join(W, "v41_plan.json")))
    for seg in plan["road_segments"]:
        if abs(seg["s0"]) < 80 and abs(seg["s1"]) < 80: continue
        sm, pm = (seg["s0"]+seg["s1"])/2, (seg["p0"]+seg["p1"])/2
        length = math.hypot(seg["s1"]-seg["s0"], seg["p1"]-seg["p0"]) + 0.6
        rz = math.atan2(seg["p1"]-seg["p0"], seg["s1"]-seg["s0"])
        box(seg["id"], sm, pm, gz-0.06, (length, seg["w"], 0.12), asphalt, rz)
        for side in (-1, 1):
            box(seg["id"]+" walk", sm-math.sin(rz)*side*8.2, pm+math.cos(rz)*side*8.2,
                gz-0.03, (length, 6.0, 0.14), concrete, rz)
            box(seg["id"]+" curb", sm-math.sin(rz)*side*5.45, pm+math.cos(rz)*side*5.45,
                gz+0.02, (length, 0.35, 0.16), curb_m, rz)
        for d in range(2):
            t = 0.25 + 0.5*d
            box(seg["id"]+f" dash{d}", seg["s0"]+(seg["s1"]-seg["s0"])*t,
                seg["p0"]+(seg["p1"]-seg["p0"])*t, gz+0.01, (2.6, 0.16, 0.02), paint_y, rz)
        made["road"] += 1
    # hero-to-continuation link strips (s 24..85 both ends, below drawn hero road top)
    for sgn in (-1, 1):
        box(f"v58 road link {sgn}", sgn*55, 0, gz-0.07, (64, 11.0, 0.12), asphalt)
        made["road"] += 1
    for cs in plan["cross_streets"]:
        box(cs["id"], cs["s"], cs["perp"], gz-0.055, (cs["w"], cs["len"], 0.11), asphalt)
        for side in (-1, 1):
            box(cs["id"]+" walk", cs["s"]+side*7.5, cs["perp"], gz-0.03,
                (5.0, cs["len"], 0.14), concrete)
        made["cross"] += 1
    # v41 ground blend rings + horizon skyline ring (aerial fade)
    for i, r in enumerate(plan["ground"]["blend_rings"]):
        bpy.ops.mesh.primitive_circle_add(vertices=64, radius=r, fill_type="NGON",
                                          location=(0, 0, gz-0.30-i*0.02))
        o = bpy.context.object; o.name = f"v41 ground blend ring {r}"
        o.data.materials.append(grass if i % 2 == 0 else concrete); made["ground"] += 1
    fog = plan["fog"]["color"]
    for h in plan["horizon"]:
        a = math.radians(h["angle_deg"]); fade = h["fade"]
        col = tuple(0.20 + (fog[c]-0.20)*fade*0.65 for c in range(3))
        bpy.ops.mesh.primitive_cube_add(location=(math.cos(a)*h["radius"],
                                        math.sin(a)*h["radius"], gz+h["h"]/2))
        o = bpy.context.object; o.name = h["id"]
        o.dimensions = (h["w"], h["w"]*0.8, h["h"]); o.rotation_euler = (0, 0, -a)
        o.data.materials.append(mat(f"v41 horizon fade {fade}", col, 0.9))
        made["horizon"] += 1

    # ---- v47 ground detail on hero street: curbs, crosswalks, lamps ----
    for side in (-1, 1):
        for sgn in (-1, 1):  # beyond hero facade spans, no overlap trio walkway
            box("v47 sidewalk", sgn*46, side*7.6, gz+0.02, (52, 4.2, 0.18), concrete)
            box("v47 curb", sgn*46, side*5.65, gz+0.05, (52, 0.36, 0.28), curb_m)
            made["ground"] += 2
    for cx in (38, -38):
        for i in range(-4, 5):
            box("v47 crosswalk", cx-7.5, i*1.1, gz+0.015, (3.2, 0.8, 0.03), paint_w)
            box("v47 crosswalk", cx+7.5, i*1.1, gz+0.015, (3.2, 0.8, 0.03), paint_w)
        made["ground"] += 18
    pole = mat("v47 lamp pole", (0.15, 0.16, 0.18), 0.4)
    lamp_m = mat("v47 lamp head", (1, .9, .6), 0.3, emit=(1, .85, .5))
    for s in range(-90, 91, 15):
        if abs(s) < 20: continue
        for side in (-1, 1):
            x, y = XY(s, side*6.4)
            bpy.ops.mesh.primitive_cylinder_add(radius=.07, depth=5.5, location=(x, y, gz+2.75))
            bpy.context.object.data.materials.append(pole)
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.22, location=(x, y, gz+5.6))
            bpy.context.object.data.materials.append(lamp_m); made["lamps"] += 1

    # ---- v48 buildings: actual facade modules, 12m deep solid core ----
    kit_path = os.path.join(W, "assets/modular_urban_apartments_facade/"
                               "modular_urban_apartments_facade_2k.gltf")
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=kit_path)
    kit = {}
    for o in bpy.data.objects:
        if o not in before:
            o.hide_render = True; o.hide_viewport = True
            if o.type == "MESH": kit[o.name.split(".")[0]] = o
    WALLS = ["wall_window_centered_large_01","wall_window_centered_large_02",
             "wall_window_centered_large_03","wall_window_centered_double_01",
             "wall_window_centered_double_02","wall_window_centered_small_01",
             "wall_window_offset_small_01","wall_window_offset_small_03"]
    DOORS = ["wall_door_centered_large_01","wall_door_centered_small_01",
             "wall_door_offset_small_01"]
    def place(name, s, p, z, rz):
        src = kit.get(name)
        if not src: return 0
        o = src.copy(); o.data = src.data
        o.hide_render = False; o.hide_viewport = False
        o.location = (*XY(s, p), z); o.rotation_euler = (0, 0, BASE_ANG + rz)
        bpy.context.collection.objects.link(o)
        o["actual_mesh"] = True; o["source"] = "polyhaven_cc0"
        return 1
    def building(cs, cp, bays, floors, face_rz):
        # local: bays along street (3m), depth 12m grown away from street
        count = 0; w = bays*3.0; d = (bays+1)*3.0
        # face_rz 0 = front faces -perp (building at +perp side grows +perp)
        grow = 1 if cp > 0 else -1
        cc_p = cp + grow*(d/2 - 1.5)
        def xf(lx, ly):  # lx along street, ly depth from centre toward street=-grow
            return (cs + lx, cc_p + ly)
        for f in range(floors):
            z = gz + f*3.0 + 1.5; spots = []
            for b in range(bays):
                lx = -w/2 + 1.5 + b*3
                spots += [(lx, -grow*d/2, 0 if grow > 0 else math.pi, True),
                          (lx,  grow*d/2, math.pi if grow > 0 else 0, False)]
            for b in range(bays+1):
                ly = -d/2 + 1.5 + b*3
                spots += [(-w/2, ly, math.pi/2, False), (w/2, ly, -math.pi/2, False)]
            for (px, py, rz, isfront) in spots:
                name = random.choice(DOORS) if (f == 0 and isfront and abs(px) < 1.6) \
                    else random.choice(WALLS)
                ss, pp = xf(px, py)
                count += place(name, ss, pp, z, rz)
                count += place(name.replace("wall_", "", 1), ss, pp, z, rz)
        H = floors*3.0
        for b in range(bays):
            lx = -w/2 + 1.5 + b*3
            for ly, rz in [(-grow*d/2, 0 if grow > 0 else math.pi),
                           (grow*d/2, math.pi if grow > 0 else 0)]:
                ss, pp = xf(lx, ly)
                count += place("crown_standard_standard_01", ss, pp, gz+H+0.35, rz)
        core = mat("v48 building core", (0.42, 0.30, 0.24), 0.95)
        roof = mat("v48 roof slab", (0.16, 0.16, 0.18), 0.95)
        base = mat("v48 base slab", (0.35, 0.34, 0.32), 0.95)
        box("v48 building_core", cs, cc_p, gz+H/2, (w-.25, d-.25, H), core)
        box("v48 roof_slab", cs, cc_p, gz+H+.62, (w+.5, d+.5, .32), roof)
        box("v48 base_slab", cs, cc_p, gz+.12, (w+.6, d+.6, .24), base)
        return count
    # 20 buildings: continuation blocks both ends + second row, clear of hero spans
    specs = []
    for s in (-64, -52, -40, -28, 28, 40, 52, 64):
        specs.append((s, -13.5, 3, 3 + (abs(s)//12) % 3, 0))
        specs.append((s + 6, 13.5, 3, 3 + (abs(s)//13) % 3, math.pi))
    specs += [(-34, -30, 3, 4, 0), (34, -30, 3, 3, 0),
              (-34, 30, 3, 3, math.pi), (34, 30, 3, 5, math.pi)]
    for cs, cp, b, f, rz in specs:
        made["modules"] += building(cs, cp, b, f, rz); made["buildings"] += 1

    # ---- v47 perpendicular blade neon, double-sided + bracket + backing ----
    def blade(text, s, p, z, color):
        for flip in (0, math.pi):
            cu = bpy.data.curves.new("v47 blade " + text, "FONT")
            cu.body = text; cu.size = 0.68; cu.extrude = 0.07
            cu.align_x = "CENTER"; cu.align_y = "CENTER"
            o = bpy.data.objects.new("v47 blade " + text, cu)
            bpy.context.collection.objects.link(o)
            x, y = XY(s, p)
            # face along street (+-DIR), readable walking/driving both ways
            m = Matrix.Identity(4)
            sgn = 1 if flip == 0 else -1
            m.col[0][:3] = (sgn*PERP[0], sgn*PERP[1], 0)
            m.col[1][:3] = (0, 0, 1)
            m.col[2][:3] = (-sgn*DIR[0], -sgn*DIR[1], 0)
            m.col[3][:3] = (x - DIR[0]*0.16*sgn, y - DIR[1]*0.16*sgn, gz + z)
            o.matrix_world = m
            cu.materials.append(mat("v47 neon " + text, color, 0.35, emit=color))
        box("v47 blade bracket", s, p + (1.2 if p < 0 else -1.2), gz+z+0.9,
            (0.12, 2.8, 0.12), mat("v47 bracket", (0.1, 0.1, 0.12), 0.4))
        box("v47 blade back", s, p, gz+z, (0.16, len(text)*0.88, 1.9),
            mat("v47 blade back " + text, (0.05, 0.05, 0.09), 0.5))
        made["neon"] += 1
    blade("HOTEL MAR", -14, -9.2, 7.5, (1, .2, .6))
    blade("CLUB VIXEN", 14, 9.2, 10.0, (.2, .9, 1))
    blade("CAFE SOL", -24, -9.2, 5.5, (1, .6, .1))
    blade("BAR AZUL", 24, 9.2, 6.5, (.25, .45, 1))
    print("V58 GRAFT", made, "procedural_buildings=0 deletions=0", flush=True)
    assert made["buildings"] >= 20 and made["modules"] > 1000, made
    assert made["road"] >= 20 and made["horizon"] >= 80 and made["neon"] == 4, made
    return made
# — Muse Fringe
