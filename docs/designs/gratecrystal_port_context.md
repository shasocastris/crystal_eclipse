# GrateCrystal: what could be ported, and who to credit

Context for deciding on or starting a port. Nothing here is built or approved.

- **Source:** [GrateCrystal](https://github.com/Grate-Oracle-Lewot/GrateCrystal) by Grate Oracle Lewot, local at `../GrateCrystal`, read at `853c8f870` (2026-12-25). It is updated almost daily, so find code by label; line numbers will move.
- **Method:** candidates come from its README. The code behind the pseudo-abilities, AI layers, party swap, bag sort, mirror match, difficulty option and Lake of Rage change was read. Where only the README was used, this doc says so. Nothing was built or play-tested.
- **Permission:** the README answers "Can I copy your code?" with "Yes", and warns that the repo is disorganized. That covers the author's own work. Third-party art, music and code in it need their own credit (see [Credits](#credits)).

## Porting rules

1. **IDs are 8-bit there.** Its tables use `db MOVE` / `db SPECIES` with `IsInByteArray`. In Eclipse, use `dw` tables with `CheckMoveInList` or `IsInWordArray` after converting with `GetMoveIndexFromID` / `GetPokemonIndexFromID`. `dec a` / `ld hl, Moves` lookups become `GetMoveData` or `GetMoveAttribute` (`home/moves.asm`).
2. **Bank `$0d` is effectively full.** In the 2026-12-23 debug map, `Effect Commands` is `$3fcf` bytes, leaving 49 even if the floating section beside it moves. New battle logic must be farcalled from another bank.

   | Section | Bytes left in its bank if floating sections move out |
   |---|---|
   | Effect Commands (`$0d`) | 49 |
   | Battle Core (`$0f`) | 2,472 |
   | Enemy Trainers, including AI scoring (`$0e`) | 9,565 |

   Those banks look full today because rgblink has packed graphics and blocks into them.
3. **Keep tables out of ROM0.** GrateCrystal puts `FloatMons` and `ContactMoves` in `home/`. Eclipse can't spare that.
4. **Old syntax.** It targets RGBDS 0.5.2 (`X EQU y`, `jp`, `call AddNTimes`). Convert to `DEF`, `jmp`/`jr` and `rst AddNTimes`.
5. **Leave its link checks behind** (`wLinkMode`). Eclipse has no link play.
6. **Don't bring excluded behaviour along.** Its burn code also blocks burns in rain, which was dropped for Eclipse.

## Pseudo-abilities

### How GrateCrystal does it

There is **no ability system**: no ability ID, table, base-data field or name shown in game. Each effect is a check placed where the mechanic already happens.

- **Nearly all are keyed to type.** Every Electric type has Static, every Water type has Water Veil. A dual type gets both effects.
- **Levitate is the exception.** It is keyed to species, through a 19-entry list called `FloatMons`.
- **The shared helper** is `CheckIfTargetIsGivenType`: type in `b`, returns `z` if either of the target's types matches. Several older checks repeat the comparison inline instead.
- **Two battle-script commands** were added: `checkcontact` and `checkfloatmon`.
- **They read current battle types,** so a type changed mid-battle changes the effect too. Levitate doesn't change that way.

### Each effect and its hook

| Type | Effect | Where (GrateCrystal) | How it works |
|---|---|---|---|
| Listed species | Levitate | `BattleCommand_CheckFloatMon`, `SpikesDamage`, `AI_Smart_Float` | See below |
| Poison | Liquid Ooze | `BattleCommand_DrainTarget` → `_LiquidOoze` | Drainer loses half the damage dealt instead of healing. Poison-type drainers heal normally. Dream Eater is exempt. Leech Seed has its own branch, `.HandlePoisonLeechSeed` in `core.asm` |
| Flying | Early Bird | `GetSleepTurns` | Rolls a sleep counter of 1–4. **Don't copy the normal roll beside it:** it masks with `and 5`, so it can only give 2, 5 or 6 |
| Electric | Static | `BattleCommand_CheckContact` → `ContactStatic` | 30% paralysis on the attacker. See below |
| Fairy | Cute Charm | `ContactCuteCharm` | 30% infatuation on the attacker. Needs opposite genders; Dark types are immune |
| Grass | Chlorophyll | Turn order code in `core.asm` | 1.5× Speed in sun, applied only to the turn-order comparison |
| Water | Water Veil | `BattleCommand_BurnTarget` | Can't be burned |
| Psychic | Inner Focus | `BattleCommand_FlinchTarget`, `BattleCommand_HeldFlinch` | Can't flinch, from moves or King's Rock |
| Dragon | Battle Armor | Top of `BattleCommand_Critical` | Returns before the critical roll |
| Fire | Freeze immunity | `BattleCommand_FreezeTarget` | Can't be frozen |
| Steel | Poison immunity | `BattleCommand_Poison`, `BattleCommand_PoisonTarget` | Can't be poisoned, even by Twineedle |
| Rock | Sandstorm boost | `SandstormSpDefBoost` | 1.5× Sp. Def in a sandstorm |
| Ice | Hail boost | `HailDefenseBoost` | 1.5× Defense in hail |
| Ghost | Trap immunity | `ArenaTrapFailureConditions` | Immune to Mean Look and Spider Web, but not Fire Spin and similar |
| Fighting | Guts, in part | `ApplyBrnEffectOnAttack` | Burn doesn't halve Attack |

It also has small species quirks: Shuckle makes Berry Juice, Miltank makes Moomoo Milk, and Spinarak/Ariados don't make contact with Bind or Wrap (`CheckSpiderWrap`).

**Levitate**
- `checkfloatmon` is in the scripts for Dig, Magnitude, Earthquake, Earth Power and Fissure. Ground moves without it, such as the bone moves and Mud-Slap, still hit.
- It does nothing for non-Ground moves or if the target is underground.
- On a match it sets `wAttackMissed` and a `FLOAT_MISS` bit in `wEffectCarryover`, which selects the miss text.
- A `<FLOAT>` arrow tile appears in battle, on the stats screen and in the Pokédex.
- The list is Beedrill, Venomoth, Magnemite, Magneton, the Gastly and Koffing lines, Mew, Ledyba, Ledian, Misdreavus, Unown, Lugia, Ho-Oh, Celebi, Yanmega and Jirk (one of its beta species). Several are there because GrateCrystal removed their Flying type.

**Contact effects**
- `checkcontact` was added to about 40 move-effect scripts. It stops if the attack missed, hit a Substitute, or isn't in the `ContactMoves` list.
- It runs Static, then Cute Charm, so an Electric/Fairy target can trigger both.
- Static also checks for a Ground-type attacker, an existing status, a paralysis-preventing item and Safeguard. It then updates the party data and Speed, and lets a held cure trigger.

### What it would take in Eclipse

| Effect | Eclipse today | Work |
|---|---|---|
| Rock in sandstorm | **Already there** (`SandstormSpDefBoost`) | None |
| Ice in hail | Not there | Small: copy the sandstorm routine |
| Water Veil | Only Fire is safe from Fire-type burns (`CheckMoveTypeMatchesTarget`) | Small, but **two hooks**: `BattleCommand_BurnTarget` and `BattleCommand_BurnMove` (Will-O-Wisp) |
| Fire frostbite immunity | Only Ice is safe from Ice-type frostbite | Small, two hooks: `BattleCommand_FreezeTarget` and `BattleCommand_FreezeMove`. Decide whether it makes sense for frostbite |
| Steel poison immunity | `CheckIfTargetIsPoisonType` checks Poison only | Small: extend that helper |
| Inner Focus, Battle Armor, Guts, trap immunity, Early Bird | Not there | Small, one or two hooks each |
| Chlorophyll | Not there | Small to medium: `DetermineMoveOrder` compares Speed in place, so it needs temporary boosted copies |
| Liquid Ooze | Not there | Medium: new HP-loss routine and text in Battle Core |
| Levitate | Not there | Medium: new command, word list, Spikes check, AI check, optional icon |
| Static, Cute Charm | No contact concept | Large: tag every contact move, edit many scripts, farcall the logic |

Even the small ones don't fit as written in bank `$0d`. First replace `CheckIfTargetIsPoisonType` with a general type helper, then see how much room is left.

**AI:** teach it any effect that makes a move fail. Otherwise trainers will use Earthquake on Levitate species or Will-O-Wisp on Water types. GrateCrystal does this with `AI_Smart_Float` and type checks in `AI_Status`.

### How it compares with the shelved Eclipse design

`docs/pseudo_abilities.md` remains the Eclipse idea doc, and the feature is still shelved because its scope is undecided.

| | GrateCrystal | Eclipse idea doc |
|---|---|---|
| Keyed to | Type | Species |
| Covers | Battle only | Mostly field effects: Pickup, encounter rate, step cures |
| Data needed | One species list, one move list | An ability per species, or several |
| Player learns it by | One rule per type | Looking up each species |
| Main cost | Every member of a type gets it, which shifts type balance | More data and UI |

They can coexist: **type passives in battle, species traits in the field**. That avoids per-species battle data and gives each half a clear scope. A cheap trial would be Ice in hail, Water Veil, Inner Focus and Ghost trap immunity. All are passive, need no new animation, and are easy to explain through an NPC.

**Open decisions**
- Type-keyed, species-keyed, or the split above?
- Do they stack with type-completion bonuses, which already reward types?
- Which species levitate, given that Eclipse kept different typings?
- How is the player told: NPC, Pokédex or an icon?

## Other port candidates

### 1. Enemy AI (best value)

| Piece | GrateCrystal | Eclipse today |
|---|---|---|
| Move lists | Rewritten in `data/battle/ai/` | `useful_moves`, `rain_dance_moves`, `sunny_day_moves` and `stall_moves` are mostly vanilla and lack newer moves |
| Active weather | `AI_Types` favours the rain/sun lists, and Blizzard in hail | The rain/sun lists only help decide whether to *set* weather. Battles inherit overworld weather, so this matters more here |
| Immunities | Split into `AI_Immunities`, damaging moves only | `AI_Types` dismisses any move whose type can't hit, including status moves |
| Substitute | Status moves are discouraged into it | `AI_Basic` checks status and Safeguard, not Substitute |
| Low HP | `AI_Opportunist` reads the player's HP; `AI_Pragmatic` reads the enemy's | `AI_Opportunist` reads the enemy's HP and only discourages stalling |
| Switching | `switch.asm` weighs status, accuracy, evasion and stat stages, by trainer class | Close to vanilla. 63 classes use `SWITCH_SOMETIMES`, 4 use `SWITCH_OFTEN` |

- **Write Eclipse's own lists.** Its lists reflect GrateCrystal's changed move stats (Cut is a strong move there).
- **Order:** lists, then weather and Substitute, then switching. Each can be tested alone.
- `AI_EncourageIfInArray` needs a two-byte WRAM pointer (`wMoveCheckArrayAddr`) and a word-array version.
- New layers need new flags in `constants/trainer_data_constants.asm` and edits to `data/trainers/attributes.asm`.
- The pret wiki's [Improve the enemy trainer AI](https://github.com/pret/pokecrystal/wiki/Improve-the-enemy-trainer-AI) covers some of this and may be a cleaner source.

### 2. Trainer House mirror match

Saving copies your party's levels, species and moves to SRAM; `CAL1` then loads it as a `TRAINERTYPE_MOVES` party under your name (`CopyPlayerPartyToMysteryGiftTrainer`, `ReadTrainerParty`).

- **Needs new SRAM.** It reuses the Mystery Gift buffer, and no such buffer was found in Eclipse.
- **Store 16-bit indexes, not IDs.** Eclipse's 8-bit IDs are assigned at runtime, so saved IDs could later mean something else.
- Held items and DVs aren't copied. Eclipse's party format supports both if wanted.
- Tutorial: [Fight a copy of your own party in the Trainer House](https://github.com/pret/pokecrystal/wiki/Fight-a-copy-of-your-own-party-in-the-Trainer-House).

### 3. Small quality-of-life features

- **Swap held items** (`SwapPartyItem` in `engine/pokemon/mon_menu.asm`): adds SWAP beside GIVE and TAKE. The routine has no mail check, so a mail item could move without its message. Block mail or swap the message too.
- **Sort the bag** (`SortItemsInBag` in `engine/items/switch_items.asm`): START sorts by an `ItemNameOrder` table. Eclipse's bag stores items differently, so take the idea and write new code.
- **Coloured item balls:** palettes set per object in the map files; blue for TMs. Eclipse has 15 TM/HM item balls. No engine work, but check each map's object palettes.

### 4. Content ideas (take the idea, write our own)

| Idea | Notes |
|---|---|
| Inverse and Neutral Battles | `BATTLETYPE_INVERSE` / `BATTLETYPE_TYPELESS` choose another matchup table in both the damage and type-check code. Needs its own table for Eclipse's type chart, and hooks in bank `$0d` |
| Specialist buyers | Cerulean Jeweler (pearls, nuggets) and Olivine Café (mushrooms). Script only |
| Daily-visitor house | `Route22House` picks a visitor with `VAR_WEEKDAY`. Script and trainer data |
| Pokédex milestone rewards | README only. Eclipse's caught count seems to gate only the Goldenrod tutor |
| Forced Gyarados at the Lake of Rage | `.Magikarp` in `core.asm`: until the hideout is cleared, wild Magikarp become 0-DV Gyarados. Small and self-contained. Decide whether it should skip fishing encounters |

### 5. Difficulty option

`DifficultyEnemyBoosts` / `DifficultyPlayerBoosts` raise all five non-HP stats by 1/8, twice at the extreme settings. Must be reapplied whenever stats are recalculated. It is in ROM0 there and shouldn't be here. The PRINT row in Eclipse's options menu is unused and could hold it. Open question: does Eclipse want one, given its "harder by default" balance?

### 6. Larger projects

- **Full Pokédex** (stats, moves, evolutions): this is Nayru62's work. Use `../Nayru62_pc16` instead, which is a 16-bit version. It still has to be merged with Eclipse's redesigned dex, forms and area pages.
- **Voltorb Flip:** `engine/games/voltorb_flip.asm`, about 1,600 lines plus graphics, by froggestspirit. Check the original source before using this modified copy.

### Not candidates

- **Already excluded:** level caps, Nuzlocke mode, party-wide EXP, 1–5 turn sleep, tossable TMs, egg move tutor, no burns in rain.
- **Poor fit:** type overhaul, breeding changes, alternate starter ROMs, joke text.
- **Already in Eclipse:** EXP from catching, Run on B, mart item counts, 30 phone contacts, status-guard items, Eviolite, weather-extending items, move reminder.

## Credits

Add credit in the same commit as the import. Code goes in README "Code and ideas"; sprites also get a row in `docs/art_credits.md`.

| If we import | Credit | Basis |
|---|---|---|
| Anything from this repo | **Grate Oracle Lewot** (GrateCrystal) | Repo author |
| Trainer switching AI | Also **GetKosiorekt** (Lunatic Crystal) | README: code adapted from Lunatic Crystal |
| AI or mirror match from the wiki | Also the **pret wiki** and the tutorial's authors | Check the page and its history |
| Pokédex pages | **Nayru62** | README |
| Type, category, status or weather icons | **Polished Crystal**; also **Nayru62** (tutorial) and **Th3Element05** (help) | README |
| Voltorb Flip | **froggestspirit** (code and graphics) | README |
| Roaming "stay put" map trick | **Th3Element05** | Comment in `data/wild/roammon_maps.asm` |
| Sprites, icons, fonts or music | The individual artist | README "Credits" lists them per piece |

- **Pseudo-abilities, party swap, bag sort, difficulty and Inverse Battles:** no other author is named in the README or the code read, so credit Grate Oracle Lewot. The README's general coding thanks go to the pret community, Nayru62, ax6 (aaaaaa123456789), Rangi42, Idain, DamienDoury and RaJa239. Check `git log` / `git blame` on the exact code before importing.
- **Ideas only:** if we reimplement something, credit it as inspiration.

Ready to paste into the README, trimmed to what was used:

```markdown
- **[GrateCrystal](https://github.com/Grate-Oracle-Lewot/GrateCrystal)** ([Grate Oracle Lewot](https://github.com/Grate-Oracle-Lewot)): <features imported>.
- **Lunatic Crystal** (GetKosiorekt): the trainer switching AI, via GrateCrystal.
```

Suggested commit trailer line: `Ported from GrateCrystal @ <hash> (Grate Oracle Lewot)`.
