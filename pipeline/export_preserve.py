#!/usr/bin/env python3
"""export_preserve.py - Blender exporter that does NOT strip the model.

Run inside Blender (never saves the .blend; all repairs are in-memory only):

  blender -b source.blend --factory-startup \
      --python export_preserve.py -- --out model.glb \
      [--manifest model.census.json] [--capture-copy] \
      [--exclude-regex REGEX]... [--no-default-excludes] \
      [--animations actions|nla|none] [--census-only]

Permanent rules enforced here (see ROOT_CAUSE.md for the evidence):
  * export_apply=False ALWAYS. Applying modifiers in the glTF exporter
    strips every shape key to zero (Adri 1464->0, Kiriko 707->0,
    Build-A-Bod 277->0). Morphs are only ever removed by the explicit
    --capture-copy flag, which writes a *_capture.glb and says so.
  * export_morph=True with morph normals; export_skins=True;
    export_def_bones=False and export_leaf_bone=False (never strip bones).
  * Every mesh/curve/armature in every collection is un-hidden and
    un-excluded before export (hair/outfit/eye/tattoo/anatomy collections
    that were viewport-hidden or collection-excluded are the classic
    "missing parts" loss), except an explicit, reported denylist
    (Rigify WGT-/cs_ widgets, collision proxies). Selection-based export
    makes the exported set exactly the reported set.
  * Textures embedded at original resolution (export_image_format=AUTO;
    no WebP resize / meshopt / quantize in the master export - a reduced
    Pages/phone copy is a separate derived file that must pass
    validate_glb.py against this master).
  * Material audit: a Principled BSDF whose Base Color is not fed
    directly by an image texture loses its colour map in glTF export
    (Mae skin/hair, Ryusan, Kiriko Daz graphs). Single-image chains are
    rewired direct in memory; multi-image chains (tattoo/decal layering)
    are reported as defects needing a bake, never silently dropped.
  * Missing/unpacked images, UDIM (TILED) images, hair-curve objects and
    un-applied modifiers are reported as named defects in the manifest.
  * No transform application and no rescale: object/armature scale is
    recorded, non-uniform scale is flagged, and the validator checks the
    GLB height against the source height (squash guard, Megami).
  * After export the GLB is validated against the source census
    (validate_glb.compare); any drop in morphs/meshes/images/colour
    maps/joints/height exits non-zero.
"""
import argparse, json, os, re, sys, time
from pathlib import Path

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_glb  # noqa: E402

DEFAULT_EXCLUDE = r"(^WGT[-_]|^cs_|widget|_coll(ision)?$|physics_coll)"
EXPORTABLE = {"MESH", "CURVE", "ARMATURE", "SURFACE", "FONT", "META"}
# Part categories that must never silently drop. Matched against object
# name AND every collection the object belongs to (Wearables included).
CATEGORIES = {
    "wearables": r"wearable",
    "hair": r"hair|wig|ponytail|braid|bangs|fringe",
    "outfits": r"outfit|cloth|dress|top|bottom|bra|pantie|panty|skirt|"
               r"shirt|pants|shoes|boots|gloves|stocking|bikini|swimsuit",
    "eyes": r"eye|iris|pupil|lash|brow|cornea|sclera",
    "tattoos": r"tattoo|decal|body.?paint|face.?paint",
    "anatomy": r"anatomy|genital|nipple|teeth|tongue|mouth",
}
_CATEGORY_RES = {k: re.compile(v, re.I) for k, v in CATEGORIES.items()}


def object_categories(obj):
    hay = obj.name + " " + " ".join(c.name for c in obj.users_collection)
    return sorted(k for k, rx in _CATEGORY_RES.items() if rx.search(hay))


def upstream_images(socket, seen=None):
    """All image textures feeding a socket, through any node chain."""
    seen = seen or set()
    out = []
    for link in socket.links:
        node = link.from_node
        if node.name in seen:
            continue
        seen.add(node.name)
        if node.type == "TEX_IMAGE" and node.image:
            out.append(node.image.name)
        for inp in node.inputs:
            out.extend(upstream_images(inp, seen))
    return out


