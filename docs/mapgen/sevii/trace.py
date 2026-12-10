#!/usr/bin/env python3
"""Trace Retro Redrawn's Gen 2-style Sevii map into Johto blocks.

  python3 trace.py [AREA_IDENT ...] [--tileset-ref CianwoodCity]

The "old" Sevii sheet is drawn with Gen 2 tiles at 1x, so each 32x32 cell is
matched against every rendered Johto block, scored per 16px quadrant on pixel
mismatch (colours snapped to 5 bits, black ignored) plus a penalty when the
quadrant's collision class differs from the source's. Each area tries 4 grid
offsets (16px steps) and keeps the best. Writes traced/NAME.ablk, NAME.txt
(width, origin, per-cell block:error), NAME.cls and NAME_cmp.png.
Run with the repo venv (numpy).
"""
import os as _os
_REPO_ROOT = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '../../..'))
_ROMHACKS = _os.path.dirname(_REPO_ROOT)
import argparse, json, os, re, sys
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(_ROMHACKS, 'retro_redrawn_kanto')
sys.path.insert(0, os.path.dirname(HERE))
_cwd = os.getcwd()
import render_ablk as ra  # chdirs to the repo



def areas():
	s = open(os.path.join(SRC, 'areas_sevii.js')).read()
	out = []
	for m in re.finditer(r'title: "([^"]+)",\s*ident: "([^"]+)".*?point: \{\s*x: (\d+),\s*y: (\d+),\s*width: (\d+),\s*height: (\d+)', s, re.S):
		t, ident, x, y, w, h = m.groups()
		out.append(dict(title=t, ident=ident, x=int(x), y=int(y), w=int(w), h=int(h)))
	return out


def snap(a):
	a = a.astype(np.int32) >> 3
	return (a[..., 0] << 10) | (a[..., 1] << 5) | a[..., 2]


COLL_CLASS = {'WATER': 'W', 'BUOY': 'W', 'DOWN_BUOY': 'W', 'WHIRLPOOL': 'W', 'WATERFALL': 'W',
	'TALL_GRASS': 'G', 'LONG_GRASS': 'G', 'FLOOR': 'L', '01': 'L', 'LADDER': 'L', 'CHERRY_LEAVES': 'L'}
CLASS_PENALTY = 300
# Blocks a traced cell may use only when the source cell shows a roof.
BUILDING = set(range(0x08, 0x30)) | {0x06, 0x37, 0x3b, 0x7e, 0x7f, 0x82, 0x96, 0x97, 0x9a, 0x9b, 0xac} \
	| set(range(0x40, 0x47)) | {0x48, 0x49, 0x4a} | set(range(0xb0, 0xbe))
NEVER = {0x07, 0x83}  # whirlpool, rough sea: placed by hand
ROOF = None  # filled in main(): snapped colours of the sheet's purple roofs


def coll_class(name):
	if name in COLL_CLASS: return COLL_CLASS[name]
	if name.startswith('HOP'): return 'H'
	if name.startswith('WARP') or name in ('DOOR', 'CAVE'): return 'D'
	return 'X'


def quads(a, n):
	"""(n, 32, 32) -> (n, 4, 256): tl, tr, bl, br."""
	a = a.reshape(n, 2, 16, 2, 16).transpose(0, 1, 3, 2, 4)
	return a.reshape(n, 4, 256)


def block_library(ref):
	eng, r = ra.engine_and_ref(ref, 'summer', 'day')
	meta, attr, vram, pals = eng.render_inputs(r)
	n = len(meta) // 16
	imgs = [ra.ro.render_block(b, meta, attr, vram, pals).convert('RGB') for b in range(n)]
	arr = np.stack([snap(np.asarray(i)) for i in imgs])
	coll = {}
	for line in open(os.path.join(_REPO_ROOT, 'data/tilesets/johto_collision.asm')):
		m = re.match(r'\s*tilecoll\s+(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\s*;\s*([0-9a-f]+)', line)
		if m: coll[int(m.group(5), 16)] = [coll_class(m.group(i)) for i in range(1, 5)]
	cls = np.array([[ord(c) for c in coll.get(b, 'XXXX')] for b in range(n)])
	return imgs, quads(arr, n), cls


def classify(sq, lib):
	"""Class of each source quad: the collision class most common among the
	library quads that match it best. Blank (black) quads are sea."""
	_, lq, lc = lib
	flat, fc = lq.reshape(-1, 256), lc.reshape(-1)
	out = np.empty(len(sq), np.int64)
	for i, q in enumerate(sq):
		m = q != 0
		if not m.any():
			out[i] = ord('W'); continue
		e = ((flat != q) & m).sum(1)
		near = fc[e <= e.min() + 8]
		vals, cnt = np.unique(near, return_counts=True)
		out[i] = vals[cnt.argmax()]
	return out


