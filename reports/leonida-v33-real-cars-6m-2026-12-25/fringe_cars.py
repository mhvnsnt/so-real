"""v33 real cars — Fringe's exact car, not hand-tool boxes (deleted).
Source: Khronos glTF Sample Assets CarConcept, CC BY 4.0, Eric
Chadwick / Darmstadt Graphics Group GmbH 2024 (same asset+shader
Fringe v14-v31: clearcoat paint, dark glass, chrome, matte tyres).
Variety: Graphite/Pearl factory variants + Vice-tint paint copies +
Poly Haven CC0 covered_car parked. GTA6/6M cars slot in here when
own-copy RPF9 export lands (see SIXM-RESEARCH.md). — Muse Cape"""
import math, os
import bpy
from mathutils import Vector

ASSETS = os.environ.get("V33_ASSETS", os.path.expanduser(
    "~/workspace/so-real/work-v33/assets"))
VICE = {"flamingo": (0.85, 0.25, 0.45), "turquoise": (0.05, 0.65, 0.70),
        "coral": (0.95, 0.35, 0.25), "yellow": (0.95, 0.75, 0.10),
        "lilac": (0.65, 0.50, 0.90), "seafoam": (0.35, 0.85, 0.65),
        "red": (0.80, 0.08, 0.10), "sky": (0.25, 0.55, 0.95)}
STATS = {}

def _import(path):
    before = {o.name for o in bpy.data.objects}
    bpy.ops.import_scene.gltf(filepath=path)
    return [o for o in bpy.data.objects if o.name not in before]

def _root_wrap(objs, name, target_len=4.6):
    roots = [o for o in objs if o.parent is None]
    bpy.context.view_layer.update()
    pts = []
    for o in objs:
        if o.type == 'MESH':
            pts += [o.matrix_world @ Vector(c) for c in o.bound_box]
    lo = [min(p[i] for p in pts) for i in range(3)]
    hi = [max(p[i] for p in pts) for i in range(3)]
    size = [hi[i] - lo[i] for i in range(3)]
    root = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(root)
    for o in roots:
        mw = o.matrix_world.copy(); o.parent = root; o.matrix_world = mw
    s = target_len / max(size)
    root.scale = (s, s, s)
    STATS[name + "_bbox"] = [round(v, 2) for v in size]
    return root

def _fringe_shader():
    # Fringe v15 values verbatim (scene.py v31 lines 1596-1628)
    for m in bpy.data.materials:
        if not m.use_nodes:
            continue
        b = m.node_tree.nodes.get("Principled BSDF")
        if b is None:
            continue
        n = m.name
        if n.startswith('Paint'):
            b.inputs["Metallic"].default_value = 0.85
            b.inputs["Roughness"].default_value = 0.34
            b.inputs["Coat Weight"].default_value = 1.0
            b.inputs["Coat Roughness"].default_value = 0.05
            b.inputs["Specular IOR Level"].default_value = 0.7
        elif n == 'Glass':
            b.inputs["Base Color"].default_value = (0.008, 0.016, 0.028, 1)
            b.inputs["Metallic"].default_value = 0.0
            b.inputs["Roughness"].default_value = 0.06
            b.inputs["Coat Weight"].default_value = 1.0
            b.inputs["Coat Roughness"].default_value = 0.03
            b.inputs["Specular IOR Level"].default_value = 1.0
        elif n == 'Mirror':
            b.inputs["Metallic"].default_value = 1.0
            b.inputs["Roughness"].default_value = 0.03
        elif n == 'Rim2':
            b.inputs["Metallic"].default_value = 1.0
            b.inputs["Roughness"].default_value = 0.12
        elif n == 'Rim1':
            b.inputs["Base Color"].default_value = (0.05, 0.05, 0.055, 1)
            b.inputs["Metallic"].default_value = 0.9
            b.inputs["Roughness"].default_value = 0.3
        elif n in ('Tireside', 'Tiretread'):
            b.inputs["Roughness"].default_value = 0.93
            b.inputs["Specular IOR Level"].default_value = 0.3
        elif n == 'Headlight':
            b.inputs["Emission Strength"].default_value = 6.0
            b.inputs["Roughness"].default_value = 0.15
        elif n == 'Brakelight':
            b.inputs["Emission Strength"].default_value = 2.0
            b.inputs["Roughness"].default_value = 0.2

