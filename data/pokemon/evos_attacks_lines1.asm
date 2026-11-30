; Evolution lines whose lowest dex number is below 116.
; Variants follow their line; legendaries are in evos_attacks_legendaries.asm.

BulbasaurEvosAttacks:
	dbbw EVOLVE_LEVEL, 16, IVYSAUR
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, GROWL
	dbw 6, LEECH_SEED
	dbw 9, VINE_WHIP
	dbw 12, POISONPOWDER
	dbw 15, RAZOR_WIND
	dbw 18, LIGHT_SCREEN
	dbw 21, RAZOR_LEAF
	dbw 24, SWEET_SCENT
	dbw 27, SLUDGE
	dbw 30, SLEEP_POWDER
	dbw 33, SLUDGE_BOMB
	dbw 36, SAFEGUARD
	dbw 39, PETAL_DANCE
	dbw 42, CHARM
	dbw 45, SOLARBEAM
	dbw 48, SUNNY_DAY
	dbw 51, SKULL_BASH
	dbw 54, GROWTH
	dbw 60, SYNTHESIS
	db 0 ; no more level-up moves

IvysaurEvosAttacks:
	dbbw EVOLVE_LEVEL, 32, VENUSAUR
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, GROWL
	dbw 6, LEECH_SEED
	dbw 9, VINE_WHIP
	dbw 12, POISONPOWDER
	dbw 15, RAZOR_WIND
	dbw 19, LIGHT_SCREEN
	dbw 23, RAZOR_LEAF
	dbw 27, SWEET_SCENT
	dbw 30, SLUDGE
	dbw 34, SLEEP_POWDER
	dbw 38, SLUDGE_BOMB
	dbw 42, SAFEGUARD
	dbw 46, PETAL_DANCE
	dbw 50, CHARM
	dbw 54, SOLARBEAM
	dbw 58, SUNNY_DAY
	dbw 62, SKULL_BASH
	dbw 66, GROWTH
	dbw 74, SYNTHESIS
	db 0 ; no more level-up moves

VenusaurEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, STRENGTH
	dbw 1, SCRATCH
	dbw 3, GROWL
	dbw 6, LEECH_SEED
	dbw 9, VINE_WHIP
	dbw 12, POISONPOWDER
	dbw 15, RAZOR_WIND
	dbw 19, LIGHT_SCREEN
	dbw 23, RAZOR_LEAF
	dbw 27, SWEET_SCENT
	dbw 30, SLUDGE
	dbw 35, SLEEP_POWDER
	dbw 40, SLUDGE_BOMB
	dbw 45, SAFEGUARD
	dbw 50, PETAL_DANCE
	dbw 55, CHARM
	dbw 60, SOLARBEAM
	dbw 65, SUNNY_DAY
	dbw 70, SKULL_BASH
	dbw 75, GROWTH
	dbw 85, SYNTHESIS
	db 0 ; no more level-up moves


CharmanderEvosAttacks:
	dbbw EVOLVE_LEVEL, 16, CHARMELEON
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, GROWL
	dbw 6, EMBER
	dbw 9, SMOKESCREEN
	dbw 12, BITE
	dbw 15, RAGE
	dbw 18, FAINT_ATTACK
	dbw 21, SCARY_FACE
	dbw 24, FIRE_SPIN
	dbw 27, BELLY_DRUM
	dbw 30, FLAMETHROWER
	dbw 33, SLASH
	dbw 36, ROCK_SLIDE
	dbw 39, DRAGON_RAGE
	dbw 42, DRAGON_CLAW
	dbw 45, ANCIENTPOWER
	dbw 48, AIR_SLASH
	dbw 51, OUTRAGE
	dbw 54, FIRE_BLAST
	db 0 ; no more level-up moves

CharmeleonEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, CHARIZARD
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, GROWL
	dbw 6, EMBER
	dbw 9, SMOKESCREEN
	dbw 12, BITE
	dbw 15, RAGE
	dbw 19, FAINT_ATTACK
	dbw 23, SCARY_FACE
	dbw 27, FIRE_SPIN
	dbw 31, BELLY_DRUM
	dbw 35, FLAMETHROWER
	dbw 39, SLASH
	dbw 43, ROCK_SLIDE
	dbw 47, DRAGON_RAGE
	dbw 51, DRAGON_CLAW
	dbw 55, ANCIENTPOWER
	dbw 59, AIR_SLASH
	dbw 63, OUTRAGE
	dbw 67, FIRE_BLAST
	db 0 ; no more level-up moves

CharizardEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, FLY
	dbw 1, SCRATCH
	dbw 3, GROWL
	dbw 6, EMBER
	dbw 9, SMOKESCREEN
	dbw 12, BITE
	dbw 15, RAGE
	dbw 19, FAINT_ATTACK
	dbw 23, SCARY_FACE
	dbw 27, FIRE_SPIN
	dbw 31, BELLY_DRUM
	dbw 35, FLAMETHROWER
	dbw 40, SLASH
	dbw 45, ROCK_SLIDE
	dbw 50, DRAGON_RAGE
	dbw 55, DRAGON_CLAW
	dbw 60, ANCIENTPOWER
	dbw 65, AIR_SLASH
	dbw 70, OUTRAGE
	dbw 75, FIRE_BLAST
	db 0 ; no more level-up moves


SquirtleEvosAttacks:
	dbbw EVOLVE_LEVEL, 16, WARTORTLE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, LEER
	dbw 6, BUBBLE
	dbw 9, HARDEN
	dbw 12, WATER_GUN
	dbw 15, BITE
	dbw 18, HAZE
	dbw 21, CONFUSION
	dbw 24, MIST
	dbw 27, RAPID_SPIN
	dbw 30, PROTECT
	dbw 33, FLAIL
	dbw 36, RAIN_DANCE
	dbw 39, IRON_HEAD
	dbw 42, FORESIGHT
	dbw 45, SKULL_BASH
	dbw 48, MIRROR_COAT
	dbw 51, HYDRO_PUMP
	dbw 54, FLASH_CANNON
	db 0 ; no more level-up moves

WartortleEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, BLASTOISE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, LEER
	dbw 6, BUBBLE
	dbw 9, HARDEN
	dbw 12, WATER_GUN
	dbw 15, BITE
	dbw 19, HAZE
	dbw 23, CONFUSION
	dbw 27, MIST
	dbw 31, RAPID_SPIN
	dbw 35, PROTECT
	dbw 39, FLAIL
	dbw 43, RAIN_DANCE
	dbw 47, IRON_HEAD
	dbw 51, FORESIGHT
	dbw 55, SKULL_BASH
	dbw 59, MIRROR_COAT
	dbw 63, HYDRO_PUMP
	dbw 67, FLASH_CANNON
	db 0 ; no more level-up moves

BlastoiseEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SURF
	dbw 1, SCRATCH
	dbw 3, LEER
	dbw 6, BUBBLE
	dbw 9, HARDEN
	dbw 12, WATER_GUN
	dbw 15, BITE
	dbw 19, HAZE
	dbw 23, CONFUSION
	dbw 27, MIST
	dbw 31, RAPID_SPIN
	dbw 35, PROTECT
	dbw 40, FLAIL
	dbw 45, RAIN_DANCE
	dbw 50, IRON_HEAD
	dbw 55, FORESIGHT
	dbw 60, SKULL_BASH
	dbw 65, MIRROR_COAT
	dbw 70, HYDRO_PUMP
	dbw 75, FLASH_CANNON
	db 0 ; no more level-up moves


CaterpieEvosAttacks:
	dbbw EVOLVE_LEVEL, 7, METAPOD
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, STRING_SHOT
	dbw 8, LEECH_LIFE
	db 0 ; no more level-up moves

MetapodEvosAttacks:
	dbbw EVOLVE_LEVEL, 10, BUTTERFREE
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, HARDEN
	dbw 1, SCRATCH
	dbw 1, STRING_SHOT
	dbw 1, HARDEN
	dbw 15, HEADBUTT
	db 0 ; no more level-up moves

ButterfreeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, CONFUSION
	dbw 1, SCRATCH
	dbw 1, STRING_SHOT
	dbw 1, HARDEN
	dbw 1, CONFUSION
	dbw 13, POISONPOWDER
	dbw 14, STUN_SPORE
	dbw 15, SLEEP_POWDER
	dbw 18, GUST
	dbw 23, ROAR
	dbw 28, SUPERSONIC
	dbw 40, PSYBEAM
	dbw 46, BUG_BUZZ
	dbw 52, SPORE
	db 0 ; no more level-up moves


WeedleEvosAttacks:
	dbbw EVOLVE_LEVEL, 7, KAKUNA
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 1, STRING_SHOT
	dbw 8, LEECH_LIFE
	db 0 ; no more level-up moves

KakunaEvosAttacks:
	dbbw EVOLVE_LEVEL, 10, BEEDRILL
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, HARDEN
	dbw 1, POISON_STING
	dbw 1, STRING_SHOT
	dbw 1, HARDEN
	dbw 15, HEADBUTT
	db 0 ; no more level-up moves

BeedrillEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, FURY_STRIKES
	dbw 1, POISON_STING
	dbw 1, STRING_SHOT
	dbw 1, HARDEN
	dbw 15, FOCUS_ENERGY
	dbw 20, TWINEEDLE
	dbw 25, RAGE
	dbw 30, PURSUIT
	dbw 35, PIN_MISSILE
	dbw 40, POISON_JAB
	dbw 45, AGILITY
	dbw 50, X_SCISSOR
	dbw 55, BUG_BUZZ
	dbw 60, SWORDS_DANCE
	db 0 ; no more level-up moves


PidgeyEvosAttacks:
	dbbw EVOLVE_LEVEL, 18, PIDGEOTTO
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, MUD_SLAP
	dbw 9, GUST
	dbw 12, PURSUIT
	dbw 15, QUICK_ATTACK
	dbw 19, RAZOR_WIND
	dbw 21, ROAR
	dbw 25, FAINT_ATTACK
	dbw 29, WING_ATTACK
	dbw 33, AGILITY
	dbw 41, AIR_SLASH
	dbw 47, MIRROR_MOVE
	dbw 51, HURRICANE
	db 0 ; no more level-up moves

PidgeottoEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, PIDGEOT
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, MUD_SLAP
	dbw 9, GUST
	dbw 12, PURSUIT
	dbw 15, QUICK_ATTACK
	dbw 21, RAZOR_WIND
	dbw 23, ROAR
	dbw 28, FAINT_ATTACK
	dbw 33, WING_ATTACK
	dbw 38, AGILITY
	dbw 49, AIR_SLASH
	dbw 55, MIRROR_MOVE
	dbw 60, HURRICANE
	db 0 ; no more level-up moves

PidgeotEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, MUD_SLAP
	dbw 9, GUST
	dbw 12, PURSUIT
	dbw 15, QUICK_ATTACK
	dbw 21, RAZOR_WIND
	dbw 23, ROAR
	dbw 28, FAINT_ATTACK
	dbw 33, WING_ATTACK
	dbw 41, AGILITY
	dbw 52, AIR_SLASH
	dbw 59, MIRROR_MOVE
	dbw 66, EXTREMESPEED
	dbw 73, HURRICANE
	db 0 ; no more level-up moves


RattataEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, RATICATE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 4, FURY_STRIKES
	dbw 7, QUICK_ATTACK
	dbw 10, SCREECH
	dbw 13, HYPER_FANG
	dbw 18, BITE
	dbw 20, FOCUS_ENERGY
	dbw 24, FLAME_WHEEL
	dbw 27, PURSUIT
	dbw 31, COUNTER
	dbw 34, SUPER_FANG
	dbw 40, REVERSAL
	dbw 46, THIEF
	db 0 ; no more level-up moves

RaticateEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SCARY_FACE
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 4, FURY_STRIKES
	dbw 7, QUICK_ATTACK
	dbw 10, SCREECH
	dbw 13, HYPER_FANG
	dbw 18, BITE
	dbw 19, SCARY_FACE
	dbw 26, FLAME_WHEEL
	dbw 30, PURSUIT
	dbw 35, COUNTER
	dbw 40, SUPER_FANG
	dbw 45, REVERSAL
	dbw 50, THIEF
	db 0 ; no more level-up moves


SpearowEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, FEAROW
	db 0 ; no more evolutions
	dbw 1, PECK
	dbw 1, GROWL
	dbw 7, LEER
	dbw 10, FALSE_SWIPE
	dbw 13, FURY_STRIKES
	dbw 18, SCARY_FACE
	dbw 22, QUICK_ATTACK
	dbw 25, PURSUIT
	dbw 28, TRI_ATTACK
	dbw 31, MIRROR_MOVE
	dbw 34, FAINT_ATTACK
	dbw 37, DRILL_PECK
	dbw 47, SWIFT
	dbw 53, AGILITY
	db 0 ; no more level-up moves

FearowEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, PECK
	dbw 1, GROWL
	dbw 7, LEER
	dbw 10, FALSE_SWIPE
	dbw 13, FURY_STRIKES
	dbw 18, SCARY_FACE
	dbw 23, QUICK_ATTACK
	dbw 26, PURSUIT
	dbw 29, TRI_ATTACK
	dbw 32, MIRROR_MOVE
	dbw 36, FAINT_ATTACK
	dbw 40, DRILL_PECK
	dbw 51, SWIFT
	dbw 58, AGILITY
	db 0 ; no more level-up moves


EkansEvosAttacks:
	dbbw EVOLVE_LEVEL, 22, ARBOK
	db 0 ; no more evolutions
	dbw 1, WRAP
	dbw 1, LEER
	dbw 9, POISON_STING
	dbw 12, PURSUIT
	dbw 15, BITE
	dbw 18, SLAM
	dbw 23, GLARE
	dbw 26, CRUNCH
	dbw 29, SCREECH
	dbw 33, SPITE
	dbw 37, ACID
	dbw 40, FAINT_ATTACK
	dbw 48, POISON_JAB
	dbw 56, HAZE
	db 0 ; no more level-up moves

ArbokEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SLUDGE
	dbw 1, WRAP
	dbw 1, LEER
	dbw 9, POISON_STING
	dbw 12, PURSUIT
	dbw 15, BITE
	dbw 18, SLAM
	dbw 21, SLUDGE
	dbw 25, GLARE
	dbw 28, CRUNCH
	dbw 33, SCREECH
	dbw 38, SPITE
	dbw 43, ACID
	dbw 47, FAINT_ATTACK
	dbw 51, POISON_JAB
	dbw 57, HAZE
	db 0 ; no more level-up moves


PichuEvosAttacks:
	dbbw EVOLVE_HAPPINESS, TR_ANYTIME, PIKACHU
	db 0 ; no more evolutions
	dbw 1, CHARM
	dbw 1, THUNDERSHOCK
	dbw 4, LEER
	dbw 6, QUICK_ATTACK
	dbw 9, THUNDER_WAVE
	dbw 14, THUNDERPUNCH
	dbw 16, SWEET_KISS
	db 0 ; no more level-up moves

PikachuEvosAttacks:
	; Only the Orange Islands form is gated. The plain Raichu entry below is
	; deliberately ungated so it is the default everywhere else -- gating it to
	; KANTO_REGION would leave Johto with no Thunderstone evolution at all.
	db   EVOLVE_REGION, ORANGE_REGION
	dbww EVOLVE_ITEM, THUNDERSTONE, RAICHU_ORANGE
	dbww EVOLVE_ITEM, THUNDERSTONE, RAICHU
	db 0 ; no more evolutions
	dbw 1, THUNDERSHOCK
	dbw 1, CHARM
	dbw 6, LEER
	dbw 8, THUNDER_WAVE
	dbw 11, QUICK_ATTACK
	dbw 13, FURY_STRIKES
	dbw 15, DOUBLE_TEAM
	dbw 17, ENCORE
	dbw 20, SLAM
	dbw 23, REVERSAL
	dbw 26, THUNDERBOLT
	dbw 34, IRON_TAIL
	dbw 38, AGILITY
	dbw 42, SPARK
	dbw 46, THUNDER
	dbw 50, PRESENT
	dbw 56, LIGHT_SCREEN
	db 0 ; no more level-up moves

RaichuEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, THUNDERBOLT
	dbw 1, THUNDER_WAVE
	dbw 1, DOUBLE_TEAM
	dbw 1, IRON_TAIL
	dbw 1, THUNDERBOLT
	db 0 ; no more level-up moves

RaichuOrangeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, PSYCHIC_M
	dbw 1, THUNDER_WAVE
	dbw 1, DOUBLE_TEAM
	dbw 1, IRON_TAIL
	dbw 1, THUNDERBOLT
	dbw 1, CONFUSION
	db 0 ; no more level-up moves


SandshrewEvosAttacks:
	dbbw EVOLVE_LEVEL, 22, SANDSLASH
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 9, RAPID_SPIN
	dbw 11, MUD_SLAP
	dbw 14, FLAIL
	dbw 17, POISON_STING
	dbw 20, SAFEGUARD
	dbw 23, SLASH
	dbw 27, METAL_CLAW
	dbw 30, SWIFT
	dbw 33, SWORDS_DANCE
	dbw 38, FURY_STRIKES
	dbw 43, ROCK_SLIDE
	dbw 49, COUNTER
	dbw 55, SANDSTORM
	db 0 ; no more level-up moves

SandslashEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, DIG
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 9, RAPID_SPIN
	dbw 11, MUD_SLAP
	dbw 14, FLAIL
	dbw 17, POISON_STING
	dbw 21, DIG
	dbw 23, SAFEGUARD
	dbw 24, SLASH
	dbw 28, METAL_CLAW
	dbw 33, SWIFT
	dbw 38, SWORDS_DANCE
	dbw 44, FURY_STRIKES
	dbw 50, ROCK_SLIDE
	dbw 56, COUNTER
	dbw 61, SANDSTORM
	dbw 67, IRON_HEAD
	db 0 ; no more level-up moves

SandshrewOrangeEvosAttacks:
	dbbw EVOLVE_LEVEL, 22, SANDSLASH_ORANGE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 9, RAPID_SPIN
	dbw 11, POWDER_SNOW
	dbw 14, FLAIL
	dbw 17, ICE_SHARD
	dbw 20, SAFEGUARD
	dbw 23, SLASH
	dbw 27, METAL_CLAW
	dbw 30, SWIFT
	dbw 33, SWORDS_DANCE
	dbw 38, FURY_STRIKES
	dbw 43, ICICLE_CRASH
	dbw 49, COUNTER
	dbw 55, HAIL
	db 0 ; no more level-up moves

SandslashOrangeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, ICICLE_CRASH
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 9, RAPID_SPIN
	dbw 11, POWDER_SNOW
	dbw 14, FLAIL
	dbw 17, ICE_SHARD
	dbw 21, ICY_WIND
	dbw 23, SAFEGUARD
	dbw 24, SLASH
	dbw 28, METAL_CLAW
	dbw 33, SWIFT
	dbw 38, SWORDS_DANCE
	dbw 44, FURY_STRIKES
	dbw 50, IRON_HEAD
	dbw 56, COUNTER
	dbw 61, HAIL
	db 0 ; no more level-up moves


NidoranFEvosAttacks:
	dbbw EVOLVE_LEVEL, 16, NIDORINA
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 4, SUPERSONIC
	dbw 8, SCRATCH
	dbw 10, DISABLE
	dbw 12, DOUBLE_KICK
	dbw 15, CHARM
	dbw 17, POISON_STING
	dbw 20, TAKE_DOWN
	dbw 23, LEER
	dbw 27, FOCUS_ENERGY
	dbw 30, BITE
	dbw 34, POISON_JAB
	dbw 38, FURY_STRIKES
	dbw 48, FAINT_ATTACK
	dbw 54, COUNTER
	db 0 ; no more level-up moves

NidorinaEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, NIDOQUEEN
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 4, SUPERSONIC
	dbw 8, SCRATCH
	dbw 10, DISABLE
	dbw 12, DOUBLE_KICK
	dbw 15, CHARM
	dbw 19, POISON_STING
	dbw 23, TAKE_DOWN
	dbw 27, LEER
	dbw 31, FOCUS_ENERGY
	dbw 36, BITE
	dbw 41, POISON_JAB
	dbw 46, FURY_STRIKES
	dbw 57, FAINT_ATTACK
	dbw 63, COUNTER
	db 0 ; no more level-up moves

NidoqueenEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 1, DOUBLE_KICK
	dbw 23, BODY_SLAM
	dbw 33, POISON_JAB
	dbw 43, EARTHQUAKE
	dbw 63, SLUDGE_BOMB
	dbw 73, CRUNCH
	db 0 ; no more level-up moves


NidoranMEvosAttacks:
	dbbw EVOLVE_LEVEL, 16, NIDORINO
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, SCRATCH
	dbw 4, SUPERSONIC
	dbw 8, HORN_ATTACK
	dbw 10, DISABLE
	dbw 12, DOUBLE_KICK
	dbw 15, AMNESIA
	dbw 17, POISON_STING
	dbw 20, CONFUSION
	dbw 23, FOCUS_ENERGY
	dbw 27, TAKE_DOWN
	dbw 30, FURY_STRIKES
	dbw 34, POISON_JAB
	dbw 38, FAINT_ATTACK
	dbw 43, MEGAHORN
	dbw 48, BODY_SLAM
	dbw 55, COUNTER
	db 0 ; no more level-up moves

NidorinoEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, NIDOKING
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, SCRATCH
	dbw 4, SUPERSONIC
	dbw 8, HORN_ATTACK
	dbw 10, DISABLE
	dbw 12, DOUBLE_KICK
	dbw 15, AMNESIA
	dbw 19, POISON_STING
	dbw 23, CONFUSION
	dbw 27, FOCUS_ENERGY
	dbw 31, TAKE_DOWN
	dbw 36, FURY_STRIKES
	dbw 41, POISON_JAB
	dbw 46, FAINT_ATTACK
	dbw 51, MEGAHORN
	dbw 57, BODY_SLAM
	dbw 63, COUNTER
	db 0 ; no more level-up moves

NidokingEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, HORN_ATTACK
	dbw 1, POISON_STING
	dbw 1, DOUBLE_KICK
	dbw 23, THRASH
	dbw 33, POISON_JAB
	dbw 43, EARTHQUAKE
	dbw 53, MEGAHORN
	dbw 63, SLUDGE_BOMB
	dbw 73, SKULL_BASH
	db 0 ; no more level-up moves


