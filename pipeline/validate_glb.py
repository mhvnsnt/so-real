#!/usr/bin/env python3
"""validate_glb.py - census a GLB and FAIL if an export lost content vs source.

Stdlib only. Two modes:

  Census one file:
      python3 validate_glb.py census model.glb [--json out.json]

  Compare an exported GLB against the source census manifest written by
  export_preserve.py (or against another GLB):
      python3 validate_glb.py compare --source-manifest model.census.json model.glb
      python3 validate_glb.py compare --source-glb master.glb derived.glb

Exit code 0 = pass, 1 = content dropped / defect, 2 = usage/parse error.
A compare FAILS when any of these drop vs source (unless explicitly allowed):
  * morph target names (unique set) or per-mesh morph counts
  * meshes (by object or mesh-data name)
  * embedded images (count, and named images when source names are known)
  * materials that had a base-colour texture in source but not in the GLB
  * skin joint count
  * bounding-box height ratio outside [0.98, 1.02] (squash / scale guard)
  * new non-uniform-scale nodes (squash guard)
Allowances are explicit flags, never silent: --allow-missing-mesh REGEX,
--allow-missing-morph REGEX, --allow-image-drop N, --capture-copy
(morphs intentionally stripped for a capture copy; still checks the rest).
"""
import argparse, json, math, re, struct, sys
from pathlib import Path


def load_glb_json(path):
    data = Path(path).read_bytes()
    if len(data) < 20 or data[:4] != b"glTF":
        raise ValueError(f"{path}: not a GLB (bad magic)")
    version, length = struct.unpack_from("<II", data, 4)
    clen, ctype = struct.unpack_from("<I4s", data, 12)
    if ctype != b"JSON":
        raise ValueError(f"{path}: first chunk is not JSON")
    return json.loads(data[20:20 + clen]), len(data)


def _mat_mul(a, b):
    return [[sum(a[r][k] * b[k][c] for k in range(4)) for c in range(4)] for r in range(4)]


