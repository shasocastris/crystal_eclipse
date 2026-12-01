# Living NPCs: New Bark Town + Route 29 (draft)

Status: **BUILT** on branch `135-living-npcs` (2026-11-30), not play-tested.
The maps are the source of truth now; the `object_event` and text blocks below
are the original drafts. `schedule.py` in this folder holds the schedule as
data and regenerates the tables and PNGs:

    python3 docs/living_npcs/schedule.py

The harness check (scratch script, not committed) loaded both maps in every
time x season (and badge / no badge for Route 29) and compared `wObjectMasks`
with `schedule.py`: 48/48 matched.

## How it works (no engine work needed)

`object_event` already takes a time mask (arg 8: `MORN|DAY|EVE|NITE`) and an
optional season mask (arg 14: `SPRING|SUMMER|AUTUMN|WINTER`). `CheckObjectTime`
hides the object when either mask misses. The masks are read once, when the
map loads (`LoadObjectMasks`). An NPC stays until the player leaves and
comes back, even if the clock crosses into the next band.

Sprite VRAM is per object slot, not per map. Hidden NPCs cost nothing, and a
map can use any number of distinct sprites. The budgets that matter:

| Budget | Limit | New Bark | Route 29 |
|---|---|---|---|
| `object_event` entries | 17 | 12 (was 3) | 17 (was 10) |
| Free for later story NPCs | | 5 | 0 |
| NPCs present at once (excl. fixed) | 11 active slots | max 5 | max 5 |

Band hours change with the season (`engine/rtc/rtc.asm`). For example,
winter has a two-hour evening (16-18) and autumn a four-hour one (16-20).
Only the band names matter here.

## New Bark Town

![key](new_bark_key.png)

Box colours: yellow = story, orange = moved, magenta = new.

| ID | Who | Pos | Times | Seasons | Idea |
|---|---|---|---|---|---|
| NB1 | Teacher (story) | 6,8 | all | all | Unchanged. Runs the "don't leave without a #MON" scene. Hidden once `EVENT_GOT_A_POKEMON_FROM_ELM` is set |
| NB2 | Teacher (daily) | 6,8 | M D | all | Same script as NB1. Hidden by a new flag until the starter |
| NB3 | Fisher | 17,7 → | M E | Sp Su Au | **Moved** from 12,9 to the pond. Fishes at dawn and dusk; the pond is too cold in winter. Route 27 has a script-less copy at -3,7 with the same schedule, so he stays visible across the east connection |
| NB4 | Rival | 3,2 | all | all | Unchanged |
| NB5 | Gramps | 10,6 ↔ | M | all | Morning walk, text changes by season |
| NB6 | Granny | 2,13 ← | D | Sp Su Au | Tends the flower bed by the neighbour's house. Route 29 has a script-less copy at 62,13 |
| NB7 | Twin | 8,10 wander | D E | all | Plays outside after school |
| NB8 | Bug Catcher | 16,12 → | D | Su | Waits by the Headbutt trees for a bug to drop. Route 27 has a script-less copy at -4,12 |
| ~~NB9~~ | ~~Swimmer ♂~~ | | | | Cut after the build |
| NB10 | Scientist | 6,5 | E | all | Elm's aide off shift, outside the lab door |
| NB11 | Officer | 12,7 ↔ | N | all | Night patrol |
| NB12 | Stargazer (Youngster) | 15,14 ↑ | N | Au Wi | Long nights |
| NB13 | Pidgey | 10,4 | M | Sp Su | Ambient Pokémon on the lawn by your house |

Headcount after the starter (NB1/NB4 excluded):

| | Spring | Summer | Autumn | Winter |
|---|---|---|---|---|
| Morn | 4: NB2 NB3 NB5 NB13 | 4: NB2 NB3 NB5 NB13 | 3: NB2 NB3 NB5 | 2: NB2 NB5 |
| Day | 3: NB2 NB6 NB7 | 4: NB2 NB6 NB7 NB8 | 3: NB2 NB6 NB7 | 2: NB2 NB7 |
| Eve | 3: NB3 NB7 NB10 | 3: NB3 NB7 NB10 | 3: NB3 NB7 NB10 | 2: NB7 NB10 |
| Nite | 1: NB11 | 1: NB11 | 2: NB11 NB12 | 2: NB11 NB12 |

Summer days are the busiest; winter and nights are quiet on purpose.

![schedule](new_bark_schedule.png)

### Story constraints

