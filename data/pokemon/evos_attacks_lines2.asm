; Evolution lines whose lowest dex number is 116 or above.
; Variants follow their line; legendaries are in evos_attacks_legendaries.asm.

HorseaEvosAttacks:
	dbbw EVOLVE_LEVEL, 32, SEADRA
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 8, SMOKESCREEN
	dbw 12, FLAIL
	dbw 15, LEER
	dbw 18, AURORA_BEAM
	dbw 22, WATER_GUN
	dbw 26, DISABLE
	dbw 29, TWISTER
	dbw 33, OCTAZOOKA
	dbw 36, AGILITY
	dbw 40, DRAGON_RAGE
	dbw 43, HYDRO_PUMP
	dbw 47, DRAGON_PULSE
	db 0 ; no more level-up moves

SeadraEvosAttacks:
	dbww EVOLVE_ITEM, DRAGON_SCALE, KINGDRA
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 8, SMOKESCREEN
	dbw 12, FLAIL
	dbw 15, LEER
	dbw 18, AURORA_BEAM
	dbw 22, WATER_GUN
	dbw 26, DISABLE
	dbw 29, TWISTER
	dbw 36, OCTAZOOKA
	dbw 40, AGILITY
	dbw 45, DRAGON_RAGE
	dbw 51, HYDRO_PUMP
	dbw 55, DRAGON_PULSE
	db 0 ; no more level-up moves

KingdraEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 8, SMOKESCREEN
	dbw 12, FLAIL
	dbw 15, LEER
	dbw 18, AURORA_BEAM
	dbw 22, WATER_GUN
	dbw 26, DISABLE
	dbw 29, TWISTER
	dbw 36, OCTAZOOKA
	dbw 40, AGILITY
	dbw 45, DRAGON_RAGE
	dbw 51, HYDRO_PUMP
	dbw 58, DRAGON_PULSE
	dbw 65, OUTRAGE
	db 0 ; no more level-up moves


GoldeenEvosAttacks:
	dbbw EVOLVE_LEVEL, 33, SEAKING
	db 0 ; no more evolutions
	dbw 1, PECK
	dbw 1, LEER
	dbw 10, SUPERSONIC
	dbw 12, WATER_GUN
	dbw 15, HEADBUTT
	dbw 19, PSYBEAM
	dbw 24, FLAIL
	dbw 27, HAZE
	dbw 29, FURY_STRIKES
	dbw 38, HYDRO_PUMP
	dbw 43, BODY_SLAM
	dbw 52, AGILITY
	db 0 ; no more level-up moves

SeakingEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, WATERFALL
	dbw 1, PECK
	dbw 1, LEER
	dbw 10, SUPERSONIC
	dbw 12, WATER_GUN
	dbw 15, HEADBUTT
	dbw 19, PSYBEAM
	dbw 24, FLAIL
	dbw 27, HAZE
	dbw 29, FURY_STRIKES
	dbw 32, WATERFALL
	dbw 41, HYDRO_PUMP
	dbw 49, BODY_SLAM
	dbw 61, AGILITY
	db 0 ; no more level-up moves


StaryuEvosAttacks:
	dbww EVOLVE_ITEM, WATER_STONE, STARMIE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, HARDEN
	dbw 7, WATER_GUN
	dbw 13, RAPID_SPIN
	dbw 19, RECOVER
	dbw 25, SWIFT
	dbw 31, BUBBLEBEAM
	dbw 37, MINIMIZE
	dbw 43, LIGHT_SCREEN
	dbw 50, HYDRO_PUMP
	db 0 ; no more level-up moves

StarmieEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, RAPID_SPIN
	dbw 1, RECOVER
	dbw 1, BUBBLEBEAM
	dbw 32, PSYBEAM
	dbw 37, CONFUSE_RAY
	dbw 45, TRI_ATTACK
	db 0 ; no more level-up moves


MrMimeEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BARRIER
	dbw 6, CONFUSION
	dbw 11, SUBSTITUTE
	dbw 16, MEDITATE
	dbw 19, HYPNOSIS
	dbw 21, FURY_STRIKES
	dbw 23, MIMIC
	dbw 26, LIGHT_SCREEN
	dbw 26, REFLECT
	dbw 31, ENCORE
	dbw 36, PSYBEAM
	dbw 41, BATON_PASS
	dbw 46, SAFEGUARD
	dbw 51, MOONBLAST
	db 0 ; no more level-up moves


ScytherEvosAttacks:
	dbww EVOLVE_ITEM, METAL_COAT, SCIZOR
	db 0 ; no more evolutions
	dbw 1, QUICK_ATTACK
	dbw 1, LEER
	dbw 6, FOCUS_ENERGY
	dbw 9, REVERSAL
	dbw 12, PURSUIT
	dbw 15, TWINEEDLE
	dbw 18, FALSE_SWIPE
	dbw 21, RAZOR_WIND
	dbw 21, X_SCISSOR
	dbw 24, AGILITY
	dbw 27, COUNTER
	dbw 30, WING_ATTACK
	dbw 33, BATON_PASS
	dbw 36, SLASH
	dbw 39, LIGHT_SCREEN
	dbw 42, SWORDS_DANCE
	dbw 48, DOUBLE_TEAM
	db 0 ; no more level-up moves

ScizorEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, METAL_CLAW
	dbw 1, QUICK_ATTACK
	dbw 1, LEER
	dbw 6, FOCUS_ENERGY
	dbw 9, REVERSAL
	dbw 12, PURSUIT
	dbw 15, TWINEEDLE
	dbw 18, FALSE_SWIPE
	dbw 21, X_SCISSOR
	dbw 24, AGILITY
	dbw 27, COUNTER
	dbw 30, METAL_CLAW
	dbw 33, BATON_PASS
	dbw 36, SLASH
	dbw 40, LIGHT_SCREEN
	dbw 44, RAZOR_WIND
	dbw 48, SWORDS_DANCE
	dbw 58, DOUBLE_TEAM
	dbw 65, IRON_HEAD
	db 0 ; no more level-up moves


SmoochumEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, JYNX
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LICK
	dbw 9, SWEET_KISS
	dbw 13, POWDER_SNOW
	dbw 17, ICE_SHARD
	dbw 21, CONFUSION
	dbw 25, SING
	dbw 33, MEAN_LOOK
	dbw 37, PSYCHIC_M
	dbw 45, PERISH_SONG
	dbw 49, BLIZZARD
	db 0 ; no more level-up moves

JynxEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LICK
	dbw 9, LOVELY_KISS
	dbw 13, POWDER_SNOW
	dbw 17, MEDITATE
	dbw 21, HAIL
	dbw 23, ICE_SHARD
	dbw 25, ICE_PUNCH
	dbw 30, PSYBEAM
	dbw 35, MEAN_LOOK
	dbw 41, BODY_SLAM
	dbw 46, PSYCHIC_M
	dbw 51, PERISH_SONG
	dbw 57, BLIZZARD
	db 0 ; no more level-up moves


ElekidEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, ELECTABUZZ
	db 0 ; no more evolutions
	dbw 1, QUICK_ATTACK
	dbw 1, LEER
	dbw 9, THUNDERPUNCH
	dbw 17, LIGHT_SCREEN
	dbw 25, SWIFT
	dbw 33, SCREECH
	dbw 41, THUNDERBOLT
	dbw 49, THUNDER
	db 0 ; no more level-up moves

ElectabuzzEvosAttacks:
	dbww EVOLVE_ITEM, THUNDERSTONE, ELECTIVIRE
	db 0 ; no more evolutions
	dbw 1, QUICK_ATTACK
	dbw 1, LEER
	dbw 9, THUNDERPUNCH
	dbw 13, KARATE_CHOP
	dbw 17, LIGHT_SCREEN
	dbw 21, BARRIER
	dbw 25, SWIFT
	dbw 30, ROLLING_KICK
	dbw 36, SCREECH
	dbw 42, MEDITATE
	dbw 47, THUNDERBOLT
	dbw 52, CROSS_CHOP
	dbw 58, THUNDER
	db 0 ; no more level-up moves

ElectivireEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, QUICK_ATTACK
	dbw 1, LEER
	dbw 9, THUNDERPUNCH
	dbw 17, LIGHT_SCREEN
	dbw 25, SWIFT
	dbw 33, SCREECH
	dbw 41, THUNDERBOLT
	dbw 49, CROSS_CHOP
	dbw 57, THUNDER
	db 0 ; no more level-up moves


MagbyEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, MAGMAR
	db 0 ; no more evolutions
	dbw 1, EMBER
	dbw 7, LEER
	dbw 13, SLUDGE
	dbw 19, FIRE_PUNCH
	dbw 25, SMOKESCREEN
	dbw 31, FLAMETHROWER
	dbw 37, SUNNY_DAY
	dbw 43, FIRE_BLAST
	dbw 49, CONFUSE_RAY
	db 0 ; no more level-up moves

MagmarEvosAttacks:
	dbww EVOLVE_ITEM, FIRE_STONE, MAGMORTAR
	db 0 ; no more evolutions
	dbw 1, EMBER
	dbw 7, LEER
	dbw 13, FIRE_SPIN
	dbw 16, KARATE_CHOP
	dbw 19, FIRE_PUNCH
	dbw 22, MEGA_PUNCH
	dbw 25, SMOKESCREEN
	dbw 29, BARRIER
	dbw 33, SUNNY_DAY
	dbw 37, SCREECH
	dbw 41, FLAMETHROWER
	dbw 45, CROSS_CHOP
	dbw 49, CONFUSE_RAY
	dbw 53, WILL_O_WISP
	dbw 57, FIRE_BLAST
	db 0 ; no more level-up moves

MagmortarEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, EMBER
	dbw 7, LEER
	dbw 13, SLUDGE
	dbw 19, FIRE_PUNCH
	dbw 25, SMOKESCREEN
	dbw 33, FLAMETHROWER
	dbw 41, SUNNY_DAY
	dbw 49, CROSS_CHOP
	dbw 57, FIRE_BLAST
	db 0 ; no more level-up moves


PinsirEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, FURY_STRIKES
	dbw 7, FOCUS_ENERGY
	dbw 13, BIND
	dbw 16, CUT
	dbw 19, SEISMIC_TOSS
	dbw 22, FURY_STRIKES
	dbw 25, HARDEN
	dbw 28, FLAIL
	dbw 31, TWINEEDLE
	dbw 34, X_SCISSOR
	dbw 37, SUBMISSION
	dbw 43, SWORDS_DANCE
	db 0 ; no more level-up moves


TaurosEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, LEER
	dbw 5, RAGE
	dbw 8, HEADBUTT
	dbw 11, SCARY_FACE
	dbw 14, QUICK_ATTACK
	dbw 21, REST
	dbw 25, PURSUIT
	dbw 29, SWAGGER
	dbw 33, THRASH
	dbw 38, TAKE_DOWN
	dbw 43, SKULL_BASH
	dbw 48, BODY_SLAM
	dbw 54, CRUNCH
	dbw 60, DOUBLE_EDGE
	db 0 ; no more level-up moves


MagikarpEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, GYARADOS
	db 0 ; no more evolutions
	dbw 1, SPLASH
	dbw 5, BUBBLE
	dbw 15, SCRATCH
	dbw 25, REVERSAL
	dbw 30, FLAIL
	db 0 ; no more level-up moves

GyaradosEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, BITE
	dbw 1, SPLASH
	dbw 5, BUBBLE
	dbw 15, SCRATCH
	dbw 19, BITE
	dbw 25, DRAGON_RAGE
	dbw 30, THRASH
	dbw 35, TWISTER
	dbw 40, HYDRO_PUMP
	dbw 45, RAIN_DANCE
	dbw 50, HYPER_BEAM
	db 0 ; no more level-up moves


LaprasEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 1, GROWL
	dbw 1, SING
	dbw 8, MIST
	dbw 15, BODY_SLAM
	dbw 22, CONFUSE_RAY
	dbw 26, AURORA_BEAM
	dbw 29, SURF
	dbw 33, PERISH_SONG
	dbw 36, FORESIGHT
	dbw 43, ICE_BEAM
	dbw 50, RAIN_DANCE
	dbw 53, SAFEGUARD
	dbw 57, SUDDEN_CHILL
	dbw 61, HYDRO_PUMP
	db 0 ; no more level-up moves


DittoEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, TRANSFORM
	db 0 ; no more level-up moves


EeveeEvosAttacks:
	; Location entries come first so they win over Espeon/Umbreon.
	db   EVOLVE_LOCATION
	map_id ILEX_FOREST
	dbbw EVOLVE_LEVEL, 1, LEAFEON
	db   EVOLVE_LOCATION
	map_id ICE_PATH_B3F
	dbbw EVOLVE_LEVEL, 1, GLACEON
	dbww EVOLVE_ITEM, THUNDERSTONE, JOLTEON
	dbww EVOLVE_ITEM, WATER_STONE, VAPOREON
	dbww EVOLVE_ITEM, FIRE_STONE, FLAREON
	dbbw EVOLVE_HAPPINESS, TR_MORNDAY, ESPEON
	dbbw EVOLVE_HAPPINESS, TR_EVENITE, UMBREON
	dbww EVOLVE_ITEM, SUN_STONE, SYLVEON
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 8, MUD_SLAP
	dbw 12, GROWL
	dbw 16, GROWTH
	dbw 20, FLAIL
	dbw 23, QUICK_ATTACK
	dbw 27, CHARM
	dbw 30, BITE
	dbw 33, BELLY_DRUM
	dbw 36, BATON_PASS
	dbw 42, TAKE_DOWN
	db 0 ; no more level-up moves

VaporeonEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, WATER_GUN
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 8, MUD_SLAP
	dbw 16, WATER_GUN
	dbw 20, FLAIL
	dbw 23, QUICK_ATTACK
	dbw 27, CHARM
	dbw 30, BITE
	dbw 33, SURF
	dbw 36, AURORA_BEAM
	dbw 42, HAZE
	dbw 47, BARRIER
	dbw 52, HYDRO_PUMP
	db 0 ; no more level-up moves

JolteonEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, THUNDERSHOCK
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 8, MUD_SLAP
	dbw 16, THUNDERSHOCK
	dbw 20, FLAIL
	dbw 23, QUICK_ATTACK
	dbw 27, CHARM
	dbw 30, DOUBLE_KICK
	dbw 33, THUNDERBOLT
	dbw 36, PIN_MISSILE
	dbw 42, THUNDER_WAVE
	dbw 47, AGILITY
	dbw 52, THUNDER
	db 0 ; no more level-up moves

FlareonEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, EMBER
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 8, MUD_SLAP
	dbw 16, EMBER
	dbw 20, FLAIL
	dbw 23, QUICK_ATTACK
	dbw 27, CHARM
	dbw 30, BITE
	dbw 33, FLAMETHROWER
	dbw 36, FIRE_SPIN
	dbw 39, THIEF
	dbw 42, WILL_O_WISP
	dbw 45, FLARE_BLITZ
	dbw 47, DOUBLE_KICK
	dbw 52, FIRE_BLAST
	db 0 ; no more level-up moves

EspeonEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, CONFUSION
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 8, MUD_SLAP
	dbw 16, CONFUSION
	dbw 20, FLAIL
	dbw 23, QUICK_ATTACK
	dbw 27, CHARM
	dbw 30, SWIFT
	dbw 33, PSYBEAM
	dbw 36, TRI_ATTACK
	dbw 42, PSYCH_UP
	dbw 47, PSYCHIC_M
	dbw 52, MORNING_SUN
	db 0 ; no more level-up moves

UmbreonEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, PURSUIT
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 8, MUD_SLAP
	dbw 16, PURSUIT
	dbw 20, FLAIL
	dbw 23, QUICK_ATTACK
	dbw 27, CHARM
	dbw 31, FAINT_ATTACK
	dbw 35, CONFUSE_RAY
	dbw 39, MOONBLAST
	dbw 43, MEAN_LOOK
	dbw 47, SHADOW_CLAW
	dbw 51, SCREECH
	dbw 55, DARK_PULSE
	dbw 59, MOONLIGHT
	db 0 ; no more level-up moves

LeafeonEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, RAZOR_LEAF
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 9, MUD_SLAP
	dbw 17, RAZOR_LEAF
	dbw 25, SWIFT
	dbw 33, LEECH_SEED
	dbw 41, GIGA_DRAIN
	dbw 44, SEED_BOMB
	dbw 49, SYNTHESIS
	dbw 57, SOLARBEAM
	db 0 ; no more level-up moves

GlaceonEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, ICY_WIND
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 9, ICY_WIND
	dbw 17, BITE
	dbw 25, AURORA_BEAM
	dbw 33, DOUBLE_TEAM
	dbw 41, ICE_BEAM
	dbw 49, BARRIER
	dbw 57, BLIZZARD
	db 0 ; no more level-up moves

SylveonEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, DISARM_VOICE
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 9, MUD_SLAP
	dbw 17, SWIFT
	dbw 25, QUICK_ATTACK
	dbw 33, PSYCH_UP
	dbw 41, PSYCHIC_M
	dbw 49, BARRIER
	dbw 57, MOONBLAST
	db 0 ; no more level-up moves


PorygonEvosAttacks:
	dbww EVOLVE_ITEM, UP_GRADE, PORYGON2
	db 0 ; no more evolutions
	dbw 1, CONVERSION2
	dbw 1, SCRATCH
	dbw 1, CONVERSION
	dbw 9, AGILITY
	dbw 12, PSYBEAM
	dbw 20, RECOVER
	dbw 24, HEADBUTT
	dbw 32, LOCK_ON
	dbw 36, TRI_ATTACK
	dbw 44, ZAP_CANNON
	db 0 ; no more level-up moves

Porygon2EvosAttacks:
	dbww EVOLVE_ITEM, DUBIOUS_DISC, PORYGON_Z
	db 0 ; no more evolutions
	dbw 1, CONVERSION2
	dbw 1, SCRATCH
	dbw 1, CONVERSION
	dbw 9, AGILITY
	dbw 12, PSYBEAM
	dbw 20, RECOVER
	dbw 24, TRI_ATTACK
	dbw 28, LOCK_ON
	dbw 32, ZAP_CANNON
	dbw 36, DEFENSE_CURL
	dbw 45, DARK_PULSE
	dbw 60, FLASH_CANNON
	db 0 ; no more level-up moves

PorygonZEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, PSYBEAM
	dbw 9, AGILITY
	dbw 17, TRI_ATTACK
	dbw 25, RECOVER
	dbw 33, THUNDER
	dbw 41, PSYCHIC_M
	dbw 45, DARK_PULSE
	dbw 49, DOUBLE_TEAM
	dbw 57, FLASH_CANNON
	dbw 65, HYPER_BEAM
	db 0 ; no more level-up moves


OmanyteEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, OMASTAR
	db 0 ; no more evolutions
	dbw 1, CONSTRICT
	dbw 1, HARDEN
	dbw 13, BITE
	dbw 19, WATER_GUN
	dbw 23, AURORA_BEAM
	dbw 27, BUBBLEBEAM
	dbw 31, LEER
	dbw 34, SLAM
	dbw 37, PROTECT
	dbw 40, POWER_GEM
	dbw 43, SUPERSONIC
	dbw 49, ANCIENTPOWER
	dbw 52, HAZE
	dbw 55, HYDRO_PUMP
	db 0 ; no more level-up moves

OmastarEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SPIKE_CANNON
	dbw 1, CONSTRICT
	dbw 1, HARDEN
	dbw 13, BITE
	dbw 19, WATER_GUN
	dbw 23, AURORA_BEAM
	dbw 27, BUBBLEBEAM
	dbw 31, LEER
	dbw 34, SLAM
	dbw 37, PROTECT
	dbw 39, SPIKE_CANNON
	dbw 44, POWER_GEM
	dbw 47, SUPERSONIC
	dbw 54, ANCIENTPOWER
	dbw 60, HAZE
	dbw 65, HYDRO_PUMP
	db 0 ; no more level-up moves


KabutoEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, KABUTOPS
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, HARDEN
	dbw 10, ABSORB
	dbw 14, BUBBLEBEAM
	dbw 19, LEER
	dbw 24, AURORA_BEAM
	dbw 28, MUD_SLAP
	dbw 32, RAPID_SPIN
	dbw 37, ENDURE
	dbw 42, DIG
	dbw 46, MEGA_DRAIN
	dbw 50, FLAIL
	dbw 55, ANCIENTPOWER
	db 0 ; no more level-up moves

KabutopsEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SLASH
	dbw 1, SCRATCH
	dbw 1, HARDEN
	dbw 10, ABSORB
	dbw 14, BUBBLEBEAM
	dbw 19, LEER
	dbw 24, AURORA_BEAM
	dbw 28, MUD_SLAP
	dbw 32, RAPID_SPIN
	dbw 37, ENDURE
	dbw 39, SLASH
	dbw 40, WATERFALL
	dbw 45, DIG
	dbw 51, MEGA_DRAIN
	dbw 58, FLAIL
	dbw 65, ANCIENTPOWER
	db 0 ; no more level-up moves


AerodactylEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WING_ATTACK
	dbw 8, AGILITY
	dbw 12, STEEL_WING
	dbw 15, BITE
	dbw 19, PURSUIT
	dbw 22, SUPERSONIC
	dbw 25, FORESIGHT
	dbw 29, ANCIENTPOWER
	dbw 33, ROCK_SLIDE
	dbw 36, SCARY_FACE
	dbw 43, TAKE_DOWN
	dbw 50, HYPER_BEAM
	db 0 ; no more level-up moves


SnorlaxEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 8, AMNESIA
	dbw 15, DEFENSE_CURL
	dbw 22, BELLY_DRUM
	dbw 29, HEADBUTT
	dbw 36, METRONOME
	dbw 36, REST
	dbw 40, LICK
	dbw 43, BODY_SLAM
	dbw 50, ROLLOUT
	dbw 57, HYPER_BEAM
	db 0 ; no more level-up moves


DratiniEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, DRAGONAIR
	db 0 ; no more evolutions
	dbw 1, WRAP
	dbw 1, LEER
	dbw 8, THUNDER_WAVE
	dbw 15, TWISTER
	dbw 18, SUPERSONIC
	dbw 22, DRAGON_RAGE
	dbw 25, LIGHT_SCREEN
	dbw 29, SLAM
	dbw 33, MIST
	dbw 33, HAZE
	dbw 36, AGILITY
	dbw 40, DRAGON_CLAW
	dbw 43, SAFEGUARD
	dbw 50, OUTRAGE
	dbw 57, HYPER_BEAM
	db 0 ; no more level-up moves

DragonairEvosAttacks:
;	PLANNED: db EVOLVE_REGION, ORANGE_REGION
;	PLANNED: dbbw EVOLVE_LEVEL, 55, DRAGONITE_ORANGE
	db   EVOLVE_REGION, KANTO_REGION
	dbbw EVOLVE_LEVEL, 55, DRAGONITE_KANTO
	dbbw EVOLVE_LEVEL, 55, DRAGONITE ; ungated fallback: every other region
	db 0 ; no more evolutions
	dbw 1, WRAP
	dbw 1, LEER
	dbw 8, THUNDER_WAVE
	dbw 15, TWISTER
	dbw 18, SUPERSONIC
	dbw 22, DRAGON_RAGE
	dbw 25, LIGHT_SCREEN
	dbw 29, SLAM
	dbw 34, MIST
	dbw 34, HAZE
	dbw 38, AGILITY
	dbw 42, DRAGON_CLAW
	dbw 47, SAFEGUARD
	dbw 56, OUTRAGE
	dbw 65, HYPER_BEAM
	db 0 ; no more level-up moves

DragoniteEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, WING_ATTACK
	dbw 1, WRAP
	dbw 1, LEER
	dbw 8, THUNDER_WAVE
	dbw 15, TWISTER
	dbw 18, SUPERSONIC
	dbw 22, DRAGON_RAGE
	dbw 25, LIGHT_SCREEN
	dbw 29, SLAM
	dbw 34, MIST
	dbw 34, HAZE
	dbw 38, AGILITY
	dbw 42, DRAGON_CLAW
	dbw 47, SAFEGUARD
	dbw 54, WING_ATTACK
	dbw 61, OUTRAGE
	dbw 75, HYPER_BEAM
	db 0 ; no more level-up moves

DragoniteKantoEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, WING_ATTACK
	dbw 1, WRAP
	dbw 1, LEER
	dbw 8, THUNDER_WAVE
	dbw 15, TWISTER
	dbw 18, SUPERSONIC
	dbw 22, DRAGON_RAGE
	dbw 25, LIGHT_SCREEN
	dbw 29, SLAM
	dbw 34, MIST
	dbw 34, HAZE
	dbw 38, AGILITY
	dbw 42, DRAGON_CLAW
	dbw 47, SAFEGUARD
	dbw 54, WING_ATTACK
	dbw 61, OUTRAGE
	dbw 75, HYPER_BEAM
	db 0 ; no more level-up moves

; PLANNED: DRAGONITE_ORANGE
;DragoniteOrangeEvosAttacks:
;	db 0 ; no more evolutions
;	db 0 ; no more level-up moves


ChikoritaEvosAttacks:
	dbbw EVOLVE_LEVEL, 18, BAYLEEF
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 6, RAZOR_LEAF
	dbw 10, CONSTRICT
	dbw 13, REFLECT
	dbw 13, LIGHT_SCREEN
	dbw 16, SYNTHESIS
	dbw 19, POISONPOWDER
	dbw 22, FLAIL
	dbw 25, ANCIENTPOWER
	dbw 28, LEECH_SEED
	dbw 31, GROWTH
	dbw 34, BODY_SLAM
	dbw 37, SAFEGUARD
	dbw 40, SEED_BOMB
	dbw 43, COUNTER
	dbw 46, SWORDS_DANCE
	dbw 50, SOLARBEAM
	db 0 ; no more level-up moves

BayleefEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, MEGANIUM
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 6, RAZOR_LEAF
	dbw 10, CONSTRICT
	dbw 13, REFLECT
	dbw 13, LIGHT_SCREEN
	dbw 16, SYNTHESIS
	dbw 20, POISONPOWDER
	dbw 23, FLAIL
	dbw 27, ANCIENTPOWER
	dbw 31, LEECH_SEED
	dbw 35, GROWTH
	dbw 39, BODY_SLAM
	dbw 43, SAFEGUARD
	dbw 47, SEED_BOMB
	dbw 51, COUNTER
	dbw 55, SWORDS_DANCE
	dbw 59, SOLARBEAM
	db 0 ; no more level-up moves

MeganiumEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, PETAL_DANCE
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 6, RAZOR_LEAF
	dbw 10, CONSTRICT
	dbw 13, REFLECT
	dbw 13, LIGHT_SCREEN
	dbw 16, SYNTHESIS
	dbw 20, POISONPOWDER
	dbw 23, FLAIL
	dbw 27, ANCIENTPOWER
	dbw 31, LEECH_SEED
	dbw 35, GROWTH
	dbw 40, BODY_SLAM
	dbw 44, SAFEGUARD
	dbw 49, SEED_BOMB
	dbw 55, COUNTER
	dbw 61, SWORDS_DANCE
	dbw 67, SOLARBEAM
	db 0 ; no more level-up moves


CyndaquilEvosAttacks:
	dbbw EVOLVE_LEVEL, 18, QUILAVA
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 6, EMBER
	dbw 9, FIRE_SPIN
	dbw 12, SMOKESCREEN
	dbw 16, REVERSAL
	dbw 19, QUICK_ATTACK
	dbw 23, FLAME_WHEEL
	dbw 27, FORESIGHT
	dbw 31, THRASH
	dbw 36, SWIFT
	dbw 41, SUBMISSION
	dbw 46, FLAMETHROWER
	dbw 50, FIRE_BLAST
	db 0 ; no more level-up moves

QuilavaEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, TYPHLOSION
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 6, EMBER
	dbw 9, FIRE_SPIN
	dbw 12, SMOKESCREEN
	dbw 17, REVERSAL
	dbw 21, QUICK_ATTACK
	dbw 26, FLAME_WHEEL
	dbw 31, FORESIGHT
	dbw 37, THRASH
	dbw 42, SWIFT
	dbw 48, SUBMISSION
	dbw 54, FLAMETHROWER
	dbw 60, FIRE_BLAST
	db 0 ; no more level-up moves

TyphlosionEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, KARATE_CHOP
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 6, EMBER
	dbw 9, FIRE_SPIN
	dbw 12, SMOKESCREEN
	dbw 17, REVERSAL
	dbw 21, QUICK_ATTACK
	dbw 26, FLAME_WHEEL
	dbw 31, FORESIGHT
	dbw 35, KARATE_CHOP
	dbw 38, THRASH
	dbw 45, SWIFT
	dbw 53, SUBMISSION
	dbw 60, FLAMETHROWER
	dbw 68, FIRE_BLAST
	db 0 ; no more level-up moves


TotodileEvosAttacks:
	dbbw EVOLVE_LEVEL, 18, CROCONAW
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 6, WATER_GUN
	dbw 10, RAZOR_WIND
	dbw 13, RAGE
	dbw 17, ANCIENTPOWER
	dbw 20, BITE
	dbw 23, SCARY_FACE
	dbw 27, THRASH
	dbw 30, WATERFALL
	dbw 33, CRUNCH
	dbw 36, SLASH
	dbw 40, ROCK_SLIDE
	dbw 43, SCREECH
	dbw 47, CRABHAMMER
	dbw 52, HYDRO_PUMP
	db 0 ; no more level-up moves

CroconawEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, FERALIGATR
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 6, WATER_GUN
	dbw 10, RAZOR_WIND
	dbw 13, RAGE
	dbw 17, ANCIENTPOWER
	dbw 21, BITE
	dbw 24, SCARY_FACE
	dbw 28, THRASH
	dbw 32, WATERFALL
	dbw 36, CRUNCH
	dbw 40, SLASH
	dbw 44, ROCK_SLIDE
	dbw 48, SCREECH
	dbw 53, CRABHAMMER
	dbw 58, HYDRO_PUMP
	db 0 ; no more level-up moves

FeraligatrEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, CRUNCH
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 6, WATER_GUN
	dbw 10, RAZOR_WIND
	dbw 13, RAGE
	dbw 17, ANCIENTPOWER
	dbw 21, BITE
	dbw 24, SCARY_FACE
	dbw 29, THRASH
	dbw 34, WATERFALL
	dbw 38, CRUNCH
	dbw 42, SLASH
	dbw 47, ROCK_SLIDE
	dbw 52, SCREECH
	dbw 57, CRABHAMMER
	dbw 62, HYDRO_PUMP
	db 0 ; no more level-up moves


SentretEvosAttacks:
	dbbw EVOLVE_LEVEL, 15, FURRET
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, DEFENSE_CURL
	dbw 8, PURSUIT
	dbw 11, QUICK_ATTACK
	dbw 14, REVERSAL
	dbw 17, FURY_STRIKES
	dbw 21, FOCUS_ENERGY
	dbw 25, SLAM
	dbw 29, SLASH
	dbw 33, REST
	dbw 37, DOUBLE_EDGE
	dbw 41, AMNESIA
	db 0 ; no more level-up moves

FurretEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, AGILITY
	dbw 1, SCRATCH
	dbw 5, DEFENSE_CURL
	dbw 8, PURSUIT
	dbw 11, QUICK_ATTACK
	dbw 14, REVERSAL
	dbw 14, AGILITY
	dbw 18, FURY_STRIKES
	dbw 23, FOCUS_ENERGY
	dbw 28, SLAM
	dbw 33, SLASH
	dbw 38, REST
	dbw 43, DOUBLE_EDGE
	dbw 48, AMNESIA
	db 0 ; no more level-up moves


HoothootEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, NOCTOWL
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 5, GUST
	dbw 8, FORESIGHT
	dbw 11, PECK
	dbw 14, SUPERSONIC
	dbw 17, CONFUSION
	dbw 20, ROAR
	dbw 23, WING_ATTACK
	dbw 26, HYPNOSIS
	dbw 29, FAINT_ATTACK
	dbw 32, REFLECT
	dbw 35, AIR_SLASH
	dbw 38, MIRROR_MOVE
	dbw 41, TAKE_DOWN
	dbw 47, DRILL_PECK
	dbw 50, DREAM_EATER
	db 0 ; no more level-up moves

NoctowlEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 5, GUST
	dbw 8, FORESIGHT
	dbw 11, PECK
	dbw 14, SUPERSONIC
	dbw 17, CONFUSION
	dbw 21, ROAR
	dbw 25, WING_ATTACK
	dbw 29, HYPNOSIS
	dbw 33, FAINT_ATTACK
	dbw 37, REFLECT
	dbw 41, AIR_SLASH
	dbw 45, MIRROR_MOVE
	dbw 49, TAKE_DOWN
	dbw 58, DRILL_PECK
	dbw 63, DREAM_EATER
	db 0 ; no more level-up moves


LedybaEvosAttacks:
	dbbw EVOLVE_LEVEL, 18, LEDIAN
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, SUPERSONIC
	dbw 8, LEECH_LIFE
	dbw 11, COMET_PUNCH
	dbw 14, LIGHT_SCREEN
	dbw 17, SWIFT
	dbw 20, REFLECT
	dbw 23, PSYBEAM
	dbw 26, SAFEGUARD
	dbw 32, BATON_PASS
	dbw 35, MOONBLAST
	dbw 38, AGILITY
	dbw 41, BUG_BUZZ
	dbw 45, DOUBLE_EDGE
	db 0 ; no more level-up moves

LedianEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 5, SUPERSONIC
	dbw 8, LEECH_LIFE
	dbw 11, COMET_PUNCH
	dbw 15, LIGHT_SCREEN
	dbw 19, SWIFT
	dbw 23, REFLECT
	dbw 27, PSYBEAM
	dbw 31, SAFEGUARD
	dbw 39, BATON_PASS
	dbw 43, MOONBLAST
	dbw 47, AGILITY
	dbw 51, BUG_BUZZ
	dbw 58, DOUBLE_EDGE
	db 0 ; no more level-up moves


SpinarakEvosAttacks:
	dbbw EVOLVE_LEVEL, 22, ARIADOS
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 1, STRING_SHOT
	dbw 5, CONSTRICT
	dbw 8, SCARY_FACE
	dbw 11, PURSUIT
	dbw 14, DISABLE
	dbw 17, NIGHT_SHADE
	dbw 20, SONICBOOM
	dbw 23, LEECH_LIFE
	dbw 26, BATON_PASS
	dbw 29, FURY_STRIKES
	dbw 32, TWINEEDLE
	dbw 35, MEAN_LOOK
	dbw 38, PSYBEAM
	dbw 41, X_SCISSOR
	dbw 45, AGILITY
	dbw 49, PSYCHIC_M
	db 0 ; no more level-up moves

AriadosEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, DIG
	dbw 1, POISON_STING
	dbw 1, STRING_SHOT
	dbw 5, CONSTRICT
	dbw 8, SCARY_FACE
	dbw 11, PURSUIT
	dbw 14, DISABLE
	dbw 17, NIGHT_SHADE
	dbw 20, SONICBOOM
	dbw 21, DIG
	dbw 24, LEECH_LIFE
	dbw 27, BATON_PASS
	dbw 30, FURY_STRIKES
	dbw 34, TWINEEDLE
	dbw 37, MEAN_LOOK
	dbw 41, PSYBEAM
	dbw 44, X_SCISSOR
	dbw 48, AGILITY
	dbw 53, PSYCHIC_M
	db 0 ; no more level-up moves


