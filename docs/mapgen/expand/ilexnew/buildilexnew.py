"""A new Ilex Forest drawn from scratch (not an expansion of vanilla). Tileset forest."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'azalea'))
sys.path.insert(0, os.path.join(HERE, '..'))
from mgrid import emit
import amap
F = {'T': 0x05, '.': 0x01, '*': 0x04, '~': 0x02, '^': 0x03, '(': 0x07, ')': 0x0d, '[': 0x0a, ']': 0x0b,
     'c': 0x0f, 'u': 0x09, 'n': 0x11, '<': 0x0c, '>': 0x0e, 's': 0x13, 'S': 0x20, '=': 0x1a, 'M': 0x06}
GATE_N, GATE_S = (1, 5), (37, 56)
GRID = open(os.path.join(HERE, 'ilexnew_grid.txt')).read().split('\n')
GRID = [r for r in GRID if r and not r.startswith('#')]
W, H = len(GRID[0]), len(GRID)
rows = [[F.get(c, 0x05) for c in r] for r in GRID]
for i, b in enumerate(([0x1d, 0x1e, 0x1f], [0x21, 0x22, 0x23], [0x24, 0x26, 0x27])):
    rows[i][0:3] = b                       # Route 34 gate, door at its SW
for i, b in enumerate(([0x1d, 0x1e, 0x1f], [0x21, 0x22, 0x23], [0x25, 0x26, 0x27])):
    rows[H - 4 + i][W - 3:W] = b           # Azalea gate, mat on its W side


def regions(rows):
    g = amap.cells(W, H, bytes(b for r in rows for b in r), amap.load_coll('forest'))
    n, s = amap.reach(g, GATE_N), amap.reach(g, GATE_S)
    nc, sc = amap.reach(g, GATE_N, cut=True), amap.reach(g, GATE_S, cut=True)
    out = {}
    for y in range(H):
        for x in range(W):
            q = [(2*x+dx, 2*y+dy) for dx in (0, 1) for dy in (0, 1)]
            out[x, y] = tuple(any(p in r for p in q) for r in (n, s, nc, sc))
    return out


def fringe(rows, seed, p):
    """Small-tree edges on floor next to big trees; keep each only if no block changes side."""
    import random
    rnd = random.Random(seed)
    T, FL = 0x05, 0x01
    at = lambda x, y: rows[y][x] if 0 <= y < H and 0 <= x < W else T
    base = regions(rows)
    keep = set()
    for line in open(os.path.join(HERE, 'ilexnew_objs.txt')):
        w = line.split()
        if len(w) >= 4 and w[0] in ('obj', 'exit'):
            keep.add((int(w[2]) // 2, int(w[3]) // 2))
    for y in range(H):
        for x in range(W):
            if (x, y) in keep or at(x, y) != FL or rnd.random() > p:
                continue
            up, dn, lf, rt = at(x, y-1) == T, at(x, y+1) == T, at(x-1, y) == T, at(x+1, y) == T
            opts = [b for b, ok in ((0x09, up and not dn), (0x11, dn and not up),
                                    (0x0c, lf and not rt), (0x0e, rt and not lf)) if ok]
            if not opts:
                continue
            rows[y][x] = rnd.choice(opts)
            now = regions(rows)
            if any(now[k] != base[k] for k in base if k != (x, y)):
                rows[y][x] = FL


if __name__ == '__main__':
    if '--map' in sys.argv:
        r = regions(rows)
        for y in range(H):
            print(f'{y:2} ' + ''.join('B' if v[0] and v[1] else 'N' if v[0] else 'S' if v[1] else
                                      'n' if v[2] else 's' if v[3] else '.' for v in (r[x, y] for x in range(W))))
        sys.exit()
    fringe(rows, seed=7, p=0.55)
    emit(os.path.join(HERE, 'ilexnew.amap'), rows, W,
         open(os.path.join(HERE, 'ilexnew_header.txt')).read() + 'ref IlexForest\n',
         open(os.path.join(HERE, 'ilexnew_objs.txt')).read(), tileset='forest', ch=F)
