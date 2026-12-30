# Under-leveled evolved wild Pokémon in vanilla pokecrystal

**275 of 2365 wild encounter slots (11.6%) hold an evolved Pokémon below the level at which it could have evolved.** They cover 37 species and 129 distinct location/species pairs.

22 of the 275 are Jynx and Electabuzz, which count only because Gen 2 gave them baby pre-evolutions (Smoochum, Elekid) that evolve at 30. Leaving those out gives **253**.

Source: `pokecrystal` at `cd787f948`. This describes vanilla data, **not** Crystal Eclipse, whose wild and evolution tables differ and were not checked.

## Totals

| Source | Slots checked | Wrong | Of which Jynx/Electabuzz | Location/species pairs |
|---|---:|---:|---:|---:|
| Johto grass/cave | 1281 | 100 | 16 | 34 |
| Johto surfing | 114 | 29 | 0 | 29 |
| Kanto grass/cave | 630 | 130 | 6 | 50 |
| Kanto surfing | 72 | 14 | 0 | 14 |
| Swarms (Johto grass) | 42 | 0 | 0 | 0 |
| Fishing (shared tables) | 152 | 1 | 0 | 1 |
| Headbutt (shared tables) | 72 | 1 | 0 | 1 |
| Rock Smash (shared table) | 2 | 0 | 0 | 0 |
| **Total** | **2365** | **275** | **22** | **129** |

For grass and surfing together, Johto has 129 of 1395 wrong (9.2%) and Kanto 144 of 702 (20.5%).

## What was counted

- **Wrong** means the slot's level is below the species' minimum: the highest `EVOLVE_LEVEL` or `EVOLVE_STAT` level anywhere in its chain in `data/pokemon/evos_attacks.asm`. A level equal to the minimum is fine.
- **Slot** means one species/level entry. Grass has 7 slots for each of morning, day and night, so a Pokémon present all day counts at least three times. The pairs column removes that repetition.
- **Surfing** adds 0 to 4 levels to the listed level (`ChooseWildEncounter`). Every surfing slot listed here is still too low at +4.
- **Fishing, Headbutt and Rock Smash** tables are shared between maps, so each table entry is counted once, not once per map.
- **Stone, trade and happiness evolutions** have no level of their own. The only ones in the wild tables are Pikachu, Clefairy and Jigglypuff (from happiness), and they are not counted.
- **Region** follows the data file. Routes 26 to 28, Tohjo Falls and Victory Road are therefore Kanto; Silver Cave is Johto.

## Worst cases

Every case listed 18 or more levels below its minimum:

| Species | Location | Source | Listed level | Minimum | Gap |
|---|---|---|---:|---:|---:|
| GOLDUCK | `ROUTE_6` | Kanto surfing | 10 | 33 | 23 |
| MUK | `CELADON_CITY` | Kanto surfing | 15 | 38 | 23 |
| SEAKING | `CERULEAN_CITY` | Kanto surfing | 10 | 33 | 23 |
| SEAKING | `ROUTE_24` | Kanto surfing | 10 | 33 | 23 |
| SEAKING | `ROUTE_25` | Kanto surfing | 10 | 33 | 23 |
| SEAKING | `ROUTE_4` | Kanto surfing | 10 | 33 | 23 |
| DRAGONAIR | `Dratini_2_Super` | Fishing (shared tables) | 10 | 30 | 20 |
| WEEZING | `BURNED_TOWER_B1F` | Johto grass/cave | 16 | 35 | 19 |
| GOLDUCK | `ILEX_FOREST` | Johto surfing | 15 | 33 | 18 |
| SEAKING | `ROUTE_10_NORTH` | Kanto surfing | 15 | 33 | 18 |
| SEAKING | `ROUTE_9` | Kanto surfing | 15 | 33 | 18 |

## By species

