# Sevii Islands as a fourth region: routing draft (2026-12-09)

**Resuming the 1:1 island copies (trace8, collision, merges, Johto-only fit)? Read `RESTART.md` first.**

Design only; nothing touches the build. Base: Retro Redrawn's `../retro_redrawn_kanto/sevii_full_old.png`
(Gen 2-style art at native GBC scale, so one 32 px cell = one block) and its area list `areas_sevii.js`.

**Look at `world_day_small.png` first** (labels, gates, ferry lines); `world_day.png` / `world_nite.png` are
full size (191x229 blocks).

## What was done
1. **Traced the 23 FRLG areas into Johto blocks** (`trace.py` → `traced/`). Each 32x32 cell of the sheet is
   matched against every rendered Johto block, scored per 16 px quadrant on pixels *and* collision class
   (water / land / grass / wall / ledge / door), so the traced maps keep the original's walkable layout even
   where the art has no Johto equivalent. Building blocks are only allowed where the cell shows roof pixels.
   `traced/NAME_cmp.png` shows source | traced side by side; `NAME.txt` has per-cell errors, `NAME.cls` the
   quadrant classes. **Traced maps are rough**: towns lose houses, FRLG's 16 px rocks and mesas come out
   blocky, Four Island and Seven Island are the worst. They are a base layer, not finished maps.
2. **Laid every map on one block grid** (`world.py`, `MAPS`). Islands 1-3 sit at their sheet positions /32;
   islands 4-7 moved 6 blocks south to make room for sea routes. Edge connections are *derived* from the grid
   (`connections.txt`: 64 one-way entries = 32 links, every one with an offset). Rules checked: no overlaps,
   at most one map per side, every map within the (W+6)(H+6) <= 1300 buffer.
3. **Drew 8 new sea routes and 2 new ship-only islands** (`new/*.amap`, built with `mk.py`, which also prints
   the seam against each neighbour). All pass amap.py's reachability check.
4. **Opened the traced boundary reefs** where a route attaches: `fixes.py` writes `traced/*.fix.ablk` (Bond Bridge path west,
   Resort Gorgeous north reef, Treasure Beach east rocks, Four Island east inlet, Water Labyrinth west
   corridor, Memorial Pillar east reef, Tanoby east reef, Ruin Valley south-west water). `world.py` prefers a
   `.fix.ablk` over the plain trace.

## Tile-level trace (`trace8.py`, 2026-12-09): the base for 1:1 copies
The sheet is real Crystal 8x8 tiles. Matched by shape (any palette, any flip), 97-99% of One Island's tiles hit
a Johto tile. Water and roof *colours* differ only because those palettes animate or depend on the map group.
`trace8.py` builds every 32 px cell from its exact 16 tiles, reuses Johto blocks where equal and records new ones
in `trace8/blocks.json` (with collision per quadrant taken from Johto quadrants with the same 4 tiles; `?` = no such quadrant).
`trace.py`'s block-level traces in `traced/` are superseded for redraws.

- Three `areas_sevii.js` origins are off the 8 px grid (Outcast +4,0; Seven Island 0,+6; Sevault South +5,+5);
  `NUDGE` corrects them. `trace.py` never did, so those three old traces are misaligned.
- **Blocks are the limit, not tiles.** One Island group (Town, Treasure Beach, Kindle Road, Mt. Ember) uses
  235 distinct blocks (31 Johto + 204 new) from only 55 VRAM tiles; 153 blocks appear once. Merging rare blocks
  that differ in <= 4/16 tiles with the same collision gives ~168. Whole region: 1287 blocks, so one tileset per
  island group, not one per region.
- One Island's 14 missing tiles: Mt. Ember boulders (Strength boulders are objects in Crystal), the mesa top
  edge, a stair tile (exists in kanto/cave gfx), the pier planks (port gfx), one roof edge.
- Bryan's decisions (2026-12-09), now in `trace8.py`: stairs (kanto 0x67, 0x37) and pier (port 0x05) are
  imported tiles (`IMPORTS`, provisional bank-1 slots); Mt. Ember's 16 boulders are Strength objects
  (`NAME.objects`, floor traced underneath; 16 of the 17 object slots); quadrants with no Johto collision
  are WALL and flagged (`review` in blocks.json, red in `NAME_coll.png`); merges are proposed, never applied
  unreviewed (`merges.png` cards, `merges.json` `ok` field: null = undecided).