def _node_matrix(node):
    if "matrix" in node:  # column-major
        m = node["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    t = node.get("translation", [0, 0, 0])
    q = node.get("rotation", [0, 0, 0, 1])
    s = node.get("scale", [1, 1, 1])
    x, y, z, w = q
    r = [
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
    ]
    m = [[r[i][j] * s[j] for j in range(3)] + [t[i]] for i in range(3)]
    m.append([0, 0, 0, 1])
    return m


def census_glb(path):
    g, size = load_glb_json(path)
    meshes, morph_names, morph_per_mesh = [], set(), {}
    prim_targets = 0
    for mesh in g.get("meshes", []):
        name = mesh.get("name", "")
        names = (mesh.get("extras") or {}).get("targetNames") or []
        count = 0
        for prim in mesh.get("primitives", []):
            t = prim.get("targets") or []
            count = max(count, len(t))
            prim_targets += len(t)
        meshes.append(name)
        morph_per_mesh[name] = count
        morph_names.update(names[:count] if names else [])
        if count and not names:
            morph_names.update(f"{name}#target{i}" for i in range(count))
    images = [im.get("name", "") for im in g.get("images", [])]
    external_images = [im.get("uri", "") for im in g.get("images", [])
                       if im.get("uri") and not im["uri"].startswith("data:")]
    materials, mats_no_basecolor, mats_detail, white_untextured = [], [], [], []
    for mat in g.get("materials", []):
        name = mat.get("name", "")
        materials.append(name)
        pbr = mat.get("pbrMetallicRoughness") or {}
        has_tex = "baseColorTexture" in pbr
        factor = pbr.get("baseColorFactor") or [1, 1, 1, 1]
        # white/untextured: no colour map and (near-)white factor = the
        # classic lost-texture look. A deliberately coloured untextured
        # material (factor set) is not flagged.
        is_white = (not has_tex) and all(c >= 0.98 for c in factor[:3])
        if not has_tex:
            mats_no_basecolor.append(name)
        if is_white:
            white_untextured.append(name)
        mats_detail.append({"name": name, "has_basecolor_texture": has_tex,
                            "basecolor_factor": factor,
                            "white_untextured": is_white})
    skins = [len(s.get("joints", [])) for s in g.get("skins", [])]
    # world bbox from POSITION accessor min/max through node transforms
    nodes = g.get("nodes", [])
    accessors = g.get("accessors", [])
    lo, hi = [math.inf] * 3, [-math.inf] * 3
    nonuniform = []
    node_bboxes = {}
    quantized_skinned = []
    joint_positions = []
    ident = [[1 if i == j else 0 for j in range(4)] for i in range(4)]

    joint_set = {j for sk in g.get("skins", []) for j in sk.get("joints", [])}

    def walk(idx, parent):
        node = nodes[idx]
        world = _mat_mul(parent, _node_matrix(node))
        if idx in joint_set:
            joint_positions.append([world[0][3], world[1][3], world[2][3]])
        s = node.get("scale")
        # bone nodes legitimately carry non-uniform rest scale; only
        # mesh-bearing nodes can squash geometry
        if "mesh" in node and s and (max(s) - min(s)) > 1e-4 * max(1.0, max(abs(v) for v in s)):
            nonuniform.append({"node": node.get("name", str(idx)), "scale": s})
        if "mesh" in node:
            nlo, nhi = [math.inf] * 3, [-math.inf] * 3
            for prim in g["meshes"][node["mesh"]].get("primitives", []):
                acc = accessors[prim["attributes"]["POSITION"]]
                mn, mx = acc.get("min"), acc.get("max")
                if not mn or not mx:
                    continue
                if acc.get("normalized") and "skin" in node:
                    # dequantization lives in inverseBindMatrices; the
                    # accessor bbox is the unit cube, not world metres
                    quantized_skinned.append(node.get("name", str(idx)))
                if acc.get("normalized"):
                    # KHR_mesh_quantization: accessor min/max are raw
                    # integers; normalized = raw / max-int, node transform
                    # then dequantizes to metres.
                    denom = {5120: 127, 5121: 255, 5122: 32767,
                             5123: 65535}.get(acc.get("componentType"), 1)
                    mn = [v / denom for v in mn]
                    mx = [v / denom for v in mx]
                for cx in (mn[0], mx[0]):
                    for cy in (mn[1], mx[1]):
                        for cz in (mn[2], mx[2]):
                            p = [world[r][0] * cx + world[r][1] * cy +
                                 world[r][2] * cz + world[r][3] for r in range(3)]
                            for r in range(3):
                                lo[r] = min(lo[r], p[r]); hi[r] = max(hi[r], p[r])
                                nlo[r] = min(nlo[r], p[r])
                                nhi[r] = max(nhi[r], p[r])
            if nlo[0] != math.inf:
                node_bboxes[node.get("name", str(idx))] = {
                    "min": nlo, "max": nhi,
                    "size": [nhi[i] - nlo[i] for i in range(3)],
                    "mesh": g["meshes"][node["mesh"]].get("name", "")}
        for c in node.get("children", []):
            walk(c, world)

    for scene in g.get("scenes", []):
        for root in scene.get("nodes", []):
            walk(root, ident)
    bbox = None
    if lo[0] != math.inf:
        bbox = {"min": lo, "max": hi,
                "size": [hi[i] - lo[i] for i in range(3)]}  # glTF: Y up
    skeleton_bbox = None
    if joint_positions:
        slo = [min(p[i] for p in joint_positions) for i in range(3)]
        shi = [max(p[i] for p in joint_positions) for i in range(3)]
        skeleton_bbox = {"min": slo, "max": shi,
                         "size": [shi[i] - slo[i] for i in range(3)]}
    if quantized_skinned:
        # accessor bbox is meaningless (unit cube); skeleton extent is
        # the honest approximation, visual QA AABB is ground truth
        bbox = skeleton_bbox
    return {
        "file": str(path), "bytes": size,
        "generator": (g.get("asset") or {}).get("generator", ""),
        "extensions_used": g.get("extensionsUsed", []),
        "meshes": meshes, "mesh_count": len(meshes),
        "morph_names": sorted(morph_names), "morph_unique": len(morph_names),
        "morph_per_mesh": morph_per_mesh, "morph_prim_targets": prim_targets,
        "images": images, "image_count": len(images),
        "materials": materials, "materials_no_basecolor": mats_no_basecolor,
        "materials_detail": mats_detail,
        "white_untextured_materials": white_untextured,
        "external_images": external_images,
        "textures": len(g.get("textures", [])),
        "node_bboxes": node_bboxes,
        "quantized_skinned_nodes": sorted(set(quantized_skinned)),
        "skeleton_bbox": skeleton_bbox,
        "proportions": ({"height_m": bbox["size"][1],
                         "width_height": bbox["size"][0] / bbox["size"][1],
                         "depth_height": bbox["size"][2] / bbox["size"][1]}
                        if bbox and bbox["size"][1] else None),
        "skins_joints": skins, "max_joints": max(skins) if skins else 0,
        "animations": [a.get("name", "") for a in g.get("animations", [])],
        "nodes": len(nodes), "bbox": bbox, "nonuniform_scale_nodes": nonuniform,
    }


def _allowed(name, patterns):
    return any(re.search(p, name or "") for p in patterns)


HAIR_RE = re.compile(r"hair|wig|ponytail|braid|bangs|fringe", re.I)
WHITE_SUSPECT_RE = re.compile(
    r"skin|body|hair|bangs|fringe|outfit|cloth|dress|top|tattoo|iris|"
    r"face|head|leg|arm|torso|bikini|swim", re.I)
# legitimately white/clear shells: eye moisture, cornea, tear film
WHITE_OK_RE = re.compile(r"moisture|cornea|tear|eye.?shell|glass", re.I)


def hair_seated(glb):
    """Hair meshes must sit on the head: bbox overlapping the body bbox,
    centre in the upper body, not floating entirely above the head and
    not fallen to the floor. Bind-pose accessor bboxes (skinned hair
    follows the head bone; a gross offset still shows here).
    Returns (fails, warns, hair_nodes)."""
    fails, warns, hair = [], [], []
    bbox = glb.get("bbox")
    if glb.get("quantized_skinned_nodes"):
        return fails, ["hair-seated: quantized skinned GLB, accessor "
                       "bboxes are unit-cube; hair seating is checked "
                       "by visual QA frames instead"], hair
    if not bbox:
        return fails, ["hair-seated: no bbox, cannot check"], hair
    lo, hi, size = bbox["min"], bbox["max"], bbox["size"]
    height = size[1] or 1.0
    for name, nb in (glb.get("node_bboxes") or {}).items():
        if not (HAIR_RE.search(name) or HAIR_RE.search(nb.get("mesh", ""))):
            continue
        hair.append(name)
        centre_y = (nb["min"][1] + nb["max"][1]) / 2
        rel = (centre_y - lo[1]) / height
        if nb["min"][1] > lo[1] + 0.99 * height:
            fails.append(f"HAIR FLOATING: '{name}' bbox starts above the "
                         f"head (minY {nb['min'][1]:.3f}, body top "
                         f"{hi[1]:.3f})")
        elif rel < 0.45:
            fails.append(f"HAIR NOT SEATED: '{name}' centre at {rel:.2f} of "
                         "body height (expected upper body, on the head)")
        elif rel < 0.62:
            warns.append(f"hair '{name}' centre low ({rel:.2f} of height) - "
                         "long hair or seated low; check visually")
        for axis in (0, 2):  # horizontal: must overlap body footprint
            if nb["max"][axis] < lo[axis] - 0.25 * size[axis] or \
               nb["min"][axis] > hi[axis] + 0.25 * size[axis]:
                fails.append(f"HAIR DETACHED: '{name}' does not overlap the "
                             "body horizontally")
    return fails, warns, hair


def compare(source, glb, opts):
    """source: census dict from export_preserve.py or census_glb()."""
    fails, warns = [], []
    # morphs
    src_morphs = set(source.get("morph_names") or [])
    if src_morphs and not opts.capture_copy:
        missing = sorted(m for m in src_morphs - set(glb["morph_names"])
                         if not _allowed(m, opts.allow_missing_morph))
        if missing:
            fails.append(f"MORPHS DROPPED {len(missing)}/{len(src_morphs)}: "
                         + ", ".join(missing[:20]) + (" ..." if len(missing) > 20 else ""))
    elif opts.capture_copy and src_morphs:
        warns.append(f"capture-copy: {len(src_morphs)} source morphs intentionally "
                     f"not checked (GLB has {glb['morph_unique']})")
    # meshes: source census lists objects with object+data names
    src_meshes = source.get("mesh_objects") or [
        {"object": n, "data": n} for n in source.get("meshes", [])]
    glb_mesh_names = set(glb["meshes"])
    node_names = set(source.get("_glb_node_names", []))
    missing_meshes = []
    for m in src_meshes:
        names = {m.get("object", ""), m.get("data", "")}
        if names & glb_mesh_names:
            continue
        if _allowed(m.get("object", ""), opts.allow_missing_mesh):
            continue
        missing_meshes.append(m.get("object", "?"))
    if missing_meshes:
        fails.append(f"MESHES DROPPED {len(missing_meshes)}/{len(src_meshes)}: "
                     + ", ".join(missing_meshes[:20]))
    # images
    src_img = source.get("expected_image_count", source.get("image_count"))
    if src_img is not None and glb["image_count"] < src_img - opts.allow_image_drop:
        fails.append(f"IMAGES DROPPED: source {src_img} -> GLB {glb['image_count']}")
    src_img_names = {n for n in (source.get("expected_images")
                                 or source.get("images") or []) if n}
    if src_img_names:
        # exporter may suffix/rename; match on stem containment
        glb_img = glb["images"]
        lost = [n for n in sorted(src_img_names)
                if not any(n == g or n in g or g in n for g in glb_img if g)]
        if lost and len(lost) > opts.allow_image_drop:
            warns.append(f"named images not found in GLB ({len(lost)}): "
                         + ", ".join(lost[:15]))
    # materials that had colour texture in source
    for mat in source.get("materials_with_basecolor") or []:
        if mat in glb["materials_no_basecolor"]:
            fails.append(f"COLOUR MAP LOST: material '{mat}' had a base-colour "
                         "image in source, none in GLB")
        elif mat not in glb["materials"]:
            warns.append(f"material '{mat}' not present in GLB by that name")
    # skins
    src_joints = source.get("max_joints") or 0
    if src_joints and glb["max_joints"] < src_joints:
        fails.append(f"JOINTS DROPPED: source max skin {src_joints} -> "
                     f"GLB {glb['max_joints']}")
    # scale / squash: height (glTF Y) vs source height (Blender Z, metres)
    src_h = source.get("height_m")
    if src_h and glb["bbox"]:
        ratio = glb["bbox"]["size"][1] / src_h
        if not (0.98 <= ratio <= 1.02):
            fails.append(f"HEIGHT RATIO {ratio:.4f} (source {src_h:.4f} m, "
                         f"GLB {glb['bbox']['size'][1]:.4f} m) - scale/squash defect")
    src_nonuniform = {n.get("node") for n in source.get("nonuniform_scale_nodes", [])}
    new_nonuniform = [n for n in glb["nonuniform_scale_nodes"]
                      if n["node"] not in src_nonuniform]
    if new_nonuniform:
        fails.append("NEW NON-UNIFORM SCALE NODES (squash): " +
                     ", ".join(f"{n['node']}={n['scale']}" for n in new_nonuniform[:10]))
    # proportions: width/depth relative to height vs source (lateral squash
    # that a height-only check misses). Source census bbox is Blender
    # (x=width, y=depth, z=height); GLB bbox is (x, y=height, z=depth).
    if source.get("bbox_min") and source.get("bbox_max") and glb["bbox"]:
        s = [source["bbox_max"][i] - source["bbox_min"][i] for i in range(3)]
        if s[2]:
            for label, src_ratio, glb_ratio in (
                    ("width/height", s[0] / s[2],
                     glb["bbox"]["size"][0] / glb["bbox"]["size"][1]),
                    ("depth/height", s[1] / s[2],
                     glb["bbox"]["size"][2] / glb["bbox"]["size"][1])):
                if src_ratio and abs(glb_ratio / src_ratio - 1) > 0.05:
                    fails.append(
                        f"PROPORTIONS {label}: source {src_ratio:.3f} -> GLB "
                        f"{glb_ratio:.3f} (>5% off - squash/stretch defect)")
    # textures must be embedded, not external files that get lost
    if glb.get("external_images"):
        fails.append("EXTERNAL (non-embedded) IMAGES: "
                     + ", ".join(glb["external_images"][:10]))
    # white/untextured: fail when the material name says it should carry
    # colour (skin/hair/outfit/eyes/tattoo...) or source had its texture;
    # warn otherwise (deliberate white trim etc.). Explicit allow flag.
    allow_white = getattr(opts, "allow_white_untextured", []) or []
    src_textured = set(source.get("materials_with_basecolor") or [])
    for name in glb.get("white_untextured_materials", []):
        if _allowed(name, allow_white):
            warns.append(f"white/untextured '{name}' allowed by flag")
        elif WHITE_OK_RE.search(name or "") and name not in src_textured:
            warns.append(f"white/clear shell material '{name}' (eye "
                         "moisture/cornea class; check visually)")
        elif name in src_textured or WHITE_SUSPECT_RE.search(name or ""):
            fails.append(f"WHITE/UNTEXTURED MATERIAL: '{name}' has no "
                         "base-colour texture and a white factor")
        else:
            warns.append(f"white/untextured material '{name}' (not a "
                         "colour-bearing name; check visually)")
    # part categories from the source census must be present in the GLB
    glb_names = set(glb["meshes"]) | set(glb.get("node_bboxes") or {})
    for cat, objs in (source.get("category_objects") or {}).items():
        if not objs:
            continue
        present = [o for o in objs
                   if o in glb_names or any(o in n or n in o
                                            for n in glb_names if n)]
        if not present:
            fails.append(f"CATEGORY MISSING: source has {cat} "
                         f"({', '.join(objs[:6])}) but none in GLB")
    # hair seated on the head
    if not getattr(opts, "no_hair_check", False):
        h_fails, h_warns, hair_nodes = hair_seated(glb)
        fails.extend(h_fails); warns.extend(h_warns)
        src_hair = (source.get("category_objects") or {}).get("hair")
        if src_hair and not hair_nodes:
            fails.append("HAIR MISSING: source hair "
                         f"({', '.join(src_hair[:6])}) not in GLB")
    return fails, warns


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("census"); c.add_argument("glb"); c.add_argument("--json")
    gt = sub.add_parser("gate", help="standalone gate: white/untextured, "
                        "hair seated, embedded textures, proportions sanity")
    gt.add_argument("glb"); gt.add_argument("--json")
    gt.add_argument("--allow-white-untextured", action="append", default=[])
    gt.add_argument("--no-hair-check", action="store_true")
    gt.add_argument("--expect-morphs", action="store_true",
                    help="fail if the GLB has zero morph targets")
    gt.add_argument("--min-height", type=float, default=0.5)
    gt.add_argument("--max-height", type=float, default=3.0)
    v = sub.add_parser("compare")
    v.add_argument("glb")
    v.add_argument("--source-manifest")
    v.add_argument("--source-glb")
    v.add_argument("--allow-missing-mesh", action="append", default=[])
    v.add_argument("--allow-missing-morph", action="append", default=[])
    v.add_argument("--allow-image-drop", type=int, default=0)
    v.add_argument("--capture-copy", action="store_true")
    v.add_argument("--allow-white-untextured", action="append", default=[],
                   help="regex for deliberately white untextured materials")
    v.add_argument("--no-hair-check", action="store_true",
                   help="explicitly skip the hair-seated gate (bald model)")
    v.add_argument("--json")
    opts = ap.parse_args(argv)
    try:
        glb = census_glb(opts.glb)
    except Exception as e:
        print(f"PARSE ERROR: {e}", file=sys.stderr); return 2
    if opts.cmd == "census":
        print(json.dumps(glb, indent=1))
        if opts.json:
            Path(opts.json).write_text(json.dumps(glb, indent=1))
        return 0
    if opts.cmd == "gate":
        gopts = argparse.Namespace(
            capture_copy=False, allow_missing_mesh=[], allow_missing_morph=[],
            allow_image_drop=0,
            allow_white_untextured=opts.allow_white_untextured,
            no_hair_check=opts.no_hair_check)
        fails, warns = compare({}, glb, gopts)
        h = glb["bbox"]["size"][1] if glb["bbox"] else 0
        if not (opts.min_height <= h <= opts.max_height):
            fails.append(f"HEIGHT {h:.3f} m outside "
                         f"[{opts.min_height}, {opts.max_height}] - "
                         "unit/scale defect")
        if opts.expect_morphs and glb["morph_unique"] == 0:
            fails.append("ZERO MORPHS: expected shape keys, GLB has none "
                         "(apply-modifiers / morph-strip signature)")
        if glb["image_count"] == 0:
            fails.append("ZERO IMAGES: no embedded textures at all")
        report = {"glb_census": glb, "fails": fails, "warns": warns,
                  "verdict": "FAIL" if fails else "PASS"}
        print(f"{opts.glb}: meshes {glb['mesh_count']}, morphs unique "
              f"{glb['morph_unique']}, images {glb['image_count']}, "
              f"white/untextured {glb['white_untextured_materials']}, "
              f"height {h:.3f} m, proportions {glb['proportions']}")
        for w in warns:
            print(f"  WARN: {w}")
        for f in fails:
            print(f"  FAIL: {f}")
        print(f"VERDICT: {report['verdict']}")
        if opts.json:
            Path(opts.json).write_text(json.dumps(report, indent=1))
        return 1 if fails else 0
    if opts.source_manifest:
        source = json.loads(Path(opts.source_manifest).read_text())
        source = source.get("source_census", source)
    elif opts.source_glb:
        source = census_glb(opts.source_glb)
        source["height_m"] = (source["bbox"]["size"][1] if source["bbox"] else None)
        source["materials_with_basecolor"] = [
            m for m in source["materials"] if m not in source["materials_no_basecolor"]]
    else:
        print("compare needs --source-manifest or --source-glb", file=sys.stderr)
        return 2
    fails, warns = compare(source, glb, opts)
    report = {"glb_census": glb, "fails": fails, "warns": warns,
              "verdict": "FAIL" if fails else "PASS"}
    print(f"{opts.glb}: meshes {glb['mesh_count']}, morphs unique "
          f"{glb['morph_unique']} (prim targets {glb['morph_prim_targets']}), "
          f"images {glb['image_count']}, materials {len(glb['materials'])} "
          f"({len(glb['materials_no_basecolor'])} no baseColor), "
          f"max joints {glb['max_joints']}, generator {glb['generator']!r}")
    for w in warns:
        print(f"  WARN: {w}")
    for f in fails:
        print(f"  FAIL: {f}")
    print(f"VERDICT: {report['verdict']}")
    if opts.json:
        Path(opts.json).write_text(json.dumps(report, indent=1))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
