# Decoration Mart (Branch 150)

Sell decorations straight into the player's room: the mart sets the
decoration's event flag on purchase instead of giving an item. Frees the
17 decoration item constants and lets dolls be sold without new items.

## Current state (core @ bcff0c095)

17 items, `0089`–`0099`, exist only to be bought and "used" to set a flag:

| Items | Sold at | Mart / type |
|---|---|---|
| MAGNA/TROPIC/JUMBO_PLANT | Goldenrod Flower Shop | `MART_FLOWER_SHOP`, `MARTTYPE_FLOWER` |
| PINKBED, POLKADOTBED, PIKACHUBED | Azalea Lumber Yard | `MART_LUMBER_YARD`, `MARTTYPE_STANDARD` |
| NES, N64, VIRTUALBOY, FCOM | Saffron Game Stop | `MART_SAFFRON_GAME_STOP`, `MARTTYPE_STANDARD` |
| RED/BLUE/YELLOW/GREENCARPET | **not sold anywhere** | — |
| PIKACHU/CLEFAIRY/JIGGLYPUFF_POSTER | **not sold anywhere** | — |

No script gives any of them (`giveitem` grep is empty). Mom's phone and
Mystery Gift already set decorations without items and are unaffected.

Known bug on core: Red/Blue/Yellow Carpet and Pikachu/Clefairy Poster
jump to `OpenGameSystem` (wrong "sent home" text). Fixed uncommitted on
149; moot here because the handlers are deleted.

## Design

### Data

Deco lists live in `data/items/marts.asm` beside the item marts and keep
their `MART_*` IDs, so `pokemart` is unchanged:

```
MartLumberYard:
	db 3 ; # decorations
	deco_mart_item DECO_PINK_BED,     45500
	deco_mart_item DECO_POLKADOT_BED, 52000
	deco_mart_item DECO_PIKACHU_BED,  65000
```

`deco_mart_item` = `db DECO_*` + `dw price` (3-byte stride).

Store `DECO_*`, not `DECOFLAG_*`: `DecorationFlagAction`,
`GetDecorationName` and `DecorationMenuFunction` all take `DECO_*`
directly; a `DECOFLAG_*` must go through `GetDecorationID` first.
`mom_phone.asm` already uses `DECO_*`.

Keep the existing item prices (table above). Carpets/posters: 12500 /
7500 / 4000 / 5000 from their current attributes unless re-priced.

### Mart mode

`GetMartDialogGroup.MartTextFunctionPointers`' third byte already picks
the quantity routine (0 standard, 1 bargain, 2 rooftop). Add **3 = deco**.

- New `MARTTYPE_DECO`: buy-only, generic decor-clerk text, used by the
  Lumber Yard and the Game Stop (both switch from `MARTTYPE_STANDARD`,
  which loses their Sell option — intended).
- `MARTTYPE_FLOWER` becomes deco mode too (its only mart is plants), so
  the Flower Shop keeps its own lines. Rewrite `_FlowerShopHowManyText` /
  `_FlowerShopFinalPriceText` / `_FlowerShopPackFullText` for qty-1 decor.

Both loaders call `ReadDecoMart` instead of `FarReadMart`.

### Engine (`engine/items/mart.asm`, bank 5)

1. **`ReadDecoMart`** — copy `DECO_*` bytes into `wCurMartItems`,
   terminate with -1, convert each `dw` price via `GetMartPrice` into
   `wMartItemNBCD`. No `GetItemIDFromIndex`.
2. **`MenuHeader_DecoBuy`** — copy of `MenuHeader_Buy` with:
   - name: `dba DecorationMenuFunction` (bank 9, already reads
     `wMenuSelection` and places the name at `de`)
   - price: the existing `.PrintBCDPrices`
   - function3: new `DecoMartDescription` — clear the description box and
     the top-left box; if owned (`DecorationFlagAction`, `CHECK_FLAG`)
     print "OWNED". Must not call `UpdateItemDescription` (it would read
     the DECO id as an item id).
   `BuyMenuLoop` loads `MenuHeader_Buy` unconditionally — pick by mode.
3. **`DecoMartAskPurchaseQuantity`** (mode 3) — quantity 1; if already
   owned print `MARTTEXT_SOLD_OUT` slot ("You already have one") and
   return carry; else load price (stride 3) into `hMoneyTemp`.
4. **Confirm** — `MartConfirmPurchase` calls `PartyMonItemName`; for deco
   mode call `GetDecorationName` instead. Check which buffer the price
   text reads (`text_ram wStringBuffer2` in the Flower Shop text);
   `GetDecoName` builds into `wStringBuffer2` before copying out.
5. **Purchase** — in deco mode skip `ReceiveItem` **and** the
   `wBargainShopFlags` `FlagAction`. That flag field is one `dw`; a deco
   list index ≥16 would write past it. Set the flag with
   `DecorationFlagAction` / `SET_FLAG`, take money, play the sound,
   print "sent to your room" in the `MARTTEXT_HERE_YOU_GO` slot.
   `MARTTEXT_BAG_FULL` is unused in deco mode.

### Removals

For all 17 items: constants (`constants/item_constants.asm`), names,
descriptions, `data/items/attributes.asm`, `ItemEffects` entries, and
the `*Effect` / `OpenPlant` / `OpenBed` / `OpenGameSystem` /
`OpenCarpet` / `OpenPoster` routines plus their `_Sent*HomeText`.
Keep `NormalBoxEffect` / `GorgeousBoxEffect` (trophies stay items).
`EVIOLITE` moves down to `0089`. Run `utils/item_lint.py`.

## Constraints

- **10 entries per mart.** Prices live in `wMartItem1BCD`–`wMartItem10BCD`;
  `wCurMartItems` is 15 bytes. Fine for the three current shops; dolls
  need either several lists or more BCD slots (it's a WRAMX union — check
  the largest sibling before growing it).
- **Save break.** Removing items shifts every later item index; saved
  bags/PC/held items change meaning. Ship with the v1.0 save break.
- **Bank 5 is full** (`bank5` + `Load Map Part` pinned; floaters fill the
  rest). Growth pushes `Winter Tileset GFX JohtoModern`, `Enemy Trainer
  Parties 3` etc. elsewhere — fine while they float; confirm after
  building. Deleting the effect handlers frees space in the item-effects
  bank, not bank 5.
- Text: 18 chars/line, `python3 utils/dialogue_lint.py --changed core`.
- `jmp`/`jr` per `optimize.py`; no new warnings.

## Follow-up: dolls

23 small dolls + 3 big dolls (`DECO_*_DOLL`). Not part of this branch
unless a shop is chosen. Options: a toy shop with lists split by clerk
(≤10 each), or grow the mart buffers.

## Open questions

1. Where do carpets and posters sell? (Goldenrod Dept Store 5F? Celadon?)
2. Doll shop location and whether dolls stay partly Mom-only.
3. Does anything still need an item form of a decoration (gift NPCs,
   trades)? None found on core.

## Test plan

- Each shop: names and prices render; CANCEL works; description box
  shows nothing / "OWNED".
- Buy with enough money → flag set, money taken, decoration appears in
  the room PC's list. Buy again → "already have", no charge.
- Not enough money → no-money text, no flag.
- Item-mart regression: Cherrygrove, Bargain Shop, Rooftop Sale, a
  pharmacist still buy and sell normally.
- Bag/PC after the item shift: Eviolite and key items show correctly.
