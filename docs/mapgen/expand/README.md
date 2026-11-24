# Expanded Johto: New Bark → Violet and its routes (2026-11-04)

Goal: maps that are recognisably the originals, but larger, with more to explore. These are design drafts only; nothing is in the build. Side-by-side images are in `compare/`.

## How pokefollow expands Kanto

`../pokefollow` is a pokecrystal fork. Its Kanto maps have new art (a FRLG-style overworld) and new layouts. Vanilla here means this repo's own Kanto maps, rendered with `render_other.py`.

| Map | Vanilla | pokefollow | Area | What changed |
|---|---|---|---|---|
| Pallet Town | 10x9 | 24x20 | 5.3x | The three landmarks keep their arrangement: Red's and Blue's houses side by side, with Oak's Lab south of them. Everything else is new: a river splits the town into neighbourhoods, two wooden bridges cross it, and fenced yards surround the houses. A gated north path leads to the lab, and the town edges are ragged forest. |
| Route 1 | 10x18 | 19x24 | 2.5x | The vanilla route is a straight ladder of ledges. pokefollow's runs through a wide forest: a winding road, a big tall-grass meadow in the middle, and a cliff-and-river band in the north crossed by a bridge. An east branch leads to a side map. |
| Pallet Lake | — | 13x13 | new | A side map off Route 1's east edge: a lake with a sandy shore. |
| Oak Corral | — | 16x12 | new | A warp-only side area: a fenced pasture, a pond and a cliff. It's the "more to explore" around the lab. |
| Viridian City | 20x18 | 23x20 | 1.3x | Only slightly larger, but much denser: about 20 buildings against 6. A canal with two bridges runs along the south edge, and there's a pond plaza. The western cliff and the Route 22 gap are kept. |
| Route 2 | 10x27 | 10x35 | 1.3x | The same width, but longer. Diglett's Cave and the gate are kept. Tree masses make two parallel lanes, and there are more ledge pockets. |
| Pewter City | 20x18 | 20x18 | 1.0x | The same size, redrawn. It keeps the cliff walls on both sides, the museum at the top and the Gym. Fenced gardens and flower beds are added. |

The rules this suggests:
1. **Keep the landmarks and their relative positions**, along with the connection directions. Recognition comes from "the lab is at the top, the two houses are side by side, the water is on that side", not from the exact blocks.
2. **Scale depends on the map type.** Tiny starting towns grow about 2.4x per side (around 5x the area). Routes double their width and grow a little in length. Cities that were already big get denser rather than larger.
3. **Water and bridges are the main tool.** A river splits a town into neighbourhoods, and bridges become landmarks in their own right.
4. **Every plot gets its own edge**: fences, hedges, flower beds. That makes even an empty area read as town rather than lawn.
5. **Ragged, organic edges** instead of straight walls of trees or rocks.
6. **Side areas live on separate small maps** (Pallet Lake, Oak Corral), not on the town map itself.

## The drafts

