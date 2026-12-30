# Gym Rematch Quests

**Status:** the rematches were commented out in `95dd8b369` (v1.1), because the League now needs all 16 badges. This records their quests for reuse; line numbers and "current `core`" mean the tree before that commit.

Each gym leader's rematch is offered from the gym's `readvar VAR_BADGES` / `ifequal NUM_BADGES, <Leader>RematchScript` (all 16 badges). The rematch script then gates the fight on a quest condition; if it fails, the `*Reject` text plays. Line numbers are from the current `core` tree. Quest-setting locations are listed as `file:line` of the `setevent`/`setflag`/`hiddenitem`/`object_event` that satisfies the condition.

## Johto

### 1. Bugsy (Azalea)
- Gym map: `maps/AzaleaGym.asm`
- Rematch script: `BugsyRematchScript` (line 71), gate at `ifequal` line 28
- Rematch trainer: `loadtrainer BUGSY, BUGSY2` (line 80)
- Quest: `checkevent EVENT_WON_BUG_CONTEST` / `iffalse .BugsyReject` (lines 74-75). Player must have won the Bug Catching Contest (1st place).
- Satisfied by: `engine/events/std_scripts.asm:405` (`BugContestResults_FirstPlace`, shared contest-results script). Activity: win first place in the Bug-Catching Contest (National Park).
- Reject text (`BugsyRejectText`, line 278): "Hey there! I'd love to have a rematch with you! But first, you should experience the thrill of the Bug Catching Contest! Win the contest and prove your skills with Bug #MON first!"
- Rematch intro (`BugsyRematchText`, line 254): "My bug #MON have trained deep in Ilex Forest! Time to show their true power!"
- Win flag: `setevent EVENT_BUGSY_REMATCH` (line 83)

### 2. Whitney (Goldenrod)
- Gym map: `maps/GoldenrodGym.asm`
- Rematch script: `WhitneyRematchScript` (line 94), gate at line 35
- Rematch trainer: `loadtrainer WHITNEY, WHITNEY2` (line 104)
- Quest: `checkevent EVENT_HEALED_MOOMOO` / `iffalse .WhitneyReject` (lines 97-98). MooMoo must have been healed.
- Satisfied by: `maps/Route39Barn.asm:51` (`setevent EVENT_HEALED_MOOMOO`). Activity: give a GOLD_BERRY (`checkitem GOLD_BERRY`, line 41) to the sick MooMoo in the Route 39 Barn.
- Reject text (`WhitneyRejectText`, line 323): "Oh my! I'd love to have another battle with you! But I heard poor MOOMOO at the farm is really sick! You should help heal her first. She needs lots of BERRIES!"
- Rematch intro (`WhitneyRematchText`, line 300): "I've been working super hard with my #MON! This time, I won't cry if I lose!"
- **Finding:** `WhitneyRematchScript` has NO `setevent EVENT_WHITNEY_REMATCH` after the battle (lines 104-107). `EVENT_WHITNEY_REMATCH` is checked only at `GoldenrodGym.asm:95`, so the flag is never set and the "beaten again" branch is unreachable.

### 3. Falkner (Violet)
- Gym map: `maps/VioletGym.asm`
- Rematch script: `FalknerRematchScript` (line 68), gate at line 25
- Rematch trainer: `loadtrainer FALKNER, FALKNER2` (line 81)
- Quest: three checks, all must pass (lines 71-76): `checkevent EVENT_FOUGHT_ARTICUNO`, `checkevent EVENT_FOUGHT_ZAPDOS`, `checkevent EVENT_FOUGHT_MOLTRES`. Each `iffalse .FalknerReject`.
- Satisfied by: ARTICUNO at `maps/SeafoamCaves.asm:33`; ZAPDOS at `maps/RockTunnelB1F.asm:36`; MOLTRES at `maps/VictoryRoad.asm:129`. Activity: defeat each legendary bird.
- Reject text (`FalknerRejectText`, line 271): "ARTICUNO, ZAPDOS, MOLTRES… Until you have witnessed their majesty firsthand, you are not ready to face my full strength. Seek them out."
- Rematch intro (`FalknerRematchText`, line 183): "I've been training hard to prove that my Flying-type #MON can rise above any trials, so I won't go down easily this time."
- Win flag: `setevent EVENT_FALKNER_REMATCH` (line 84)
- Note: Violet line 41 has a bare `readvar VAR_BADGES` in the fight-done path; not a gate.

