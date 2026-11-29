# Pokémon Expansion: Space and Bank Plan

Planning notes from 2026-11-28. Figures come from `crystal_eclipse.map` at
`c2059113c` (core). Reorganizations 1–4 are done (see
[Reorganizations required](#reorganizations-required)); no new species have
been added yet.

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
| Pics | ~100.3 KB | new | banks 120/122/123/124 have ~13–14 KB each, plus 50, 94, 113, 117… | **Add ~7–8 "Pics N" sections to `layout.link`**. "Pics 22" already exists in $78 (Typhlosion's front pic; ~13 KB free) |
| Pic pointers (`dba` ×2) | 354 | $48, pinned with "Pics 1" | 1,012 | **Done:** Typhlosion's front pic moved to "Pics 22" ($78) |
| Base stats + names | 2,596 | "Pokemon Base Data" + "Pokemon Names", both floating | Base data grows to ~11.4 KB, names to ~3.4 KB | **Done:** split into two sections |
| Footprints + type lists | ~1,388 | Footprints: own floating section; type lists: $3e "bank3E", pinned | bank3E: 9,950 | **Done:** Footprints moved out of bank3E |
| Evos/attacks | ~3,230 | $47 | Reserved by `ds 3230`; 356 free after it | **Done**, see next section |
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
- File layout: `evos_attacks_pointers.asm` (the three lists),
  `evos_attacks_lines1.asm` (lines whose lowest dex number is below 116),
  `evos_attacks_lines2.asm` (116 and up, then the new lines) and
  `evos_attacks_legendaries.asm` (also holds the `MEWTWO_KANTO` stub). The
  cutoff is fixed.
- Done 2026-11-28 (merged `54b636e52`). The top-level `EvosAttacksPointers`
  table stayed in its own floating section, so $47 has 356 bytes free after the
  reservation rather than ~340.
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

1. ~~Evos refactor into bank $47, with Battle Tower moved out.~~ Done,
   `54b636e52`.
2. ~~Split "Pokemon Data" into base stats and names sections.~~ Done,
   `021b9d701`.
3. ~~Move some pics out of "Pics 1" so the pic pointers fit in bank $48.~~
   Done, `efdc75f12`.
4. ~~Move Footprints out of bank3E.~~ Done, `ac972b964`.
5. Add new "Pics N" sections (and a new dex-entries section) to `layout.link`.

Everything else is handled by the linker moving floating sections. Watch
**Cries** (85 bytes left), **$79 bitmasks** (~370) and **$47 evos/attacks**
(356) afterward.

## Art sources

Surveyed 2026-11-28 in five sibling repos, all pulled to their latest
`origin` first: `../polishedcrystal` (PC), `../chattycrystal` (Chatty),
`../PokemonAmbrosia` (Ambr), `../JohtoLegends` (JL), `../pokewilds` (Wilds),
and `../polishedcoral` (Coral). Coral was 747 commits behind; its local edit to
`data/moves/moves.asm` is shelved in `git stash` ("shelved before pull
2026-11-28") and the checkout fast-forwarded to `872d185b5`.
Eclipse's own `gfx/` has no pre-drawn art for any of these (only
`dragonite_kanto`).

### Formats

All five use pokecrystal-style art, so it maps onto Eclipse's files:

| Piece | Eclipse | Sources |
|---|---|---|
| Front | `gfx/pokemon/<n>/front.png`, animation frames stacked vertically, plus `anim.asm`, `anim_idle.asm`, `frames.asm`, `bitmask.asm` | PC, Chatty, JL and Wilds have the same layout, animations included. **Ambr fronts are a single 56×56 frame with no animation data**, so they'd need a one-frame animation. |
| Back | `back.png`, 48×48 | Same everywhere |
| Coral (all pieces) | — | **No PNGs committed.** Pics are `front.2bpp` / `back.2bpp` plus the old `frames.asm` + `bitmask.asm` tile-patch format, and icons are 128-byte `.2bpp` (same 16×32 size). Using them needs a small conversion script: decode the 2bpp, apply each frame's tile patches to the base pic, and stack the frames into a `front.png`. |
| Icon | `gfx/icons/<n>.png`, 16×32, 4 colours | PC and JL have the same format. Chatty only has generic category icons (fox, bug…); Ambr has none for these species. |
| Follower | `gfx/following/<n>.png`, 16×96 (6 frames stacked), greyscaled. The existing sheets came from MysticCrystal. | **Ambr `gfx/followers/<n>.png` has the same 16×96 shape.** Wilds `overworld.png` is 96×16 (the same 6 frames side by side), which Ambr's README says it converted its followers from. Some Wilds sheets use 8–12 colours and need reducing to 4. |
| Footprint | `gfx/footprints/<n>.png` (only the 36 new species need one) | Chatty and JL |

### New Pokémon

`F6` = front with 6 animation frames; `—` = nothing found.

| Species | Battle pics (front/back) | Icon | Follower | Footprint |
|---|---|---|---|---|
| Wingull | Chatty F6 / Wilds F6 / Coral F6 | Coral | Wilds | Chatty |
| Pelipper | Chatty F4 / Wilds F4 / Coral F4 | Coral | Wilds | Chatty |
| Snorunt | JL F5 / Chatty / Wilds / Coral F7 | JL, Coral | Wilds | JL, Chatty |
| Glalie | JL F5 / Wilds / Coral F4 | JL, Coral | Wilds | — |
| Froslass | JL F6 / Chatty / Wilds / Coral | JL, Coral | Wilds | Chatty |
| Shroomish | JL F8 / Wilds F4 / Coral F4 | JL, Coral | Ambr | JL |
| Breloom | JL F8 / Wilds F8 / Coral F6 | JL, Coral | Ambr | JL |
| Corphish | Wilds F3 | — | Wilds | — |
| Crawdaunt | Wilds F5 | — | Wilds | — |
| Aron | JL F5 / Chatty / Wilds / Coral | JL, Coral | Wilds | JL, Chatty |
| Lairon | JL F8 / Chatty / Wilds / Coral | JL, Coral | Wilds | JL, Chatty |
| Aggron | JL F5 / Chatty / Wilds F6 / Coral F5 | JL, Coral | Wilds | JL, Chatty |
| Duskull | JL F6 / Chatty / Wilds | JL | Wilds | Chatty |
| Dusclops | JL F4 / Chatty / Wilds | JL | Wilds | JL, Chatty |
| Dusknoir | JL F9 / Chatty / Wilds | JL | Wilds | Chatty |
| Gible | JL F6 / Wilds | JL | Ambr | JL |
| Gabite | JL F7 / Wilds | JL | Ambr | JL |
| Garchomp | JL F5 / Wilds | JL | Ambr | JL |
| Pancham | **—** | — | Wilds (8 colours) | — |
| Pangoro | **—** | — | Wilds (8 colours) | — |
| Larvesta | Wilds F7 / Coral F7 | Coral | Ambr | — |
| Volcarona | Wilds F6 / Coral F6 | Coral | Ambr | — |
| Sandile | Chatty F7 / Wilds F12 | — | Wilds | Chatty |
| Krokorok | Chatty F13 / Wilds F12 | — | Wilds | Chatty |
| Krookodile | Chatty F10 / Wilds F12 | — | Wilds | Chatty |
| Pawniard | Wilds F6 | — | Ambr | — |
| Bisharp | Wilds F6 | — | Ambr | — |
| Skrelp | **—** | — | — | — |
| Dragalge | **—** | — | — | — |
| Frillish | **—** | — | — | — |
| Jellicent | **—** | — | — | — |
| Joltik | Wilds F4 / Coral F4 | Coral | Ambr | — |
| Galvantula | Wilds F5 / Coral F4 | Coral | Ambr | — |
| Turtonator | **—** | — | — | — |
| Croagunk | JL F8 / Chatty / Coral F4 | JL, Coral | Wilds | JL, Chatty |
| Toxicroak | JL F5 / Chatty / Coral F5 | JL, Coral | — | JL, Chatty |

Where JL, Chatty and Wilds share a frame count they are probably the same
sprite (many trace back to Pokémon Prism). Compare them before picking.

### Variants

PC has all of the official forms below; JL's copies mostly match PC's frame
counts, with alternate animations for Orange Sandshrew (F6), Grimer (F5),
Muk (F7), Marowak (F7) and Kanto Weezing (F8).

| Variant | Official form | Battle pics + icon | Follower |
|---|---|---|---|
| Sandshrew / Sandslash-Orange | Alolan | PC, JL | — |
| Vulpix-Orange | Alolan | PC, JL | — |
| Ninetales-Orange | Alolan | PC, JL | Ambr |
| Geodude / Graveler / Golem-Orange | Alolan | PC, JL | — |
| Grimer / Muk-Orange | Alolan | PC, JL, Coral (Wilds also has pics) | Wilds; Coral has a Grimer overworld sprite |
| Exeggutor-Orange | Alolan | PC, JL, Coral | Wilds has a 96×48 sheet (tall); doesn't fit 16×16 |
| Marowak-Orange | Alolan | PC, JL, Coral | Wilds |
| Growlithe-Orange | Hisuian | PC, JL | Wilds |
| Arcanine-Orange | Hisuian | PC, JL | — |
| Voltorb / Electrode-Orange | Hisuian | PC, JL | Wilds |
| Dragonite-Orange | none (Eclipse original) | **—** | — |
| Ponyta / Rapidash-Kanto | Galarian | PC, JL | Wilds (12 colours) |
| Slowpoke / Slowbro / Slowking-Kanto | Galarian | PC, JL | — |
| Weezing-Kanto | Galarian | PC, JL | — |
| Mewtwo-Kanto | Armored Mewtwo | PC only (F6) | — |

PC and JL name these `<base>_alolan` / `_galarian` / `_hisuian` /
`mewtwo_armored` and `<base>_a` / `_g` / `_h`.

### Gaps (need new art)

- **Battle pics:** Skrelp, Dragalge, Frillish, Jellicent, Turtonator, Pancham,
  Pangoro, Dragonite-Orange.
- **Icons (14):** Corphish, Crawdaunt, Pancham, Pangoro, Sandile, Krokorok,
  Krookodile, Pawniard, Bisharp, Skrelp, Dragalge, Frillish, Jellicent,
  Turtonator, plus Dragonite-Orange.
- **Followers:** the 5 species with no art at all, Toxicroak, Dragonite-Orange,
  and 13 variants (Sandshrew/Sandslash, Vulpix, the Geodude line, Exeggutor,
  Arcanine, the Slowpoke line, Weezing, Mewtwo). Until drawn they can borrow
  their base form's sheet, as Dragonite-Kanto does today.
- **Footprints:** Glalie, Corphish, Crawdaunt, Pancham, Pangoro, Larvesta,
  Volcarona, Pawniard, Bisharp, Skrelp, Dragalge, Frillish, Jellicent, Joltik,
  Galvantula, Turtonator.

- **Dragonite-Kanto (already in the game, outside the 59):** still reuses
  Dragonite's pics, animation, frames, bitmasks and follower sheet; only its
  palette and icon are its own. It's an Eclipse original, so no repo has art
  for it. Own art adds roughly 2.2 KB (pics, anims, follower) beyond the totals
  above.

Other hacks in `../` (e.g. MysticCrystal) weren't searched and
may fill some gaps.

### Credits

Borrowed art needs crediting. PC lists artists per sprite in `CREDITS.md`
(e.g. Gmerc for Alolan Exeggutor, Dave.K for Alolan Marowak, Scarlax for
Galarian Rapidash); JL in `credits.md` (e.g. Avoman for Galarian Slowpoke,
trainerlass for Galarian Slowbro). Wilds keeps a per-species `credits.txt`,
some reading "prism team" and many empty. Ambr credits its followers to
PokeWilds, the Prism team and Megaman-Omega. Coral's `CREDITS.txt` credits
artists generally (AhabsArtwork, LuigiTKO, Chamber, Soloo993, EeVeeEe,
Pokémon Wilds), not per sprite. Chatty has no art credits.
Record the source and artist for each sprite when it's imported.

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
