# Ambient Overworld Pokémon — Design Notes

Status: DISCUSSION ONLY (2026-11-29). No code written.

Goal: populate routes with non-aggressive, wandering Pokémon for immersion.

## The map-group sprite limit is already gone

Vanilla pokecrystal loads a fixed sprite set per map group
(`data/maps/outdoor_sprites.asm`, `MAX_OUTDOOR_SPRITES` = 23), so every outdoor
map in a group shares one pool of 23 sprites.

CSE removed that:

- `outdoor_sprites.asm` is deleted. `MAX_OUTDOOR_SPRITES` is still defined in
  `constants/map_data_constants.asm` but nothing uses it.
- `GetSpriteVTile` (`home/map_objects.asm`) gives each object struct a fixed
  piece of VRAM (12 tiles; struct index → VRAM bank and offset). A sprite's
  graphics load into that piece when the object spawns.
- So the number of unique sprites is limited only by how many objects exist at
  once, not by the map group.

If something that looks like the old limit shows up, it's one of the limits
below.

## Limits that actually apply

1. **Object slots.** `NUM_OBJECT_STRUCTS` = 13 (player + follower + 11 others).
   `NUM_OBJECTS` = 19 (player, follower, 17 `object_event`s per map). Ambient
   Pokémon compete with trainers, item balls, Cut trees and boulders.
2. **Hardware OBJ palettes. This is the main bottleneck.** There are 8 slots:
   the player takes one, the follower takes one (its two-colour pair palette,
   `FIRST_FOLLOWER_PAIR_PAL`), and weather reserves slot 6 (`PAL_OW_WEATHER`)
   while particles are showing. That leaves about 4–5 for everything else on
   screen. When they run out, `CheckForUsedObjPals`
   (`engine/gfx/dynamic_pals.asm`) puts something in the wrong colours.
3. **Sprite limits (OAM).** The hardware draws 40 sprites total and 10 per
   scanline. A 16×16 object uses 4. Weather takes OAM 0–11, which leaves room
   for about 7 objects. Three objects side by side on one row will flicker.

The useful question is how to get the most variety out of about 5 palettes and
a few spare object slots.

## Approaches

### A. A general version of the follower sprite (recommended)

The follower system already has per-species overworld art
(`gfx/following_sprite_pointers.asm`), the two-colour palette builder
(`CopySpritePal`) and the code that loads both. Add an ambient sprite (e.g.
`SPRITE_AMBIENT`) whose species comes from a field on the `object_event`
instead of from the lead Pokémon (`SPRITE_FOLLOWER` is tied to the lead).

- Every species gets an overworld sprite with no new art and no per-species
  sprite constants.
- Behaviour is just movement data: wander or stand still; talking to it plays
  a cry and a line of text.

### B. Pick the species from the encounter table

In a map-load callback (`MAPCALLBACK_OBJECTS` / `MAPCALLBACK_SPRITES`), choose
1–3 species from the map's current wild table and assign them to reserved
ambient object slots.

- Each route shows what actually lives there, and it tracks time of day, season
  and later the seasonal Pokémon plan (`docs/` seasonal spec) automatically.
- Approach A is what makes this practical.

### C. Fixed variable sprites

Use the existing `SPRITE_VARIABLE` mechanism (`wVariableSprites`) with a map
callback, as some vanilla events do.

- Cheap and fine for a few set pieces, like a Pokémon that's always by one pond.
- There are few variable-sprite slots, so it doesn't scale to every route.

### D. Plain sprite constants with NPC palettes

Add `SPRITE_<MON>` entries the way `SpriteMons` (`data/sprites/sprite_mons.asm`)
already does, and colour them with the shared `PAL_NPC_*` palettes instead of
each species' real colours.

- Each palette can be shared by any number of objects, so you never run out.
- Looks worse: a green Bulbasaur and a green Oddish look alike.

## Keeping palettes under control

- **Use shared palettes on crowded maps.** Real species colours where there's
  room, a shared `PAL_NPC_*` palette where there isn't.
- **Budget by area.** Each route gets one or two ambient Pokémon, chosen so they
  don't need more than 1–2 extra palettes beyond the trainers.
- **Cut back during weather.** When weather is active, spawn fewer ambient
  Pokémon or none, because weather has already taken a palette slot and 12
  sprites.
- **Spawn them away from the player.** Place them off screen so the object
  system loads them as you approach. That avoids a burst of palette and VRAM
  loading in the middle of a frame.

## Making them feel alive (all cheap)

- Movement that runs away when you get close (a custom movement function), a
  rustle in the grass (`EMOTE_GRASS_RUSTLE` is already loaded outdoors), or
  vanishing into tall grass.
- A cry when you talk to them, plus short text like "It's watching you warily."
  Mind the 18-character line limit.
- Water Pokémon on surf tiles, using the follower's `ON_WATER` handling.
- Nothing needs to be saved: no event flags, no save-format change.

## Recommendation

A plus B: a follower-style ambient sprite whose species comes from the encounter
table, at most 1–2 per route, using shared palettes when the screen is busy.

## Open questions

- Can the per-object species fit in an existing `object_event` field, or does
  it need a new one?
- Reserve fixed ambient `object_event` slots per map, or spawn them
  dynamically into free object structs?
- Should talking to one ever start a battle (optional encounter), or stay
  purely cosmetic?
- How to rank which objects keep their real colours when palettes run out.