CleffaEvosAttacks:
	dbbw EVOLVE_HAPPINESS, TR_ANYTIME, CLEFAIRY
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, CHARM
	dbw 4, DISARM_VOICE
	dbw 6, ENCORE
	dbw 9, COMET_PUNCH
	dbw 13, SING
	dbw 16, MEGA_PUNCH
	dbw 18, SWEET_KISS
	db 0 ; no more level-up moves

ClefairyEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, CLEFABLE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 4, ENCORE
	dbw 8, SING
	dbw 11, METRONOME
	dbw 13, FURY_STRIKES
	dbw 16, BELLY_DRUM
	dbw 19, MINIMIZE
	dbw 23, PRESENT
	dbw 26, DEFENSE_CURL
	dbw 30, DISARM_VOICE
	dbw 34, AMNESIA
	dbw 37, METRONOME
	dbw 39, MIMIC
	dbw 43, MOONBLAST
	dbw 48, MOONLIGHT
	dbw 59, LIGHT_SCREEN
	db 0 ; no more level-up moves

ClefableEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SING
	dbw 1, MOONBLAST
	dbw 1, METRONOME
	dbw 1, MOONLIGHT
	db 0 ; no more level-up moves


VulpixEvosAttacks:
	dbww EVOLVE_ITEM, FIRE_STONE, NINETALES
	db 0 ; no more evolutions
	dbw 1, EMBER
	dbw 1, LEER
	dbw 7, QUICK_ATTACK
	dbw 10, DISABLE
	dbw 13, ROAR
	dbw 16, FAINT_ATTACK
	dbw 19, CONFUSE_RAY
	dbw 19, WILL_O_WISP
	dbw 22, FLAIL
	dbw 25, SAFEGUARD
	dbw 28, HYPNOSIS
	dbw 31, FLAMETHROWER
	dbw 34, SPITE
	dbw 37, FIRE_SPIN
	dbw 42, SHADOW_BALL
	dbw 50, DARK_PULSE
	db 0 ; no more level-up moves

NinetalesEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, EMBER
	dbw 1, QUICK_ATTACK
	dbw 33, SAFEGUARD
	dbw 38, CONFUSE_RAY
	dbw 43, FIRE_SPIN
	dbw 53, FLAMETHROWER
	db 0 ; no more level-up moves

VulpixOrangeEvosAttacks:
	dbww EVOLVE_ITEM, WATER_STONE, NINETALES_ORANGE
	db 0 ; no more evolutions
	dbw 1, POWDER_SNOW
	dbw 1, LEER
	dbw 7, QUICK_ATTACK
	dbw 10, DISABLE
	dbw 13, ROAR
	dbw 16, FAINT_ATTACK
	dbw 19, CONFUSE_RAY
	dbw 22, ICE_SHARD
	dbw 25, SAFEGUARD
	dbw 28, HYPNOSIS
	dbw 31, ICE_BEAM
	dbw 34, SPITE
	dbw 37, MIST
	dbw 42, HAIL
	dbw 50, BLIZZARD
	db 0 ; no more level-up moves

NinetalesOrangeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, DISARM_VOICE
	dbw 1, POWDER_SNOW
	dbw 1, QUICK_ATTACK
	dbw 33, SAFEGUARD
	dbw 38, CONFUSE_RAY
	dbw 43, MIST
	dbw 48, ICE_BEAM
	dbw 53, MOONBLAST
	db 0 ; no more level-up moves


IgglybuffEvosAttacks:
	dbbw EVOLVE_HAPPINESS, TR_ANYTIME, JIGGLYPUFF
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, CHARM
	dbw 4, DISARM_VOICE
	dbw 6, SING
	dbw 9, COMET_PUNCH
	dbw 13, DEFENSE_CURL
	dbw 16, MEGA_PUNCH
	dbw 18, SWEET_KISS
	db 0 ; no more level-up moves

JigglypuffEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, WIGGLYTUFF
	db 0 ; no more evolutions
	dbw 1, SING
	dbw 4, DEFENSE_CURL
	dbw 9, SCRATCH
	dbw 12, FAINT_ATTACK
	dbw 14, DISABLE
	dbw 19, ROLLOUT
	dbw 22, PERISH_SONG
	dbw 24, FURY_STRIKES
	dbw 29, REST
	dbw 32, PRESENT
	dbw 36, BODY_SLAM
	dbw 40, MEGA_PUNCH
	dbw 51, MOONBLAST
	db 0 ; no more level-up moves

WigglytuffEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SING
	dbw 1, DISABLE
	dbw 1, BODY_SLAM
	dbw 1, MEGA_PUNCH
	db 0 ; no more level-up moves


ZubatEvosAttacks:
	dbbw EVOLVE_LEVEL, 22, GOLBAT
	db 0 ; no more evolutions
	dbw 1, LEECH_LIFE
	dbw 5, SUPERSONIC
	dbw 9, GUST
	dbw 13, BITE
	dbw 17, SLUDGE
	dbw 21, CONFUSE_RAY
	dbw 25, WING_ATTACK
	dbw 29, FAINT_ATTACK
	dbw 33, MEAN_LOOK
	dbw 37, AIR_SLASH
	dbw 41, SLUDGE_BOMB
	dbw 45, SCREECH
	dbw 49, HAZE
	dbw 53, POISON_JAB
	dbw 58, CRUNCH
	db 0 ; no more level-up moves

GolbatEvosAttacks:
	dbbw EVOLVE_HAPPINESS, TR_ANYTIME, CROBAT
	db 0 ; no more evolutions
	dbw 1, LEECH_LIFE
	dbw 5, SUPERSONIC
	dbw 9, GUST
	dbw 13, BITE
	dbw 17, SLUDGE
	dbw 21, CONFUSE_RAY
	dbw 27, WING_ATTACK
	dbw 33, FAINT_ATTACK
	dbw 39, MEAN_LOOK
	dbw 45, AIR_SLASH
	dbw 51, SLUDGE_BOMB
	dbw 57, SCREECH
	dbw 63, HAZE
	dbw 69, POISON_JAB
	dbw 75, CRUNCH
	db 0 ; no more level-up moves

CrobatEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, TOXIC
	dbw 1, LEECH_LIFE
	dbw 5, SUPERSONIC
	dbw 9, GUST
	dbw 13, BITE
	dbw 17, SLUDGE
	dbw 21, CONFUSE_RAY
	dbw 27, WING_ATTACK
	dbw 33, FAINT_ATTACK
	dbw 39, MEAN_LOOK
	dbw 45, AIR_SLASH
	dbw 51, SLUDGE_BOMB
	dbw 57, SCREECH
	dbw 63, POISON_JAB
	dbw 69, HAZE
	dbw 75, CRUNCH
	db 0 ; no more level-up moves


OddishEvosAttacks:
	dbbw EVOLVE_LEVEL, 21, GLOOM
	db 0 ; no more evolutions
	dbw 1, ABSORB
	dbw 5, SWEET_SCENT
	dbw 9, ACID
	dbw 13, POISONPOWDER
	dbw 15, STUN_SPORE
	dbw 17, SLEEP_POWDER
	dbw 21, MEGA_DRAIN
	dbw 25, SYNTHESIS
	dbw 25, MOONLIGHT
	dbw 29, RAZOR_LEAF
	dbw 33, SWORDS_DANCE
	dbw 37, FLAIL
	dbw 41, SEED_BOMB
	dbw 45, GIGA_DRAIN
	dbw 49, PETAL_DANCE
	db 0 ; no more level-up moves

GloomEvosAttacks:
	dbww EVOLVE_ITEM, LEAF_STONE, VILEPLUME
	dbww EVOLVE_ITEM, SUN_STONE, BELLOSSOM
	db 0 ; no more evolutions
	dbw 1, ABSORB
	dbw 5, SWEET_SCENT
	dbw 9, ACID
	dbw 13, POISONPOWDER
	dbw 15, STUN_SPORE
	dbw 17, SLEEP_POWDER
	dbw 23, MEGA_DRAIN
	dbw 29, SYNTHESIS
	dbw 29, MOONLIGHT
	dbw 35, RAZOR_LEAF
	dbw 41, SWORDS_DANCE
	dbw 47, FLAIL
	dbw 53, SEED_BOMB
	dbw 57, GIGA_DRAIN
	dbw 62, PETAL_DANCE
	db 0 ; no more level-up moves

VileplumeEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, MEGA_DRAIN
	dbw 1, SWEET_SCENT
	dbw 1, STUN_SPORE
	dbw 1, PETAL_DANCE
	dbw 29, LEECH_SEED
	dbw 35, SEED_BOMB
	dbw 41, FAINT_ATTACK
	dbw 53, PETAL_DANCE
	dbw 65, SOLARBEAM
	dbw 79, DARK_PULSE
	db 0 ; no more level-up moves

BellossomEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, MEGA_DRAIN
	dbw 1, SWEET_SCENT
	dbw 1, STUN_SPORE
	dbw 1, PETAL_DANCE
	dbw 29, LEECH_SEED
	dbw 35, SEED_BOMB
	dbw 41, MOONBLAST
	dbw 53, PETAL_DANCE
	dbw 65, SOLARBEAM
	db 0 ; no more level-up moves


ParasEvosAttacks:
	dbbw EVOLVE_LEVEL, 24, PARASECT
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 7, STUN_SPORE
	dbw 10, LIGHT_SCREEN
	dbw 13, POISONPOWDER
	dbw 16, PURSUIT
	dbw 19, LEECH_LIFE
	dbw 22, FALSE_SWIPE
	dbw 25, SPORE
	dbw 28, PSYBEAM
	dbw 30, SEED_BOMB
	dbw 31, SLASH
	dbw 34, X_SCISSOR
	dbw 37, GROWTH
	dbw 40, SCREECH
	dbw 43, GIGA_DRAIN
	dbw 46, COUNTER
	dbw 59, FLAIL
	dbw 65, LEECH_SEED
	db 0 ; no more level-up moves

ParasectEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 7, STUN_SPORE
	dbw 10, LIGHT_SCREEN
	dbw 13, POISONPOWDER
	dbw 16, PURSUIT
	dbw 19, LEECH_LIFE
	dbw 22, FALSE_SWIPE
	dbw 28, SPORE
	dbw 32, PSYBEAM
	dbw 34, SEED_BOMB
	dbw 37, SLASH
	dbw 41, X_SCISSOR
	dbw 46, GROWTH
	dbw 50, SCREECH
	dbw 55, GIGA_DRAIN
	dbw 60, COUNTER
	dbw 68, FLAIL
	dbw 72, LEECH_SEED
	db 0 ; no more level-up moves


VenonatEvosAttacks:
	dbbw EVOLVE_LEVEL, 31, VENOMOTH
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, DISABLE
	dbw 1, FORESIGHT
	dbw 9, SUPERSONIC
	dbw 13, BATON_PASS
	dbw 17, CONFUSION
	dbw 20, POISONPOWDER
	dbw 22, SCREECH
	dbw 25, LEECH_LIFE
	dbw 28, STUN_SPORE
	dbw 30, GIGA_DRAIN
	dbw 33, PSYBEAM
	dbw 36, SLEEP_POWDER
	dbw 41, PSYCHIC_M
	dbw 50, POISON_JAB
	dbw 57, BUG_BUZZ
	dbw 66, SLUDGE_BOMB
	db 0 ; no more level-up moves

VenomothEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, PIN_MISSILE
	dbw 1, SCRATCH
	dbw 1, DISABLE
	dbw 1, FORESIGHT
	dbw 9, SUPERSONIC
	dbw 13, BATON_PASS
	dbw 17, CONFUSION
	dbw 20, POISONPOWDER
	dbw 22, SCREECH
	dbw 25, LEECH_LIFE
	dbw 28, STUN_SPORE
	dbw 30, GIGA_DRAIN
	dbw 30, PIN_MISSILE
	dbw 36, PSYBEAM
	dbw 42, SLEEP_POWDER
	dbw 52, PSYCHIC_M
	dbw 57, POISON_JAB
	dbw 63, BUG_BUZZ
	dbw 69, SLUDGE_BOMB
	db 0 ; no more level-up moves


DiglettEvosAttacks:
	dbbw EVOLVE_LEVEL, 26, DUGTRIO
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, GROWL
	dbw 9, MAGNITUDE
	dbw 17, DIG
	dbw 21, PURSUIT
	dbw 25, MUD_SLAP
	dbw 29, ANCIENTPOWER
	dbw 33, SLASH
	dbw 37, FAINT_ATTACK
	dbw 41, EARTHQUAKE
	db 0 ; no more level-up moves

DugtrioEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SCREECH
	dbw 1, SCRATCH
	dbw 5, GROWL
	dbw 9, MAGNITUDE
	dbw 17, DIG
	dbw 21, PURSUIT
	dbw 25, MUD_SLAP
	dbw 25, SCREECH
	dbw 31, ANCIENTPOWER
	dbw 37, SLASH
	dbw 43, FAINT_ATTACK
	dbw 49, EARTHQUAKE
	dbw 55, TRI_ATTACK
	db 0 ; no more level-up moves


MeowthEvosAttacks:
	dbbw EVOLVE_LEVEL, 28, PERSIAN
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 11, BITE
	dbw 15, HYPNOSIS
	dbw 20, PAY_DAY
	dbw 24, CHARM
	dbw 28, FAINT_ATTACK
	dbw 32, SPITE
	dbw 35, FURY_STRIKES
	dbw 38, AMNESIA
	dbw 41, SLASH
	dbw 46, SCREECH
	dbw 51, CRUNCH
	dbw 57, METAL_CLAW
	db 0 ; no more level-up moves

PersianEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SWIFT
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 11, BITE
	dbw 15, HYPNOSIS
	dbw 20, PAY_DAY
	dbw 24, CHARM
	dbw 27, SWIFT
	dbw 29, FAINT_ATTACK
	dbw 34, SPITE
	dbw 38, FURY_STRIKES
	dbw 42, AMNESIA
	dbw 46, SLASH
	dbw 53, SCREECH
	dbw 59, CRUNCH
	dbw 66, METAL_CLAW
	db 0 ; no more level-up moves


PsyduckEvosAttacks:
	dbbw EVOLVE_LEVEL, 33, GOLDUCK
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, LEER
	dbw 7, HYPNOSIS
	dbw 10, DISABLE
	dbw 13, FORESIGHT
	dbw 16, CONFUSION
	dbw 20, LIGHT_SCREEN
	dbw 23, SCREECH
	dbw 27, PSYBEAM
	dbw 31, PSYCH_UP
	dbw 36, ICE_BEAM
	dbw 40, FURY_STRIKES
	dbw 48, CROSS_CHOP
	dbw 52, HYDRO_PUMP
	dbw 60, PSYCHIC_M
	dbw 65, DARK_PULSE
	db 0 ; no more level-up moves

GolduckEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, LEER
	dbw 7, HYPNOSIS
	dbw 10, DISABLE
	dbw 13, FORESIGHT
	dbw 16, CONFUSION
	dbw 20, LIGHT_SCREEN
	dbw 23, SCREECH
	dbw 27, PSYBEAM
	dbw 31, PSYCH_UP
	dbw 38, ICE_BEAM
	dbw 44, FURY_STRIKES
	dbw 56, CROSS_CHOP
	dbw 62, HYDRO_PUMP
	dbw 72, PSYCHIC_M
	dbw 77, DARK_PULSE
	db 0 ; no more level-up moves


MankeyEvosAttacks:
	dbbw EVOLVE_LEVEL, 28, PRIMEAPE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 13, COUNTER
	dbw 15, KARATE_CHOP
	dbw 18, FAINT_ATTACK
	dbw 21, FURY_STRIKES
	dbw 24, REVERSAL
	dbw 27, FOCUS_ENERGY
	dbw 27, RAGE
	dbw 30, FORESIGHT
	dbw 33, SEISMIC_TOSS
	dbw 36, MEDITATE
	dbw 39, CROSS_CHOP
	dbw 42, ROCK_SLIDE
	dbw 45, SCREECH
	dbw 49, MACH_PUNCH
	dbw 56, THRASH
	db 0 ; no more level-up moves

PrimeapeEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, ANNIHILAPE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 13, COUNTER
	dbw 15, KARATE_CHOP
	dbw 18, FAINT_ATTACK
	dbw 21, FURY_STRIKES
	dbw 24, REVERSAL
	dbw 27, FOCUS_ENERGY
	dbw 27, RAGE
	dbw 32, FORESIGHT
	dbw 36, SEISMIC_TOSS
	dbw 40, MEDITATE
	dbw 45, CROSS_CHOP
	dbw 49, ROCK_SLIDE
	dbw 54, SCREECH
	dbw 59, MACH_PUNCH
	dbw 70, THRASH
	db 0 ; no more level-up moves

AnnihilapeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SHADOW_CLAW
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 9, KARATE_CHOP
	dbw 17, MACH_PUNCH
	dbw 25, SEISMIC_TOSS
	dbw 33, SHADOW_CLAW
	dbw 41, RAGE
	dbw 49, CROSS_CHOP
	dbw 57, SUBMISSION
	dbw 65, NIGHT_SHADE
	db 0 ; no more level-up moves


GrowlitheEvosAttacks:
	dbww EVOLVE_ITEM, FIRE_STONE, ARCANINE
	db 0 ; no more evolutions
	dbw 1, BITE
	dbw 1, ROAR
	dbw 9, EMBER
	dbw 14, SAFEGUARD
	dbw 18, LEER
	dbw 22, FIRE_SPIN
	dbw 26, TAKE_DOWN
	dbw 28, WILL_O_WISP
	dbw 31, BODY_SLAM
	dbw 34, FLAME_WHEEL
	dbw 38, CRUNCH
	dbw 42, AGILITY
	dbw 46, THRASH
	dbw 50, FLAMETHROWER
	db 0 ; no more level-up moves

ArcanineEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, ROAR
	dbw 1, LEER
	dbw 10, EMBER
	dbw 20, TAKE_DOWN
	dbw 30, CRUNCH
	dbw 40, FLAME_WHEEL
	dbw 50, EXTREMESPEED
	dbw 55, FLARE_BLITZ
	dbw 60, OUTRAGE
	dbw 80, IRON_HEAD
	db 0 ; no more level-up moves

GrowlitheOrangeEvosAttacks:
	dbww EVOLVE_ITEM, FIRE_STONE, ARCANINE_ORANGE
	db 0 ; no more evolutions
	dbw 1, BITE
	dbw 1, ROAR
	dbw 9, EMBER
	dbw 12, ROCK_THROW
	dbw 14, SAFEGUARD
	dbw 18, LEER
	dbw 22, FIRE_SPIN
	dbw 26, TAKE_DOWN
	dbw 28, WILL_O_WISP
	dbw 31, ROCK_SLIDE
	dbw 34, FLAME_WHEEL
	dbw 38, CRUNCH
	dbw 42, AGILITY
	dbw 46, THRASH
	dbw 50, FLAMETHROWER
	db 0 ; no more level-up moves

ArcanineOrangeEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, ROAR
	dbw 1, LEER
	dbw 10, EMBER
	dbw 15, ROCK_THROW
	dbw 20, TAKE_DOWN
	dbw 30, CRUNCH
	dbw 35, ROCK_SLIDE
	dbw 40, FLAME_WHEEL
	dbw 50, EXTREMESPEED
	dbw 55, FLARE_BLITZ
	dbw 60, OUTRAGE
	dbw 80, IRON_HEAD
	db 0 ; no more level-up moves


PoliwagEvosAttacks:
	dbbw EVOLVE_LEVEL, 25, POLIWHIRL
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 7, HYPNOSIS
	dbw 13, WATER_GUN
	dbw 16, MIST
	dbw 16, HAZE
	dbw 19, FURY_STRIKES
	dbw 22, BUBBLEBEAM
	dbw 25, RAIN_DANCE
	dbw 28, LOCK_ON
	dbw 35, BODY_SLAM
	dbw 46, BELLY_DRUM
	dbw 54, HYDRO_PUMP
	db 0 ; no more level-up moves

PoliwhirlEvosAttacks:
	dbww EVOLVE_ITEM, WATER_STONE, POLIWRATH
	dbww EVOLVE_ITEM, KINGS_ROCK, POLITOED
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 7, HYPNOSIS
	dbw 13, WATER_GUN
	dbw 16, MIST
	dbw 16, HAZE
	dbw 19, FURY_STRIKES
	dbw 22, BUBBLEBEAM
	dbw 27, RAIN_DANCE
	dbw 31, LOCK_ON
	dbw 39, BODY_SLAM
	dbw 51, BELLY_DRUM
	dbw 66, HYDRO_PUMP
	db 0 ; no more level-up moves

PoliwrathEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SUBMISSION
	dbw 1, WATER_GUN
	dbw 25, BUBBLEBEAM
	dbw 35, HYPNOSIS
	dbw 45, STRENGTH
	dbw 50, LOCK_ON
	dbw 65, HYDRO_PUMP
	dbw 70, DYNAMICPUNCH
	db 0 ; no more level-up moves

PolitoedEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, PERISH_SONG
	dbw 1, WATER_GUN
	dbw 5, HYPNOSIS
	dbw 15, FURY_STRIKES
	dbw 25, BUBBLEBEAM
	dbw 35, BODY_SLAM
	dbw 45, PERISH_SONG
	dbw 57, SWAGGER
	dbw 66, HYDRO_PUMP
	dbw 75, RAIN_DANCE
	db 0 ; no more level-up moves


AbraEvosAttacks:
	dbbw EVOLVE_LEVEL, 16, KADABRA
	db 0 ; no more evolutions
	dbw 1, TELEPORT
	dbw 9, ENCORE
	dbw 15, PSYWAVE
	dbw 18, LIGHT_SCREEN
	dbw 26, BARRIER
	db 0 ; no more level-up moves

KadabraEvosAttacks:
	dbww EVOLVE_ITEM, MIST_STONE, ALAKAZAM
	db 0 ; no more evolutions
	dbw 1, TELEPORT
	dbw 9, ENCORE
	dbw 15, PSYWAVE
	dbw 15, FLASH
	dbw 16, CONFUSION
	dbw 18, DISABLE
	dbw 21, PSYBEAM
	dbw 23, LIGHT_SCREEN
	dbw 26, RECOVER
	dbw 30, SHADOW_BALL
	dbw 34, BARRIER
	dbw 42, PSYCHIC_M
	dbw 47, REFLECT
	dbw 52, PSYCH_UP
	db 0 ; no more level-up moves

AlakazamEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, FLASH
	dbw 1, TELEPORT
	dbw 9, ENCORE
	dbw 15, PSYWAVE
	dbw 15, FLASH
	dbw 16, CONFUSION
	dbw 18, DISABLE
	dbw 21, PSYBEAM
	dbw 23, LIGHT_SCREEN
	dbw 26, RECOVER
	dbw 30, SHADOW_BALL
	dbw 34, BARRIER
	dbw 42, PSYCHIC_M
	dbw 47, REFLECT
	dbw 52, PSYCH_UP
	db 0 ; no more level-up moves


MachopEvosAttacks:
	dbbw EVOLVE_LEVEL, 28, MACHOKE
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 7, FOCUS_ENERGY
	dbw 13, KARATE_CHOP
	dbw 17, LIGHT_SCREEN
	dbw 19, SEISMIC_TOSS
	dbw 22, MEDITATE
	dbw 28, FORESIGHT
	dbw 31, ROLLING_KICK
	dbw 34, VITAL_THROW
	dbw 37, ENCORE
	dbw 40, CROSS_CHOP
	dbw 48, SCARY_FACE
	dbw 54, SUBMISSION
	db 0 ; no more level-up moves

MachokeEvosAttacks:
	dbww EVOLVE_ITEM, MIST_STONE, MACHAMP
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 8, FOCUS_ENERGY
	dbw 15, KARATE_CHOP
	dbw 17, LIGHT_SCREEN
	dbw 19, SEISMIC_TOSS
	dbw 22, MEDITATE
	dbw 30, FORESIGHT
	dbw 34, ROLLING_KICK
	dbw 38, VITAL_THROW
	dbw 43, ENCORE
	dbw 48, CROSS_CHOP
	dbw 59, SCARY_FACE
	dbw 65, SUBMISSION
	db 0 ; no more level-up moves

MachampEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, STRENGTH
	dbw 1, LEER
	dbw 8, FOCUS_ENERGY
	dbw 15, KARATE_CHOP
	dbw 17, LIGHT_SCREEN
	dbw 19, SEISMIC_TOSS
	dbw 22, MEDITATE
	dbw 30, FORESIGHT
	dbw 34, ROLLING_KICK
	dbw 38, VITAL_THROW
	dbw 43, ENCORE
	dbw 48, CROSS_CHOP
	dbw 59, SCARY_FACE
	dbw 65, SUBMISSION
	db 0 ; no more level-up moves


BellsproutEvosAttacks:
	dbbw EVOLVE_LEVEL, 21, WEEPINBELL
	db 0 ; no more evolutions
	dbw 1, VINE_WHIP
	dbw 6, GROWTH
	dbw 8, ENCORE
	dbw 11, WRAP
	dbw 13, LEECH_LIFE
	dbw 15, SLEEP_POWDER
	dbw 17, POISONPOWDER
	dbw 19, STUN_SPORE
	dbw 20, SYNTHESIS
	dbw 23, ACID
	dbw 27, PETAL_DANCE
	dbw 30, SWORDS_DANCE
	dbw 33, SWEET_SCENT
	dbw 37, REFLECT
	dbw 42, RAZOR_LEAF
	dbw 47, POISON_JAB
	dbw 54, SLAM
	db 0 ; no more level-up moves

WeepinbellEvosAttacks:
	dbww EVOLVE_ITEM, LEAF_STONE, VICTREEBEL
	db 0 ; no more evolutions
	dbw 1, VINE_WHIP
	dbw 6, GROWTH
	dbw 8, ENCORE
	dbw 11, WRAP
	dbw 13, LEECH_LIFE
	dbw 15, SLEEP_POWDER
	dbw 17, POISONPOWDER
	dbw 19, STUN_SPORE
	dbw 20, SYNTHESIS
	dbw 24, SLUDGE
	dbw 28, PETAL_DANCE
	dbw 32, SWORDS_DANCE
	dbw 37, SWEET_SCENT
	dbw 42, REFLECT
	dbw 48, RAZOR_LEAF
	dbw 54, POISON_JAB
	dbw 60, SLAM
	db 0 ; no more level-up moves

VictreebelEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SLUDGE_BOMB
	dbw 1, SLEEP_POWDER
	dbw 1, SWEET_SCENT
	dbw 1, PETAL_DANCE
	dbw 30, PETAL_DANCE
	dbw 40, SEED_BOMB
	dbw 70, POISON_JAB
	db 0 ; no more level-up moves


TentacoolEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, TENTACRUEL
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 6, SUPERSONIC
	dbw 12, CONSTRICT
	dbw 15, RAPID_SPIN
	dbw 19, ACID
	dbw 22, HAZE
	dbw 25, BUBBLEBEAM
	dbw 27, SAFEGUARD
	dbw 30, WRAP
	dbw 33, MIRROR_COAT
	dbw 39, BARRIER
	dbw 43, AURORA_BEAM
	dbw 47, POISON_JAB
	dbw 51, SCREECH
	dbw 55, HYDRO_PUMP
	db 0 ; no more level-up moves

TentacruelEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, WRAP
	dbw 1, POISON_STING
	dbw 6, SUPERSONIC
	dbw 12, CONSTRICT
	dbw 15, RAPID_SPIN
	dbw 19, ACID
	dbw 22, HAZE
	dbw 25, BUBBLEBEAM
	dbw 27, SAFEGUARD
	dbw 29, WRAP
	dbw 34, MIRROR_COAT
	dbw 42, BARRIER
	dbw 46, AURORA_BEAM
	dbw 52, POISON_JAB
	dbw 57, SCREECH
	dbw 64, HYDRO_PUMP
	db 0 ; no more level-up moves


GeodudeEvosAttacks:
	dbbw EVOLVE_LEVEL, 25, GRAVELER
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 11, ROCK_THROW
	dbw 16, MAGNITUDE
	dbw 21, SELFDESTRUCT
	dbw 26, ROLLOUT
	dbw 31, EARTHQUAKE
	dbw 36, ROCK_SLIDE
	dbw 46, MEGA_PUNCH
	db 0 ; no more level-up moves

GravelerEvosAttacks:
	dbww EVOLVE_ITEM, MIST_STONE, GOLEM
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 11, ROCK_THROW
	dbw 16, MAGNITUDE
	dbw 21, SELFDESTRUCT
	dbw 30, ROLLOUT
	dbw 36, EARTHQUAKE
	dbw 43, ROCK_SLIDE
	dbw 55, MEGA_PUNCH
	db 0 ; no more level-up moves

GolemEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, BODY_SLAM
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 11, ROCK_THROW
	dbw 16, MAGNITUDE
	dbw 21, SELFDESTRUCT
	dbw 30, ROLLOUT
	dbw 33, BODY_SLAM
	dbw 36, EARTHQUAKE
	dbw 43, ROCK_SLIDE
	dbw 55, MEGA_PUNCH
	db 0 ; no more level-up moves

GeodudeOrangeEvosAttacks:
	dbbw EVOLVE_LEVEL, 25, GRAVELER_ORANGE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 8, THUNDERSHOCK
	dbw 11, ROCK_THROW
	dbw 16, SPARK
	dbw 21, SELFDESTRUCT
	dbw 26, ROLLOUT
	dbw 31, THUNDERPUNCH
	dbw 36, ROCK_SLIDE
	dbw 46, MEGA_PUNCH
	db 0 ; no more level-up moves

GravelerOrangeEvosAttacks:
	dbww EVOLVE_ITEM, MIST_STONE, GOLEM_ORANGE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 8, THUNDERSHOCK
	dbw 11, ROCK_THROW
	dbw 16, SPARK
	dbw 21, SELFDESTRUCT
	dbw 30, ROLLOUT
	dbw 36, THUNDERPUNCH
	dbw 43, ROCK_SLIDE
	dbw 55, MEGA_PUNCH
	db 0 ; no more level-up moves

GolemOrangeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, BODY_SLAM
	dbw 1, SCRATCH
	dbw 6, DEFENSE_CURL
	dbw 8, THUNDERSHOCK
	dbw 11, ROCK_THROW
	dbw 16, SPARK
	dbw 21, SELFDESTRUCT
	dbw 30, ROLLOUT
	dbw 33, BODY_SLAM
	dbw 36, THUNDERPUNCH
	dbw 43, ROCK_SLIDE
	dbw 55, MEGA_PUNCH
	db 0 ; no more level-up moves


PonytaEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, RAPIDASH
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 4, GROWL
	dbw 8, LEER
	dbw 11, DOUBLE_KICK
	dbw 13, EMBER
	dbw 16, QUICK_ATTACK
	dbw 19, STOMP
	dbw 23, FLAME_WHEEL
	dbw 26, FIRE_SPIN
	dbw 30, HYPNOSIS
	dbw 34, WILL_O_WISP
	dbw 39, TAKE_DOWN
	dbw 42, CHARM
	dbw 47, AGILITY
	dbw 59, THRASH
	dbw 67, FIRE_BLAST
	db 0 ; no more level-up moves

RapidashEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, FURY_STRIKES
	dbw 1, SCRATCH
	dbw 4, GROWL
	dbw 8, LEER
	dbw 11, DOUBLE_KICK
	dbw 13, EMBER
	dbw 16, QUICK_ATTACK
	dbw 19, STOMP
	dbw 23, FLAME_WHEEL
	dbw 26, FIRE_SPIN
	dbw 30, HYPNOSIS
	dbw 34, WILL_O_WISP
	dbw 39, TAKE_DOWN
	dbw 45, CHARM
	dbw 50, AGILITY
	dbw 58, FLARE_BLITZ
	dbw 62, THRASH
	dbw 68, FIRE_BLAST
	db 0 ; no more level-up moves

PonytaKantoEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, RAPIDASH_KANTO
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 4, GROWL
	dbw 8, LEER
	dbw 11, DOUBLE_KICK
	dbw 13, CONFUSION
	dbw 16, QUICK_ATTACK
	dbw 19, STOMP
	dbw 23, PSYBEAM
	dbw 26, DISARM_VOICE
	dbw 30, HYPNOSIS
	dbw 34, HEAL_BELL
	dbw 39, TAKE_DOWN
	dbw 42, CHARM
	dbw 47, AGILITY
	dbw 59, THRASH
	dbw 67, PSYCHIC_M
	db 0 ; no more level-up moves

RapidashKantoEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, FURY_STRIKES
	dbw 1, SCRATCH
	dbw 4, GROWL
	dbw 8, LEER
	dbw 11, DOUBLE_KICK
	dbw 13, CONFUSION
	dbw 16, QUICK_ATTACK
	dbw 19, STOMP
	dbw 23, PSYBEAM
	dbw 26, DISARM_VOICE
	dbw 30, HYPNOSIS
	dbw 34, HEAL_BELL
	dbw 39, TAKE_DOWN
	dbw 45, CHARM
	dbw 50, AGILITY
	dbw 58, MOONBLAST
	dbw 62, THRASH
	dbw 68, PSYCHIC_M
	db 0 ; no more level-up moves