| Species | Evolves from | Minimum | Wrong slots | Total slots | Listed levels when wrong |
|---|---|---:|---:|---:|---|
| RATICATE | RATTATA | 20 | 58 | 77 | 6, 10, 13, 14, 15, 16, 17, 18 |
| MUK | GRIMER | 38 | 19 | 19 | 15, 30, 33 |
| GOLBAT | ZUBAT | 22 | 17 | 150 | 13, 15, 16, 17 |
| JYNX | SMOOCHUM | 30 | 16 | 16 | 22, 24, 26 |
| TENTACRUEL | TENTACOOL | 30 | 16 | 25 | 20, 25 |
| PIDGEOTTO | PIDGEY | 18 | 15 | 23 | 7, 12, 15, 16 |
| FEAROW | SPEAROW | 20 | 14 | 28 | 7, 15, 16 |
| NOCTOWL | HOOTHOOT | 20 | 13 | 23 | 4, 7, 10, 12, 14, 15, 16 |
| MAROWAK | CUBONE | 28 | 12 | 12 | 12, 15, 18 |
| SEAKING | GOLDEEN | 33 | 11 | 13 | 10, 15, 20, 25 |
| POLIWHIRL | POLIWAG | 25 | 7 | 17 | 10, 20, 24 |
| VENOMOTH | VENONAT | 31 | 7 | 7 | 15, 17, 25, 28 |
| ARBOK | EKANS | 22 | 6 | 16 | 10, 15 |
| DUGTRIO | DIGLETT | 26 | 6 | 9 | 16, 24 |
| ELECTABUZZ | ELEKID | 30 | 6 | 6 | 16, 18 |
| DODRIO | DODUO | 31 | 4 | 12 | 30 |
| GRANBULL | SNUBBULL | 23 | 4 | 4 | 15 |
| RHYDON | RHYHORN | 42 | 4 | 4 | 35 |
| ARIADOS | SPINARAK | 22 | 3 | 3 | 7, 15 |
| GOLDUCK | PSYDUCK | 33 | 3 | 7 | 10, 15, 20 |
| GRAVELER | GEODUDE | 25 | 3 | 26 | 23 |
| HAUNTER | GASTLY | 25 | 3 | 3 | 15, 17 |
| LEDIAN | LEDYBA | 18 | 3 | 3 | 7, 15 |
| QUAGSIRE | WOOPER | 20 | 3 | 27 | 15 |
| WEEZING | KOFFING | 35 | 3 | 3 | 16 |
| BUTTERFREE | METAPOD | 10 | 2 | 11 | 7 |
| FURRET | SENTRET | 15 | 2 | 8 | 6 |
| GLOOM | ODDISH | 21 | 2 | 2 | 14 |
| HYPNO | DROWZEE | 26 | 2 | 2 | 16 |
| MACHOKE | MACHOP | 28 | 2 | 6 | 15 |
| PUPITAR | LARVITAR | 30 | 2 | 2 | 20 |
| URSARING | TEDDIURSA | 30 | 2 | 9 | 25 |
| DRAGONAIR | DRATINI | 30 | 1 | 2 | 10 |
| GYARADOS | MAGIKARP | 20 | 1 | 5 | 15 |
| PERSIAN | MEOWTH | 28 | 1 | 1 | 18 |
| SEADRA | HORSEA | 32 | 1 | 2 | 20 |
| SLOWBRO | SLOWPOKE | 37 | 1 | 1 | 20 |

## Johto

Percentages are the chance of that Pokémon at that level once an encounter happens. Slots with the same level are added together.

### Grass and caves

