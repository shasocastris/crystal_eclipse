#!/usr/bin/env python3
"""Sevii world layout: every outdoor map placed on one block grid.

  python3 world.py [--scale N]   # writes world.png, world_small.png, connections.txt

Positions keep the relative layout of Retro Redrawn's sevii_full_old.png
(traced maps sit at their sheet cell / 32, rounded; islands 4-7 moved 6 blocks
south to make room for the sea routes). Edge connections are derived from the
grid: maps whose rectangles touch along a side are connected, with
offset = neighbour position - own position along that side.
"""
import os as _os
_REPO_ROOT = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../../..'))
import argparse, json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import render_ablk as ra  # chdirs to the repo
from stamps import apply_stamps

# name: (source, x, y)   source 'T:ident' = traced, 'N:file' = new .amap output
MAPS = {
	'Mt. Ember':          ('T:One-Island-Mt-Ember', 0, -1),
	'Kindle Road':        ('T:One-Island-Kindle-Road', 0, 35),
	'One Island':         ('T:One-Island-Town', 0, 76),
	'Treasure Beach':     ('T:One-Island-Treasure-Beach', 0, 86),
	'Two Island':         ('T:Two-Island-Town', 19, 77),
	'Cape Brink':         ('T:Two-Island-Cape-Brink', 29, 65),
	'Bond Bridge':        ('T:Three-Island-Bond-Bridge', 50, 57),
	'Three Island':       ('T:Three-Island-Town', 91, 57),
	'Resort Gorgeous':    ('T:Five-Island-Resort-Gorgeous', 55, 112),
	'Water Labyrinth':    ('T:Five-Island-Water-Labyrinth', 34, 121),
	'Five Island':        ('T:Five-Island-Town-Meadow', 55, 130),
	'Memorial Pillar':    ('T:Five-Island-Memorial-Pillar', 75, 137),
	'Four Island':        ('T:Four-Island-Town', 0, 115),
	'Seven Island':       ('T:Seven-Island-Town-Trainer-Tower', 26, 135),
	'Sevault Canyon N':   ('T:Seven-Island-Seavault-Canyon-North', 29, 169),
	'Sevault Canyon S':   ('T:Seven-Island-Seavault-Canyon-South', 40, 195),
	'Tanoby Ruins':       ('T:Seven-Island-Tanoby-Ruins', 21, 211),
	'Outcast Island':     ('T:Six-Island-Outcast-Island', 96, 112),
	'Green Path':         ('T:Six-Island-Green-Path', 98, 144),
	'Six Island':         ('T:Six-Island-Town', 119, 162),
	'Ruin Valley':        ('T:Six-Island-Ruin-Valley', 107, 176),
	# new sea routes
	'Brink Passage':      ('N:brink_passage', 19, 48),
	'Rainbow Channel':    ('N:rainbow_channel', 92, 83),
	'Rainbow Shoals':     ('N:rainbow_shoals', 60, 88),
	'Treasure Strait':    ('N:treasure_strait', 10, 87),
	'Icefall Sound':      ('N:icefall_sound', 20, 113),
	"Swimmers' Narrows":  ('N:swimmers_narrows', 45, 131),
	'Pillar Current':     ('N:pillar_current', 86, 145),
	'Tanoby Reach':       ('N:tanoby_reach', 77, 191),
}
# Reached only by ship; drawn in a far-sea band, not on the grid.
FAR = {
	'Navel Rock':      'T:Sevii-Islands-Navel-Rock',
	'Birth Island':    'T:Sevii-Islands-Birth-Island',
	'Umbra Isle':      'N:umbra_isle',
	'Coralline Atoll': 'N:coralline_atoll',
}
# Whirlpool reefs: (map, block row). Islands 4-7 lie south of these.
GATES = [('Rainbow Channel', 4), ('Treasure Strait', 18)]
# Ferry lines drawn on the overview: (from map, to far map)
FERRIES = [('One Island', 'Navel Rock'), ('One Island', 'Birth Island'),
	('Six Island', 'Umbra Isle'), ('Seven Island', 'Coralline Atoll')]
REF = 'CianwoodCity'
SEA_DEEP = (24, 28, 72)


def size_of(src):
	kind, name = src.split(':', 1)
	if kind == 'T':
		t = open(os.path.join(HERE, 'traced', name + '.txt')).read().split('\n')[1].split()
		return int(t[1]), int(t[3])
	m = json.load(open(os.path.join(HERE, 'new', name + '.json')))
	return m['w'], m['h']


def blocks_of(src):
	kind, name = src.split(':', 1)
	if kind == 'T':
		p = os.path.join(HERE, 'traced', name + '.ablk')
		fix = os.path.join(HERE, 'traced', name + '.fix.ablk')
		return open(fix if os.path.exists(fix) else p, 'rb').read()
	return open(os.path.join(HERE, 'new', name + '.ablk'), 'rb').read()


def stamps_of(src):
	kind, name = src.split(':', 1)
	p = os.path.join(HERE, 'new' if kind == 'N' else 'traced', name + '.stamps')
	return p if os.path.exists(p) else None


def rects():
	out = {}
	for n, (src, x, y) in MAPS.items():
		if src.startswith('N:') and not os.path.exists(os.path.join(HERE, 'new', src[2:] + '.json')):
			continue
		w, h = size_of(src)
		out[n] = (x, y, w, h)
	return out


