"""New Bark Town + Route 29 NPC schedule draft, and mockup renders of it.

Run from the repo root (needs a built tree for tile graphics):
	python3 docs/living_npcs/schedule.py
Writes docs/living_npcs/*.png and prints the per-band headcount matrix.
"""
import os
import re
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, 'utils')
import render_overworld as ro  # noqa: E402

M, D, E, N = 'MORN', 'DAY', 'EVE', 'NITE'
ALLT = (M, D, E, N)
SP, SU, AU, WI = 'SPRING', 'SUMMER', 'AUTUMN', 'WINTER'
ALLS = (SP, SU, AU, WI)

# id, label, x, y, sprite png, palette, facing, times, seasons, status
# facing: down/up/left/right. status: keep / move / new / story / fixed
NEW_BARK = [
	('NB1', 'Teacher (story)', 6, 8, 'sprites/teacher', 'red', 'down', ALLT, ALLS, 'story'),
	('NB2', 'Teacher (daily)', 6, 8, 'sprites/teacher', 'red', 'down', (M, D), ALLS, 'new'),
	('NB3', 'Fisher', 17, 7, 'sprites/fisher', 'green', 'right', (M, E), (SP, SU, AU), 'move'),
	('NB4', 'Rival', 3, 2, 'sprites/rival', 'red', 'right', ALLT, ALLS, 'story'),
	('NB5', 'Gramps', 10, 6, 'sprites/gramps', 'brown', 'down', (M,), ALLS, 'new'),
	('NB6', 'Granny', 2, 13, 'sprites/granny', 'purple', 'left', (D,), (SP, SU, AU), 'new'),
	('NB7', 'Twin', 8, 10, 'sprites/twin', 'red', 'down', (D, E), ALLS, 'new'),
	('NB8', 'Bug Catcher', 16, 12, 'sprites/bug_catcher', 'blue', 'right', (D,), (SU,), 'new'),
	('NB10', 'Scientist', 6, 5, 'sprites/scientist', 'blue', 'down', (E,), ALLS, 'new'),
	('NB11', 'Officer', 12, 7, 'sprites/officer', 'blue', 'down', (N,), ALLS, 'new'),
	('NB12', 'Stargazer', 15, 14, 'sprites/youngster', 'green', 'up', (N,), (AU, WI), 'new'),
	('NB13', 'Pidgey', 10, 4, 'following/pidgey', 'brown', 'down', (M,), (SP, SU), 'new'),
]

ROUTE_29 = [
	('R1', 'Cooltrainer Andy', 50, 12, 'sprites/cooltrainer_m', 'blue', 'up', ALLT, ALLS, 'fixed'),
	('R2', 'Youngster', 27, 16, 'sprites/youngster', 'green', 'down', (D, E), ALLS, 'keep'),  # flag-driven; all hours until ZEPHYRBADGE
	('R3', 'Teacher', 15, 11, 'sprites/teacher', 'green', 'down', (M, D), (SP, SU, AU), 'keep'),  # flag-driven; all hours until ZEPHYRBADGE
	('R4', 'Fruit tree', 12, 2, 'sprites/fruit_tree', 'tree', 'down', ALLT, ALLS, 'fixed'),
	('R5', 'Fisher', 25, 3, 'sprites/fisher', 'blue', 'up', (D, E), ALLS, 'keep'),
	('R6', 'Cooltrainer M', 13, 4, 'sprites/cooltrainer_m', 'red', 'down', (E, N), (SP, SU, AU), 'keep'),
	('R7', 'Tuscany', 29, 12, 'sprites/teacher', 'red', 'down', ALLT, ALLS, 'fixed'),
	('R8', 'Potion', 48, 2, 'sprites/poke_ball', 'red', 'down', ALLT, ALLS, 'fixed'),
	('R9', 'Fruit tree (off-map)', -3, 3, None, None, None, ALLT, ALLS, 'fixed'),
	('R10', 'Fruit tree (off-map)', -5, 3, None, None, None, ALLT, ALLS, 'fixed'),
	('R11', 'Bug Catcher', 21, 4, 'sprites/bug_catcher', 'blue', 'left', (M, D), (SU,), 'new'),
	('R12', 'Lass', 24, 11, 'sprites/lass', 'pink', 'down', (D,), (SP,), 'new'),
	('R13', 'Sentret', 46, 8, 'following/sentret', 'brown', 'down', (M, D), (SP, SU, AU), 'new'),
	('R14', 'Hoothoot', 11, 2, 'following/hoothoot', 'brown', 'down', (N,), ALLS, 'new'),
	('R15', 'Pokéfan M', 20, 14, 'sprites/pokefan_m', 'brown', 'down', (M, E), ALLS, 'new'),
	('R16', 'Granny (edge copy)', 62, 13, None, None, None, (D,), (SP, SU, AU), 'fixed'),
	('R17', 'Beauty', 27, 3, 'sprites/beauty', 'red', 'down', (N,), (SP, SU), 'new'),
]

PAL_ORDER = ['red', 'blue', 'green', 'brown', 'purple', 'gray', 'pink', 'teal',
	'yellow', 'orange', 'azure', 'white', 'black', 'poke ball', 'deco item', 'key item', 'tree']
