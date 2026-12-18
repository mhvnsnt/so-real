# Voice weights + interactive show architecture (2026-12-17)

## Voice: researched picks (license-checked Dec 2026 comparisons)
- **Kokoro-82M** (Apache-2.0 code+weights, 54 preset voices, CPU-fast): default
  cast voices, one preset per girl, commercial-safe. No cloning.
- **Qwen3-TTS 0.6B/1.7B** (Apache-2.0, 3-second voice cloning, streaming,
  10 languages): custom per-character voice weights from a short reference
  clip the owner approves; commercial-safe.
- Chatterbox (MIT, expressive, paralinguistic tags) — retired Aug 2026,
  usable but unmaintained; backup only.
- F5-TTS / XTTS-v2 weights are non-commercial — NOT for the show's
  production voices.
Plan: Kokoro presets now for scratch dialogue; Qwen3-TTS clone per girl
(Pond bright/bouncy, Kiriko sultry/slow, Adri bright, Megami deep) from
owner-approved reference takes; prosody dials per identity JSON
(rate, pitch, emotion/exaggeration, pause style). Lip-sync: viseme track
from TTS phoneme timings -> jaw/lip-corner/lip-lower dials already wired
in scene.py (viseme cycle is the placeholder until timings land).

## Interactive-capable show (no on-screen controls)
- Same scene graph runs two ways: (1) rendered episode (camera authored,
  no HUD/controls ever in frame), (2) Godot runtime with the same rigs,
  identity JSONs, cloth and Leonida data for optional interactive beats.
- Per-girl identity JSON = personality dials: sway rate/amplitude, blink
  period, gaze behaviour, talk gesture style, smile/brow baselines,
  finger-curl style, voice preset + prosody. New girls get a JSON, not
  new code.
- Face dial stack (bone-driven until morph re-export lands): jaw, lip
  corners (smile + viseme width), lip lower, brows (raise + asymmetry),
  eyelids (blink/wink), eyes (gaze + saccades), head/neck gaze split.
- Animation expansion path: Rigify/mocap retarget (Mixamo/ActorCore)
  onto each girl's own rig; procedural identity layer stays on top.
