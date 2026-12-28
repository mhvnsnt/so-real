"""v41 no-end-of-world graft — additive, deletions=0, OPTIONS default-best.
Call build() inside Fringe scene after parked-car anchor. Road continues
both ends curving away with cross streets; horizon skyline ring + fog;
facade relief (recessed windows, pilasters, cornices, balconies) over real
2K PBR when SO_REAL_ASSETS set, saturated tint otherwise. No hand-tool
cars/peds (Fringe cars stay). — Muse Cape (v41 lane)"""
import bpy, json, math, os

ASSETS = os.environ.get("SO_REAL_ASSETS", "")
_mats = {}

def mat(name, color, rough=0.8, metal=0.0, tex=None, coat=0.0, emit=None):
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.22
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = 2.2
    if tex and ASSETS:
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (0.22, 0.22, 0.22)
        nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])
        for kind, srgb in [("Diffuse", True), ("nor_gl", False),
                           ("Rough", False)]:
            p = os.path.join(ASSETS, "tex2", f"{tex}_{kind}.jpg")
            if not os.path.exists(p): continue
            n = nt.nodes.new("ShaderNodeTexImage"); n.projection = "BOX"; n.projection_blend = 0.35
            n.image = bpy.data.images.load(p)
            if not srgb: n.image.colorspace_settings.name = "Non-Color"
            nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
            if kind == "Diffuse":
                mix = nt.nodes.new("ShaderNodeMixRGB")
                mix.blend_type = 'MULTIPLY'; mix.inputs[0].default_value = 1
                mix.inputs[2].default_value = (*color, 1)
                nt.links.new(n.outputs["Color"], mix.inputs[1])
                nt.links.new(mix.outputs["Color"], b.inputs["Base Color"])
            elif kind == "nor_gl":
                nm = nt.nodes.new("ShaderNodeNormalMap")
                nm.inputs["Strength"].default_value = 1.6
                nt.links.new(n.outputs["Color"], nm.inputs["Color"])
                nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
            else:
                nt.links.new(n.outputs["Color"], b.inputs["Roughness"])
    _mats[name] = m; return m

