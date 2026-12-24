"""Leonida v24 ENV graft — quality ceiling merge.
Fixes v23 named defects at Fringe v22 level+:
- pastel wash -> REAL Poly Haven CC0 2K PBR maps (diffuse+normal+
  roughness+AO, box-projected world-space like their tex_mat sibling
  maps) multiplied by saturated Vice palette (HSV sat 1.35), grime +
  window-grid shader kept (glass rough 0.07).
- blobby canopy -> pulled CC0 island_tree_01 glTF (2K leaf/branch
  alpha maps) linked-instanced at all 21 planner tree slots,
  per-slot scale/rotation variation; planter rings kept.
- grain -> proof render OIDN + samples>=32 (proof_scene_v24.py),
  quality floor v20/v22 never below (QUALITYGATE constants below).
Assets pulled by pull_assets.py (PULL-MANIFEST.json, CC0 provenance);
ASSETS env var points at pulled bundle. Falls back to v23 procedural
facade if maps absent (named, never silent).
— Muse Cape (v24-env lane)"""
import math, os, random
import bpy
import v23_env_graft as G
import v23_env_planner as P

ASSETS = os.environ.get("V24_ASSETS",
    os.path.expanduser("~/workspace/so-real/work-v24/assets"))
TEX = os.path.join(ASSETS, "tex2")
# Fringe v22 quality floor (never below): 1280x720, SAMPLES>=2 floor,
# proof uses 32; ATHR 0.10, BOUNCES 4, OIDN ON, texcap>=384 city.
QUALITY_FLOOR = {"res": (1280, 720), "samples_floor": 2,
                 "proof_samples": 32, "athr": 0.10, "bounces": 4,
                 "oidn": True, "texcap_city_floor": 384,
                 "texcap_v24": 2048, "crf": 16}
# facade color_key -> real 2K PBR set (Fringe slugs first)
FACADE_SETS = {
    "stucco_white": "plastered_wall_04",
    "seafoam": "plastered_wall_04",
    "turquoise": "plastered_wall_04",
    "coral": "painted_plaster_wall",
    "flamingo_pink": "painted_plaster_wall",
    "poinciana_red": "brick_wall_006",
    "terracotta": "brick_wall_006",
    "lilac": "coral_stone_wall",
    "sand": "coral_stone_wall",
}
_mats = {}
STATS = {"real_pbr_facades": 0, "procedural_fallback": 0,
         "island_tree_instances": 0, "leaf_alpha_maps": 0}

def _img(path, srgb=True):
    im = bpy.data.images.load(path)
    im.colorspace_settings.name = 'sRGB' if srgb else 'Non-Color'
    return im

def _tex_node(nt, path, srgb=True):
    n = nt.nodes.new("ShaderNodeTexImage")
    n.image = _img(path, srgb)
    n.projection = 'BOX'; n.projection_blend = 0.25
    return n

