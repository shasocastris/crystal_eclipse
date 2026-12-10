# Sevii: 1:1 island copies, restart notes (end of 2026-12-09)

Design work in `docs/mapgen/sevii/`. Nothing touches the build; nothing from today is committed.
Routing, grid positions and the new sea routes are in `CONTEXT.md` (unchanged); this file covers today's
work on copying the FRLG islands, starting with the One Island group.

## Where we stopped

Bryan asked how close Mt. Ember gets with **only** the existing Johto blocks, because tracking hundreds
of new blocks looks like it will be a problem. The answer (`johto_fit/One-Island-Mt-Ember_cmp.png`):
layout and playability survive, the look does not (rock turns into Johto's striped cliff face, slopes into
stair-steps; about 50 squares need hand walkability fixes). I proposed a middle path and was waiting for
a yes/no:

> **Sevii kit**: design ~40-60 new blocks once (rock fill, rock edges and corners in every direction,
> the diagonal slopes, stairs set into rock, rock-line ledges, the mesa top edge), then redraw the islands
> with Johto + kit instead of copying every FRLG corner. One tileset for the whole region (190 + kit <= 256),
> which also removes the cross-tileset seam problem. Cost: FRLG layout and feel, not every corner pixel.

Proposed next steps if Bryan agrees: group the One Island group's 193 new blocks by role, render candidate
kit blocks for him to pick from (render first, let him pick, then wire; see the render-before-build memory),
then re-fit Mt. Ember with Johto + picks so all three versions (1:1, Johto-only, kit) can be compared side
by side.

Also still unanswered from earlier:
1. Should Sevii have winter twins? (Orange is excluded from seasons. Every Sevii tileset would need a twin.)
2. If we stay with per-group tilesets: reserve a shared block-id range for seams now?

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

> Read `docs/mapgen/sevii/RESTART.md`. We were deciding between 1:1 copies (many blocks), Johto-only
> (no new blocks, loses the look) and a Sevii kit of ~40-60 designed blocks. [Your answer on the kit, winter
> twins and seam ids.]
