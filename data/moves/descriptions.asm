MoveDescriptions::
; entries correspond to move ids (see constants/move_constants.asm)
	indirect_table 2, 1
	indirect_entries MOVE_TABLE_SPLIT, MoveDescriptionsPart1
	indirect_entries NUM_ATTACKS, MoveDescriptionsPart2
	indirect_table_end

MoveDescriptionsPart1:
	; NORMAL
	dw SelfdestructDescription
	dw ThrashDescription
	dw DoubleEdgeDescription
	dw TakeDownDescription
	dw BodySlamDescription
	dw SlamDescription
	dw HyperFangDescription
	dw ExtremespeedDescription
	dw HeadbuttDescription
	dw SlashDescription
	dw StompDescription
	dw PayDayDescription
	dw ScratchDescription
	dw QuickAttackDescription
	dw FalseSwipeDescription
	dw RageDescription
	dw RapidSpinDescription
	dw FurySwipesDescription
	dw WrapDescription
	dw SuperFangDescription
	dw FlailDescription
	dw ReturnDescription
	dw PresentDescription
	dw HyperBeamDescription
	dw TriAttackDescription
	dw HiddenPowerDescription
	dw SwiftDescription
	dw SonicboomDescription
	dw SwordsDanceDescription
	dw LeerDescription
	dw GrowlDescription
	dw RoarDescription
	dw SingDescription
	dw SupersonicDescription
	dw DisableDescription
	dw GrowthDescription
	dw MimicDescription
	dw ScreechDescription
	dw DoubleTeamDescription
	dw RecoverDescription
	dw HardenDescription
	dw MinimizeDescription
	dw SmokescreenDescription
	dw DefenseCurlDescription
	dw FocusEnergyDescription
	dw MetronomeDescription
	dw SoftboiledDescription
	dw GlareDescription
	dw LovelyKissDescription
	dw TransformDescription
	dw FlashDescription
	dw SplashDescription
	dw ConversionDescription
	dw SubstituteDescription
	dw SketchDescription
	dw Conversion2Description
	dw ProtectDescription
	dw ScaryFaceDescription
	dw BellyDrumDescription
	dw ForesightDescription
	dw PerishSongDescription
	dw LockOnDescription
	dw EndureDescription
	dw SwaggerDescription
	dw MeanLookDescription
	dw AttractDescription
	dw SleepTalkDescription
	dw HealBellDescription
	dw SafeguardDescription
	dw PainSplitDescription
	dw BatonPassDescription
	dw EncoreDescription
	dw SweetScentDescription
	dw MorningSunDescription
	dw PsychUpDescription
	dw StruggleDescription
	; FIGHTING
	dw MegaKickDescription
	dw DynamicpunchDescription
	dw CrossChopDescription
	dw SubmissionDescription
	dw HiJumpKickDescription
	dw StrengthDescription
	dw VitalThrowDescription
	dw RollingKickDescription
	dw KarateChopDescription
	dw MachPunchDescription
	dw DoubleKickDescription
	dw CounterDescription
	dw SeismicTossDescription
	dw ReversalDescription
	dw DetectDescription
	; FLYING
	dw DrillPeckDescription
	dw FlyDescription
	dw WingAttackDescription
	dw PeckDescription
	dw HurricaneDescription
	dw AirSlashDescription
	dw GustDescription
	dw RazorWindDescription
	dw MirrorMoveDescription
	; POISON
	dw PoisonJabDescription
	dw HornAttackDescription
	dw PoisonStingDescription
	dw SludgeBombDescription
	dw SludgeDescription
	dw AcidDescription
	dw PoisonpowderDescription
	dw ToxicDescription
	; GROUND
	dw EarthquakeDescription
	dw BoneClubDescription
	dw DigDescription
	dw BonemerangDescription
	dw MagnitudeDescription
	dw MudSlapDescription
	dw SpikesDescription
	; ROCK
	dw RockSlideDescription
	dw RockThrowDescription
	dw RolloutDescription
	dw PowerGemDescription
	dw AncientpowerDescription
	dw SandstormDescription
	; BUG
	dw MegahornDescription
	dw XScissorDescription
	dw LeechLifeDescription
	dw CutDescription
	dw TwineedleDescription
	dw BindDescription
	dw PinMissileDescription
	dw FuryCutterDescription
	dw BugBuzzDescription
	dw StringShotDescription
.IndirectEnd::

