"""Mock-up stamps: pieces of ../eclipse_unversioned/pokemon_tiles.png (Gen 1/2/SW97
art not in Eclipse's tilesets) coloured with a Johto palette and pasted over a
block render. PREVIEW ONLY: a stamped piece still has to be imported as tiles
and blocks. A .stamps file has one `PIECE STEP_X STEP_Y` per line (16px steps).
"""
import os as _os
_REPO_ROOT = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../../..'))
_ROMHACKS = _os.path.dirname(_REPO_ROOT)
import os
from PIL import Image

SHEET = os.path.join(_ROMHACKS, 'eclipse_unversioned/pokemon_tiles.png')

PAL = {
	'tree':  [None, (99, 206, 8), (41, 115, 0), (57, 57, 57)],
	'rock':  [(222, 255, 222), (198, 148, 57), (165, 123, 24), (57, 57, 57)],
	'stone': [(240, 240, 240), (173, 173, 173), (107, 107, 107), (57, 57, 57)],
	'boat':  [(240, 240, 240), (173, 173, 173), (247, 82, 49), (57, 57, 57)],
	'dusk':  [(255, 156, 198), (148, 156, 255), (57, 90, 123), (24, 24, 40)],
}
# name: (sheet x, y, w, h, palette, origin) -- SW97 / Gen 1 pieces
PIECES = {
	'palm':       (954, 260, 16, 32, 'tree', 'SW97 palm'),
	'palm2':      (990, 260, 16, 32, 'tree', 'SW97 palm (light)'),
	'dome_cave':  (756, 2007, 48, 40, 'rock', 'SW97 boulder-dome cave'),
	'dome_cave2': (856, 2109, 48, 40, 'rock', 'SW97 boulder-dome cave'),
	'dome':       (806, 2151, 48, 48, 'rock', 'SW97 boulder dome, no mouth'),
	'dome_low':   (756, 2049, 48, 24, 'rock', 'SW97 low boulder ridge'),
	'ferry':      (756, 1334, 128, 56, 'boat', 'Gen 1 S.S. Anne-style boat'),
	'shrine':     (756, 1679, 80, 96, 'stone', 'SW97 shrine gate with stair'),
	'stair_cave': (888, 1727, 48, 48, 'stone', 'SW97 stair down into a cave'),
	'tower':      (888, 1575, 64, 96, 'dusk', 'SW97 pagoda'),
}

_sheet = None


def piece(name):
	global _sheet
	if _sheet is None:
		_sheet = Image.open(SHEET).convert('RGB')
	x, y, w, h, pal, _ = PIECES[name]
	src = _sheet.crop((x, y, x + w, y + h)).load()
	img = Image.new('RGBA', (w, h))
	px = img.load()
	for j in range(h):
		for i in range(w):
			l = sum(src[i, j]) / 3
			s = 3 if l < 42 else 2 if l < 128 else 1 if l < 214 else 0
			c = PAL[pal][s]
			px[i, j] = (0, 0, 0, 0) if c is None else c + (255,)
	return img


def apply_stamps(img, path):
	for line in open(path):
		w = line.split('#', 1)[0].split()
		if len(w) != 3: continue
		p = piece(w[0])
		img.paste(p, (int(w[1]) * 16, int(w[2]) * 16), p)