def connections(r):
	conns, problems = [], []
	names = list(r)
	for a in names:
		ax, ay, aw, ah = r[a]
		for b in names:
			if a == b: continue
			bx, by, bw, bh = r[b]
			if ax < bx + bw and bx < ax + aw and ay < by + bh and by < ay + ah:
				if a < b: problems.append(f'OVERLAP {a} / {b}')
				continue
			ox = min(ax + aw, bx + bw) - max(ax, bx)
			oy = min(ay + ah, by + bh) - max(ay, by)
			if by + bh == ay and ox > 0: conns.append((a, 'north', b, bx - ax, ox))
			if ay + ah == by and ox > 0: conns.append((a, 'south', b, bx - ax, ox))
			if bx + bw == ax and oy > 0: conns.append((a, 'west', b, by - ay, oy))
			if ax + aw == bx and oy > 0: conns.append((a, 'east', b, by - ay, oy))
	seen = {}
	for a, d, b, off, ov in conns:
		seen.setdefault((a, d), []).append(b)
	for k, v in seen.items():
		if len(v) > 1: problems.append(f'TWO CONNECTIONS {k}: {v}')
	return conns, problems


def render_map(src, eng, ref, scale=1):
	w, h = size_of(src)
	img = ra.render(blocks_of(src), w, eng, ref)
	st = stamps_of(src)
	if st: apply_stamps(img, st)
	return img


def main():
	ap = argparse.ArgumentParser()
	ap.add_argument('--time', default='day')
	ap.add_argument('--small', type=int, default=4)
	a = ap.parse_args()
	r = rects()
	conns, problems = connections(r)
	with open(os.path.join(HERE, 'connections.txt'), 'w') as f:
		f.write('# derived by world.py: map, direction, neighbour, offset (blocks), overlap\n')
		for c in sorted(conns):
			f.write(f'{c[0]:20s} {c[1]:5s} {c[2]:20s} {c[3]:4d}  {c[4]:3d}\n')
		for p in problems:
			f.write('!! ' + p + '\n')
	for p in problems: print('!!', p)
	eng, ref = ra.engine_and_ref(REF, 'summer', a.time)
	minx = min(v[0] for v in r.values()); miny = min(v[1] for v in r.values())
	maxx = max(v[0] + v[2] for v in r.values()); maxy = max(v[1] + v[3] for v in r.values())
	pad, far_w = 4, 40
	W = (maxx - minx + 2 * pad + far_w) * 32
	H = (maxy - miny + 2 * pad) * 32
	img = Image.new('RGB', (W, H), SEA_DEEP)
	ox, oy = (pad - minx) * 32, (pad - miny) * 32
	for n, (x, y, w, h) in r.items():
		img.paste(render_map(MAPS[n][0], eng, ref), (ox + x * 32, oy + y * 32))
	# far-sea band on the right
	fx = (maxx - minx + 2 * pad) * 32 + 32
	fy = 4 * 32
	far_pos = {}
	for n, src in FAR.items():
		if src.startswith('N:') and not os.path.exists(os.path.join(HERE, 'new', src[2:] + '.json')):
			continue
		m = render_map(src, eng, ref)
		img.paste(m, (fx, fy))
		far_pos[n] = (fx, fy, m.width, m.height)
		fy += m.height + 96
	big = img
	sm = a.small
	small = big.resize((W // sm, H // sm), Image.BOX)
	d = ImageDraw.Draw(small)
	try:
		font = ImageFont.truetype('DejaVuSans-Bold.ttf', 14)
	except OSError:
		font = ImageFont.load_default()
	for n, (x, y, w, h) in r.items():
		px, py = (ox + x * 32) // sm, (oy + y * 32) // sm
		new = MAPS[n][0].startswith('N:')
		d.rectangle([px, py, px + w * 32 // sm - 1, py + h * 32 // sm - 1], outline=(255, 210, 0) if new else (255, 255, 255))
		d.text((px + 3, py + 2), n, fill=(255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
	for n, (fx_, fy_, w, h) in far_pos.items():
		d.rectangle([fx_ // sm, fy_ // sm, (fx_ + w) // sm - 1, (fy_ + h) // sm - 1], outline=(255, 120, 255))
		d.text((fx_ // sm + 3, fy_ // sm + 2), n + ' (ship)', fill=(255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
	for n, row in GATES:
		if n not in r: continue
		x, y, w, h = r[n]
		py = (oy + (y + row) * 32 + 8) // sm
		d.line([(ox + x * 32) // sm, py, (ox + (x + w) * 32) // sm, py], fill=(255, 40, 40), width=3)
		d.text(((ox + x * 32) // sm + 3, py + 3), 'WHIRLPOOL', fill=(255, 80, 80), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
	for a_, b_ in FERRIES:
		if a_ not in r or b_ not in far_pos: continue
		x, y, w, h = r[a_]
		x0, y0 = (ox + (x + w // 2) * 32) // sm, (oy + (y + h // 2) * 32) // sm
		fx_, fy_, fw, fh = far_pos[b_]
		x1, y1 = fx_ // sm, (fy_ + fh // 2) // sm
		n = 40
		for i in range(0, n, 2):
			t0, t1 = i / n, (i + 1) / n
			d.line([x0 + (x1 - x0) * t0, y0 + (y1 - y0) * t0, x0 + (x1 - x0) * t1, y0 + (y1 - y0) * t1], fill=(255, 120, 255), width=2)
	kx, ky = 8, H // sm - 70
	d.text((kx, ky), 'white = traced FRLG area   yellow = new map   pink = ship-only   red = Whirlpool gate   dashed = ferry', fill=(255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
	d.text((kx, ky + 20), 'Ferry to Kanto (Vermilion) and the ship-only islands sails from One Island harbour; Umbra/Coralline lines show the nearest port.', fill=(255, 255, 255), font=font, stroke_width=2, stroke_fill=(0, 0, 0))
	big.save(os.path.join(HERE, f'world_{a.time}.png'))
	small.save(os.path.join(HERE, f'world_{a.time}_small.png'))
	print('world', W // 32, 'x', H // 32, 'blocks;', len(conns), 'connections')


if __name__ == '__main__':
	main()