MoveDescriptionsPart2:
	; GHOST
	dw ShadowClawDescription
	dw LickDescription
	dw DreamEaterDescription
	dw ShadowBallDescription
	dw NightShadeDescription
	dw ConfuseRayDescription
	dw NightmareDescription
	dw SpiteDescription
	dw DestinyBondDescription
	; STEEL
	dw SkullBashDescription
	dw IronTailDescription
	dw IronHeadDescription
	dw SteelWingDescription
	dw MetalClawDescription
	dw RockSmashDescription
	dw SpikeCannonDescription
	dw ClampDescription
	dw FlashCannonDescription
	; CURSE_TYPE
	dw CurseDescription
	; FIRE
	dw FlareBlitzDescription
	dw FirePunchDescription
	dw FlameWheelDescription
	dw FireBlastDescription
	dw FlamethrowerDescription
	dw EmberDescription
	dw FireSpinDescription
	dw SunnyDayDescription
	dw WillOWispDescription
	; WATER
	dw CrabhammerDescription
	dw WaterfallDescription
	dw HydroPumpDescription
	dw SurfDescription
	dw BubblebeamDescription
	dw OctazookaDescription
	dw WaterGunDescription
	dw BubbleDescription
	dw WhirlpoolDescription
	dw RainDanceDescription
	; GRASS
	dw SeedBombDescription
	dw RazorLeafDescription
	dw VineWhipDescription
	dw ConstrictDescription
	dw SolarbeamDescription
	dw PetalDanceDescription
	dw GigaDrainDescription
	dw MegaDrainDescription
	dw AbsorbDescription
	dw LeechSeedDescription
	dw StunSporeDescription
	dw SleepPowderDescription
	dw SporeDescription
	dw SynthesisDescription
	; ELECTRIC
	dw ThunderpunchDescription
	dw SparkDescription
	dw ThunderDescription
	dw ZapCannonDescription
	dw ThunderboltDescription
	dw ThundershockDescription
	dw ThunderWaveDescription
	; PSYCHIC_TYPE
	dw PsychicMDescription
	dw PsybeamDescription
	dw ConfusionDescription
	dw PsywaveDescription
	dw MirrorCoatDescription
	dw HypnosisDescription
	dw MeditateDescription
	dw AgilityDescription
	dw TeleportDescription
	dw BarrierDescription
	dw LightScreenDescription
	dw ReflectDescription
	dw AmnesiaDescription
	dw RestDescription
	; ICE
	dw IcicleCrashDescription
	dw IcePunchDescription
	dw IceShardDescription
	dw BlizzardDescription
	dw IceBeamDescription
	dw AuroraBeamDescription
	dw IcyWindDescription
	dw PowderSnowDescription
	dw MistDescription
	dw HazeDescription
	dw SuddenChillDescription
	dw HailDescription
	; DRAGON
	dw OutrageDescription
	dw DragonClawDescription
	dw DragonPulseDescription
	dw DragonbreathDescription
	dw DragonRageDescription
	dw TwisterDescription
	; DARK
	dw CrunchDescription
	dw BiteDescription
	dw FaintAttackDescription
	dw ThiefDescription
	dw PursuitDescription
	dw DarkPulseDescription
	; FAIRY
	dw MegaPunchDescription
	dw CometPunchDescription
	dw MoonblastDescription
	dw DisarmVoiceDescription
	dw SweetKissDescription
	dw CharmDescription
	dw MoonlightDescription
	; UBER
	dw AuraSphereDescription
	dw SkyAttackDescription
	dw EruptionDescription
	dw SacredFireDescription
	dw LifeDewDescription
	dw StormCallDescription
	dw InnerLightDescription
	dw SheerColdDescription
	dw AeroblastDescription
	dw FaeBladeDescription
.IndirectEnd::

InvalidMoveDescription:
	dtxt "?@"


KarateChopDescription:
	dtxt "Has a high criti-"
	line "cal hit ratio.@"


CometPunchDescription:
	dtxt "Repeatedly punches"
	line "2-5 times.@"

MegaPunchDescription:
	dtxt "A powerful punch"
	line "thrown very hard.@"

PayDayDescription:
	dtxt "Throws coins. Gets"
	line "them back later.@"

FirePunchDescription:
	dtxt "A fiery punch. May"
	line "cause a burn.@"

IcePunchDescription:
	dtxt "An icy punch. May"
	line "cause frostbite.@"

