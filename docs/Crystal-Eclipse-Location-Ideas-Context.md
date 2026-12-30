# Crystal Eclipse: New Location Ideas, Context Handoff for Claude Code

Source: a design brainstorm in a claude.ai Project chat (Dec 2026). This is a **design/ideation record, not an implementation spec**. shasocastris keeps brainstorming and implementation as separate phases: **do not write code or assembly until he explicitly asks.** When implementation is requested, work location by location with complete copy-pasteable blocks, inline change comments, and output in file order.

Tags used below:
- `[STRUCTURAL]` a design decision shasocastris accepted or one that constrains other work
- `[PLACEHOLDER]` a name, item, move or number that is a stand-in
- `[VERIFY]` a claim made from memory or inferred during the chat that must be checked against the actual repo before relying on it

---

## 0. Guards against misreading the project as vanilla

- This is **Crystal Eclipse**, a heavily modified pokecrystal build (RGBDS, SM83 assembly, MBC3). Search the repo for project-specific constants and flags before recommending anything.
- Vanilla assumptions that are **wrong** here: 16-bit species index (100-entry dynamic allocation table), 16-bit item IDs (search `wKeyItems` by `LOW(ITEM_CONST)`; don't use `GetItemIDFromIndex` for that), CUT HM replaced by the **MACHETE** key item (any "Cut tree" in an idea below means a Machete gate), physical/special split, FAIRY type, 38 custom moves, Pokémarts moved to Pokécenter 2F, Wild Hunt storyline replacing Sudowoodo.
- Hard constraints: dialogue lines are **18 characters max** (`#MON` counts as 7). Duplicate tilecoll entries make the assembler assign wrong collision types. `CheckDirectionalWarp` must precede `.TrySurf` in the surf movement path. Surf-preserving warps already exist (`COLL_WARP_SURF_*`, `wPreserveSurfOnWarp`); reuse them for any surf-reached cave.
- Narrative rules shasocastris has enforced before: Rocket grunts don't evolve happiness-based Pokémon; scientists are uncertain about Unown before discovery; no Nuzlocke or battle-arena style content; he prefers diegetic, world-coherent features that deepen the RPG side.
- Systems that are **roadmap, not built**: seasons (M2), Orange Islands (M3), overworld weather/fog (M4, ported from Polished Crystal). Any idea below that needs fog, weather or seasons is blocked on those milestones.
- Five moves are currently unimplementable (Stealth Rock, Knock Off, Sucker Punch, Close Combat, Roost). Don't assign them as unique moves.

## 1. What shasocastris asked for and how he reacted

- Wants many **new map locations**, especially secret-ish entrances with a cool reward, modeled on the vanilla Route 34 Soft Sand spot: out of sight while walking, found only through serious exploration after getting Surf.
- Asked for Johto and Kanto ideas, then anime and Pokémon Adventures manga inspired ones.
- Liked: Ice Path training ground with mixed washouts and veterans; the Burned Archive idea (Lavender), and he suggested **NPCs that show the player roaming Pokémon** to make them easier to start tracking; Pokémon with **entirely unique moves** (like the Extreme Speed Dratini in Dragon's Den).
- Asked for more ideas each round. Learning preference: chunk-sized examples and problems.

## 2. Fleshed-out location: Ice Path Training Grounds (working title)

Secret entrance in Blackthorn City leading into Ice Path, tied to the dragon masters.

- Contrast with Dragon's Den: Den = tradition, philosophy, rite of passage, serene, inward-facing. This place = austere, adversarial, outward-facing; elite dragon trainers deliberately train against their type's worst weakness (ice).
- `[STRUCTURAL]` **Population: washouts and veterans mix**, there for different reasons. Washouts (failed the Den's test, desperate, scrappy mixed-type teams) plus veterans/pragmatists (cover the Dragon weakness with Steel/Fire/Fighting, not fully respected by the shrine elders). Chosen mix: a veteran runs the place, washouts are the trainer battles.
- Entrance: cracked wall or blocked cave mouth in Blackthorn, opened by beating Clair or earning the badge. Candidate guard: Blackthorn Gramps 2, whose existing line already says dragon masters use Ice Path to help fight ICE types `[VERIFY: BlackthornGramps2Text wording]`.
- Connects off `ICE_PATH_B2F_BLACKTHORN_SIDE` (small map, about 5x9 blocks) or B3F `[VERIFY: map names and dimensions]`.
- Reward ideas: veteran gives a cold-resist held item (repo already tracks `EVENT_GOT_FREEZE_GUARD`), a coverage-move tutor (Fire Punch, Thunder Punch or similar) `[PLACEHOLDER]`, a rarer or higher-level encounter table, or a Lapras or Jynx egg.
- Open decisions: who guards the Blackthorn entrance; final population philosophy details.

## 3. Idea catalog

Each entry: location, discovery, what's there, reward. All are **proposals**; nothing is implemented. Items and moves are `[PLACEHOLDER]` unless stated.

### 3a. Johto: surf and exploration secrets
1. **Gloom Hollow**, Dark Cave Blackthorn entrance. Surf the full width of the water to a hidden tunnel. A Psychic hermit (ex-Ecruteak, post-Burned Tower) studies the cave's Wobbuffet; a Psychic-coverage move tutor and Ecruteak lore diary.
2. **Smuggler's Grotto**, Route 45. Cave behind a waterfall tile reached by surfing. Abandoned Rocket staging area; a stranded grunt defects and gives a stolen held item; a crate holds an undelivered fossil.
3. **Mist Shrine**, Mt. Mortar B1F. Strength boulder or Rock Smash wall opens a new floor. Aged Black Belt gives a custom-move teaching exchange for a Fighting-type above L40; high-level Machoke, Primeape, Heracross table.
4. **Tidal Hollow**, island between Routes 40 and 41. Approach from the east. Marine researcher gives a water-type egg (Corsola, Horsea or Qwilfish) based on a short dialogue exchange; Kingdra and Mantine boosted in the cave's surf table.
5. **Old Logging Camp**, northern Ilex Forest. One off-path Machete tree opens a camp. Retired Ranger offers an Azalea shortcut and a held item for a rare Headbutt-encounter Pokémon. Gated by observation, not an HM.
6. **Herbalist's Hollow**, behind Kurt's house, Azalea. Fence gap to an old garden; trades crafted berry items for Apricorns; hints at pre-Rocket Slowpoke Well history.
7. **Drowned Quarter**, Union Cave B2F water. Flooded chamber with ancient chisel marks; a Hiker who believes there's a second exit; unique pickaxe key item `[PLACEHOLDER]` (consider overlap with the Machete system).
8. **Painter's Retreat**, northern National Park. Machete tree to a clearing; a painter documenting post-Wild Hunt recovery; her canvas hints at the Entei roamer. Not accessible during the Bug Contest.
9. **Watcher's Post**, Tin Tower exterior roof, after the Burned Tower event. A monk runs a rotating Legendary Dogs quiz for a held item (similar in spirit to the existing Dragon Master quiz, `EVENT_ANSWERED_DRAGON_MASTER_QUIZ_WRONG`).
10. **Smuggler's Tributary**, Route 32 south. Cave behind a waterfall tile; two grunts who don't know Rocket collapsed; reward is a stolen evolution item, and it flags an Olivine NPC awaiting a shipment.
11. **Kelp Forest**, Olivine waterfront. Surf east behind the cargo pier; a marine biologist trades an odd Tentacool with a unique egg move for a requested item.
12. **Charcoal Seam**, Ilex Forest depths. Follow a time-of-day Butterfly to a cave; an illegal charcoal artisan gives a fire-boosting held item; ties to the Azalea Charcoal Kiln NPC.
13. **Lighthouse Keeper's Island**, off Route 40. The original lighthouse; an old man with a Lanturn gives a Lanturn egg with a custom move.
14. **Abyssal Trench**, Whirl Islands B2F. Surf-to-dive passage to a sealed chamber; a Lugia feather held item (slight Special boost). Needs a dive-like mechanic that does not currently exist `[VERIFY]`.
15. **Mirage Island**, Route 41 open sea. Reachable only in fog; one pedestal item. **Blocked on the M4 weather system.**

### 3b. Johto: Wild Hunt, roamer and Rocket tie-ins
16. **Storm Watcher's Hut**, Route 43 lake western bank (surf). An old man tracks Raikou; gives a key item that shows the roamer's current map by reading the roam bytes. This is the "NPCs that help you find roamers" direction shasocastris liked.
17. **Cartographer's Camp**, Route 26 cliff. A mapmaker's annotated maps reveal Entei sightings in three dialogue stages; also a Rare Candy.
18. **Weathervane Ruin**, Route 37 hilltop (Entei territory). An old woman's account changes based on whether the player has met Entei; gives a Fire Stone, then is gone for good.
19. **Herd Crossing**, Route 38. See section 4 (broken-fence mechanic). Hidden meadow with a lone Tauros; a Growlithe or Snubbull egg carrying a custom move (working name Stampede, physical Normal with flinch chance).
20. **Poacher's Cache**, Route 47 sea cliff cave via surf. Abandoned Rocket cages: Kangaskhan (Double-Edge), Tauros (Stampede), Pinsir (Guillotine); release all three to expand a Safari Zone table.
21. **Rocket Archive**, Mahogany Base hidden fourth floor. Terminal logs explain the Wild Hunt as a Tauros herd-instinct broadcast test, plus an encrypted log (decrypted by a Goldenrod Radio Tower researcher) about an untried third test on a solitary Pokémon, pointing to Mewtwo. `[VERIFY]` the idea said a key drops from a "custom Petrel encounter", but the overview places Petrel's redesign in the Saffron Underground, so check which Rocket boss fits.

### 3c. Kanto
22. **Sealed Vault**, Silph Co. lowest basement, after the Radio Tower arc. Lone executive, a held item Rocket tried to steal, hints at Mewtwo's origin.
23. **Warden's Bunker**, behind the Safari warden's house, Fuchsia (Strength boulder, hatch). Poaching and Rocket logs; a fishing-rod upgrade or held item.
24. **Collapsed Mineshaft**, Rock Tunnel B1F, a new third floor via a boulder. Old miner swaps evolution stones for shown Pokémon (Graveler gives a stone). No warp back.
25. **Tide Pool Grotto**, east Cinnabar coast (surf from Route 20's far end). Higher-level Corsola, Shellder, Staryu; a treasure hunter trainer gives a Fire or Sun Stone.
26. **Antenna Array**, Mt. Moon summit (outdoor platform via ladder). An astronomer gives a Moon Stone at night; a Radio Tower engineer references the hijacked broadcast.
27. **Wrecked Barge**, Route 21. A half-sunken hull, a stranded non-hostile Rocket grunt, contraband held item reward; Krabby, Kingler, Tentacruel table.
28. **Observatory Ruins**, Route 25 cape behind a Machete tree cluster. Old signal-tower ruins; an old man gives a radio-related item and mentions an unexplained frequency.
29. **Geothermal Vent**, lowest Seafoam floor wall crack. Magmar and Slugma at high level; a Fire-type researcher gives a Fire held item or Magmar egg. Repo already has a `SEAFOAM_CAVES` map constant `[VERIFY]`.
30. **Signal Cave**, Route 10 south (Rock Smash). Copper-wired relay cave; a technician rewards you with a Magnet or Metal Coat, with dialogue depending on whether the Machine Part was returned.
31. **Fossil Shelf**, Mt. Moon B2F (Strength). Researchers give a third, non-vanilla fossil after Rocket is cleared from Kanto (flag-gated).
32. **Fossil Quarry**, behind Pewter Museum (Strength). A third fossil type; the dialogue choice between two researchers changes the museum NPC's later text.
33. **Tohjo Falls Hidden Shelf**, surf behind the falls. Unexplained carvings, one altar held item, sign reading "WHERE TWO LANDS MEET, A THIRD IS REMEMBERED". `[PLACEHOLDER]` item. The sign line is a hook to the future Orange and Sevii work.
34. **Breeders' Enclave**, Route 13 hedge maze. Gives a bred Pokémon with a custom egg move in exchange for a shown Pokémon above a level; a clean way to surface the 38 custom moves.
35. **Burned Archive**, Lavender Radio Tower basement. Sealed records room; one scripted ghost; journal line about a Pokémon "with no grave because it had no body". Liked by shasocastris.
36. **Abandoned Gym Annex**, Viridian (event-flagged after Rocket disbanded). A loyal grunt, a Ground-boosting held item Giovanni left.
37. **Poké Flute Shrine**, Route 8 west past a Machete tree. An old woman who taught Mr. Fuji the melody; second Poké Flute or an equivalent held item; foreshadows the Lavender radio arc.
38. **Sea Stack**, Route 20 east. Surf to a ledge and ladder; a single pedestal item and a plaque, no NPCs.
39. **Drift Net**, Route 12 pier below the Snorlax (after waking it). A fisherman with a unique encounter table including a rare Dratini.
40. **Fortress travel**, see section 5.
41. **Wagon Wreck**, Route 22 hillside (Rock Smash). Burned wagon salvage and a fleeing level-45 Haunter holding a Spell Tag.
42. **Sommelier's Estate**, Route 16, locked until all eight Kanto badges. The connoisseur gives a held item chosen by type lookup on the lead Pokémon.
43. **Fossil Researcher's Barge**, Vermilion's secondary pier. Gives whichever of Old Amber or Dome Fossil you don't own; an interactable Omanyte with a signature set.
44. **Safari Ranger Station**, Fuchsia, post-Red. Binary choice between reintroducing Kangaskhan or Tauros, which adds a high-level table to the Safari Zone.
45. **Hermit's Cave**, Route 28 cliff (needs a climb or ladder). A hermit who watches Mt. Silver; after you beat Red he gives a held item and then leaves permanently.
46. **Champion's Antechamber**, behind Indigo Plateau Pokécenter, after beating the E4. Two retired Champions fight as a combined double team; a held item Lance left; first implied Red reference.
47. **Shrine of the First Flame**, Silver Cave Room 3 behind a boulder. Eternal flame, Magmar and Rapidash table; a monk gives a Sacred Ash for a Fire-type L70+; the flame extinguishes after the Red fight.
48. **Fuchsia Dojo**, derelict original Koga practice dojo behind a smashable boulder. Two students with Poison teams (Arbok with Glare and Wrap), then Koga's eldest gives a held item he left behind.

### 3d. Anime and Pokémon Adventures inspired
49. **Hale's Mansion** (Movie 3), Route 43 lakeside, via surf. A crystal-overgrown manor, Unown-only table with forms not found in the Ruins, a child's diary, a "crystal shard" key item. Respect the rule that scientists are uncertain about Unown before the Ruins discovery, so sequence it after the Ruins of Alph arc.
50. **Mirage Tower**, Route 47 cliff. A monk order's flame, Sacred Ash for a six-type party, Slugma and Magmar, and a one-time L60 **Moltres**. `[VERIFY]` Victory Road already has a Moltres object (`EVENT_VICTORY_ROAD_MOLTRES`), so this conflicts; and the Legendary Birds arc is already planned around the Fortress. Likely drop the Moltres encounter.
51. **Woodward-style Circus**, Route 35 field on set weekdays (for example Mon and Fri); the tent is gone on other days, with peg holes left behind. Ringmaster's Houndoom with a custom opening move `[PLACEHOLDER: Grand Entrance]`.
52. **Yellow's Hideout**, Viridian Forest (Adventures). Follow a morning Caterpie to a camp; a girl who releases everything gives a Caterpie with Electroweb; she is gone after eight badges, leaving a Pinsir egg.
53. **GS Ball Shrine**, Ilex Forest depths. A spirit medium and a brief Celebi sighting (visual tease only), setting up a later Celebi reward. `[VERIFY]` the repo's GS Ball flags (`EVENT_CAN_GIVE_GS_BALL_TO_KURT`, `EVENT_GAVE_GS_BALL_TO_KURT`) before designing around it.
54. **Trainer School Annex**, Violet (Earl's Academy). Opens after the Zephyr Badge; three rotating student trainers, then Earl gives a TM or held item.

## 4. Broken-fence discovery mechanic (Herd Crossing and reusable)

`[STRUCTURAL]` shasocastris's refinement: the entrance is signaled visually by a **broken fence** that the player breaks with **Rock Smash**. Several fences can be broken across the world, and they are **repaired later, for example after beating Clair**.

- Suggested implementation shape: a `MAPCALLBACK_TILES` callback swaps broken or repaired fence tiles by event flag. The Wild Hunt already has `EVENT_QUELLED_WILD_HUNT` and Tauros herd flags (`EVENT_TAUROS_HERD_*`, exact names `[VERIFY]`); Route 38 uses `EVENT_ROUTE38_GATE_RANGERS`.
- Three Ranger dialogue states: warning during the Hunt, noting the gap after, and mentioning repairs after Clair.
- The hidden meadow stays accessible permanently once discovered; the fence repair is a visual signal that Johto is healing.

## 5. Lawrence's flying fortress (roaming location)

The fortress is already on the roadmap (Legendary Birds arc, Movie 2000). shasocastris asked how hard a **roaming location** would be versus a roaming Pokémon.

- Roamer RAM bytes are repurposed for fortress coordinates (group/number), with a separate `FortressMaps` travel table (suggested range: Kanto open-water routes 19, 20, 21, 26, 27), an `UpdateFortress` step called next to `UpdateRoamMons` on map transitions, and a per-route `MAPCALLBACK_NEWMAP` that compares the fortress coordinates to the current map.
- Entrance approach: each eligible route carries a **permanent warp event** and an impassable tile; when the fortress is present, the callback opens the tile and redirects the warp to `FORTRESS_1F`; otherwise it stays closed. A compass-type key item reads the bytes and tells the player which route it's over.
- `[VERIFY]` **Check what `Script_warpmod` really does before building on the above.** In the chat it was described as redirecting a specific warp slot. The routine actually stores three bytes (`wBackupWarpNumber`, `wBackupMapGroup`, `wBackupMapNumber`). Read every consumer of those bytes (and how `LAST_MAP`-style destinations use them) to confirm whether it can redirect an outbound entrance or mainly controls the return/backup destination. The project notes already treat it as the key redirect primitive, but the exact semantics, and the code sketch given in chat (it mixed asm with script syntax), are unconfirmed.
- Story shape: sailor rumors of a shadow and strange weather, a Rocket grunt carrying the compass, three locked chambers (one per bird), a Lugia surfacing cutscene, the fortress removed from the roam table permanently, and Lawrence found washed up on Cinnabar. Interior encounter and quest design is the bulk of the work.

## 6. Repo files likely needed when implementation starts

Hand these to Claude Code or confirm them first. `[VERIFY]` that they exist at these paths.
- `engine/overworld/scripting.asm` (warpmod, changeblock, changemapblocks, warp scripts), `engine/overworld/events.asm`
- Roamer code and `RoamMaps` table, plus `wRoam*` definitions in the WRAM constants
- `constants/event_flags.asm`, map group and number constants, map attribute and wild encounter data for any map being touched
- Existing Ice Path, Blackthorn, Route 38, Route 43, Route 45, Dark Cave and Mt. Mortar map scripts for the first locations to be built
- Skip to save space: unrelated trainer party files, graphics, and audio unless a location needs new tiles or music

## 7. Suggested kickoff prompt for Claude Code

> Read this document first. It is a design record, not a task. Do not write code. Using the repo, (1) verify every `[VERIFY]` item and report what's true, (2) list which catalog entries conflict with existing maps, flags, or constants, and (3) propose a build order that starts with the Ice Path Training Grounds. This project is Crystal Eclipse (16-bit species and item systems, Machete instead of Cut, 18-character dialogue lines), not vanilla pokecrystal. Ask before expanding scope.
