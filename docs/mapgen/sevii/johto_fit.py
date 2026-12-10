#!/usr/bin/env python3
"""Approximate a trace8 map with ONLY the existing Johto blockset (no new blocks).

  venv/bin/python3 johto_fit.py One-Island-Mt-Ember [--adj 120] [--coll 400] [--passes 6]

Each cell picks the Johto block that minimises
  pixel mismatch against the trace8 render (the 1:1 art, with Bryan's edits)
  + --coll per quadrant whose collision class differs from trace8's reviewed collision
  + --adj per neighbour pair never seen side by side in a vanilla TILESET_JOHTO map
starting from the best block per cell, then a few passes of local improvement
(each cell re-chosen given its neighbours). Writes johto_fit/NAME.ablk (real 8-bit
Johto ids, opens in Polished Map++), NAME_cmp.png (1:1 trace | Johto fit | collision
differences) and NAME.txt (stats).
"""
import os as _os
import argparse, collections, json, os, re, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import trace8 as E  # chdirs to the repo via render_ablk
T, ro = E.T, E.ro
OUT = os.path.join(HERE, 'johto_fit')

# Never use: buildings/roofs, signs, the hut, whirlpool and rough sea, log bridges and steps.
EXCLUDE = set(T.BUILDING) | {0x47, 0x78, 0x07, 0x83, 0x96, 0x97, 0x9a, 0x9b, 0x98, 0x99, 0xa3, 0xa7, 0xab}


def cls(name):
	if name in ('WATER', 'BUOY', 'WHIRLPOOL', 'WATERFALL') or name.endswith('_BUOY'): return 'W'
	if name in ('TALL_GRASS', 'LONG_GRASS'): return 'G'
	if name.startswith('HOP_'): return 'H' + name[4:]
	if name in ('CAVE', 'DOOR') or name.startswith('WARP'): return 'D'
	if name in ('FLOOR', '01', 'LADDER', 'CHERRY_LEAVES'): return 'L'
	return 'X'


def adjacency(eng):
	h, v = collections.Counter(), collections.Counter()
	for m in eng.load_maps().values():
		if m['tileset'] != 'TILESET_JOHTO': continue
		data = open(m['blocks'], 'rb').read()
		w, hh = m['w'], m['h']
		if len(data) < w * hh: continue
		for y in range(hh):
			for x in range(w):
				b = data[y * w + x]
				if x + 1 < w: h[b, data[y * w + x + 1]] += 1
				if y + 1 < hh: v[b, data[(y + 1) * w + x]] += 1
	return h, v


