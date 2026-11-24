#!/bin/sh
# rebuild, render day + nite, check, stitch
cd "$(dirname "$0")"
python3 build.py || exit 1
for n in n w c e; do
  python3 ../amap.py $PWD/g2_$n.amap > g2_$n.log 2>&1
  python3 ../amap.py $PWD/g2_$n.amap --time nite --suffix _nite > /dev/null 2>&1
done
python3 check.py --stitch
