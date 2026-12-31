# So Real v70 — traffic collision + self-collision + rooted hair fix

Muse Fringe. Owner Dec31 08:33 CST rejected v69: cars driving/clipping
through hero car, no visible collision/self-collision, Adri hair coming
off her head getting in instead of rooted/planted. This version fixes
root causes, measured. Authored reconstruction plainly: no GTA clip,
mesh or code in scene, readable GTA install 0 held, nothing
pirated/leaked, cloned code never executed, decomp names/counts only.

## 1. Traffic collision (root cause + fix)

Root cause measured: near lane centre perp +3.4 sat on the painted
lane-line/parking boundary. CarConcept OBB 4.600x2.880m (mirrors incl,
scale 1.0557); near traffic spanned perp 1.96..4.84 vs hero parked
3.76..6.64 = 1.08m lateral overlap, open-loop profile, no
following/yield/gate. Covered car sideways length into lane; near cone
inside hero OBB all 60 frames.

Before (241 samples u step 0.005 + 60 frames, OBB clearance, negative =
penetration): red vs covered -1430mm, green vs covered -1430, red vs
hero -1080, green vs hero -1080, hero vs cone -1020, red/green vs cone
-420. Oncoming +3120, following +4322, traffic vs trio/peds >= +2384.

Fix: real lane centres perp +/-1.7 (between centreline and +/-3.4
dashes); hero/parked2 stay parked defaults; deterministic 60Hz IDM
car-following + yield/brake (green brakes behind red 5.9->3.9m/s, brake
dip/lights, same 3 cars/speeds); covered car rotated parallel; cone
moved s=-10.5 -> -14.9; OBB gate asserted >300mm every update_traffic;
measure_traffic_bvh() exact evaluated-mesh BVH checker. Authored
controller; Kronos-True-Traffic/LPDFR held registry behaviour-vocabulary
reference only, nothing cloned executed/copied.

After (same 241 samples): zero overlap; worst oncoming +520mm, traffic
vs hero +620, cones +1280, covered +1565, trio/peds >= +4035. Cars
moving at t=5 (red s=-0.68 v3.56, blue -6.68/3.78, green -12.85/3.90).
In-engine: TRAFFICGATE70 t2.5 min_obb_clear_mm 620 worst car0 vs hero;
TRAFFICBVH70 car0/1/2 overlap_pairs 0/0/0 at proof pose.

## 2. Adri Hair1 rooted/planted (root cause + fix)

Root cause measured: v69 uniform hair scale hs0.34-0.65 + rigid tilt
about head joint. Scalp/root pulled (1-hs) x distance: seated hs0.65
scalp sink 80mm, roots at 120mm sink 42mm, volume 27.5%; aperture
hs0.34 scalp sink 152mm, volume 3.9%. Near-bald/off-head read. GTA
HairScale -0.275 semantics unverified; even scale 0.725 nowhere near
0.34; retail scale acts on hair bones/cards seated at scalp, never
drags roots into skull. Registered, NOT applied.

Fix: hs=1.0 every key asserted, rigid tilt deleted, source hierarchy
untouched, seg0 roots pinned exact (never rotated), seg>=1 rotations
only (volume preserved) root->tip x5 passes toward gravity drape +
gather forward over shoulders (back chains sweep around shoulders,
never back into seatback) + collider push-out BVHs seat/headrest/
roof/pillars/cage/door/dash/wheel/windshield/body/garment margin
0.10m, joint clamp 43deg. Posture: seated roll -28 (hair clears
pillar/seat at hs1), aperture pel(-0.68,-0.48,0.35) spine-48 roll-45
head40, leg-swing pel(-0.5,-0.58,0.34) phi-40. Bake stores full
HAIR_RIG matrix + Hair_* quats.

Hair rooted gate every dense sample: root offset err <=2mm, seg0 err
<=0.5deg, extent ratio sanity; GATE70 fail [] all 41 dense samples.
Taller SUV variant measured and tried (Luxury Seven-Seat SUV by
vinish.dev CC BY 4.0, 2.354x1.848x5.165m, aperture top 1.719m,
headliner 1.68-1.79m; credit in CAR_ASSET_V70.md): authored keys
overlapped 12,772 pairs at u0.5 (body/dash/wheel/seat/headliner),
not adopted; CarConcept kept, hair never shrunk/deleted.

Adri body+garment+hair vs car exact BVH, dense 41 samples u step
0.025 (collision_v70_dense.json): zero at 30/41 samples incl seated
u0.55-0.80 (except 2-4 pair hair-seat touches u0.65/0.70/0.75),
approach, exit stand, final u1.0 door closed. Residuals named plain:
worst u0.45 285 pairs (hair windshield79/pillar146, body/garment
seat60) during unfold interpolation; u0.525 189 hair-seat; u0.825 188
hair-seat exit swing; u0.50 36; u0.40 27 hair-door; u0.475 10;
u0.85 15. Down from 7,298 at aperture / 2,284 seated in first hs1
probe. Zero penetration target NOT fully met in transition samples;
seated/approach/final zero measured. No claim beyond proof.

## 3. Self-collision / model / world gates

