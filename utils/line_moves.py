#!/usr/bin/env python3
"""Compact moveset dump for a whole evolution line, for docs/moveset_review.md.

Usage:
  utils/line_moves.py PIKACHU            # the line containing PIKACHU
  utils/line_moves.py PIKACHU --no-tm    # level-up only
  utils/line_moves.py --list             # every line, one per row, dex order

Stats print as HP/Atk/Def/SpA/SpD/Spe =total.
Moves print as NAME:TYP+power, P/S for physical/special; status moves bare.
Lv 0 = LEARN_EVO_MOVE. TM/HM shows the set shared by the line, then + extras per member.
"""

import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trainer_lint import Dex, Source, strip  # noqa: E402

TYPE_ABBR = {'FIGHTING': 'FGT', 'FIRE': 'FIR', 'FAIRY': 'FAI', 'PSYCHIC_TYPE': 'PSY',
             'CURSE_TYPE': '???', 'GHOST': 'GHO', 'GROUND': 'GRD', 'GRASS': 'GRA'}


def lines_of(dex):
	par = {s: s for s in dex.species}

	def find(x):
		while par[x] != x:
			par[x] = par[par[x]]
			x = par[x]
		return x

	for sp, ev in dex.evos.items():
		for e in ev:
			par[find(sp)] = find(e['into'])
	def stage(s):
		return 1 + max((stage(p) for p, _ in dex.prevos.get(s, [])), default=-1)

	groups = {}
	for s in dex.species:
		groups.setdefault(find(s), []).append(s)
	for g in groups.values():
		g.sort(key=lambda s: (stage(s), dex.species.index(s)))
	return sorted(groups.values(), key=lambda g: min(dex.species.index(s) for s in g))


def base_stats(src, sp):
	path = f'data/pokemon/base_stats/{sp.lower()}.asm'
	if not os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), path)):
		return None, None
	rows = [strip(l) for l in src.read(path).splitlines()]
	stats = types = None
	for r in rows:
		m = re.match(r'db\s+(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)$', r)
		if m and stats is None:
			stats = [int(x) for x in m.groups()]
		m = re.match(r'db\s+(\w+),\s*(\w+)$', r)
		if m and types is None and stats is not None:
			types = [TYPE_ABBR.get(t, t[:3]) for t in dict.fromkeys(m.groups())]
	return stats, types


def fmt_move(dex, mv):
	t, cat, p = dex.moves.get(mv, (None, None, 0))
	if not t or cat == 'STATUS' or p == 0:
		return mv
	return f'{mv}:{TYPE_ABBR.get(t, t[:3])}{cat[0]}{"var" if p == 1 else p}'


def dump(dex, src, line, show_tm):
	for sp in line:
		stats, types = base_stats(src, sp)
		head = sp
		if types:
			hp, atk, de, spd, sat, sdf = stats
			head += f' [{"/".join(types)}] {hp}/{atk}/{de}/{sat}/{sdf}/{spd} ={sum(stats)}'
		evo = '; '.join(
			f'->{e["into"]} {e["kind"]} {e["detail"]}{" (gated)" if e["gated"] else ""}'
			for e in dex.evos[sp])
		print(head + (f'  {evo}' if evo else ''))
		print('  ' + ', '.join(f'{lv} {fmt_move(dex, mv)}' for lv, mv in dex.learnset[sp]))
		tut = sorted(dex.tutor.get(sp, ()))
		if tut:
			print('  tutor: ' + ', '.join(tut))
	if not show_tm:
		return
	sets = [set(dex.tmhm[s]) for s in line]
	common = set.intersection(*sets)
	print('TM/HM (all): ' + ', '.join(sorted(common)))
	for s, st in zip(line, sets):
		plus = sorted(st - common)
		if plus:
			print(f'  {s}: +' + ' +'.join(plus))


def main():
	ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
	ap.add_argument('species', nargs='*')
	ap.add_argument('--no-tm', action='store_true')
	ap.add_argument('--list', action='store_true')
	opts = ap.parse_args()

	src = Source()
	dex = Dex(src)
	lines = lines_of(dex)
	if opts.list:
		for i, l in enumerate(lines, 1):
			print(f'{i:3} ' + ' '.join(l))
		return
	for i, name in enumerate(opts.species):
		name = name.upper()
		line = next((l for l in lines if name in l), None)
		if not line:
			sys.exit(f'unknown species {name}')
		if i:
			print()
		dump(dex, src, line, not opts.no_tm)


if __name__ == '__main__':
	main()
