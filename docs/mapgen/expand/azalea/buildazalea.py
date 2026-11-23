import os
from mgrid import row, emit, vanilla, HERE
V = vanilla('AzaleaTown', 20)
W = 32
# vanilla cols 0-11 -> 0-11, strip 12-17, vanilla 12-19 -> 18-25, east 26-31
V[0][3] = V[0][4] = 0x02          # open Kurt's pocket north to the grove
V[7][12] = V[7][13] = V[7][14] = 0x01  # main road runs on east to Route 33
TOP = ['TTTTTTTTTTTT' + 'TTTTTT' + 'TTTTTTTT' + 'TTTTTT',
       'TTY,,*,,YTTT' + 'TTTTTT' + 'TTTTTTTT' + 'TTTTTT',
       'TY,,,,,,,,TT' + 'TTTTTT' + 'oTTTTTTT' + 'TTTTTT',
       'TT,,,,,,,,TT' + 'TTTTTT' + 'TTTANNNN' + 'NNNNNN']
MID = ['TTTTTT', 'TTTTTT', 'TTTTTT', 'TYYYYT', '......',
       ',(^^),', ',[~~],', '......', 'TTTTTT']
EAST = ['MMMMMM', 'mmmmmm', 'TTTTTT', 'TY,,YT', 'T,,*,T',
        'TT,,TT', ',,,,,T', '......', 'TTT.TT']
rows = [row(t) for t in TOP]
for v in range(9):
    rows.append(V[v][:12] + row(MID[v]) + V[v][12:] + row(EAST[v]))
S = ['TTT.,*,,,YTT12YYYYY12YTTTTTTT.TT',
     'TT,' + '.' * 27 + 'TT',
     'TT' + ',,ZZ,ZZ,,,' + '(^^)' + ',,"""""' + ',ZZ,ZZ,' + 'TT',
     'TT' + '*,ZZ,ZZ,""' + '[~~]' + ',,"""""' + ',ZZ,ZZ*' + 'TT',
     'T' * 32]
rows += [row(s) for s in S]
emit('azalea.amap', rows, W, open(os.path.join(HERE, 'azalea_header.txt')).read() + 'ref AzaleaTown\n',
     open(os.path.join(HERE, 'azalea_objs.txt')).read())
