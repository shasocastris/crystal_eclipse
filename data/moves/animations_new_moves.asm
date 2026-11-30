; Animations for new moves, built from existing ones.

BattleAnim_AuraSphere:
	anim_2gfx BATTLE_ANIM_GFX_LIGHTNING, BATTLE_ANIM_GFX_EXPLOSION
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_REFLECT
	anim_setobjpal PAL_BATTLE_OB_YELLOW, PAL_BTLCUSTOM_WATER
	anim_bgp $1b
	anim_sound 6, 2, SFX_ZAP_CANNON
	anim_obj BATTLE_ANIM_OBJ_ZAP_CANNON, 64, 92, $2
	anim_wait 40
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $60, $2, $0
	anim_call BattleAnimSub_CycleOBPalsGrayYellow
	anim_sound 0, 1, SFX_THUNDERBOLT
	anim_obj BATTLE_ANIM_OBJ_THUNDERBOLT_CORE, 132, 52, $2
	anim_wait 16
	anim_obj BATTLE_ANIM_OBJ_THUNDERBOLT_SPARKS, 132, 52, $0
	anim_wait 80
	anim_ret

BattleAnim_InnerLight:
	anim_1gfx BATTLE_ANIM_GFX_STATUS
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_YELLOW
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_MON_LIGHT_DARK_REPEATING, $0, BG_EFFECT_USER, $20
	anim_sound 0, 0, SFX_PSYBEAM
	anim_obj BATTLE_ANIM_OBJ_PSYCH_UP, 44, 88, $0
	anim_obj BATTLE_ANIM_OBJ_PSYCH_UP, 44, 88, $10
	anim_obj BATTLE_ANIM_OBJ_PSYCH_UP, 44, 88, $20
	anim_obj BATTLE_ANIM_OBJ_PSYCH_UP, 44, 88, $30
	anim_wait 64
	anim_incbgeffect BATTLE_BG_EFFECT_CYCLE_MON_LIGHT_DARK_REPEATING
	anim_wait 16
	anim_ret

BattleAnim_BugBuzz:
	anim_1gfx BATTLE_ANIM_GFX_PSYCHIC
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_HP_BUG
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $8, $1, $20
	anim_sound 6, 2, SFX_SCREECH
.loop
	anim_obj BATTLE_ANIM_OBJ_WAVE, 64, 88, $2
	anim_wait 2
	anim_loop 2, .loop
	anim_wait 64
	anim_ret

BattleAnim_ShadowClaw:
	anim_1gfx BATTLE_ANIM_GFX_CUT
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_SHADOW_BALL
	anim_sound 0, 1, SFX_SCRATCH
	anim_obj BATTLE_ANIM_OBJ_CUT_DOWN_LEFT, 144, 48, $0
	anim_obj BATTLE_ANIM_OBJ_CUT_DOWN_LEFT, 140, 44, $0
	anim_obj BATTLE_ANIM_OBJ_CUT_DOWN_LEFT, 136, 40, $0
	anim_sound 0, 1, SFX_SCRATCH
	anim_wait 32
	anim_ret

BattleAnim_DragonClaw:
	anim_1gfx BATTLE_ANIM_GFX_CUT
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_HP_DRAGON
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_LEFT, 152, 40, $0
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_LEFT, 148, 36, $0
	anim_wait 32
	anim_ret

BattleAnim_FlashCannon:
	anim_1gfx BATTLE_ANIM_GFX_BEAM
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_METALLIC
	anim_setobjpal PAL_BATTLE_OB_YELLOW, PAL_BTLCUSTOM_HP_STEEL
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $30, $4, $10
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $8, $40
	anim_call BattleAnimSub_CycleOBPalsGrayYellow
	anim_call BattleAnimSub_Beam
	anim_wait 48
	anim_ret

BattleAnim_SeedBomb:
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_LIME
	anim_setobjpal PAL_BATTLE_OB_RED, PAL_BTLCUSTOM_LIME
	anim_2gfx BATTLE_ANIM_GFX_EGG, BATTLE_ANIM_GFX_EXPLOSION
	anim_sound 6, 2, SFX_THROW_BALL
	anim_obj BATTLE_ANIM_OBJ_SLUDGE_BOMB, 64, 92, $10
	anim_wait 36
	anim_sound 0, 1, SFX_EGG_BOMB
	anim_obj BATTLE_ANIM_OBJ_EXPLOSION2, 136, 56, $0
	anim_wait 16
	anim_ret

