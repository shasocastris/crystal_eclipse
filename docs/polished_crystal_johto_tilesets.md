# Polished Crystal's Johto tilesets: shared base sheet plus per-area add-ons

Scope: how **Polished Crystal**'s Johto tilesets are defined, built, and loaded at runtime. This is a reference for a possible port to Crystal Eclipse. It does not describe Eclipse's own tilesets. Paths are relative to the Polished Crystal repo root (`../polishedcrystal`, as of commit `63c091379`) unless marked otherwise. Line numbers were checked against the tree at the time of writing. Anything not read directly from source is marked "(inferred)".

## 1. Overview

Johto area tilesets share one 128-tile base sheet, `gfx/tilesets/johto_common.png`, loaded as GFX0 (`data/tilesets.asm:71-77`). Each area adds graphics from its own sheet, `gfx/tilesets/<area>.johto_common.png`. The Makefile splits that sheet into two 128-tile halves, GFX1 and GFX2 (`Makefile:337-344`). Block data (metatiles, attributes, collision) is separate for each tileset, so two tilesets can share graphics and still have different block layouts. For example, JohtoCoast uses the Modern sheets but has its own block data.

| Tileset (constant, value) | Table entry | GFX0 | GFX1 (VRAM bank 1, vTiles5) | GFX2 (VRAM bank 1, vTiles4) | Block data |
|---|---|---|---|---|---|
| TILESET_JOHTO_TRADITIONAL ($01) | `data/tilesets.asm:13` | johto_common.2bpp.lzp (`:71`) | johto_traditional.johto_common.2bpp.vram0.lzp (`:82-83`) | ...vram1.lzp (`:88-89`) | johto_traditional_{metatiles,attributes,collision}.bin.lzp (`:94-96`) |
| TILESET_JOHTO_MODERN ($02) | `:14` | johto_common (`:72`) | johto_modern.johto_common...vram0.lzp (`:101-102`) | ...vram1.lzp (`:107-108`) | johto_modern_* (`:113-115`) |
| TILESET_JOHTO_COAST ($03) | `:15` | johto_common (`:73`) | johto_modern.johto_common...vram0.lzp (`:102`, reused from Modern) | ...vram1.lzp (`:108`, reused from Modern) | johto_coast_* (`:120-122`) |
| TILESET_JOHTO_OUTLANDS ($04) | `:16` | johto_common (`:74`) | johto_outlands.johto_common...vram0.lzp (`:127`) | ...vram1.lzp (`:132`) | johto_outlands_* (`:137-139`) |
| TILESET_JOHTO_ANCIENT ($05) | `:17` | johto_common (`:75`) | johto_ancient.johto_common...vram0.lzp (`:144`) | none, `$ff` terminator (`:947`, `:993`) | johto_ancient_* (`:149-151`) |
| TILESET_JOHTO_SACRED ($06) | `:18` | johto_common (`:76`) | johto_traditional...vram0.lzp (`:83`, reused from Traditional) | ...vram1.lzp (`:89`, reused) | johto_sacred_* (`:156-158`) |
| TILESET_BATTLE_TOWER_OUTSIDE ($07) | `:19` | johto_common (`:77`) | battle_tower_outside.johto_common.2bpp.lzp (`:163`, whole sheet, not split) | none, `$ff` (`:948`, `:993`) | battle_tower_outside_* (`:168-170`) |
| TILESET_SNOWTOP_MOUNTAIN ($08) | `:20` | NOT johto_common: snowtop_mountain.2bpp.vram0.lzp (`:862`) | snowtop_mountain...vram1.lzp (`:867`) | none, `$ff` (`:988`, `:993`) | snowtop_mountain_* (`:872-874`) |

Notes on the table:
- Constants: `constants/tileset_constants.asm:3-10`. `NO_ROOF_TILESETS` is at `:11`.
- Johto tilesets with a shared GFX0 label are listed at `data/tilesets.asm:71-77`. The Sacred label is at `:76`.
- Sacred has no sheet of its own. It reuses the Traditional sheets (`:82-83` and `:88-89`).
- Snowtop Mountain is a Johto-region tileset but not on the johto_common scheme. It is included here for completeness.