| Location | Species | Minimum | Morning | Day | Night |
|---|---|---:|---|---|---|
| `BURNED_TOWER_1F` | RATICATE | 20 | L15 (5%) | L15 (5%) | L15 (5%) |
| `BURNED_TOWER_B1F` | WEEZING | 35 | L16 (1%) | L16 (1%) | L16 (1%) |
| `MOUNT_MORTAR_1F_OUTSIDE` | GOLBAT | 22 | L13 (10%) | L13 (10%) | L13 (10%) |
| `MOUNT_MORTAR_1F_OUTSIDE` | RATICATE | 20 | L16 (5%) | L16 (5%) | L16 (5%) |
| `MOUNT_MORTAR_1F_INSIDE` | RATICATE | 20 | L14 (10%) | L14 (10%) | L15 (20%) |
| `MOUNT_MORTAR_1F_INSIDE` | GOLBAT | 22 | L15 (5%) | L15 (5%) | L15 (5%) |
| `MOUNT_MORTAR_B1F` | GOLBAT | 22 | L17 (20%) | L17 (20%) | L17 (20%) |
| `MOUNT_MORTAR_B1F` | RATICATE | 20 | L18 (5%) | L18 (5%) | L18 (5%) |
| `ICE_PATH_B1F` | JYNX | 30 | L22 (1%) | L22 (1%) | – |
| `ICE_PATH_B2F_MAHOGANY_SIDE` | JYNX | 30 | L22 (4%), L24 (1%) | L22 (4%), L24 (1%) | – |
| `ICE_PATH_B2F_BLACKTHORN_SIDE` | JYNX | 30 | L22 (4%), L24 (1%) | L22 (4%), L24 (1%) | – |
| `ICE_PATH_B3F` | JYNX | 30 | L22 (5%), L24 (4%), L26 (1%) | L22 (5%), L24 (4%), L26 (1%) | – |
| `SILVER_CAVE_ROOM_3` | PUPITAR | 30 | L20 (1%) | L20 (1%) | – |
| `DARK_CAVE_BLACKTHORN_ENTRANCE` | URSARING | 30 | L25 (10%) | L25 (10%) | – |
| `ROUTE_37` | PIDGEOTTO | 18 | L15 (5%) | L15 (5%) | – |
| `ROUTE_37` | LEDIAN | 18 | L15 (5%) | – | – |
| `ROUTE_37` | NOCTOWL | 20 | – | – | L15 (5%) |
| `ROUTE_37` | ARIADOS | 22 | – | – | L15 (5%) |
| `ROUTE_38` | RATICATE | 20 | L16 (30%) | L16 (30%) | L16 (30%) |
| `ROUTE_38` | PIDGEOTTO | 18 | L16 (10%) | L16 (10%) | – |
| `ROUTE_38` | NOCTOWL | 20 | – | – | L16 (10%) |
| `ROUTE_39` | RATICATE | 20 | L16 (30%) | L16 (30%) | L16 (30%) |
| `ROUTE_39` | PIDGEOTTO | 18 | L16 (10%) | L16 (10%) | – |
| `ROUTE_39` | NOCTOWL | 20 | – | – | L16 (10%) |
| `ROUTE_42` | RATICATE | 20 | L16 (10%) | L16 (10%) | L15 (20%) |
| `ROUTE_42` | ARBOK | 22 | L15 (5%) | L15 (5%) | – |
| `ROUTE_42` | FEAROW | 20 | L16 (5%) | L16 (5%) | – |
| `ROUTE_42` | GOLBAT | 22 | – | – | L16 (15%) |
| `ROUTE_43` | PIDGEOTTO | 18 | L16 (30%) | L16 (30%) | – |
| `ROUTE_43` | RATICATE | 20 | L17 (5%) | L17 (5%) | L16 (20%), L17 (5%) |
| `ROUTE_43` | NOCTOWL | 20 | – | – | L16 (30%) |
| `ROUTE_43` | VENOMOTH | 31 | – | – | L17 (5%) |
| `ROUTE_44` | POLIWHIRL | 25 | – | – | L24 (5%) |
| `ROUTE_45` | GRAVELER | 25 | L23 (30%) | L23 (30%) | L23 (30%) |

### Surfing

| Location | Species | Minimum | Listed level | Level met | Chance |
|---|---|---:|---:|---|---:|
| `RUINS_OF_ALPH_OUTSIDE` | QUAGSIRE | 20 | 15 | 15–19 | 10% |
| `UNION_CAVE_1F` | QUAGSIRE | 20 | 15 | 15–19 | 10% |
| `UNION_CAVE_B1F` | QUAGSIRE | 20 | 15 | 15–19 | 10% |
| `UNION_CAVE_B2F` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `SLOWPOKE_WELL_B2F` | SLOWBRO | 37 | 20 | 20–24 | 10% |
| `ILEX_FOREST` | GOLDUCK | 33 | 15 | 15–19 | 10% |
| `MOUNT_MORTAR_1F_OUTSIDE` | SEAKING | 33 | 20 | 20–24 | 10% |
| `MOUNT_MORTAR_2F_INSIDE` | SEAKING | 33 | 25 | 25–29 | 10% |
| `MOUNT_MORTAR_B1F` | SEAKING | 33 | 20 | 20–24 | 10% |
| `WHIRL_ISLAND_SW` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `WHIRL_ISLAND_B2F` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `WHIRL_ISLAND_LUGIA_CHAMBER` | TENTACRUEL | 30 | 20 | 20–24 | 30% |
| `WHIRL_ISLAND_LUGIA_CHAMBER` | SEADRA | 32 | 20 | 20–24 | 10% |
| `OLIVINE_PORT` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `ROUTE_30` | POLIWHIRL | 25 | 20 | 20–24 | 10% |
| `ROUTE_31` | POLIWHIRL | 25 | 20 | 20–24 | 10% |
| `ROUTE_32` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `ROUTE_34` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `ROUTE_35` | GOLDUCK | 33 | 20 | 20–24 | 10% |
| `ROUTE_40` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `ROUTE_41` | TENTACRUEL | 30 | 20 | 20–24 | 30% |
| `ROUTE_42` | SEAKING | 33 | 20 | 20–24 | 10% |
| `NEW_BARK_TOWN` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `CHERRYGROVE_CITY` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `VIOLET_CITY` | POLIWHIRL | 25 | 20 | 20–24 | 10% |
| `CIANWOOD_CITY` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `OLIVINE_CITY` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `ECRUTEAK_CITY` | POLIWHIRL | 25 | 20 | 20–24 | 10% |
| `LAKE_OF_RAGE` | GYARADOS | 20 | 15 | 15–19 | 10% |

