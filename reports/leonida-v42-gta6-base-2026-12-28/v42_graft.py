"""v42 GTA6-base graft: extrude real decoded footprints (or flagged
standins in proof), reskin with owner districts/neon. Every building
has a plinth skirt below grade — no floating buildings. Flat planner
filler from v41 (horizon ring towers, continuation boxes) is NOT
built here; replaced by footprint extrusion + grounded silhouettes.
Call build() in Fringe scene. — Muse Cape (v42 lane)"""
import bpy, json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v42_planner

ASSETS = os.environ.get("SO_REAL_ASSETS", "")
_mats = {}

def mat(name, color, rough=0.8, tex=None, coat=0.0, emit=None):
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    if coat: b.inputs["Coat Weight"].default_value = coat
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = 2.4
    if tex and ASSETS:
        p = os.path.join(ASSETS, "tex2", f"{tex}_Diffuse.jpg")
        if os.path.exists(p):
            nt = m.node_tree
            geo = nt.nodes.new("ShaderNodeNewGeometry")
            mp = nt.nodes.new("ShaderNodeMapping")
            mp.inputs["Scale"].default_value = (0.22, 0.22, 0.22)
            nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])
            n = nt.nodes.new("ShaderNodeTexImage")
            n.projection = "BOX"; n.projection_blend = 0.35
            n.image = bpy.data.images.load(p)
            nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
            mix = nt.nodes.new("ShaderNodeMixRGB")
            mix.blend_type = 'MULTIPLY'; mix.inputs[0].default_value = 1
            mix.inputs[2].default_value = (*color, 1)
            nt.links.new(n.outputs["Color"], mix.inputs[1])
            nt.links.new(mix.outputs["Color"], b.inputs["Base Color"])
    _mats[name] = m; return m

def box(name, loc, dims, material, rz=0.0):
    me = bpy.data.meshes.new(name)
    v = [(-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),
         (-.5,-.5,.5),(.5,-.5,.5),(.5,.5,.5),(-.5,.5,.5)]
    f = [(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    me.from_pydata(v, [], f); me.update()
    ob = bpy.data.objects.new(name, me)
    ob.location = loc; ob.dimensions = dims; ob.rotation_euler[2] = rz
    if material: me.materials.append(material)
    bpy.context.collection.objects.link(ob)
    return ob

def sign_text(text, loc, color, rz=0.0, size=1.6):
    cu = bpy.data.curves.new(text, 'FONT'); cu.body = text
    cu.size = size; cu.extrude = 0.08; cu.bevel_depth = 0.02
    cu.align_x = 'CENTER'
    ob = bpy.data.objects.new("sign " + text, cu)
    ob.location = loc; ob.rotation_euler = (math.radians(90), 0, rz)
    cu.materials.append(mat("neon " + text, color, 0.4, emit=color))
    bpy.context.collection.objects.link(ob)

NEON = [(1, .35, .75), (.3, .9, 1), (1, .75, .25), (.45, 1, .6)]

def build(plan=None):
    plan = plan or v42_planner.build_plan()
    glass = mat("v42 recessed glass", (0.10, 0.16, 0.22), 0.12, coat=0.6)
    counts = {"buildings": 0, "signs": 0, "horizon": 0, "windows": 0}
    for i, b in enumerate(plan["buildings"]):
        h = b["roof_z"] - b["base_z"]
        facade = mat(f"v42 facade {i%6}", tuple(b["tint"]), 0.85,
                     tex="brick_wall_006" if i % 2 else "plaster")
        box(b["id"], (b["x"], b["y"], b["base_z"] + h / 2),
            (b["w"], b["d"], h), facade)
        # plinth skirt: wider foot at grade, guarantees ground contact
        box(b["id"] + " plinth", (b["x"], b["y"], b["ground_z"] + 0.4),
            (b["w"] + 0.8, b["d"] + 0.8, 2.6),
            mat("v42 plinth concrete", (0.55, 0.53, 0.5), 0.9,
                tex="concrete_pavement_02"))
        box(b["id"] + " parapet", (b["x"], b["y"], b["roof_z"] + 0.3),
            (b["w"] + 0.4, b["d"] + 0.4, 0.6), facade)
        # recessed window grid on street face
        face_y = b["y"] - math.copysign(b["d"] / 2 + 0.06, b["y"])
        cols = max(2, int(b["w"] // 3)); rows = max(2, int(b["h"] // 3.2))
        for c in range(cols):
            for r in range(rows):
                box("window", (b["x"] - b["w"]/2 + (c + .5) * b["w"]/cols,
                               face_y, b["ground_z"] + 2.6 + r * 3.2),
                    (1.5, 0.05, 1.9), glass)
                counts["windows"] += 1
        if b.get("sign"):
            sign_text(b["sign"],
                      (b["x"], face_y - math.copysign(0.35, b["y"]),
                       b["ground_z"] + 5.2), NEON[i % 4],
                      rz=0 if b["y"] > 0 else math.pi)
            counts["signs"] += 1
        counts["buildings"] += 1
    fog = mat("v42 horizon fog", (0.72, 0.80, 0.88), 1.0)
    for s in plan["horizon"]:
        a = math.radians(s["angle_deg"])
        h = s["h"] + 1.5
        box("horizon grounded silhouette",
            (s["radius"] * math.cos(a), s["radius"] * math.sin(a),
             s["base_z"] + h / 2), (s["w"], s["d"], h), fog, rz=-a)
        counts["horizon"] += 1
    return counts
# — Muse Cape (v42 lane)
