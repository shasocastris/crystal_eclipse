# Expanded Johto: context for resuming (written 2026-11-04)

This document is self-contained: it lets a fresh session continue the "expanded Johto" map work without the old conversation. It covers the goal, the method that worked, every draft so far and how to rebuild it, the tools, what the drafts mean for the real build, and the open questions. A ready-made prompt for the next session is at the end (§12).

Everything here is in `docs/mapgen/expand/`. Sources (builders, `.amap`, `.ablk`, headers) are tracked; renders (`*.png`) are gitignored. Never `git add -A`, and nothing is in the build yet. Wider map-making context (the earlier batches of new maps, tileset knowledge, the steps for adding a map to the build) is in `docs/mapgen/CONTEXT.md`. This file covers the `expand/` work only.

---

## 1. The goal

shasocastris wants an **expanded Johto**:
- The existing maps stay **recognisable** but get **larger**, with **more to explore**, both in towns and on routes.
- He's not confident drawing art himself, so the method has to work with the existing Johto tileset and need no new graphics.
- The model is `../pokefollow`, a pokecrystal fork whose Kanto (Pallet Town, Pallet Lake, Route 1, Oak Corral, Viridian City, Route 2, Pewter City) is an expanded remake of the originals.

The work so far is **design drafts only**: text-grid `.amap` files, the `.ablk` files built from them, and renders. They walk the player's route north from New Bark Town:

```
            Route 36 ── Violet City ── Route 31 (gate)
                            │              │
                         Route 32       Route 30
                                           │
New Bark ── Route 29 ── Cherrygrove ───────┘
```

## 2. Status at a glance

