import bpy, numpy as np, math, os, sys, time
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

MODE = 'sim'
for m in ('render','stills'):
    if '--'+m in sys.argv: MODE = m
OUTDIR = '/home/hatch/workspace/3d-show-casting/pond-personality'
FRAMES = os.path.join(OUTDIR, 'frames')
os.makedirs(FRAMES, exist_ok=True)
FPS = 12.0
NFRAMES = 180  # 15s native-fps personality + string tension
if '--frames' in sys.argv: NFRAMES = int(sys.argv[sys.argv.index('--frames')+1])
# ---- fabric presets: friction is Coulomb tangential keep-factor per contact
# substep (1.0 = frictionless slide, 0 = glued). rest_hug = pull back to rest
# shape while in contact (the sticky/glue term; 0 for real fabric, only the
# sticky preset keeps it). thickness = skin offset the collision layer holds.
PRESETS = {
 # friction_keep: tangential slide kept (1=frictionless,0=glued); stretch_limit: max edge strain before hard strain-limiting (fabric never tears in-panel); tear_strain: seam stitch break threshold (seams only); bend/compress govern bunch/ball/wrinkle
 'swim':   dict(friction_keep=0.90, rest_hug=0.0, memory=0.0, stretch=0.94, compress=0.78, bend=0.68, pretension=1.00, strap_pretension=0.90, thickness_scale=1.0, stretch_limit=1.75, tear_strain=2.2, color=(0.05,0.65,0.25)),
 'cotton': dict(friction_keep=0.75, rest_hug=0.0, memory=0.0, stretch=0.98, compress=0.55, bend=0.35, pretension=0.99, strap_pretension=0.94, thickness_scale=1.3, stretch_limit=1.18, tear_strain=1.9, color=(0.92,0.88,0.45)),
 'satin':  dict(friction_keep=0.97, rest_hug=0.0, memory=0.0, stretch=0.95, compress=0.40, bend=0.18, pretension=0.98, strap_pretension=0.92, thickness_scale=0.8, stretch_limit=1.22, tear_strain=1.8, color=(0.75,0.15,0.35)),
 'denim':  dict(friction_keep=0.70, rest_hug=0.0, memory=0.0, stretch=0.995, compress=0.70, bend=0.65, pretension=0.995, strap_pretension=0.97, thickness_scale=1.8, stretch_limit=1.08, tear_strain=2.6, color=(0.10,0.20,0.55)),
 'leather':dict(friction_keep=0.72, rest_hug=0.0, memory=0.0, stretch=0.99, compress=0.65, bend=0.60, pretension=0.99, strap_pretension=0.95, thickness_scale=1.6, stretch_limit=1.12, tear_strain=2.8, color=(0.35,0.18,0.08)),
 'mesh':   dict(friction_keep=0.82, rest_hug=0.0, memory=0.0, stretch=0.92, compress=0.35, bend=0.22, pretension=0.95, strap_pretension=0.88, thickness_scale=0.7, stretch_limit=1.55, tear_strain=1.7, color=(0.15,0.15,0.18)),
 'latex':  dict(friction_keep=0.88, rest_hug=0.0, memory=0.0, stretch=0.90, compress=0.50, bend=0.30, pretension=0.88, strap_pretension=0.80, thickness_scale=0.9, stretch_limit=1.80, tear_strain=2.4, color=(0.85,0.05,0.10)),
 'sticky': dict(friction_keep=0.30, rest_hug=0.030, memory=0.0004, stretch=0.94, compress=0.45, bend=0.40, pretension=0.93, strap_pretension=0.84, thickness_scale=1.0, stretch_limit=1.60, tear_strain=2.0, color=(0.55,0.25,0.85)),
}
PRESET_NAME = 'swim'
if '--preset' in sys.argv: PRESET_NAME = sys.argv[sys.argv.index('--preset')+1]
FAB = PRESETS[PRESET_NAME]
print('PRESET', PRESET_NAME, FAB, flush=True)

bpy.ops.wm.open_mainfile(filepath='/home/hatch/workspace/3d-show-casting/pond-bikini-topfix/work/pond-bikini-topfix-bob.blend')
sc = bpy.context.scene
for o in bpy.data.objects:
    if 'body-hide' in o.name:
        o.hide_render = True; o.hide_viewport = True

PIECES = ['Pond bikini cup L (shell fit)','Pond bikini cup R (shell fit)',
 'Pond bikini front panel (shell fit)','Pond cup side strap L','Pond cup side strap R',
 'Pond halter strap L','Pond halter strap R','Pond hip V strap L','Pond hip V strap R',
 'Pond thong back strip (shell fit)','Pond thong under strip',
 'Pond underband string center+side ties','Pond underbust band front center']
# target skin clearance per piece (flush seating)
CLEAR = {nm: 0.0035 for nm in PIECES}
for nm in PIECES[:3] + ['Pond thong back strip (shell fit)']:
    CLEAR[nm] = 0.005
objs = [bpy.data.objects[n] for n in PIECES]
starts, counts = [], []
pos_list, edge_list = [], []
off = 0
for o in objs:
    n = len(o.data.vertices); starts.append(off); counts.append(n)
    arr = np.empty(n*3, dtype=np.float64)
    o.data.vertices.foreach_get('co', arr)
    pos_list.append(arr.reshape(n,3))
    e = np.empty(len(o.data.edges)*2, dtype=np.int64)
    o.data.edges.foreach_get('vertices', e)
    edge_list.append(e.reshape(-1,2) + off)
    off += n
rest_raw = np.vstack(pos_list)
edges = np.vstack(edge_list)
piece_id = np.concatenate([np.full(c, i) for i, c in enumerate(counts)])
N = len(rest_raw)
print('PARTICLES', N, 'EDGES', len(edges), flush=True)

# ---- body BVH + seat every piece flush on skin (smoothed normal shift,
# preserves piece shape/thickness, removes authored floating gap) ----
body = bpy.data.objects['tsuyu']
dg = bpy.context.evaluated_depsgraph_get()
bev = body.evaluated_get(dg)
bmesh = bev.to_mesh()
bverts = [bev.matrix_world @ v.co for v in bmesh.vertices]
bpolys = [tuple(p.vertices) for p in bmesh.polygons]
bvh = BVHTree.FromPolygons(bverts, bpolys)

rest = rest_raw.copy()
# reroute halter top segment behind neck (authored path hooks forward at
# neck front = floating strings owner flagged); blend by height, then seat
for nm in ('Pond halter strap L','Pond halter strap R'):
    i = PIECES.index(nm); s0,c0 = starts[i],counts[i]
    p = rest[s0:s0+c0]
    u = np.clip((p[:,2]-3.18)/0.27, 0, 1); u = u*u*(3-2*u)
    p[:,1] += u * (0.16 - p[:,1]) * 0.92   # pull to back of neck
    p[:,0] *= (1 - 0.55*u)                  # converge to center back knot
    rest[s0:s0+c0] = p
for i, nm in enumerate(PIECES):
    s, c = starts[i], counts[i]
    p = rest[s:s+c].copy()
    delta = np.zeros_like(p)
    for j, v in enumerate(p):
        loc, nrm, idx, dist = bvh.find_nearest(Vector(v))
        if loc is not None and dist > CLEAR[nm]:
            delta[j] = np.array(nrm) * (CLEAR[nm] - dist)
    # laplacian-smooth the shift over piece edges so tubes/shells keep form
    pe = edges[(piece_id[edges[:,0]] == i)] - s
    for _ in range(6):
        acc = np.zeros_like(delta); cnt = np.zeros(c)
        np.add.at(acc, pe[:,0], delta[pe[:,1]]); np.add.at(cnt, pe[:,0], 1)
        np.add.at(acc, pe[:,1], delta[pe[:,0]]); np.add.at(cnt, pe[:,1], 1)
        avg = acc / np.maximum(cnt,1)[:,None]
        delta = 0.45*delta + 0.55*avg
    rest[s:s+c] = p + delta
    d = np.array([bvh.find_nearest(Vector(v))[3] for v in rest[s:s+c:7]])
    print(f'SEAT {nm} shift_med {np.median(np.linalg.norm(delta,axis=1))*1000:.0f}mm '
          f'dist_mm med={np.median(d)*1000:.0f} p90={np.percentile(d,90)*1000:.0f}', flush=True)

