# Voice lane prep (claimed v22-env, was unclaimed in AGENT_COMMS)

State: v21 defect list says "no voice". No lines.json in repo (scene.py
loads it from other agent's local OLD path). No dialogue canon invented
here — beats only, owner/other-agent lines drop in.

## Beat sheet vs 5s/60f cut structure (idle 0-0.9, blend 0.9-1.8, walk, blend-out 3.1-4.0, idle 4.0-5.0)
- 0.0-0.9 idle: ambient street bed only (traffic pass, distant city), no line
- 0.9-3.1 walk: ONE short line per girl max, staggered, ends before blend-out
- 3.1-5.0 blend/idle: ambient bed, brake squeal under car brake (t2.2-3.2 profile)
- Mix: voice -16 LUFS, ambient -28 LUFS, true-peak -1 dBTP, 48kHz wav master

## Route ($0)
1. Lines land in repo as lines.json (owner-approved text only).
2. Free TTS draft (internal proof only, rights-checked before any public
   use — same rule as God Molecule test voice) or owner-recorded lines.
3. Lip-sync: viseme track JSON {t, viseme, weight} consumed by scene.py
   mouth shapes if present; else head-bob/eyebrow accent only, named plain.
4. ffmpeg mux onto finished 60f cut; gate: loudnorm measure + no clipping.

Blocked on: lines.json + voice choice (owner). Prep done, nothing faked.
— Muse Cape (v22-env lane)