## 2. VRAM layout and tile numbering

### 2.1 VRAM regions

`ram/vram.asm:1-16` defines six 2 KB regions. Bank 0 holds vTiles0, vTiles1, vTiles2 (`:3-5`). Bank 1 holds vTiles3, vTiles4, vTiles5 (`:12-14`). Each region is 128 tiles (`ds $800`, 16 bytes per tile, see `tools/sub_2bpp.sh:7`). The physical base addresses ($8000 / $8800 / $9000) are inferred from the section order.

### 2.2 What the tileset loader writes where

From `home/map.asm:980-1063`:

| Slot | VRAM | Source | Tiles written |
|---|---|---|---|
| GFX0 | bank 0, vTiles2 (`home/map.asm:996-999`, VBK=0) | johto_common | 127 (see 2.4) |
| Roof tiles | bank 0, vTiles2 tile $0a-$12 (`engine/tilesets/mapgroup_roofs.asm:18-19`) | roof graphics | 9 |
| GFX1 | bank 1, vTiles5 (`home/map.asm:1021-1026`, VBK=1) | add-on first half | 127 |
| GFX2 | bank 1, vTiles4 (`home/map.asm:988-993`, VBK=1) | add-on second half | 127 |
| Coast sand | bank 1, vTiles4 tiles $70-$76 (`home/map.asm:971-978`) | `gfx/tilesets/animations/coast_sand.2bpp.lzp` (`gfx/misc.asm:39`) | 7 |

### 2.3 Tile ID to slot mapping (metatile byte plus attribute bit 3)

Each tile-ID byte in a metatile is combined with the attribute byte at the same index. Bit 3 of the attribute selects the VRAM bank (`utils/transpose2.py:36-37` and `:40`).

| Attr bit 3 (VRAM bank) | Tile ID byte | Resolves to | Source |
|---|---|---|---|
| 0 | $00-$7F | bank 0, vTiles2 | GFX0 (johto_common tiles 0-127) |
| 1 | $00-$7F | bank 1, vTiles5 | GFX1 (add-on tiles 0-127) |
| 1 | $80-$FF | bank 1, vTiles4 | GFX2 (add-on tiles 128-255) |
| 0 | $80-$FF | bank 0, vTiles1 | no Johto loader writes this (inferred from `home/map.asm:980-1074`) |

The same mapping appears in the one-off migration script `utils/transpose2.py:33-41`. Its unified index space is: 0-127 is johto_common, 128-255 is bank 1 IDs $00-$7F (GFX1), 256-383 is bank 1 IDs $80-$FF (GFX2), and 384+ is bank 0 IDs $80+.

The `tileframe` macro for animations uses the same split (`data/tileset_anims.asm:14-17`): IDs below $80 go to vTiles2, and IDs $80 and up go to vTiles1 at `id - $80`, with the bank taken from the frame's bank field.

### 2.4 Tile count caveat

`_DoLoadTilesetGFX` sets `c = $7f` (`home/map.asm:1030`). `DecompressRequest2bpp` copies `c` tiles (`home/gfx.asm:33-34`). So GFX1 and GFX2 each load 127 tiles, and tile $7F of each add-on half is never copied. GFX0 also omits its tile $7F (`home/map.asm:1007`, `:1062`). The consequence that $7F is never visible is inferred.

### 2.5 Attribute byte

- Bit 3 selects the VRAM bank of the tile (`utils/transpose2.py:37` keeps `attr & 0b1111_0111` and sets bit 3 from the bank). Other bits are preserved by that mask.
- The BG-map updater writes palette/attribute bytes with VBK=1 (`home/video.asm:86-87`) and tile IDs with VBK=0 (`home/video.asm:97-98`). This matches the CGB convention.
- Bits 0-2 (palette), 5-6 (flip) and 7 (priority) are not decoded in this repo. The standard GBC layout is assumed (inferred).

### 2.6 Metatile and attribute arrays