# ---- stitches between connected pieces ----
def stitch(a, b, maxd=0.030):
    ia, ib = PIECES.index(a), PIECES.index(b)
    pa = rest[starts[ia]:starts[ia]+counts[ia]]
    kd = KDTree(counts[ib])
    for j, p in enumerate(rest[starts[ib]:starts[ib]+counts[ib]]):
        kd.insert(Vector(p), j)
    kd.balance()
    pairs = []
    for i, p in enumerate(pa):
        co, j, d = kd.find(Vector(p))
        if d < maxd:
            pairs.append((starts[ia]+i, starts[ib]+j))
    return pairs

STITCH_DEFS = [
 ('Pond bikini front panel (shell fit)','Pond hip V strap L'),
 ('Pond bikini front panel (shell fit)','Pond hip V strap R'),
 ('Pond bikini front panel (shell fit)','Pond thong under strip'),
 ('Pond thong under strip','Pond thong back strip (shell fit)'),
 ('Pond thong back strip (shell fit)','Pond hip V strap L'),
 ('Pond thong back strip (shell fit)','Pond hip V strap R'),
 ('Pond bikini cup L (shell fit)','Pond halter strap L'),
 ('Pond bikini cup R (shell fit)','Pond halter strap R'),
 ('Pond bikini cup L (shell fit)','Pond cup side strap L'),
 ('Pond bikini cup R (shell fit)','Pond cup side strap R'),
 ('Pond bikini cup L (shell fit)','Pond underband string center+side ties'),
 ('Pond bikini cup R (shell fit)','Pond underband string center+side ties'),
 ('Pond bikini cup L (shell fit)','Pond underbust band front center'),
 ('Pond bikini cup R (shell fit)','Pond underbust band front center'),
 ('Pond cup side strap L','Pond underband string center+side ties'),
 ('Pond cup side strap R','Pond underband string center+side ties'),
 ('Pond underbust band front center','Pond underband string center+side ties'),
]
stitches, stitch_group = [], []
for gi, (a, b) in enumerate(STITCH_DEFS):
    ps = stitch(a, b)
    stitches += ps; stitch_group += [gi]*len(ps)
    print('STITCH', a, '<->', b, len(ps), flush=True)
stitches = np.array(stitches, dtype=np.int64)
stitch_group = np.array(stitch_group)
stitch_rest = np.linalg.norm(rest[stitches[:,0]] - rest[stitches[:,1]], axis=1)
stitch_alive = np.ones(len(stitches), dtype=bool)
TEAR_GROUP = 1

# ---- pins: ONLY tiny knot clusters at back ties (v1 pinned whole strap
# runs at floating authored positions = floating strings) ----
pin = np.zeros(N, dtype=bool)
anchor_mask = np.zeros(N, dtype=bool)
anchor_slack = np.full(N, 0.010)
def pin_cluster(piece, center, radius=0.035):
    i = PIECES.index(piece); s = starts[i]
    p = rest[s:s+counts[i]]
    m = np.linalg.norm(p - np.array(center), axis=1) < radius
    anchor_mask[s:s+counts[i]] |= m  # soft knot tether, never hard pin
    print('PIN', piece, int(m.sum()), flush=True)
    return m
def backmost(piece):
    i = PIECES.index(piece); s = starts[i]
    p = rest[s:s+counts[i]]
    return p[np.argmax(p[:,1])]
for nm in ('Pond halter strap L','Pond halter strap R'):
    i = PIECES.index(nm); s0 = starts[i]
    _c = backmost(nm)
    m = np.linalg.norm(rest[s0:s0+counts[i]]-_c,axis=1) < 0.045
    anchor_mask[s0:s0+counts[i]] |= m
    print('ANCHOR halter KNOT only', nm, int(m.sum()), flush=True)
pin_cluster('Pond cup side strap L', backmost('Pond cup side strap L'))
pin_cluster('Pond cup side strap R', backmost('Pond cup side strap R'))
pin_cluster('Pond underband string center+side ties', backmost('Pond underband string center+side ties'))
pin_cluster('Pond hip V strap L', backmost('Pond hip V strap L'))
pin_cluster('Pond hip V strap R', backmost('Pond hip V strap R'))
# SLACK long-range tethers (LRA): seam/knot anchors are FREE within slack
# radius - stretch/slide/tension propagation unimpeded - and only resist
# beyond slack so garment cannot fall off. Panel + hip strings have NO
# anchors at all: pulling front elongates/slides strings to the knots.
def anchor(piece, cond_fn, label, slack=0.010):
    i = PIECES.index(piece); s0 = starts[i]; pp = rest[s0:s0+counts[i]]
    m = cond_fn(pp); anchor_mask[s0:s0+counts[i]] |= m
    idx=np.where(m)[0]+s0
    anchor_slack[idx]=slack
    print('ANCHOR slack', label, int(m.sum()), 'slack', slack, flush=True)
anchor('Pond underbust band front center', lambda pp: np.ones(len(pp),bool), 'underbust band')
anchor('Pond underband string center+side ties', lambda pp: (np.abs(pp[:,0])<0.12)&(pp[:,1]<-0.38), 'underband center')
anchor('Pond bikini cup L (shell fit)', lambda pp: pp[:,2] < np.percentile(pp[:,2],10), 'cup L bottom channel')
anchor('Pond bikini cup R (shell fit)', lambda pp: pp[:,2] < np.percentile(pp[:,2],10), 'cup R bottom channel')
anchor('Pond thong back strip (shell fit)', lambda pp: pp[:,2] > np.percentile(pp[:,2],90), 'back strip top')
anchor('Pond thong under strip', lambda pp: np.abs(pp[:,1]-np.median(pp[:,1]))<0.05, 'under strip center')
anchor('Pond hip V strap L', lambda pp: pp[:,1] < np.percentile(pp[:,1],18), 'free hip strap L front', 0.025)
anchor('Pond hip V strap R', lambda pp: pp[:,1] < np.percentile(pp[:,1],18), 'free hip strap R front', 0.025)
anchor('Pond bikini front panel (shell fit)', lambda pp: (pp[:,2]>np.percentile(pp[:,2],88))&(np.abs(pp[:,0])>0.09), 'free panel top corners', 0.012)
anchor('Pond bikini front panel (shell fit)', lambda pp: (np.abs(pp[:,0])>np.percentile(np.abs(pp[:,0]),92))&(pp[:,2]>np.percentile(pp[:,2],55)), 'free panel side seams', 0.012)
anchor('Pond bikini cup L (shell fit)', lambda pp: pp[:,2] > np.percentile(pp[:,2],94), 'free cup L apex', 0.012)
anchor('Pond bikini cup R (shell fit)', lambda pp: pp[:,2] > np.percentile(pp[:,2],94), 'free cup R apex', 0.012)
anchor('Pond bikini cup L (shell fit)', lambda pp: pp[:,0] < np.percentile(pp[:,0],8), 'free cup L outer', 0.012)
anchor('Pond bikini cup R (shell fit)', lambda pp: pp[:,0] > np.percentile(pp[:,0],92), 'free cup R outer', 0.012)
anchor('Pond halter strap L', lambda pp: pp[:,1]>0.08, 'halter L behind neck', 0.015)
anchor('Pond halter strap R', lambda pp: pp[:,1]>0.08, 'halter R behind neck', 0.015)
anchor('Pond cup side strap L', lambda pp: pp[:,1]>0.08, 'side strap L back', 0.015)
anchor('Pond cup side strap R', lambda pp: pp[:,1]>0.08, 'side strap R back', 0.015)
anchor('Pond underband string center+side ties', lambda pp: np.abs(pp[:,0])>0.355, 'underband side ties', 0.015)
anchor('Pond hip V strap L', lambda pp: pp[:,0]<-0.335, 'free hip L side', 0.02)
anchor('Pond hip V strap R', lambda pp: pp[:,0]>0.335, 'free hip R side', 0.02)
print('ANCHOR total slack-tether verts', int(anchor_mask.sum()), '/', N, flush=True)
halter_only = np.zeros(N, dtype=bool)
for nm in ('Pond halter strap L','Pond halter strap R'):
    i = PIECES.index(nm); s = starts[i]
    c = backmost(nm)
    halter_only[s:s+counts[i]] = rest[s:s+counts[i],1] > 0.08