def facade_mat_v24(color_key):
    name = f"v24 facade {color_key} REAL2K PBR+windowgrid"
    if name in _mats: return _mats[name]
    slug = FACADE_SETS.get(color_key, "blue_plaster_weathered")
    diff = os.path.join(TEX, f"{slug}_Diffuse.jpg")
    if not os.path.exists(diff):
        STATS["procedural_fallback"] += 1
        print("V24 FALLBACK procedural facade (maps absent)", color_key)
        return G.facade_mat(color_key)
    STATS["real_pbr_facades"] += 1
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Specular IOR Level"].default_value = 0.6
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    mapping = nt.nodes.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (0.14, 0.14, 0.14)  # ~7m tile
    nt.links.new(geo.outputs["Position"], mapping.inputs["Vector"])
    d = _tex_node(nt, diff)
    nt.links.new(mapping.outputs["Vector"], d.inputs["Vector"])
    # saturated Vice tint multiply (fixes pastel wash)
    hsv = nt.nodes.new("ShaderNodeHueSaturation")
    hsv.inputs["Saturation"].default_value = 1.35
    hsv.inputs["Value"].default_value = 1.05
    nt.links.new(d.outputs["Color"], hsv.inputs["Color"])
    tint = nt.nodes.new("ShaderNodeMixRGB"); tint.blend_type = 'MULTIPLY'
    tint.inputs[0].default_value = 0.62
    pal = G.PAL.get(color_key, (0.9, 0.85, 0.8))
    sat = tuple(min(1.0, c * 1.45) for c in pal)
    tint.inputs[2].default_value = (*sat, 1)
    nt.links.new(hsv.outputs["Color"], tint.inputs[1])
    # AO multiply (their sibling-map construction)
    ao_p = os.path.join(TEX, f"{slug}_AO.jpg")
    base = tint
    if os.path.exists(ao_p):
        ao = _tex_node(nt, ao_p, srgb=False)
        nt.links.new(mapping.outputs["Vector"], ao.inputs["Vector"])
        aom = nt.nodes.new("ShaderNodeMixRGB"); aom.blend_type = 'MULTIPLY'
        aom.inputs[0].default_value = 0.55
        nt.links.new(tint.outputs["Color"], aom.inputs[1])
        nt.links.new(ao.outputs["Color"], aom.inputs[2]); base = aom
    # grime noise multiply (v17 weathering)
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 0.55
    noise.inputs["Detail"].default_value = 4.0
    nt.links.new(geo.outputs["Position"], noise.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.62, 0.58, 0.54, 1)
    ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    grime = nt.nodes.new("ShaderNodeMixRGB"); grime.blend_type = 'MULTIPLY'
    grime.inputs[0].default_value = 0.6
    nt.links.new(base.outputs["Color"], grime.inputs[1])
    nt.links.new(ramp.outputs["Color"], grime.inputs[2])
    # window grid 3m cells, glass rough 0.07, lit cells (their shader)
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Position"], sep.inputs["Vector"])
    def mathn(op, a=None, bv=None):
        n = nt.nodes.new("ShaderNodeMath"); n.operation = op
        if a is not None: nt.links.new(a, n.inputs[0])
        if bv is not None: n.inputs[1].default_value = bv
        return n
    def band(v, lo, hi):
        gt = mathn('GREATER_THAN', v, lo); lt = mathn('LESS_THAN', v, hi)
        mul = nt.nodes.new("ShaderNodeMath"); mul.operation = 'MULTIPLY'
        nt.links.new(gt.outputs[0], mul.inputs[0])
        nt.links.new(lt.outputs[0], mul.inputs[1]); return mul
    fx = mathn('FRACT', mathn('DIVIDE', sep.outputs["X"], 3.0).outputs[0])
    fy = mathn('FRACT', mathn('DIVIDE', sep.outputs["Y"], 3.0).outputs[0])
    fz = mathn('FRACT', mathn('DIVIDE', sep.outputs["Z"], 3.0).outputs[0])
    winx = band(fx.outputs[0], 0.22, 0.78)
    winy = band(fy.outputs[0], 0.22, 0.78)
    winz = band(fz.outputs[0], 0.30, 0.85)
    nsep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Normal"], nsep.inputs["Vector"])
    anx = mathn('ABSOLUTE', nsep.outputs["X"]); any_ = mathn('ABSOLUTE', nsep.outputs["Y"])
    def mul2(a, b):
        m = nt.nodes.new("ShaderNodeMath"); m.operation = 'MULTIPLY'
        nt.links.new(a, m.inputs[0]); nt.links.new(b, m.inputs[1]); return m
    # X-facing walls use Y cells, Y-facing use X cells (no stripe bands)
    wx = mul2(anx.outputs[0], winy.outputs[0])
    wy = mul2(any_.outputs[0], winx.outputs[0])
    winxy = nt.nodes.new("ShaderNodeMath"); winxy.operation = 'ADD'
    nt.links.new(wx.outputs[0], winxy.inputs[0])
    nt.links.new(wy.outputs[0], winxy.inputs[1])
    win = mul2(winxy.outputs[0], winz.outputs[0])
    lit = mathn('GREATER_THAN', noise.outputs["Fac"], 0.88)
    glassmix = nt.nodes.new("ShaderNodeMixRGB")
    glassmix.inputs[1].default_value = (0.006, 0.014, 0.028, 1)
    glassmix.inputs[2].default_value = (0.35, 0.22, 0.10, 1)
    nt.links.new(lit.outputs[0], glassmix.inputs[0])
    mix = nt.nodes.new("ShaderNodeMixRGB")
    nt.links.new(win.outputs[0], mix.inputs[0])
    nt.links.new(grime.outputs["Color"], mix.inputs[1])
    nt.links.new(glassmix.outputs["Color"], mix.inputs[2])
    nt.links.new(mix.outputs["Color"], b.inputs["Base Color"])
    # real normal + roughness maps
    nor_p = os.path.join(TEX, f"{slug}_nor_gl.jpg")
    if os.path.exists(nor_p):
        nor = _tex_node(nt, nor_p, srgb=False)
        nt.links.new(mapping.outputs["Vector"], nor.inputs["Vector"])
        nm = nt.nodes.new("ShaderNodeNormalMap")
        nm.inputs["Strength"].default_value = 1.3
        nt.links.new(nor.outputs["Color"], nm.inputs["Color"])
        nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    rough_p = os.path.join(TEX, f"{slug}_Rough.jpg")
    if os.path.exists(rough_p):
        rgh = _tex_node(nt, rough_p, srgb=False)
        nt.links.new(mapping.outputs["Vector"], rgh.inputs["Vector"])
        rmix = nt.nodes.new("ShaderNodeMixRGB")
        nt.links.new(win.outputs[0], rmix.inputs[0])
        nt.links.new(rgh.outputs["Color"], rmix.inputs[1])
        rmix.inputs[2].default_value = (0.07, 0.07, 0.07, 1)
        nt.links.new(rmix.outputs["Color"], b.inputs["Roughness"])
    _mats[name] = m; return m

