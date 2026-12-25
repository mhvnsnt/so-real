"""Leonida v23 ENV graft — quality-matched to v21 scene standard.
Materials mirror their tex_mat/add_window_grid/add_grime construction
(procedural equivalents where Poly Haven maps aren't in graft scope:
brick/noise/bump/grime/window-grid/glass-roughness), geometry detail
per planner budgets (podium/setback/cornice/parapet/roof plant/
balconies/AC, branched multi-cluster trees, letter-bar signs,
slatted benches, glass bus stops). Deterministic via planner seed.
build(DIR, PERP, ground_z) inside their scene frame; standalone
proof via proof_scene.py. — Muse Cape (v23-env lane)"""
import math, os, random
import bpy
from mathutils import Vector
import v23_env_planner as P

PLAN = P.build_plan()
PAL = {k: tuple(v) for k, v in PLAN["palette"].items()}
_mats = {}

def _bsdf(m): return m.node_tree.nodes["Principled BSDF"]

def facade_mat(color_key):
    name = f"v23 facade {color_key} brick+windowgrid+grime"
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = _bsdf(m)
    b.inputs["Roughness"].default_value = 0.88
    b.inputs["Specular IOR Level"].default_value = 0.6
    tc = nt.nodes.new("ShaderNodeNewGeometry")
    brick = nt.nodes.new("ShaderNodeTexBrick")
    brick.inputs["Color1"].default_value = (*PAL[color_key], 1)
    c2 = tuple(min(1, c*0.82+0.05) for c in PAL[color_key])
    brick.inputs["Color2"].default_value = (*c2, 1)
    brick.inputs["Mortar"].default_value = tuple(c*0.75 for c in PAL[color_key])+(1,)
    brick.inputs["Scale"].default_value = 2.2
    brick.inputs["Mortar Size"].default_value = 0.012
    brick.inputs["Brick Width"].default_value = 0.42
    brick.inputs["Row Height"].default_value = 0.14
    nt.links.new(tc.outputs["Position"], brick.inputs["Vector"])
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 0.55
    noise.inputs["Detail"].default_value = 4.0
    noise.inputs["Roughness"].default_value = 0.75
    nt.links.new(tc.outputs["Position"], noise.inputs["Vector"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (0.55,0.52,0.48,1)
    ramp.color_ramp.elements[1].color = (1,1,1,1)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    grime = nt.nodes.new("ShaderNodeMixRGB"); grime.blend_type='MULTIPLY'
    grime.inputs[0].default_value = 0.6
    nt.links.new(brick.outputs["Color"], grime.inputs[1])
    nt.links.new(ramp.outputs["Color"], grime.inputs[2])
    # window grid: object-space cells 3x3m, glass/lit like theirs
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Position"], sep.inputs["Vector"])
    def mathn(op, a=None, bv=None):
        n = nt.nodes.new("ShaderNodeMath"); n.operation = op
        if a is not None: nt.links.new(a, n.inputs[0])
        if bv is not None: n.inputs[1].default_value = bv
        return n
    fx = mathn('FRACT', mathn('DIVIDE', sep.outputs["X"], 3.0).outputs[0])
    fz = mathn('FRACT', mathn('DIVIDE', sep.outputs["Z"], 3.0).outputs[0])
    winx = mathn('MULTIPLY',
        mathn('GREATER_THAN', fx.outputs[0], 0.22).outputs[0])
    winx.inputs[1].default_value = 1.0
    lt = mathn('LESS_THAN', fx.outputs[0], 0.78)
    winx2 = nt.nodes.new("ShaderNodeMath"); winx2.operation='MULTIPLY'
    nt.links.new(winx.outputs[0], winx2.inputs[0])
    nt.links.new(lt.outputs[0], winx2.inputs[1])
    gz = mathn('GREATER_THAN', fz.outputs[0], 0.30)
    lz = mathn('LESS_THAN', fz.outputs[0], 0.85)
    win = nt.nodes.new("ShaderNodeMath"); win.operation='MULTIPLY'
    nt.links.new(winx2.outputs[0], win.inputs[0])
    tmp = nt.nodes.new("ShaderNodeMath"); tmp.operation='MULTIPLY'
    nt.links.new(gz.outputs[0], tmp.inputs[0])
    nt.links.new(lz.outputs[0], tmp.inputs[1])
    nt.links.new(tmp.outputs[0], win.inputs[1])
    lit = mathn('GREATER_THAN', noise.outputs["Fac"], 0.88)
    glassmix = nt.nodes.new("ShaderNodeMixRGB")
    glassmix.inputs[1].default_value = (0.006,0.014,0.028,1)
    glassmix.inputs[2].default_value = (0.35,0.22,0.10,1)
    nt.links.new(lit.outputs[0], glassmix.inputs[0])
    mix = nt.nodes.new("ShaderNodeMixRGB")
    nt.links.new(win.outputs[0], mix.inputs[0])
    nt.links.new(grime.outputs["Color"], mix.inputs[1])
    nt.links.new(glassmix.outputs["Color"], mix.inputs[2])
    nt.links.new(mix.outputs["Color"], b.inputs["Base Color"])
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.35
    bump.inputs["Distance"].default_value = 0.04
    nt.links.new(brick.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    # roughness: glass 0.07 reflective, walls 0.88 (their standard)
    rmix = nt.nodes.new("ShaderNodeMixRGB")
    rmix.inputs[1].default_value = (0.88,)*3+(1,)
    rmix.inputs[2].default_value = (0.07,)*3+(1,)
    nt.links.new(win.outputs[0], rmix.inputs[0])
    nt.links.new(rmix.outputs["Color"], b.inputs["Roughness"])
    _mats[name] = m; return m

def simple_mat(name, rgb, rough=0.8, metal=0.0, coat=0.0, emis=0.0,
               emis_rgb=None, noise_bump=False):
    if name in _mats: return _mats[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = _bsdf(m)
    b.inputs["Base Color"].default_value = (*rgb, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.06
    if emis:
        b.inputs["Emission Color"].default_value = (*(emis_rgb or rgb), 1)
        b.inputs["Emission Strength"].default_value = emis
    if noise_bump:
        nt = m.node_tree
        tc = nt.nodes.new("ShaderNodeNewGeometry")
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = 6.0
        n.inputs["Detail"].default_value = 5.0
        nt.links.new(tc.outputs["Position"], n.inputs["Vector"])
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].color = (*tuple(c*0.55 for c in rgb),1)
        ramp.color_ramp.elements[1].color = (*tuple(min(1,c*1.25) for c in rgb),1)
        nt.links.new(n.outputs["Fac"], ramp.inputs["Fac"])
        nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
        bump = nt.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = 0.5
        bump.inputs["Distance"].default_value = 0.03
        nt.links.new(n.outputs["Fac"], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    _mats[name] = m; return m

CONC = lambda: simple_mat("v23 concrete noise-bump", (0.62,0.60,0.56), .92, noise_bump=True)
DARKMETAL = lambda: simple_mat("v23 dark steel", (0.05,0.05,0.055), .55, .7)
GLASS = lambda: simple_mat("v23 storefront glass coat", (0.02,0.05,0.07), .12, 0, coat=1.0)
BARK = lambda: simple_mat("v23 bark noise-bump", (0.23,0.16,0.11), .95, noise_bump=True)

class Frame:
    def __init__(self, DIR, PERP, ground_z):
        self.DIR, self.PERP, self.gz = DIR, PERP, ground_z
        self.rz = math.atan2(DIR[1], DIR[0])
    def pos(self, s, perp, z):
        return (self.DIR[0]*s + self.PERP[0]*perp,
                self.DIR[1]*s + self.PERP[1]*perp, z)

_templates = {}
def _template(kind, verts=12):
    key=(kind,verts)
    if key in _templates: return _templates[key]
    if kind=="cube":
        v=[(-.5,-.5,-.5),(.5,-.5,-.5),(.5,.5,-.5),(-.5,.5,-.5),
           (-.5,-.5,.5),(.5,-.5,.5),(.5,.5,.5),(-.5,.5,.5)]
        f=[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)]
    else:
        v=[]; f=[]
        for z in (-.5,.5):
            for i in range(verts):
                a=2*math.pi*i/verts; v.append((math.cos(a),math.sin(a),z))
        for i in range(verts):
            j=(i+1)%verts; f.append((i,j,j+verts,i+verts))
        f.append(tuple(range(verts-1,-1,-1)))
        f.append(tuple(range(verts,2*verts)))
    me=bpy.data.meshes.new(f"v23 template {kind}{verts}")
    me.from_pydata(v,[],f); me.update()
    _templates[key]=me; return me

def _ops_template(kind):
    if kind in _templates: return _templates[kind]
    if kind=="ico":
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.0)
    else:
        bpy.ops.mesh.primitive_torus_add(major_radius=0.42, minor_radius=0.035,
            major_segments=20, minor_segments=8)
    o=bpy.context.object; me=o.data
    bpy.data.objects.remove(o)
    _templates[kind]=me; return me

def _obj(F,name,s,perp,z,scale,mat,kind="cube",verts=12,tilt=(0,0)):
    # shared-template mesh objects: bpy.ops per-object depsgraph updates
    # made build >10min on VM CPU; this builds in seconds.
    me=(_ops_template(kind) if kind in ("ico","torus") else _template(kind,verts)).copy()
    o=bpy.data.objects.new(name,me)
    o.location=F.pos(s,perp,z); o.scale=scale
    o.rotation_euler=(tilt[0],tilt[1],F.rz)
    bpy.context.collection.objects.link(o)
    if mat: me.materials.append(mat)
    if kind == "ico":
        for p in me.polygons: p.use_smooth = True
    if os.environ.get("V23_BEVEL","1")=="1" and min(scale)>0.5:
        bev=o.modifiers.new("bev",'BEVEL'); bev.width=0.03; bev.segments=1
    return o

def box(F, name, s, perp, z, along, across, h, mat, rz_extra=0.0):
    o=_obj(F,name,s,perp,z+h/2,(along,across,h),mat)
    if rz_extra: o.rotation_euler=(0,0,F.rz+rz_extra)
    return o

def cyl(F, name, s, perp, z, r, h, mat, verts=12, tilt=(0,0)):
    return _obj(F,name,s,perp,z+h/2,(r,r,h),mat,"cyl",verts,tilt)

def build_towers(F, rng):
    n = 0
    for t in PLAN["skyline"]:
        s, perp, w, d, h = t["s"], t["perp"], t["w"], t["d"], t["h"]
        mat = facade_mat(t["color"])
        z = F.gz
        if t["podium_h"]:
            box(F, "v23 tower podium", s, perp, z, w*1.25, d*1.25,
                t["podium_h"], CONC()); z += t["podium_h"]; h -= t["podium_h"]
        # shaft with setbacks
        tiers = t["setbacks"] + 1
        for i in range(tiers):
            th = h / tiers; shrink = 1 - 0.16*i
            box(F, f"v23 tower ring{t['ring']} tier{i}", s, perp, z,
                w*shrink, d*shrink, th, mat)
            # cornice slab at each tier top
            box(F, "v23 cornice", s, perp, z+th-0.35, w*shrink+0.5,
                d*shrink+0.5, 0.35, CONC())
            z += th
        # parapet + roof plant
        box(F, "v23 parapet", s, perp, z, w*0.72, d*0.72, 0.9, mat)
        for i in range(t["roof_ac"]):
            box(F, "v23 roof AC", s+rng.uniform(-w/4,w/4),
                perp+rng.uniform(-d/4,d/4), z+0.9,
                rng.uniform(1.2,2.4), rng.uniform(1.0,1.8),
                rng.uniform(0.8,1.4), DARKMETAL())
        if t["roof_tank"]:
            cyl(F, "v23 roof water tank", s+w*0.18, perp, z+0.9, 1.6, 3.2,
                simple_mat("v23 tank rust noise", (0.45,0.28,0.18), .9, noise_bump=True))
            cyl(F, "v23 tank cone", s+w*0.18, perp, z+4.1, 0.2, 1.2, DARKMETAL(), verts=12)
        if t["antenna"]:
            cyl(F, "v23 antenna", s, perp, z+0.9, 0.09, rng.uniform(5,9),
                DARKMETAL(), verts=6)
        # balconies + wall AC on near ring street face
        face = perp - math.copysign(d/2, perp or 1)
        for i in range(t["balconies"]):
            bs = s + rng.uniform(-w/2+1.5, w/2-1.5)
            bz = F.gz + rng.uniform(6, max(7, t["h"]-4))
            box(F, "v23 balcony slab", bs, face-math.copysign(0.7,perp or 1),
                bz, 2.6, 1.4, 0.18, CONC())
            box(F, "v23 balcony rail", bs, face-math.copysign(1.35,perp or 1),
                bz+0.18, 2.6, 0.08, 0.95, DARKMETAL())
        for i in range(t["ac_wall_units"]):
            box(F, "v23 wall AC", s+rng.uniform(-w/2+1,w/2-1),
                face-math.copysign(0.35,perp or 1),
                F.gz+rng.uniform(5, max(6,t["h"]-3)), 0.9, 0.5, 0.7,
                simple_mat("v23 AC galvanized", (0.55,0.57,0.58), .5, .6))
        n += 1
    return n

def build_trees(F, rng):
    for t in PLAN["trees"]:
        s, perp, sc = t["s"], t["perp"], t["scale"]
        th = t["trunk_h"] * sc
        # planter ring + root flare + tapered segmented trunk
        cyl(F, "v23 tree planter ring", s, perp, F.gz, 0.85*sc, 0.35, CONC(), 16)
        cyl(F, "v23 root flare", s, perp, F.gz+0.3, 0.34*sc, 0.5, BARK(), 10)
        z = F.gz + 0.3
        for i in range(t["trunk_segments"]):
            seg = th / t["trunk_segments"]
            cyl(F, "v23 trunk seg", s+rng.uniform(-.08,.08)*i,
                perp+rng.uniform(-.08,.08)*i, z,
                (0.26-0.06*i)*sc, seg+0.15, BARK(), 10,
                tilt=(rng.uniform(-.05,.05), rng.uniform(-.05,.05)))
            z += seg
        # branches
        for i in range(t["branches"]):
            ang = rng.uniform(0, 6.28)
            cyl(F, "v23 branch", s+math.cos(ang)*0.7*sc,
                perp+math.sin(ang)*0.7*sc, z-0.3, 0.07*sc,
                rng.uniform(1.2,2.0)*sc, BARK(), 7,
                tilt=(math.sin(ang)*0.7, math.cos(ang)*0.7))
        # multi-cluster canopy, 3-green noise materials
        base_col = PAL[t["color"]]
        for i in range(t["canopy_clusters"]):
            ang = rng.uniform(0, 6.28); rr = rng.uniform(0, t["canopy_r"]*0.55)*sc
            cr = t["canopy_r"] * rng.choice(t["cluster_scale_var"]) * 0.62 * sc
            shade = rng.uniform(0.38, 0.62)
            col = tuple(min(1, c*shade) for c in base_col)
            mat = simple_mat(f"v23 canopy {t['species']} {i%3}", col, .95,
                             noise_bump=True)
            o=_obj(F,f"v23 canopy {t['species']}",s+math.cos(ang)*rr,
                   perp+math.sin(ang)*rr,z+rng.uniform(0.2,1.4)*sc,
                   (cr,cr,cr*rng.uniform(0.65,0.85)),mat,"ico")
            for p in o.data.polygons: p.use_smooth=True
    return len(PLAN["trees"])

def sign(F, s, perp, z, w, color_key, letter_bars, side):
    mat = simple_mat(f"v23 sign {color_key}", PAL[color_key], .4,
                     emis=0.55, emis_rgb=PAL[color_key])
    box(F, "v23 sign backing", s, perp, z, w, 0.22, 1.0, DARKMETAL())
    box(F, "v23 sign face", s, perp-math.copysign(0.14, side), z+0.08,
        w-0.2, 0.08, 0.84, mat)
    # typography-ish letter bars: varied widths/heights, emissive white
    lm = simple_mat("v23 sign letters emissive", (1,0.97,0.9), .3,
                    emis=0.65, emis_rgb=(1,0.95,0.85))
    x = s - w/2 + 0.5
    rng = random.Random(int(s*10)+letter_bars)
    for i in range(letter_bars):
        lw = rng.uniform(0.22, 0.5)
        if x + lw > s + w/2 - 0.4: break
        box(F, "v23 sign letter bar", x+lw/2,
            perp-math.copysign(0.20, side), z+rng.uniform(0.22,0.34),
            lw, 0.05, rng.uniform(0.34,0.52), lm)
        x += lw + rng.uniform(0.14,0.3)

def build_props(F, rng):
    for p in PLAN["props"]:
        s, perp, side, k = p["s"], p["perp"], p["side"], p["kind"]
        if k == "awning":
            mat = simple_mat(f"v23 awning {p['color']} stripe",
                             PAL[p["color"]], .85, noise_bump=True)
            for i in range(6):  # scalloped segments
                box(F, "v23 awning seg", s-2.3+i*0.93, perp, F.gz+2.75,
                    0.9, 1.7, 0.10, mat if i%2==0 else
                    simple_mat("v23 awning cream", PAL["stucco_white"], .85))
            for dx in (-2.6, 2.6):
                cyl(F, "v23 awning support", s+dx, perp-math.copysign(0.8,side),
                    F.gz, 0.035, 2.75, DARKMETAL(), 8)
        elif k == "planter":
            box(F, "v23 planter box", s, perp, F.gz, 1.8, 0.7, 0.55,
                simple_mat("v23 terracotta noise", PAL["terracotta"], .9, noise_bump=True))
            for i in range(5):
                _r=rng.uniform(0.28,0.45)
                _obj(F,"v23 planter shrub",s-0.7+i*0.35,perp,F.gz+0.75,
                     (_r,_r,_r),simple_mat("v23 shrub green noise",
                     tuple(c*0.45 for c in PAL["palm_green"]),.95,noise_bump=True),"ico")
        elif k == "bench":
            wood = simple_mat("v23 bench wood noise", (0.42,0.28,0.16), .85, noise_bump=True)
            for i in range(4):
                box(F, "v23 bench seat slat", s, perp-0.24+i*0.16,
                    F.gz+0.45, 2.0, 0.13, 0.06, wood)
            for i in range(3):
                box(F, "v23 bench back slat", s, perp+math.copysign(0.32,side),
                    F.gz+0.62+i*0.2, 2.0, 0.06, 0.14, wood)
            for dx in (-0.85, 0.85):
                box(F, "v23 bench iron leg", s+dx, perp, F.gz, 0.08, 0.6, 0.45,
                    DARKMETAL())
        elif k == "bike_rack":
            for i in range(3):
                _obj(F,"v23 bike rack hoop",s-0.8+i*0.8,perp,F.gz+0.42,
                     (1,1,1),simple_mat("v23 galvanized steel",
                     (0.55,0.57,0.58),.45,.75),"torus")
        elif k == "bus_stop":
            for dx in (-2.2, 2.2):
                cyl(F, "v23 bus stop post", s+dx, perp, F.gz, 0.06, 2.6,
                    DARKMETAL(), 10)
            box(F, "v23 bus stop roof", s, perp, F.gz+2.6, 5.2, 1.6, 0.12,
                simple_mat("v23 bus roof seafoam", PAL["seafoam"], .6, .2))
            box(F, "v23 bus stop glass back", s,
                perp+math.copysign(0.7,side), F.gz+0.25, 4.6, 0.05, 2.1, GLASS())
            box(F, "v23 bus stop bench", s, perp+math.copysign(0.35,side),
                F.gz+0.5, 4.2, 0.45, 0.08,
                simple_mat("v23 bench wood noise", (0.42,0.28,0.16), .85, noise_bump=True))
            sign(F, s, perp-math.copysign(0.5,side), F.gz+2.75, 3.4,
                 "turquoise", 6, side)
        elif k == "sign_block":
            cyl(F, "v23 sign pole", s, perp, F.gz, 0.07, p["h"], DARKMETAL(), 10)
            sign(F, s, perp, F.gz+p["h"], 3.2, p["color"],
                 p["letter_bars"], side)
    return len(PLAN["props"])

def build_storefronts(F, rng):
    for m in PLAN["storefronts"]:
        s, side, w = m["s"], m["side"], m["w"]
        perp = m["perp"]; front = perp - math.copysign(m["recess_m"], side)
        # recessed interior glow + shelves silhouettes
        glow = simple_mat(f"v23 interior glow {m['sign_color']}",
            tuple(c*0.9 for c in PAL[m["sign_color"]]), .9,
            emis=m["interior_glow_day"])
        box(F, "v23 storefront interior", s, perp+math.copysign(0.4,side),
            F.gz, w, 0.15, m["glass_h"]+0.6, glow)
        for i in range(m["interior_shelves"]):
            box(F, "v23 interior shelf", s-w/3+i*(w/3),
                perp+math.copysign(0.15,side), F.gz+0.4, w/4, 0.3, 1.6,
                DARKMETAL())
        # glass + mullion grid + kick plate + threshold + door
        box(F, "v23 storefront glass", s, front, F.gz+0.35, w, 0.06,
            m["glass_h"], GLASS())
        for i in range(m["mullions"]+1):
            box(F, "v23 mullion", s-w/2+i*(w/m["mullions"]), front,
                F.gz+0.3, 0.09, 0.12, m["glass_h"]+0.1, DARKMETAL())
        box(F, "v23 transom", s, front, F.gz+0.35+m["glass_h"], w, 0.12,
            0.14, DARKMETAL())
        box(F, "v23 kick plate", s, front, F.gz, w, 0.1, 0.35,
            simple_mat("v23 kick stainless", (0.6,0.62,0.63), .35, .8))
        box(F, "v23 threshold", s, front-math.copysign(0.3,side), F.gz,
            w*0.7, 0.6, 0.06, CONC())
        box(F, "v23 door", s+w*0.32, front-math.copysign(0.05,side),
            F.gz+0.1, 1.05, 0.08, 2.3, GLASS())
        cyl(F, "v23 door handle", s+w*0.32-0.38,
            front-math.copysign(0.16,side), F.gz+0.95, 0.025, 0.55,
            simple_mat("v23 chrome", (0.8,0.82,0.84), .2, .9), 8)
        # fascia sign with letter bars + optional hanging sign
        sign(F, s, front, F.gz+m["glass_h"]+0.75, min(w,7.5),
             m["sign_color"], m["letter_bars"], side)
        if m["hanging_sign"]:
            box(F, "v23 hanging sign bracket", s-w/2+0.4,
                front-math.copysign(0.55,side), F.gz+3.3, 0.07, 1.1, 0.07,
                DARKMETAL())
            sign(F, s-w/2+0.4, front-math.copysign(1.05,side), F.gz+2.35,
                 1.5, m["awning_color"], 4, side)
        if m["awning"]:
            mat = simple_mat(f"v23 awning {m['awning_color']} stripe",
                             PAL[m["awning_color"]], .85, noise_bump=True)
            segs = max(4, int(w//1.0))
            for i in range(segs):
                box(F, "v23 store awning seg", s-w/2+0.5+i*(w/segs),
                    front-math.copysign(0.75,side), F.gz+2.8,
                    w/segs-0.04, 1.5, 0.09,
                    mat if i%2==0 else simple_mat("v23 awning cream",
                    PAL["stucco_white"], .85))
    return len(PLAN["storefronts"])

def build(DIR=(1.0,0.0), PERP=(0.0,1.0), ground_z=2.53):
    F = Frame(DIR, PERP, ground_z)
    rng = random.Random(P.SEED)
    counts = {"towers": build_towers(F, rng),
              "trees": build_trees(F, rng),
              "props": build_props(F, rng),
              "storefronts": build_storefronts(F, rng),
              "objects_total": len(bpy.data.objects),
              "materials_total": len(bpy.data.materials)}
    print("V23 ENV GRAFT", counts, flush=True)
    return counts