ThunderpunchDescription:
	dtxt "An electric punch."
	line "It may paralyze.@"

ScratchDescription:
	dtxt "Scratches with"
	line "sharp claws.@"



RazorWindDescription:
	dtxt "Traps the foe for"
	line "2-5 turns.@"

SwordsDanceDescription:
	dtxt "A dance that in-"
	line "creases ATTACK.@"

CutDescription:
	dtxt "Cuts using claws,"
	line "scythes, etc.@"

GustDescription:
	dtxt "Whips up a strong"
	line "gust of wind.@"

WingAttackDescription:
	dtxt "Strikes the target"
	line "with wings.@"


FlyDescription:
	dtxt "1st turn: Fly"
	line "2nd turn: Attack@"

BindDescription:
	dtxt "Binds the target"
	line "for 2-5 turns.@"

SlamDescription:
	dtxt "Slams the foe with"
	line "a tail, vine, etc.@"

VineWhipDescription:
	dtxt "Whips the foe with"
	line "slender vines.@"

StompDescription:
	dtxt "An attack that may"
	line "cause flinching.@"

DoubleKickDescription:
	dtxt "A double kicking"
	line "attack.@"

MegaKickDescription:
	dtxt "A powerful kicking"
	line "attack.@"


RollingKickDescription:
	dtxt "A fast, spinning"
	line "kick.@"


HeadbuttDescription:
	dtxt "An attack that may"
	line "make foe flinch.@"

HornAttackDescription:
	dtxt "Jabs with a toxic"
	line "horn. May poison.@"




BodySlamDescription:
	dtxt "An attack that may"
	line "cause paralysis.@"

WrapDescription:
	dtxt "Squeezes the foe"
	line "for 2-5 turns.@"

TakeDownDescription:
	dtxt "A tackle that also"
	line "hurts the user.@"

ThrashDescription:
	dtxt "Works 2-3 turns"
	line "and confuses user.@"

DoubleEdgeDescription:
	dtxt "A tackle that also"
	line "hurts the user.@"


PoisonStingDescription:
	dtxt "An attack that may"
	line "poison the target.@"

TwineedleDescription:
	dtxt "Jabs the foe twice"
	line "using stingers.@"

PinMissileDescription:
	dtxt "Fires pins that"
	line "strike 2-5 times.@"

LeerDescription:
	dtxt "Reduces the foe's"
	line "DEFENSE.@"

BiteDescription:
	dtxt "An attack that may"
	line "cause flinching.@"

GrowlDescription:
	dtxt "Reduces the foe's"
	line "ATTACK.@"

RoarDescription:
	dtxt "Scares wild foes"
	line "to end battle.@"

SingDescription:
	dtxt "May cause the foe"
	line "to fall asleep.@"

SupersonicDescription:
	dtxt "Sound waves that"
	line "cause confusion.@"

SonicboomDescription:
	dtxt "Always inflicts"
	line "20HP damage.@"

DisableDescription:
	dtxt "Disables the foe's"
	line "most recent move.@"

AcidDescription:
	dtxt "An attack that may"
	line "lower DEFENSE.@"

EmberDescription:
	dtxt "An attack that may"
	line "inflict a burn.@"

FlamethrowerDescription:
	dtxt "An attack that may"
	line "inflict a burn.@"

MistDescription:
	dtxt "Prevents stat"
	line "reduction.@"

WaterGunDescription:
	dtxt "Squirts water to"
	line "attack.@"

HydroPumpDescription:
	dtxt "A powerful water-"
	line "type attack.@"

SurfDescription:
	dtxt "A strong water-"
	line "type attack.@"

IceBeamDescription:
	dtxt "An attack that may"
	line "cause frostbite.@"

BlizzardDescription:
	dtxt "An attack that may"
	line "cause frostbite.@"

PsybeamDescription:
	dtxt "An attack that may"
	line "confuse the foe.@"

BubblebeamDescription:
	dtxt "An attack that may"
	line "lower SPEED.@"

AuroraBeamDescription:
	dtxt "An attack that may"
	line "lower ATTACK.@"

HyperBeamDescription:
	dtxt "1st turn: Attack"
	line "2nd turn: Rest@"

PeckDescription:
	dtxt "Jabs the foe with"
	line "a beak, etc.@"

DrillPeckDescription:
	dtxt "A strong, spin-"
	line "ning-peck attack.@"

SubmissionDescription:
	dtxt "An attack that al-"
	line "so hurts the user.@"


