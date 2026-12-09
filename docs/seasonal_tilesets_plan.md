# Seasonal tilesets: plan

**Written 2026-12-07.** All five migration steps, the lint and the sync
helper are built on branch 144-winter-tilesets. Winter loads whole twins through `SeasonalTilesets` and
`LoadSeasonalTileset`, and the load-time patching is gone. Freed summer
blocks were blanked or truncated, not renumbered: Johto $ae, $b2, $b3, $b6,
$b7, $ba and $bb and Park $44–$46 are blank and free. Johto ends at $bd and
Kanto at $82. Polished Map++ opens winter through `utils/seasonal_pm.py`
(see "Editing winter in Polished Map++"). Still to do: autumn twins if
autumn ever needs art. `suite_winter_tilesets.py` checks the loader
in SameBoy.

## Goal

Replace the winter patching done at load time with whole winter tilesets.
Each outdoor tileset gets a winter twin. Each twin has its own PNG, metatiles
and attributes. In winter, the game loads the twin in place of the normal
tileset. Maps don't change. Collision stays shared.

Start with winter. Autumn changes palettes only. It would get a tileset only
if it ever needs its own art, such as bare trees or leaf piles.

## How winter works today

Every piece runs at map load, gated by `IsOutdoorWinter`
(`engine/tilesets/mapgroup_roofs.asm`). That is a TOWN or ROUTE environment,
outside the Orange Islands, with `wSeason` set to winter.

| Piece | Where | What it does |
|---|---|---|
| Tile runs | `WinterTilesJohto`, `WinterTilesKanto`, `WinterTilesPark`, `WinterTilesJohtoModern` | Copy art from `gfx/tilesets/seasonal/*_winter.png` over vTiles2 slots |
| Bank-1 runs | `WinterTilesJohtoVRAM1` | Copy the cherry tree's winter art (`johto_winter_cherry.png`) into vTiles5 |
| Block swaps | `WinterBlockSwaps*` | Copy a winter block over its summer block in WRAM (metatiles and attributes) |
| Recolor | `WinterRecolor*` | Move bank-0 BROWN cells of listed tiles to PAL_BG_GREEN (the icy ramp) |
| Block cache | `CheckWinterBlocks` / `ApplyWinterBlocks`, `wWinterBlocksState` | Skip the decompress when the patched blocks still suit the map |
| Roofs | `LoadMapGroupRoof` | `ROOF_SNOW` over vTiles2 $0a–$12 in winter |

It has these costs:

- **No layout freedom.** A tile run can only turn a slot into one winter
  tile. Anything whose winter shape differs from summer needs a spare block
  in the summer blockset. The pagoda used 6 blocks and 53 tiles in the third
  VRAM slot; the old house roofs used 5 blocks.
- **Hidden from the tools.** Polished Map++ and `render_overworld.py` never
  show winter. Every winter preview so far has needed a script that copies
  the runtime tables.
- **About 200 lines of tables** in `winter_tiles.asm`, plus the patch and
  cache code in `mapgroup_roofs.asm`.

## The design

### Data

For each outdoor tileset X with a winter look:

- `gfx/tilesets/winter/X.png`: a full 3-slot PNG in the same layout as
  `gfx/tilesets/X.png`.
- `data/tilesets/winter/X_metatiles.bin` and `X_attributes.bin`: the same
  block count and the same block ids as summer. Winter colours are baked into
  the attributes, so the recolor tables go away.
- **Collision:** none of its own. The twin points at summer's `XColl`.
- **Animation:** none of its own. The twin uses summer's `XAnim`.

The twins:

- Johto
- Johto Modern
- Kanto
- Park
- Battle Tower Outside, which shares Johto Modern's graphics and has its
  own blocks.

Using the same block ids keeps every `.ablk`, `field_move_blocks.asm` and
collision lookup working unchanged.

### Tileset table