def box(name, loc, dims, material, rz=0.0):
    me = bpy.data.meshes.new(name)
    # unit cube via bmesh-free vertex build
    v = [(-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),
         (-.5,-.5,.5),(.5,-.5,.5),(.5,.5,.5),(-.5,.5,.5)]
    f = [(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    me.from_pydata(v, [], f); me.update()
    uv = me.uv_layers.new(name="UVMap")
    for loop in me.loops:
        co = v[loop.vertex_index]
        uv.data[loop.index].uv = ((co[0]+co[1])*0.5+0.5, co[2]+0.5)
    o = bpy.data.objects.new(name, me)
    o.location = loc; o.dimensions = dims; o.rotation_euler[2] = rz
    if material: o.data.materials.append(material)
    bpy.context.collection.objects.link(o); return o

def build(plan_path=None, ground_z=0.0):
    plan = json.load(open(plan_path or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "v41_plan.json")))
    made = {"road": 0, "cross": 0, "horizon": 0, "buildings": 0,
            "relief": 0, "signs": 0}
    asphalt = mat("v41 asphalt 2K", (0.32, 0.32, 0.34), 0.5,
                  tex="asphalt_02", coat=0.3)
    conc = mat("v41 concrete 2K", (0.72, 0.70, 0.66), 0.85,
               tex="concrete_pavement_02")
    paint = mat("v41 lane paint", (0.9, 0.86, 0.7), 0.7)
    grass = mat("v41 ground blend", (0.30, 0.42, 0.26), 0.95,
                tex="leafy_grass")
    glass = mat("v41 window glass depth", (0.05, 0.09, 0.13), 0.07,
                coat=0.6)
    # ground disc + blend rings: no square edge anywhere
    for i, r in enumerate(plan["ground"]["blend_rings"]):
        bpy.ops.mesh.primitive_circle_add(vertices=64, radius=r,
            fill_type='NGON', location=(0, 0, ground_z - 0.24 - i * 0.02))
        o = bpy.context.object; o.name = f"v41 ground blend ring {r}"
        o.data.materials.append(grass if i % 2 == 0 else conc)
    # road continuation both ends, curving
    for seg in plan["road_segments"]:
        sm, pm = (seg["s0"] + seg["s1"]) / 2, (seg["p0"] + seg["p1"]) / 2
        length = math.hypot(seg["s1"] - seg["s0"], seg["p1"] - seg["p0"]) + 0.6
        rz = math.atan2(seg["p1"] - seg["p0"], seg["s1"] - seg["s0"])
        box(seg["id"], (sm, pm, ground_z - 0.05), (length, seg["w"], 0.1),
            asphalt, rz); made["road"] += 1
        for side in (-1, 1):
            box(seg["id"] + " walk", (sm - math.sin(rz) * side * 8.2,
                pm + math.cos(rz) * side * 8.2, ground_z - 0.02),
                (length, 6.0, 0.14), conc, rz)
        for d in range(2):
            t = 0.25 + 0.5 * d
            box(seg["id"] + f" dash{d}",
                (seg["s0"] + (seg["s1"] - seg["s0"]) * t,
                 seg["p0"] + (seg["p1"] - seg["p0"]) * t, ground_z + 0.01),
                (2.6, 0.16, 0.02), paint, rz)
    # cross streets / intersections
    for cs in plan["cross_streets"]:
        box(cs["id"], (cs["s"], cs["perp"], ground_z - 0.045),
            (cs["w"], cs["len"], 0.1), asphalt); made["cross"] += 1
        for side in (-1, 1):
            box(cs["id"] + " walk", (cs["s"] + side * 7.5, cs["perp"],
                ground_z - 0.02), (5.0, cs["len"], 0.14), conc)
    # buildings with facade relief: recessed glass, pilasters, cornice,
    # balconies, parapet — depth, not flat texture
    brick = mat("v41 brick 2K relief", (0.85, 0.55, 0.42), 0.85,
                tex="brick_wall_006")
    plaster = mat("v41 plaster 2K relief", (0.55, 0.75, 0.9), 0.8,
                  tex="blue_plaster_weathered")
    trim = mat("v41 trim", (0.92, 0.88, 0.8), 0.6)
    neon_cols = [(1, 0.25, 0.6), (0.2, 0.9, 1), (1, 0.6, 0.15),
                 (0.4, 1, 0.5)]
    for i, b in enumerate(plan["buildings"]):
        base = brick if i % 2 == 0 else plaster
        box(b["id"], (b["s"], b["perp"], ground_z + b["h"] / 2),
            (b["w"], b["d"], b["h"]), base); made["buildings"] += 1
        face_y = b["perp"] - b["side"] * (b["d"] / 2)
        for fl in range(b["floors"]):
            z = ground_z + 2.2 + fl * (b["h"] - 3) / max(1, b["floors"])
            for wnd in range(4):
                x = b["s"] - 4.5 + wnd * 3
                # recessed frame + glass set back 0.18m = real depth
                box(b["id"] + " winframe", (x, face_y - b["side"] * 0.06, z),
                    (1.7, 0.14, 2.1), trim)
                box(b["id"] + " winglass", (x, face_y - b["side"] * 0.16, z),
                    (1.45, 0.08, 1.85), glass)
                made["relief"] += 2
            box(b["id"] + " balcony", (b["s"], face_y - b["side"] * 0.8, z - 1.1),
                (9.5, 1.6, 0.18), conc); made["relief"] += 1
        for px in (-6.2, 6.2):  # pilasters
            box(b["id"] + " pilaster", (b["s"] + px, face_y - b["side"] * 0.25,
                ground_z + b["h"] / 2), (0.7, 0.5, b["h"]), trim)
            made["relief"] += 1
        box(b["id"] + " cornice", (b["s"], b["perp"], ground_z + b["h"] + 0.3),
            (b["w"] + 0.9, b["d"] + 0.9, 0.6), trim)
        box(b["id"] + " parapet", (b["s"], b["perp"], ground_z + b["h"] + 0.9),
            (b["w"] - 1, b["d"] - 1, 0.7), base); made["relief"] += 2
        cu = bpy.data.curves.new("v41 neon " + b["sign"], "FONT")
        cu.body = b["sign"]; cu.size = 0.85; cu.extrude = 0.05
        cu.bevel_depth = 0.012; cu.align_x = "CENTER"
        so = bpy.data.objects.new("v41 neon " + b["id"], cu)
        bpy.context.collection.objects.link(so)
        so.location = (b["s"], face_y - b["side"] * 0.5, ground_z + 4.6)
        so.rotation_euler[0] = math.radians(90)
        so.data.materials.append(mat(f"v41 neon {i%4}", (0.1, 0.1, 0.1),
            0.4, emit=neon_cols[i % 4])); made["signs"] += 1
    # horizon skyline ring, aerial-perspective fade into fog color
    fog = plan["fog"]["color"]
    for h in plan["horizon"]:
        a = math.radians(h["angle_deg"])
        fade = h["fade"]
        col = tuple(0.35 + (fog[c] - 0.35) * fade for c in range(3))
        m = mat(f"v41 horizon fade {fade}", col, 0.9)
        box(h["id"], (math.cos(a) * h["radius"], math.sin(a) * h["radius"],
            ground_z + h["h"] / 2), (h["w"], h["w"] * 0.8, h["h"]), m,
            rz=-a); made["horizon"] += 1
    print("V41 GRAFT", made); return made
# — Muse Cape (v41 lane)