ChinchouEvosAttacks:
	dbbw EVOLVE_LEVEL, 27, LANTURN
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 1, SUPERSONIC
	dbw 6, FLAIL
	dbw 9, THUNDER_WAVE
	dbw 12, WATER_GUN
	dbw 17, MUD_SLAP
	dbw 20, SPARK
	dbw 23, TAKE_DOWN
	dbw 28, BUBBLEBEAM
	dbw 31, CONFUSE_RAY
	dbw 34, THUNDERBOLT
	dbw 39, AURORA_BEAM
	dbw 42, SCREECH
	dbw 45, HYDRO_PUMP
	dbw 48, THUNDER
	db 0 ; no more level-up moves

LanturnEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 1, SUPERSONIC
	dbw 6, FLAIL
	dbw 9, THUNDER_WAVE
	dbw 12, WATER_GUN
	dbw 17, MUD_SLAP
	dbw 20, SPARK
	dbw 23, TAKE_DOWN
	dbw 30, BUBBLEBEAM
	dbw 35, CONFUSE_RAY
	dbw 40, THUNDERBOLT
	dbw 47, AURORA_BEAM
	dbw 52, SCREECH
	dbw 57, HYDRO_PUMP
	dbw 62, THUNDER
	db 0 ; no more level-up moves


TogepiEvosAttacks:
	dbbw EVOLVE_HAPPINESS, TR_ANYTIME, TOGETIC
	db 0 ; no more evolutions
	dbw 1, CHARM
	dbw 1, FURY_STRIKES
	dbw 4, METRONOME
	dbw 6, GUST
	dbw 9, MOONLIGHT
	dbw 11, DISARM_VOICE
	dbw 14, SWEET_KISS
	dbw 17, POWDER_SNOW
	dbw 20, DISABLE
	dbw 23, SWIFT
	dbw 26, ENCORE
	dbw 28, AIR_SLASH
	dbw 31, SAFEGUARD
	dbw 34, GIGA_DRAIN
	dbw 37, MIMIC
	dbw 42, GROWTH
	dbw 44, MOONBLAST
	dbw 45, MINIMIZE
	db 0 ; no more level-up moves

TogeticEvosAttacks:
	dbww EVOLVE_ITEM, SUN_STONE, TOGEKISS
	db 0 ; no more evolutions
	dbw 1, FURY_STRIKES
	dbw 1, CHARM
	dbw 4, GUST
	dbw 7, METRONOME
	dbw 10, DISARM_VOICE
	dbw 13, MOONLIGHT
	dbw 17, ANCIENTPOWER
	dbw 20, SWEET_KISS
	dbw 24, HEADBUTT
	dbw 26, SWIFT
	dbw 28, ENCORE
	dbw 32, AIR_SLASH
	dbw 36, SAFEGUARD
	dbw 44, GROWTH
	dbw 48, GIGA_DRAIN
	dbw 52, MOONBLAST
	dbw 56, DOUBLE_EDGE
	db 0 ; no more level-up moves

TogekissEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, AIR_SLASH
	dbw 1, FURY_STRIKES
	dbw 1, GROWL
	dbw 9, ENCORE
	dbw 16, SWIFT
	dbw 23, SAFEGUARD
	dbw 30, ANCIENTPOWER
	dbw 37, AIR_SLASH
	dbw 51, EXTREMESPEED
	dbw 55, MOONBLAST
	dbw 60, HYPER_BEAM
	db 0 ; no more level-up moves


NatuEvosAttacks:
	dbbw EVOLVE_LEVEL, 25, XATU
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, PECK
	dbw 5, QUICK_ATTACK
	dbw 9, NIGHT_SHADE
	dbw 13, TELEPORT
	dbw 17, FAINT_ATTACK
	dbw 25, CONFUSE_RAY
	dbw 29, STEEL_WING
	dbw 33, HAZE
	dbw 37, AIR_SLASH
	dbw 41, DRILL_PECK
	dbw 45, PSYCHIC_M
	db 0 ; no more level-up moves

XatuEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, PSYBEAM
	dbw 1, LEER
	dbw 1, PECK
	dbw 5, QUICK_ATTACK
	dbw 9, NIGHT_SHADE
	dbw 13, TELEPORT
	dbw 17, FAINT_ATTACK
	dbw 21, CONFUSE_RAY
	dbw 32, HAZE
	dbw 38, STEEL_WING
	dbw 44, AIR_SLASH
	dbw 52, DRILL_PECK
	dbw 60, PSYCHIC_M
	db 0 ; no more level-up moves


MareepEvosAttacks:
	dbbw EVOLVE_LEVEL, 15, FLAAFFY
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 5, THUNDERSHOCK
	dbw 9, SCREECH
	dbw 13, THUNDER_WAVE
	dbw 16, SPARK
	dbw 21, CONFUSE_RAY
	dbw 25, SAFEGUARD
	dbw 33, BODY_SLAM
	dbw 37, THUNDERBOLT
	dbw 42, LIGHT_SCREEN
	dbw 42, REFLECT
	dbw 47, POWER_GEM
	dbw 52, ZAP_CANNON
	dbw 57, THUNDER
	db 0 ; no more level-up moves

FlaaffyEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, AMPHAROS
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 5, THUNDERSHOCK
	dbw 9, SCREECH
	dbw 12, THUNDER_WAVE
	dbw 18, SPARK
	dbw 22, CONFUSE_RAY
	dbw 26, SAFEGUARD
	dbw 35, BODY_SLAM
	dbw 41, THUNDERBOLT
	dbw 46, LIGHT_SCREEN
	dbw 46, REFLECT
	dbw 52, POWER_GEM
	dbw 57, ZAP_CANNON
	dbw 62, THUNDER
	db 0 ; no more level-up moves

AmpharosEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, THUNDERPUNCH
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 5, THUNDERSHOCK
	dbw 9, SCREECH
	dbw 12, THUNDER_WAVE
	dbw 18, SPARK
	dbw 22, CONFUSE_RAY
	dbw 25, SAFEGUARD
	dbw 29, THUNDERPUNCH
	dbw 37, BODY_SLAM
	dbw 44, THUNDERBOLT
	dbw 51, LIGHT_SCREEN
	dbw 51, REFLECT
	dbw 57, POWER_GEM
	dbw 63, ZAP_CANNON
	dbw 70, THUNDER
	db 0 ; no more level-up moves


MarillEvosAttacks:
	dbbw EVOLVE_LEVEL, 18, AZUMARILL
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, DEFENSE_CURL
	dbw 6, LEER
	dbw 8, PRESENT
	dbw 10, WATER_GUN
	dbw 13, AMNESIA
	dbw 15, ROLLOUT
	dbw 17, BELLY_DRUM
	dbw 21, BUBBLEBEAM
	dbw 25, PERISH_SONG
	dbw 28, MEGA_PUNCH
	dbw 36, RAIN_DANCE
	dbw 40, LIGHT_SCREEN
	db 0 ; no more level-up moves

AzumarillEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, DEFENSE_CURL
	dbw 6, LEER
	dbw 8, PRESENT
	dbw 10, WATER_GUN
	dbw 13, AMNESIA
	dbw 15, ROLLOUT
	dbw 17, BELLY_DRUM
	dbw 25, BUBBLEBEAM
	dbw 30, PERISH_SONG
	dbw 36, MEGA_PUNCH
	dbw 48, RAIN_DANCE
	dbw 53, LIGHT_SCREEN
	db 0 ; no more level-up moves


SudowoodoEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, ROCK_THROW
	dbw 1, MIMIC
	dbw 10, FLAIL
	dbw 17, KARATE_CHOP
	dbw 25, ROCK_SLIDE
	dbw 33, COUNTER
	dbw 41, FAINT_ATTACK
	dbw 49, SLAM
	dbw 63, DOUBLE_EDGE
	dbw 70, SELFDESTRUCT
	db 0 ; no more level-up moves


HoppipEvosAttacks:
	dbbw EVOLVE_LEVEL, 18, SKIPLOOM
	db 0 ; no more evolutions
	dbw 1, SPLASH
	dbw 1, ABSORB
	dbw 4, LEER
	dbw 6, SYNTHESIS
	dbw 8, SCRATCH
	dbw 11, POISONPOWDER
	dbw 14, CONFUSION
	dbw 16, STUN_SPORE
	dbw 19, MEGA_DRAIN
	dbw 22, ENCORE
	dbw 25, PAY_DAY
	dbw 28, SPORE
	dbw 31, AIR_SLASH
	dbw 34, LEECH_SEED
	dbw 37, GIGA_DRAIN
	dbw 40, SAFEGUARD
	dbw 43, PETAL_DANCE
	dbw 46, REFLECT
	dbw 49, AMNESIA
	db 0 ; no more level-up moves

SkiploomEvosAttacks:
	dbbw EVOLVE_LEVEL, 27, JUMPLUFF
	db 0 ; no more evolutions
	dbw 1, SPLASH
	dbw 1, ABSORB
	dbw 4, LEER
	dbw 6, SYNTHESIS
	dbw 8, SCRATCH
	dbw 11, POISONPOWDER
	dbw 14, CONFUSION
	dbw 17, STUN_SPORE
	dbw 20, MEGA_DRAIN
	dbw 23, ENCORE
	dbw 27, PAY_DAY
	dbw 31, SPORE
	dbw 35, AIR_SLASH
	dbw 39, LEECH_SEED
	dbw 43, GIGA_DRAIN
	dbw 47, SAFEGUARD
	dbw 51, PETAL_DANCE
	dbw 55, REFLECT
	dbw 59, AMNESIA
	db 0 ; no more level-up moves

JumpluffEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SPLASH
	dbw 1, ABSORB
	dbw 4, LEER
	dbw 6, SYNTHESIS
	dbw 8, SCRATCH
	dbw 11, POISONPOWDER
	dbw 14, CONFUSION
	dbw 17, STUN_SPORE
	dbw 20, MEGA_DRAIN
	dbw 24, ENCORE
	dbw 28, PAY_DAY
	dbw 33, SPORE
	dbw 38, AIR_SLASH
	dbw 43, LEECH_SEED
	dbw 48, GIGA_DRAIN
	dbw 53, SAFEGUARD
	dbw 58, PETAL_DANCE
	dbw 63, REFLECT
	dbw 68, AMNESIA
	db 0 ; no more level-up moves


AipomEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, AMBIPOM
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 3, SCREECH
	dbw 6, MUD_SLAP
	dbw 9, COUNTER
	dbw 12, BATON_PASS
	dbw 16, PURSUIT
	dbw 19, FURY_STRIKES
	dbw 23, SLAM
	dbw 27, SWIFT
	dbw 31, SPITE
	dbw 36, FAINT_ATTACK
	dbw 44, AGILITY
	db 0 ; no more level-up moves

AmbipomEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 10, FURY_STRIKES
	dbw 15, SCREECH
	dbw 22, SLAM
	dbw 38, AGILITY
	dbw 48, BATON_PASS
	dbw 57, SWIFT
	db 0 ; no more level-up moves


SunkernEvosAttacks:
	dbww EVOLVE_ITEM, SUN_STONE, SUNFLORA
	db 0 ; no more evolutions
	dbw 1, ABSORB
	dbw 4, GROWTH
	dbw 10, MEGA_DRAIN
	dbw 19, SUNNY_DAY
	dbw 25, EMBER
	dbw 31, SYNTHESIS
	dbw 38, FIRE_SPIN
	dbw 46, GIGA_DRAIN
	db 0 ; no more level-up moves

SunfloraEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, ABSORB
	dbw 1, SCRATCH
	dbw 4, GROWTH
	dbw 10, RAZOR_LEAF
	dbw 19, SUNNY_DAY
	dbw 25, FLAME_WHEEL
	dbw 31, PETAL_DANCE
	dbw 38, FIRE_PUNCH
	dbw 46, SOLARBEAM
	db 0 ; no more level-up moves


