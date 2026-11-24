"""Route 34 North/South + Greenfield, iteration 2: Route 34 links only Goldenrod (N), Ilex (S gate), Greenfield (E)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'azalea'))
import mgrid
from mgrid import emit, vanilla
CH = dict(mgrid.CH, P=0x07, **{'%': 0x35, '&': 0x36, ';': 0x59})
row = lambda s: [CH[c] for c in s]
part = lambda n: open(os.path.join(HERE, n)).read()
V = vanilla('Route34', 10)
DAYCARE = [r[5:10] for r in V[6:11]]               # building, side door, yard, pond fence
GATE = [r[6:8] for r in V[18:21]]                  # Ilex gate: mat row, then the building


def paste(g, x, y, chunk):
    for j, r in enumerate(chunk):
        g[y + j][x:x + len(r)] = list(r)


def check(g, w):
    assert all(len(r) == w for r in g), [(i, len(r)) for i, r in enumerate(g) if len(r) != w]


# ---- Route 34 North, 20x18
N = ['%&;,..,TTTTTTTTTTTTT', '%&;,..,TTTTTTTTTTTTT', '%&;,..,TTTTTTTTTTTTT', '%&;,..g,*,,TTT,,,,TT',
     '%&;"..,*,,*,,,,*,,,T', '%&;"..,,,*,,T,,,*,TT', '%&;,..TTTTTTTTT,,,TT',
     '%&;,..?????T,(^^),,T', '%&;,..?????T,[~~],*T', '%&;,..?????T,,*,,,,T', '%&;,..?????T*,,,*,,T',
     '%&;,..?????,,,,*,,,T', '%&;,......,,*,,*,,TT', '%&;"..TTT,,,*,,,,,TT', '%&;"..T"""",,,,*,,TT',
     '%&;,..T"""",*,,,,TTT', '%&;,..,,"",,,TTTTTTT', '%&;,..TTTTTTTTTTTTTT']
n = [row(s.replace('?', 'T')) for s in N]
check(n, 20)
for y in range(2):
    n[y] = V[y][:] + ([0x01] * 10 if y == 0 else [0x49] * 10)
for y in range(2, 5):
    n[y][:4] = V[y][:4]
paste(n, 6, 7, DAYCARE)
n[9][11] = 0x05                                     # close the yard's east side
emit(os.path.join(HERE, 'route34n.amap'), n, 20, part('route34n_header.txt') + 'ref Route34\n', part('route34n_objs.txt'), ch=CH)

# ---- Route 34 South, 20x20
S = ['%&;,..TTTTTTTTTTTTTT', '%&;,..,*,,TTTTTTTTTT', '%&;"..,,*,g,*,,TTTTT', '%&;"..,*,,,,,*,,*,TT',
     '%&;,' + '.' * 16, '%&;,' + '.' * 16, '%&;,..,,""",,,*,,,TT', '%&;"..,""""",,,,,TTT',
     '%&;"..,,""",TT,,*,TT', '%&;,..,,,,,TT,,,,,TT', '%&;,.......,,,*,,,TT', '%&;,TT,,*..,,,*,,,TT',
     '%&;TT""",..",,,,,,TT', '%&;TT,"",..,*,,,,TTT', '%&;TTT,,,..,g*,,TTTT', '....TTT,*,..,,,TTTTT',
     '.o..TTTT,..TTTTTTTTT', '..o.TTTTT..TTTTTTTTT', 'TTTTTTTTT..TTTTTTTTT', 'T' * 20]
s = [row(x) for x in S]
check(s, 20)
paste(s, 9, 16, GATE)
emit(os.path.join(HERE, 'route34s.amap'), s, 20, part('route34s_header.txt') + 'ref Route34\n', part('route34s_objs.txt'), ch=CH)

# ---- Greenfield, 34x24: an east-west valley; the road enters at rows 10-11
NS = ['*,**,,,*,,**,,*,,**,*', ',**,,*,**,,,*,**,,*,,', '*,,**,,,*,**,,,*,,**,',
      ',*,,,**,,*,,,*,**,,*,', '**,*,,,,*,**,,,,*,,**', ',*,,**,*,,,*,,*,*,,*,']
MG = [',,,,,,,,,,', ',,,,,,,,,,', ',,,,,,,,,,', ',,,,,,,,,,', ',(^),.(^),', ',[~],.[~],']
G = ['T' * 34] + ['T' + NS[i] + 'T' + MG[i] + 'T' for i in range(6)]
G += ['T' + '=' * 6 + '.' + '=' * 6 + '.' + '=' * 7 + 'T' + ',,,,,.,,,,' + 'T',
      'T' + ',' * 21 + 'T' + ',*,,g.,,*,' + 'T',
      'T' + ',' * 21 + 'T' + 'qwwwp.qwwp' + 'T',
      '.' * 33 + 'T', '.' * 33 + 'T',
      'T,,g,,,,,,,,,,,,,.,,,,*,,,,,*,,,,T',
      'T,,qwwwp...qwwwp,.,,*,,,,,,*,,,,,T']
EAST = [',*,,(^^^^),*,,,', ',,,,[~~~~],,*,,', '*,,,,,,,,,,,,*,', ',,*,,,,*,,,,,,,', ',,,,,*,,,,*,,,,']
G += ['T,T' + '.' * 13 + 'T.' + e + 'T' for e in EAST]
G += ['T,Tq' + 'w' * 11 + 'pT.' + ',' * 15 + 'T',
      'T,*,,*,,,*,,*,,*,,,,*,,,,*,,,,*,T',
      'T*,,,*,,*,,,,*,,,*,,,*,,,,,*,,,T',
      'T,,*,,,,,*,,*,,,,,,*,,,,,,*,,,,T',
      'T' * 34]
G = [r if len(r) == 34 else r[:-1] + ',' * (34 - len(r)) + 'T' for r in G]
g = [row(x) for x in G]
check(g, 34)
H = lambda: [[0x18, 0x1f, 0x19], [0x10, 0x17, 0x11]]
BUILD = [((24, 2), [[0x18] + [0x1f] * 7 + [0x19], [0x27] + [0x23] * 7 + [0x28],
                    [0x10, 0x0f, 0x0f, 0x0f, 0x17, 0x0f, 0x0f, 0x0f, 0x11]]),      # Hale mansion
         ((2, 8), [[0x18, 0x1f, 0x19], [0x20, 0x24, 0x5f]]),                     # Pokemon Center
         ((9, 8), [[0x18, 0x1f, 0x19], [0x10, 0x17, 0x33]]),                     # Mart
         ((16, 8), H()), ((19, 8), H()), ((27, 20), H())]
for (x, y), b in BUILD:
    paste(g, x, y, b)
for x, y in [(4, 2), (11, 1), (18, 3), (30, 16), (21, 19)]:           # windmill placeholders
    g[y][x], g[y + 1][x] = 0x26, 0x2a
emit(os.path.join(HERE, 'greenfield.amap'), g, 34, part('greenfield_header.txt') + 'ref GoldenrodCity\n',
     part('greenfield_objs.txt'), ch=CH)
