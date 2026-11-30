INCLUDE "engine/16/macros.asm"

ForceGarbageCollection::
	push bc
	ldh a, [rSVBK]
	push af
	ld a, BANK("16-bit WRAM tables")
	ldh [rSVBK], a
	call PokemonTableGarbageCollection
	call MoveTableGarbageCollection
	call ItemTableGarbageCollection
	pop af
	ldh [rSVBK], a
	pop bc
	ret

; Note: ID = 8-bit ID used in memory, etc.; index = true 16-bit index into tables

_GetPokemonIndexFromID::
	___conversion_table_load wPokemonIndexTable, MON_TABLE

_GetPokemonIDFromIndex::
	___conversion_table_store wPokemonIndexTable, MON_TABLE
	; fallthrough - as required by the macro
PokemonTableGarbageCollection:
	; must preserve de and rSVBK
	push de
	ldh a, [rSVBK]
	push af
	___conversion_bitmap_initialize wPokemonIndexTable, MON_TABLE, .set_bit
	ld a, 1
	ldh [rSVBK], a
	___conversion_bitmap_check_structs wPartyMons, PARTYMON_STRUCT_LENGTH, PARTY_LENGTH, .set_bit
	___conversion_bitmap_check_structs wDayCareMon1Species, wDayCareMon2 - wDayCareMon1Species, 2, .set_bit
	ld a, [wEggMonSpecies]
	call .set_bit
	; may or may not be valid, but marking them in use is free
	___conversion_bitmap_check_structs wOTPartyMons, PARTYMON_STRUCT_LENGTH, PARTY_LENGTH, .set_bit
	___conversion_bitmap_check_structs wRoamMon1, wRoamMon2 - wRoamMon1, 3, .set_bit
	___conversion_bitmap_check_structs wBugContestFirstPlaceMon, wBugContestSecondPlaceMon - wBugContestFirstPlaceMon, 3, .set_bit
	___conversion_bitmap_check_values .set_bit, wBufferMonSpecies, wTempMonSpecies, wContestMonSpecies, \
	                                            wBattleMonSpecies, wEnemyMonSpecies, wOddEggSpecies, wBaseSpecies
	; CHANGED: mail in SRAM stores its species as a Pokémon ID
	ldh a, [hSRAMBank]
	push af
	ld a, BANK(sMailboxes)
	call OpenSRAM
	___conversion_bitmap_check_structs sPartyMon1MailSpecies, MAIL_STRUCT_LENGTH, PARTY_LENGTH, .set_bit
	___conversion_bitmap_check_structs sPartyMon1MailBackupSpecies, MAIL_STRUCT_LENGTH, PARTY_LENGTH, .set_bit
	___conversion_bitmap_check_structs sMailbox1Species, MAIL_STRUCT_LENGTH, MAILBOX_CAPACITY, .set_bit
	___conversion_bitmap_check_structs sMailbox1BackupSpecies, MAIL_STRUCT_LENGTH, MAILBOX_CAPACITY, .set_bit
	pop af
	call OpenSRAM ; -1 (was closed) closes it again
	pop af
	ldh [rSVBK], a
	___conversion_bitmap_free_unused wPokemonIndexTable, MON_TABLE
	pop de
	ret

.set_bit
	___conversion_bitmap_set MON_TABLE

_LockPokemonID::
	___conversion_table_lock_ID wPokemonIndexTable, MON_TABLE

_GetMoveIndexFromID::
	___conversion_table_load wMoveIndexTable, MOVE_TABLE

_GetMoveIDFromIndex::
	___conversion_table_store wMoveIndexTable, MOVE_TABLE
	; fallthrough
