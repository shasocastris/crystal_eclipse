	db 0 ; species ID placeholder

	db  80, 120, 130,  45,  55,  65
	evs   0,   0,   3,   0,   0,   0
	;   hp  atk  def  spd  sat  sdf

	db ROCK, ELECTRIC ; type
	db 15 ; catch rate
	db 177 ; base exp
	dw NO_ITEM, MIST_STONE ; items
	db GENDER_F50 ; gender ratio
	INCBIN "gfx/pokemon/golem_orange/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	; tm/hm learnset
	tmhm DYNAMICPUNCH, HEADBUTT, CURSE, ROLLOUT, ROAR, TOXIC, ZAP_CANNON, HIDDEN_POWER, SUNNY_DAY, HYPER_BEAM, PROTECT, RAIN_DANCE, ENDURE, PAIN_SPLIT, THUNDER, EARTHQUAKE, RETURN, DIG, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SANDSTORM, ROCK_SLIDE, THUNDERPUNCH, REST, ATTRACT, FIRE_PUNCH, FURY_CUTTER, STRENGTH, FLASH, ROCK_SMASH, THUNDERBOLT, SEISMIC_TOSS, BODY_SLAM, SUBSTITUTE, DOUBLE_EDGE
	; end
