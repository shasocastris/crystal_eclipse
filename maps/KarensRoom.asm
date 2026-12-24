	object_const_def
	const KARENSROOM_KAREN

KarensRoom_MapScripts:
	def_scene_scripts
	scene_script KarensRoomLockDoorScene, SCENE_KARENSROOM_LOCK_DOOR
	scene_script KarensRoomNoopScene,     SCENE_KARENSROOM_NOOP

	def_callbacks
	callback MAPCALLBACK_TILES, KarensRoomDoorsCallback

KarensRoomLockDoorScene:
	sdefer KarensRoomDoorLocksBehindYouScript
	end

KarensRoomNoopScene:
	end

KarensRoomDoorsCallback:
	checkevent EVENT_KARENS_ROOM_ENTRANCE_CLOSED
	iffalse .KeepEntranceOpen
	changeblock 4, 14, $2a ; wall
.KeepEntranceOpen:
	checkevent EVENT_KARENS_ROOM_EXIT_OPEN
	iffalse .KeepExitClosed
	changeblock 4, 2, $16 ; open door
.KeepExitClosed:
	endcallback

KarensRoomDoorLocksBehindYouScript:
	applymovement PLAYER, KarensRoom_EnterMovement
	reanchormap $86
	playsound SFX_STRENGTH
	earthquake 80
	changeblock 4, 14, $2a ; wall
	refreshmap
	closetext
	setscene SCENE_KARENSROOM_NOOP
	setevent EVENT_KARENS_ROOM_ENTRANCE_CLOSED
	waitsfx
	end

KarenScript_Battle:
	faceplayer
	opentext
; First team dropped: the League now needs 16 badges (see docs/designs/gym_rematch_quests.md)
;	readvar VAR_BADGES
;	ifequal NUM_BADGES, .KarenRematch
;	checkevent EVENT_BEAT_ELITE_4_KAREN
;	iftrue KarenScript_AfterBattle
;	writetext KarenScript_KarenBeforeText
;	waitbutton
;	closetext
;	winlosstext KarenScript_KarenBeatenText, KarenLossText
;	loadtrainer KAREN, KAREN1
;	startbattle
;	reloadmapafterbattle
;	setevent EVENT_BEAT_ELITE_4_KAREN
;	opentext
;	writetext KarenScript_KarenDefeatText
;	waitbutton
;	closetext
;	playsound SFX_ENTER_DOOR
;	changeblock 4, 2, $16 ; open door
;	refreshmap
;	closetext
;	setevent EVENT_KARENS_ROOM_EXIT_OPEN
;	waitsfx
;	end

.KarenRematch:
	checkevent EVENT_BEAT_ELITE_4_KAREN
	iftrue KarenScript_AfterBattleRematch
	writetext KarenScript_KarenBeforeRematchText
	waitbutton
	closetext
	winlosstext KarenScript_KarenBeatenText, KarenLossText
	loadtrainer KAREN, KAREN2
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_ELITE_4_KAREN
	opentext
	writetext KarenScript_KarenDefeatRematchText
	waitbutton
	closetext
	playsound SFX_ENTER_DOOR
	changeblock 4, 2, $16 ; open door
	refreshmap
	closetext
	setevent EVENT_KARENS_ROOM_EXIT_OPEN
	waitsfx
	end

; First team dropped: the League now needs 16 badges (see docs/designs/gym_rematch_quests.md)
;KarenScript_AfterBattle:
;	writetext KarenScript_KarenDefeatText
;	waitbutton
;	closetext
;	end

KarenScript_AfterBattleRematch:
	writetext KarenScript_KarenDefeatRematchText
	waitbutton
	closetext
	end

KarensRoom_EnterMovement:
	step UP
	step UP
	step UP
	step UP
	step UP ; the follower clears the closing door
	step_end

; Unused: first team dropped
;KarenScript_KarenBeforeText:
;	text "I am KAREN of the"
;	line "ELITE FOUR."

;	para "You're <PLAYER>?"
;	line "How amusing."

;	para "The one who threw"
;	line "TEAM ROCKET out of"
;	cont "the RADIO TOWER."

;	para "People who treat"
;	line "#MON as tools"
;	cont "deserve to lose."

;	para "I love dark-type"
;	line "#MON."

;	para "I find their wild,"
;	line "tough image to be"

;	para "so appealing. And"
;	line "they're so strong."

;	para "Think you can take"
;	line "them? Just try to"
;	cont "entertain me."

;	para "Let's go."
;	done

KarenScript_KarenBeatenText:
	text "Well, aren't you"
	line "good. I like that"
	cont "in a trainer."
	done

KarenLossText:
	text "Weak hearts fall"
	line "the hardest."
	done

; Unused: first team dropped
;KarenScript_KarenDefeatText:
;	text "Strong #MON."

;	para "Weak #MON."

;	para "That is only the"
;	line "selfish perception"
;	cont "of people."

;	para "Truly skilled"
;	line "trainers should"

;	para "try to win with"
;	line "their favorites."

;	para "I like your style."
;	line "You understand"
;	cont "what's important."

;	para "Go on--the CHAM-"
;	line "PION is waiting."
;	done

KarenScript_KarenBeforeRematchText:
	text "So you're the"
	line "trainer who sent"
	cont "TEAM ROCKET"
	cont "running."

	para "How delightful!"

	para "I am KAREN of the"
	line "ELITE FOUR."

	para "We spent so long"
	line "chasing shadows"
	cont "in JOHTO and"
	cont "KANTO…"

	para "My dark #MON"
	line "have learned to"
	cont "embrace an even"
	cont "more sinister"
	cont "power."

	para "Strong #MON."
	line "Weak #MON."

	para "That is only the"
	line "selfish perception"
	cont "of people."

	para "Let me show you"
	line "what true darkness"
	cont "can achieve!"
	done

KarenScript_KarenDefeatRematchText:
	text "How fascinating…"

	para "You've learned to"
	line "find light even"
	cont "in the deepest"
	cont "darkness."

	para "That is the mark"
	line "of a truly skilled"
	cont "trainer."

	para "You understand"
	line "that victory comes"
	cont "from the heart,"
	cont "not just power."

	para "Magnificent! Face"
	line "our champion!"
	done

KarensRoom_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  4, 17, BRUNOS_ROOM, 3
	warp_event  5, 17, BRUNOS_ROOM, 4
	warp_event  4,  2, LANCES_ROOM, 1
	warp_event  5,  2, LANCES_ROOM, 2

	def_coord_events

	def_bg_events

	def_object_events
	object_event  5,  7, SPRITE_KAREN, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, KarenScript_Battle, -1