### 4. Morty (Ecruteak)
- Gym map: `maps/EcruteakGym.asm`
- Rematch script: `MortyRematchScript` (line 83), gate at line 37
- Rematch trainer: `loadtrainer MORTY, MORTY2` (line 92)
- Quest: `checkevent EVENT_FOUGHT_HO_OH` / `iffalse .MortyReject` (lines 86-87). Ho-Oh must have been fought.
- Satisfied by: `maps/TinTowerRoof.asm:32` (`setevent EVENT_FOUGHT_HO_OH`). Activity: encounter/defeat Ho-Oh on the Tin Tower roof.
- Reject text (`MortyRejectText`, line 327): "I sense great power within you, but something is missing… The rainbow-colored #MON that I spoke of before… You must encounter it first. Only then will our spirits be ready for battle."
- Rematch intro (`MortyRematchText`, line 302): "The spirits have whispered of your return. My ghosts and I have prepared for this moment."
- Win flag: `setevent EVENT_MORTY_REMATCH` (line 95)
- Note: Ecruteak line 53 has a bare `readvar VAR_BADGES` in the fight-done path; not a gate.

### 5. Chuck (Cianwood)
- Gym map: `maps/CianwoodGym.asm`
- Rematch script: `ChuckRematchScript` (line 85), gate at line 27
- Rematch trainer: `loadtrainer CHUCK, CHUCK2` (line 94)
- Quest: `checkevent EVENT_GOT_TYROGUE_FROM_KIYO` / `iffalse .ChuckReject` (lines 88-89)
- Satisfied by: `maps/MountMortarB1F.asm:44` (`setevent EVENT_GOT_TYROGUE_FROM_KIYO`). Activity: receive the Tyrogue from the Karate King in Mt. Mortar (per the flag name; NPC script not read in full).
- Reject text (`ChuckRejectText`, line 282): "Hey there! You want a rematch? I've been training hard, but I heard about someone special… There's a KARATE KING training in MT. MORTAR who has a rare #MON. If you can prove your fighting spirit by getting…" (tail not read)
- Rematch intro (`ChuckRematchText`, line 221): "I've trained under waterfalls day and night! Are you ready to face the new heights of power?"
- Win flag: `setevent EVENT_CHUCK_REMATCH` (line 97)

### 6. Clair (Blackthorn)
- Gym map: `maps/BlackthornGym1F.asm`
- Rematch script: `ClairRematchScript` (line 102), gate at line 38
- Rematch trainer: `loadtrainer CLAIR, CLAIR2` (line 114)
- Quest (two gates, both `iffalse`):
  1. `checkevent EVENT_GOT_DRATINI` (line 105) / `iffalse .ClairReject` (line 106)
  2. `loadmonindex 1, DRAGONITE` / `special FindPartyMonThatSpeciesYourTrainerID` (lines 107-108) / `iffalse .ClairRejectNoDragonite` (line 109). Requires a DRAGONITE in the party whose trainer ID matches yours (`engine/pokemon/search_party.asm`, `_FindPartyMonThatSpeciesYourTrainerID`).
- Satisfied by: DRATINI at `maps/DragonShrine.asm:302` (`setevent EVENT_GOT_DRATINI`). Dragonite: evolve a Dratini you own.
- Reject text (`ClairRejectText`, line 357): "So, you think you're ready for another battle? I won't accept just anyone as a worthy opponent. Have you received the sacred DRATINI from the DRAGON SHRINE? Only those who have proven their worth to the…"
- No-Dragonite reject (`ClairRejectNoDragoniteText`, line 390): "I see you have the DRATINI from the DRAGON SHRINE. But have you truly bonded with it? A dragon master must raise their dragon to its full potential. Return when your DRATINI has become a mighty DRAGONITE."
- Rematch intro (`ClairRematchText`, line 332): "You think your training is enough to face me again? I won't hold back!"
- Win flag: `setevent EVENT_CLAIR_REMATCH` (line 117)

