# ROM0 moves, `$0f` and `$24` batch: handoff

Paused 2026-12-30 because the test runs overheat the laptop. The code is written and builds.
Testing is unfinished, so the code is shelved on the local branch `rom0-0f-24`, **not in `core`**.

## Where things stand

| Batch | Commit | ROM0 saved |
|---|---|---|
| `$05` routines and dead code | `116015ffa` (pushed) | 545 B |
| `$09`, `$01`, `$41` routines | `3844550b0` (pushed) | 399 B |
| `$0f`, `$24` routines | shelved on `rom0-0f-24` | 151 B |

ROM0 free with this batch: 1,898 B debug, 1,927 B release (before it: 1,747 / 1,776).

## What moved

| Routine | From | To | Bank |
|---|---|---|---|
| `PrintWinLossText` | `home/trainers.asm` | `engine/battle/core.asm` | `$0f` |
| `TerminateExpBarSound` | `home/audio.asm` | `engine/battle/core.asm` | `$0f` |
| `HideSprites` | `home/clear_sprites.asm` | `engine/battle/core.asm` | `$0f` |
| `PlayStereoCry` | `home/pokemon.asm` | `engine/battle/core.asm` | `$0f` |
| `InitTimeOfDay`, `InitDayOfWeek` | `home/time.asm` | `engine/rtc/timeset.asm` | `$24` |
| `ClearVBank1` | `home/palettes.asm` | `engine/pokegear/pokegear.asm` | `$24` |
| `CheckStandingOnEntrance` | `home/map_objects.asm` | `engine/phone/phone.asm` | `$24` |

- No call site changed. All callers are in the sections pinned to those banks, except Fly's
  `callasm HideSprites` in `engine/events/overworld.asm`, which carries its own bank.
- `docs/m4_weather_implementation_context.md` has a one-line fix for where `HideSprites` lives.

## Verified

- Both ROMs build with no warnings; `optimize.py` shows no new warnings.
- All eight routines are byte-identical to the old ROM apart from relocated addresses.
- Old and new ROMs give the same results for: both clock routines, `CheckStandingOnEntrance` on
  all 256 collision values, `HideSprites`, opening and closing the Pokégear (`ClearVBank1` is
  reached), and the overworld phone check being reached.
- 9 of 159 regression jobs passed before the run was stopped, all `battle_moves` tests. None failed.

## Not verified

- `PrintWinLossText` and `PlayStereoCry` have not been seen running. `TerminateExpBarSound` was
  reached in both ROMs, but no scripted trainer battle has run to the end.
- The other 150 regression jobs.
- By eye and ear: trainer win and loss text, EXP bar sound, cries in battle, the Fly animation,
  the Pokégear, and the new-game clock prompts.

### The scripted battle

The first `AttributeError` was `.hex()` on a list; that is fixed. The battle then ran out of its
12,000-frame limit in both ROMs, so "same result" meant nothing. Cause: `start_battle` lowers
Mewtwo to level 20 but leaves its level 100 EXP, so one KO levels it up 80 times, at about 175
frames each. The saved script now sets EXP to 10,000 (level 20, `GROWTH_SLOW`).
**That fix has not been run**, and the loss case may need its own fix.

## Files

- `docs/regression/rom0_moves/compare_old_new.py`: old/new comparison.
- `docs/regression/rom0_moves/run_regression.py`: resumable regression run. The version saved
  here has only been syntax-checked.
- `../rom0_moves_run/` (outside the repo, survives a reboot): `old/` is the debug ROM built from
  `3844550b0`; `regression.jsonl` lists passed jobs, already holding the 9 above.

The saved passes count only for the same ROM (new debug ROM md5
`9de8e14a48242bd4d1fa9115339db34e`). Any code change starts the regression list over.

To rebuild the old ROM, run `git archive 3844550b0` into an empty folder, `make` there, and copy
`crystal_eclipse_debug.{gbc,sym,map}` into `../rom0_moves_run/old/`.

## Heat

- The laptop powers off at 100°C. 11 emulators reached 97°C. 5 workers held at 92-93°C, but only
  because the guard kept pausing them (41 pauses in the short partial run).
- The guard in `docs/regression/harness/gb.py` pauses at 92°C and resumes at 78°C. Leave it on.
  `CE_THERMAL_PAUSE` and `CE_THERMAL_RESUME` adjust it.
- Turning turbo off helps most. It needs a real terminal and resets on reboot:
  `echo 1 | sudo tee /sys/devices/system/cpu/intel_pstate/no_turbo`

## To resume

1. Set up cooling, and turn turbo off if possible.
2. `git switch rom0-0f-24`. It holds one commit: the 11 `.asm` files and the weather doc. If
   `core` has moved on, rebase the branch onto it; the ROM then changes, so rebuild the old ROM
   from the new `core` too and start the regression list over. Run `make -j"$(nproc)"`, and if
   `core` had not moved, check the md5 above.
3. Run the comparison, one ROM at a time:
   ```bash
   python3 docs/regression/rom0_moves/compare_old_new.py old > ../rom0_moves_run/c.old
   python3 docs/regression/rom0_moves/compare_old_new.py new > ../rom0_moves_run/c.new
   diff <(sed 's/^old //' ../rom0_moves_run/c.old) <(sed 's/^new //' ../rom0_moves_run/c.new)
   ```
   Besides no differences, both battle lines need a result that isn't `None`, and
   `PrintWinLossText` and `PlayStereoCry` in the list of routines reached.
4. Run the regression. Start with 1 worker and raise it only while the guard stays quiet. It can
   be stopped and restarted; passed jobs are skipped:
   ```bash
   python3 docs/regression/rom0_moves/run_regression.py 1
   ```
   Some `v10_battle` tests may skip or error because they want older ROMs that aren't here
   (`battle_ab_*`). Check any failure against the old ROM before blaming this batch.
5. Check the by-eye list, reword the branch's WIP commit message, then merge it into `core`. The
   message already credits `rom0_report.py` by Aaron (aaronjeter), from Low Budget Crystal.

## What is left in ROM0 after this

About 344 B in 24 small routines across 13 banks, the largest being `$02` (48 B), `$33` (45 B)
and `$13` (35 B). Leave these where they are:

- The map-loading routines the report lists under `$05` (387 B): most run while a map's data bank
  is paged in.
- The `$0d` battle party helpers and `ResetDamage` (64 B): `$0d` has 57 B of room.
- `SimpleMultiply`: one caller is in `$09` only by linker chance.
