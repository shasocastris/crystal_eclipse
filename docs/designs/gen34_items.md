# Gen 3/4 items worth adding (brainstorm, 2026-12-15)

Ideas only. The list was checked against `constants/item_constants.asm` so it
doesn't repeat what's already in the game. **Already present:** Eviolite,
Razor Claw, Protector, Dubious Disc, Up-Grade, the status Guards, all four weather
rocks, Light Clay, Grip Claw, Iron Plate, Safari Lure, the Poké Flute, and a move
reminder at Lake of Rage.

Cost key:
- **S** = script or crafting only.
- **F** = a new field/bag use (item effect), with no battle code.
- **B** = new battle code (a held effect or an in-battle use).

## The flutes (G3), for the Ashfall glassblower

In Gen 3–4 the flutes are reusable, which makes them a good crafting reward: craft once, keep forever.

| Flute | Effect | Cost |
|---|---|---|
| Blue Flute | Wakes one Pokémon from sleep, in or out of battle | F, B: reuse the Awakening effect, but don't consume it |
| Yellow Flute | Cures confusion in battle | B: a battle-only use; it clears the confusion substatus |
| Red Flute | Cures infatuation in battle | B: as above, for the attract substatus |
| White Flute | Raises the wild encounter rate | F: a step-counter toggle, like Repel in reverse |
| Black Flute | Lowers the wild encounter rate (but not to zero, unlike Repel) | F: the same hook |

Black and White are the more useful pair: they make grinding or exploring an area easier without being a Repel.

## Honey and swarms (shasocastris's idea)

- **Honey (G4):** use it in the field on a route, and a swarm starts there until the day rolls over.
- **The engine already has swarms.** The phone calls set the Dunsparce and Yanma swarm maps, and `engine/overworld/wildmons.asm` checks `SwarmGrassWildMons` before the normal table (and before season tables). Honey would add:
  - a field-use item effect that looks up the current map in a new `HoneySwarmMaps` table;
  - if found, it stores that map as the honey swarm and sets a daily engine flag; otherwise it shows "Nothing happened";
  - a third check next to Dunsparce and Yanma in `wildmons.asm`, which reads the honey swarm tables (same format as `swarm_grass.asm`).
- **Constraints:** only one free daily flag is left (`ENGINE_UNUSED_FLAG_7`, per the Ice Path Hollow notes). Honey needs that one or a reuse. The honey swarm needs its own map slot (2 bytes of WRAM).
- **Design shape:**
  - Each route with a honey table gets one signature swarm species. This fits the curve plan's "each pocket has a signature species" rule. Example: Heracross on the Kurogane woodland route, Shroomish at Hollowmourn, Pineco on Route 36.
  - Honey can't be bought; it's crafted (below), so swarms stay a deliberate choice.
  - Optional: Honey used on a Headbutt tree rolls a better `TREEMON_SCORE`. That covers the crafting doc's "bait for Headbutt trees" gap with the same item.
- **Source:** a beekeeper crafter, at Sunleaf Terraces (the berry farm) or a hive house in Kurogane, who turns berries into Honey. That gives berries from the greenhouse a second use.

## Balls (G3/G4), for the Kurogane ball master

`BallMultiplierFunctionTable` (`engine/items/item_effects.asm`) is a list of ball → routine pairs, so each new ball is one table row plus a short multiplier routine. Cost: B (catch code only, small).

| Ball | Condition | Data it needs |
|---|---|---|
| Net Ball | Water or Bug types | species types |
| Dive Ball | Wild Pokémon met while surfing or fishing | battle type / player state |
| Nest Ball | Lower level, better catch | wild level |
| Dusk Ball | Night or in caves | time of day, map environment |
| Quick Ball | First turn | turn counter |
| Timer Ball | Grows with the number of turns | turn counter |
| Repeat Ball | Species already caught | `IsSpeciesCaught` (already used by type completion) |
| Luxury Ball | Happiness grows faster | a happiness hook, not catch code |
| Heal Ball | Heals the caught Pokémon | post-catch hook |

Repeat Ball has an obvious twin: the crafting doc's **Collector's Ball** (bonus for species *not* caught). One ball could cover one, or the two could be crafted as a pair.

## Crafting materials and their products (G3/G4 precedent)

