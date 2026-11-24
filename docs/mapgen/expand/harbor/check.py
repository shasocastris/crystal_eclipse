"""Goldenrod pass 2 plus the Harbor, on Harbor day (bridge down): walk + padding checks, stitched render."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
G2 = os.path.join(HERE, '..', 'goldenrod2')
sys.path.insert(0, HERE)
from build import MAPS, CONN, GRIDS
sys.path.insert(0, G2)
from check import run

PATHS = {'h': os.path.join(HERE, 'harbor.amap'), 'w': os.path.join(HERE, 'w_harborday.amap')}
run(MAPS, CONN, GRIDS, lambda k: PATHS.get(k, os.path.join(G2, f'g2_{k}.amap')),
    os.path.join(HERE, 'goldenrod_harbor') if '--stitch' in sys.argv else None)
