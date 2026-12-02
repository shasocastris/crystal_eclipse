	object_const_def
	const GOLDENRODCITY_POKEFAN_M1
	const GOLDENRODCITY_YOUNGSTER1
	const GOLDENRODCITY_COOLTRAINER_F1
	const GOLDENRODCITY_COOLTRAINER_F2
	const GOLDENRODCITY_YOUNGSTER2
	const GOLDENRODCITY_LASS
	const GOLDENRODCITY_GRAMPS
	const GOLDENRODCITY_MOVETUTOR

GoldenrodCity_MapScripts:
	def_scene_scripts

	def_callbacks
	callback MAPCALLBACK_NEWMAP, GoldenrodCityFlypointAndFloriaCallback
	callback MAPCALLBACK_OBJECTS, GoldenrodCityMoveTutorCallback

GoldenrodCityFlypointAndFloriaCallback:
	setflag ENGINE_FLYPOINT_GOLDENROD
	endcallback

GoldenrodCityMoveTutorCallback:
	callstd GoldenrodMoveTutorOutsideScript
	iffalse .MoveTutorInside
	appear GOLDENRODCITY_MOVETUTOR
	endcallback

.MoveTutorInside:
	disappear GOLDENRODCITY_MOVETUTOR
	endcallback

MoveTutorScript:
	faceplayer
	opentext
	writetext GoldenrodCityMoveTutorAskTeachAMoveText
	yesorno
	iffalse .Refused

	readvar VAR_DEXCAUGHT
	ifless 25, .NotEnoughPokemon
	ifless 50, .MoreAt50
	ifless 75, .MoreAt75
	ifless 100, .MoreAt100
	sjump .ChooseLesson

.MoreAt50:
	writetext GoldenrodCityMoveTutorCatch50Text
	sjump .MoreHint

.MoreAt75:
	writetext GoldenrodCityMoveTutorCatch75Text
	sjump .MoreHint

.MoreAt100:
	writetext GoldenrodCityMoveTutorCatch100Text
.MoreHint:
	promptbutton
.ChooseLesson:
	writetext GoldenrodCityMoveTutorWhichLessonText
	readvar VAR_DEXCAUGHT
	ifgreater 99, .FourLessons
	ifgreater 74, .ThreeLessons
	ifgreater 49, .TwoLessons
	loadmenu .OneLessonMenuHeader
	verticalmenu
	closewindow
	ifequal 1, .Lesson500
	sjump .Refused

.TwoLessons:
	loadmenu .TwoLessonsMenuHeader
	verticalmenu
	closewindow
	ifequal 1, .Lesson500
	ifequal 2, .Lesson1000
	sjump .Refused

.ThreeLessons:
	loadmenu .ThreeLessonsMenuHeader
	verticalmenu
	closewindow
	ifequal 1, .Lesson500
	ifequal 2, .Lesson1000
	ifequal 3, .Lesson1500
	sjump .Refused

.FourLessons:
	loadmenu .FourLessonsMenuHeader
	verticalmenu
	closewindow
	ifequal 1, .Lesson500
	ifequal 2, .Lesson1000
	ifequal 3, .Lesson1500
	ifequal 4, .Lesson2000
	sjump .Refused

.Lesson500:
	writetext GoldenrodCityMoveTutorWhichMoveShouldITeachText
	loadmenu .Lesson500MenuHeader
	verticalmenu
	closewindow
	ifequal 1, .PayDay
	ifequal 2, .Teleport
	ifequal 3, .Nourishment
	ifequal 4, .Bubblebeam
	sjump .Incompatible

.PayDay:
	scall .Pay500
	loadmoveindex PAY_DAY
	sjump .Teach500

.Teleport:
	scall .Pay500
	loadmoveindex TELEPORT
	sjump .Teach500

.Nourishment:
	scall .Pay500
	loadmoveindex NOURISHMENT
	sjump .Teach500

.Bubblebeam:
	scall .Pay500
	loadmoveindex BUBBLEBEAM
