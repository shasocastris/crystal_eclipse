#!/usr/bin/env python3
"""Tile-level trace of Retro Redrawn's Gen 2-style Sevii sheet.

  venv/bin/python3 trace8.py [AREA_IDENT ...] [--ref CianwoodCity] [--reset]

Unlike trace.py (whole-block matching), every 8x8 tile of the sheet is matched
to a Johto VRAM tile + palette + flip, so each 32x32 cell becomes an exact
4x4 (tile, attr) block. Cells that equal an existing Johto block reuse it; the
rest become new blocks of a Johto-superset blockset (ids from 0xb5 up, the
first free id after Johto's), kept in trace8/blocks.json so ids stay stable
across runs. Tile animation frames (water $14, flower $03, whirlpools) and
every roof set at $0a-$12 count as the tiles they animate into.

Outputs in trace8/:
  NAME.txt                  16-bit block grid, size, sheet origin, phase (no .ablk
                            until a group gets its own compact blockset)
  NAME_cmp.png              sheet | trace | mismatch (red = approximated tile)
  blocks.json               new blocks: 16 tiles, 16 attrs, 4 collisions, users
  missing.png               every sheet tile with no exact match, by count
  report.txt                per-area and blockset totals
"""
import os as _os
_REPO_ROOT = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../../..'))
import argparse, collections, glob, json, os, re, sys
import numpy as np
from PIL import Image, ImageDraw
Image.MAX_IMAGE_PIXELS = None

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'trace8')
sys.path.insert(0, HERE)
import trace as T  # areas(), snap(); imports render_ablk, which chdirs to the repo
ro, ra = T.ra.ro, T.ra
REPO = _REPO_ROOT

FLIPS = ((0, 0), (0x20, 0), (0, 0x40), (0x20, 0x40))  # (xflip, yflip) attr bits
# Sheet origins in areas_sevii.js that sit off the 8 px tile grid (found by offset search).
# Tiles imported from other tilesets (Bryan, 2026-12-09); placed in free bank-1 VRAM slots.
IMPORTS = [('gfx/tilesets/kanto.2bpp', 0x67, 'kanto stairs'), ('gfx/tilesets/kanto.2bpp', 0x37, 'kanto stair edge'),
	('gfx/tilesets/port.2bpp', 0x05, 'port pier')]
# Sheet position of one boulder (16x16). Boulders become Strength objects, floor goes underneath.
BOULDER_REF = (208, 320)
# Bryan's collision calls for quadrants Johto has no match for (quad = 4 "slot:attr", TL TR BL BR).
_dp = os.path.join(HERE, 'collision_decisions.json')
DECIDED = {d['quad']: d['coll'] for d in json.load(open(_dp))} if os.path.exists(_dp) else {}
# Per-position calls: map -> "qx,qy" (16 px steps) -> collision. A block whose collision changes this way
# gets its own copy (same tiles), since collision belongs to the block, not the map position.
_op = os.path.join(HERE, 'collision_overrides.json')
OVERRIDES = json.load(open(_op)) if os.path.exists(_op) else {}
# Hand block edits: map -> "bx,by" (blocks) -> {"mirror": "bx,by"} (left-right mirror of that block)
# or {"copy": "bx,by"} (the same block).
_bp = os.path.join(HERE, 'block_edits.json')
BLOCK_EDITS = json.load(open(_bp)) if os.path.exists(_bp) else {}
MIRROR_COLL = {'HOP_LEFT': 'HOP_RIGHT', 'HOP_RIGHT': 'HOP_LEFT'}
NUDGE = {'Six-Island-Outcast-Island': (4, 0), 'Seven-Island-Town-Trainer-Tower': (0, 6),
	'Seven-Island-Seavault-Canyon-South': (5, 5)}


def flip(t, fl):
	a = np.asarray(t)
	if fl[0]: a = a[:, ::-1]
	if fl[1]: a = a[::-1]
	return a


def canon(a):
	"""Colour-partition signature of an 8x8 array (palette-agnostic)."""
	m = {}
	return bytes(m.setdefault(int(v), len(m)) for v in a.ravel())


def load_2bpp(p): return ro.load_2bpp(p)


def cdist(x, y):
	"""Summed per-channel distance between two arrays of snapped (5-bit RGB) colours."""
	d = 0
	for sh in (10, 5, 0):
		d += np.abs(((x >> sh) & 31) - ((y >> sh) & 31)).sum()
	return int(d)