TIME_KEY = {M: 'morn', D: 'day', E: 'eve', N: 'nite'}
FRAME = {'down': 0, 'up': 1, 'left': 2, 'right': 2}


def npc_palettes():
	pals, cur = {}, None
	for line in open('gfx/overworld/npc_sprites.pal'):
		m = re.match(r';\s*(morn|day|nite|eve)\s*$', line)
		if m:
			cur, idx = m[1], 0
			continue
		m = re.match(r'\s*RGB\s+(.*?)\s*;', line)
		if m and cur and idx < len(PAL_ORDER):
			v = [int(n) for n in re.split(r'[,\s]+', m[1]) if n]
			pals[cur, PAL_ORDER[idx]] = [tuple(c * 255 // 31 for c in v[i:i + 3]) for i in (0, 3, 6, 9)]
			idx += 1
	return pals


def sprite(path, pal, facing, colors):
	src = Image.open(f'gfx/{path}.png').convert('L')
	f = src.crop((0, FRAME[facing] * 16, 16, FRAME[facing] * 16 + 16))
	if facing == 'right':
		f = f.transpose(Image.FLIP_LEFT_RIGHT)
	out = Image.new('RGBA', (16, 16))
	shade = {255: 0, 170: 1, 85: 2, 0: 3}
	for y in range(16):
		for x in range(16):
			s = shade[min(shade, key=lambda k: abs(k - f.getpixel((x, y))))]
			if s:
				out.putpixel((x, y), colors[s] + (255,))
	return out


def present(e, t, s, post_starter=True):
	if post_starter and e[9] == 'story':
		return False
	return t in e[7] and s in e[8]


def render(mapname, npcs, seasons, scale, out):
	pals = npc_palettes()
	rows = []
	for t in ALLT:
		row = []
		for s in seasons:
			eng = ro.CSE(s.lower(), TIME_KEY[t])
			img = ro.render_map(eng, eng.load_maps()[mapname]).convert('RGBA')
			for e in npcs:
				if e[4] and present(e, t, s) and e[2] >= 0:
					img.alpha_composite(sprite(e[4], e[5], e[6], pals[TIME_KEY[t], e[5]]), (e[2] * 16, e[3] * 16 - 4 if e[9] != 'fixed' or e[5] != 'tree' else e[3] * 16))
			img = img.resize((img.width * scale, img.height * scale), Image.NEAREST)
			d = ImageDraw.Draw(img)
			d.rectangle((0, 0, 110, 14), fill=(0, 0, 0, 200))
			d.text((3, 2), f'{t} / {s}', fill=(255, 255, 255))
			row.append(img)
		rows.append(row)
	w, h = rows[0][0].size
	sheet = Image.new('RGB', (w * len(seasons) + 4 * (len(seasons) - 1), h * 4 + 12), (40, 40, 40))
	for r, row in enumerate(rows):
		for c, img in enumerate(row):
			sheet.paste(img, (c * (w + 4), r * (h + 4)))
	sheet.save(out)


def key(mapname, npcs, out):
	"""Every planned position at 2x, labelled with its id"""
	eng = ro.CSE('summer', 'day')
	img = ro.render_map(eng, eng.load_maps()[mapname]).convert('RGB')
	img = img.resize((img.width * 2, img.height * 2), Image.NEAREST)
	d = ImageDraw.Draw(img)
	colour = {'new': (255, 0, 255), 'move': (255, 140, 0), 'keep': (0, 160, 255), 'fixed': (120, 120, 120), 'story': (255, 255, 0)}
	seen = {}
	for e in npcs:
		if e[2] < 0:
			continue
		x, y = e[2] * 32, e[3] * 32
		d.rectangle((x + 2, y + 2, x + 29, y + 29), outline=colour[e[9]], width=3)
		off = seen.get((x, y), 0)
		seen[x, y] = off + 1
		d.rectangle((x + 2, y + 31 + off * 11, x + 6 + 6 * len(e[0]), y + 42 + off * 11), fill=(0, 0, 0))
		d.text((x + 4, y + 31 + off * 11), e[0], fill=colour[e[9]])
	img.save(out)


def matrix(npcs):
	lines = ['| | ' + ' | '.join(s.title() for s in ALLS) + ' |', '|---|---|---|---|---|']
	for t in ALLT:
		cells = []
		for s in ALLS:
			ids = [e[0] for e in npcs if present(e, t, s) and e[9] != 'fixed']
			cells.append(f'{len(ids)}: ' + ' '.join(ids) if ids else '0')
		lines.append(f'| {t.title()} | ' + ' | '.join(cells) + ' |')
	return '\n'.join(lines)


if __name__ == '__main__':
	here = 'docs/living_npcs'
	key('NewBarkTown', NEW_BARK, f'{here}/new_bark_key.png')
	key('Route29', ROUTE_29, f'{here}/route29_key.png')
	render('NewBarkTown', NEW_BARK, ALLS, 1, f'{here}/new_bark_schedule.png')
	render('Route29', ROUTE_29, (SU, WI), 1, f'{here}/route29_schedule.png')
	print('New Bark (after the starter; fixed objects left out)')
	print(matrix(NEW_BARK))
	print('\nRoute 29 (fixed objects left out: Andy, Tuscany, trees, Potion)')
	print(matrix(ROUTE_29))