Add a `WinterTilesets` table next to `Tilesets` in `data/tilesets.asm`. Each
row holds a tileset id and a `tileset`-style entry (graphics, metatiles,
attributes; collision and animation reuse summer's). It ends in -1.

`wMapTileset` keeps the summer id. Every `cp TILESET_JOHTO` in the engine
keeps working: roofs, palettes, field moves.

### Loading

- **`LoadMapTileset`** (`home/map.asm`): after copying the `Tilesets` entry,
  if `IsOutdoorWinter` and the tileset has a row in `WinterTilesets`, copy
  the twin's graphics, metatiles and attributes pointers over it.
  `IsOutdoorWinter` must move to home or be farcalled; it is in ROMX now.
- **The early return.** `LoadMapTileset` returns early when the tileset is
  unchanged. `DeferredLoadMapGraphics` (`warp_connection.asm`) calls it after
  a season change on a connection, so that early return has to look at the
  season too. Otherwise the summer pointers stay loaded.
- **Replace `wWinterBlocksState`** with a byte that records which variant's
  blocks are decompressed. `DecompressMetatiles` then re-decompresses when
  the variant changes. Same idea, no patching.
- **Roofs stay as they are.** `ROOF_SNOW` still goes over vTiles2 $0a–$12, so
  the twin's PNG can leave those slots blank.
- **Animated tiles stay in their summer slots.** Water at $14 and flowers at
  $77 are written by slot number, so the twin must keep them there.

### Code that goes away

- In `winter_tiles.asm`: all the run tables, `WinterBlockPatches`, the swap
  and recolor tables.
- In `mapgroup_roofs.asm`: `LoadWinterTiles`, `CheckWinterBlocks` and
  `ApplyWinterBlocks`.
- The `Winter Tiles GFX` section and the `seasonal/*_winter.png` files.
- The pagoda's winter blocks $b2/$b3/$b6/$b7/$ba/$bb and the old roof winter
  blocks $be–$c2 in the **summer** blockset. They become the twin's own
  versions of $b0… and the roof blocks, freeing 11 summer blocks.
- The 53 pagoda winter tiles in summer `johto.png`'s third slot. They move to
  the twin, which can use whichever of its slots summer art no longer needs.

ROM: the twins compress to about 4.5 KB (Johto), 3.4 KB (Modern), 2.5 KB
(Kanto) and 1.8 KB (Park), plus Battle Tower Outside's blocks. That is about
13 KB in total. About 6.5 KB of uncompressed `seasonal/*.2bpp` goes away, and
350 KB is free.

## Migration: same pixels first, then switch

1. **Generate the twins from today's runtime.** Write
   `utils/make_winter_tilesets.py`. It applies the current tables offline:
   tile runs, bank-1 runs, block swaps, recolor. It writes the twins' PNGs
   and blocksets. `preview2.py` from the pagoda work already copies this
   logic and is the starting point.
2. **Prove they match.** Render every TOWN/ROUTE map on these tilesets:
   - the old way (runtime tables, emulated);
   - the new way (twin files rendered directly).

   They must match pixel-for-pixel. Then a SameBoy pass in winter: one map
   per tileset, plus a season change across a connection, a battle and
   Bill's PC.
3. **Switch the loader**, keeping the old tables for one commit, and repeat
   the SameBoy pass.
4. **Delete the old path:** tables, patch code, seasonal PNGs, and the spare
   summer blocks and tiles. After deleting the spare summer blocks, renumber
   (if wanted) in both blocksets together.
5. **Teach `render_overworld.py` a `--season winter`** that loads the twins.
   Winter previews then come from real data.

Steps 1–3 are one branch. Step 4 can be a second commit on it. Commit after
each step that builds.

## Keeping the twins in step

This is the ongoing cost. A block added, moved or deleted in one blockset
must match in the other.

Built as follows:

- **`data/tilesets/winter/sync.txt`** lists how each twin differs from
  summer: the png slots that hold winter art (`tiles`), the blocks drawn by
  hand (`keep`), and the palette moves for every other block (`recolor`,
  the old runtime recolor tables). Everything else in a twin is summer's.
- **`example` blocks** are for pieces of a hand-drawn structure rearranged
  into new blocks, such as a one-storey pagoda built from Sprout Tower's
  tiles. Their tiles alone don't say what they become in winter: the same
  pagoda tile turns into different winter tiles at different spots. The sync
  lays out every map on the tileset and slides each `example` block over the
  hand-drawn (`keep`) blocks. Each cell takes the winter cell found where at
  least 5 of the block's cells line up with summer, ignoring the priority
  bit. Cells with no match get the plain rule and are reported.
- **`utils/winter_sync.py [NAME…]`** copies summer's tiles into the other
  slots and rebuilds the other blocks from summer with the palette moves.
  It adds blocks summer gained and drops ones it lost. It records a hash of
  each summer and twin item in `sync_hashes.txt`. With both hashes it can tell
  a summer edit from a winter one: a twin item edited by hand but not listed
  is left alone and reported. `--force` overwrites it; `--dry-run` writes
  nothing.
- **`utils/winter_tileset_lint.py`** runs from the Makefile through the
  stamp `data/tilesets/winter/.lint`, whenever a twin, its summer tileset or
  the rules change. It fails on a block-count mismatch, a broken `sync.txt`
  or a listed block past summer's end. It warns when the twin is out of date,
  was edited without being listed, or a summer item under a hand-drawn
  winter one changed. It reads the built `.2bpp` files, so the build doesn't
  need PIL.

In practice: edit summer in Polished Map++, run `winter_sync.py`, and edit
the twin by hand only where winter differs, adding those blocks or slots to
`sync.txt`.

## Editing winter in Polished Map++

PM++ names a map's files after its header's `TILESET_*` constant
(`gfx/tilesets/johto.png`, `data/tilesets/johto_metatiles.bin`) and has no
setting to look elsewhere, so a header alone can't point it at `winter/`.
`utils/seasonal_pm.py [--season winter] [OUT]` builds a scratch project
(default `../eclipse_unversioned/winter_pm`) out of links:

- For each tileset with a twin, `johto.png` and the metatiles and attributes
  link to the twin; collision links to summer's. Everything else links to the
  real files. PM++ saves through the links: tile and block edits land in the
  twin, map and event edits in `maps/`.
- Its `data/maps/maps.asm` is a copy. Maps the game keeps in summer (not
  TOWN/ROUTE, or Orange) point at `TILESET_JOHTO_SUMMER` and so on, which
  PM++ reads as `johto_summer.png`, a link to the summer files.
- `bg_tiles.pal` holds the winter outdoor palettes (EVE sits in PM++'s
  DARKNESS slot) and `roofs.pal` links to `roofs_winter.pal`. Pick the
  `snow` roof in the open dialog.

Rerun it after adding a map or tileset. After editing a twin, list the new
winter blocks or slots in `sync.txt`; the lint warns until you do.

## Things to watch

- **Indoor-flagged maps.** The Silver Cave rooms are INDOOR on purpose
  and stay summer; Silver Cave Outside is TOWN and gets winter. Keeping
  `IsOutdoorWinter` as the only gate keeps today's behaviour.
- **Orange Islands:** excluded by `IsOutdoorWinter` already.
- **Midnight rollover while on a map:** the season changes Sat→Sun. Today the
  next load re-patches. With twins, the next load picks the other variant.
  Same timing.
- **Battle Tower Outside.** Its graphics are Johto Modern's, so its twin
  points at Modern's winter graphics with its own winter blocks.
- **Bank placement.** Johto's graphics already fill bank 6. Twins go in their
  own floating sections, as Johto's blocks did in `03b12979c`.
- **Save compatibility:** unaffected. Nothing tileset-related is saved
  except `wMapTileset`, which keeps its meaning.

## Decisions

1. **Editing winter in Polished Map++:** a scratch project of links,
   `utils/seasonal_pm.py` (see above). Checked in PM++ on Violet City.
2. **Sync helper or hand-maintained twins:** the helper and lint.
3. **Autumn:** twins are planned, for when autumn needs its own art.
   Until then autumn changes palettes only.