# ---- body SDF grid for collision ----
lo = np.array([-0.75,-0.95,1.55]); hi = np.array([0.75,0.65,3.75]); h = 0.012
dims = np.ceil((hi-lo)/h).astype(int) + 1
print('SDF dims', dims, flush=True)
t0 = time.time()
_cache = os.path.join(OUTDIR,'work','sdf_cache.npz')
if os.path.exists(_cache):
    _z = np.load(_cache)
    if tuple(_z['dims']) == tuple(dims):
        sdf = _z['sdf']
        print('SDF cache hit', sdf.shape, flush=True)
        grad = np.stack(np.gradient(sdf, h, h, h), axis=-1).astype(np.float32)
        # skip build loops below by jumping via flag
        _sdf_done = True
    else:
        _sdf_done = False
else:
    _sdf_done = False
sdf = sdf if _sdf_done else np.zeros(tuple(dims), dtype=np.float32)
for ix in range(0 if _sdf_done else dims[0]):
    x = lo[0] + ix*h
    for iy in range(dims[1]):
        y = lo[1] + iy*h
        for iz in range(dims[2]):
            z = lo[2] + iz*h
            loc, nrm, idx, dist = bvh.find_nearest(Vector((x,y,z)))
            if loc is None:
                sdf[ix,iy,iz] = 1.0
            else:
                sgn = 1.0 if (Vector((x,y,z))-loc).dot(nrm) >= 0 else -1.0
                sdf[ix,iy,iz] = sgn*dist
print('SDF built', round(time.time()-t0,1), 's', flush=True)
np.savez_compressed(os.path.join(OUTDIR,'work','sdf_cache.npz'), sdf=sdf, dims=dims)
grad = np.stack(np.gradient(sdf, h, h, h), axis=-1).astype(np.float32)

def sample_sdf(p):
    g = (p - lo) / h
    gi = np.floor(g).astype(np.int64)
    frac = g - gi
    gi_c = np.clip(gi, 0, dims-2)
    val = np.zeros(len(p)); gr = np.zeros((len(p),3))
    for dx in (0,1):
        for dy in (0,1):
            for dz in (0,1):
                w = ((frac[:,0] if dx else 1-frac[:,0]) *
                     (frac[:,1] if dy else 1-frac[:,1]) *
                     (frac[:,2] if dz else 1-frac[:,2]))
                idx = (gi_c[:,0]+dx, gi_c[:,1]+dy, gi_c[:,2]+dz)
                val += w * sdf[idx]; gr += w[:,None] * grad[idx]
    outside = np.any((g < 0) | (g > dims-1), axis=1)
    val[outside] = 1.0
    n = np.linalg.norm(gr, axis=1, keepdims=True); n[n==0] = 1
    return val, gr/n

# ---- body jiggle regions ----
bn = len(bmesh.vertices)
body_base = np.empty(bn*3); bmesh.vertices.foreach_get('co', body_base); body_base = body_base.reshape(bn,3)
body_nrm = np.empty(bn*3); bmesh.vertices.foreach_get('normal', body_nrm); body_nrm = body_nrm.reshape(bn,3)
REGIONS = {
 'buttL': (np.array([-0.17,0.20,2.16]), 0.17),
 'buttR': (np.array([ 0.17,0.20,2.16]), 0.17),
 'breastL': (np.array([-0.20,-0.50,2.90]), 0.16),
 'breastR': (np.array([ 0.20,-0.50,2.90]), 0.16),
}
region_w = {k: np.exp(-(np.linalg.norm(body_base-c,axis=1)/s)**2) for k,(c,s) in REGIONS.items()}
osc = {k:[0.0,0.0] for k in REGIONS}
def step_osc(dt):
    for k,(a,v) in osc.items():
        om = 2*math.pi*3.2; zeta = 0.14
        v += (-om*om*a - 2*zeta*om*v)*dt; a += v*dt
        osc[k] = [a,v]
def body_displaced(squish_breast=0.0, squish_butt=0.0):
    disp = np.zeros_like(body_base)
    for k in REGIONS:
        if abs(osc[k][0]) > 1e-5:
            disp += body_nrm * (osc[k][0] * region_w[k])[:,None]
    if squish_breast:
        for k in ('breastL','breastR'):
            disp -= body_nrm * (squish_breast * region_w[k])[:,None]
    if squish_butt:
        for k in ('buttL','buttR'):
            disp -= body_nrm * (squish_butt * region_w[k])[:,None]
    return body_base + disp

# ---- localized grab patches (gaussian falloff; rest of piece follows
# through cloth constraints = peel/stretch/wrinkle, not rigid drag) ----
def grab_patch(piece, center, radius):
    i = PIECES.index(piece); s = starts[i]
    p = rest[s:s+counts[i]]
    d = np.linalg.norm(p - np.array(center), axis=1)
    w = np.exp(-(d/radius)**2)
    m = w > 0.15
    return np.where(m)[0] + s, w[m]
# panel right edge mid-height
pi = PIECES.index('Pond bikini front panel (shell fit)')
pp = rest[starts[pi]:starts[pi]+counts[pi]]
panel_edge = pp[np.argmin(np.linalg.norm(pp-np.array([0.13,-0.30,2.18]),axis=1))]
panel_grab, panel_w = grab_patch(PIECES[pi], np.array([0.08,-0.32,2.16]), 0.065)
cup_grabs = []
for nm, cx in (('Pond bikini cup L (shell fit)',-0.25), ('Pond bikini cup R (shell fit)',0.25)):
    i = PIECES.index(nm); p = rest[starts[i]:starts[i]+counts[i]]
    apex = p[np.argmin(np.linalg.norm(p-np.array([cx,-0.60,2.86]),axis=1))]
    cup_grabs.append(grab_patch(nm, apex, 0.09))
# GLITCH FIX: v5 grab radius 0.11 covered whole strip width + dragged
# under-strip stitches, strip widened and skin showed through. Narrow
# fingertip patch on strap centre only, strap-only pull.
gstring_grab, gstring_w = grab_patch('Pond thong back strip (shell fit)',
                                      np.array([0.0,0.20,2.18]), 0.042)
hip_grabs=[]
for nm,cx in (('Pond hip V strap L',-0.34),('Pond hip V strap R',0.34)):
    i=PIECES.index(nm); pp2=rest[starts[i]:starts[i]+counts[i]]
    cen=pp2[np.argmin(np.linalg.norm(pp2-np.array([cx,-0.18,2.30]),axis=1))]
    hip_grabs.append(grab_patch(nm,cen,0.055))
