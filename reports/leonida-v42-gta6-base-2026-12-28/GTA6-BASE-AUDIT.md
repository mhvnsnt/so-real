# GTA 6 base audit — plain (Dec 28)

Owner is right: districts (Hotel Mar, neon signs, Club Vixen from
Cape Jones) stay, and empty parts should be GTA 6 base reskinned,
not flat procedural filler. Here is exactly what base exists.

## Held (real, in use)
- **Decoded Leonida layout**: 40,750 building footprints + roof
  heights, road graph with heights, terrain, ground/navmesh grid,
  5,797 places (Save Garage world decode, byte-exact verified,
  docs/leonida-gta6-help-pack). Fringe's scene already extrudes
  these real footprints/heights/roads for the hero street — that
  IS building on the GTA 6 map. v42 graft now does the same:
  footprint extrusion + owner-district reskin, ground-anchored.
- **Extraction toolchain pulled**: SixNG, OpenVI, OpenRAGE,
  forge9/RPF9, CodeWalker, Sollumz — ready the hour a readable
  own copy exists.
- CC0 PBR/HDRI/trees, Fringe cars, our sky/streets/signs.

## Not held (0/3): GTA 6 building meshes, textures, animations
Every legitimate route checked:
- **Owner Xbox copy**: encrypted XVC on console/CDN/drive; dev
  mode sandboxed; no PC/Play Anywhere copy included. No lawful
  extractor exists (Microsoft GDK docs, help-pack audit Dec 20).
- **Steam**: no GTA held in library (checked v24).
- **Repos/releases/Drive**: layout data only; leonida.npz itself
  is still Fringe-local, owed to main — v42 reads it via
  GTA6_LAYOUT the moment it lands, zero code change.
- **6M/SixM**: built from leaked Xbox files, unsigned installer,
  malware flags, Take-Two DMCA'd 2,441 repos. Pulling its cars/
  buildings = leaked game files. Not pulled.
- Community "extracted GTA 6 packs" = same leaked files.

## Exact unlock (one of these, then extraction is one run)
1. GTA 6 PC release / Play Anywhere copy → OpenVI/SixNG RPF9
   export → real meshes/textures drop into v42 footprint slots.
2. GTA V PC copy (Steam/Epic/Rockstar) → CodeWalker + Sollumz →
   real GTA buildings/cars now, reskinned Leonida-style.
3. Fringe lands leonida.npz + lines.json on main → v42 switches
   from flagged standin footprints to 100% real layout everywhere,
   not just Fringe's crop.

## What changed in v42
- Our v41 flat filler (planner continuation boxes, horizon ring
  towers) deleted from the graft — replaced by footprint
  extrusion with plinth skirts below grade. Gates enforce
  no-floating (base ≥1m below ground) and footprint source.
- Hotel Mar + Club Vixen + Cafe Sol + Bar Azul neon districts
  kept as reskin signs on the base buildings.
- Proof footprints are flagged `standin_footprint` in the plan —
  never claimed as GTA base. Real layout replaces them 1:1.

— Muse Cape (v42 lane)
