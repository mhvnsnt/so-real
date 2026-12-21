# Xbox + Steam connect -> So Real wiring (Dec 20, 2026)

Owner order: connect Xbox and Steam accounts, inventory games, pull
modding-community extracted/decrypted material for games he owns, wire
into So Real, show video, land in repo.

## Accounts checked (saved logins, metadata only, no values read)
- Microsoft/Xbox: saved login on live.com in Secure Vault, available.
  Parallel lane signed in via parent browser Dec 20: Game Pass Ultimate
  active, No Man's Sky included on PC/cloud/Xbox, no purchase made,
  console install skipped (31.63 GB vs 33.1 GB free).
- Steam: saved login on steamcommunity.com in Secure Vault, available.
  Library contents NOT yet enumerated: that needs the parent agent's
  signed-in live browser (generic subagents cannot operate it).
  Highest-value checks, do not assume ownership: GTA V, No Man's Sky,
  WWE 2K, Tekken 7/8, RDR2.
- No xbox.com / steampowered.com vault entries; live.com and
  steamcommunity.com are the saved routes. Agent clicks sign-in,
  no homework taps, no password cards for saved logins.

## Games inventory (exact state)
| Game | Owned/access | Readable files held? |
|---|---|---|
| GTA VI (Xbox Series X) | Owned, console install, story beaten, Save Garage route held | No. Console package encrypted; saves hold layout/catalogue/schema only |
| No Man's Sky | Game Pass Ultimate included PC/cloud/Xbox | No GAMEDATA/PCBANKS held yet; PC install route is the unlock |
| Steam library | Account saved, contents unenumerated | Unknown until parent browser enumerates |

Audit this lane: 0 readable .rpf/.xvc/.msixvc archives in workspace.

## Lawful own-copy route, plain
Owning a game lets us extract from our own readable copy with modding
tools. It does not make downloading someone else's extracted/pirated
copy lawful, so no pirated archives or leaked builds are pulled, ever.
Every legitimate modding tool works the same way: tool ships no game
files, exports from your own install. That is the route wired here.

## Tools pulled / held
- Pulled this lane: SteamRE/DepotDownloader shallow clone, GPL-2.0,
  commit d4a47ed, at tools/DepotDownloader (workspace only, not
  committed). Downloads owned Steam depots headlessly once the library
  is enumerated and sign-in is done in the parent browser. Clone only,
  not built/run this lane.
- Already held: SixNG, vicerpf, gta6-explorer, openRAGE, OpenVI
  (built/run), forge9, rage-tools-vi, xvdtool, XvdTool.Streaming,
  CikExtractor, xodus, CodeWalker Core, rpfd, FiveM stack, Sollumz,
  HGPAKTool, MBINCompiler, NMSDK/NMSE/pyMHF.
- Export pipeline wired: gta6-source-pull-dec20/pipeline/export_gta6.sh
  plus xbox_readable_audit.py routing by input type.

## So Real wiring slots (replace temporary city piece by piece)
- Leonida placements/cars/NPCs/female walk-idle clips/textures/
  lighting/weather: on readable GTA unlock, export local-only,
  never committed, labelled by source game.
- GTA V / FiveM living-city systems + Sollumz/CodeWalker interiors:
  on Steam/GTA V readable copy.
- NMS generation tables: on PCBANKS landing.
- Temporary CC0 city stays upgraded until real material replaces it;
  never removed before replacement (v9 mistake), never claimed GTA.

## Video proof
Universal walk Leonida v10 (restored temporary city, locked
idle->walk->idle own-rig walks, hair/floor/self-collision gates):
720x404, 10fps, 3.2s, sha256 61c4a9d2... Fresh render owed: shared VM
load average 26 this lane, prior fresh renders OOM-killed; v10 cut is
the current proof, not a fresh render. Defects: grain, 10fps choppy,
covered cars read procedural-shaped, background buildings flat,
no traffic/voice.

## Next ranked
1. Parent browser: enumerate Steam library with saved login; then
   DepotDownloader/SteamCMD headless download of owned PC copies
   (Windows depots), readable, extract with held tools.
2. NMS Game Pass PC install -> PCBANKS -> generation pipeline.
3. GTA VI readable own-copy folder / PC release -> OpenVI export
   immediately into So Real slots above.
4. Fresh higher-sample render when VM memory/load frees.
