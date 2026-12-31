#!/usr/bin/env python3
"""Patch scene_v65.py -> scene_v66.py (v66 lane B wiring). Muse Fringe.
Changes only: (1) GTA6 vehicle colours on the 5 scene cars, (2) ped capsule
radius 0.30 authored -> 0.25 standard_female/standard_ped, (3) new CAMMODE
'wired' low across-wet-road diagonal. Trio/quality/panels untouched.
"""
import pathlib
src = pathlib.Path.home() / "workspace/so-real-v65/scene_v65.py"
dst = pathlib.Path(__file__).resolve().parent / "scene_v66.py"
s = src.read_text()

def rep(old, new, n=1):
    global s
    assert s.count(old) == n, f"count {s.count(old)} != {n} for {old[:80]!r}"
    s = s.replace(old, new)

# 1) dup_car gains GTA colour: copy paint material, set linear base colour.
rep("    def dup_car(paint):",
    "    def _gta_linear(rgb_hex):  # #RRGGBB sRGB -> linear (Blender base colour)\n"
    "        _v=[int(rgb_hex[i:i+2],16)/255 for i in (1,3,5)]\n"
    "        return tuple(c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4 for c in _v)\n"
    "    def dup_car(paint, gta_rgb=None, gta_label=''):")
rep("""                    if m and m.name.startswith('Paint'):
                        _alt=bpy.data.materials.get(m.name.rsplit(' ',1)[0]+' '+paint)
                        if _alt: n.data.materials[i]=_alt""",
    """                    if m and m.name.startswith('Paint'):
                        _alt=bpy.data.materials.get(m.name.rsplit(' ',1)[0]+' '+paint)
                        if _alt:
                            _alt=_alt.copy()  # v66 per-car GTA colour, never mutate shared paint
                            if gta_rgb:
                                _bs=_alt.node_tree.nodes.get('Principled BSDF')
                                _lin=_gta_linear(gta_rgb)
                                _f=1.0 if 'Paint 1' in m.name else 0.55  # Paint 2 = darker secondary
                                _bs.inputs['Base Color'].default_value=(_lin[0]*_f,_lin[1]*_f,_lin[2]*_f,1)
                            n.data.materials[i]=_alt""")
# original near-lane car: recolour shipped Carmine paints in place (alts untouched)
rep("    _far=dup_car('Pearl'); TRAFFIC.append(([_far], 13, -1, 4.4))  # v17 far lane ends in frame",
    "    for _m in bpy.data.materials:  # v66 GTA6 colour: bright red 0x12FDE855 #E20606\n"
    "        if _m.name.startswith('Paint') and _m.name.endswith('Carmine') and _m.use_nodes:\n"
    "            _bs=_m.node_tree.nodes.get('Principled BSDF')\n"
    "            _lin=_gta_linear('#E20606'); _f=1.0 if 'Paint 1' in _m.name else 0.55\n"
    "            _bs.inputs['Base Color'].default_value=(_lin[0]*_f,_lin[1]*_f,_lin[2]*_f,1)\n"
    "    print('GTA6WIRE car traffic_near 0x12FDE855 #E20606 bright red',flush=True)\n"
    "    _far=dup_car('Pearl',gta_rgb='#4C75B7',gta_label='0xA7729F46 blue'); TRAFFIC.append(([_far], 13, -1, 4.4))  # v17 far lane ends in frame\n"
    "    print('GTA6WIRE car traffic_far 0xA7729F46 #4C75B7 blue',flush=True)")
rep("    _far2=dup_car('Graphite'); TRAFFIC.append(([_far2], -36, 1, 5.9))  # v17 third mover enters background",
    "    _far2=dup_car('Graphite',gta_rgb='#47783C',gta_label='0x00167241 bright green'); TRAFFIC.append(([_far2], -36, 1, 5.9))  # v17 third mover enters background\n"
    "    print('GTA6WIRE car traffic_near2 0x00167241 #47783C bright green',flush=True)")
rep("    _parked=dup_car('Graphite')\n    _parked2=dup_car('Pearl')",
    "    _parked=dup_car('Graphite',gta_rgb='#86446E',gta_label='0x49F6E197 pink')\n"
    "    _parked2=dup_car('Pearl',gta_rgb='#D78E10',gta_label='0x5C82F7FD yellow')\n"
    "    print('GTA6WIRE car parked 0x49F6E197 #86446E pink parked2 0x5C82F7FD #D78E10 yellow',flush=True)")

# 2) ped capsule radius: authored 0.30 -> GTA6 standard_female Radius /
#    standard_ped PathFindRadius 0.25 (wiring.json trio_mapping)
rep("PED_CAPSULE_R=0.30",
    "PED_CAPSULE_R=0.25  # v66 GTA6 wired: standard_female Radius=standard_ped PathFindRadius=0.25 (was authored 0.30)\n"
    "print('GTA6WIRE ped capsule_r',PED_CAPSULE_R,'standard_female/standard_ped',flush=True)")

# 3) new camera angle 'wired': low front-diagonal across the wet road,
#    trio faces + traffic/parked GTA-colour cars + reflections in one frame.
rep("    elif _cm=='rooftop':",
    "    elif _cm=='wired':  # v66 new angle: low across-wet-road diagonal, faces+cars+reflections\n"
    "        cam.location=(cx+DIR[0]*8.6-PERP[0]*15.2, cy+DIR[1]*8.6-PERP[1]*15.2, surf+2.6)\n"
    "        look=Vector((cx-DIR[0]*3.4-PERP[0]*1.2,cy-DIR[1]*3.4-PERP[1]*1.2,surf+1.0)); cam_data.lens=28\n"
    "    elif _cm=='rooftop':")

dst.write_text(s)
print("wrote", dst, len(s), "bytes; GTA6WIRE lines:", s.count("GTA6WIRE"))
