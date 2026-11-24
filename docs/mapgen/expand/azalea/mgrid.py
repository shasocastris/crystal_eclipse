"""johto_modern counterpart of jgrid.py (Azalea, Routes 33/34, Goldenrod)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '../../../..'))

CH = {'T': 0x05, '.': 0x01, ',': 0x02, '"': 0x03, '*': 0x04, 'o': 0x0a,
      'Y': 0x2f, 'y': 0x3b, 'Z': 0x3f,
      '(': 0x54, '^': 0x76, ')': 0x55, '[': 0x58, '~': 0x35, ']': 0x59,
      '=': 0x57, 'g': 0x47,
      'A': 0x6a, 'N': 0x70, 'M': 0x71, 'm': 0x72, 'L': 0x68, 'R': 0x69, 'b': 0x6c, 'n': 0x6d,
      '1': 0x14, '2': 0x15,
      'q': 0x48, 'w': 0x49, 'p': 0x4a}
POOL = [c for c in 'ABCDEFGHIJKNOPQSUVWXabcdefhijklrstuvxz03456789:;-+!?@$&%/|<>' if c not in CH]


def vanilla(name, w):
    d = open(f'{REPO}/maps/{name}.ablk', 'rb').read()
    return [list(d[y*w:(y+1)*w]) for y in range(len(d)//w)]


def row(s):
    return [CH[c] for c in s]


def emit(fn, rows, W, head, tail, tileset='johto_modern', ch=None):
    ch = CH if ch is None else ch
    for i, r in enumerate(rows):
        assert len(r) == W, (i, len(r))
    rev = {v: k for k, v in ch.items()}
    pool = [c for c in POOL if c not in ch]
    km = {b: rev[b] if b in rev else pool.pop(0) for b in sorted({b for r in rows for b in r})}
    keys = [f'{c}={b:02x}' for b, c in km.items()]
    keylines = ''.join('key ' + ' '.join(keys[i:i+12]) + '\n' for i in range(0, len(keys), 12))
    g = '\n'.join(''.join(km[b] for b in r) for r in rows)
    if not os.path.isabs(fn):
        fn = os.path.join(HERE, fn)
    open(fn, 'w').write(head + f'tileset {tileset}\n' + keylines + f'grid:\n{g}\nend\n' + tail)
