VariantBaseSpecies::
; The species each variant varies, in VARIANTS_START order. Indexed directly by
; (species index - VARIANTS_START), so the order here must match the order of
; the variant const block in constants/pokemon_constants.asm. The
; assert_table_length below catches a count mismatch; it cannot catch a
; reordering, so keep the two lists in step by hand.
	table_width 2
	dw CORSOLA ; CORSOLA_KANTO
	dw RAICHU  ; RAICHU_ORANGE
	dw DRAGONITE ; DRAGONITE_KANTO
	dw SANDSHREW ; SANDSHREW_ORANGE
	dw SANDSLASH ; SANDSLASH_ORANGE
	dw VULPIX ; VULPIX_ORANGE
	dw NINETALES ; NINETALES_ORANGE
	dw GROWLITHE ; GROWLITHE_ORANGE
	dw ARCANINE ; ARCANINE_ORANGE
	dw GEODUDE ; GEODUDE_ORANGE
	dw GRAVELER ; GRAVELER_ORANGE
	dw GOLEM ; GOLEM_ORANGE
	dw GRIMER ; GRIMER_ORANGE
	dw MUK ; MUK_ORANGE
	dw EXEGGUTOR ; EXEGGUTOR_ORANGE
	dw MAROWAK ; MAROWAK_ORANGE
	dw VOLTORB ; VOLTORB_ORANGE
	dw ELECTRODE ; ELECTRODE_ORANGE
	dw PONYTA ; PONYTA_KANTO
	dw RAPIDASH ; RAPIDASH_KANTO
	dw SLOWPOKE ; SLOWPOKE_KANTO
	dw SLOWBRO ; SLOWBRO_KANTO
	dw SLOWKING ; SLOWKING_KANTO
	dw WEEZING ; WEEZING_KANTO
	dw DRAGONITE ; DRAGONITE_ORANGE
	assert_table_length NUM_VARIANTS