CounterDescription:
	dtxt "Returns a physical"
	line "blow double.@"

SeismicTossDescription:
	dtxt "The user's level"
	line "equals damage HP.@"

StrengthDescription:
	dtxt "A powerful physi-"
	line "cal attack.@"

AbsorbDescription:
	dtxt "Steals 1/2 of the"
	line "damage inflicted.@"

MegaDrainDescription:
	dtxt "Steals 1/2 of the"
	line "damage inflicted.@"

LeechSeedDescription:
	dtxt "Steals HP from the"
	line "foe on every turn.@"

GrowthDescription:
	dtxt "Raises the SPCL."
	line "ATK rating.@"

RazorLeafDescription:
	dtxt "Has a high criti-"
	line "cal hit ratio.@"

SolarbeamDescription:
	dtxt "1st turn: Prepare"
	line "2nd turn: Attack@"

PoisonpowderDescription:
	dtxt "A move that may"
	line "poison the foe.@"

StunSporeDescription:
	dtxt "A move that may"
	line "paralyze the foe.@"

SleepPowderDescription:
	dtxt "May cause the foe"
	line "to fall asleep.@"

PetalDanceDescription:
	dtxt "Works 2-3 turns"
	line "and confuses user.@"

StringShotDescription:
	dtxt "A move that lowers"
	line "the foe's SPEED.@"

DragonRageDescription:
	dtxt "Always inflicts"
	line "40HP damage.@"

FireSpinDescription:
	dtxt "Traps foe in fire"
	line "for 2-5 turns.@"

ThundershockDescription:
	dtxt "An attack that may"
	line "cause paralysis.@"

ThunderboltDescription:
	dtxt "An attack that may"
	line "cause paralysis.@"

ThunderWaveDescription:
	dtxt "A move that may"
	line "cause paralysis.@"

ThunderDescription:
	dtxt "An attack that may"
	line "cause paralysis.@"

RockThrowDescription:
	dtxt "Drops rocks on the"
	line "enemy.@"

EarthquakeDescription:
	dtxt "Tough but useless"
	line "vs. flying foes.@"


DigDescription:
	dtxt "1st turn: Burrow"
	line "2nd turn: Attack@"

ToxicDescription:
	dtxt "A poison move with"
	line "increasing damage.@"

ConfusionDescription:
	dtxt "An attack that may"
	line "cause confusion.@"

PsychicMDescription:
	dtxt "An attack that may"
	line "lower SPCL.DEF.@"

HypnosisDescription:
	dtxt "May put the foe to"
	line "sleep.@"

MeditateDescription:
	dtxt "Raises the user's"
	line "ATTACK.@"

AgilityDescription:
	dtxt "Sharply increases"
	line "the user's SPEED.@"

QuickAttackDescription:
	dtxt "Lets the user get"
	line "in the first hit.@"

RageDescription:
	dtxt "Raises ATTACK if"
	line "the user is hit.@"

TeleportDescription:
	dtxt "A move for fleeing"
	line "from battle.@"

NightShadeDescription:
	dtxt "The user's level"
	line "equals damage HP.@"

MimicDescription:
	dtxt "Copies a move used"
	line "by the foe.@"

ScreechDescription:
	dtxt "Sharply reduces"
	line "the foe's DEFENSE.@"

DoubleTeamDescription:
	dtxt "Heightens evasive-"
	line "ness.@"

RecoverDescription:
	dtxt "Restores HP by 1/2"
	line "the max HP.@"

HardenDescription:
	dtxt "Raises the user's"
	line "DEFENSE.@"

MinimizeDescription:
	dtxt "Heightens evasive-"
	line "ness.@"

SmokescreenDescription:
	dtxt "Lowers the foe's"
	line "accuracy.@"

ConfuseRayDescription:
	dtxt "A move that causes"
	line "confusion.@"


DefenseCurlDescription:
	dtxt "Heightens the"
	line "user's DEFENSE.@"

BarrierDescription:
	dtxt "Sharply increases"
	line "user's DEFENSE.@"

LightScreenDescription:
	dtxt "Ups SPCL.DEF with"
	line "a wall of light.@"

HazeDescription:
	dtxt "Eliminates all"
	line "stat changes.@"

ReflectDescription:
	dtxt "Raises DEFENSE"
	line "with a barrier.@"

FocusEnergyDescription:
	dtxt "Raises the criti-"
	line "cal hit ratio.@"


