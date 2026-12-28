import pathlib,subprocess
r=pathlib.Path(__file__).parent
assert (r/"REPORT.md").exists() and "levels.rpf" in (r/"REPORT.md").read_text()
assert all((r/"gta6_slots"/d).is_dir() for d in ["buildings","cars","textures","map"])
out=subprocess.check_output(["python3",str(r/"gta6_loader.py")]).decode(); assert "fallback" in out or "GTA6" in out
print("GATES PASS",out.strip())
