# Letter log: initial notes

**Status:** design notes, nothing built. Written 2026-12-30 against `core` at `7a9b9ca47`.
**Target:** v1.2, the last planned Eclipse feature. Players beta test the idea here before the next hack uses it.
**Background:** `docs/MAIL_SYSTEM_IDEAS_CONTEXT.md` (the brainstorm). This file replaces its open questions 1, 2, 3 and 5.

## Goal

Characters send the player letters at story moments, and the player can reread them to remember what to do next.
It is not meant to be a permanent or complete quest log like those in other games. That is accepted, not a gap to fix.

## Recommended approach

Keep story letters in ROM as a table, and work out which ones the player has from flags. The mail designs supply the look.

| Field | Example |
|---|---|
| Mail design | `EON_MAIL` |
| Sender | LANCE |
| Text | Far pointer, one or more pages |
| Received flag | `EVENT_LANCE_CALLED_ROUTE_2` |
| Done flag (optional) | Hides or marks the letter |

**Why not real mail:** a real letter holds 32 characters (two lines of 16), and the PC mailbox holds 10, shared with the player's own mail. Lance's phone message is about 20 lines. If a letter can be cut to 32 characters, `GiveSamuelsMail` shows real mail works, so this is a trade-off, not a rule.

**Also gained:** the letters themselves need no save space, and existing flags let some letters appear in v1.1 saves.

## What exists

| Piece | Where | Notes |
|---|---|---|
| Scripted letter | `GiveSamuelsMail`, `engine/events/specials.asm` | Writes a prefilled letter to the PC mailbox, then opens it |
| Dragonite delivery | `KurtSamuelsMailScript`, `maps/KurtsHouse.asm` | Movement, cry and follower handling to copy. `SPRITE_DRAGONITE` exists |
| Mail viewer | `ReadAnyMail`, `engine/pokemon/mail_2.asm` (section `bank2E`) | Ten designs in `MailGFXPointers`. Reads the letter struct from SRAM, one page only |
| Mail palettes | `LoadMailPalettes`, `engine/gfx/color.asm` | Selected by mail index |
| Mailbox menu | `MailboxPC`, `engine/pokemon/mail.asm` | A scrolling list of senders. A model for the letter list |
| Lance's call | `Route2LanceCallback`, `maps/Route2.asm`; `engine/phone/scripts/lance.asm`; `data/phone/text/lance.asm` | Triggers on **Route 2**, not Route 3 as the brainstorm says |

## First set of letters

| # | Letter | Received | Done | To settle |
|---|---|---|---|---|
| 1 | Elm to Mr. Pokémon | `EVENT_GOT_A_POKEMON_FROM_ELM` | `EVENT_GOT_MYSTERY_EGG_FROM_MR_POKEMON` | It's addressed to someone else: can the player read it? Is it handed over? |
| 2 | Lance: go to Mt. Moon | `EVENT_LANCE_CALLED_ROUTE_2` | `EVENT_BEAT_RIVAL_IN_MT_MOON` or `EVENT_CLEARED_CERULEAN_CAVE` | Does Dragonite replace the call? If so, set the flag in the new scene |
| 3 | Elm: come for the S.S.TICKET | `ENGINE_RISINGBADGE` (an engine flag) | `EVENT_GOT_SS_TICKET_FROM_ELM` | Does it replace or follow the phone call? |
| 4 | Samuel | `EVENT_GOT_SAMUELS_MAIL` | Not chosen | Move to the log or leave as real mail? v1.1 saves may already hold the real letter |
| 5 | League, at 16 badges | No flag yet | `EVENT_BEAT_ELITE_FOUR` | Needs a trigger. The Victory Road gate reads `VAR_BADGES` |

Letter 3 means the table needs to accept engine flags, or that letter needs its own event flag. There are 203 unused event slots after `EVENT_GOT_SURF_PIKACHU` (before `const_next 600`).

## Opening the log

1. **Key item, such as a MAIL CASE** (recommended): readable anywhere. See the space problem below.
2. **The PC**, beside the mailbox: least new interface, but the player must find a PC.

**Key item space:** there are already 25 key items (`BICYCLE` to `ORANGE_PASS`) and `MAX_KEY_ITEMS` is 25. A 26th fits only if the player can never hold all of them at once. Work that out first. Raising the limit grows `wKeyItems` in saved WRAM and shifts the save layout. shasocastris accepts save breaks, but v1.1 beta testers would then have to start over, so decide on purpose.

An existing save also needs a way to receive the item, since its early scenes have already run.

## Decisions for shasocastris

1. ROM letter log as above, or short real mail in the PC mailbox?
2. Key item or PC?
3. Does a finished letter disappear, get a mark, or just stay?
4. Do letters replace the Lance and Elm phone calls, or back them up?
5. Must v1.1 saves carry over to v1.2?
6. Is the five-letter set right, and who writes the text?

## Constraints

- **ROM0:** put new code in ROMX. ROM0 is the tightest space.
- **Item IDs:** mail types are 16-bit item indexes. Convert with `GetItemIDFromIndex`, and never save an 8-bit ID where the garbage collector can't see it.
- **SRAM:** `ReadAnyMail` opens and closes SRAM around the struct. A ROM letter needs its own entry point, not a pretend SRAM pointer.
- **Text area:** the ten designs differ. Measure the free rows in each before setting a page size, and start with one or two designs.
- **`PORTRAITMAIL`** draws a species, so it needs one supplied.
- **Dialogue:** 18 tiles per line, checked with `utils/dialogue_lint.py`. The viewer may need less.

## Suggested order

1. Settle the decisions and the key item count.
2. Letter table, flag check and viewer, with one test letter.
3. List menu and the way to open it.
4. The five letters and their scenes, with Lance's Dragonite last, since it is the largest scene.
5. SameBoy tests: empty list, one letter, all letters, multi-page, every design used, and a v1.1 save if saves must carry over. Use one worker; the laptop overheats.

## Not in v1.2

Delivery errands, found notes, clue mail, crafting with mail, and the brainstorm's exotic ideas. Keep them for the next hack.
