# Move animations

Most move animations, their graphics, objects, framesets and palettes come from
[Sourcrystal](https://github.com/SoupPotato/Sourcrystal) by SoupPotato (branch 126).
The Gen 1 Thunderbolt sound effect came with them.

## Borrowed animations

These moves have no animation of their own yet. Each one plays another move's
animation, set in `data/moves/animations_part1.asm` / `animations_part2.asm`
(the `anim_ptr` lines with a `; MOVE` comment).

### Legendary signature moves

| Move | Plays | Needs |
|---|---|---|
| ERUPTION | Magnitude | fire bursting out of the quake |
| LIFE_DEW | Recover | water droplets |
| STORM_CALL | Thunder | rain clouds before the bolt |
| SHEER_COLD | Blizzard | a look of its own (Blizzard already ends in the freeze-over) |
| FAE_BLADE | Cut | fairy sparkles on the slash |

SKY_ATTACK, SACRED_FIRE and AEROBLAST have their own animations; AURA_SPHERE and
INNER_LIGHT are palette swaps (below).

### Other new moves

| Move | Plays | Needs |
|---|---|---|
| NOURISHMENT | Softboiled | fine as is |
| HURRICANE | Twister | a bigger storm |
| AIR_SLASH | Razor Wind | fine as is |
| POWER_GEM | AncientPower | a gem beam |
| FLARE_BLITZ | Flame Wheel | fine as is |
| ICICLE_CRASH | Icy Wind | icicles falling on the target |
| ICE_SHARD | Ice Punch | a thrown shard |
| DRAGON_PULSE | DragonBreath | a pulse beam |
| DARK_PULSE | Shadow Ball | dark rings |
| MOONBLAST | Swift | a moon orb |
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

## Gotchas

- Morning Sun, Synthesis and Moonlight read the weather from the anim param, so
  only moves using `BattleCommand_TimeBasedHealContinue` should borrow them.
- Hidden Power reads its type from the anim param (`BattleCommand_MoveAnimNoSub`).
- `anim_if_param_*`, `anim_loop` and similar jumps are near pointers, so their
  targets must be in the same file. Only `anim_jump` and `anim_call` reach other banks.
- An object whose graphics aren't loaded draws tiles from the first loaded sheet.
  Aurora Beam and Minimize do this on purpose.