halter_grabs=[]
for nm,cx in (('Pond halter strap L',-0.20),('Pond halter strap R',0.20)):
    i=PIECES.index(nm); pp2=rest[starts[i]:starts[i]+counts[i]]
    cen=pp2[np.argmin(np.linalg.norm(pp2-np.array([cx,-0.42,3.05]),axis=1))]
    halter_grabs.append(grab_patch(nm,cen,0.05))
panel_center_grab, panel_center_w = grab_patch('Pond bikini front panel (shell fit)', np.array([0.0,-0.34,2.24]), 0.055)
print('GRAB panel_center', len(panel_center_grab), 'panel', len(panel_grab), 'cups', [len(g[0]) for g in cup_grabs],
      'gstring', len(gstring_grab), flush=True)

def smooth(a,b,t):
    if t<=a: return 0.0
    if t>=b: return 1.0
    u=(t-a)/(b-a); return u*u*(3-2*u)
def envelope(t, t_in0,t_in1, t_out0,t_out1):
    return smooth(t_in0,t_in1,t) * (1.0 - smooth(t_out0,t_out1,t))

def grab_state(t):
    grabs = []
    # 3.8-7.2 own right hand pulls FRONT panel out+down: hip strings must
    # elongate and slide, tension propagates panel->stitches->strings->knots
    e = envelope(t, 4.2,5.6, 7.0,7.2)
    if e>0: grabs.append((panel_center_grab, panel_center_w, np.array([0.0,-0.24,-0.10])*e, 0.30))
    # 10.4-13.0 own left hand pulls hip string out sideways, snap
    e = envelope(t, 10.8,12.0, 12.8,13.0)
    if e>0:
        idx,w = hip_grabs[1]  # +x side string, left hand side
        grabs.append((idx, w, np.array([0.22,-0.10,0.03])*e, 0.30))
    return grabs

impulses = [(7.3,'buttL',0.55),(7.3,'buttR',0.55),(7.3,'breastL',0.35),(7.3,'breastR',0.35),
 (13.1,'buttL',0.7),(13.1,'buttR',0.7)]
fired = set()

pos = rest.copy(); prev = rest.copy(); vel = np.zeros_like(rest)
edge_rest = np.linalg.norm(rest[edges[:,0]]-rest[edges[:,1]], axis=1)
# elastic pre-tension: straps/bands hug body; shells near-neutral
edge_scale = np.ones(len(edges))
for i,nm in enumerate(PIECES):
    m = piece_id[edges[:,0]] == i
    if 'strap' in nm or 'string' in nm or 'band' in nm: edge_scale[m] = FAB['strap_pretension']
    elif 'under strip' in nm: edge_scale[m] = FAB['pretension']
    else: edge_scale[m] = FAB['pretension']
edge_rest = edge_rest * edge_scale
# drop degenerate/tiny edges (seam duplicates) - zero-rest constraints explode PBD
keep = edge_rest > 0.0
print('EDGES kept', int(keep.sum()), '/', len(edges), flush=True)
edges = edges[keep]; edge_rest = edge_rest[keep]
inv_mass = np.where(pin, 0.0, 1.0)
# weak elastic memory (recovery), applied ONCE per substep.
# v1 applied 1-3% x72/frame = rigid shell. This is ~0.9%/frame total.
# v4: NO rest hug, NO shape memory for fabric presets. Recovery comes only
# from elastic pre-tension through the constraint network + anchors, so cloth
# slides and peels freely; nothing glues it to the skin or its rest shape.
memory = np.full(N, FAB['memory'])
contact_mem = np.full(N, FAB['rest_hug'])
# per-particle fabric thickness offset held by the collision layers
# shell pieces are authored with an inner layer ~2mm off skin; thickness
# offset is fabric half-thickness, not the full seating clearance, or the
# collision layer inflates the garment off the body.
thick = np.array([CLEAR[PIECES[piece_id[i]]] for i in range(N)]) * 0.55 * FAB['thickness_scale']
thick = np.ascontiguousarray(thick, dtype=np.float64)
edge_limit = np.full(len(edges), FAB['stretch_limit'])
for i,nm in enumerate(PIECES):
    if 'strap' in nm or 'string' in nm or 'band' in nm:
        edge_limit[piece_id[edges[:,0]]==i] = 1.35
dt_frame = 1.0/FPS; SUB = 12; dt = dt_frame/SUB; ITER = 4  # CCD substeps: half-size steps, speculative midpoint check below
untied = False
contact = np.zeros(N, dtype=bool)

# Graph-colored Gauss-Seidel PBD: constraints sharing a vertex get
# different colors; each color solves exactly (disjoint verts, vectorized).
# Jacobi iteration (v1/v2 attempts) overshoots on dense meshes and explodes
# on snap-back; colored GS is the stable game-cloth standard.
bend_pairs = []
for i,o in enumerate(objs):
    o.data.calc_loop_triangles()
    lt = o.data.loop_triangles
    tri = np.empty(len(lt)*3, dtype=np.int64)
    lt.foreach_get('vertices', tri); tri = tri.reshape(-1,3)
    from collections import defaultdict
    emap = defaultdict(list)
    for a,b,c in tri:
        for u,v,w in ((a,b,c),(b,c,a),(c,a,b)):
            emap[(min(u,v),max(u,v))].append(w)
    for (u,v),ws in emap.items():
        if len(ws)==2 and ws[0]!=ws[1]:
            bend_pairs.append((starts[i]+ws[0], starts[i]+ws[1]))
bend = np.array(sorted(set(bend_pairs)), dtype=np.int64)
bend_rest = np.linalg.norm(rest[bend[:,0]]-rest[bend[:,1]], axis=1)
bk = bend_rest > 0.004
bend, bend_rest = bend[bk][::2], bend_rest[bk][::2]
print('BENDING constraints', len(bend), flush=True)
cons = np.vstack([edges, stitches, bend])
cons_rest = np.concatenate([edge_rest, stitch_rest, bend_rest])
# asymmetric fabric: stiff in stretch, soft in compression -> excess
# fabric buckles into wrinkles instead of stretching like rubber/glue.
cons_stiff = np.concatenate([np.full(len(edges), FAB['stretch']),
                             np.full(len(stitches), 0.95),
                             np.full(len(bend), FAB['bend'])])
cons_comp = np.concatenate([np.full(len(edges), FAB['compress']),
                            np.full(len(stitches), 0.60),
                            np.full(len(bend), FAB['bend'])])
GROUP_STIFF = {10:0.45,11:0.45,12:0.45,13:0.45}
for g,v in GROUP_STIFF.items():
    cons_stiff[len(edges):len(edges)+len(stitches)][stitch_group==g] = v
# strap/string/band edges stiffer than shell fabric
for i,nm in enumerate(PIECES):
    if 'strap' in nm or 'string' in nm or 'band' in nm:
        cons_stiff[:len(edges)][piece_id[edges[:,0]]==i] = 0.98
        cons_comp[:len(edges)][piece_id[edges[:,0]]==i] = FAB['compress']
cons_group = np.concatenate([np.full(len(edges), -1), stitch_group, np.full(len(bend), -2)])
vert_colors = [set() for _ in range(N)]
cons_color = np.zeros(len(cons), dtype=np.int64)
for ci in range(len(cons)):
    a, b = cons[ci]
    forbidden = vert_colors[a] | vert_colors[b]
    c = 0
    while c in forbidden: c += 1
    cons_color[ci] = c
    vert_colors[a].add(c); vert_colors[b].add(c)
