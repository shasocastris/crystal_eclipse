import os
import mgrid
from mgrid import row, emit, vanilla, HERE
mgrid.CH.update({'P': 0x07, 'u': 0x61, 'w': 0x49, '%': 0x35, '&': 0x36, ';': 0x59})
V = vanilla('Route34', 10)
W = 16
# vanilla cols 0-8 -> 0-8, strip 9-14, vanilla col 9 -> 15; band of 4 rows after vanilla row 3
BAND = ['%&;"..""T', '%&;,..,*,', '%&;*..,,T', '%&;,..""T']
STRIP = (['......', 'wwwwww', 'TTTTTT', 'TTTTTT'] + ['TY,,YT', ',,,*,T', 'T,,,,T', 'TT,,TT'] +
         ['TTTTTT', 'TTTTTT', 'TTTTTT', 'TTTTTT', '......', '~~~~~~', 'uuuuuu',
          'PP""PP', 'P""""P', 'PP""PP', 'P12PPP', 'PPPPPP', '""PP""', '""PPP"'] + ['TTTTTT'] * 9)
rows = []
for v in range(4):
    rows.append(V[v][:9] + row(STRIP[v]) + V[v][9:])
for i, b in enumerate(BAND):
    rows.append(row(b) + row(STRIP[4 + i]) + [0x05])
for v in range(4, 27):
    rows.append(V[v][:9] + row(STRIP[v + 4]) + V[v][9:])
emit('route34.amap', rows, W, open(os.path.join(HERE, 'route34_header.txt')).read() + 'ref Route34\n',
     open(os.path.join(HERE, 'route34_objs.txt')).read())