class Library:
	def __init__(self, ref):
		self.eng, self.ref = ra.engine_and_ref(ref, 'summer', 'day')
		self.meta, self.attr, self.vram, pals = self.eng.render_inputs(self.ref)
		self.pals = [T.snap(np.array([p], np.int32))[0] for p in pals]  # 8 x 4 snapped colours
		self.nblocks = len(self.meta) // 16
		# variants: vram slot -> list of (label, 8x8 index array)
		var = collections.defaultdict(list)
		for v, t in enumerate(self.vram):
			if t is not None: var[v].append(('', np.array(t)))
		g = lambda p: load_2bpp(os.path.join(REPO, p))
		for i, t in enumerate(g('gfx/tilesets/water/water.2bpp')): var[0x14].append((f'water{i}', np.array(t)))
		for f in ('cgb_1', 'cgb_2'): var[0x03].append((f'flower:{f}', np.array(g(f'gfx/tilesets/flower/{f}.2bpp')[0])))
		for n, v in zip('1234', (0x32, 0x33, 0x42, 0x43)):
			for i, t in enumerate(g(f'gfx/tilesets/whirlpool/{n}.2bpp')): var[v].append((f'whirl{n}.{i}', np.array(t)))
		for p in sorted(glob.glob(os.path.join(REPO, 'gfx/tilesets/roofs/*.2bpp'))):
			name = os.path.basename(p)[:-5]
			if name == 'snow': continue
			for i, t in enumerate(load_2bpp(p)[:9]): var[0x0a + i].append((f'roof:{name}', np.array(t)))
		self.vram = list(self.vram)
		free = [v for v in range(256, 512) if self.vram[v] is None]
		self.imports = []
		for (f, i, label), v in zip(IMPORTS, free):
			t = load_2bpp(os.path.join(REPO, f))[i]
			self.vram[v] = t
			var[v].append((f'import:{label}', np.array(t)))
			self.imports.append(dict(slot=v, file=f, index=i, label=label))
		self.var = var
		# usage of (vram, attr&0x67) in existing blocks: preferred when ambiguous
		self.used = collections.Counter()
		for i in range(len(self.meta)):
			a = self.attr[i]
			self.used[(((a >> 3) & 1) * 256 + self.meta[i], a & 0x67)] += 1
		# canon -> [(vram, flipattr, label, idx array already flipped)]
		self.by_canon = collections.defaultdict(list)
		for v, vs in var.items():
			for label, t in vs:
				for fl in FLIPS:
					a = flip(t, (fl[0], fl[1]))
					self.by_canon[canon(a)].append((v, fl[0] | fl[1], label, a))
		self.blocks = {}  # (16 vram, 16 attr&0x67) -> existing id
		for b in range(self.nblocks):
			k = self.block_key(b)
			self.blocks.setdefault(k, b)
		self.coll_names = self.read_collision()
		self.quad_coll = collections.defaultdict(collections.Counter)
		for b in range(self.nblocks):
			tv, ta = self.block_key(b)
			for q, (qx, qy) in enumerate(((0, 0), (2, 0), (0, 2), (2, 2))):
				qk = tuple((tv[(qy + j) * 4 + qx + i], ta[(qy + j) * 4 + qx + i]) for j in (0, 1) for i in (0, 1))
				self.quad_coll[qk][self.coll_names.get(b, ['?'] * 4)[q]] += 1

	def block_key(self, b):
		tv = tuple(((self.attr[b * 16 + i] >> 3) & 1) * 256 + self.meta[b * 16 + i] for i in range(16))
		ta = tuple(self.attr[b * 16 + i] & 0x67 for i in range(16))
		return tv, ta

	def read_collision(self):
		out = {}
		for line in open(os.path.join(REPO, 'data/tilesets/johto_collision.asm')):
			m = re.match(r'\s*tilecoll\s+(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\s*;\s*([0-9a-f]+)', line)
			if m: out[int(m.group(5), 16)] = [m.group(i) for i in range(1, 5)]
		return out

	def match(self, src):
		"""src: 8x8 snapped colours. -> (vram, attr, label, exact, err)."""
		cands = self.by_canon.get(canon(src))
		if cands:
			best = None
			for v, fa, label, idx in cands:
				for p in range(8):
					err = cdist(self.pals[p][idx], src)
					key = (err, label != '', -self.used[(v, fa | p)], fa, v)
					if best is None or key < best[0]:
						best = (key, v, fa | p, label, err)
			# Shape match is the tile's identity; colours can differ because the water
			# palette animates and roof colours depend on the map group.
			return best[1], best[2], best[3], True, best[4]
		# approximate: nearest rendered tile by pixel count (only tiles in use)
		best = None
		for (v, a), _ in self.used.items():
			t = self.vram[v]
			if t is None: continue
			img = self.pals[a & 7][flip(t, (a & 0x20, a & 0x40))]
			err = int((img != src).sum())
			if best is None or err < best[0]: best = (err, v, a)
		return best[1], best[2], 'approx', False, best[0]