.Teach500:
	writetext GoldenrodCityMoveTutorMoveText
	special MoveTutor
	iftrue .Incompatible
	writetext GoldenrodCityMoveTutorIfYouUnderstandYouveMadeItText
	promptbutton
	takecoins 500
	sjump .Paid

.Lesson1000:
	writetext GoldenrodCityMoveTutorWhichMoveShouldITeachText
	loadmenu .Lesson1000MenuHeader
	verticalmenu
	closewindow
	ifequal 1, .SeismicToss
	ifequal 2, .Counter
	ifequal 3, .Mimic
	ifequal 4, .Reflect
	sjump .Incompatible

.SeismicToss:
	scall .Pay1000
	loadmoveindex SEISMIC_TOSS
	sjump .Teach1000

.Counter:
	scall .Pay1000
	loadmoveindex COUNTER
	sjump .Teach1000

.Mimic:
	scall .Pay1000
	loadmoveindex MIMIC
	sjump .Teach1000

.Reflect:
	scall .Pay1000
	loadmoveindex REFLECT
.Teach1000:
	writetext GoldenrodCityMoveTutorMoveText
	special MoveTutor
	iftrue .Incompatible
	writetext GoldenrodCityMoveTutorIfYouUnderstandYouveMadeItText
	promptbutton
	takecoins 1000
	sjump .Paid

.Lesson1500:
	writetext GoldenrodCityMoveTutorWhichMoveShouldITeachText
	loadmenu .Lesson1500MenuHeader
	verticalmenu
	closewindow
	ifequal 1, .BodySlam
	ifequal 2, .Substitute
	ifequal 3, .TriAttack
	ifequal 4, .MegaPunch
	sjump .Incompatible

.BodySlam:
	scall .Pay1500
	loadmoveindex BODY_SLAM
	sjump .Teach1500

.Substitute:
	scall .Pay1500
	loadmoveindex SUBSTITUTE
	sjump .Teach1500

.TriAttack:
	scall .Pay1500
	loadmoveindex TRI_ATTACK
	sjump .Teach1500

.MegaPunch:
	scall .Pay1500
	loadmoveindex MEGA_PUNCH
.Teach1500:
	writetext GoldenrodCityMoveTutorMoveText
	special MoveTutor
	iftrue .Incompatible
	writetext GoldenrodCityMoveTutorIfYouUnderstandYouveMadeItText
	promptbutton
	takecoins 1500
	sjump .Paid

.Lesson2000:
	writetext GoldenrodCityMoveTutorWhichMoveShouldITeachText
	loadmenu .Lesson2000MenuHeader
	verticalmenu
	closewindow
	ifequal 1, .SwordsDance
	ifequal 2, .DoubleEdge
	ifequal 3, .MegaKick
	sjump .Incompatible

.SwordsDance:
	scall .Pay2000
	loadmoveindex SWORDS_DANCE
	sjump .Teach2000

.DoubleEdge:
	scall .Pay2000
	loadmoveindex DOUBLE_EDGE
	sjump .Teach2000

.MegaKick:
	scall .Pay2000
	loadmoveindex MEGA_KICK
.Teach2000:
	writetext GoldenrodCityMoveTutorMoveText
	special MoveTutor
	iftrue .Incompatible
	writetext GoldenrodCityMoveTutorIfYouUnderstandYouveMadeItText
	promptbutton
	takecoins 2000
	sjump .Paid

; Returns only if the player agrees to pay and has the coins.
.Pay500:
	special DisplayCoinCaseBalance
	writetext GoldenrodCityMoveTutorAsk500CoinsText
	yesorno
	iffalse .DeclinedPrice
	checkcoins 500
	ifequal HAVE_LESS, .NotEnoughMoney
	end

.Pay1000:
	special DisplayCoinCaseBalance
	writetext GoldenrodCityMoveTutorAsk1000CoinsText
	yesorno
	iffalse .DeclinedPrice
	checkcoins 1000
	ifequal HAVE_LESS, .NotEnoughMoney
	end

