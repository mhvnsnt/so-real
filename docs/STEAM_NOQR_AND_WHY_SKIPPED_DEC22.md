# Steam no-QR sign-in + why cars/buildings kept skipping (Dec 22 2026)

Owner Dec 22 02:04 CST: do the Steam thing without QR, he can approve
the Steam sign-in without QR; cars/buildings still not textured; answer
why, then get it done.

## Why it kept skipping, plain
1. DepotDownloader pull was wired Dec 20 but never authenticated:
   manifests/ is empty, no cached login token on disk. Anonymous test
   was refused ("App 389730 is not available from this account").
   Every lane after that upgraded the temporary CC0 city instead of
   finishing the one auth step, so Steam material never landed.
2. Lanes kept asking for QR scan. Owner said approve-tap instead.
   That was the blocker repeated, not solved.
3. Scene lanes also shipped chunks (v13 30/60 frames, traffic car
   invisible) and called it upgrade; texture work was real (full PBR
   ground/facade) but cars stayed covered/procedural-shaped and
   background stayed flat on the right.

## No-QR route (DepotDownloader README, verified on disk)
`-username vil3m` prompts password interactively in the terminal,
then Steam Guard sends an approve tap to Steam Mobile. No QR scan,
no code typing. `-remember-password` caches the token; later pulls
unattended. Script: scripts/pull_owned_noqr.sh
Usage: pull_owned_noqr.sh <app> <filelist> <dir>
Apps owned: TEKKEN 7 389730, WWE 2K19 817130, WWE 2K20 1015500,
WWE 2K22 1255630. Selective filelists in filelists/ (animations/
models first, size-capped; full installs 220GB do not fit 52G free).

## Exact remaining step (parent/live browser + owner tap)
Password entry cannot come from Secure Vault into CLI (vault values
are not readable back). Parent agent runs pull_owned_noqr.sh in a
PTY, password entered through the approved credential route for
steamcommunity.com saved login, owner taps Approve in Steam Mobile.
Then manifest-only all 4 apps, selective download, extraction
(WrestleMINUS 2K19/20, repak/FModel Tekken 7, CakeTools 2K22),
game-derived files local-only never committed, labelled by source.
Cars/buildings/ground textures from extracted arena/stage material
slot into Leonida scene replacing temporary city piece by piece.

## Meanwhile (this lane)
v14 scene upgrade running: uncovered textured traffic + parked car
visible in frame, facade spans cover background, full PBR ground,
full 60-frame native HD cut, locked walk/blend/hair/floor gates.
Temporary city labelled temporary, never claimed GTA/Steam.
