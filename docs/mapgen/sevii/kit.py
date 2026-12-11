#!/usr/bin/env python3
"""Sevii kit: rank trace8 blocks by value, and fit maps with Johto + a kit.

  venv/bin/python3 kit.py candidates [--n 48]
  venv/bin/python3 kit.py fit NAME [--picks kit_picks.json]
"""
import argparse, collections, glob, json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import johto_fit as J
E, T, ro = J.E, J.T, J.ro
REGION = os.path.join(HERE, 'trace8_all')  # all 23 maps; blocks.json ids are a superset of trace8's
AREAS = ['One-Island-Treasure-Beach', 'One-Island-Town', 'One-Island-Kindle-Road', 'One-Island-Mt-Ember']
SKIP_JOHTO = {0x07, 0x83}

# ---- materials ----
WATER_T = {0x014, 0x058}
MAT = {}
for t in (0x006, 0x01b): MAT[t] = 'P'
MAT[0x03c] = 'D'; MAT[0x03d] = 'C'
for t in (0x005, 0x004): MAT[t] = 'G'
for t in (0x02e, 0x02f, 0x03e, 0x03f): MAT[t] = 'T'
for t in (0x180, 0x165, 0x181): MAT[t] = 'S'
for t in (0x046, 0x047, 0x056, 0x057, 0x04e, 0x04f, 0x05e, 0x05f, 0x037, 0x038, 0x182): MAT[t] = 'X'
MAT.update({t: 'W' for t in WATER_T})
OPEN = set('PDGW')


def material(t, a, unmapped):
	if t in WATER_T or (a & 7) == 6: return 'W'
	if t in MAT: return MAT[t]
	if (a & 7) == 5: return 'R'
	unmapped[(t, a & 7)] += 1
	return '?'


DIRS = ['N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW']


