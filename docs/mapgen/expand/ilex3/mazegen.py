"""Room-and-wall forest mazes (Rock Tunnel style) on TILESET_FOREST.

A spec is a (2n+1)x(2n+1) char grid. Odd/odd cells are 3x3-block rooms, cells with one
odd index are 1-block walls between rooms, even/even cells are pillars. Map = 4n+1 blocks.
Rooms:  . floor   * flowers   ~ L water (auto-shored)   S shrine   H Route 34 gate   G Azalea gate
Walls:  # trees   . open   d 1-block gap   c Cut tree (N-S walls only)   = ledge, hop south
        l open water   w 1-block water gap   M Azalea gate mat (bottom row of the wall)
        h the Route 34 gate's doorstep (left block of the wall under it)
Border: # trees   e 1-block edge opening (connection)   W the whole room side is water
"""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'azalea'))
sys.path.insert(0, os.path.join(HERE, '..'))
from mgrid import emit
import amap

T, FL, FLOWER, WATER = 0x05, 0x01, 0x04, 0x02
SHORE = {(1, 1, 0): 0x07, (1, 0, 1): 0x0d, (1, 0, 0): 0x03, (1, 1, 1): 0x03,
         (0, 1, 0): 0x0a, (0, 0, 1): 0x0b}
KEY = {'T': 0x05, '.': 0x01, '*': 0x04, '~': 0x02, '^': 0x03, '(': 0x07, ')': 0x0d, '[': 0x0a, ']': 0x0b,
       'c': 0x0f, 'u': 0x09, 'n': 0x11, '<': 0x0c, '>': 0x0e, 's': 0x13, 'S': 0x20, '=': 0x1a, 'M': 0x06}
ISWATER = {0x02, 0x03, 0x07, 0x0d, 0x0a, 0x0b}


def load_spec(fn):
    return [l.rstrip('\n') for l in open(fn) if l.strip() and not l.startswith(';')]


