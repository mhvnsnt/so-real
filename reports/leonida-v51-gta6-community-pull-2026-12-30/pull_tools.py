# Pull open-source GTA6 community tools (code only, no game assets/keys)
import json,subprocess,pathlib,sys
reg=json.loads(pathlib.Path(__file__).with_name("community-registry.json").read_text())
want=sys.argv[1:] or reg["key_tools"]
for r in want:
    dest=pathlib.Path("tools")/r.split("/")[-1]
    if not dest.exists(): subprocess.run(["gh","repo","clone",r,str(dest),"--","--depth","1"],check=False)
print("done",len(want))
# — Muse Cape