def material_audit():
    mats = []
    for mat in bpy.data.materials:
        entry = {"name": mat.name, "users": mat.users, "basecolor": "none",
                 "basecolor_images": [], "all_images": []}
        if mat.use_nodes and mat.node_tree:
            entry["all_images"] = sorted({
                n.image.name for n in mat.node_tree.nodes
                if n.type == "TEX_IMAGE" and n.image})
            for node in mat.node_tree.nodes:
                if node.type != "BSDF_PRINCIPLED":
                    continue
                sock = node.inputs.get("Base Color")
                if sock is None or not sock.links:
                    continue
                src = sock.links[0].from_node
                imgs = sorted(set(upstream_images(sock)))
                entry["basecolor_images"] = imgs
                entry["basecolor"] = ("direct" if src.type == "TEX_IMAGE"
                                      else f"indirect:{src.type}")
                break
        mats.append(entry)
    return mats


def census(exclude_re):
    objects, mesh_objects, morph_names, defects = [], [], set(), []
    lo = Vector((1e18,) * 3); hi = Vector((-1e18,) * 3)
    expected_joints = {}  # armature name -> set of bone names used by meshes
    depsgraph = bpy.context.evaluated_depsgraph_get()
    for obj in bpy.data.objects:
        colls = [c.name for c in obj.users_collection]
        entry = {"name": obj.name, "type": obj.type, "collections": colls,
                 "categories": object_categories(obj),
                 "hide_viewport": obj.hide_viewport,
                 "hide_render": obj.hide_render,
                 "excluded_by_denylist": bool(exclude_re.search(obj.name)),
                 "scale": list(obj.scale),
                 "modifiers": [m.type for m in getattr(obj, "modifiers", [])]}
        if obj.type == "MESH":
            sk = obj.data.shape_keys
            keys = [k.name for k in sk.key_blocks[1:]] if sk else []
            entry["shape_keys"] = len(keys)
            entry["muted_shape_keys"] = (
                [{"key": k.name, "value": k.value}
                 for k in sk.key_blocks[1:] if k.mute] if sk else [])
            if not entry["excluded_by_denylist"]:
                morph_names.update(keys)
                mesh_objects.append({"object": obj.name, "data": obj.data.name,
                                     "categories": entry["categories"],
                                     "collections": colls,
                                     "shape_keys": len(keys),
                                     "verts": len(obj.data.vertices),
                                     "materials": [s.material.name if s.material
                                                   else None
                                                   for s in obj.material_slots]})
                # evaluated (posed/skinned) bbox: raw bound_box misses
                # armature-object scale (Reptilian rig scale 1.493)
                ev = obj.evaluated_get(depsgraph)
                for corner in ev.bound_box:
                    w = ev.matrix_world @ Vector(corner)
                    lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
                arm = next((m.object for m in obj.modifiers
                            if m.type == "ARMATURE" and m.object), None)
                if arm:
                    bones = {b.name for b in arm.data.bones}
                    used = {g.name for g in obj.vertex_groups} & bones
                    expected_joints.setdefault(arm.name, set()).update(used)
            if obj.data.shape_keys and any(
                    m.type not in ("ARMATURE",) for m in obj.modifiers):
                defects.append(f"{obj.name}: shape keys + non-armature "
                               f"modifiers {[m.type for m in obj.modifiers]} "
                               "(modifiers stay un-applied to keep morphs; "
                               "GLB geometry is the un-modified mesh)")
        if obj.type == "CURVES":
            defects.append(f"{obj.name}: hair CURVES object - glTF exporter "
                           "cannot export it; convert to mesh/cards first")
        objects.append(entry)
    images = []
    for img in bpy.data.images:
        path = bpy.path.abspath(img.filepath) if img.filepath else ""
        rec = {"name": img.name, "source": img.source,
               "packed": bool(img.packed_file), "filepath": img.filepath,
               "exists_on_disk": bool(path and os.path.exists(path)),
               "size": list(img.size), "colorspace": img.colorspace_settings.name}
        images.append(rec)
        if img.source == "TILED":
            defects.append(f"image {img.name}: UDIM/TILED - glTF exporter "
                           "does not export UDIM tiles; bake to one tile")
        elif img.source == "FILE" and not rec["packed"] and not rec["exists_on_disk"]:
            defects.append(f"image {img.name}: NOT packed and file missing "
                           f"({img.filepath}) - colour map will be lost")
    mats = material_audit()
    exported_mats = {m for mo in mesh_objects for m in mo["materials"] if m}
    expected_images = sorted({img for m in mats if m["name"] in exported_mats
                              for img in m["all_images"]})
    for m in mats:
        if m["users"] and m["basecolor"].startswith("indirect"):
            defects.append(
                f"material {m['name']}: Base Color fed indirectly "
                f"({m['basecolor']}) from {m['basecolor_images']} - glTF "
                "exporter drops non-direct colour graphs")
    collections = [{"name": c.name, "hide_viewport": c.hide_viewport,
                    "hide_render": c.hide_render,
                    "objects": len(c.objects)}
                   for c in bpy.data.collections]
    height = float(hi.z - lo.z) if mesh_objects else None
    category_objects = {cat: sorted(mo["object"] for mo in mesh_objects
                                    if cat in mo["categories"])
                        for cat in CATEGORIES}
    muted = [{"object": o["name"], **mk} for o in objects
             for mk in o.get("muted_shape_keys", [])]
    for o in objects:
        if o["excluded_by_denylist"] and o["categories"]:
            defects.append(
                f"{o['name']}: categorised {o['categories']} but matched the "
                "exclude denylist - categorised parts are never excluded "
                "silently; rename it or pass --no-default-excludes")
    return {
        "blend": bpy.data.filepath,
        "blender_version": bpy.app.version_string,
        "unit_scale_length": bpy.context.scene.unit_settings.scale_length,
        "objects": objects, "mesh_objects": mesh_objects,
        "mesh_count": len(mesh_objects),
        "morph_names": sorted(morph_names), "morph_unique": len(morph_names),
        "category_objects": category_objects,
        "muted_shape_keys": muted, "muted_shape_key_count": len(muted),
        "images": [i["name"] for i in images if i["source"] != "VIEWER"],
        "image_count": sum(1 for i in images if i["source"] != "VIEWER"),
        "image_records": images,
        "materials": mats,
        "expected_images": expected_images,
        "expected_image_count": len(expected_images),
        "materials_with_basecolor": [m["name"] for m in mats
                                     if m["basecolor_images"]
                                     and m["name"] in exported_mats],
        "expected_joints": {k: len(v) for k, v in expected_joints.items()},
        "max_joints": max((len(v) for v in expected_joints.values()), default=0),
        "height_m": height,
        "bbox_min": list(lo), "bbox_max": list(hi),
        "collections": collections,
        "actions": [a.name for a in bpy.data.actions],
        "defects": defects,
        "nonuniform_scale_nodes": [
            {"node": o["name"], "scale": o["scale"]} for o in objects
            if max(o["scale"]) - min(o["scale"]) > 1e-4],
    }


