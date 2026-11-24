import os
from mgrid import emit, vanilla, HERE
F = {'T': 0x05, '.': 0x01, '*': 0x04, '~': 0x02, '^': 0x03, '(': 0x07, ')': 0x0d, '[': 0x0a, ']': 0x0b,
     'c': 0x0f, 'u': 0x09, 'n': 0x11, '<': 0x0c, '>': 0x0e, 'a': 0x14, 'b': 0x15, 'd': 0x16, 'e': 0x17,
     '8': 0x08, '0': 0x10, '2': 0x12, 's': 0x13}
row = lambda s: [F[c] for c in s]


def regions(rows):
    import sys, random
    sys.path.insert(0, os.path.join(HERE, '..'))
    import amap
    g = amap.cells(len(rows[0]), len(rows), bytes(b for r in rows for b in r), amap.load_coll('forest'))
    n, s = amap.reach(g, (1, 5)), amap.reach(g, GATE_S)
    out = {}
    for y in range(len(rows)):
        for x in range(len(rows[0])):
            q = [(2*x+dx, 2*y+dy) for dx in (0, 1) for dy in (0, 1)]
            out[x, y] = (any(p in n for p in q), any(p in s for p in q))
    return out


def fringe(rows, cells, seed, p):
    """Small-tree edges on new floor next to big trees; keep each only if no block changes side."""
    import random
    rnd = random.Random(seed)
    T, FL = 0x05, 0x01
    at = lambda x, y: rows[y][x] if 0 <= y < len(rows) and 0 <= x < len(rows[0]) else T
    base = regions(rows)
    for x, y in sorted(cells):
        if at(x, y) != FL or rnd.random() > p:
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
V = vanilla('IlexForest', 15)
W = 22
GATE_S = (37, 56)                  # warp step of the moved Azalea gate mat
for y in range(18, 22):
    V[y][5] = 0x01                 # open a path south from the clearing at row 17
# the Azalea gate leaves the SW corner; its spot becomes a clearing
for y, s in zip((19, 20, 21), ('..T.*', '.*...', '.....')):
    V[y][:5] = row(s)
EAST = ['TTTTTTT', 'TTTTTTT', '...uuTT', '.<..*TT', '..(^^)T', '..[~~]T', 'T>[~~]T',
        'TT..*.T', 'TTT..TT', 'TTTT.TT', 'TTTT.TT', 'TTTT.TT', 'TT...TT', 'TT.T.TT',
        '...T..T', '.TTT*.T', '.....TT', 'TTTT.TT', 'TTTT.TT', 'TTTT.TT', 'TTTT.TT', 'TTTT.TT']
rows = [V[y] + row(EAST[y]) for y in range(22)]
S = ['T..TT.TTTTTTTTTTTTT.TT',
     'TT.....**...TTTTTT..TT',
     'TT.(^^)..T....c....TTT',
     'TT*[~~].TTT.T.c.TT..TT',
     'TTT..*....T.....*..TTT',
     'TTTTT...TTTT.....T.TTT',
     'TTTTTTTTTTTT.......TTT',
     'T' * 22]
rows += [row(s) for s in S]
GATE = [[0x1d, 0x1e, 0x1f], [0x21, 0x22, 0x23], [0x25, 0x26, 0x27]]   # Azalea gate, now SE
for i in range(3):
    rows[26 + i][19:22] = GATE[i]
rows[28][18] = 0x06                # its mat, entered walking east
NEW = {(x, y) for y in range(30) for x in range(W) if (x >= 15 or y >= 22 or (x <= 5 and 18 <= y <= 21)) and rows[y][x] == 0x01}
fringe(rows, NEW, seed=4, p=0.6)
emit('ilex.amap', rows, W, open(os.path.join(HERE, 'ilex_header.txt')).read() + 'ref IlexForest\n',
     open(os.path.join(HERE, 'ilex_objs.txt')).read(), tileset='forest', ch=F)
