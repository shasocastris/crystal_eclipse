#!/usr/bin/env python3
"""Bring the winter twin tilesets up to date with summer.

usage: winter_sync.py [NAME ...] [--dry-run] [--force]

A twin is its summer tileset plus the differences listed in
data/tilesets/winter/sync.txt: winter tile slots, hand-drawn blocks, and the
palette moves applied to every other block. This copies summer's tiles into
the other slots and rebuilds the other blocks from summer with the palette
moves, then records what each tile and block looked like in
data/tilesets/winter/sync_hashes.txt.

Blocks listed under `example` are built from the hand-drawn (`keep`) blocks
instead: each cell takes the winter cell found at the same spot of the same
summer layout on a map, so pieces of a hand-drawn structure rearranged into
new blocks keep its winter look. Cells with no such match get the plain rule
and are reported.

The hashes tell a summer edit from a winter one. A twin block that was edited
by hand but isn't listed under `keep` is left alone and reported; --force
overwrites it. NAME limits the run to those [gfx]/[blocks] sections.
"""

import hashlib
import math
import os
import re
import sys
from collections import Counter

RULES = 'data/tilesets/winter/sync.txt'
HASHES = 'data/tilesets/winter/sync_hashes.txt'
PAL = {'GRAY': 0, 'RED': 1, 'GREEN': 2, 'WATER': 3, 'YELLOW': 4, 'BROWN': 5, 'ROOF': 6, 'TEXT': 7}
TILE = 16  # bytes of 2bpp
BLOCK = 16  # metatile bytes, then as many attribute bytes
BLANK = bytes(TILE)
ROW = 16  # tiles per png row


def num(s):
	return int(s[1:], 16) if s.startswith('$') else int(s)


def ids(words):
	out = []
	for w in words:
		a, _, b = w.partition('-')
		out += range(num(a), num(b or a) + 1)
	return out


def parse_rules(path=RULES):
	"""{('gfx' | 'blocks', name): {'tiles' | 'keep': set, 'recolor': [(from, to) or None] * 128}}"""
	sections, cur = {}, None
	for n, line in enumerate(open(path), 1):
		words = line.split(';', 1)[0].split()
		if not words:
			continue
		m = re.fullmatch(r'\[(gfx|blocks) (\w+)\]', ' '.join(words))
		if m:
			cur = sections.setdefault((m.group(1), m.group(2)),
				{'tiles': set(), 'keep': set(), 'example': set(), 'like': {}, 'recolor': [None] * 128})
			continue
		if cur is None:
			raise SystemExit(f'{path}:{n}: rule before any [section]')
		key, args = words[0], words[1:]
		if key == 'example' and 'like' in args:
			k = args.index('like')
			if len(args) != k + 2:
				raise SystemExit(f'{path}:{n}: `example BLOCKS like BLOCK` takes one block after like')
			blocks = ids(args[:k])
			cur['example'].update(blocks)
			cur['like'].update((b, num(args[k + 1])) for b in blocks)
		elif key in ('tiles', 'keep', 'example'):
			cur[key].update(ids(args))
		elif key == 'recolor' and len(args) == 3 and args[1] in PAL and args[2] in PAL:
			for t in ids(args[:1]):
				if t >= 0x80:
					raise SystemExit(f'{path}:{n}: recolor only covers bank-0 tiles $00-$7f')
				cur['recolor'][t] = (PAL[args[1]], PAL[args[2]])
		else:
			raise SystemExit(f'{path}:{n}: cannot read {line.strip()!r}')
	for (kind, name), rules in sections.items():
		both = rules['keep'] & rules['example']
		if both:
			raise SystemExit(f'{path}: [{kind} {name}] lists ' + ' '.join(f'${b:02x}' for b in sorted(both))
				+ ' under both keep and example')
		for b, like in rules['like'].items():
			if like not in rules['keep']:
				raise SystemExit(f'{path}: [{kind} {name}] example ${b:02x} like ${like:02x}: ${like:02x} is not a keep block')
	return sections