MetronomeDescription:
	dtxt "Randomly uses any"
	line "#MON move.@"

MirrorMoveDescription:
	dtxt "Counters with the"
	line "same move.@"

SelfdestructDescription:
	dtxt "Powerful but makes"
	line "the user faint.@"


LickDescription:
	dtxt "An attack that may"
	line "cause paralysis.@"


SludgeDescription:
	dtxt "An attack that may"
	line "poison the foe.@"

BoneClubDescription:
	dtxt "An attack that may"
	line "cause flinching.@"

FlareBlitzDescription:
	dtxt "May burn the foe."
	line "Also hurts user.@"

FireBlastDescription:
	dtxt "An attack that"
	line "may cause a burn.@"

WaterfallDescription:
	dtxt "An aquatic charge"
	line "attack.@"

ClampDescription:
	dtxt "Traps the foe for"
	line "2-5 turns.@"

SwiftDescription:
	dtxt "An attack that"
	line "never misses.@"

SkullBashDescription:
	dtxt "1st turn: Prepare"
	line "2nd turn: Attack@"

SpikeCannonDescription:
	dtxt "Fires spikes to"
	line "hit 2-5 times.@"

ConstrictDescription:
	dtxt "An attack that may"
	line "lower SPEED.@"

AmnesiaDescription:
	dtxt "Sharply raises the"
	line "user's SPCL.DEF.@"


SoftboiledDescription:
	dtxt "Restores HP by 1/2"
	line "the user's max HP.@"

HiJumpKickDescription:
	dtxt "May miss and hurt"
	line "the user.@"

GlareDescription:
	dtxt "A move that may"
	line "cause paralysis.@"

DreamEaterDescription:
	dtxt "Steals HP from a"
	line "sleeping victim.@"



LeechLifeDescription:
	dtxt "Steals 1/2 of the"
	line "damage inflicted.@"

LovelyKissDescription:
	dtxt "May cause the foe"
	line "to fall asleep.@"

SkyAttackDescription:
	dtxt "Sharply cuts the"
	line "foe's accuracy.@"

TransformDescription:
	dtxt "The user assumes"
	line "the foe's guise.@"

BubbleDescription:
	dtxt "An attack that may"
	line "reduce SPEED.@"


SporeDescription:
	dtxt "A move that"
	line "induces sleep.@"

FlashDescription:
	dtxt "Blinds the foe to"
	line "reduce accuracy.@"

PsywaveDescription:
	dtxt "Traps the foe for"
	line "2-5 turns.@"

SplashDescription:
	dtxt "Has no effect"
	line "whatsoever.@"


CrabhammerDescription:
	dtxt "Has a high criti-"
	line "cal hit ratio.@"


FurySwipesDescription:
	dtxt "Quickly scratches"
	line "2-5 times.@"

BonemerangDescription:
	dtxt "An attack that"
	line "strikes twice.@"

RestDescription:
	dtxt "Sleep for 2 turns"
	line "to fully recover.@"

RockSlideDescription:
	dtxt "An attack that may"
	line "cause flinching.@"

HyperFangDescription:
	dtxt "An attack that may"
	line "cause flinching.@"


ConversionDescription:
	dtxt "Change user's type"
	line "to a move's type.@"

TriAttackDescription:
	dtxt "Fires three kinds"
	line "of beams at once.@"

SuperFangDescription:
	dtxt "Cuts the foe's HP"
	line "by 1/2.@"

SlashDescription:
	dtxt "Has a high criti-"
	line "cal hit ratio.@"

SubstituteDescription:
	dtxt "Makes a decoy with"
	line "1/4 user's max HP.@"

StruggleDescription:
	dtxt "Used only if all"
	line "PP are exhausted.@"

SketchDescription:
	dtxt "Copies the foe's"
	line "move permanently.@"


ThiefDescription:
	dtxt "An attack that may"
	line "steal a held item.@"



NightmareDescription:
	dtxt "A sleeper loses"
	line "1/4 HP every turn.@"

FlameWheelDescription:
	dtxt "An attack that may"
	line "cause a burn.@"


CurseDescription:
	dtxt "Works differently"
	line "for ghost-types.@"

FlailDescription:
	dtxt "Stronger if the"
	line "user's HP is low.@"

Conversion2Description:
	dtxt "The user's type is"
	line "made resistant.@"

AeroblastDescription:
	dtxt "A vacuum blast"
	line "that may flinch.@"


