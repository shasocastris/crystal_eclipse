#!/bin/sh
# rebuild the Harbor + Lantern Isle on Harbor day, render day + nite, check, stitch with pass 2
cd "$(dirname "$0")"
python3 build.py || exit 1
for n in harbor w_harborday; do
  python3 ../amap.py $PWD/$n.amap > $n.log 2>&1
  python3 ../amap.py $PWD/$n.amap --time nite --suffix _nite > /dev/null 2>&1
done
python3 check.py --stitch
