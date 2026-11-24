#!/usr/bin/env python3
"""Flag level-up moves learned too early for their power, and evo moves
that wild/trainer mons can never get.

Checks (data/pokemon/evos_attacks_*.asm):
  early      a damaging move is learned below the floor for its power.
             Power falls into a tier named for its Water anchor (TIERS):
               WATER_GUN    up to  50  near the start   (no floor)
               BUBBLEBEAM   55 -  79   early game       Lv.15+
               SURF         80 - 100   midgame          Lv.30+
               HYDRO_PUMP  105+        late game        Lv.50+
             LEARN_EVO_MOVEs are exempt.
  evo-level  a LEARN_EVO_MOVE has no plain level-up entry at one level below
             the evolution level, so wild and trainer mons (filled from the
             level-up list) never know it. Only level evolutions are checked.
  slower     a move the pre-evo learns at or after its evolution level must
             come strictly later for the evolved form (better stats, slower
             moves). Checked against the nearest ancestor that learns it, for
             level evolutions only; the evolved form's own evo moves are exempt.
  evo-final  a LEARN_EVO_MOVE on a species that still evolves; evo moves are
             for final evolutions only (cocoons in EVO_FINAL_EXEMPT excepted).
  evo-none   a LEARN_EVO_MOVE behind an item/trade/happiness evolution has no
             plain level-up entry at all (warning; pick a level by hand).

Usage:
  utils/move_level_lint.py                    # everything
  utils/move_level_lint.py --only early       # one check (repeatable)
  utils/move_level_lint.py --slack 3          # forgive moves up to 3 levels early
  utils/move_level_lint.py --species MAREEP --species FLAAFFY
  utils/move_level_lint.py --tiers            # print the power -> floor table

Exits 1 on any finding except evo-none.
"""

import argparse
import re
import sys

from trainer_lint import Dex, EVOS_FILES, Source, strip

# (highest power in tier, earliest level, anchor move)
TIERS = [(50, 1, 'WATER_GUN'), (79, 15, 'BUBBLEBEAM'), (100, 30, 'SURF'),
         (None, 50, 'HYDRO_PUMP')]

# Cocoons harden on evolving; that's the point of them.
EVO_FINAL_EXEMPT = {'METAPOD', 'KAKUNA'}

# Effective power for moves whose listed power misleads.
HITS = {'EFFECT_MULTI_HIT': 3, 'EFFECT_DOUBLE_HIT': 2, 'EFFECT_POISON_MULTI_HIT': 2}
SELF_KO = {'EFFECT_SELFDESTRUCT'}
# Fixed/variable damage: power isn't comparable, skip.
SKIP_EFFECTS = {'EFFECT_STATIC_DAMAGE', 'EFFECT_LEVEL_DAMAGE', 'EFFECT_SUPER_FANG',
                'EFFECT_SHEER_COLD', 'EFFECT_OHKO'}


def tier_for(power):
	for top, floor, name in TIERS:
		if top is None or power <= top:
			return floor, name


def floor_for(power):
	return tier_for(power)[0]


def parse_move_effects(src):
	"""MOVE -> (effect, power)."""
	out = {}
	for line in src.read('data/moves/moves.asm').splitlines():
		s = strip(line)
		if ';' not in line or not s.startswith('move '):
			continue
		a = [x.strip() for x in s[5:].split(',')]
		out[line.split(';', 1)[1].split(',')[0].strip()] = (a[0], int(a[1]))
	return out


def effective_power(effect, power):
	if power <= 1 or effect in SKIP_EFFECTS:
		return None
	if effect in SELF_KO:
		return power // 2
	return power * HITS.get(effect, 1)


def entry_lines(src, species):
	"""species -> {(level, move): 'file:line'}; also species -> label 'file:line'."""
	order, entries, labels = [], {}, {}
	for path in EVOS_FILES:
		cur, in_moves = None, False
		for n, line in enumerate(src.read(path).splitlines(), 1):
			s = strip(line)
			m = re.match(r'dw\s+(\w+EvosAttacks)$', s)
			if m:
				order.append(m.group(1))
				continue
			m = re.match(r'(\w+EvosAttacks):', s)
			if m:
				cur, in_moves = m.group(1), False
				entries[cur], labels[cur] = {}, f'{path}:{n}'
				continue
			if cur and s == 'db 0':
				if in_moves:
					cur = None
				in_moves = True
			elif cur and in_moves and s.startswith('dbw'):
				a = [x.strip() for x in s[3:].split(',')]
				lv = 0 if a[0] == 'LEARN_EVO_MOVE' else int(a[0])
				entries[cur].setdefault((lv, a[1]), f'{path}:{n}')
	by_sp = dict(zip(species, order))
	return ({sp: entries.get(lbl, {}) for sp, lbl in by_sp.items()},
	        {sp: labels.get(lbl, '?') for sp, lbl in by_sp.items()})


def level_evos_into(dex, sp):
	"""Levels at which sp is reached by an ungated level/stat evolution."""
	out, other = [], []
	for pre, e in dex.prevos.get(sp, []):
		if e['kind'] in ('LEVEL', 'STAT') and not e['gated'] and e['level'] > 1:
			out.append((e['level'], pre))
		else:
			other.append((e['kind'].lower() + ('' if not e['gated'] else ' (gated)'), pre))
	return out, other


