import os
from mgrid import row, emit, vanilla, HERE
V = vanilla('Route33', 10)
W = 20
WEST = ['MMMMMMMM', 'mmmmmmmm', 'TTTTTTTT', 'TTY(^^)T', 'TY,[~~]T',
        'T,,,,,*T', 'TY,*,,,,', '........', 'TTT,,.,,']
rows = [row(WEST[v]) + V[v] + row('TT') for v in range(9)]
S = ['TT,,,.,,,TT"""",,,TT',
     'T,12,.,,,""""",*,,TT',
     'TT....,,=====,,,,,TT',
     'TT*,,"""""""",,(^)TT',
     'TTTYY,,"""",,,,[~]TT',
     'TTTTTTTTTTTTTTTTTTTT']
rows += [row(s) for s in S]
tail = open(os.path.join(HERE, 'route33_objs.txt')).read()
emit('route33.amap', rows, W, open(os.path.join(HERE, 'route33_header.txt')).read() + 'ref Route33\n', tail)