NCOLORS = int(cons_color.max()) + 1
color_idx = [np.where(cons_color == c)[0] for c in range(NCOLORS)]
print('CONSTRAINTS', len(cons), 'COLORS', NCOLORS, flush=True)
cons_alive = np.ones(len(cons), dtype=bool)

import ctypes
_lib=ctypes.CDLL('/home/hatch/workspace/3d-show-casting/pond-personality/work/libcloth.so')
_lib.mesh_init.argtypes=[ctypes.c_void_p,ctypes.c_long,ctypes.c_void_p,ctypes.c_long,ctypes.c_double]
_lib.mesh_collide.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_long,ctypes.c_void_p,ctypes.c_void_p]
_lib.mesh_collide.restype=ctypes.c_long
_lib.self_collide.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_long,ctypes.c_double]
_lib.self_collide.restype=ctypes.c_long
# exact body-mesh collision grid (full tsuyu mesh, triangulated)
body.data.calc_loop_triangles()
_btri = np.empty(len(body.data.loop_triangles)*3, dtype=np.int64)
body.data.loop_triangles.foreach_get('vertices', _btri)
_btri = np.ascontiguousarray(_btri.reshape(-1,3))
_bverts_c = np.ascontiguousarray(body_base, dtype=np.float64)
_lib.mesh_init(_bverts_c.ctypes.data, len(body_base), _btri.ctypes.data, len(_btri), 0.025)
print('MESH COLLISION body tris', len(_btri), 'verts', len(body_base), flush=True)
coll_stats = {'mesh':0,'self':0,'ccd':0,'contact':0,'substeps':0}
_lib.solve.argtypes=[ctypes.c_void_p]*8+[ctypes.c_long,ctypes.c_long,ctypes.c_int]
_color_flat=np.concatenate(color_idx).astype(np.int64)
_color_off=np.zeros(NCOLORS+1,dtype=np.int64)
for _i,_ci in enumerate(color_idx): _color_off[_i+1]=_color_off[_i]+len(_ci)
_cons_c=np.ascontiguousarray(cons,dtype=np.int64)
_rest_c=np.ascontiguousarray(cons_rest,dtype=np.float64)
_stiff_c=np.ascontiguousarray(cons_stiff,dtype=np.float64)
_comp_c=np.ascontiguousarray(cons_comp,dtype=np.float64)
def solve_constraints():
    _lib.solve(pos.ctypes.data, _cons_c.ctypes.data, _rest_c.ctypes.data,
               _stiff_c.ctypes.data, _comp_c.ctypes.data,
               cons_alive.ctypes.data, inv_mass.ctypes.data,
               _color_flat.ctypes.data, _color_off.ctypes.data,
               NCOLORS, len(cons), ITER)

def simulate_frame(t):
    global untied, contact
    for i,(ti,reg,v) in enumerate(impulses):
        if t >= ti and i not in fired:
            fired.add(i); osc[reg][1] += v
    if t >= 999 and not untied:
        untied = True
        inv_mass[halter_only] = 1.0
        anchor_mask[halter_only] = False
        for nm in ('Pond halter strap L','Pond halter strap R',
                   'Pond bikini cup L (shell fit)','Pond bikini cup R (shell fit)'):
            i = PIECES.index(nm)
            contact_mem[starts[i]:starts[i]+counts[i]] = 0.0
            memory[starts[i]:starts[i]+counts[i]] = FAB['memory']
        print('UNTIE halter at', t, flush=True)
    if t >= 999:
        m = cons_alive & (cons_group == TEAR_GROUP)
        if m.any():
            d = np.linalg.norm(pos[cons[m,0]]-pos[cons[m,1]], axis=1)
            broken = np.where(m)[0][d > np.maximum(cons_rest[m]*FAB['tear_strain'], cons_rest[m]+0.020)]
            if len(broken):
                cons_alive[broken] = False
                print('TEAR broke', len(broken), 'at', round(t,2), 'remaining',
                      int((cons_alive&(cons_group==TEAR_GROUP)).sum()), flush=True)
    grabs = grab_state(t)
    grabbed = np.zeros(N, dtype=bool)
    for idx,w,_,_s in grabs: grabbed[idx[w>0.08]] = True
    squish_b = 0.0
    squish_butt = 0.0
    for sub in range(SUB):
        vel[:] += np.array([0,0,-9.8])*dt
        vel[:] *= (1.0 - 0.5*dt)
        prev[:] = pos
        pos[:] += vel*dt
        pos[inv_mass==0] = rest[inv_mass==0]
        solve_constraints()
        # SOFT ANCHOR TETHERS (v5): seam anchors pull toward rest with
        # compliance instead of hard pinning - no vertices stuck behind.
        if anchor_mask.any():
            _ad = rest[anchor_mask]-pos[anchor_mask]
            _sl = anchor_slack[anchor_mask]
            _ex = np.sign(_ad)*np.maximum(np.abs(_ad)-np.stack([_sl,_sl,_sl*0.35],axis=1),0.0)
            _e1=envelope(t,4.2,5.6,7.0,7.2); _e2=envelope(t,10.8,12.0,12.8,13.0)
            _scale=np.ones(N)
            if _e1>0:
                for _nm in ('Pond bikini front panel (shell fit)','Pond hip V strap L','Pond hip V strap R','Pond thong under strip','Pond thong back strip (shell fit)'):
                    _scale[piece_id==PIECES.index(_nm)]=1.0-0.88*_e1
            if _e2>0:
                for _nm in ('Pond hip V strap R','Pond bikini front panel (shell fit)'):
                    _scale[piece_id==PIECES.index(_nm)]=1.0-0.88*_e2
            pos[anchor_mask] += _ex*np.array([0.16,0.16,0.28])[None,:]*_scale[anchor_mask][:,None]
        # STRAIN LIMITING (v5, PhysX/Vellum standard): fabric edges may
        # never exceed stretch_limit x rest; excess pull distributes to
        # neighbours/seams instead of opening holes. 3 colored passes.
        for _sl in range(1):
            _d = pos[edges[:,1]]-pos[edges[:,0]]
            _len = np.linalg.norm(_d,axis=1); _max = edge_rest*edge_limit
            _over = _len > _max
            if not _over.any(): break
            _corr = (_d[_over]/_len[_over][:,None])*((_len[_over]-_max[_over])*0.22)[:,None]
            _a,_b = edges[_over,0], edges[_over,1]
            _wa = inv_mass[_a]; _wb = inv_mass[_b]; _ws = np.maximum(_wa+_wb,1e-9)
            np.add.at(pos,_a,_corr*(_wa/_ws)[:,None]*2*0.5)
            np.add.at(pos,_b,-_corr*(_wb/_ws)[:,None]*2*0.5)
            pos[inv_mass==0]=rest[inv_mass==0]
        # fingertip hold applied after solve: hand grips fabric, tension
        # distributes through cloth on following substeps
        for idx, w, offv, gstr in grabs:
            target = rest[idx] + offv[None,:]
            pos[idx] += (target - pos[idx]) * (gstr*w*w)[:,None]
            pos[inv_mass==0] = rest[inv_mass==0]
        for _sl in range(1):
            _d = pos[edges[:,1]]-pos[edges[:,0]]
            _len = np.linalg.norm(_d,axis=1); _max = edge_rest*edge_limit
            _over = _len > _max
            if not _over.any(): break
            _corr = (_d[_over]/_len[_over][:,None])*((_len[_over]-_max[_over])*0.22)[:,None]
            _a,_b = edges[_over,0], edges[_over,1]
            _wa = inv_mass[_a]; _wb = inv_mass[_b]; _ws = np.maximum(_wa+_wb,1e-9)
            np.add.at(pos,_a,_corr*(_wa/_ws)[:,None])
            np.add.at(pos,_b,-_corr*(_wb/_ws)[:,None])
            pos[inv_mass==0]=rest[inv_mass==0]
        for _sl in range(1):
            _d = pos[edges[:,1]]-pos[edges[:,0]]
            _len = np.linalg.norm(_d,axis=1); _max = edge_rest*edge_limit
            _over = _len > _max
            if not _over.any(): break
            _corr = (_d[_over]/_len[_over][:,None])*((_len[_over]-_max[_over])*0.22)[:,None]
            _a,_b = edges[_over,0], edges[_over,1]
            _wa = inv_mass[_a]; _wb = inv_mass[_b]; _ws = np.maximum(_wa+_wb,1e-9)
            np.add.at(pos,_a,_corr*(_wa/_ws)[:,None])
            np.add.at(pos,_b,-_corr*(_wb/_ws)[:,None])
            pos[inv_mass==0]=rest[inv_mass==0]
        # weak elastic recovery, once per substep (not per iteration)
        pos[:] += (rest - pos) * memory[:,None]
        # --- collision stack v4 ---
        # 1) speculative CCD: fast particles whose swept midpoint penetrates
        #    skin are clamped at the midpoint, so pulls cannot tunnel cloth
        #    through the body between substeps.
        spd = np.linalg.norm(pos-prev, axis=1)
        fast_idx = np.where((spd > 0.012) & (inv_mass > 0))[0]
        if len(fast_idx):
            mid = (pos[fast_idx] + prev[fast_idx]) * 0.5
            mval, mnrm = sample_sdf(mid)
            hit = mval < thick[fast_idx]
            if hit.any():
                hi_ = fast_idx[hit]
                pos[hi_] = mid[hit] + mnrm[hit] * (thick[hi_] - mval[hit])[:,None]
                coll_stats['ccd'] += int(hit.sum())
        # 2) SDF broad phase (12mm grid, was 20mm) with per-particle fabric
        #    thickness offset instead of one flat clearance.
        val, nrm = sample_sdf(pos)
        pen = val < thick
        if pen.any():
            pos[pen] += nrm[pen] * (thick[pen] - val[pen])[:,None]
        # 3) exact body-mesh narrow phase for near-skin particles:
        #    point-triangle distance on the real mesh, no SDF grid error.
        near = np.where((val < thick + 0.002) & (inv_mass > 0))[0].astype(np.int64) if sub % 2 == 0 else np.empty(0,dtype=np.int64)
        if len(near):
            near = np.ascontiguousarray(near)
            coll_stats['mesh'] += _lib.mesh_collide(
                pos.ctypes.data, near.ctypes.data, len(near),
                thick.ctypes.data, inv_mass.ctypes.data)
        # 4) cloth self-collision: layers cannot pass through each other
        #    (cup over strap, panel fold over panel, untied drop onto band).
        if sub % 8 == 0:  # self-collision
            coll_stats['self'] += _lib.self_collide(
                pos.ctypes.data, rest.ctypes.data, inv_mass.ctypes.data, N, 0.0035)
        # 5) low-friction tangential contact: cloth slides along skin.
        #    Normal motion is free (peel), tangential keeps FAB friction
        #    factor (swim 0.92 = near-frictionless; v3 glued at 0.30).
        #    NO rest-hug pull for fabric presets (rest_hug=0).
        contact = (val < thick + 0.002) & ~grabbed & (inv_mass > 0)
        coll_stats['contact'] += int(contact.sum()); coll_stats['substeps'] += 1
        if contact.any():
            move = pos[contact] - prev[contact]
            n = nrm[contact]
            mn = np.sum(move*n, axis=1, keepdims=True)
            tang = move - mn*n
            pos[contact] = prev[contact] + mn*n + tang*FAB['friction_keep']
            if FAB['rest_hug'] > 0:
                pos[contact] += (rest[contact] - pos[contact]) * contact_mem[contact][:,None]
        pos[:,2] = np.maximum(pos[:,2], -0.17)
        vel[:] = (pos - prev)/dt
        vel[:] *= (1.0 - 1.2*dt)
        sp = np.linalg.norm(vel, axis=1)
        fast = sp > 4.5
        if fast.any(): vel[fast] *= (4.5/sp[fast])[:,None]
        if not np.isfinite(pos).all():
            bad = ~np.isfinite(pos).all(axis=1)
            pos[bad] = rest[bad]; vel[bad] = 0
            print('NAN GUARD reset', int(bad.sum()), flush=True)
        step_osc(dt)
    return squish_b, squish_butt

