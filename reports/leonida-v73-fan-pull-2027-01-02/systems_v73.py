#!/usr/bin/env python3
"""v73 fan-pull systems, exercised. District data: bridge-mind/leonida (MIT, see fan-mit/).
CC0 props: Poly Haven. No Rockstar assets. — Muse Cape"""
import json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__))

# --- districts parsed from pulled MIT data file (not retyped) ---
src = open(os.path.join(HERE, 'fan-mit/districts.ts')).read()
districts = []
for m in re.finditer(r"id: '(\w+)',\s+name: '([^']+)',\s+rect: \{ x0: (-?\d+), z0: (-?\d+), x1: (-?\d+), z1: (-?\d+) \},\s+style: '(\w+)'", src):
    districts.append({'id': m.group(1), 'name': m.group(2),
                      'rect': [int(m.group(i)) for i in range(3, 7)], 'style': m.group(7)})
assert len(districts) == 6, districts

def district_at(x, z):
    for d in districts:
        x0, z0, x1, z1 = d['rect']
        if x0 <= x <= x1 and z0 <= z <= z1:
            return d['name']
    return 'Leonida countryside / water'

# hero street (Hotel Mar) placed in Vice Beach art-deco district mapping
assert district_at(700, 0) == 'Vice Beach'
assert district_at(100, 0) == 'Downtown'

# --- GPS route between district centres (graph, Dijkstra) ---
centres = {d['id']: ((d['rect'][0]+d['rect'][2])/2, (d['rect'][1]+d['rect'][3])/2) for d in districts}
ids = list(centres)
def dist(a, b): return math.hypot(centres[a][0]-centres[b][0], centres[a][1]-centres[b][1])
# connect each district to its 3 nearest neighbours
adj = {i: [] for i in ids}
for a in ids:
    for b in sorted(ids, key=lambda b: dist(a, b))[1:4]:
        adj[a].append((b, dist(a, b))); adj[b].append((a, dist(a, b)))
import heapq
def route(a, b):
    pq, seen = [(0, a, [a])], {}
    while pq:
        c, n, p = heapq.heappop(pq)
        if n == b: return p, c
        if seen.get(n, 1e18) <= c: continue
        seen[n] = c
        for nb, w in adj[n]: heapq.heappush(pq, (c+w, nb, p+[nb]))
path, metres = route('viceBeach', 'grassrivers')
assert path[0] == 'viceBeach' and path[-1] == 'grassrivers' and metres > 0

# --- day/night neon schedule (24-min cycle pattern from fan DayNight, own impl) ---
def neon_on(hour):  # show clock hour 0-24
    return hour >= 18.5 or hour < 6.5
assert neon_on(21) and not neon_on(12)

# --- CC0 props: parse pulled glTF, count meshes, place on hero street ---
props = []
for name in ['fire_hydrant', 'metal_trash_can', 'concrete_road_barrier']:
    g = json.load(open(os.path.join(HERE, 'assets/cc0', name, f'{name}_1k.gltf')))
    files = [f for f in os.listdir(os.path.join(HERE, 'assets/cc0', name))]
    props.append({'name': name, 'meshes': len(g.get('meshes', [])),
                  'materials': len(g.get('materials', [])), 'files_on_disk': len(files),
                  'license': 'CC0 (Poly Haven)', 'placement': 'hero street sidewalk/curb'})
assert all(p['meshes'] > 0 for p in props)

# --- landmarks/shops pulled counts ---
lm = open(os.path.join(HERE, 'fan-mit/landmarks.ts')).read()
landmarks = re.findall(r"name: '([^']+)'", lm)
out = {'districts': districts, 'gps_viceBeach_to_grassrivers': {'path': path, 'metres': round(metres)},
       'neon_schedule': {'on_at_21h': neon_on(21), 'on_at_12h': neon_on(12)},
       'cc0_props': props, 'landmarks_pulled': landmarks,
       'catalog_only': [
           {'name': 'lmdatech/gta6-leonida-atlas', 'license': 'AGPL-3.0', 'use': 'catalog/reference, 5862 places claimed upstream, not vendored'},
           {'name': 'LeonidaMP/multimap', 'license': 'AGPL-3.0', 'use': 'catalog: FiveM/GTA map -> LeonidaMP converter, 76 files inspected'},
           {'name': 'Project Vice (Dark Space)', 'license': 'none / removed Mar 2025 after Take-Two claim', 'use': 'NOT pulled - downloads removed by author'}],
       'extracted_gta6_meshes': 0, 'extracted_gta6_clips': 0}
json.dump(out, open(os.path.join(HERE, 'wiring.json'), 'w'), indent=1)
print('districts', len(districts), [d['name'] for d in districts])
print('gps', path, round(metres), 'm')
print('props', [(p['name'], p['meshes'], 'meshes') for p in props])
print('landmarks', len(landmarks))
print('ALL GATES PASS')