def build(spec, seed=0):
    S = len(spec)
    assert all(len(r) == S for r in spec), [len(r) for r in spec]
    n = (S - 1) // 2
    N = 4 * n + 1
    rnd = random.Random(seed)
    g = [[T] * N for _ in range(N)]
    water = [[False] * N for _ in range(N)]
    pos = lambda i: 4 * (i // 2) + (1 if i % 2 else 0)        # spec index -> first block
    span = lambda i: 3 if i % 2 else 1

    def fill(x0, y0, w, h, b):
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                g[y][x] = b
                water[y][x] = b == WATER

    for i in range(S):
        for j in range(S):
            c = spec[i][j]
            x0, y0, w, h = pos(j), pos(i), span(j), span(i)
            border = i in (0, S - 1) or j in (0, S - 1)
            if i % 2 and j % 2:                              # room
                if c in '~L':
                    fill(x0, y0, 3, 3, WATER)
                elif c == '#':
                    pass
                else:
                    fill(x0, y0, 3, 3, FL)
                    if c == '*':
                        for _ in range(3):
                            g[y0 + rnd.randrange(3)][x0 + rnd.randrange(3)] = FLOWER
                    if c == 'S':
                        g[y0][x0 + 1] = 0x20
            elif i % 2 == 0 and j % 2 == 0:                  # pillar
                if border:
                    continue
                around = {spec[i-1][j], spec[i+1][j], spec[i][j-1], spec[i][j+1]}
                if around <= {'l'}:
                    fill(x0, y0, 1, 1, WATER)
                elif around <= {'.'}:
                    fill(x0, y0, 1, 1, FL)
            else:                                            # wall segment
                horiz = i % 2 == 0                           # between rooms stacked vertically
                mid = (x0 + 1, y0) if horiz else (x0, y0 + 1)
                if c == '.':
                    fill(x0, y0, w, h, FL)
                elif c == 'l':
                    fill(x0, y0, w, h, WATER)
                elif c in 'de':
                    fill(*mid, 1, 1, FL)
                elif c == 'w':
                    fill(*mid, 1, 1, WATER)
                elif c == 'W':
                    fill(x0, y0, w, h, WATER)
                elif c == 'c':
                    assert horiz, 'Cut trees only block N-S travel'
                    g[mid[1]][mid[0]] = 0x0f
                elif c == '=':
                    assert horiz
                    g[mid[1]][mid[0]] = 0x1a
                elif c == 'M':
                    g[y0 + 2][x0] = 0x06
                elif c == 'h':
                    g[y0][x0] = FL
    # shores
    for y in range(N):
        for x in range(N):
            if water[y][x]:
                wt = lambda xx, yy: not (0 <= xx < N and 0 <= yy < N) or water[yy][xx]
                k = (int(not wt(x, y - 1) and y > 0), int(not wt(x - 1, y) and x > 0), int(not wt(x + 1, y) and x < N - 1))
                g[y][x] = SHORE.get(k, WATER)
    # gate buildings
    for i in range(S):
        for j in range(S):
            if i % 2 and j % 2 and spec[i][j] in 'HG':
                x0, y0 = pos(j), pos(i)
                bottom = [0x24, 0x26, 0x27] if spec[i][j] == 'H' else [0x25, 0x26, 0x27]
                for k, r in enumerate(([0x1d, 0x1e, 0x1f], [0x21, 0x22, 0x23], bottom)):
                    g[y0 + k][x0:x0 + 3] = r
    return g


def regions(g, starts, cut):
    W, H = len(g[0]), len(g)
    cg = amap.cells(W, H, bytes(b for r in g for b in r), amap.load_coll('forest'))
    rs = [amap.reach(cg, s, cut=cut) for s in starts]
    return {(x, y): tuple(any((2*x+dx, 2*y+dy) in r for dx in (0, 1) for dy in (0, 1)) for r in rs)
            for y in range(H) for x in range(W)}


def fringe(g, starts, keep, seed, p):
    """Small-tree edges on floor next to big trees; keep each only if no block changes side."""
    rnd = random.Random(seed)
    W, H = len(g[0]), len(g)
    at = lambda x, y: g[y][x] if 0 <= y < H and 0 <= x < W else T
    base = (regions(g, starts, False), regions(g, starts, True))
    for y in range(H):
        for x in range(W):
            if (x, y) in keep or at(x, y) != FL or rnd.random() > p:
                continue
            up, dn, lf, rt = at(x, y-1) == T, at(x, y+1) == T, at(x-1, y) == T, at(x+1, y) == T
            opts = [b for b, ok in ((0x09, up and not dn), (0x11, dn and not up),
                                    (0x0c, lf and not rt), (0x0e, rt and not lf)) if ok]
            if not opts:
                continue
            g[y][x] = rnd.choice(opts)
            now = (regions(g, starts, False), regions(g, starts, True))
            if any(now[m][k] != base[m][k] for m in (0, 1) for k in base[m] if k != (x, y)):
                g[y][x] = FL


def bump(g, starts, keep, seed, q):
    """Fill room floor with big trees where that leaves every block reached as before."""
    rnd = random.Random(seed * 7 + 1)
    W, H = len(g[0]), len(g)
    base = (regions(g, starts, False), regions(g, starts, True))
    cells = [(x, y) for y in range(1, H - 1) for x in range(1, W - 1) if x % 4 and y % 4]
    rnd.shuffle(cells)
    near = {(x + dx, y + dy) for x, y in keep for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
    for x, y in cells:
        if (x, y) in near or g[y][x] not in (FL, FLOWER) or rnd.random() > q:
            continue
        old, g[y][x] = g[y][x], T
        now = (regions(g, starts, False), regions(g, starts, True))
        if any(now[m][k] != base[m][k] for m in (0, 1) for k in base[m] if k != (x, y)):
            g[y][x] = old
        else:
            base = now


def objs_keep(fn):
    keep = set()
    for line in open(fn):
        w = line.split()
        if len(w) >= 4 and w[0] in ('obj', 'exit'):
            keep.add((int(w[2]) // 2, int(w[3]) // 2))
    return keep


def region_map(g, starts):
    r0, r1 = regions(g, starts, False), regions(g, starts, True)
    out = []
    for y in range(len(g)):
        s = ''
        for x in range(len(g[0])):
            a, b = r0[x, y], r1[x, y]
            s += (''.join('ABCDEFG'[i] for i, v in enumerate(a) if v)[:1] if any(a) else
                  ''.join('abcdefg'[i] for i, v in enumerate(b) if v)[:1] if any(b) else '.')
        out.append(f'{y:2} {s}')
    return '\n'.join(out)


def make(name, starts, seed, p=0.5, q=0.0, show=False, here=HERE):
    g = build(load_spec(os.path.join(here, name + '.spec')), seed)
    if show:
        print(region_map(g, starts))
        return g
    for line in open(os.path.join(here, name + '_objs.txt')):
        w = line.split()
        if len(w) >= 5 and w[:2] == ['obj', 'sign'] and w[4] != 'Shrine':
            g[int(w[3]) // 2][int(w[2]) // 2] = 0x13       # sign block; the event is its BR step
    keep = objs_keep(os.path.join(here, name + '_objs.txt'))
    bump(g, starts, keep, seed, q)
    fringe(g, starts, keep, seed, p)
    emit(os.path.join(here, name + '.amap'), g, len(g[0]),
         open(os.path.join(here, name + '_header.txt')).read() + 'ref IlexForest\n',
         open(os.path.join(here, name + '_objs.txt')).read(), tileset='forest', ch=KEY)
    return g