## Kanto

### Grass and caves

| Location | Species | Minimum | Morning | Day | Night |
|---|---|---:|---|---|---|
| `DIGLETTS_CAVE` | DUGTRIO | 26 | L24 (10%) | L16 (10%) | – |
| `ROCK_TUNNEL_1F` | MACHOKE | 28 | L15 (5%) | L15 (5%) | – |
| `ROCK_TUNNEL_1F` | MAROWAK | 28 | L12 (5%) | L12 (5%) | – |
| `ROCK_TUNNEL_1F` | HAUNTER | 25 | – | – | L17 (10%) |
| `ROCK_TUNNEL_B1F` | MAROWAK | 28 | L15 (5%) | L15 (5%) | – |
| `ROCK_TUNNEL_B1F` | HAUNTER | 25 | – | – | L15 (5%) |
| `ROCK_TUNNEL_B1F` | GOLBAT | 22 | – | – | L15 (5%) |
| `VICTORY_ROAD` | RHYDON | 42 | L35 (5%) | L35 (5%) | – |
| `ROUTE_1` | FURRET | 15 | L6 (5%) | L6 (5%) | – |
| `ROUTE_1` | RATICATE | 20 | – | – | L6 (5%) |
| `ROUTE_2` | BUTTERFREE | 10 | L7 (10%) | L7 (10%) | – |
| `ROUTE_2` | LEDIAN | 18 | L7 (5%) | – | – |
| `ROUTE_2` | PIDGEOTTO | 18 | – | L7 (5%) | – |
| `ROUTE_2` | NOCTOWL | 20 | – | – | L4 (5%), L7 (10%) |
| `ROUTE_2` | ARIADOS | 22 | – | – | L7 (5%) |
| `ROUTE_3` | RATICATE | 20 | L10 (10%) | L10 (10%) | L10 (20%) |
| `ROUTE_3` | ARBOK | 22 | L10 (5%) | L10 (5%) | – |
| `ROUTE_4` | RATICATE | 20 | L10 (10%) | L10 (10%) | L10 (20%) |
| `ROUTE_4` | ARBOK | 22 | L10 (5%) | L10 (5%) | – |
| `ROUTE_5` | PIDGEOTTO | 18 | L15 (20%) | L15 (20%) | – |
| `ROUTE_5` | NOCTOWL | 20 | – | – | L15 (20%) |
| `ROUTE_6` | RATICATE | 20 | L15 (10%) | L15 (10%) | L15 (5%) |
| `ROUTE_6` | GRANBULL | 23 | L15 (5%) | L15 (5%) | – |
| `ROUTE_7` | RATICATE | 20 | L18 (10%) | L18 (10%) | – |
| `ROUTE_7` | PERSIAN | 28 | – | – | L18 (10%) |
| `ROUTE_8` | HAUNTER | 25 | – | – | L17 (10%) |
| `ROUTE_9` | RATICATE | 20 | L15 (20%) | L15 (20%) | L15 (20%), L18 (5%) |
| `ROUTE_9` | FEAROW | 20 | L15 (15%) | L15 (15%) | – |
| `ROUTE_9` | MAROWAK | 28 | L18 (5%) | L18 (5%) | – |
| `ROUTE_9` | VENOMOTH | 31 | – | – | L15 (10%) |
| `ROUTE_10_NORTH` | RATICATE | 20 | L15 (20%) | L15 (20%) | L15 (20%) |
| `ROUTE_10_NORTH` | FEAROW | 20 | L15 (10%) | L15 (10%) | – |
| `ROUTE_10_NORTH` | MAROWAK | 28 | L15 (5%) | L15 (5%) | – |
| `ROUTE_10_NORTH` | ELECTABUZZ | 30 | L16 (5%) | L18 (5%) | L16 (5%) |
| `ROUTE_10_NORTH` | VENOMOTH | 31 | – | – | L15 (10%) |
| `ROUTE_11` | RATICATE | 20 | L13 (30%) | L13 (30%) | L16 (5%) |
| `ROUTE_11` | PIDGEOTTO | 18 | L16 (10%) | L16 (10%) | – |
| `ROUTE_11` | NOCTOWL | 20 | – | – | L16 (10%) |
| `ROUTE_11` | HYPNO | 26 | – | – | L16 (5%) |
| `ROUTE_13` | VENOMOTH | 31 | – | – | L25 (10%) |
| `ROUTE_14` | VENOMOTH | 31 | – | – | L28 (10%) |
| `ROUTE_15` | VENOMOTH | 31 | – | – | L25 (10%) |
| `ROUTE_16` | MUK | 38 | L30 (5%) | L30 (5%) | L30 (5%) |
| `ROUTE_17` | MUK | 38 | L33 (5%) | L33 (5%) | L33 (5%) |
| `ROUTE_18` | MUK | 38 | L30 (5%) | L30 (5%) | L30 (5%) |
| `ROUTE_22` | FEAROW | 20 | L7 (5%) | L7 (5%) | – |
| `ROUTE_24` | GLOOM | 21 | – | – | L14 (5%) |
| `ROUTE_25` | PIDGEOTTO | 18 | L12 (20%) | L12 (20%) | – |
| `ROUTE_25` | NOCTOWL | 20 | – | – | L12 (10%), L14 (5%) |
| `ROUTE_27` | DODRIO | 31 | L30 (5%) | L30 (5%) | – |

