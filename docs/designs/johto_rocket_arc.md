# Johto Rocket arc before Clair: "Project ECLIPSE" (draft)

Brainstorm, 2026-12-11. Nothing is built. It fills stage 8 (Jasmine → Clair)
in `docs/mapgen/expand/curve/LEVEL_CURVE.md`. That stage is 43 trainers
short, and its main route has no story.

## What exists (verified in code, 2026-12-11)

- **The Johto Radio Tower takeover is gone.** RadioTower1F–5F have no
  Rockets.
- **The Ruins finale already sits in this slot** (branch 95):
  - Jasmine's badge sets `EVENT_RUINS_OF_ALPH_ROCKETS` and triggers the
    `SPECIALCALL_WEIRDBROADCAST` call.
  - `EXECUTIVEF_2` holds Ruins Outside. Beating her sets
    `EVENT_DEFEATED_RUINS_OF_ALPH_ROCKETS`.
  - The shrine fight with Suicune follows and gives the Clear Bell.
  - The Director (RadioTower5F) then gives HM_WHIRLPOOL.
- **The Ruins finale already gates Route 44.** It sets
  `EVENT_MAHOGANY_TOWN_POKEFAN_M_BLOCKS_EAST` and
  `SCENE_MAHOGANYTOWN_NOOP`. Until then a Pokéfan blocks Mahogany's east
  exit. It also arms the Ice Path 1F rival scene. Clair's gym itself has no
  check. (The scout missed this; corrected 2026-12-11.)
- **`EVENT_CLEARED_RADIO_TOWER` is read in 15 places but never set.** Plan:
  repoint every read to `EVENT_DEFEATED_RUINS_OF_ALPH_ROCKETS` and free the
  old flag (see Risks). The reads are:
  - phone rematch tiers on Routes 30/31/32/33/34/38/43/46 and National Park
  - Irwin gossip
  - Blackthorn Black Belt text
  - Olivine Lighthouse 2F
  - the Tin Tower sages (`.BlockTower`)

  Those branches are dead today. One rematch tier never unlocks.
- **Unused items:** `CARD_KEY` and `BASEMENT_KEY` exist but are never given
  or checked.
- **Thread already started:** Rockets solved the Alph puzzles, hold Unown,
  and an Unown spurred the Wild Hunt. Commit 3663c8cc1 has the Ruins
  executive say Rocket will "eclipse any resistance", and Saffron Petrel say
  "eclipse CERULEAN CITY, and soon… all of KANTO".
- **Kanto villains already placed:** Proton (EXECUTIVEM_2, Lavender Radio
  Tower), Petrel (EXECUTIVEM_3/5), Archer (EXECUTIVEM_4) and Ariana
  (EXECUTIVEF_3) at Cerulean Base, plus the S.S. Aqua raid.

## Premise

**Project ECLIPSE** is Rocket's plan to harness the Unown psychic signal.
It's the "weird broadcast" already in the game. Amplified, it drowns out
every other signal: Pokégears, police radio, the League's comms. Johto is
where they **charge** it, from the Ruins and the shrine's power. Kanto's
Lavender Radio Tower is where they **broadcast** it, and that's where
Proton's takeover already happens.

The arc gives the Kanto takeover a reason, turns "eclipse" from a slogan
into a plan, and keeps the Ruins finale as its climax.

## Structure

| Act | Where | Required? | What happens |
|---|---|---|---|
| 0. Hook | Olivine (exists) | yes | Jasmine's badge triggers the weird broadcast call. **Add:** the Director calls next and asks you to Goldenrod. |
| 1. Briefing | Radio Tower 5F | yes | The Director has traced the signal: a mobile control post on Route 44 plus three relay antennas. He gives a scanner as a key item (reuse `CARD_KEY`, renamed) that locates the relays and unlocks their doors. |
| 2. Control post | Route 44 / Ice Path mouth | **yes** | A Rocket camp blocks the Ice Path entrance. 6–8 grunts, then the field commander, who escapes and names the Ruins. The camp clears and **Ice Path opens.** |
| 3. Relays | 3 sites (below) | optional | Each holds 5–7 grunts and a scientist. Each has one Rocket-held Unown, using the branch-95 setup. Each relay shut weakens the finale. |
| 4. Finale | Ruins of Alph (exists) | yes | Rockets try to tap the shrine. The shrine fight with Suicune follows, with the Clear Bell and the Eviolite bonus. Then the Director gives Whirlpool, and **`EVENT_CLEARED_RADIO_TOWER` is set** (see Risks). |
| 5. Hand-off | Ruins / Director | — | The commander escapes with the charged "ECLIPSE core": "Kanto's towers will carry it." That sets up Proton at Lavender. |

