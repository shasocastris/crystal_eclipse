# Crystal Eclipse: Crafting System and New Item Brainstorm (Context for Claude Code)

Date: 2026-12-15
Project: Crystal Eclipse (pokecrystal-based ROM hack, RGBDS SM83 assembly, MBC3)

## How to use this doc

- This is a **brainstorm record, not a spec**. The owner (shasocastris) separates ideation from implementation. **Do not write code from this doc until he explicitly asks.**
- Tags: `[STRUCTURAL]` = grounded in code that was actually seen in the repo. `[PLACEHOLDER]` = idea, names and numbers are not final. `[VERIFY]` = assumed or recalled from vanilla, check against the repo before relying on it.
- Search the repo before acting. Project constants, flags and systems differ from vanilla (16-bit item IDs, 16-bit species indices, custom held effects).

## Established facts about the codebase

- `[STRUCTURAL]` Held effects are `HELD_*` constants in `constants/item_data_constants.asm`. Seen: `HELD_METAL_POWDER`, `HELD_PROLONG_SCREENS/WRAP/RAIN/SUN/SAND/HAIL`, 18 type boosts (`HELD_NORMAL_BOOST` through `HELD_FAIRY_BOOST`, including `HELD_STEEL_BOOST`), `HELD_QUICK_CLAW`, `HELD_FLINCH`, `HELD_AMULET_COIN`, `HELD_BRIGHTPOWDER`, `HELD_FOCUS_BAND`, `HELD_CRITICAL_UP`, `HELD_ESCAPE`, stat-up berries (`HELD_ATTACK_UP` etc.).
- `[STRUCTURAL]` Items are defined in `data/items/attributes.asm` via `item_attribute price, HELD_X, param, ...`. Type boosters use param `20` (20% boost, vs vanilla 10%).
- `[STRUCTURAL]` `data/types/type_boost_items.asm` maps `HELD_*_BOOST` to a type. Its comment lists METAL_COAT for Steel. shasocastris says he has since added `IRON_PLATE` as the Steel booster and left METAL_COAT as an evolution-only item. `[VERIFY]` the table's current state.
- `[STRUCTURAL]` Metal Powder is **species-locked**. `DittoMetalPowder` in `engine/battle/effect_commands.asm` checks the species is Ditto (`sub LOW(DITTO)` / `ret nz`), then checks the held item is METAL_POWDER, then multiplies Defense by 1.5. Light Ball and Thick Club follow the same species-lock pattern (`LightBallBoost`, `ThickClubBoost`).
- `[STRUCTURAL]` Evolution methods in `data/pokemon/evos_attacks*.asm`: `EVOLVE_LEVEL`, `EVOLVE_ITEM`, `EVOLVE_HAPPINESS` (with `TR_ANYTIME/MORNDAY/EVENITE`), `EVOLVE_STAT`. Trade-style evolutions appear converted to use-item evolutions (Mist Stone for Machoke and Kadabra, Sun Stone for Rhydon and Togetic, King's Rock for Poliwhirl to Politoed, Dragon Scale for Seadra). `[VERIFY]` that no `EVOLVE_TRADE` remains.
- `[STRUCTURAL]` `constants/pokemon_data_constants.asm` defines 22 happiness change types (`HAPPINESS_GAINLEVEL` through `HAPPINESS_RESTAURANT`) and `TREEMON_SCORE_BAD/GOOD/RARE` for Headbutt trees.
- `[STRUCTURAL]` The Kurt-style crafting system is already extended to multiple NPC crafters (per project notes). The reference template is Kurt's scripts, using `takeitem`/`giveitem`/`verbosegiveitem`. `[VERIFY]` exact file names (`maps/KurtsHouse.asm`, `engine/events/kurt.asm`).
- `[STRUCTURAL]` Known unimplementable moves due to engine gaps: Stealth Rock, Knock Off, Sucker Punch, Close Combat, Roost.
- Related systems: type-completion boost (12.5% damage bonus for catching all of a type; `DoTypeCompletionBoosts`, `CheckAllTypeSpeciesCaught`, `IsSpeciesCaught`), Wild Hunt storyline, Ruins of Alph refactor, seasons system (M2, planned).

## Design principles

- Diegetic, structurally grounded: every crafter needs an in-world reason to exist, and ingredients should come from places the player already visits.
- Focus on deepening RPG and narrative integration. Not interested in Nuzlocke modes, battle arenas, or artificial challenge.
- Authored control over difficulty and level scaling.
- Crafters unlock through story progress (e.g., after the Amphy cure, after the Wild Hunt, after Suicune).

## Crafting infrastructure options (no new engine work for basic recipes)

- `[STRUCTURAL-ish]` Basic recipes are script-only: `checkitem` for each ingredient, `takeitem`, then `verbosegiveitem`, with event flags per recipe. Kurt's tutor/menu pattern is the template.
- Variants discussed: instant swap (move-tutor payment style), delayed delivery with a phone callback, Pokédex-gated recipes (`readvar VAR_DEXCAUGHT`, or `IsSpeciesCaught`).

## Candidate crafter NPCs `[PLACEHOLDER]`

All NPC identities and dialogue below are recalled from vanilla unless noted. `[VERIFY]` each NPC exists and what they currently do in this repo.

| NPC / location | Theme | Unlock idea |
|---|---|---|
| Charcoal Kiln Boss (Azalea) | Fire/wood refinements | Repeat crafter after the initial Charcoal |
| Moomoo Farm Owner | Milk/hide items | After Wild Hunt resolution |
| Blackthorn Dragon's Den Elder | Dragon materials, late game | Late Kanto progress |
| Ruins of Alph Scientist | Unown/ancient items | Tier 1 early, Tier 2 post-Suicune |
| Celadon Flower Shop owner | Plant and apricorn compounds | Anytime |
| Cianwood Pharmacist | Status medicine, tonics | After Amphy is cured |
| Lake of Rage Fishing Guru | Lures, water items | Show a Magikarp for a Karp Scale |
| Ecruteak Dance Theater Granny | Blessing/happiness items | Post-Wild Hunt |
| Mahogany Grandma ("special shop") | Ice Path relics | Retool from plain Mart |
| Olivine Lighthouse Keeper | Sea/electric/steel smithing | Post-Amphy |
| Jasmine | Steel items | Thank-you after the lighthouse |

## Recipes and items proposed `[PLACEHOLDER]`

Effects and balance are untested.

- **Charcoal Kiln:** Cinder Ash (cures burn, brief Fire boost); Smoke Screen Pellet.
- **Moomoo Farm:** Moomoo Butter (burst-heal held item); Cream Berry (heal 80, cure confusion).
- **Dragon Elder:** Dragon Talisman (survive one OHKO); Tauros War Charm (Normal +10% damage, flinch chance).
- **Ruins Scientist:** Alph Tablet (Sp.Atk +2 consumable); Unown Lens (Psychic boost + accuracy); Tier 2 Cipher Stone (Hidden Power scaling with Pokédex completion).
- **Flower Shop:** Herb Bundle (Grass boost); Pollen Cloud (sleep consumable); Mega Mulch (friendship gain); Verdant Mantle.
- **Cianwood:** Compound Salve (cure first status per battle); Restorative Tonic (revive, no happiness penalty); Antivenom Paste.
- **Fishing Guru:** Master Lure; Angler's Charm; Karp Scale (ingredient).
- **Dance Theater Granny:** Wolfsbane Sprig (anti-infatuation); Spirit Wreath; Shrine Offering (happiness consumable).
- **Mahogany Grandma:** Glacier Core (upgraded Icy Rock); Frost Lens; Tundra Seal.
- **Olivine Keeper:** Beacon Shard; Lighthouse Lens (+10% accuracy); Iron Filament.
- **New raw ingredients:** ICE_SHARD (Ice Path), SEA_GLASS (Routes 40/41), DRIED_HERB, BLUE_CRYSTAL (post-Ruins), WOLF_BARK, TAUROS_HORN (Wild Hunt herd leader), KARP_SCALE.

Note: several recipes above use vanilla item names assumed to exist (STAR_PIECE, BRICK_PIECE, BIG_PEARL, etc.). `[VERIFY]` each against `constants/item_constants.asm`.

## Specific design threads

### STEEL_PLATE (most concrete item so far) `[VERIFY]` constants and values

- Concept: Steel-type boost (like IRON_PLATE) **plus** a 1.5x Defense multiplier, for **any** holder (Metal Powder without the Ditto lock).
- Requires new engine code: a new `HELD_` constant near `HELD_METAL_POWDER` (`$42`), plus a handler copied from `DittoMetalPowder` with the species check removed (roughly 15-20 lines). A Steel boost and a Defense multiplier are different held effects, so decide how one item carries both (a combined effect handler, or one effect id checked in both places).
- Crafter: Jasmine (post-lighthouse thank-you).
- Balance: reasonable at Gen 2 stat values, and mostly makes physical Steel walls more specialized. Fragile Steel types (Scizor, Forretress) feel it most.

### Sandstorm-starting item with holder immunity `[PLACEHOLDER]`

- "Start Sandstorm on switch-in" needs a new engine hook (no existing "weather on entry" effect). Cheaper approximation: a consumable weather starter, or a Smooth Rock variant.
- Immunity is mostly redundant because Rock, Ground and Steel types are already immune.
- Ingredient idea: SMOOTH_ROCK + STAR_PIECE + BRICK_PIECE. Crafter idea: Mahogany Grandma or the Dragon's Den Elder. Name candidates: Sand Mantle, Desert Core, Storm Rind, Grit Stone.

### Balance of upgraded type boosters

- Existing boosters are already 20%. STAB is 50%, so a further flat bump is modest. Real risks: mono-type specialists reachable early, stacking with the 12.5% type-completion bonus, and special attackers.
- Mitigation: gate superior versions behind late-game crafters.

## Mechanics gap review (latest turn)

Gaps identified as justification for new items `[PLACEHOLDER]`:

- **Evolution:** no reward for staying unevolved, so an Eviolite-style charm (+50% Def/SpDef if the holder can still evolve) is a candidate. It fits the Rocket-Golbat narrative and the happiness lines. It needs an "has evolution entry" lookup. Also no held-item evolution method (a new method byte would allow Razor Claw / Electirizer / Magmarizer-style lines, if those species exist).
- **Catching:** no ball cares about new species. A Collector's Ball (bonus on species not yet registered) could hook `IsSpeciesCaught`. Bait for Headbutt trees (reroll `TREEMON_SCORE_*`) and for fishing.
- **Battle:** 18 offensive type boosters but no type-specific defense apart from Metal Powder. Defensive "ward" items or resist berries are the largest asymmetry (best candidate to expand next). `HELD_PROLONG_WRAP` has no counter, so a Shed Shell-style item is a candidate. More species-locked items for overlooked species (Magikarp via Karp Scale, Dunsparce, Delibird, Smeargle).
- **Growth:** vitamins cap out and nothing resets stat exp, so a respec item (crafter: Cianwood Pharmacist) is possible. No held item amplifies happiness gain, so a Soothe Bell-style item is possible, pairing with Olivine Restaurant and Shrine Offering.

## Corrections and caveats on earlier chat statements

- Earlier replies named a `SAFARI_LURE` item, a Dragon Scale constant at `$005D`, and an `ITEMMENU_CURRENT` attribute as existing. None of these were confirmed in repo output. `[VERIFY]` or ignore.
- Several NPC descriptions (Olivine Lighthouse Keeper, Mahogany Grandma, Dragon's Den Elder, Dance Theater Granny) came from vanilla recall and were not checked against this repo's maps.
- The crafter-NPC roster was an ideation exercise. Some NPCs may already be used by the existing crafting system.

## Suggested next steps (only when the owner asks)

1. Pick one gap to expand (the defensive ward family was recommended).
2. Audit existing crafters and recipes in the repo so new ones don't collide.
3. Verify the `[VERIFY]` items above.
4. If approved, write a handoff spec for the engine-touching items (STEEL_PLATE handler, Eviolite lookup, Collector's Ball hook) separately from the script-only recipes.