| Map | Vanilla | Expanded | Buffer | File |
|---|---|---|---|---|
| New Bark Town | 10x9 | 24x20 (5.3x) | 780 | `newbark.amap` |
| Route 29 | 30x9 | 44x14 (2.3x) | 1000 | `route29.amap` (made from `route29_base.amap` with `rough.py --seed 3 --p 0.55`) |
| Cherrygrove City | 20x11 | 28x20 (2.5x) | 884 | `cherrygrove.amap` |
| Route 30 | 13x27 (this repo) | 20x40 (2.3x) | 1196 | `route30.amap` (from `route30_base.amap`, `rough.py --seed 5 --p 0.55`) |
| Violet City | 20x18 | 28x24 (1.9x) | 1020 | `violet.amap` (from `buildviolet.py` → `violet_base.amap`, `rough.py --seed 2 --p 0.45`, then `violet_meta.py` adds `violet_header.txt` and `violet_objs.txt`) |
| Route 31 | 20x9 | 30x14 (2.3x) | 720 | `route31.amap` (`build31.py`, `rough.py --seed 4 --p 0.6 --scatter 0.04`, `meta.py route31`) |
| Route 32 | 10x45 | 14x58 (1.8x) | 1280 | `route32.amap` (`build32.py`, `rough.py --seed 6 --p 0.55 --scatter 0.03`, `meta.py route32`) |
| Route 36 | 24x9 | 34x14 (2.2x) | 800 | `route36.amap` (`build36.py`, `rough.py --seed 7 --p 0.55 --scatter 0.03`, `meta.py route36`) |
| Union Cave 1F | 10x20 | 18x24 (2.2x) | 720 | `unioncave/uc1f.amap` (`unioncave/build_uc1f.py`) |
| Union Cave B1F | 10x18 | 18x24 (2.4x) | 720 | `unioncave/ucb1f.amap` (`unioncave/build_ucb1f.py`) |
| Union Cave B2F | 10x18 | 18x24 (2.4x) | 720 | `unioncave/ucb2f.amap` (`unioncave/build_ucb2f.py`) |
| Route 33 | 10x9 | 20x15 (3.3x) | 546 | `azalea/route33.amap` (`azalea/build33.py`) |
| Azalea Town | 20x9 | 32x18 (3.2x) | 912 | `azalea/azalea.amap` (`azalea/buildazalea.py`) |
| Route 34 | 10x27 | 16x31 (1.8x) | 814 | `azalea/route34.amap` (`azalea/build34.py`) |
| Ilex Forest | 15x27 | 22x30 (1.6x) | 1008 | `azalea/ilex.amap` (`azalea/buildilex.py`, tileset forest) |
| Ilex Forest, new layout | 15x27 | 22x30 (1.6x) | 1008 | `ilexnew/ilexnew.amap` (`ilexnew/buildilexnew.py` + `ilexnew_grid.txt`) |
| Ilex Forest, 3 maps | 15x27 | 29x29 ×2 + 17x17 (7.5x) | 1225/1225/529 | `ilex3/ilex_s/n/shrine.amap` (`ilex3/build.py` + `*.spec`) |
| Ilex Forest, 3 maps, iteration 2 | 15x27 | 29x29 ×2 + 21x21 (8.0x) | 1225/1225/729 | `ilex3b/ilex_s/n/shrine.amap` (`ilex3b/build.py` + `*.spec`) |
| Route 34 North / South | 10x27 | 16x15 + 16x22 | 462/616 | `greenfield/route34{n,s}.amap` (`greenfield/build.py`) |
| Greenfield (new city) | - | 32x22 | 1064 | `greenfield/greenfield.amap` (`greenfield/build.py`) |
| Route 34 N/S, iteration 2 | 10x27 | 20x18 + 20x20 | 624/676 | `greenfield2/route34{n,s}.amap` (`greenfield2/build.py`) |
| Greenfield, iteration 2 | - | 34x24 | 1200 | `greenfield2/greenfield.amap` (`greenfield2/build.py`) |
| Route 34 N/S + Greenfield, Kanto | 10x27 | 20x18 + 20x20, 34x24 | 624/676/1200 | `greenfield3/*.amap` (`greenfield3/build.py`, tileset kanto) |
| Route 34 N/S + Greenfield, iteration 3 | 10x27 | 20x18 + 20x20, 36x24 | 624/676/1260 | `greenfield4/*.amap` (`greenfield4/build.py`) |
| Goldenrod City, 4 maps | 21x18 | 4 × 28x24 (6.4x) | 1020 each | `goldenrod/gr_{nw,ne,sw,se}.amap` (`goldenrod/build.py`, `render.sh`; notes in `goldenrod/NOTES.md`) |
| Goldenrod, pass 2 (the Cross) | 21x18 | vanilla + 28x22, 26x24, 34x18 (5.9x) | 952/960/648/960 | `goldenrod2/g2_{n,w,c,e}.amap` (`goldenrod2/build.py`, `render.sh`; notes in `goldenrod2/NOTES.md`) |
| Goldenrod Harbor | - | 32x26 | 1216 | `harbor/harbor.amap` (`harbor/build.py`, `render.sh`; notes in `harbor/NOTES.md`) |