- `data/tilesets/<name>_metatiles.bin` and `<name>_attributes.bin` are parallel: each tile-ID byte has one attribute byte (`utils/transpose2.py:57-60` zips them).
- At map load they are decompressed to `wDecompressedMetatiles` and `wDecompressedAttributes` (`engine/overworld/map_setup.asm:405-421`, `ram/wramx.asm:1688`, `:1814`).
- Drawing switches WRAM banks and reads each block (`engine/overworld/load_map_part.asm:26-59`, bank switches at `:45-46` and `:54-55`).

## 3. Build pipeline

1. Art. `gfx/tilesets/johto_common.png` is the base sheet, 128x64 (128 tiles). Add-ons are `gfx/tilesets/<area>.johto_common.png`. Any tiles past 128 go to GFX2. `tools/sub_2bpp.sh` uses `tail | head`, so a short sheet just gives a shorter piece. Current add-on sizes:

   | Sheet | Size | Tiles | GFX1 | GFX2 |
   |---|---|---|---|---|
   | johto_traditional (also sacred) | 128x88 | 176 | 0-127 | 128-175 |
   | johto_modern (also coast) | 128x96 | 192 | 0-127 | 128-191 |
   | johto_outlands | 128x72 | 144 | 0-127 | 128-143 |
   | johto_ancient | 128x48 | 96 | 0-95 | none |
   | battle_tower_outside | 128x40 | 80 | whole sheet | none |
2. PNG to 2bpp: `%.2bpp: %.png` runs RGBGFX in DMG mode (`Makefile:327-328`).
3. 2bpp to split halves (`Makefile:337-344`):
   - `%.2bpp.vram0`: `tools/sub_2bpp.sh $< 128`, tiles 0-127 (`:337-338`)
   - `%.2bpp.vram1`: `tools/sub_2bpp.sh $< 128 128`, tiles 128-255 (`:340-341`)
   - `%.2bpp.vram2`: `tools/sub_2bpp.sh $< 256 128`, tiles 256-383 (`:343-344`, not used by Johto)
   - `tools/sub_2bpp.sh:1-16` implements the slicing at 16 bytes per tile.
4. Compress: `%.lzp: %` via `tools/lzpcompress` (`Makefile:321-322`).
5. Include: `data/tilesets.asm` INCBINs each `.lzp` into its labelled section.
   - johto_common.2bpp.lzp is INCBINed whole (`:77`).
   - battle_tower_outside uses the un-split sheet (`:163`).
   - Ancient and Battle Tower have no GFX2 (labels at `:947-948`, empty `db $ff` at `:993`).

## 4. Runtime loading

### 4.1 Tileset table

- `data/tilesets.asm:3-7` defines the `tileset` macro: block/collision/attribute pointers (`dbas`), GFX0/1/2 bank and pointer (`dba`), and the animation pointer (`fardw`). `farbank _AnimateTileset` at `:12` gives the animation bank.
- The entry order matches the TILESET_ constants (`data/tilesets.asm:10` comment; `:13-65`). `assert_table_length NUM_TILESETS` is at `:66`.
- The 18-byte `wTileset` struct is at `ram/wramx.asm:543-555`. It holds DataBank, Blocks, Coll, Attr, GFX0 bank+ptr, GFX1 bank+ptr, GFX2 bank+ptr, and Anim.
- `constants/tileset_constants.asm:60` sets `TILESET_LENGTH` to 18.

### 4.2 Copying an entry

- `LoadMapTileset` copies the entry at index `wMapTileset - 1` (`home/map.asm:1905-1915`).
- `TilesetUnchanged` skips the reload when the tileset has not changed (`home/map.asm:1889-1897`).

### 4.3 Load order

`LoadTilesetGFX` (`home/map.asm:1065-1074`) calls, in order:
1. `_LoadTilesetGFX1` (GFX1 to bank 1 vTiles5)
2. `_LoadTilesetGFX2` (GFX2 to bank 1 vTiles4)
3. `_LoadCoastSandGFX` (sand to bank 1 vTiles4 $70-$76), on every tileset
4. `_LoadTilesetGFX0` (GFX0 to bank 0 vTiles2, with roof handling)

Each stage calls `DecompressRequest2bpp`. The `$ff` first byte means "empty", so the copy is skipped (`home/map.asm:1037-1042`).

