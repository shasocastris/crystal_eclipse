# Context: Giving the *MAIL items a purpose (ideas only, no code yet)

Project: pokecrystal-based ROM hack (RGBDS / Game Boy assembly, MBC3).
Status of this document: older brainstorm, kept for its unused ideas. Ideas 1 and 3 were since built for v1.2 as the ten story letters; `docs/designs/mail_letter_log.md` is current and wins where they differ. Nothing else here has been implemented. Do not write code from this document unless the user asks; the conversation it came from was explicitly "strictly for ideas."

## The problem
The ten mail items (FLOWER_MAIL, SURF_MAIL, LITEBLUEMAIL, PORTRAITMAIL, LOVELY_MAIL, EON_MAIL, MORPH_MAIL, BLUESKY_MAIL, MUSIC_MAIL, MIRAGE_MAIL) are almost purely cosmetic. The only functional use in the hack is EON_MAIL being traded to an NPC for a Revive. The user wants real uses for the mail system.

## What the repo shows (verified by reading files)
- `data/items/attributes.asm`: every mail item is price 50, `HELD_NONE`, param 0, `CANT_SELECT`, pocket ITEM, `ITEMMENU_NOUSE` for both menus. They are inert.
- `data/items/mail_items.asm`: `MailItems` is a -1-terminated list of the ten items.
- `constants/item_constants.asm`: mail items sit at 006F to 0078 in the ITEM pocket, between GORGEOUS_BOX and POISON_GUARD.
- `constants/item_data_constants.asm`: `MAIL_LINE_LENGTH = $10`, `MAIL_MSG_LENGTH = $20` (two 16-char lines), `MAILBOX_CAPACITY = 10` (12 since v1.2), `MAIL_STRUCT_LENGTH = $2f`, `MAIL_STRUCT_LENGTH_JP = $2a`, and `MAIL_LANG_*` constants.
- Engine already treats mail as special via `ItemIsMail` (called with `farcall`): `engine/battle/move_effects/thief.asm` (cannot steal mail) and `engine/events/daycare.asm` (cannot deposit a mon holding mail).
- `macros/scripts/events.asm` defines a `checkpokemail` script command.
- `data/text/common_2.asm` holds the existing mail UI strings (remove-mail prompts, "MAIL detached", "Send the removed MAIL to your PC?", "Your PC's MAILBOX is full.", "The MAIL was sent to your PC.", "Can't place MAIL in storage.").
- Marts: FLOWER_MAIL is sold in Violet and Goldenrod 2F2; there is also a flower shop mart.
- `maps/MountMoon.asm`: a rival scene sits just inside the Route 3 entrance (warp 15,33 to ROUTE_3; rival object at 15,28; gated by `EVENT_MT_MOON_RIVAL`). His dialogue mentions Lance's "special medicine" and Lance's advice, so Lance has already contacted the rival.

Not yet seen (needed before any implementation): the mail display/read code (likely `engine/pokemon/mail*.asm`), the code that sends detached mail to the PC mailbox, mailbox WRAM/SRAM layout, `maps/Route3.asm`, and the phone code that currently delivers Lance's Route 3 call.

## Ideas the user liked or is actively pursuing

### 1. Elm's letter held by the starter (strongest, most concrete)
The player's starter holds mail from Elm addressed to Mr. Pokemon, possibly about newly discovered evolutions. Purpose: establish mail as real in-world infrastructure from the first minutes, and seed later uses. Open design questions (user said details can wait): which mail type; whether Mr. Pokemon reads part of it aloud (chance to seed lore); whether Elm calls back to it afterward.

### 2. Dragonite mail delivery replacing Lance's Route 3 phone call
Currently the player gets a phone call from Lance on reaching Route 3. Proposed: a Dragonite lands and delivers a letter from Lance asking the player to come to Mt. Moon. Fits the existing Mt. Moon rival scene. The letter can mention that the rival was asked to meet the player there. Constraint: giving a mail item cannot carry a custom message, since messages live in the attached-mail struct. Options: (a) text-only splash with no item; (b) splash plus a blank keepsake item; (c) point the mail display routine at ROM-side data (needs engine work).

### 3. Splash the letter, then file a copy in the PC mailbox
Flow: show the letter text, then quietly add a prefilled entry to the PC mailbox so the player can re-read it. The engine already has a "send removed mail to PC" flow and texts. Constraints: only 32 characters per message (use a long splash version plus a short keepsake summary, or split across mails); only 10 slots (handle full mailbox, maybe reserve a slot); players may be able to delete entries; the struct likely has author/species/type fields that would need to be filled sensibly. Payoff: the PC mailbox becomes a quest log and avoids the frustration of one-time clues.

