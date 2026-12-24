	object_const_def
	const BRUNOSROOM_BRUNO

BrunosRoom_MapScripts:
	def_scene_scripts
	scene_script BrunosRoomLockDoorScene, SCENE_BRUNOSROOM_LOCK_DOOR
	scene_script BrunosRoomNoopScene,     SCENE_BRUNOSROOM_NOOP

	def_callbacks
	callback MAPCALLBACK_TILES, BrunosRoomDoorsCallback

BrunosRoomLockDoorScene:
	sdefer BrunosRoomDoorLocksBehindYouScript
	end

BrunosRoomNoopScene:
	end

BrunosRoomDoorsCallback:
	checkevent EVENT_BRUNOS_ROOM_ENTRANCE_CLOSED
	iffalse .KeepEntranceOpen
	changeblock 4, 14, $2a ; wall
.KeepEntranceOpen:
	checkevent EVENT_BRUNOS_ROOM_EXIT_OPEN
	iffalse .KeepExitClosed
	changeblock 4, 2, $16 ; open door
.KeepExitClosed:
	endcallback

BrunosRoomDoorLocksBehindYouScript:
	applymovement PLAYER, BrunosRoom_EnterMovement
	reanchormap $86
	playsound SFX_STRENGTH
	earthquake 80
	changeblock 4, 14, $2a ; wall
	refreshmap
	closetext
	setscene SCENE_BRUNOSROOM_NOOP
	setevent EVENT_BRUNOS_ROOM_ENTRANCE_CLOSED
	waitsfx
	end

BrunoScript_Battle:
	faceplayer
	opentext
; First team dropped: the League now needs 16 badges (see docs/designs/gym_rematch_quests.md)
;	readvar VAR_BADGES
;	ifequal NUM_BADGES, .BrunoRematch
;	checkevent EVENT_BEAT_ELITE_4_BRUNO
;	iftrue BrunoScript_AfterBattle
;	writetext BrunoScript_BrunoBeforeText
;	waitbutton
;	closetext
;	winlosstext BrunoScript_BrunoBeatenText, 0
;	loadtrainer BRUNO, BRUNO1
;	startbattle
;	reloadmapafterbattle
;	setevent EVENT_BEAT_ELITE_4_BRUNO
;	opentext
;	writetext BrunoScript_BrunoDefeatText
;	waitbutton
;	closetext
;	playsound SFX_ENTER_DOOR
;	changeblock 4, 2, $16 ; open door
;	refreshmap
;	closetext
;	setevent EVENT_BRUNOS_ROOM_EXIT_OPEN
;	waitsfx
;	end

.BrunoRematch:
	checkevent EVENT_BEAT_ELITE_4_BRUNO
	iftrue BrunoScript_AfterBattleRematch
	writetext BrunoScript_BrunoBeforeRematchText
	waitbutton
	closetext
	winlosstext BrunoScript_BrunoBeatenText, BrunoLossText
	loadtrainer BRUNO, BRUNO2
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_ELITE_4_BRUNO
	opentext
	writetext BrunoScript_BrunoDefeatRematchText
	waitbutton
	closetext
	playsound SFX_ENTER_DOOR
	changeblock 4, 2, $16 ; open door
	refreshmap
	closetext
	setevent EVENT_BRUNOS_ROOM_EXIT_OPEN
	waitsfx
	end

; First team dropped: the League now needs 16 badges (see docs/designs/gym_rematch_quests.md)
;BrunoScript_AfterBattle:
;	writetext BrunoScript_BrunoDefeatText
;	waitbutton
;	closetext
;	end

BrunoScript_AfterBattleRematch:
	writetext BrunoScript_BrunoDefeatRematchText
	waitbutton
	closetext
	end

BrunosRoom_EnterMovement:
	step UP
	step UP
	step UP
	step UP
	step UP ; the follower clears the closing door
	step_end

; Unused: first team dropped
;BrunoScript_BrunoBeforeText:
;	text "I am BRUNO of the"
;	line "ELITE FOUR."

;	para "I always train to"
;	line "the extreme be-"
;	cont "cause I believe in"
;	cont "our potential."

;	para "That is how we"
;	line "became strong."

;	para "You stood against"
;	line "TEAM ROCKET when"
;	cont "others ran."

;	para "That takes power"
;	line "of its own."

;	para "Can you withstand"
;	line "our power?"

;	para "Hm? I see no fear"
;	line "in you. You look"

;	para "determined. Per-"
;	line "fect for battle!"

;	para "Ready, <PLAYER>?"
;	line "You will bow down"

;	para "to our overwhelm-"
;	line "ing power!"

;	para "Hoo hah!"
;	done

BrunoScript_BrunoBeatenText:
	text "Why? How could we"
	line "lose?"
	done

BrunoLossText:
	text "You gave your all."
	line "Respect."
	done

; Unused: first team dropped
;BrunoScript_BrunoDefeatText:
;	text "Having lost, I"
;	line "have no right to"
;	cont "say anything…"

;	para "Go face your next"
;	line "challenge!"
;	done

BrunoScript_BrunoBeforeRematchText:
	text "Hah! So you're the"
	line "one who smashed"
	cont "TEAM ROCKET!"

	para "We heard it all"
	line "while we were in"
	cont "KANTO."

	para "I am BRUNO of the"
	line "ELITE FOUR!"

	para "My #MON and I"
	line "have pushed our"
	cont "bodies to the"
	cont "absolute limit!"

	para "Our fists burn"
	line "with the fire of"
	cont "determination!"

	para "Show me if your"
	line "spirit can match"
	cont "our intensity!"
	done

BrunoScript_BrunoDefeatRematchText:
	text "Hah! Outstanding!"

	para "Your fighting"
	line "spirit burns"
	cont "brighter than"
	cont "mine!"

	para "You've proven"
	line "that true strength"
	cont "comes from the"
	cont "bond with your"
	cont "#MON!"

	para "You've earned your"
	line "victory! Advance"
	cont "with pride!"
	done

BrunosRoom_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  4, 17, KOGAS_ROOM, 3
	warp_event  5, 17, KOGAS_ROOM, 4
	warp_event  4,  2, KARENS_ROOM, 1
	warp_event  5,  2, KARENS_ROOM, 2

	def_coord_events

	def_bg_events

	def_object_events
	object_event  5,  7, SPRITE_BRUNO, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, BrunoScript_Battle, -1
