	object_const_def
	const ROUTE29_COOLTRAINER_M1
	const ROUTE29_YOUNGSTER
	const ROUTE29_TEACHER1
	const ROUTE29_FRUIT_TREE
	const ROUTE29_FISHER
	const ROUTE29_COOLTRAINER_M2
	const ROUTE29_TUSCANY
	const ROUTE29_POKE_BALL
	const ROUTE29_FRUIT_TREE_WEST_1
	const ROUTE29_FRUIT_TREE_WEST_2
	const ROUTE29_BUG_CATCHER
	const ROUTE29_LASS
	const ROUTE29_SENTRET
	const ROUTE29_HOOTHOOT
	const ROUTE29_POKEFAN_M
	const ROUTE29_GRANNY_COPY
	const ROUTE29_BEAUTY

Route29_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_OBJECTS, Route29ObjectsCallback

Route29ObjectsCallback:
; The tutorial NPCs keep their schedule in flags rather than time masks, so
; they can stay out at all hours until the first badge. (This callback runs
; before LoadObjectMasks, so an appear here can't override a time mask.)
	clearevent EVENT_ROUTE_29_YOUNGSTER_AWAY
	clearevent EVENT_ROUTE_29_TEACHER_AWAY
	checkflag ENGINE_ZEPHYRBADGE
	iffalse .Tuscany
	checktime DAY | EVE
	iftrue .YoungsterOut
	setevent EVENT_ROUTE_29_YOUNGSTER_AWAY
.YoungsterOut:
	checkseason WINTER
	iftrue .TeacherAway
	checktime MORN | DAY
	iftrue .Tuscany
.TeacherAway:
	setevent EVENT_ROUTE_29_TEACHER_AWAY
.Tuscany:
	checkflag ENGINE_POKEDEX
	iftrue .TuscanyAppears
	disappear ROUTE29_TUSCANY
	endcallback
.TuscanyAppears:
	appear ROUTE29_TUSCANY
	endcallback

TrainerCooltrainermAndy:
	trainer COOLTRAINERM, ANDY, EVENT_BEAT_COOLTRAINERM_ANDY, CooltrainermAndySeenText, CooltrainermAndyBeatenText, 0, .Script
.Script:
	opentext
	writetext CooltrainermAndyAfterText
	waitbutton
	closetext
	end

Route29YoungsterScript:
	jumptextfaceplayer Route29YoungsterText

Route29TeacherScript:
	jumptextfaceplayer Route29TeacherText

Route29FisherScript:
	jumptextfaceplayer Route29FisherText

Route29CooltrainerMScript:
	jumptextfaceplayer Route29CooltrainerMText

Route29BugCatcherScript:
	jumptextfaceplayer Route29BugCatcherText

Route29LassScript:
	jumptextfaceplayer Route29LassText

Route29PokefanMScript:
	faceplayer
	opentext
	checktime MORN
	iftrue .Morn
	writetext Route29PokefanMEveText
	sjump .Done

.Morn:
	writetext Route29PokefanMMornText
.Done:
	waitbutton
	closetext
	end

Route29BeautyScript:
	jumptextfaceplayer Route29BeautyText

Route29SentretScript:
	opentext
	writetext Route29SentretText
	cry SENTRET
	waitbutton
	loadmonindex 0, SENTRET
	special ShowPokedexEntry
	closetext
	end

Route29HoothootScript:
	opentext
	writetext Route29HoothootText
	cry HOOTHOOT
	waitbutton
	loadmonindex 0, HOOTHOOT
	special ShowPokedexEntry
	closetext
	end

TuscanyScript:
	faceplayer
	opentext
	checkevent EVENT_GOT_POLKADOT_BOW_FROM_TUSCANY
	iftrue TuscanyGaveBowScript
	readvar VAR_WEEKDAY
	ifequal TUESDAY, .GivePolkadotBow
	writetext TuscanySeenText
	waitbutton
	closetext
	winlosstext TuscanyBeatenText, TuscanyWinsText
	loadtrainer TEACHER, TUSCANY
	startbattle
	reloadmapafterbattle
	opentext
.GivePolkadotBow:
	writetext TuscanyGivesGiftText
	promptbutton
	verbosegiveitem POLKADOT_BOW
	iffalse TuscanyDoneScript
	setevent EVENT_GOT_POLKADOT_BOW_FROM_TUSCANY
	writetext TuscanyGaveGiftText
	waitbutton
	closetext
	end

TuscanyGaveBowScript:
	writetext TuscanyGaveBowText
	waitbutton
TuscanyDoneScript:
	closetext
	end

Route29Sign1:
	jumptext Route29Sign1Text

Route29Sign2:
	jumptext Route29Sign2Text

Route29FruitTree:
	fruittree FRUITTREE_ROUTE_29

Route29Potion:
	itemball POTION

Route29YoungsterText:
	text "Yo. How are your"
	line "#MON?"

	para "If they're weak"
	line "and not ready for"

	para "battle, keep out"
	line "of the grass."
	done

Route29TeacherText:
	text "See those ledges?"
	line "It's scary to jump"
	cont "off them."

	para "But you can go to"
	line "NEW BARK without"

	para "walking through"
	line "the grass."
	done

Route29FisherText:
	text "I wanted to take a"
	line "break, so I saved"

	para "to record my"
	line "progress."
	done

Route29CooltrainerMText:
	text "I'm camping out"
	line "to see HOOTHOOT."

	para "They only come"
	line "out at night."
	done

Route29BugCatcherText:
	text "Bugs are out"
	line "everywhere in"
	cont "summer!"
	done

Route29LassText:
	text "A spring picnic!"
	line "Want a sandwich?"
	done

Route29PokefanMMornText:
	text "Off to work in"
	line "CHERRYGROVE."
	done

Route29PokefanMEveText:
	text "Home to NEW BARK"
	line "at last!"
	done

Route29BeautyText:
	text "It's too warm to"
	line "sleep tonight."

	para "A walk under the"
	line "stars is nicer!"
	done

Route29SentretText:
	text "SENTRET: Sen!"
	done

Route29HoothootText:
	text "HOOTHOOT: Hoo!"
	done

CooltrainermAndySeenText:
	text "I've seen you a"
	line "couple times. How"

	para "many #MON have"
	line "you caught?"

	para "You can show me in"
	line "a battle!"
	done

CooltrainermAndyBeatenText:
	text "I need to catch"
	line "some tougher"
	cont "#MON!"
	done

CooltrainermAndyAfterText:
	text "#MON hide in"
	line "the grass. Who"

	para "knows when they'll"
	line "pop out…"
	done

TuscanySeenText:
	text "TUSCANY: Tuesday's"
	line "my special day!"

	para "That's when I give"
	line "away POLKADOT BOWS"
	cont "to nice trainers!"

	para "Too bad it's not"
	line "Tuesday, huh?"

	para "Tell you what--"
	line "beat me and I'll"
	cont "make an exception!"
	done

TuscanyBeatenText:
	text "Oh, your #MON"
	line "are wonderful!"
	done

TuscanyWinsText:
	text "I guess I'll keep"
	line "my bow…"
	done

TuscanyGivesGiftText:
	text "TUSCANY: Here you"
	line "go! This will look"
	cont "perfect on one of"
	cont "your #MON!"
	done

TuscanyGaveGiftText:
	text "A lovely piece,"
	line "wouldn't you say?"

	para "It strengthens"
	line "fairy-type moves."

	para "Make sure to put"
	line "it to good use!"
	done

TuscanyGaveBowText:
	text "TUSCANY: Have you"
	line "met MONICA, my"
	cont "older sister?"

	para "Or my younger"
	line "brother, WESLEY?"

	para "I am the second of"
	line "seven children."
	done

Route29Sign1Text:
	text "ROUTE 29"

	para "CHERRYGROVE CITY -"
	line "NEW BARK TOWN"
	done

Route29Sign2Text:
	text "ROUTE 29"

	para "CHERRYGROVE CITY -"
	line "NEW BARK TOWN"
	done

Route29_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 27,  1, ROUTE_29_ROUTE_46_GATE, 3

	def_coord_events

	def_bg_events
	bg_event 51,  7, BGEVENT_READ, Route29Sign1
	bg_event  3,  5, BGEVENT_READ, Route29Sign2

	def_object_events
	object_event 50, 12, SPRITE_COOLTRAINER_M, SPRITEMOVEDATA_STANDING_UP, 1, 1, -1, -1, 0, OBJECTTYPE_TRAINER, 4, TrainerCooltrainermAndy, -1
	object_event 27, 16, SPRITE_YOUNGSTER, SPRITEMOVEDATA_WALK_UP_DOWN, 0, 1, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, Route29YoungsterScript, EVENT_ROUTE_29_YOUNGSTER_AWAY
	object_event 15, 11, SPRITE_TEACHER, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 1, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, Route29TeacherScript, EVENT_ROUTE_29_TEACHER_AWAY
	object_event 12,  2, SPRITE_FRUIT_TREE, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, Route29FruitTree, -1
	object_event 25,  3, SPRITE_FISHER, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, DAY | EVE, PAL_NPC_BLUE, OBJECTTYPE_SCRIPT, 0, Route29FisherScript, -1
	object_event 13,  4, SPRITE_COOLTRAINER_M, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, EVE | NITE, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, Route29CooltrainerMScript, -1, SPRING | SUMMER | AUTUMN
	object_event 29, 12, SPRITE_TEACHER, SPRITEMOVEDATA_SPINRANDOM_SLOW, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, TuscanyScript, EVENT_ROUTE_29_TUSCANY_OF_TUESDAY
	object_event 48,  2, SPRITE_POKE_BALL, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, OBJECTTYPE_ITEMBALL, 0, Route29Potion, EVENT_ROUTE_29_POTION
	object_event -3,  3, SPRITE_FRUIT_TREE, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, 0, 0, 0, -1
	object_event -5,  3, SPRITE_FRUIT_TREE, SPRITEMOVEDATA_STILL, 0, 0, -1, -1, 0, 0, 0, 0, -1
	object_event 22,  6, SPRITE_BUG_CATCHER, SPRITEMOVEDATA_SPINRANDOM_SLOW, 0, 0, -1, MORN | DAY, 0, OBJECTTYPE_SCRIPT, 0, Route29BugCatcherScript, -1, SUMMER
	object_event 24, 11, SPRITE_LASS, SPRITEMOVEDATA_STANDING_DOWN, 0, 0, -1, DAY, PAL_NPC_PINK, OBJECTTYPE_SCRIPT, 0, Route29LassScript, -1, SPRING
	object_event 46,  8, SPRITE_SENTRET, SPRITEMOVEDATA_POKEMON, 0, 0, -1, MORN | DAY, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, Route29SentretScript, -1, SPRING | SUMMER | AUTUMN
	object_event 11,  2, SPRITE_HOOTHOOT, SPRITEMOVEDATA_POKEMON, 0, 0, -1, NITE, PAL_NPC_BROWN, OBJECTTYPE_SCRIPT, 0, Route29HoothootScript, -1
	object_event 20, 14, SPRITE_POKEFAN_M, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 2, 0, -1, MORN | EVE, 0, OBJECTTYPE_SCRIPT, 0, Route29PokefanMScript, -1
	; New Bark's Granny (2,13 there), seen across the east connection
	object_event 62, 13, SPRITE_GRANNY, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, DAY, PAL_NPC_PURPLE, 0, 0, 0, -1, SPRING | SUMMER | AUTUMN
	object_event 27,  3, SPRITE_BEAUTY, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 1, 0, -1, NITE, 0, OBJECTTYPE_SCRIPT, 0, Route29BeautyScript, -1, SPRING | SUMMER