Each `.amap` header lists what was kept, what was added, the connections and any TODOs. The `obj` lines place the vanilla NPC cast plus new items. All drafts pass the walkability check: every exit and door can be reached on foot.

- **New Bark:**
  - Kept: the lab in the north-west with the player's house next to it, the two houses to the south, water to the east, and the west road where the teacher stops you.
  - Added:
    - Bark Brook, a stream that splits the town into those four parts, with two footbridges.
    - Hedged yards and two new houses.
    - A hilltop meadow behind a ledge.
    - A jetty into the sea for the fisher and the Surf route to Route 27.
    - Elm's research field: a hedged tall-grass plot, New Bark's answer to Oak's Corral.
- **Route 29:**
  - Kept: the west-to-east road, the Route 46 gate in the middle, tall grass right at the New Bark end and on the road, ledges, the same NPCs and the Potion.
  - Added:
    - An upper level reached only from the gate path, with a fruit grove and a woodland pond where the Fisher stands.
    - A rest cabin as the stop in place of a Pokémon Center.
    - Stands of woods that break the route into rooms.
    - Meadows of tall grass below a second ledge.
- **Cherrygrove:**
  - Kept: vanilla's west shoreline, copied block for block into the top-left corner, plus Route 30 to the north, Route 29 to the east, the Center, the Café and Guide Gent.
  - Added:
    - A north avenue.
    - A Mart and a second street of houses.
    - A fishing pier for the Mystic Water fisher.
    - The cherry grove itself, with a winding path to a flower clearing and fruit trees.

- **Route 30:**
  - Kept: the single-lane west road from Cherrygrove to Route 31, with path ledges you hop heading south and walk round heading north; Joey near the Cherrygrove end; the Berry House beside its pond; the signed Mr. Pokémon branch to the north-east; the wild tall-grass lane on the east side; and Kimono Girl Hana.
  - Added:
    - Mr. Pokémon's hilltop: a plateau behind a ledge with his own pond and a winding drive.
    - A fenced berry garden.
    - Hana's tree-ringed flower glade.
    - Three ledged meadows.
    - A south-east pond hiding the Lure Ball.
- **Violet City:**
  - Kept: vanilla's north half (rows 0–8, cols 4–18), pasted block for block. That's Sprout Tower between its moats, the Gym, Earl's Academy, the cemetery house and the Rare Candy nook, which still needs Surf. Also kept: the nickname house at the same coordinates, the rock outcrop, the Center and the Route 31 gate on the east edge.
  - Added:
    - A full-width main street, a north–south avenue from the tower to Route 32, and a second street.
    - Seven old-style houses.
    - A Mart.
    - A garden pond.
    - Earl's practice field: fenced tall grass with Academy students.
  - The south half is more open than vanilla's wooded one, and could take more buildings or trees.

- **Route 31:**
  - Kept: the Violet gate on the west edge, the L-shaped pond above the road, Dark Cave's mouth in the north-east rock face, the ledged tall grass south of the gate, the opening south to Route 30, and the full cast.
  - Added: a T-junction where the Route 30 lane turns south, two ledge-terraced meadows, a fenced orchard with two fruit trees, Erick's wooded grass pocket and a hidden glade.
- **Route 32:**
  - Kept: all 45 vanilla rows, block for block, in cols 0–9. Every NPC, item, sign and scene keeps its spot, shifted down by the inserted bands (vanilla rows 12–19 +5, 20–34 +9, 35–44 +13).
  - Added: four columns east (a grass shelf past the Cooltrainer, who still blocks, and open sea with rock islets), plus three inserted bands: a meadow with a woodland pond and ledge, a fisherman's cabin before the pier, and a jetty north of the Center with a Fishing Guru.
  - It's 1.8x rather than 2x because the buffer limit (1,300) caps a 58-row map at 14 columns.
