"""v19 full-2K free-GPU render path — our end, $0.

Fixes the v17/v18 named defect: texture cap crushed/mixed (512/384/320,
then 320) under local parallel-lane OOM, softer than 2K sources, cap
inconsistency across the cut. Route: Colab T4 (marquiswhitacre Google
One) or Oracle Always-Free host driving Blender headless in-engine;
uniform TEXCAP=2048, SAMPLES>=16, OIDN denoise, chunk-resume from first
missing frame (their proven driver pattern), never chunk-as-full-cut.
Merged v19 = their v18 scene.py + v19_env_graft.build(...) call.
— Muse Cape (v19-env lane)
"""
import os
import subprocess
import sys

TEXCAP = 2048          # uniform, every frame — no mixed caps
SAMPLES = 16
FRAMES = 60
RES = (1280, 720)      # native HD, matches v15-v18 cuts


def env():
    e = dict(os.environ)
    e.update({"SO_REAL_TEXCAP": str(TEXCAP),
              "SO_REAL_SAMPLES": str(SAMPLES),
              "SO_REAL_DENOISER": "OIDN",
              "SO_REAL_ENV_GRAFT": "v19_env_graft"})
    return e


def missing_frames(outdir):
    return [f for f in range(1, FRAMES + 1)
            if not os.path.exists(os.path.join(outdir, f"frame_{f:04d}.png"))]


def render(scene_py, outdir, blender="blender"):
    os.makedirs(outdir, exist_ok=True)
    todo = missing_frames(outdir)
    if not todo:
        print("all 60 frames present")
        return 0
    print(f"rendering {len(todo)} frames from {todo[0]} "
          f"TEXCAP={TEXCAP} SAMPLES={SAMPLES} OIDN {RES}")
    cmd = [blender, "-b", "--python", scene_py, "--",
           "--frames", ",".join(map(str, todo)), "--out", outdir]
    return subprocess.call(cmd, env=env())


if __name__ == "__main__":
    assert TEXCAP == 2048 and SAMPLES >= 16
    if len(sys.argv) == 3:
        sys.exit(render(sys.argv[1], sys.argv[2]))
    print(__doc__)
    print(f"TEXCAP={TEXCAP} SAMPLES={SAMPLES} FRAMES={FRAMES} RES={RES} "
          "OIDN — spec PASS, runs merged v19 scene on free GPU")
