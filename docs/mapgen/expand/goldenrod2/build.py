"""Expanded Goldenrod, pass 2: vanilla Downtown kept whole, three new districts round it in a cross."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'azalea'))
from mgrid import emit, vanilla, REPO

CH = {'.': 0x01, ':': 0x06, ',': 0x02, '"': 0x03, '*': 0x04, 'T': 0x05, 'o': 0x0a,
      '~': 0x35, '%': 0x36, '$': 0x34, '[': 0x58, ']': 0x59, '(': 0x54, '^': 0x76, ')': 0x55,
      'n': 0x43, 'u': 0x61, 'U': 0x60, 'V': 0x62, 'v': 0x79, 'z': 0x7a,
      'R': 0x18, 'M': 0x1f, 'N': 0x19, 'A': 0x10, 'D': 0x17, 'Z': 0x11, 'O': 0x16, 'E': 0x1e,
      'F': 0x0f, '1': 0x14, '2': 0x13, '3': 0x12, '9': 0x08, '0': 0x09, '8': 0x7b,
      'b': 0x2b, 'c': 0x2c, 'i': 0x27, 'j': 0x23, 'l': 0x28, 'C': 0x1c, 'X': 0x1d,
      '4': 0x40, '5': 0x41, '6': 0x42, '<': 0x44, '>': 0x46, 'q': 0x48, 'w': 0x49, 'p': 0x4a,
      's': 0x45, 'g': 0x47, 'e': 0x77, 'h': 0x67, 'k': 0x66, 'r': 0x7e, 'x': 0x7f,
      'K': 0x3f, 'L': 0x57, '=': 0x56, 'Q': 0x5b, 'B': 0x31, 'P': 0x39,
      '{': 0x6a, '-': 0x70, '}': 0x6b, '|': 0x68, 'm': 0x71, '!': 0x69, '/': 0x6c, '_': 0x72,
      '&': 0x6d, '@': 0x73, 'J': 0x6e, 'H': 0x6f,
      # vanilla-only blocks (Radio Tower, Underground, PCC, Mart...)
      'G': 0x21, 'I': 0x22, 'Y': 0x25, 'y': 0x26, 'a': 0x29, 'd': 0x2a, 'f': 0x2d, 't': 0x2e,
      '7': 0x81, '+': 0x80, ';': 0x64, 'W': 0x20, '`': 0x24, "'": 0x5f, 'S': 0x33, '?': 0x15,
      '\\': 0x65, 'Ä': 0x1a}

# Downtown = vanilla 21x18 in place. Edits: gate block -> avenue (gate moves to the
# north map), Main Street opens onto the Causeway, north lobe shortened for Rail Lane.
C = vanilla('GoldenrodCity', 21)
C[0][9] = C[0][10] = 0x06
C[7][0], C[8][0], C[9][0], C[10][0] = 0x61, 0x06, 0x06, 0x43
C[8][1] = C[9][1] = 0x06
C[3][19], C[3][20], C[4][19], C[4][20] = 0x6c, 0x6d, 0x01, 0x01
C[0][20] = C[1][20] = C[2][20] = 0x69

# cols 0-13 Goldenrod Park, 14-19 Park Avenue (4-wide, tree-lined), 20-27 Museum Row
NW_ = ["TTTTTTTTTTTT..", "TTTTTTTTTTT,..", "TTKKT,,,,,,,,T", 'TK""",K"""",,T', 'T,"""",""",,,,',
       'TK,,""",KK,,,T', "TLLLLL,LLLL,,T", "T,,*,*,,K,,,,T", "TT,*,*,KK,TT,T", "^^^^),,,,,,,,,",
       "~~~~],45556,,T", "~~~~],<:::>,,T", "~~~~],<:::>,,,", "~~~~],*,*,*,,T", "~~~~],*,*,*,,T",
       "~~~~].RMN....T", "~~~~].ADZ.....", "~~~~]........,", "~~~~~^^^^^...T", "~~~~~~~~~~oo.T",
       "~~~~~~~~~~ooh.", "~~~~~~~~~~oo.."]
AV_ = [".>OE<.", ".>::<."] + ["k::::k", ".::::."] * 9 + [".>::<.", ".>::<."]
NE_ = ["..TTTTTT", "..,TTTTT", ".RMMMMNT", ".ijjjjlT", ".AFFDFZT", "...s...T", "RMNRMN.T",
       "ijlijl.T", "ADZADZ.T", "........", "RMN.RMN.", "ADZ.ADZ.", "........", ",******T",
       ",*,,*,*T", "......{}", ".RN..k|!", ".OE...|!", "......|!", ".32.h.|!", ".12...|!", "......|!"]
N = [a + b + c for a, b, c in zip(NW_, AV_, NE_)]

ISL = ["T,RMMMMMN,,,T",
       "T,ijjjjjl,*,T",
       "T,AFFDFFZ,*,T",
       "RN..s......kT",
       "OE...........",
       ":::::::::::::",
       ":::::::::::::",
       ".h.h.h.h.h.h.",
       ".............",
       ".h.h.h.h.h.h.",
       ".............",
       "RN.RN.RN.RMN.",
       "OE.OE.OE.ADZ.",
       ".............",
       ",*,,*,,*,,*,,",
       "............."]
