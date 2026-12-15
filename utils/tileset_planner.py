#!/usr/bin/env python3
"""Build the tileset planner page from a sheet of assembled tile pieces.

Usage: python3 utils/tileset_planner.py [--sheet PNG] [--out HTML]

The output embeds the sheet, so keep it out of the repo (default:
../eclipse_unversioned/tileset_planner/index.html).
"""

import argparse
import base64
import collections
import glob
import json
import os
import re

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
PARENT = os.path.dirname(REPO)
TEMPLATE = os.path.join(HERE, 'tileset_planner.html')

SOURCES = {
	'Gen2': ['pokecrystal/gfx/tilesets', 'pokegold/gfx/tilesets'],
	'SW97': ['pokegold-spaceworld/gfx/tilesets'],
	'Gen1': ['pokered/gfx/tilesets', 'pokeyellow/gfx/tilesets'],
}
TILE_CAPACITY = 383  # 3 x 128 slots, $7f of vTiles2 is never loaded
BLOCK_CAPACITY = 256


def canon(t):
	"""Key a tile so that its flipped copies compare equal."""
	h = tuple(r[::-1] for r in t)
	return min(t, h, t[::-1], h[::-1])


def png_tiles(path):
	"""Distinct canonical 8x8 tiles of a greyscale tileset PNG (0 = white)."""
	im = Image.open(path).convert('L')
	w, h = im.size
	px = im.load()
	out = []
	for ty in range(0, h - 7, 8):
		for tx in range(0, w - 7, 8):
			out.append(canon(tuple(
				tuple(3 - round(px[tx + i, ty + j] * 3 / 255) for i in range(8))
				for j in range(8))))
	return out


def sheet_pieces(path):
	im = Image.open(path).convert('RGB')
	w, h = im.size
	px = im.load()
	bg = px[w - 1, 0]

	def shade(c):
		l = sum(c) / 3
		return 3 if l < 42 else 2 if l < 128 else 1 if l < 214 else 0

	seen = bytearray(w * h)
	pieces = []
	for y in range(h):
		for x in range(w):
			if seen[y * w + x] or px[x, y] == bg:
				continue
			stack = [(x, y)]
			seen[y * w + x] = 1
			x0 = x1 = x
			y0 = y1 = y
			while stack:
				a, b = stack.pop()
				x0, x1, y0, y1 = min(x0, a), max(x1, a), min(y0, b), max(y1, b)
				for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
					if 0 <= c < w and 0 <= d < h and not seen[d * w + c] and px[c, d] != bg:
						seen[d * w + c] = 1
						stack.append((c, d))
			pw, ph = x1 - x0 + 1, y1 - y0 + 1
			if pw < 8 or ph < 8 or pw % 8 or ph % 8:
				continue
			tiles = []
			tinted = False
			for ty in range(y0, y1 + 1, 8):
				for tx in range(x0, x1 + 1, 8):
					rows = []
					for j in range(8):
						row = []
						for i in range(8):
							c = px[tx + i, ty + j]
							if max(c) - min(c) > 8:
								tinted = True
							row.append(shade(c))
						rows.append(tuple(row))
					tiles.append(canon(tuple(rows)))
			pieces.append({'x': x0, 'y': y0, 'w': pw, 'h': ph, 'tiles': tiles, 'tinted': tinted})
	return im, pieces


def group_pieces(pieces, split_x):
	"""Group pieces into the sheet's rows, per half (interior / exterior)."""
	for half, name in ((0, 'Interior'), (1, 'Exterior')):
		side = sorted((p for p in pieces if (p['x'] >= split_x) == half), key=lambda p: (p['y'], p['x']))
		band, bottom = 0, -1
		for p in side:
			if p['y'] > bottom:
				band += 1
			bottom = max(bottom, p['y'] + p['h'] - 1)
			p['group'] = f'{name} {band:03d}'


