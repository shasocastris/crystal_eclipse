# cianwood.py preview OUT.png | wire
# The Celadon greenhouse cut from ../eclipse_unversioned/cianwood-city-cropped.png, whose
# 12x8-tile glasshouse sits on the 8x8 grid. Glass is PAL_BG_RED, which CeladonGlassPalette
# turns lavender in Celadon City: gray colour 0, water colours 0, 2 and 3.
#   preview  composites it into Celadon City, day and nite
#   wire     writes VRAM bank 1 tiles, blocks $84-$89, collision, CeladonCity.ablk (run once,
#            from a tree where kanto.png has no bank 1 tiles yet)
import os, sys
_CWD = os.getcwd()
_REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
os.chdir(_REPO_ROOT)
sys.path.insert(0, 'utils')
import render_overworld as R
from PIL import Image

REF = os.path.join(_REPO_ROOT, '..', 'eclipse_unversioned', 'cianwood-city-cropped.png')
CH = {(216, 248, 216): '.', (184, 184, 248): '-', (144, 152, 248): '=', (104, 96, 248): 'o',
	(56, 56, 56): '#', (192, 144, 56): 'b', (160, 120, 24): 'B', (104, 104, 104): 'g',
	(168, 168, 168): 'G', (248, 128, 8): 'O', (255, 255, 255): 'W', (248, 248, 56): 'Y'}
X0, Y0, W, H = 16, 15, 96, 64  # the building, including the frame line above it
SLOT = {'gray': 0, 'red': 1, 'water': 3, 'yellow': 4, 'brown': 5}
DOOR = {(8, 6), (9, 6), (8, 7), (9, 7)}
GLASS = {'.': 0, '-': 1, '=': 1, 'o': 2, '#': 3}
DOOR_TOP = {'.': 0, 'Y': 1, 'O': 2, '#': 3, 'b': 1, 'B': 2, '-': 0, 'o': 2}
DOOR_BOTTOM = {'.': 0, 'b': 1, 'B': 2, '#': 3, 'O': 2, 'Y': 1}

ref = Image.open(REF).convert('RGB')
G = [[CH[ref.getpixel((X0 + x, Y0 + y))] for x in range(W)] for y in range(H)]

# ground around the building: flood from the edges through the reference's sand colours
ext = [[False] * W for _ in range(H)]
stack = [(x, y) for x in range(W) for y in range(H) if x in (0, W - 1) or y in (0, H - 1)]
while stack:
	x, y = stack.pop()
	if not (0 <= x < W and 0 <= y < H) or ext[y][x] or (x // 8, y // 8) in DOOR:
		continue
	if G[y][x] not in '.bB':
		continue
	ext[y][x] = True
	stack += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]

def tile(tx, ty):
	"""(palette name, 8x8 colour indexes)"""
	if (tx, ty) in DOOR:
		pal, m = ('yellow', DOOR_TOP) if ty == 6 else ('brown', DOOR_BOTTOM)
	else:
		pal, m = 'red', GLASS
	px = [[0 if ext[ty * 8 + j][tx * 8 + i] and (tx, ty) not in DOOR else m[G[ty * 8 + j][tx * 8 + i]]
		for i in range(8)] for j in range(8)]
	return pal, px

def glass_pals(pals):
	# mirrors CeladonGlassPalette
	p = [list(x) for x in pals]
	g, w = p[SLOT['gray']], p[SLOT['water']]
	p[SLOT['red']] = [g[0], w[0], w[2], w[3]]
	return p

def preview(out):
	shots = []
	for time in ('day', 'nite'):
		e = R.ENGINES['cse']('summer', time)
		m = e.load_maps()['CeladonCity']
		ri = e.render_inputs
		e.render_inputs = lambda m, ri=ri: (*ri(m)[:3], glass_pals(ri(m)[3]), *ri(m)[4:])
		pals = e.render_inputs(m)[3]
		city = R.render_map(e, m)
		for ty in range(8):
			for tx in range(12):
				pal, px = tile(tx, ty)
				for j in range(8):
					for i in range(8):
						city.putpixel((32 + tx * 8 + i, 13 * 32 + ty * 8 + j), tuple(pals[SLOT[pal]][px[j][i]]))
		shots.append(city.crop((0, 0, 12 * 32, 18 * 32)))
	w, h = shots[0].size
	sheet = Image.new('RGB', (2 * w + 6, h), (255, 255, 255))
	for i, s in enumerate(shots):
		sheet.paste(s, (i * (w + 6), 0))
	sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST).save(out)

