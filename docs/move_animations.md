# Move animations

## Credits

| What | Source | By |
|---|---|---|
| Most move animations, with their graphics, objects, framesets, palettes and object functions (branch 126) | [Sourcrystal](https://github.com/SoupPotato/Sourcrystal) | SoupPotato |
| Gen 1 Thunderbolt sound effect | Sourcrystal | SoupPotato |
| Moonblast, Ice Shard, Power Gem, Icicle Crash | [Polished Crystal](https://github.com/Rangi42/polishedcrystal) | SoupPotato (Polished's 2024 animation update); Moonblast's moon and the earlier Power Gem by SourApple |
| Dragon Pulse, Hurricane | Polished Crystal | SoupPotato, revised by SourApple (Polished PR #1022); Hurricane first came to Polished from Chatty Crystal |
| Dark Pulse | [MysticCrystal](https://github.com/vulcandth/MysticCrystal) | SoupPotato |
| Ideas for Seed Bomb, X-Scissor, Poison Jab, Iron Head | TPP Crystal 251 (`../tppcrystal251pub`) | the TwitchPlaysPokemon Crystal 251 team; rebuilt here, no code or graphics copied |
| Palette swaps and moves built from existing pieces | Crystal Eclipse | built on the Sourcrystal animations above |
| Engine code the ports share (`RadialMoveOutVerySlow`, `MoveFromUserPastTarget`, `SpiralDescentFast`, `PowerGem`, `HiddenPowerFast`, `DarkPulse`) | Polished Crystal / MysticCrystal | adapted from the source each move came from |

Authorship comes from each repo's git history (who wrote the animation script
and its graphics) and Polished's `CREDITS.md`, which credits SourApple and
flempa for move animations in general.

## Borrowed animations

These moves have no animation of their own yet. Each one plays another move's
animation, set in `data/moves/animations_part1.asm` / `animations_part2.asm`
(the `anim_ptr` lines with a `; MOVE` comment).

### Legendary signature moves

| Move | Plays | Needs |
|---|---|---|
| SHEER_COLD | Blizzard | a look of its own (Blizzard already ends in the freeze-over) |

SKY_ATTACK, SACRED_FIRE and AEROBLAST have their own animations; AURA_SPHERE and
INNER_LIGHT are palette swaps, and ERUPTION, LIFE_DEW, STORM_CALL and FAE_BLADE are
built from existing pieces (below).

### Other new moves

| Move | Plays | Needs |
|---|---|---|
| NOURISHMENT | Softboiled | fine as is |
| AIR_SLASH | Razor Wind | fine as is |
| FLARE_BLITZ | Flame Wheel | fine as is |
| DISARM_VOICE | Supersonic | fine as is |

Will-O-Wisp, Sudden Chill and Hail have their own animations.

## Palette swaps

These copy another move's animation in their own colours
(`data/moves/animations_new_moves.asm`):

| Move | Copies | Palettes (GRAY / YELLOW slot) |
|---|---|---|
| AURA_SPHERE | Zap Cannon | REFLECT / WATER |
| INNER_LIGHT | Psych Up | YELLOW |
| BUG_BUZZ | Screech | HP_BUG |
| SHADOW_CLAW | Fury Swipes | SHADOW_BALL |
| DRAGON_CLAW | Slash | HP_DRAGON |
| FLASH_CANNON | Hyper Beam | METALLIC / HP_STEEL |

## Built from existing pieces

Ideas from TPP Crystal 251 (`../tppcrystal251pub`), rebuilt on Eclipse's
animations (also in `animations_new_moves.asm`):

| Move | What it does |
|---|---|
| SEED_BOMB | Sludge Bomb's lobbed shot bursting like an explosion, LIME |
| X_SCISSOR | two crossing cuts and a screen shake, HP_BUG |
| POISON_JAB | a punch, then Sludge's bubbles, PURPLE |
| IRON_HEAD | Iron Tail's metallic shine, then Headbutt's lunge |

Without a source:

| Move | What it does |
|---|---|
| ERUPTION | Magnitude's quake with embers under the target, Flame Wheel's blast, then the start of Sandstorm |
| STORM_CALL | Rain Dance's dark sky, then Thunder's bolts (one rain layer, or the bolts run out of sprites) |
| LIFE_DEW | Recover in water colours with rising bubbles |
| FAE_BLADE | on the target: Slash, one fade, Tri Attack's fire, ice and thunder, then pink glimmers |

## Ported from other hacks

Scripts and the parts they need, copied with Eclipse's names:

| Move | From | New parts |
|---|---|---|
| MOONBLAST | [Polished Crystal](https://github.com/Rangi42/polishedcrystal) | `moon.png`, MOON/MOONBLAST palettes, 5 objects, 2 framesets, `RadialMoveOutVerySlow` |
| DRAGON_PULSE | Polished Crystal | DRAGON_PULSE palette, 2 objects, 2 framesets |
| ICE_SHARD | Polished Crystal | 2 objects, ICE_LONG frameset, `MoveFromUserPastTarget`, `SpiralDescentFast` |
| POWER_GEM | Polished Crystal | 1 object, 1 frameset, `PowerGem` (Strength's rise and hover) |
| ICICLE_CRASH | Polished Crystal | `iciclecrash.png`, its OAM set, 2 objects; Eclipse's HIT sheet instead of Polished's `hit2.png` |
| HURRICANE | Polished Crystal | `hurricane.png`, its OAM set, BRIGHT palette, 1 object, `HiddenPowerFast`; WIND instead of WIND_BG |
| DARK_PULSE | MysticCrystal (`../MysticCrystal`) | `dark_pulse.png` (tiles $0a-$15 of Mystic's `objects2.png`), DARK_PULSE palette, 8 objects and framesets, `DarkPulse` |

Polished's own Dark Pulse needs a fourth object variable and dynamic framesets,
which Eclipse lacks; Mystic's builds the eight directions from flipped OAM sets.

Nobody has a Sheer Cold worth taking: the only one (JohtoLegends) is a Blizzard remix.

## Gotchas

- Morning Sun, Synthesis and Moonlight read the weather from the anim param, so
  only moves using `BattleCommand_TimeBasedHealContinue` should borrow them.
- Hidden Power reads its type from the anim param (`BattleCommand_MoveAnimNoSub`).
- `anim_if_param_*`, `anim_loop` and similar jumps are near pointers, so their
  targets must be in the same file. Only `anim_jump` and `anim_call` reach other banks.
- An object whose graphics aren't loaded draws tiles from the first loaded sheet.
  Aurora Beam and Minimize do this on purpose.
- Polished's `SHOW_MON` `$0`/`$1` are target/user: in Eclipse `BG_EFFECT_TARGET` is 0
  and `BG_EFFECT_USER` is 1. Polished's `dsprite` takes Y before X; `dbsprite` takes X first.
- `visual.battle_anim_frames` needs `tap=True` for ICE_SHARD, or the move is never chosen.
