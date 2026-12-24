#!/bin/bash
cd ~/workspace/universal-walk-leonida-v27/work
for w in $(seq 1 720); do AV=$(free -m|awk 'NR==2{print $7}'); NB=$(pgrep -c -x blender||true); [ "$AV" -gt 1400 ] && [ "$NB" -eq 0 ] && break; echo "A2 wait avail ${AV} blender ${NB} $(date)"; sleep 15; done
echo "A2 start avail $AV $(date)"
timeout 2400 ~/workspace/tools/blender-5.3.1-linux-x64/blender -b --python a2_compose.py > a2.log 2>&1; echo "A2 exit $?"
tail -20 a2.log
bash render_driver.sh
