#!/usr/bin/env python3
"""Union Cave B2F expanded: vanilla 10x18 -> 18x24. All of vanilla kept at cols 0-9 rows 0-17;
an east lake strip and a south band widen the Lapras lake."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cgrid import *
W = 18
EAST = [  # cols 10-17, rows 0-17 (Pillar Lake + waterfall alcove)
	'HHHHHHHH',
	'HHHHLLLH',
	'HHHHLWLH',
	'HHHHHFHH',
	'WWWHHFHH',
	'WWWWWWWH',
	'HWWWWWWH',
	'HWWHHWWH',
	'HWWHHWWH',
	'HWWWWWWH',
	'HHWWWLLH',
	'HHWWWLLH',
	'HHHWWWWH',
	'HHHWWWWH',
	'WWWWWWWH',
	'WWWWWLLH',
	'HWWWWLLH',
	'HWWWWWWH',
]
SOUTH = [  # rows 18-23 full width (Lapras lake)
	'HHWWWWWWWWWWWWWWWH',
	'HHWWWLLWWWWHHWWWWH',
	'HHWWWLLWWWWHHWWLLH',
	'HHHWWWWWWWWWWWWLLH',
	'HHHHWWWWWWWWWWHHHH',
	'HHHHHHHHHHHHHHHHHH',
]
M = Map(['?' * 10 + r for r in EAST] + SOUTH)
M.paste(vanilla('UnionCaveB2F'), 0, 0, 10, 18, 0, 0)
for x, y in ((9, 4), (9, 5), (9, 14), (9, 15)) + tuple((x, 17) for x in range(3, 8)):
	M.set(x, y, 'W')
b = M.build(seed=13)
print('thin rock:', thin(M))
HERE = os.path.dirname(os.path.abspath(__file__))
emit('ucb2f.amap', b, W, open(os.path.join(HERE, 'ucb2f_header.txt')).read(),
	open(os.path.join(HERE, 'ucb2f_objs.txt')).read())
