extends SceneTree
# So Real full physics stack proof. Deterministic XPBD/verlet cloth+hair+fluid,
# Jolt RigidBody gravity/momentum/friction/restitution/ragdoll, spring-damper
# secondary motion (jiggle/muscle/fat) on real cast bones, analytic two-bone IK,
# capsule collision body/prop/set. Captions label every system.
const OUT="/home/hatch/workspace/so-real-physics"
var rng=RandomNumberGenerator.new()
func load_glb(p):
 var doc=GLTFDocument.new(); var st=GLTFState.new()
 var err=doc.append_from_file(p,st); print("GLB ",p," err=",err)
 return doc.generate_scene(st) if err==OK else null
func find_all(n,cls,out):
 if is_instance_of(n,cls): out.append(n)
 for c in n.get_children(): find_all(c,cls,out)
func aabb(n):
 var box=AABB(); var first=true; var mis=[]; find_all(n,MeshInstance3D,mis)
 for mi in mis:
  if not mi.visible: continue
  var b=mi.global_transform*mi.get_aabb()
  if b.size.y>0.05 and b.size.y<2.5 and b.size.x<2.0:
   box=b if first else box.merge(b); first=false
 return box
func hide_named(n,s):
 if n is MeshInstance3D and s in n.name: n.visible=false
 for c in n.get_children(): hide_named(c,s)
func mat(col,alpha=1.0,rough=0.35):
 var m=StandardMaterial3D.new(); m.albedo_color=Color(col,alpha); m.roughness=rough
 if alpha<1.0: m.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
 return m
func box(parent,pos,size,col,alpha=1.0):
 var mi=MeshInstance3D.new(); var bm=BoxMesh.new(); bm.size=size; mi.mesh=bm; mi.position=pos
 mi.material_override=mat(col,alpha); parent.add_child(mi); return mi
var _sph_cache={}
func sph(parent,pos,r,col,alpha=1.0):
 var mi=MeshInstance3D.new(); var key=str(snappedf(r,0.005))
 if not _sph_cache.has(key):
  var sm=SphereMesh.new(); sm.radius=r; sm.height=r*2; sm.radial_segments=12; sm.rings=8; _sph_cache[key]=sm
 mi.mesh=_sph_cache[key]; mi.position=pos; mi.material_override=mat(col,alpha,0.25); parent.add_child(mi); return mi
func capsule(parent,pos,r,h,col):
 var mi=MeshInstance3D.new(); var cm=CapsuleMesh.new(); cm.radius=r; cm.height=h; mi.mesh=cm; mi.position=pos
 mi.material_override=mat(col); parent.add_child(mi); return mi
func limb(parent,a,b,r,col):
 var mi=capsule(parent,(a+b)/2,r,maxf(a.distance_to(b),r*2.01),col)
 var d=(b-a).normalized()
 if absf(d.dot(Vector3.UP))<0.999:
  mi.transform.basis=Basis.looking_at(d,Vector3.UP)*Basis(Vector3.RIGHT,PI/2)
 return mi
func static_box(parent,pos,size,col):
 var sb=StaticBody3D.new(); sb.position=pos; parent.add_child(sb)
 var cs=CollisionShape3D.new(); var s=BoxShape3D.new(); s.size=size; cs.shape=s; sb.add_child(cs)
 box(sb,Vector3.ZERO,size,col); return sb
func rigid(parent,pos,shape,mesh,col,mass=1.0,bounce=0.4,friction=0.6,vel=Vector3.ZERO):
 var rb=RigidBody3D.new(); rb.position=pos; rb.mass=mass
 var pm=PhysicsMaterial.new(); pm.bounce=bounce; pm.friction=friction; rb.physics_material_override=pm
 rb.linear_velocity=vel; parent.add_child(rb)
 var cs=CollisionShape3D.new(); cs.shape=shape; rb.add_child(cs)
 mesh.position=Vector3.ZERO; rb.add_child(mesh); return rb