### 4. Commenter feedback from another romhacker (user shared this)
- The mail item has little value, but the mail display routine is a reusable themed text viewer; use the function rather than the item.
- Let players find notes in the wild (Headbutt trees, overworld interactions, wild mons carrying notes) using template messages like "There is a secret X at Y town!" or "If you DIG at X it may lead you to Y!" filled from a table of IDs.
- Looker mission mail that "self-destructs" after reading so the player must remember the clue. Risk: frustration. Compromise: Looker repeats the key line if asked again, or the clue is stored somewhere.
- Mail theme can signal clue category (SURF_MAIL for water secrets, FLOWER_MAIL for hidden groves, MORPH_MAIL for variant-species tips).

## Brainstormed idea bank (user said they will revisit)

Straightforward uses (script-side, low engine cost)
- NPC delivery errands using `checkpokemail`; mail type matched to NPC theme.
- Mail as a crafting ingredient alongside Kurt-style crafter NPCs.
- Mail held by the lead mon gates a special wild encounter or lowers encounter rates by theme.
- EON_MAIL as a recognition token for a faction or fortress NPC (beyond the existing Revive trade).
- MORPH_MAIL tied to regional-variant research NPCs.

Mail as world-building (pre-existing letters found in the world)
- Jasmine's unsent letters about Amphy; Lance's field reports at Lake of Rage; a Mahogany shopkeeper's homesick letter; Kurt's granddaughter corresponding with Bill; a Rocket grunt's unsent letter to his mother; Silver's unfinished three-word letter; the Day Care couple's old love letter; Pryce's locked bundle of old letters; charred Burned Tower correspondence dated before the fire; Elm's never-sent letter to the player that unlocks after the eighth badge.
- Through-line: mail as evidence that time passed before the player arrived. Rival could leave a trail of letters to find.

Exotic mechanics (high concept, mostly unvetted for feasibility)
- Oracle NPC echoing the player's written message; Cursed Mail that drains happiness until delivered; Postal Ghost reading the PC mailbox; Time Capsule letter returned late in the game; Confessional NPC that reacts only to mail type; Rocket propaganda using the player's message; mail type biasing egg traits at the Day Care; Dead Drop NPC network that responds only to mail-holding mons.
- Séance (scrambled reply to a message), Infectious Correspondence (a letter the player did not write appears in the mailbox), Last Will (blackout deletes the held message), territorial-marking mail, a Stalker NPC, a timed Chain Letter, a message-length-based trade, a hidden counter that changes the world as letters accumulate, and a multi-mail secret unlock.
- The three the assistant found most distinctive: Cursed Mail (real mechanical cost), Postal Ghost (mailbox as story device), Time Capsule Letter (deferred emotional payload). Several of these need engine hooks (daily tick, blackout handler, mailbox read) that have not been checked.

## Open questions to resolve next
1. Can the mail display routine be called with a ROM-side struct, or only with a party/PC mail struct?
2. What is the exact mailbox layout and the routine that appends to it?
3. How is the current Lance Route 3 call triggered, and what is the cleanest way to retire it?
4. Which mail type and sender should Lance's letter use?
5. How should the 32-character limit be handled for story letters?
6. Should story letters be protected from deletion in the mailbox?

## Files likely needed from the repo
- Mail engine: `engine/pokemon/mail*.asm` (or wherever `ReadAnyMail` and the send-to-PC routine live)
- Mailbox WRAM/SRAM definitions
- `maps/Route3.asm`, the Lance phone call script and special-call table (under `data/phone/` in vanilla pokecrystal; location in this tree unconfirmed), and the overworld sprite list (to check for a Dragonite sprite)
- `data/text/` mail layout strings

## Possible space savings
- Retiring the Lance Route 3 call frees its phone text and table entry (confirm no other references).
- If Japanese mail is not supported: `MAIL_STRUCT_LENGTH_JP` and the `MAIL_LANG_*` constants and any branching on them are candidates for removal (confirm references first).

## Collaboration notes
- The user learns best from chunk-sized examples and practice problems.
- Keep this thread to ideas and design reasoning; no code unless requested.
- Say clearly when something has not been verified in the repo.
