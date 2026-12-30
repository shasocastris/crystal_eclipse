import sys, glob, os, json, collections
from PIL import Image

def rgb555(c):
    return (c[0] >> 3, c[1] >> 3, c[2] >> 3)

def tiles(im, ox=0, oy=0, conv=True):
    px = im.load(); w, h = im.size
    out = []
    for ty in range(oy, h - 7, 8):
        for tx in range(ox, w - 7, 8):
            t = tuple(rgb555(px[tx + x, ty + y]) if conv else px[tx + x, ty + y]
                      for y in range(8) for x in range(8))
            out.append(((tx, ty), t))
    return out

def flips(t):
    rows = [t[i*8:(i+1)*8] for i in range(8)]
    h = tuple(p for r in rows for p in r[::-1])
    v = tuple(p for r in rows[::-1] for p in r)
    hv = tuple(p for r in rows[::-1] for p in r[::-1])
    return min(t, h, v, hv)

def shape(t):
    # colour-agnostic index pattern: same shape, different palette = shareable tile
    m = {}; return tuple(m.setdefault(p, len(m)) for p in t)

def pal_estimate(sets):
    # greedy: merge colour sets into 4-colour palettes
    sets = sorted({frozenset(s) for s in sets if len(s) <= 4}, key=len, reverse=True)
    pals = []
    for s in sets:
        if any(s <= p for p in pals): continue
        best = None
        for i, p in enumerate(pals):
            u = p | s
            if len(u) <= 4 and (best is None or len(u) < len(pals[best] | s)):
                best = i
        if best is None: pals.append(set(s))
        else: pals[best] |= s
    return len(pals)

def analyze(path, find_offset=False):
    im = Image.open(path).convert('RGB')
    w, h = im.size
    off = (0, 0)
    if find_offset:
        best = None
        for oy in range(0, 8, 1):
            for ox in range(0, 8, 1):
                n = len({t for _, t in tiles(im, ox, oy)})
                if best is None or n < best[0]: best = (n, (ox, oy))
        off = best[1]
    ts = tiles(im, *off)
    allc = {rgb555(c) for _, c in im.getcolors(1 << 24)}
    exact = {t for _, t in ts}
    flip = {flips(t) for t in exact}
    shp = {flips(shape(t)) for t in exact}
    ncol = [len(set(t)) for t in exact]
    over4 = sum(1 for _, t in ts if len(set(t)) > 4)
    blocks = set()
    px = None
    for by in range(off[1], h - 31, 32):
        for bx in range(off[0], w - 31, 32):
            blocks.add(tuple(t for (x, y), t in ts if bx <= x < bx + 32 and by <= y < by + 32))
    return dict(file=os.path.relpath(path, sys.argv[1]), size=f'{w}x{h}', colors555=len(allc),
                offset=off, tiles=len(ts), unique=len(exact), unique_flip=len(flip),
                unique_shape=len(shp), over4_pct=round(100 * over4 / len(ts), 1),
                max_tile_colors=max(ncol), blocks=len(blocks),
                pal4_est=pal_estimate(set(t) for t in exact))

if __name__ == '__main__':
    root = sys.argv[1]
    pats = sys.argv[2:]
    res = []
    for p in pats:
        for f in sorted(glob.glob(os.path.join(root, p))):
            r = analyze(f); res.append(r)
            print(json.dumps(r), flush=True)