def direction(mats):
	pts = [(i % 4, i // 4) for i in range(16) if mats[i] in OPEN]
	if not pts: return 'none', 0
	if len(pts) == 16: return 'all', 16
	dx = sum(p[0] for p in pts) / len(pts) - 1.5
	dy = sum(p[1] for p in pts) / len(pts) - 1.5
	if math.hypot(dx, dy) < 0.25: return 'mid', len(pts)
	ang = math.degrees(math.atan2(dx, -dy)) % 360  # 0 = N, clockwise
	return DIRS[int((ang + 22.5) // 45) % 8], len(pts)


def floor_type(mats):
	c = collections.Counter(m for m in mats if m in OPEN)
	return c.most_common(1)[0][0] if c else '-'


ROLES = ['town & other', 'stairs', 'ledges', 'shore', 'rock fill', 'slopes & shade', 'rock edges', 'ground', 'other']


def role_of(tiles, mats, coll):
	ms = set(mats)
	if 'X' in ms: return 'town & other'
	if any(c.startswith('HOP_') for c in coll): return 'ledges'
	if 'S' in ms: return 'stairs'
	if 'W' in ms and ms - {'W'}: return 'shore'
	allwall = all(c == 'WALL' for c in coll)
	if allwall and set(tiles) <= {0x04c, 0x03d}: return 'rock fill'
	if allwall and 0x03d in tiles: return 'slopes & shade'
	if 'R' in ms and ms & set('PDG'): return 'rock edges'
	if not allwall and 'R' not in ms and 'WALL' not in coll: return 'ground'
	return 'other'


def has_x(info, b):
	tv, ta, _ = info[b]
	return any(material(t, at, collections.Counter()) == 'X' for t, at in zip(tv, ta))


def setup():
	lib = E.Library('CianwoodCity')
	return lib, lib.eng.pals(lib.ref)


def rp(p):
	return p if p is None or os.path.isabs(p) else os.path.join(HERE, p)


GROUPS = ['One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Sevii']
GLAB = {g: str(i + 1) if i < 7 else 'S' for i, g in enumerate(GROUPS)}


def grp(name):
	return name.split('-')[0]


def load_all(lib, trace_dir, blocks_dir, areas):
	grids = {n: J.load_grid(trace_dir, n) for n in areas}
	info = J.load_blocks(lib, blocks_dir, None)
	return grids, info


def default_core(a):
	if a.no_core: return None
	if a.core: return a.core
	for p in (os.path.join(HERE, 'core_picks.json'), os.path.join(HERE, 'kit', 'core_recommended.json')):
		if os.path.exists(p): return p
	return None


def load_core(a):
	p = default_core(a)
	if not p: return p, []
	return p, sorted({int(x, 16) for x in json.load(open(p))['picks']})


def seen_adjacency(lib, *trace_dirs):
	H, V = J.adjacency(lib.eng)
	for p in [q for d in dict.fromkeys(trace_dirs) for q in glob.glob(os.path.join(d, '*.txt'))]:
		L = open(p).read().split('\n')
		if len(L) < 4 or not L[1].startswith('width'): continue
		W, Hh = int(L[1].split()[1]), int(L[1].split()[3])
		g = [int(x, 16) for l in L[3:] for x in l.split()]
		if len(g) != W * Hh: continue
		for y in range(Hh):
			for x in range(W):
				b = g[y * W + x]
				if x + 1 < W: H[b, g[y * W + x + 1]] += 1
				if y + 1 < Hh: V[b, g[(y + 1) * W + x]] += 1
	return H, V


def font():
	from PIL import ImageFont
	return ImageFont.load_default()


# ---- candidates ----
def cmd_candidates(a): rank(a, False)
def cmd_core(a): rank(a, True)


def rank(a, core_mode):
	pre = 'core_' if core_mode else ''
	lib, pals = setup()
	core_file, core = ([None, []] if core_mode else load_core(a))
	if a.n is None: a.n = 30 if core else 48
	nb = lib.nblocks
	grids, info = load_all(lib, a.trace_dir, a.blocks_dir, a.areas)
	uses, maps = collections.Counter(), collections.defaultdict(set)
	for n, (W, H, g) in grids.items():
		for b in g:
			if b >= nb: uses[b] += 1; maps[b].add(n)
	cands = sorted(b for b in uses if b not in set(core))
	if core_mode:
		cands = [b for b in cands if len({grp(m) for m in maps[b]}) >= a.min_groups]
	unmapped = collections.Counter()
	meta = {}
	for b in cands:
		tv, ta, co = info[b]
		mats = [material(t, at, unmapped) for t, at in zip(tv, ta)]
		role = role_of(tv, mats, co)
		d = dict(role=role, uses=uses[b], maps=sorted(maps[b]), groups=sorted({grp(m) for m in maps[b]}, key=GROUPS.index), coll=list(co), direction='', floor='-', open=0)
		if role in ('rock edges', 'shore', 'ground'):
			dr, op = direction(mats)
			d['floor'] = floor_type(mats)
			if role != 'ground': d['direction'], d['open'] = dr, op
			else: d['open'] = op
		meta[b] = d
	if unmapped:
		print('unmapped tiles (tile, pal): count')
		for k, v in sorted(unmapped.items()): print(f'  {k[0]:03x} pal{k[1]}: {v}')
	else:
		print('no unmapped tiles')

	# value ranking
	jids = [b for b in range(nb) if b not in SKIP_JOHTO]
	allids = jids + core + cands
	block_img, block_cls = J.render_info(lib, info, set(allids) | {b for g in grids.values() for b in g[2]})
	xf = {b: has_x(info, b) for b in set(allids) | {b for g in grids.values() for b in g[2]}}
	keys, wts, rows = [], [], {}
	for ai, (n, (W, H, g)) in enumerate(grids.items()):
		for b in g:
			k = (ai, b)
			if k not in rows: rows[k] = len(keys); keys.append(k); wts.append(0)
			wts[rows[k]] += 1
	wts = np.array(wts, np.int64)
	tb = [k[1] for k in keys]
	U = J.unary(len(tb), 1, [block_img[b] for b in tb], [block_cls[b] for b in tb], allids, block_img, block_cls, 400, 12, False,
		([xf[b] for b in allids], [xf[b] for b in tb]))
	nj = len(jids)
	jonly = U[:, :nj].min(1).astype(np.int64)
	base_total = int((jonly * wts).sum())
	cur = U[:, :nj + len(core)].min(1).astype(np.int64)
	core_rows = cur.copy()
	CU = U[:, nj + len(core):]
	left = list(range(len(cands)))
	total = int((cur * wts).sum())
	order = []
	curve = [(0, total)]
	while left:
		gains = (np.maximum(0, cur[:, None] - CU[:, left]) * wts[:, None]).sum(0)
		k = int(np.argmax(gains))
		ci = left.pop(k)
		cur = np.minimum(cur, CU[:, ci])
		g = int(gains[k]); total -= g
		order.append((cands[ci], g, total))
		curve.append((len(order), total))
	for r, (b, g, tot) in enumerate(order, 1):
		meta[b].update(rank=r, gain=g, gain_pct=100 * g / base_total, cum_pct=100 * tot / base_total)
	rec = [b for b, _, _ in order[:a.n]]
	recs = set(rec)
	picks = set()
	pp = os.path.join(HERE, 'core_picks.json' if core_mode else 'kit_picks.json')
	if os.path.exists(pp): picks = {int(x, 16) for x in json.load(open(pp))['picks']}
	os.makedirs(a.out, exist_ok=True)
	json.dump({'picks': [f'{b:03x}' for b in rec]}, open(os.path.join(a.out, pre + 'recommended.json'), 'w'))
	json.dump({f'{b:03x}': meta[b] for b in cands}, open(os.path.join(a.out, pre + 'candidates.json'), 'w'), indent=1)

	# text
	lines = [f'{len(cands)} candidates; baseline Johto-only cost {base_total}; recommended = top {a.n}']
	if core_mode: lines.append(f'core mode: blocks used in >= {a.min_groups} island groups; no core preloaded')
	else: lines.append(f'core file: {core_file} ({len(core)} blocks preloaded in the baseline; core blocks excluded from candidates)' if core else 'core file: none')
	lines.append('')
	byrole = collections.defaultdict(list)
	for b in cands: byrole[meta[b]['role']].append(b)
	for r in ROLES:
		bs = byrole.get(r, [])
		lines.append(f'{r}: {len(bs)} blocks, {sum(1 for b in bs if b in recs)} recommended, {sum(1 for b in bs if b in picks)} picked')
	lines += ['', 'curve: ' + ('extras' if core else 'kit') + ' size -> total cost % of Johto-only baseline (size 0 = ' + ('core only' if core else 'Johto only') + ')']
	steps = list(range(0, len(cands), 10)) + [len(cands)]
	for s in steps: lines.append(f'  {s:3d}: {100 * curve[s][1] / base_total:6.2f}%')
	kitcols = [cands.index(b) for b in rec]
	ck = np.minimum(core_rows, CU[:, kitcols].min(1)) if kitcols else core_rows
	ar = np.array([k[0] for k in keys])
	gn = [grp(nm) for nm in grids]
	tab, gtab = [], collections.defaultdict(lambda: [0, 0])
	for ai, nm in enumerate(grids):
		m = ar == ai
		bs = int((jonly[m] * wts[m]).sum()); ks = int((ck[m] * wts[m]).sum())
		tab.append((100 * ks / bs if bs else 0, nm, bs, ks))
		gtab[gn[ai]][0] += bs; gtab[gn[ai]][1] += ks
	what = ('core + ' if core else '') + f'top-{a.n} ' + ('extras' if core else 'kit')
	if core_mode: what = f'recommended core ({a.n})'
	lines += ['', f'per-group cost % with {what} (worst first)']
	for p_, g, bs, ks in sorted(((100 * v[1] / v[0], g, v[0], v[1]) for g, v in gtab.items()), reverse=True):
		lines.append(f'  {p_:6.2f}%  {g}  ({ks}/{bs})')
	lines += ['', f'per-area cost % with {what} (worst first)']
	for p_, nm, bs, ks in sorted(tab, reverse=True): lines.append(f'  {p_:6.2f}%  {nm}  ({ks}/{bs})')
	lines += ['', 'coverage (candidates/recommended/picked), rows = floor, cols = direction']
	cols = DIRS + ['all', 'mid']
	cov_tables = {}
	for r in ('rock edges', 'shore'):
		lines.append(f'[{r}]')
		lines.append('     ' + ''.join(f'{c:>9}' for c in cols))
		tab = {}
		for fl in 'PDGW':
			row = []
			for c in cols:
				bs = [b for b in byrole.get(r, []) if meta[b]['floor'] == fl and meta[b]['direction'] == c]
				row.append((len(bs), sum(1 for b in bs if b in recs), sum(1 for b in bs if b in picks)))
			tab[fl] = row
			lines.append(f'  {fl}  ' + ''.join(f'{"%d/%d/%d" % x:>9}' for x in row))
		cov_tables[r] = tab
	open(os.path.join(a.out, pre + 'candidates.txt'), 'w').write('\n'.join(lines) + '\n')
	print('\n'.join(lines))

	# cards
	f = font()
	CW, CH = 116, 154 if core_mode else 142
	PW, PHMAX = 1400, 1400
	pages, im, d, y = [], None, None, 0
	def newpage():
		nonlocal im, d, y
		im = Image.new('RGB', (PW, PHMAX), (24, 26, 32)); d = ImageDraw.Draw(im); y = 4
		pages.append(im)
	newpage()
	for r in ROLES:
		bs = byrole.get(r, [])
		tot_r = len(bs)
		if core_mode: bs = [b for b in bs if meta[b]['rank'] <= a.cards]
		if not bs: continue
		bs = sorted(bs, key=lambda b: (meta[b]['floor'], DIRS.index(meta[b]['direction']) if meta[b]['direction'] in DIRS else 9, meta[b]['direction'], meta[b]['open'], b))
		per = PW // CW
		if y + 22 + CH > PHMAX: newpage()
		d.rectangle([0, y, PW, y + 17], fill=(60, 70, 110)); d.text((6, y + 3), f'{r}  ({len(bs)}' + (f' of {tot_r})' if core_mode else ')'), fill=(255, 255, 255), font=f)
		y += 22
		x = 0
		for b in bs:
			if x + CW > PW: x = 0; y += CH
			if y + CH > PHMAX:
				newpage(); d.rectangle([0, y, PW, y + 17], fill=(60, 70, 110)); d.text((6, y + 3), f'{r} (cont.)', fill=(255, 255, 255), font=f); y += 22; x = 0
			tv, ta, co = info[b]
			cell = E.render_cell(tv, ta, lib).convert('RGB').resize((96, 96), Image.NEAREST)
			m = meta[b]
			col = (60, 200, 90) if b in recs else (70, 72, 80)
			d.rectangle([x + 1, y + 1, x + CW - 3, y + CH - 3], outline=col, width=2 if b in recs else 1)
			im.paste(cell, (x + 10, y + 5))
			d.text((x + 6, y + 104), f'{b:03x} x{m["uses"]}  {"".join(c[0] for c in co)}', fill=(230, 230, 230), font=f)
			l2 = f'#{m["rank"]} {m["gain_pct"]:.1f}%'
			d.text((x + 6, y + 116), l2, fill=(200, 200, 120), font=f)
			if m['direction']: d.text((x + 6, y + 127), f'{m["floor"]} {m["direction"]} {m["open"]}/16', fill=(150, 200, 255), font=f)
			elif m['role'] == 'ground': d.text((x + 6, y + 127), f'{m["floor"]} {m["open"]}/16', fill=(150, 200, 255), font=f)
			if core_mode: d.text((x + 6, y + 138), 'g ' + ' '.join(GLAB[g] for g in m['groups']), fill=(255, 170, 120), font=f)
			if b in picks:
				d.rectangle([x + 1, y + 1, x + CW - 3, y + CH - 3], outline=(255, 255, 255), width=4)
				d.text((x + 80, y + 116), 'PICK', fill=(255, 255, 255), font=f)
			x += CW
		y += CH
	for p in glob.glob(os.path.join(a.out, pre + 'candidates_*.png')): os.remove(p)
	for i, pg in enumerate(pages, 1):
		pg.crop((0, 0, PW, min(PHMAX, y + 4 if i == len(pages) else PHMAX))).save(os.path.join(a.out, f'{pre}candidates_{i:02d}.png'))

	# coverage image
	rows = sum(len(t) + 2 for t in cov_tables.values())
	cv = Image.new('RGB', (80 + 78 * len(cols), 24 * rows + 10), (24, 26, 32)); d = ImageDraw.Draw(cv)
	yy = 4
	for r, tab in cov_tables.items():
		d.text((4, yy), f'{r}  (cands/recommended/picked)', fill=(255, 255, 255), font=f); yy += 14
		for i, c in enumerate(cols): d.text((60 + 78 * i, yy), c, fill=(150, 200, 255), font=f)
		yy += 14
		for fl, row in tab.items():
			d.text((8, yy), fl, fill=(150, 200, 255), font=f)
			for i, (n1, n2, n3) in enumerate(row):
				colr = (230, 230, 230) if n1 else (90, 90, 90)
				if n3: colr = (255, 255, 255)
				elif n2: colr = (90, 230, 120)
				d.text((60 + 78 * i, yy), f'{n1}/{n2}/{n3}', fill=colr, font=f)
			yy += 14
		yy += 10
	cv.crop((0, 0, cv.width, yy + 4)).save(os.path.join(a.out, pre + 'coverage.png'))


# ---- fit ----
def cmd_fit(a):
	lib, pals = setup()
	nb = lib.nblocks
	W, Hh, grid = J.load_grid(a.trace_dir, a.name)
	info = J.load_blocks(lib, a.blocks_dir, pals)
	kp_ = os.path.join(HERE, 'kit_picks.json')
	pp = a.picks or (kp_ if os.path.exists(kp_) else os.path.join(a.out, 'recommended.json'))
	picks = sorted({int(x, 16) for x in json.load(open(pp))['picks']})
	core_file, core = load_core(a)
	picks = [b for b in picks if b not in set(core)]
	jc = sorted(({b for b in range(nb) if b not in J.EXCLUDE}) | {b for b in grid if b < nb})
	block_img, block_cls = J.render_info(lib, info, set(range(nb)) | set(picks) | set(core) | set(grid))
	tgt_img = [block_img[b] for b in grid]; tgt_cls = [block_cls[b] for b in grid]
	Hs, Vs = seen_adjacency(lib, a.trace_dir, a.blocks_dir)
	res = {}
	for key, cs in (('johto', jc), ('core', sorted(set(jc) | set(core))), ('core+extras', sorted(set(jc) | set(core) | set(picks)))):
		xf = {b: has_x(info, b) for b in set(cs) | set(grid)}
		res[key] = J.fit(lib, W, Hh, tgt_img, tgt_cls, cs, block_img, block_cls, Hs, Vs, 120, 400, 12, 6, False, quiet=True,
			gate=(lambda ids: [xf[b] for b in ids], [xf[b] for b in grid]))
	os.makedirs(a.out, exist_ok=True)
	n = W * Hh
	cset, pset = set(core), set(picks)
	def counts(p):
		return len({b for b in p if b in cset}), len({b for b in p if b in pset})
	def line(key):
		p, st = res[key]
		nc, ne = counts(p)
		return (f'{a.name} [{key}]: {W}x{Hh}, {st["distinct"]} distinct blocks ({nc} core, {ne} extra), '
			f'{len(st["cmis"])} of {4 * n} quadrants differ in collision class, {st["unseen"]} unseen pairs; '
			f'leaks {len(st["leaks"])}; blocked {len(st["blocked"])}; pixel error {100 * st["pix_err"]:.1f}%')
	lines = [line('johto'), line('core'), line('core+extras')]
	print('\n'.join(lines))
	kp = res['core+extras'][0]
	open(os.path.join(a.out, a.name + '_kit.txt'), 'w').write('\n'.join(lines) + f'\npicks: {pp}\ncore: {core_file} ({len(core)})\n' + '\n'.join(
		' '.join(f'{kp[y * W + x]:03x}' for x in range(W)) for y in range(Hh)) + '\n')
	cache = {}
	def render(pick):
		im = Image.new('RGB', (W * 32, Hh * 32))
		for c in range(n):
			b = pick[c]
			if b not in cache:
				tv, ta, _ = info[b]; cache[b] = E.render_cell(tv, ta, lib).convert('RGB')
			im.paste(cache[b], ((c % W) * 32, (c // W) * 32))
		return im
	cmp_img = Image.open(os.path.join(a.trace_dir, a.name + '_cmp.png'))
	one = cmp_img.crop((W * 32 + 8, 0, W * 64 + 8, Hh * 32))
	ji, ci, ki = render(res['johto'][0]), render(res['core'][0]), render(kp)
	ki.save(os.path.join(a.out, a.name + '_kit.png'))
	ko = J.overlay(ki, res['core+extras'][1]['blocked'], res['core+extras'][1]['leaks'])
	f = font()
	CAP = 40
	pw = W * 32
	out = Image.new('RGB', (pw * 5 + 32, Hh * 32 + CAP), (255, 0, 255))
	d = ImageDraw.Draw(out)
	def cap(i, l1, l2, l3):
		d.rectangle([i * (pw + 8), 0, i * (pw + 8) + pw, CAP - 1], fill=(24, 26, 32))
		for k, t in enumerate((l1, l2, l3)): d.text((i * (pw + 8) + 4, 2 + 12 * k), t, fill=(235, 235, 235), font=f)
	cap(0, f'{a.name} 1:1 trace', f'{len(set(grid))} distinct blocks, {len({b for b in grid if b >= nb})} new', '')
	for i, key, ttl in ((1, 'johto', 'Johto only'), (2, 'core', f'+ core ({len(core)})'),
			(3, 'core+extras', f'+ core + {len(picks)} extras'), (4, 'core+extras', 'core+extras walkability')):
		p, st = res[key]
		nc, ne = counts(p)
		cap(i, ttl + f': {st["distinct"]} blocks, {nc} core, {ne} extra',
			f'coll mismatch {len(st["cmis"])}  blocked {len(st["blocked"])}  leaks {len(st["leaks"])}',
			f'pixel err {100 * st["pix_err"]:.1f}%' + ('  red=blocked yellow=leak' if i == 4 else ''))
	for i, im in enumerate((one, ji, ci, ki, ko)): out.paste(im, (i * (pw + 8), CAP))
	out.save(os.path.join(a.out, a.name + '_3way.png'))


def main():
	ap = argparse.ArgumentParser()
	sub = ap.add_subparsers(dest='cmd', required=True)
	for nm in ('candidates', 'fit', 'core'):
		p = sub.add_parser(nm)
		p.add_argument('--trace-dir', default=REGION if nm == 'core' else E.OUT)
		p.add_argument('--blocks-dir', default=None, help='where blocks.json is read from (default: trace8_all, a superset of trace8)')
		p.add_argument('--areas', nargs='+', default=None, help='default: all Sevii maps for core, the One Island group otherwise')
		p.add_argument('--out', default=os.path.join(HERE, 'kit'))
		if nm == 'core':
			p.add_argument('--n', type=int, default=30)
			p.add_argument('--min-groups', type=int, default=3)
			p.add_argument('--cards', type=int, default=90)
			continue
		p.add_argument('--core'); p.add_argument('--no-core', action='store_true')
		if nm == 'candidates': p.add_argument('--n', type=int, default=None)
		else: p.add_argument('name'); p.add_argument('--picks')
	a = ap.parse_args()
	a.out = os.path.abspath(rp(a.out))
	a.trace_dir = rp(a.trace_dir)
	a.blocks_dir = rp(a.blocks_dir) or (REGION if os.path.exists(os.path.join(REGION, 'blocks.json')) else a.trace_dir)
	if a.areas is None: a.areas = [x['ident'] for x in T.areas()] if a.cmd == 'core' else AREAS
	if getattr(a, 'picks', None): a.picks = rp(a.picks)
	if getattr(a, 'core', None): a.core = rp(a.core)
	{'candidates': cmd_candidates, 'fit': cmd_fit, 'core': cmd_core}[a.cmd](a)


if __name__ == '__main__':
	main()