def trace(sheet, area, lib, skip=()):
	imgs, lq, lc = lib
	n = len(lq)
	ok = np.array([b not in skip for b in range(n)])
	best = None
	for oy in range(0, 32, 16):
		for ox in range(0, 32, 16):
			x0, y0 = area['x'] - ox, area['y'] - oy
			W = (area['w'] + ox + 31) // 32
			H = (area['h'] + oy + 31) // 32
			crop = np.zeros((H * 32, W * 32), np.int32)
			sx0, sy0 = max(x0, 0), max(y0, 0)
			sx1 = min(x0 + W * 32, sheet.shape[1], area['x'] + area['w'])
			sy1 = min(y0 + H * 32, sheet.shape[0], area['y'] + area['h'])
			crop[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0] = sheet[sy0:sy1, sx0:sx1]
			cells = crop.reshape(H, 32, W, 32).transpose(0, 2, 1, 3).reshape(H * W, 32, 32)
			sq = quads(cells, H * W)
			scls = classify(sq.reshape(-1, 256), lib).reshape(H * W, 4)
			blocks, errs, cl = [], [], []
			for c, k in zip(sq, scls):
				m = c != 0
				if not m.any():
					blocks.append(0x35); errs.append(0); cl.append('WWWW'); continue
				roof = np.isin(c, ROOF).sum() >= 24
				e = ((lq != c[None]) & m[None]).sum((1, 2))
				e = e + CLASS_PENALTY * (lc != k[None]).sum(1)
				e[~ok] = 10 ** 6
				if not roof: e[list(BUILDING)] += 10 ** 5
				e[list(NEVER)] += 10 ** 5
				b = int(e.argmin()); blocks.append(b); errs.append(int(e[b]))
				cl.append(''.join(map(chr, k)))
			tot = sum(errs)
			if best is None or tot < best[0]:
				best = (tot, ox, oy, W, H, blocks, errs, x0, y0, cl)
	return best


def main():
	ap = argparse.ArgumentParser()
	ap.add_argument('idents', nargs='*')
	ap.add_argument('--ref', default='CianwoodCity')
	ap.add_argument('--out', default=os.path.join(HERE, 'traced'))  # absolute: render_ablk chdirs to the repo
	a = ap.parse_args()
	os.makedirs(a.out, exist_ok=True)
	sheet = snap(np.asarray(Image.open(os.path.join(SRC, 'sevii_full_old.png')).convert('RGB')))
	lib = block_library(a.ref)
	global ROOF
	ROOF = snap(np.array([[(184, 120, 248), (128, 40, 248), (192, 112, 248), (104, 56, 168)]]))[0]
	summary = []
	for ar in areas():
		if a.idents and ar['ident'] not in a.idents:
			continue
		tot, ox, oy, W, H, blocks, errs, x0, y0, cl = trace(sheet, ar, lib)
		name = ar['ident']
		fill = blocks
		open(os.path.join(a.out, name + '.ablk'), 'wb').write(bytes(fill))
		with open(os.path.join(a.out, name + '.txt'), 'w') as f:
			f.write(f'{ar["title"]}\nwidth {W} height {H} origin_px {x0} {y0}\n')
			for j in range(H):
				f.write(' '.join(f'{fill[j*W+i]:02x}:{min(errs[j*W+i],999):3d}' for i in range(W)) + '\n')
		src = Image.open(os.path.join(SRC, 'sevii_full_old.png')).convert('RGB').crop((x0, y0, x0 + W * 32, y0 + H * 32))
		out = Image.new('RGB', (W * 32 * 2 + 8, H * 32), (255, 0, 255))
		out.paste(src, (0, 0))
		for i, b in enumerate(fill):
			out.paste(lib[0][b], (W * 32 + 8 + (i % W) * 32, (i // W) * 32))
		out.save(os.path.join(a.out, name + '_cmp.png'))
		bad = sum(1 for e in errs if e >= CLASS_PENALTY)
		summary.append(dict(ident=name, title=ar['title'], W=W, H=H, x0=x0, y0=y0, err=tot, bad=bad, cells=W * H))
		open(os.path.join(a.out, name + '.cls'), 'w').write('\n'.join(''.join(cl[j*W+i][q] for i in range(W) for q in (0, 1)) + '\n' + ''.join(cl[j*W+i][q] for i in range(W) for q in (2, 3)) for j in range(H)) + '\n')
		print(f'{name:40s} {W:3d}x{H:<3d} off {ox:2d},{oy:2d} err/cell {tot/(W*H):6.1f} bad {bad}')
	json.dump(summary, open(os.path.join(a.out, 'summary.json'), 'w'), indent=1)


if __name__ == '__main__':
	main()
