extends SceneTree
const OUT:="/home/hatch/workspace/3d-show-ep1"
func _load(p:String)->Node3D:
	var doc:=GLTFDocument.new(); var st:=GLTFState.new()
	var err:=doc.append_from_file(p,st); print("GLB ",p," err=",err)
	if err!=OK: return null
	return doc.generate_scene(st) as Node3D
func _anim(n:Node)->AnimationPlayer:
	if n is AnimationPlayer: return n
	for c in n.get_children():
		var r:=_anim(c)
		if r: return r
	return null
func _hide(n:Node,s:String)->void:
	if n is MeshInstance3D and s in n.name: (n as MeshInstance3D).visible=false; print("HIDE ",n.name)
	for c in n.get_children(): _hide(c,s)
func _skels(n:Node,out:Array)->void:
	if n is Skeleton3D: out.append(n)
	for c in n.get_children(): _skels(c,out)
func _copy_pose(inst:Node)->void:
	var sk:Array=[]; _skels(inst,sk)
	if sk.size()<2: return
	var src:Skeleton3D=sk[0]
	for k in range(1,sk.size()):
		var dst:Skeleton3D=sk[k]
		for i in dst.get_bone_count():
			var j:=src.find_bone(dst.get_bone_name(i))
			if j>=0:
				dst.set_bone_pose_position(i,src.get_bone_pose_position(j))
				dst.set_bone_pose_rotation(i,src.get_bone_pose_rotation(j))
				dst.set_bone_pose_scale(i,src.get_bone_pose_scale(j))
func _box(parent:Node,pos:Vector3,size:Vector3,col:Color,alpha:=1.0)->MeshInstance3D:
	var mi:=MeshInstance3D.new(); var bm:=BoxMesh.new(); bm.size=size; mi.mesh=bm; mi.position=pos
	var m:=StandardMaterial3D.new(); m.albedo_color=Color(col,alpha)
	if alpha<1.0: m.transparency=BaseMaterial3D.TRANSPARENCY_ALPHA
	m.roughness=0.25; mi.material_override=m; parent.add_child(mi); return mi
