# Pokémon Expansion: Space and Bank Plan

Planning notes from 2026-11-28. Nothing here is implemented yet. Figures come
from `crystal_eclipse.map` at `c2059113c` (core).

## Scope

**36 new Pokémon**

| Line | Count |
|---|---|
| Wingull → Pelipper | 2 |
| Snorunt → Glalie / Froslass | 3 |
| Shroomish → Breloom | 2 |
| Corphish → Crawdaunt | 2 |
| Aron → Lairon → Aggron | 3 |
| Duskull → Dusclops → Dusknoir | 3 |
| Gible → Gabite → Garchomp | 3 |
| Pancham → Pangoro | 2 |
| Larvesta → Volcarona | 2 |
| Sandile → Krokorok → Krookodile | 3 |
| Pawniard → Bisharp | 2 |
| Skrelp → Dragalge | 2 |
| Frillish → Jellicent | 2 |
| Joltik → Galvantula | 2 |
| Turtonator | 1 |
| Croagunk → Toxicroak | 2 |

**23 new variants** (the rest of the roster in `constants/pokemon_constants.asm`,
plus Mewtwo)

- Orange (16): Sandshrew, Sandslash, Vulpix, Ninetales, Growlithe, Arcanine,
  Geodude, Graveler, Golem, Grimer, Muk, Exeggutor, Marowak, Voltorb,
  Electrode, Dragonite