## Kanto

### 7. Brock (Pewter)
- Gym map: `maps/PewterGym.asm`
- Rematch script: `BrockRematchScript` (line 43), gate at line 15
- Rematch trainer: `loadtrainer BROCK, BROCK2` (line 52)
- Quest: `checkflag ENGINE_MT_MOON_SQUARE_CLEFAIRY` / `iffalse .BrockReject` (lines 46-47). Flag is an engine flag, not an event flag.
- Satisfied by: `maps/MountMoonSquare.asm:69` (`setflag ENGINE_MT_MOON_SQUARE_CLEFAIRY`, in `ClefairyDance`). Activity: witness the Clefairy dance at Mt. Moon Square (`ClefairyDance` runs only on Monday at night, per `VAR_WEEKDAY` and `checktime NITE`; the dance also clears `EVENT_MOUNT_MOON_SQUARE_HIDDEN_MOON_STONE`).
- Reject text (`BrockRejectText`, line 221): "Hey there! You want to battle again? I've been training with rock-types from all over. But I heard about something special at MT. MOON…"
- Rematch intro (`BrockRematchText`, line 179): "Wow! So you really saw the CLEFAIRY dance at MT. MOON! Anyone who can witness such a rare sight, must be a truly dedicated trainer!"
- Win flag: `setevent EVENT_BROCK_REMATCH` (line 55)

### 8. Misty (Cerulean)
- Gym map: `maps/CeruleanGym.asm`
- Rematch script: `MistyRematchScript` (line 153), gate at line 128
- Rematch trainer: `loadtrainer MISTY, MISTY2` (line 162)
- Quest: `checkevent EVENT_FOUGHT_LUGIA` / `iffalse .MistyReject` (lines 156-157)
- Satisfied by: `maps/WhirlIslandLugiaChamber.asm:32` (`setevent EVENT_FOUGHT_LUGIA`). Activity: encounter/defeat Lugia at Whirl Islands.
- Reject text (`MistyRejectText`, line 293): "Oh, hi! You want to battle again? I've been training my water #MON in new ways! But I heard about something amazing… There's a legendary bird #MON that commands the seas themselves! LUGIA, the…"
- Rematch intro (`MistyRematchText`, line 229): "Wow! You actually encountered LUGIA! The guardian of the seas! That's so incredible!"
- Win flag: `setevent EVENT_MISTY_REMATCH` (line 165)

### 9. Lt. Surge (Vermilion)
- Gym map: `maps/VermilionGym.asm`
- Rematch script: `LtSurgeRematchScript` (line 47), gate at line 17
- Rematch trainer: `loadtrainer LT_SURGE, LT_SURGE2` (line 56)
- Quest: `checkevent EVENT_OLIVINE_LIGHTHOUSE_6F_LIGHT_BALL` / `iffalse .LtSurgeReject` (lines 50-51)
- Satisfied by: `maps/OlivineLighthouse6F.asm:278` (item ball `object_event` carrying `EVENT_OLIVINE_LIGHTHOUSE_6F_LIGHT_BALL`; picking it up sets the flag). Activity: collect the LIGHT BALL item in Olivine Lighthouse 6F.
- Reject text (`LtSurgeRejectText`, line 225): "Hey there, kid! Looking for a shocking rematch? But first, let me tell you about something electric! I heard there's a special item at the OLIVINE…"
- Rematch intro (`LtSurgeRematchText`, line 189): "Wahaha! So you found the LIGHT BALL at OLIVINE LIGHTHOUSE! That takes real dedication!"
- Win flag: `setevent EVENT_SURGE_REMATCH` (line 59)

