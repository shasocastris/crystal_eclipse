# AaronCSE (Low Budget Crystal): what could be ported, and who to credit

Context for deciding on or starting a port. Nothing here is built or approved.

- **Source:** [aaronjeter/CrystalShireEngine](https://github.com/aaronjeter/CrystalShireEngine), local at `../AaronCSE`.
- **Read the right branch.** The checked-out `core` is close to stock CrystalShireEngine (CSE). Aaron's own game, **Low Budget Crystal (LBC)**, is on `origin/LevelScaling`, read here at `2300e5d96` (2026-12-23). Paths below are on that branch unless marked Eclipse. To view a file: `git -C ../AaronCSE show origin/LevelScaling:<path>`.
- **Method:** the README, the commit log, and the headers and key routines of the files named here. No LBC build was made or play-tested; the shared bugs were tested in Eclipse.
- **Permission:** no license file or copying statement was found in the repo. **Ask Aaron before importing code or art.**

## What the README offers

The README lists only stock CSE features: 16-bit indexes, Newbox, the new bag, EVs, running shoes, 60 fps, ball colors, overworld palettes and so on. Eclipse is built on CSE and already lists these under "Inherited from CrystalShireEngine", so **the README itself has nothing new to port**. The rest of this doc covers LBC.

| Branch | What it is |
|---|---|
| `LevelScaling` | LBC, the live project |
| `Crystal_Lattice` | Another line of Aaron's work, last commit 2026-04-02. Not reviewed |
| `gen3`, `gen3-abilities` | CSE's Gen 3 work, mostly 8bitZeta, vulcandth and Monstarules. Eclipse's `upstream` remote has branches with these names |
| `weather-test` | vulcandth's overworld weather prototype. Eclipse already has weather |

## Do first: bugs Eclipse shares

LBC fixed several bugs in inherited CSE code. Eclipse already has the fixes for Substitute, the item index table's SRAM bank, the registered item, Fly/Dig targeting, the Magnet Train and residual-damage animations. The rest were tested in the debug ROM on 2026-12-26:

| Bug | Where in Eclipse | LBC fix | Status |
|---|---|---|---|
| **High-crit moves got no crit bonus.** `CriticalHitMoves` was loaded over the move index, so the list was searched for its own address | `BattleCommand_Critical`, `engine/battle/effect_commands.asm` | `c2cb403c9` | **Fixed** in `b93615f62` |
| **Metal Powder broke the damage stats.** It treated 8-bit Attack and Defense as one 16-bit stat | `DittoMetalPowder`, same file | `ccc964d0e` | **Fixed** in `b93615f62` |
| **A gift sent to the PC always has the same DVs:** 7 Attack, 10 Defense, 6 Speed, 4 Special. `LoadEnemyMon` looks up trainer class 0, which reads past the end of `TrainerClassDVs` | `GivePoke` `.failed`, `engine/pokemon/move_mon.asm` | `e93bc4100` | **Confirmed, open.** 6 of 6 boxed gifts got `$7a64`; 6 party gifts all differed |
| **An AI trainer's mid-turn switch skips Spikes.** `AI_Switch` never calls `SpikesDamage` | `engine/battle/ai/items.asm` | `8561ed571` | **Confirmed, open.** The switch-in kept 233/233 HP; the same Pokémon sent in after a faint dropped to 204 |
| **Pursuit doesn't hit an AI trainer switching out** | `PursuitSwitch`, `engine/battle/core.asm` | `8561ed571` | **Not present.** It hits first, for double damage (16 against 8), whichever side is faster |
| **Knocking out a switching Pokémon with Pursuit gives no EXP.** The switch goes ahead without `HandleEnemyMonFaint` | `AI_Switch` and `PursuitSwitch` | `8561ed571` | **Confirmed, open.** Found while testing the row above. A normal Pursuit knockout gives EXP |

- **Gift fix:** roll two random bytes into `wEnemyMonDVs` between `LoadEnemyMon` and `SendMonIntoBox`. The fixed DVs change if data after `TrainerClassDVs` moves. Gifts already in a save keep theirs.
- **Spikes fix:** needs more than a `SpikesDamage` call. The switch-in can faint, so the turn code must then handle that faint.
- **Pursuit EXP fix:** touches the same code as Spikes, so do both together.
- LBC's versions of these last two include doubles code. Fixing them from the description needs no code from LBC; credit Aaron for finding them.

## Porting rules

1. **Closer than GrateCrystal, but not a straight copy.** LBC shares Eclipse's CSE base, 16-bit IDs, `farcall` and `jmp`.
2. **Doubles run through everything.** Battle code checks `wDoubleBattle`, loops with `ForEachBattler` and swaps battler slots. Strip these out, and check each routine for hidden assumptions.
3. **rgbds 0.9.4 there, 1.0.0 here.** Expect small syntax fixes.
4. **Bank `$0d` is full in Eclipse** (49 bytes, 2026-12-23 debug map) and full in LBC too. LBC's answer is worth copying: ability code in its own sections, and AI in a second battle bank (`$7e`). Eclipse banks `$7a`–`$7c` each have over 13 KB free.
5. **Watch ROM0.** LBC keeps its ability lookups in `home/battle_vars.asm`. Eclipse can't spare much there.
6. **Save layout differs.** LBC has a save extension, 20 objects per map, and TMs as a bit array. Eclipse can accept save breaks, but port against its own layout.
7. **Leave game-specific data behind:** Hoenn, Megas, alternate forms, and LBC's flags and maps.

## Abilities

### How LBC does it

This is a **real ability system**, unlike GrateCrystal's scattered type and species checks.

| Part | How it works | Where |
|---|---|---|
| List | About 110 abilities, with names and descriptions | `constants/ability_constants.asm`, `data/abilities/` |
| Species data | 3 bytes per species: first, second and hidden ability, keyed by 16-bit index | `data/abilities/species_abilities.asm` |
| Per Pokémon | A slot number in 2 bits of a spare struct byte. Wild Pokémon have a 10% hidden-ability chance | `MON_ABILITY_SLOT`, `engine/pokemon/abilities.asm` |
| In battle | The active ability is cached in RAM on entry | `wBattleMonAbility`, `wEnemyMonAbility` |
| Checks | `UserHasAbility`, `OppHasAbility`, and `Breakable` versions that respect Mold Breaker | `home/battle_vars.asm` |
| Player-facing | Stats page, sliding banner when one triggers, Ability Capsule and Patch | `engine/battle/ability_popup.asm`, stats screen pages |

### Where the effects hook in

| Moment | Examples | File in `engine/battle/` |
|---|---|---|
| Entering battle | Intimidate, weather setters | `entrance_abilities.asm` |
| Damage calculation | Technician, Thick Fat, Multiscale, Guts | `check_damage_ability.asm` |
| Contact, 30% | Static, Flame Body, Poison Point, Effect Spore | `check_damage_ability.asm`, `ability_effects.asm` |
| Immunity or absorb | Levitate, Water Absorb, Volt Absorb, Flash Fire | `ability_effects.asm` |
| End of turn | Speed Boost, Shed Skin, weather healing | `end_turn_abilities.asm`, `ability_effects.asm` |
| Switching out | Regenerator, Natural Cure | `ability_effects.asm` |
| Critical hits, flinching | Battle Armor, Shell Armor, Inner Focus | `effect_commands.asm` |
| Trapping | Shadow Tag, Arena Trap | `battler_swap.asm` |
| AI | Avoids moves the player is immune to | `ai/scoring.asm`, `AbilityTypeImmunity` |

Contact, punch, bite and slicing flags are in `data/moves/move_attributes.asm`, two bytes per move.

### What it would take in Eclipse

- **Storage is available.** Eclipse's `box_struct` and `savemon_struct` both have 4 unused `Padding` bytes in the place LBC uses, so a slot byte needs no struct growth. If each species has only one ability, no slot is needed at all.
- **Species data can also be free.** `docs/v1_research/r49_abilities.md` puts it in the unused `BASE_FRONTPIC`/`BASE_BACKPIC` words. LBC's separate table is the alternative.
- **The cost is in the hooks:** `$0d` stubs, two RAM bytes, text, a move-flag table, AI awareness and balance for every species and trainer.
- **Drop from the port:** charms (a worn item that adds a second ability), Mold Breaker variants, doubles targeting.

### Compared with the other two designs

| | LBC | GrateCrystal | Eclipse's shelved design |
|---|---|---|---|
| Form | Full system | Checks on type or species | Per-species, mostly field effects |
| Shown to player | Yes | No | Planned |
| Battle impact | Large | Medium | Small |
| Work | Largest | Smallest | Medium |

**Recommendation:** keep abilities shelved. If they return, use LBC as the reference for structure (cached ability, one check helper, effects grouped by moment in their own bank) and start with a small set. See also `gratecrystal_port_context.md`.

**Open decisions if revived:** one ability per species or slots, how many, whether trainers get them, and where they are shown.

## Other port candidates

### 1. Enemy AI (best value)

- **Switching** (`engine/battle/ai/switch_score.asm`, 1,321 lines): scores each matchup by hits needed, hits taken and speed. It decides who to send in and when to switch, limits switches per battle, and saves the ace for last.
- **Move planning** (`ai/move_plan.asm`, 467 lines): favors knockouts, sets up only when safe, and heals only when it helps.
- Together these are stronger than GrateCrystal's AI layers. **Choose one approach, not both.**
- To port: remove abilities, doubles and hazards beyond Spikes, and keep the tuning constants. It assumes burn halves Attack and frostbite halves Sp. Atk, so check those against Eclipse.
- Fix the two open AI switching bugs above (Spikes and Pursuit EXP) first.

### 2. Wandering wild Pokémon

`engine/overworld/wild_spawns.asm` (3,374 lines) puts up to 3 wild Pokémon on routes and 5 in caves. Touching one starts a battle. Their type sets a temperament, such as skittish, aggressive or sleepy.

- It is a working example for `docs/ambient_pokemon.md`, which is discussion only and proposes harmless Pokémon.
- Most useful parts: sharing sprite slots between spawns of one species, finding free spots a few cells per frame, and recycling distant spawns.
- Eclipse's limit is still the 8 object palettes, with the follower and weather each taking one. Objects are limited too.
- Large job. Prototype one map first.

### 3. Small, self-contained features

| Feature | Where | Notes for Eclipse |
|---|---|---|
| **Conditional warps**: destination depends on event flags, or the door is locked | `engine/overworld/conditional_warps.asm`, 104 lines | Good fit for story gates |
| **VS Seeker**: readies beaten trainers on screen, recharges in 100 steps | `engine/events/vs_seeker.asm`, 340 lines | Uses existing flags. Needs a list of trainers to exclude. Decide how it fits with phone rematches |
| **Four registered items**: Select, then a direction | `engine/items/registered_items.asm`, 432 lines | Eclipse has one |
| **`trainerafter` script** and **self-counting marts** | Macros | Less map boilerplate and fewer count errors |
| **Exp. Candies** | Commit `3c4c046f6` | Compare with `docs/designs/gen34_items.md` first |

### 4. Player information

| Feature | Where | Size |
|---|---|---|
| Field Guide: the wild Pokémon on the current map | `engine/pokedex/field_guide.asm` | 1,905 lines |
| Pokédex evolution page | `engine/pokedex/pokedex_evos.asm` | 923 lines |
| Journal: missions with steps and rewards | `engine/menus/journal.asm` | 2,449 lines |
| Item pictures in the bag and marts | `engine/items/item_pictures.asm` | 1,045 lines; art from Polished Crystal |
| Catch card and type icons | Menus and stats screen | Not sized |

The evolution page is the best first choice, since Eclipse adds new evolutions. The Journal would suit a longer story but needs an entry for every quest.

### 5. Tools

- `tools/rom0_report.py` finds ROM0 routines that could move elsewhere. Aaron's commit says it should work on other Crystal hacks with few changes. **Try this first:** ROM0 is Eclipse's tightest limit.
- `tools/lint.py` catches mistakes that still build: wrong warps, duplicate item flags, trainer flags in the wrong place.
- `tools/progression_check.py` works out which maps, items and badges are reachable. Useful before the expanded Johto work, but it will need adapting.
- `tools/emu_tests/` is a SameBoy suite like Eclipse's `docs/regression/`. Borrow test ideas, not the harness.

### 6. Larger projects

Natures and mints, layered hazards, terrain, challenge facilities with BP, trainer level scaling, and doubles. Each changes balance or touches most of the battle engine. Doubles alone is well over 8,000 lines.

### Not candidates

- **Already excluded for Eclipse:** Nuzlocke mode, level caps, egg move tutor.
- **Already in Eclipse:** followers, overworld weather, link removal, map compression, move reminder.
- **Not needed now:** Huffman text. Eclipse has n-gram compression and about 326 KB free. If space runs short, compare it with Polished Crystal's original.
- **Poor fit:** Hoenn, Megas, raids, title defense, color inversion.

## Suggested order

1. Fix the three open bugs above.
2. Run `rom0_report.py` on Eclipse.
3. Ask Aaron about reuse.
4. Port conditional warps or the VS Seeker as a small first import.
5. Decide between LBC's AI and GrateCrystal's.

## Credits

Add credit in the same commit as the import. Code goes in README "Code and ideas"; sprites also get a row in `docs/art_credits.md`.

| If we import | Credit | Basis |
|---|---|---|
| Any LBC code or tool | **Aaron** (aaronjeter), Low Budget Crystal | Repo author. Git history shows only Aaron on the switching AI, move planning, wild spawns, ability lookup and Journal files |
| Abilities | Also **RaJah239** | In-game credits |
| Anything from `gen3-abilities` | **Monstarules** and the CSE contributors | Git history |
| Overworld weather | Also **vulcandth**; art by **Sour** | In-game credits |
| Huffman text | Also **vulcandth** and **Rangi42** (Polished Crystal) | `tools/huffman.py` |
| Item pictures | **Polished Crystal** and its artists; HM item pictures by **Snorlaxe** | Commit messages |
| Follower sprites | **Rosie, Megaman-Omega, FrenchOrange, Sour, LuigiTKO, Eeveeee1999** | In-game credits |
| Pokémon sprites or animations | **Nuuz, SageDeoxys, Rosie, Accad501, HexTheSpriter, Kester Henrick, rainbowdevs, Aonyx** | In-game credits. Not listed per sprite, so ask Aaron who made each one |
| Player sprites | **Molly** | In-game credits |
| Tiles | **SkidMarc25, Luna, Sylvie**; interiors from **Polished Crystal** and its artists | In-game credits |
| Documentation | **Snorlaxe** (CrystalDex) | In-game credits |

- The in-game credits are in `data/credits_pages.asm`. They also thank pret, CSE and Fellowship of the Roms, and credit **Shasocastris** for the Move Reminder, so that code is already Eclipse's.
- Check `git log` / `git blame` on the exact code before importing.
- **Ideas only:** if we reimplement something, credit it as inspiration.

Ready to paste into the README, trimmed to what was used:

```markdown
- **[Low Budget Crystal](https://github.com/aaronjeter/CrystalShireEngine)** ([Aaron](https://github.com/aaronjeter)): <features imported>.
- **RaJah239**: abilities, via Low Budget Crystal.
```

Suggested commit trailer line: `Ported from Low Budget Crystal @ <hash> (aaronjeter)`.
