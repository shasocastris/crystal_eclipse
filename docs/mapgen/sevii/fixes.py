#!/usr/bin/env python3
"""Rewrite traced/*.fix.ablk: openings in the traced maps' boundary reefs where a
new sea route attaches. Rerun after trace.py. Each edit: (x, y, block)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
WATER = 0x35
FIXES = {
	# Bond Bridge: west island path continues onto Bramble Isle (Brink Passage)
	('Three-Island-Bond-Bridge', 41): [(x, 4, 0x01) for x in range(5)],
	# Resort Gorgeous: gap in the north reef to Rainbow Shoals
	('Five-Island-Resort-Gorgeous', 31): [(x, 0, WATER) for x in range(23, 29)] + [(22, 0, 0x3a), (29, 0, 0x38)],
	# Treasure Beach: east boundary rocks opened to Treasure Strait
	('One-Island-Treasure-Beach', 10): [(8, y, WATER) for y in range(3, 9)] + [(8, 2, 0x38), (8, 9, 0x30)],
	# Four Island: east harbour inlet to Icefall Sound
	('Four-Island-Town', 20): [(x, y, WATER) for y in range(6, 10) for x in range(16, 20)],
	# Water Labyrinth: west end of the bottom corridor to Icefall Sound
	('Five-Island-Water-Labyrinth', 31): [(0, 8, WATER), (0, 7, 0x39)],
	# Memorial Pillar: east reef column opened to Pillar Current
	('Five-Island-Memorial-Pillar', 11): [(10, y, WATER) for y in range(14, 18)],
	# Tanoby Ruins: east reef opened to Tanoby Reach
	('Seven-Island-Tanoby-Ruins', 56): [(55, y, WATER) for y in range(3, 7)],
	# Ruin Valley: south-west water widened toward Tanoby Reach
	('Six-Island-Ruin-Valley', 36): [(0, 21, WATER), (1, 21, WATER)],
}
for (name, w), edits in FIXES.items():
	d = bytearray(open(os.path.join(HERE, 'traced', name + '.ablk'), 'rb').read())
	for x, y, b in edits:
		d[y * w + x] = b
	open(os.path.join(HERE, 'traced', name + '.fix.ablk'), 'wb').write(d)
	print(name, len(edits), 'edits')