- **The Teacher has to be at 6,8 at every hour before the starter**, because
  the coord events at 1,8 / 1,9 need her. That is why there are two entries.
  NB1 uses the existing flag. NB2 needs a new
  `EVENT_NEW_BARK_TOWN_TEACHER_OUT`: `setevent` it in `InitializeEventsScript`
  and `clearevent` it next to `setevent EVENT_GOT_A_POKEMON_FROM_ELM` in
  `ElmsLab.asm`.
- Every schedule except NB2 already runs before the starter. Nothing new sits
  on the Teacher's path (x 1-6, y 8-9) or the Rival's shove area (x 2-4, y 2-5).
  The Stargazer was kept off the lab lawn for that reason.
- Keep `object_const_def` order TEACHER, FISHER, RIVAL, then append the new ones.

### Draft object_events

```asm
	object_event  6,  8, SPRITE_TEACHER, SPRITEMOVEDATA_SPINRANDOM_SLOW, 1, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, NewBarkTownTeacherScript, EVENT_GOT_A_POKEMON_FROM_ELM
	object_event 17,  7, SPRITE_FISHER, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, MORN | EVE, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, NewBarkTownFisherScript, -1, SPRING | SUMMER | AUTUMN
	object_event  3,  2, SPRITE_RIVAL, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, NewBarkTownRivalScript, EVENT_RIVAL_NEW_BARK_TOWN
	object_event  6,  8, SPRITE_TEACHER, SPRITEMOVEDATA_SPINRANDOM_SLOW, 1, 0, -1, MORN | DAY, 0, OBJECTTYPE_SCRIPT, 0, NewBarkTownTeacherScript, EVENT_NEW_BARK_TOWN_TEACHER_OUT
	object_event 10,  6, SPRITE_GRAMPS, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 2, 0, -1, MORN, 0, OBJECTTYPE_SCRIPT, 0, NewBarkTownGrampsScript, -1
	object_event  2, 13, SPRITE_GRANNY, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, DAY, PAL_NPC_PURPLE, OBJECTTYPE_SCRIPT, 0, NewBarkTownGrannyScript, -1, SPRING | SUMMER | AUTUMN
	object_event  8, 10, SPRITE_TWIN, SPRITEMOVEDATA_WANDER, 1, 1, -1, DAY | EVE, 0, OBJECTTYPE_SCRIPT, 0, NewBarkTownTwinScript, -1
	object_event 16, 12, SPRITE_BUG_CATCHER, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, DAY, 0, OBJECTTYPE_SCRIPT, 0, NewBarkTownBugCatcherScript, -1, SUMMER
	object_event  6,  5, SPRITE_SCIENTIST, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, EVE, 0, OBJECTTYPE_SCRIPT, 0, NewBarkTownScientistScript, -1
	object_event 12,  7, SPRITE_OFFICER, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 2, 0, -1, NITE, 0, OBJECTTYPE_SCRIPT, 0, NewBarkTownOfficerScript, -1
	object_event 15, 14, SPRITE_YOUNGSTER, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, NITE, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, NewBarkTownStargazerScript, -1, AUTUMN | WINTER
	object_event 10,  4, SPRITE_PIDGEY, SPRITEMOVEDATA_POKEMON, 0, 0, -1, MORN, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, NewBarkTownPidgeyScript, -1, SPRING | SUMMER
```

### Draft text

```
Gramps (checkseason)
  SPRING  "Morning! The wind" / "smells of blossom" / "today."
  SUMMER  "I walk before it" / "gets too hot."
  AUTUMN  "Leaves everywhere!" / "Sweeping them is" / "half my morning."
  WINTER  "Brr! Cold or not," / "an old man needs" / "his morning walk."
Granny (checkseason)
  default "These flowers want" / "water every day."
  AUTUMN  "The last of the" / "flowers this year."
Twin       "Tag! You're it!" // "…Aww, you're" / "too busy?"
BugCatcher "Bug #MON hide" / "in trees like" / "this one!"
Scientist  "Another long day" / "at the LAB." // "PROF.ELM won't go" / "home till dark."
Officer    "Quiet night." / "Just the way I" / "like it."
Stargazer  "Long nights are" / "great for" / "stargazing!"
Pidgey     cry + "PIDGEY: Pijo!"
```

The Fisher keeps his "ELM discovered new #MON" line. None of the text mentions
snow or a clear sky, because weather is rolled separately (winter only snows
40% of the time).

## Route 29

![key](route29_key.png)

Box colours: grey = fixed, blue = existing with a new schedule, magenta = new.

