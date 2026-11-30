	db 0 ; species ID placeholder

	db  40,  80, 100,  20,  30,  30
	evs   0,   0,   1,   0,   0,   0
	;   hp  atk  def  spd  sat  sdf

	db ROCK, ELECTRIC ; type
	db 85 ; catch rate
	db 86 ; base exp
	dw NO_ITEM, MIST_STONE ; items
	db GENDER_F50 ; gender ratio
	INCBIN "gfx/pokemon/geodude_orange/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_SLOW ; growth rate
	; tm/hm learnset
	tmhm DYNAMICPUNCH, HEADBUTT, CURSE, ROLLOUT, TOXIC, HIDDEN_POWER, SUNNY_DAY, PROTECT, RAIN_DANCE, ENDURE, PAIN_SPLIT, THUNDER, EARTHQUAKE, RETURN, MUD_SLAP, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SANDSTORM, ROCK_SLIDE, THUNDERPUNCH, REST, ATTRACT, FIRE_PUNCH, FLASH, ROCK_SMASH, THUNDERBOLT, SEISMIC_TOSS, BODY_SLAM, SUBSTITUTE, DOUBLE_EDGE
	; end
