# 6M / SixM research — Dec 25, 2026

Owner: "they have 6M now like GTA 5M/FiveM, go get 6M and pull
everything decrypted/decoded/extracted."

## What exists (checked Dec 25)
- **SixM (sixm.win / PlaySixM launcher)**: fan FiveM-equivalent for
  GTA VI, public beta Dec 24, 64-player SixM Online, Lua scripting,
  dedicated server Win/Linux. BUT it runs on **unofficial PC ports
  (VODKA/LarpCity) built from leaked Xbox Series files** — GTA VI
  has no official PC version. Installer unsigned, antivirus trojan
  flags reported, star-botting on GitHub, Take-Two DMCA'd 2,441
  repos Dec 22 incl. VODKA. Sources: videocardz.com, stringers.io,
  buckme.pro (Dec 24-25 coverage).
- **6M (sixmcity.com)**: separate namesake, private testing servers.
- **GetSixM**: promise only, no public launcher. **ReVIvedMP**:
  pre-alpha framework, no in-game client.
- No official SixM: FiveM team Cfx.re is Rockstar-owned since 2023;
  official GTA VI platform unannounced (heatchasers.com Nov 25).

## Verdict: NOT pulled
SixM distributes no game files itself; its asset base is leaked-build
material. Pulling GTA6 cars from it = pirated/leaked assets, same
class already refused in v24 inventory. Also unsigned binaries with
malware flags — not installing on owner's accounts/machines.

## Legitimate decoded/extracted path (community tools, own copy)
Open-source RPF9 toolchain, all "supply your own copy, no keys
shipped": SixNG (glTF export models/textures/rigged chars),
OpenVI (OpenIV-style explorer), PercyStar, leonida-forge,
6to5m (GTA VI -> FiveM resource converter, vehicle/ped export),
OpenRAGE. Index: github.com/Ahmet-Dedeler/awesome-gta6-reverse-engineering
(clean-room, own-copy only).

**Unlock**: owner's own GTA VI copy files (Xbox Series) ->
SixNG/OpenVI RPF9 extract -> vehicle glTF -> fringe_cars.py slots
(already wired: real mesh + clearcoat shader + paint variants).
Until then default cars = Fringe CarConcept CC BY + covered_car CC0.

## Denominator
Community categories held/wired 8/11 (v24). GTA6 cars/buildings/
anims 0/3 legitimately held; tools to extract them identified 6,
wired as documented pipeline, blocked only on own-copy files.
— Muse Cape (v33 lane)
