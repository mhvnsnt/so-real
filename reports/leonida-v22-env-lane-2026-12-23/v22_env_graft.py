"""Leonida v22 ENV graft (bpy) — call inside other agent's scene.py
after traffic dup_car block + street geometry:
    import v22_env_graft; v22_env_graft.build(DIR, PERP, ground_z=2.53)
TIME env var day|dusk|night selects variant. Traffic paint: recolors
Paint* materials per TRAFFIC order (near/far/third) + parked roots if
passed. Storefront depth modules in s/perp street frame.
— Muse Cape (v22-env lane)
"""
import math, os
import bpy
from v22_env_planner import build_plan, PALETTE

def _mat(name, rgb, rough=0.6, metallic=0.0, emission=0.0, coat=0.0):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes=True
    b=m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value=(*rgb,1)
    b.inputs["Roughness"].default_value=rough
    b.inputs["Metallic"].default_value=metallic
    if coat:
        b.inputs["Coat Weight"].default_value=coat
        b.inputs["Coat Roughness"].default_value=0.05
    if emission:
        b.inputs["Emission Color"].default_value=(*rgb,1)
        b.inputs["Emission Strength"].default_value=emission
    return m

def _box(name, loc, dim, mat, rz):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o=bpy.context.object; o.name=name; o.dimensions=dim
    o.rotation_euler=(0,0,rz); o.data.materials.append(mat)
    return o

def apply_traffic_paints(traffic_roots, parked_roots=()):
    """traffic_roots in v21 TRAFFIC order; parked after. Recolor copies
    of Paint materials only; glass/tyres/brake untouched (their shader)."""
    plan=build_plan(); slots=plan["traffic_paints"]
    roots=list(traffic_roots)+list(parked_roots)
    done=0
    for root,slot in zip(roots,slots):
        paint=_mat(slot["material_name"], slot["rgb"], rough=0.34,
                   metallic=0.85, coat=1.0)
        for o in root.children_recursive:
            if o.type!='MESH' or not o.data.materials: continue
            if any(m and m.name.startswith('Paint') for m in o.data.materials):
                o.data=o.data.copy()
                for i,m in enumerate(o.data.materials):
                    if m and m.name.startswith('Paint'):
                        o.data.materials[i]=paint; done+=1
        print('V22PAINT',slot["slot"],slot["was"],'->',slot["paint"],flush=True)
    return done

def apply_time_variant(name=None):
    plan=build_plan(); v=plan["time_variants"][name or os.environ.get('TIME','day')]
    sc=bpy.context.scene
    sun=bpy.data.objects.get('sun')
    if sun:
        sun.data.energy=v["sun_energy"]; sun.data.color=v["sun_color"]
        sun.rotation_euler=(math.radians(90-v["sun_elev_deg"]),0,math.radians(35))
    if sc.world and sc.world.use_nodes:
        bg=sc.world.node_tree.nodes.get("Background")
        if bg: bg.inputs[1].default_value=v["hdri_strength"]
    sc.view_settings.exposure=v["exposure"]
    print('V22TIME',name or os.environ.get('TIME','day'),v,flush=True)
    return v

def build(DIR, PERP, ground_z=2.53, traffic_roots=(), parked_roots=()):
    plan=build_plan(); variant=apply_time_variant()
    rz=math.atan2(DIR[1],DIR[0])
    def at(s,perp,z):
        return (DIR[0]*s+PERP[0]*perp, DIR[1]*s+PERP[1]*perp, z)
    glass=_mat("v22 storefront glass",(0.05,0.10,0.14),rough=0.08,coat=1.0)
    frame=_mat("v22 mullion frame",(0.08,0.08,0.09),rough=0.4,metallic=0.7)
    n=0
    for sf in plan["storefronts"]:
        side,perp=sf["side"],sf["perp"]; rec=sf["recess_m"]
        glow=_mat(f"v22 interior {sf['sign_color']}",PALETTE[sf["sign_color"]],
                  rough=0.9,emission=variant["interior_glow"])
        # recessed interior glow box behind glass plane
        _box("v22 store interior",at(sf["s"],perp+side*rec,ground_z+sf["glass_h"]/2),
             (sf["w"],0.15,sf["glass_h"]),glow,rz)
        _box("v22 store glass",at(sf["s"],perp,ground_z+sf["glass_h"]/2),
             (sf["w"],0.06,sf["glass_h"]),glass,rz)
        for i in range(sf["mullions"]+1):
            ms=sf["s"]-sf["w"]/2+sf["w"]*i/sf["mullions"]
            _box("v22 mullion",at(ms,perp-side*0.05,ground_z+sf["glass_h"]/2),
                 (0.07,0.07,sf["glass_h"]),frame,rz)
        sign=_mat(f"v22 sign {sf['sign_color']}",PALETTE[sf["sign_color"]],
                  rough=0.5,emission=variant["sign_emissive"])
        _box("v22 sign band",at(sf["s"],perp-side*0.12,ground_z+sf["glass_h"]+0.45),
             (sf["w"]*0.92,0.18,0.7),sign,rz)
        if sf["awning"]:
            awn=_mat(f"v22 awning {sf['awning_color']}",PALETTE[sf["awning_color"]],rough=0.85)
            o=_box("v22 awning",at(sf["s"],perp-side*0.65,ground_z+sf["glass_h"]-0.15),
                   (sf["w"]*0.95,1.3,0.06),awn,rz)
            o.rotation_euler=(math.radians(18)*side,0,rz)
        _box("v22 threshold",at(sf["s"],perp-side*sf["threshold_m"]/2,ground_z+0.03),
             (sf["w"]*0.6,sf["threshold_m"],0.06),frame,rz)
        n+=1
    painted=apply_traffic_paints(traffic_roots,parked_roots) if traffic_roots else 0
    print('V22ENV storefronts',n,'painted_meshes',painted,flush=True)
    return {"storefronts":n,"painted_meshes":painted}
