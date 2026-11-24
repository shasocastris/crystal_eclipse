"""Expanded Goldenrod as four 28x24 maps cut from one 56x48 canvas (johto_modern)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'azalea'))
from mgrid import emit, vanilla

CH = {'.': 0x01, ':': 0x06, ',': 0x02, '"': 0x03, '*': 0x04, 'T': 0x05, 'o': 0x0a,
      '~': 0x35, '%': 0x36, '[': 0x58, ']': 0x59, '(': 0x54, '^': 0x76, ')': 0x55,
      'n': 0x43, 'u': 0x61, 'U': 0x60, 'V': 0x62, 'v': 0x79, 'z': 0x7a,
      'R': 0x18, 'M': 0x1f, 'N': 0x19, 'A': 0x10, 'D': 0x17, 'Z': 0x11, 'O': 0x16, 'E': 0x1e,
      'F': 0x0f, '1': 0x14, '2': 0x13, '3': 0x12, '9': 0x08, '0': 0x09, '8': 0x7b,
      'b': 0x2b, 'c': 0x2c, 'i': 0x27, 'j': 0x23, 'l': 0x28,
      '4': 0x40, '5': 0x41, '6': 0x42, '<': 0x44, '>': 0x46, 'q': 0x48, 'w': 0x49, 'p': 0x4a,
      's': 0x45, 'g': 0x47, 'S': 0x77, 'h': 0x67, 'k': 0x66, 'r': 0x7e, 'x': 0x7f,
      '{': 0x6a, '-': 0x70, '}': 0x6b, '|': 0x68, 'm': 0x71, '!': 0x69, '/': 0x6c, '_': 0x72,
      '&': 0x6d, '@': 0x73, 'J': 0x6e, 'H': 0x6f}
W, H, QW, QH = 56, 48, 28, 24
G = [[0x01] * W for _ in range(H)]

# vanilla 21x18: cols 0-10 -> x+11, cols 11-20 -> x+17; rows 0-8 -> y+11, rows 9-17 -> y+19
V = vanilla('GoldenrodCity', 21)
for vy in range(18):
    for vx in range(21):
        G[vy + 11 if vy <= 8 else vy + 19][vx + 11 if vx <= 10 else vx + 17] = V[vy][vx]

NW = ["~~~~~~~~~]:TTTTT...>OE<...TT",
      "~~~~~~~~~]:TT,,....>::<....,",
      "~~~~~~~~~]:RN,RMN..::::.RMMN",
      "~~~~~~~~~]:OE*ADZ..k::k.AFDZ",
      "~~~~~~~~~]:........::::..s..",
      "~~~uuuuuuu:**s,RN.Tk::k.,*,,",
      "~~~<:::::::qwp,OE.T::::,***,",
      "~~~<:::::::,*,*....k::k,*g*,",
      "~~~nnnnnnn:RMNT,32.::::,,*,,",
      "~~~~~~~~~]:ADZT,**.k::k.....",
      "~~~~~~~~~]:........::::.....",
      "~~~~~~~~~~~???????????k.RMN.",
      "~~~~%~~~~~~???????????:.ijl.",
      "~~~~~~~~~~~???????????k.ADZ.",
      "~~%~~~~~~~~???????????:.....",
      "~~~~~~~~~~~???????????::::::",
      "~~~~~~%~~~~???????????wwwwww",
      "~~~~~~~~~~~???????????rrrrrr",
      "~~~~~~~~~~~???????????555555",
      "~~~~~~~~~~~???????????::::::",
      "~~~~~~~~~~~]::::::::::,*(^^^",
      "~~~~~~~~~~~]:k::::k:::*,[~~~",
      "~~~~~~~~~~~]::h::h::::,*[~~~",
      "uuuuuuuuuu~]::::::::::*,[~~~"]
NE = ["TTTTTTTT|mmmmmmmmmmmmmmmmmmm",
      ",**,**,T|mmmmmmmmmmmmmmmmmmm",
      "4555556T|mmmmmmmmmmmmmmmmmmm",
      "<*****>T|mmmmmmmmmmmmmmmmmmm",
      "<*,*,*>T|mmmmmmmmmmmmmmmmmmm",
      "qww.wwpT|mmmmmmmmmmmmmmmmmmm",
      ".......T|mmmmmmmmmmmmmmmmmmm",
      "RMN,RN,T|mJ____@____Hmmmmmmm",
      "ADZ,OE,.|m!...s.....|mmmmmmm",
      "........|m!980....90|mmmmmmm",
      "........|m!ADZ....bc|mmmmmmm",
      "??????????!wwww.wwww|mmmmmmm",
      "??????????!rrrrxrrrr|mmmmmmm",
      "??????????!5555.5555|mmmmmmm",
      "????????/_&.........|mmmmmmm",
      "????????::::::::::::|mmmmmmm",
      "??????????wwwww.wwww|mmmmmmm",
      "??????????rrrrrxrrrr|mmmmmmm",
      "??????????55555.5555|mmmmmmm",
      "????????{-}.........|mmmmmmm",
      "^^^)....|m!.........|mmmmmmm",
      "~~~].*,.|m!.RN,*,RN.|mmmmmmm",
      "~~~].,*.|m!.OE*,*OE.|mmmmmmm",
      "~~~]....|m!.........|mmmmmmm"]
SW = ["::::::::::[]::::::::::,*[~~~",
      "9090.RMN..[]:k:**:k:::*,[~~~",
      "OEbc.ADZ..[]::::::::::,*[~~~",
      "..........[]........::*.Uuuu",
      "....s.....[]??????????.RMMN.",
      "::::::::::55??????????.ijjl.",
      "::::::::::ww??????????.ijjl.",
      ".s........[]??????????.AFDZ.",
      ".h.h.h.h..[]??????????......",
      "..........[]??????????::::::",
      ".980..RN..[]??????????.k..k.",
      ".ADZ..OE..[]??????????.h.hh.",
      "::::::::::[]??????????......",
      "^^^^^^^^^^v]........::......",
      "~~~~~~~~~~~].RMN.RN.::.RMN..",
      "~~~~~~~~~~~].ADZ.OE.::.ADZ..",
      "~~~~~~~~~~~]........::......",
      "~~~~~~~~~~~]*,*,.,*,::.T*,T.",
      "~~~~~~~~~~~z^^^^^)..::.,*,,.",
      "~~~~~~~~~~~~~uuuuu..::.T,*T.",
      "~~~~~~~~~~~~~<::::..::......",
      "~~~~~~~~~~~~~<::::..::.RN.g.",
      "~~~~~~~~~~~~~nnnnn.>::<OE...",
      "~~~~~~~~~~~~~~~~~].>::<....."]
SE = ["~~~]....|m!.........|mmmmmmm",
      "~~~].,*.|m!.RMN.4556|mmmmmmm",
      "~~~].*,.|m!.ijl.<h.>|mmmmmmm",
      "uuuV....|m!.ijl.<.h>|mmmmmmm",
      "??????????!.ADZ.qwwp|mmmmmmm",
      "??????????!...s.....|mmmmmmm",
      "??????????!.........|mmmmmmm",
      "??????????!9880.9880|mmmmmmm",
      "??????????!bcbc.AFDZ|mmmmmmm",
      "??????????!.........|mmmmmmm",
      "??????????!.RMN..RN.|mmmmmmm",
      "??????????&.ADZ..OE.|mmmmmmm",
      "???????????.........|mmmmmmm",
      "..................../_______",
      ".h.h.h.h..h.h.h.h...,,TTTTTT",
      "::::::::::::::::::::,*,TTTTT",
      "::::::::::::::::::::,,*,TTTT",
      ".h.h.RMMMN.h.h.h.h..*,,,,TTT",
      ".....AFDFZ..........,*,,TTTT",
      ".k..k.....k..k..k...,,,TTTTT",
      "............................",
      "nnnnnnnnnnnnnnnnnnnnnnnnnnnn",
      "[~~~~~~~~~~~~~~~~~~~~~~~~~~~",
      "[~~~~~~~~~~~~~~~~~~~~~~~~~~~"]

for name, (ox, oy), rows in [('NW', (0, 0), NW), ('NE', (28, 0), NE), ('SW', (0, 24), SW), ('SE', (28, 24), SE)]:
    assert len(rows) == QH, (name, len(rows))
    for y, r in enumerate(rows):
        assert len(r) == QW, (name, y, len(r))
        for x, c in enumerate(r):
            if c != '?':
                G[oy + y][ox + x] = CH[c]

# vanilla edits: old Route 35 gate block -> avenue; stray rail; the SW coves become land
G[11][20] = G[11][21] = 0x06
G[11][28] = G[12][28] = 0x01
for x, y in [(12, 29), (12, 30), (12, 34), (12, 35), (12, 36), (13, 29), (13, 30), (14, 30)]:
    G[y][x] = 0x01

# rocky mountain tops: 0a boulders scattered over the 71 floor, faces left clean
import random
rnd = random.Random(7)
for y in range(H):
    for x in range(W):
        nb = [G[j][i] for i, j in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)) if 0 <= i < W and 0 <= j < H]
        if G[y][x] == 0x71 and all(b in (0x71, 0x0a) for b in nb) and rnd.random() < 0.18:
            G[y][x] = 0x0a


def part(n):
    p = os.path.join(HERE, n)
    return open(p).read() if os.path.exists(p) else ''


for name, ox, oy in [('nw', 0, 0), ('ne', 28, 0), ('sw', 0, 24), ('se', 28, 24)]:
    q = [r[ox:ox + QW] for r in G[oy:oy + QH]]
    emit(os.path.join(HERE, f'gr_{name}.amap'), q, QW, part(f'{name}_header.txt') + 'ref GoldenrodCity\n',
         part(f'{name}_objs.txt'), ch=CH)

if '--stitch' in sys.argv:
    from PIL import Image
    for suf in ('', '_nite'):
        ims = {n: Image.open(os.path.join(HERE, f'gr_{n}{suf}.png')) for n in ('nw', 'ne', 'sw', 'se')}
        w, h = ims['nw'].size
        out = Image.new('RGB', (w * 2, h * 2))
        for n, (cx, cy) in [('nw', (0, 0)), ('ne', (1, 0)), ('sw', (0, 1)), ('se', (1, 1))]:
            out.paste(ims[n], (cx * w, cy * h))
        out.save(os.path.join(HERE, f'goldenrod{suf}.png'))
