import sys, collections
from PIL import Image
P = 16
for f in sys.argv[1:]:
    im = Image.open(f).convert('RGB'); w, h = im.size
    d = [((r >> 3) << 10) | ((g >> 3) << 5) | (b >> 3) for r, g, b in im.getdata()]
    rows = [d[y*w:(y+1)*w] for y in range(h)]
    rh = [[hash(tuple(r[x:x+P])) for x in range(w-P+1)] for r in rows]
    H = [[hash(tuple(rh[y+i][x] for i in range(P))) for x in range(w-P+1)] for y in range(h-P+1)]
    cnt = collections.Counter(k for row in H for k in row)
    cov = [[False]*w for _ in range(h)]
    for y, row in enumerate(H):
        for x, k in enumerate(row):
            if cnt[k] >= 2:
                for yy in range(y, y+P):
                    c = cov[yy]
                    for xx in range(x, x+P): c[xx] = True
    tot = sum(map(sum, cov))
    rep = sum(1 for c in cnt.values() if c >= 2)
    print(f.split('/')[-3]+'/'+f.split('/')[-1], f'{w}x{h}', 'covered-by-repeats %.0f%%' % (100*tot/(w*h)),
          'distinct repeated patches', rep, flush=True)