### 4.4 GFX0 and roof handling

`_LoadTilesetGFX0` (`home/map.asm:996-1019`):
- If `wMapTileset < NO_ROOF_TILESETS` (`:1005-1008`), it calls `LoadMapGroupRoof` and sets `c = $ff` (`:1009-1010`). Otherwise it sets `c = $7f` (`:1007`).
- `_DoLoadTilesetGFX0` sees `c = $ff`, increments it to 0, and takes `.special_load` (`home/map.asm:1044-1045`, `:1049`).
- `.special_load` writes GFX0 tiles $00-$09 and $13-$7E (`:1058-1063`), skipping $0A-$12 (the roof slot).

So for every Johto tileset (ID below 9), GFX0 tiles $0A-$12 are never written from johto_common, whether or not the map group has a roof (see section 5.1).

### 4.5 Per-frame animation

`AnimateTileset` runs once per VBlank frame. It reads the VRAM bank from the frame entry and writes the frame data (`engine/tilesets/tileset_anims.asm:1-35`). Each Johto table has 10 frame slots ending in `DoneTileAnimation` (`data/tileset_anims.asm:30-39`, `:41-51`, `:53-63`). That 10-slot length is an observed pattern, not a checked engine requirement.

## 5. Reserved and fixed tiles in the base

### 5.1 Roof slot: vTiles2 tiles $0A-$12

- `ROOF_LENGTH` is 9 (`constants/tileset_constants.asm:74`).
- `LoadMapGroupRoof` writes 9 tiles starting at `vTiles2 tile $0a` (`engine/tilesets/mapgroup_roofs.asm:18-19`). It returns early when the group has no roof (`:8-9`).
- Roof art is `gfx/tilesets/roofs/<name>.2bpp.lzp`, listed in `gfx/misc.asm:3-4` and `engine/tilesets/mapgroup_roofs.asm:22-31`.
- Roofs are chosen per map group, not per tileset (`data/maps/roofs.asm:1-47`, indexed by map group). Example: group 8 is AZALEA (`:13`), group 9 is OLIVINE (`:14`), group 10 is NEW_BARK (`:15`).
- Roofs load only for tilesets below `NO_ROOF_TILESETS` = 9 (`constants/tileset_constants.asm:11`, `home/map.asm:1005-1008`). That covers Johto IDs 1-8.
- Roof palette: `PAL_BG_ROOF` is 6 (`constants/tileset_constants.asm:96`). The roof palette comes from `RoofPals` (`data/tileset_palettes.asm:8-10`, from `gfx/tilesets/roofs.pal`), indexed by map group (`engine/tilesets/tileset_palettes.asm:351-379`). It is skipped for indoor environments and for Snowtop, Forest and Faraway Island (`:356-362`).

Consequence: any johto_common art at indices $0A-$12 is replaced by roof art on a roofed map group. On an unroofed map group it is never written, so the tile keeps whatever VRAM held before (the second part is inferred from `home/map.asm:1004-1011`).

### 5.2 Animated slots

Animation frames are addressed as `bank:id` (`data/tileset_anims.asm:25-63`). The tile IDs for Johto are below. Write sizes come from the call targets in `engine/tilesets/tileset_anims.asm`.

| Slot (bank:id) | Animation (function) | Tiles written | Applies to | Frame data |
|---|---|---|---|---|
| 0:$03 | AnimateFlowerTile (`:464-485`) | 1 | Traditional, Modern, Coast, Outlands, Ancient, Sacred, BattleTower (`data/tileset_anims.asm:35`, `:47`, `:59`) | flower_johto.2bpp (`:485`) |
| 0:$14 | AnimateWaterTile (`:208-226`) | 1 | all Johto | water_johto.2bpp (`:229`) |
| 0:$1C | AnimateRainTiles (`:327-344`) | 2 | all Johto (`:31`, `:36`) | rain.2bpp (`:347`) |
| 0:$30 | AnimateWhirlpoolTiles (`:788-805`) | 4 | all Johto (`:32`) | whirlpool.2bpp (`:808`) |
| 0:$34 | AnimateWaterfallTiles (`:866-883`) | 2 | all Johto (`:37`, `:59`) | waterfall.2bpp (`:886`) |
| 0:$60 | AnimateRockTiles (`:254-273`) | 3 | all Johto (`:33`) | rocks.2bpp (`:276`) |
| 1:$94 | AnimateGameCornerTiles (`:888-905`) | 4 | Modern only (`data/tileset_anims.asm:46`) | game_corner.2bpp (`:908`) |
| 1:$87 | AnimateBuoyTiles (`:278-295`) | 4 | Coast only (`data/tileset_anims.asm:58`) | buoy.2bpp (`:298`) |

