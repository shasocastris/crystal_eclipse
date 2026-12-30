# Story mail: ten letters

**Status:** all ten letters are built and merged into `core` (2026-12-30, branch `151-story-mail`).
**Target:** v1.2, the last planned Eclipse feature.
**Background:** `docs/MAIL_SYSTEM_IDEAS_CONTEXT.md` (older brainstorm). This file wins where they differ.

## Decided (shasocastris, 2026-12-30)

- Ten letters over the adventure, one of each mail type, using the game's MAIL code.
- No new key item. The PC mailbox is the log.
- **A flag records each letter, and scenes check the flag**, never the mail or a Pokémon.
- The player always sees a letter in full when they get it.
- KENYA stays a real Pokémon delivery: her MAIL is shown when Randy hands her over and copied to the mailbox, and she keeps the original.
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

**Full mailbox:** it holds twelve (`MAILBOX_CAPACITY`, raised from ten): the ten story letters and two of the player's own. Twelve is the limit; the PC's list has no more room in WRAM. Samuel's letter used to make the player come back when it was full.

## The letters

Not in story order. Types and draft texts are suggestions, except for letters 3 and 5.

| # | Type | From → to | Given | Reward | Draft text |
|---|---|---|---|---|---|
| 1 | EON | Elm → Mr. Pokémon | **Built** (Elm, with the starter) | Thanks only; the starter keeps its BERRY | `EEVEE evolves in` / `new places!` |
| 2 | LOVELY | Kurt → Day-Care couple | **Built** (Kurt, after Slowpoke Well) | LUCKY_EGG | `ROCKETS are near` / `Guard your EGGS` |
| 3 | FLOWER | Randy → friend on Route 31 | **Built** (KENYA) | TM_SHADOW_CLAW, EON_MAIL | `DARK CAVE has a` / `lower level!` |
| 4 | LITEBLUE | Mahogany Granny → Dance Theater Granny | **Built** (Mahogany shop, after Pryce) | MIST_STONE | `ROCKETS used my` / `shop! I'm safe.` |
| 5 | MIRAGE | Oak (SAMUEL) → Kurt, about Unown | **Built** (Kurt's house) | None | `Catch all 26 and` / `who knows what?` |
| 6 | MORPH | Petrel's dropped orders | **Built** (S.S. Aqua, after beating Petrel) | None; it's a clue | `Cargo goes under` / `SAFFRON CITY.` |
| 7 | PORTRAIT | Bill's little sister → his older sister, Fuchsia | **Built** (Goldenrod, once Bill is home from Ecruteak) | EVIOLITE | `BILL is home! He` / `brought EEVEE!` |
| 8 | SURF | Mr. Fuji → Oak | **Built** (Soul House, after the Lavender Radio Tower) | ORANGE_PASS | `LAVENDER is safe` / `Thank this kid!` |
| 9 | BLUESKY | Dragon's Den Gramps → Ice Path Hollow Gramps | **Built** (Blackthorn, once he lets you into the Den) | Opens the Dragon move tutor | `Come home. I was` / `wrong that day.` |
| 10 | MUSIC | Daisy → Blue | **Built** (Daisy's house, any hour) | Better grooming from Daisy | `BLUE! Tea at 3PM` / `Don't be late!` |

**Why letters and not calls:** 2, 4 and 9 are between old people with old habits. 5 answers Kurt's own MAIL. 6 is kept off the phone on purpose. 7 is from a child and carries a picture. 8 comes just after Rockets held the Radio Tower. 9 is an apology he can't say aloud. 10 is for someone who never answers.

## Scene notes

- **1:** Mr. Pokémon's scene is automatic and the letter can't be missed, so his thanks are plain dialogue. It has no flag of its own; `EVENT_GOT_A_POKEMON_FROM_ELM` covers it.
- **2:** without Kurt's letter there is no LUCKY_EGG. The couple raise Pokémon either way.
- **3:** the man on Route 31 compares the MAIL byte for byte, so `GiftSpearowMail` (`Route35GoldenrodGate`) and `ReceivedSpearowMailText` (`Route31`) must match.
- **4:** Granny and the lass in Mahogany Town now return after Pryce, not Clair. The two Rockets in the shop used to stay forever; `EVENT_MAHOGANY_MART_ROCKETS` removes them when she returns. The hideout's trainers are unchanged.
- **6:** can't be missed, so it has no flag of its own; `EVENT_SAVED_SS_AQUA` covers it.
- **7:** Bill is home when `EVENT_MET_BILL` is *clear* (it is his object flag). The Fuchsia woman calls Bill "my brother", so the letter is to her sister, not an aunt. The Ruins finale also gives an EVIOLITE for all 26 Unown; a second one is fine.
- **8:** Fuji checks `EVENT_BEAT_ROCKET_EXECUTIVEM_2` (Proton). Oak gives the ORANGE_PASS after his Kanto welcome, at any later point in the game. His assistant only hints at Fuji.
- **9:** the giver is the second Gramps, who appears after Clair is beaten. The tutor teaches nobody until he has read the letter, and still charges a DRAGON_SCALE or DRAGON_FANG. The FREEZE_GUARD this Gramps used to give is the item ball in `IcePath1F`.
- **10:** Blue takes the letter right after his Viridian Gym battle, or on a later visit. Daisy's grooming then uses `HAPPINESS_BESTGROOMING`: +20/+20/+10 instead of +10/+10/+4 (below 100, below 200, 200 and up). The follower still gains double.

Letter flags follow `EVENT_GOT_SURF_PIKACHU`; 192 are free after them.

## Order

1. **Done:** the shared code, letter 1, and Samuel's letter moved onto it.
2. **Done:** letters 2, 4, 6 and 7.
3. **Done:** letters 8, 9 and 10, which changed existing gifts.
4. **Open:** longer messages (below). v1.2 ships with 32 characters.

## Longer messages (later, if needed)

A message is 32 bytes: 16 letters, a line break, then 15 letters. A third line adds 17 bytes to each of 36 stored letters, or 612 bytes. SRAM bank 0 has 22 free, so all mail would have to move to bank 5. The mail editor and two WRAM buffers would also change.

## Constraints

- **ROM0:** put new code in ROMX. Bank `$2E` (`mail_2.asm`) has 33 bytes free.
- **Mail types and species** are stored as runtime IDs: convert with `GetItemIDFromIndex` and `GetPokemonIDFromIndex`.
- **Dialogue:** 18 tiles per line; run `utils/dialogue_lint.py`.