def eclipse_tilesets():
	maps = collections.Counter(re.findall(r'^\s*map \w+, TILESET_(\w+),',
		open(os.path.join(REPO, 'data/maps/maps.asm')).read(), re.M))
	consts = re.findall(r'^\s*const TILESET_(\w+)',
		open(os.path.join(REPO, 'constants/tileset_constants.asm')).read(), re.M)
	out = []
	for c in consts:
		name = c.lower()
		png = os.path.join(REPO, 'gfx/tilesets', name + '.png')
		meta = os.path.join(REPO, 'data/tilesets', name + '_metatiles.bin')
		if not os.path.exists(png):
			continue
		tiles = png_tiles(png)
		blank = canon(((0,) * 8,) * 8)
		while len(tiles) > 1 and tiles[-1] == blank:
			tiles.pop()
		out.append({
			'name': name,
			'slots': len(tiles),
			'tiles': set(tiles),
			'blocks': os.path.getsize(meta) // 16 if os.path.exists(meta) else 0,
			'maps': maps.get(c, 0),
		})
	return out


def main():
	ap = argparse.ArgumentParser()
	ap.add_argument('--sheet', default=os.path.join(REPO, 'gfx/references/pokemon_tiles.png'))
	ap.add_argument('--out', default=os.path.join(PARENT, 'eclipse_unversioned/tileset_planner/index.html'))
	args = ap.parse_args()

	im, pieces = sheet_pieces(args.sheet)
	group_pieces(pieces, im.size[0] // 2 + 100)

	# Index only the tiles the sheet uses; nothing else affects a cost.
	index = {}
	for p in pieces:
		p['t'] = [index.setdefault(t, len(index)) for t in p['tiles']]

	source_sets = {}
	for label, dirs in SOURCES.items():
		s = set()
		for d in dirs:
			for f in glob.glob(os.path.join(PARENT, d, '**/*.png'), recursive=True):
				s.update(png_tiles(f))
		source_sets[label] = s

	blank = canon(((0,) * 8,) * 8)
	for p in pieces:
		matched = collections.Counter()
		exclusive = collections.Counter()
		unmatched = 0
		for t in set(p['tiles']) - {blank}:
			hits = [k for k, s in source_sets.items() if t in s]
			unmatched += not hits
			for k in hits:
				matched[k] += 1
			if len(hits) == 1:
				exclusive[hits[0]] += 1
		total = len(set(p['tiles']) - {blank}) or 1
		if exclusive:
			origin = exclusive.most_common(1)[0][0]
		elif matched:
			origin = 'Common'
		else:
			origin = 'Other'
		if unmatched * 2 > total:
			origin = 'Other'
		p['origin'] = origin
		p['match'] = {k: round(100 * v / total) for k, v in matched.items()}

	tilesets = eclipse_tilesets()
	data = {
		'tileCapacity': TILE_CAPACITY,
		'blockCapacity': BLOCK_CAPACITY,
		'numTiles': len(index),
		'pieces': [{
			'id': i, 'x': p['x'], 'y': p['y'], 'w': p['w'], 'h': p['h'],
			't': p['t'], 'g': p['group'], 'o': p['origin'], 'm': p['match'],
			'tint': p['tinted'],
		} for i, p in enumerate(pieces)],
		'tilesets': [{
			'name': ts['name'], 'slots': ts['slots'], 'blocks': ts['blocks'], 'maps': ts['maps'],
			'have': sorted(index[t] for t in ts['tiles'] if t in index),
		} for ts in tilesets],
	}

	with open(args.sheet, 'rb') as f:
		sheet_b64 = base64.b64encode(f.read()).decode()
	html = open(TEMPLATE).read()
	html = html.replace('/*DATA*/null', json.dumps(data, separators=(',', ':')))
	html = html.replace('SHEET_DATA_URL', 'data:image/png;base64,' + sheet_b64)
	os.makedirs(os.path.dirname(args.out), exist_ok=True)
	with open(args.out, 'w') as f:
		f.write(html)

	origins = collections.Counter(p['origin'] for p in pieces)
	print(f'{len(pieces)} pieces, {len(index)} unique tiles, {len(tilesets)} tilesets')
	print('origins:', dict(origins))
	print('wrote', args.out)


if __name__ == '__main__':
	main()