W = ["~" * 26, "~" * 26, "~~~~U" + "u" * 11 + "V" + "~" * 9]
for i, s in enumerate(ISL):
    y = 3 + i
    west = {7: "u~~u", 8: ":~~:", 9: ":~~:", 10: "n~~n"}.get(y, "~%$]")
    east = {7: "u" * 9, 8: ":" * 9, 9: ":" * 9, 10: "n" * 9}.get(y, "[" + "~" * 8)
    W.append(west + s + east)
W += ["~%$~" + "]:[^]:[^]:[^^" + "~" * 9,
      "~%$~" + "]:[~]:[~]:[~~" + "~" * 9,
      "~%$~" + "~" * 22, "~%$~" + "~" * 22, "~%$~" + "~" * 22]
W[4] = W[4][:21] + "o" + W[4][22:]
W[14] = W[14][:22] + "oo" + W[14][24:]
W[19] = W[19][:19] + "o" + W[19][20:]

# cols 0-2 Downtown's ridge lobes end; 3-29 Masons' Row, the line, the Quarry; 30-33 East Massif
PIT = {12: "oo....o.....ooo", 13: "o.....980.....o", 14: "......ADZ......",
       15: ".o...........o.", 16: "..............."}
E = ["~~~" + "T" * 27,
     "~~~" + "T9880.RMMMN.980..RN" + ".RMN....",
     "~~~" + "Tbcbc.AFDFZ.ADZ..OE" + ".ADZ....",
     "uuu" + "TT..s.............." + "........",
     "..." + "." * 27,
     "www" + "wwwww.wwwwwwwwwwwwwwwwwwwww",
     "rrr" + "rrrrrxrrrrrrrrrrrrrrrrrrrrr",
     "555" + "55555.555555555555555555555",
     "--}" + "." * 27,
     "mm!" + "...{" + "-" * 19 + "}...",
     "mm!" + "...|" + "m" * 19 + "!...",
     "mm!" + "...|mJ" + "_" * 7 + "@" + "_" * 7 + "Hm!..."]
for y in range(12, 16):
    E.append("mm!" + "...|m!" + PIT[y] + "|m!...")
E.append("__&" + ".../_&" + PIT[16] + "/_&...")
E.append("w" * 30)
E = [r + "|mmm" for r in E]

# world placement (blocks); Downtown at the origin
MAPS = {'n': (-7, -22, 28, 22), 'w': (-26, 0, 26, 24), 'c': (0, 0, 21, 18), 'e': (21, 0, 34, 18)}
CONN = {('n', 'c'), ('w', 'c'), ('c', 'e')}
GRIDS = {'c': C}


def grid(rows, w):
    assert all(len(r) == w for r in rows), [(i, len(r)) for i, r in enumerate(rows) if len(r) != w]
    return [[CH[c] for c in r] for r in rows]


GRIDS['n'] = grid(N, 28)
assert len(W) == 24, len(W)
GRIDS['w'] = grid(W, 26)
assert len(E) == 18, len(E)
GRIDS['e'] = grid(E, 34)
for k, (ox, oy, w, h) in MAPS.items():
    assert len(GRIDS[k]) == h and len(GRIDS[k][0]) == w, k
    assert (w + 6) * (h + 6) <= 1300, k

import random
rnd = random.Random(7)
for k, g in GRIDS.items():
    if k == 'c':
        continue
    H, Wd = len(g), len(g[0])
    for y in range(H):
        for x in range(Wd):
            nb = [g[j][i] for i, j in ((x-1, y), (x+1, y), (x, y-1), (x, y+1)) if 0 <= i < Wd and 0 <= j < H]
            if g[y][x] == 0x71 and all(b in (0x71, 0x0a) for b in nb) and rnd.random() < 0.18:
                g[y][x] = 0x0a


def part(n):
    p = os.path.join(HERE, n)
    return open(p).read() if os.path.exists(p) else ''


def vanilla_objs():
    src = open(f'{REPO}/maps/GoldenrodCity.asm').read()
    out = []
    for m in re.finditer(r'warp_event\s+(\d+),\s*(\d+),\s*(\w+)', src):
        if m[3] != 'ROUTE_35_GOLDENROD_GATE':  # the gate moves to the north map
            out.append(f'exit {m[3].title().replace("_", "")} {m[1]} {m[2]}')
    for m in re.finditer(r'object_event\s+(\d+),\s*(\d+),.*?(\w+Script)', src):
        out.append(f'obj npc {m[1]} {m[2]} {m[3].replace("GoldenrodCity", "").replace("Script", "")}')
    for m in re.finditer(r'bg_event\s+(\d+),\s*(\d+),\s*\w+,\s*(\w+)', src):
        out.append(f'obj sign {m[1]} {m[2]} {m[3].replace("GoldenrodCity", "")}')
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    for k in MAPS:
        tail = (vanilla_objs() if k == 'c' else '') + part(f'{k}_objs.txt')
        emit(os.path.join(HERE, f'g2_{k}.amap'), GRIDS[k], MAPS[k][2], part(f'{k}_header.txt') + 'ref GoldenrodCity\n',
             tail, ch=CH)