### Surfing

| Location | Species | Minimum | Listed level | Level met | Chance |
|---|---|---:|---:|---|---:|
| `TOHJO_FALLS` | SEAKING | 33 | 20 | 20–24 | 10% |
| `ROUTE_4` | SEAKING | 33 | 10 | 10–14 | 10% |
| `ROUTE_6` | GOLDUCK | 33 | 10 | 10–14 | 10% |
| `ROUTE_9` | SEAKING | 33 | 15 | 15–19 | 10% |
| `ROUTE_10_NORTH` | SEAKING | 33 | 15 | 15–19 | 10% |
| `ROUTE_12` | TENTACRUEL | 30 | 25 | 25–29 | 10% |
| `ROUTE_13` | TENTACRUEL | 30 | 25 | 25–29 | 10% |
| `ROUTE_22` | POLIWHIRL | 25 | 10 | 10–14 | 10% |
| `ROUTE_24` | SEAKING | 33 | 10 | 10–14 | 10% |
| `ROUTE_25` | SEAKING | 33 | 10 | 10–14 | 10% |
| `ROUTE_27` | TENTACRUEL | 30 | 20 | 20–24 | 10% |
| `VIRIDIAN_CITY` | POLIWHIRL | 25 | 10 | 10–14 | 10% |
| `CERULEAN_CITY` | SEAKING | 33 | 10 | 10–14 | 10% |
| `CELADON_CITY` | MUK | 38 | 15 | 15–19 | 10% |

## Fishing, Headbutt and Rock Smash

| Method | Table | Used on | Species | Level | Minimum | Chance |
|---|---|---|---|---:|---:|---:|
| Super Rod | `.Dratini_2_Super` | Route 45 only | DRAGONAIR | 10 | 30 | about 10% of bites |
| Headbutt | `TreeMonSet_Forest`, common | Ilex Forest only | NOCTOWL | 10 | 20 | 10% |

- **Fishing:** the other evolved Pokémon are fine. They are Kingler, Lanturn, Tentacruel, Seaking, Seadra and Dragonair at 40, and Gyarados at 20 and 40.
- **Headbutt:** Ilex Forest's Butterfree, Beedrill, Metapod and Kakuna are at 10, which is legal.
- **Rock Smash:** only Krabby and Shuckle appear, so nothing is wrong.

## Outside the count

- **Bug-Catching Contest:** no reachable entry is wrong. The final Venomoth entry (30 to 40, minimum 31) is never selected, because the entries before it already add up to 100%.
- **Scripted battles:** the three Electrode in `TeamRocketBaseB2F` are level 23, below their minimum of 30. The red Gyarados at Lake of Rage is level 30, which is legal.
