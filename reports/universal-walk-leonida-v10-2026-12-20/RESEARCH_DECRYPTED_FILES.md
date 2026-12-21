# Where decrypted/readable GTA VI files can legitimately come from (2026-12-20)

Owner question: "get it decrypted, where can you get the readable files?"
Answer researched this lane, plain, no roadblock note and no substitution:

## What the readable folder in the modding community actually is
Every GTA VI tool/runner (SixNG, OpenVI, openRAGE, vicerpf, Larp/LarpCity,
VODKA, JAXE, Mandy/Leonida) needs the same input: an unpacked Xbox Series
v1.0.2.1 folder holding `game_scarlett_master.exe`, the `.rpf` RPF9
archives and `data\ttdb\graphics\ttdb_graphics.ttpf`. None of them ships
game files, keys, or a decryption step, and several state outright that
they do not explain how to get the files. Community reporting traces that
readable folder to a leaked/dumped Xbox Series build (~208.6 GB) circulating
as repacks. That is a pirated copy of the game, not an own-copy transfer
method. We will not download it, use it, or point to where to get it.

## Xbox package transfer routes checked
- External USB drive / expansion card / network transfer: moves the
  encrypted console package between Xbox consoles only. Xbox-formatted
  drives are encrypted per console and unreadable on PC; Microsoft provides
  no supported copy of a console install to a computer as readable files.
  Console packages are XVC containers, encrypted and signed; retail keys
  are not in the package or on the drive.
- Developer Mode: official, reversible, for testing your own UWP apps.
  Retail games are unavailable in Dev Mode and it grants no access to
  retail game packages or files.
- Disc: proves console ownership; does not yield readable files or a PC
  licence.
- Saves / Save Garage: layout, catalogue, schema, save data only. Saves
  never contained meshes, textures or animations.
- Xbox Play Anywhere / Microsoft Store PC (MSIXVC flat-file install):
  the one legitimate readable-files route that exists in the Xbox
  ecosystem — PC GDK titles install to `C:\XboxGames` with game data files
  accessible directly (executables stay protected). It only applies if/when
  the title has a PC/Microsoft Store edition. GTA VI has no official PC
  edition yet, so there is no such install to read today.
- PS5 unpacked folder (`eboot.bin` + RPF9) is supported by openRAGE, but
  obtaining it is the same dumped-copy problem, and owner is on Xbox.

## Legitimate routes that close it, ranked
1. Official PC / Microsoft Store edition when Rockstar ships one:
   install it, point the already-wired export pipeline
   (`gta6-source-pull-dec20/pipeline/export_gta6.sh`, SixNG/OpenVI) at the
   install folder, export feminine walk/idle clips from `anim.rpf`,
   cars/buildings from `levels.rpf`/vehicle archives, textures from
   texture dictionaries/.ttpf, all local-only, never committed.
2. Any machine where the owner already has a legitimate readable install
   of a PC edition: same pipeline unchanged.
3. Until then: temporary city stays, upgraded, and is replaced piece by
   piece as GTA material legitimately lands. It is never removed before
   replacement (v9 mistake), and never claimed as GTA.

## Sources checked this lane
- Microsoft GDK packaging docs: XVC/MSIXVC encrypted packages, signing.
- Microsoft Xbox flat-file install docs: PC GDK readable data files.
- LarpCity/VODKA/JAXE/Mandy install guides: own unpacked folder required,
  no game files shipped, no decryption explained.
- openRAGE GTA VI doc: Xbox folder or PS5 unpacked folder, own copy,
  read-only export.
- Xbox backup/transfer and Developer Mode references: no supported
  console-to-PC readable copy; Dev Mode excludes retail games.