def unhide_everything(exclude_re):
    def walk(layer_coll):
        layer_coll.exclude = False
        layer_coll.hide_viewport = False
        for child in layer_coll.children:
            walk(child)
    walk(bpy.context.view_layer.layer_collection)
    for coll in bpy.data.collections:
        coll.hide_viewport = False
        coll.hide_render = False
    selected = []
    for obj in bpy.data.objects:
        wanted = obj.type in EXPORTABLE and not exclude_re.search(obj.name)
        obj.hide_viewport = not wanted
        obj.hide_render = not wanted
        try:
            obj.hide_set(not wanted)
        except Exception:
            pass
        obj.select_set(wanted)
        if wanted:
            selected.append(obj.name)
    if selected:
        bpy.context.view_layer.objects.active = bpy.data.objects[selected[0]]
    return selected


def unmute_shape_keys(exclude_re):
    """Muted shape keys are skipped/zeroed by exporters, so a key the
    artist muted (variant/corrective library) vanished from the GLB and
    could never be driven in Godot. Unmute every muted key at value 0.0
    (in memory only): the morph target ships, the rest shape is
    unchanged because zero value contributes no deformation. Keys that
    were live keep their authored value untouched."""
    unmuted = []
    for obj in bpy.data.objects:
        if obj.type != "MESH" or exclude_re.search(obj.name):
            continue
        sk = obj.data.shape_keys
        if not sk:
            continue
        for kb in sk.key_blocks[1:]:  # never Basis
            if kb.mute:
                unmuted.append({"object": obj.name, "key": kb.name,
                                "was_value": kb.value})
                kb.value = 0.0
                kb.mute = False
    return unmuted