SlowpokeEvosAttacks:
	dbbw EVOLVE_LEVEL, 37, SLOWBRO
	dbww EVOLVE_ITEM, KINGS_ROCK, SLOWKING
	db 0 ; no more evolutions
	dbw 1, CURSE
	dbw 1, SCRATCH
	dbw 6, GROWL
	dbw 10, STOMP
	dbw 15, WATER_GUN
	dbw 18, SAFEGUARD
	dbw 20, CONFUSION
	dbw 29, DISABLE
	dbw 32, BELLY_DRUM
	dbw 34, HEADBUTT
	dbw 43, AMNESIA
	dbw 53, PSYCHIC_M
	db 0 ; no more level-up moves

SlowbroEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, HARDEN
	dbw 1, CURSE
	dbw 1, SCRATCH
	dbw 6, GROWL
	dbw 10, STOMP
	dbw 15, WATER_GUN
	dbw 18, SAFEGUARD
	dbw 20, CONFUSION
	dbw 29, DISABLE
	dbw 32, BELLY_DRUM
	dbw 34, HEADBUTT
	dbw 46, AMNESIA
	dbw 60, PSYCHIC_M
	dbw 70, HYDRO_PUMP
	db 0 ; no more level-up moves

SlowkingEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, CURSE
	dbw 1, SCRATCH
	dbw 6, GROWL
	dbw 10, STOMP
	dbw 15, WATER_GUN
	dbw 18, SAFEGUARD
	dbw 20, CONFUSION
	dbw 29, DISABLE
	dbw 32, HEADBUTT
	dbw 35, BELLY_DRUM
	dbw 43, SWAGGER
	dbw 53, AMNESIA
	dbw 62, PSYCHIC_M
	db 0 ; no more level-up moves

SlowpokeKantoEvosAttacks:
	dbbw EVOLVE_LEVEL, 37, SLOWBRO_KANTO
	dbww EVOLVE_ITEM, KINGS_ROCK, SLOWKING_KANTO
	db 0 ; no more evolutions
	dbw 1, CURSE
	dbw 1, SCRATCH
	dbw 6, GROWL
	dbw 10, STOMP
	dbw 15, WATER_GUN
	dbw 18, SAFEGUARD
	dbw 20, CONFUSION
	dbw 29, DISABLE
	dbw 32, BELLY_DRUM
	dbw 34, HEADBUTT
	dbw 43, AMNESIA
	dbw 53, PSYCHIC_M
	db 0 ; no more level-up moves

SlowbroKantoEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, POISON_JAB
	dbw 1, CURSE
	dbw 1, SCRATCH
	dbw 6, GROWL
	dbw 10, STOMP
	dbw 15, WATER_GUN
	dbw 18, SAFEGUARD
	dbw 20, CONFUSION
	dbw 29, DISABLE
	dbw 32, BELLY_DRUM
	dbw 34, HEADBUTT
	dbw 46, AMNESIA
	dbw 60, PSYCHIC_M
	dbw 70, SLUDGE_BOMB
	db 0 ; no more level-up moves

SlowkingKantoEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, CURSE
	dbw 1, SCRATCH
	dbw 6, GROWL
	dbw 10, STOMP
	dbw 15, ACID
	dbw 18, SAFEGUARD
	dbw 20, CONFUSION
	dbw 29, DISABLE
	dbw 32, HEADBUTT
	dbw 35, BELLY_DRUM
	dbw 43, SLUDGE_BOMB
	dbw 53, AMNESIA
	dbw 62, PSYCHIC_M
	db 0 ; no more level-up moves


MagnemiteEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, MAGNETON
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, SPARK
	dbw 9, SUPERSONIC
	dbw 13, SONICBOOM
	dbw 17, THUNDER_WAVE
	dbw 22, FLASH
	dbw 26, LOCK_ON
	dbw 30, FLASH_CANNON
	dbw 30, TRI_ATTACK
	dbw 34, SWIFT
	dbw 38, SCREECH
	dbw 43, SPIKE_CANNON
	dbw 55, ZAP_CANNON
	db 0 ; no more level-up moves

MagnetonEvosAttacks:
	db   EVOLVE_LOCATION
	map_id ROCK_TUNNEL_B1F
	dbbw EVOLVE_LEVEL, 1, MAGNEZONE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, SPARK
	dbw 9, SUPERSONIC
	dbw 13, SONICBOOM
	dbw 17, THUNDER_WAVE
	dbw 22, FLASH
	dbw 26, LOCK_ON
	dbw 31, TRI_ATTACK
	dbw 33, FLASH_CANNON
	dbw 38, SWIFT
	dbw 43, SCREECH
	dbw 49, SPIKE_CANNON
	dbw 65, ZAP_CANNON
	db 0 ; no more level-up moves

MagnezoneEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, ZAP_CANNON
	dbw 1, SCRATCH
	dbw 1, THUNDERSHOCK
	dbw 9, THUNDER_WAVE
	dbw 17, SUPERSONIC
	dbw 25, THUNDERBOLT
	dbw 26, LOCK_ON
	dbw 32, TRI_ATTACK
	dbw 33, SCREECH
	dbw 40, FLASH_CANNON
	dbw 48, THUNDER
	dbw 55, FLASH
	dbw 70, ZAP_CANNON
	dbw 80, HYPER_BEAM
	db 0 ; no more level-up moves


FarfetchDEvosAttacks:
	dbww EVOLVE_ITEM, STICK, SIRFETCH_D
	db 0 ; no more evolutions
	dbw 1, PECK
	dbw 5, MUD_SLAP
	dbw 8, GUST
	dbw 11, LEER
	dbw 14, QUICK_ATTACK
	dbw 17, WING_ATTACK
	dbw 20, FURY_STRIKES
	dbw 23, FLAIL
	dbw 26, SWORDS_DANCE
	dbw 29, ROCK_SMASH
	dbw 33, AGILITY
	dbw 37, MIRROR_MOVE
	dbw 41, SLASH
	dbw 45, AIR_SLASH
	dbw 50, FORESIGHT
	dbw 55, FALSE_SWIPE
	db 0 ; no more level-up moves

SirfetchdEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, PECK
	dbw 1, LEER
	dbw 9, FURY_STRIKES
	dbw 17, WING_ATTACK
	dbw 25, SLASH
	dbw 33, SWORDS_DANCE
	dbw 38, DETECT
	dbw 43, IRON_HEAD
	dbw 50, CROSS_CHOP
	dbw 55, AGILITY
	dbw 65, HYPER_BEAM
	db 0 ; no more level-up moves


DoduoEvosAttacks:
	dbbw EVOLVE_LEVEL, 31, DODRIO
	db 0 ; no more evolutions
	dbw 1, PECK
	dbw 1, GROWL
	dbw 5, QUICK_ATTACK
	dbw 9, PURSUIT
	dbw 13, FURY_STRIKES
	dbw 17, SUPERSONIC
	dbw 21, WING_ATTACK
	dbw 25, RAGE
	dbw 29, FAINT_ATTACK
	dbw 33, DRILL_PECK
	dbw 37, HAZE
	dbw 47, AGILITY
	dbw 54, FLAIL
	db 0 ; no more level-up moves

DodrioEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, TRI_ATTACK
	dbw 1, PECK
	dbw 1, GROWL
	dbw 5, QUICK_ATTACK
	dbw 9, PURSUIT
	dbw 13, FURY_STRIKES
	dbw 17, SUPERSONIC
	dbw 21, WING_ATTACK
	dbw 25, RAGE
	dbw 29, FAINT_ATTACK
	dbw 33, TRI_ATTACK
	dbw 38, DRILL_PECK
	dbw 43, HAZE
	dbw 55, AGILITY
	dbw 61, FLAIL
	db 0 ; no more level-up moves


SeelEvosAttacks:
	dbbw EVOLVE_LEVEL, 34, DEWGONG
	db 0 ; no more evolutions
	dbw 1, HEADBUTT
	dbw 5, GROWL
	dbw 7, WATER_GUN
	dbw 10, LICK
	dbw 14, AURORA_BEAM
	dbw 18, BUBBLEBEAM
	dbw 21, REST
	dbw 24, ICY_WIND
	dbw 27, DISABLE
	dbw 30, SUDDEN_CHILL
	dbw 33, TAKE_DOWN
	dbw 36, PECK
	dbw 40, ICE_BEAM
	dbw 45, WHIRLPOOL
	dbw 50, ENCORE
	dbw 55, WATERFALL
	dbw 65, SAFEGUARD
	db 0 ; no more level-up moves

DewgongEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, HEADBUTT
	dbw 5, GROWL
	dbw 7, WATER_GUN
	dbw 10, LICK
	dbw 14, AURORA_BEAM
	dbw 18, BUBBLEBEAM
	dbw 21, REST
	dbw 24, ICY_WIND
	dbw 27, DISABLE
	dbw 30, SUDDEN_CHILL
	dbw 33, TAKE_DOWN
	dbw 37, PECK
	dbw 42, ICE_BEAM
	dbw 48, WHIRLPOOL
	dbw 54, ENCORE
	dbw 60, WATERFALL
	dbw 66, SAFEGUARD
	dbw 73, PERISH_SONG
	db 0 ; no more level-up moves


GrimerEvosAttacks:
	dbbw EVOLVE_LEVEL, 38, MUK
	db 0 ; no more evolutions
	dbw 1, POISONPOWDER
	dbw 1, SCRATCH
	dbw 5, HARDEN
	dbw 10, DISABLE
	dbw 12, LICK
	dbw 16, SLUDGE
	dbw 20, MEAN_LOOK
	dbw 23, MINIMIZE
	dbw 27, HAZE
	dbw 31, SCREECH
	dbw 36, POISON_JAB
	dbw 42, BARRIER
	dbw 50, DARK_PULSE
	dbw 57, CRUNCH
	dbw 65, SLUDGE_BOMB
	db 0 ; no more level-up moves

MukEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POISONPOWDER
	dbw 1, SCRATCH
	dbw 5, HARDEN
	dbw 10, DISABLE
	dbw 12, LICK
	dbw 16, SLUDGE
	dbw 20, MEAN_LOOK
	dbw 23, MINIMIZE
	dbw 27, HAZE
	dbw 31, SCREECH
	dbw 36, POISON_JAB
	dbw 43, BARRIER
	dbw 51, DARK_PULSE
	dbw 58, CRUNCH
	dbw 65, SLUDGE_BOMB
	db 0 ; no more level-up moves

GrimerOrangeEvosAttacks:
	dbbw EVOLVE_LEVEL, 38, MUK_ORANGE
	db 0 ; no more evolutions
	dbw 1, POISONPOWDER
	dbw 1, SCRATCH
	dbw 5, HARDEN
	dbw 10, DISABLE
	dbw 12, BITE
	dbw 16, SLUDGE
	dbw 20, MEAN_LOOK
	dbw 23, MINIMIZE
	dbw 27, FAINT_ATTACK
	dbw 31, SCREECH
	dbw 36, POISON_JAB
	dbw 42, BARRIER
	dbw 50, DARK_PULSE
	dbw 57, CRUNCH
	dbw 65, SLUDGE_BOMB
	db 0 ; no more level-up moves

MukOrangeEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POISONPOWDER
	dbw 1, SCRATCH
	dbw 5, HARDEN
	dbw 10, DISABLE
	dbw 12, BITE
	dbw 16, SLUDGE
	dbw 20, MEAN_LOOK
	dbw 23, MINIMIZE
	dbw 27, FAINT_ATTACK
	dbw 31, SCREECH
	dbw 36, POISON_JAB
	dbw 43, BARRIER
	dbw 51, DARK_PULSE
	dbw 58, CRUNCH
	dbw 65, SLUDGE_BOMB
	db 0 ; no more level-up moves