- Kanto (7): Ponyta, Rapidash, Slowpoke, Slowbro, Slowking, Weezing,
  **Mewtwo** (`MEWTWO_KANTO`, an armored Mewtwo; doesn't evolve and isn't
  evolved into, so it adds no gate to Mewtwo's entry)

59 entries in all.

**Assumptions**

- Every variant gets its own art: pics, icon, follower sprite, frames,
  bitmasks, anims and dex text (variants have no footprints). None borrow the
  base form's art the way Dragonite-Kanto does.
- Every entry has 16 level-up moves.
- Per-entry sizes are averages from Ursaluna, Magmortar and Wyrdeer. Front
  pics with a lot of detail compress worse, so treat the pic figure as a floor.

## Total cost

About **154 KB** of the **341 KB** of free ROMX. That leaves about 187 KB.

| Data | Per entry | Entries | Total |
|---|---|---|---|
| Pics (front ~1.3 KB + back ~0.4 KB) | ~1,700 | 59 | ~100.3 KB |
| Follower sprites | 384 | 59 | 22.7 KB |
| Icons | 128 | 59 | 7.6 KB |
| Dex entry text | ~110 | 59 | ~6.5 KB |
| Frames + frame pointers | ~68 | 59 | ~4.0 KB |
| Evos/attacks | see below | 59 | ~3.2 KB |
| Base stats (33) + names (11) | 44 | 59 | 2.6 KB |
| Anims/idles + pointers | ~35 | 59 | ~2.1 KB |
| Bitmasks + pointers | ~27 | 59 | ~1.6 KB |
| Footprints | 32 | 36 | 1.2 KB |
| Other tables (palettes, icon pointers/pals, follower pointers/pals, dex pointers, dex order, first stages, cries, type lists, pic pointers) | ~37 | 59 | ~2.2 KB |
| **Total** | | | **~154 KB** |

## Bank by bank

"Room" is free bytes plus floating (unpinned) sections in that bank, which the
linker moves out on its own when a pinned section grows.

| Data | Adds | Bank | Room | Action |
|---|---|---|---|---|
| Pics | ~100.3 KB | new | banks 120/122/123/124 have ~13–14 KB each, plus 50, 94, 113, 117… | **Add ~7–8 "Pics N" sections to `layout.link`** |
| Pic pointers (`dba` ×2) | 354 | $48, pinned with "Pics 1" | 80 | **Move a few pics out of "Pics 1"** |
| Base stats + names | 2,596 | $43 "Pokemon Data", floating | Section would be 14.9 KB; no bank has that much contiguous | **Split names into their own section.** Code already uses `BANK(BaseData)` and `BANK(PokemonNames)` separately |
| Footprints + type lists | ~1,388 | $3e "bank3E", pinned | 1,118 | **Move Footprints into their own section** (read via `BANK(Footprints)`) |
| Evos/attacks | ~3,230 | $47 | 3,571 after the refactor | See next section |
| Follower sprites | 22.7 KB | one floating section each | anywhere | Automatic |
| Follower pointers + pals | 295 | $0c "Follower", floating | 7.9 KB | Automatic |
| Mon palettes | 472 | $02 | 5.4 KB of floaters | Automatic |
| Icon pointers + menu pals | 177 | $23 | 4.7 KB of floaters | Automatic |
| Dex pointers + variant dex pointers | 177 | $11 | 5.5 KB of floaters | Automatic |
| Dex order lists ×2 | 144 | $10 | 706, plus 7.2 KB freed by the evos refactor | Fits |
| Icons | 7.6 KB | $7d "Mon Icons 3" | 13.3 KB | Fits (`GetIconBank` puts indexes ≥ Honchkrow here) |
| Dex entry text | ~6.5 KB | $74 | 6,924 | Fits with ~430 left. **Better: a new dex-entries section** |
| Bitmasks | ~1.6 KB | $79 | 1,963 | Fits, ~370 left |
| Cries | 354 | $3c | 439 | Fits, **85 left** |
| Anims/idles | ~2.1 KB | $34 | 6,060 | Fits |
| Frames | ~4 KB | $35 / $36 | 7.3 / 5.7 KB | Fits |
| First evo stages | 118 | $24 | 760 | Fits |
| `VariantBaseSpecies` | 46 | ROM0 Home | 1,375 (debug build) | Fits |
| `wPokedexCaught` / `wPokedexSeen` | +5 / +5 | WRAMX 1 | 113 | Fits |
| `wPokedexOrder` | +72 | WRAMX 5 | 2,530 | Fits |
| SRAM save | +10 | SRAM 1 | 604 | Fits; **save break** |

Tables sized `NUM_POKEMON` (dex pointers, footprints, dex order, dex flags)
only grow by the 36 new Pokémon. Variants add to `VariantBaseSpecies` and
`VariantPokedexEntries` instead.

## Evos/attacks refactor (option A)

All evos/attacks data moves into one bank so each evolution line can sit
together in source. The constraint is that `LoadDoubleIndirectPointer` reads
the data from the same bank as the pointer sub-table, so today each region's
data has to sit with its own pointer list ($10 / $12 / $14).

- One `SECTION "Evolutions and Attacks"` in bank $47 holding the three pointer
  lists (still in index order) and all the line data.
- Move "Battle Tower" ($3f3 bytes) out of bank $47 so the whole bank is free.
- Current data: 12,813 bytes. Free after the move: 3,571.
- Per new entry: 2 (pointer) + 1–6 (evolution block) + 48 (16 moves) + 1 = 52–57.
- The 59 entries plus gated evolutions added to Koffing, Cubone, Exeggcute and
  Dragonair come to about 3,230 bytes. **About 340 bytes remain** (~6 entries,
  or ~110 extra moves across existing learnsets).
- If the moveset review lengthens existing learnsets, that headroom goes fast.
  The fallback is option B: far pointers (`LoadFarIndirectPointer`, 3-byte
  entries, 7 call sites) so the data can span banks.
- File layout still undecided: three files (line split on a fixed dex-number
  cutoff, plus a legendaries file that would also hold `MEWTWO_KANTO`) or one
  file per line.
- Tools to update: `utils/trainer_lint.py`, `utils/move_level_lint.py`,
  `utils/learnset_lint.py`, `docs/regression/harness/v10_items.py`,
  `docs/v1_research/learns.py`.

### Placeholders for planned entries

The refactor lays out the planned species now, without adding them as real
species. Adding a species constant early would trip `assert_table_length` in
about 25 tables (base stats, names, cries, pics, palettes, icons, followers,
anims, frames, bitmasks, dex and others), so each would need a placeholder
row. That is the expansion itself, not the refactor.

**1. Commented stubs (no ROM cost).** Each planned entry is written into its
line, in its final position, as comments. All three lint tools ignore it:
`trainer_lint.py` and `move_level_lint.py` strip everything after `;`, and
`learnset_lint.py` only matches labels at the start of a line. When the
species lands, uncomment the block and fill in the moves.

A variant goes beside its base form:

```asm
SandslashEvosAttacks:
	...

; PLANNED: SANDSHREW_ORANGE, SANDSLASH_ORANGE
;SandshrewOrangeEvosAttacks:
;	dbww EVOLVE_ITEM, ICE_STONE, SANDSLASH_ORANGE
;	db 0 ; no more evolutions
;	db 0 ; no more level-up moves
;
;SandslashOrangeEvosAttacks:
;	db 0 ; no more evolutions
;	db 0 ; no more level-up moves
```

An existing entry that will gain a gated evolution gets the gate stubbed in
place:

```asm
KoffingEvosAttacks:
;	PLANNED: db EVOLVE_REGION, KANTO_REGION
;	PLANNED: dbbw EVOLVE_LEVEL, 35, WEEZING_KANTO
	dbbw EVOLVE_LEVEL, 35, WEEZING
	db 0 ; no more evolutions
```

An all-new line gets its whole block commented in its final spot, ordered by
dex number with the rest (the end of file 2 under the three-file layout).
Evolution levels and items not yet decided stay as `?` in the comments.

The regroup script can write the stubs from a list of planned species (name,
line, base form, evolution method), mostly taken from the Scope section above.

**2. One space reservation.** Comments don't reserve bytes, so nothing would
stop learnset growth from using the space the expansion needs. The end of the
section reserves it:

```asm
; Reserved for the planned expansion (docs/pokemon_expansion_space.md).
; Shrink by each entry's size as it lands; delete once all 59 are in.
	ds 3230
```

Bank $47 then overflows at link time as soon as learnset growth eats into the
expansion's share, and the ~340 bytes of true headroom are the only free space
left. One line to maintain, rather than a reservation per line.

## Reorganizations required

1. Evos refactor into bank $47, with Battle Tower moved out.
2. Split "Pokemon Data" into base stats and names sections.
3. Move some pics out of "Pics 1" so the pic pointers fit in bank $48.
4. Move Footprints out of bank3E.
5. Add new "Pics N" sections (and a new dex-entries section) to `layout.link`.

Everything else is handled by the linker moving floating sections. Watch
**Cries** (85 bytes left), **$79 bitmasks** (~370) and **$47 evos/attacks**
(~340) afterward.

## Blockers outside of space

- **Evolution items don't exist yet.** `constants/item_constants.asm` has no
  Ice Stone (Orange Sandshrew/Vulpix), Dawn Stone (Froslass), Reaper Cloth
  (Dusknoir) or Galarica Cuff/Wreath (Kanto Slowbro/Slowking).
- **Evolution methods.** The documented methods are level, item, happiness and
  stat, plus region/location gates. Froslass (female only) and Pancham (Dark
  type in party) need new methods or a substitute.
- **Moves.** Signature moves for these lines haven't been checked against
  `constants/move_constants.asm`.
- **Indexes shift.** New Pokémon go before `VARIANTS_START`, so every variant
  index moves. Saves break, consistent with the fresh-save release policy.
- **How `MEWTWO_KANTO` is obtained** is undecided. Since it isn't an
  evolution, it needs its own encounter or event.