def repair_basecolor():
    """Rewire single-image indirect Base Color chains direct (in memory)."""
    repaired = []
    for mat in bpy.data.materials:
        if not (mat.use_nodes and mat.node_tree):
            continue
        for node in mat.node_tree.nodes:
            if node.type != "BSDF_PRINCIPLED":
                continue
            sock = node.inputs.get("Base Color")
            if not sock or not sock.links:
                continue
            if sock.links[0].from_node.type == "TEX_IMAGE":
                continue
            imgs = sorted(set(upstream_images(sock)))
            if len(imgs) != 1:
                continue  # layered graph: needs a bake, reported as defect
            tex = next(n for n in mat.node_tree.nodes
                       if n.type == "TEX_IMAGE" and n.image
                       and n.image.name == imgs[0])
            for link in list(sock.links):
                mat.node_tree.links.remove(link)
            mat.node_tree.links.new(tex.outputs["Color"], sock)
            repaired.append(f"{mat.name}: Base Color rewired direct to {imgs[0]}")
            break
    return repaired


def export_glb(out_path, capture_copy, animations):
    wanted = {
        "filepath": str(out_path), "export_format": "GLB",
        "use_selection": True, "use_visible": False, "use_renderable": False,
        "export_apply": False,               # THE morph-strip switch: off
        "export_morph": not capture_copy,    # only capture copies strip
        "export_morph_normal": True, "export_morph_tangent": False,
        "export_skins": True, "export_def_bones": False,
        "export_leaf_bone": False, "export_all_influences": True,
        "export_rest_position_armature": False,
        "export_yup": True, "export_image_format": "AUTO",
        "export_materials": "EXPORT", "export_texcoords": True,
        "export_normals": True, "export_tangents": False,
        "export_attributes": True, "export_extras": True,
        "export_cameras": False, "export_lights": False,
        "export_draco_mesh_compression_enable": False,
        "export_animations": animations != "none",
        "export_animation_mode": "ACTIONS" if animations == "actions"
                                 else "NLA_TRACKS",
        "export_force_sampling": True, "export_frame_range": False,
        "export_anim_single_armature": False,
        "export_merge_animation": "ACTION",
        "export_optimize_animation_size": False,
        "export_optimize_animation_keep_anim_armature": True,
        "export_optimize_animation_keep_anim_object": True,
    }
    props = {p.identifier for p in
             bpy.ops.export_scene.gltf.get_rna_type().properties}
    kwargs = {k: v for k, v in wanted.items() if k in props}
    skipped = sorted(set(wanted) - props)
    bpy.ops.export_scene.gltf(**kwargs)
    return kwargs, skipped


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--manifest")
    ap.add_argument("--capture-copy", action="store_true",
                    help="explicitly strip morphs; writes *_capture.glb")
    ap.add_argument("--exclude-regex", action="append", default=[])
    ap.add_argument("--no-default-excludes", action="store_true")
    ap.add_argument("--animations", choices=["actions", "nla", "none"],
                    default="nla", help="nla (default, fast, scene clips) | "
                    "actions (every action, slow on big rigs) | none")
    ap.add_argument("--no-repair-basecolor", action="store_true")
    ap.add_argument("--census-only", action="store_true")
    opts = ap.parse_args(argv)

    patterns = ([] if opts.no_default_excludes else [DEFAULT_EXCLUDE]) \
        + opts.exclude_regex
    exclude_re = re.compile("|".join(f"({p})" for p in patterns)) \
        if patterns else re.compile(r"(?!)")

    src = census(exclude_re)
    print(f"SOURCE {src['blend']}: meshes {src['mesh_count']}, morphs "
          f"unique {src['morph_unique']}, images {src['image_count']}, "
          f"max expected joints {src['max_joints']}, height "
          f"{src['height_m']}, defects {len(src['defects'])}")
    for d in src["defects"]:
        print(f"  DEFECT: {d}")
    manifest = {"source_census": src, "capture_copy": opts.capture_copy,
                "exclude_patterns": patterns}
    if opts.census_only:
        if opts.manifest:
            Path(opts.manifest).write_text(json.dumps(manifest, indent=1))
        print("CENSUS-ONLY done")
        return 0
    if not opts.out:
        print("--out is required unless --census-only", file=sys.stderr)
        return 2
    out = Path(opts.out)
    if opts.capture_copy and "_capture" not in out.stem:
        out = out.with_name(out.stem + "_capture" + out.suffix)
    out.parent.mkdir(parents=True, exist_ok=True)

    repaired = [] if opts.no_repair_basecolor else repair_basecolor()
    for r in repaired:
        print(f"  REPAIRED: {r}")
    unmuted = unmute_shape_keys(exclude_re)
    if unmuted:
        print(f"  UNMUTED {len(unmuted)} shape keys at zero value "
              f"(e.g. {unmuted[0]['object']}:{unmuted[0]['key']})")
    selected = unhide_everything(exclude_re)
    print(f"EXPORTING {len(selected)} objects -> {out} "
          f"(capture_copy={opts.capture_copy})")
    kwargs, skipped = export_glb(out, opts.capture_copy, opts.animations)
    manifest.update({"export_kwargs": {k: str(v) for k, v in kwargs.items()},
                     "export_kwargs_unsupported_by_this_blender": skipped,
                     "repaired_basecolor": repaired,
                     "unmuted_shape_keys": unmuted,
                     "selected_objects": selected, "out": str(out)})

    glb = validate_glb.census_glb(str(out))
    vopts = argparse.Namespace(capture_copy=opts.capture_copy,
                               allow_missing_mesh=[], allow_missing_morph=[],
                               allow_image_drop=0)
    fails, warns = validate_glb.compare(src, glb, vopts)
    manifest.update({"glb_census": glb, "fails": fails, "warns": warns,
                     "verdict": "FAIL" if fails else "PASS"})
    print(f"GLB {out}: meshes {glb['mesh_count']}, morphs unique "
          f"{glb['morph_unique']}, images {glb['image_count']}, materials "
          f"{len(glb['materials'])} ({len(glb['materials_no_basecolor'])} "
          f"no baseColor), max joints {glb['max_joints']}")
    for w in warns:
        print(f"  WARN: {w}")
    for f in fails:
        print(f"  FAIL: {f}")
    print(f"VERDICT: {manifest['verdict']}")
    mpath = Path(opts.manifest) if opts.manifest else \
        out.with_suffix(".census.json")
    for attempt in range(30):  # workspace quota flaps under parallel lanes
        try:
            mpath.write_text(json.dumps(manifest, indent=1)); break
        except OSError:
            if attempt == 29: raise
            time.sleep(10)
    print(f"MANIFEST: {mpath}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