def metrics(t):
    val,_ = sample_sdf(pos)
    def piece_stats(nm):
        i = PIECES.index(nm); s,c = starts[i],counts[i]
        disp = np.linalg.norm(pos[s:s+c]-rest[s:s+c],axis=1)
        return disp.mean(), disp.max(), np.median(val[s:s+c])*1000, np.percentile(val[s:s+c],90)*1000
    d = np.linalg.norm(pos[edges[:,1]]-pos[edges[:,0]],axis=1)
    m = edge_rest > 0.010
    strain = d[m]/edge_rest[m]
    out = [f't={t:.2f} strain p99={np.percentile(strain,99):.2f} max={strain.max():.2f} '
           f'skin_min_mm={val.min()*1000:.1f} below_thick={int((val<thick-0.001).sum())} '
           f"coll mesh={coll_stats['mesh']} self={coll_stats['self']} ccd={coll_stats['ccd']}"]
    for _nm in ('Pond hip V strap L','Pond hip V strap R'):
        _i=PIECES.index(_nm); _m=piece_id[edges[:,0]]==_i
        _st=np.linalg.norm(pos[edges[_m,1]]-pos[edges[_m,0]],axis=1)/np.maximum(edge_rest[_m],1e-9)
        out.append(f'{_nm} strain mean{_st.mean():.2f} p90 {np.percentile(_st,90):.2f}')
    for nm in ('Pond bikini front panel (shell fit)','Pond bikini cup L (shell fit)',
               'Pond halter strap L','Pond underbust band front center',
               'Pond thong back strip (shell fit)','Pond hip V strap R'):
        dm,dx,sm,s9 = piece_stats(nm)
        out.append(f'{nm.split("Pond ")[1][:22]}: disp mean{dm:.3f}/max{dx:.3f} skin med{sm:.0f}mm p90 {s9:.0f}mm')
    return ' | '.join(out)


# ================= ALIVE LAYER =================
# Face morphs (her own keys), arm IK skinning (her own rig weights),
# breathing/sway. Captured before shape keys are cleared for render.
MORPH = {}
if body.data.shape_keys:
    _basis = np.empty(len(body.data.vertices)*3)
    body.data.shape_keys.key_blocks[0].data.foreach_get('co', _basis)
    _basis = _basis.reshape(-1,3)
    for _k in body.data.shape_keys.key_blocks[1:]:
        _arr = np.empty(len(body.data.vertices)*3)
        _k.data.foreach_get('co', _arr)
        MORPH[_k.name] = _arr.reshape(-1,3) - _basis
print('MORPHS captured', sorted(MORPH.keys()), flush=True)
# arm vertex weights from her rig groups
def group_weights(obj, names):
    w = np.zeros(len(obj.data.vertices))
    idx = {g.name:g.index for g in obj.vertex_groups}
    for nm in names:
        if nm not in idx: continue
        gi = idx[nm]
        for v in obj.data.vertices:
            for g in v.groups:
                if g.group == gi: w[v.index] = max(w[v.index], g.weight)
    return w