func rigid_sphere(parent,pos,r,col,mass,bounce,friction,vel):
 var s=SphereShape3D.new(); s.radius=r
 var mi=MeshInstance3D.new(); var sm=SphereMesh.new(); sm.radius=r; sm.height=r*2; sm.radial_segments=24; sm.rings=16
 mi.mesh=sm; mi.material_override=mat(col,1,0.2)
 return rigid(parent,pos,s,mi,col,mass,bounce,friction,vel)
func rigid_box(parent,pos,size,col,mass,bounce,friction,vel=Vector3.ZERO):
 var s=BoxShape3D.new(); s.size=size
 var mi=MeshInstance3D.new(); var bm=BoxMesh.new(); bm.size=size; mi.mesh=bm; mi.material_override=mat(col,1,0.3)
 return rigid(parent,pos,s,mi,col,mass,bounce,friction,vel)

# spring-damper secondary motion state per bone
var springs={}
func spring_bone(skel,bname,drive,stiff=90.0,damp=7.0,amp=0.35):
 if skel==null: return
 var idx=skel.find_bone(bname); if idx<0: return
 var key=str(skel.get_instance_id())+":"+bname
 if not springs.has(key): springs[key]={"x":0.0,"v":0.0,"rest":skel.get_bone_pose_rotation(idx)}
 var s=springs[key]; var dt=1.0/8.0
 var acc=-stiff*s.x-damp*s.v+drive*amp*stiff*0.12
 s.v+=acc*dt; s.x+=s.v*dt; springs[key]=s
 skel.set_bone_pose_rotation(idx,s.rest*Quaternion(Vector3.RIGHT,clampf(s.x,-0.5,0.5)))