| ID | Who | Pos | Times | Seasons | Idea |
|---|---|---|---|---|---|
| R1 | Cooltrainer Andy | 50,12 | all | all | Trainer, always there so he can't be missed |
| R2 | Youngster | 27,16 | D E | all | "Keep out of the grass", after school. **All hours, all seasons until the Zephyr Badge** (schedule via flag) |
| R3 | Teacher | 15,11 | M D | Sp Su Au | Ledge hint, walking. **All hours, all seasons until the Zephyr Badge** (schedule via flag) |
| R4 | Fruit tree | 12,2 | all | all | |
| R5 | Fisher | 25,3 | D E | all | "Took a break, saved", outside the Route 46 gate |
| R6 | Cooltrainer M | 13,4 | E N | Sp Su Au | **Text rewrite**: camping out to see HOOTHOOT, and R14 is right behind him |
| R7 | Tuscany | 29,12 | all | all | Pokédex-gated; her Tuesday gift already gives her a weekly rhythm |
| R8 | Potion | 48,2 | all | all | |
| R9-10 | Fruit trees | -3,3 / -5,3 | all | all | Off-map entries, kept as they are |
| R11 | Bug Catcher | 21,4 ← | M D | Su | Beside the tall grass |
| R12 | Lass | 24,11 | D | Sp | Spring picnic |
| R13 | Sentret | 46,8 | M D | Sp Su Au | Ambient; **needs `SPRITE_SENTRET`** |
| R14 | Hoothoot | 11,2 | N | all | Ambient; **needs `SPRITE_HOOTHOOT`** |
| R15 | Pokéfan M | 20,14 ↔ | M E | all | Commuter: to Cherrygrove in the morning, home to New Bark in the evening |
| R16 | Granny (copy) | 62,13 | D | Sp Su Au | Edge copy of NB6, see Edge copies |
| R17 | Beauty | 27,3 ↔ | N | Sp Su | Night walk by the Route 46 gate: "It's too warm to sleep tonight." |

Headcount after the Zephyr Badge (R1, R4, R7-R10 excluded). Before it, add R2
and R3 to every cell:

| | Spring | Summer | Autumn | Winter |
|---|---|---|---|---|
| Morn | 3: R3 R13 R15 | 4: R3 R11 R13 R15 | 3: R3 R13 R15 | 1: R15 |
| Day | 5: R2 R3 R5 R12 R13 | 5: R2 R3 R5 R11 R13 | 4: R2 R3 R5 R13 | 2: R2 R5 |
| Eve | 4: R2 R5 R6 R15 | 4: R2 R5 R6 R15 | 4: R2 R5 R6 R15 | 3: R2 R5 R15 |
| Nite | 3: R6 R14 R17 | 3: R6 R14 R17 | 2: R6 R14 | 1: R14 |

![schedule](route29_schedule.png)

(Only summer and winter are rendered for Route 29. All four seasons would make
the sheet 3840 px wide.)

Winter mornings are deliberately quiet: one commuter plus the fixed objects.

### Tutorial NPCs before the first badge

`appear` can't override a time mask. The map's objects callback runs *before*
`LoadObjectMasks` (`engine/overworld/map_setup.asm`), and that routine
re-applies the masks afterwards. Tuscany's `appear` only works because her gate
is an event flag.

So R2 and R3 have no time/season mask (`-1`). Each gets an event flag that
hides it when set: `EVENT_ROUTE_29_YOUNGSTER_AWAY` and
`EVENT_ROUTE_29_TEACHER_AWAY`. The callback clears both, then, once the player
has the Zephyr Badge, sets them by `checktime`/`checkseason`:

```asm
Route29ObjectsCallback:
	clearevent EVENT_ROUTE_29_YOUNGSTER_AWAY
	clearevent EVENT_ROUTE_29_TEACHER_AWAY
	checkflag ENGINE_ZEPHYRBADGE
	iffalse .Tuscany
	checktime DAY | EVE
	iftrue .YoungsterOut
	setevent EVENT_ROUTE_29_YOUNGSTER_AWAY
.YoungsterOut:
	checkseason WINTER
	iftrue .TeacherAway
	checktime MORN | DAY
	iftrue .Tuscany
.TeacherAway:
	setevent EVENT_ROUTE_29_TEACHER_AWAY
.Tuscany:
	...
```

### Draft object_events (changed and new only)