.Pay1500:
	special DisplayCoinCaseBalance
	writetext GoldenrodCityMoveTutorAsk1500CoinsText
	yesorno
	iffalse .DeclinedPrice
	checkcoins 1500
	ifequal HAVE_LESS, .NotEnoughMoney
	end

.Pay2000:
	special DisplayCoinCaseBalance
	writetext GoldenrodCityMoveTutorAsk2000CoinsText
	yesorno
	iffalse .DeclinedPrice
	checkcoins 2000
	ifequal HAVE_LESS, .NotEnoughMoney
	end

.DeclinedPrice:
	writetext GoldenrodCityMoveTutorHmTooBadText
	waitbutton
	closetext
	endall

.NotEnoughMoney:
	writetext GoldenrodCityMoveTutorYouDontHaveEnoughCoinsText
	waitbutton
	closetext
	endall

.Paid:
	waitsfx
	playsound SFX_TRANSACTION
	special DisplayCoinCaseBalance
	writetext GoldenrodCityMoveTutorFarewellKidText
	waitbutton
	closetext
	readvar VAR_FACING
	ifequal LEFT, .WalkAroundPlayer
	applymovement GOLDENRODCITY_MOVETUTOR, GoldenrodCityMoveTutorEnterGameCornerMovement
	sjump .GoInside

.WalkAroundPlayer:
	applymovement GOLDENRODCITY_MOVETUTOR, GoldenrodCityMoveTutorWalkAroundPlayerThenEnterGameCornerMovement
.GoInside:
	playsound SFX_ENTER_DOOR
	disappear GOLDENRODCITY_MOVETUTOR
	setflag ENGINE_DAILY_MOVE_TUTOR
	clearevent EVENT_GOLDENROD_MOVE_TUTOR_LEFT_MORN
	clearevent EVENT_GOLDENROD_MOVE_TUTOR_LEFT_DAY
	clearevent EVENT_GOLDENROD_MOVE_TUTOR_LEFT_NITE
	clearevent EVENT_GOLDENROD_MOVE_TUTOR_LEFT_EVE
	waitsfx
	readvar VAR_TIMEOFDAY
	ifequal MORN_F, .LeftInMorning
	ifequal DAY_F, .LeftInDay
	ifequal NITE_F, .LeftAtNight
	setevent EVENT_GOLDENROD_MOVE_TUTOR_LEFT_EVE
	end

.LeftInMorning:
	setevent EVENT_GOLDENROD_MOVE_TUTOR_LEFT_MORN
	end

.LeftInDay:
	setevent EVENT_GOLDENROD_MOVE_TUTOR_LEFT_DAY
	end

.LeftAtNight:
	setevent EVENT_GOLDENROD_MOVE_TUTOR_LEFT_NITE
	end

.NotEnoughPokemon:
	writetext GoldenrodCityMoveTutorNeedMorePokemonText
	waitbutton
	closetext
	end

.Refused:
	writetext GoldenrodCityMoveTutorAwwButTheyreAmazingText
	waitbutton
	closetext
	end

.Incompatible:
	writetext GoldenrodCityMoveTutorBButText
	waitbutton
	closetext
	end

.OneLessonMenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 0, 6, 15, TEXTBOX_Y - 1
	dw .OneLessonMenuData
	db 1 ; default option

.OneLessonMenuData:
	db STATICMENU_CURSOR ; flags
	db 2 ; items
	db "500 COINS@"
	db "CANCEL@"

.TwoLessonsMenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 0, 4, 15, TEXTBOX_Y - 1
	dw .TwoLessonsMenuData
	db 1 ; default option

.TwoLessonsMenuData:
	db STATICMENU_CURSOR ; flags
	db 3 ; items
	db "500 COINS@"
	db "1000 COINS@"
	db "CANCEL@"

.ThreeLessonsMenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 0, 2, 15, TEXTBOX_Y - 1
	dw .ThreeLessonsMenuData
	db 1 ; default option

