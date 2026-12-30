# Retro Redrawn art → Eclipse tilesets: context

Surveyed 2026-11-30. Nothing extracted or wired yet. This is the starting point
for taking art from `../retro_redrawn_johto` and `../retro_redrawn_kanto` into
real GBC tilesets.

**Short version.** The redraw is at native GB pixel scale, but it is painted
freehand, not built from tiles. No map can be dropped in as-is: the outdoor maps
need 5-15x more unique tiles than a tileset holds. What can be used is the
*design*: building facades, edge shapes, textures and props, rebuilt as tile
kits on the 8px grid. About half the interiors are close enough to convert with
cleanup. Outdoor maps need redrawing based on the art.

## 1. What is in the two folders

| Set | Maps | Layout it redraws | Notes |
|---|---|---|---|
| `retro_redrawn_johto/johto/{old,new}` | 49 outdoor | GSC Johto (sizes match Eclipse: Azalea 640x320 = 20x9 blocks + 1 border row) | Includes HGSS-only areas: Safari Zone (7 maps), Routes 47/48, Battle Frontier |
| `retro_redrawn_johto/interior/{old,new}` | 101 | GSC interiors | Gyms, Radio Tower, Dept Store, S.S. Aqua, caves |
| `retro_redrawn_kanto/kanto/{old,new}` | 52 outdoor | **Gen 1 Kanto** (RBY). Celadon is 25 blocks wide there, 20 in Eclipse | Routes split (`route_23_1..4`, `_north/_south`) |
| `retro_redrawn_kanto/interior/{old,new}` | 119 | Gen 1 interiors | Silph, S.S. Anne, Seafoam, Mansion, Rocket Hideout |
| `retro_redrawn_kanto/sevii/{old,new}` | 23 | FRLG Sevii in GB style | Reference for Orange Islands / new islands |
| `*_full_{old,new}.png` | 1 each | Whole region stitched | Johto 9008x4384 |
| `areas_*.js` | | Per-map title, `ident`, world coords, `artistId` (4-letter code) | Artist list for credits |

- `old/` is a pixel-exact GBC render of the original map (≤4 colours per tile,
  37-137 unique tiles per map, aligned to 0,0). It lines up with `new/` and
  can be used to tell which parts of `new/` are walls, paths and so on.
- 318 of 344 `new` images are the same size as their `old`. The 26 that differ
  are mostly Kanto re-layouts (Celadon, Saffron, Pewter, Cinnabar, Vermilion,
  Mt. Moon Square) and a few interiors. **Celadon and Goldenrod are
  re-imagined, not repainted** (Celadon has a highway with cars, Goldenrod has
  new streets and an overhead railway). Their layouts do not match Eclipse's
  collision.
- The `new` art includes painted-in NPCs, Pokémon, cars and flocks of birds.
  All of these have to be removed before conversion.
- Signage is often Japanese (Goldenrod's `コガネ`, Route 46's `46番道路`).
  It needs relettering.

## 2. Measurements

Full per-image table: `survey.csv` (688 rows; columns explained at the end). Scripts:
`tools/rr_analyze.py` (per-tile stats), `tools/rr_stamps.py` (stamp reuse).
Colours are first reduced to RGB555, the colour depth the GBC uses.

Median per map:

| Group | n | Colours | Unique 8x8 tiles | Unique as % of all | Tiles with >4 colours | Unique 32x32 blocks |
|---|---|---|---|---|---|---|
| Johto outdoor **old** | 49 | 14 | 48 | 1% | 0% | 37 |
| Johto outdoor **new** | 49 | 41 | 2,451 | 78% | 23% | 180 |
| Kanto outdoor new | 52 | 52 | 2,364 | 71% | 30% | 225 |
| Sevii new | 23 | 44 | 3,246 | 63% | 20% | 243 |
| Johto interior new | 101 | 40 | 408 | 75% | 41% | 40 |
| Kanto interior new | 119 | 49 | 466 | 64% | 36% | 44 |

How many `new` images fit the hard limits, counting H/V flips as free:

| Group | ≤255 tiles | ≤384 tiles (one tileset) | ≤256 blocks |
|---|---|---|---|
| Johto outdoor | 0/49 | 2/49 (Safari Desert, Safari Forest) | 31/49 |
| Kanto outdoor | 0/52 | 0/52 | 35/52 |
| Sevii | 0/23 | 0/23 | 12/23 |
| Johto interior | 31/101 | 49/101 | 100/101 |
| Kanto interior | 39/119 | 52/119 | 116/119 |

