LoadObjectMasks:
	ld hl, wObjectMasks
	xor a
	ld bc, NUM_OBJECTS
	rst ByteFill
	ld bc, wMapObjects
	ld de, wObjectMasks
	xor a
.loop
	push af
	push bc
	push de
	call GetObjectTimeMask
	call nc, CheckObjectFlag
	pop de
	ld [de], a
	inc de
	pop bc
	ld hl, MAPOBJECT_LENGTH
	add hl, bc
	ld b, h
	ld c, l
	pop af
	inc a
	cp NUM_OBJECTS
	jr nz, .loop
	ret

CheckObjectFlag:
	ld hl, MAPOBJECT_SPRITE
	add hl, bc
	ld a, [hl]
	and a
	jr z, .masked
; no follower unless one is chosen and able (not fainted or an egg)
	cp SPRITE_FOLLOWER
	jr nz, .not_follower
	push bc
	farcall GetFollowerMon
	pop bc
	jr z, .masked
.not_follower
	ld hl, MAPOBJECT_EVENT_FLAG
	add hl, bc
	ld a, [hli]
	ld e, a
	ld a, [hl]
	ld d, a
	cp -1
	jr nz, .check
	ld a, e
	cp -1
	jr z, .unmasked
	jr .masked
.check
	ld b, CHECK_FLAG
	call EventFlagAction
	ld a, c
	and a
	jr nz, .masked
.unmasked
	xor a
	ret

.masked
	ld a, -1
	scf
	ret

GetObjectTimeMask:
	call CheckObjectTime
	ld a, -1
	ret c
	xor a
	ret

CheckObjectTime:
; The mask byte is a season mask in the high nibble and a time-of-day mask in
; the low nibble. -1 is "always", which is what nearly every object passes.
	ld hl, MAPOBJECT_TIMEOFDAY
	add hl, bc
	ld a, [hl]
	cp -1
	jr z, .visible
	ld e, a

	ld hl, .Seasons
	ld a, [wSeason]
	maskbits NUM_SEASONS ; wSeason is poked by hand when testing
	add l
	ld l, a
	adc h
	sub l
	ld h, a
	ld a, [hl]
	swap a
	and e
	jr z, .hidden

	ld hl, .TimesOfDay
	ld a, [wTimeOfDay]
	add l
	ld l, a
	adc h
	sub l
	ld h, a
	ld a, [hl]
	and e
	jr z, .hidden

.visible
	and a
	ret

.hidden
	scf
	ret

.TimesOfDay:
; entries correspond to TimeOfDay values
	db MORN
	db DAY
	db NITE
	db EVE

.Seasons:
; entries correspond to wSeason values
	db SPRING
	db SUMMER
	db AUTUMN
	db WINTER