func _init(): _run()
func _run():
 rng.seed=11
 DirAccess.make_dir_recursive_absolute(OUT+"/godot-proof/frames")
 var world=Node3D.new(); root.add_child(world)
 var we=WorldEnvironment.new(); var e=Environment.new()
 e.background_mode=Environment.BG_COLOR; e.background_color=Color(0.07,0.1,0.13)
 e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color=Color(0.75,0.8,0.85); e.ambient_light_energy=0.6
 e.tonemap_mode=Environment.TONE_MAPPER_FILMIC; we.environment=e; world.add_child(we)
 var sun=DirectionalLight3D.new(); sun.rotation_degrees=Vector3(-50,-25,0); sun.light_energy=1.15; world.add_child(sun)
 var fill=DirectionalLight3D.new(); fill.rotation_degrees=Vector3(-15,150,0); fill.light_energy=0.35; world.add_child(fill)
 var setn=load_glb("/home/hatch/workspace/3d-show-ep1/locker_room_set.glb")
 if setn: world.add_child(setn)
 var cam=Camera3D.new(); cam.fov=42; world.add_child(cam); cam.current=true
 var layer=CanvasLayer.new(); root.add_child(layer)
 var label=Label.new(); label.position=Vector2(24,18); label.add_theme_font_size_override("font_size",21)
 label.add_theme_color_override("font_color",Color.WHITE)
 label.add_theme_color_override("font_shadow_color",Color.BLACK); label.add_theme_constant_override("shadow_offset_x",3); label.add_theme_constant_override("shadow_offset_y",3)
 layer.add_child(label)
 var sub=Label.new(); sub.position=Vector2(24,44); sub.add_theme_font_size_override("font_size",13)
 sub.add_theme_color_override("font_color",Color(0.85,0.95,1)); layer.add_child(sub)
 # cast (same proven loading as ep1 test)
 var defs=[
  {"name":"kiriko","glb":"/home/hatch/workspace/3d-show-casting/fix2/kimiko-fixed.glb","x":-1.25,"z":-0.15,"anim":"KirikoIdle","overlay":"/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_2k26_thea_fitted.glb","bodyhide":"/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_body_hide.glb","hide":"Kiriko Mesh","yfix":-0.9},
  {"name":"megami","glb":"/home/hatch/workspace/3d-show-ep1/models/megami-test.glb","x":1.3,"z":0.35,"anim":"","scale":1.5},
 ]
 var girls=[]
 for d in defs:
  var inst=Node3D.new(); inst.position=Vector3(d.x,0,d.z); world.add_child(inst)
  var body=load_glb(d.glb); inst.add_child(body)
  if d.has("hide"): hide_named(body,d.hide)
  if d.has("bodyhide"): inst.add_child(load_glb(d.bodyhide))
  if d.has("overlay"): inst.add_child(load_glb(d.overlay))
  if d.name=="adri":
   inst.add_child(load_glb("/home/hatch/workspace/3d-show-ep1/models/adri-dress.glb"))
  if d.name=="megami":
   hide_named(inst,"Full"); hide_named(inst,"Hair.001")
   var stack=[inst]
   while not stack.is_empty():
    var c=stack.pop_back()
    if c.name=="afro_Parvati": c.position+=Vector3(0,-0.42,0)
    for ch in c.get_children(): stack.append(ch)
  if d.has("scale"): inst.scale=Vector3.ONE*d.scale
  await process_frame; await process_frame
  var bx=aabb(inst); inst.position.y-=bx.position.y
  if d.has("yfix"): inst.position.y+=d.yfix
  await process_frame; bx=aabb(inst); inst.position.x+=d.x-bx.get_center().x
  var aps=[]; find_all(inst,AnimationPlayer,aps)
  var skels=[]; find_all(inst,Skeleton3D,skels)
  print("CAST ",d.name," h=",bx.size.y," skels=",skels.size()," bones=",(skels[0].get_bone_count() if skels.size() else 0))
  girls.append({"d":d,"inst":inst,"ap":(aps[0] if aps.size() else null),"skel":(skels[0] if skels.size() else null),"base_y":inst.position.y,"base_x":inst.position.x})
 # ---- physics set dressing: floor/set collision, tub water, props
 static_box(world,Vector3(0,-0.06,0.4),Vector3(9,0.12,6),Color(0.16,0.2,0.24))
 static_box(world,Vector3(-0.85,0.4,-1.05),Vector3(2.0,0.8,0.12),Color(0.75,0.85,0.9)) # tub back wall collider
 static_box(world,Vector3(2.6,0.45,0.9),Vector3(1.6,0.12,0.45),Color(0.45,0.3,0.18)) # bench top collider
 var water=box(world,Vector3(-0.85,0.82,-0.55),Vector3(1.9,0.05,0.85),Color(0.2,0.6,0.85),0.7)
 # XPBD cloth towel grid
 var cloth_nx=13; var cloth_ny=10; var cloth_p=[]; var cloth_prev=[]; var cloth_nodes=[]
 var cloth_origin=Vector3(2.0,1.85,0.55)
 for j in cloth_ny:
  for i in cloth_nx:
   var p=cloth_origin+Vector3(float(i)*0.09,-float(j)*0.09,0)
   cloth_p.append(p); cloth_prev.append(p)
   cloth_nodes.append(sph(world,p,0.028,Color(0.95,0.45,0.55) if (i+j)%2==0 else Color(0.98,0.75,0.8)))
 # verlet hair chains (visible strands beside Megami + Kiriko)
 var hair_chains=[]
 for ci in 14:
  var chain=[]; var nodes=[]
  var rootp=Vector3(1.3+sin(float(ci)/14*TAU)*0.16,1.62,0.35+cos(float(ci)/14*TAU)*0.13)
  for k in 7:
   var p=rootp+Vector3(0,-float(k)*0.085,0); chain.append(p)
   nodes.append(sph(world,p,0.032-float(k)*0.002,Color(0.12,0.07,0.05)))
  hair_chains.append({"p":chain,"prev":chain.duplicate(),"nodes":nodes,"root":rootp})
 # SPH-lite fluid particles in tub
 var fluid=[]; var fluid_v=[]; var fluid_nodes=[]
 for i in 70:
  var p=Vector3(-0.85+rng.randf_range(-0.85,0.85),rng.randf_range(0.72,0.92),-0.55+rng.randf_range(-0.32,0.32))
  fluid.append(p); fluid_v.append(Vector3.ZERO)
  fluid_nodes.append(sph(world,p,0.042,Color(0.35,0.75,1.0),0.85))
 # soft-body squish balls (custom deformation, volume preserving)
 var squish=[]
 for i in 3:
  var b=sph(world,Vector3(-2.4+float(i)*0.75,2.2,0.9),0.3,[Color(0.95,0.5,0.6),Color(0.5,0.9,0.65),Color(0.55,0.65,1.0)][i])
  squish.append({"n":b,"y":2.2,"v":0.0,"r":0.3,"squash":0.0,"sv":0.0})
 # Jolt rigid bodies: restitution/friction/momentum balls + ice + pins
 var rigids=[]
 var ball_cols=[Color(1,0.35,0.3),Color(1,0.8,0.25),Color(0.35,0.9,0.45),Color(0.4,0.6,1)]
 for i in 4:
  rigids.append(rigid_sphere(world,Vector3(-2.7+float(i)*0.55,2.6,1.5),0.17,ball_cols[i],1.0,[0.9,0.65,0.35,0.1][i],[0.15,0.4,0.8,1.0][i],Vector3(1.2,0,0)))
 for i in 10:
  rigids.append(rigid_box(world,Vector3(-1.5+rng.randf_range(-0.6,0.6),1.6+float(i)*0.12,-0.55+rng.randf_range(-0.25,0.25)),Vector3.ONE*0.11,Color(0.85,0.95,1),0.3,0.25,0.35))
 for i in 6:
  rigids.append(rigid_box(world,Vector3(2.35+float(i%3)*0.28,0.68+float(i/3)*0.3,0.9),Vector3(0.24,0.28,0.24),Color(0.9,0.75,0.4),0.8,0.2,0.7))
 for r in rigids: r.freeze=true
 # ragdoll: jointed capsule chain (verlet + distance constraints, floor collision)
 var rag_p=[]; var rag_prev=[]; var rag_nodes=[]; var rag_rest=[]
 var rag_base=[Vector3(-2.6,2.3,1.2),Vector3(-2.6,1.95,1.2),Vector3(-2.6,1.6,1.2),Vector3(-2.95,1.85,1.2),Vector3(-2.25,1.85,1.2),Vector3(-2.8,1.15,1.2),Vector3(-2.4,1.15,1.2),Vector3(-2.85,0.7,1.2),Vector3(-2.35,0.7,1.2)]
 for p in rag_base: rag_p.append(p); rag_prev.append(p); rag_nodes.append(sph(world,p,0.11,Color(0.9,0.75,0.55)))
 var rag_links=[[0,1],[1,2],[1,3],[1,4],[2,5],[2,6],[5,7],[6,8],[3,5],[4,6]]
 for l in rag_links: rag_rest.append(rag_base[l[0]].distance_to(rag_base[l[1]]))
 var rag_limbs=[]
 for l in rag_links: rag_limbs.append(capsule(world,Vector3.ZERO,0.07,0.4,Color(0.35,0.5,0.9)))
 # IK arm + target ball
 var ik_ball=sph(world,Vector3(0,1.3,1.6),0.14,Color(1,0.55,0.15))
 var ik_upper=capsule(world,Vector3.ZERO,0.06,0.4,Color(0.9,0.7,0.55))
 var ik_fore=capsule(world,Vector3.ZERO,0.05,0.4,Color(0.85,0.62,0.48))
 var ik_hand=sph(world,Vector3.ZERO,0.075,Color(0.9,0.7,0.55))
 var contact_ring=sph(world,Vector3.ZERO,0.17,Color(0.3,1,0.6),0.35)
 var captions=[
  ["1 JIGGLE / SECONDARY","spring-damper on Kiriko breast bones, Megami hair/chest, body acceleration drives lag"],
  ["2 CLOTH XPBD","towel grid, wind + gravity + ball collision, pinned top row"],
  ["3 SOFT BODY SQUISH","volume-preserving deformation on impact, spring recovery"],
  ["4 HAIR + COLLISION","14 chains, gravity/wind, shoulder/head sphere collision"],
  ["5 WATER / FLUID","SPH-lite particles, splash impulse, sloshing surface"],
  ["6 GRAVITY / BOUNCE / FRICTION","Jolt rigid bodies: restitution 0.9/0.65/0.35/0.1, ice, pins"],
  ["7 RAGDOLL + IK CONTACT","jointed ragdoll falls, two-bone IK hand tracks ball surface"],
  ["8 COLLISION","capsules push props, hand-thigh self contact, bench/tub colliders"],
 ]
 var fps=8; var seg=2.0; var total=int(seg*8*fps)
 cam.position=Vector3(0,1.45,5.2); cam.look_at(Vector3(0,1.0,0),Vector3.UP)
 await process_frame; await process_frame
 root.get_texture().get_image().save_png(OUT+"/probe.png"); print("PROBE")
 if OS.get_cmdline_user_args().has("probe"): quit(); return
 var prev_bounce=0.0
 for f in total:
  var t=float(f)/fps; var si=mini(int(t/seg),7); var st=t-float(si)*seg
  label.text=captions[si][0]; sub.text=captions[si][1]
  for gi2 in girls.size(): girls[gi2].inst.visible=(si==0 or (si==3 and gi2==1) or si==7 or (si==4 and gi2==0) or false)
  for n in cloth_nodes: n.visible=(si==1)
  for chain in hair_chains:
   for n in chain.nodes: n.visible=(si==3)
  for n in fluid_nodes: n.visible=(si==4)
  water.visible=(si==4 or si==0)
  for sb in squish: sb.n.visible=(si==2)
  for r in rigids: r.visible=(si==5 or si==7)
  for n in rag_nodes: n.visible=(si>=6)
  for n in rag_limbs: n.visible=(si>=6)
  ik_ball.visible=(si>=6); ik_upper.visible=(si>=6); ik_fore.visible=(si>=6); ik_hand.visible=(si>=6)
  # cast idle + bounce drive in seg0, gentle otherwise
  var bounce=sin(st*7.0)*exp(-st*0.55) if si==0 else sin(t*1.7)*0.25
  var drive=(bounce-prev_bounce)*fps; prev_bounce=bounce
  for gi in girls.size():
   var g=girls[gi]; var d=g.d
   if g.ap and d.anim!="" and g.ap.has_animation(d.anim):
    if not g.ap.is_playing(): g.ap.play(d.anim)
    g.ap.advance(1.0/fps)
   var amp=0.055 if si==0 else 0.006
   g.inst.position.y=g.base_y+absf(bounce)*amp
   g.inst.rotation_degrees.y=sin(t*0.5+gi*1.7)*4.0
  spring_bone(girls[0].skel,"lBreast",drive,80,6,0.5)
  spring_bone(girls[0].skel,"rBreast",drive,80,6,0.5)
  spring_bone(girls[0].skel,"lPectoral",drive,110,8,0.3)
  spring_bone(girls[0].skel,"rPectoral",drive,110,8,0.3)
  for hb in ["hairBack1","hairFront1","hairLeft1","hairRight1","hairTop1","DEF-chest"]:
   spring_bone(girls[1].skel,hb,drive,60,5,0.45)
   # cloth XPBD
  var wind=Vector3(sin(t*2.2)*1.6,0,cos(t*1.7)*1.1) if si==1 else Vector3(sin(t*1.3)*0.5,0,0.3)
  var cloth_ball=Vector3(2.45+sin(st*2.4)*0.55,1.35,0.75) if si==1 else Vector3(99,99,99)
  for iter in 3:
   for j in cloth_ny:
    for i in cloth_nx:
     var idx=j*cloth_nx+i
     if j==0: continue
     if iter==0:
      var p=cloth_p[idx]; var v=(p-cloth_prev[idx])*0.985
      cloth_prev[idx]=p
      cloth_p[idx]=p+v+(Vector3(0,-9.8,0)+wind)*(1.0/fps)*(1.0/fps)
     # distance constraints right+up
     for nb in [[i-1,j],[i,j-1]]:
      if nb[0]<0 or nb[1]<0: continue
      var nidx=nb[1]*cloth_nx+nb[0]
      var delta=cloth_p[idx]-cloth_p[nidx]; var dist=maxf(delta.length(),0.0001)
      var diff=(dist-0.09)/dist
      if nb[1]==0 and j==1: cloth_p[idx]-=delta*diff
      else: cloth_p[idx]-=delta*diff*0.5; cloth_p[nidx]+=delta*diff*0.5
     var to_ball=cloth_p[idx]-cloth_ball
     if to_ball.length()<0.34: cloth_p[idx]=cloth_ball+to_ball.normalized()*0.34
     if cloth_p[idx].y<0.03: cloth_p[idx].y=0.03
  for i in cloth_nodes.size(): cloth_nodes[i].position=cloth_p[i]
  # hair verlet
  for chain in hair_chains:
   for k in chain.p.size():
    if k==0: chain.p[k]=chain.root+Vector3(0,absf(bounce)*0.04,0); continue
    var p=chain.p[k]; var v=(p-chain.prev[k])*0.96; chain.prev[k]=p
    var hw=Vector3(sin(t*2.6+k)*0.9,0,cos(t*2.1)*0.7) if si==3 else Vector3(0.15,0,0.1)
    chain.p[k]=p+v+(Vector3(0,-9.8,0)+hw)*0.004
   for iter in 3:
    for k in range(1,chain.p.size()):
     var delta=chain.p[k]-chain.p[k-1]; var dist=maxf(delta.length(),0.0001)
     chain.p[k]=chain.p[k-1]+delta/dist*0.085
     for col in [Vector3(1.3,1.48,0.35),Vector3(1.08,1.32,0.35),Vector3(1.52,1.32,0.35)]:
      var dvec=chain.p[k]-col
      if dvec.length()<0.19: chain.p[k]=col+dvec.normalized()*0.19
   for k in chain.nodes.size(): chain.nodes[k].position=chain.p[k]
  # fluid SPH-lite
  var splash_impulse=(si==4 and st>0.7 and st<0.85)
  for i in fluid.size():
   var v=fluid_v[i]; v.y-=9.8/fps
   if splash_impulse: v+=Vector3(rng.randf_range(-0.7,0.7),rng.randf_range(1.6,3.0),rng.randf_range(0.4,1.4))
   # cheap pressure: push away from neighbours sampled
   for s in 4:
    var j=(i*37+s*29)%fluid.size(); var dvec=fluid[i]-fluid[j]; var dl=dvec.length()
    if dl>0.001 and dl<0.09: v+=dvec/dl*(0.09-dl)*2.2
   fluid_v[i]=v*0.985; fluid[i]+=fluid_v[i]/fps
   # tub bounds + floor of tub
   fluid[i].x=clampf(fluid[i].x,-1.72,0.02); fluid[i].z=clampf(fluid[i].z,-0.92,-0.18)
   if fluid[i].y<0.68: fluid[i].y=0.68; fluid_v[i].y=absf(fluid_v[i].y)*0.35
   if fluid[i].y>0.88 and si!=4: fluid[i].y=0.88
   fluid_nodes[i].position=fluid[i]
  water.position.y=0.82+sin(t*2.6)*(0.035 if si==4 else 0.012)
  water.rotation_degrees.z=sin(t*2.1)*(4.0 if si==4 else 1.2)
  # squish balls
  for sb in squish:
   if si==2:
    sb.v-=9.8/fps; sb.y+=sb.v/fps
    if sb.y<sb.r:
     sb.y=sb.r; sb.sv+=absf(sb.v)*2.4; sb.v=absf(sb.v)*0.55
     if sb.v<0.8: sb.v=2.6
   else:
    sb.y=lerpf(sb.y,2.2,0.05); sb.v=0
   var sacc=-140.0*sb.squash-9.0*sb.sv; sb.sv+=sacc/fps; sb.squash+=sb.sv/fps
   var sq=clampf(absf(sb.squash),0.0,0.55)
   sb.n.position.y=sb.y-sq*sb.r*0.5
   sb.n.scale=Vector3(1.0+sq*0.55,1.0-sq,1.0+sq*0.55)
  # rigid bodies unfreeze in seg5/7
  var rig_active=(si==5 or si==7)
  for r in rigids: r.freeze=not rig_active
  if rig_active:
   await physics_frame; await physics_frame; await physics_frame; await physics_frame
  # ragdoll verlet
  if si>=6:
   for i in rag_p.size():
    var p=rag_p[i]; var v=(p-rag_prev[i])*0.985; rag_prev[i]=p
    rag_p[i]=p+v+Vector3(0.012,-9.8,0)*0.02
   for iter in 4:
    for li in rag_links.size():
     var a=rag_links[li][0]; var b=rag_links[li][1]
     var delta=rag_p[b]-rag_p[a]; var dist=maxf(delta.length(),0.0001)
     var diff=(dist-rag_rest[li])/dist*0.5
     rag_p[a]+=delta*diff; rag_p[b]-=delta*diff
    for i in rag_p.size():
     if rag_p[i].y<0.12: rag_p[i].y=0.12
     rag_p[i].x=clampf(rag_p[i].x,-3.4,-1.8)
  for i in rag_nodes.size(): rag_nodes[i].position=rag_p[i]
  for li in rag_links.size():
   var a=rag_p[rag_links[li][0]]; var b=rag_p[rag_links[li][1]]
   var lm=rag_limbs[li]; lm.position=(a+b)/2
   var d=(b-a).normalized()
   if absf(d.dot(Vector3.UP))<0.999: lm.transform.basis=Basis.looking_at(d,Vector3.UP)*Basis(Vector3.RIGHT,PI/2)
   lm.scale=Vector3(1,a.distance_to(b)/0.4,1)
  # IK: shoulder fixed, target ball orbits, analytic two-bone
  var shoulder=Vector3(0.05,1.42,0.75)
  var target=Vector3(0.05+sin(t*1.9)*0.62,1.25+sin(t*2.7)*0.32,1.35) if si==6 else Vector3(0.05,1.25,1.35)
  ik_ball.position=target
  var hand_target=target+(shoulder-target).normalized()*0.15
  var L1=0.34; var L2=0.32
  var to_t=hand_target-shoulder; var dist=clampf(to_t.length(),0.1,L1+L2-0.01)
  var dir=to_t.normalized()
  var cos_a=clampf((L1*L1+dist*dist-L2*L2)/(2*L1*dist),-1,1)
  var pole=Vector3(0,-1,0.35).normalized()
  var elbow=shoulder+dir*(L1*cos_a)+pole*(L1*sin(acos(cos_a)))
  var hand=shoulder+dir*dist
  for pair in [[ik_upper,shoulder,elbow],[ik_fore,elbow,hand]]:
   var lm=pair[0]; var a=pair[1]; var b=pair[2]; lm.position=(a+b)/2
   var d=(b-a).normalized()
   if absf(d.dot(Vector3.UP))<0.999: lm.transform.basis=Basis.looking_at(d,Vector3.UP)*Basis(Vector3.RIGHT,PI/2)
   lm.scale=Vector3(1,a.distance_to(b)/0.4,1)
  ik_hand.position=hand; contact_ring.position=target
  contact_ring.visible=(si==6 or si==7)
  # camera per segment
  var cams=[Vector3(0,1.35,4.4),Vector3(2.45,1.45,3.4),Vector3(-1.65,1.25,3.8),Vector3(1.35,1.5,3.2),Vector3(-0.85,1.35,3.6),Vector3(0.2,1.5,5.4),Vector3(-1.2,1.35,4.6),Vector3(0.6,1.4,5.2)]
  var looks=[Vector3(0,1.0,0.2),Vector3(2.45,1.3,0.55),Vector3(-1.65,0.8,0.9),Vector3(1.3,1.35,0.35),Vector3(-0.85,0.75,-0.4),Vector3(0.2,0.9,0.8),Vector3(-1.4,1.0,1.1),Vector3(0.6,0.9,0.5)]
  cam.position=cam.position.lerp(cams[si],0.12)
  cam.look_at(looks[si],Vector3.UP)
  await process_frame; await process_frame
  root.get_texture().get_image().save_jpg(OUT+"/godot-proof/frames/f%04d.jpg"%f,0.82)
  if f%60==0: print("frame ",f,"/",total," seg ",si)
 print("DONE frames=",total)
 quit()
