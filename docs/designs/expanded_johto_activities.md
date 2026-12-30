# Expanded Johto: what to do in each area (first pass, 2026-12-15)

A planning table for the drafted expanded maps (`docs/mapgen/expand/`). It gives each area five slots:
a TM or tutor stop, a crafting node, a mail use, a secret, and a side area. A blank slot (—) is fine;
not every area needs all five. Nothing here is built, and every entry is a proposal.

Sources: **A** = `tm_tutor_audit.md`; **L#** = entry # in `docs/Crystal-Eclipse-Location-Ideas-Context.md`;
**M** = `docs/MAIL_SYSTEM_IDEAS_CONTEXT.md`; **C** = `docs/crafting-system-context.md`; **D** = a feature
already drawn in the draft map; **new** = first raised here.

## Checked in the repo while drafting this

- **The Ice Path "Training Grounds" (L §2) is already built** as Ice Path Hollow, on core: a waterfall entrance from Blackthorn, two floors of trainers, Kaido as boss, the Dragon tutor and a daily medic. The open L §2 rewards (a cold-resist item, a coverage tutor) would be additions to the Hollow, not a new map.
- **There's no `giveegg` command** (from the Hollow work). Every egg reward in the catalog needs an engine change or has to become a gift Pokémon: L4, L13, L19, L52, and the Lapras/Jynx egg in L §2.
- **Cut and the Machete both exist.** HM Cut is still given in Ilex Forest, and the Machete is a key item from the Blackthorn Ranger Station. So a "Machete tree" in the catalog is a late gate (Blackthorn), not a Cut-equivalent early one. Decide which each catalog entry means.
- **`SAFARI_LURE` exists.** Mr. Pokémon trades a Red Scale for it; the crafting doc listed it as unconfirmed.
- **Crafters that already exist:**
  - Kurt: Apricorns → balls.
  - Pewter Forge: Brick Piece + Metal Powder → Iron Plate.
  - Mr. Pokémon: Red Scale → Safari Lure.
  - The berry greenhouse.