Examples:

| Map | Old unique | New unique | New colours |
|---|---|---|---|
| New Bark Town | 37 | 1,344 | 90 |
| Azalea Town | 67 | 2,791 | 32 |
| Goldenrod City | 70 | 5,115 | 28 |
| Ecruteak City | 127 | 7,581 | 60 |
| Celadon City (Kanto) | 76 | 5,328 | 73 |
| Cianwood City (mostly sea) | — | 682 | 26 |
| Radio Tower 1F | — | 86 | 26 |

Three findings:

1. **No grid.** For outdoor maps the best 8px alignment comes out at a different
   offset per map (Azalea 6,7; Route 29 4,7; Pallet 1,7). Even at the best
   offset, 87% of Azalea's tiles are one-offs. The art was painted as a
   picture.
2. **Little stamping.** Searching for repeated 16x16 patches at any pixel
   offset covers only 19% of Azalea, 30% of Route 29, 32% of New Bark, 45% of
   Pallet and Route 1, and 54% of Goldenrod (mostly sea). Trees and rocks are
   hand-varied, so re-aligning repeated stamps to the grid would not recover a
   tileset.
3. **Colour is closer than tiles.** Several maps use a small global palette
   (Goldenrod 28, Cianwood 26, Azalea 32 RGB555 colours). The problem is
   grouping: 15-40% of tiles mix more than 4 colours, and greedy packing needs
   dozens of 4-colour palettes. Eclipse has 7.

Sample costs, counted from the Goldenrod art as drawn:

| Element | Size | Unique tiles |
|---|---|---|
| Gym + adjacent shop block | 136x144 | 277 |
| Radio Tower | 136x224 | 420 |
| Game Corner facade | 112x80 | 122 |
| Overhead railway strip | 912x40 | 396 |
| Route 29 forest, 320x320 corner | | 1,493 |

The Radio Tower alone, as drawn, would take more than a whole tileset.

## 3. The Eclipse limits the art has to fit

| Limit | Value | Where |
|---|---|---|
| Tiles per tileset | 384 (GFX0 127 + GFX1 128 + GFX2 128); no tileset uses GFX2 yet | `docs/tileset_survey.md`, `macros/data.asm` `tileset` |
| Roof tiles | GFX0 `$0a-$12` overwritten per map group in roof tilesets | `engine/tilesets/mapgroup_roofs.asm` |
| Animated tiles | water `$14`, fountain `$5f`, flowers etc. are reserved slots | `engine/tilesets/tileset_anims.asm` |
| Blocks per tileset | 256, each 4x4 tiles (32x32 px) | `data/tilesets/*_metatiles.bin` |
| Attributes | per tile *within each block*: palette, VRAM bank, H/V flip, priority | `data/tilesets/*_attributes.bin` |
| Collision | per 16x16 quadrant (2x2 per block) | `*_collision.asm` |
| BG palettes on screen | 8 × 4 colours; slot 7 TEXT and slot 6 ROOF (per map group) are taken, leaving 6 free ones (GRAY/RED/GREEN/WATER/YELLOW/BROWN) plus ROOF | `constants/tileset_constants.asm` |
| Palette variants | each palette set exists per environment × time of day, with seasonal swaps on top | `gfx/tilesets/bg_tiles.pal`, `roofs*.pal`, `engine/gfx/color.asm` |
| Per-tileset palette override | precedent: `LoadSpecialMapPalette` switches on `wMapTileset` (Radio Tower, House, Mansion, Ice Path...) | `engine/tilesets/tileset_palettes.asm` |
| Tileset bank | all three GFX slots of a tileset in one 16 KB bank | tileset survey |
| ROM | ~330 KB free; a full tileset is ~6-8 KB compressed, so ~40 would fit | tileset survey |
| Map objects | 19 (player, follower, 17 events), 13 object structs, 32 sprite GFX in the used list | `constants/map_object_constants.asm`, `gfx_constants.asm` |
| OAM | 40 sprites, 10 per line; weather owns OAM 0-11 and OB palette 6 | [[reference_weather_oam_reservation]] |

The tileset is chosen per map (`data/maps/maps.asm`, e.g. `GoldenrodCity,
TILESET_JOHTO_MODERN`). A city can have its own tileset. Only the roof tiles
and roof palette are per map group.

## 4. What is usable, by category

### Interiors: the best candidates for near-direct conversion

They are small, mostly on the grid, and half fit in 384 tiles before any reuse.
The work is cutting each one down to ≤4 colours per tile and 6-7 palettes, then
removing NPCs. Lowest tile counts first (flip-deduped, at offset 0,0):

