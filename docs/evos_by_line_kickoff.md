# Evos/attacks by line: kickoff prompt

Paste the prompt below into a fresh session to start branch 102. Background and
numbers are in `docs/pokemon_expansion_space.md`.

````
Start the evos/attacks refactor on a new branch `102-evos-by-line` off core.
Read docs/pokemon_expansion_space.md first, especially the "Evos/attacks
refactor (option A)" and "Placeholders for planned entries" sections.

Goal: reorganize data/pokemon/evos_attacks_{kanto,johto,extra}.asm so each
evolution line sits together in source (today the Magmar line is split across
three files: Magby in johto, Magmar in kanto, Magmortar in extra).

Decisions already made:
- Option A: all evos/attacks data goes into ONE section in bank $47. The
  constraint: LoadDoubleIndirectPointer reads the data from the same bank as
  the pointer sub-table, so the data can only regroup if everything shares a
  bank. No engine code changes.
- Move SECTION "Battle Tower" (main.asm, pinned to ROMX $47 in layout.link,
  $3f3 bytes) to another bank with room, so all of $47 is free.
- Remove the "Evolutions and Attacks Pointers" / "1" / "2" entries from
  layout.link (banks $10 and $12). Section 3 was never pinned.
- The three EvosAttacksPointers1/2/3 `dw` lists stay in index order; only the
  data blocks move. Keep the indirect_table / indirect_entries setup in
  data/pokemon/evos_attacks.asm.
- Within a line, order entries by evolution stage. Order lines by the lowest
  dex number in the line.
- Placeholders: write every planned species/variant from the doc's Scope list
  (36 new Pokémon + 23 variants, including MEWTWO_KANTO) as COMMENTED stubs at
  its final position. Planned gated evolutions on existing entries (Koffing,
  Cubone, Exeggcute, Dragonair, plus the Orange/Kanto bases) are commented
  lines in place. Unknown levels/items stay as `?`. Then add one
  `ds 3230` reservation at the end of the section (comment points to the doc).
- Do NOT add any new species constants; that trips assert_table_length in ~25
  tables.

Open decision — ask me before writing files: file layout. Leading option is
three files: lines 1 and lines 2 split on a fixed lowest-dex-number cutoff
(pick the cutoff so they're roughly even, then never move it), plus a
legendaries file (Articuno, Zapdos, Moltres, Mewtwo, Mew, Raikou, Entei,
Suicune, Lugia, Ho-Oh, Celebi, Unown; MEWTWO_KANTO stub goes here). The
alternative is one file per line in data/pokemon/evos_attacks/.

Method:
1. Make a baseline build of current core in a scratchpad worktree (not git
   stash; I commit from my IDE mid-session). Run
   `python utils/optimize.py > .opt.old` first.
2. Write the regroup as a Python script (in the scratchpad, not the repo):
   parse each `XEvosAttacks:` block with its comments, build lines from the
   evolution targets, and emit the new files plus stubs. Watch the cross-file
   and branched lines: Pichu→Pikachu→Raichu/Raichu-Orange, Corsola /
   Corsola-Kanto→Cursola, Eevee (8 branches), Tyrogue, Poliwag/Politoed,
   Oddish/Bellossom, Slowpoke/Slowking, Onix/Steelix, Scyther/Scizor,
   Seadra/Kingdra, Gligar/Gliscor, Dragonair→Dragonite/Dragonite-Kanto.
   Variant blocks go beside their base form.
3. Update the tools that read these files: utils/trainer_lint.py and
   utils/move_level_lint.py (EVOS_FILES; they collect `dw` lines in file
   order, so the pointer lists must be read first), utils/learnset_lint.py,
   docs/regression/harness/v10_items.py, docs/v1_research/learns.py, and
   check utils/line_moves.py.
4. Verify:
   - `make -j"$(nproc)"` and `make crystal_debug` both build.
   - Using the baseline and new .sym files plus ROMs, compare every species'
     evos+learnset bytes: all must match exactly (addresses will differ, so
     the ROM won't be byte-identical).
   - trainer_lint.py, move_level_lint.py and learnset_lint.py report the same
     as baseline.
   - optimize.py diff shows no new warnings.
   - The .map shows $47 holding only the evos section with about 340 bytes
     free after the reservation.
5. Commit in logical steps (Battle Tower move; regroup; tools; stubs +
   reservation). Short source comments, rationale in commit messages. Stage
   only the intended files; never `git add -A`.

Don't merge. Stop and report when verification passes.
````