- **An existing mail errand:** the Route 35 gate Spearow carrying mail to the Route 31 NPC (vanilla's Kenya). It's the natural template for delivery errands.
- **Hale's mansion is in two places.** The Greenfield drafts put the Hale mansion there, while L49 puts Hale's Mansion on Route 43. Pick one.

## The table (New Bark → Goldenrod, badges 0–3)

| Area | TM / tutor | Crafting | Mail | Secret | Side area (D) |
|---|---|---|---|---|---|
| New Bark | — | — | Starter holds Elm's letter to Mr. Pokémon (M) | — | Elm's research field, hilltop meadow |
| Route 29 | — | — | — | Broken-fence spot for a return trip with Rock Smash (L §4) | Upper grove and woodland pond |
| Cherrygrove | Tutor: Bubblebeam, from the pier fisher (new; moved from the Goldenrod tutor) | — | — | — | Cherry grove and flower clearing |
| Route 30 | — | Mr. Pokémon (existing); the Berry House's fenced garden as a berry source (D) | Mr. Pokémon reads Elm's letter aloud; the letter is filed in the PC mailbox (M) | South-east pond Lure Ball (D) | Mr. Pokémon's hilltop, Hana's glade |
| Route 31 | — | — | Spearow mail errand finish (existing) | Hidden glade (D); Gloom Hollow is reached via Dark Cave's far side (L1, later) | Fenced orchard |
| Violet | Tutors: Mimic and Reflect, from Earl (new; moved from the Goldenrod tutor) | — | Academy lesson on mail and its first FLOWER_MAIL; a pen-pal errand starts here (new) | Trainer School Annex after the Zephyr Badge (L54); Rare Candy nook (D) | Earl's practice field |
| Route 32 | — | Fishing Guru on the new jetty: Karp Scale → lures (C, moved from Lake of Rage) | — | Smuggler's Tributary in the new east sea (L10): Rocket loot, **TM Toxic** (new) | Fisherman's cabin, rock islets |
| Union Cave | Tutors: Counter and Seismic Toss, from the Hikers' Rest (new) | Dig Site researchers: tier-1 "ancient" items (C, Ruins Scientist) | Found notes in the Gallery: template clue mail (M §4) | Drowned Quarter = the B2F Pillar Lake and waterfall alcove (L7) | Hikers' Rest, Echo Pool, Dig Site |
| Route 33 | **TM Sleep Talk** from the rest-hut sleeper (new) | — | — | — | Rain pond, rest hut |
| Azalea | **TM Curse** at the Slowpoke Pond (new) | Kurt + the Apricorn Grove (D); Charcoal apprentice → Kiln crafter (C); Herbalist's Hollow (L6) | Kurt's granddaughter's letters with Bill (M) | Herbalist's Hollow behind Kurt's (L6) | Apricorn Grove, Slowpoke Pond, woodlots |
| Route 34 / Greenfield | Tutor: Nourishment, at the breeder's cottage (new) | Greenfield flower terraces: plant compounds (C, Flower Shop) | Day Care couple's old love letter (M) | Hale mansion (D; see the conflict above) | Pasture, berry clearing |
| Ilex Forest | Tutor: Swords Dance, from the woodcutters, tied to Farfetch'd (new) | Charcoal Camp (D) / Charcoal Seam (L12) | Notes in Headbutt trees (M §4) | Old Logging Camp ≈ Woodcutters' Hollow (L5); GS Ball Shrine ≈ the drafted ILEX_SHRINE (L53) | Glade pond, shrine |
| Goldenrod (the Cross) | **TM restock stall** in the Lantern Market (new; see below); **TM Giga Drain** at the Conservatory (new); **TM Double Team** at the park stage (new); the Goldenrod tutor keeps Pay Day, Teleport, Tri Attack and the rest | Masons' Row / Old Quarry: a Brick Piece source and a Johto smith, mirroring Pewter Forge (new) | Pokécom Center as the post office: delivery errands via `checkpokemail` (M) | Magnet Tunnel (D): **TM Zap Cannon** (new) | Goldenrod Park, Lantern Isle, Old Quarry |
| Goldenrod Harbor | Customs House sells confiscated Kanto imports: **TM Protect, TM Hidden Power** (new) | Cargo Yard: SEA_GLASS ingredient (C) | Seafarers' Inn: sailors' letters for Olivine, a cross-region errand on SURF_MAIL (new) | Empty Drydock (D) | Harbor Light, breakwater |
| Route 36 | — | — | — | — | Woodland pond, tall-grass dell |

## The "more TM sets" idea: a restock stall

TMs are consumed (three uses per source; see the audit). The cheapest "second set" is a **restock vendor** that sells
copies of TMs the player has already received, gated on each `EVENT_GOT_TM*` flag. Goldenrod 5F already does this for
Headbutt and Pursuit, so the pattern exists. A Lantern Market stall (or the Harbor) could carry the early-game set,
and a later vendor (Olivine? Mahogany?) the mid-game set. This needs no new TMs and no compatibility bits.

## Not in the drafts yet (mid and late game)

These came up but belong to areas that haven't been drafted:

- **Flamethrower, Thunderbolt and Ice Beam before the E4** (A).
  - Flamethrower could go to the Charcoal Kiln line.
  - Ice Beam could go to Ice Path Hollow, as the veteran's coverage tutor (L §2).
  - Thunderbolt could go to the Olivine Lighthouse.
- **TM Psychic, TM Hyper Beam, TM Psych Up and TM Dream Eater:** Ecruteak / Burned Tower (L9 Watcher's Post) or Mahogany.
- **The Elemental tutor's Rock Slide** is already a TM at Mt. Mortar.
- **Remaining Goldenrod tutor moves** (Body Slam, Double-Edge, Mega Punch, Mega Kick, Substitute) could go to Routes 35–38.
- **L1 Gloom Hollow, L3 Mist Shrine, L16 Storm Watcher's Hut, L19 Herd Crossing, L51 Circus (Route 35):** mid-game secrets.
- **Lance's Dragonite letter on Route 3 (M §2):** Kanto.

## Decisions for shasocastris

1. Hale's mansion: Greenfield (drafted) or Route 43 (L49)?
2. The Goldenrod tutor: spread his moves out entirely, or keep him as the catch-all and add duplicates elsewhere?
3. Early TMs: are Toxic, Protect, Hidden Power and Curse acceptable before badge 3? The alternative is to gate them on story flags.
4. Egg rewards: add a `giveegg` command, or turn those rewards into gift Pokémon?
5. Restock stall: one vendor that grows with progress, or one per stage of the game?
