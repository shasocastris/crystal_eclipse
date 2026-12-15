; Constants for momitem offsets (see data/items/mom_phone.asm)
rsreset
DEF MOMITEM_TRIGGER rb 3 ; 0
DEF MOMITEM_COST    rb 3 ; 3
DEF MOMITEM_ITEM    rw   ; 6
DEF MOMITEM_SIZE EQU _RS ; 8

MomTriesToBuySomething::
	ld a, [wMapReentryScriptQueueFlag]
	and a
	ret nz
	call GetMapPhoneService
	and a
	ret nz
	xor a
	ld [wWhichMomItemSet], a
	call CheckBalance_MomItem2
	ret nc
	call Mom_GiveItem
	ret nc
	ld b, BANK(.Script)
	ld de, .Script
	farcall LoadMemScript
	scf
	ret

.Script:
	callasm .ASMFunction
	farsjump Script_ReceivePhoneCall

.ASMFunction:
	call MomBuysItem_DeductFunds
	ld a, [wWhichMomItemSet]
	and a
	jr nz, .ok
	ld hl, wWhichMomItem
	inc [hl]
	ld a, [hl]
	cp (MomItems_2.End - MomItems_2) / MOMITEM_SIZE
	call z, CheckBalance_MomItem2.StartFillers
.ok
	call Mom_GetScriptPointer
	ld a, PHONE_MOM
	ld [wCurCaller], a
	ld bc, wCallerContact
	ld hl, PHONE_CONTACT_TRAINER_CLASS
	add hl, bc
	xor a ; TRAINER_NONE
	ld [hli], a
	ld [hl], PHONE_MOM
	ld hl, PHONE_CONTACT_SCRIPT2_BANK
	add hl, bc
	ld a, BANK(Mom_GetScriptPointer)
	ld [hli], a
	ld a, e
	ld [hli], a
	ld a, d
	ld [hl], a
	ret

CheckBalance_MomItem2:
	ld a, [wWhichMomItem]
	cp (MomItems_2.End - MomItems_2) / MOMITEM_SIZE
	jr nc, .check_filler
	call GetItemFromMom
	assert MOMITEM_TRIGGER == 0
	ld a, [hli]
	ldh [hMoneyTemp], a
	ld a, [hli]
	ldh [hMoneyTemp + 1], a
	ld a, [hli]
	ldh [hMoneyTemp + 2], a
	ld de, wMomsMoney
	ld bc, hMoneyTemp
	farcall CompareMoney
	jr c, .below
	scf
	ret

.check_filler
; one filler gift per MOM_MONEY step passed
	ld de, wMomsMoney
	ld bc, wMomItemTriggerBalance
	farcall CompareMoney
	jr c, .below
	call .AddMoney
	ld a, (MomItems_1.End - MomItems_1) / MOMITEM_SIZE
	call RandomRange
	inc a
	ld [wWhichMomItemSet], a
	scf
	ret

.below
	xor a
	ret

.StartFillers:
; first filler is one step above her balance after the last list gift
	ld hl, wMomsMoney
	ld de, wMomItemTriggerBalance
	ld bc, 3
	rst CopyBytes
	; fallthrough

.AddMoney:
	ld hl, hMoneyTemp
	xor a
	assert MOM_MONEY < $10000
	ld [hli], a
	ld a, HIGH(MOM_MONEY) ; mid
	ld [hli], a
	ld [hl], LOW(MOM_MONEY)
	ld de, wMomItemTriggerBalance
	ld bc, hMoneyTemp
	farjp AddMoney

MomBuysItem_DeductFunds:
	call GetItemFromMom
	ld de, MOMITEM_COST
	add hl, de
	ld a, [hli]
	ldh [hMoneyTemp], a
	ld a, [hli]
	ldh [hMoneyTemp + 1], a
	ld a, [hli]
	ldh [hMoneyTemp + 2], a
	ld de, wMomsMoney
	ld bc, hMoneyTemp
	farjp TakeMoney

Mom_GiveItem:
	call GetItemFromMom
	ld de, MOMITEM_ITEM
	add hl, de
	ld a, [hli]
	ld h, [hl]
	ld l, a
	call GetItemIDFromIndex
	ld [wCurItem], a
	ld a, 1
	ld [wItemQuantityChange], a
	ld hl, wNumPCItems
	jmp ReceiveItem

Mom_GetScriptPointer:
	ld de, .ItemScript
	ret

.ItemScript:
	writetext MomHiHowAreYouText
	writetext MomFoundAnItemText
	writetext MomBoughtWithYourMoneyText
	writetext MomItsInPCText
	end

GetItemFromMom:
	ld a, [wWhichMomItemSet]
	and a
	jr z, .zero
	dec a
	ld de, MomItems_1
	jr .GetFromList

.zero
	ld a, [wWhichMomItem]
	cp (MomItems_2.End - MomItems_2) / MOMITEM_SIZE
	jr c, .ok
	xor a

.ok
	ld de, MomItems_2

.GetFromList:
	ld l, a
	ld h, 0
	assert MOMITEM_SIZE == 8
	add hl, hl
	add hl, hl
	add hl, hl
	add hl, de
	ret

INCLUDE "data/items/mom_phone.asm"

MomHiHowAreYouText:
	text_far _MomHiHowAreYouText
	text_end

MomFoundAnItemText:
	text_far _MomFoundAnItemText
	text_end

MomBoughtWithYourMoneyText:
	text_far _MomBoughtWithYourMoneyText
	text_end

MomItsInPCText:
	text_far _MomItsInPCText
	text_end
