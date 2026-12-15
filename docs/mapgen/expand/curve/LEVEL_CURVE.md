# Expanded Johto: level curve and content plan

Brainstorm, 2026-12-11. Nothing is built. The hi-res fan map isn't in hand
yet, so where zones attach is read off `../eclipse_art/reference/extended_johto/`
(the slanted photo + Alex Hahn's lettered notes) and must be re-checked.

## Decisions (Bryan, 2026-12-11)

- New areas are **optional pockets** off the vanilla spine. The spine stays the
  required path.
- **Gym order is fixed**: Falkner, Bugsy, Whitney, Morty, **Pryce (5th)**,
  Chuck, Jasmine, Clair.
- **Fixed levels per area.** No badge-scaled wilds.
- **Johto only** for now.

## The spine today

| # | Stage | Boss ace | Spine wilds |
|---|---|---|---|
| 1 | New Bark → Violet | Falkner 13 | 2–8 |
| 2 | Violet → Azalea | Bugsy 20 | 6–12 (Union B1F 19–21) |
| 3 | Azalea → Goldenrod | Whitney 24 | 11–14 |
| 4 | Goldenrod → Ecruteak | Morty 30 | 10–26 |
| 5 | Ecruteak → Mahogany | Pryce 36 | 21–34 (Route 42/43, Mortar, Lake) |
| 6 | Mahogany → Cianwood | Chuck 40 | 22–35 (Route 38/39, Whirl 22–28) |
| 7 | Cianwood → Olivine | Jasmine 45 | — |
| 8 | Olivine → Blackthorn | Clair 54 | 21–36 (Ice Path 21–26) |
| 9 | Blackthorn → League | Champion 60 | 31–43 (Route 45) |

### Finding 1: the deficit is all after Pryce

`trainer_need.py` (in this folder) estimates the trainer battles a 4-mon
team needs to reach each boss, and compares that with the `OBJECTTYPE_TRAINER`
count on the spine maps:

| Stage | Need | Have | Gap |
|---|---|---|---|
| 1–5 (to Pryce) | 104 | 127 | **+23** |
| 6–7 (to Jasmine) | 63 | 40 | **−23** |
| 8 (to Clair) | 78 | 35 | **−43** |
| 9 (to League) | 60 | 39 | **−21** |

The early game already has enough trainers. New pockets there can be about
exploring, catching and items, with few trainers. The trainer-heavy pockets
belong in stages 6–9, and stage 8 needs the most.

The Johto Radio Tower floors have no trainers. The takeover seems to have
moved to Kanto (`LavRadioTower*`). So stage 8 is the emptiest part of the
spine, and it's the best place for a new story arc.

### Finding 2: wilds lag the bosses late

Ice Path (21–26) sits about 28 levels under Clair. Whirl Islands (22–28)
sits about 12 under Chuck. These are near-vanilla wild levels under raised
bosses. Pocket wilds can sit at their own band. Whether spine wilds rise too
is an open question (below).

### Finding 3: HM gates open late

| Field move | Badge | HM location | Opens in stage |
|---|---|---|---|
| Flash | Zephyr | Sprout Tower 3F | 2 |
| Cut | Hive | Ilex Forest | 3 |
| Rock Smash | Fog | Dance Theater | 5 |
| Surf | Glacier | Rocket Base B2F | 6 |
| Strength | Plain | Olivine Cafe | 6 |
| Fly | Storm | Cianwood | 7 |
| Whirlpool | Glacier | Radio Tower 5F | 8? (check when 5F is reachable) |
| Waterfall | Rising | Ice Path 1F | 9 |

Most gates open in stages 5–9, which is where the trainer deficit is. That
makes "see it early, enter it later" pockets cheap to build.

## Banding rules

1. **A pocket's band is the stage where its gate opens, not where it sits.**
   A Surf-gated valley next to Violet is a stage-6 area.
2. For a stage running from ace E (last boss) to ace X (next boss):
   - pocket trainers: E−1 to X−2
   - pocket wilds: about 3 under the trainers
   - one optional **challenge trainer** per pocket at X+2, with a real reward
3. **A deep pocket can span two bands**: an outer area at stage k, and an
   inner area behind a later gate at stage k+1. Ice Path Hollow and the
   Mortar B1F pattern already work this way.
4. **Ungated pockets in stages 1–5 stay light**: about 2–4 trainers. Their
   value comes from species, items and quests.
5. Set each pocket's trainer count from the stage gap above. Rerun
   `trainer_need.py` as pockets are drafted.

## Zone allocation (draft)

Letters are Hahn's. "Own" means a draft already in `docs/mapgen/`. Where a
zone attaches is a guess until the hi-res map arrives.

| Stage | Band | Gap | Zones | Gate |
|---|---|---|---|---|
| 1 | 5–11 | +6 | Expanded New Bark/29/Cherrygrove/30/31/Violet (own); Orchard Road (own) | — |
| 2 | 11–18 | +16 | Union Cave 3 floors (own); Dark Cave Violet side, larger | Flash |
| 3 | 18–22 | 0 | Ilex as 3 maps (own); Route 34 N/S + Greenfield (own) | Cut |
| 4 | 22–28 | −1 | Goldenrod as 4 districts + Harbor (own); National Park, larger (H); Ruins paths (I) | — |
| 5 | 28–34 | +2 | Route 43 side areas (L); Mortar Foothills (own); Hearthhollow hot-spring inn town (own) | Rock Smash |
| 6–7 | 34–43 | −23 | Routes 47/48 + Johto Safari (B, off Cianwood); Goldenrod pier sea route to Olivine (D); Suicide Forest (E); Tidewatch Cape / Brinehaven coast (own); Missingno island (J, secret) | Surf, Strength, Fly |
| 8 | 43–52 | **−43** | North-west cluster: beta Route 36 (C), early-Azalea village (F), icy mountain village (A); icy Blackthorn range (M); Ice Path Hollow (built); Charicific Valley via the watery approach from Violet (N); Pinefall Lake (own); a **new story arc** to replace the Radio Tower beat | Surf, Whirlpool |
| 9 | 52–58 | −21 | Dragon's Den, larger; Route 45/46/27 side areas; Tohjo Falls inner area | Waterfall |
| Post-game | 60–75 | — | Tin Tower grounds in autumn (K); Mt. Silver as a big feature (P); railway line (O); Starfall Crater, Blue Moon Falls (own) | Rainbow Wing etc. |

Hahn's "pure imagination" areas and the unused batch2/batch3 concepts fill
whatever gaps remain.

**Batch3 problem:** Marigold (Electric Gym) and Cinderwick (Fire Gym) clash
with the fixed 8 gyms. They could be recast as badge-less challenges (a dojo,
Vespera's Colosseum, a TM or item prize), or dropped.

## Content kit: making 4× tractable

- **One sheet per zone** (`AREA_TEMPLATE.md`). Fill sheets before drawing
  maps. Later they could be turned into wild tables, parties and item balls
  by a script.
- **Wilds:** each pocket gets a type identity, one signature species absent
  from the spine, and time/season rotation through the existing seasonal
  tables. Johto tables hold 197 of the 253 species that appear wild anywhere.
  The other 56 (Kanto/Orange only) could get Johto homes, but Bryan decides
  whether region exclusives stay.
- **Trainers:** one or two trainer classes per pocket, matching its theme.
  NORMAL parties fill their moves from learnsets, so only aces need moves.
  `trainer_lint.py` runs via hook.
- **Items:** per-stage tiers of which TMs, evolution items and held items can
  appear. Run `utils/item_lint.py` (many vanilla items are gone).
- **Quests:** a small set of templates: fetch, trade, show-a-mon, a
  time/season NPC (living NPC system), hidden-item hint, legendary lore,
  inn keeper.
- **Interiors:** a stock kit per settlement size (2 house variants, inn,
  mart, one special building) plus the cave generator.
- **Settlements** use inns, not Pokémon Centers (`no_pokemon_center_design.md`).
- **Systems to hook in:** `EVOLVE_LOCATION`, seasonal species, weather zones,
  winter tilesets, follower interactions, move tutors.

## Budgets

- **Event flags:** closing the −87 trainer gap alone costs about 90 flags. Add
  item balls, hidden items and quest flags, and a full expansion needs far
  more than the ~460 free. Flag relocation (see `project_extended_johto_space`)
  is a prerequisite. Note a flag estimate on every sheet.
- **ROM:** the MBC30 decision comes first (same note).

## Open questions

1. ~~Should spine wilds rise?~~ **Decided 2026-12-11: yes**, on branch
   147-raise-spine-wilds. `raise_wilds.py` does it.
   - Bands: S2 9–15, S3 16–19, S4 20–25, S5 26–31, S6 32–35, S8 41–49,
     S9 50–55.
   - Raise only. Slots already in band are kept.
   - Level-up species evolve when their new level passes the evolution
     level. Other evolution types are left alone.
   - Water follows its map's own stage, not the Surf gate.
   - Kept as they are: the Route 44 baby route; Dratini and Magikarp; maps
     reached early (Route 36, Route 46, the Ruins); Dark Cave Gible.
2. ~~Stage 8 arc?~~ A Rocket arc before Clair (Bryan, 2026-12-11). The draft
   is `docs/designs/johto_rocket_arc.md`: Project ECLIPSE, built around the
   existing Ruins finale.
3. Batch3 gym cities: recast or drop?
4. Do Kanto/Orange-only species stay exclusive?
5. Confirm when Radio Tower 5F (Whirlpool) is reachable.
