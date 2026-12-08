"""Winter tileset checks (docs/seasonal_tilesets_plan.md). At each checkpoint the live VRAM tiles
and decompressed blocks must equal the files the season should show: gfx/tilesets/winter/ and
data/tilesets/winter/ on outdoor winter maps, the summer files otherwise."""
import os
import subprocess
import tempfile

from consts import resolve
from gb import REPO
from overworld import in_control
from registry import check, test
from suite_weather import settle, warp
from v10_overworld import wild_battle

SUMMER, WINTER = 1, 3
TS = {  # wMapTileset -> (blocks, graphics)
    1: ('johto', 'johto'), 2: ('johto_modern', 'johto_modern'), 3: ('kanto', 'kanto'),
    4: ('battle_tower_outside', 'johto_modern'), 25: ('park', 'park')}
ROOFED = {1, 2, 4}  # LoadMapGroupRoof writes vTiles2 $0a-$12 on these
# Slots the tile animations rewrite (flower, water, whirlpool, ScrollTileDown, fountain).
ANIM = {1: {0x03, 0x14, 0x32, 0x33, 0x42, 0x43, 0x77}, 2: {0x03, 0x14}, 3: {0x03, 0x14},
        4: set(), 25: {0x03, 0x14, 0x5f}}
TILE = 16
_png = {}


def png_tiles(path):
    if path not in _png:
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, 't.2bpp')
            subprocess.run(['rgbgfx', '--colors', 'dmg', '-o', out, path], check=True)
            data = open(out, 'rb').read()
        _png[path] = [data[i:i + TILE] for i in range(0, len(data), TILE)]
    return _png[path]


def live_tiles(g):
    """384 tiles in tileset png order: vTiles2, vTiles5, vTiles4."""
    b0, b1 = g.read_vram(0, 0x9000, 0x800), g.read_vram(1, 0x8800, 0x1000)
    return ([b0[i:i + TILE] for i in range(0, 0x800, TILE)]
            + [b1[0x800 + i:0x800 + i + TILE] for i in range(0, 0x800, TILE)]
            + [b1[i:i + TILE] for i in range(0, 0x800, TILE)])


def where(g):
    return (g.read('wMapGroup'), g.read('wMapNumber'), g.read('wXCoord'), g.read('wYCoord'))


def map_of(name):
    v = resolve('GROUP_' + name, 'MAP_' + name)
    return (v['GROUP_' + name], v['MAP_' + name])


def match(g, tag, winter):
    """Live tiles and blocks vs the files for this season; screenshot as `tag`.
    The player stands still while the deferred tileset load of a connection finishes."""
    for _ in range(120):
        if not g.read('wPendingOverworldGraphics'):
            break
        g.frames(1)
    check(not g.read('wPendingOverworldGraphics'), 'deferred tileset load never finished standing still',
          tag=tag, step_direction=g.read('wPlayerStepDirection'))
    ts = g.read('wMapTileset')
    blocks, gfx = TS[ts]
    folder = 'winter/' if winter else ''
    png = png_tiles(f'{REPO}/gfx/tilesets/{folder}{gfx}.png')
    live = live_tiles(g)
    snow = open(f'{REPO}/gfx/tilesets/roofs/snow.2bpp', 'rb').read()
    bad = []
    for i, t in enumerate(png):
        if i in ANIM[ts]:
            continue
        if ts in ROOFED and 0x0a <= i <= 0x12:
            if winter and live[i] != snow[(i - 0x0a) * TILE:(i - 0x09) * TILE]:
                bad.append(hex(i))
            continue
        if live[i] != t:
            bad.append(hex(i))
    meta = open(f'{REPO}/data/tilesets/{folder}{blocks}_metatiles.bin', 'rb').read()
    attr = open(f'{REPO}/data/tilesets/{folder}{blocks}_attributes.bin', 'rb').read()
    mb = sum(a != b for a, b in zip(g.read('wDecompressedMetatiles', len(meta)), meta))
    ab = sum(a != b for a, b in zip(g.read('wDecompressedAttributes', len(attr)), attr))
    if getattr(g, 'shots', None):
        g.screenshot(os.path.join(g.shots, f'winter_tilesets.{tag}.png'))
    check(not bad and not mb and not ab, 'VRAM/blocks differ from the %s files' % ('winter' if winter else 'summer'),
          tag=tag, map=where(g), tileset=ts, tiles=bad, meta_bytes=mb, attr_bytes=ab)
    return tag


