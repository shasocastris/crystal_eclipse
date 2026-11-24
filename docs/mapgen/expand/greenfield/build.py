"""Route 34 split into North/South + Greenfield (johto_modern). python3 build.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'azalea'))
import mgrid
from mgrid import emit
CH = dict(mgrid.CH, P=0x07, u=0x61, **{'%': 0x35, '&': 0x36, ';': 0x59})
row = lambda s: [CH[c] for c in s]
part = lambda n: open(os.path.join(HERE, n)).read()

# --- Route 34: the expanded draft, cut below the Day Care yard fence (old row 14)
W = 16
d = open(os.path.join(HERE, '..', 'azalea', 'route34.ablk'), 'rb').read()
old = [list(d[y*W:(y+1)*W]) for y in range(len(d)//W)]
north = old[:15]
BAND = ['%&%;"P,TTTTTTTTT',
        '%&%;"P,*TTT,*TTT',
        '%&%;"P,,*,,*,,TT',
        '%&%;"P*,g,*,,*,T',
        '%&%;"...........',
        '%&%;"...........']
south = [row(s) for s in BAND] + old[15:]
emit(os.path.join(HERE, 'route34n.amap'), north, W, part('route34n_header.txt') + 'ref Route34\n', part('route34n_objs.txt'), ch=CH)
emit(os.path.join(HERE, 'route34s.amap'), south, W, part('route34s_header.txt') + 'ref Route34\n', part('route34s_objs.txt'), ch=CH)

# --- Greenfield: a valley town; terraces climb north to the Hale mansion
L = ['TT**,**,,**,*,,**,', 'T*,**,,*,,**,,*,*,', 'T,*,,**,,*,,**,,*,', 'T**,*,,,**,*,,**,*', 'T,*,,*,**,,*,,*,,*']
R = [',,,,,,,,,,', ',,,,,,,,,,', ',,,,,,,,,,', ',(),.,(),,', ',[],.,[],,']
G = ['T' * 32] + [L[i] + 'TT' + R[i] + 'TT' for i in range(5)]
G += ['T' + '=' * 8 + '.' + '=' * 8 + 'TT' + 'qwwp.qwwwp' + 'TT',
      'T*,,,,,,,' + '.' * 16 + ',,,,,' + 'TT',
      'T,*,**,,*,,**,,,.,,' + 'qwwwp..qwwp' + 'TT',
      'T**,,*,,,*,**,*,.,T' + '.' * 11 + 'TT',
      'T,*,*,,**,,*,,,*.,T' + '.' * 11 + 'TT',
      'T*,,**,*,,,*,**,.,T' + '.' * 11 + 'TT',
      'T' + '=' * 15 + '.=T' + 'q' + 'w' * 9 + 'p' + 'TT',
      'T,(^^^),,*,,*,,*.' + ',,*,,,,*,,*,,' + 'TT',
      'T,[~~~],*,,,*,,,.' + ',,,,,,,,,*,,,' + 'TT',
      'T,*,,,*,,*,,,*,,.' + ',,,,,,,,,,,,,' + 'TT',
      'T*,,*,,,*,,*,,,*.' + '......,,*,,*,' + 'TT',
      'T,,,,,,,,,,,,,,,.' + ',,,,,,,,,,,,,' + 'TT',
      'T,,g,,,,,,,,,,,,.' + ',,,,,,,,,,,,,' + 'TT',
      '.' * 30 + 'TT', '.' * 30 + 'TT', 'T' * 32]
g = [row(s) for s in G]
assert all(len(r) == 32 for r in g), [len(r) for r in g]
BUILD = {
    'mansion': ((21, 1), [[0x18, 0x1f, 0x1f, 0x1f, 0x1f, 0x1f, 0x19], [0x27, 0x23, 0x23, 0x23, 0x23, 0x23, 0x28],
                          [0x10, 0x0f, 0x0f, 0x17, 0x0f, 0x0f, 0x11]]),
    'pc':      ((5, 17), [[0x18, 0x1f, 0x19], [0x20, 0x24, 0x5f]]),
    'mart':    ((10, 17), [[0x18, 0x1f, 0x19], [0x10, 0x17, 0x33]]),
    'houseA':  ((18, 17), [[0x18, 0x1f, 0x19], [0x10, 0x17, 0x11]]),
    'houseB':  ((25, 18), [[0x16, 0x1e]]),
    'houseC':  ((21, 14), [[0x18, 0x1f, 0x19], [0x10, 0x17, 0x11]]),
}
MILLS = [(6, 1), (13, 2), (4, 8), (11, 9)]          # placeholder art: radio-tower dish over base
for (x, y), b in BUILD.values():
    for j, r in enumerate(b):
        g[y + j][x:x + len(r)] = r
for x, y in MILLS:
    g[y][x], g[y + 1][x] = 0x26, 0x2a
emit(os.path.join(HERE, 'greenfield.amap'), g, 32, part('greenfield_header.txt') + 'ref GoldenrodCity\n',
     part('greenfield_objs.txt'), ch=CH)