def digest(b):
	return hashlib.sha1(b).hexdigest()[:8]


def load_hashes(path=HASHES):
	"""{(kind, name, index): (summer hash, twin hash)}"""
	out = {}
	if os.path.exists(path):
		for line in open(path):
			w = line.split()
			if len(w) == 5 and not line.startswith(';'):
				out[({'tile': 'gfx', 'block': 'blocks'}[w[1]], w[0], num(w[2]))] = (w[3], w[4])
	return out


def save_hashes(hashes, path=HASHES):
	kind_word = {'gfx': 'tile', 'blocks': 'block'}
	with open(path, 'w') as f:
		f.write('; Written by utils/winter_sync.py: each summer and twin tile and block at\n'
			'; the last sync, so winter_sync.py and the lint can tell which side changed.\n')
		for (kind, name, i), (s, w) in sorted(hashes.items(), key=lambda kv: (kv[0][1], kv[0][0], kv[0][2])):
			f.write(f'{name} {kind_word[kind]} ${i:02x} {s} {w}\n')


# Files

def gfx_paths(name):
	return f'gfx/tilesets/{name}.png', f'gfx/tilesets/winter/{name}.png'


def block_paths(name, winter):
	d = 'data/tilesets/winter/' if winter else 'data/tilesets/'
	return f'{d}{name}_metatiles.bin', f'{d}{name}_attributes.bin'