.ThreeLessonsMenuData:
	db STATICMENU_CURSOR ; flags
	db 4 ; items
	db "500 COINS@"
	db "1000 COINS@"
	db "1500 COINS@"
	db "CANCEL@"

.FourLessonsMenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 0, 0, 15, TEXTBOX_Y - 1
	dw .FourLessonsMenuData
	db 1 ; default option

.FourLessonsMenuData:
	db STATICMENU_CURSOR ; flags
	db 5 ; items
	db "500 COINS@"
	db "1000 COINS@"
	db "1500 COINS@"
	db "2000 COINS@"
	db "CANCEL@"

.Lesson500MenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 0, 0, 15, TEXTBOX_Y - 1
	dw .Lesson500MenuData
	db 1 ; default option

.Lesson500MenuData:
	db STATICMENU_CURSOR ; flags
	db 5 ; items
	db "PAY DAY@"
	db "TELEPORT@"
	db "NOURISHMENT@"
	db "BUBBLEBEAM@"
	db "CANCEL@"

.Lesson1000MenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 0, 0, 15, TEXTBOX_Y - 1
	dw .Lesson1000MenuData
	db 1 ; default option

.Lesson1000MenuData:
	db STATICMENU_CURSOR ; flags
	db 5 ; items
	db "SEISMIC TOSS@"
	db "COUNTER@"
	db "MIMIC@"
	db "REFLECT@"
	db "CANCEL@"

.Lesson1500MenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 0, 0, 15, TEXTBOX_Y - 1
	dw .Lesson1500MenuData
	db 1 ; default option

.Lesson1500MenuData:
	db STATICMENU_CURSOR ; flags
	db 5 ; items
	db "BODY SLAM@"
	db "SUBSTITUTE@"
	db "TRI ATTACK@"
	db "MEGA PUNCH@"
	db "CANCEL@"

.Lesson2000MenuHeader:
	db MENU_BACKUP_TILES ; flags
	menu_coords 0, 2, 15, TEXTBOX_Y - 1
	dw .Lesson2000MenuData
	db 1 ; default option

.Lesson2000MenuData:
	db STATICMENU_CURSOR ; flags
	db 4 ; items
	db "SWORDS DANCE@"
	db "DOUBLE-EDGE@"
	db "MEGA KICK@"
	db "CANCEL@"

GoldenrodCityPokefanMScript:
	jumptextfaceplayer GoldenrodCityPokefanMText

GoldenrodCityYoungster1Script:
	jumptextfaceplayer GoldenrodCityYoungster1Text

GoldenrodCityCooltrainerF1Script:
	jumptextfaceplayer GoldenrodCityCooltrainerF1Text

GoldenrodCityCooltrainerF2Script:
	faceplayer
	opentext
	checkflag ENGINE_RADIO_CARD
	iftrue .GotRadioCard
	writetext GoldenrodCityCooltrainerF2Text
	waitbutton
	closetext
	end

.GotRadioCard:
	writetext GoldenrodCityCooltrainerF2Text_GotRadioCard
	waitbutton
	closetext
	end

GoldenrodCityYoungster2Script:
	jumptextfaceplayer GoldenrodCityYoungster2Text

GoldenrodCityLassScript:
	jumptextfaceplayer GoldenrodCityLassText

GoldenrodCityGrampsScript:
	jumptextfaceplayer GoldenrodCityGrampsText

GoldenrodCityStationSign:
	jumptext GoldenrodCityStationSignText

GoldenrodCityRadioTowerSign:
	jumptext GoldenrodCityRadioTowerSignText

GoldenrodDeptStoreSign:
	jumptext GoldenrodDeptStoreSignText

GoldenrodGymSign:
	jumptext GoldenrodGymSignText

GoldenrodCitySign:
	jumptext GoldenrodCitySignText

GoldenrodCityBikeShopSign:
	jumptext GoldenrodCityBikeShopSignText

GoldenrodCityGameCornerSign:
	jumptext GoldenrodCityGameCornerSignText

GoldenrodCityNameRaterSign:
	jumptext GoldenrodCityNameRaterSignText