func _init()->void: _run()
func _run()->void:
	DirAccess.make_dir_recursive_absolute(OUT+"/frames")
	var world:=Node3D.new(); root.add_child(world)
	var env:=WorldEnvironment.new(); var e:=Environment.new()
	e.background_mode=Environment.BG_COLOR; e.background_color=Color(0.1,0.16,0.18)
	e.ambient_light_source=Environment.AMBIENT_SOURCE_COLOR; e.ambient_light_color=Color(0.85,0.9,0.95); e.ambient_light_energy=1.0
	env.environment=e; world.add_child(env)
	var sun:=DirectionalLight3D.new(); sun.rotation_degrees=Vector3(-55,-25,0); sun.light_energy=1.6; world.add_child(sun)
	var fill:=OmniLight3D.new(); fill.position=Vector3(0,2.6,1.5); fill.light_energy=1.2; world.add_child(fill)
	var setn:=_load(OUT+"/locker_room_set.glb")
	if setn: world.add_child(setn)
	# Roles: Kiriko IMPULSE in tub, Adri GROUNDED right, Megami PROPHET left filming
	var kiriko:=Node3D.new(); kiriko.position=Vector3(-0.7,0.02,-0.55); kiriko.rotation_degrees.y=-8; world.add_child(kiriko)
	var kb:=_load("/home/hatch/workspace/3d-show-casting/fix2/kimiko-fixed.glb")
	if kb: kiriko.add_child(kb); _hide(kb,"Kiriko Mesh")
	var bh:=_load("/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_body_hide.glb")
	if bh: kiriko.add_child(bh)
	var ov:=_load("/home/hatch/workspace/3d-show-casting/fix2/fit/godot-proof/models/kimiko_2k26_thea_fitted.glb")
	if ov: kiriko.add_child(ov)
	var adri:=Node3D.new(); adri.position=Vector3(1.15,0,-0.15); adri.rotation_degrees.y=18; world.add_child(adri)
	var ab:=_load(OUT+"/models/Adri-served.glb")
	if ab: adri.add_child(ab)
	var ao:=_load(OUT+"/models/adri-dressed.glb")
	if ao: adri.add_child(ao)
	var megami:=Node3D.new(); megami.position=Vector3(-2.35,0,0.35); megami.rotation_degrees.y=-28; world.add_child(megami)
	var mb:=_load(OUT+"/models/megami-capture.glb")
	if mb: megami.add_child(mb)
	# Water surface in tub + ice cubes + flood + phone
	var water:=_box(world,Vector3(-0.7,0.8,-0.55),Vector3(1.95,0.05,0.85),Color(0.35,0.75,0.9),0.72)
	var ice:Array=[]
	var rng:=RandomNumberGenerator.new(); rng.seed=7
	for i in 26:
		var c:=_box(world,Vector3(-0.7+rng.randf_range(-0.85,0.85),0.85,-0.55+rng.randf_range(-0.32,0.32)),Vector3.ONE*rng.randf_range(0.05,0.09),Color(0.9,0.97,1.0),0.9)
		c.rotation_degrees=Vector3(rng.randf_range(0,40),rng.randf_range(0,40),0); ice.append(c)
	var flood:=_box(world,Vector3(-0.2,0.012,0.55),Vector3(0.1,0.02,0.1),Color(0.35,0.7,0.9),0.55)
	flood.visible=false
	var phone:=_box(world,Vector3(-0.05,0.9,-0.02),Vector3(0.09,0.02,0.18),Color(0.05,0.05,0.08))
	_box(phone,Vector3(0,0.012,0),Vector3(0.078,0.004,0.165),Color(0.3,0.7,1.0))
	var splash:=CPUParticles3D.new(); splash.position=Vector3(-0.7,0.9,0.05); splash.amount=140; splash.lifetime=0.7
	splash.direction=Vector3(0,1,0.6); splash.spread=35; splash.initial_velocity_min=1.2; splash.initial_velocity_max=2.4
	splash.gravity=Vector3(0,-6,0); splash.scale_amount_min=0.012; splash.scale_amount_max=0.03
	splash.color=Color(0.7,0.9,1,0.8); splash.emitting=false; world.add_child(splash)
	var cam:=Camera3D.new(); cam.fov=46; world.add_child(cam); cam.current=true
	await process_frame; await process_frame; await process_frame
	var kap:=_anim(kiriko); var aap:=_anim(adri)
	print("KIRIKO ANIMS ",kap.get_animation_list() if kap else "none")
	print("ADRI ANIMS ",aap.get_animation_list() if aap else "none")
	if kap and kap.has_animation("KirikoIdle"): kap.play("KirikoIdle")
	if aap and aap.has_animation("AdriIdle"): aap.play("AdriIdle")
	var ice_base:Array=[]
	for c in ice: ice_base.append(c.position)
	for f in 225:
		var t:=float(f)/15.0
		# camera slow push-in, dip low for flood at end
		var push:=clampf(t/15.0,0,1)
		cam.position=Vector3(lerpf(0.25,0.0,push),lerpf(1.55,1.15,push),lerpf(5.6,4.7,push))
		cam.look_at(Vector3(-0.45,0.95,-0.45),Vector3.UP)
		# Kiriko shifts at 9s -> slosh
		var shift:=smoothstep(8.6,9.4,t)*0.14
		kiriko.position.x=-0.7+shift; kiriko.rotation_degrees.z=sin(clampf((t-8.6)*2.2,0,3.0))*2.5 if t>8.6 else 0.0
		var slosh:=0.012+ (0.05*exp(-absf(t-9.6)) if t>8.6 else 0.0)
		water.position.y=0.8+sin(t*2.4)*slosh; water.rotation_degrees.z=sin(t*1.9)*slosh*55.0
		water.scale.y=1.0
		for i in ice.size():
			var c:MeshInstance3D=ice[i]; var b:Vector3=ice_base[i]
			c.position=Vector3(b.x+shift*0.6+sin(t*1.7+i)*0.012,0.85+sin(t*2.6+i*1.37)*0.018+slosh*0.6,b.z+cos(t*1.4+i)*0.01)
			c.rotation_degrees.y+=0.4; c.rotation_degrees.x=sin(t*2.0+i)*14.0
		# phone buzz creep 4-8s toward edge, jitter
		var creep:=smoothstep(4.0,8.0,t)*0.16
		phone.position=Vector3(-0.05+creep+ (sin(t*70.0)*0.004 if t>4.0 and t<8.2 else 0.0),0.9,-0.02+creep*0.35)
		phone.rotation_degrees.y=creep*160.0
		# flood from 10s
		if t>10.0:
			flood.visible=true; splash.emitting=t<11.6
			var g:=smoothstep(10.0,14.2,t)
			flood.scale=Vector3(lerpf(0.1,4.6,g),1,lerpf(0.1,2.6,g))
			flood.position=Vector3(-0.2,0.012,0.55)
			water.position.y-=g*0.1
		if kap: kap.advance(1.0/15.0)
		if aap: aap.advance(1.0/15.0)
		if f%3==0: _copy_pose(kiriko); _copy_pose(adri)
		await process_frame
		root.get_texture().get_image().save_png(OUT+"/frames/f%04d.png"%f)
		if f%90==0: print("FRAME ",f)
	print("DONE"); quit()