BattleAnim_XScissor:
	anim_1gfx BATTLE_ANIM_GFX_CUT
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_HP_BUG
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_LEFT, 152, 40, $0
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_RIGHT, 112, 40, $0
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $14, $2, $0
	anim_wait 32
	anim_ret

BattleAnim_PoisonJab:
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_PURPLE
	anim_2gfx BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_POISON
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_PUNCH_SHAKE, 136, 56, $43
	anim_wait 32
	anim_jump BattleAnimSub_Sludge

BattleAnim_IronHead:
	anim_1gfx BATTLE_ANIM_GFX_REFLECT
	anim_obp0 $0
	anim_sound 0, 0, SFX_RAGE
	anim_call BattleAnim_TargetObj_1Row
	anim_call BattleAnimSub_Metallic
	anim_wait 4
	anim_1gfx BATTLE_ANIM_GFX_HIT
	anim_resetobp0
	anim_bgeffect BATTLE_BG_EFFECT_TACKLE, $0, BG_EFFECT_USER, $0
	anim_wait 4
	anim_sound 0, 1, SFX_HEADBUTT
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 136, 48, $0
	anim_wait 8
	anim_jump BattleAnim_ShowMon_0

BattleAnim_Eruption:
	anim_setobjpal PAL_BATTLE_OB_RED, PAL_BTLCUSTOM_FIRE
	anim_setobjpal PAL_BATTLE_OB_YELLOW, PAL_BTLCUSTOM_FIRE
	anim_2gfx BATTLE_ANIM_GFX_ROCKS, BATTLE_ANIM_GFX_FIRE
.loop
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $e, $4, $0
	anim_sound 0, 1, SFX_STRENGTH
	anim_obj BATTLE_ANIM_OBJ_SMALL_ROCK, 128, 64, $40
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_SMALL_ROCK, 152, 68, $30
	anim_wait 2
	anim_sound 0, 1, SFX_EMBER
	anim_obj BATTLE_ANIM_OBJ_EMBER, 120, 68, $30
	anim_obj BATTLE_ANIM_OBJ_EMBER, 144, 68, $30
	anim_wait 12
	anim_loop 3, .loop
	anim_wait 16
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $3
	anim_call BattleAnim_FlameWheel.hit
	anim_wait 8
; the start of Sandstorm, for the sandstorm it brews
	anim_1gfx BATTLE_ANIM_GFX_POWDER
	anim_obj BATTLE_ANIM_OBJ_SANDSTORM, 88, 0, $0
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_SANDSTORM, 72, 0, $1
	anim_wait 8
	anim_obj BATTLE_ANIM_OBJ_SANDSTORM, 56, 0, $2
.sand
	anim_sound 0, 1, SFX_MENU
	anim_wait 8
	anim_loop 6, .sand
	anim_ret

BattleAnim_SheerCold:
; Ice Shard's mist and ice on the target, the start of Hail, then Blizzard's
; ice building up
	anim_2gfx BATTLE_ANIM_GFX_ICE, BATTLE_ANIM_GFX_HAZE
	anim_setobjpal PAL_BATTLE_OB_BLUE, PAL_BTLCUSTOM_ICE
	anim_bgeffect BATTLE_BG_EFFECT_WHITE_HUES, $0, $8, $0
	anim_sound 0, 1, SFX_SWORDS_DANCE
	anim_obp0 $54
.loop
	anim_obj BATTLE_ANIM_OBJ_ICE_SHARD_MIST, 136, 44, $0
	anim_wait 8
	anim_loop 4, .loop
	anim_sound 0, 1, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE, 128, 42, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICE, 144, 70, $0
	anim_wait 6
	anim_sound 0, 1, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE, 120, 56, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICE, 152, 56, $0
	anim_wait 6
	anim_sound 0, 1, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE, 144, 42, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICE, 128, 70, $0
	anim_wait 16
	anim_resetobp0
; the start of Hail, for the hail it brings; one layer, or the ice runs out of sprites
	anim_obj BATTLE_ANIM_OBJ_HAIL, 88, 0, $0