def render_cell(tv, ta, lib):
	meta = bytes(v & 0xff for v in tv)
	attr = bytes(a | ((v >> 8) << 3) for v, a in zip(tv, ta))
	return ro.render_block(0, meta, attr, lib.vram, lib.eng.pals(lib.ref))


def quad_collision(tv, ta, lib):
	"""Collision per quadrant from Johto quadrants with the same 4 tiles; none -> WALL, flagged for review."""
	out, review = [], []
	for q, (qx, qy) in enumerate(((0, 0), (2, 0), (0, 2), (2, 2))):
		qk = tuple((tv[(qy + j) * 4 + qx + i], ta[(qy + j) * 4 + qx + i]) for j in (0, 1) for i in (0, 1))
		c = lib.quad_coll.get(qk)
		sig = ' '.join(f'{t:03x}:{a:02x}' for t, a in qk)
		if c: out.append(c.most_common(1)[0][0])
		elif sig in DECIDED: out.append(DECIDED[sig])
		else: out.append('WALL'); review.append(q)
	return out, review


def find_boulders(sheet_s, ax, ay, tw, th, ref):
	"""Tile positions (i, j) of each boulder's top-left tile."""
	hits = []
	for j in range(th - 1):
		for i in range(tw - 1):
			y, x = ay + j * 8, ax + i * 8
			if np.array_equal(sheet_s[y:y + 16, x:x + 16], ref): hits.append((i, j))
	return hits


