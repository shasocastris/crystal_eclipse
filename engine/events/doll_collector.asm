DEF NUM_COLLECTIBLE_DOLLS EQU 23

CheckAllDollsOwned:
; wScriptVar = TRUE if every doll decoration is owned.
	ld hl, .Dolls
	ld d, NUM_COLLECTIBLE_DOLLS
.loop
	ld a, [hli]
	push hl
	push de
	ld b, CHECK_FLAG
	farcall DecorationFlagAction
	pop de
	pop hl
	ld a, c
	and a
	jr z, .done ; a = FALSE
	dec d
	jr nz, .loop
	ld a, TRUE
.done
	ld [wScriptVar], a
	ret

.Dolls:
	db DECO_PIKACHU_DOLL
	db DECO_SURF_PIKACHU_DOLL
	db DECO_CLEFAIRY_DOLL
	db DECO_JIGGLYPUFF_DOLL
	db DECO_BULBASAUR_DOLL
	db DECO_CHARMANDER_DOLL
	db DECO_SQUIRTLE_DOLL
	db DECO_POLIWAG_DOLL
	db DECO_DIGLETT_DOLL
	db DECO_STARYU_DOLL
	db DECO_MAGIKARP_DOLL
	db DECO_ODDISH_DOLL
	db DECO_GENGAR_DOLL
	db DECO_SHELLDER_DOLL
	db DECO_GRIMER_DOLL
	db DECO_VOLTORB_DOLL
	db DECO_WEEDLE_DOLL
	db DECO_GEODUDE_DOLL
	db DECO_MACHOP_DOLL
	db DECO_TENTACOOL_DOLL
	db DECO_BIG_SNORLAX_DOLL
	db DECO_BIG_ONIX_DOLL
	db DECO_BIG_LAPRAS_DOLL
.DollsEnd:
	assert .DollsEnd - .Dolls == NUM_COLLECTIBLE_DOLLS

GiveSurfPikachuMoves:
; Set the moveset of the Pikachu just given by givepoke.
; wScriptVar is givepoke's result: 0 = last party mon, 1 = wBufferMon.
	ld a, [wScriptVar]
	and a
	jr nz, .box
	ld a, [wPartyCount]
	dec a
	ld hl, wPartyMon1Moves
	call GetPartyLocation
	ld d, h
	ld e, l
	jr .GiveMoves

.box
	ld de, wBufferMonMoves
	call .GiveMoves
	farjp UpdateStorageBoxMonFromTemp

.GiveMoves:
	ld hl, .Moveset
	ld b, NUM_MOVES
.loop
	push bc
	push hl
	push de
	ld a, [hli]
	ld h, [hl]
	ld l, a
	call GetMoveIDFromIndex
	ld [de], a

	ld l, a
	ld a, MOVE_PP
	call GetMoveAttribute
	ld hl, MON_PP - MON_MOVES
	add hl, de
	ld [hl], a

	pop de
	pop hl
	pop bc
	inc de
	inc hl
	inc hl
	dec b
	jr nz, .loop
	ret

.Moveset:
	dw SURF
	dw THUNDERBOLT
	dw QUICK_ATTACK
	dw THUNDER_WAVE
