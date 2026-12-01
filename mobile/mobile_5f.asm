CheckStringForErrors:
; Valid character ranges:
; $0, $5 - $13, $19 - $1c, $26 - $34, $3a - $3e, $40 - $48, $60 - $ff
.loop
	ld a, [de]
	inc de
	and a ; "<NULL>"
	jr z, .NextChar
	cp FIRST_REGULAR_TEXT_CHAR
	jr nc, .NextChar
	cp '<NEXT>'
	jr z, .NextChar
	cp '@'
	jr z, .Done
	cp 'ガ'
	jr c, .Fail
	cp '<PLAY_G>'
	jr c, .NextChar
	cp '<JP_18>' + 1
	jr c, .Fail
	cp '<NI>'
	jr c, .NextChar
	cp '<NO>' + 1
	jr c, .Fail
	cp '<ROUTE>'
	jr c, .NextChar
	cp '<GREEN>' + 1
	jr c, .Fail
	cp '<ENEMY>'
	jr c, .NextChar
	cp '<ENEMY>' + 1
	jr c, .Fail
	cp '<MOM>'
	jr c, .NextChar

.Fail:
	scf
	ret

.NextChar:
	dec c
	jr nz, .loop

.Done:
	and a
	ret

Menu_ChallengeExplanationCancel:
; Battle Tower menu: Challenge, Explanation, Cancel.
; Returns the choice in [wScriptVar], or 4 if cancelled.
	ld hl, MenuHeader_ChallengeExplanationCancel
	call LoadMenuHeader
	call VerticalMenu
	ld a, [wMenuCursorY]
	jr nc, .got_choice
	ld a, 4
.got_choice
	ld [wScriptVar], a
	jmp CloseWindow

MenuHeader_ChallengeExplanationCancel:
	db MENU_BACKUP_TILES ; flags
	menu_coords 0, 0, 14, 7
	dw MenuData_ChallengeExplanationCancel
	db 1 ; default option

MenuData_ChallengeExplanationCancel:
	db STATICMENU_CURSOR | STATICMENU_WRAP ; flags
	db 3
	db "Challenge@"
	db "Explanation@"
	db "Cancel@"