GoldenrodCityUndergroundSign:
	jumptext GoldenrodCityUndergroundSignText

GoldenrodCityPokecenterSign:
	jumpstd PokecenterSignScript

GoldenrodCityFlowerShopSign:
	jumptext GoldenrodCityFlowerShopSignText

GoldenrodBeautySchoolSign:
	jumptext GoldenrodBeautySchoolSignText

GoldenrodCityMoveTutorEnterGameCornerMovement:
	step RIGHT
	step RIGHT
	step UP
	step_end

GoldenrodCityMoveTutorWalkAroundPlayerThenEnterGameCornerMovement:
	step DOWN
	step RIGHT
	step RIGHT
	step UP
	step UP
	step_end

GoldenrodCityPokefanMText:
	text "There's a #MON"
	line "SALON in GOLDENROD"

	para "that's run by two"
	line "brothers."

	para "The older brother"
	line "is good, but the"

	para "younger one really"
	line "isn't."

	para "But sometimes the"
	line "younger one does a"

	para "better job than"
	line "his brother."

	para "Every time I go, I"
	line "have a hard time"

	para "trying to decide"
	line "whom I should use…"
	done

GoldenrodCityYoungster1Text:
	text "I know there's a"
	line "new BIKE SHOP, but"

	para "I can't find it"
	line "anywhere."
	done

GoldenrodCityCooltrainerF1Text:
	text "There's an old guy"
	line "in town that will"
	cont "teach your #MON"
	cont "really good moves,"

	para "but only if you've"
	line "caught a bunch of"
	cont "#MON."
	done

GoldenrodCityCooltrainerF2Text:
	text "The RADIO TOWER in"
	line "GOLDENROD CITY is"
	cont "a landmark."

	para "They're running a"
	line "promotional cam-"
	cont "paign right now."

	para "They'll modify"
	line "your #GEAR,"

	para "so it can also"
	line "serve as a radio."
	done

GoldenrodCityCooltrainerF2Text_GotRadioCard:
	text "Oh, your #GEAR"
	line "works as a radio!"
	done

GoldenrodCityYoungster2Text:
	text "E-he-he-he…"

	para "I got in trouble"
	line "for playing in the"

	para "basement of the"
	line "DEPT.STORE."
	done

GoldenrodCityLassText:
	text "The man at that"
	line "house rates your"
	cont "#MON names."

	para "He can even rename"
	line "your #MON."
	done

GoldenrodCityGrampsText:
	text "Do you know about"
	line "MOOMOO MILK?"

	para "You can buy it at"
	line "MOOMOO FARM on"
	cont "Route 41."

	para "It's supposed to"
	line "be good for health"

	para "and beauty."
	line "I really want to"

	para "try some. I bet"
	line "it's delicious!"
	done

GoldenrodCityStationSignText:
	text "GOLDENROD CITY"
	line "STATION"
	done

GoldenrodCityRadioTowerSignText:
	text "GOLDENROD CITY"
	line "RADIO TOWER"
	done

GoldenrodDeptStoreSignText:
	text "Full Selection of"
	line "#MON Goods!"

	para "GOLDENROD CITY"
	line "DEPT.STORE"
	done

GoldenrodGymSignText:
	text "GOLDENROD CITY"
	line "#MON GYM"
	cont "LEADER: WHITNEY"

	para "The Incredibly"
	line "Pretty Girl!"
	done

GoldenrodCitySignText:
	text "GOLDENROD CITY"

	para "The Festive City"
	line "of Opulent Charm"
	done

GoldenrodCityBikeShopSignText:
	text "The World is a"
	line "Cycle Path!"
	cont "BIKE SHOP"
	done

GoldenrodCityGameCornerSignText:
	text "Your Playground!"

	para "GOLDENROD CITY"
	line "GAME CORNER"
	done

GoldenrodCityNameRaterSignText:
	text "NAME RATER"

	para "Get Your #MON"
	line "Nicknames Rated"
	done

GoldenrodCityUndergroundSignText:
	text "UNDERGROUND"
	line "ENTRANCE"
	done