- Collision calls live in `collision_decisions.json` (quadrant signature -> collision; `trace8.py` reads it):
  stairs and pier FLOOR, cliff corners WALL. Per-square calls go in `collision_overrides.json`
  (map -> "qx,qy" in 16 px steps); a block whose collision changes there gets its own copy, because
  collision belongs to the block. Kindle Road's pocket: HOP_LEFT down the rock line, HOP_DOWN along its
  bottom, Johto's grass HOP_DOWN above it made FLOOR. Sea rock lines stay BUOY (WALL_TILE in
  collision_permissions.asm, so impassable). `NAME_coll.png` shows the full collision overlay;
  Mt. Ember's rock lines: y31, y41, y55 HOP_DOWN, x15 (y49-51) HOP_LEFT. **One Island group collision is
  complete (0 flagged).** Merge review DONE 2026-12-09: 6 accepted, 49 rejected; grids in `trace8/NAME.txt`
  have accepted merges applied -> **223 blocks** (30 Johto + 193 new). Next: build the One Island tileset
  (compact ids, .ablk for Polished Map++). Review mechanics: `merges_NN.png` cards, calls in `merge_decisions.json`
  (by block id; numbers in `trace8/merges.json` are frozen, retired ones kept as `gone`). Page 1 and #9-16
  all rejected: rare-block merges mostly move a visible edge. Hand block edits go in `block_edits.json`
  (`{"mirror": "bx,by"}` or `{"copy": "bx,by"}`; Mt. Ember (6,15) = mirror of (8,15), (4,28) = copy of (5,28)). Boulder floor is the map-wide
  majority neighbour tile, not the nearest (that put cliff under boulders against slopes).
- Before the collision calls: 230 blocks (31 Johto + 199 new), 45 merge proposals -> 185; 108 flagged quadrants, including
  every imported stair (they need FLOOR). Remaining approximated tiles: the mesa top edge, one roof edge,
  a few Mt. Ember cliff corners.

