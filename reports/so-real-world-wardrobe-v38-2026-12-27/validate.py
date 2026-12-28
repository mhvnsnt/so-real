import json,os,sys
B=os.path.dirname(os.path.abspath(__file__))
reg=json.load(open(B+'/wardrobe_registry.json')); world=json.load(open(B+'/world_actions.json')); inv=json.load(open(B+'/inventory.json'))
errs=[]
for c,v in reg['characters'].items():
 for k in ('default_outfit','secondary_outfit'):
  if k not in v: errs.append(f"{c} missing {k}")
 if v['default_outfit']['status']!='LOCKED_APPROVED': errs.append(f"{c} default not locked")
 if v['secondary_outfit']['status']!='SECONDARY_BUILD': errs.append(f"{c} secondary wrong")
for c in ('kiriko','megami'):
 s=reg['characters'][c]['secondary_outfit']['slots']
 if not s.get('top') or not s.get('bra'): errs.append(f"{c} secondary top/bra missing")
for a in ('eat','sleep','interact_talk','drive','club_dance'):
 if a not in world['actions']: errs.append(f"action {a} missing")
for a,v in world['actions'].items():
 for k in ('location','props','ik_targets','animation_source'):
  if k not in v: errs.append(f"{a} missing {k}")
if len(inv)<10: errs.append("inventory <10 glb")
print("characters",list(reg['characters']),"actions",len(world['actions']),"glb",len(inv))
print("VALIDATE","FAIL "+str(errs) if errs else "PASS")
sys.exit(1 if errs else 0)
