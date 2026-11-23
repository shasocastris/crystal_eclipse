#!/usr/bin/env python3
"""Union Cave B1F expanded: vanilla 10x18 -> 18x24. Vanilla rows 0-11 (cols 0-9) kept in place;
vanilla's solid rows 12-13 become the 6-row Dig Site band; vanilla rows 14-17 move down 4."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cgrid import *
W = 18
EAST_N = [  # cols 10-17, rows 0-11 (Boulder Hall)
	'HHHHHHHH',
	'HHHLLLLH',
	'HHLLoLLH',
	'HLLLHHLH',
	'LLLLHHLH',
	'HLLLLLLH',
	'HHLoLLoH',
	'HHHHbHHH',
	'HHHHbHHH',
	'HHLLLLLH',
	'HHOLLLoH',
	'HHHLLLLH',
]
BAND = [  # rows 12-17 full width (Dig Site)
	'HHHHHHHHHHHHHLLLLH',
	'HHHHHHHHHHHHHLoLLH',
	'HHHLLoLLHHLLLLLoLH',
	'HHLLLLLLLLLLOLLLLH',
	'HHHLoLLHHHLLOOLLLH',
	'HHHHHHHHHHHHHLLLLH',
]
EAST_S = [  # cols 10-17, rows 18-23 (Underground river)
	'HHHWWWWH',
	'LLLWWWWH',
	'HHWWWLLH',
	'HHWWWLLH',
	'HWWWWWWH',
	'HHHHHHHH',
]
rows = (['?' * 10 + r for r in EAST_N] + BAND + ['?' * 10 + r for r in EAST_S[:4]]
	+ ['H' * 10 + r for r in EAST_S[4:]])
M = Map(rows)
v = vanilla('UnionCaveB1F')
M.paste(v, 0, 0, 10, 12, 0, 0)
M.paste(v, 0, 14, 10, 4, 0, 18)
for x, y in ((9, 4), (9, 19)):
	M.set(x, y, 'L')
b = M.build(seed=12)
print('thin rock:', thin(M))
HERE = os.path.dirname(os.path.abspath(__file__))
emit('ucb1f.amap', b, W, open(os.path.join(HERE, 'ucb1f_header.txt')).read(),
	open(os.path.join(HERE, 'ucb1f_objs.txt')).read())