```asm
	object_event 27, 16, SPRITE_YOUNGSTER, SPRITEMOVEDATA_WALK_UP_DOWN, 0, 1, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, Route29YoungsterScript, EVENT_ROUTE_29_YOUNGSTER_AWAY
	object_event 15, 11, SPRITE_TEACHER, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 1, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, Route29TeacherScript, EVENT_ROUTE_29_TEACHER_AWAY
	object_event 25,  3, SPRITE_FISHER, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, DAY | EVE, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, Route29FisherScript, -1
	object_event 13,  4, SPRITE_COOLTRAINER_M, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, EVE | NITE, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, Route29CooltrainerMScript, -1, SPRING | SUMMER | AUTUMN
	; ...R7-R10 unchanged...
	object_event 21,  4, SPRITE_BUG_CATCHER, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, MORN | DAY, 0, OBJECTTYPE_SCRIPT, 0, Route29BugCatcherScript, -1, SUMMER
	object_event 24, 11, SPRITE_LASS, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, DAY, PAL_NPC_PINK, OBJECTTYPE_SCRIPT, 0, Route29LassScript, -1, SPRING
	object_event 46,  8, SPRITE_SENTRET, SPRITEMOVEDATA_POKEMON, 0, 0, -1, MORN | DAY, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, Route29SentretScript, -1, SPRING | SUMMER | AUTUMN
	object_event 11,  2, SPRITE_HOOTHOOT, SPRITEMOVEDATA_POKEMON, 0, 0, -1, NITE, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, Route29HoothootScript, -1
	object_event 20, 14, SPRITE_POKEFAN_M, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 2, 0, -1, MORN | EVE, 0, OBJECTTYPE_SCRIPT, 0, Route29PokefanMScript, -1
```

### Draft text

```
CooltrainerM (replaces both time lines)
           "I'm camping out" / "to see HOOTHOOT." // "They only come" / "out at night."
BugCatcher "Bugs are out" / "everywhere in" / "summer!"
Lass       "A spring picnic!" / "Want a sandwich?"
Sentret    cry + "SENTRET: Sen!"
Hoothoot   cry + "HOOTHOOT: Hoo!"
PokefanM (checktime)
  MORN     "Off to work in" / "CHERRYGROVE."
  EVE      "Home to NEW BARK" / "at last!"
```

## What was built

1. `SPRITE_SENTRET` ($cf) and `SPRITE_HOOTHOOT` ($d0) in
   `constants/sprite_constants.asm` and `data/sprites/sprite_mons.asm`. They
   use the existing follower art.
2. Three event flags after `EVENT_GOLDENROD_GAME_CORNER_MOVE_TUTOR`:
   - `EVENT_NEW_BARK_TOWN_TEACHER_OUT`: set in `InitializeEventsScript`,
     cleared in `ElmsLab.asm` with `EVENT_GOT_A_POKEMON_FROM_ELM`.
   - `EVENT_ROUTE_29_YOUNGSTER_AWAY` and `EVENT_ROUTE_29_TEACHER_AWAY`: set and
     cleared by the Route 29 callback.
3. The scripts and text above. The old two-message Cooltrainer M time branch
   is replaced.
4. Route 29's two unnamed off-map fruit trees got consts
   (`ROUTE29_FRUIT_TREE_WEST_1/2`), so the new consts line up.

## Edge copies

A map only loads its own objects, so an NPC standing within about 5 tiles of
a connection disappears the moment the player crosses it. That's the screen's
reach: 4 tiles to the left of the player, 5 to the right, 4 up and down.
Each NPC near an edge gets a script-less copy on the neighbouring map, with the
same sprite, palette, facing and masks. It is placed at that map's coordinates,
which is negative or past the map's width.

| NPC | Real | Copy |
|---|---|---|
| Fisher | New Bark 17,7 | Route 27 -3,7 |
| Bug Catcher | New Bark 16,12 | Route 27 -4,12 |
| Granny | New Bark 2,13 | Route 29 62,13 |

Route 29's existing -3,3 / -5,3 fruit trees are the same trick for Cherrygrove.
Keep the copies' masks in step if a schedule changes.

## Decisions (2026-11-30)

- Route 29's tutorial NPCs (R2, R3) appear at all hours and in all seasons
  until the Zephyr Badge (see above).
- The quiet Route 29 winter is intentional; no winter-only character.
- The Fisher at 17,7 facing the pond is approved.

- Ambient Pokémon use the flat `PAL_NPC_BROWN`, not two-hue follower palettes.

## To play-test

- The cries for the Pidgey, Sentret and Hoothoot (the harness can't hear audio).
- The New Bark Teacher scene on a fresh save at night, and that the daily
  Teacher appears in place of her after the starter.