def main():
	ap = argparse.ArgumentParser()
	ap.add_argument('name')
	ap.add_argument('--adj', type=int, default=120)
	ap.add_argument('--coll', type=int, default=400)
	ap.add_argument('--passes', type=int, default=6)
	ap.add_argument('--mesa', action='store_true', help='deep rock (no walkable neighbour) may be walkable Johto plateau')
	ap.add_argument('--suffix', default='')
	ap.add_argument('--colour', type=float, default=12, help='weight of per-tile mean colour difference')
	a = ap.parse_args()
	os.makedirs(OUT, exist_ok=True)
	lib = E.Library('CianwoodCity')
	pals = lib.eng.pals(lib.ref)
	nb = lib.nblocks
	cand = [b for b in range(nb) if b not in EXCLUDE]
	imgs = np.stack([T.snap(np.asarray(ro.render_block(b, lib.meta, lib.attr, lib.vram, pals).convert('RGB'))) for b in range(nb)])
	jcls = [[cls(c) for c in lib.coll_names.get(b, ['WALL'] * 4)] for b in range(nb)]
	H, V = adjacency(lib.eng)

	# target: trace8 grid + its collision
	L = open(os.path.join(E.OUT, a.name + '.txt')).read().split('\n')
	W, Hh = int(L[1].split()[1]), int(L[1].split()[3])
	grid = [int(x, 16) for l in L[3:] for x in l.split()]
	B = json.load(open(os.path.join(E.OUT, 'blocks.json')))['blocks']
	def binfo(i):
		if i < nb: tv, ta = lib.block_key(i); return tv, ta, lib.coll_names.get(i, ['WALL'] * 4)
		x = B[i - nb]; return tuple(x['tiles']), tuple(x['attrs']), x['coll']
	cache = {}
	tgt_img, tgt_cls = [], []
	for i in grid:
		if i not in cache:
			tv, ta, co = binfo(i)
			cache[i] = (T.snap(np.asarray(E.render_cell(tv, ta, lib).convert('RGB'))), [cls(c) for c in co])
		tgt_img.append(cache[i][0]); tgt_cls.append(cache[i][1])
	n = W * Hh
	# quadrant grid of target classes, for the deep-rock test and the reachability check
	QW, QH = W * 2, Hh * 2
	tq = [[tgt_cls[(y // 2) * W + x // 2][(y % 2) * 2 + x % 2] for x in range(QW)] for y in range(QH)]
	walk = lambda k: k == 'L' or k == 'G' or k.startswith('H') or k == 'D'
	def deep(x, y):
		return all(not (0 <= x + dx < QW and 0 <= y + dy < QH) or not walk(tq[y + dy][x + dx])
			for dx in (-1, 0, 1) for dy in (-1, 0, 1))
	# unary cost per cell x block
	U = np.zeros((n, nb), np.int64)
	cand_mask = np.zeros(nb, bool); cand_mask[cand] = True
	def tile_means(a):  # (..., 32, 32) snapped -> (..., 16, 3) mean RGB per 8x8 tile
		rgb = np.stack([(a >> 10) & 31, (a >> 5) & 31, a & 31], -1).astype(np.float32)
		sh = rgb.shape[:-3]
		return rgb.reshape(*sh, 4, 8, 4, 8, 3).mean((-4, -2)).reshape(*sh, 16, 3)
	jm = tile_means(imgs)
	for c in range(n):
		tm = tile_means(tgt_img[c])
		# colour per 8x8 tile carries the vibe; exact pixels break ties toward the same texture
		pix = (np.abs(jm - tm[None]).sum((1, 2)) * a.colour).astype(np.int64) \
			+ (imgs != tgt_img[c][None]).reshape(nb, -1).sum(1) // 4
		x0, y0 = (c % W) * 2, (c // W) * 2
		ok_l = [a.mesa and tgt_cls[c][q] == 'X' and deep(x0 + q % 2, y0 + q // 2) for q in range(4)]
		cm = np.array([sum(1 for q in range(4) if jcls[b][q] != tgt_cls[c][q] and not (ok_l[q] and jcls[b][q] == 'L'))
			for b in range(nb)])
		U[c] = pix + a.coll * cm
		U[c, ~cand_mask] = 10 ** 9
	pick = U.argmin(1)
	def pair_cost(b1, b2, horiz):
		return 0 if (H if horiz else V)[b1, b2] else a.adj
	for p in range(a.passes):
		changed = 0
		for c in range(n):
			x, y = c % W, c // W
			best, bv = None, None
			for b in cand:
				v = U[c, b]
				if v >= (bv if bv is not None else 10 ** 12): continue
				if x > 0: v += pair_cost(pick[c - 1], b, True)
				if x + 1 < W: v += pair_cost(b, pick[c + 1], True)
				if y > 0: v += pair_cost(pick[c - W], b, False)
				if y + 1 < Hh: v += pair_cost(b, pick[c + W], False)
				if bv is None or v < bv: best, bv = b, v
			if best != pick[c]: pick[c] = best; changed += 1
		print(f'pass {p + 1}: {changed} cells changed')
		if not changed: break
	# stats
	cmis = [(c, q) for c in range(n) for q in range(4) if jcls[pick[c]][q] != tgt_cls[c][q]]
	unseen = sum(1 for c in range(n) if c % W + 1 < W and not H[pick[c], pick[c + 1]]) + \
		sum(1 for c in range(n - W) if not V[pick[c], pick[c + W]])
	# walkability: flood from the target's walkable squares over the fit's collision (ledges passable)
	fq = [[jcls[pick[(y // 2) * W + x // 2]][(y % 2) * 2 + x % 2] for x in range(QW)] for y in range(QH)]
	seen, stack = set(), [(x, y) for y in range(QH) for x in range(QW) if walk(tq[y][x]) and walk(fq[y][x])]
	seen.update(stack)
	while stack:
		x, y = stack.pop()
		for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
			p = (x + dx, y + dy)
			if 0 <= p[0] < QW and 0 <= p[1] < QH and p not in seen and walk(fq[p[1]][p[0]]):
				seen.add(p); stack.append(p)
	leaks = [p for p in seen if not walk(tq[p[1]][p[0]])]
	blocked = [(x, y) for y in range(QH) for x in range(QW) if walk(tq[y][x]) and not walk(fq[y][x])]
	open(os.path.join(OUT, a.name + a.suffix + '.ablk'), 'wb').write(bytes(int(b) for b in pick))
	stats = (f'{a.name}: {W}x{Hh}, {len(set(pick.tolist()))} distinct Johto blocks, '
		f'{len(cmis)} of {4 * n} quadrants differ in collision class, {unseen} neighbour pairs unseen in vanilla '
		f'; reachable squares that should be rock: {len(leaks)}; walkable squares now blocked: {len(blocked)} '
		f'(--mesa {a.mesa} --adj {a.adj} --coll {a.coll} --colour {a.colour})')
	print(stats)
	open(os.path.join(OUT, a.name + a.suffix + '.txt'), 'w').write(stats + '\n' + '\n'.join(
		' '.join(f'{pick[y * W + x]:02x}' for x in range(W)) for y in range(Hh)) + '\n')
	# images: 1:1 | fit | collision differences on the fit
	cmp_img = Image.open(os.path.join(E.OUT, a.name + '_cmp.png'))
	one = cmp_img.crop((W * 32 + 8, 0, W * 64 + 8, Hh * 32))
	fit = Image.new('RGB', (W * 32, Hh * 32))
	for c in range(n):
		fit.paste(ro.render_block(int(pick[c]), lib.meta, lib.attr, lib.vram, pals), ((c % W) * 32, (c // W) * 32))
	diff = fit.convert('RGBA'); ov = Image.new('RGBA', diff.size); d = ImageDraw.Draw(ov)
	for qx, qy in blocked:
		d.rectangle([qx * 16, qy * 16, qx * 16 + 15, qy * 16 + 15], fill=(255, 0, 0, 120), outline=(255, 0, 0, 255))
	for qx, qy in leaks:
		d.rectangle([qx * 16, qy * 16, qx * 16 + 15, qy * 16 + 15], fill=(255, 230, 0, 120), outline=(255, 230, 0, 255))
	diff = Image.alpha_composite(diff, ov).convert('RGB')
	out = Image.new('RGB', (W * 32 * 3 + 16, Hh * 32), (255, 0, 255))
	out.paste(one, (0, 0)); out.paste(fit, (W * 32 + 8, 0)); out.paste(diff, (W * 64 + 16, 0))
	out.save(os.path.join(OUT, a.name + a.suffix + '_cmp.png'))
	fit.save(os.path.join(OUT, a.name + a.suffix + '.png'))


if __name__ == '__main__':
	main()
