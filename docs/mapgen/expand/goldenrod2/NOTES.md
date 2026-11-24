# Expanded Goldenrod, pass 2: the Cross (draft, 2026-11-24)

An alternative to the first pass in `../goldenrod/`, which cut vanilla into quarters on a 2x2 grid with a pond on the shared corner. Here **vanilla Goldenrod stays whole and in place as Downtown**. Three new districts are drawn around it in a cross, so no four maps ever share a corner. Tileset: johto_modern. Every map uses border `35`, and the city reads as a coastal peninsula.

```
                     Route 35 (offset 12)
                   +------------------+
                   | NORTH  28x22     |
                   | Park Avenue &    |
                   | Goldenrod Park   |
   (Harbor) +------+---+----------+---+---------------------+
   <- draw- | WEST 26x24   | DOWNTOWN |  EAST 34x18          |
     bridge | Causeway &   | vanilla  |  Masons' Row & the   |
            | Lantern Isle | 21x18    |  Old Quarry -> MAGNET TUNNEL
            |              +----------+---------------------+
            |              |  Route 34 (offset 5, as vanilla)
            +--------------+
```

Build: `./render.sh` runs `build.py`, `amap.py` day and night on each map, then `check.py --stitch`, which writes `goldenrod2.png` and `goldenrod2_nite.png`. `../compare/goldenrod2.png` is the same render with the map seams drawn in red.

`check.py` does two things:
- **City-wide walk.** It walks from the Route 35 gate across all four maps, crossing seams only where a connection exists. The only unreachable things are intended: the Harbor landing (Surf only, because the drawbridge is up) and the Magnet Tunnel (the Foreman stands in it).
- **Padding check.** It simulates what each map draws in its 3-block border (connection strips per the `connection` macro, else the border block). It then compares that with the real neighbouring map, and lists mismatches that a reachable cell could see. Only one is left: from the north map's bay, the end post of Lantern Isle's seawall shows as plain sea.

## The districts

- **Downtown (vanilla).** Unchanged apart from three edits:
  - The Route 35 gate block becomes avenue, because the gate moves to the north map.
  - Main Street opens west onto the Causeway (col 0 rows 7–10, col 1 rows 8–9).
  - The NE ridge lobe ends one row higher and one column narrower. Rail Lane (row 4) runs east beside the Magnet line, and the corner above it now looks like vanilla's water.

  No warp, object or sign moves.
- **North, Park Avenue & Goldenrod Park.**
  - **Park Avenue** is a 4-wide brick boulevard lined with flowering trees. It runs from the Route 35 gate at the top (door (33,1)) down to Downtown's avenue.
  - West of it is **Goldenrod Park**:
    - The **City Meadow** has tall grass, so there are wild Pokémon inside the city, plus a ledge row and headbutt groves.
    - The **Goldenrod Bowl** is an open-air stage with flower-bed seating.
    - A boathouse stands on the bay.
  - East of it is **Museum Row**: Goldenrod Museum, two Park Row apartment blocks, the Library, the Conservatory, a flower garden and houses. Downtown's NE ridge runs on up the east edge.
- **West, the Causeway & Lantern Isle.**
  - Main Street carries on as a railed **Causeway** across Goldenrod Bay to **Lantern Isle**.
  - On the isle: the **Goldenrod Aquarium**, the **Lantern Market** (two rows of stalls; a night market), Fishermen's Row and three piers.
  - Lantern Street ends at the **drawbridge** over the buoyed **Shipping Channel**. The bridge is raised, leaving a water gap, and the Bridge Keeper stands on the stub. The landing beyond it, on the map's west edge, is where **Goldenrod Harbor** joins.
- **East, Masons' Row & the Old Quarry.**
  - Rail Lane runs past **Masons' Row**: stonemasons' sheds, the Masons' Guild, the Hikers' Lodge, a cottage and the Quarry Office.
  - The Magnet line runs on east into the **East Massif** (the portal is at col 30), with a level crossing at col 8.
  - South of the line is the **Old Quarry**, a U-shaped cut in its own block of rock. It opens south onto the Seawall Road, and a walkway and two side lanes loop round it.
  - The quarry floor has rubble, the Stonecutter's hut, two Hikers, Strength boulders and a Rock Smash rock.
  - The **Magnet Tunnel** mouth is in the quarry's back wall at (16,11), warp (33,23).

## Hooks for the update

**Goldenrod Harbor.**
- The drawbridge is the gate. On Harbor day a `changeblock` lowers it (two bridge blocks over cols 1–2, rows 8–9), and W's west connection is added at the same time. Until then W has no west connection, so Surfing to the landing leads nowhere.
- The Harbor map's east edge should carry the landing road on its rows 8–9, with sea elsewhere.
- Story ideas: the Aquarium's director is waiting on a ferry for new exhibits; the Lantern Market sells Harbor imports; the Bridge Keeper is a recurring NPC who gets the opening ceremony.

**Magnet Tunnel.**
- The quarry's blasting broke into the old service galleries that run beside the Magnet Train tunnel. That's why the mouth is in the quarry wall rather than at the track.
- The Foreman seals it ("we hit a hollow; nobody goes in").
- The theme carries over from pass 1: Magnemite drawn to the rails, Steelix in the rock, trains as a timed hazard.
- The Masons' Guild and the Hikers' Lodge are natural quest givers. Strength and Rock Smash already appear on the quarry floor.

## Implementation notes

- **Map constants.** GOLDENROD_CITY stays vanilla (21x18). Three new maps share the Goldenrod landmark.
- **Connections.**

  | Map | North | South | West | East |
  |---|---|---|---|---|
  | Downtown | GOLDENROD_NORTH, −7 | Route 34, 5 | GOLDENROD_WEST, 0 | GOLDENROD_EAST, 0 |
  | Route 35 | | GOLDENROD_NORTH, −12 | | |

  Each connection is mirrored on the neighbour.
- **Compressed blocks.** North 295, West 170, East 218, and Downtown 318 (vanilla 319). That's +683 B in all; pass 1 was +984 B.
- **Re-pointing.**
  - Only the Route 35 gate moves: its warp is now in the north map at (33,1), and Route35GoldenrodGate's exit warp follows it.
  - Everything else in Downtown is untouched. That's the big saving over pass 1, which re-pointed every vanilla warp.
- **New interiors.**
  - North: Museum, 2 apartment blocks, Library, Conservatory, Boathouse, 2 houses.
  - West: Aquarium, Bridge Keeper's house, 3 fishermen's houses, the net loft.
  - East: Masons' Guild, Hikers' Lodge, cottage, Quarry Office, Stonecutter's hut.
  - Some of these could stay doorless.
- **Encounters.** The City Meadow needs a small wild table (night-time Bug and Normal types). That's new for a city map, and the map environment (TOWN) may need checking for grass encounters.
- **Art gaps.**
  - No drawbridge or bridge-deck block. The gap is plain water, and the lowered bridge needs either rail-fenced brick (as the Causeway uses) or new art.
  - No track-portal block: the line ends on a cliff face, as in pass 1.
  - No stage or seating art for the Bowl.

## Gotchas found

- Block `1c` is the Gym front (it says GYM). Don't use it as a shop front.
- Downtown alone needs more legend characters than `mgrid`'s pool has, so `build.py` keys every vanilla block itself (one is the non-ASCII `Ä`).
- The padding check found three places the first layout broke: the north map's headland rocks seen from the west map's bay, the ridge lobe seen across the north/east corner, and the east map's masons' yard seeing the north map's ridge. All three are fixed by putting open sea or trees where the strips can't reach.