.hail
	anim_sound 0, 1, SFX_SHINE
	anim_wait 8
	anim_loop 5, .hail
	anim_obj BATTLE_ANIM_OBJ_ICE_BUILDUP, 136, 72, $10
	anim_wait 128
	anim_sound 0, 1, SFX_SHINE
	anim_wait 8
	anim_sound 0, 1, SFX_SHINE
	anim_wait 24
	anim_ret

BattleAnim_StormCall:
	anim_2gfx BATTLE_ANIM_GFX_WATER, BATTLE_ANIM_GFX_LIGHTNING
	anim_bgp $f8
	anim_obp0 $7c
	anim_sound 0, 1, SFX_RAIN_DANCE
	anim_obj BATTLE_ANIM_OBJ_RAIN, 88, 0, $0
	anim_wait 64
	anim_call BattleAnimSub_CycleOBPalsGrayYellow
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $6, $20
	anim_sound 0, 1, SFX_THUNDER
	anim_obj BATTLE_ANIM_OBJ_THUNDER_LEFT, 120, 68, $0
	anim_wait 16
	anim_sound 0, 1, SFX_THUNDER
	anim_obj BATTLE_ANIM_OBJ_THUNDER_RIGHT, 152, 68, $0
	anim_wait 16
	anim_sound 0, 1, SFX_THUNDER
	anim_obj BATTLE_ANIM_OBJ_THUNDER_CENTER, 136, 68, $0
	anim_wait 48
	anim_ret

BattleAnim_LifeDew:
	anim_setobjpal PAL_BATTLE_OB_YELLOW, PAL_BTLCUSTOM_BUBBLE
	anim_setobjpal PAL_BATTLE_OB_BLUE, PAL_BTLCUSTOM_BUBBLE
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_LIGHT_SCREEN
	anim_2gfx BATTLE_ANIM_GFX_BUBBLE, BATTLE_ANIM_GFX_SHINE
	anim_sound 32, 2, SFX_WATER_GUN
	anim_bgeffect BATTLE_BG_EFFECT_FADE_MON_TO_LIGHT_REPEATING, $0, BG_EFFECT_USER, $40
	anim_obj BATTLE_ANIM_OBJ_RISING_BUBBLE, 28, 104, $0
	anim_obj BATTLE_ANIM_OBJ_RISING_BUBBLE, 60, 104, $0
	anim_wait 12
	anim_sound 32, 2, SFX_WATER_GUN
	anim_obj BATTLE_ANIM_OBJ_RISING_BUBBLE, 44, 104, $0
	anim_wait 8
	anim_sound 0, 0, SFX_SHARPEN
	anim_call BattleAnim_Recover_branch
	anim_wait 32
	anim_incbgeffect BATTLE_BG_EFFECT_FADE_MON_TO_LIGHT_REPEATING
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_MID_OBPALS_GRAY_AND_YELLOW, $0, $0, $0
	anim_jump BattleAnimSub_Glimmer

BattleAnim_FaeBlade:
; on the target: Slash, one fade out and back, Tri Attack's fire, ice and
; thunder without the triangles, then pink glimmers
	anim_1gfx BATTLE_ANIM_GFX_CUT
	anim_sound 0, 1, SFX_CUT
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_LEFT, 152, 40, $0
	anim_obj BATTLE_ANIM_OBJ_CUT_LONG_DOWN_LEFT, 148, 36, $0
	anim_wait 32
	anim_bgeffect BATTLE_BG_EFFECT_FADE_MON_TO_LIGHT_REPEATING, $0, BG_EFFECT_TARGET, $60
	anim_sound 0, 0, SFX_OUTRAGE
	anim_wait 28
	anim_incbgeffect BATTLE_BG_EFFECT_FADE_MON_TO_LIGHT_REPEATING
	anim_3gfx BATTLE_ANIM_GFX_FIRE, BATTLE_ANIM_GFX_ICE, BATTLE_ANIM_GFX_LIGHTNING
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_OBPALS_GRAY_AND_YELLOW, $0, $20, $0
	anim_call BattleAnimSub_Fire
	anim_wait 16
	anim_call BattleAnimSub_Ice
	anim_wait 16
	anim_call BattleAnimSub_CycleOBPalsGrayYellow
	anim_bgeffect BATTLE_BG_EFFECT_FLASH_INVERTED, $0, $4, $4
	anim_sound 0, 1, SFX_THUNDER
	anim_obj BATTLE_ANIM_OBJ_THUNDER_CENTER, 136, 68, $0
	anim_wait 16
	anim_clearobjs
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_PINK
	anim_1gfx BATTLE_ANIM_GFX_SHINE
	anim_sound 0, 0, SFX_METRONOME
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 136, 40, $0
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 120, 60, $0
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_GLIMMER, 152, 64, $0
	anim_wait 24
	anim_ret

