# Goldenrod Harbor (draft, 2026-11-24)

A new 32x26 map (johto_modern, buffer 1216/1300) west of Goldenrod West: Lantern Isle in pass 2 (`../goldenrod2/`). Harbor Road arrives over the buoyed Shipping Channel from Lantern Isle's drawbridge.

Build: `./render.sh` runs these steps:
1. `build.py` writes `harbor.amap`, plus `w_harborday.amap`: Lantern Isle with the drawbridge lowered and the Bridge Keeper stepped off the deck.
2. `amap.py` renders both maps, day and night.
3. `check.py --stitch` runs pass 2's checker (`../goldenrod2/check.py`, `run()`) over all five maps on Harbor day, and stitches `goldenrod_harbor.png` and `goldenrod_harbor_nite.png`.

## Checks

- **Walk.** It walks from the Route 35 gate and reaches every Harbor door, sign and item on foot. The exceptions are all intended:
  - the two Swimmers, which need Surf;
  - the Magnet Tunnel, which is still sealed.
- **Padding.** The Harbor has no visible mismatches. The only one left anywhere is pass 2's seawall end post, seen from the north map's bay.

## The map

- **Harbor Road** (rows 10–11) comes in on a railed pier from the east edge. Its rows 9–12 are pier and fences, matching Lantern Isle's drawbridge rows 7–10 at offset 2.
- **North side of the road:**
  - the **Seafarers' Inn**: no Pokémon Center, an inn with a PC, per the no-Center design;
  - the **Harbormaster**;
  - the **Customs House**;
  - the 7-wide **Ferry Terminal**;
  - a plaza with the ticket kiosk;
  - the fenced **Cargo Yard**: sheds, the Warehouse Office, a Dockworker, and a Shady Sailor by the warehouse.
- **South side:**
  - The **Ferry Pier** (cols 5–6) runs out into the Basin opposite the Terminal.
  - The **Drydock** (cols 19–22) is an empty slip: the new ferry isn't built yet.
- **The Basin** is closed by a **breakwater** (down col 2, then along row 21) that leads to the **Harbor Light**, a tower on its own platform. It's built from Radio Tower pieces; door (41,43). The Lighthouse Keeper is there, a Fisher stands on the breakwater, and a hidden BIG_PEARL is on it.
- **The Shipping Channel** runs along the east edge: buoys on cols 29–30 here and on cols 1–2 of Lantern Isle. Swimmers in the Basin and the channel need Surf.
- **The west edge** is open sea, with room for a future sea route.

## Hooks

- **Harbor day:**
  - A `changeblock` lowers the drawbridge on Lantern Isle: cols 1–2, rows 8–9 to brick, and rows 7 and 10 to fences.
  - The isle's west connection is added.
  - The Bridge Keeper moves off the deck.
- **The ferry:**
  - The Terminal sells tickets. The routes are open; one idea is a run to the Orange Islands (M3) or to Olivine.
  - There's no ship art, so the ferry either docks alongside the pier or arrives in a scene that fades it in.
  - The empty Drydock gives a reason for a delay: the new ferry is still being built.
- **Smuggling:** the Shady Sailor and the Warehouse Office could tie into the S.S. AQUA Rocket arc, through the cargo yard.
- **Harbor Light:** a lighthouse keeper's errand, with a STAR_PIECE on the platform.

## Implementation notes

- **New map:** GOLDENROD_HARBOR, sharing the Goldenrod landmark.
- **Connections:**
  - Harbor east → GOLDENROD_WEST at offset 2.
  - GOLDENROD_WEST west → GOLDENROD_HARBOR at offset −2.
  - Add both on Harbor day. Before then, Lantern Isle's west edge is closed, so Surfing to the landing leads nowhere.
- **Compressed blocks:** 267 B. The lowered-bridge isle is not a separate map; it's a `changeblock` on GOLDENROD_WEST.
- **Interiors:** Inn, Harbormaster, Customs House, Ferry Terminal, Warehouse Office and Harbor Light.
- **Objects:** 8 NPCs/trainers, 4 signs, 3 items.
- **Art gaps:**
  - no ship;
  - no bridge-deck block (the lowered bridge reuses the causeway's brick and fences);
  - no crane or crate block for the Cargo Yard;
  - the light tower is Radio Tower art.
- **Pass 1:** if pass 1 (`../goldenrod/`) is used instead, the Harbor's road has to move to meet that map's Harbor Road on its rows 5–6, and the channel and buoys are dropped. The quay, basin and light still work as drawn.