ShellderEvosAttacks:
	dbww EVOLVE_ITEM, WATER_STONE, CLOYSTER
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, HARDEN
	dbw 8, ICE_SHARD
	dbw 11, SUPERSONIC
	dbw 15, BUBBLEBEAM
	dbw 19, AURORA_BEAM
	dbw 23, RAPID_SPIN
	dbw 27, BARRIER
	dbw 30, PROTECT
	dbw 34, TAKE_DOWN
	dbw 37, LEER
	dbw 40, CLAMP
	dbw 44, SCREECH
	dbw 52, ICE_BEAM
	db 0 ; no more level-up moves

CloysterEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, HARDEN
	dbw 1, SUPERSONIC
	dbw 1, AURORA_BEAM
	dbw 1, PROTECT
	dbw 1, ICE_SHARD
	dbw 15, ICICLE_CRASH
	dbw 25, SCREECH
	dbw 35, SPIKES
	dbw 45, SPIKE_CANNON
	dbw 55, ICE_BEAM
	dbw 70, BLIZZARD
	db 0 ; no more level-up moves


GastlyEvosAttacks:
	dbbw EVOLVE_LEVEL, 25, HAUNTER
	db 0 ; no more evolutions
	dbw 1, HYPNOSIS
	dbw 1, LICK
	dbw 8, SPITE
	dbw 10, PSYWAVE
	dbw 13, MEAN_LOOK
	dbw 16, CURSE
	dbw 19, PERISH_SONG
	dbw 21, NIGHT_SHADE
	dbw 24, SHADOW_BALL
	dbw 28, CONFUSE_RAY
	dbw 31, HAZE
	dbw 35, DARK_PULSE
	dbw 38, DREAM_EATER
	dbw 43, PAIN_SPLIT
	dbw 47, DESTINY_BOND
	dbw 55, SLUDGE_BOMB
	db 0 ; no more level-up moves

HaunterEvosAttacks:
	dbww EVOLVE_ITEM, MIST_STONE, GENGAR
	db 0 ; no more evolutions
	dbw 1, HYPNOSIS
	dbw 1, LICK
	dbw 8, SPITE
	dbw 10, PSYWAVE
	dbw 13, MEAN_LOOK
	dbw 16, CURSE
	dbw 19, PERISH_SONG
	dbw 21, NIGHT_SHADE
	dbw 24, SHADOW_BALL
	dbw 29, CONFUSE_RAY
	dbw 33, HAZE
	dbw 37, DARK_PULSE
	dbw 42, DREAM_EATER
	dbw 48, PAIN_SPLIT
	dbw 54, DESTINY_BOND
	dbw 65, SLUDGE_BOMB
	db 0 ; no more level-up moves

GengarEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, FAINT_ATTACK
	dbw 1, HYPNOSIS
	dbw 1, LICK
	dbw 8, SPITE
	dbw 10, PSYWAVE
	dbw 13, MEAN_LOOK
	dbw 16, CURSE
	dbw 19, PERISH_SONG
	dbw 21, NIGHT_SHADE
	dbw 24, SHADOW_BALL
	dbw 29, CONFUSE_RAY
	dbw 33, HAZE
	dbw 38, DARK_PULSE
	dbw 44, DREAM_EATER
	dbw 50, PAIN_SPLIT
	dbw 56, DESTINY_BOND
	dbw 63, SLUDGE_BOMB
	db 0 ; no more level-up moves


OnixEvosAttacks:
	dbww EVOLVE_ITEM, METAL_COAT, STEELIX
	db 0 ; no more evolutions
	dbw 1, MUD_SLAP
	dbw 1, SCRATCH
	dbw 1, HARDEN
	dbw 1, BIND
	dbw 6, SCREECH
	dbw 9, ROCK_THROW
	dbw 14, RAGE
	dbw 17, FLAIL
	dbw 22, SANDSTORM
	dbw 25, SLAM
	dbw 30, ROCK_SLIDE
	dbw 33, DRAGONBREATH
	dbw 38, CURSE
	dbw 41, IRON_TAIL
	dbw 46, EARTHQUAKE
	dbw 49, BODY_SLAM
	db 0 ; no more level-up moves

SteelixEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, IRON_TAIL
	dbw 1, MUD_SLAP
	dbw 1, SCRATCH
	dbw 1, HARDEN
	dbw 1, BIND
	dbw 6, SCREECH
	dbw 9, ROCK_THROW
	dbw 14, RAGE
	dbw 17, FLAIL
	dbw 22, SANDSTORM
	dbw 25, SLAM
	dbw 30, ROCK_SLIDE
	dbw 34, DRAGONBREATH
	dbw 38, CURSE
	dbw 42, IRON_HEAD
	dbw 46, IRON_TAIL
	dbw 50, CRUNCH
	dbw 54, EARTHQUAKE
	dbw 58, BODY_SLAM
	dbw 62, SKULL_BASH
	db 0 ; no more level-up moves


DrowzeeEvosAttacks:
	dbbw EVOLVE_LEVEL, 26, HYPNO
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, HYPNOSIS
	dbw 10, DISABLE
	dbw 14, CONFUSION
	dbw 19, LIGHT_SCREEN
	dbw 25, HEADBUTT
	dbw 28, BARRIER
	dbw 31, POISONPOWDER
	dbw 36, MEDITATE
	dbw 40, PSYCHIC_M
	dbw 43, PSYCH_UP
	db 0 ; no more level-up moves

HypnoEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, HYPNOSIS
	dbw 10, DISABLE
	dbw 14, CONFUSION
	dbw 19, LIGHT_SCREEN
	dbw 25, HEADBUTT
	dbw 28, BARRIER
	dbw 33, POISONPOWDER
	dbw 40, MEDITATE
	dbw 49, PSYCHIC_M
	dbw 55, PSYCH_UP
	db 0 ; no more level-up moves


KrabbyEvosAttacks:
	dbbw EVOLVE_LEVEL, 28, KINGLER
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 5, LEER
	dbw 12, FURY_STRIKES
	dbw 16, HARDEN
	dbw 19, AMNESIA
	dbw 23, STOMP
	dbw 25, HAZE
	dbw 27, BUBBLEBEAM
	dbw 30, FLAIL
	dbw 34, PROTECT
	dbw 37, SLAM
	dbw 41, CRABHAMMER
	dbw 45, DIG
	db 0 ; no more level-up moves

KinglerEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 5, LEER
	dbw 12, FURY_STRIKES
	dbw 16, HARDEN
	dbw 19, AMNESIA
	dbw 23, STOMP
	dbw 25, HAZE
	dbw 27, BUBBLEBEAM
	dbw 34, FLAIL
	dbw 38, PROTECT
	dbw 43, SLAM
	dbw 49, CRABHAMMER
	dbw 52, DIG
	db 0 ; no more level-up moves


VoltorbEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, ELECTRODE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 9, SCREECH
	dbw 13, SPARK
	dbw 17, SONICBOOM
	dbw 23, SELFDESTRUCT
	dbw 29, ROLLOUT
	dbw 33, LIGHT_SCREEN
	dbw 37, SWIFT
	dbw 39, SELFDESTRUCT
	dbw 41, MIRROR_COAT
	dbw 44, FLASH
	db 0 ; no more level-up moves

ElectrodeEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 9, SCREECH
	dbw 13, SPARK
	dbw 17, SONICBOOM
	dbw 23, SELFDESTRUCT
	dbw 29, ROLLOUT
	dbw 34, LIGHT_SCREEN
	dbw 40, SWIFT
	dbw 44, SELFDESTRUCT
	dbw 48, MIRROR_COAT
	dbw 52, FLASH
	db 0 ; no more level-up moves

VoltorbOrangeEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, ELECTRODE_ORANGE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 4, ABSORB
	dbw 9, SCREECH
	dbw 13, SPARK
	dbw 17, STUN_SPORE
	dbw 23, SELFDESTRUCT
	dbw 29, ROLLOUT
	dbw 33, LIGHT_SCREEN
	dbw 37, SEED_BOMB
	dbw 39, GIGA_DRAIN
	dbw 41, MIRROR_COAT
	dbw 44, FLASH
	db 0 ; no more level-up moves

ElectrodeOrangeEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 4, ABSORB
	dbw 9, SCREECH
	dbw 13, SPARK
	dbw 17, STUN_SPORE
	dbw 23, SELFDESTRUCT
	dbw 29, ROLLOUT
	dbw 34, LIGHT_SCREEN
	dbw 40, SEED_BOMB
	dbw 44, GIGA_DRAIN
	dbw 48, MIRROR_COAT
	dbw 52, FLASH
	db 0 ; no more level-up moves


ExeggcuteEvosAttacks:
	db   EVOLVE_REGION, ORANGE_REGION
	dbww EVOLVE_ITEM, LEAF_STONE, EXEGGUTOR_ORANGE
	dbww EVOLVE_ITEM, LEAF_STONE, EXEGGUTOR
	db 0 ; no more evolutions
	dbw 1, ABSORB
	dbw 1, HYPNOSIS
	dbw 7, REFLECT
	dbw 13, LEECH_SEED
	dbw 19, CONFUSION
	dbw 22, SYNTHESIS
	dbw 22, MOONLIGHT
	dbw 25, STUN_SPORE
	dbw 28, MEGA_DRAIN
	dbw 31, POISONPOWDER
	dbw 34, ANCIENTPOWER
	dbw 37, SLEEP_POWDER
	dbw 43, SOLARBEAM
	db 0 ; no more level-up moves

ExeggutorEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, STOMP
	dbw 1, ABSORB
	dbw 1, HYPNOSIS
	dbw 1, CONFUSION
	dbw 25, STOMP
	dbw 31, MEGA_DRAIN
	dbw 37, ANCIENTPOWER
	dbw 43, PSYBEAM
	db 0 ; no more level-up moves

ExeggutorOrangeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, DRAGONBREATH
	dbw 1, ABSORB
	dbw 1, HYPNOSIS
	dbw 1, CONFUSION
	dbw 25, STOMP
	dbw 31, MEGA_DRAIN
	dbw 37, DRAGON_CLAW
	dbw 43, DRAGON_PULSE
	dbw 50, OUTRAGE
	db 0 ; no more level-up moves


CuboneEvosAttacks:
	db   EVOLVE_REGION, ORANGE_REGION
	dbbw EVOLVE_LEVEL, 28, MAROWAK_ORANGE
	dbbw EVOLVE_LEVEL, 28, MAROWAK
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 5, LEER
	dbw 9, BONE_CLUB
	dbw 11, SWORDS_DANCE
	dbw 13, HEADBUTT
	dbw 15, ANCIENTPOWER
	dbw 17, LEER
	dbw 19, BELLY_DRUM
	dbw 21, FOCUS_ENERGY
	dbw 23, SCREECH
	dbw 25, BONEMERANG
	dbw 27, PERISH_SONG
	dbw 29, RAGE
	dbw 31, ROCK_SLIDE
	dbw 33, FALSE_SWIPE
	dbw 35, SKULL_BASH
	dbw 37, THRASH
	dbw 41, SCREECH
	db 0 ; no more level-up moves

MarowakEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 5, LEER
	dbw 9, BONE_CLUB
	dbw 11, SWORDS_DANCE
	dbw 13, HEADBUTT
	dbw 15, ANCIENTPOWER
	dbw 17, LEER
	dbw 19, BELLY_DRUM
	dbw 21, FOCUS_ENERGY
	dbw 23, SCREECH
	dbw 25, BONEMERANG
	dbw 27, PERISH_SONG
	dbw 32, RAGE
	dbw 35, ROCK_SLIDE
	dbw 39, FALSE_SWIPE
	dbw 42, SKULL_BASH
	dbw 46, THRASH
	dbw 53, SCREECH
	db 0 ; no more level-up moves

MarowakOrangeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, FLAME_WHEEL
	dbw 1, GROWL
	dbw 5, LEER
	dbw 9, BONE_CLUB
	dbw 11, SWORDS_DANCE
	dbw 13, HEADBUTT
	dbw 15, ANCIENTPOWER
	dbw 17, CONFUSE_RAY
	dbw 19, BELLY_DRUM
	dbw 21, FOCUS_ENERGY
	dbw 23, SCREECH
	dbw 25, BONEMERANG
	dbw 27, WILL_O_WISP
	dbw 32, SHADOW_CLAW
	dbw 35, ROCK_SLIDE
	dbw 39, FALSE_SWIPE
	dbw 42, SHADOW_BALL
	dbw 46, FLARE_BLITZ
	dbw 53, THRASH
	db 0 ; no more level-up moves


TyrogueEvosAttacks:
	dbbbw EVOLVE_STAT, 20, ATK_LT_DEF, HITMONCHAN
	dbbbw EVOLVE_STAT, 20, ATK_GT_DEF, HITMONLEE
	dbbbw EVOLVE_STAT, 20, ATK_EQ_DEF, HITMONTOP
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 25, RAPID_SPIN
	dbw 30, HI_JUMP_KICK
	dbw 35, MACH_PUNCH
	dbw 40, LOCK_ON
	db 0 ; no more level-up moves

HitmonleeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, DOUBLE_KICK
	dbw 1, DOUBLE_KICK
	dbw 6, MEDITATE
	dbw 11, ROLLING_KICK
	dbw 13, RAPID_SPIN
	dbw 16, HI_JUMP_KICK
	dbw 19, MACH_PUNCH
	dbw 21, FOCUS_ENERGY
	dbw 23, LOCK_ON
	dbw 26, HI_JUMP_KICK
	dbw 31, LOCK_ON
	dbw 36, FORESIGHT
	dbw 41, ENDURE
	dbw 46, MEGA_KICK
	dbw 51, REVERSAL
	db 0 ; no more level-up moves

HitmonchanEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, COMET_PUNCH
	dbw 1, COMET_PUNCH
	dbw 7, AGILITY
	dbw 13, PURSUIT
	dbw 17, RAPID_SPIN
	dbw 22, LOCK_ON
	dbw 26, THUNDERPUNCH
	dbw 26, ICE_PUNCH
	dbw 26, FIRE_PUNCH
	dbw 32, MACH_PUNCH
	dbw 38, MEGA_PUNCH
	dbw 44, DETECT
	dbw 47, HI_JUMP_KICK
	dbw 50, COUNTER
	db 0 ; no more level-up moves

HitmontopEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, ROLLING_KICK
	dbw 1, ROLLING_KICK
	dbw 7, FOCUS_ENERGY
	dbw 10, RAPID_SPIN
	dbw 13, PURSUIT
	dbw 19, QUICK_ATTACK
	dbw 22, MACH_PUNCH
	dbw 25, LOCK_ON
	dbw 28, COUNTER
	dbw 31, AGILITY
	dbw 37, HI_JUMP_KICK
	dbw 43, DETECT
	db 0 ; no more level-up moves


LickitungEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, LICKILICKY
	db 0 ; no more evolutions
	dbw 1, LICK
	dbw 7, SUPERSONIC
	dbw 13, DEFENSE_CURL
	dbw 16, MAGNITUDE
	dbw 19, STOMP
	dbw 22, BELLY_DRUM
	dbw 25, WRAP
	dbw 28, HEADBUTT
	dbw 31, DISABLE
	dbw 37, BODY_SLAM
	dbw 43, SCREECH
	db 0 ; no more level-up moves

LickilickyEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, LICK
	dbw 7, SUPERSONIC
	dbw 15, STOMP
	dbw 22, DISABLE
	dbw 29, WRAP
	dbw 36, SCREECH
	dbw 44, ROLLOUT
	dbw 52, SLAM
	dbw 58, BODY_SLAM
	db 0 ; no more level-up moves


KoffingEvosAttacks:
	db   EVOLVE_REGION, KANTO_REGION
	dbbw EVOLVE_LEVEL, 35, WEEZING_KANTO
	dbbw EVOLVE_LEVEL, 35, WEEZING
	db 0 ; no more evolutions
	dbw 1, POISONPOWDER
	dbw 1, SCRATCH
	dbw 9, PSYWAVE
	dbw 13, SCREECH
	dbw 17, SLUDGE
	dbw 19, PSYWAVE
	dbw 21, SELFDESTRUCT
	dbw 25, SMOKESCREEN
	dbw 29, DESTINY_BOND
	dbw 33, HAZE
	dbw 37, PAIN_SPLIT
	dbw 41, SELFDESTRUCT
	dbw 45, DESTINY_BOND
	dbw 50, PSYBEAM
	db 0 ; no more level-up moves

WeezingEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SLUDGE_BOMB
	dbw 1, POISONPOWDER
	dbw 1, SCRATCH
	dbw 9, PSYWAVE
	dbw 13, SCREECH
	dbw 17, SLUDGE
	dbw 19, PSYWAVE
	dbw 21, SELFDESTRUCT
	dbw 25, SMOKESCREEN
	dbw 29, DESTINY_BOND
	dbw 33, HAZE
	dbw 39, PAIN_SPLIT
	dbw 44, SELFDESTRUCT
	dbw 51, DESTINY_BOND
	dbw 54, PSYBEAM
	db 0 ; no more level-up moves

WeezingKantoEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, MOONBLAST
	dbw 1, POISONPOWDER
	dbw 1, SCRATCH
	dbw 9, SWEET_KISS
	dbw 13, SCREECH
	dbw 17, SLUDGE
	dbw 19, MIST
	dbw 21, SELFDESTRUCT
	dbw 25, SMOKESCREEN
	dbw 29, DESTINY_BOND
	dbw 33, HAZE
	dbw 39, PAIN_SPLIT
	dbw 44, SELFDESTRUCT
	dbw 51, DESTINY_BOND
	dbw 54, SLUDGE_BOMB
	db 0 ; no more level-up moves


RhyhornEvosAttacks:
	dbbw EVOLVE_LEVEL, 42, RHYDON
	db 0 ; no more evolutions
	dbw 1, HEADBUTT
	dbw 1, LEER
	dbw 8, PURSUIT
	dbw 13, STOMP
	dbw 16, ROCK_SLIDE
	dbw 19, FURY_STRIKES
	dbw 25, MAGNITUDE
	dbw 31, SCARY_FACE
	dbw 34, CRUNCH
	dbw 37, ROCK_SLIDE
	dbw 43, REVERSAL
	dbw 49, TAKE_DOWN
	dbw 52, THRASH
	dbw 55, EARTHQUAKE
	dbw 58, COUNTER
	db 0 ; no more level-up moves

RhydonEvosAttacks:
	dbww EVOLVE_ITEM, PROTECTOR, RHYPERIOR
	db 0 ; no more evolutions
	dbw 1, HEADBUTT
	dbw 1, LEER
	dbw 8, PURSUIT
	dbw 13, STOMP
	dbw 16, ROCK_SLIDE
	dbw 19, FURY_STRIKES
	dbw 25, MAGNITUDE
	dbw 31, SCARY_FACE
	dbw 34, CRUNCH
	dbw 37, MEGAHORN
	dbw 46, REVERSAL
	dbw 54, TAKE_DOWN
	dbw 59, THRASH
	dbw 65, EARTHQUAKE
	dbw 72, COUNTER
	db 0 ; no more level-up moves

RhyperiorEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, HEADBUTT
	dbw 1, LEER
	dbw 9, STOMP
	dbw 17, FURY_STRIKES
	dbw 25, SCARY_FACE
	dbw 33, ROCK_THROW
	dbw 49, ROCK_SLIDE
	dbw 57, EARTHQUAKE
	db 0 ; no more level-up moves


ChanseyEvosAttacks:
	dbbw EVOLVE_HAPPINESS, TR_ANYTIME, BLISSEY
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, GROWL
	dbw 9, LEER
	dbw 13, NOURISHMENT
	dbw 17, FURY_STRIKES
	dbw 23, MINIMIZE
	dbw 29, SING
	dbw 32, PRESENT
	dbw 35, BODY_SLAM
	dbw 38, METRONOME
	dbw 41, DEFENSE_CURL
	dbw 45, HEAL_BELL
	dbw 49, LIGHT_SCREEN
	dbw 57, DOUBLE_EDGE
	db 0 ; no more level-up moves

BlisseyEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, GROWL
	dbw 9, LEER
	dbw 13, FURY_STRIKES
	dbw 18, NOURISHMENT
	dbw 23, PRESENT
	dbw 28, MINIMIZE
	dbw 33, BODY_SLAM
	dbw 38, SING
	dbw 43, ICE_BEAM
	dbw 48, METRONOME
	dbw 53, DOUBLE_EDGE
	dbw 58, DEFENSE_CURL
	dbw 68, HEAL_BELL
	dbw 73, LIGHT_SCREEN
	db 0 ; no more level-up moves


TangelaEvosAttacks:
	dbww EVOLVE_ITEM, LEAF_STONE, TANGROWTH
	db 0 ; no more evolutions
	dbw 1, CONSTRICT
	dbw 4, SLEEP_POWDER
	dbw 6, CONFUSION
	dbw 10, ABSORB
	dbw 13, POISONPOWDER
	dbw 16, REFLECT
	dbw 19, VINE_WHIP
	dbw 22, FLAIL
	dbw 25, BIND
	dbw 31, MEGA_DRAIN
	dbw 34, STUN_SPORE
	dbw 40, SLAM
	dbw 46, GROWTH
	dbw 50, AMNESIA
	db 0 ; no more level-up moves

TangrowthEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BIND
	dbw 1, GROWTH
	dbw 9, MEGA_DRAIN
	dbw 17, SLAM
	dbw 25, SLEEP_POWDER
	dbw 33, GIGA_DRAIN
	dbw 41, STUN_SPORE
	dbw 45, SEED_BOMB
	dbw 49, LEECH_SEED
	dbw 57, SOLARBEAM
	db 0 ; no more level-up moves


KangaskhanEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, COMET_PUNCH
	dbw 7, LEER
	dbw 13, BITE
	dbw 16, STOMP
	dbw 19, LEER
	dbw 22, FOCUS_ENERGY
	dbw 25, MEGA_PUNCH
	dbw 28, FORESIGHT
	dbw 31, RAGE
	dbw 34, SAFEGUARD
	dbw 37, ENDURE
	dbw 40, DISABLE
	dbw 43, CRUNCH
	dbw 49, REVERSAL
	db 0 ; no more level-up moves
