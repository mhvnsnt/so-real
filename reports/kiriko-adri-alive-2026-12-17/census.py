#!/usr/bin/env python3
import json, struct, hashlib, os, sys
def census(path):
    data=open(path,'rb').read()
    assert data[:4]==b'glTF'
    clen,ctype=struct.unpack('<I4s',data[12:20])
    g=json.loads(data[20:20+clen])
    nodes=g.get('nodes',[]); meshes=g.get('meshes',[]); skins=g.get('skins',[])
    anims=g.get('animations',[])
    # morph targets
    morph_names=set(); morph_count=0
    for m in meshes:
        for p in m.get('primitives',[]):
            t=p.get('targets',[])
            morph_count=max(morph_count,len(t))
        ext=m.get('extras',{})
        for n in ext.get('targetNames',[]) or []: morph_names.add(n)
    joint_names=[]
    for s in skins:
        joint_names.append([nodes[j].get('name','?') for j in s.get('joints',[])])
    all_joints=sorted(set(n for js in joint_names for n in js))
    face_kw=('jaw','lip','brow','eyelid','eye','cheek','nose','mouth','tongue','teeth','chin','forehead','squint','smile')
    face_bones=[n for n in all_joints if any(k in n.lower() for k in face_kw)]
    mesh_info=[]
    for m in meshes:
        verts=0
        for p in m.get('primitives',[]):
            acc=g['accessors'][p['attributes']['POSITION']]; verts+=acc['count']
        mesh_info.append({'name':m.get('name'),'verts':verts,'prims':len(m.get('primitives',[])),
                          'morph_targets':max([len(p.get('targets',[])) for p in m.get('primitives',[])]+[0])})
    anim_info=[]
    for a in anims:
        dur=0
        for s in a.get('samplers',[]):
            acc=g['accessors'][s['input']]
            if acc.get('max'): dur=max(dur,acc['max'][0])
        anim_info.append({'name':a.get('name'),'channels':len(a.get('channels',[])),'duration_s':round(dur,3)})
    return {'path':path,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),
      'generator':g.get('asset',{}).get('generator'),'nodes':len(nodes),
      'skins':len(skins),'joints_per_skin':[len(s.get('joints',[])) for s in skins],
      'unique_joint_bones':len(all_joints),'joint_bones':all_joints,
      'face_bones':face_bones,'meshes':mesh_info,
      'morph_target_count_max':morph_count,'morph_names':sorted(morph_names),
      'animations':anim_info,
      'materials':[m.get('name') for m in g.get('materials',[])]}
if __name__=='__main__':
    out={}
    for p in sys.argv[1:]:
        p=os.path.expanduser(p); out[os.path.basename(p)]=census(p)
        c=out[os.path.basename(p)]
        print(os.path.basename(p),c['bytes'],'joints',c['unique_joint_bones'],'face',len(c['face_bones']),
              'morphs',c['morph_target_count_max'],c['morph_names'][:5],'anims',[(a['name'],a['duration_s']) for a in c['animations']],
              'meshes',[(m['name'],m['verts']) for m in c['meshes']])
    json.dump(out,open(os.path.expanduser('~/workspace/3d-show-casting/kiriko-adri-alive/work/census-raw.json'),'w'),indent=1)
