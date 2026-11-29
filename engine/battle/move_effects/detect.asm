BattleCommand_Detect:
	call GetOpponentItem
	ld a, [hl]
	and a
	jr z, .failed
	call AnimateCurrentMove
	jr .reveal

.failed
	call AnimateFailedMove
.reveal
	farjp _BattleCommand_Detect
