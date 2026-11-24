"""Ilex as three maps, iteration 2 (shrine east): python3 build.py, then amap.py on each .amap."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'ilex3'))
import mazegen
MAPS = {'ilex_s': ([(49, 54), (37, 0)], 11), 'ilex_n': ([(3, 7), (37, 57)], 12), 'ilex_shrine': ([(20, 20)], 13)}
if __name__ == '__main__':
    show = '--map' in sys.argv
    for name, (starts, seed) in MAPS.items():
        if show:
            print(name)
        mazegen.make(name, starts, seed, p=0.5, q=0.45, show=show, here=HERE)