| Item | Gen 3/4 use | Here | Cost |
|---|---|---|---|
| Soot Sack + ash | Collect ash for flutes | Ashfall Vents (hidden ash piles = S; collect-by-walking = F) | S or F |
| Shoal Salt, Shoal Shell | → Shell Bell | Tidecall Reef low tide | S |
| Red/Blue/Yellow/Green Shard | Trade for evolution stones | Dig-site and quarry finds, traded to a hunter NPC | S |
| Heart Scale | Pays the move reminder | Currency for the Lake of Rage reminder, found on beaches | S (a change to the reminder's cost) |
| Mulch (Growth, Damp, Stable) | Speeds or slows berry growth | Greenhouse inputs | F + greenhouse code |
| Lava Cookie / Old Gateau | Full heal (local specialty) | Ashfall and Ecruteak specialty foods | S + reusing the Full Heal effect |

## Held items

Most of these are B. They're listed so they can be gated behind late crafters.

| Item | Effect | Note |
|---|---|---|
| Shell Bell | Heals 1/8 of the damage dealt | Tidecall crafting reward |
| Soothe Bell | Faster happiness gain | Pairs with the happiness evolutions; cheap (happiness code, not battle) |
| White Herb | Restores lowered stats, once | |
| Mental Herb | Cures infatuation, once | Fits the Red Flute theme |
| Shed Shell | Always lets the holder switch | Counters `HELD_PROLONG_WRAP` (a crafting-doc gap) |
| Big Root | Boosts draining moves | Grass support |
| Black Sludge | Leftovers for Poison types, damages others | |
| Toxic Orb / Flame Orb | Poisons/burns the holder | Only useful with abilities or Facade; probably skip |
| Focus Sash | Survives one OHKO at full HP | Overlaps the crafting doc's Dragon Talisman; pick one |
| Expert Belt | Boosts super-effective hits | |
| Muscle Band / Wise Glasses | Small physical/special boost | |
| Choice Band / Specs / Scarf | Locks the move, big boost | Needs move-lock code; the most work |
| Life Orb | Boost with recoil | |
| Wide Lens / Zoom Lens | Accuracy | The crafting doc's Lighthouse Lens is effectively the Wide Lens |
| Lagging Tail / Iron Ball | Moves last | Trick-room-less, so niche; skip |
| Macho Brace / Power items | Faster stat growth | Gen 2 stat exp makes these different; a training-town idea |
| Resist berries (Occa etc.) | Halve one super-effective hit | The crafting doc's "defensive wards" family |

## Gen 4 evolution items

Today the Gen 4 evolutions reuse catch-all items:
- Moon Stone evolves Ambipom, Annihilape, Honchkrow, Lickilicky and Mismagius.
- Fire Stone evolves Magmortar, and Thunderstone evolves Electivire.
- Mist Stone evolves Dusknoir.

Splitting them out would give each one a home and a quest:

| Item | Would evolve | Possible home |
|---|---|---|
| Dusk Stone | Honchkrow, Mismagius | Hollowmourn Wood |
| Reaper Cloth | Dusknoir | Hollowmourn Wood |
| Magmarizer | Magmortar | Ashfall Vents |
| Electirizer | Electivire | Tidecall / Olivine Lighthouse |
| Razor Fang | Gliscor (instead of Razor Claw) | Cliffwind Routes |
| Shiny / Dawn Stone | Togekiss, and others as needed | Charicific / Rimefrost |

This is optional: it costs items and evolution edits, and it's a balance decision about how easy those evolutions should be.

## Key items (G3/G4)

| Item | Use | Note |
|---|---|---|
| Vs. Seeker | Trainer rematches | The phone system covers this; probably skip |
| Go-Goggles | Cross sandstorm areas | Only if a sandstorm weather zone gates an area (M4 weather) |
| Wailmer Pail-style watering can | Waters berries | Greenhouse/berry garden; the Squirtbottle could double as it |
| Poké Radar | Chains | Needs the ambient-Pokémon work; skip |

## Suggested first picks

1. **Honey** (swarms + Headbutt bait). It reuses the swarm engine, and it gives every pocket's signature species a mechanic.
2. **Black and White Flutes.** Exploring 4x larger maps makes encounter control matter.
3. **Three balls:** Net, Dusk, Repeat/Collector's. Small catch code, a clear crafting home.
4. **Shell Bell and Soothe Bell:** a crafting payoff for two new areas.
5. **Shards:** script-only, and they give dig sites and quarries a reward loop.