def wire():
	BANK1, XFLIP, YFLIP = 0x08, 0x20, 0x40
	flips = ((0, lambda p: p), (XFLIP, lambda p: tuple(r[::-1] for r in p)),
		(YFLIP, lambda p: p[::-1]), (XFLIP | YFLIP, lambda p: tuple(r[::-1] for r in p[::-1])))
	png = Image.open('gfx/tilesets/kanto.png').convert('L')
	assert png.size == (128, 64), png.size
	LV = {255: 0, 170: 1, 85: 2, 0: 3}
	known = {}
	for t in range(128):
		x, y = (t % 16) * 8, (t // 16) * 8
		k = tuple(tuple(LV[png.getpixel((x + i, y + j))] for i in range(8)) for j in range(8))
		for flip, f in flips:
			known.setdefault(f(k), (t, flip))
	new_tiles, lookup = [], {}
	cells = [[None] * 12 for _ in range(8)]
	for ty in range(8):
		for tx in range(12):
			pal, data = tile(tx, ty)
			px = tuple(map(tuple, data))
			if px in known:
				t, flip = known[px]
				cells[ty][tx] = (t, SLOT[pal] | flip)
				continue
			if px not in lookup:
				for flip, f in flips:
					lookup.setdefault(f(px), (len(new_tiles), flip))
				new_tiles.append(px)
			t, flip = lookup[px]
			cells[ty][tx] = (t, SLOT[pal] | BANK1 | flip)
	print('new bank 1 tiles:', len(new_tiles))
	assert len(new_tiles) <= 128

	out = Image.new('L', (128, 64 + (len(new_tiles) + 15) // 16 * 8), 255)
	out.paste(png, (0, 0))
	shade = [255, 170, 85, 0]
	for n, px in enumerate(new_tiles):
		x0, y0 = (n % 16) * 8, 64 + (n // 16) * 8
		for j in range(8):
			for i in range(8):
				out.putpixel((x0 + i, y0 + j), shade[px[j][i]])
	out.save('gfx/tilesets/kanto.png')

	meta = bytearray(open('data/tilesets/kanto_metatiles.bin', 'rb').read())
	attr = bytearray(open('data/tilesets/kanto_attributes.bin', 'rb').read())
	first = len(meta) // 16
	assert first == 0x84, hex(first)
	for by in range(2):
		for bx in range(3):
			for i in range(16):
				t, a = cells[by * 4 + i // 4][bx * 4 + i % 4]
				meta.append(t)
				attr.append(a)
	open('data/tilesets/kanto_metatiles.bin', 'wb').write(meta)
	open('data/tilesets/kanto_attributes.bin', 'wb').write(attr)

	coll = open('data/tilesets/kanto_collision.asm').read()
	for b in range(first, first + 6):
		q = ['WALL'] * 4
		if b == first + 5:  # door at building tiles 8-9: step (6, 29)
			q[2] = 'DOOR'
		coll += '\ttilecoll %s ; %02x\n' % (', '.join(q), b)
	open('data/tilesets/kanto_collision.asm', 'w').write(coll)

	blk = bytearray(open('maps/CeladonCity.ablk', 'rb').read())
	for by in range(2):
		for bx in range(3):
			blk[(13 + by) * 20 + 1 + bx] = first + by * 3 + bx
	open('maps/CeladonCity.ablk', 'wb').write(blk)
	print('blocks %02x-%02x' % (first, first + 5))

if __name__ == '__main__':
	if sys.argv[1] == 'preview':
		preview(os.path.join(_CWD, sys.argv[2]))
	elif sys.argv[1] == 'wire':
		wire()