Notes:
- Bank 0 IDs ($03, $14, $1C, $30, $34, $60) are in the johto_common region (GFX0).
- Bank 1 IDs ($87, $94) are in the add-on GFX2 region, vTiles4 (inferred from `data/tileset_anims.asm:14-17` and `home/map.asm:988-993`). That means the Coast buoy base art sits at johto_modern.johto_common.png tiles 135-138 and the Modern game-corner art at tiles 148-151 (inferred).
- The animation writes overwrite the slot every frame, so the base art there is visible only before the first frame (inferred).

### 5.3 Coast sand

- `COAST_SAND_TILE` is $F0, with 7 tiles through $F6 (`constants/tileset_constants.asm:76-85`).
- `_LoadCoastSandGFX` writes them to bank 1 vTiles4 tile $70 (`home/map.asm:971-978`, with `assert COAST_SAND_TILE > $80` at `:972`).
- It runs on every `LoadTilesetGFX` call after GFX2 (`home/map.asm:1068-1070`). So it takes add-on sheet tiles 240-246 (GFX2 $70-$76) in every tileset, not only the Coast. No current sheet reaches that far (see 8.4).
- `engine/overworld/events.asm:356` notes that the coast sand tile is in bank 1.
- Sand has no animation entry in the Johto anim tables.

### 5.4 Other fixed tiles

- vTiles2 tile $7F is never written by the tileset loader (`home/map.asm:1007`, `:1062`).

## 6. How to add a new Johto area tileset

1. Art. Create `gfx/tilesets/<area>.johto_common.png`. Its first 128 tiles become GFX1 and the next 128 become GFX2. Keep to the reserved slots in section 7. The image must be grayscale for the editor (`polished-map` `src/tileset.cpp:219-220`).
2. Makefile. No edit is needed. The pattern rules at `Makefile:321-344` produce the `.vram0.lzp` and `.vram1.lzp` files (inferred).
3. Include. In `data/tilesets.asm`, add a section like the one for Outlands (`:125-139`):
   - GFX1 INCBIN `<area>.johto_common.2bpp.vram0.lzp`
   - GFX2 INCBIN `<area>.johto_common.2bpp.vram1.lzp`, or add the label to the `$ff` terminator list (`:945-993`) if there is no GFX2
   - Data INCBINs for `_metatiles.bin.lzp`, `_attributes.bin.lzp`, `_collision.bin.lzp`
   - GFX0 can reuse johto_common by adding the label to the list at `:71-77`
4. Constants. Add `TILESET_<NAME>` in `constants/tileset_constants.asm`. Placing it above line 11 makes it roof-eligible. Inserting it shifts all later IDs (inferred). `NUM_TILESETS` and `TILESET_LENGTH` update automatically.
5. Table entry. Add `tileset Tileset<Name>` in `data/tilesets.asm`, in the same position as the constant (`:13-65`). `assert_table_length` (`:66`) enforces the count.
6. Animations. Add `Tileset<Name>Anim::` in `data/tileset_anims.asm`, using the `tileframe` macro and ending with `DoneTileAnimation`. Reuse an existing table if the slots match (for example, the Traditional table at `:25-39`).
7. Metatiles, attributes, collision. Create `data/tilesets/<name>_metatiles.bin`, `_attributes.bin` and `_collision.bin`. Collision has a source rule at `Makefile:364`. Metatiles and attributes can be produced in the editor (see section 8). Attribute bit 3 must be set for IDs that point into the add-on (section 2.3).
8. Palettes. Johto tilesets have no entry in `SpecialBGPalettes` (`data/maps/palettes.asm:25-118`). To add one, use the `special_bg_pal tileset, TILESET_<NAME>` form shown at `:97-118`. Roof palettes are per map group (section 5.1).
9. Map assignment. In `data/maps/maps.asm`, set the map's tileset to `TILESET_<NAME>`. Field-move collision per tileset is in `data/collision/field_move_blocks.asm` (inferred to be optional).
10. Editor. See section 8.1 for how the editor finds the add-on file.

