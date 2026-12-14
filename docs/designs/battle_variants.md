# Battle Variants: Clone / Rocket / Radiant

Branch `149-variant-palettes`. Status: palettes LOCKED (2026-12-13), nothing in asm yet.

A per-mon variant tag that scales stats and filters the palette. Clone is
inspired by Mewtwo's clones; Rocket and Radiant reuse the same mechanism.

## Storage
- `box_struct` has 4 unused bytes between the EVs and the DVs (`\1Padding`,
  `rb_skip 4` after `MON_SDF_EV` / `SAVEMON_SDF_EV`). One of them holds the
  variant: 0 none, 1 clone, 2 rocket, 3 radiant.
- The tag survives the PC, Day Care, evolution and link trades. No struct resize.
- TODO: audit every path that creates a mon (gifts, NPC trades, eggs, Battle
  Tower, Odd Egg) so the byte is zero.
- `battle_struct` has no room. Add `wBattleMonVariant` / `wEnemyMonVariant`
  in WRAMX.

## Stats
- Hook `CalcMonStats` (`engine/pokemon/move_mon.asm`), the single routine for
  all 7 callers. Scale the *final* stats with a per-variant row of 6
  multipliers, capped at 999. Scaling base stats is diluted by the formula.
- The wild mon is computed from `LoadEnemyMon` with `b = FALSE` and an `hl`
  that does not point at a party struct. Pass the variant in WRAM; don't read
  it from `hl`.
- OPEN: the size of each buff. +10% plays like about 5 levels at L50.
  Mew→Mewtwo works out to about +11% on final stats. Rocket's split (does
  Speed go up or down?) and whether HP is buffed are also open.

## Palette filter (locked)
Only palette slots 1 and 2 are filtered. The filter runs on whichever colours
apply, normal or shiny. The reference implementation is
`utils/variant_preview.py` (`FINAL`); `docs/variant_preview/final.png` is the
picture.

Per channel, values 0-31:
1. Matrix: `c' = clamp((q0*r + q1*g + q2*b + 32) >> 6)` (arithmetic shift,
   floor).
2. Tint: `c'' = clamp(c' + (((tint - c') * t) >> 4))`.

| Variant | Matrix | Tint (r,g,b), t/16 |
|---|---|---|
| Clone | hue rotation in [-25°, +25°] by individual, sat 0.6, bright 0.8 | none |
| Rocket | scale 51/64 (≈0.8) | (20,2,6), 5 |
| Radiant | scale 70/64 (≈1.1) | (31,24,6), 5 |

- Rocket and Radiant are uniform scale + tint, so they need no matrix
  multiply.
- Clone's angle: `p` (0-15, from the DVs) maps to `-25 + 50*p/15`, snapped
  to 11.25°. That gives 5 distinct matrices (-22.5, -11.25, 0, 11.25, 22.5),
  9 signed bytes each. Generate them from the script; the matrices for
  p0/p8/p15 are in `docs/variant_preview/matrices.txt`.
- OPEN: which DV bits make up `p`.
- Hook: `GetMonNormalOrShinyPalettePointer` (`engine/gfx/color.asm`) filters
  into a 4-byte RAM buffer and returns a pointer to it. Check each of the
  ~15 call sites: some use `FarCopyWRAM`, which switches WRAM banks. The
  follower palette path (`engine/events/follower.asm`) needs the same hook.

### Known limits
- A tint pulls colours towards one colour. Rocket's signature mons (Rattata,
  Zubat, Koffing, Ekans) and warm mons under Radiant (Pikachu, Charizard,
  Dragonite) barely change. The battle HUD marker carries the identity; the
  palette is flavour.
- Grey mons (Geodude, Onix) change little under the clone filter.

## Tagging
- Wild: a script command (e.g. `loadvariant CLONE`) before `startbattle`.
  Optionally a chance per map.
- Trainer: a `TRAINERTYPE_VARIANT` flag (one byte per mon, like
  `TRAINERTYPE_DVS`). Rocket could instead apply automatically by trainer
  class.
- Catching: copy the variant into the new party/box struct.

## Display
- A marker tile in the battle HUD next to the gender symbol, plus a line on
  the stats screen.
- Encounter text "Wild CLONE PIDGEY appeared!". Long names need a line break
  (18-char limit).

## Open decisions
1. Buff sizes, Rocket's split, HP.
2. Can the player own variants? Does an egg inherit the tag?
3. Bonus EXP for variants?
4. DV bits for `p`.