ReversalDescription:
	dtxt "Stronger if the"
	line "user's HP is low.@"

SpiteDescription:
	dtxt "Cuts the PP of the"
	line "foe's last move.@"

PowderSnowDescription:
	dtxt "An attack that may"
	line "cause frostbite.@"

ProtectDescription:
	dtxt "Foils attack that"
	line "turn. It may fail.@"

MachPunchDescription:
	dtxt "A fast punch that"
	line "lands first.@"

ScaryFaceDescription:
	dtxt "Sharply reduces"
	line "the foe's SPEED.@"

FaintAttackDescription:
	dtxt "An attack that"
	line "never misses.@"

SweetKissDescription:
	dtxt "A move that causes"
	line "confusion.@"

BellyDrumDescription:
	dtxt "Reduces own HP to"
	line "maximize ATTACK.@"

SludgeBombDescription:
	dtxt "An attack that may"
	line "poison the foe.@"

MudSlapDescription:
	dtxt "Reduces the foe's"
	line "accuracy.@"

OctazookaDescription:
	dtxt "An attack that may"
	line "reduce accuracy.@"

SpikesDescription:
	dtxt "Hurts foes when"
	line "they switch out.@"

ZapCannonDescription:
	dtxt "An attack that"
	line "always paralyzes.@"

ForesightDescription:
	dtxt "Negates accuracy"
	line "reduction moves.@"

DestinyBondDescription:
	dtxt "The foe faints if"
	line "the user does.@"

PerishSongDescription:
	dtxt "Both user and foe"
	line "faint in 3 turns.@"

IcyWindDescription:
	dtxt "An icy attack that"
	line "lowers SPEED.@"

DetectDescription:
	dtxt "Shows foe's item;"
	line "finds hidden ones.@"


LockOnDescription:
	dtxt "Ensures the line"
	line "attack will hit.@"

OutrageDescription:
	dtxt "Works 2-3 turns"
	line "and confuses user.@"

SandstormDescription:
	dtxt "Inflicts damage"
	line "every turn.@"

GigaDrainDescription:
	dtxt "Steals 1/2 of the"
	line "damage inflicted.@"

EndureDescription:
	dtxt "Always leaves at"
	line "least 1HP.@"

CharmDescription:
	dtxt "Sharply lowers the"
	line "foe's ATTACK.@"

RolloutDescription:
	dtxt "Attacks 5 turns"
	line "with rising power.@"

FalseSwipeDescription:
	dtxt "Leaves the foe"
	line "with at least 1HP.@"

SwaggerDescription:
	dtxt "Causes confusion"
	line "and raises ATTACK.@"


SparkDescription:
	dtxt "An attack that may"
	line "cause paralysis.@"

FuryCutterDescription:
	dtxt "Successive hits"
	line "raise power.@"

SteelWingDescription:
	dtxt "Stiff wings strike"
	line "the foe.@"

MeanLookDescription:
	dtxt "Prevents fleeing"
	line "or switching.@"

AttractDescription:
	dtxt "Makes the opposite"
	line "gender infatuated.@"

SleepTalkDescription:
	dtxt "Randomly attacks"
	line "while asleep.@"

HealBellDescription:
	dtxt "Eliminates all"
	line "status problems.@"

ReturnDescription:
	dtxt "An attack that is"
	line "based on loyalty.@"

PresentDescription:
	dtxt "A bomb that may"
	line "restore HP.@"


SafeguardDescription:
	dtxt "Prevents all"
	line "status problems.@"

PainSplitDescription:
	dtxt "Adds user & foe's"
	line "HPs. Shares total.@"

SacredFireDescription:
	dtxt "May burn the foe."
	line "Makes it sunny.@"

MagnitudeDescription:
	dtxt "A ground attack"
	line "with random power.@"

DynamicpunchDescription:
	dtxt "An attack that"
	line "always confuses.@"

MegahornDescription:
	dtxt "A powerful charge"
	line "attack.@"

DragonbreathDescription:
	dtxt "A strong breath"
	line "attack.@"

BatonPassDescription:
	dtxt "Switches while"
	line "keeping effects.@"

EncoreDescription:
	dtxt "Makes the foe re-"
	line "peat 2-6 times.@"

PursuitDescription:
	dtxt "Heavily strikes"
	line "switching #MON.@"

RapidSpinDescription:
	dtxt "A high-speed"
	line "spinning attack.@"