### 10. Erika (Celadon)
- Gym map: `maps/CeladonGym.asm`
- Rematch script: `ErikaRematchScript` (line 52), gate at line 18
- Rematch trainer: `loadtrainer ERIKA, ERIKA2` (line 61)
- Quest: `checkevent EVENT_GOT_POKE_FLUTE` / `iffalse .ErikaReject` (lines 55-56)
- Satisfied by: `maps/ViridianRetiredChampionHouse.asm:20` (`setevent EVENT_GOT_POKE_FLUTE`, after `yesorno` in `ViridianRetiredChampionHouseSuperNerdScript`). Activity: accept the POKé FLUTE from the super nerd in the Viridian Retired Champion House.
- Reject text (`ErikaRejectText`, line 257): "Oh my! You'd like to battle again? How wonderful! But first… I've heard about a beautiful melody that can awaken sleeping #MON. The POKé FLUTE creates such lovely, natural music…"
- Rematch intro (`ErikaRematchText`, line 218): "Oh, how lovely! You have the POKé FLUTE!"
- Win flag: `setevent EVENT_ERIKA_REMATCH` (line 64)

### 11. Janine (Fuchsia)
- Gym map: `maps/FuchsiaGym.asm`
- Rematch script: `JanineRematchScript` (line 74), gate at line 21
- Rematch trainer: `loadtrainer JANINE, JANINE2` (line 95)
- Quest (seven `iffalse .JanineReject` checks, lines 75-90):
  - `EVENT_UNDERGROUND_PATH_HIDDEN_FULL_RESTORE`
  - `EVENT_UNDERGROUND_PATH_HIDDEN_MAX_REVIVE`
  - `EVENT_UNDERGROUND_PATH_HIDDEN_MAX_POTION`
  - `EVENT_UNDERGROUND_PATH_HIDDEN_MAX_ELIXER`
  - `EVENT_ROCK_TUNNEL_1F_HIDDEN_X_ACCURACY`
  - `EVENT_ROCK_TUNNEL_1F_HIDDEN_X_DEFEND`
  - `EVENT_ROCK_TUNNEL_B1F_HIDDEN_MAX_POTION`
- Satisfied by: `maps/UndergroundPath.asm:7,10,13,16` (four `hiddenitem`s) and `maps/RockTunnel1F.asm:17,20` and `maps/RockTunnelB1F.asm:61` (`hiddenitem`s). Activity: find all seven hidden items in Underground Path and Rock Tunnel.
- Reject text (`JanineRejectText`, line 399): "…You wish to test your skills against me again? In the shadows of the UNDERGROUND PATH and the depths of ROCK TUNNEL… Hidden treasures await those with keen eyes. Find all the secret items in…" (tail not read)
- Rematch intro (`JanineRematchText`, line 363): "Impressive… You found every hidden item in the UNDERGROUND PATH and ROCK TUNNEL."
- Win flag: `setevent EVENT_JANINE_REMATCH` (line 98)

### 12. Sabrina (Saffron)
- Gym map: `maps/SaffronGym.asm`
- Rematch script: `SabrinaRematchScript` (line 54), gate at line 18
- Rematch trainer: `loadtrainer SABRINA, SABRINA2` (line 69)
- Quest: not an event flag. `callasm .CheckPsychicTypeCompletion` (line 57) runs `farcall CheckAllTypeSpeciesCaught` with `ld a, PSYCHIC_TYPE` (lines 82-83). `ifequal 1, .RematchReady` (line 58); otherwise `SabrinaRejectText`. Quest = every PSYCHIC-type species is caught in the Pokédex (`engine/battle/type_completion_boosts.asm:61`).
- Satisfied by: catching all Psychic-type species (no single setter).
- Reject text (`SabrinaRejectText`, line 285): "I sense great strength in you. But not yet the attunement I seek. Seek out every psychic #MON. When you have, you'll know. And so will I."
- Rematch intro (`SabrinaRematchText`, line 252): "…Remarkable. I sense them all. Every psychic #MON. That knowledge… is the only thing I respect enough to face with my full power."
- Win flag: `setevent EVENT_SABRINA_REMATCH` (line 72)

