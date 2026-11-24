"""Reachability over the four Goldenrod maps joined at their seams (amap.py only sees one map).
Prints every exit/object that cannot be reached on foot from the Route 35 gate; --map draws it."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
import amap

Q = {'nw': (0, 0), 'ne': (56, 0), 'sw': (0, 48), 'se': (56, 48)}
g = [[None] * 112 for _ in range(96)]
things = []
for n, (ox, oy) in Q.items():
    ref, w, h, data, objs, exits, ts = amap.parse(os.path.join(HERE, f'gr_{n}.amap'))
    c = amap.cells(w, h, data, amap.load_coll(ts))
    for y in range(h * 2):
        g[oy + y][ox:ox + w * 2] = c[y]
    things += [(n, 'exit', e[0], ox + e[1], oy + e[2]) for e in exits]
    things += [(n, o['kind'], o['label'], ox + o['x'], oy + o['y']) for o in objs]
g = [[('CAVE_STOP' if c == 'CAVE' else c) for c in r] for r in g]  # a cave tile warps
blocked = {(x, y) for n, k, l, x, y in things if k in ('npc', 'trainer', 'item', 'sign')}
start = next((x, y) for n, k, l, x, y in things if n == 'nw' and l == 'N')
walk = amap.reach(g, start, blocked=blocked)
surf = amap.reach(g, start, surf=True, blocked=blocked)
for n, k, l, x, y in things:
    near = {(x + dx, y + dy) for dx, dy in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))}
    if not near & walk:
        print(f'{n} {k} {l} ({x - Q[n][0]},{y - Q[n][1]})', 'Surf only' if near & surf else 'UNREACHABLE')
if '--map' in sys.argv:
    for y in range(96):
        print(''.join('o' if (x, y) in walk else ('~' if (x, y) in surf else '#') for x in range(112)))