SweetScentDescription:
	dtxt "Reduces the foe's"
	line "evasiveness.@"

IronTailDescription:
	dtxt "An attack that may"
	line "reduce DEFENSE.@"

MetalClawDescription:
	dtxt "An attack that may"
	line "up user's ATTACK.@"

VitalThrowDescription:
	dtxt "A 2nd-strike move"
	line "that never misses.@"

MorningSunDescription:
	dtxt "Restores HP"
	line "(varies by time).@"

SynthesisDescription:
	dtxt "Restores HP"
	line "(varies by time).@"

MoonlightDescription:
	dtxt "Restores HP"
	line "(varies by time).@"

HiddenPowerDescription:
	dtxt "The power varies"
	line "with the #MON.@"

CrossChopDescription:
	dtxt "Has a high criti-"
	line "cal hit ratio.@"

TwisterDescription:
	dtxt "Whips up a tornado"
	line "to attack.@"

RainDanceDescription:
	dtxt "Boosts water-type"
	line "moves for 5 turns.@"

SunnyDayDescription:
	dtxt "Boosts fire-type"
	line "moves for 5 turns.@"

CrunchDescription:
	dtxt "An attack that may"
	line "lower SPCL.DEF.@"

MirrorCoatDescription:
	dtxt "Counters a SPCL."
	line "ATK move double.@"

PsychUpDescription:
	dtxt "Copies the foe's"
	line "stat changes.@"

ExtremespeedDescription:
	dtxt "A powerful first-"
	line "strike move.@"

AncientpowerDescription:
	dtxt "An attack that may"
	line "raise all stats.@"

ShadowBallDescription:
	dtxt "An attack that may"
	line "lower SPCL.DEF.@"

RockSmashDescription:
	dtxt "An attack that may"
	line "lower DEFENSE.@"

WhirlpoolDescription:
	dtxt "Traps the foe for"
	line "2-5 turns.@"


MoonblastDescription:
	dtxt "An attack that may"
	line "lower SPCL.ATK.@"

WillOWispDescription:
	dtxt "A move that will"
	line "burn the foe."

SuddenChillDescription:
	dtxt "A move that will"
	line "freeze the foe."

HailDescription:
	dtxt "Inflicts damage"
	line "every turn.@"

DragonClawDescription:
	dtxt "Slashes with sharp"
	line "dragon claws.@"

DragonPulseDescription:
	dtxt "Fires a dragon"
	line "energy pulse.@"

AirSlashDescription:
	dtxt "Slashes with wings."
	line "May cause flinch.@"

ShadowClawDescription:
	dtxt "Slashes with a"
	line "shadow claw.@"

IronHeadDescription:
	dtxt "Strikes with iron"
	line "head. May flinch.@"

FlashCannonDescription:
	dtxt "Fires a steel beam."
	line "May lower SPCL.DEF.@"

PowerGemDescription:
	dtxt "Fires gem-like rays"
	line "at the foe.@"

IceShardDescription:
	dtxt "An ice shard thrown"
	line "to strike first.@"

IcicleCrashDescription:
	dtxt "Drops icicles on"
	line "foe. May cause flinch.@"

SeedBombDescription:
	dtxt "Explodes a barrage"
	line "of hard seeds.@"

XScissorDescription:
	dtxt "Slashes the foe"
	line "with crossed claws.@"

BugBuzzDescription:
	dtxt "A vibrating buzz"
	line "may lower SPCL.DEF.@"

DarkPulseDescription:
	dtxt "A dark pulse that"
	line "may cause flinching.@"

AuraSphereDescription:
	dtxt "Strikes first and"
	line "never misses.@"

DisarmVoiceDescription:
	dtxt "An attack that"
	line "never misses.@"

PoisonJabDescription:
	dtxt "A poisonous jab"
	line "that may poison.@"

HurricaneDescription:
	dtxt "Whips up a storm"
	line "that may confuse.@"

SheerColdDescription:
	dtxt "A one-hit KO that"
	line "brings hail.@"

InnerLightDescription:
	dtxt "Raises all stats"
	line "to the maximum.@"

EruptionDescription:
	dtxt "A fiery quake that"
	line "whips up sand.@"

StormCallDescription:
	dtxt "Calls lightning"
	line "and summons rain.@"

LifeDewDescription:
	dtxt "Fully heals user,"
	line "cures the party.@"

FaeBladeDescription:
	dtxt "A fey slash that"
	line "inflicts status.@"