### 13. Blaine (Seafoam gym map, `maps/SeafoamGym.asm`)
- Rematch script: `BlaineRematchScript` (line 48), gate at line 18
- Rematch trainer: `loadtrainer BLAINE, BLAINE2` (line 57)
- Quest: `checkevent EVENT_FOUGHT_MEWTWO` / `iffalse .BlaineReject` (lines 51-52)
- Satisfied by: `maps/PokemonMansion.asm:41` (`setevent EVENT_FOUGHT_MEWTWO`). Activity: defeat Mewtwo.
- Reject text (`BlaineRejectText`, line 213): "You want another battle? I admire your passion! But first… there's something I must know. Years ago, I was part of a terrible experiment…"
- Rematch intro (`BlaineRematchText`, line 159): "So… you've faced MEWTWO. Then you've seen what my research helped create… A #MON born of pain and anger…"
- Win flag: `setevent EVENT_BLAINE_REMATCH` (line 60)

### 14. Blue (Viridian)
- Gym map: `maps/ViridianGym.asm`
- Rematch script: `BlueRematchScript` (line 41), gate at line 14
- Rematch trainer: `loadtrainer BLUE, BLUE2` (line 50)
- Quest: `readvar VAR_DEXCAUGHT` / `ifless 151, .BlueReject` (lines 44-45). Pokédex caught count must be at least 151. Not a flag.
- Satisfied by: catching 151 species (Pokédex count; no setter).
- Reject text (`BlueRejectText`, line 247): "Oh, it's you. Back for another battle, huh? Heh… you think you're ready for my full power? I've been training with all kinds of #MON since becoming CHAMPION."
- Rematch intro (`BlueRematchText`, line 172): "What?! You've caught 151 #MON or more? That's… actually pretty impressive."
- Win flag: `setevent EVENT_BLUE_REMATCH` (line 53)

## Gyms with no quest gate