| Map | Vanilla | Expanded | Area | Buffer (≤1300) | Main file | All exits reachable |
|---|---|---|---|---|---|---|
| New Bark Town | 10x9 | 24x20 | 5.3x | 780 | `newbark.amap` (written by hand) | yes |
| Route 29 | 30x9 | 44x14 | 2.3x | 1000 | `route29.amap` | yes |
| Cherrygrove City | 20x11 | 28x20 | 2.5x | 884 | `cherrygrove.amap` | yes |
| Route 30 | 13x27 (this repo) | 20x40 | 2.3x | 1196 | `route30.amap` | yes |
| Violet City | 20x18 | 28x24 | 1.9x | 1020 | `violet.amap` | yes (the Rare Candy needs Surf, as in vanilla) |
| Route 31 | 20x9 | 30x14 | 2.3x | 720 | `route31.amap` | yes |
| Route 32 | 10x45 | 14x58 | 1.8x | 1280 | `route32.amap` | yes (two vanilla-style warnings, see §6) |
| Route 36 | 24x9 | 34x14 | 2.2x | 800 | `route36.amap` | yes, once the Ranger's event hides him (see §6) |
| Union Cave 1F | 10x20 | 18x24 | 2.2x | 720 | `unioncave/uc1f.amap` | yes (south ladder needs Surf, as in vanilla) |
| Union Cave B1F | 10x18 | 18x24 | 2.4x | 720 | `unioncave/ucb1f.amap` | vanilla's Surf/Strength gates kept (see §6) |
| Union Cave B2F | 10x18 | 18x24 | 2.4x | 720 | `unioncave/ucb2f.amap` | all Surf, as in vanilla |
| Route 33 | 10x9 | 20x15 | 3.3x | 546 | `azalea/route33.amap` | yes |
| Azalea Town | 20x9 | 32x18 | 3.2x | 912 | `azalea/azalea.amap` | yes (Gym and Well behind vanilla's flagged Rockets) |
| Route 34 | 10x27 | 16x31 | 1.8x | 814 | `azalea/route34.amap` | yes (Day Care yard via the building, beach via Surf, as in vanilla) |
| Ilex Forest | 15x27 | 22x30 | 1.6x | 1008 | `azalea/ilex.amap` | N→S needs Cut, as in vanilla; Azalea gate moved to the SE corner |
| Ilex Forest (new layout) | 15x27 | 22x30 | 1.6x | 1008 | `ilexnew/ilexnew.amap` | N→S needs Cut; drawn from scratch, an alternative to the row above |
| Ilex Forest, 3 maps | 15x27 | 29x29 + 29x29 + 17x17 | 7.5x | 1225/1225/529 | `ilex3/ilex_{s,n,shrine}.amap` | S→N needs Cut; shrine needs Cut then Surf; a third alternative |
| Ilex Forest, 3 maps, iteration 2 | 15x27 | 29x29 + 29x29 + 21x21 | 8.0x | 1225/1225/729 | `ilex3b/ilex_{s,n,shrine}.amap` | same gating; shrine EAST of the south map |
| Route 34 North / South | 10x27 | 16x15 + 16x22 | 2.2x | 462/616 | `greenfield/route34{n,s}.amap` | yes (Day Care yard via the building, beach via Surf, as in vanilla) |
| Greenfield (new city) | - | 32x22 | new | 1064 | `greenfield/greenfield.amap` | yes, every door and the mansion |
| Route 34 N/S, iteration 2 | 10x27 | 20x18 + 20x20 | 2.8x | 624/676 | `greenfield2/route34{n,s}.amap` | yes; links only Goldenrod, the Ilex gate and Greenfield |
| Greenfield, iteration 2 | - | 34x24 | new | 1200 | `greenfield2/greenfield.amap` | yes |
| Route 34 N/S + Greenfield, Kanto | 10x27 | 20x18 + 20x20, 34x24 | - | 624/676/1200 | `greenfield3/*.amap` | yes; TILESET_KANTO |
| Route 34 N/S + Greenfield, iteration 3 | 10x27 | 20x18 + 20x20, 36x24 | - | 624/676/1260 | `greenfield4/*.amap` | yes; johto_modern |
| Goldenrod City, 4 maps | 21x18 | 4 × 28x24 | 6.4x | 1020 each | `goldenrod/gr_{nw,ne,sw,se}.amap` | yes, city-wide (`citywalk.py`); only the fenced Magnemite and the Engineer-blocked Magnet Tunnel mouth are cut off, on purpose |
| Goldenrod, pass 2 (the Cross) | 21x18 | vanilla + 28x22 N, 26x24 W, 34x18 E | 5.9x | 952/960/648/960 | `goldenrod2/g2_{n,w,c,e}.amap` | yes, city-wide (`check.py`); Harbor landing Surf-only (drawbridge up), tunnel mouth Foreman-blocked, on purpose |
| Goldenrod Harbor (west of pass 2) | - | 32x26 | new | 1216 | `harbor/harbor.amap` (+ `w_harborday.amap`) | yes, all five maps on Harbor day (`harbor/check.py`); Swimmers need Surf; 0 padding mismatches |

- Gallery: https://claude.ai/artifact/Gopa3NeqizhH6fJ9GTjpRL (version 21, section "Expanded Johto", Union Cave under `#union-cave`, Route 33 to Ilex Forest and Greenfield under `#azalea`, Goldenrod under `#goldenrod`), with side-by-side comparisons of every draft.
- Union Cave was added 2026-11-23; Route 33, Azalea, Route 34, Ilex Forest and Greenfield the same day (section `#azalea`); Goldenrod, its second pass and Goldenrod Harbor 2026-11-24 (`#goldenrod`).
- Comparison images: `compare/<map>.png` (vanilla vs expanded) and `compare/pf_*.png` (Crystal Eclipse vs pokefollow).
- shasocastris's verdict: "excellent". He wants to come back to this soon.

## 3. What pokefollow taught us (the six rules)

Measured by rendering pokefollow's maps with its own tiles (`ref/*.png`) next to this repo's Kanto (`ref/vanilla/*.png`):

| Map | Vanilla | pokefollow | Area | What changed |
|---|---|---|---|---|
| Pallet Town | 10x9 | 24x20 | 5.3x | Same three landmarks in the same arrangement; a river with two bridges splits the town; fenced yards; ragged forest edges. |
| Route 1 | 10x18 | 19x24 | 2.5x | A winding road through a wide forest, a big tall-grass meadow, a cliff-and-river band with a bridge, and an east branch to a side map. |
| Pallet Lake / Oak Corral | — | 13x13 / 16x12 | new | Side areas on their own small maps. |
| Viridian City | 20x18 | 23x20 | 1.3x | Barely bigger but far denser: about 20 buildings against 6, a canal, a pond plaza. |
| Route 2 | 10x27 | 10x35 | 1.3x | Same width, longer, two parallel lanes. |
| Pewter City | 20x18 | 20x18 | 1.0x | Redrawn at the same size: gardens and flower beds. |

The rules:
1. **Keep the landmarks and their relative positions**, along with the connection directions. Recognition comes from layout ("the lab is top-left, the water is east"), not exact blocks.
2. **Scale by map type.** Tiny towns about 2.4x per side; routes about 2x wider and a little longer; big cities denser rather than larger.
3. **Water and bridges** are the main structuring tool.
4. **Every plot gets an edge**: a fence, hedge or flower bed.
5. **Ragged, organic edges** instead of straight walls of trees.
6. **Side areas go on separate small maps.**

## 4. The method that worked

Early drafts looked generic. These are the things that fixed that, in order of impact:

1. **Paste vanilla verbatim.** Copy vanilla block rows or chunks into the new grid unchanged (Cherrygrove's shore, Violet's north half, all of Routes 32 and 36), then add new space *around* or *between* them. It reads as the original instantly. For routes, insert whole new **bands** (rows) or **column strips** at natural seams: forest divides, or rows where the path is one block wide.
2. **Strong structure:** a brook splitting a town, hedged yards, one-block roads with path ledges (`56`), stands of wood that split a route into "rooms", ledge-terraced meadows (hop south, walk round to come back).
3. **Roughening pass** (`rough.py`): grass touching forest gets small-tree blocks, so edges look organic.
4. **Verify in a loop:** run `amap.py`, read the warnings, move objects off walls and trees, and repeat until it's clean. Then check the PNG by eye.
5. **Python builders that assert row widths.** Every builder asserts `len(row) == W`. Hand-counting characters went wrong constantly.

Coordinates: a block is 2x2 steps. `obj`/`exit` lines use **step** coordinates, so block (bx,by) covers steps (2bx..2bx+1, 2by..2by+1). The map buffer limit is `(W+6)*(H+6) <= 1300`.

Shifting vanilla data after inserting bands: if N block rows are inserted above vanilla row r, every vanilla event at or below r moves by +2N steps in y. The same applies to columns and x.

## 5. Tools (all in `expand/`, Python 3 + PIL; `make` must have run once so the gfx exist)

| Tool | Use |
|---|---|
| `amap.py SRC.amap [--time nite --suffix _nite] [--season winter]` | Copy of `../handmade/amap.py`. Builds `NAME.ablk` and renders `NAME.png`, `NAME_grid.png` (block ids), `NAME_marked.png` (objects + sightlines) and the night variant. Prints a reachability matrix (walk / +cut / +cut+surf between every pair of `exit`s) and warns about objects on walls or unreachable. |
| `rough.py IN OUT --seed N --p P --scatter S` | Ragged forest edges. Only touches `,` cells. `keep X Y` lines (block coords) protect a cell. It adds the key `!=3c ?=3d @=3e $=3f &=64 +=62 \|=60 <=5d >=5e %=61 /=5c`, so **don't use those characters for anything else** (note that `%` is *not* the mountain floor after roughening). |
| `jgrid.py` | Shared helper for the route builders. `vanilla(name, w)` returns the vanilla `.ablk` as lists of block bytes; `row(str)` converts a hand row via the `CH` legend; `emit(fn, rows, W, head, tail)` asserts widths, assigns key characters to any unknown blocks (avoiding the rough.py characters) and writes the `.amap`. |
| `meta.py NAME` | After `rough.py`: wraps `NAME.amap` with `NAME_header.txt` and appends `NAME_objs.txt` (it strips old `#` and `obj` lines first, so it can be rerun). |
| `violet_meta.py` | The Violet-only predecessor of `meta.py`. |
| `unioncave/cgrid.py` | Cave counterpart of `jgrid.py` for TILESET_CAVE. Terrain chars `H L W ?` plus features (`o` boulder, `O` pile 2e, `M` mat 24/23, `D` ladder 1f, `U` ladder 07, `S` stairs 12, `C` mouth 13, `v` ledge 39, `b` one-step lane 1e, `F` waterfall 2c). `paste()` keeps vanilla blocks; `build()` re-autotiles only rock/water whose neighbourhood changed (rules from `../caves/cavelib.py`); `thin()` flags one-block rock; `emit()` writes a `tileset cave` `.amap`. |
| `azalea/mgrid.py` | johto_modern counterpart of `jgrid.py` (Azalea, Route 33; reusable for Routes 34/35, Goldenrod). Own legend: `T , . " * o`, tree fringes `Y` 2f (trees over grass), `y` 3b, `Z` 3f (headbutt cluster), pond `( ^ ) [ ~ ]` (54 76 55 58 35 59, no bottom shore), `=` 57 grass ledge, `g` 47 sign, mountain `A N` (6a 70 top), `M` 71 floor, `m` 72 bottom, `L R` 68 69 sides, `b n` 6c 6d bottom corners, `1 2` 14 15 one-row house (door = right half of 14), `q w p` 48–4a fence. `emit()` writes every key and `tileset johto_modern`. **rough.py does not work here** (its keys are johto blocks; 3c is a sign in johto_modern), so roughen by hand with `Y` and `Z`. `emit(..., tileset=, ch=)` takes another tileset's legend (Ilex uses `tileset='forest'`). |
| `render_other.py REPO OUTDIR Map... [--grid]` | Renders named maps from another pret hack with that hack's tiles. Used for `ref/` (pokefollow) and `ref/vanilla/` (this repo). |

`jgrid.CH` legend (also the de-facto Johto block vocabulary):

```
T 05 forest     . 01 path     , 02 grass     " 03 tall grass   * 04 flowers
~ 35 water      ( 54  ^ 76  ) 55  pond top-left/top/top-right shore
[ 58 / ] 59 left/right shore      { 79 / } 7a inner corners
_ 56 path ledge = 57 grass ledge  o 0a rock pile   # 61 4-tree cluster (headbutt)
S 47 sign/grass s 45 sign/path    C 73 cave mouth
q w p 48 49 4a  picket fence (left/mid/right)
c d / e f  2c 2d / 2e 2f  cabin/old house (door = right half of 2e)
1 2  14 15  small house           g h / i j k  08 09 / 10 11 0b  W-edge gate
A N K  6a 70 6b  mountain top L/mid/R    L M J  68 71 69  mountain sides/floor
b m n  6c 72 6d  mountain bottom L/mid/R W E 6f 6e  mountain inner corners
B 89 plank bridge/jetty  P 06 pink pier walkway  H 43 pier rail  Q 36 rocky water
r R 31 32 sea rocks
```

Other blocks used: `18 19 / 1a 1b` Pokémon Center, `18 19 / 16 17` Mart, `18 19 / 16 1e` player-style house, `18 1f 19 / 1c 77 1e` Elm's lab, `18 1f 19 / 1c 1d 1e` Gym, `0e` east-edge gate block, `0c 0d / 08 09 / 1a 11` south-facing gate (Ruins of Alph), `65`/`64` hedges, `ac` cherry tree, `3c-3f` single-tree quarters, `5b` Cut tree.

## 6. Each draft in detail

Each `.amap` header has KEPT / ADDED / CONNECTIONS / TODO blocks, and the `obj` lines place the full vanilla cast plus new items. The `obj` labels are design names, not script labels.

### New Bark Town: `newbark.amap` (24x20, written by hand)
- Kept: Elm's Lab in the north-west, the player's house next to it, the neighbour's house south-west, Elm's house south-east, the sea on the east edge (to Route 27), and the west road with the teacher stop.
- Added: Bark Brook (a north–south stream) splitting the town into the vanilla quadrants, with two plank footbridges; hedged yards; two new houses; a hilltop meadow behind a ledge; a jetty for the fisher and the Surf start; Elm's research field (a hedged tall-grass plot).
- Exits: W (0,17) on rows 8–9; PIER (45,16); HILL (8,3). Doors: lab (10,11), player's house (33,11), neighbour (9,23), Elm's house (33,25), new houses (13,29) and (31,29).
- TODO: the brook runs off the north and south edges into the border block.

### Route 29: `build29.py` → `route29_base.amap` → `rough.py --seed 3 --p 0.55` → `route29.amap` (44x14)
- Kept: the west-to-east road, the Route 46 gate at the top middle, tall grass on the road at the New Bark end, one-way ledges, the fruit tree, and the full cast (Fisher, Cooltrainers, Youngster, Teacher, Tuscany, Potion).
- Added: an upper tier reached only from the gate path, with a fruit grove (west) and a woodland pond with the Fisher (east); a rest cabin (2c–2f) at (47,15) standing in for a Pokémon Center; stands of wood; south meadows below a second ledge.
- Exits: W (0,13) on row 6; E (87,17) on rows 8–9, which lines up with New Bark's W; GATE (41,1).

### Cherrygrove City: `buildcg.py` → `cherrygrove.amap` (28x20)
- Kept: vanilla's west shoreline pasted verbatim (rows 2–8, cols 0–8), the Center and Café on the north side, Guide Gent, the cherry trees, the Mystic Water fisher, the rival at the east entrance.
- Added: a north avenue to Route 30, a Mart, a second street of houses, a fishing pier, and the cherry grove (the south half) with a winding path, fruit trees and picnickers.
- Exits: N (27,0) on cols 13–14; E (55,9) on rows 4–5; PIER (8,23).
- TODO: the Pokémon Center art waits on the no-Center decision (an inn?); cherry trees stay pink in winter.

### Route 30: `build30.py` → `route30_base.amap` → `rough.py --seed 5 --p 0.55` → `route30.amap` (20x40; header re-added by hand)
- Kept: the single-lane west road (col 3) with path ledges on rows 5, 12, 16, 28 and 33 (hop going south, walk round going north), Joey near Cherrygrove, the Berry House by its pond, the signed Mr. Pokémon branch, the east tall-grass lane, Kimono Girl Hana, the fruit trees and items.
- Added: Mr. Pokémon's hilltop (a plateau behind a ledge with its own pond), a fenced berry garden, Hana's flower glade, three ledged meadows, a south-east pond with the hidden Lure Ball.
- Exits: N (6,0) and S (6,79), both on col 3; MrPokemon (31,5); BerryHouse (11,43).

### Violet City: `buildviolet.py` → `violet_base.amap` → `rough.py --seed 2 --p 0.45 --scatter 0.03` → `violet_meta.py` → `violet.amap` (28x24)
- Kept: vanilla rows 0–8, cols 4–18, pasted at cols 6–20. That's Sprout Tower between its moats, the Gym, Earl's Academy, the cemetery house and the Surf-only Rare Candy nook. Also kept: the nickname house at the same spot (3,15), the rock outcrop, the Center and the Route 31 gate (`0e`) on the east edge.
- Added: a full-width main street (row 9), an avenue (cols 13–14) from the tower to Route 32, a second street (row 14), seven old-style houses (2c–2f), a Mart, a garden pond, and Earl's practice field (fenced tall grass with Academy trainers).
- Exits: W (0,9) on row 4 → Route 36; S (27,47) on cols 13–14 → Route 32; GATE (55,24)/(55,25) → Route 31's gate. 16 door warps are listed in the file.
- Open: the south half is more open than vanilla's woods.

### Route 31: `build31.py` → `route31_base.amap` → `rough.py --seed 4 --p 0.6 --scatter 0.04` → `meta.py route31` (30x14)
- Kept: the Violet gate on the west edge (`08 09 / 10 11 0b`, warp (4,10)), the road east, the L-shaped pond above the road, Dark Cave's mouth (48,7) in the north-east rock face with its sign, the ledged tall grass south of the gate, the south opening to Route 30, the mail Fisher, Wade, Erick, the fruit tree, the Potion and the Poké Ball.
- Added: a T-junction where the lane turns south at col 18, two ledge-terraced meadows (south-west), a fenced orchard with two fruit trees, Erick's wooded pocket (south-east) with a hidden glade item, and a rock pile by the cave path.
- Exits: S (36,27) on col 18.

### Route 32: `build32.py` → `route32_base.amap` → `rough.py --seed 6 --p 0.55 --scatter 0.03` → `meta.py route32` (14x58)
- Kept: **all 45 vanilla rows, block for block, in cols 0–9.** That's the Ruins gate top-left, the rock outcrops, the Cooltrainer's corridor (col 9), the pink pier with its rails, the Center by the sea, Union Cave and the closing rock wall.
- Added:
  - Cols 10–13: a grass shelf beside the Cooltrainer's corridor, reachable only past him (block (10,4) is kept as forest so his coord event at (18,8) still blocks), plus open sea with rock islets.
  - Band 1 (new rows 12–16): a meadow with a woodland pond and a ledge.
  - Band 2 (new rows 25–28): a fisherman's cabin, door (13,55).
  - Band 3 (new rows 44–47): a jetty (89) north of the Center, with a new Fishing Guru at (20,93).
- **Vanilla row shift:** rows 0–11 +0; rows 12–19 +5 blocks (+10 steps); rows 20–34 +9 (+18); rows 35–44 +13 (+26). So: the Center warp (11,73) → (11,99); Union Cave (6,79) → (6,105); the Slowpoke Tail coord event (7,71) → (7,97).
- Exits: N (12,0) on cols 5–7; RuinsGate (4,3).
- Warnings: the hidden Great Ball sits in the trees (as in vanilla), and the Roar TM guy is behind Cut (as in vanilla).
- It's at the buffer limit (1,280). At 58 rows, 14 columns is the widest it can be, so it grew 1.8x rather than 2x.

### Route 36: `build36.py` → `route36_base.amap` → `rough.py --seed 7 --p 0.55 --scatter 0.03` → `meta.py route36` (34x14)
- Kept: all of vanilla, split at its forest divide (between vanilla cols 11 and 12). West: the National Park gate, the trainer-tips path, Suicune's spot and the path north to Route 37. East: the flower meadow, the road to Violet, the Ruins of Alph gate in its rock ledge, Arthur, Noni, the Ranger and the Rock Smash guy.
- Added:
  - An 8-column woodland inserted between the halves: a pond, a straight road (the two `5d` blocks on it were turned into path), and a ledge over a tall-grass dell.
  - Two rows on top so the Route 37 path is longer.
  - A 3-row southern band with a meadow and pond, reached through a gap opened at vanilla block (4,8).
  - Two columns on the east.
- **Vanilla shift:** y +4 steps for everything; x +16 steps for vanilla x ≥ 24. So: Park gate warps (6,12)/(6,13); Ruins gate warps (51,17)/(52,17); Suicune coord events (8,11)/(10,11).
- Exits: E (67,12) on row 6; N (14,0).
- The Ranger at (23,13) plugs the west-half choke exactly as in vanilla, where an event flag hides him. Because of him, amap reports the north exit and the TrainerTips2 sign as gated. There's no real problem.
- Sudowoodo is not an object on Route 36 in this repo.

### Union Cave 1F / B1F / B2F: `unioncave/build_uc1f.py`, `build_ucb1f.py`, `build_ucb2f.py` (each 18x24)
- Method: `unioncave/cgrid.py` (§5). No `rough.py`: cave edges come from the autotiler. Each builder reads `<name>_header.txt` and `<name>_objs.txt` and writes `<name>.amap`; then run `amap.py` on it with an **absolute path** (`render_ablk` chdirs to the repo root, so relative paths land there).
- Vanilla gates, which the drafts keep: 1F is walkable from Route 32 to Route 33; its south ladder needs Surf. B1F from the Ruins is a dead end without Surf (to the 1F ladder plateau) or Strength (the boulder to the south Ruins mat). All of B2F needs Surf.
- **1F:** vanilla rows 0–8 and 9–19 in cols 0–9 with a 4-row **Gallery** band between them (rows 9–12) and an 8-col east strip: the **Hikers' Rest** (opened at block 9,6–7; healer Hiker, Hiker trainer, hidden HARD STONE) and the **Echo Pool** (opened at 9,19; old Fisher with the Friday Lapras hint, Fisherman trainer, BIG PEARL on a Surf islet, hidden STARDUST). The Gallery has a ledge (39) dropping in from the Rest, a Firebreather and an ESCAPE ROPE. Shift: vanilla rows 9–19 +8 steps, so Route 33 mat (17,35)→(17,43), south ladder (3,37)→(3,45), hidden Hyper Potion (4,21)→(4,29). 16 object_events.
- **B1F:** vanilla rows 0–11 in place, rows 14–17 moved +4 blocks; the solid rows 12–13 became the 6-row **Dig Site** band. East strip: the **Boulder Hall** (opened at 9,4; Hiker, hidden SMOOTH ROCK) and a second Strength boulder at (28,14) in a one-step lane (`1e` blocks) down to the Dig Site (Scientist, Hiker, THICK CLUB, hidden NUGGET), whose floor ends at an **underground river** (Surf; opened at 9,19 into the B2F ladder strip; STAR PIECE beach, a Swimmer). Shift: 1F ladder (3,33)→(3,41), B2F ladder (17,31)→(17,39), Andrew (5,32)→(5,40), Calvin (17,30)→(17,38). 15 object_events.
- **B2F:** all vanilla in place, nothing moves. Lake channels opened east at 9,4–5 and 9,14–15 into the **Pillar Lake** (Fisherman, NUGGET); a two-block cave waterfall (`2c`) to a WATER STONE alcove; vanilla's south shore (row 17, cols 3–7) opened into the **Lapras lake** (islet with hidden ULTRA BALL, Swimmer). 13 object_events.
- Warps to re-point when built: Route 33 → 1F (17,43); 1F south ladder ↔ B1F (3,41); B1F ↔ B2F (17,39). Ruins of Alph Outside and Route 32 warps are unchanged.
- amap labels the B1F Dig Site "needs Surf" because it models the boulders as blocking; in play it needs Strength (or Surf from the B2F side).

### Route 33: `azalea/build33.py` → `azalea/route33.amap` (20x15, johto_modern)
- Kept: all of vanilla at cols 8–17: the mountain and Union Cave's mouth, the ledged grass room with the sign, Hiker Anthony, the Lass and her fruit tree, the road west.
- Added: an 8-col west woodland with a rain pond, a Fisherman and a hidden REVIVE (the mountain runs on west overhead, matching Azalea's); a 6-row south band with a rest hut (door (5,21)), a tall-grass meadow split by a grass ledge (walk round the west end to come back), a Picnicker, a Camper, a DAMP ROCK and a small pond.
- Shift: x +16 steps, y +0. Cave warp (11,9)→(27,9); sign (27,11); Anthony (22,13); Lass (29,16); fruit tree (30,16).
- Exits: W (0,14) on row 7; Cave (27,9); Hut (5,21). 8 object_events.

### Azalea Town: `azalea/buildazalea.py` → `azalea/azalea.amap` (32x18, johto_modern)
- Kept: all of vanilla, split at the forest divide east of the Lumber Yard (vanilla cols 0–11 in place, 12–19 → 18–25). Two vanilla edits: blocks (3,0),(4,0) `2f`→grass to open Kurt's pocket north; (12–14,7) → path so the main road runs straight to Route 33.
- Added: a 4-row top band with **Kurt's Apricorn Grove** (RED/BLU/YLW/GRN trees beside vanilla's WHT, hidden MIRACLE SEED); the **Slowpoke Pond** strip (cols 12–17) between a lane and the main road; the mountain capped with a top edge (6a/70) instead of an unreachable plateau; a small grove behind the Well; a 5-row south band with a lane from the Gym lot to the Route 33 road, two houses (doors (25,27), (39,27)), a pond meadow and headbutt woodlots with a **Charcoal apprentice** and a hidden ETHER.
- Shift: y +8 steps; x +12 for vanilla x ≥ 24. Warps: Center (15,17), Kiln (21,21), Lumber Yard (21,13), Kurt (9,13), Gym (10,23), Well (43,15), Ilex gate (2,18)/(2,19). Coord events: rival (5,18)/(5,19), Celebi (9,14). Hidden Full Heal (43,14), in the Well's rock as in vanilla.
- **17 object_events, the cap.** More Slowpokes or a visible item means a vanilla object goes.
- amap shows the Gym and Well doors gated: the flagged Rockets stand in them, as in vanilla.

### Route 34: `azalea/build34.py` → `azalea/route34.amap` (16x31, johto_modern)
- Kept: all of vanilla: the sea and its current down the W side, the road from Goldenrod, the Day Care (side door on the road, front door onto its private yard), the Ilex gate, the Surf-only Cooltrainer beach, the half of Azalea's gate on the E edge, and the full cast.
- Added: a 6-col strip E of the Day Care (vanilla col 9 moves to col 15): the private yard and its railed pond run on east; below them a wide **pasture** with a breeder's cottage (door (21,37)) and a Lass. A 4-row band after vanilla row 3: a sea-shore meadow with a Fisherman, and through a gap a **berry clearing** with two fruit trees and a hidden GOLD BERRY.
- Shift: y +8 steps for vanilla y ≥ 8; x +12 for vanilla x ≥ 18. Gate warps (13,45)/(14,45); Day Care (11,22)/(11,23)/(13,23); Brandon (30,36); Day Care Pokémon (14,26)/(17,27); Cooltrainers (11,56)/(3,56)/(6,59).
- As in vanilla, amap reports the Day Care yard (Pokémon, hidden Super Potion) as unreachable (you go through the building) and the hidden Rare Candy as sitting in a tree. 16 object_events (12 vanilla + Fisherman, Lass, 2 fruit trees).

### Ilex Forest: `azalea/buildilex.py` → `azalea/ilex.amap` (22x30, TILESET_FOREST)
- Tileset forest (40 blocks, fixed nite palette): `05` big tree, `01` floor, `04` flowers, pond `07 03 0d / 0a 02 0b`, small-tree edges `09` top, `11` bottom, `0c` left, `0e` right (and corners `08 10 12 14–17`), `0f` Cut tree, `13` sign, `20` shrine, ledges `18–1c`.
- Kept: vanilla rows 0–21 in cols 0–14; every event keeps its coordinates except the Azalea gate. Edits: vanilla col 5 rows 18–21 opened to floor (a path south from the clearing at (4–6,17)).
- **Moved (shasocastris's call, 2026-11-23):** the Azalea gate building goes from the SW corner to the SE corner (cols 19–21, rows 26–28) so it reads as the way in from Azalea, which lies east; its mat is on its W side at (18,28). Warps (3,42)/(3,43) → (37,56)/(37,57). `IlexForestAzaleaGate` points at ILEX_FOREST warps 2/3 by index, so nothing else changes. The old SW corner is now a clearing joining the west-edge path to the Hollow.
- Play-test the Farfetch'd chase: its spots are all in vanilla rows, but the new openings beside them may give it extra escape routes.
- Added: an east strip with the **Glade** (a second pond off the north half, Bug Catcher, hidden TINYMUSHROOM) and lanes off the Farfetch'd half (BIG MUSHROOM); the **Woodcutters' Hollow** where vanilla's bottom five rows were solid (spring pond, hidden LEAF STONE, two felled Cut trees, an old woodsman), running east to the moved Azalea gate.
- Gates: N reaches S only with Cut, and only once the flag-hidden Lass / Charcoal Master / Kurt are gone, exactly as vanilla. Checked with every NPC removed: walk no, +cut yes. The Glade pond touches the south lanes, so Surf would bypass the Cut tree, but Surf comes after Cut.
- `fringe()` adds small-tree edges to new floor and keeps each only if no block changes which gate reaches it. 16 object_events.

### Ilex Forest, new layout: `ilexnew/buildilexnew.py` + `ilexnew/ilexnew_grid.txt` → `ilexnew/ilexnew.amap` (22x30, TILESET_FOREST)
- Asked for 2026-11-23 as an **alternative** to the expanded Ilex: a new forest rather than vanilla with space added. Both drafts are kept; pick one.
- The design grid is a plain text file (`ilexnew_grid.txt`: `T . * ( ^ ) [ ~ ] c S s = M`, `G` for the gate buildings, which the builder fills in). The builder adds small-tree edges with the same reachability-checked `fringe()` and never puts one on a block holding an object or exit.
- North half (Route 34 side): the old road east from the gate, Wayne's clearing, the Mossy Pond (Harvey), a ledge hop from the road into the West Hollow (Dale, signpost, Silverpowder), the Headbutt Glade (tutor, X Attack).
- The **Cut tree at (13,13)** is the only link; `python3 buildilexnew.py --map` prints which gate reaches each block (no `B` = no shortcut).
- South half (Azalea side, where the story starts): the Shrine Glade under the Cut tree, the shrine pond (hidden Mist Stone), the Charcoal Camp (Master, apprentice, Kurt), the **Farfetch'd Thicket** (a 3x3 lattice of paths round four tree masses) and a dead-end lane with the Revive; the road runs down the east side to the Azalea gate in the SE corner (mat at (18,28), warps (37,56)/(37,57)).
- Implementation cost is higher than the expanded draft: every Ilex event is new, and the Farfetch'd chase's 10 `moveobject` spots must be rewritten (proposed spots are in the header). Compressed blocks 215→260 (+45, Map Blocks 3), much cheaper than the expanded draft's +147.
- 15 object_events (the 13 vanilla ones plus an old woodsman and a BIG MUSHROOM).

### Ilex Forest, three maps: `ilex3/build.py` (+ `mazegen.py`, `*.spec`) → `ilex3/ilex_s.amap`, `ilex_n.amap`, `ilex_shrine.amap` (TILESET_FOREST)
- Asked for 2026-11-23: a much larger Ilex, closer to the anime, split into three maps and drawn as a maze in the style of Gen 1 Rock Tunnel. Third alternative; the other two Ilex drafts are kept.
- `mazegen.py` reads a `.spec`: a (2n+1)² grid of 3x3-block rooms, 1-block walls and pillars (legend in its docstring: `d` gap, `c` Cut tree, `=` ledge, `w`/`l` water, `e` edge opening, `H`/`G` gate buildings, `S` shrine). Then `bump()` drops big trees into rooms and `fringe()` adds small-tree edges; both keep a block only if no block changes which exit reaches it (walk and +cut).
- **ILEX_FOREST** (south, 29x29): the Farfetch'd rescue. Azalea gate in the SE corner (warps (49,54)/(49,55)), Charcoal Master and apprentice beside it. A Cut tree at block (10,4) is the only way to the north opening at block column 6. A second Cut tree at (2,12) guards the west lake, which runs off the west edge (block rows 13–15).
- **ILEX_SHRINE** (17x17): the Celebi shrine, Kurt, the hidden Mist Stone and a MIRACLE SEED. Reached only by Cut then Surf: its lake leaves through the east edge at rows 9–11, so the west connection to ILEX_FOREST has offset 4. No warps.
- **ILEX_FOREST_NORTH** (29x29): the Route 34 gate in the NW corner, Wayne, Harvey and Dale plus four new trainers (parties to be written), the Headbutt tutor, the signpost, Silverpowder, the Ether ball and the hidden Ether, and a MAX ETHER. The south opening at block column 6 joins ILEX_FOREST (offset 0). Walkable throughout; the maze is the route.
- Implementation: two new maps and their constants, edge connections between the three maps, the shrine script and Kurt moved to ILEX_SHRINE, and all 10 Farfetch'd `moveobject` spots rewritten. Four new trainers need event flags (not scarce). Compressed blocks 215→918 (+703: south 393, north 380, shrine 145).

### Ilex Forest, three maps, iteration 2: `ilex3b/build.py` + `ilex3b/*.spec` (uses `ilex3/mazegen.py`)
- Asked for 2026-11-23: the hidden shrine moves to the **right** of the Azalea-side map, and all three mazes are redrawn so the two iterations can be compared. `ilex3/` is kept unchanged.
- **ILEX_FOREST** (29x29): Azalea gate SE (warps (49,54)/(49,55)), Charcoal Camp in the room beside it, Farfetch'd mid-west. The north opening moves to block column 18; a Cut tree at block (6,8) is the only way there, so the Lass and the Big Mushroom are behind it. The lake sits on the east wall (blocks 25–28, rows 9–11) behind a Cut tree at (26,12).
- **ILEX_SHRINE** (21x21, up from 17x17): you Surf in through its west edge at rows 9–11, so the east connection from ILEX_FOREST has offset 0. A short channel leads to a landing; the shrine stands in a grove at the top centre with Kurt below it; Mist Stone NW, Miracle Seed SE.
- **ILEX_FOREST_NORTH** (29x29): Route 34 gate NW, south opening at block column 18 (offset 0), seven trainers, the Headbutt tutor in the east, and two one-way ledges.
- Compressed blocks 215→952 (+737: south 380, north 360, shrine 212).

### Route 34 North/South + Greenfield: `greenfield/build.py` → `route34n.amap`, `route34s.amap`, `greenfield.amap` (johto_modern)
- Asked for 2026-11-23: split Route 34 so a new city, GREENFIELD (from the anime: flower-filled valleys, windmills, a Pokémon Center, a play park where Lisa battled, and the Hale mansion), can sit east of Route 34 South. The Day Care stays on Route 34 North.
- **Route 34 North** (16x15) is rows 0–14 of `azalea/route34.ablk`, unchanged: Goldenrod down to the Day Care yard fence. S connection offset 0.
- **Route 34 South** (16x22): a new 6-row band, then rows 15–30 of the expanded draft. The band carries the sea and the main path down, and turns a road east at rows 4–5 to the east edge. Vanilla objects shift y −18 steps against the expanded draft.
- **One connection per side**: Route 34 South's east connection becomes Greenfield (offset −15) instead of the cosmetic Azalea one. Azalea's west connection can stay; the gate building's left column is still drawn at Route 34 South col 15. Greenfield sits wholly above Azalea (its bottom row is two rows above Azalea's top), so the town map stays consistent.
- **Greenfield** (32x22): entered at its west edge rows 19–20 on the main road (Pokémon Center, Mart, two houses). It climbs north in terraces split by ledge rows 12 and 6, with stair gaps at cols 16 and 9. Lower terrace: pond, a house, the Florist. Middle terrace: flower fields, two windmills, the fenced play park (Lisa). Upper terrace: more flowers and windmills. NE: the **Hale mansion** (7x3, door (24,3)) behind a garden with twin ponds and a gated fence; Molly in the garden.
- **Windmills are placeholders** (block 26 over 2a, the radio-tower dish): johto_modern has no windmill art and about 124 free block slots. They need drawing.
- Compressed blocks: Route 34 North 145 + South 142 (expanded single map 249, vanilla 192); Greenfield 278. Needs a new landmark, map group slot and interiors (PC, Mart, three houses, the mansion).

### Route 34 North/South + Greenfield, iteration 2: `greenfield2/build.py` (all three redrawn)
- **Rule (Bryan, 2026-11-23): Route 34 never connects to Azalea.** Its only links are Goldenrod (north edge), Ilex Forest (the gate on Route 34 South's south edge) and Greenfield (Route 34 South's east edge). Azalea's west connection to ROUTE_34 goes too. The first set in `greenfield/` is kept as drawn.
- Drawn from scratch around two vanilla chunks pasted unchanged: the **Day Care** (`Route34.ablk` rows 6–10, cols 5–9: building, side door, yard, pond fence) and the **Ilex gate** (rows 18–20, cols 6–7). Vanilla rows 0–1 stay on Route 34 North so the Goldenrod seam matches.
- **Route 34 North** (20x18): sea and road down the west; the Day Care at (6,7) with its yard closed by a tree on the east; a berry meadow, a railed pond, Todd, Ian, Keith.
- **Route 34 South** (20x20): the road turns east at rows 4–5 to Greenfield; Gina's tall grass, Brandon, Samuel and the Trainer Tips sign on the way down to the Ilex gate at (9,16); the Surf-only Cooltrainer beach in the SW.
- **Greenfield** (34x24): an east–west valley entered at its west edge rows 10–11 (Route 34 South rows 4–5). North side: a slope of flower fields with three windmills above ledge row 7, and the Pokémon Center, Mart and two houses on the main street. NE: the **Hale mansion** (9x3) over a pond garden, gated straight off the main street. South side: the fenced **play park** (Lisa) and a flower valley with a pond, two windmills and a house. Windmills are still placeholders.
- Compressed blocks: Route 34 North 175 + South 134 (vanilla 192); Greenfield 309.

### Route 34 North/South + Greenfield on TILESET_KANTO: `greenfield3/build.py`
- Asked for 2026-11-23: the iteration-2 plan drawn with the Kanto tileset. `greenfield/` and `greenfield2/` are kept.
- **Cross-tileset seams don't work**: a connected map's blocks are drawn with the current map's tileset, so Goldenrod (johto_modern) and a Kanto Route 34 North would show each other's edge rows as garbage. Vanilla never connects Johto and Kanto maps by edge. Route 34 North therefore has **no north connection**: a gatehouse at its top (door (4,1), warp (9,3)) leads to a new ROUTE_34_GOLDENROD_GATE, whose far door needs a gate facade on Goldenrod's south edge, replacing Goldenrod's south connection. Route 34 South ↔ Greenfield are both Kanto, so that seam is clean.
- Kanto vocabulary: trees 0f, path 01, grass 0a, tall grass 0b, flowers 74, ledge 07, water 43, sea edge 64, pond 1d/1f/1e over 65/43/64, fence 77 (solid bottom half only), side fence 5f (solid right half), sign 56. **00 is a Cut tree** in Kanto's collision; the beach is 01. Pokémon Center 20 21/7c 72, Mart 20 21/7c 81, cottage 38 39/3c 3d (Pallet), gate from Route 2 (4f 04 50 / 20 54 21 / 7c 7d 7e, mat on top).
- **Day Care** redrawn, since Kanto has no side-door block: 4-wide with a left door to the road and a right door to the yard. The yard is closed by a 5f fence and trees (a 77 fence row leaked through its walkable top half), so it is still reached only through the building.
- Ilex gate on Route 34 South's south edge in Route 2 style (warps (20,35)/(21,35)). Windmills are placeholders (75 over 09).
- Compressed blocks: Route 34 North 149 + South 135; Greenfield 295.

### Route 34 North/South + Greenfield, iteration 3: `greenfield4/build.py` (johto_modern, all redrawn)
- Asked for 2026-11-23 after the Kanto try was dropped: back to Johto, all three maps drawn again. Same rules: Route 34 links only Goldenrod, the Ilex gate and Greenfield; Day Care on North. Earlier sets kept.
- **Route 34 North** (20x18): the road jogs east at rows 5–6 and runs down cols 9–10; the vanilla Day Care chunk sits east of it at (11,8) (side door (23,18)/(23,19), front door (25,19)); berry meadow NE, shore and Fisherman W.
- **Route 34 South** (20x20): the fork to Greenfield is at rows 8–9 (Brandon on it); the main road bends right to the vanilla Ilex gate at (11,17) (warps (23,35)/(24,35)); Gina's grass W; Surf-only beach SW.
- **Greenfield** (36x24, buffer 1260/1300): built in code, not a text grid. A central **avenue** (col 17) climbs from the main street through ledge terraces at rows 8 and 4 (stairs at cols 3/17/32) to the **Hale mansion** (9x3, door (17,3)). Windmills stand in pairs on each terrace; the Pokémon Center, Mart and houses are on the lower terrace; houses on a south lane; the fenced **play park** SW and a pond meadow SE. Entered at W rows 12–13 (offset 4 against Route 34 South's rows 8–9). The first draft sealed off the top terrace (the avenue's only gap led into the mansion door); side stairs fixed it.
- Compressed blocks: Route 34 North 171 + South 159; Greenfield 284.

### Goldenrod City, four maps: `goldenrod/build.py` → `gr_nw/ne/sw/se.amap` (each 28x24, johto_modern)
- Full handoff in `goldenrod/NOTES.md` (districts, Harbor and Tunnel hooks, warp table, interiors, art gaps). Rebuild with `goldenrod/render.sh`; `goldenrod/citywalk.py` checks reachability over all four maps joined (`--map` draws it).
- Drawn as one 56x48 canvas and cut into quarters, so the seams line up by construction. Vanilla is split along its own avenue (cols 9–10 stay west) and main street (row 8 stays north); each quarter is pasted unchanged into one map. Shift per quarter (steps): NW +22,+22; NE −22,+22; SW +22,−10; SE −22,−10.
- **NW, Tower Hill & Bayfront**: Sunflower Boulevard from the Route 35 gate (moved to the top edge, door (41,1)) down to Route 34; Goldenrod Bay, promenade and Lighthouse Pier; Radio Heights, Post, Times, Gate Park, Station Square.
- **NE, Uptown & Magnet Yard**: Uptown Flower Gardens; Magnet Ridge (vanilla's east mountain, 3 wide) with Magnet Gap; the rail yard (main line and a siding end at cliff "portals"), Depot, cottages; **Magnet Tunnel** mouth `73` at (15,7), warp (31,15), Engineer blocking it.
- **SW, Old Town & Wharf**: vanilla's west shore becomes the **Old Canal**'s east bank (its coves filled); **Harbor Road** (rows 5–6) bridges it and runs west through the Wharf to the edge where **Goldenrod Harbor** joins, past a Customs Officer; the Basin and jetty open into Route 34's sea; Hotel, Fishing Club, Southside.
- **SE, Market District & Works**: the Goldenrod Bazaar market street and Bazaar Hall, the South Canal along the bottom; the Power Plant, a fenced substation with a Magnemite, sheds, a dorm and East End Park.
- **Gold Pond sits on the four-map corner.** Connections never draw the diagonal map, so the player sees the border block there; with border `35` (water) on all four maps and a 6x6 water core on the corner, that square reads as pond.
- johto_modern mountains are a walkable `71` plateau ringed by wall faces; the `73` mouth's CAVE tile is a warp, not a path (citywalk treats it as a stop). `66` street trees and `44`/`46` rails are half-walkable.
- Compressed blocks: NW 326, NE 354, SW 319, SE 304 (1,303 B against vanilla's 319). Needs three new map constants sharing the Goldenrod landmark, every interior's exit warp re-pointed to its quarter, and about 25 new interiors (or doorless fronts).

### Goldenrod, pass 2 "the Cross": `goldenrod2/build.py` → `g2_{n,w,c,e}.amap` (johto_modern)
- Full handoff in `goldenrod2/NOTES.md`. Rebuild with `goldenrod2/render.sh`. `goldenrod2/check.py` walks the city across connected seams only, and simulates each map's 3-block padding (connection strips per the `connection` macro, else the border block) against the real neighbour, listing mismatches a reachable cell can see.
- **Vanilla stays whole and in place as Downtown** (GOLDENROD_CITY, 21x18). Edits: the Route 35 gate block becomes avenue; Main Street opens west onto the Causeway; the NE ridge lobe is trimmed for Rail Lane (row 4). No vanilla warp, object or sign moves.
- **North** (28x22, Downtown offset −7; Route 35 offset 12, gate door (33,1)): Park Avenue, a 4-wide tree-lined boulevard; Goldenrod Park with the City Meadow (tall grass, needs a wild table), headbutt groves, the Goldenrod Bowl stage and a boathouse; Museum Row (Museum, apartments, Library, Conservatory).
- **West** (26x24, offset 0): the Causeway to Lantern Isle (Aquarium, Lantern Market, Fishermen's Row, piers). The road ends at a raised **drawbridge** over a buoyed channel; the landing on the west edge is where Goldenrod Harbor joins, and a `changeblock` lowers the bridge on Harbor day.
- **East** (34x18, offset 0): Rail Lane past Masons' Row; the Magnet line runs into the East Massif (col 30); the Old Quarry is a U-cut in its own rock block opening onto a seawall road. The **Magnet Tunnel** mouth is in the quarry's back wall (16,11), warp (33,23), with a Foreman in it.
- Every map uses border `35`; the outer edges are sea, so the city reads as a peninsula. One cosmetic padding mismatch is left (a seawall end post seen from the north map's bay).

### Goldenrod Harbor: `harbor/build.py` → `harbor.amap`, `w_harborday.amap` (johto_modern)
- Full handoff in `harbor/NOTES.md`. Rebuild with `harbor/render.sh`. Drawn against pass 2; `build.py` imports pass 2's grids, and `check.py` calls pass 2's `check.run()` over all five maps with the drawbridge lowered.
- 32x26 at world (−58, −2). Harbor Road (rows 10–11) arrives on a railed pier from Lantern Isle. North of it: the Seafarers' Inn (PC, no Center), Harbormaster, Customs House, Ferry Terminal and ticket plaza, and the fenced Cargo Yard (Warehouse Office, Shady Sailor). South: the Ferry Pier and an empty Drydock. A breakwater rings the Basin out to the Harbor Light (Radio Tower pieces). Buoys mark the Shipping Channel on the east edge; the west edge is open sea.
- **Harbor day:** a `changeblock` on GOLDENROD_WEST lowers the bridge (rows 7–10, cols 0–3), the Bridge Keeper steps off, and the connections are added. `w_harborday.amap` is that state, for checking only.
- 267 B compressed. Six interiors. Art gaps: ship, bridge deck, cranes, crates.
- Compressed blocks: North 295, West 170, East 218, Downtown 318 (vanilla 319), so +683 B (pass 1: +984 B). About 16 new interiors.

## 7. How the maps join (connection offsets for implementation)

| Pair | Expanded geometry | Note |
|---|---|---|
| New Bark W ↔ Route 29 E | both rows 8–9 | lines up |
| Route 29 W ↔ Cherrygrove E | row 6 against rows 4–5 | needs an offset |
| Cherrygrove N ↔ Route 30 S | cols 13–14 against col 3 | needs an offset |
| Route 30 N ↔ Route 31 S | col 3 against col 18 | offset −15 |
| Route 31 ↔ Violet | gate warp pair: Route 31 (4,10) ↔ Violet (55,24/25) through the gate interior | the west edge connection is now only visual |
| Violet S ↔ Route 32 N | cols 13–14 against cols 5–7 | needs an offset |
| Violet W ↔ Route 36 E | row 4 against row 6 | offset −2 |
| Route 36 N ↔ Route 37 | col 7 | was +4; recheck |
| Route 32 S ↔ Route 33 | rock edge | visual only |
| Route 33 W ↔ Azalea E | row 7 against row 11 | offset +4 (Azalea side −4); the mountain rows line up too |
| Azalea W ↔ Route 34 E | gate halves at Azalea row 8, Route 34 row 26 | stays −18 / 18 (against vanilla Route 34 it would be −14) |
| Goldenrod NW ↔ NE, SW ↔ SE, NW ↔ SW, NE ↔ SE | cut from one canvas | offset 0 on every inner seam |
| Route 35 S ↔ Goldenrod NW N | gate at NW cols 20–21 | Route 35 isn't expanded yet; recheck |
| Goldenrod SW S ↔ Route 34 North N | SW cols 16–21 = Route 34 North cols 0–5 | offset −16 from SW's side; check against whichever Route 34 iteration is chosen |
| Goldenrod SW W ↔ Goldenrod Harbor | Harbor Road, SW rows 5–6 | Harbor not drawn yet |
| Goldenrod NE ↔ Magnet Tunnel | cave warp at NE (31,15) | a warp, not a connection |
| Pass 2: Downtown ↔ North / West / East | N −7, W 0, E 0 | Route 34 stays at 5 (vanilla); Route 35 joins North at 12 |
| Pass 2: West ↔ Goldenrod Harbor | Harbor rows 9–12 = West rows 7–10 | Harbor east → West at 2, West west → Harbor at −2; added on Harbor day |
| New Bark E, Route 29 N (gate), Route 27, Route 46 | | not checked yet |

## 8. Cost of putting these in the build

- **Block data:** all eight fit where they already live.
  - Map Blocks 1 holds Routes 29, 30, 31, 32 and 36: about +1.66 KB of 3,382 B free (+346, +449, +240, +362, +260).
  - Map Blocks 2 holds New Bark, Cherrygrove and Violet: +730 B of 2,206 B free for New Bark and Cherrygrove. Violet (also in Map Blocks 2) adds another +312 B (672 against 360), for about +1,042 B in total. Recheck before implementing.
  - Map sizes go in `constants/map_constants.asm`.
  - Since branch 92 the `.ablk` files are LZ-compressed (`tools/lzcomp`), so the raw figures above overstate the cost. Union Cave, measured compressed: 1F 170→324, B1F 135→293, B2F 139→259, so +432 B in Map Blocks 2 (about 6 KB free on 2026-11-23).
- **The real work is re-pointing:**
  - every warp *into* these maps (interiors, gates, caves);
  - every `coord_event`, `bg_event` and `object_event` (use the shift tables in §6);
  - the scene scripts (New Bark's teacher stop, Cherrygrove's rival scene, the Route 32 Cooltrainer and Slowpoke Tail, the Route 36 Suicune);
  - the Fly spawn points;
  - the connection offsets in `data/maps/attributes.asm` (§7).
- **New buildings need new interiors** (houses, cabins, the Mart in Cherrygrove and Violet), or they get doorless art.
- **Text:** 18 characters per line on all map text.
- **Rendering checks:** water and brooks that run off map edges into the border; mountain corner joins; the no-Center decision (Cherrygrove, the Route 29 rest cabin, the Route 32 Center).
- **Implementation order suggestion:**
  - Do one map end to end on a new branch first, to prove the pipeline. Route 31 is small, has few scripts and only one gate.
  - Then New Bark, Route 29 and Cherrygrove together, because their connections chain.
  - Use Polished Map++ for touch-ups after copying the `.ablk` over `maps/<Map>.ablk`.

## 9. Open questions for shasocastris

1. Approve, tweak or redo each draft. Most likely to need taste calls: Violet's open south half; whether Route 32's added sea is worth it; whether Route 36's southern band should be a side map instead (rule 6).
2. Side maps: none are drafted yet (Pallet Lake-style). Candidates: Elm's field as its own map, a Dark Cave foothill off Route 31, a lakeside off Route 36.
3. The no-Center decision affects Cherrygrove, the Route 29 cabin and Route 32.
4. Seasons: cherry trees in winter; new water bodies and the winter palette.
5. Should the rest of Johto (Route 37 onward, Azalea, Goldenrod, Ecruteak, Olivine…) be expanded the same way, and in what order?
6. Fit with the other `docs/mapgen` work: the six johto_modern cities and the batch-2 outdoor maps aren't placed yet. Expanded routes might be where they attach.

## 10. Lessons and gotchas

- **Assert every row width.** Mis-counted rows were the most common error.
- **Item labels resolve by their longest suffix that is an item**, so `ClearingHiddenSitrusBerry` passes as BERRY although SITRUS BERRY doesn't exist. Use a trailing `# CONST` whenever the item name isn't certain.
- **Items must exist in this hack.** CSE and Eclipse removed items (EVERSTONE, X SPECIAL, TOWN MAP, several TMs such as TM ROCK SMASH, now an HM). Run `python3 utils/item_lint.py` (from the repo root) after placing items; name each item in the label (`Route32GreatBall`) or with a trailing `# CONST` comment. `--strict` also lists placeholder labels that name no item.
- **Never use rough.py's tree characters** (`! ? @ $ & + | < > % /`) for other blocks. `jgrid.emit` avoids them automatically.
- **Objects:**
  - After roughening, NPCs or items can land on trees. Run `amap.py`, then move them to a nearby `,` cell.
  - An NPC on an exit cell blocks that exit.
  - Signs use the bottom-right step of the sign block: block (bx,by) → step (2bx+1, 2by+1).
  - A door warp is the step under the door half of the building (for 2e, the right half: x = 2bx+1).
  - Mountain blocks must line up: `n` (6d, bottom-right) has to sit in the same column as the `J` (69) above it.
- **Reachability failures can come from NPCs** that vanilla hides with event flags (the Route 36 Ranger, Suicune). Remove objects one at a time to find the blocker.
- **Water without a bottom shore** (water directly above grass or path) is normal in the Johto tileset; vanilla does it too.
- **Shell:** chained `&&` steps can silently stop. Keep rebuilds as one script each, or the documented one-liners.
- **Gallery publishing:**
  - `docs/mapgen/gallery/index.html` is a **fragment**. Prepend line 1 of the live skeleton (saved at `/tmp/claude-1000/-home-bryan-Documents-Romhacks-crystal-eclipse/7590a4e3-899a-4d0c-95ff-1d9edb945fbc/scratchpad/pub/index.html`; it may be gone, so otherwise read the live artifact and take everything up to `<body>`) and append `</body></html>`.
  - Updated method (2026-11-23): the Artifact tool wraps the fragment itself. Read the live artifact first (`action: read`, url above), edit `gallery/index.html`, copy the new PNGs to `gallery/img/`, then publish `gallery/index.html` with `url` set and `files` mapping each new `img/*.png`. Live version after Goldenrod Harbor: `1795547972-e72d`.

## 11. Rebuild everything

```bash
cd docs/mapgen/expand
# New Bark: hand-written
python3 amap.py newbark.amap
# Route 29 / Route 30: their .amap headers were added by hand after rough.py,
# so save the header before regenerating
python3 build29.py && python3 rough.py route29_base.amap route29.amap --seed 3 --p 0.55 && python3 amap.py route29.amap
python3 buildcg.py && python3 amap.py cherrygrove.amap
python3 build30.py && python3 rough.py route30_base.amap route30.amap --seed 5 --p 0.55 && python3 amap.py route30.amap
python3 buildviolet.py && python3 rough.py violet_base.amap violet.amap --seed 2 --p 0.45 --scatter 0.03 && python3 violet_meta.py && python3 amap.py violet.amap
for n in 31:4:0.6:0.04 32:6:0.55:0.03 36:7:0.55:0.03; do IFS=: read r s p c <<<"$n"
  python3 build$r.py && python3 rough.py route${r}_base.amap route$r.amap --seed $s --p $p --scatter $c \
  && python3 meta.py route$r && python3 amap.py route$r.amap && python3 amap.py route$r.amap --time nite --suffix _nite; done
# Union Cave (caves use the fixed nite palette, so no night renders)
for f in uc1f ucb1f ucb2f; do python3 unioncave/build_$f.py && python3 amap.py $PWD/unioncave/$f.amap; done
# Route 33 / Azalea (johto_modern, no rough.py)
for f in 33:route33 azalea:azalea 34:route34; do IFS=: read b n <<<"$f"; python3 azalea/build$b.py && python3 amap.py $PWD/azalea/$n.amap \
  && python3 amap.py $PWD/azalea/$n.amap --time nite --suffix _nite; done
python3 azalea/buildilex.py && python3 amap.py $PWD/azalea/ilex.amap   # forest: fixed nite palette
python3 ilexnew/buildilexnew.py && python3 amap.py $PWD/ilexnew/ilexnew.amap
python3 ilex3/build.py && for n in ilex_s ilex_n ilex_shrine; do python3 amap.py $PWD/ilex3/$n.amap; done
python3 greenfield/build.py && for n in route34n route34s greenfield; do python3 amap.py $PWD/greenfield/$n.amap; done
python3 greenfield2/build.py && for n in route34n route34s greenfield; do python3 amap.py $PWD/greenfield2/$n.amap; done
python3 greenfield3/build.py && for n in route34n route34s greenfield; do python3 amap.py $PWD/greenfield3/$n.amap; done
python3 greenfield4/build.py && for n in route34n route34s greenfield; do python3 amap.py $PWD/greenfield4/$n.amap; done
python3 ilex3b/build.py && for n in ilex_s ilex_n ilex_shrine; do python3 amap.py $PWD/ilex3b/$n.amap; done   # --map prints regions
(cd goldenrod && ./render.sh && python3 citywalk.py)   # four maps, day + nite, stitched
(cd goldenrod2 && ./render.sh)   # pass 2; check.py runs inside render.sh
(cd harbor && ./render.sh)       # Harbor + Lantern Isle on Harbor day, checked with pass 2
```

Vanilla references: `python3 render_other.py ../../.. ref/vanilla Route37 --grid`. To dump a vanilla grid as hex, read `maps/<Map>.ablk` with the width from `constants/map_constants.asm`.

## 12. Prompt for the next session

Paste this to start:

> We're continuing the **expanded Johto** map design work. Read `docs/mapgen/expand/CONTEXT.md` first; it's the full handoff. Then skim `docs/mapgen/expand/README.md`, and `docs/mapgen/CONTEXT.md` only if you need the wider map-making background. Commit only what I ask for, and never `git add -A`.
>
> So far there are sixteen drafts: New Bark, Route 29, Cherrygrove, Route 30, Violet, Route 31, Route 32, Route 36, Union Cave 1F/B1F/B2F (in `unioncave/`), Route 33, Azalea, Route 34 and Ilex Forest (in `azalea/`), plus a from-scratch Ilex alternative (in `ilexnew/`) and a three-map maze Ilex in two iterations (`ilex3/` shrine west, `ilex3b/` shrine east), Route 34 split North/South with the new city Greenfield in four tries (`greenfield/`, `greenfield2/`, `greenfield3/` on the Kanto tileset, `greenfield4/`), and Goldenrod as four maps in two passes (`goldenrod/` quartered vanilla; `goldenrod2/` vanilla whole with three districts in a cross; each has a `NOTES.md` handoff), plus Goldenrod Harbor west of pass 2 (`harbor/`), with a hook for the Magnet Tunnel cave (east). They're text-grid `.amap` files in `docs/mapgen/expand/`, made with the same method: paste vanilla verbatim, add bands and strips, roughen with `rough.py`, then verify with `amap.py` until there are no warnings. These are design drafts only; nothing goes into the build unless I ask.
>
> Today I want to: **[pick one]**
> - (a) expand the next maps the same way: **[e.g. Goldenrod Harbor / the Magnet Tunnel / Route 35 and the National Park / Route 37 and Ecruteak]**;
> - (b) revise drafts: **[notes]**;
> - (c) draft side maps (pokefollow's Pallet Lake / Oak Corral idea) for **[areas]**;
> - (d) plan or start implementing a draft in the build, beginning with Route 31 on a new branch.
>
> For new maps: dump and render vanilla first (`render_other.py`, hex dump), keep the landmarks and their relative layout, make sure the exits meet the neighbouring expanded drafts (§7 of the context doc), write a `buildNN.py` with `jgrid.py`, and produce a header (KEPT/ADDED/SHIFT/CONNECTIONS), the `obj` lines for the full vanilla cast, night renders and a `compare/` image. Then update `expand/README.md`, `expand/CONTEXT.md`, memory, and the gallery artifact (the publishing steps are in §10). Keep source comments short, keep map text to 18 characters per line, and don't spawn subagents unless I ask.