def _dup(src, paint):
    root = bpy.data.objects.new('v33 real car ' + paint, None)
    bpy.context.collection.objects.link(root)
    desc = []
    def walk(o):
        for c in o.children:
            desc.append(c); walk(c)
    walk(src)
    mp = {src: root}
    for o in desc:
        n = o.copy(); bpy.context.collection.objects.link(n); mp[o] = n
    for o in desc:
        n = mp[o]; n.parent = mp[o.parent]
        n.matrix_parent_inverse = o.matrix_parent_inverse.copy()
        n.matrix_basis = o.matrix_basis.copy()
        if n.type == 'MESH' and n.data.materials and any(
                m and 'Paint' in m.name for m in n.data.materials):
            n.data = n.data.copy()
            for i, m in enumerate(n.data.materials):
                if m and m.name.startswith('Paint'):
                    if paint in VICE:
                        alt = m.copy(); alt.name = 'Paint Vice ' + paint
                        b = alt.node_tree.nodes["Principled BSDF"]
                        # disconnect texture, Vice tint, keep Fringe coat
                        for lk in list(b.inputs["Base Color"].links):
                            alt.node_tree.links.remove(lk)
                        b.inputs["Base Color"].default_value = (*VICE[paint], 1)
                        n.data.materials[i] = alt
                    else:
                        alt = bpy.data.materials.get(
                            m.name.rsplit(' ', 1)[0] + ' ' + paint)
                        if alt:
                            n.data.materials[i] = alt
    root.scale = src.scale.copy()
    return root

def build():
    objs = _import(os.path.join(ASSETS, "CarConcept.glb"))
    kill = [o.name for o in objs if o.type == 'CAMERA'
            or o.name.startswith(('Interior', 'Engine'))]
    keep = [o.name for o in objs if o.name not in kill]
    for nm in kill:
        if nm in bpy.data.objects:
            bpy.data.objects.remove(bpy.data.objects[nm], do_unlink=True)
    objs = [bpy.data.objects[nm] for nm in keep if nm in bpy.data.objects]
    _fringe_shader()
    src = _root_wrap(objs, "v33 CarConcept src")
    src.hide_render = True
    paints = ["flamingo", "Pearl", "turquoise", "Graphite", "coral",
              "yellow", "lilac", "red", "seafoam", "sky"]
    n = 0
    # traffic both lanes + parked row, real mesh every car
    slots = [(s, -2.6, 0) for s in range(-44, 52, 16)] + \
            [(s + 8, 2.6, math.pi) for s in range(-44, 52, 16)] + \
            [(s, -4.55, 0) for s in range(-38, 46, 21)]
    for i, (s, perp, yaw) in enumerate(slots):
        car = _dup(src, paints[i % len(paints)])
        car.location = (s, perp, 0.07)
        car.rotation_euler = (0, 0, yaw - math.pi/2)  # CarConcept forward +Y
        n += 1
    # covered cars (Poly Haven CC0, Fringe parked prop) x2
    cov = os.path.join(ASSETS, "covered_car", "covered_car_2k.gltf")
    ncov = 0
    if os.path.exists(cov):
        for s, perp, yaw in [(-19, 4.55, math.pi), (23, -4.55, 0)]:
            o2 = _import(cov)
            r = _root_wrap(o2, "v33 covered car", target_len=4.5)
            r.location = (s, perp, 0.07); r.rotation_euler = (0, 0, yaw - math.pi/2)
            ncov += 1
    STATS.update({"real_cars": n, "covered_cars": ncov,
                  "handtool_box_cars": 0, "paint_variety": len(paints)})
    print("V33 CARS", STATS, flush=True)
    return dict(STATS)