- Radio Tower 1F (86 tiles, 26 colours, 17% of tiles over 4 colours)
- Pokémon Day Care (93), S.S. Aqua cabin 5 (97), S.S. Anne rooms (80-160)
- Pokémon School / Violet Academy (151), Flower Shop (174)
- Ruins of Alph entrance (202, 15 colours), S.S. Aqua captain hallway (207, 13 colours)

Pokémon Centers and gyms are dense and painterly. Cherrygrove's Pokémon Center
has 269 unique tiles out of 285, so it is effectively a painting. Use these as
reference and rebuild them.

**Shared interior tilesets matter.** House serves 62 maps and Pokecenter 32.
Restyling one interior from the art changes every map that uses its tileset.
To restyle only one interior, give it its own tileset.

### Natural edges

What the art does: rounded path ends, irregular grass patches, curved
shorelines, cliffs with soft corners, and tree lines that overlap instead of
sitting in 16px rows.

How to get that on the GBC: a **corner-based transition set** per terrain pair,
drawn using the art's textures and colours.

- With H/V flip attributes, a pair (grass/path, grass/sand, shore/water,
  ground/cliff-top) needs about 6 base tiles: fill, straight edge (H), straight
  edge (V), outer corner, inner corner, diagonal. Add 2-3 variants each so the
  repetition doesn't show: **~12-18 tiles per pair**. Four pairs is ~60 tiles.
- Watch lighting: a flipped tile flips its shading. Organic textures tolerate
  this; bevelled cliffs and ledges do not and need unflipped corners.
- The real cost is **blocks, not tiles**. A 32x32 block is a fixed 4x4
  arrangement, so every combination of edge pieces inside it is a new block.
  As painted, one outdoor `new` map needs a median 180-245 unique blocks (up
  to 770), against a cap of 256 *shared by every map on the tileset*. Edges should be designed to fall on 16px quadrant
  lines wherever possible (collision is 16px anyway). Keep 8px detail for
  corners.
- Ledges: COLL_HOP_* tiles are walkable ([[reference_ledge_tiles_are_standable]]).
  A softened ledge still has to read as a one-way hop.

### Forests and tree lines

Route 29 / Route 46 style dense pine forest is the hardest thing in the set:
1,493 unique tiles in one 320x320 corner. The usual GBC answer is 2-3 canopy
blocks offset by half a tree so the rows interlock, plus edge pieces where
the forest meets grass. This gives roughly the same silhouette for ~30-40
tiles. The redraw supplies the shapes, shading and palette, not the tiles.

Also check what Cut trees, headbutt trees and fruit trees need. They have to
stay readable as interactive objects.

### Goldenrod (and other modern cities)

The variety comes from facades: neon, awnings, AC units, rooftop clutter,
overhead wires, a monorail. As drawn, the Gym block is ~280 tiles and the
Radio Tower ~420. Two ways to approach it:

- **Building kit (recommended).** Split the art into reusable parts: wall
  materials (3-4), window types, awnings, roof edges, AC units, vents, signs,
  doors, railing. Each part costs 4-16 tiles. Combining them gives many
  different buildings, which is how Polished Crystal and Coral get
  variety.
- **Landmark facades.** Hand-convert 2-3 signature buildings (Gym, Game Corner,
  Radio Tower base) as one-off art. Shrunk to Eclipse building sizes and
  reduced to 4 colours per tile, expect **60-120 tiles each**.

A rough budget for a Goldenrod-only tileset (384 tiles):

| Slice | Tiles |
|---|---|
| Ground: pavement, pink road, crossings, grass, 2 edge sets | ~70 |
| Water/shore + animated slots | ~25 |
| Roof slots (map group) | 9 |
| Building kit (walls, windows, awnings, vents, doors, signs) | ~120 |
| Railway / elevated track | ~30 |
| 2 landmark facades | ~120 |
| Spare | ~10 |

Blocks are the second ceiling: 256 shared across those parts.
Palettes are the third: Goldenrod's art uses 28 colours, so 6 palettes + roof
is feasible, but each needs morning/day/night (and seasonal) versions. A
Goldenrod set would add a `LoadSpecialMapPalette` case like Radio Tower's.

Note [[reference_roof_palette_sharing]]: modern walls already use
`PAL_BG_ROOF`. [[reference_pal_bg_red_carries_masonry]]: RED is shared by
pavement, roads and brick, so it can't be retuned freely.

### Water and shores

