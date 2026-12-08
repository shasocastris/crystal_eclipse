MACRO seasonal_tileset
; season, tileset, twin's labels (Tileset<name>vTiles2GFX etc.)
	db \1, \2
	dba \3vTiles2GFX
	dw \3vTiles4GFX, \3vTiles5GFX
	assert BANK(\3vTiles4GFX) == BANK(\3vTiles2GFX) && BANK(\3vTiles5GFX) == BANK(\3vTiles2GFX), \
		"a twin's three graphics must share a bank"
	dba \3Meta
	dba \3Attr
ENDM

DEF SEASONAL_TILESET_LENGTH EQU 2 + 7 + 3 + 3

; An outdoor tileset's twin for one season: its own graphics, blocks and
; attributes, with the same block ids. LoadSeasonalTileset swaps it in.
SeasonalTilesets:
	seasonal_tileset WINTER_F, TILESET_JOHTO,                TilesetJohtoWinter
	seasonal_tileset WINTER_F, TILESET_JOHTO_MODERN,         TilesetJohtoModernWinter
	seasonal_tileset WINTER_F, TILESET_BATTLE_TOWER_OUTSIDE, TilesetBattleTowerOutsideWinter
	seasonal_tileset WINTER_F, TILESET_KANTO,                TilesetKantoWinter
	seasonal_tileset WINTER_F, TILESET_PARK,                 TilesetParkWinter
	db -1
