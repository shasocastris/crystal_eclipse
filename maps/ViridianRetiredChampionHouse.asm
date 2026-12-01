	object_const_def
	const VIRIDIAN_RETIRED_CHAMPION_HOUSE_CLERK

ViridianRetiredChampionHouse_MapScripts:
	def_scene_scripts

	def_callbacks

ViridianRetiredChampionScript:
	faceplayer
	opentext
	; Has the player beaten the Trainer House?
	checkevent EVENT_VIRIDIAN_TRAINER_HOUSE_CLEARED
	iftrue .Unlocked
	writetext RetiredChampionLockedText
	waitbutton
	closetext
	end

.Unlocked:
	writetext RetiredChampionIntroText
	promptbutton
	writetext RetiredChampionDrinkRequestText
	loadmenu .DrinkMenuHeader
	verticalmenu
	closewindow
	ifequal 1, .FreshWater
	ifequal 2, .SodaPop
	ifequal 3, .Lemonade
	ifequal 4, .BerryJuice
	sjump .Cancelled

.FreshWater:
	checkitem FRESH_WATER
	iffalse .NoDrink
	writetext RetiredChampionFreshWaterText
	promptbutton
	loadmoveindex THUNDERBOLT
	writetext RetiredChampionTeachMoveText
	special MoveTutor
	iftrue .Incompatible
	takeitem FRESH_WATER
	sjump .TaughtMove

.SodaPop:
	checkitem SODA_POP
	iffalse .NoDrink
	writetext RetiredChampionSodaPopText
	promptbutton
	loadmoveindex FLAMETHROWER
	writetext RetiredChampionTeachMoveText
	special MoveTutor
	iftrue .Incompatible
	takeitem SODA_POP
	sjump .TaughtMove

.Lemonade:
	checkitem LEMONADE
	iffalse .NoDrink
	writetext RetiredChampionLemonadeText
	promptbutton
	loadmoveindex ROCK_SLIDE
	writetext RetiredChampionTeachMoveText
	special MoveTutor
	iftrue .Incompatible
	takeitem LEMONADE
	sjump .TaughtMove

.BerryJuice:
	checkitem BERRY_JUICE
	iffalse .NoDrink
	writetext RetiredChampionBerryJuiceText
	promptbutton
	loadmoveindex ICE_BEAM
	writetext RetiredChampionTeachMoveText
	special MoveTutor
	iftrue .Incompatible
	takeitem BERRY_JUICE
.TaughtMove:
	writetext RetiredChampionTaughtMoveText
	waitbutton
	closetext
	end

.Incompatible:
	writetext RetiredChampionIncompatibleText
	waitbutton
	closetext
	end

.NoDrink:
	writetext RetiredChampionNoDrinkText
	waitbutton
	closetext
	end

.Cancelled:
	writetext RetiredChampionMaybeNextTimeText
	waitbutton
	closetext
	end

.DrinkMenuHeader:
	db MENU_BACKUP_TILES
	menu_coords 0, 0, 15, TEXTBOX_Y - 1
	dw .DrinkMenuData
	db 1

.DrinkMenuData:
	db STATICMENU_CURSOR
	db 5
	db "FRESH WATER@"
	db "SODA POP@"
	db "LEMONADE@"
	db "BERRY JUICE@"
	db "CANCEL@"

; --- Dialogue ---

RetiredChampionLockedText:
	text "Hmph. Another"
	line "young trainer."

	para "Come talk to me"
	line "when you've proven"
	cont "yourself."

	para "Win at the TRAINER"
	line "HOUSE next door."
	cont "Then we'll talk."
	done

RetiredChampionIntroText:
	text "So you beat the"
	line "TRAINER HOUSE."

	para "Not bad. I used to"
	line "compete in the"
	cont "INDIGO LEAGUE"
	cont "myself, years ago."

	para "You've come a long"
	line "way to get here."

	para "For a price, I'll"
	line "teach your #MON"
	cont "the moves that"
	cont "made me CHAMPION."
	done

RetiredChampionDrinkRequestText:
	text "These old bones"
	line "get parched."

	para "Each drink buys"
	line "a different move."
	cont "Which will it be?"
	done

RetiredChampionFreshWaterText:
	text "FRESH WATER, eh?"
	line "Simple but honest."

	para "THUNDERBOLT it is."
	done

RetiredChampionSodaPopText:
	text "SODA POP! Now"
	line "we're talking."

	para "FLAMETHROWER it"
	line "is!"
	done

RetiredChampionLemonadeText:
	text "LEMONADE! You know"
	line "how to treat an"
	cont "old champion."

	para "ROCK SLIDE won me"
	line "my trophies."
	done

RetiredChampionBerryJuiceText:
	text "BERRY JUICE? Ha,"
	line "my grandkids drink"
	cont "that stuff."

	para "Still, a gesture"
	line "is a gesture."

	para "ICE BEAM it is."
	done

RetiredChampionTeachMoveText:
	text "Alright, which"
	line "#MON should"
	cont "learn this?"
	done

RetiredChampionTaughtMoveText:
	text "There you go."

	para "That move carried"
	line "me to the top."
	cont "Use it well."
	done

RetiredChampionIncompatibleText:
	text "No? Well, come"
	line "back any time."

	para "I'm not going"
	line "anywhere."
	done

RetiredChampionNoDrinkText:
	text "You don't have"
	line "that drink."

	para "An old friend runs"
	line "a shop in MT. MOON"
	cont "that sells what"
	cont "I'd like."
	done

RetiredChampionMaybeNextTimeText:
	text "Come back when"
	line "you're ready."
	done

ViridianRetiredChampionHouse_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event  2,  7, VIRIDIAN_CITY, 4
	warp_event  3,  7, VIRIDIAN_CITY, 4

	def_coord_events

	def_bg_events

	def_object_events
	object_event  2,  4, SPRITE_UNUSED_GUY, SPRITEMOVEDATA_STANDING_RIGHT, 0, 0, -1, -1, PAL_NPC_GRAY, OBJECTTYPE_SCRIPT, 0, ViridianRetiredChampionScript, -1
