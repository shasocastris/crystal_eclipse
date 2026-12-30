# Story mail: ten letters

**Status:** the shared letter code and letter 1 are built; the rest is design. Updated 2026-12-30.
**Target:** v1.2, the last planned Eclipse feature.
**Background:** `docs/MAIL_SYSTEM_IDEAS_CONTEXT.md` (older brainstorm). This file wins where they differ.

## Decided (shasocastris, 2026-12-30)

- Ten letters over the adventure, one of each mail type, using the game's MAIL code.
- No new key item. The PC mailbox is the log.
- **A flag records each letter, and scenes check the flag**, never the mail or a Pokémon.
- The player always sees a letter in full when they get it.
- KENYA stays a real Pokémon delivery.
- Messages stay at 32 characters for now. No phone calls are replaced.
- If the mailbox is full, the letter is still shown and its flag set; the player is told the copy wasn't kept.
- v1.1 saves don't have to carry over.

## How a letter works

1. With a text box open, a script does `setval STORYMAIL_*`, then `callstd StoryMailScript`.
2. The letter opens on screen in its own mail design.
3. A copy goes to the PC mailbox.
4. The script sets the letter's flag.
5. The recipient checks that flag and gives the reward, setting a second flag.

The code is `GiveStoryMail` in `engine/events/story_mail.asm`. Letters are in `data/events/story_mail.asm`, one `story_mail` line each: type, species, sender, two lines of text. The build fails if a letter's text or sender is too long.

Because only flags are checked, deleting a letter or putting it in the Pack can't break anything.

**Full mailbox:** it holds ten. Nine story letters (all but KENYA's) leave one slot for the player's own mail. Samuel's letter used to make the player come back when it was full. SRAM bank 0 has room for only two more slots.

## The letters

Not in story order. Types and draft texts are suggestions, except for letters 3 and 5.

| # | Type | From → to | Given | Reward | Draft text |
|---|---|---|---|---|---|
| 1 | EON | Elm → Mr. Pokémon | **Built** (Elm, with the starter) | Thanks only; the starter keeps its BERRY | `EEVEE evolves in` / `new places!` |
| 2 | LOVELY | Kurt → Day-Care couple | Kurt, after Slowpoke Well | LUCKY_EGG | `ROCKETS are near` / `Guard your EGGS` |
| 3 | FLOWER | Randy → friend on Route 31 | **Built** (KENYA) | TM_SHADOW_CLAW, EON_MAIL | `DARK CAVE leads` / `to another road` |
| 4 | LITEBLUE | Mahogany Granny → Dance Theater Granny | Mahogany shop, after Pryce | MIST_STONE | `ROCKETS used my` / `shop! I'm safe.` |
| 5 | MIRAGE | Oak (SAMUEL) → Kurt, about Unown | **Built** (Kurt's house) | None | `Catch all 26 and` / `who knows what?` |
| 6 | MORPH | Petrel's dropped orders | S.S. Aqua, after beating Petrel | None; it's a clue | `Cargo goes under` / `SAFFRON CITY.` |
| 7 | PORTRAIT | Bill's little sister → his older sister, Fuchsia | Goldenrod, once Bill is home from Ecruteak | EVIOLITE | `BILL is home! He` / `brought EEVEE!` |
| 8 | SURF | Mr. Fuji → Oak | Soul House, after the Lavender Radio Tower | ORANGE_PASS | `LAVENDER is safe` / `Thank this kid!` |
| 9 | BLUESKY | Dragon's Den Gramps → Ice Path Hollow Gramps | Blackthorn, once he lets you into the Den | Opens the Dragon move tutor | `Come home. I was` / `wrong that day.` |
| 10 | MUSIC | Daisy → Blue | Daisy's house, any hour | Better grooming from Daisy | `BLUE! Tea at 3PM` / `Don't be late!` |

**Why letters and not calls:** 2, 4 and 9 are between old people with old habits. 5 answers Kurt's own MAIL. 6 is kept off the phone on purpose. 7 is from a child and carries a picture. 8 comes just after Rockets held the Radio Tower. 9 is an apology he can't say aloud. 10 is for someone who never answers.

## Scene notes

- **1:** Mr. Pokémon's scene is automatic and the letter can't be missed, so his thanks are plain dialogue. It has no flag of its own; `EVENT_GOT_A_POKEMON_FROM_ELM` covers it.
- **2:** Gramps now gives the LUCKY_EGG to anyone, and `DayCareLadyScript` won't raise Pokémon until he has. Remove her check.
- **4:** clear `EVENT_MAHOGANY_MART_OWNERS` after Pryce, not Clair. The lass in Mahogany Town shares it and returns too.
- **6:** add the drop after `PetrelShipSmokeBallText`.
- **7:** Bill is home when `EVENT_MET_BILL` is *clear* (it is his object flag). The Fuchsia woman calls Bill "my brother", so the letter is to her sister, not an aunt. The Ruins finale also gives an EVIOLITE for all 26 Unown; a second one is fine.
- **8:** `EVENT_RADIO_TOWER_ROCKET_TAKEOVER` is set when the tower is *cleared*. Oak's assistant now gives the ORANGE_PASS to anyone. Move it to Oak behind Fuji's flag, and make the assistant's line a hint. The `ow_orange_pass` regression test needs the same change.
- **9:** the giver is the second Gramps, who appears after Clair is beaten. The tutor says he left the Shrine after forty years, which fits. He still charges a DRAGON_SCALE or DRAGON_FANG. The FREEZE_GUARD this Gramps used to give is now the item ball in `IcePath1F`, replacing the FULL_RESTORE.
- **10:** Blue takes it in Viridian Gym after his battle; his Cinnabar scene is too short. Grooming now gives +10/+10/+4 happiness (below 100, below 200, 200 and up). The boost: +20/+20/+10, as a new `HAPPINESS_*` entry.

New flags needed: about a dozen. 203 are free after `EVENT_GOT_SURF_PIKACHU`.

## Order

1. **Done:** the shared code, letter 1, and Samuel's letter moved onto it.
2. Letters 2, 4, 6 and 7.
3. Letters 8, 9 and 10, which change existing gifts.
4. Decide on longer messages.

## Longer messages (later, if needed)

A message is 32 bytes: 16 letters, a line break, then 15 letters. A third line adds 17 bytes to each of 32 stored letters, or 544 bytes. SRAM bank 0 has 210 free, so all mail would have to move to bank 5. The mail editor and two WRAM buffers would also change.

## Constraints

- **ROM0:** put new code in ROMX. Bank `$2E` (`mail_2.asm`) has 33 bytes free.
- **Mail types and species** are stored as runtime IDs: convert with `GetItemIDFromIndex` and `GetPokemonIDFromIndex`.
- **Dialogue:** 18 tiles per line; run `utils/dialogue_lint.py`.
