#!/usr/bin/env python3
"""Union Cave 1F expanded: vanilla 10x20 -> 18x24. Vanilla rows 0-8 and 9-19 pasted at cols 0-9,
with a 4-row Gallery band between them and an 8-column east strip."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cgrid import *
W = 18
EAST_N = [  # cols 10-17, rows 0-8 (Hikers' Rest)
	'HHHHHHHH',
	'HHHLLLHH',
	'HHLLWWLH',
	'HoLLWWLH',
	'HLLLLLoH',
	'HLLoLLLH',
	'LLLLHHLH',
	'LLLLHHLH',
	'HHHLLLLH',
]
BAND = [  # rows 9-12 full width (Gallery)
	'HHHHHHHHLHHHHvvvvH',
	'HHHLoLLLLLLHHLLLoH',
	'HHHLLOHHLLoLLLLLLH',
	'HHHHHHHHLHHHHHHHHH',
]
EAST_S = [  # cols 10-17, rows 13-23 (Echo Pool)
	'HHHHHHHH',
	'HHLLLLLH',
	'HHLWWWLH',
	'HLLWWWWH',
	'HLWWLLWH',
	'HLWWWWWH',
	'LLLWWWLH',
	'HLLLWLLH',
	'HHLLLLoH',
	'HHHHHHHH',
	'HHHHHHHH',
]
rows = ['?' * 10 + r for r in EAST_N] + BAND + ['?' * 10 + r for r in EAST_S]
M = Map(rows)
v = vanilla('UnionCave1F')
M.paste(v, 0, 0, 10, 9, 0, 0)
M.paste(v, 0, 9, 10, 11, 0, 13)
for x, y in ((9, 6), (9, 7), (9, 19)):  # openings into the east strip
	M.set(x, y, 'L')
b = M.build(seed=11)
print('thin rock:', thin(M))
HERE = os.path.dirname(os.path.abspath(__file__))
head = open(os.path.join(HERE, 'uc1f_header.txt')).read()
objs = open(os.path.join(HERE, 'uc1f_objs.txt')).read()
emit('uc1f.amap', b, W, head, objs)
