#!/bin/sh
# rebuild, render day + nite, stitch
cd "$(dirname "$0")"
python3 build.py || exit 1
for n in nw ne sw se; do
  python3 ../amap.py $PWD/gr_$n.amap > gr_$n.log 2>&1
  python3 ../amap.py $PWD/gr_$n.amap --time nite --suffix _nite > /dev/null 2>&1
done
python3 build.py --stitch
