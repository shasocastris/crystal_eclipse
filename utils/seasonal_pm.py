#!/usr/bin/env python3
"""Make a scratch Polished Map++ project that opens maps with a season's twin tilesets.

usage: seasonal_pm.py [--season winter] [OUT]     (OUT defaults to ../eclipse_unversioned/winter_pm)

PM++ names a map's files after its header's TILESET_* constant
(gfx/tilesets/johto.png, data/tilesets/johto_metatiles.bin), so it cannot be
pointed at gfx/tilesets/winter/. OUT is a project of links instead: for each
tileset with a twin, the png, metatiles and attributes link to the twin;
collision and everything else link to the real files. PM++ saves through the
links, so edits land in the real repo: tile and block edits in the twin, map
and event edits in maps/.

The scratch data/maps/maps.asm is the one real copy. Maps the game keeps in
summer (not TOWN/ROUTE, or in the Orange Islands) are pointed at
TILESET_<NAME>_SUMMER, which links to the summer files, so every map opens as
the game draws it in that season. bg_tiles.pal holds the season's outdoor
palettes (MORN, DAY, NITE, then EVE in PM++'s DARKNESS slot, then INDOOR) and
roofs.pal links to roofs_<season>.pal when there is one.

Rerun after adding a map or tileset. OUT is deleted and rebuilt each time.
"""

import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_overworld as R

MARK = 'seasonal_pm.txt'


def link(src, dst):
	os.makedirs(os.path.dirname(dst), exist_ok=True)
	if os.path.lexists(dst):
		os.remove(dst)
	os.symlink(src, dst)


def pal_lines(pals):
	return ['\tRGB ' + ', '.join('%02d,%02d,%02d' % tuple(c >> 3 for c in rgb) for rgb in p) for p in pals]


def main(argv):
	repo = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
	os.chdir(repo)
	season = 'winter'
	if '--season' in argv:
		i = argv.index('--season')
		season = argv[i + 1]
		del argv[i:i + 2]
	out = os.path.abspath(argv[0] if argv else os.path.join('..', 'eclipse_unversioned', f'{season}_pm'))
	if season not in R.SEASONS:
		raise SystemExit(f'unknown season {season}')

	files = R.labelled_incbins('gfx/tilesets.asm')
	twins = {}  # TILESET_* -> (gfx stem, metatiles, attributes)
	for (sn, ts), stem in R.parse_seasonal_tilesets().items():
		if sn == season:
			twins[ts] = (R.gfx_stem(files[f'{stem}vTiles2GFX']), R.unlz(files[f'{stem}Meta']), R.unlz(files[f'{stem}Attr']))
	if not twins:
		raise SystemExit(f'no {season} twins in data/tilesets/seasonal_tilesets.asm')

	if os.path.exists(out) and os.listdir(out):
		if not os.path.exists(os.path.join(out, MARK)):
			raise SystemExit(f'{out} exists and was not made by seasonal_pm.py: not touching it')
		shutil.rmtree(out)
	os.makedirs(out, exist_ok=True)
	open(os.path.join(out, MARK), 'w').write(
		f'Scratch Polished Map++ project for {season}, made by utils/seasonal_pm.py from\n{repo}\n'
		'Everything here except data/maps/maps.asm and gfx/tilesets/bg_tiles.pal links into the repo.\n')
	open(os.path.join(out, 'main.asm'), 'w').write('; PM++ finds the project root by this file.\n')

	# Plain links: maps and their events, constants, roofs.
	for d in ('maps', 'constants', 'gfx/tilesets/roofs'):
		link(os.path.join(repo, d), os.path.join(out, d))

	# Tileset files: the real ones, then the twins and the _summer aliases over them.
	for d, pat in (('gfx/tilesets', r'.+\.(png|pal)$'), ('data/tilesets', r'.+_(metatiles\.bin|attributes\.bin|collision\.asm)$')):
		for f in os.listdir(d):
			if re.fullmatch(pat, f) and os.path.isfile(os.path.join(d, f)):
				link(os.path.join(repo, d, f), os.path.join(out, d, f))
	for ts, (gfx, meta, attr) in twins.items():
		name = ts.removeprefix('TILESET_').lower()
		for summer, twin, alias in (
				(f'gfx/tilesets/{name}.png', gfx + '.png', f'gfx/tilesets/{name}_summer.png'),
				(f'data/tilesets/{name}_metatiles.bin', meta, f'data/tilesets/{name}_summer_metatiles.bin'),
				(f'data/tilesets/{name}_attributes.bin', attr, f'data/tilesets/{name}_summer_attributes.bin'),
				(f'data/tilesets/{name}_collision.asm', None, f'data/tilesets/{name}_summer_collision.asm')):
			if not os.path.exists(summer):
				raise SystemExit(f'{summer} is missing: PM++ needs it to open {ts}')
			link(os.path.join(repo, summer), os.path.join(out, alias))
			if twin:
				link(os.path.join(repo, twin), os.path.join(out, summer))

	# Header copy: maps that stay summer use the alias, which PM++ reads as <name>_summer.
	orange = R.orange_landmarks()
	kept = []

	def header(m):
		name, ts, env, landmark = (a.strip() for a in m.group(2).split(',')[:4])
		if ts in twins and (env not in R.OUTDOOR_ENVS or landmark in orange):
			kept.append(name)
			return m.group(1) + m.group(2).replace(ts, ts + '_SUMMER', 1)
		return m.group(0)
	headers = re.sub(r'^(\s*map\s+)(.*)$', header, open('data/maps/maps.asm').read(), flags=re.M)
	os.makedirs(os.path.join(out, 'data/maps'), exist_ok=True)
	open(os.path.join(out, 'data/maps/maps.asm'), 'w').write(
		f'; Scratch copy for Polished Map++ ({season}): written by utils/seasonal_pm.py, edits here are lost.\n' + headers)

	# Palettes in PM++'s MORN, DAY, NITE, DARKNESS, INDOOR layout.
	sets = []
	for time in ('morn', 'day', 'nite', 'eve'):
		e = R.CSE(season, time)
		sets.append(e.env_pals(e.bg_pal, 'TOWN', e.time, season_rows=True))
	e = R.CSE(season, 'day')
	sets.append(e.env_pals(e.bg_pal, 'INDOOR', e.time))
	text = [f'; {season} outdoor palettes for Polished Map++, written by utils/seasonal_pm.py.',
		'; DARKNESS holds EVE; INDOOR is the plain indoor set.']
	for label, pals in zip(('morn', 'day', 'nite', 'eve (PM++ DARKNESS)', 'indoor'), sets):
		text += ['', f'; {label}'] + pal_lines(pals)
	link_pal = os.path.join(out, 'gfx/tilesets/bg_tiles.pal')
	os.remove(link_pal)
	open(link_pal, 'w').write('\n'.join(text) + '\n')
	if os.path.exists(f'gfx/tilesets/roofs_{season}.pal'):
		link(os.path.join(repo, f'gfx/tilesets/roofs_{season}.pal'), os.path.join(out, 'gfx/tilesets/roofs.pal'))

	print(f'{out}: {season} twins for {", ".join(sorted(t.removeprefix("TILESET_").lower() for t in twins))}')
	print(f'{len(kept)} maps on those tilesets stay summer (TILESET_*_SUMMER): {", ".join(kept)}')
	print(f'Open maps from {os.path.join(out, "maps")} in Polished Map++.')
	return 0


if __name__ == '__main__':
	sys.exit(main(sys.argv[1:]))
