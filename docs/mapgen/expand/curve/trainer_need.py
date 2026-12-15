#!/usr/bin/env python3
"""Rough trainer-battle need per spine stage vs trainers on the spine now.

Run from the repo root: python3 docs/mapgen/expand/curve/trainer_need.py
Model: 4-mon team, medium-fast growth, avg base exp 140, 2.2 mons per
trainer, x1.5 trainer bonus, arrive at each boss ~2 under its ace.
It's a sizing guide, not a target.
"""
import glob, re

BOSSES = [("start", 5), ("Falkner", 13), ("Bugsy", 20), ("Whitney", 24),
          ("Morty", 30), ("Pryce", 36), ("Chuck", 40), ("Jasmine", 45),
          ("Clair", 54), ("Champion", 60)]

STAGES = [
    ["Route29", "Route30", "Route31", "SproutTower*", "VioletGym"],
    ["Route32", "UnionCave*", "Route33", "SlowpokeWell*", "AzaleaGym"],
    ["IlexForest", "Route34", "GoldenrodGym"],
    ["Route35", "NationalPark", "Route36", "Route37", "BurnedTower*", "EcruteakGym"],
    ["Route42", "MountMortar*", "Route43", "LakeOfRage", "TeamRocketBase*", "MahoganyGym"],
    ["Route38", "Route39", "OlivineLighthouse*", "Route40", "Route41", "CianwoodGym", "WhirlIsland*"],
    ["OlivineGym"],
    ["RadioTower*", "GoldenrodUnderground*", "Route44", "IcePath*", "BlackthornGym*"],
    ["DragonsDen*", "Route45", "Route46", "Route27", "Route26", "TohjoFalls", "VictoryRoad", "DarkCave*"],
]

TEAM, BASE, MONS_PER_TRAINER = 4, 140, 2.2


def spine_trainers(patterns):
    n = 0
    for p in patterns:
        for f in glob.glob(f"maps/{p}.asm"):
            n += len(re.findall(r"OBJECTTYPE_TRAINER", open(f).read()))
    return n


total_need = total_have = 0
print(f"{'stage':<20}{'levels':>8}{'need':>6}{'have':>6}{'gap':>6}")
for i, ((a, la), (b, lb)) in enumerate(zip(BOSSES, BOSSES[1:])):
    start = 5 if a == "start" else la - 2
    tgt = lb - 2
    need = (tgt ** 3 - start ** 3) * TEAM
    per = BASE * (start + tgt) / 2 / 7 * 1.5 * MONS_PER_TRAINER
    need_n = round(need / per)
    have = spine_trainers(STAGES[i])
    total_need += need_n
    total_have += have
    print(f"{a + '->' + b:<20}{f'{start}-{tgt}':>8}{need_n:>6}{have:>6}{have - need_n:>6}")
print(f"{'total':<20}{'':>8}{total_need:>6}{total_have:>6}{total_have - total_need:>6}")