None. All 16 rematches have a gate. One gate is non-functional (see Whitney's flag note above).

## Secondary `readvar VAR_BADGES` (not rematch gates)

These are bare `readvar VAR_BADGES` in the fight-done path with no `ifequal`, so they are not rematch gates:
- `maps/MahoganyGym.asm:44` (Pryce, before `scall MahoganyGymWildHuntCallScript`)
- `maps/OlivineGym.asm:42` (Jasmine)
- `maps/GoldenrodGym.asm:75` (Whitney)
- `maps/EcruteakGym.asm:53` (Morty)
- `maps/VioletGym.asm:41` (Falkner)

## Multi-gate leaders (Mahogany and Olivine)

- Mahogany (Pryce): seven `checkevent` / `iffalse .PryceReject` pairs at `maps/MahoganyGym.asm:70-82`:
  - `EVENT_GOT_SHARP_BEAK_FROM_MONICA` (set `maps/Route40.asm:92`)
  - `EVENT_GOT_POLKADOT_BOW_FROM_TUSCANY` (set `maps/Route29.asm:138`)
  - `EVENT_GOT_BLACKBELT_FROM_WESLEY` (set `maps/LakeOfRage.asm:195`)
  - `EVENT_GOT_HARD_STONE_FROM_ARTHUR` (set `maps/Route36.asm:257`)
  - `EVENT_GOT_POISON_BARB_FROM_FRIEDA` (set `maps/Route32.asm:413`)
  - `EVENT_GOT_SPELL_TAG_FROM_SANTOS` (set `maps/BlackthornCity.asm:139`)
  - `EVENT_GOT_MAGNET_FROM_SUNNY` (set `maps/Route37.asm:65`)
  - Reject text (`PryceRejectText`, line 308) ties this to "seven siblings who give gifts to worthy trainers."
  - Rematch intro (`PryceRematchText`, line 283): "Ice and snow have taught me patience and endurance."
  - Win flag: `setevent EVENT_PRYCE_REMATCH` (line 91)
- Olivine (Jasmine): one gate, not two. Only `checkevent EVENT_GOT_THUNDERSTONE_FROM_BILLS_GRANDPA` / `iffalse .JasmineReject` (lines 69-70). Set at `maps/BillsHouse.asm:189`. Activity: receive the Thunderstone from Bill's grandpa.
  - Reject text (`JasmineRejectText`, line 216): "…Um… I'd like to have a rematch with you… But first… I heard there's an old man in KANTO who loves #MON… He lives near CERULEAN CITY and collects stories…"
  - Rematch intro (`JasmineRematchText`, line 192): "I've studied steel #MON from all the world. My team has become much stronger and more refined."
  - Win flag: `setevent EVENT_JASMINE_REMATCH` (line 78)

## Flags read elsewhere

### Rematch flags (`EVENT_*_REMATCH`)

Every `EVENT_*_REMATCH` flag is checked/set only in its own gym map, as listed below. Searched the whole repo (`maps/`, `engine/`, `data/`, `docs/`, `constants/`). The only other reference is the constant definition in `constants/event_flags.asm:611-626`.

| Flag | Set (setevent) | Read (checkevent) | Read elsewhere |
|---|---|---|---|
| EVENT_BUGSY_REMATCH | AzaleaGym.asm:83 | AzaleaGym.asm:72 | none |
| EVENT_CLAIR_REMATCH | BlackthornGym1F.asm:117 | BlackthornGym1F.asm:103 | none |
| EVENT_BROCK_REMATCH | PewterGym.asm:55 | PewterGym.asm:44 | none |
| EVENT_MISTY_REMATCH | CeruleanGym.asm:165 | CeruleanGym.asm:154 | none |
| EVENT_SURGE_REMATCH | VermilionGym.asm:59 | VermilionGym.asm:48 | none |
| EVENT_ERIKA_REMATCH | CeladonGym.asm:64 | CeladonGym.asm:53 | none |
| EVENT_JANINE_REMATCH | FuchsiaGym.asm:98 | FuchsiaGym.asm:75 | none |
| EVENT_SABRINA_REMATCH | SaffronGym.asm:72 | SaffronGym.asm:55 | none |
| EVENT_BLAINE_REMATCH | SeafoamGym.asm:60 | SeafoamGym.asm:49 | none |
| EVENT_BLUE_REMATCH | ViridianGym.asm:53 | ViridianGym.asm:42 | none |
| EVENT_FALKNER_REMATCH | VioletGym.asm:84 | VioletGym.asm:69 | none |
| EVENT_MORTY_REMATCH | EcruteakGym.asm:95 | EcruteakGym.asm:84 | none |
| EVENT_CHUCK_REMATCH | CianwoodGym.asm:97 | CianwoodGym.asm:86 | none |
| EVENT_PRYCE_REMATCH | MahoganyGym.asm:91 | MahoganyGym.asm:68 | none |
| EVENT_JASMINE_REMATCH | OlivineGym.asm:78 | OlivineGym.asm:67 | none |
| EVENT_WHITNEY_REMATCH | **never set** | GoldenrodGym.asm:95 | none |

Note: `ENGINE_*_READY_FOR_REMATCH` flags in `engine/phone/scripts/*.asm` and `maps/Route*.asm` are trainer-rematch flags, unrelated to the gym leaders. `EVENT_BEAT_ELITE_FOUR_REMATCH` (also unrelated) has since been removed; Oak's Mt. Silver opening and Shamouti Mew now check `EVENT_BEAT_ELITE_FOUR`.

### Quest flags read by other files

Quest flags that gate a rematch but are also used elsewhere (relevant if the quest source is kept):

| Quest flag | Setter(s) | Other readers (file:line) |
|---|---|---|
| EVENT_WON_BUG_CONTEST | engine/events/std_scripts.asm:405 | none (only AzaleaGym.asm:74) |
| EVENT_GOT_DRATINI | maps/DragonShrine.asm:302 | maps/DragonShrine.asm:281 |
| EVENT_HEALED_MOOMOO | maps/Route39Barn.asm:51 | maps/DanceTheater.asm:22,40,58,76,94; maps/Route39Farmhouse.asm:16,95; maps/Route38EcruteakGate.asm:24; maps/Route39Barn.asm:13,30; maps/Route39Barn.asm:214 (object_event); GoldenrodGym.asm:97 |
| EVENT_FOUGHT_LUGIA | maps/WhirlIslandLugiaChamber.asm:32 | maps/WhirlIslandLugiaChamber.asm:11; maps/CeruleanGym.asm:156 |
| EVENT_FOUGHT_HO_OH | maps/TinTowerRoof.asm:32 | maps/TinTower1F.asm:46,185,195,225; maps/TinTowerRoof.asm:11; maps/EcruteakGym.asm:86 |
| EVENT_FOUGHT_MEWTWO | maps/PokemonMansion.asm:41 | maps/PokemonMansion.asm:16; maps/SeafoamGym.asm:51 |
| EVENT_FOUGHT_ARTICUNO | maps/SeafoamCaves.asm:33 | maps/SeafoamCaves.asm:12; maps/VioletGym.asm:71 |
| EVENT_FOUGHT_ZAPDOS | maps/RockTunnelB1F.asm:36 | maps/RockTunnelB1F.asm:15; maps/VioletGym.asm:73 |
| EVENT_FOUGHT_MOLTRES | maps/VictoryRoad.asm:129 | maps/VictoryRoad.asm:108; maps/VioletGym.asm:75 |
| EVENT_GOT_TYROGUE_FROM_KIYO | maps/MountMortarB1F.asm:44 | maps/MountMortarB1F.asm:21; maps/CianwoodGym.asm:88 |
| EVENT_GOT_POKE_FLUTE | maps/ViridianRetiredChampionHouse.asm:20 | maps/ViridianRetiredChampionHouse.asm:12; maps/CeladonGym.asm:55 |
| EVENT_GOT_THUNDERSTONE_FROM_BILLS_GRANDPA | maps/BillsHouse.asm:189 | maps/BillsHouse.asm:32; maps/OlivineGym.asm:69 |
| EVENT_OLIVINE_LIGHTHOUSE_6F_LIGHT_BALL | maps/OlivineLighthouse6F.asm:278 (item ball) | maps/VermilionGym.asm:50 |
| ENGINE_MT_MOON_SQUARE_CLEFAIRY | maps/MountMoonSquare.asm:69 | maps/MountMoonSquare.asm:26; maps/PewterGym.asm:46 |
| EVENT_UNDERGROUND_PATH_HIDDEN_* (4) | maps/UndergroundPath.asm (hiddenitem) | maps/FuchsiaGym.asm:77-83 |
| EVENT_ROCK_TUNNEL_1F_HIDDEN_X_ACCURACY / X_DEFEND | maps/RockTunnel1F.asm:17,20 (hiddenitem) | maps/FuchsiaGym.asm:85,87 |
| EVENT_ROCK_TUNNEL_B1F_HIDDEN_MAX_POTION | maps/RockTunnelB1F.asm:61 (hiddenitem) | maps/FuchsiaGym.asm:89 |
| EVENT_GOT_SHARP_BEAK_FROM_MONICA | maps/Route40.asm:92 | maps/Route40.asm:75; maps/MahoganyGym.asm:70 |
| EVENT_GOT_POLKADOT_BOW_FROM_TUSCANY | maps/Route29.asm:138 | maps/Route29.asm:121; maps/MahoganyGym.asm:72 |
| EVENT_GOT_BLACKBELT_FROM_WESLEY | maps/LakeOfRage.asm:195 | maps/LakeOfRage.asm:178; maps/MahoganyGym.asm:74 |
| EVENT_GOT_HARD_STONE_FROM_ARTHUR | maps/Route36.asm:257 | maps/Route36.asm:240; maps/MahoganyGym.asm:76 |
| EVENT_GOT_POISON_BARB_FROM_FRIEDA | maps/Route32.asm:413 | maps/Route32.asm:396; maps/MahoganyGym.asm:78 |
| EVENT_GOT_SPELL_TAG_FROM_SANTOS | maps/BlackthornCity.asm:139 | maps/BlackthornCity.asm:122; maps/MahoganyGym.asm:80 |
| EVENT_GOT_MAGNET_FROM_SUNNY | maps/Route37.asm:65 | maps/Route37.asm:48; maps/MahoganyGym.asm:82 |

Also: `VAR_DEXCAUGHT` (Blue quest) is a Pokédex count variable, not a flag. It is read in `maps/ViridianGym.asm:44`. Sabrina's quest uses `CheckAllTypeSpeciesCaught` (`engine/battle/type_completion_boosts.asm:61`), called from `maps/SaffronGym.asm:83`.
