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
| AURA_SPHERE | Zap Cannon | blue aura palette; the sparks read as Electric |
| ERUPTION | Magnitude | fire bursting out of the quake |
| LIFE_DEW | Recover | water droplets |
| STORM_CALL | Thunder | rain clouds before the bolt |
| INNER_LIGHT | Psych Up | an Electric-coloured glow |
| SHEER_COLD | Blizzard | a freeze-over finish |
| FAE_BLADE | Cut | fairy sparkles on the slash |

SKY_ATTACK, SACRED_FIRE and AEROBLAST have their own animations.

### Other new moves

| Move | Plays | Needs |
|---|---|---|
| NOURISHMENT | Softboiled | fine as is |
| HURRICANE | Twister | a bigger storm |
| AIR_SLASH | Razor Wind | fine as is |
| POISON_JAB | Poison Sting | fine as is |
| POWER_GEM | AncientPower | a gem beam |
| X_SCISSOR | Fury Cutter | fine as is |
| BUG_BUZZ | Screech | Bug-coloured waves |
| SHADOW_CLAW | Fury Swipes | Ghost-coloured claws |
| IRON_HEAD | Iron Tail | a headbutt |
| FLASH_CANNON | Hyper Beam | silver beam |
| FLARE_BLITZ | Flame Wheel | fine as is |
| SEED_BOMB | Leech Seed | seeds that burst |
| ICICLE_CRASH | Icy Wind | icicles falling on the target |
| ICE_SHARD | Ice Punch | a thrown shard |
| DRAGON_CLAW | Slash | Dragon-coloured claws |
| DRAGON_PULSE | DragonBreath | a pulse beam |
| DARK_PULSE | Shadow Ball | dark rings |
| MOONBLAST | Swift | a moon orb |
| DISARM_VOICE | Supersonic | fine as is |

Will-O-Wisp, Sudden Chill and Hail have their own animations.

## Gotchas

- Morning Sun, Synthesis and Moonlight read the weather from the anim param, so
  only moves using `BattleCommand_TimeBasedHealContinue` should borrow them.
- Hidden Power reads its type from the anim param (`BattleCommand_MoveAnimNoSub`).
- `anim_if_param_*`, `anim_loop` and similar jumps are near pointers, so their
  targets must be in the same file. Only `anim_jump` and `anim_call` reach other banks.
- An object whose graphics aren't loaded draws tiles from the first loaded sheet.
  Aurora Beam and Minimize do this on purpose.