## 7. How to edit johto_common safely

- All seven Johto tilesets that use GFX0 share johto_common: Traditional, Modern, Coast, Outlands, Ancient, Sacred and Battle Tower (`data/tilesets.asm:71-77`). Editing a tile changes every one of them.
- Do not place art in $0A-$12. That is the roof slot (section 5.1).
- Do not change tiles that animations overwrite: $03, $14, $1C-$1D, $30-$33, $34-$35 and $60-$62 (section 5.2). Art there is replaced once animation runs.
- Tile $7F is never loaded (section 2.4). Do not rely on it. The same goes for add-on sheet tiles 127 and 255.
- The Makefile `.vram*p` variants at `Makefile:346-353` are 127-tile versions for other sheets. Johto does not use them.

## 8. Gotchas

### 8.1 johto_coast.johto_common.png (editor-side file)

- Build reference: none. `data/tilesets.asm:102` and `:108` point the Coast GFX1 and GFX2 at `johto_modern.johto_common.2bpp.vram{0,1}.lzp`. A grep for `johto_coast` in the build-related files finds only `data/tilesets.asm`'s block-data lines, the coast anim table name, and the utils scripts. So editing this PNG does not change the ROM (inferred).
- Git: the file is tracked. It is byte-identical to `gfx/tilesets/johto_modern.johto_common.png` (checked with `cmp`). If you edit Modern's sheet, copy it over this file too, or the editor will show stale Coast graphics.
- Why it exists. The polished-map editor (`/home/bryan/Documents/Romhacks/polished-map`) defines the naming rule: `<name>.<base>.png` is an add-on to `<base>.png`.
  - `before_suffix` takes the text after the first dot, up to a comma. `after_suffix` takes the text after a comma (`polished-map src/utils.cpp:77-88`).
  - `Config::tileset_png_paths` and the before/after path functions resolve those names (`src/config.cpp:96-131`).
  - `Tileset::read_graphics` loads base tiles first, then the add-on, then the after-sheet (`src/tileset.cpp:127-167`).
- How the file gets picked. The tileset dropdown lists every PNG in `gfx/tilesets` (`src/option-dialogs.cpp:439-471`). It strips the name at the first dot (`remove_suffix`, `src/utils.cpp:71-75`) and compares it to the lowercase TILESET_ constant names (`src/option-dialogs.cpp:363-390`). So `johto_coast.johto_common.png` matches `TILESET_JOHTO_COAST` and is selected for the Coast (inferred; the code was read, not run).
- Consequence for editing: on save, `Tileset::write_graphics` writes the base portion to `johto_common.png` when a base file is present (`src/tileset.cpp:230-235`). Saving any add-on through the editor can therefore rewrite the shared base sheet (inferred from the write path).

Other editor-side tables that mention Johto names:
- `utils/metatiles.py:214-216` gives a preview palette for johto_traditional and johto_modern, but not johto_coast (fallback not traced).
- `utils/find-unused-tiles.py:22-24` and `utils/unused_blocks.py:8-10` list johto_coast.

### 8.2 Other Johto sheets in the tree that the build does not use

- `gfx/tilesets/johto_sacred.johto_common.png` is the same kind of editor-only copy as Coast's. It is tracked, byte-identical to `johto_traditional.johto_common.png` (checked with `cmp`), and not used by the build. Sacred uses Traditional's sheets (`data/tilesets.asm:83`, `:89`). Keep it in sync by hand.
- `gfx/tilesets/johto_overcast.johto_common.2bpp*` are stale build outputs. They are gitignored (`.gitignore:7`) and have no source PNG. Only `utils/map-all.py:22` and `utils/metatiles.py:218` still mention `johto_overcast`. It is safe to delete them.