; From Polished Crystal.
BattleAnim_Moonblast:
	anim_4gfx BATTLE_ANIM_GFX_MOON, BATTLE_ANIM_GFX_SPEED, BATTLE_ANIM_GFX_GLOW, BATTLE_ANIM_GFX_SHINE
	anim_setobjpal PAL_BATTLE_OB_RED, PAL_BTLCUSTOM_MOON
	anim_setobjpal PAL_BATTLE_OB_YELLOW, PAL_BTLCUSTOM_MOON
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_MOONBLAST
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_OBPALS_GRAY_AND_YELLOW, $0, $4, $0
	anim_bgeffect BATTLE_BG_EFFECT_SHOW_MON, $0, BG_EFFECT_TARGET, $0
	anim_bgeffect BATTLE_BG_EFFECT_SHOW_MON, $0, BG_EFFECT_USER, $0
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_BGPALS_INVERTED, $0, $4, $0
	anim_bgp $1b
	anim_sound 0, 1, SFX_GAME_FREAK_LOGO_GS
	anim_obj BATTLE_ANIM_OBJ_RISING_MOON, 90, 84, $30
	anim_wait 40
.loop
	anim_obj BATTLE_ANIM_OBJ_RISING_SPARKLE, 44, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_RISING_SPARKLE, 36, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_RISING_SPARKLE, 52, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_RISING_SPARKLE, 28, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_RISING_SPARKLE, 60, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_RISING_SPARKLE, 20, 108, $6
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_RISING_SPARKLE, 68, 108, $6
	anim_wait 2
	anim_loop 4, .loop
	anim_wait 8
	anim_sound 0, 1, SFX_GIGA_DRAIN
	anim_obj BATTLE_ANIM_OBJ_MOONBLAST_ORB, 48, 96, $4
	anim_wait 16
	anim_setobjpal PAL_BATTLE_OB_YELLOW, PAL_BTLCUSTOM_MOONBLAST
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $14, $2, $0
	anim_sound 0, 0, SFX_METRONOME
	anim_obj BATTLE_ANIM_OBJ_GLIMMER_YFIX, 132, 28, $0
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_GLIMMER_YFIX, 112, 60, $0
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_GLIMMER_YFIX, 144, 68, $0
	anim_wait 5
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 148, 32, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 116, 64, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 148, 64, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 116, 32, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 132, 48, $0
	anim_wait 32
	anim_ret

; From Polished Crystal.
BattleAnim_DragonPulse:
	anim_setobjpal PAL_BATTLE_OB_BLUE, PAL_BTLCUSTOM_DRAGON_PULSE
	anim_setobjpal PAL_BATTLE_OB_YELLOW, PAL_BTLCUSTOM_DRAGON_PULSE
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_MID_OBPALS_GRAY_AND_YELLOW, $0, $2, $0
	anim_2gfx BATTLE_ANIM_GFX_GLOW, BATTLE_ANIM_GFX_CHARGE
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $55, $1, $0
	anim_bgeffect BATTLE_BG_EFFECT_ALTERNATE_HUES, $0, $2, $0
	anim_obj BATTLE_ANIM_OBJ_SMALL_GLOW, 48, 96, $0
.loop
	anim_sound 0, 0, SFX_AEROBLAST
	anim_obj BATTLE_ANIM_OBJ_DRAGON_PULSE, 64, 88, $4
	anim_wait 4
	anim_loop 16, .loop
	anim_incobj 1
	anim_wait 16
	anim_bgeffect BATTLE_BG_EFFECT_SHOW_MON, $0, BG_EFFECT_USER, $0
	anim_wait 4
	anim_ret