GoldenrodCityFlowerShopSignText:
	text "Blooming Beautiful"
	line "FLOWER SHOP"
	done

GoldenrodBeautySchoolSignText:
	text "Glitter & Grace"

	para "Where Beauties and"
	line "#MON Shine!"
	done

GoldenrodCityMoveTutorAskTeachAMoveText:
	text "I can teach your"
	line "#MON amazing"

	para "moves if you'd"
	line "like."

	para "Should I teach a"
	line "new move?"
	done

GoldenrodCityMoveTutorAsk500CoinsText:
	text "It will cost you"
	line "500 coins. Okay?"
	done

GoldenrodCityMoveTutorAsk1000CoinsText:
	text "It will cost you"
	line "1000 coins. Okay?"
	done

GoldenrodCityMoveTutorAsk1500CoinsText:
	text "It will cost you"
	line "1500 coins. Okay?"
	done

GoldenrodCityMoveTutorAsk2000CoinsText:
	text "It will cost you"
	line "2000 coins. Okay?"
	done

GoldenrodCityMoveTutorNeedMorePokemonText:
	text "Hmm, you seem like"
	line "a promising young"
	cont "trainer, but…"
	
	para "My advanced moves"
	line "require deep"
	cont "understanding of"
	cont "#MON diversity."
	
	para "Come back when"
	line "you've caught at"
	cont "least 25 different"
	cont "#MON species!"
	
	para "Experience with"
	line "many #MON will"
	cont "help you use these"
	cont "moves effectively."
	done

GoldenrodCityMoveTutorCatch50Text:
	text "I've got more up"
	line "my sleeve, too!"

	para "Catch 50 kinds of"
	line "#MON, and I'll"
	cont "teach you more!"
	done

GoldenrodCityMoveTutorCatch75Text:
	text "I've got more up"
	line "my sleeve, too!"

	para "Catch 75 kinds of"
	line "#MON, and I'll"
	cont "teach you more!"
	done

GoldenrodCityMoveTutorCatch100Text:
	text "I've got more up"
	line "my sleeve, too!"

	para "Catch 100 kinds of"
	line "#MON, and I'll"
	cont "teach you more!"
	done

GoldenrodCityMoveTutorWhichLessonText:
	text "Which lesson will"
	line "it be?"
	done

GoldenrodCityMoveTutorAwwButTheyreAmazingText:
	text "Aww… But they're"
	line "amazing…"
	done

GoldenrodCityMoveTutorWhichMoveShouldITeachText:
	text "Wahahah! You won't"
	line "regret it!"

	para "Which move should"
	line "I teach?"
	done

GoldenrodCityMoveTutorHmTooBadText:
	text "Hm, too bad. I'll"
	line "have to get some"
	cont "cash from home…"
	done

GoldenrodCityMoveTutorIfYouUnderstandYouveMadeItText:
	text "If you understand"
	line "what's so amazing"

	para "about this move,"
	line "you've made it as"
	cont "a trainer."
	done

GoldenrodCityMoveTutorFarewellKidText:
	text "Wahahah!"
	line "Farewell, kid!"
	done

GoldenrodCityMoveTutorBButText:
	text "B-but…"
	done

GoldenrodCityMoveTutorYouDontHaveEnoughCoinsText:
	text "…You don't have"
	line "enough coins here…"
	done

GoldenrodCityMoveTutorMoveText:
	text_start
	done

