"""Union Cave expansion helper: vanilla TILESET_CAVE blocks + autotiled new terrain.

Design grids use one char per block:
  H rock/high   L floor   W water   ? vanilla block (from a paste)
  o boulder (random 28-2b)   O boulder pile (2e)   M exit mat (24, rim 23 below)
  D ladder on floor (1f)   U ladder in rock (07)   S stairs in a south cliff (12)
  F waterfall (2c), climbed with WATERFALL
  b floor left, boulder right (1e): a one-step lane
  v ledge (39, hop south)   C cave mouth in a south cliff (13)
Vanilla cells keep their block unless a neighbour's terrain class changed; then
rock and water are re-autotiled (cavelib rules mined from the 18 vanilla caves).
"""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../caves'))
from cavelib import tile_H, tile_W
REPO = os.path.normpath(os.path.join(HERE, '../../../..'))

H_SET = {0x00,0x01,0x04,0x05,0x06,0x07,0x08,0x09,0x0a,0x0b,0x0c,0x0d,0x0e,0x10,0x11,0x12,
	0x13,0x14,0x15,0x16,0x23,0x30,0x35,0x36,0x37,0x48,0x49}
W_SET = {0x0f,0x25,0x26,0x27,0x2c,0x32,0x33,0x3d,0x3e}
RETILE_H = {0x04,0x05,0x06,0x08,0x09,0x0a,0x0c,0x0d,0x0e,0x10,0x11}
RETILE_W = {0x0f,0x25,0x26,0x27,0x3d,0x3e}

def cls(b):
	return 'H' if b in H_SET else 'W' if b in W_SET else 'L'

def vanilla(name, w=10):
	d = open(f'{REPO}/maps/{name}.ablk', 'rb').read()
	return [list(d[i:i+w]) for i in range(0, len(d), w)]

class Map:
	def __init__(self, rows):
		self.W = len(rows[0]); self.H = len(rows)
		for i, r in enumerate(rows):
			assert len(r) == self.W, (i, len(r), r)
		self.ch = [list(r) for r in rows]
		self.vb = [[None] * self.W for _ in rows]   # vanilla byte
		self.vctx = [[None] * self.W for _ in rows] # vanilla 8-neighbour classes

	def paste(self, src, sx0, sy0, sw, sh, dx0, dy0):
		"""Copy src[sy0:sy0+sh][sx0:sx0+sw] to (dx0,dy0); context is taken from src."""
		SH, SW = len(src), len(src[0])
		def sc(x, y):
			return cls(src[y][x]) if 0 <= x < SW and 0 <= y < SH else 'H'
		for y in range(sh):
			for x in range(sw):
				X, Y, x0, y0 = dx0 + x, dy0 + y, sx0 + x, sy0 + y
				self.vb[Y][X] = src[y0][x0]
				self.ch[Y][X] = '?'
				self.vctx[Y][X] = tuple(sc(x0+a, y0+b) for b in (-1,0,1) for a in (-1,0,1))

	def set(self, x, y, c):
		"""Override one cell (vanilla or new) with a design char."""
		self.ch[y][x] = c; self.vb[y][x] = None

	def terrain(self):
		g = []
		for y in range(self.H):
			row = []
			for x in range(self.W):
				c = self.ch[y][x]
				if c == '?': row.append(cls(self.vb[y][x]))
				elif c in 'HUSC': row.append('H')
				elif c in 'WF': row.append('W')
				else: row.append('L')
			g.append(row)
		return g

	def build(self, seed=0):
		rng = random.Random(seed)
		g = self.terrain(); W, H = self.W, self.H
		at = lambda x, y: g[y][x] if 0 <= x < W and 0 <= y < H else 'H'
		out = bytearray()
		for y in range(H):
			for x in range(W):
				c, vb = self.ch[y][x], self.vb[y][x]
				ctx = tuple(at(x+a, y+b) for b in (-1,0,1) for a in (-1,0,1))
				if c == '?':
					if ctx == self.vctx[y][x] or (vb not in RETILE_H and vb not in RETILE_W):
						out.append(vb)
					elif vb in RETILE_H: out.append(tile_H(g, x, y))
					else: out.append(tile_W(g, x, y))
					continue
				if c == 'H': out.append(tile_H(g, x, y))
				elif c == 'W': out.append(tile_W(g, x, y))
				elif c == 'L': out.append(0x02)
				elif c == 'o': out.append(rng.choice([0x28,0x29,0x2a,0x2b]))
				elif c == 'O': out.append(0x2e)
				elif c == 'M': out.append(0x24)
				elif c == 'D': out.append(0x1f)
				elif c == 'U': out.append(0x07)
				elif c == 'S':
					assert tile_H(g, x, y) == 0x0d, (x, y, hex(tile_H(g, x, y)))
					out.append(0x12)
				elif c == 'C':
					assert tile_H(g, x, y) == 0x0d, (x, y)
					out.append(0x13)
				elif c == 'v': out.append(0x39)
				elif c == 'b': out.append(0x1e)
				elif c == 'F': out.append(0x2c)
				else: raise ValueError(f'char {c!r} at {x},{y}')
		# exit mats: the rock under a mat becomes the mat rim
		for y in range(H - 1):
			for x in range(W):
				if self.ch[y][x] == 'M' and g[y+1][x] == 'H': out[(y+1)*W + x] = 0x23
		return out

def emit(fn, blocks, W, head, tail):
	"""Write an .amap (tileset cave) with a per-map key for every block used."""
	chars = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ.,:;=-_~^*()[]{}<>|/!@$%&+'
	pref = {0x02: '.', 0x09: '#', 0x0f: '~', 0x28: 'o', 0x29: 'o', 0x2a: 'o', 0x2b: 'o'}
	used = sorted(set(blocks)); key = {}; pool = [c for c in chars if c not in '.#~o']
	for b in used:
		if b in pref and pref[b] not in key.values() or (b in (0x29,0x2a,0x2b) and False):
			key[b] = pref[b]
	for b in used:
		if b not in key: key[b] = pool.pop(0)
	rows = [''.join(key[blocks[y*W+x]] for x in range(W)) for y in range(len(blocks)//W)]
	for r in rows: assert len(r) == W
	if not os.path.isabs(fn): fn = os.path.join(HERE, fn)
	with open(fn, 'w') as f:
		f.write(head.rstrip('\n') + '\n')
		f.write('tileset cave\nref UnionCave1F\n')
		items = sorted(key.items())
		for i in range(0, len(items), 10):
			f.write('key ' + ' '.join(f'{c}={b:02x}' for b, c in items[i:i+10]) + '\n')
		f.write('grid:\n' + '\n'.join(rows) + '\nend\n')
		f.write(tail.rstrip('\n') + '\n')

def thin(M):
	"""Rock one block thick between open cells (renders badly): list of (x,y)."""
	g = M.terrain(); out = []
	op = lambda x, y: 0 <= x < M.W and 0 <= y < M.H and g[y][x] != 'H'
	for y in range(M.H):
		for x in range(M.W):
			if g[y][x] == 'H' and M.ch[y][x] != '?' and ((op(x, y-1) and op(x, y+1)) or (op(x-1, y) and op(x+1, y))):
				out.append((x, y))
	return out
