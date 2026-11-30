	db 0 ; species ID placeholder

	db  73,  67,  75, 109,  81, 100
	evs   0,   0,   0,   2,   0,   0
	;   hp  atk  def  spd  sat  sdf

	db ICE, FAIRY ; type
	db 25 ; catch rate
	db 178 ; base exp
	dw NO_ITEM, NEVERMELTICE ; items
	db GENDER_F75 ; gender ratio
	INCBIN "gfx/pokemon/ninetales_orange/front.dimensions"
	dw NULL, NULL ; unused (beta front/back pics)
	db GROWTH_MEDIUM_FAST ; growth rate
	; tm/hm learnset
	tmhm HEADBUTT, CURSE, ROAR, TOXIC, HIDDEN_POWER, BLIZZARD, HYPER_BEAM, ICY_WIND, PROTECT, RAIN_DANCE, ENDURE, PAIN_SPLIT, IRON_TAIL, RETURN, DIG, DOUBLE_TEAM, SWAGGER, SLEEP_TALK, SWIFT, REST, ATTRACT, ICE_BEAM, BODY_SLAM, SUBSTITUTE
	; end
