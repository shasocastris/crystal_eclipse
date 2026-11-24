"""City-wide checks for the cross layout.
1. Walk: every exit/object reachable on foot from the Route 35 gate (seams cross only where connected).
2. Padding: what each map draws in its 3-block border (connection strips, else the border block)
   against the real world there; reports mismatches a player could see (within 5 blocks).
--stitch writes goldenrod2.png / goldenrod2_nite.png (empty world = sea)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..'))
sys.path.insert(0, HERE)
import amap

BORDER, PAD = 0x35, 3


def run(MAPS, CONN, GRIDS, path, stitch_to=None):
    X0 = min(o[0] for o in MAPS.values()); Y0 = min(o[1] for o in MAPS.values())
    X1 = max(o[0] + o[2] for o in MAPS.values()); Y1 = max(o[1] + o[3] for o in MAPS.values())


    def owner(x, y):
        for k, (ox, oy, w, h) in MAPS.items():
            if ox <= x < ox + w and oy <= y < oy + h:
                return k


    def block(x, y):
        k = owner(x, y)
        if k is None:
            return BORDER
        ox, oy = MAPS[k][:2]
        return GRIDS[k][y - oy][x - ox]


    def linked(a, b):
        return (a, b) in CONN or (b, a) in CONN


    # --- walk ---
    SW, SH = (X1 - X0) * 2, (Y1 - Y0) * 2
    g = [['WALL'] * SW for _ in range(SH)]
    mid = [[None] * SW for _ in range(SH)]
    things = []
    for k, (ox, oy, w, h) in MAPS.items():
        ref, mw, mh, data, objs, exits, ts = amap.parse(path(k))
        c = amap.cells(mw, mh, data, amap.load_coll(ts))
        bx, by = (ox - X0) * 2, (oy - Y0) * 2
        for y in range(mh * 2):
            for x in range(mw * 2):
                g[by + y][bx + x] = 'CAVE_STOP' if c[y][x] == 'CAVE' else c[y][x]
                mid[by + y][bx + x] = k
        things += [(k, 'exit', e[0], bx + e[1], by + e[2]) for e in exits]
        things += [(k, o['kind'], o['label'], bx + o['x'], by + o['y']) for o in objs]
    # a seam between unconnected maps is a wall: mark the cells on both sides of it
    for y in range(SH):
        for x in range(SW):
            for dx, dy in ((1, 0), (0, 1)):
                nx, ny = x + dx, y + dy
                if nx < SW and ny < SH and mid[y][x] and mid[ny][nx] and mid[y][x] != mid[ny][nx] \
                        and not linked(mid[y][x], mid[ny][nx]):
                    g[y][x] = g[ny][nx] = 'WALL'
    blocked = {(x, y) for k, kd, l, x, y in things if kd in ('npc', 'trainer', 'item', 'sign')}
    start = next((x, y) for k, kd, l, x, y in things if k == 'n' and l == 'N')
    walk = amap.reach(g, start, blocked=blocked)
    surf = amap.reach(g, start, surf=True, blocked=blocked)
    bad = 0
    for k, kd, l, x, y in things:
        near = {(x + dx, y + dy) for dx, dy in ((0, 0), (0, 1), (0, -1), (1, 0), (-1, 0))}
        if not near & walk:
            bad += 1
            bx, by = (MAPS[k][0] - X0) * 2, (MAPS[k][1] - Y0) * 2
            print(f'{k} {kd} {l} ({x - bx},{y - by})', 'Surf only' if near & surf else 'UNREACHABLE')
    print(f'walk: {bad} unreachable')

    # --- padding ---
    for k, (ox, oy, w, h) in MAPS.items():
        view = {}
        for y in range(oy - PAD, oy + h + PAD):
            for x in range(ox - PAD, ox + w + PAD):
                if not (ox <= x < ox + w and oy <= y < oy + h):
                    view[(x, y)] = BORDER
        for d in ('north', 'south', 'west', 'east'):
            for n, (nx, ny, nw, nh) in MAPS.items():
                if n == k or not linked(k, n):
                    continue
                touch = {'north': ny + nh == oy, 'south': ny == oy + h, 'west': nx + nw == ox, 'east': nx == ox + w}[d]
                if not touch:
                    continue
                for (x, y) in view:
                    inrow = {'north': y < oy, 'south': y >= oy + h, 'west': x < ox, 'east': x >= ox + w}[d]
                    if inrow and owner(x, y) == n:
                        view[(x, y)] = block(x, y)
        seen = {((x // 2) + X0, (y // 2) + Y0) for x, y in surf if mid[y][x] == k}
        miss = []
        for (x, y), b in view.items():
            if b != block(x, y) and any(abs(px - x) <= 5 and abs(py - y) <= 4 for px, py in seen):
                miss.append((x - ox, y - oy, f'{b:02x}', f'{block(x, y):02x}'))
        print(f'{k}: {len(miss)} visible padding mismatches', ' '.join(f'({a},{b}) shows {s} not {t}' for a, b, s, t in sorted(miss)[:12]))

    if stitch_to:
        from PIL import Image
        for suf in ('', '_nite'):
            ims = {k: Image.open(path(k)[:-5] + f'{suf}.png') for k in MAPS}
            s = ims['c'].size[0] // MAPS['c'][2]
            sea = ims['w'].crop((0, 0, s, s))
            out = Image.new('RGB', ((X1 - X0) * s, (Y1 - Y0) * s))
            for y in range(0, out.size[1], s):
                for x in range(0, out.size[0], s):
                    out.paste(sea, (x, y))
            for k, (ox, oy, w, h) in MAPS.items():
                out.paste(ims[k], ((ox - X0) * s, (oy - Y0) * s))
            out.save(stitch_to + f'{suf}.png')


if __name__ == '__main__':
    from build import MAPS, CONN, GRIDS
    run(MAPS, CONN, GRIDS, lambda k: os.path.join(HERE, f'g2_{k}.amap'),
        os.path.join(HERE, 'goldenrod2') if '--stitch' in sys.argv else None)
