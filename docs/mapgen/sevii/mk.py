#!/usr/bin/env python3
"""Build a new Sevii map and check its seams against its grid neighbours.

  python3 mk.py NAME            # amap.py new/NAME.amap, write new/NAME.json, seam report
  python3 mk.py NAME --context W H  # text view of the world around the planned rect

Seams: along every shared edge, the border cells of both maps are printed as
W (water), L (land), X (wall/rock) per 16px step; a W|W or L|L pair is a passage.
"""
import os as _os
_REPO_ROOT = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../../..'))
import argparse, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
AMAP = os.path.join(os.path.dirname(HERE), 'handmade', 'amap.py')
sys.path.insert(0, HERE)


def coll():
	c = {}
	for line in open(os.path.join(_REPO_ROOT, 'data/tilesets/johto_collision.asm')):
		m = re.match(r'\s*tilecoll\s+(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\s*;\s*([0-9a-f]+)', line)
		if m: c[int(m.group(5), 16)] = [m.group(i) for i in range(1, 5)]
	return c


def cls(n):
	if n in ('WATER', 'WHIRLPOOL', 'WATERFALL') or n.startswith('WARP_SURF'): return 'W'
	if n in ('FLOOR', '01', 'TALL_GRASS', 'LONG_GRASS', 'LADDER') or n.startswith('HOP'): return 'L'
	return 'X'


def steps(src, C):
	import world
	w, h = world.size_of(src)
	data = world.blocks_of(src)
	g = [[None] * (2 * w) for _ in range(2 * h)]
	for i, b in enumerate(data[:w * h]):
		q = C.get(b, ['WALL'] * 4)
		x, y = i % w * 2, i // w * 2
		g[y][x], g[y][x + 1], g[y + 1][x], g[y + 1][x + 1] = (cls(v) for v in q)
	return g


def seams(name):
	import world
	r = world.rects()
	conns, problems = world.connections(r)
	C = coll()
	me = [k for k, v in world.MAPS.items() if v[0] == 'N:' + name]
	if not me: sys.exit(f'{name} not in world.MAPS')
	me = me[0]
	for p in problems: print('!!', p)
	for a, d, b, off, ov in conns:
		if a != me: continue
		ga, gb = steps(world.MAPS[a][0], C), steps(world.MAPS[b][0], C)
		ax, ay, aw, ah = r[a]; bx, by, bw, bh = r[b]
		if d in ('north', 'south'):
			lo, hi = max(ax, bx), min(ax + aw, bx + bw)
			ra = ga[0] if d == 'north' else ga[-1]
			rb = gb[-1] if d == 'north' else gb[0]
			sa = ''.join(ra[(x - ax) * 2 + k] for x in range(lo, hi) for k in (0, 1))
			sb = ''.join(rb[(x - bx) * 2 + k] for x in range(lo, hi) for k in (0, 1))
			print(f'{d:5s} -> {b} (offset {off}, cols {lo - ax}..{hi - ax - 1} of mine)')
		else:
			lo, hi = max(ay, by), min(ay + ah, by + bh)
			ca = 0 if d == 'west' else -1
			cb = -1 if d == 'west' else 0
			sa = ''.join(ga[(y - ay) * 2 + k][ca] for y in range(lo, hi) for k in (0, 1))
			sb = ''.join(gb[(y - by) * 2 + k][cb] for y in range(lo, hi) for k in (0, 1))
			print(f'{d:5s} -> {b} (offset {off}, rows {lo - ay}..{hi - ay - 1} of mine)')
		print('   mine ', sa)
		print('   them ', sb)
		bad = sum(1 for x, y in zip(sa, sb) if (x == 'W') != (y == 'W') and 'X' not in (x, y))
		ok = sum(1 for x, y in zip(sa, sb) if x == y == 'W')
		print(f'   water passages {ok} steps; land/water mismatches {bad}')


def context(name, w, h, m=3):
	"""Block-level view of the world around NAME's rect (w x h): one char per
	block, ~ water, . land, # wall, ? the new map, space = open sea (no map)."""
	import world
	C = coll()
	x0, y0 = [(v[1], v[2]) for v in world.MAPS.values() if v[0] == 'N:' + name][0]
	view = {}
	for n, (s, nx, ny) in world.MAPS.items():
		if s == 'N:' + name: continue
		if s.startswith('N:') and not os.path.exists(os.path.join(HERE, 'new', s[2:] + '.json')): continue
		g = steps(s, C)
		for j in range(len(g) // 2):
			for i in range(len(g[0]) // 2):
				q = g[2 * j][2 * i] + g[2 * j][2 * i + 1] + g[2 * j + 1][2 * i] + g[2 * j + 1][2 * i + 1]
				ch = '~' if q.count('W') >= 3 else '.' if q.count('L') >= 2 else '#' if 'W' not in q else 'r'
				view[(nx + i, ny + j)] = ch
	print(f'{name}: {w}x{h} at {x0},{y0}; r = rock/water mix')
	print('     ' + ''.join(str((x - x0) % 10) if 0 <= x - x0 < w else ' ' for x in range(x0 - m, x0 + w + m)))
	for y in range(y0 - m, y0 + h + m):
		row = ''.join('?' if 0 <= x - x0 < w and 0 <= y - y0 < h else view.get((x, y), ' ')
			for x in range(x0 - m, x0 + w + m))
		print(f'{y - y0:4d} {row}')


def main():
	ap = argparse.ArgumentParser()
	ap.add_argument('name'); ap.add_argument('--context', nargs=2, type=int, metavar=('W', 'H'))
	a = ap.parse_args()
	if a.context:
		return context(a.name, *a.context)
	src = os.path.join(HERE, 'new', a.name + '.amap')
	out = subprocess.run([sys.executable, AMAP, src], capture_output=True, text=True)
	print(out.stdout.strip()); print(out.stderr.strip())
	m = re.search(r': (\d+)x(\d+) blocks', out.stdout)
	if not m: sys.exit(1)
	json.dump({'w': int(m.group(1)), 'h': int(m.group(2))}, open(os.path.join(HERE, 'new', a.name + '.json'), 'w'))
	seams(a.name)


if __name__ == '__main__':
	main()
