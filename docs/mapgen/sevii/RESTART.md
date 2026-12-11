# Sevii: island copies, restart notes (end of 2026-12-10)

Design work in `docs/mapgen/sevii/`. Nothing touches the build; nothing from 2026-12-10 is committed
(`kit.py` new, `johto_fit.py` refactored, `trace8_all/` new). Routing, grid positions and the new sea routes
are in `CONTEXT.md` (unchanged).

## Where we stopped (2026-12-10)

Bryan's answers on 2026-12-10:
- **Sevii kit: yes.** The islands are redrawn with Johto blocks + a small set of new blocks, not 1:1 copies.
- **Winter twins for Sevii tilesets: no.**
- **Tileset plan: shared core + per-group extras.** A single universal blockset was tested and doesn't fit
  (below). So every island group's tileset = Johto 190 + the same ~30 **core** blocks at the same ids
  (that also solves the seams) + ~30 extras for that group (<= 256).

**Core picked (2026-12-10):** `core_picks.json`, 32 blocks: the recommended 30 minus 2fb (all tall grass,
but one quadrant is FLOOR, a collision slip in the unreviewed traces), plus sea rocks 0fa, 10a and 1d6.
They rank low but appear in every group, so they're the likeliest blocks on sea seams.

**Waiting on Bryan:** pick One Island's extras from `kit/candidates_NN.png` (ranked by gain on top of the
core; recommended 30 in green). Copy `kit/recommended.json` to `kit_picks.json` and edit it, then rerun
`kit.py candidates` and `kit.py fit` on the 4 maps and compare the `_3way.png` panels. With the core plus the
recommended 30 extras, One Island is at 24.5% of the Johto-only cost.

Not done yet: no compact ids, no real blockset/.ablk for the kit fit, and no hand fixes of the walkability
leaks/blocks the fit leaves (red/yellow in the last 3way panel).

### Results behind the decision

One Island with a 48-block kit of its own (no core): Mt. Ember's pixel error vs 1:1 dropped from 19.1%
(Johto-only) to 3.7%, collision-class mismatches from 127 to 32 and blocked walkable squares from 33 to 16.

The whole region (`trace8_all/`, 23 maps) needs 1,218 new blocks at 1:1, and the best 66 (all free slots)
leave 44% of the Johto-only error. Only 17 of One Island's own 48 made the region's top 66. So no single
blockset of traced blocks covers Sevii.

Shared core: 30 blocks, chosen from the 127 used in >= 3 island groups. That core alone reaches 62% of the
Johto-only cost region-wide; per group it ranges from One at 52% to Three at 72%. Its 30 blocks are
13 rock edges, 8 shore, 4 ground, 3 other and 2 rock fill, with no stairs, ledges or slopes; those
become per-group extras.

One Island with core + 30 extras is at 24.5% of the Johto-only cost.

| Map | Johto-only | + core | + core + extras |
|---|---|---|---|
| Mt. Ember pixel error | 19.1% | 8.2% | 3.9% |
| Mt. Ember coll. mismatches / leaks / blocked | 127 / 17 / 33 | 97 / 37 / 34 | 27 / 6 / 15 |
| Town pixel error | 11.0% | 7.9% | 5.1% |
| Kindle Road pixel error | 2.7% | 1.0% | 0.8% |
| Treasure Beach pixel error | 2.8% | 1.6% | 0.7% |

The core alone raises leaks (rock becomes reachable), and the extras bring them back down.

Caveat: the other groups' traces in `trace8_all/` are rough. Their collision is unreviewed (853 quadrants
flagged), 121 sheet tiles are only approximated, and no merges are decided. The core ranking may shift
once those groups get One Island's treatment.

## Key findings

- **The sheet is real Crystal 8x8 tiles.** Matched by shape (any palette, any flip), 97-99% of One Island's
  tiles hit a Johto tile; colour differences are only the animated water palette and the map-group roof palette.
- **Blocks are the limit, not tiles.** The One Island group uses 53 tiles but 223 blocks (30 Johto + 193 new).
  79% of map squares are plain Johto blocks; the other 21% use 193 one-off-ish blocks (top 40 cover only half
  of them). Whole region at 1:1: about 1,287 blocks, i.e. 8-12 tilesets.
- **Merging doesn't save much.** 55 proposals, Bryan accepted 6: merging rare blocks almost always moves a
  visible edge (roof ends, cliff meeting water or sand).
- **Johto has no impassable rock block.** Its mountains are walkable plateaus (71 is FLOOR) edged by cliffs;
  impassable fill is trees or water. That is why the Johto-only fit can't look like Mt. Ember.
- Engine facts checked today: crossing an edge connection reloads the tileset (`MapSetupScript_Connection`
  runs `LoadMapTileset`), so per-map tilesets work; the 3-block neighbour strip
  (`MAP_CONNECTION_PADDING_WIDTH`) is drawn with the *current* map's blocks, so seams need block ids that mean
  the same thing on both sides. `COLL_BUOY` is `WALL_TILE` (impassable, same as WALL). ROMX had 367 KB free;
  a 200-block blockset costs about 2.5-3 KB compressed.

## Bryan's decisions (all re-applied on every run)

