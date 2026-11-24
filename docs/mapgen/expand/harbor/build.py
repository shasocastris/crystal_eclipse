"""Goldenrod Harbor (32x26, johto_modern), west of pass 2's Lantern Isle; plus that map on Harbor day."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
G2 = os.path.join(HERE, '..', 'goldenrod2')
sys.path.insert(0, os.path.join(HERE, '..', 'azalea'))
import importlib.util
_spec = importlib.util.spec_from_file_location('g2build', os.path.join(G2, 'build.py'))
g2 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(g2)
from mgrid import emit

CH = g2.CH
BUOY = "%$~"  # the channel's west buoy line (Lantern Isle has the east one)

Q = {3: ".RMMN.RMN.RMMMN.9880980",
     4: ".ijjl.ijl.ijjjl.bcbcADZ",
     5: ".AFDZ.ADZ.AFDFZ........",
     6: ".s.........s....<9880.>",
     7: ".RMMMMMN.*,*,*,.<bcbc.>",
     8: ".ijjjjjl.*,h,*,.<.....>",
     9: ".AFFDFFZ........qww.wwp",
     10: ":" * 23, 11: ":" * 23,
     12: "...::k..k..k..h..(^^)..",
     13: "...::,*,*,*,*,*,.[~~].."}
LIGHT = {17: "..G...", 18: "..I...", 19: ".*Yy*.", 20: "..ad..", 21: "..ft..", 22: "......", 23: ",*,,*,"}
PIER = "]::["  # cols 4-7: the ferry pier

H = ["~" * 29 + BUOY, "~" * 29 + BUOY, "~~U" + "u" * 21 + "V" + "~~~~" + BUOY]
for y in range(3, 14):
    east = {9: "u" * 7, 10: ":" * 7, 11: ":" * 7, 12: "n" * 7}.get(y, "[~~~" + BUOY)
    H.append("~]" + Q[y] + east)
H.append("~]:[" + PIER + "^" * 11 + "[~~]" + "^^" + "~~~~" + BUOY)
H.append("~]:[" + PIER + "~" * 21 + BUOY)
H.append("~]:[" + PIER + "~" * 10 + "Uuuu" + "uV" + "~" * 5 + BUOY)
for y in (17, 18, 19):
    H.append("~]:[" + PIER + "~" * 9 + "]" + LIGHT[y] + "[~~~~" + BUOY)
H.append("~]:" + "u" * 15 + LIGHT[20] + "[~~~~" + BUOY)
H.append("~]" + ":" * 16 + LIGHT[21] + "[~~~~" + BUOY)
H.append("~~" + "^" * 16 + LIGHT[22] + "[~~~~" + BUOY)
H.append("~" * 18 + LIGHT[23] + "[~~~~" + BUOY)
H.append("~" * 18 + "^" * 6 + "~~~~~" + BUOY)
H.append("~" * 29 + BUOY)
assert len(H) == 26 and all(len(r) == 32 for r in H), [(i, len(r)) for i, r in enumerate(H)]
HG = [[CH[c] for c in r] for r in H]

# Lantern Isle on Harbor day: the drawbridge (cols 0-3, rows 7-10) is down
WD = [r[:] for r in g2.GRIDS['w']]
for y, s in {7: "uuuu", 8: "::::", 9: "::::", 10: "nnnn"}.items():
    WD[y][0:4] = [CH[c] for c in s]

MAPS = dict(g2.MAPS, h=(-58, -2, 32, 26))
CONN = g2.CONN | {('h', 'w')}
GRIDS = dict(g2.GRIDS, h=HG, w=WD)


def part(d, n):
    p = os.path.join(d, n)
    return open(p).read() if os.path.exists(p) else ''


if __name__ == '__main__':
    assert (32 + 6) * (26 + 6) <= 1300
    emit(os.path.join(HERE, 'harbor.amap'), HG, 32, part(HERE, 'harbor_header.txt') + 'ref GoldenrodCity\n',
         part(HERE, 'harbor_objs.txt'), ch=CH)
    wobjs = ''.join(l for l in part(G2, 'w_objs.txt').splitlines(True) if 'BridgeKeeper' not in l)
    emit(os.path.join(HERE, 'w_harborday.amap'), WD, 26,
         '# Lantern Isle on Harbor day: drawbridge lowered, Bridge Keeper moved off the deck.\n'
         'ref GoldenrodCity\n', wobjs + 'obj npc 9 18 BridgeKeeper up\n', ch=CH)
