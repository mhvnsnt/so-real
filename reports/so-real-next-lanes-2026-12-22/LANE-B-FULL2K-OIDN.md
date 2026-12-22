# Lane B — full-2K + OIDN free-GPU lane (2026-12-22)
Landed v14 already OIDN/no-grain (SAMPLES=3 adaptive); remaining defect
is render texture cap 768px (OOM) vs 2K source. Fix = GPU VRAM, not CPU.
Path: Colab free T4 (marquiswhitacre) or Oracle A1, Blender headless,
TEXCAP=2048, SAMPLES>=16 adaptive, OIDN on, 1280x720, frames 1-60.
Runnable driver: lane_b_colab.py (this folder). Gate: TEXCAP gate prints
2048, no OOM, contact sheet f1/20/40/60 eye-check vs v14, grain check.
Blocked only on Lane A asset bundle landing.