def ancestor_levels(dex, sp, mv):
	"""[(ancestor, its level for mv, level it evolves at)] for the nearest
	ancestor on each level-evolution path that learns mv by plain level-up."""
	out = []
	for pre, e in dex.prevos.get(sp, []):
		if e['kind'] not in ('LEVEL', 'STAT') or e['gated'] or e['level'] <= 1:
			continue
		lvs = [lv for lv, m in dex.learnset[pre] if m == mv and lv]
		if lvs:
			out.append((pre, min(lvs), e['level']))
		else:
			out += ancestor_levels(dex, pre, mv)
	return out


def lint(dex, effects, opts):
	lines, labels = entry_lines(Source(), dex.species)
	wanted = {s.upper() for s in opts.species} if opts.species else None
	found = []  # (species, kind, where, msg)
	for sp in dex.species:
		if wanted and sp not in wanted:
			continue
		ls = dex.learnset[sp]
		levels, others = level_evos_into(dex, sp)

		if 'early' in opts.only:
			for lv, mv in ls:
				eff, pw = effects.get(mv, (None, 0))
				ep = effective_power(eff, pw)
				if ep is None:
					continue
				if lv == 0:
					continue  # evo moves are a deliberate power spike
				# an evolved form can't hold a move below the level it exists at
				at = max(lv, dex.min_level(sp))
				need = floor_for(ep)
				if at + opts.slack < need:
					tag = 'evo' if lv == 0 else f'Lv.{lv}'
					shown = f'{pw}' if ep == pw else f'{pw}~{ep}'
					found.append((sp, 'early', lines[sp].get((lv, mv), labels[sp]),
					              f'{mv} ({shown} power, {tier_for(ep)[1]} tier) '
					              f'at {tag}; floor Lv.{need}'))

		if 'slower' in opts.only:
			evo_moves = {mv for lv, mv in ls if lv == 0}
			mine = {}
			for lv, mv in ls:
				if lv:
					mine.setdefault(mv, lv)
			for mv, lv in mine.items():
				if mv in evo_moves:
					continue
				for anc, alv, elv in ancestor_levels(dex, sp, mv):
					if alv >= elv and lv <= alv:
						found.append((sp, 'slower', lines[sp].get((lv, mv), labels[sp]),
						              f'{mv} at Lv.{lv}, but {anc} learns it at Lv.{alv} '
						              f'(after evolving at {elv}); needs Lv.{alv + 1}+'))

		if 'evo-final' in opts.only and dex.evos[sp] and sp not in EVO_FINAL_EXEMPT:
			for mv in [mv for lv, mv in ls if lv == 0]:
				into = ', '.join(e['into'] for e in dex.evos[sp])
				found.append((sp, 'evo-final', lines[sp].get((0, mv), labels[sp]),
				              f'evo move {mv}, but {sp} still evolves (into {into})'))

		for mv in [mv for lv, mv in ls if lv == 0]:
			have = sorted(lv for lv, m in ls if m == mv and lv)
			where = lines[sp].get((0, mv), labels[sp])
			if levels and 'evo-level' in opts.only:
				for elv, pre in levels:
					if elv - 1 not in have:
						got = ', '.join(f'Lv.{x}' for x in have) or 'none'
						found.append((sp, 'evo-level', where,
						              f'evo move {mv}: needs `dbw {elv - 1}, {mv}` '
						              f'({pre} evolves at {elv}); level-up has {got}'))
			if not levels and not have and 'evo-none' in opts.only:
				how = ', '.join(f'{k} from {p}' for k, p in others) or 'no pre-evo'
				found.append((sp, 'evo-none', where,
				              f'evo move {mv} ({how}) has no level-up entry'))
	return found


def main():
	kinds = ['early', 'evo-level', 'slower', 'evo-final', 'evo-none']
	ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
	ap.add_argument('--only', action='append', choices=kinds)
	ap.add_argument('--slack', type=int, default=0, help='levels of grace below the floor')
	ap.add_argument('--species', action='append', help='only this species (repeatable)')
	ap.add_argument('--tiers', action='store_true', help='print power -> floor and exit')
	opts = ap.parse_args()
	opts.only = set(opts.only or kinds)

	if opts.tiers:
		lo = 0
		for top, floor, name in TIERS:
			rng = f'{lo + 1}-{top}' if top else f'{lo + 1}+'
			print(f'{name:<11} {rng:>8} power -> Lv.{floor}+')
			lo = top or lo
		return 0

	src = Source()
	dex = Dex(src)
	found = lint(dex, parse_move_effects(src), opts)
	counts = dict.fromkeys(kinds, 0)
	for sp, kind, where, msg in found:
		counts[kind] += 1
		print(f'{where}: {kind}: {sp}: {msg}')
	print(', '.join(f'{counts[k]} {k}' for k in kinds if k in opts.only), file=sys.stderr)
	return 1 if any(counts[k] for k in kinds if k != 'evo-none') else 0


if __name__ == '__main__':
	sys.exit(main())
