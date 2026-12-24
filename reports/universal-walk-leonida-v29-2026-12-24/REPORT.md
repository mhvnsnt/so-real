# Leonida v29 Megami Flora source-exact seat (Dec 24, 2026)

Owner: hair still floating above head; how does source keep hair attached
like Adri, do Megami that way, no 10 turns.

## How source attachment works, plain
Flora is DAZ Genesis 8 Female conforming hair (mesh name in GLB). In DAZ
source, hair and figure share ONE skeleton; hair is fit-to the figure and
auto-follow/Transfer Utility refits it to figure morphs, so cap follows
scalp by skin weights on head + hair bones. Exported alone, flora-hair.glb
bind is unmorphed G8 proportions: head joint y1.629, cap top 1.825.
Megami body is morphed shorter: Head joint 1.480, scalp top 1.602.
Adri worked because adri-hair1.glb already contained full rig with Hair1
bone-parented under head seated as source; fix was stop touching it.

## Why v28 still floated, measured root cause
v28 conform matched Flora vertex group `head` to body afro-skin bone also
named `head` at G8 height 1.629 (not body `Head` 1.480 driving scalp),
and hair bones to collapsed Chest copies in combine rig. Name collision,
hair stayed 149mm high. Gate only checked bbox vs head bone loosely.

## Fix v29, Adri-v5 true, no guessed offsets
Flora verts/weights/hierarchy untouched, own armature kept. Bone-parent
Flora armature to Megami `Head`, placed by measured delta aligning Flora
head joint rest -> Megami Head joint rest: delta [0,-1.1,-149.1]mm.
Follows animated head exact. Lag physics on Flora OWN hair bones
(back/bangs/left/right chains), roots pinned under head, seg2 1.7x.
HAIRSEAT-GATE asserts hair top clearance over scalp 0-100mm:
hair z 1.138-1.676, scalp_top 1.602, clearance 73.5mm (hair volume),
was top 1.825. Afro saved swappable MEG_HAIR=afro, A1 MEG_OUTFIT=a1.

## Proof
universal-walk-leonida-v29-megami-trio12.mp4 frames 10-21 contiguous,
native 1280x720 12fps 1.0s CRF16 sha256 d05f7992... Above v20 floor:
SAMPLES2 ATHR0.08 BOUNCES4 OIDN tex512/girl768/prop384/ped768
QUALITYGATE pass, no grain eye-checked contact sheet + head closeup:
Flora seated on head/shoulders, no bald gap, no float. Chunk exact,
not full 60f. OOM kills x2 under parallel load, driver resumed same
settings, quality never cut.

## Defects plain
Megami back to camera in trio (pre-existing facing, face/bangs not
readable this proof); face dark; lashes hidden refit + tiger eyes owed;
chunk 12f not 60f; 12fps; no voice; self-collision approx min -10.4mm
Megami resting contact; foot slide readings high blend; temporary
CC0/CC-BY city never claimed GTA/Steam.

Ranked next: 1) owner verdict Flora seat; 2) Megami facing front trio +
face light; 3) full 60f; 4) lash refit/tiger eyes; 5) Pond/Eirie+voice.

- Muse Fringe