YanmaEvosAttacks:
	dbww EVOLVE_ITEM, LEAF_STONE, YANMEGA
	db 0 ; no more evolutions
	dbw 1, GUST
	dbw 1, FORESIGHT
	dbw 7, QUICK_ATTACK
	dbw 10, LEECH_LIFE
	dbw 13, DOUBLE_TEAM
	dbw 16, SONICBOOM
	dbw 19, ROAR
	dbw 22, REVERSAL
	dbw 25, DETECT
	dbw 28, ANCIENTPOWER
	dbw 31, SUPERSONIC
	dbw 34, WING_ATTACK
	dbw 37, SCREECH
	dbw 40, BUG_BUZZ
	db 0 ; no more level-up moves

YanmegaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GUST
	dbw 1, FORESIGHT
	dbw 9, QUICK_ATTACK
	dbw 17, AIR_SLASH
	dbw 25, DETECT
	dbw 33, ANCIENTPOWER
	dbw 41, BUG_BUZZ
	dbw 49, SCREECH
	dbw 57, SWIFT
	dbw 60, HYPER_BEAM
	db 0 ; no more level-up moves


WooperEvosAttacks:
	dbbw EVOLVE_LEVEL, 20, QUAGSIRE
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 1, LEER
	dbw 7, SLAM
	dbw 12, SAFEGUARD
	dbw 17, BODY_SLAM
	dbw 22, AMNESIA
	dbw 27, WATERFALL
	dbw 31, RAIN_DANCE
	dbw 35, EARTHQUAKE
	dbw 39, MIST
	dbw 43, ANCIENTPOWER
	dbw 47, HAZE
	db 0 ; no more level-up moves

QuagsireEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 1, LEER
	dbw 7, SLAM
	dbw 12, SAFEGUARD
	dbw 17, BODY_SLAM
	dbw 23, AMNESIA
	dbw 29, WATERFALL
	dbw 35, RAIN_DANCE
	dbw 41, EARTHQUAKE
	dbw 47, MIST
	dbw 53, ANCIENTPOWER
	dbw 59, HAZE
	db 0 ; no more level-up moves


MurkrowEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, HONCHKROW
	db 0 ; no more evolutions
	dbw 1, PECK
	dbw 6, QUICK_ATTACK
	dbw 11, PURSUIT
	dbw 16, HAZE
	dbw 21, WING_ATTACK
	dbw 26, NIGHT_SHADE
	dbw 31, FAINT_ATTACK
	dbw 36, DRILL_PECK
	dbw 41, THIEF
	dbw 46, MIRROR_MOVE
	db 0 ; no more level-up moves

HonchkrowEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, PECK
	dbw 1, LEER
	dbw 9, WING_ATTACK
	dbw 17, FAINT_ATTACK
	dbw 25, SWAGGER
	dbw 33, PURSUIT
	dbw 41, MEAN_LOOK
	dbw 45, CRUNCH
	dbw 49, DARK_PULSE
	dbw 65, HYPER_BEAM
	db 0 ; no more level-up moves


MisdreavusEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, MISMAGIUS
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, PSYWAVE
	dbw 6, SPITE
	dbw 9, SCREECH
	dbw 13, CONFUSE_RAY
	dbw 16, DESTINY_BOND
	dbw 19, MEAN_LOOK
	dbw 27, PSYBEAM
	dbw 31, DARK_PULSE
	dbw 35, SHADOW_BALL
	dbw 39, PSYCHIC_M
	dbw 43, PAIN_SPLIT
	dbw 46, PERISH_SONG
	db 0 ; no more level-up moves

MismagiusEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, PSYWAVE
	dbw 9, SPITE
	dbw 15, SCREECH
	dbw 21, DESTINY_BOND
	dbw 27, MEAN_LOOK
	dbw 33, CONFUSION
	dbw 45, PERISH_SONG
	dbw 49, DARK_PULSE
	dbw 53, SHADOW_BALL
	dbw 57, PSYCHIC_M
	db 0 ; no more level-up moves


WobbuffetEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, COUNTER
	dbw 1, MIRROR_COAT
	dbw 1, SAFEGUARD
	dbw 1, DESTINY_BOND
	db 0 ; no more level-up moves


GirafarigEvosAttacks:
	dbbw EVOLVE_LEVEL, 32, FARIGIRAF
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, GROWL
	dbw 5, CONFUSION
	dbw 8, BITE
	dbw 11, AMNESIA
	dbw 14, STOMP
	dbw 17, FAINT_ATTACK
	dbw 21, TAKE_DOWN
	dbw 25, AGILITY
	dbw 33, BATON_PASS
	dbw 38, PSYBEAM
	dbw 43, FORESIGHT
	dbw 48, CRUNCH
	dbw 54, PSYCH_UP
	dbw 60, PSYCHIC_M
	db 0 ; no more level-up moves

FarigirafEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 1, CONFUSION
	dbw 1, BITE
	dbw 9, AMNESIA
	dbw 17, STOMP
	dbw 25, CRUNCH
	dbw 33, BATON_PASS
	dbw 49, PSYCHIC_M
	dbw 57, HYPER_BEAM
	db 0 ; no more level-up moves


PinecoEvosAttacks:
	dbbw EVOLVE_LEVEL, 31, FORRETRESS
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, PROTECT
	dbw 8, SELFDESTRUCT
	dbw 11, PIN_MISSILE
	dbw 15, TAKE_DOWN
	dbw 19, SWIFT
	dbw 22, RAPID_SPIN
	dbw 25, REFLECT
	dbw 29, IRON_HEAD
	dbw 33, FLAIL
	dbw 43, SPIKES
	dbw 50, DOUBLE_EDGE
	db 0 ; no more level-up moves

ForretressEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, PROTECT
	dbw 8, SELFDESTRUCT
	dbw 11, PIN_MISSILE
	dbw 15, TAKE_DOWN
	dbw 19, SWIFT
	dbw 22, RAPID_SPIN
	dbw 25, REFLECT
	dbw 30, IRON_HEAD
	dbw 34, FLAIL
	dbw 49, SPIKES
	dbw 59, DOUBLE_EDGE
	db 0 ; no more level-up moves


DunsparceEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, DUDUNSPARC
	db 0 ; no more evolutions
	dbw 1, RAGE
	dbw 5, DEFENSE_CURL
	dbw 9, MUD_SLAP
	dbw 13, GLARE
	dbw 18, ANCIENTPOWER
	dbw 22, SPITE
	dbw 26, PURSUIT
	dbw 28, BITE
	dbw 30, SCREECH
	dbw 34, ROCK_SLIDE
	dbw 38, TAKE_DOWN
	db 0 ; no more level-up moves

DudunsparceEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, RAGE
	dbw 1, DEFENSE_CURL
	dbw 9, MUD_SLAP
	dbw 17, GLARE
	dbw 25, BITE
	dbw 33, ANCIENTPOWER
	dbw 41, EARTHQUAKE
	dbw 49, COMET_PUNCH
	dbw 57, HYPER_BEAM
	db 0 ; no more level-up moves


GligarEvosAttacks:
	dbww EVOLVE_ITEM, RAZOR_CLAW, GLISCOR
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 6, MUD_SLAP
	dbw 9, RAZOR_WIND
	dbw 13, HARDEN
	dbw 17, METAL_CLAW
	dbw 20, QUICK_ATTACK
	dbw 24, WING_ATTACK
	dbw 28, FAINT_ATTACK
	dbw 32, COUNTER
	dbw 36, SLASH
	dbw 40, SCREECH
	dbw 44, EARTHQUAKE
	db 0 ; no more level-up moves

GliscorEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 1, LEER
	dbw 9, MUD_SLAP
	dbw 17, FURY_CUTTER
	dbw 25, SCARY_FACE
	dbw 33, WING_ATTACK
	dbw 41, EARTHQUAKE
	dbw 49, SLASH
	dbw 55, SWORDS_DANCE
	dbw 65, HYPER_BEAM
	db 0 ; no more level-up moves


SnubbullEvosAttacks:
	dbbw EVOLVE_LEVEL, 23, GRANBULL
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, SCARY_FACE
	dbw 4, FAINT_ATTACK
	dbw 6, LEER
	dbw 8, BITE
	dbw 10, CHARM
	dbw 13, LICK
	dbw 16, HEAL_BELL
	dbw 19, PRESENT
	dbw 22, REFLECT
	dbw 26, CRUNCH
	dbw 30, METRONOME
	dbw 34, MEGA_PUNCH
	dbw 39, ROAR
	dbw 43, TAKE_DOWN
	db 0 ; no more level-up moves

GranbullEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, SCARY_FACE
	dbw 4, FAINT_ATTACK
	dbw 6, LEER
	dbw 8, BITE
	dbw 10, CHARM
	dbw 13, LICK
	dbw 16, HEAL_BELL
	dbw 19, PRESENT
	dbw 22, REFLECT
	dbw 28, CRUNCH
	dbw 33, METRONOME
	dbw 38, MEGA_PUNCH
	dbw 44, ROAR
	dbw 51, TAKE_DOWN
	db 0 ; no more level-up moves


QwilfishEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SPIKES
	dbw 1, SCRATCH
	dbw 1, POISON_STING
	dbw 7, HARDEN
	dbw 11, FLAIL
	dbw 15, MINIMIZE
	dbw 19, WATER_GUN
	dbw 23, HAZE
	dbw 27, PIN_MISSILE
	dbw 31, POISON_JAB
	dbw 35, BUBBLEBEAM
	dbw 39, SUPERSONIC
	dbw 43, WATERFALL
	dbw 46, TAKE_DOWN
	dbw 50, HYDRO_PUMP
	db 0 ; no more level-up moves


ShuckleEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, CONSTRICT
	dbw 1, HARDEN
	dbw 9, WRAP
	dbw 14, ENCORE
	dbw 23, SAFEGUARD
	dbw 37, REST
	dbw 50, SWEET_SCENT
	db 0 ; no more level-up moves


HeracrossEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 6, HEADBUTT
	dbw 12, ENDURE
	dbw 15, FURY_STRIKES
	dbw 19, HARDEN
	dbw 27, COUNTER
	dbw 30, X_SCISSOR
	dbw 31, FLAIL
	dbw 35, TAKE_DOWN
	dbw 40, STRENGTH
	dbw 44, REVERSAL
	dbw 49, CROSS_CHOP
	dbw 54, MEGAHORN
	db 0 ; no more level-up moves


SneaselEvosAttacks:
	dbww EVOLVE_ITEM, RAZOR_CLAW, WEAVILE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 9, QUICK_ATTACK
	dbw 13, BITE
	dbw 17, SCREECH
	dbw 19, ICE_SHARD
	dbw 21, ICY_WIND
	dbw 25, FAINT_ATTACK
	dbw 29, SPITE
	dbw 33, FURY_STRIKES
	dbw 37, ICE_PUNCH
	dbw 41, ICICLE_CRASH
	dbw 45, AGILITY
	dbw 49, SLASH
	dbw 53, REFLECT
	dbw 57, METAL_CLAW
	db 0 ; no more level-up moves

WeavileEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 9, QUICK_ATTACK
	dbw 17, FAINT_ATTACK
	dbw 19, ICE_SHARD
	dbw 25, ICY_WIND
	dbw 33, SLASH
	dbw 41, ICICLE_CRASH
	dbw 49, SCREECH
	dbw 53, CRUNCH
	dbw 57, BLIZZARD
	db 0 ; no more level-up moves


TeddiursaEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, URSARING
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 8, LICK
	dbw 12, FOCUS_ENERGY
	dbw 15, FURY_STRIKES
	dbw 19, SEISMIC_TOSS
	dbw 22, FAINT_ATTACK
	dbw 25, METAL_CLAW
	dbw 29, REST
	dbw 33, TAKE_DOWN
	dbw 36, SLASH
	dbw 40, COUNTER
	dbw 47, CRUNCH
	dbw 50, THRASH
	db 0 ; no more level-up moves

UrsaringEvosAttacks:
	dbww EVOLVE_ITEM, MOON_STONE, URSALUNA
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 8, LICK
	dbw 12, FOCUS_ENERGY
	dbw 15, FURY_STRIKES
	dbw 19, SEISMIC_TOSS
	dbw 22, FAINT_ATTACK
	dbw 25, METAL_CLAW
	dbw 29, REST
	dbw 34, TAKE_DOWN
	dbw 39, SLASH
	dbw 44, COUNTER
	dbw 54, CRUNCH
	dbw 59, THRASH
	db 0 ; no more level-up moves

UrsalunaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 9, SLASH
	dbw 17, REST
	dbw 25, EARTHQUAKE
	dbw 33, CRUNCH
	dbw 41, THRASH
	dbw 49, SWORDS_DANCE
	dbw 57, HYPER_BEAM
	db 0 ; no more level-up moves


SlugmaEvosAttacks:
	dbbw EVOLVE_LEVEL, 38, MAGCARGO
	db 0 ; no more evolutions
	dbw 1, SLUDGE
	dbw 8, EMBER
	dbw 15, ROCK_THROW
	dbw 22, HARDEN
	dbw 29, FLAMETHROWER
	dbw 36, AMNESIA
	dbw 43, ROCK_SLIDE
	dbw 50, BODY_SLAM
	dbw 55, POWER_GEM
	dbw 60, BARRIER
	db 0 ; no more level-up moves

MagcargoEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SLUDGE
	dbw 8, EMBER
	dbw 15, ROCK_THROW
	dbw 22, HARDEN
	dbw 29, FLAMETHROWER
	dbw 36, AMNESIA
	dbw 48, ROCK_SLIDE
	dbw 58, BODY_SLAM
	dbw 64, POWER_GEM
	dbw 70, BARRIER
	db 0 ; no more level-up moves


SwinubEvosAttacks:
	dbbw EVOLVE_LEVEL, 33, PILOSWINE
	db 0 ; no more evolutions
	dbw 1, HEADBUTT
	dbw 10, POWDER_SNOW
	dbw 14, ANCIENTPOWER
	dbw 17, ICE_SHARD
	dbw 19, ENDURE
	dbw 24, BITE
	dbw 28, TAKE_DOWN
	dbw 32, ROCK_SLIDE
	dbw 34, ICY_WIND
	dbw 36, ICICLE_CRASH
	dbw 39, MIST
	dbw 43, EARTHQUAKE
	dbw 47, BLIZZARD
	dbw 51, BODY_SLAM
	dbw 55, AMNESIA
	db 0 ; no more level-up moves

PiloswineEvosAttacks:
	dbww EVOLVE_ITEM, WATER_STONE, MAMOSWINE
	db 0 ; no more evolutions
	dbw 1, HEADBUTT
	dbw 10, POWDER_SNOW
	dbw 14, ANCIENTPOWER
	dbw 17, ICE_SHARD
	dbw 19, ENDURE
	dbw 24, BITE
	dbw 28, TAKE_DOWN
	dbw 32, ROCK_SLIDE
	dbw 36, ICY_WIND
	dbw 40, ICICLE_CRASH
	dbw 44, MIST
	dbw 49, EARTHQUAKE
	dbw 56, BLIZZARD
	dbw 63, BODY_SLAM
	dbw 70, AMNESIA
	db 0 ; no more level-up moves

MamoswineEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, ANCIENTPOWER
	dbw 1, HEADBUTT
	dbw 1, POWDER_SNOW
	dbw 10, MIST
	dbw 15, ICE_SHARD
	dbw 20, ICY_WIND
	dbw 25, ANCIENTPOWER
	dbw 30, ICICLE_CRASH
	dbw 35, FURY_STRIKES
	dbw 42, TAKE_DOWN
	dbw 50, EARTHQUAKE
	dbw 60, BLIZZARD
	dbw 65, ROCK_SLIDE
	db 0 ; no more level-up moves


CorsolaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 7, HARDEN
	dbw 10, BUBBLE
	dbw 13, SCREECH
	dbw 16, BUBBLEBEAM
	dbw 19, SAFEGUARD
	dbw 22, SPIKE_CANNON
	dbw 25, RECOVER
	dbw 28, ROCK_SLIDE
	dbw 31, AMNESIA
	dbw 34, ANCIENTPOWER
	dbw 37, MIST
	dbw 40, MIRROR_COAT
	dbw 44, POWER_GEM
	db 0 ; no more level-up moves

CorsolaKantoEvosAttacks:
	dbbw EVOLVE_LEVEL, 38, CURSOLA
	db 0 ; no more evolutions
	dbw 1, LICK
	dbw 7, HARDEN
	dbw 10, DISABLE
	dbw 13, SPITE
	dbw 16, CONFUSE_RAY
	dbw 19, AMNESIA
	dbw 22, CURSE
	dbw 25, NIGHT_SHADE
	dbw 28, PAIN_SPLIT
	dbw 31, WILL_O_WISP
	dbw 34, ANCIENTPOWER
	dbw 37, SHADOW_BALL
	dbw 40, MIRROR_COAT
	dbw 44, POWER_GEM
	db 0 ; no more level-up moves

CursolaEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, HYPNOSIS
	dbw 1, LICK
	dbw 1, HARDEN
	dbw 1, DISABLE
	dbw 1, SPITE
	dbw 16, CONFUSE_RAY
	dbw 19, AMNESIA
	dbw 22, CURSE
	dbw 25, NIGHT_SHADE
	dbw 28, PAIN_SPLIT
	dbw 31, WILL_O_WISP
	dbw 34, ANCIENTPOWER
	dbw 37, SHADOW_BALL
	dbw 42, MIRROR_COAT
	dbw 48, POWER_GEM
	dbw 54, PERISH_SONG
	db 0 ; no more level-up moves


RemoraidEvosAttacks:
	dbbw EVOLVE_LEVEL, 25, OCTILLERY
	db 0 ; no more evolutions
	dbw 1, WATER_GUN
	dbw 5, LOCK_ON
	dbw 8, PSYBEAM
	dbw 11, HAZE
	dbw 15, AURORA_BEAM
	dbw 19, SUPERSONIC
	dbw 23, BUBBLEBEAM
	dbw 27, SCREECH
	dbw 31, ICE_BEAM
	dbw 35, FOCUS_ENERGY
	dbw 44, HYPER_BEAM
	db 0 ; no more level-up moves

OctilleryEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, OCTAZOOKA
	dbw 1, WATER_GUN
	dbw 5, CONSTRICT
	dbw 9, HAZE
	dbw 13, PSYBEAM
	dbw 17, SUPERSONIC
	dbw 21, AURORA_BEAM
	dbw 24, OCTAZOOKA
	dbw 28, BUBBLEBEAM
	dbw 31, SCREECH
	dbw 38, FLAMETHROWER
	dbw 44, FOCUS_ENERGY
	dbw 54, ICE_BEAM
	dbw 70, HYPER_BEAM
	db 0 ; no more level-up moves


DelibirdEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, PRESENT
	dbw 11, AURORA_BEAM
	dbw 21, QUICK_ATTACK
	dbw 26, AIR_SLASH
	dbw 36, ICE_BEAM
	dbw 41, RAPID_SPIN
	db 0 ; no more level-up moves


MantineEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, BUBBLE
	dbw 10, SUPERSONIC
	dbw 14, BUBBLEBEAM
	dbw 18, HAZE
	dbw 22, TWISTER
	dbw 25, TAKE_DOWN
	dbw 28, SLAM
	dbw 32, AGILITY
	dbw 36, WING_ATTACK
	dbw 40, AIR_SLASH
	dbw 44, HYDRO_PUMP
	dbw 49, CONFUSE_RAY
	dbw 55, ICE_BEAM
	db 0 ; no more level-up moves


SkarmoryEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, FURY_STRIKES
	dbw 1, PECK
	dbw 7, SPIKES
	dbw 13, METAL_CLAW
	dbw 16, PURSUIT
	dbw 19, SWIFT
	dbw 22, DRILL_PECK
	dbw 25, AGILITY
	dbw 31, ROAR
	dbw 37, MUD_SLAP
	dbw 43, IRON_HEAD
	dbw 48, STEEL_WING
	db 0 ; no more level-up moves


HoundourEvosAttacks:
	dbbw EVOLVE_LEVEL, 24, HOUNDOOM
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, EMBER
	dbw 4, PURSUIT
	dbw 9, SLUDGE
	dbw 14, ROAR
	dbw 17, BITE
	dbw 22, RAGE
	dbw 30, FLAME_WHEEL
	dbw 35, FAINT_ATTACK
	dbw 40, REVERSAL
	dbw 43, FLAMETHROWER
	dbw 48, CRUNCH
	dbw 53, SPITE
	dbw 58, DARK_PULSE
	dbw 62, WILL_O_WISP
	db 0 ; no more level-up moves

HoundoomEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, EMBER
	dbw 4, PURSUIT
	dbw 9, SLUDGE
	dbw 14, ROAR
	dbw 17, BITE
	dbw 22, RAGE
	dbw 32, FLAME_WHEEL
	dbw 38, FAINT_ATTACK
	dbw 44, REVERSAL
	dbw 48, FLAMETHROWER
	dbw 54, CRUNCH
	dbw 60, SPITE
	dbw 66, DARK_PULSE
	dbw 72, WILL_O_WISP
	db 0 ; no more level-up moves


PhanpyEvosAttacks:
	dbbw EVOLVE_LEVEL, 25, DONPHAN
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 9, DEFENSE_CURL
	dbw 13, WATER_GUN
	dbw 17, FLAIL
	dbw 21, FOCUS_ENERGY
	dbw 25, TAKE_DOWN
	dbw 29, ANCIENTPOWER
	dbw 33, ROLLOUT
	dbw 37, BODY_SLAM
	dbw 41, ENDURE
	dbw 45, EARTHQUAKE
	dbw 49, DOUBLE_EDGE
	db 0 ; no more level-up moves

DonphanEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, FURY_STRIKES
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 9, DEFENSE_CURL
	dbw 13, WATER_GUN
	dbw 17, FLAIL
	dbw 21, FOCUS_ENERGY
	dbw 28, HEADBUTT
	dbw 33, ROLLOUT
	dbw 37, BODY_SLAM
	dbw 41, RAPID_SPIN
	dbw 49, EARTHQUAKE
	db 0 ; no more level-up moves


StantlerEvosAttacks:
	dbww EVOLVE_ITEM, SUN_STONE, WYRDEER
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 3, SPITE
	dbw 7, BITE
	dbw 10, HYPNOSIS
	dbw 13, STOMP
	dbw 16, MUD_SLAP
	dbw 21, PSYBEAM
	dbw 23, CONFUSE_RAY
	dbw 27, TAKE_DOWN
	dbw 31, PSYCH_UP
	dbw 35, DOUBLE_KICK
	dbw 39, LIGHT_SCREEN
	dbw 43, PSYCHIC_M
	dbw 49, REFLECT
	dbw 53, DOUBLE_EDGE
	dbw 58, DISABLE
	dbw 64, THRASH
	dbw 70, SWAGGER
	dbw 75, MEGAHORN
	db 0 ; no more level-up moves

WyrdeerEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, GROWL
	dbw 9, PSYBEAM
	dbw 17, HYPNOSIS
	dbw 25, STOMP
	dbw 33, CONFUSION
	dbw 41, PSYCHIC_M
	dbw 49, AGILITY
	dbw 57, MEGAHORN
	db 0 ; no more level-up moves


SmeargleEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SKETCH
	dbw 11, SKETCH
	dbw 21, SKETCH
	dbw 31, SKETCH
	dbw 41, SKETCH
	dbw 51, SKETCH
	dbw 61, SKETCH
	dbw 71, SKETCH
	dbw 81, SKETCH
	dbw 91, SKETCH
	db 0 ; no more level-up moves


MiltankEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 3, GROWL
	dbw 7, STOMP
	dbw 11, DEFENSE_CURL
	dbw 14, SEISMIC_TOSS
	dbw 17, NOURISHMENT
	dbw 21, ROLLOUT
	dbw 25, PRESENT
	dbw 29, REVERSAL
	dbw 33, BODY_SLAM
	dbw 38, HEAL_BELL
	dbw 44, CRUNCH
	dbw 50, CURSE
	dbw 56, DOUBLE_EDGE
	db 0 ; no more level-up moves


LarvitarEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, PUPITAR
	db 0 ; no more evolutions
	dbw 1, BITE
	dbw 1, LEER
	dbw 8, SANDSTORM
	dbw 12, STOMP
	dbw 15, SCREECH
	dbw 19, FOCUS_ENERGY
	dbw 22, ROCK_SLIDE
	dbw 25, PURSUIT
	dbw 29, THRASH
	dbw 33, ANCIENTPOWER
	dbw 36, SCARY_FACE
	dbw 40, OUTRAGE
	dbw 43, CRUNCH
	dbw 50, EARTHQUAKE
	dbw 57, HYPER_BEAM
	db 0 ; no more level-up moves

PupitarEvosAttacks:
	dbbw EVOLVE_LEVEL, 55, TYRANITAR
	db 0 ; no more evolutions
	dbw 1, BITE
	dbw 1, LEER
	dbw 8, SANDSTORM
	dbw 12, STOMP
	dbw 15, SCREECH
	dbw 19, FOCUS_ENERGY
	dbw 22, ROCK_SLIDE
	dbw 25, PURSUIT
	dbw 29, THRASH
	dbw 34, ANCIENTPOWER
	dbw 38, SCARY_FACE
	dbw 42, OUTRAGE
	dbw 47, CRUNCH
	dbw 56, EARTHQUAKE
	dbw 65, HYPER_BEAM
	db 0 ; no more level-up moves

TyranitarEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BITE
	dbw 1, LEER
	dbw 8, SANDSTORM
	dbw 12, STOMP
	dbw 15, SCREECH
	dbw 19, FOCUS_ENERGY
	dbw 22, ROCK_SLIDE
	dbw 25, PURSUIT
	dbw 29, THRASH
	dbw 34, ANCIENTPOWER
	dbw 38, SCARY_FACE
	dbw 42, OUTRAGE
	dbw 47, CRUNCH
	dbw 61, EARTHQUAKE
	dbw 75, HYPER_BEAM
	db 0 ; no more level-up moves


WingullEvosAttacks:
	dbbw EVOLVE_LEVEL, 25, PELIPPER
	db 0 ; no more evolutions
	dbw 1, GROWL
	dbw 1, WATER_GUN
	dbw 4, SUPERSONIC
	dbw 7, GUST
	dbw 10, MIST
	dbw 13, QUICK_ATTACK
	dbw 16, WING_ATTACK
	dbw 19, BUBBLEBEAM
	dbw 22, PURSUIT
	dbw 26, AIR_SLASH
	dbw 30, AGILITY
	dbw 34, RAIN_DANCE
	dbw 50, HURRICANE
	db 0 ; no more level-up moves

PelipperEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, PROTECT
	dbw 1, GROWL
	dbw 1, WATER_GUN
	dbw 4, SUPERSONIC
	dbw 7, GUST
	dbw 10, MIST
	dbw 13, QUICK_ATTACK
	dbw 16, WING_ATTACK
	dbw 19, BUBBLEBEAM
	dbw 22, PURSUIT
	dbw 24, PROTECT
	dbw 29, AIR_SLASH
	dbw 34, AGILITY
	dbw 39, RAIN_DANCE
	dbw 44, HAZE
	dbw 50, HYDRO_PUMP
	dbw 58, HURRICANE
	db 0 ; no more level-up moves


ShroomishEvosAttacks:
	dbbw EVOLVE_LEVEL, 23, BRELOOM
	db 0 ; no more evolutions
	dbw 1, ABSORB
	dbw 5, STUN_SPORE
	dbw 8, LEECH_SEED
	dbw 12, MEGA_DRAIN
	dbw 15, HEADBUTT
	dbw 19, POISONPOWDER
	dbw 22, GROWTH
	dbw 26, GIGA_DRAIN
	dbw 29, TOXIC
	dbw 33, SEED_BOMB
	dbw 40, SPORE
	db 0 ; no more level-up moves

BreloomEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, MACH_PUNCH
	dbw 1, ABSORB
	dbw 5, STUN_SPORE
	dbw 8, LEECH_SEED
	dbw 12, MEGA_DRAIN
	dbw 15, HEADBUTT
	dbw 19, POISONPOWDER
	dbw 22, GROWTH
	dbw 22, MACH_PUNCH
	dbw 28, COUNTER
	dbw 33, VITAL_THROW
	dbw 37, SUBMISSION
	dbw 42, FORESIGHT
	dbw 45, SEED_BOMB
	dbw 50, DYNAMICPUNCH
	db 0 ; no more level-up moves


AronEvosAttacks:
	dbbw EVOLVE_LEVEL, 32, LAIRON
	db 0 ; no more evolutions
	dbw 1, HARDEN
	dbw 1, SCRATCH
	dbw 4, MUD_SLAP
	dbw 7, METAL_CLAW
	dbw 10, ROCK_THROW
	dbw 13, ROLLOUT
	dbw 16, HEADBUTT
	dbw 19, PROTECT
	dbw 22, ROAR
	dbw 25, ROCK_SLIDE
	dbw 28, SCREECH
	dbw 31, TAKE_DOWN
	dbw 34, IRON_HEAD
	dbw 37, IRON_TAIL
	dbw 50, DOUBLE_EDGE
	db 0 ; no more level-up moves

LaironEvosAttacks:
	dbbw EVOLVE_LEVEL, 42, AGGRON
	db 0 ; no more evolutions
	dbw 1, HARDEN
	dbw 1, SCRATCH
	dbw 4, MUD_SLAP
	dbw 7, METAL_CLAW
	dbw 10, ROCK_THROW
	dbw 13, ROLLOUT
	dbw 16, HEADBUTT
	dbw 19, PROTECT
	dbw 22, ROAR
	dbw 25, ROCK_SLIDE
	dbw 28, SCREECH
	dbw 31, TAKE_DOWN
	dbw 36, IRON_HEAD
	dbw 41, IRON_TAIL
	dbw 47, FLASH_CANNON
	dbw 55, DOUBLE_EDGE
	db 0 ; no more level-up moves

AggronEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, HARDEN
	dbw 1, SCRATCH
	dbw 4, MUD_SLAP
	dbw 7, METAL_CLAW
	dbw 10, ROCK_THROW
	dbw 13, ROLLOUT
	dbw 16, HEADBUTT
	dbw 19, PROTECT
	dbw 22, ROAR
	dbw 25, ROCK_SLIDE
	dbw 28, SCREECH
	dbw 31, TAKE_DOWN
	dbw 36, IRON_HEAD
	dbw 41, IRON_TAIL
	dbw 50, FLASH_CANNON
	dbw 60, DOUBLE_EDGE
	db 0 ; no more level-up moves


CorphishEvosAttacks:
	dbbw EVOLVE_LEVEL, 30, CRAWDAUNT
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 1, HARDEN
	dbw 5, LEER
	dbw 8, METAL_CLAW
	dbw 11, WATER_GUN
	dbw 15, BUBBLEBEAM
	dbw 19, PROTECT
	dbw 23, BITE
	dbw 26, SWORDS_DANCE
	dbw 31, CRUNCH
	dbw 35, SLASH
	dbw 39, CRABHAMMER
	db 0 ; no more level-up moves

CrawdauntEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 1, HARDEN
	dbw 5, LEER
	dbw 8, METAL_CLAW
	dbw 11, WATER_GUN
	dbw 15, BUBBLEBEAM
	dbw 19, PROTECT
	dbw 23, BITE
	dbw 26, SWORDS_DANCE
	dbw 33, CRUNCH
	dbw 37, SLASH
	dbw 43, CRABHAMMER
	dbw 49, SCARY_FACE
	db 0 ; no more level-up moves


DuskullEvosAttacks:
	dbbw EVOLVE_LEVEL, 37, DUSCLOPS
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, NIGHT_SHADE
	dbw 5, DISABLE
	dbw 9, LICK
	dbw 13, FORESIGHT
	dbw 17, CONFUSE_RAY
	dbw 21, PURSUIT
	dbw 25, FAINT_ATTACK
	dbw 29, WILL_O_WISP
	dbw 33, MEAN_LOOK
	dbw 36, CURSE
	dbw 41, SHADOW_BALL
	dbw 45, DESTINY_BOND
	db 0 ; no more level-up moves

DusclopsEvosAttacks:
	dbww EVOLVE_ITEM, MIST_STONE, DUSKNOIR
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, NIGHT_SHADE
	dbw 5, DISABLE
	dbw 9, LICK
	dbw 13, FORESIGHT
	dbw 17, CONFUSE_RAY
	dbw 21, PURSUIT
	dbw 25, FAINT_ATTACK
	dbw 29, WILL_O_WISP
	dbw 33, MEAN_LOOK
	dbw 36, CURSE
	dbw 43, SHADOW_BALL
	dbw 48, DESTINY_BOND
	dbw 53, PAIN_SPLIT
	db 0 ; no more level-up moves

DusknoirEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, NIGHT_SHADE
	dbw 5, DISABLE
	dbw 9, LICK
	dbw 13, FORESIGHT
	dbw 17, CONFUSE_RAY
	dbw 21, PURSUIT
	dbw 25, FAINT_ATTACK
	dbw 29, WILL_O_WISP
	dbw 33, MEAN_LOOK
	dbw 36, CURSE
	dbw 43, SHADOW_BALL
	dbw 46, SHADOW_CLAW
	dbw 48, DESTINY_BOND
	dbw 53, PAIN_SPLIT
	db 0 ; no more level-up moves


SnoruntEvosAttacks:
	db   EVOLVE_LOCATION
	map_id ICE_PATH_B3F
	dbbw EVOLVE_LEVEL, 42, FROSLASS
	dbbw EVOLVE_LEVEL, 42, GLALIE
	db 0 ; no more evolutions
	dbw 1, POWDER_SNOW
	dbw 1, LEER
	dbw 5, DOUBLE_TEAM
	dbw 10, ICE_SHARD
	dbw 15, ICY_WIND
	dbw 19, BITE
	dbw 23, HEADBUTT
	dbw 28, PROTECT
	dbw 32, HAIL
	dbw 37, CRUNCH
	dbw 41, ICE_BEAM
	dbw 50, BLIZZARD
	db 0 ; no more level-up moves

GlalieEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POWDER_SNOW
	dbw 1, LEER
	dbw 5, DOUBLE_TEAM
	dbw 10, ICE_SHARD
	dbw 15, ICY_WIND
	dbw 19, BITE
	dbw 23, HEADBUTT
	dbw 28, PROTECT
	dbw 32, HAIL
	dbw 37, CRUNCH
	dbw 41, ICE_BEAM
	dbw 47, ICICLE_CRASH
	dbw 53, BLIZZARD
	dbw 58, SELFDESTRUCT
	db 0 ; no more level-up moves

FroslassEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, SHADOW_BALL
	dbw 1, POWDER_SNOW
	dbw 1, LEER
	dbw 5, DOUBLE_TEAM
	dbw 10, ICE_SHARD
	dbw 15, ICY_WIND
	dbw 19, BITE
	dbw 23, HEADBUTT
	dbw 28, PROTECT
	dbw 32, HAIL
	dbw 37, CRUNCH
	dbw 41, ICE_BEAM
	dbw 41, SHADOW_BALL
	dbw 45, CONFUSE_RAY
	dbw 48, DESTINY_BOND
	dbw 53, BLIZZARD
	db 0 ; no more level-up moves


GibleEvosAttacks:
	dbbw EVOLVE_LEVEL, 24, GABITE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, SANDSTORM
	dbw 4, MUD_SLAP
	dbw 8, DRAGON_RAGE
	dbw 12, SCARY_FACE
	dbw 15, BITE
	dbw 19, DIG
	dbw 23, DRAGONBREATH
	dbw 27, SLASH
	dbw 31, DRAGON_CLAW
	dbw 37, TAKE_DOWN
	dbw 43, EARTHQUAKE
	dbw 50, OUTRAGE
	db 0 ; no more level-up moves

