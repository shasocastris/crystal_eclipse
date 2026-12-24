	object_const_def
	const VIOLETGYM_FALKNER
	const VIOLETGYM_YOUNGSTER1
	const VIOLETGYM_YOUNGSTER2
	const VIOLETGYM_GYM_GUIDE

VioletGym_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_TILES, .VioletGymLocked

.VioletGymLocked
	checkevent EVENT_BEAT_FALKNER
	iftrue .UnlockGym
	changeblock 4, 15, $2D ; floor
	changeblock 5, 15, $2D ; floor
.UnlockGym
	endcallback

VioletGymFalknerScript:
	faceplayer
	opentext
; Rematches dropped: the League now needs 16 badges (see docs/designs/gym_rematch_quests.md)
;	readvar VAR_BADGES
;	ifequal NUM_BADGES, FalknerRematchScript
	checkevent EVENT_BEAT_FALKNER
	iftrue .FightDone
	writetext FalknerIntroText
	waitbutton
	closetext
	winlosstext FalknerWinLossText, FalknerLossText
	loadtrainer FALKNER, FALKNER1
	startbattle
	reloadmapafterbattle
	setevent EVENT_BEAT_FALKNER
	opentext
	writetext ReceivedZephyrBadgeText
	playsound SFX_GET_BADGE
	waitsfx
	setflag ENGINE_ZEPHYRBADGE
	readvar VAR_BADGES
.FightDone:
	changeblock 4, 15, $1C ; door
	changeblock 5, 15, $1C ; door
	checkevent EVENT_GOT_TM31_MUD_SLAP
	iftrue .SpeechAfterTM
	setevent EVENT_BEAT_BIRD_KEEPER_ROD
	setevent EVENT_BEAT_BIRD_KEEPER_ABE
	setmapscene ELMS_LAB, SCENE_ELMSLAB_NOOP
	specialphonecall SPECIALCALL_ASSISTANT
	writetext FalknerZephyrBadgeText
	promptbutton
	verbosegiveitem TM_MUD_SLAP, 3
	iffalse .NoRoomForMudSlap
	setevent EVENT_GOT_TM31_MUD_SLAP
	writetext FalknerTMMudSlapText
	waitbutton
	closetext
	end

.SpeechAfterTM:
	writetext FalknerFightDoneText
	waitbutton
.NoRoomForMudSlap:
	closetext
	end

; Rematches dropped: the League now needs 16 badges (see docs/designs/gym_rematch_quests.md)
;FalknerRematchScript:
;	checkevent EVENT_FALKNER_REMATCH
;	iftrue .RematchDone
;	checkevent EVENT_FOUGHT_ARTICUNO
;	iffalse .FalknerReject
;	checkevent EVENT_FOUGHT_ZAPDOS
;	iffalse .FalknerReject
;	checkevent EVENT_FOUGHT_MOLTRES
;	iffalse .FalknerReject
;	writetext FalknerRematchText
;	waitbutton
;	closetext
;	winlosstext FalknerRematchWinLossText, FalknerLossText
;	loadtrainer FALKNER, FALKNER2
;	startbattle
;	reloadmapafterbattle
;	setevent EVENT_FALKNER_REMATCH
;.RematchDone
;	opentext
;	writetext BeatenFalknerAgainText
;	waitbutton
;	closetext
;	end

;.FalknerReject
;	writetext FalknerRejectText
;	waitbutton
;	closetext
;	end

TrainerBirdKeeperRod:
	trainer BIRD_KEEPER, ROD, EVENT_BEAT_BIRD_KEEPER_ROD, BirdKeeperRodSeenText, BirdKeeperRodBeatenText, 0, .Script

.Script:
	opentext
	writetext BirdKeeperRodAfterBattleText
	waitbutton
	closetext
	end

TrainerBirdKeeperAbe:
	trainer BIRD_KEEPER, ABE, EVENT_BEAT_BIRD_KEEPER_ABE, BirdKeeperAbeSeenText, BirdKeeperAbeBeatenText, 0, .Script

.Script:
	opentext
	writetext BirdKeeperAbeAfterBattleText
	waitbutton
	closetext
	end

VioletGymGuideScript:
	faceplayer
	opentext
	checkevent EVENT_BEAT_FALKNER
	iftrue .VioletGymGuideWinScript
	writetext VioletGymGuideText
	waitbutton
	closetext
	end

.VioletGymGuideWinScript:
	writetext VioletGymGuideWinText
	waitbutton
	closetext
	end

VioletGymStatue:
	checkflag ENGINE_ZEPHYRBADGE
	iftrue .Beaten
	jumpstd GymStatue1Script
.Beaten:
	gettrainername STRING_BUFFER_4, FALKNER, FALKNER1
	jumpstd GymStatue2Script

FalknerIntroText:
	text "I'm FALKNER, the"
	line "VIOLET #MON GYM"
	cont "leader!"

	para "People say you can"
	line "clip flying-type"

	para "#MON's wings"
	line "with a jolt of"
	cont "electricity…"

	para "I won't allow such"
	line "insults to bird"
	cont "#MON!"

	para "I'll show you the"
	line "real power of the"

	para "magnificent bird"
	line "#MON!"
	done