def build_trees_v24(F, rng):
    """Pulled CC0 island_tree_01 instanced at planner slots."""
    gltf = os.path.join(ASSETS, "tree", "island_tree_01_2k.gltf")
    if not os.path.exists(gltf):
        print("V24 FALLBACK v23 trees (island_tree absent)")
        return G.build_trees(F, rng)
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=gltf)
    imported = [o for o in bpy.data.objects if o not in before]
    for o in imported:
        o.hide_render = True; o.hide_viewport = True
        o.name = "v24 island_tree TEMPLATE " + o.name
    # leaf alpha check
    for mat in bpy.data.materials:
        if mat.use_nodes and any(n.type == 'TEX_IMAGE' and n.image and
                'leaves' in n.image.name for n in mat.node_tree.nodes):
            STATS["leaf_alpha_maps"] += 1
    n = 0
    for t in G.PLAN["trees"]:
        s, perp, sc = t["s"], t["perp"], t["scale"]
        G.cyl(F, "v24 tree planter ring", s, perp, F.gz, 0.85*sc, 0.35,
              G.CONC(), 16)
        for src in imported:
            if src.type != 'MESH': continue
            o = bpy.data.objects.new(
                f"v24 island_tree {t['species']} slot", src.data)
            o.location = F.pos(s, perp, F.gz)
            o.scale = (sc * 1.15, sc * 1.15, sc * 1.15)
            o.rotation_euler = (0, 0, F.rz + rng.uniform(0, 6.28))
            bpy.context.collection.objects.link(o)
        STATS["island_tree_instances"] += 1; n += 1
    return n

def build(DIR=(1.0, 0.0), PERP=(0.0, 1.0), ground_z=2.53):
    G.facade_mat = facade_mat_v24  # towers/storefronts get real PBR
    F = G.Frame(DIR, PERP, ground_z)
    rng = random.Random(P.SEED)
    counts = {"towers": G.build_towers(F, rng),
              "trees": build_trees_v24(F, rng),
              "props": G.build_props(F, rng),
              "storefronts": G.build_storefronts(F, rng),
              "objects_total": len(bpy.data.objects),
              "materials_total": len(bpy.data.materials),
              **STATS}
    print("V24 ENV GRAFT", counts, flush=True)
    return counts
