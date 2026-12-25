# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Default branch: `core`

## Build

The build requires **rgbds 1.0.0** (`rgbasm`, `rgblink`, `rgbfix`, `rgbgfx`). To use a local rgbds version: `make RGBDS=rgbds-1.0.0/`

## Optimizer / Pre-PR Workflow

Per `AGENTS.md`, before making changes and before submitting a PR:

```bash
# Snapshot current warnings (never commit this file).
# Section order varies between runs and line numbers shift with edits,
# so keep only the ::error lines, drop line numbers, and sort.
python3 utils/optimize.py | grep '^::error' | sed 's/,line=[0-9]*//' | sort > .opt.old
test -s .opt.old || echo "baseline empty: optimizer did not run"

# Make changes, then build
make -j"$(nproc)"

# Show warnings your changes introduced (no output = OK)
python3 utils/optimize.py | grep '^::error' | sed 's/,line=[0-9]*//' | sort > .opt.new
comm -13 .opt.old .opt.new

# Delete temp files before committing
rm -f .opt.old .opt.new
```

PRs must not introduce new `optimize.py` warnings. All `jmp`→`jr` warnings must be resolved, except for jumps from one `SECTION` to another: leave those as `jmp`, since the linker may only have placed them close together by coincidence.

## Code Architecture

### 16-Bit Index System

CSE uses extended 16-bit indexes for Pokemon, Moves, and Items (beyond the 8-bit limit of vanilla). Always use the provided helpers — never access conversion tables directly:

| Helper | Input | Output | Clobbers |
|--------|-------|--------|----------|
| `GetPokemonIndexFromID` | `a` | `hl` | `a` |
| `GetPokemonIDFromIndex` | `hl` | `a` | `hl` |
| `GetMoveIndexFromID` | `a` | `hl` | `a` |
| `GetMoveIDFromIndex` | `hl` | `a` | `hl` |
| `GetItemIndexFromID` | `a` | `hl` | `a` |
| `GetItemIDFromIndex` | `hl` | `a` | `hl` |

### Debug Build

Use `IF DEF(_DEBUG)` / `ENDC` guards for debug-only code.

## Style

- **Tabs for indentation, spaces for alignment** (unless existing code uses different style)
- Follow [pret/pokecrystal STYLE.md](https://github.com/pret/pokecrystal/blob/master/STYLE.md)
- Use `jmp` macro (not raw `jp`); replace with `jr` when target is within ±128 bytes (the `jmp` macro warns `jp can be jr` at build time), unless the jump crosses into another `SECTION`
- Scripting macros are defined in `macros/scripts/` — use these for map events, text, movement, battle animations, etc.
- **Map text line limit: 18 tiles maximum** per `text`/`line`/`cont`/`para` string. Most characters are one tile, but some tokens print wider (`#` is 4, `<PLAYER>` is 7). After editing dialogue, run `python3 utils/dialogue_lint.py --changed core` and fix any errors it reports.

## External References

The pret/pokecrystal wiki tutorial index is in `.claude/skills/pokecrystal-wiki/SKILL.md`. Read it when implementing a feature a wiki tutorial may cover.