MoveTableGarbageCollection:
	; must preserve de and rSVBK
	push de
	ldh a, [rSVBK]
	push af
	ld a, 1
	ldh [rSVBK], a
	FOR ___move, NUM_MOVES
		___conversion_bitmap_check_structs wPartyMon1Moves + ___move, PARTYMON_STRUCT_LENGTH, PARTY_LENGTH, .set_bit
		___conversion_bitmap_check_structs wDayCareMon1Moves + ___move, wDayCareMon2 - wDayCareMon1, 2, .set_bit
		ld a, [wEggMonMoves + ___move]
		call .set_bit
		; may or may not be valid
		___conversion_bitmap_check_structs wOTPartyMon1Moves + ___move, PARTYMON_STRUCT_LENGTH, PARTY_LENGTH, .set_bit
		___conversion_bitmap_check_values .set_bit, wBufferMonMoves + ___move, wTempMonMoves + ___move, wContestMonMoves + ___move, \
		                                            wBattleMonMoves + ___move, wEnemyMonMoves + ___move, wWildMonMoves + ___move, \
		                                            wPlayerUsedMoves + ___move
	endr
	ld a, [wNamedObjectIndex] ;or any of its aliases...
	call .set_bit
	; only valid sometimes
	___conversion_bitmap_check_values .set_bit, wCurPlayerMove, wCurEnemyMove, wDisabledMove, wEnemyDisabledMove, wUnusedPlayerLockedMove, \
	                                            wLastPlayerMove, wLastEnemyMove, wLastPlayerCounterMove, wLastEnemyCounterMove, \
	                                            wPlayerTrappingMove, wEnemyTrappingMove, wPlayerMoveStructAnimation, wEnemyMoveStructAnimation, \
	                                            wPutativeTMHMMove
	pop af
	ldh [rSVBK], a
	___conversion_bitmap_free_unused wMoveIndexTable, MOVE_TABLE
	pop de
	ret

.set_bit
	___conversion_bitmap_set MOVE_TABLE

_LockMoveID::
	___conversion_table_lock_ID wMoveIndexTable, MOVE_TABLE


_GetItemIndexFromID::
	___conversion_table_load wItemIndexTable, ITEM_TABLE

_GetItemIDFromIndex::
	___conversion_table_store wItemIndexTable, ITEM_TABLE
	; fallthrough

ItemTableGarbageCollection:
; must preserve de and rSVBK
	push de
	ldh a, [rSVBK]
	push af

; init used items bitmap
	___conversion_bitmap_initialize wItemIndexTable, ITEM_TABLE, .set_bit

; goto where items are used
	ld a, 1
	ldh [rSVBK], a

; check structs
	; held items
	___conversion_bitmap_check_structs wPartyMons + (wPartyMon1Item - wPartyMon1), PARTYMON_STRUCT_LENGTH, PARTY_LENGTH, .set_bit
	___conversion_bitmap_check_structs wOTPartyMons + (wOTPartyMon1Item - wOTPartyMon1), PARTYMON_STRUCT_LENGTH, PARTY_LENGTH, .set_bit

	; kurt temp items
	___conversion_bitmap_check_structs wKurtApricornItems, 1, 10, .set_bit

; check individual variables
	___conversion_bitmap_check_values .set_bit, \
		wSwitchItem, wPackUsedItem, wTempMonItem, wMartItemID, \
		wCurItem, wEnemyMonItem, wBattleMonItem, wWhichMomItem, \
		wItemBallItemID, wContestMonItem, wBattleAnimParam, \
		wScriptVar, wCurEnemyItem, wEnemyTrainerItem1, \
		wEnemyTrainerItem2, wNamedObjectIndex, wBaseItem1, \
		wBaseItem2, wRegisteredItem

; battle tower stuff should be here but this ROM hack doesn't care

	; CHANGED: mail in SRAM stores its type as an item ID
	assert BANK(sPartyMail) == BANK(sMailboxes)
	assert BANK(sPartyMailBackup) == BANK(sMailboxes)
	assert BANK(sMailboxesBackup) == BANK(sMailboxes)
	ldh a, [hSRAMBank]
	push af
	ld a, BANK(sMailboxes)
	call OpenSRAM
	___conversion_bitmap_check_structs sPartyMon1MailType, MAIL_STRUCT_LENGTH, PARTY_LENGTH, .set_bit
	___conversion_bitmap_check_structs sPartyMon1MailBackupType, MAIL_STRUCT_LENGTH, PARTY_LENGTH, .set_bit
	___conversion_bitmap_check_structs sMailbox1Type, MAIL_STRUCT_LENGTH, MAILBOX_CAPACITY, .set_bit
	___conversion_bitmap_check_structs sMailbox1BackupType, MAIL_STRUCT_LENGTH, MAILBOX_CAPACITY, .set_bit
	pop af
	call OpenSRAM ; -1 (was closed) closes it again

	ld a, BANK(wItemIndexTable)
	ldh [rSVBK], a
	___conversion_bitmap_free_unused wItemIndexTable, ITEM_TABLE

	pop af
	ldh [rSVBK], a

	pop de
	ret

.set_bit
	___conversion_bitmap_set ITEM_TABLE

_LockItemID::
	___conversion_table_lock_ID wItemIndexTable, ITEM_TABLE
