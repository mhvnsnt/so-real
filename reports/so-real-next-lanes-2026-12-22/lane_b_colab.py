# Colab/Oracle free-GPU driver: full-2K Leonida re-render (Lane B)
# Run after Lane A assets land in repo. $0: Colab T4 / Oracle A1.
import os, subprocess, sys
assert os.path.exists("scene.py"), "Lane A: land scene.py + assets first"
env = dict(os.environ, TEXCAP="2048", SAMPLES="16", OIDN="1",
           RES_X="1280", RES_Y="720", FRAMES="1-60")
print("TEXCAP gate:", env["TEXCAP"])
subprocess.run([sys.executable, "scene.py"], env=env, check=True)
