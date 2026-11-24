"""Route 34 North/South + Greenfield on TILESET_KANTO (iteration 2's plan, Kanto blocks)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'azalea'))
from mgrid import emit
K = {'T': 0x0f, '.': 0x01, ',': 0x0a, '"': 0x0b, '*': 0x74, '=': 0x07, '~': 0x43, ']': 0x64, '[': 0x65,
     '(': 0x1d, ')': 0x1e, '_': 0x1f, 'f': 0x77, 'F': 0x5f, 'g': 0x56, '-': 0x00}
row = lambda s: [K[c] for c in s]
part = lambda n: open(os.path.join(HERE, n)).read()
GOLDENROD_GATE = [[0x20, 0x54, 0x21], [0x7c, 0x7d, 0x7e]]               # door faces S; warps to Goldenrod
ILEX_GATE = [[0x4f, 0x04, 0x50], [0x20, 0x54, 0x21], [0x7c, 0x7d, 0x7e]]  # Route 2 style: mat on top
DAYCARE = [[0x20, 0x54, 0x54, 0x21], [0x7c, 0x7f, 0x7f, 0x7c]]           # left door: road; right: yard
PC, MART = [[0x20, 0x21], [0x7c, 0x72]], [[0x20, 0x21], [0x7c, 0x81]]
COTTAGE = [[0x38, 0x39], [0x3c, 0x3d]]
MANSION = [[0x20] + [0x54] * 7 + [0x21], [0x37] + [0x7d] * 7 + [0x7e], [0x37, 0x7f, 0x7f, 0x7f, 0x3a, 0x7f, 0x7f, 0x7f, 0x7e]]
MILL = [[0x75], [0x09]]                                                   # placeholder windmill


def paste(g, x, y, chunk):
    for j, r in enumerate(chunk):
        g[y + j][x:x + len(r)] = list(r)


def grid(rows, w):
    g = [row(s) for s in rows]
    assert all(len(r) == w for r in g), [(i, len(r)) for i, r in enumerate(g) if len(r) != w]
    return g


# ---- Route 34 North, 20x18: gatehouse to Goldenrod at the top, no north connection
N = ['~~]T' + 'TTT' + 'T' * 13, '~~]T' + 'TTT' + 'T' * 13, '~~],..,' + 'T' * 13,
     '~~],..g,*,,TTT,,,,TT', '~~]"..,*,,*,,,,*,,,T', '~~]"..,,,*,,T,,,*,TT', '~~],..TTTTTTTTT,,,TT',
     '~~],..TTTTTT,(__),,T', '~~],..TTTTTT,[~~],*T', '~~],...F,,,T,,*,,,,T', '~~],...F,*,T*,,,*,,T',
     '~~],...TTTT,,,,*,,,T', '~~],......,,*,,*,,TT', '~~]"..TTT,,,*,,,,,TT', '~~]"..T"""",,,,*,,TT',
     '~~],..T"""",*,,,,TTT', '~~],..,,"",,,TTTTTTT', '~~],..TTTTTTTTTTTTTT']
n = grid(N, 20)
paste(n, 4, 0, GOLDENROD_GATE)
paste(n, 6, 7, DAYCARE)
emit(os.path.join(HERE, 'route34n.amap'), n, 20, part('route34n_header.txt') + 'ref Route1\n',
     part('route34n_objs.txt'), tileset='kanto', ch=K)

# ---- Route 34 South, 20x20: Ilex gate on the S edge, road E to Greenfield
S = ['~~],..TTTTTTTTTTTTTT', '~~],..,*,,TTTTTTTTTT', '~~]"..,,*,g,*,,TTTTT', '~~]"..,*,,,,,*,,*,TT',
     '~~],' + '.' * 16, '~~],' + '.' * 16, '~~],..,,""",,,*,,,TT', '~~]"..,""""",,,,,TTT',
     '~~]"..,,""",TT,,*,TT', '~~],..,,,,,TT,,,,,TT', '~~],.......,,,*,,,TT', '~~],TT,,*..,,,*,,,TT',
     '~~]TT""",..",,,,,,TT', '~~]TT,"",..,*,,,,TTT', '~~]TTT,,,..,g*,,TTTT', '....TTT,*,..,,,TTTTT',
     '....TTTT,,.TTTTTTTTT', '....TTTTTT.TTTTTTTTT', 'TTTTTTTTTT.TTTTTTTTT', 'T' * 20]
s = grid(S, 20)
paste(s, 9, 17, ILEX_GATE)
emit(os.path.join(HERE, 'route34s.amap'), s, 20, part('route34s_header.txt') + 'ref Route1\n',
     part('route34s_objs.txt'), tileset='kanto', ch=K)

# ---- Greenfield, 34x24
NS = ['*,**,,,*,,**,,*,,**,*', ',**,,*,**,,,*,**,,*,,', '*,,**,,,*,**,,,*,,**,',
      ',*,,,**,,*,,,*,**,,*,', '**,*,,,,*,**,,,,*,,**', ',*,,**,*,,,*,,*,*,,*,']
MG = [',,,,,,,,,,', ',,,,,,,,,,', ',,,,,,,,,,', ',,,,,,,,,,', ',(_),.(_),', ',[~],.[~],']
G = ['T' * 34] + ['T' + NS[i] + 'T' + MG[i] + 'T' for i in range(6)]
G += ['T' + '=' * 6 + '.' + '=' * 6 + '.' + '=' * 7 + 'T' + ',,,,,.,,,,' + 'T',
      'T' + ',' * 21 + 'T' + ',*,,g.,,*,' + 'T',
      'T' + ',' * 21 + 'T' + 'fffff.ffff' + 'T',
      '.' * 33 + 'T', '.' * 33 + 'T',
      'T,,g,,,,,,,,,,,,,.,,,,*,,,,,*,,,,T',
      'T,,fffff...fffff,.,,*,,,,,,*,,,,,T']
EAST = [',*,,(____),*,,,', ',,,,[~~~~],,*,,', '*,,,,,,,,,,,,*,', ',,*,,,,*,,,,,,,', ',,,,,*,,,,*,,,,']
G += ['T,T' + '.' * 13 + 'T.' + e + 'T' for e in EAST]
G += ['T,Tf' + 'f' * 11 + 'fT.' + ',' * 15 + 'T',
      'T,*,,*,,,*,,*,,*,,,,*,,,,*,,,,*,T', 'T*,,,*,,*,,,,*,,,*,,,*,,,,,*,,,T',
      'T,,*,,,,,*,,*,,,,,,*,,,,,,*,,,,T', 'T' * 34]
G = [r if len(r) == 34 else r[:-1] + ',' * (34 - len(r)) + 'T' for r in G]
g = grid(G, 34)
for (x, y), b in [((24, 2), MANSION), ((2, 8), PC), ((9, 8), MART), ((15, 8), COTTAGE), ((19, 8), COTTAGE),
                  ((26, 20), COTTAGE)]:
    paste(g, x, y, b)
for x, y in [(4, 2), (11, 1), (18, 3), (30, 16), (21, 19)]:
    paste(g, x, y, MILL)
emit(os.path.join(HERE, 'greenfield.amap'), g, 34, part('greenfield_header.txt') + 'ref Route1\n',
     part('greenfield_objs.txt'), tileset='kanto', ch=K)