GabiteEvosAttacks:
	dbbw EVOLVE_LEVEL, 48, GARCHOMP
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, SANDSTORM
	dbw 4, MUD_SLAP
	dbw 8, DRAGON_RAGE
	dbw 12, SCARY_FACE
	dbw 15, BITE
	dbw 19, DIG
	dbw 23, DRAGONBREATH
	dbw 28, SLASH
	dbw 33, DRAGON_CLAW
	dbw 40, TAKE_DOWN
	dbw 46, EARTHQUAKE
	dbw 55, OUTRAGE
	db 0 ; no more level-up moves

GarchompEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, CRUNCH
	dbw 1, SCRATCH
	dbw 1, SANDSTORM
	dbw 4, MUD_SLAP
	dbw 8, DRAGON_RAGE
	dbw 12, SCARY_FACE
	dbw 15, BITE
	dbw 19, DIG
	dbw 23, DRAGONBREATH
	dbw 28, SLASH
	dbw 33, DRAGON_CLAW
	dbw 40, TAKE_DOWN
	dbw 46, EARTHQUAKE
	dbw 47, CRUNCH
	dbw 58, OUTRAGE
	db 0 ; no more level-up moves


CroagunkEvosAttacks:
	dbbw EVOLVE_LEVEL, 37, TOXICROAK
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 1, LEER
	dbw 4, MUD_SLAP
	dbw 8, FOCUS_ENERGY
	dbw 11, KARATE_CHOP
	dbw 15, FAINT_ATTACK
	dbw 18, SWAGGER
	dbw 22, VITAL_THROW
	dbw 25, SLUDGE
	dbw 29, TOXIC
	dbw 31, POISON_JAB
	dbw 34, COUNTER
	dbw 38, SLUDGE_BOMB
	dbw 43, CROSS_CHOP
	db 0 ; no more level-up moves

ToxicroakEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, POISON_STING
	dbw 1, LEER
	dbw 4, MUD_SLAP
	dbw 8, FOCUS_ENERGY
	dbw 11, KARATE_CHOP
	dbw 15, FAINT_ATTACK
	dbw 18, SWAGGER
	dbw 22, VITAL_THROW
	dbw 25, SLUDGE
	dbw 29, TOXIC
	dbw 31, POISON_JAB
	dbw 34, COUNTER
	dbw 41, SLUDGE_BOMB
	dbw 47, CROSS_CHOP
	dbw 52, SWORDS_DANCE
	db 0 ; no more level-up moves


SandileEvosAttacks:
	dbbw EVOLVE_LEVEL, 29, KROKOROK
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, RAGE
	dbw 4, MUD_SLAP
	dbw 7, PURSUIT
	dbw 10, SANDSTORM
	dbw 13, SWAGGER
	dbw 16, BITE
	dbw 19, DIG
	dbw 22, SCARY_FACE
	dbw 25, FAINT_ATTACK
	dbw 31, CRUNCH
	dbw 35, EARTHQUAKE
	dbw 50, THRASH
	db 0 ; no more level-up moves

KrokorokEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, KROOKODILE
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, RAGE
	dbw 4, MUD_SLAP
	dbw 7, PURSUIT
	dbw 10, SANDSTORM
	dbw 13, SWAGGER
	dbw 16, BITE
	dbw 19, DIG
	dbw 22, SCARY_FACE
	dbw 25, FAINT_ATTACK
	dbw 33, CRUNCH
	dbw 38, EARTHQUAKE
	dbw 53, THRASH
	db 0 ; no more level-up moves

KrookodileEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, LEER
	dbw 1, RAGE
	dbw 4, MUD_SLAP
	dbw 7, PURSUIT
	dbw 10, SANDSTORM
	dbw 13, SWAGGER
	dbw 16, BITE
	dbw 19, DIG
	dbw 22, SCARY_FACE
	dbw 25, FAINT_ATTACK
	dbw 33, CRUNCH
	dbw 38, EARTHQUAKE
	dbw 45, SWORDS_DANCE
	dbw 56, THRASH
	db 0 ; no more level-up moves


FrillishEvosAttacks:
	dbbw EVOLVE_LEVEL, 40, JELLICENT
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 1, ABSORB
	dbw 5, NIGHT_SHADE
	dbw 9, WATER_GUN
	dbw 13, CONFUSE_RAY
	dbw 16, BUBBLEBEAM
	dbw 20, RAIN_DANCE
	dbw 24, WHIRLPOOL
	dbw 28, RECOVER
	dbw 33, SHADOW_BALL
	dbw 37, HAZE
	dbw 43, SURF
	dbw 49, DESTINY_BOND
	dbw 55, HYDRO_PUMP
	db 0 ; no more level-up moves

JellicentEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, BUBBLE
	dbw 1, ABSORB
	dbw 5, NIGHT_SHADE
	dbw 9, WATER_GUN
	dbw 13, CONFUSE_RAY
	dbw 16, BUBBLEBEAM
	dbw 20, RAIN_DANCE
	dbw 24, WHIRLPOOL
	dbw 28, RECOVER
	dbw 33, SHADOW_BALL
	dbw 37, HAZE
	dbw 46, SURF
	dbw 52, DESTINY_BOND
	dbw 61, HYDRO_PUMP
	db 0 ; no more level-up moves


JoltikEvosAttacks:
	dbbw EVOLVE_LEVEL, 36, GALVANTULA
	db 0 ; no more evolutions
	dbw 1, STRING_SHOT
	dbw 1, THUNDERSHOCK
	dbw 4, THUNDER_WAVE
	dbw 7, SCREECH
	dbw 11, FURY_CUTTER
	dbw 15, LEECH_LIFE
	dbw 18, SPARK
	dbw 22, SWIFT
	dbw 25, SLASH
	dbw 29, AGILITY
	dbw 33, X_SCISSOR
	dbw 38, THUNDERBOLT
	dbw 44, BUG_BUZZ
	dbw 50, THUNDER
	db 0 ; no more level-up moves

GalvantulaEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, STRING_SHOT
	dbw 1, THUNDERSHOCK
	dbw 4, THUNDER_WAVE
	dbw 7, SCREECH
	dbw 11, FURY_CUTTER
	dbw 15, LEECH_LIFE
	dbw 18, SPARK
	dbw 22, SWIFT
	dbw 25, SLASH
	dbw 29, AGILITY
	dbw 33, X_SCISSOR
	dbw 40, THUNDERBOLT
	dbw 47, BUG_BUZZ
	dbw 55, THUNDER
	db 0 ; no more level-up moves


PawniardEvosAttacks:
	dbbw EVOLVE_LEVEL, 52, BISHARP
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 6, FURY_CUTTER
	dbw 9, METAL_CLAW
	dbw 14, SCARY_FACE
	dbw 17, FAINT_ATTACK
	dbw 22, SLASH
	dbw 25, PURSUIT
	dbw 30, IRON_HEAD
	dbw 33, SWORDS_DANCE
	dbw 38, CRUNCH
	dbw 41, X_SCISSOR
	dbw 46, HARDEN
	db 0 ; no more level-up moves

BisharpEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 6, FURY_CUTTER
	dbw 9, METAL_CLAW
	dbw 14, SCARY_FACE
	dbw 17, FAINT_ATTACK
	dbw 22, SLASH
	dbw 25, PURSUIT
	dbw 30, IRON_HEAD
	dbw 33, SWORDS_DANCE
	dbw 38, CRUNCH
	dbw 41, X_SCISSOR
	dbw 46, HARDEN
	dbw 57, IRON_TAIL
	db 0 ; no more level-up moves


LarvestaEvosAttacks:
	dbbw EVOLVE_LEVEL, 59, VOLCARONA
	db 0 ; no more evolutions
	dbw 1, EMBER
	dbw 1, STRING_SHOT
	dbw 6, ABSORB
	dbw 10, FURY_CUTTER
	dbw 15, FLAME_WHEEL
	dbw 20, LEECH_LIFE
	dbw 25, SCREECH
	dbw 30, TAKE_DOWN
	dbw 35, FIRE_SPIN
	dbw 40, BUG_BUZZ
	dbw 45, AMNESIA
	dbw 50, DOUBLE_EDGE
	dbw 55, FLARE_BLITZ
	db 0 ; no more level-up moves

VolcaronaEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, FLAMETHROWER
	dbw 1, EMBER
	dbw 1, STRING_SHOT
	dbw 6, ABSORB
	dbw 10, FURY_CUTTER
	dbw 15, FLAME_WHEEL
	dbw 20, LEECH_LIFE
	dbw 25, SCREECH
	dbw 30, TAKE_DOWN
	dbw 35, FIRE_SPIN
	dbw 40, BUG_BUZZ
	dbw 45, AMNESIA
	dbw 50, DOUBLE_EDGE
	dbw 55, FLARE_BLITZ
	dbw 58, FLAMETHROWER
	dbw 62, HURRICANE
	dbw 68, FIRE_BLAST
	dbw 74, MORNING_SUN
	db 0 ; no more level-up moves


PanchamEvosAttacks:
	dbbw EVOLVE_LEVEL, 32, PANGORO
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 4, FOCUS_ENERGY
	dbw 7, KARATE_CHOP
	dbw 10, PURSUIT
	dbw 13, MACH_PUNCH
	dbw 15, BITE
	dbw 19, VITAL_THROW
	dbw 22, SLASH
	dbw 26, SEISMIC_TOSS
	dbw 30, BODY_SLAM
	dbw 33, CRUNCH
	dbw 38, SUBMISSION
	dbw 45, BELLY_DRUM
	db 0 ; no more level-up moves

PangoroEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, LEER
	dbw 4, FOCUS_ENERGY
	dbw 7, KARATE_CHOP
	dbw 10, PURSUIT
	dbw 13, MACH_PUNCH
	dbw 15, BITE
	dbw 19, VITAL_THROW
	dbw 22, SLASH
	dbw 26, SEISMIC_TOSS
	dbw 30, BODY_SLAM
	dbw 35, CRUNCH
	dbw 41, SUBMISSION
	dbw 48, BELLY_DRUM
	dbw 54, CROSS_CHOP
	db 0 ; no more level-up moves


SkrelpEvosAttacks:
	dbbw EVOLVE_LEVEL, 48, DRAGALGE
	db 0 ; no more evolutions
	dbw 1, SCRATCH
	dbw 1, SMOKESCREEN
	dbw 5, WATER_GUN
	dbw 9, ACID
	dbw 12, BUBBLE
	dbw 15, FAINT_ATTACK
	dbw 19, SLUDGE
	dbw 23, BUBBLEBEAM
	dbw 28, DOUBLE_TEAM
	dbw 32, TOXIC
	dbw 35, TWISTER
	dbw 38, SLUDGE_BOMB
	dbw 42, DRAGONBREATH
	dbw 50, HYDRO_PUMP
	db 0 ; no more level-up moves

DragalgeEvosAttacks:
	db 0 ; no more evolutions
	dbw LEARN_EVO_MOVE, DRAGON_PULSE
	dbw 1, SCRATCH
	dbw 1, SMOKESCREEN
	dbw 5, WATER_GUN
	dbw 9, ACID
	dbw 12, BUBBLE
	dbw 15, FAINT_ATTACK
	dbw 19, SLUDGE
	dbw 23, BUBBLEBEAM
	dbw 28, DOUBLE_TEAM
	dbw 32, TOXIC
	dbw 35, TWISTER
	dbw 38, SLUDGE_BOMB
	dbw 42, DRAGONBREATH
	dbw 47, DRAGON_PULSE
	dbw 53, HYDRO_PUMP
	db 0 ; no more level-up moves


TurtonatorEvosAttacks:
	db 0 ; no more evolutions
	dbw 1, EMBER
	dbw 1, PROTECT
	dbw 5, ENDURE
	dbw 9, FLAIL
	dbw 13, FIRE_SPIN
	dbw 17, HARDEN
	dbw 21, DRAGONBREATH
	dbw 25, FLAME_WHEEL
	dbw 31, BODY_SLAM
	dbw 35, DRAGON_PULSE
	dbw 39, FLAMETHROWER
	dbw 45, IRON_HEAD
	dbw 52, FIRE_BLAST
	dbw 57, SELFDESTRUCT
	db 0 ; no more level-up moves
