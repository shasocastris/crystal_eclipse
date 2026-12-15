MACRO momitem
; money to trigger, cost, item
	assert _NARG == 3
	bigdt \1, \2
	dw \3
ENDM

; filler gifts, only after MomItems_2 is done
MomItems_1:
	momitem      0,  8800, HP_UP
	momitem      0,  8800, PROTEIN
	momitem      0,  8800, IRON
	momitem      0,  8800, CARBOS
	momitem      0,  8800, CALCIUM
	momitem      0,  8800, ZINC
.End

MomItems_2:
; triggers are her balance after earlier gifts; costs are ~90% of shop price
	momitem   1000,   600, SUPER_POTION
	momitem   1900,   300, REPEL
	momitem   5100,   450, ESCAPE_ROPE
	momitem   6650,  1850, MOON_STONE
	momitem   8800,  1050, ETHER
	momitem  11750,   500, FULL_HEAL
	momitem  15250,   500, GREAT_BALL
	momitem  20750,  1850, MIST_STONE
	momitem  24900,  1050, HYPER_POTION
	momitem  29850,   450, SUPER_REPEL
	momitem  35400,   500, GREAT_BALL
	momitem  42900,  1850, LEAF_STONE
	momitem  49050,  1800, MAX_ETHER
	momitem  55250,  1350, REVIVE
	momitem  61900,  1050, ULTRA_BALL
	momitem  72850,  1850, FIRE_STONE
	momitem  83000,  2250, MAX_POTION
	momitem  92750,   600, MAX_REPEL
	momitem 105150,  1050, ULTRA_BALL
	momitem 119100,  1850, WATER_STONE
	momitem 132250,  2700, ELIXER
	momitem 142550,  2700, FULL_RESTORE
	momitem 151850,  1050, ULTRA_BALL
	momitem 165800,  1850, THUNDERSTONE
	momitem 178950,  4050, MAX_ELIXER
	momitem 186900,  3600, MAX_REVIVE
	momitem 196300,  8800, PP_UP
	momitem 202500,  1850, SUN_STONE
	momitem 215650,  4300, RARE_CANDY
	momitem 231350,  4300, RARE_CANDY
.End

	bigdt 0 ; unused
