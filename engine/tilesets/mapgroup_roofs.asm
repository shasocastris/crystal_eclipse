LoadMapGroupRoof::
	; These tilesets support dynamic per-mapgroup roof tiles.
	ld a, [wMapTileset]
	cp TILESET_JOHTO
	jr z, .load_roof
	cp TILESET_JOHTO_MODERN
	jr z, .load_roof
	cp TILESET_BATTLE_TOWER_OUTSIDE
	ret nz
.load_roof
	ld a, [wMapGroup]
	ld e, a
	ld d, 0
	ld hl, MapGroupRoofs
	add hl, de
	ld b, [hl]
	; Winter snows the tileset's own roof too, e.g. the Ruins of Alph lab.
	call IsOutdoorWinter
	ld a, ROOF_SNOW
	jr z, .got_roof
	ld a, b
	cp -1
	ret z
.got_roof
	ld hl, Roofs
	ld bc, ROOF_LENGTH tiles
	rst AddNTimes

	ld d, h
	ld e, l
	lb bc, BANK(Roofs), ROOF_LENGTH
	ld hl, vTiles2 tile $0a
	jmp Get2bpp

IsOutdoorWinter:
; Returns z if so.
	call GetOutdoorSeason
	jr nc, .got_season
	ld a, -1
.got_season
	cp WINTER_F
	ret

GetOutdoorSeason:
; Returns nc and the season in a on a TOWN or ROUTE map, c elsewhere. Not the
; Orange Islands -- they are tropical.
	ld a, [wEnvironment]
	cp TOWN
	jr z, .outdoor
	cp ROUTE
	jr nz, .no_season
.outdoor
	ld a, [wCurRegion]
	cp ORANGE_REGION
	jr z, .no_season
	ld a, [wSeason]
	maskbits NUM_SEASONS
	and a ; nc
	ret

.no_season
	scf
	ret

LoadSeasonalTileset::
; Point wTileset at this season's twin of the tileset, if it has one. Collision
; and animation stay the tileset's own.
	call GetOutdoorSeason
	ret c
	ld c, a
	ld a, [wMapTileset]
	ld b, a
	ld hl, SeasonalTilesets
	ld de, SEASONAL_TILESET_LENGTH - 1
.find
	ld a, [hli]
	cp -1
	ret z
	cp c
	jr nz, .next
	ld a, [hl]
	cp b
	jr z, .found
.next
	add hl, de
	jr .find

.found
	inc hl
	ld de, wTilesetGFXBank
	ld bc, wTilesetBlocksBank - wTilesetGFXBank
	rst CopyBytes
	ld de, wTilesetBlocksBank
	ld bc, 3
	rst CopyBytes
	ld de, wTilesetAttributesBank
	ld bc, 3
	rst CopyBytes
	ret

INCLUDE "data/maps/roofs.asm"
INCLUDE "data/tilesets/seasonal_tilesets.asm"
