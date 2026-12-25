#!/bin/bash
cd /home/hatch/workspace/universal-dials-dec19-pilot
python3 -u scripts/soft_render.py proof/eirie_cfg.json > proof/eirie_render.log 2>&1
python3 -u scripts/soft_render.py proof/g9_cfg.json > proof/g9_render.log 2>&1
echo ALLDONE > proof/render_rest.done
