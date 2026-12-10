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


def walk(k): return k == 'L' or k == 'G' or k.startswith('H') or k == 'D'


def tile_means(a):  # (..., 32, 32) snapped -> (..., 16, 3) mean RGB per 8x8 tile
	rgb = np.stack([(a >> 10) & 31, (a >> 5) & 31, a & 31], -1).astype(np.float32)
	sh = rgb.shape[:-3]
	return rgb.reshape(*sh, 4, 8, 4, 8, 3).mean((-4, -2)).reshape(*sh, 16, 3)


def quad_grid(W, H, cls_cells):
	return [[cls_cells[(y // 2) * W + x // 2][(y % 2) * 2 + x % 2] for x in range(W * 2)] for y in range(H * 2)]


def unary(W, H, tgt_img, tgt_cls, cand_ids, block_img, block_cls, coll, colour, mesa, gate=None):
	"""Cost matrix (cells x candidates, columns in cand_ids order).
	gate = (cand_x flags per candidate, cell_x flags per cell): X candidates only on X cells."""
	n = W * H
	tq = quad_grid(W, H, tgt_cls)
	QW, QH = W * 2, H * 2
	def deep(x, y):
		return all(not (0 <= x + dx < QW and 0 <= y + dy < QH) or not walk(tq[y + dy][x + dx])
			for dx in (-1, 0, 1) for dy in (-1, 0, 1))
	imgs = np.stack([block_img[b] for b in cand_ids])
	nc = len(cand_ids)
	jm = tile_means(imgs)
	codes = {}
	enc = lambda l: [codes.setdefault(c, len(codes)) for c in l]
	jc = np.array([enc(block_cls[b]) for b in cand_ids])
	tc = np.array([enc(t) for t in tgt_cls])
	isL = jc == codes.get('L', -1)
	U = np.zeros((n, nc), np.int64)
	for c in range(n):
		tm = tile_means(tgt_img[c])
		# colour per 8x8 tile carries the vibe; exact pixels break ties toward the same texture
		pix = (np.abs(jm - tm[None]).sum((1, 2)) * colour).astype(np.int64) \
			+ (imgs != tgt_img[c][None]).reshape(nc, -1).sum(1) // 4
		x0, y0 = (c % W) * 2, (c // W) * 2
		diff = jc != tc[c][None]
		if mesa:
			ok_l = np.array([tgt_cls[c][q] == 'X' and deep(x0 + q % 2, y0 + q // 2) for q in range(4)])
			diff &= ~(ok_l[None] & isL)
		U[c] = pix + coll * diff.sum(1)
	if gate is not None:
		cx, cellx = np.asarray(gate[0], bool), np.asarray(gate[1], bool)
		U[np.ix_(~cellx, cx)] = 10 ** 9
	return U


def fit(lib, W, H, tgt_img, tgt_cls, cand_ids, block_img, block_cls, adjH, adjV, adj, coll, colour, passes, mesa, quiet=False, gate=None):
	"""Pick one candidate id per cell. -> (pick list of ids, stats dict)."""
	n = W * H
	cand_ids = sorted(cand_ids)
	gcand = None
	if gate is not None: gcand = (gate[0](cand_ids), gate[1])
	U = unary(W, H, tgt_img, tgt_cls, cand_ids, block_img, block_cls, coll, colour, mesa, gcand)
	pk = U.argmin(1)
	pick = [cand_ids[k] for k in pk]
	idx = {b: k for k, b in enumerate(cand_ids)}
	def pair_cost(b1, b2, horiz):
		return 0 if (adjH if horiz else adjV)[b1, b2] else adj
	for p in range(passes):
		changed = 0
		for c in range(n):
			x, y = c % W, c // W
			best, bv = None, None
			for k, b in enumerate(cand_ids):
				v = U[c, k]
				if v >= (bv if bv is not None else 10 ** 12): continue
				if x > 0: v += pair_cost(pick[c - 1], b, True)
				if x + 1 < W: v += pair_cost(b, pick[c + 1], True)
				if y > 0: v += pair_cost(pick[c - W], b, False)
				if y + 1 < H: v += pair_cost(b, pick[c + W], False)
				if bv is None or v < bv: best, bv = b, v
			if best != pick[c]: pick[c] = best; changed += 1
		if not quiet: print(f'pass {p + 1}: {changed} cells changed')
		if not changed: break
	st = fit_stats(W, H, pick, tgt_cls, block_cls, adjH, adjV)
	px = 0
	for c in range(n):
		px += int((block_img[pick[c]] != tgt_img[c]).sum())
	st['pix_err'] = px / (n * 1024)
	return pick, st


def fit_stats(W, H, pick, tgt_cls, block_cls, adjH, adjV):
	"""Collision mismatches, unseen pairs and the walkability flood for a fit."""
	n = W * H
	QW, QH = W * 2, H * 2
	tq = quad_grid(W, H, tgt_cls)
	fq = quad_grid(W, H, [block_cls[b] for b in pick])
	cmis = [(c, q) for c in range(n) for q in range(4) if block_cls[pick[c]][q] != tgt_cls[c][q]]
	unseen = sum(1 for c in range(n) if c % W + 1 < W and not adjH[pick[c], pick[c + 1]]) + \
		sum(1 for c in range(n - W) if not adjV[pick[c], pick[c + W]])
	# flood from the target's walkable squares over the fit's collision (ledges passable)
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
	return dict(cmis=cmis, unseen=unseen, leaks=leaks, blocked=blocked, distinct=len(set(pick)))


def load_grid(trace_dir, name):
	L = open(os.path.join(trace_dir, name + '.txt')).read().split('\n')
	return int(L[1].split()[1]), int(L[1].split()[3]), [int(x, 16) for l in L[3:] for x in l.split()]


def load_blocks(lib, trace_dir, pals):
	"""-> (block_img, block_cls, tile/attr info) dicts for Johto ids plus all trace8 ids."""
	B = json.load(open(os.path.join(trace_dir, 'blocks.json')))['blocks']
	nb = lib.nblocks
	img, cl, info = {}, {}, {}
	for b in range(nb):
		tv, ta = lib.block_key(b)
		co = lib.coll_names.get(b, ['WALL'] * 4)
		info[b] = (tv, ta, co)
	for k, x in enumerate(B):
		info[nb + k] = (tuple(x['tiles']), tuple(x['attrs']), x['coll'])
	return info


def render_info(lib, info, ids):
	img, cl = {}, {}
	for i in ids:
		tv, ta, co = info[i]
		img[i] = T.snap(np.asarray(E.render_cell(tv, ta, lib).convert('RGB')))
		cl[i] = [cls(c) for c in co]
	return img, cl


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
	H, V = adjacency(lib.eng)
	W, Hh, grid = load_grid(E.OUT, a.name)
	info = load_blocks(lib, E.OUT, pals)
	block_img, block_cls = render_info(lib, info, set(range(nb)) | set(grid))
	n = W * Hh
	tgt_img = [block_img[i] for i in grid]; tgt_cls = [block_cls[i] for i in grid]
	pick, st = fit(lib, W, Hh, tgt_img, tgt_cls, cand, block_img, block_cls, H, V, a.adj, a.coll, a.colour, a.passes, a.mesa)
	cmis, unseen, leaks, blocked = st['cmis'], st['unseen'], st['leaks'], st['blocked']
	open(os.path.join(OUT, a.name + a.suffix + '.ablk'), 'wb').write(bytes(int(b) for b in pick))
	stats = (f'{a.name}: {W}x{Hh}, {st["distinct"]} distinct Johto blocks, '
		f'{len(cmis)} of {4 * n} quadrants differ in collision class, {unseen} neighbour pairs unseen in vanilla '
		f'; reachable squares that should be rock: {len(leaks)}; walkable squares now blocked: {len(blocked)} '
		f'(--mesa {a.mesa} --adj {a.adj} --coll {a.coll} --colour {a.colour})')
	print(stats)
	open(os.path.join(OUT, a.name + a.suffix + '.txt'), 'w').write(stats + '\n' + '\n'.join(
		' '.join(f'{pick[y * W + x]:02x}' for x in range(W)) for y in range(Hh)) + '\n')
	# images: 1:1 | fit | collision differences on the fit
	cmp_img = Image.open(os.path.join(E.OUT, a.name + '_cmp.png'))
	one = cmp_img.crop((W * 32 + 8, 0, W * 64 + 8, Hh * 32))
	fit_img = Image.new('RGB', (W * 32, Hh * 32))
	for c in range(n):
		fit_img.paste(ro.render_block(int(pick[c]), lib.meta, lib.attr, lib.vram, pals), ((c % W) * 32, (c // W) * 32))
	diff = overlay(fit_img, blocked, leaks)
	out = Image.new('RGB', (W * 32 * 3 + 16, Hh * 32), (255, 0, 255))
	out.paste(one, (0, 0)); out.paste(fit_img, (W * 32 + 8, 0)); out.paste(diff, (W * 64 + 16, 0))
	out.save(os.path.join(OUT, a.name + a.suffix + '_cmp.png'))
	fit_img.save(os.path.join(OUT, a.name + a.suffix + '.png'))


def overlay(img, blocked, leaks):
	diff = img.convert('RGBA'); ov = Image.new('RGBA', diff.size); d = ImageDraw.Draw(ov)
	for qx, qy in blocked:
		d.rectangle([qx * 16, qy * 16, qx * 16 + 15, qy * 16 + 15], fill=(255, 0, 0, 120), outline=(255, 0, 0, 255))
	for qx, qy in leaks:
		d.rectangle([qx * 16, qy * 16, qx * 16 + 15, qy * 16 + 15], fill=(255, 230, 0, 120), outline=(255, 230, 0, 255))
	return Image.alpha_composite(diff, ov).convert('RGB')


if __name__ == '__main__':
	main()
