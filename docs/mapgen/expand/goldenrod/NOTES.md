# Expanded Goldenrod: four maps (draft, 2026-11-24)

Goldenrod City is split into four 28x24 maps, cut from one 56x48 canvas, so every seam lines up by construction. That's 6.4x vanilla's area (21x18). Buffer per map: 1020/1300. Tileset: johto_modern.

```
                 Route 35 (gate on NW's top edge, cols 20-21)
        +----------------------+----------------------+
        | NW  Tower Hill &     | NE  Uptown &         |
 Bay ~~ |     the Bayfront     |     the Magnet Yard  |-> MAGNET TUNNEL (cave mouth, NE 15,7)
        +-------------- Gold Pond (on the corner) ----+
 HARBOR | SW  Old Town &       | SE  Market District  |
  <---- |     the Wharf        |     & the Works      |
        +----------------------+----------------------+
                 Route 34 North (cols 16-21 of SW: sea, shore, road)
```

Build: `./render.sh` (runs `build.py`, `amap.py` day+nite for each quarter, stitches `goldenrod.png` / `goldenrod_nite.png`). City-wide reachability: `python3 citywalk.py` (`--map` draws it). Comparison: `../compare/goldenrod.png`.

## What's kept

All of vanilla, cut into four quarters along its own seams: the avenue (vanilla cols 9-10) stays with the west half, and the main street (vanilla row 8) stays with the north half. Each quarter is pasted unchanged into its own map, and new districts are drawn around it:

| Vanilla quarter | Lands at | Holds |
|---|---|---|
| rows 0-8, cols 0-10 | NW (11,11) | Radio Tower, Magnet Train Station, Name Rater, Underground N |
| rows 0-8, cols 11-20 | NE (0,11) | Gym, Flower Shop, Underground E, Glitter & Grace |
| rows 9-17, cols 0-10 | SW (11,4) | Bill's family, Pokécom Center, Game Corner, Underground S, move tutor |
| rows 9-17, cols 11-20 | SE (0,4) | Dept Store, Happiness Rater, Bike Shop, Underground SE, city sign |

Vanilla edits: the Route 35 gate moves to NW's top edge (old block becomes avenue). Vanilla's west shoreline becomes the Old Canal's east bank, and its two coves are filled in. The east mountain becomes Magnet Ridge, three blocks wide, and its north lobe ends one row higher so a street fits through Magnet Gap.

## The four districts

- **NW, Tower Hill & the Bayfront.** Sunflower Boulevard, a 4-wide brick avenue lined with flowering trees, runs from the Route 35 gate all the way down to Route 34. To the west is Goldenrod Bay, with a brick promenade and the Lighthouse Pier, where there's a fisherman and a hidden PEARL. Also here: Radio Heights (four houses and flower beds), Goldenrod Post, Gate Park, the Goldenrod Times office and Station Square with its kiosks.
- **NE, Uptown & the Magnet Yard.** The Uptown Flower Gardens sit behind the Gym. Beyond Magnet Ridge is the **Magnet Yard**. The main line runs on east to the cliff (the train portal), and a siding runs to a second portal. There are level crossings, the Depot, a loading shed and rail cottages. The **Magnet Tunnel** mouth is in the north massif, signed, with an Engineer standing in it.
- **SW, Old Town & the Wharf.** The **Old Canal** runs from the bay down to the Basin. **Harbor Road** crosses it on a railed bridge and runs west through **the Wharf** (warehouse, sealed loading bay, Harbormaster's office, fish-market stalls, Sailors' Hostel, net house) to the west edge and **Goldenrod Harbor**. A Customs Officer stands there. **The Basin** opens south into Route 34's sea and has a fishing jetty. Also here: Hotel Goldenrod on the Midway, the Fishing Club, and Southside.
- **SE, Market District & the Works.** **Goldenrod Bazaar** is a brick market street lined with stalls, with Bazaar Hall in the middle. Canal Walk and the **South Canal** run along the bottom edge. East of the ridge are the **Magnet Works**: the Power Plant that feeds the line, a fenced substation with a Magnemite, depot sheds, a dorm and a house, and East End Park.