| File | What |
|---|---|
| `trace8.py` `IMPORTS` | Tiles imported: Kanto stairs 0x67, Kanto stair edge 0x37, port pier 0x05 (provisional bank-1 slots 0x180-0x182) |
| `trace8.py` `BOULDER_REF` | Mt. Ember's 16 boulders are Strength objects (`trace8/One-Island-Mt-Ember.objects`; 16 of the 17 object slots) |
| `collision_decisions.json` | By quadrant tile signature: stairs and pier FLOOR, cliff corners WALL |
| `collision_overrides.json` | By map square (16 px steps). Kindle Road pocket: (16,70-72) HOP_LEFT, (16,73) WALL, (17-19,73) HOP_DOWN, (18-19,72) FLOOR. Mt. Ember rock lines: y31 (20-21), y41 (13-17), y55 (16-18) HOP_DOWN; x15 (y49-51) HOP_LEFT |
| `merge_decisions.json` | Accepted #17 #21 #23 #55 #57 #60; everything else rejected; #59 replaced by a block edit |
| `block_edits.json` | Mt. Ember (6,15) = left-right mirror of (8,15); (4,28) = copy of (5,28) |

Sea rock lines stay BUOY. The One Island group's collision review is complete (0 flagged).

## Files and tools

- `trace8.py [IDENT...]` (run with `venv/bin/python3` from `docs/mapgen/sevii`): tile-level trace into
  `trace8/`. For the One Island group run it with
  `One-Island-Treasure-Beach One-Island-Town One-Island-Kindle-Road One-Island-Mt-Ember`.
  Don't delete `trace8/` between runs: `blocks.json` keeps new-block ids stable and `merges.json` keeps
  merge numbers frozen (decisions are keyed by block id). `--reset` renumbers new blocks.
- Outputs per map: `NAME.txt` (16-bit block grid, accepted merges applied), `NAME_cmp.png` (sheet | trace |
  missing tiles), `NAME_coll.png` (collision overlay: walls dimmed, ledges orange with direction, B/C/U
  outlined, red = needs review, yellow circles = boulders), `NAME.objects`. Shared: `blocks.json`,
  `merges.json`, `merges_NN.png`, `missing.png`, `report.txt`.
- `johto_fit.py NAME [--mesa --suffix _mesa]`: Johto-only approximation of a trace8 map into `johto_fit/`
  (`.ablk` opens in Polished Map++ with real Johto ids; `_cmp.png` = 1:1 | fit | walkability problems,
  red = walkable now blocked, yellow = rock now reachable).
- `trace8_all/`: trace8 run over all 23 Sevii maps (made by importing trace8 and setting `OUT`; see
  `kit.py`'s defaults). Its `blocks.json` is a superset of `trace8/blocks.json`: ids 190-406 match exactly,
  only `users` differ. Don't use its One Island grids (Bryan's accepted merges aren't all applied there).
  Never delete it: core ids >= 0x197 live only here.
- `kit.py` (output in `kit/`; all paths resolve against this folder):
  - `kit.py core [--n 30 --min-groups 3]`: ranks blocks used in >= 3 island groups across `trace8_all`.
    Writes `core_candidates_NN.png` (cards by role; `g 1 2 4` = groups using the block),
    `core_candidates.txt` (curve, per-group and per-area cost) and `core_recommended.json`.
  - `kit.py candidates`: one group's extras, ranked by marginal gain on top of the core. The core is read
    from `core_picks.json`, else `kit/core_recommended.json`; `--no-core` turns it off. Defaults to the One
    Island maps with grids from `trace8/` and blocks from `trace8_all/`. Cards show `id xUSES collision`,
    `#rank gain%` and the edge direction; green = recommended, white `PICK` = in `kit_picks.json`.
    Roles: town & other, ledges, stairs, shore, rock fill, slopes & shade, rock edges, ground, other.
  - `kit.py fit NAME`: Johto-only / + core / + core + extras with the same weights as `johto_fit.py`.
    Writes `NAME_3way.png` (1:1 | Johto | +core | +core+extras | walkability overlay) and `NAME_kit.txt`
    (stats + 16-bit grid). Blocks with cave/sign/roof/pier tiles may only go where the 1:1 cell has one.
  - Ranking = greedy marginal gain of the johto_fit unary cost (colour + pixels + collision class).
- `johto_fit.py` is refactored into `fit()` / `unary()` / `fit_stats()` for `kit.py`; its own output is
  byte-identical to before.
- Gotcha: importing `trace`/`render_ablk` chdirs to the repo root, so relative paths in these scripts must
  be anchored to the script's folder.
- PNGs under `docs/mapgen/` are git-ignored; rerun the scripts to regenerate them.
- Old `trace.py` / `traced/` are superseded for redraws (they also misalign Outcast, Seven Island and
  Sevault South, whose origins `trace8.py` corrects with `NUDGE`).

## Still open (One Island group)

- 7 tiles are still approximated: the mesa top edge on Treasure Beach (39 squares), one roof edge, five
  Mt. Ember cliff corners. Visible as red in `NAME_cmp.png`'s third panel.
- 4 cave mouths (3 Mt. Ember, 1 Kindle Road) need warps once interiors exist.
- Mt. Ember has 1 object slot left after the boulders; some boulders may need to go or become Rock Smash rocks.
- Nothing is a real tileset yet: no compact ids, no `.ablk` for the 1:1 version, no tile graphics file.

## Resume prompt

> Read `docs/mapgen/sevii/RESTART.md`. We chose a shared core of ~30 blocks + ~30 per-group extras.
> [I've written core_picks.json / kit_picks.json, or: walk me through the core sheet.]
