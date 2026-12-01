VariantPokedexEntries:
; One entry per variant, in VARIANTS_START order, indexed by
; (species index - VARIANTS_START).
;
; Variants are deliberately absent from PokedexDataPointerTable -- they hold no
; Pokedex slot, and that table must stay sized NUM_POKEMON -- so the form view
; reads their entry text from here instead.
	table_width 3
	dba CorsolaKantoPokedexEntry
	dba RaichuOrangePokedexEntry
	dba DragoniteKantoPokedexEntry
	dba SandshrewOrangePokedexEntry
	dba SandslashOrangePokedexEntry
	dba VulpixOrangePokedexEntry
	dba NinetalesOrangePokedexEntry
	dba GrowlitheOrangePokedexEntry
	dba ArcanineOrangePokedexEntry
	dba GeodudeOrangePokedexEntry
	dba GravelerOrangePokedexEntry
	dba GolemOrangePokedexEntry
	dba GrimerOrangePokedexEntry
	dba MukOrangePokedexEntry
	dba ExeggutorOrangePokedexEntry
	dba MarowakOrangePokedexEntry
	dba VoltorbOrangePokedexEntry
	dba ElectrodeOrangePokedexEntry
	dba PonytaKantoPokedexEntry
	dba RapidashKantoPokedexEntry
	dba SlowpokeKantoPokedexEntry
	dba SlowbroKantoPokedexEntry
	dba SlowkingKantoPokedexEntry
	dba WeezingKantoPokedexEntry
	dba DragoniteOrangePokedexEntry
	assert_table_length NUM_VARIANTS
