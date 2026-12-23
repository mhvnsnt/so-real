"""Leonida v19 ENV graft — bpy builder, meet-in-the-middle interface.

Their end (v18 scene.py, 1e75506): character/rig/camera/real assets.
Our end (this file): horizon skyline + trees beyond palms + saturated
color/density treatment, grafted onto their street frame.

Usage inside their scene.py, after street geometry exists:
    import v19_env_graft
    v19_env_graft.build(origin=(ox, oy, oz), heading_deg=ROAD_HEADING_DEG,
                        ground_z=2.53)
Coordinates in the plan are (s along-street, perp across-street) metres,
matching their v16 _street_box(s_off, perp_off, ...) convention.
Materials are Principled with the planner palette; skyline windows use
an emissive brick/window-grid shader so towers read at distance without
texture memory (their v17/v18 OOM texcap defect: 320-512px caps).
Full-2K texture treatment for near facades runs on the free-GPU path
(v19_render_colab.py), TEXCAP uniform 2048 — never mixed caps again.
— Muse Cape (v19-env lane)
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v19_env_planner import PALETTE, build_plan  # noqa: E402

import bpy  # noqa: E402  (only imported inside Blender)


def _mat(name, color_key, rough=0.85, emissive=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    rgb = PALETTE[color_key]
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    if emissive:
        bsdf.inputs["Emission Color"].default_value = (*rgb, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emissive
    return m


def _window_mat(name, color_key, emissive):
    """Facade color + procedural window grid (no texture memory)."""
    m = _mat(name, color_key, rough=0.7)
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexCoord")
    brick = nt.nodes.new("ShaderNodeTexBrick")
    brick.inputs["Scale"].default_value = 6.0
    brick.inputs["Mortar Size"].default_value = 0.06
    brick.inputs["Color1"].default_value = (*PALETTE[color_key], 1.0)
    brick.inputs["Color2"].default_value = (0.10, 0.16, 0.24, 1.0)  # glass
    nt.links.new(tex.outputs["Object"], brick.inputs["Vector"])
    nt.links.new(brick.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Emission Color"].default_value = (1.0, 0.85, 0.55, 1.0)
    bsdf.inputs["Emission Strength"].default_value = emissive * 0.35
    return m


class Frame:
    def __init__(self, origin, heading_deg, ground_z):
        self.ox, self.oy = origin[0], origin[1]
        self.gz = ground_z
        th = math.radians(heading_deg)
        self.ux, self.uy = math.cos(th), math.sin(th)      # along street
        self.vx, self.vy = -math.sin(th), math.cos(th)     # across street
        self.heading = heading_deg

    def pos(self, s, perp, z):
        return (self.ox + s * self.ux + perp * self.vx,
                self.oy + s * self.uy + perp * self.vy, z)


def _box(frame, name, s, perp, z_base, w, d, h, mat):
    bpy.ops.mesh.primitive_cube_add(
        location=frame.pos(s, perp, z_base + h / 2.0))
    ob = bpy.context.active_object
    ob.name = name
    ob.dimensions = (w, d, h)
    ob.rotation_euler[2] = math.radians(frame.heading)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat:
        ob.data.materials.append(mat)
    return ob


def _cyl(frame, name, s, perp, z_base, radius, h, mat, verts=10):
    bpy.ops.mesh.primitive_cylinder_add(
        vertices=verts, radius=radius, depth=h,
        location=frame.pos(s, perp, z_base + h / 2.0))
    ob = bpy.context.active_object
    ob.name = name
    if mat:
        ob.data.materials.append(mat)
    return ob


def _canopy(frame, name, s, perp, z, radius, mat):
    bpy.ops.mesh.primitive_ico_sphere_add(
        subdivisions=2, radius=radius, location=frame.pos(s, perp, z))
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = (1.0, 1.0, 0.72)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    bpy.ops.object.shade_smooth()
    if mat:
        ob.data.materials.append(mat)
    return ob


def build(origin=(0.0, 0.0, 0.0), heading_deg=0.0, ground_z=2.53,
          plan=None):
    plan = plan or build_plan()
    fr = Frame(origin, heading_deg, ground_z)
    trunk = _mat("v19_trunk", "terracotta", rough=0.95)
    made = {"skyline_towers": 0, "street_trees": 0, "density_props": 0}

    for i, t in enumerate(plan["skyline"]):
        mat = _window_mat(f"v19_sky_{t['color']}_{t['ring']}",
                          t["color"], t["window_emissive"])
        _box(fr, f"v19_skyline_{i:03d}", t["s"], t["perp"], fr.gz,
             t["w"], t["d"], t["h"], mat)
        made["skyline_towers"] += 1

    for i, t in enumerate(plan["trees"]):
        sc = t["scale"]
        _cyl(fr, f"v19_tree_{t['species']}_{i:02d}_trunk", t["s"], t["perp"],
             fr.gz, 0.16 * sc, t["trunk_h"] * sc, trunk)
        leaf = _mat(f"v19_leaf_{t['color']}", t["color"], rough=0.95)
        _canopy(fr, f"v19_tree_{t['species']}_{i:02d}_canopy", t["s"],
                t["perp"], fr.gz + (t["trunk_h"] + t["canopy_r"] * 0.55) * sc,
                t["canopy_r"] * sc, leaf)
        made["street_trees"] += 1

    for i, p in enumerate(plan["props"]):
        mat = _mat(f"v19_prop_{p['color']}", p["color"], rough=0.6,
                   emissive=p.get("emissive", 0.0))
        k = p["kind"]
        if k == "awning":
            _box(fr, f"v19_awning_{i:03d}", p["s"], p["perp"],
                 fr.gz + p["h"], p["w"], p["d"], 0.12, mat)
        elif k == "planter":
            _box(fr, f"v19_planter_{i:03d}", p["s"], p["perp"], fr.gz,
                 1.4, 0.7, 0.55, mat)
            _canopy(fr, f"v19_planter_{i:03d}_plant", p["s"], p["perp"],
                    fr.gz + 0.85, 0.55,
                    _mat("v19_leaf_palm_green", "palm_green", rough=0.95))
        elif k == "bench":
            _box(fr, f"v19_bench_{i:03d}", p["s"], p["perp"], fr.gz + 0.42,
                 1.9, 0.55, 0.10, mat)
        elif k == "bike_rack":
            _cyl(fr, f"v19_bikerack_{i:03d}", p["s"], p["perp"], fr.gz,
                 0.45, 0.8, mat, verts=12)
        elif k == "bus_stop":
            _box(fr, f"v19_busstop_{i:03d}_roof", p["s"], p["perp"],
                 fr.gz + 2.5, 4.2, 1.5, 0.12, mat)
            _box(fr, f"v19_busstop_{i:03d}_bench", p["s"], p["perp"],
                 fr.gz + 0.45, 3.6, 0.5, 0.10, mat)
        elif k == "sign_block":
            _box(fr, f"v19_sign_{i:03d}", p["s"], p["perp"],
                 fr.gz + p["h"], 3.2, 0.25, 0.9, mat)
        made["density_props"] += 1

    print("V19 ENV GRAFT", made, flush=True)
    return made