; From Polished Crystal.
BattleAnim_IceShard:
	anim_4gfx BATTLE_ANIM_GFX_ICE, BATTLE_ANIM_GFX_HAZE, BATTLE_ANIM_GFX_SPEED, BATTLE_ANIM_GFX_HIT
	anim_setobjpal PAL_BATTLE_OB_BLUE, PAL_BTLCUSTOM_ICE
	anim_setobjpal PAL_BATTLE_OB_YELLOW, PAL_BTLCUSTOM_ICE
	anim_bgeffect BATTLE_BG_EFFECT_WHITE_HUES, $0, $8, $0
	anim_sound 0, 0, SFX_SWORDS_DANCE
	anim_obp0 $54
.loop
	anim_obj BATTLE_ANIM_OBJ_ICE_SHARD_MIST, 48, 80, $0
	anim_wait 8
	anim_loop 4, .loop
	anim_obj BATTLE_ANIM_OBJ_ICE, 40, 78, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICE, 56, 106, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICE, 32, 92, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICE, 64, 92, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICE, 56, 78, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICE, 40, 106, $0
	anim_wait 6
	anim_resetobp0
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_ICE
	anim_sound 0, 0, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_ICE_SHARD, 48, 84, $18
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICE_SHARD, 48, 116, $18
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 140, 44, $0
	anim_sound 6, 2, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_ICE_SHARD, 48, 108, $18
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 124, 60, $0
	anim_sound 6, 2, SFX_SHINE
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_ICE_SHARD, 48, 92, $18
	anim_wait 2
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 140, 60, $0
	anim_sound 6, 2, SFX_SHINE
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 124, 44, $0
	anim_sound 6, 2, SFX_SHINE
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 132, 52, $0
	anim_sound 6, 2, SFX_SHINE
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 148, 32, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 116, 64, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 148, 64, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 116, 32, $0
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_PULSING_SPARKLE_YFIX, 132, 48, $0
	anim_wait 32
	anim_ret

; From Polished Crystal.
BattleAnim_PowerGem:
	anim_1gfx BATTLE_ANIM_GFX_SHINE
	anim_bgp $1b
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_OBPALS_GRAY_AND_YELLOW, $0, $2, $0
	anim_sound 0, 0, SFX_METRONOME
	anim_obj BATTLE_ANIM_OBJ_POWER_GEM, 46, 88, $0
	anim_wait 1
	anim_obj BATTLE_ANIM_OBJ_POWER_GEM, 24, 90, $0
	anim_wait 1
	anim_obj BATTLE_ANIM_OBJ_POWER_GEM, 36, 72, $0
	anim_wait 1
	anim_obj BATTLE_ANIM_OBJ_POWER_GEM, 44, 112, $0
	anim_wait 1
	anim_obj BATTLE_ANIM_OBJ_POWER_GEM, 30, 106, $0
	anim_wait 1
	anim_obj BATTLE_ANIM_OBJ_POWER_GEM, 64, 104, $0
	anim_wait 1
	anim_obj BATTLE_ANIM_OBJ_POWER_GEM, 54, 68, $0
	anim_wait 1
	anim_obj BATTLE_ANIM_OBJ_POWER_GEM, 72, 82, $0
	anim_wait 80
	anim_sound 0, 1, SFX_SHINE
	anim_incobj 8
	anim_wait 2
	anim_incobj 7
	anim_wait 2
	anim_sound 0, 1, SFX_SHINE
	anim_incobj 6
	anim_wait 4
	anim_sound 0, 1, SFX_SHINE
	anim_incobj 4
	anim_wait 2
	anim_incobj 1
	anim_wait 2
	anim_sound 0, 1, SFX_SHINE
	anim_incobj 3
	anim_wait 2
	anim_incobj 5
	anim_wait 2
	anim_sound 0, 1, SFX_SHINE
	anim_incobj 2
	anim_wait 34
	anim_ret

