"""Build the three Ilex maps: python3 build.py  (then amap.py on each .amap)."""
import mazegen
MAPS = {'ilex_s': ([(49, 54), (13, 0)], 1), 'ilex_n': ([(3, 7), (13, 57)], 2), 'ilex_shrine': ([(14, 2)], 3)}
for name, (starts, seed) in MAPS.items():
    mazegen.make(name, starts, seed, p=0.5, q=0.45)