ARM = {}
for side in ('L','R'):
    sgn = 1.0 if side=='L' else -1.0
    ARM[side] = dict(
        shoulder=np.array([0.339*sgn,0.013,3.135]),
        elbow_rest=np.array([0.888*sgn,0.042,3.135]),
        wrist_rest=np.array([1.429*sgn,0.029,3.135]),
        w_bone_upper=group_weights(body,[f'upper_arm.{side}']),
        w_bone_fore=group_weights(body,[f'forearm.{side}']),
        w_bone_hand=group_weights(body,[f'hand.{side}'] +
                             [g.name for g in body.vertex_groups if g.name.endswith('.'+side) and ('f_' in g.name or 'thumb' in g.name)]),
    )
    print('ARM',side,'upper verts',int((ARM[side]['w_bone_upper']>0.01).sum()),
          'fore verts',int((ARM[side]['w_bone_fore']>0.01).sum()),
          'hand verts',int((ARM[side]['w_bone_hand']>0.01).sum()),flush=True)
def rot_about(pts, center, axis, angle, weights):
    # Rodrigues, angle scaled by skin weight (smooth joint falloff)
    a = np.asarray(axis,dtype=float); n=np.linalg.norm(a)
    if n<1e-9 or abs(angle)<1e-9: return pts
    a=a/n; rel=pts-center
    th=angle*weights
    cos=np.cos(th)[:,None]; sin=np.sin(th)[:,None]
    cross=np.cross(np.broadcast_to(a,rel.shape),rel)
    dot=np.sum(rel*a,axis=1,keepdims=True)
    return center + rel*cos + cross*sin + a*dot*(1-cos)
def axis_angle(d0,d1):
    d0=d0/np.linalg.norm(d0); d1=d1/np.linalg.norm(d1)
    ax=np.cross(d0,d1); s=np.linalg.norm(ax)
    if s<1e-9: return np.array([0,0,1.0]),0.0
    return ax/s, math.atan2(s,float(np.dot(d0,d1)))
def rot_mat(axis, angle):
    a=np.asarray(axis,dtype=float); a=a/max(np.linalg.norm(a),1e-9)
    K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    return np.eye(3)+math.sin(angle)*K+(1-math.cos(angle))*(K@K)
def pose_arm(pts, side, hand_target, pole):
    # Proper linear blend skinning: per-bone weights, bone matrices
    # composed shoulder->elbow, remainder weight = identity (torso).
    A=ARM[side]; S=A['shoulder']
    L1=np.linalg.norm(A['elbow_rest']-S); L2=np.linalg.norm(A['wrist_rest']-A['elbow_rest'])
    to_hand=hand_target-S; dist=min(np.linalg.norm(to_hand), (L1+L2)*0.985)
    dir_h=to_hand/np.linalg.norm(to_hand)
    cos_a=(L1*L1+dist*dist-L2*L2)/(2*L1*dist); cos_a=max(-1,min(1,cos_a))
    sin_a=math.sqrt(max(0,1-cos_a*cos_a))
    pole_dir=pole-dir_h*np.dot(pole,dir_h); pole_dir/=max(np.linalg.norm(pole_dir),1e-9)
    elbow=S+dir_h*(L1*cos_a)+pole_dir*(L1*sin_a)
    wrist=S+dir_h*dist
    ax,ang=axis_angle(A['elbow_rest']-S, elbow-S)
    R1=rot_mat(ax,ang)
    d_fore_now=R1@(A['wrist_rest']-A['elbow_rest'])
    ax2,ang2=axis_angle(d_fore_now, wrist-elbow)
    R2=rot_mat(ax2,ang2)@R1
    # transforms: upper rotates about shoulder; fore/hand rotate about
    # elbow with composed rotation, elbow itself carried by R1
    p_upper=S+(pts-S)@R1.T
    p_fore=elbow+(pts-A['elbow_rest'])@R2.T
    wu=A['w_bone_upper'][:,None]; wf=A['w_bone_fore'][:,None]; wh=A['w_bone_hand'][:,None]
    wsum=wu+wf+wh
    # identity remainder only for shoulder blend (upper-arm verts);
    # forearm/hand verts must NOT blend back to T-pose (streak glitch)
    wi=np.clip(1-wsum,0,1)
    wi[(wf+wh)[:,0]>0.01]=0.0
    denom=np.maximum(wu+wf+wh+wi,1e-9)
    out=(pts*wi + p_upper*wu + p_fore*(wf+wh))/denom
    return out, wrist
def hand_targets(t):
    # Pond personality v1: hands-on-hips sexy idle is home pose.
    # L hand = +x side. Front = -y.
    hip_L=np.array([0.40,-0.10,2.42]); hip_R=np.array([-0.40,-0.10,2.42])
    swayx=0.030*math.sin(t*1.35)
    L=hip_L+np.array([swayx,0,0.012*math.sin(t*2.7)])
    R=hip_R+np.array([swayx,0,0.012*math.sin(t*2.7+1.2)])
    # right hand pulls front panel
    e=envelope(t,4.2,5.6,7.0,7.2); reach=smooth(3.8,4.6,t)*(1-smooth(7.2,8.0,t))
    pull_R=np.array([0.02,-0.40,2.26])+np.array([0.0,-0.24,-0.10])*e
    R=R*(1-reach)+pull_R*reach
    # left hand pulls +x hip string out
    e2=envelope(t,10.8,12.0,12.8,13.0); reach2=smooth(10.4,11.2,t)*(1-smooth(13.0,13.8,t))
    pull_L=np.array([0.36,-0.24,2.32])+np.array([0.22,-0.10,0.03])*e2
    L=L*(1-reach2)+pull_L*reach2
    pole_L=np.array([1.0,0.45,-0.25]); pole_R=np.array([-1.0,0.45,-0.25])
    return L,R,pole_L,pole_R
def face_values(t):
    vals={}
    # look around: left, camera, right, down at panel pull, up smile
    look=math.sin(t*0.85)
    vals['eyes-look-left']=max(0,look)*0.7
    vals['eyes-look-right']=max(0,-look)*0.7
    vals['eyes-look-down']=0.75*envelope(t,4.4,5.2,6.2,7.0)+0.5*envelope(t,11.0,11.8,12.4,13.0)
    vals['eyes-look-up']=0.35*envelope(t,6.4,7.0,7.6,8.4)
    vals['mouth-smile']=0.45+0.35*envelope(t,6.2,7.0,8.0,9.0)+0.30*smooth(13.4,14.2,t)
    vals['mouth-grin']=0.25*envelope(t,12.6,13.1,13.8,14.6)
    vals['brows-upper']=0.35*envelope(t,6.4,7.0,7.8,8.6)+0.25*smooth(13.6,14.4,t)
    vals['brows-cheerful']=0.30+0.20*math.sin(t*0.85+0.6)
    bt=t%3.1
    vals['Blink']=math.exp(-((bt-0.12)/0.055)**2)
    return {k:v for k,v in vals.items() if k in MORPH and abs(v)>0.001}
def hip_shift(t):
    return 0.035*math.sin(t*1.35)
def alive_body(t, squish_b, squish_butt):
    bd=body_displaced(squish_b,squish_butt)
    for nm,v in face_values(t).items():
        bd=bd+MORPH[nm]*v
    breath=0.006*math.sin(t*1.9)
    chest=np.exp(-((bd[:,2]-2.95)/0.28)**2)
    bd[:,1]-=breath*chest*(bd[:,1]<0)
    # feminine weight shift: hips sway one way, shoulders counter, slight
    # spine twist + head-end tilt. Weighted by height, feet stay planted.
    hs=hip_shift(t)
    hipw=np.exp(-((bd[:,2]-2.25)/0.45)**2)
    bd[:,0]+=hs*hipw
    upper=np.clip((bd[:,2]-2.45)/0.75,0,1); upper=upper*upper*(3-2*upper)
    bd[:,0]-=hs*0.55*upper
    ang=0.055*math.sin(t*1.35+0.9)*upper
    ca,sa=np.cos(ang),np.sin(ang)
    x,y=bd[:,0].copy(),bd[:,1].copy()
    bd[:,0]=x*ca-y*sa; bd[:,1]=x*sa+y*ca
    L,R,pL,pR=hand_targets(t)
    bd,_=pose_arm(bd,'L',L,pL)
    bd,_=pose_arm(bd,'R',R,pR)
    return bd