Trio exact hand/forearm/fingertip vs arm-excluded body BVH t2.5:
Kiriko +4.0mm, Megami -3.8mm contact, Adri +19.1mm (approved walks
unchanged). GATE70FULL exact BVH overlap at u0/0.39/0.44375/0.515/
0.55/0.72/1.0: model-model all 10 pairs (trio+Dani+Lilith
body/garment/hair) 0 every sample. Model-world: Kiriko/Megami/Lilith
0; Adri 0 seated/aperture, ground-mesh sole contact 544-568 pairs
roads/sidewalks at approach/final (feet in thick ground boxes, named
contact defect); Dani 244 sidewalk shoe/body pairs constant (named).
Hand-points signed ray-parity reads deep false negatives in concave
contact (Megami -139.7mm at approved contact); exact-self gate above
is authoritative, hand-points named unreliable, not claimed.
PEDAVOID capsule r0.25 min_clear 120.9mm Dani/Lilith props.

## 4. Source lane (all GTA6 decomp/stuff)

Held before v70 dedup 101 repos (Lane D: v65 13 + v65-mods 3 + v66 38
+ v68 31 + v63 12 + Sollumz/CodeWalker 2 + gta6-explorer 1 + Durty
GTA5 1; Lane C counted 98 excluding Sollumz/CodeWalker/explorer).
Newly pulled v70: Lane C 28 + Lane D 30, overlap 0x52504639 +
gta6master = 56 unique new. Union held 157 repos. HEAD/license/size/
hash in lane registries (new_gta6_repos.json, source_all_registry.json
landed with report). Cloned code never executed/built/run; names/
counts/anchors/params only where licence/decomp restricts; no
pirated/leaked; readable GTA 0.

Wired into scene: traffic OBB + IDM yield/brake + lane separation
(behaviour vocabulary Kronos/LPDFR/MakeWay/NPC-reactions), ped capsule
r0.25 standard_female + PEDAVOID, entry/seat/door anchors+phases,
HairScale registered not applied hs1, GTA colours, cafe interior +
clothing catalog targets. Catalog-only: natives/format/decomp tools
(own-copy route), anim dict names (no clips), map POI, vehicle/
weapon/pickup catalogs, weather/interior/clothing counts.
Catalogued not pulled: 169 awesome-index URLs (runner/launcher forks,
PS5 payloads, multiplayer, save editors) + gtafactory long tail
418 mods/64 tools indexed, not claimed held. Gaps: readable GTA 0,
.yft/.zft fragments, stock vehiclelayouts.meta, GTA6 clip durations/
root motion, Zenith unreleased, ScriptHook VI not found.

## 5. Proof

Full60 native 1280x720 12fps 5.0s SAMPLES2/ATHR0.08/BOUNCES6/OIDN/
TEXCAP1024 above v20 floor, no burned labels, final frame u1.0 door
closed rendered (anim mapping t=(f-1)/59*5). Contact sheet + zooms
traffic/hair roots/hands/feet. Defaults preserved: Kiriko source,
Adri rainbow+Hair1, Megami Flora+A2, walks, sole-lock, cafe,
Dani/Lilith, restore district, no floating panels/procedural.

Defects plain: transition hair-car residuals above; seated recline
roll-28 low cabin; hands +0.34m behind rim plane seated (wheel
targets u0.72 rim-follow), door close push not seated handle pull;
feet floorboard occluded wide camera; ground-mesh sole contact
pairs; Dani sidewalk pairs; 5s compressed vs source ~8.3s; glass
alpha0.14 visibility; SAMPLES2/TEXCAP1024 not Cape 32/2048.

Ranked next: 1) transition key densify u0.44-0.53/0.82 hair-seat
zero; 2) SUV keys measured iteration taller cabin upright; 3) hands
rim/handle + feet zoom camera; 4) Dani/Adri ground sole lift;
5) secondary top/bra fit, club dance, Kaggle SAMPLES32/24-30fps.

Signed Muse Fringe.

Proof files (eye-checked start/middle/end/contact Dec31):
so-real-v70-entry60.mp4 60 frames 1280x720 12fps 5.0s CRF16
sha256 e6603e25f9ed6a156205a291283d6241957d0fb885d7b94b2b350b5a15021a24
contact-v70.jpg sha256 83c112cabbf41d290a5679186818588680b854e96ea22c706544b34ae95bffdc
zoom-hair-entry-v70.jpg 33959df5b618104a185aab5ab0b47bc1cdce1348e65c61c35d041c385a02be07
zoom-traffic-v70.jpg 157d1687747d6951da3f571847f2f9de520eff3a2652d82f63238168b922a02d
zoom-seated-v70.jpg 5867d7bad269f1698507d8d850fc6cd3efee02da0f178cd42bf6c9a06b8e0692
zoom-final-v70.jpg 835a550d7141fefd9e4b317ab97e4cbe7fce48e74146092efa528aa340a91472
scene_v70.py 0cdb93209647958647b10acdac64f15ad2bb51671215702b5914d543f401656d
Eye-check: traffic red/green/blue clear of hero every checked frame,
no car clipping visible; Adri hair full/rooted approach/entry/seated/
exit/final, no near-bald/off-head; final frame door closed, Adri
standing, Lilith wing left edge. Transition residuals measured
above remain named, not hidden.