**Relay payoff:** the finale executive's party loses one Pokémon per relay
shut. That's four `EXECUTIVEF_2` variants, chosen by a count. Shutting all
three also gives a prize, for example a TM.

### Relay sites

Two versions: sites that exist now, and pocket sites once the hi-res map
arrives.

| Relay | Now (existing maps) | Later (fan-map pocket) |
|---|---|---|
| Sea relay | Olivine Lighthouse roof (6F). Lighthouse 2F already reads the flag. | Goldenrod pier sea route (D) |
| Ice relay | Ice Path Hollow (built, stage-8 band) | Icy mountain village (A) or the icy Blackthorn range (M) |
| Lake relay | The old Mahogany hideout reopened, or Lake of Rage north | Charicific Valley (N), via its watery approach |

The current-map version can be built and play-tested before any expansion.
When pockets arrive, the relays move there.

## Levels and trainers

- Grunts 44–48. Relay scientists 47–50.
- Commander ace 50. Finale executive ace 52–53 with all relays up, one
  Pokémon fewer per relay shut.
- Clair stays at 54.
- Added trainers: camp ~8 + relays ~3×6 + finale extras ~4 = **about 30**.
  With the raised wilds (Ice Path now 41–45), that closes most of the
  −43 gap.

## Executive cast (open)

The field commander should recur, as Petrel does. Options:

- **Proton.** He commands Johto, escapes with the core, and holds Lavender
  in Kanto. This is the cleanest thread. It needs a new EXECUTIVEM party
  slot, because EXECUTIVEM_2 is his Kanto team.
- **The Ruins executive (EXECUTIVEF_2).** Add a Kanto return.
- **A new executive.**

## Budget

- **Event flags:** about 30 trainer flags plus about 8 story flags (Director
  call, briefing, camp cleared, 3 relays, hand-off). That's about 38 of the
  ~460 free. Take them from `const_skip` slots.
- **Scenes:** the Route 44 camp needs a blocking object or coord events, not
  a new scene byte, because a new scene byte breaks saves. Petrel's cabin
  used the same pattern.
- **Items:** repurpose `CARD_KEY` (rename and redescribe). `BASEMENT_KEY` is
  spare for the reopened Mahogany hideout.
- **Text:** all new dialogue follows the 18-character rule and
  `dialogue_lint.py`.

## Risks

- **Repointing the reads to `EVENT_DEFEATED_RUINS_OF_ALPH_ROCKETS` wakes
  dormant code.** Audited 2026-12-11:
  - **Phone rematches** (12 trainers): the tier after the Radio Tower
    unlocks after the finale, which matches vanilla timing. Check those tier
    levels against the new curve.
  - **Tin Tower sages:** this restores ringing the Clear Bell at the front
    door. The finale always gives the bell, so the sage-block scene is never
    set. Today only the back route works (Wise Trio's room, then Koji).
  - **Irwin's gossip** text says "liberation of the RADIO TOWER" and needs a
    rewrite for the Ruins.
  - **Blackthorn Black Belt** switches from "weird signal" to "Voices in my
    head", which still fits.
- **Act 2 must not strand players.** If you reach Mahogany before Jasmine,
  the camp shouldn't exist yet: gate the camp objects on Jasmine's badge.

## Questions for Bryan

1. ~~Is the Ruins finale required before Clair?~~ It already is, through the
   Mahogany east-exit block. The Route 44 camp could take over that block
   from the Pokéfan, or come after it.
2. Commander: Proton (recurring into Kanto), the Ruins executive, or new?
3. Relays: is the finale-weakening payoff wanted, or simply three optional
   side ops with their own rewards?
4. Should setting `EVENT_CLEARED_RADIO_TOWER` revive its dormant branches
   (after an audit), or should the arc use a fresh flag?