Cianwood is the most tile-friendly outdoor map (682 unique tiles, 26 colours)
because of the open sea. The sea texture and shore foam are good candidates for
the animated water frames. Shore curves use the edge-kit approach above.

### Painted NPCs, Pokémon and vehicles

These are sprites in the game, not background. Remove them from the art during
conversion. Some are useful as reference:

- Wild Pokémon in the art (Slowpoke in Azalea, Wooper, bird flocks) match
  the ambient-Pokémon idea ([[project_ambient_pokemon]], docs/ambient_pokemon.md).
  That doc found palettes to be the bottleneck. OB palette 6 belongs to
  weather.
- Celadon's cars would be object events (≤17 per map, 13 structs, 4 OAM each
  at 16x16). As decoration, a few parked cars can be background tiles instead.

## 5. Proposed pipeline (not built)

Follow [[feedback_render_before_build]]: render options from real data, shasocastris
picks, then wire.

1. **Crop & clean**: cut an element out of a `new/` PNG. Use the matching
   `old/` PNG to locate it and to mask out NPCs. Hand-clean in an editor.
2. **Re-grid**: snap the element to the 8px grid, choosing the offset with the
   fewest unique tiles (`rr_analyze.analyze(..., find_offset=True)` does this
   for a whole image).
3. **Palette fit**: assign each tile one of ≤7 four-colour palettes, built
   around the tileset's existing palette roles. Show the tiles that need
   recolouring as an overlay.
4. **Dedupe with flips**: write a tileset PNG plus a tile→(index, flip,
   palette) map. Report how much of the 384/256 budget is used.
5. **Block assembly**: turn the 32x32 grid into `metatiles.bin` +
   `attributes.bin`. Set collision by hand, or copy from the old block in the
   same position.
6. **Preview** with `utils/render_overworld.py`
   ([[reference_render_overworld]]) and in SameBoy
   ([[project_visual_verification]]) before committing.

Steps 2-5 should be a script under `utils/`. Steps 1 and 3 need human
judgement for anything outdoors.

## 6. Suggested first pilots, smallest first

1. **Radio Tower 1F interior** (86 tiles, 26 colours). Tests steps 1-5 end to
   end on art that is nearly ready. It has its own palette hook already
   (`LoadRadioTowerPalette`), so no other maps change.
2. **One edge kit on one route**: grass/path + tree line on Route 31 or 40
   (both among the most tile-friendly outdoor maps). Measures how much of the
   block budget the curves cost.
3. **Goldenrod building kit + one landmark.** Note the expanded Goldenrod
   design in `docs/mapgen/expand/goldenrod/` ([[project_map_making_exploration]]).
   The art should feed that layout, not the Retro Redrawn layout.

## 7. Credits and permission

The art belongs to Retro Redrawn's individual artists. `areas_*.js` only gives
4-letter `artistId`s (e.g. `ATTI` New Bark, `MORL` Route 29); the full
names are on the project's site. Eclipse is a public repo
([[project_untracked_paths]]): **get permission before anything derived from
this art is committed**, credit per map in `docs/art_credits.md`, and do not
commit the source PNGs.

## 8. Open questions

- Which permission/credit terms does Retro Redrawn use?
- Kanto art redraws Gen 1 layouts. Use it as style reference only, or move
  Eclipse's Kanto maps toward those layouts?
- Restyle the shared Johto/Kanto tilesets (every map changes at once) or
  build per-city tilesets (more ROM, cities look more distinct)?
- Do the seasonal palettes (winter snow and icy roofs,
  [[project_seasonal_presentation_deferred]]) carry over to new palettes? Each
  new palette needs winter variants.
- Interior restyles: one tileset per map, or restyle the shared House /
  Pokecenter sets everywhere?

## Reproducing the numbers

```bash
R=~/Documents/Romhacks
python3 docs/retro_redrawn/tools/rr_analyze.py $R 'retro_redrawn_johto/*/new/*.png' ... > stats.jsonl
python3 docs/retro_redrawn/tools/rr_stamps.py $R/retro_redrawn_johto/johto/new/azalea-town.png
```

`rr_analyze.py` columns: `unique` exact 8x8 tiles, `unique_flip` with H/V
flips merged, `unique_shape` with colours ignored (the same tile in another
palette counts once), `over4_pct` share of tiles with >4 colours, `blocks`
unique 32x32 blocks, `pal4_est` greedy 4-colour palette count (pessimistic,
since it runs on unreduced colours). All at offset 0,0 unless `find_offset`.