**Gold Pond** sits exactly on the four-map corner. Connections never draw the diagonal map, so a player near a corner sees the border block there. With a 6x6 water core on the corner and border block `35`, that diagonal square shows as pond water. The unconnected edges also use water or mountain where they can: the bay, the South Canal, the Basin and the east massif.

## Hooks for the update

**Goldenrod Harbor (west of SW, connection on Harbor Road rows 5-6)**
- Goldenrod has always faced the sea without a port. The Wharf makes it a working dock town that's been waiting for one. The Harbormaster's office, the sealed loading bay and the Customs Officer are all set up for a story.
- Possible beats:
  - The new harbor opens with a ceremony: a ferry line to Olivine and the Orange Islands (M3), or a cargo port.
  - Something smuggled through the sealed loading bay, which could tie into the S.S. AQUA Rocket arc.
  - Fishing-fleet sidequests run out of the Fishing Club and the Basin jetty.
- Map shape: the Harbor's east edge should carry the brick road on its rows 5-6 (or matching rows at an offset) and sea elsewhere, so the SW seam reads as a quay.

**Magnet Tunnel (cave mouth NE (15,7), warp (31,15))**
- The Magnet Train has always vanished east toward Saffron. The tunnel it runs through is now a place: maintenance galleries beside the line, under Magnet Ridge.
- The Power Plant and its substation sit next door, so magnetism is the theme: Magnemite drawn to the rails, Steelix in the rock, Electric and Steel types throughout.
- Possible beats:
  - The Engineer seals the tunnel ("magnetic storms; the line's shut") until the update.
  - Inside are live-rail and switch puzzles, and Magnet Train timetables as a hazard.
  - A second exit could come out east of the ridge, toward Route 35/36 or a new area.
- The siding's second portal could be a later tunnel entrance.

## Implementation notes

- **New maps.** The four maps (GOLDENROD_CITY plus three new) share one landmark, and the town map shows one point. Each needs its own map constant, header, scripts and `.ablk`. Connections run edge to edge at offset 0. Route 35's south connection points at NW, cols 20-21. Route 34 North's north connection points at SW (its cols 0-5 = SW cols 16-21).
- **Compressed blocks.** NW 326, NE 354, SW 319, SE 304: 1,303 B against vanilla's 319, so about +1 KB.
- **Warps re-pointed (step coordinates).**

  | Map | Warps |
  |---|---|
  | NW | Station (31,35), Radio Tower (27,37), Underground N (31,27), Name Rater (37,29), Route 35 gate (41,1) |
  | NE | Gym (2,29), Flower Shop (7,27), Underground E (11,31), Glitter & Grace (4,37) |
  | SW | Bill's family (27,15), Game Corner (36,11), Underground S (33,19), Pokécom (37,17) |
  | SE | Dept Store (2,17), Happiness Rater (9,11), Bike Shop (7,19), Underground SE (13,17) |

  Every interior's exit warp has to point at the right quarter map.
- **Vanilla cast.** Shift by quarter: NW +22,+22; NE −22,+22; SW +22,−10; SE −22,−10. The objects are all listed in `*_objs.txt`.
- **New buildings need interiors.** NW: 4 Heights houses, Post, Times. NE: 2 Uptown houses, Depot, 2 cottages. SW: warehouse, Harbormaster, Hostel, net house, Hotel, Fishing Club, 3 houses. SE: Power Plant, depot shed, dorm, house, Bazaar Hall. That's a lot, so some can stay doorless (the `0f` wall instead of a door).
- **Scripts that move.** Radio Tower takeover guards, the Rocket-event NPCs and the Fly spawn point (put it at Station Square, NW).
- **Art gaps.** No tunnel-portal block (the tracks end on a cliff face). The cave mouth (`73`) is small. No crates or cranes for the Wharf. No bench or lamp.

## Gotchas found

- johto_modern mountains are a walkable plateau (`71` FLOOR) ringed by wall faces. Anything that opens a ring lets the player onto it. The `73` cave mouth's CAVE tile counts as a door, not a path.
- `66` (flowering street tree) is walkable on its right half; `44`/`46` rails are half-walkable too. Pier tips built with `44` have a wall on the left half.
