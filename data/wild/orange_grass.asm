; Orange Islands Pokémon in grass
;
; Shamouti Cave is here rather than in water despite having no grass tiles:
; land encounters in caves run off the grass table on ordinary floor, the same
; way Union Cave and Ice Path do.
;
; No seasonal variants by design (M3: tropical) -- these base entries are the
; whole story, and no orange column exists in season_grass_data.

OrangeGrassWildMons:

	def_grass_wildmons SHAMOUTI_ISLAND
	db 10 percent ; encounter rate
	; morn
	dbw 22, SANDSHREW_ORANGE
	dbw 22, VULPIX_ORANGE
	dbw 24, PIKACHU
	dbw 24, EXEGGCUTE
	dbw 26, GROWLITHE_ORANGE
	dbw 28, TURTONATOR
	dbw 28, EXEGGCUTE
	; day
	dbw 22, SANDSHREW_ORANGE
	dbw 22, VULPIX_ORANGE
	dbw 24, PIKACHU
	dbw 24, EXEGGCUTE
	dbw 26, GROWLITHE_ORANGE
	dbw 28, TURTONATOR
	dbw 28, EXEGGCUTE
	; nite
	dbw 22, VOLTORB_ORANGE
	dbw 22, ODDISH
	dbw 24, PIKACHU
	dbw 24, ZUBAT
	dbw 26, GROWLITHE_ORANGE
	dbw 28, TURTONATOR
	dbw 28, ODDISH
	end_grass_wildmons

	def_grass_wildmons SHAMOUTI_CAVE
	db 10 percent ; encounter rate
	; morn
	dbw 28, ZUBAT
	dbw 28, GEODUDE_ORANGE
	dbw 30, PAWNIARD
	dbw 30, GEODUDE_ORANGE
	dbw 32, SLOWPOKE
	dbw 32, ONIX
	dbw 34, GRIMER_ORANGE
	; day
	dbw 28, ZUBAT
	dbw 28, GEODUDE_ORANGE
	dbw 30, PAWNIARD
	dbw 30, GEODUDE_ORANGE
	dbw 32, SLOWPOKE
	dbw 32, ONIX
	dbw 34, GRIMER_ORANGE
	; nite
	dbw 28, ZUBAT
	dbw 28, GEODUDE_ORANGE
	dbw 30, PAWNIARD
	dbw 30, GEODUDE_ORANGE
	dbw 32, SLOWPOKE
	dbw 32, ONIX
	dbw 34, GRIMER_ORANGE
	end_grass_wildmons

	db -1 ; end