; From Polished Crystal.
BattleAnim_IcicleCrash:
	anim_setobjpal PAL_BATTLE_OB_BLUE, PAL_BTLCUSTOM_ICE
	anim_3gfx BATTLE_ANIM_GFX_HIT, BATTLE_ANIM_GFX_ICICLE_CRASH, BATTLE_ANIM_GFX_ICE
	anim_sound 0, 1, SFX_MEGA_PUNCH
	anim_obj BATTLE_ANIM_OBJ_ICICLE_CRASH, 128, 250, $10
	anim_wait 6
	anim_obj BATTLE_ANIM_OBJ_ICICLE_CRASH, 120, 250, $10
	anim_wait 2
	anim_sound 0, 1, SFX_KARATE_CHOP
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 128, 66, $0
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $30, $2, $0
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 128, 66, $28
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 128, 66, $9c
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_ICICLE_CRASH, 152, 250, $10
	anim_wait 2
	anim_sound 0, 1, SFX_KARATE_CHOP
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 120, 66, $0
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 120, 66, $28
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 120, 66, $9c
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_ICICLE_CRASH, 144, 250, $10
	anim_wait 2
	anim_sound 0, 1, SFX_KARATE_CHOP
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 152, 66, $0
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 152, 66, $28
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 152, 66, $9c
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_ICICLE_CRASH, 136, 250, $10
	anim_wait 2
	anim_sound 0, 1, SFX_KARATE_CHOP
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 144, 66, $0
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 144, 66, $28
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 136, 56, $9c
	anim_wait 6
	anim_sound 0, 1, SFX_KARATE_CHOP
	anim_obj BATTLE_ANIM_OBJ_HIT_YFIX, 136, 66, $0
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 136, 66, $28
	anim_obj BATTLE_ANIM_OBJ_ICE_SPLASH, 136, 66, $9c
	anim_wait 32
	anim_ret

; From Polished Crystal.
BattleAnim_Hurricane:
	anim_setobjpal PAL_BATTLE_OB_GRAY, PAL_BTLCUSTOM_BRIGHT
	anim_setobjpal PAL_BATTLE_OB_BLUE, PAL_BTLCUSTOM_BUBBLE
	anim_2gfx BATTLE_ANIM_GFX_HURRICANE, BATTLE_ANIM_GFX_WIND
	anim_bgeffect BATTLE_BG_EFFECT_SHAKE_SCREEN_X, $90, $4, $10
	anim_bgeffect BATTLE_BG_EFFECT_ALTERNATE_HUES, $0, $4, $0
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_OBPALS_GRAY_AND_YELLOW, $0, $4, $0
	anim_obj BATTLE_ANIM_OBJ_HURRICANE, 132, 56, $38
	anim_obj BATTLE_ANIM_OBJ_AGILITY, 8, 24, $10
	anim_obj BATTLE_ANIM_OBJ_AGILITY, 8, 48, $2
	anim_wait 4
	anim_obj BATTLE_ANIM_OBJ_AGILITY, 8, 56, $c
	anim_obj BATTLE_ANIM_OBJ_AGILITY, 8, 80, $4
	anim_obj BATTLE_ANIM_OBJ_AGILITY, 8, 104, $e
.loop
	anim_sound 0, 1, SFX_THUNDER
	anim_wait 4
	anim_loop 18, .loop
	anim_wait 24
	anim_ret

; From Mystic Crystal.
BattleAnim_DarkPulse:
	anim_setobjpal PAL_BATTLE_OB_YELLOW, PAL_BTLCUSTOM_DARK_PULSE
	anim_1gfx BATTLE_ANIM_GFX_DARK_PULSE
	anim_bgeffect BATTLE_BG_EFFECT_CYCLE_OBPALS_GRAY_AND_YELLOW, $0, $2, $0
	anim_bgeffect BATTLE_BG_EFFECT_WHIRLPOOL, $0, $0, $0
	anim_bgp $1b
	anim_sound 0, 1, SFX_SPITE
	anim_obj BATTLE_ANIM_OBJ_DARK_PULSE_E, 52, 92, $0
	anim_obj BATTLE_ANIM_OBJ_DARK_PULSE_SE, 48, 96, $8
	anim_obj BATTLE_ANIM_OBJ_DARK_PULSE_S, 44, 96, $10
	anim_obj BATTLE_ANIM_OBJ_DARK_PULSE_SW, 40, 96, $18
	anim_obj BATTLE_ANIM_OBJ_DARK_PULSE_W, 36, 92, $20
	anim_obj BATTLE_ANIM_OBJ_DARK_PULSE_NW, 40, 88, $28
	anim_obj BATTLE_ANIM_OBJ_DARK_PULSE_N, 44, 88, $30
	anim_obj BATTLE_ANIM_OBJ_DARK_PULSE_NE, 48, 88, $38
	anim_wait 72
	anim_incbgeffect BATTLE_BG_EFFECT_WHIRLPOOL
	anim_ret