## Routing
Islands 1-3 (One, Two, Three + Kindle Road, Mt. Ember, Treasure Beach, Cape Brink, Bond Bridge) and
islands 4-7 are two groups. **The only ways south are two Whirlpool reefs** (FRLG's Rainbow Pass, as places):
Rainbow Channel row 4 (under Three Isle Port) and Treasure Strait row 18. Everything is otherwise Surf.

```
 Mt.Ember
    |
 Kindle Rd --E-- Brink Passage --E-- Bond Bridge --E-- Three Island
    |                 |                                    |
 One Island -E- Two Island(-N- Cape Brink -N- Brink)  Rainbow Channel [WHIRLPOOL] --W-- Rainbow Shoals
    |                                                       |                              |
 Treasure Beach -E- Treasure Strait [WHIRLPOOL]        Outcast Island                Resort Gorgeous
                          |                                 |                              |
 Four Island -E- Icefall Sound -E- Water Labyrinth --------(Resort)                        |
                                        |                   |
 Seven Island -E- Swimmers' Narrows -E- Five Island -E- Memorial Pillar -E- Pillar Current -E- Green Path
    |                                                                                      |   (N: Outcast)
 Sevault Canyon N - S - Tanoby Ruins -E- Tanoby Reach -E- Ruin Valley -N- Six Island ------+
```
Loops: One–Kindle–Brink–Cape Brink–Two–One; and the big southern ring Five–Pillar–Green Path–Six–Ruin
Valley–Tanoby Reach–Tanoby–Sevault–Seven–Narrows–Five.

**Ship-only** (drawn in the right-hand band, not on the grid): Navel Rock and Birth Island (traced, moved
off the grid: in the sheet Navel Rock sat inside Treasure Strait's water and Birth Island inside Tanoby
Reach), plus new **Umbra Isle** and **Coralline Atoll**. Proposal: all ferries sail from One Island's
harbour (the Kanto ferry from Vermilion lands there); the overview's dashed lines show the nearest port.

## New maps (headers in each `.amap` have hook, layout, beats, seams)
| Map | Size / buffer | Grid pos | Hook |
|---|---|---|---|
| Brink Passage | 31x17 / 851 | 19,48 | Reef-split strait; **Bramble Isle** continues Bond Bridge's west island, with **Bramble Grotto** (sea cave) |
| Rainbow Channel | 20x29 / 910 | 92,83 | **The gate**: Rainbow Reef with 3 whirlpools; Prism Cay + Channel Warden; the Seven Stacks |
| Rainbow Shoals | 32x24 / 1140 | 60,88 | Central hub: **Sevii Beacon** lighthouse, three sandbars, the beached **S.S. Tangerine** wreck (dungeon) |
| Treasure Strait | 20x26 / 832 | 10,87 | Second gate (row 18); treasure-map side quest across the cays |
| Icefall Sound | 14x20 / 520 | 20,113 | Cold water; **Frost Grotto**, a sea-level back door into Icefall Cave B1F |
| Swimmers' Narrows | 10x30 / 576 | 45,131 | **Sevii Swim Meet**: three buoy lanes, start and finish floats |
| Pillar Current | 12x20 / 468 | 86,145 | **Lantern Cay** (evening lantern event for the Memorial Pillar) |
| Tanoby Reach | 30x29 / 1260 | 77,191 | **Sunken Causeway** linking Tanoby and Ruin Valley; sealed **Causeway Shrine** |
| Umbra Isle (ship) | 22x20 / 728 | far east | **Shrine of the Eclipse**, the Umbra Circle of standing stones, sun/moon pagodas |
| Coralline Atoll (ship) | 22x18 / 672 | far south-west | Ring reef and lagoon, marine station, **Coral Grotto** |

## Art from the tile sheet (stamps: preview only)
`stamps.py` pastes pieces of `../eclipse_unversioned/pokemon_tiles.png`, coloured with a Johto palette, over
the block render (`new/*.stamps`, 16 px step coords). Under each stamp the blocks are walls (or sand at a
door) so collision is already right. To build them they need importing like the SW97 pagoda was:

| Stamp | Sheet x,y,w,h | Origin | Used for |
|---|---|---|---|
| `palm` | 954,260,16,32 | SW97 | Prism Cay, Shoals, Coralline rim |
| `dome_cave` | 756,2007,48,40 | SW97 | Bramble, Frost and Coral grottos |
| `ferry` | 756,1334,128,56 | Gen 1 boat | S.S. Tangerine wreck; ship at the Umbra/Coralline piers |
| `shrine` | 756,1679,80,96 | SW97 shrine gate | Shrine of the Eclipse |
| also listed in `stamps.py` | `dome`, `dome_low`, `dome_cave2`, `stair_cave`, `tower` | | unused so far |

Johto blocks used for the sea: `35` water, `01` sand (the sea meets sand flush, as in Cianwood), `31 39 34 36`
+ `30 32 38 3a` buoy-rock rows (half-block walls, the Route 41 grammar), `0a` sea stacks, `07` whirlpool
(whirlpool on its top-left quadrant, so it sits in a `31` rock row), `a3` pier, `6a 70 6b / 6c 72 73 6d`
hill with cave, `08 09/7e 7f/13 0f/1a 11` short lighthouse, `96 97/9a 9b` hut (door: top-right of `9a`),
`b6 b7/ba bb` one-storey pagoda (door: bottom-right of `ba`), `ac` cherry tree.

## Tools
- `trace.py [IDENT...]` (needs `venv/bin/python3` for numpy): retrace areas into `traced/`.
- `mk.py NAME`: amap.py on `new/NAME.amap`, writes `new/NAME.json`, prints seams per neighbour
  (W/L/X per step on both sides). `mk.py NAME --context W H`: text view of the world around a planned rect.
- `world.py [--time nite]`: aggregate render + `connections.txt`; `MAPS`, `FAR`, `GATES`, `FERRIES` at the top.
- `stamps.py`: stamp pieces and palettes.

## Open decisions
1. Does the region keep FRLG's story beat (Celio, Rainbow Pass, Ruby/Sapphire) or only its places? The gates
   here assume HM Whirlpool.
2. Tileset: everything outdoor is TILESET_JOHTO so edges connect (cross-tileset edges render garbage). Trainer
   Tower (Seven Island) would be a separate BATTLE_TOWER_OUTSIDE map behind a gate, like Route 40's.
3. Which traced islands get a hand redraw first, and how far to expand them (pokefollow-style ~2.4x for towns?).
4. Navel Rock's and Birth Island's legendaries (Lugia/Ho-Oh already live in Johto; Deoxys?).
5. Space: 31 outdoor maps is a new region's worth of blocks/scripts/flags; see the MBC30 note in memory
   (`project_extended_johto_space`) before committing to all of it.

## Next session (one area per session)
Superseded on 2026-12-09 by the trace8 work: see `RESTART.md`. The original plan was to hand-redraw the traced islands in groups, keeping each map's grid position and connection rows:
(a) One/Two/Treasure Beach/Kindle Road, (b) Three/Bond Bridge/Cape Brink, (c) Four/Five/Labyrinth/Resort,
(d) Six/Outcast/Green Path/Ruin Valley, (e) Seven/Sevault/Tanoby. After each, rerun `world.py`.
