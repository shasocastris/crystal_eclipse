#!/usr/bin/env python3
"""Bake today's runtime winter patching into whole winter tilesets.

Reads data/tilesets/winter_tiles.asm and applies, offline and in the
runtime's order, what LoadWinterTiles and ApplyWinterBlocks do at map load:
tile runs into vTiles2, the cherry runs into vTiles5, block swaps, then the
BROWN/ROOF/GRAY/RED -> PAL_BG_GREEN recolor. Writes:

	gfx/tilesets/winter/<tileset>.png
	data/tilesets/winter/<tileset>_metatiles.bin
	data/tilesets/winter/<tileset>_attributes.bin

One-shot: it reads the tables the switch to twins deletes.
"""

import os
import re
import sys

from PIL import Image

TABLES = 'data/tilesets/winter_tiles.asm'
PAL = {'GRAY': 0, 'RED': 1, 'GREEN': 2, 'WATER': 3, 'YELLOW': 4, 'BROWN': 5, 'ROOF': 6, 'TEXT': 7}

# tileset -> (graphics it loads, vTiles2 runs, winter art, vTiles5 runs, cherry art)
GFX = {
	'johto': ('johto', 'WinterTilesJohto', 'seasonal/johto_winter', 'WinterTilesJohtoVRAM1', 'seasonal/johto_winter_cherry'),
	'johto_modern': ('johto_modern', 'WinterTilesJohtoModern', 'seasonal/johto_winter', None, None),
	'kanto': ('kanto', 'WinterTilesKanto', 'seasonal/kanto_winter', None, None),
	'park': ('park', 'WinterTilesPark', 'seasonal/park_winter', None, None),
}
BLOCKS = {
	'TILESET_JOHTO': 'johto',
	'TILESET_JOHTO_MODERN': 'johto_modern',
	'TILESET_BATTLE_TOWER_OUTSIDE': 'battle_tower_outside',
	'TILESET_KANTO': 'kanto',
	'TILESET_PARK': 'park',
}


def num(s):
	s = s.strip()
	return int(s[1:], 16) if s.startswith('$') else int(s)


def body(src, label):
	"""Lines of a table, from its label to the first blank line."""
	return src.split('\n' + label + ':\n', 1)[1].split('\n\n', 1)[0]


def runs(src, label):
	"""(dest tile, source tile, count) for each run in a winter_tiles table."""
	out = []
	for line in body(src, label).splitlines():
		m = re.match(r'\s*winter_\w*tiles\w*\s+([^;]+)', line)
		if m:
			out.append(tuple(num(a) for a in m.group(1).split(',')))
	assert out, label
	return out


def swaps(src, label):
	out = []
	for line in body(src, label).splitlines():
		m = re.match(r'\s*db\s+(\$\w+),\s*(\$\w+)', line)
		if m:
			out.append((num(m.group(1)), num(m.group(2))))
	return out


def recolor(src, label):
	"""128-entry table: palette a bank 0 tile must have to move to GREEN, or None."""
	text = body(src, label).split('winter_recolor_table', 1)[1]
	text = re.sub(r';[^\n]*', '', text).replace('\\', ' ')
	args = [a.strip() for a in text.split(',')]
	table = [None] * 128
	for i in range(0, len(args), 3):
		pal, first, end = PAL[args[i].removeprefix('PAL_BG_')], num(args[i + 1]), num(args[i + 2])
		for t in range(first, end):
			table[t] = pal  # later triples win, as in the macro
	return table


def patches(src):
	rows = re.findall(r'db (TILESET_\w+)\n\tdw (\w+), (\w+)', body(src, 'WinterBlockPatches'))
	return {BLOCKS[t]: (swaps(src, s) if s != '0' else [], recolor(src, r) if r != '0' else None)
		for t, s, r in rows}


def tile_boxes(im):
	w = im.width // 8
	return [(i % w * 8, i // w * 8, i % w * 8 + 8, i // w * 8 + 8) for i in range(w * (im.height // 8))]


def make_gfx(src, name):
	stem, run_label, art, run5_label, art5 = GFX[name]
	im = Image.open(f'gfx/tilesets/{stem}.png')
	assert im.mode == 'L'
	im = im.copy()
	boxes = tile_boxes(im)

	def paste(label, art, base):
		w = Image.open(f'gfx/tilesets/{art}.png')
		assert w.mode == 'L'
		wb = tile_boxes(w)
		for dest, first, count in runs(src, label):
			for k in range(count):
				im.paste(w.crop(wb[first + k]), boxes[base + dest + k][:2])

	paste(run_label, art, 0)  # vTiles2: png tiles $00-$7f
	if run5_label:
		paste(run5_label, art5, 128)  # vTiles5: png tiles $80-$ff
	return im


def make_blocks(name, swap_list, table):
	meta = bytearray(open(f'data/tilesets/{name}_metatiles.bin', 'rb').read())
	attr = bytearray(open(f'data/tilesets/{name}_attributes.bin', 'rb').read())
	for block, winter in swap_list:
		meta[block * 16:block * 16 + 16] = meta[winter * 16:winter * 16 + 16]
		attr[block * 16:block * 16 + 16] = attr[winter * 16:winter * 16 + 16]
	if table:
		for i, t in enumerate(meta):
			if t < 0x80 and table[t] is not None and attr[i] & 0x0f == table[t]:
				attr[i] = attr[i] & ~7 | PAL['GREEN']
	return bytes(meta), bytes(attr)


def main():
	os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
	src = open(TABLES).read()
	os.makedirs('gfx/tilesets/winter', exist_ok=True)
	os.makedirs('data/tilesets/winter', exist_ok=True)
	for name in GFX:
		make_gfx(src, name).save(f'gfx/tilesets/winter/{name}.png', optimize=True)
		print(f'gfx/tilesets/winter/{name}.png')
	for name, (swap_list, table) in patches(src).items():
		meta, attr = make_blocks(name, swap_list, table)
		open(f'data/tilesets/winter/{name}_metatiles.bin', 'wb').write(meta)
		open(f'data/tilesets/winter/{name}_attributes.bin', 'wb').write(attr)
		print(f'data/tilesets/winter/{name}_{{metatiles,attributes}}.bin: {len(swap_list)} swaps')
	return 0


if __name__ == '__main__':
	sys.exit(main())
