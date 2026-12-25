#!/bin/bash
cd /home/hatch/workspace/universal-dials-dec19-pilot/src/pack62chunks
TOKEN=$(gh auth token)
for i in $(seq -w 0 26); do
  curl -sL -H "Authorization: Bearer $TOKEN" -o part0$i.b64 "https://raw.githubusercontent.com/mhvnsnt/XXXSL-assets/9e7d85138d73f909db39cba10fd7c69f1ed08858/reports/renderhub-2026-12-18/packs/62-spirited-girl-genesis-9/part0$i.b64" &
  while [ $(jobs -r | wc -l) -ge 9 ]; do sleep 2; done
done
wait
ls -la > ../pack62_fetch.log; echo DONE >> ../pack62_fetch.log