def trace_area(sheet_s, ar, lib, store, memo, boulder_ref):
	nx, ny = NUDGE.get(ar['ident'], (0, 0))
	ax, ay, aw, ah = ar['x'] + nx, ar['y'] + ny, ar['w'] - nx, ar['h'] - ny
	tw, th = aw // 8, ah // 8
	boulders = find_boulders(sheet_s, ax, ay, tw, th, boulder_ref)
	under = {}  # boulder tile -> floor tile 16 px away
	btiles = {(i + di, j + dj) for i, j in boulders for di in (0, 1) for dj in (0, 1)}
	# Floor under boulders: the most common neighbouring tile across ALL of this map's boulders, per 8 px
	# position within the 16 px square (a boulder against a slope is mostly surrounded by cliff).
	raw = lambda p: sheet_s[ay + p[1] * 8:ay + p[1] * 8 + 8, ax + p[0] * 8:ax + p[0] * 8 + 8].tobytes()
	votes, where = collections.defaultdict(collections.Counter), {}
	for i, j in btiles:
		for di, dj in ((-2, 0), (2, 0), (0, -2), (0, 2), (-4, 0), (4, 0), (0, -4), (0, 4)):
			p = (i + di, j + dj)
			if p not in btiles and 0 <= p[0] < tw and 0 <= p[1] < th:
				votes[i % 2, j % 2][raw(p)] += 1; where.setdefault(raw(p), p)
	for i, j in btiles:
		under[i, j] = where[votes[i % 2, j % 2].most_common(1)[0][0]]
	tiles = {}
	for j in range(th):
		for i in range(tw):
			si, sj = under.get((i, j), (i, j))
			s = sheet_s[ay + sj * 8:ay + sj * 8 + 8, ax + si * 8:ax + si * 8 + 8]
			if (s == 0).all():
				tiles[i, j] = None; continue
			k = s.tobytes()
			if k not in memo: memo[k] = (lib.match(s), s)
			tiles[i, j] = memo[k][0]
	water = (0x14, lib_water_attr(lib))
	best = None
	for py in (0, 2):
		for px in (0, 2):
			W, H = (tw + px + 3) // 4, (th + py + 3) // 4
			cells = []
			for by in range(H):
				for bx in range(W):
					tv, ta, approx = [], [], 0
					for j in range(4):
						for i in range(4):
							m = tiles.get((bx * 4 + i - px, by * 4 + j - py))
							if m is None: tv.append(water[0]); ta.append(water[1])
							else:
								tv.append(m[0]); ta.append(m[1] & 0x67); approx += not m[3]
					cells.append(((tuple(tv), tuple(ta)), approx))
			new = {k for k, _ in cells if k not in lib.blocks and k not in store['index']}
			score = (len(new), len({k for k, _ in cells}), px + py)
			if best is None or score < best[0]:
				best = (score, px, py, W, H, cells)
	_, px, py, W, H, cells = best
	ids = []
	for k, approx in cells:
		if k in lib.blocks: ids.append(lib.blocks[k]); continue
		if k not in store['index']:
			bid = lib.nblocks + len(store['blocks'])
			store['index'][k] = bid
			coll, review = quad_collision(k[0], k[1], lib)
			store['blocks'].append(dict(id=bid, tiles=list(k[0]), attrs=list(k[1]),
				coll=coll, review=review, users=[]))
		bid = store['index'][k]
		u = store['blocks'][bid - lib.nblocks]['users']
		if ar['ident'] not in u: u.append(ar['ident'])
		ids.append(bid)
	for key, ed in BLOCK_EDITS.get(ar['ident'], {}).items():
		if key.startswith('_'): continue
		bx, by = map(int, key.split(','))
		sx, sy = map(int, (ed.get('mirror') or ed['copy']).split(','))
		c, sc = by * W + bx, sy * W + sx
		if 'copy' in ed:
			cells[c], ids[c] = cells[sc], ids[sc]
			continue
		tv, ta = cells[sc][0]
		tv = tuple(tv[r * 4 + 3 - k] for r in range(4) for k in range(4))
		ta = tuple(ta[r * 4 + 3 - k] ^ 0x20 for r in range(4) for k in range(4))
		if ids[sc] < lib.nblocks: coll, review = list(lib.coll_names.get(ids[sc], ['WALL'] * 4)), []
		else:
			b = store['blocks'][ids[sc] - lib.nblocks]; coll, review = list(b['coll']), list(b['review'])
		coll = [MIRROR_COLL.get(coll[q ^ 1], coll[q ^ 1]) for q in range(4)]
		review = sorted(q ^ 1 for q in review)
		cells[c] = ((tv, ta), 0)
		if (tv, ta) in lib.blocks and lib.coll_names.get(lib.blocks[(tv, ta)]) == coll: ids[c] = lib.blocks[(tv, ta)]; continue
		vk = (tv, ta, tuple(coll), tuple(review))
		if vk not in store['index']:
			bid = lib.nblocks + len(store['blocks'])
			store['index'][vk] = bid
			store['blocks'].append(dict(id=bid, tiles=list(tv), attrs=list(ta), coll=coll, review=review,
				users=[ar['ident']], variant_of=ids[sc], mirrored=True))
		ids[c] = store['index'][vk]
	by_cell = collections.defaultdict(dict)
	for key, coll_name in OVERRIDES.get(ar['ident'], {}).items():
		if key.startswith('_'): continue
		qx, qy = map(int, key.split(','))
		by_cell[(qy // 2) * W + qx // 2][(qy % 2) * 2 + qx % 2] = coll_name
	for c, qs in by_cell.items():
		tv, ta = cells[c][0]
		if ids[c] < lib.nblocks: coll = list(lib.coll_names.get(ids[c], ['WALL'] * 4)); review = []
		else:
			b = store['blocks'][ids[c] - lib.nblocks]; coll = list(b['coll']); review = list(b['review'])
		for q, name in qs.items(): coll[q] = name
		review = [x for x in review if x not in qs]
		vk = (tv, ta, tuple(coll), tuple(review))
		if vk not in store['index']:
			bid = lib.nblocks + len(store['blocks'])
			store['index'][vk] = bid
			store['blocks'].append(dict(id=bid, tiles=list(tv), attrs=list(ta), coll=coll, review=review,
				users=[ar['ident']], variant_of=ids[c]))
		ids[c] = store['index'][vk]
	stats = dict(tiles=sum(1 for v in tiles.values() if v), exact=sum(1 for v in tiles.values() if v and v[3]))
	bad = [(i + px, j + py) for (i, j), v in tiles.items() if v and not v[3]]
	objs = [((i + px) / 2, (j + py) / 2) for i, j in boulders]  # map coords, 16 px steps
	return dict(W=W, H=H, x0=ax - px * 8, y0=ay - py * 8, px=px * 8, py=py * 8, ids=ids, cells=cells, bad=bad,
		boulders=objs, **stats)


def lib_water_attr(lib):
	for (v, a), _ in lib.used.most_common():
		if v == 0x14: return a
	return 0


QUADS = ((0, 0), (16, 0), (0, 16), (16, 16))


def coll_review_image(r, lib, store, trace_img):
	"""Collision over the trace: walls dimmed, water/grass tinted, ledges orange with their direction,
	other kinds outlined in magenta with a letter (B buoy, C cave, U up-wall...). Quadrants still awaiting
	review are red; boulders are yellow circles."""
	img = trace_img.convert('RGBA')
	ov = Image.new('RGBA', img.size, (0, 0, 0, 0))
	d = ImageDraw.Draw(ov)
	W, n = r['W'], 0
	for i, bid in enumerate(r['ids']):
		_, _, coll, review = block_info(bid, lib, store)
		for q, name in enumerate(coll):
			x, y = (i % W) * 32 + QUADS[q][0], (i // W) * 32 + QUADS[q][1]
			if q in review:
				d.rectangle([x, y, x + 15, y + 15], fill=(255, 0, 0, 110), outline=(255, 0, 0, 255)); n += 1
			elif name == 'WALL': d.rectangle([x, y, x + 15, y + 15], fill=(0, 0, 0, 120))
			elif name == 'WATER': d.rectangle([x, y, x + 15, y + 15], fill=(0, 60, 255, 60))
			elif name == 'TALL_GRASS': d.rectangle([x, y, x + 15, y + 15], fill=(0, 200, 0, 50))
			elif name.startswith('HOP_'):
				d.rectangle([x, y, x + 15, y + 15], fill=(255, 140, 0, 160))
				d.text((x + 4, y + 2), {'DOWN': 'v', 'UP': '^', 'LEFT': '<', 'RIGHT': '>'}.get(name[4:].split('_')[0], '?'), fill=(0, 0, 0, 255))
			elif name != 'FLOOR':
				d.rectangle([x, y, x + 15, y + 15], outline=(255, 0, 255, 255))
				d.text((x + 4, y + 2), name[0], fill=(255, 0, 255, 255))
	for bx, by in r['boulders']:
		x, y = int(bx * 16), int(by * 16)
		d.ellipse([x + 1, y + 1, x + 14, y + 14], outline=(255, 230, 0, 255), width=2)
	return Image.alpha_composite(img, ov).convert('RGB'), n


def block_info(i, lib, store):
	if i < lib.nblocks:
		tv, ta = lib.block_key(i)
		return tv, ta, lib.coll_names.get(i, ['?'] * 4), []
	b = store['blocks'][i - lib.nblocks]
	return tuple(b['tiles']), tuple(b['attrs']), b['coll'], b['review']


def propose_merges(results, lib, store, max_diff=4, rare=2):
	"""Greedy: a new block used <= rare times is replaced by the nearest block in the group with the
	same collision (and the same unreviewed quadrants) differing in <= max_diff of its 16 tiles."""
	cnt = collections.Counter(i for r in results.values() for i in r['ids'])
	keep = set(cnt)
	info = {i: block_info(i, lib, store) for i in keep}
	merges = []
	while True:
		best = None
		for i in sorted(keep, key=lambda i: (cnt[i], i)):
			if i < lib.nblocks or cnt[i] > rare: continue
			tv, ta, co, rv = info[i]
			for j in keep:
				if j == i: continue
				tv2, ta2, co2, rv2 = info[j]
				if co != co2 or rv != rv2: continue
				d = sum(1 for a, b, c, e in zip(tv, tv2, ta, ta2) if a != b or c != e)
				if d <= max_diff and (best is None or (d, cnt[i]) < (best[0], cnt[best[1]])):
					best = (d, i, j)
		if not best: break
		d, i, j = best
		keep.discard(i)
		merges.append(dict(n=len(merges) + 1, frm=i, to=j, diff=d, uses=cnt[i], ok=None))
		cnt[j] += cnt.pop(i)
		for m in merges:  # chains: anything merged into i now goes to j
			if m['to'] == i: m['to'] = j
	return merges, len(keep)


def merge_sheet(merges, results, lib, store, trace_imgs, per_page=8):
	"""Pages of proposal cards. Each card: from | to | changed tiles (red), then the map 5x5 blocks around
	the first use, before and after, at 2x. The pink frame sits a few pixels OUTSIDE the block so its edges
	stay visible against the neighbours."""
	cache = {}
	def blk(i):
		if i not in cache:
			tv, ta, _, _ = block_info(i, lib, store)
			cache[i] = render_cell(tv, ta, lib)
		return cache[i]
	Z, R = 2, 2  # zoom, context radius in blocks
	ctx = (2 * R + 1) * 32 * Z
	cw, ch = 2 * ctx + 24, 20 + 64 + 18 + ctx + 18
	cols, pages = 2, []
	for p0 in range(0, len(merges), per_page):
		chunk = merges[p0:p0 + per_page]
		rows = (len(chunk) + cols - 1) // cols
		sheet = Image.new('RGB', (cols * (cw + 16), rows * (ch + 16)), (32, 32, 40))
		d = ImageDraw.Draw(sheet)
		for k, m in enumerate(chunk):
			ox, oy = (k % cols) * (cw + 16) + 8, (k // cols) * (ch + 16) + 8
			a, b = blk(m['frm']).resize((64, 64), Image.NEAREST), blk(m['to']).resize((64, 64), Image.NEAREST)
			sheet.paste(a, (ox, oy + 20)); sheet.paste(b, (ox + 76, oy + 20))
			diff = np.asarray(a).copy() // 3
			tv, ta, _, _ = block_info(m['frm'], lib, store); tv2, ta2, _, _ = block_info(m['to'], lib, store)
			for t in range(16):
				if tv[t] != tv2[t] or ta[t] != ta2[t]:
					x, y = (t % 4) * 16, (t // 4) * 16
					diff[y:y + 16, x:x + 16] = np.asarray(a)[y:y + 16, x:x + 16]
					diff[y:y + 16, x:x + 16, 0] = 255
			sheet.paste(Image.fromarray(diff), (ox + 152, oy + 20))
			d.text((ox, oy + 86), 'from', fill=(170, 170, 170)); d.text((ox + 76, oy + 86), 'to', fill=(170, 170, 170))
			d.text((ox + 152, oy + 86), 'changed tiles', fill=(170, 170, 170))
			where = '?'
			for name, r in results.items():
				if m['frm'] not in r['orig_ids']: continue
				c = r['orig_ids'].index(m['frm']); W = r['W']
				cx, cy = (c % W) * 32, (c // W) * 32
				box = (cx - R * 32, cy - R * 32, cx + (R + 1) * 32, cy + (R + 1) * 32)
				before = trace_imgs[name].crop(box)
				after = before.copy(); after.paste(blk(m['to']), (R * 32, R * 32))
				y0 = oy + 20 + 64 + 18
				for n, im in enumerate((before, after)):
					im = im.resize((ctx, ctx), Image.NEAREST)
					e = R * 32 * Z
					ImageDraw.Draw(im).rectangle([e - 5, e - 5, e + 32 * Z + 4, e + 32 * Z + 4], outline=(255, 0, 255), width=2)
					sheet.paste(im, (ox + n * (ctx + 24), y0))
				d.text((ox, y0 + ctx + 3), 'before', fill=(170, 170, 170))
				d.text((ox + ctx + 24, y0 + ctx + 3), 'after', fill=(170, 170, 170))
				where = f'{name.replace("One-Island-", "")} block ({c % W},{c // W})'
				break
			d.text((ox, oy + 2), f'#{m["n"]}   {m["diff"]}/16 tiles change   used {m["uses"]}x   {where}', fill=(255, 255, 255))
			if m['ok'] is not None:
				tag, col = ('ACCEPTED', (80, 220, 80)) if m['ok'] else ('REJECTED', (255, 70, 70))
				d.text((ox + 240, oy + 40), tag, fill=col, stroke_width=1, stroke_fill=(0, 0, 0))
				d.rectangle([ox - 4, oy - 4, ox + cw + 3, oy + ch + 3], outline=col, width=2)
		pages.append(sheet)
	return pages


def main():
	ap = argparse.ArgumentParser()
	ap.add_argument('idents', nargs='*')
	ap.add_argument('--ref', default='CianwoodCity')
	ap.add_argument('--reset', action='store_true', help='forget blocks.json (renumbers new blocks)')
	ap.add_argument('--max-diff', type=int, default=4, help='merge proposals: tiles that may differ')
	a = ap.parse_args()
	os.makedirs(OUT, exist_ok=True)
	sheet_img = Image.open(os.path.join(T.SRC, 'sevii_full_old.png')).convert('RGB')
	sheet_s = T.snap(np.asarray(sheet_img))
	bx, by = BOULDER_REF
	boulder_ref = sheet_s[by:by + 16, bx:bx + 16]
	lib = Library(a.ref)
	bj = os.path.join(OUT, 'blocks.json')
	store = dict(blocks=[], index={})
	if os.path.exists(bj) and not a.reset:
		store['blocks'] = json.load(open(bj))['blocks']
		for b in store['blocks']:
			k = (tuple(b['tiles']), tuple(b['attrs']))
			store['index'][k + (tuple(b['coll']), tuple(b['review'])) if 'variant_of' in b else k] = b['id']
	memo, report, results, trace_imgs = {}, [], {}, {}
	used_ids, used_tiles = set(), set()
	for ar in T.areas():
		if a.idents and ar['ident'] not in a.idents: continue
		r = trace_area(sheet_s, ar, lib, store, memo, boulder_ref)
		name, W, H = ar['ident'], r['W'], r['H']
		r['orig_ids'] = list(r['ids'])
		results[name] = r
		r['title'] = ar['title']
		src = sheet_img.crop((r['x0'], r['y0'], r['x0'] + W * 32, r['y0'] + H * 32))
		timg = Image.new('RGB', (W * 32, H * 32))
		cache = {}
		for i, (k, approx) in enumerate(r['cells']):
			if k not in cache: cache[k] = render_cell(k[0], k[1], lib)
			timg.paste(cache[k], ((i % W) * 32, (i // W) * 32))
		trace_imgs[name] = timg
		out = Image.new('RGB', (W * 32 * 3 + 16, H * 32), (255, 0, 255))
		out.paste(src, (0, 0)); out.paste(timg, (W * 32 + 8, 0))
		dimg = (np.asarray(src) // 3).copy()
		for i, j in r['bad']: dimg[j * 8:j * 8 + 8, i * 8:i * 8 + 8] = (255, 0, 0)
		out.paste(Image.fromarray(dimg.astype(np.uint8)), (W * 64 + 16, 0))
		out.save(os.path.join(OUT, name + '_cmp.png'))
		cimg, nflag = coll_review_image(r, lib, store, timg)
		cimg.resize((cimg.width * 2, cimg.height * 2), Image.NEAREST).save(os.path.join(OUT, name + '_coll.png'))
		ob = os.path.join(OUT, name + '.objects')
		if r['boulders']:
			with open(ob, 'w') as f:
				f.write(f'; {len(r["boulders"])} Strength boulders (map coords). Maps allow 17 object_events.\n')
				for x, y in r['boulders']:
					note = '' if x == int(x) and y == int(y) else '  ; off the 16 px grid, check'
					f.write(f'\tobject_event {int(x):2d}, {int(y):2d}, SPRITE_BOULDER, SPRITEMOVEDATA_STRENGTH_BOULDER, '
						f'0, 0, -1, -1, 0, OBJECTTYPE_SCRIPT, 0, StrengthBoulderScript, -1{note}\n')
		elif os.path.exists(ob): os.remove(ob)
		new_here = len({i for i in r['ids'] if i >= lib.nblocks})
		ex = sorted({i for i in r['ids'] if i < lib.nblocks})
		used_ids.update(r['ids'])
		for k, _ in r['cells']: used_tiles.update(k[0])
		line = (f'{name:38s} {W:3d}x{H:<3d} phase {r["px"]:2d},{r["py"]:2d}  tiles matched '
			f'{r["exact"] / max(r["tiles"], 1) * 100:5.1f}% ({len(r["bad"])} missing)  blocks used {len(set(r["ids"])):3d} '
			f'(johto {len(ex)}, new {new_here})  boulders {len(r["boulders"])}  wall quadrants to review {nflag}')
		print(line); report.append(line)
	json.dump(dict(base=lib.nblocks, ref=a.ref, imports=lib.imports, blocks=store['blocks']), open(bj, 'w'))
	merges, after = propose_merges(results, lib, store, a.max_diff)
	mj = os.path.join(OUT, 'merges.json')
	dp = os.path.join(HERE, 'merge_decisions.json')
	dec = {(x['frm'], x['to']): x['ok'] for x in json.load(open(dp))['decisions']} if os.path.exists(dp) else {}
	old = json.load(open(mj)) if os.path.exists(mj) else []
	prev = {(m['frm'], m['to']): m['n'] for m in old}
	top = max(prev.values(), default=0)
	for m in merges:
		k = (m['frm'], m['to'])
		if k in prev: m['n'] = prev[k]
		else: top += 1; m['n'] = top
		m['ok'] = dec.get(k)
	merges.sort(key=lambda m: m['n'])
	# Grids are written with the ACCEPTED merges applied; cards and proposals use the traced ids.
	sub = {m['frm']: m['to'] for m in merges if m['ok'] is True}
	final_ids = set()
	for name, r in results.items():
		ids = [sub.get(i, i) for i in r['ids']]
		final_ids.update(ids)
		W, H = r['W'], r['H']
		with open(os.path.join(OUT, name + '.txt'), 'w') as f:
			f.write(f'{r["title"]}\nwidth {W} height {H} origin_px {r["x0"]} {r["y0"]} phase_px {r["px"]} {r["py"]}\n')
			f.write('block ids are 16-bit here; >= 0x%02x are new (trace8/blocks.json); accepted merges applied\n' % lib.nblocks)
			for j in range(H):
				f.write(' '.join(f'{ids[j * W + i]:03x}' for i in range(W)) + '\n')
	gone = sorted(set(prev.values()) - {m['n'] for m in merges})
	after += sum(1 for m in merges if m['ok'] is False)
	live = {m['n'] for m in merges}
	json.dump(merges + [dict(m, gone=True) for m in old if m['n'] not in live], open(mj, 'w'), indent=0)
	for f in glob.glob(os.path.join(OUT, 'merges*.png')): os.remove(f)
	for n, page in enumerate(merge_sheet(merges, results, lib, store, trace_imgs) if merges else []):
		page.save(os.path.join(OUT, f'merges_{n + 1:02d}.png'))
	miss = collections.Counter(); ex = {}
	for k, (m, s) in memo.items():
		if not m[3]: miss[k] += 1; ex[k] = s
	used_lbl = collections.Counter(m[2] for m, _ in memo.values() if m[3] and m[2])
	nb = len(store['blocks'])
	live = [store['blocks'][i - lib.nblocks] for i in used_ids if i >= lib.nblocks]
	flagged = sum(len(b['review']) for b in live)
	tot = [f'', f'these areas use {len(used_ids)} distinct blocks ({sum(1 for i in used_ids if i < lib.nblocks)} Johto, '
		f'{sum(1 for i in used_ids if i >= lib.nblocks)} new) and {len(used_tiles)} distinct VRAM tiles; a tileset holds 256 blocks',
		f'merge proposals (<= {a.max_diff}/16 tiles, same collision): {len(merges)} '
		f'({sum(m["ok"] is False for m in merges)} rejected, {sum(m["ok"] is True for m in merges)} accepted, '
		f'{sum(m["ok"] is None for m in merges)} open), leaving {after} blocks if all open ones were accepted; '
		f'grids as written use {len(final_ids)} blocks; no longer proposed: {gone}; see merges_NN.png / merges.json',
		f'new-block quadrants set to WALL for review: {flagged} of {4 * len(live)} (red in NAME_coll.png)',
		f'imports: ' + ', '.join(f'{i["label"]} -> slot {i["slot"]:03x}' for i in lib.imports),
		f'distinct sheet tiles: {len(memo)}, matched {len(memo) - len(miss)}, approximated {len(miss)}',
		f'variant tiles used: {dict(used_lbl)}']
	for l in tot: print(l)
	open(os.path.join(OUT, 'report.txt'), 'w').write('\n'.join(report + tot) + '\n')
	mp = os.path.join(OUT, 'missing.png')
	if miss:
		keys = list(miss)
		cols = 16
		im = Image.new('RGB', (cols * 40, ((len(keys) + cols - 1) // cols) * 40), (40, 40, 40))
		for i, k in enumerate(keys):
			s = ex[k]
			rgb = np.stack([(s >> 10) & 31, (s >> 5) & 31, s & 31], -1).astype(np.uint8) << 3
			im.paste(Image.fromarray(rgb).resize((32, 32), Image.NEAREST), ((i % cols) * 40 + 4, (i // cols) * 40 + 4))
		im.save(mp)
	elif os.path.exists(mp): os.remove(mp)


if __name__ == '__main__':
	main()