FalknerWinLossText:
	text "…Darn! My dad's"
	line "cherished bird"
	cont "#MON…"

	para "All right."
	line "Take this."

	para "It's the official"
	line "#MON LEAGUE"
	cont "ZEPHYRBADGE."
	done

FalknerLossText:
	text "Even the wind"
	line "changes course."
	done

; Unused: rematches dropped
;FalknerRematchText:
;	text "I've been training"
;	line "hard to prove that"
;	cont "my Flying-type"
;	cont "#MON can rise"
;	cont "above any trials,"

;	para "so I won't go down"
;	line "easily this time."

;	para "Prepare to be"
;	line "grounded!"
;	done

; Unused: rematches dropped
;FalknerRematchWinLossText:
;	text "Even in defeat, I"
;	line "feel the thrill of"
;	cont "the skies calling"
;	cont "me onward."
;	done

; Unused: rematches dropped
;BeatenFalknerAgainText:
;	text "You've bested me"
;	line "once again."

;	para "I'll keep soaring"
;	line "higher, until the"
;	cont "day I surpass even"
;	cont "you."
;	done

ReceivedZephyrBadgeText:
	text "<PLAYER> received"
	line "ZEPHYRBADGE."
	done

FalknerZephyrBadgeText:
	text "It enables"
	line "#MON to use"

	para "FLASH, if they"
	line "have it, anytime."

	para "Here--take this"
	line "too."
	done

FalknerTMMudSlapText:
	text "By using a TM, a"
	line "#MON will"

	para "instantly learn a"
	line "new move."

	para "Think before you"
	line "act--a TM can be"
	cont "used only once."

	para "TM31 contains"
	line "MUD-SLAP."

	para "It reduces the"
	line "enemy's accuracy"

	para "while it causes"
	line "damage."

	para "In other words, it"
	line "is both defensive"
	cont "and offensive."
	done

FalknerFightDoneText:
	text "There are #MON"
	line "GYMS in cities and"
	cont "towns ahead."

	para "You should test"
	line "your skills at"
	cont "these GYMS."

	para "I'm going to train"
	line "harder to become"

	para "the greatest bird"
	line "master!"
	done

; Unused: rematches dropped
;FalknerRejectText:
;	text "ARTICUNO, ZAPDOS,"
;	line "MOLTRES…"

;	para "Until you have"
;	line "witnessed their"
;	cont "majesty firsthand,"

;	para "you are not ready"
;	line "to face my full"
;	cont "strength."

;	para "Seek them out."

;	para "Only then will our"
;	line "battle truly honor"
;	cont "the spirit of bird"
;	cont "#MON!"
;	done

BirdKeeperRodSeenText:
	text "The keyword is"
	line "guts!"

	para "Those here are"
	line "training night and"

	para "day to become bird"
	line "#MON masters."

	para "Come on!"
	done

BirdKeeperRodBeatenText:
	text "Gaaah!"
	done

BirdKeeperRodAfterBattleText:
	text "Don't get cocky"
	line "just because you"
	cont "beat me!"

	para "FALKNER has some"
	line "tricks up his"
	cont "sleeves like every"
	cont "gym leader."

	para "It makes the"
	line "fight much harder!"
	done

BirdKeeperAbeSeenText:
	text "Let me see if you"
	line "are good enough to"
	cont "face FALKNER!"
	done

BirdKeeperAbeBeatenText:
	text "This can't be"
	line "true!"
	done

BirdKeeperAbeAfterBattleText:
	text "This semester,"
	line "Earl is teaching"
	cont "how trapping moves"
	cont "keep wild #MON"
	cont "from fleeing."

	para "You should check"
	line "it out!"
	done

VioletGymGuideText:
	text "Hey! I'm no train-"
	line "er but I can give"
	cont "some advice!"

	para "Believe me!"
	line "If you believe, a"

	para "championship dream"
	line "can come true."

	para "You believe?"
	line "Then listen."

	para "The grass-type is"
	line "weak against the"

	para "flying-type. Keep"
	line "this in mind."
	done

VioletGymGuideWinText:
	text "Nice battle! Keep"
	line "it up, and you'll"

	para "be the CHAMP in no"
	line "time at all!"
	done



VioletGym_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  4, 15, VIOLET_CITY, 2
	warp_event  5, 15, VIOLET_CITY, 2

	def_coord_events

	def_bg_events
	bg_event  3, 13, BGEVENT_READ, VioletGymStatue
	bg_event  6, 13, BGEVENT_READ, VioletGymStatue

	def_object_events
	object_event  5,  1, SPRITE_FALKNER, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, VioletGymFalknerScript, -1
	object_event  7,  6, SPRITE_YOUNGSTER, SPRITEMOVEDATA_STANDING_LEFT, 2, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_TRAINER, 3, TrainerBirdKeeperRod, -1
	object_event  2, 10, SPRITE_YOUNGSTER, SPRITEMOVEDATA_STANDING_RIGHT, 2, 0, -1, -1, PAL_NPC_BLUE, OBJECTTYPE_TRAINER, 3, TrainerBirdKeeperAbe, -1
	object_event  7, 13, SPRITE_GYM_GUIDE, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, VioletGymGuideScript, -1
