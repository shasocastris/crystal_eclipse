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
	call AddMailboxSlot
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

AddMailboxSlot:
; Set de to a new mailbox entry and wScriptVar to TRUE.
; If the mailbox is full, set de to sScratch and wScriptVar to FALSE.
; SRAM must be open.
	xor a
	ld [wScriptVar], a
	ld de, sScratch
	ld hl, sMailboxCount
	ld a, [hl]
	cp MAILBOX_CAPACITY
	ret nc
	inc [hl]
	ld hl, sMailboxes
	ld bc, MAIL_STRUCT_LENGTH
	rst AddNTimes
	ld d, h
	ld e, l
	ld a, TRUE
	ld [wScriptVar], a
	ret

ShowGiftMonMail:
; Show the MAIL held by the last party Pokémon and copy it to the PC mailbox.
; Return FALSE in wScriptVar if the mailbox was full, so no copy was kept.
	ld a, [wPartyCount]
	dec a
	ld [wCurPartyMon], a
	ld a, BANK(sMailboxCount)
	call OpenSRAM
	call AddMailboxSlot
	ld a, [wCurPartyMon]
	ld hl, sPartyMail
	ld bc, MAIL_STRUCT_LENGTH
	rst AddNTimes
	ld bc, MAIL_STRUCT_LENGTH
	rst CopyBytes
	call CloseSRAM
	call FadeToMenu
	farcall ReadPartyMonMail
	jmp ExitAllMenus

INCLUDE "data/events/story_mail.asm"
