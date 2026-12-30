GiveStoryMail:
; Show letter [wScriptVar] (STORYMAIL_*) and file a copy in the PC mailbox.
; Return FALSE in wScriptVar if the mailbox was full, so no copy was kept.
	ld a, [wScriptVar]
	ld hl, StoryMail
	ld bc, STORYMAIL_LENGTH
	rst AddNTimes
	push hl
	ld a, [hli]
	ld h, [hl]
	ld l, a
	call GetItemIDFromIndex
	ld d, a
	pop hl
	inc hl
	inc hl
	push hl
	ld a, [hli]
	ld h, [hl]
	ld l, a
	or h
	call nz, GetPokemonIDFromIndex
	ld e, a
	pop hl
	inc hl
	inc hl
	push de ; mail type, species
	push hl

	assert BANK(sScratch) == BANK(sMailboxCount)
	assert BANK(sScratch) == BANK(sPartyMail) ; for ReadAnyMail
	ld a, BANK(sMailboxCount)
	call OpenSRAM
	xor a
	ld [wScriptVar], a
	ld de, sScratch ; used if the mailbox is full
	ld hl, sMailboxCount
	ld a, [hl]
	cp MAILBOX_CAPACITY
	jr nc, .got_address
	inc [hl]
	ld hl, sMailboxes
	ld bc, MAIL_STRUCT_LENGTH
	rst AddNTimes
	ld d, h
	ld e, l
	ld a, TRUE
	ld [wScriptVar], a
.got_address
	pop hl
	push de
	ld bc, MAIL_MSG_LENGTH + 1 + PLAYER_NAME_LENGTH
	rst CopyBytes
	pop hl
	pop bc
	xor a
	rept 4 ; nationality, author ID
		ld [de], a
		inc de
	endr
	ld a, c ; species
	ld [de], a
	inc de
	ld a, b ; mail type
	ld [de], a
	call CloseSRAM

	push hl
	call FadeToMenu
	pop de
	farcall ReadAnyMail
	jmp ExitAllMenus

INCLUDE "data/events/story_mail.asm"