def png_tiles(path):
	"""2bpp tiles of a grey png, as rgbgfx --colors dmg would write them."""
	from PIL import Image
	im = Image.open(path)
	if im.mode != 'L' or im.width != ROW * 8:
		raise SystemExit(f'{path}: expected a {ROW * 8}px wide greyscale png')
	shade = {255: 0, 170: 1, 85: 2, 0: 3}
	px, out = im.load(), []
	for i in range(im.height // 8 * ROW):
		x0, y0, t = i % ROW * 8, i // ROW * 8, bytearray()
		for y in range(8):
			lo = hi = 0
			for x in range(8):
				c = shade[px[x0 + x, y0 + y]]
				lo |= (c & 1) << (7 - x)
				hi |= (c >> 1) << (7 - x)
			t += bytes((lo, hi))
		out.append(bytes(t))
	return out


def write_png(path, tiles):
	from PIL import Image
	grey = (255, 170, 85, 0)
	im = Image.new('L', (ROW * 8, len(tiles) // ROW * 8))
	px = im.load()
	for i, t in enumerate(tiles):
		x0, y0 = i % ROW * 8, i // ROW * 8
		for y in range(8):
			lo, hi = t[y * 2], t[y * 2 + 1]
			for x in range(8):
				px[x0 + x, y0 + y] = grey[(lo >> (7 - x) & 1) | (hi >> (7 - x) & 1) << 1]
	im.save(path, optimize=True)


def bpp_tiles(path):
	data = open(path, 'rb').read()
	return [data[i:i + TILE] for i in range(0, len(data), TILE)]


def read_blocks(name, winter):
	meta, attr = (open(p, 'rb').read() for p in block_paths(name, winter))
	if len(meta) != len(attr) or len(meta) % BLOCK:
		raise SystemExit(f'{block_paths(name, winter)[0]}: metatiles and attributes disagree in size')
	return [meta[i:i + BLOCK] + attr[i:i + BLOCK] for i in range(0, len(meta), BLOCK)]


def write_blocks(name, blocks):
	meta, attr = block_paths(name, True)
	open(meta, 'wb').write(b''.join(b[:BLOCK] for b in blocks))
	open(attr, 'wb').write(b''.join(b[BLOCK:] for b in blocks))


# What summer becomes in winter

def winter_block(block, recolor):
	meta, attr = block[:BLOCK], bytearray(block[BLOCK:])
	for j, t in enumerate(meta):
		rule = recolor[t] if t < 0x80 else None
		if rule and attr[j] & 0x0f == rule[0]:  # bank 0 only: bit 3 is the VRAM bank
			attr[j] = attr[j] & 0xf8 | rule[1]
	return bytes(meta) + bytes(attr)


# Winter by example

EXAMPLE_MIN_SCORE = 5  # cells of a 4x4 block that must line up with an example layout: a row and one more


def map_layouts(blockset):
	"""Block grids (width, bytes) of every map whose tileset is TILESET_<BLOCKSET>."""
	tileset = 'TILESET_' + blockset.upper()
	sizes = {c: (int(w), int(h)) for c, w, h in
		re.findall(r'^\s*map_const\s+(\w+),\s*(\d+),\s*(\d+)', open('constants/map_constants.asm').read(), re.M)}
	consts = dict(re.findall(r'^\s*map_attributes\s+(\w+),\s*(\w+)', open('data/maps/attributes.asm').read(), re.M))
	files, labels = {}, []
	for line in open('data/maps/blocks.asm'):
		m = re.match(r'(\w+)_Blocks:', line)
		if m:
			labels.append(m.group(1))
		m = re.search(r'INCBIN "([^"]+)"', line)
		if m:
			files.update((label, re.sub(r'\.lz$', '', m.group(1))) for label in labels)
			labels = []
	out = []
	for name, ts in re.findall(r'^\s*map\s+(\w+),\s*(\w+)', open('data/maps/maps.asm').read(), re.M):
		if ts == tileset and name in files and consts.get(name) in sizes and os.path.exists(files[name]):
			w, h = sizes[consts[name]]
			data = open(files[name], 'rb').read()
			if len(data) == w * h:
				out.append((name, w, data))
	return out


PRIORITY = 0x80  # attribute bit: draw over sprites; doesn't change how a cell looks


def cells(block, look=False):
	"""The 16 (metatile, attribute) cells of a block; with `look`, without the priority bit."""
	mask = 0xff & ~PRIORITY if look else 0xff
	return [(block[j], block[BLOCK + j] & mask) for j in range(BLOCK)]


EXAMPLE_MARGIN = 4  # cells around a placed block that also count, to tell look-alike spots apart


def example_blocks(name, rules, summer, twin):
	"""{block: (winter block, unmatched cell indexes)} for the blocks listed under `example`.

	Each map on the tileset is laid out as a grid of cells. Cells of `keep` blocks are the
	examples. A block is slid over every grid; at each offset, the cells that match summer
	are scored, over the block and, where the block sits on a map, the cells around it.
	A match scores by how rare the cell is on the tileset's maps, so a pagoda tile outweighs
	grass or a common roof cell. A cell takes the winter cell of the offset that best matches
	its own 3x3 neighbourhood (then the whole window), among the offsets that cover it with a
	matching example cell and match at least EXAMPLE_MIN_SCORE of the block's own cells.
	The neighbourhood decides because a rearranged structure lines up at different offsets
	in different parts of one block."""
	if not rules['example']:
		return {}
	keep = rules['keep']
	grids = []  # (summer cells, winter cells, example cells, block grid, width) per map
	for _, w, data in map_layouts(name):
		S, Wn, M = {}, {}, set()
		for k, b in enumerate(data):
			if b >= len(summer) or b >= len(twin):
				continue
			sc, wc = cells(summer[b], look=True), cells(twin[b], look=True)
			for j in range(BLOCK):
				p = ((k // w) * 4 + j // 4, (k % w) * 4 + j % 4)
				S[p], Wn[p] = sc[j], wc[j]
				if b in keep:
					M.add(p)
		grids.append((S, Wn, M, data, w))
	seen = Counter(c for S, _, _, _, _ in grids for c in S.values())
	total = sum(seen.values()) or 1
	weight = {c: math.log(total / n) for c, n in seen.items()}
	span = range(-EXAMPLE_MARGIN, 4 + EXAMPLE_MARGIN)
	out = {}
	for i in sorted(rules['example']):
		if i >= len(summer):
			continue
		new = cells(summer[i], look=True)
		prio = [a & PRIORITY for _, a in cells(summer[i])]
		plain = cells(winter_block(summer[i], rules['recolor']))
		# What surrounds the block where it is placed; the block alone if it isn't.
		contexts = [{(dy, dx): S.get(((k // w) * 4 + dy, (k % w) * 4 + dx)) for dy in span for dx in span}
			for S, _, _, data, w in grids for k, b in enumerate(data) if b == i]
		contexts = contexts or [{(j // 4, j % 4): new[j] for j in range(BLOCK)}]
		best = [((0, 0), None)] * BLOCK  # per cell: ((neighbourhood score, window score), winter cell)
		for S, Wn, M, _, _ in grids:
			if not M:
				continue
			offsets = {(p[0] - j // 4, p[1] - j % 4) for p in M for j in range(BLOCK) if S[p] == new[j]}
			for oy, ox in offsets:
				hits = [j for j in range(BLOCK) if S.get((oy + j // 4, ox + j % 4)) == new[j]]
				if len(hits) < EXAMPLE_MIN_SCORE:
					continue
				for ctx in contexts:
					got = {d: weight.get(v, 0) for d, v in ctx.items() if v is not None and S.get((oy + d[0], ox + d[1])) == v}
					total = sum(got.values())
					for j in hits:
						p = (oy + j // 4, ox + j % 4)
						if p not in M:
							continue
						near = sum(got.get((j // 4 + y, j % 4 + x), 0) for y in (-1, 0, 1) for x in (-1, 0, 1))
						if (near, total) > best[j][0]:
							best[j] = ((near, total), Wn[p])
		like = rules['like'].get(i)
		if like is not None and like < len(summer):  # cells equal to the named block's take its winter cell
			ls, lw = cells(summer[like], look=True), cells(twin[like], look=True)
			best = [((math.inf, 0), lw[j]) if ls[j] == new[j] else b for j, b in enumerate(best)]
		got = [(b[1][0], b[1][1] | prio[j]) if b[1] else plain[j] for j, b in enumerate(best)]
		unmatched = [j for j, b in enumerate(best) if not b[1]]
		out[i] = (bytes(c[0] for c in got) + bytes(c[1] for c in got), unmatched)
	return out


def plan(kind, name, rules, summer, twin, hashes):
	"""Compare one twin with summer. Returns (target, fresh, findings): `target` is
	the twin with every item sync may write brought up to date, `fresh` what each
	item would be if rebuilt from summer, and each finding is (index, status) with
	status one of
	  synced      the twin item was out of date because summer changed: rewritten
	  new         summer has an item the twin lacks: added
	  hand        the twin item was edited by hand and isn't listed in sync.txt
	  conflict    both summer and the hand-edited twin item changed
	  unknown     differs from summer and no hash says which side changed
	  kept        a listed winter item whose summer version changed since the last sync
	  past_end    a listed winter block beyond summer's last block (error)
	"""
	findings = []
	if kind == 'gfx':
		mine = rules['tiles']
		count = max(len(summer), len(twin))
		fresh = summer + [BLANK] * (count - len(summer))
	else:
		mine = rules['keep']
		count = len(summer)
		fresh = [winter_block(b, rules['recolor']) for b in summer]
		for i, (block, _) in example_blocks(name, rules, summer, twin).items():
			fresh[i] = block
		findings += [(i, 'past_end') for i in sorted(mine) if i >= count]
	target = []
	for i in range(count):
		have = twin[i] if i < len(twin) else None
		s = summer[i] if i < len(summer) else BLANK
		old = hashes.get((kind, name, i))
		if i in mine:
			if old and digest(s) != old[0]:
				findings.append((i, 'kept'))
			target.append(BLANK if have is None else have)
			continue
		if have == fresh[i]:
			status = None
		elif have is None:
			status = 'new'
		elif old is None:
			status = 'unknown'
		elif digest(have) == old[1]:
			status = 'synced'
		elif digest(s) == old[0]:
			status = 'hand'
		else:
			status = 'conflict'
		if status:
			findings.append((i, status))
		target.append(have if status in FORCEABLE else fresh[i])
	return target, fresh, findings


def trim(target, summer):
	"""Drop blank png rows past summer's end."""
	while len(target) > len(summer) and not any(t != BLANK for t in target[-ROW:]):
		del target[-ROW:]
	return target


def load_set(kind, name, from_png):
	"""(summer, twin) tiles or blocks."""
	if kind == 'gfx':
		s, w = gfx_paths(name)
		if from_png:
			return png_tiles(s), png_tiles(w)
		return bpp_tiles(s[:-4] + '.2bpp'), bpp_tiles(w[:-4] + '.2bpp')
	return read_blocks(name, False), read_blocks(name, True)


MESSAGES = {
	'synced': 'summer changed: rebuilt from summer',
	'new': 'new in summer: added',
	'hand': 'edited by hand in winter: left alone. List it in sync.txt, or --force to overwrite',
	'conflict': 'changed in both summer and winter: left alone. Merge by hand and list it, or --force',
	'unknown': 'differs from summer and has no hash: left alone. List it, or --force',
	'kept': 'summer changed under a hand-drawn winter version: check the twin still matches',
	'past_end': 'listed in sync.txt but past the end of summer\'s blockset',
}
FORCEABLE = {'hand', 'conflict', 'unknown'}


def describe(kind, name, i, status):
	item = 'tile' if kind == 'gfx' else 'block'
	return f'{name} {item} ${i:02x}: {MESSAGES[status]}'


def main(argv):
	os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
	dry = '--dry-run' in argv
	force = '--force' in argv
	names = [a for a in argv if not a.startswith('--')]
	sections = parse_rules()
	unknown = set(names) - {n for _, n in sections}
	if unknown:
		raise SystemExit(f'no [gfx]/[blocks] section for: {" ".join(sorted(unknown))}')
	hashes = load_hashes()
	errors = 0
	for (kind, name), rules in sections.items():
		if names and name not in names:
			continue
		summer, twin = load_set(kind, name, from_png=True)
		target, fresh, findings = plan(kind, name, rules, summer, twin, hashes)
		if kind == 'blocks':
			for i, (_, unmatched) in example_blocks(name, rules, summer, twin).items():
				if unmatched:
					print(f'{name} block ${i:02x}: no hand-drawn example for cells '
						+ ' '.join(f'({j % 4},{j // 4})' for j in unmatched) + ': plain rule used')
		blocked = set()
		for i, status in findings:
			if status in FORCEABLE:
				if force:
					target[i] = fresh[i]
				else:
					blocked.add(i)
			print(describe(kind, name, i, status) + (' (forced)' if force and status in FORCEABLE else ''))
			errors += status == 'past_end'
		if any(st == 'past_end' for _, st in findings):
			continue
		if kind == 'gfx':
			trim(target, summer)
		if target != twin:
			what = gfx_paths(name)[1] if kind == 'gfx' else ' and '.join(block_paths(name, True))
			print(('would write ' if dry else 'wrote ') + what)
			if not dry:
				(write_png(gfx_paths(name)[1], target) if kind == 'gfx' else write_blocks(name, target))
		for k in [k for k in hashes if k[:2] == (kind, name) and k[2] not in blocked]:
			del hashes[k]
		for i, t in enumerate(target):
			if i not in blocked:
				s = summer[i] if i < len(summer) else BLANK
				hashes[(kind, name, i)] = (digest(s), digest(t))
	if errors:
		print(f'{errors} error(s): nothing written for those sets')
	if not dry:
		save_hashes(hashes)
	return 1 if errors else 0


if __name__ == '__main__':
	sys.exit(main(sys.argv[1:]))