def walk(g, key, steps=120):
    start = where(g)[:2]
    g.hold(key)
    for _ in range(steps):
        g.frames(4)
        if where(g)[:2] != start:
            break
    g.hold(key, False)
    settle(g)
    return where(g)[:2]


@test('winter_tilesets')
def arrival_per_tileset(g):
    """Warp in winter to one map per outdoor tileset (Silver Cave Outside too)."""
    g.render(True)
    base = g.state()
    done = []
    for name, x, y in (('VIOLET_CITY', 23, 8), ('GOLDENROD_CITY', 10, 10), ('CELADON_CITY', 10, 10),
                       ('NATIONAL_PARK', 10, 10), ('BATTLE_TOWER_OUTSIDE', 8, 10),
                       ('SILVER_CAVE_OUTSIDE', 10, 10)):
        g.load(base)
        warp(g, name, x, y, weather='none', season=WINTER)
        done.append(match(g, name.lower(), winter=g.read('wEnvironment') in (1, 2)))  # TOWN, ROUTE
    return done


@test('winter_tilesets')
def season_change_over_connection(g):
    """The season flips while on Violet; DeferredLoadMapGraphics must load the other variant on Route 32."""
    g.render(True)
    warp(g, 'VIOLET_CITY', 14, 34, weather='none', season=SUMMER)
    g.write('wSeason', WINTER)
    check(walk(g, 'down') == map_of('ROUTE_32'), 'did not cross to Route 32', at=where(g))
    match(g, 'connection_to_winter', winter=True)
    g.write('wSeason', SUMMER)
    check(walk(g, 'up') == map_of('VIOLET_CITY'), 'did not cross back to Violet', at=where(g))
    match(g, 'connection_back_to_summer', winter=False)


@test('winter_tilesets')
def tileset_change_over_connection(g):
    """Goldenrod (Johto Modern) -> Route 35 (Johto), then stand still: the deferred load must finish."""
    g.render(True)
    warp(g, 'GOLDENROD_CITY', 14, 2, weather='none', season=SUMMER)
    check(walk(g, 'up') == map_of('ROUTE_35'), 'did not cross to Route 35', at=where(g))
    match(g, 'goldenrod_to_route_35', winter=False)


@test('winter_tilesets')
def battle_and_start_menu(g):
    g.render(True)
    warp(g, 'VIOLET_CITY', 23, 8, weather='none', season=WINTER)
    wild_battle(g)
    g.frames(30)
    match(g, 'after_wild_battle', winter=True)
    g.press('start', after=40)
    g.press('b', after=60)
    g.frames(30)
    match(g, 'after_start_menu', winter=True)


@test('winter_tilesets')
def sprout_tower_door(g):
    g.render(True)
    warp(g, 'VIOLET_CITY', 23, 7, weather='none', season=WINTER)
    check(walk(g, 'up') == map_of('SPROUT_TOWER_1F'), 'did not enter Sprout Tower', at=where(g))
    check(walk(g, 'down') == map_of('VIOLET_CITY'), 'did not come back out', at=where(g))
    g.frames(30)
    match(g, 'after_door', winter=True)


@test('winter_tilesets')
def bills_pc(g):
    g.render(True)
    warp(g, 'VIOLET_CITY', 23, 8, weather='none', season=WINTER)
    g.frames(60)
    check(g.run_until('PlayerEvents', 60), 'not at PlayerEvents')
    b, a = g.addr('PCScript')
    g.write('wMapReentryScriptBank', b)
    g.write('wMapReentryScriptAddress', [a & 0xff, a >> 8])
    g.write('wMapReentryScriptQueueFlag', 1)
    g.frames(60)
    for _ in range(3):
        g.press('a', after=40)
    for _ in range(3):
        g.press('a', after=60)
    for _ in range(4):
        g.press('a', after=90)
        g.frames(60)
    for _ in range(12):
        g.press('b', after=60)
        if in_control(g, 20):
            break
    g.frames(60)
    match(g, 'after_bills_pc', winter=True)


@test('winter_tilesets')
def orange_stays_summer(g):
    """Winter Violet -> Valencia Island: same tileset, but the Orange Islands are tropical."""
    g.render(True)
    warp(g, 'VIOLET_CITY', 23, 8, weather='none', season=WINTER)
    match(g, 'violet_before_valencia', winter=True)
    warp(g, 'VALENCIA_ISLAND', 10, 10, weather='none')
    match(g, 'valencia_in_winter', winter=False)
