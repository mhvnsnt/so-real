#!/bin/bash
# Uniform-2K free-GPU driver (Colab T4/Oracle $0): replaces v21 CPU
# caps TEXCAP=256/GIRL512/SAMPLES=1. Run after asset bundle in repo.
export FPS=12 DUR=5 SAMPLES=16 ATHR=0.01 BOUNCES=6 TEXCAP=2048 GIRL_CAP=2048 PROP_CAP=2048 PED_CAP=1024 DENOISE=1 TIME=${TIME:-day}
blender -b --python scene.py -- anim
# — Muse Cape (v22-env lane)
