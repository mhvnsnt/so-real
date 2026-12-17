# Cloth materials library — presets (v5)

One solver, material = parameter set. Every preset: friction (slide vs
skin), stretch stiffness, compression (bunch/ball), bend (wrinkle scale),
pre-tension (hug), thickness offset, **stretch_limit** (hard strain limit —
fabric panel never opens holes), **tear_strain** (seam stitches only break;
fabric itself never tears in-panel).

| preset | friction keep | stretch | compress | bend | pre-tension | thickness | stretch limit | seam tear |
|---|---|---|---|---|---|---|---|---|
| swim | 0.85 | 0.97 | 0.45 | 0.40 | 0.93 | 1.0 | 1.35x | 2.2x |
| cotton | 0.75 | 0.98 | 0.55 | 0.35 | 0.99 | 1.3 | 1.18x | 1.9x |
| satin | 0.97 | 0.95 | 0.40 | 0.18 | 0.98 | 0.8 | 1.22x | 1.8x |
| denim | 0.70 | 0.995 | 0.70 | 0.65 | 0.995 | 1.8 | 1.08x | 2.6x |
| leather | 0.72 | 0.99 | 0.65 | 0.60 | 0.99 | 1.6 | 1.12x | 2.8x |
| mesh | 0.82 | 0.92 | 0.35 | 0.22 | 0.95 | 0.7 | 1.55x | 1.7x |
| latex | 0.88 | 0.90 | 0.50 | 0.30 | 0.88 | 0.9 | 1.80x | 2.4x |
| sticky | 0.30 | 0.94 | 0.45 | 0.40 | 0.93 | 1.0 | 1.60x | 2.0x |

Sticky is the glue/slime consistency kept as its own material (rest-hug +
high friction), per owner — never the default for fabric.

Textures: preset color tint in solver; pattern/color library from Pond
bikini library (18 sets, any color/pattern) applies on top — cut x pattern
x color x material preset are independent axes.

Usage: `blender -b --python cloth_v5.py -- --render --preset denim`