### 8.3 utils/transpose2.py is a one-off script

- It hard-codes `name = 'johto_traditional'` (`utils/transpose2.py:5`).
- It reads `gfx/tilesets/johto_traditional.png` and `johto_traditional2.png` (`:22-23`). Neither file is present in the tree (glob check). It also predates the `<area>.johto_common` naming.
- It rewrites `data/tilesets/johto_traditional_{metatiles,attributes}.bin` in place (`:43-65`). Do not run it as is.

### 8.4 Sand overlaps add-on GFX2

Sand writes bank 1 vTiles4 tiles $70-$76 after GFX2 (`home/map.asm:1068-1070`). That is add-on sheet tiles 240-246. No current add-on is that long (the largest, Modern, has 192 tiles), so nothing is lost today. A new add-on with more than 240 tiles must leave 240-246 empty.

### 8.5 Missing GFX2 tilesets

Ancient, Battle Tower Outside and Snowtop Mountain load no GFX2 (`data/tilesets.asm:947-993`). Bank 1 IDs $80 and up are unused for them (inferred).

### 8.6 Constant renumbering

Inserting a `TILESET_` constant before `NO_ROOF_TILESETS` shifts later IDs. It also changes which tilesets are roof-eligible, since the roof test is `< NO_ROOF_TILESETS` (`home/map.asm:1005-1008`). Re-check the table order in `data/tilesets.asm` (inferred).

## 9. Palettes: per tileset or per map?

- Johto tilesets have no tileset-specific palette file in `gfx/tilesets`. A glob for johto found none.
- Johto tilesets are absent from `SpecialBGPalettes` (`data/maps/palettes.asm:25-118`). So palette choice is per map: maps use `PALETTE_AUTO` (`constants/map_data_constants.asm:44`, `data/maps/maps.asm`).
- The BG palette source for tilesets is `gfx/tilesets/bg_tiles.pal` (`data/tileset_palettes.asm:3`). The exact `PALETTE_AUTO` resolution path was not traced (inferred to use time-of-day tables).
- Roof palettes are per map group (section 5.1).

## Sources (repo file:line)

- `data/tilesets.asm:3-7, 9-20, 66, 71-77, 82-89, 94-96, 101-108, 113-122, 125-139, 142-151, 156-170, 862-874, 945-993`
- `constants/tileset_constants.asm:3-11, 60, 74, 76-85, 96`
- `ram/vram.asm:1-16`, `ram/wramx.asm:543-555, 1688, 1814`
- `home/map.asm:971-1074, 1889-1919`
- `home/gfx.asm:33-34`, `home/video.asm:86-98`
- `engine/tilesets/mapgroup_roofs.asm:1-31`, `data/maps/roofs.asm:1-47`
- `engine/tilesets/tileset_anims.asm:1-35, 208-226, 254-273, 278-295, 327-344, 464-485, 788-805, 866-905`
- `data/tileset_anims.asm:1-63`
- `engine/tilesets/tileset_palettes.asm:351-379`, `data/tileset_palettes.asm:3, 8-10`, `data/maps/palettes.asm:25-118`
- `Makefile:321-328, 337-353, 364`, `tools/sub_2bpp.sh:1-16`
- `gfx/misc.asm:3-4, 39`, `engine/overworld/events.asm:356`
- `utils/transpose2.py:5, 22-23, 33-41, 43-65`
- `utils/metatiles.py:214-216`, `utils/find-unused-tiles.py:22-24`, `utils/unused_blocks.py:8-10`, `utils/map-all.py:22`
- `engine/overworld/map_setup.asm:405-421`, `engine/overworld/load_map_part.asm:26-59`
- Polished Map editor (`/home/bryan/Documents/Romhacks/polished-map`): `src/utils.cpp:71-88`, `src/config.cpp:80-131`, `src/tileset.cpp:127-167, 219-220, 230-235`, `src/option-dialogs.cpp:363-390, 439-471`