- **Route 36:**
  - Kept: all of vanilla, block for block, split at its forest divide. That's the National Park gate, Suicune's spot, the path to Route 37, the meadow, the road to Violet and the Ruins of Alph gate in its rock ledge.
  - Added: an 8-column woodland between the halves (pond, a straight road, a ledge over a tall-grass dell), a southern band with a second meadow and pond, and two more rows north for the Route 37 path.
  - The Ranger still plugs the west-half choke, as in vanilla; amap only reports the north exit as gated because of him.
- **Union Cave (all three floors):**
  - Kept: every vanilla room, item and trainer, block for block in cols 0–9, and vanilla's gates. 1F is the on-foot walk-through; B1F and B2F stay behind Surf and Strength.
  - 1F added: the Hikers' Rest beside the Route 32 entrance (a healer Hiker), a Gallery hall in vanilla's solid middle with a ledge drop from the Rest, and the Echo Pool (an old Fisher's Lapras hint, an islet item for Surf).
  - B1F added: a Boulder Hall off the Ruins-side room, a second Strength boulder to a Dig Site band (Ruins researchers, THICK CLUB), and an underground river that Surfs to the B2F ladder strip.
  - B2F added: a Pillar Lake east with two beaches, a cave waterfall up to a WATER STONE alcove, and the Lapras lake opened south into a wide sea. No B2F event moves.
  - Shifts: 1F rows 9–19 +8 steps (Route 33 mat → (17,43), south ladder → (3,45)); B1F rows 14–17 +8 steps (1F ladder → (3,41), B2F ladder → (17,39)). Details in each `.amap` header.
- **Route 33 and Azalea Town** (TILESET_JOHTO_MODERN, so they use `azalea/mgrid.py` and no `rough.py`):
  - Route 33 kept: all of vanilla at cols 8–17 (Union Cave's mouth, the ledged sign room, Anthony, the Lass and her fruit tree). Added: a west woodland with a rain pond and Fisherman; a southern band with a rest hut, a ledged tall-grass meadow, a Picnicker, a Camper and a DAMP ROCK. Vanilla shifts x +16 steps.
  - Azalea kept: all of vanilla, split east of the Lumber Yard. Added: Kurt's Apricorn Grove north of his pocket (four more apricorn trees), the Slowpoke Pond between the halves, the main road straightened through to Route 33, a south lane with two houses, a pond meadow and headbutt woodlots with a Charcoal apprentice. Vanilla shifts y +8 steps, x +12 for vanilla x ≥ 24.
  - Azalea is at the 17-object cap; the Gym and Well doors read as gated only because vanilla's flagged Rockets stand in them.
- **Route 34 and Ilex Forest:**
  - Route 34 kept all of vanilla; a 6-col strip east of the Day Care stretches its private yard and pond and turns the yard below into a wide pasture with a breeder's cottage; a meadow band under Goldenrod's fence has a Fisherman and, through a gap, a berry clearing. The Azalea gate half stays on the E edge, so the Azalea offset stays 18. Vanilla shifts y +8 (y ≥ 8), x +12 (x ≥ 18).
  - Ilex Forest (TILESET_FOREST) kept vanilla rows 0–21 in place. The Azalea gate moved from the SW to the SE corner so it faces Azalea (warps → (37,56)/(37,57)); nothing else moves. Added: an east Glade pond off the north half, east lanes off the Farfetch'd half, and the Woodcutters' Hollow where vanilla's bottom five rows were solid trees. The N→S Cut gate is unchanged (checked with every NPC removed). New floor gets small-tree edges from `fringe()`, which keeps a block only if no cell changes which gate reaches it.

- **Ilex Forest, new layout** (`ilexnew/`): an alternative drawn from scratch instead of expanding vanilla. Same gates (Route 34 NW, Azalea SE), one Cut tree between a north half (road, ponds, West Hollow, Headbutt Glade) and a south half (Shrine Glade, Charcoal Camp, a lattice Farfetch'd Thicket). Every event is new, and the Farfetch'd script needs new spots.
- **Ilex Forest, three maps** (`ilex3/`): a Rock Tunnel-style maze of tree-walled rooms, generated from `.spec` room grids. ILEX_FOREST (Azalea side) holds the Farfetch'd rescue and the Charcoal Camp, with one Cut tree to the north exit. ILEX_SHRINE sits off its west lake and is reached by Cut then Surf. ILEX_FOREST_NORTH (Route 34 side) holds the trainers, three vanilla and four new.
- **Ilex Forest, three maps, iteration 2** (`ilex3b/`): all three mazes redrawn, and the shrine (now 21x21) moved to the east of the Azalea-side map, reached by Cut then Surf across an east-wall lake.
- **Route 34 North / South + Greenfield** (`greenfield/`): Route 34 split below the Day Care yard. Route 34 South gains a road east to **Greenfield**, a new valley city of flower terraces, windmills (placeholder art), a play park and the Hale mansion. Its east connection replaces the cosmetic one to Azalea.
- **Route 34 + Greenfield, iteration 2** (`greenfield2/`): all three redrawn. Route 34 links only Goldenrod, the Ilex gate and Greenfield, never Azalea. Built around the vanilla Day Care and Ilex gate chunks; Greenfield becomes an east–west valley with the mansion gated off the main street and the play park to the south.
- **Route 34 + Greenfield on the Kanto tileset** (`greenfield3/`): iteration 2's plan in Kanto blocks. Kanto and Johto maps can't share an edge, so Route 34 North reaches Goldenrod through a new gatehouse instead of a connection; the Day Care is redrawn with two front doors.
- **Route 34 + Greenfield, iteration 3** (`greenfield4/`): back on johto_modern, all redrawn. Greenfield is laid out round a grand avenue climbing two terraces to the Hale mansion; Route 34 South forks to it halfway down.
- **Goldenrod City as four maps** (`goldenrod/`): one 56x48 design cut into four 28x24 maps, each holding one unchanged vanilla quarter. NW: Tower Hill, Sunflower Boulevard, the bay and Lighthouse Pier. NE: Uptown gardens, Magnet Ridge and the rail yard with the **Magnet Tunnel** mouth. SW: the Old Canal and the Wharf, with Harbor Road west to the future **Goldenrod Harbor**. SE: the Bazaar, the South Canal and the Power Plant. Gold Pond sits on the four-map corner so the undrawn diagonal map reads as water. Full notes in `goldenrod/NOTES.md`.
- **Goldenrod, pass 2: the Cross** (`goldenrod2/`): vanilla kept whole as Downtown, so nothing in it moves, with three districts round it. North: Park Avenue and Goldenrod Park (a tall-grass City Meadow, an open-air stage) and Museum Row. West: a causeway to Lantern Isle (Aquarium, Lantern Market, piers) and a raised drawbridge to the future Harbor. East: Masons' Row and the Old Quarry, with the Magnet Tunnel mouth in the quarry wall. Full notes in `goldenrod2/NOTES.md`.
- **Goldenrod Harbor** (`harbor/`): west of pass 2's Lantern Isle, reached when the drawbridge comes down. A quay of the Seafarers' Inn, Harbormaster, Customs House, Ferry Terminal and Cargo Yard; the Ferry Pier and an empty Drydock; a breakwater round the Basin to the Harbor Light. Full notes in `harbor/NOTES.md`.

## Tools added here
- `render_other.py REPO OUTDIR Map... [--grid]` renders named maps from another pret hack, with that hack's own tiles. It's used for `ref/` (pokefollow) and `ref/vanilla/`.
- `rough.py IN OUT [--seed N --p P --scatter S]` makes forest edges ragged. Grass touching a forest block gets a small-tree block on that side, and open grass gets the odd single tree. Add `keep X Y` lines to protect a cell. Rerun `amap.py` afterwards to check walkability.
- `amap.py` is a copy of `handmade/amap.py`.
- `jgrid.py` is shared by `build31/32/36.py`. It mixes hand-written rows with vanilla `.ablk` rows and assigns key characters that avoid `rough.py`'s tree keys.
- `meta.py NAME` wraps `NAME.amap` with `NAME_header.txt` and appends `NAME_objs.txt`; run it after `rough.py`.
- `azalea/mgrid.py` is the johto_modern counterpart of `jgrid.py`: its own `CH` legend (`T , . " * o`, tree fringes `Y`=2f `y`=3b `Z`=3f, pond `( ^ ) [ ~ ]`, ledge `=`, mountain `A N M m L R b n`, house `1 2`), and an `emit()` that writes the full key plus `tileset johto_modern`. Edges are roughened by hand with `Y`/`Z`.
- `goldenrod2/check.py` walks a set of maps placed in world coordinates (seams cross only where connected) and simulates each map's 3-block padding against its real neighbours, so it catches the edge strips and corners connections don't draw. `run()` is importable; `harbor/check.py` reuses it.
- `goldenrod/citywalk.py` joins the four Goldenrod maps into one grid and reports any exit or object that can't be reached on foot from the Route 35 gate (`--map` draws the result). `amap.py` alone only sees one map.
- `unioncave/cgrid.py` is the cave counterpart of `jgrid.py`. Design rows use terrain chars (`H` rock, `L` floor, `W` water, `?` vanilla, plus `o O M D U S C v b F` features). `Map.paste` copies vanilla blocks with their surroundings; `build()` keeps a vanilla block unless a neighbour's terrain changed, then re-autotiles rock and water with `caves/cavelib.py`. `thin()` flags rock one block thick. `emit()` writes a `tileset cave` `.amap`.

## Open points
- **Route 30 / Violet:** Route 30's south exit is now col 3 and Cherrygrove's north avenue is cols 13–14, so the offset changes. Route 31 (not expanded) sits between Route 30's north exit (col 3) and Violet's east gate. Violet's gate warps move to (55,24/25), its Route 32 exit to cols 13–14 and its Route 36 exit stays on row 4.
- **Connection offsets:**
  - Route 29's east exit is at rows 8–9 and New Bark's west exit at rows 8–9, so that pair lines up.
  - Route 29's west exit (row 6) and Cherrygrove's east exit (rows 4–5) need a connection offset.
  - Route 27, Route 30 and Route 46 need their edges checked.
- **Warps into the expanded maps:** every interior warp back into these maps needs its coordinates updated, and so do the scene coord events (the teacher stop and the Cherrygrove rival scene) and the Fly spawn points.
- **Routes 31/32/36 connections:**
  - Route 31's south opening is col 18, against Route 30's north exit at col 3, so the offset is −15.
  - Route 32's north opening is cols 5–7, against Violet's south exit at cols 13–14.
  - Route 36's road is on row 6, against Violet's west exit on row 4, so the offset is −2. Route 37 needs rechecking.
  - Route 32's Center warp moves to (11,99) and the Slowpoke Tail coord event to (7,97). Route 36's coord events and warps shift +4 steps in y.
- **Bank space:** block data grows by 1,076 B (580 to 1,656), and it fits where the maps already live. Route 29 is in "Map Blocks 1" (+346 B of 3,382 free). New Bark and Cherrygrove are in "Map Blocks 2" (+730 B of 2,206 free). Routes 30, 31, 32 and 36 are also in "Map Blocks 1": +449, +240, +362 and +260 B. With Route 29 that comes to about 1.66 KB of the 3,382 B free, so it still fits.
- **Edges:** the brook and the sea run off the map edges into the border block, so check how that looks in game.
- **Cherrygrove's Pokémon Center art** waits on the no-Center decision.
