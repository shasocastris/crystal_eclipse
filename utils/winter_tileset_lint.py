#!/usr/bin/env python3
"""Check the winter twin tilesets against summer (run by the Makefile).

Fails when a twin's block count differs from summer's, so maps and collision
would read different blocks in winter, or when sync.txt is broken. Warns when
the twin is out of date with summer or was edited without being listed in
data/tilesets/winter/sync.txt. utils/winter_sync.py fixes most warnings.

Reads the built .2bpp files, not the pngs, so it needs no PIL.
"""

import glob
import os
import sys

import winter_sync as W

LINT = {
	'synced': 'summer changed and the twin has the old version: run utils/winter_sync.py',
	'new': 'missing from the twin: run utils/winter_sync.py',
	'hand': 'edited by hand in winter but not listed in sync.txt',
	'conflict': 'changed in both summer and winter since the last sync',
	'unknown': 'differs from summer, no sync hash: run utils/winter_sync.py',
	'kept': 'summer changed under the hand-drawn winter version: check it, then run utils/winter_sync.py',
	'past_end': 'listed in sync.txt but past the end of summer\'s blockset',
}


def main():
	os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
	errors, warnings = [], []
	sections = W.parse_rules()
	hashes = W.load_hashes()
	if not hashes:
		warnings.append(f'{W.HASHES} is missing: run utils/winter_sync.py')
	have = {('gfx', os.path.basename(p)[:-4]) for p in glob.glob('gfx/tilesets/winter/*.png')}
	have |= {('blocks', os.path.basename(p)[:-len('_metatiles.bin')])
		for p in glob.glob('data/tilesets/winter/*_metatiles.bin')}
	for kind, name in sorted(have - set(sections)):
		errors.append(f'{name}: winter {kind} with no [{kind} {name}] section in {W.RULES}')
	for (kind, name), rules in sections.items():
		if (kind, name) not in have:
			errors.append(f'{name}: [{kind} {name}] in {W.RULES} but no twin files')
			continue
		summer, twin = W.load_set(kind, name, from_png=False)
		if kind == 'blocks' and len(summer) != len(twin):
			errors.append(f'{name}: summer has {len(summer)} blocks, winter {len(twin)}: '
				'maps would read different blocks in winter')
		_, _, findings = W.plan(kind, name, rules, summer, twin, hashes)
		item = 'tile' if kind == 'gfx' else 'block'
		for i, status in findings:
			if kind == 'blocks' and status == 'new' and len(summer) != len(twin):
				continue  # already an error
			(errors if status == 'past_end' else warnings).append(f'{name} {item} ${i:02x}: {LINT[status]}')
	for w in warnings:
		print(f'winter_tileset_lint: warning: {w}', file=sys.stderr)
	for e in errors:
		print(f'winter_tileset_lint: error: {e}', file=sys.stderr)
	return 1 if errors else 0


if __name__ == '__main__':
	sys.exit(main())