GoldenrodCity_MapEvents:
	db 0, 0 ; filler

	def_warp_events
	warp_event 24,  7, GOLDENROD_GYM, 1
	warp_event 29, 29, GOLDENROD_BIKE_SHOP, 1
	warp_event 31, 21, GOLDENROD_HAPPINESS_RATER, 1
	warp_event  5, 25, BILLS_FAMILYS_HOUSE, 1
	warp_event  9, 13, GOLDENROD_MAGNET_TRAIN_STATION, 2
	warp_event 29,  5, GOLDENROD_FLOWER_SHOP, 1
	warp_event 33,  9, GOLDENROD_UNDERGROUND_ENTRANCES, 11
	warp_event 15,  7, GOLDENROD_NAME_RATER, 1
	warp_event 24, 27, GOLDENROD_DEPT_STORE_1F, 1
	warp_event 14, 21, GOLDENROD_GAME_CORNER, 1
	warp_event  5, 15, RADIO_TOWER_1F, 1
	warp_event 19,  1, ROUTE_35_GOLDENROD_GATE, 3
	warp_event  9,  5, GOLDENROD_UNDERGROUND_ENTRANCES, 5
	warp_event 11, 29, GOLDENROD_UNDERGROUND_ENTRANCES, 2
	warp_event 15, 27, GOLDENROD_POKECOM_CENTER, 2
	warp_event 26, 15, GOLDENROD_GLITTER_AND_GRACE, 1
	warp_event 35, 27, GOLDENROD_UNDERGROUND_ENTRANCES, 8

	def_coord_events

	def_bg_events
	bg_event 10, 14, BGEVENT_READ, GoldenrodCityStationSign
	bg_event  4, 17, BGEVENT_READ, GoldenrodCityRadioTowerSign
	bg_event 26, 27, BGEVENT_READ, GoldenrodDeptStoreSign
	bg_event 26,  9, BGEVENT_READ, GoldenrodGymSign
	bg_event 22, 18, BGEVENT_READ, GoldenrodCitySign
	bg_event 28, 30, BGEVENT_READ, GoldenrodCityBikeShopSign
	bg_event 16, 22, BGEVENT_READ, GoldenrodCityGameCornerSign
	bg_event 12,  7, BGEVENT_READ, GoldenrodCityNameRaterSign
	bg_event  8,  6, BGEVENT_READ, GoldenrodCityUndergroundSign
	bg_event 12, 30, BGEVENT_READ, GoldenrodCityUndergroundSign
	bg_event 34, 29, BGEVENT_READ, GoldenrodCityUndergroundSign
	bg_event 17, 27, BGEVENT_UP, GoldenrodCityPokecenterSign
	bg_event 16, 27, BGEVENT_UP, GoldenrodCityPokecenterSign
	bg_event 30,  6, BGEVENT_READ, GoldenrodCityFlowerShopSign
	bg_event 27, 16, BGEVENT_READ, GoldenrodBeautySchoolSign

	def_object_events
	object_event  7, 18, SPRITE_POKEFAN_M, SPRITEMOVEDATA_STANDING_UP, 0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, GoldenrodCityPokefanMScript, -1
	object_event 30, 17, SPRITE_YOUNGSTER, SPRITEMOVEDATA_WANDER, 1, 1, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, GoldenrodCityYoungster1Script, -1
	object_event 12, 16, SPRITE_COOLTRAINER_F, SPRITEMOVEDATA_STANDING_LEFT, 0, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, GoldenrodCityCooltrainerF1Script, -1
	object_event 20, 26, SPRITE_COOLTRAINER_F, SPRITEMOVEDATA_WANDER, 1, 2, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, GoldenrodCityCooltrainerF2Script, -1
	object_event 19, 17, SPRITE_YOUNGSTER, SPRITEMOVEDATA_WANDER, 1, 1, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, GoldenrodCityYoungster2Script, -1
	object_event 17, 10, SPRITE_LASS, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 2, 0, -1, -1, PAL_NPC_GREEN, OBJECTTYPE_SCRIPT, 0, GoldenrodCityLassScript, -1
	object_event 11, 27, SPRITE_GRAMPS, SPRITEMOVEDATA_WALK_LEFT_RIGHT, 1, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, GoldenrodCityGrampsScript, -1
	object_event 12, 22, SPRITE_POKEFAN_M, SPRITEMOVEDATA_SPINRANDOM_SLOW, 0, 0, -1, -1, PAL_NPC_RED, OBJECTTYPE_SCRIPT, 0, MoveTutorScript, EVENT_GOLDENROD_CITY_MOVE_TUTOR