def sway(t):
    # cloth follows hip shift so garment/body stay registered
    return np.array([hip_shift(t)*0.85,0.0,0.006*math.sin(t*2.7)])

# ---- render setup ----
if MODE in ('render','stills'):
    sc.render.engine = os.environ.get('ENGINE','CYCLES')
    if sc.render.engine != 'CYCLES':
        try:
            sc.eevee.taa_render_samples = 1; sc.eevee.use_shadows = False
        except Exception: pass
    cy = sc.cycles
    cy.samples = 4; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.25
    cy.use_denoising = True  # spatial OIDN per native frame; blur was interpolation+upscale cy.max_bounces = 2
    cy.diffuse_bounces = 1; cy.glossy_bounces = 1; cy.transparent_max_bounces = 2
    cy.use_light_tree = False
    sc.render.resolution_x = 288; sc.render.resolution_y = 512  # native, no upscale
    sc.render.film_transparent = False
    w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
    w.node_tree.nodes['Background'].inputs[0].default_value = (0.16,0.17,0.20,1)
    w.node_tree.nodes['Background'].inputs[1].default_value = 0.7
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0,0,-0.19))
    f = bpy.context.object; m = bpy.data.materials.new('floor')
    m.diffuse_color = (0.28,0.29,0.33,1); f.data.materials.append(m)
    for loc,e in [((3,-4,6),3),((-3,-2,4),1.5),((0,4,5),1.5)]:
        ld = bpy.data.lights.new('L','SUN'); ld.energy = e
        lob = bpy.data.objects.new('L',ld); sc.collection.objects.link(lob); lob.location = loc
        lob.rotation_euler = (Vector((0,0,2.1))-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    cam = bpy.data.cameras.new('C'); cam.lens = 55
    co = bpy.data.objects.new('C',cam); sc.collection.objects.link(co); sc.camera = co
    bpy.ops.mesh.primitive_torus_add(major_radius=0.07, minor_radius=0.010, location=(0,0,-5))
    ring = bpy.context.object
    rm = bpy.data.materials.new('ring'); rm.use_nodes = True
    bsdf = rm.node_tree.nodes['Principled BSDF']
    bsdf.inputs['Base Color'].default_value = (1,0.6,0.05,1)
    bsdf.inputs['Emission Color'].default_value = (1,0.55,0.0,1)
    bsdf.inputs['Emission Strength'].default_value = 1.6
    ring.data.materials.append(rm)
    # smooth fabric shading, preset tint on garment materials
    for o in objs:
        for pol in o.data.polygons: pol.use_smooth=True
    for o in objs+[body]:
        for mod in list(o.modifiers):
            o.modifiers.remove(mod)
        # CRITICAL: shape keys override mesh vertex writes in evaluated/
        # render mesh (v1 hardened-shell root cause: cups/panel/back strip
        # and body jiggle never moved on screen). All key values are 0
        # except Basis, so clearing preserves authored shape exactly.
        if o.data.shape_keys:
            o.shape_key_clear()
    # NO render subsurf: smeared straps + cost. Smooth shading only.
    # write seated rest into meshes so frame 0 is flush
    for i,o in enumerate(objs):
        o.data.vertices.foreach_set('co', rest[starts[i]:starts[i]+counts[i]].astype(np.float32).ravel())
        o.data.update()

# camera keyframes: (t, azimuth, dist, target)
CAM_KEYS = [
 (0.0, 0.10, 4.5, (0,-0.05,2.50)),
 (3.8, -0.12, 4.5, (0,-0.05,2.50)),
 (4.6, 0.16, 3.7, (0,-0.12,2.35)),
 (7.6, 0.16, 3.7, (0,-0.12,2.35)),
 (8.6, -0.14, 4.5, (0,-0.05,2.50)),
 (10.6, 0.30, 3.9, (0,-0.08,2.38)),
 (13.4, 0.30, 3.9, (0,-0.08,2.38)),
 (14.2, 0.0, 4.5, (0,-0.05,2.50)),
 (15.0, 0.0, 4.5, (0,-0.05,2.50)),
]
def camera_pose(t):
    for k in range(len(CAM_KEYS)-1):
        t0,az0,d0,tg0 = CAM_KEYS[k]; t1,az1,d1,tg1 = CAM_KEYS[k+1]
        if t0 <= t <= t1:
            u = smooth(t0,t1,t)
            az = az0+(az1-az0)*u; dist = d0+(d1-d0)*u
            target = Vector(tg0).lerp(Vector(tg1), u)
            loc = Vector((target.x+math.sin(az)*dist, target.y-math.cos(az)*dist, target.z+0.12))
            return loc, target
    t0,az0,d0,tg0 = CAM_KEYS[-1]
    return Vector((math.sin(az0)*d0, -math.cos(az0)*d0, tg0[2]+0.12)), Vector(tg0)

def ring_pose(t):
    return np.array([0,0,-5.0]), False

STILL_TIMES = {1.5:'still_00_hands_hips', 3.2:'still_01_look', 5.8:'still_02_panel_pull_strings',
               7.5:'still_03_snap', 9.5:'still_04_idle', 12.2:'still_05_hip_string_pull',
               13.3:'still_06_string_snap', 14.6:'still_07_final_pose'}
for fr in range(NFRAMES):
    t = fr/FPS
    squish_b, squish_butt = simulate_frame(t)
    if fr % 15 == 0 or any(abs(t-st)<0.04 for st in STILL_TIMES):
        print('METRIC', metrics(t), flush=True)
    do_render = (MODE=='render' and fr >= int(os.environ.get('RENDER_FROM','0'))) or (MODE=='stills' and any(abs(t-st)<0.04 for st in STILL_TIMES))
    if do_render:
        sw = sway(t)
        for i,o in enumerate(objs):
            o.data.vertices.foreach_set('co', (pos[starts[i]:starts[i]+counts[i]]+sw).astype(np.float32).ravel())
            o.data.update()
        bd = alive_body(t, squish_b, squish_butt) + sw
        body.data.vertices.foreach_set('co', bd.astype(np.float32).ravel())
        body.data.update()
        for _nm in ('Hair (mid-back bob variant)','boots'):
            if _nm in bpy.data.objects: bpy.data.objects[_nm].location = Vector(sw)
        loc, target = camera_pose(t)
        co.location = loc
        co.rotation_euler = (target-loc).to_track_quat('-Z','Y').to_euler()
        rp, vis = ring_pose(t)
        ring.location = Vector(rp)
        ring.rotation_euler = (loc-Vector(rp)).to_track_quat('Z','Y').to_euler()
        ring.hide_render = not vis
        if MODE=='stills':
            name = [v for k,v in STILL_TIMES.items() if abs(t-k)<0.04][0]
            sc.render.filepath = os.path.join(OUTDIR, name+'.png')
        else:
            sc.render.filepath = os.path.join(FRAMES, f'f_{fr:04d}.png')
        bpy.ops.render.render(write_still=True)
print('DONE tear remaining', int((cons_alive&(cons_group==TEAR_GROUP)).sum()),
      '/', int((cons_group==TEAR_GROUP).sum()), flush=True)
