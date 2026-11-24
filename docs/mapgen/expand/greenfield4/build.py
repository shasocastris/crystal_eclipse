"""Route 34 North/South + Greenfield, iteration 3 (johto_modern). Route 34 links only Goldenrod, Ilex, Greenfield."""
import os, sys, random
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'azalea'))
import mgrid
from mgrid import emit, vanilla
CH = dict(mgrid.CH, P=0x07, **{'%': 0x35, '&': 0x36, ';': 0x59})
row = lambda s: [CH[c] for c in s]
part = lambda n: open(os.path.join(HERE, n)).read()
V = vanilla('Route34', 10)
DAYCARE = [r[5:10] for r in V[6:11]]
GATE = [r[6:8] for r in V[18:21]]


def paste(g, x, y, chunk):
    for j, r in enumerate(chunk):
        g[y + j][x:x + len(r)] = list(r)


def grid(rows, w):
    g = [row(s.replace('?', 'T')) for s in rows]
    assert all(len(r) == w for r in g), [(i, len(r)) for i, r in enumerate(g) if len(r) != w]
    return g


# ---- Route 34 North, 20x18: road jogs east at rows 5-6, Day Care on the east side
N = ['%&;,..,TTTTTTTTTTTTT', '%&;,..,TTTTTTTTTTTTT', '%&;,..,TTTTTTTTTTTTT', '%&;,..g,*,,TT,,*,,TT',
     '%&;"..,*,,,*,,,,*,,T', '%&;,.......,,,,*,,TT', '%&;,.......,,*,,,,TT', '%&;"",,,,..TTTTTTTTT',
     '%&;"",*,,..?????TTTT', '%&;,"",,,..?????TTTT', '%&;,""",,..?????TTTT', '%&;,,*,,,..?????TTTT',
     '%&;,,,,,,..?????,,TT', '%&;,,*,,,..,,,*,,,TT', '%&;TT,,,..,"""",,TTT', '%&;TTT,*,..""""",TTT',
     '%&;TTTT,,..,"",TTTTT', '%&;TTTTTT..TTTTTTTTT']
n = grid(N, 20)
for y in range(2):
    n[y] = V[y][:] + ([0x01] * 10 if y == 0 else [0x49] * 10)
for y in range(2, 5):
    n[y][:4] = V[y][:4]
paste(n, 11, 8, DAYCARE)
n[10][16] = 0x05
emit(os.path.join(HERE, 'route34n.amap'), n, 20, part('route34n_header.txt') + 'ref Route34\n', part('route34n_objs.txt'), ch=CH)

# ---- Route 34 South, 20x20: fork east at rows 8-9; Ilex gate right of centre; Surf beach SW
S = ['%&;TTTTTT..TTTTTTTTT', '%&;,,TTT,..,*,TTTTTT', '%&;,*,,,,..,,,,*TTTT', '%&;"",,*,..,"""",TTT',
     '%&;""",,,..,""""",TT', '%&;,,,g,..,,,,*,,TTT', '%&;,*,,,,..,,*,,,,TT', '%&;TT,*,,..,,,g*,,,T',
     '%&;TT,,,,' + '.' * 11, '%&;TT,,,,' + '.' * 11, '%&;TT,,*,..,,TTTTTTT', '%&;T,,"",..,,,*TTTTT',
     '%&;,,""",..T,,,,TTTT', '%&;,*,,,,....,,*,TTT', '%&;TT,,,TTT..,*,TTTT', '%&;TTT"",TT..,,,TTTT',
     '..o.TTTTTTT..TTTTTTT', '....oTTTTTT..TTTTTTT', 'TT...TTTTTT..TTTTTTT', 'TTTTTTTTTTT..TTTTTTT']
s = grid(S, 20)
paste(s, 11, 17, GATE)
emit(os.path.join(HERE, 'route34s.amap'), s, 20, part('route34s_header.txt') + 'ref Route34\n', part('route34s_objs.txt'), ch=CH)

# ---- Greenfield, 36x24: a grand avenue (col 17) climbs two terraces to the Hale mansion
W, H = 36, 24
g = [[CH[',']] * W for _ in range(H)]
for y in range(H):
    for x in range(W):
        if x in (0, W - 1) or y in (0, H - 1):
            g[y][x] = CH['T']
for y in (12, 13):
    for x in range(0, W - 1):
        g[y][x] = CH['.']
for y in (4, 8):                                     # ledge rows; gaps at the avenue and the side stairs
    for x in range(1, W - 1):
        g[y][x] = CH['.'] if x in (3, 17, 32) else CH['=']
for y in range(4, 17):
    g[y][17] = CH['.']                                # the avenue
for x in range(1, W - 1):
    g[16][x] = CH['.']                                # south lane
for y in (7, 11):
    for x in range(1, W - 1):
        if g[y][x] == CH[',']:
            g[y][x] = CH['.']                        # walks in front of the terrace doors
FENCE = lambda n: [0x48] + [0x49] * (n - 2) + [0x4a]
paste(g, 2, 17, [FENCE(5) + [CH['.']] + FENCE(5)])  # play park, gate at col 7
for y in range(18, 22):
    g[y][1] = g[y][13] = CH['T']
    for x in range(2, 13):
        g[y][x] = CH['.']
paste(g, 1, 22, [[CH['T']] * 13])
paste(g, 20, 18, [row('(^^^^^^)'), row('[~~~~~~]'), row('[~~~~~~]')])
H3 = lambda: [[0x18, 0x1f, 0x19], [0x10, 0x17, 0x11]]
for (x, y), b in [((13, 1), [[0x18] + [0x1f] * 7 + [0x19], [0x27] + [0x23] * 7 + [0x28],
                            [0x10, 0x0f, 0x0f, 0x0f, 0x17, 0x0f, 0x0f, 0x0f, 0x11]]),
                  ((2, 10), [[0x18, 0x1f, 0x19], [0x20, 0x24, 0x5f]]), ((6, 10), [[0x18, 0x1f, 0x19], [0x10, 0x17, 0x33]]),
                  ((10, 10), H3()), ((25, 10), H3()), ((29, 10), H3()), ((21, 5), H3()),
                  ((2, 14), H3()), ((26, 14), H3())]:
    paste(g, x, y, b)
for x, y in [(4, 1), (30, 1), (5, 5), (10, 5), (28, 5), (15, 19), (31, 19)]:
    g[y][x], g[y + 1][x] = 0x26, 0x2a
for x, y in [(20, 9), (14, 9)]:
    g[y][x] = CH['g']
rnd = random.Random(34)
for y in range(1, H - 1):
    for x in range(1, W - 1):
        if g[y][x] == CH[','] and rnd.random() < 0.22:
            g[y][x] = CH['*']
emit(os.path.join(HERE, 'greenfield.amap'), g, W, part('greenfield_header.txt') + 'ref GoldenrodCity\n',
     part('greenfield_objs.txt'), ch=CH)
