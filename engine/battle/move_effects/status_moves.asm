; Status moves that don't deal damage: Thunder Wave and co., Will-O-Wisp, Sudden Chill.

BattleCommand_Paralyze:
; paralyze
	ld de, .params
	jr StatusMove

.params
	db 1 << PAR, HELD_PREVENT_PARALYZE
	dw AlreadyParalyzedText, ApplyPrzEffectOnSpeed, ParalyzedText

BattleCommand_BurnMove:
; burnmove
	call CheckMoveTypeMatchesTarget ; Fire-types can't be burned
	jr z, StatusMove_DidntAffect
	ld de, .params
	jr StatusMove

.params
	db 1 << BRN, HELD_PREVENT_BURN
	dw AlreadyBurnedText, ApplyBrnEffectOnAttack, WasBurnedText

BattleCommand_FreezeMove:
; freezemove
	call CheckMoveTypeMatchesTarget ; Ice-types can't be frostbitten
	jr z, StatusMove_DidntAffect
	ld a, [wBattleWeather]
	cp WEATHER_SUN
	jmp z, PrintDidntAffect2
	ld de, .params
	jr StatusMove

.params
	db 1 << FRZ, HELD_PREVENT_FREEZE
	dw AlreadyFrostbittenText, ApplyFrbEffectOnSpclAttack, GotAFrostbiteText

StatusMove_DidntAffect:
	call AnimateFailedMove
	jmp PrintDoesntAffect

StatusMove:
; de = status mask, held item that prevents it, "already" text, Battle Core effect, success text
	push de
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVar
	ld h, d
	ld l, e
	and [hl]
	jr nz, .already
	ld a, [wTypeModifier]
	and EFFECTIVENESS_MASK
	jr z, .didnt_affect
	call GetOpponentItem
	pop de
	push de
	inc de
	ld a, [de]
	cp b
	jr z, .protected
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVarAddr
	and a
	jr nz, .failed
	ld a, [wAttackMissed]
	and a
	jr nz, .failed
	call CheckSubstituteOpp
	jr nz, .failed
	ld c, 30
	call DelayFrames
	call AnimateCurrentMove
	ld a, $1
	ldh [hBGMapMode], a
	ld a, BATTLE_VARS_STATUS_OPP
	call GetBattleVarAddr
	pop de
	push de
	ld a, [de]
	or [hl]
	ld [hl], a
	call UpdateOpponentInParty
	pop hl
	push hl
	ld de, 4
	call .pointer
	call CallBattleCore
	call UpdateBattleHuds
	pop hl
	ld de, 6
	call .pointer
	call StdBattleTextbox
	ld hl, UseHeldStatusHealingItem
	jmp CallBattleCore

.already
	call AnimateFailedMove
	pop hl
	ld de, 2
	call .pointer
	jmp StdBattleTextbox

.protected
	pop de
	ld a, [hl]
	ld [wNamedObjectIndex], a
	call GetItemName
	call AnimateFailedMove
	ld hl, ProtectedByText
	jmp StdBattleTextbox

.failed
	pop de
	jmp PrintDidntAffect2

.didnt_affect
	pop de
	jmp StatusMove_DidntAffect

.pointer
; hl = [hl + de]
	add hl, de
	ld a, [hli]
	ld h, [hl]
	ld l, a
	ret
