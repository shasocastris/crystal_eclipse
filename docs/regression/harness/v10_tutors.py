"""Goldenrod coin tutor (dex-tiered lessons) and the Route 16 drink tutor, driven through the real menus.

    runner.py v10_tutors --jobs 1
"""
import os

from consts import resolve, value
from game import engine, event, mon_read, mon_write, set_engine, set_event
from gb import HERE
from overworld import answer, in_control, interact, item_qty, set_item, set_key_item, warp
from registry import check, test
from visual import text_rows

S = 'v10_tutors'
OUT = os.path.join(HERE, '..', 'v10', 'tutors')

def _rev(g):
    if not hasattr(g, '_rev'):
        g._rev = {}
        for name, (b, a) in g.syms.items():
            g._rev.setdefault((b if a >= 0x4000 else 0, a), name)
    return g._rev


def text_label(g):
    """At MapTextbox: the label of the text being printed (b = bank, hl = address).
    Copied from v10_story so running this suite doesn't pull in the story tests."""
    b, hl = g.reg('bc') >> 8, g.reg('hl')
    return _rev(g).get((b if hl >= 0x4000 else 0, hl), '%02x:%04x' % (b, hl))


TIER_ITEMS = ['500 COINS', '1000 COINS', '1500 COINS', '2000 COINS']


def _shot(g, name):
    os.makedirs(OUT, exist_ok=True)
    g.render(True)
    g.frames(2)
    g.screenshot(os.path.join(OUT, name + '.png'))
    g.render(False)


def _menu_items(g):
    """Item rows of the topmost text-frame box (columns 1-15), cursor and stray tiles stripped."""
    rows = text_rows(g)
    tops = [i for i, r in enumerate(rows) if r[0] == '+']
    if len(tops) < 2:
        return []
    out = []
    for r in rows[tops[0] + 1:tops[1]]:
        s = ''.join(c for c in r[1:16] if c not in '|>\u00b7').strip()
        if s:
            out.append(s)
    return out


def drive(g, yes=(), menu=(), party=(), shots=None, max_steps=900):
    """B through text; answer yes/no boxes, script menus (row or 'b') and party menus (slot or 'b')
    from the queues. Records text labels and the items of each menu shown."""
    yes, menu, party = list(yes), list(menu), list(party)
    out = {'texts': [], 'menus': [], 'parties': 0}
    labels = ['MapTextbox', 'YesNoBox', 'Script_verticalmenu', 'PartyMenuSelect']
    for _ in range(max_steps):
        hit = g.run_until_any(labels, 6)
        if hit is None and not (g.read('wScriptRunning') == 0 and g.read('wMapStatus') == 2 and in_control(g, 6)):
            g.hold('b', True)
            hit = g.run_until_any(labels, 3)
            g.hold('b', False)
            if hit is None:
                continue
        if hit is None:
            return out
        if hit == 'MapTextbox':
            out['texts'].append(text_label(g))
            g.frames(1)
        elif hit == 'YesNoBox':
            check(yes, 'unexpected yes/no box', texts=out['texts'][-3:])
            answer(g, yes.pop(0))
        elif hit == 'Script_verticalmenu':
            check(menu, 'unexpected menu', texts=out['texts'][-3:])
            g.frames(30)
            out['menus'].append(_menu_items(g))
            if shots:
                _shot(g, shots.pop(0) if isinstance(shots, list) else '%s_%d' % (shots, len(out['menus'])))
            row = menu.pop(0)
            for _ in range(0 if row == 'b' else row):
                g.press('down', hold=4, after=8)
            key = 'b' if row == 'b' else 'a'
            g.hold(key, True)
            h = g.run_until_any(['MapTextbox'], 5)
            g.hold(key, False)
            if h:
                out['texts'].append(text_label(g))
                g.frames(1)
        elif hit == 'PartyMenuSelect':
            check(party, 'unexpected party menu', texts=out['texts'][-3:])
            out['parties'] += 1
            slot = party.pop(0)
            g.frames(20)
            if slot == 'b':
                g.press('b', hold=4, after=20)
            else:
                g.write('wMenuCursorY', slot + 1)
                g.press('a', hold=4, after=20)
    raise AssertionError('script never handed back control: %s' % out['texts'][-4:])


def _moves(g, slot):
    out = []
    for mid in mon_read(g, slot, 'MON_MOVES', 4):
        out.append(g.call('GetMoveIndexFromID', a=mid)['hl'] if mid else 0)
    return out


def _free_slots(g, slot):
    """Keep only the first move so a lesson needs no forget prompt."""
    m = mon_read(g, slot, 'MON_MOVES', 4)
    mon_write(g, slot, 'MON_MOVES', [m[0], 0, 0, 0])


def _set_caught(g, n):
    start = g.syms['wPokedexCaught'][1]
    size = g.syms['wEndPokedexCaught'][1] - start
    bits = [0] * size
    for i in range(n):
        bits[i // 8] |= 1 << (i % 8)
    g.write('wPokedexCaught', bits)


def _goldenrod(g, caught, coins):
    def before(g):
        set_event(g, 'EVENT_DEFEATED_RUINS_OF_ALPH_ROCKETS')
        set_engine(g, 'ENGINE_DAILY_MOVE_TUTOR', False)
        set_key_item(g, 'COIN_CASE')
        g.write('wCoins', [coins >> 8, coins & 0xff])
        _set_caught(g, caught)
    warp(g, 'GOLDENROD_CITY', 12, 23, before=before)
    interact(g, 'up')


GOLD = 'GoldenrodCityMoveTutor'


@test(S)
def goldenrod_too_few_pokemon(g):
    """24 caught: he turns you away and names 25."""
    _goldenrod(g, 24, 9999)
    out = drive(g, yes=[True])
    check(GOLD + 'NeedMorePokemonText' in out['texts'], 'no need-more text', **out)
    check(not out['menus'], 'menu shown below 25', **out)
    return out


@test(S)
def goldenrod_tier_thresholds(g):
    """Each caught count shows its unlocked lessons, plus the next-threshold hint below 100."""
    base = g.state()
    want = {25: (1, 'Catch50'), 49: (1, 'Catch50'), 50: (2, 'Catch75'), 74: (2, 'Catch75'),
            75: (3, 'Catch100'), 99: (3, 'Catch100'), 100: (4, None), 255: (4, None)}
    res = {}
    for n, (tiers, hint) in want.items():
        g.load(base)
        _goldenrod(g, n, 9999)
        out = drive(g, yes=[True], menu=['b'], shots=['lessons_%d' % n] if n in (25, 50, 75, 100) else None)
        res[n] = dict(menu=out['menus'], texts=out['texts'])
        check(out['menus'] and out['menus'][0] == TIER_ITEMS[:tiers] + ['CANCEL'], 'wrong lessons',
              caught=n, got=out['menus'])
        hints = [t for t in out['texts'] if 'Catch' in t]
        check(hints == ([GOLD + hint + 'Text'] if hint else []), 'wrong hint', caught=n, got=hints)
        check(GOLD + 'AwwButTheyreAmazingText' in out['texts'], 'cancel text missing', caught=n, **out)
    return res


@test(S)
def goldenrod_move_menus(g):
    """Each lesson lists its moves (5-row menus fit above the text box)."""
    base = g.state()
    want = [['PAY DAY', 'TELEPORT', 'NOURISHMENT', 'BUBBLEBEAM', 'CANCEL'],
            ['SEISMIC TOSS', 'COUNTER', 'MIMIC', 'REFLECT', 'CANCEL'],
            ['BODY SLAM', 'SUBSTITUTE', 'TRI ATTACK', 'MEGA PUNCH', 'CANCEL'],
            ['SWORDS DANCE', 'DOUBLE-EDGE', 'MEGA KICK', 'CANCEL']]
    res = []
    for tier, items in enumerate(want):
        g.load(base)
        _goldenrod(g, 100, 9999)
        out = drive(g, yes=[True], menu=[tier, 'b'], shots=['lesson_%d' % tier, 'moves_%d' % tier])
        res.append(out['menus'])
        check(len(out['menus']) == 2 and out['menus'][1] == items, 'wrong move menu', tier=tier, got=out['menus'])
        check(GOLD + 'BButText' in out['texts'], 'cancel text missing', tier=tier, **out)
    check(engine(g, 'ENGINE_DAILY_MOVE_TUTOR') == 0, 'daily flag set without a lesson')
    return res


@test(S)
def goldenrod_teach_top_lesson(g):
    """100 caught, 2500 coins: SWORDS DANCE to Mew costs 2000, then he heads inside for the day."""
    _free_slots(g, 1)
    _goldenrod(g, 100, 2500)
    out = drive(g, yes=[True, True], menu=[3, 0], party=[1])
    out['moves'] = [hex(m) for m in _moves(g, 1)]
    out['coins'] = g.read16('wCoins')
    check(value('SWORDS_DANCE') in _moves(g, 1), 'Mew did not learn SWORDS DANCE', **out)
    check(out['coins'] == 500, 'wrong price', **out)
    check(engine(g, 'ENGINE_DAILY_MOVE_TUTOR'), 'daily flag not set', **out)
    check(GOLD + 'Ask2000CoinsText' in out['texts'], 'no 2000-coin prompt', **out)
    check(GOLD + 'FarewellKidText' in out['texts'], 'no farewell', **out)
    return out


@test(S)
def goldenrod_teach_lowest_lesson(g):
    """30 caught, 600 coins: PAY DAY to Mewtwo costs 500."""
    _free_slots(g, 0)
    _goldenrod(g, 30, 600)
    out = drive(g, yes=[True, True], menu=[0, 0], party=[0])
    out['coins'] = g.read16('wCoins')
    check(value('PAY_DAY') in _moves(g, 0), 'Mewtwo did not learn PAY DAY', **out)
    check(out['coins'] == 100, 'wrong price', **out)
    return out


@test(S)
def goldenrod_teach_bubblebeam(g):
    """30 caught, 600 coins: BUBBLEBEAM (4th 500-coin move) to Mewtwo costs 500."""
    _free_slots(g, 0)
    _goldenrod(g, 30, 600)
    out = drive(g, yes=[True, True], menu=[0, 3], party=[0])
    out['coins'] = g.read16('wCoins')
    check(value('BUBBLEBEAM') in _moves(g, 0), 'Mewtwo did not learn BUBBLEBEAM', **out)
    check(out['coins'] == 100, 'wrong price', **out)
    check(engine(g, 'ENGINE_DAILY_MOVE_TUTOR'), 'daily flag not set', **out)
    return out


@test(S)
def goldenrod_decline_price(g):
    """NO at the price ends the script with no lesson and no charge."""
    _free_slots(g, 0)
    before = _moves(g, 0)
    _goldenrod(g, 100, 3000)
    out = drive(g, yes=[True, False], menu=[1, 0])
    out['coins'] = g.read16('wCoins')
    check(out['parties'] == 0, 'party menu opened after NO', **out)
    check(_moves(g, 0) == before, 'moves changed', **out)
    check(out['coins'] == 3000, 'coins taken', **out)
    check(GOLD + 'HmTooBadText' in out['texts'], 'no too-bad text', **out)
    check(not engine(g, 'ENGINE_DAILY_MOVE_TUTOR'), 'daily flag set', **out)
    return out


@test(S)
def goldenrod_too_poor(g):
    """499 coins for a 500 lesson: refused, nothing taken, script ends."""
    _goldenrod(g, 30, 499)
    out = drive(g, yes=[True, True], menu=[0, 1])
    out['coins'] = g.read16('wCoins')
    check(out['parties'] == 0, 'party menu opened while broke', **out)
    check(out['coins'] == 499, 'coins changed', **out)
    check(GOLD + 'YouDontHaveEnoughCoinsText' in out['texts'], 'no not-enough text', **out)
    return out


@test(S)
def goldenrod_cancel_party(g):
    """B at the party menu: no charge, no daily flag."""
    _goldenrod(g, 100, 3000)
    out = drive(g, yes=[True, True], menu=[2, 0], party=['b'])
    out['coins'] = g.read16('wCoins')
    check(out['coins'] == 3000, 'charged for a cancelled lesson', **out)
    check(not engine(g, 'ENGINE_DAILY_MOVE_TUTOR'), 'daily flag set', **out)
    check(GOLD + 'BButText' in out['texts'], 'no b-but text', **out)
    return out


# --- where he stands ------------------------------------------------------------------------
PERIODS = ['MORN', 'DAY', 'NITE', 'EVE']  # wTimeOfDay order (MORN_F..EVE_F)


def _objects(g):
    v = resolve('OBJECT_LENGTH', 'OBJECT_SPRITE', 'OBJECT_MAP_X', 'OBJECT_MAP_Y', 'NUM_OBJECT_STRUCTS')
    out = []
    for i in range(1, v['NUM_OBJECT_STRUCTS']):
        b = i * v['OBJECT_LENGTH']
        spr = g.read('wObjectStructs+%d' % (b + v['OBJECT_SPRITE']))
        if spr:
            out.append((spr, g.read('wObjectStructs+%d' % (b + v['OBJECT_MAP_X'])) - 4,
                        g.read('wObjectStructs+%d' % (b + v['OBJECT_MAP_Y'])) - 4))
    return out


def _tutor_at(g, x, y):
    return (value('SPRITE_POKEFAN_M'), x, y) in _objects(g)


def _where(g, setup):
    """(outside, inside): is the tutor standing outside the Game Corner, and inside it?"""
    warp(g, 'GOLDENROD_CITY', 12, 24, before=setup)
    outside = _tutor_at(g, 12, 22)
    warp(g, 'GOLDENROD_GAME_CORNER', 16, 12, before=setup)
    inside = _tutor_at(g, 17, 10)
    return outside, inside


def _flags(tower=True, case=True, daily=False, left=None):
    def setup(g):
        set_event(g, 'EVENT_DEFEATED_RUINS_OF_ALPH_ROCKETS', tower)
        set_key_item(g, 'COIN_CASE', case)
        set_engine(g, 'ENGINE_DAILY_MOVE_TUTOR', daily)
        for p in PERIODS:
            set_event(g, 'EVENT_GOLDENROD_MOVE_TUTOR_LEFT_' + p, p == left)
    return setup


@test(S)
def goldenrod_tutor_placement(g):
    """He is in exactly one place: outside whenever you have a COIN CASE (the Radio Tower doesn't
    matter), unless he went in after a lesson during the current time of day."""
    base = g.state()
    now = PERIODS[g.read('wTimeOfDay')]
    other = PERIODS[(PERIODS.index(now) + 1) % 4]
    cases = {
        'before_radio_tower': (_flags(tower=False), (True, False)),
        'no_coin_case': (_flags(case=False), (False, True)),
        'ready': (_flags(), (True, False)),
        'left_this_period': (_flags(daily=True, left=now), (False, True)),
        'left_other_period': (_flags(daily=True, left=other), (True, False)),
        'day_rolled_over': (_flags(daily=False, left=now), (True, False)),
    }
    res = {'now': now}
    for name, (setup, want) in cases.items():
        g.load(base)
        got = _where(g, setup)
        res[name] = got
        check(got == want, 'tutor in the wrong place', case=name, now=now, got=got, want=want)
    return res


@test(S)
def goldenrod_lesson_sends_him_inside(g):
    """A lesson records the current time of day; re-entering, he is inside, not outside."""
    _free_slots(g, 1)
    _goldenrod(g, 100, 2500)
    drive(g, yes=[True, True], menu=[3, 0], party=[1])
    now = PERIODS[g.read('wTimeOfDay')]
    flags = {p: event(g, 'EVENT_GOLDENROD_MOVE_TUTOR_LEFT_' + p) for p in PERIODS}
    check(flags == {p: p == now for p in PERIODS}, 'wrong time-of-day flags', now=now, flags=flags)
    warp(g, 'GOLDENROD_CITY', 12, 24)
    outside = _tutor_at(g, 12, 22)
    warp(g, 'GOLDENROD_GAME_CORNER', 16, 12)
    inside = _tutor_at(g, 17, 10)
    check((outside, inside) == (False, True), 'tutor not inside after a lesson', outside=outside, inside=inside)
    return dict(now=now, flags=flags, outside=outside, inside=inside)


# --- Route 16 drink tutor ----------------------------------------------------------------
DRINKS = [('FRESH_WATER', 'THUNDERBOLT', 2), ('SODA_POP', 'FLAMETHROWER', 0),
          ('LEMONADE', 'ROCK_SLIDE', 4), ('BERRY_JUICE', 'ICE_BEAM', 2)]


def _drink_tutor(g, drink):
    set_event(g, 'EVENT_VIRIDIAN_TRAINER_HOUSE_CLEARED', False)  # no longer a gate
    for d, _, _ in DRINKS:
        set_item(g, d, 0)
    set_item(g, drink, 2)
    warp(g, 'ROUTE_16_FUCHSIA_SPEECH_HOUSE', 3, 4)
    interact(g, 'left')


@test(S)
def drink_tutor_moves(g):
    """Each drink teaches its one move and is used up only on success."""
    base = g.state()
    res = {}
    for row, (drink, move, slot) in enumerate(DRINKS):
        g.load(base)
        _free_slots(g, slot)
        _drink_tutor(g, drink)
        out = drive(g, menu=[row], party=[slot], shots=['drinks'] if row == 0 else None)
        out['moves'] = [hex(m) for m in _moves(g, slot)]
        out['left'] = item_qty(g, drink)
        res[drink] = out
        check(out['menus'][0] == ['FRESH WATER', 'SODA POP', 'LEMONADE', 'BERRY JUICE', 'CANCEL'],
              'wrong drink menu', got=out['menus'])
        check(value(move) in _moves(g, slot), 'move not learned', drink=drink, **out)
        check(out['left'] == 1, 'drink not used once', drink=drink, **out)
        check(len(out['menus']) == 1, 'unexpected second menu', drink=drink, **out)
    return res


@test(S)
def drink_tutor_incompatible_keeps_drink(g):
    """Ursaluna can't learn THUNDERBOLT: the party menu says so, B backs out, the water stays."""
    _drink_tutor(g, 'FRESH_WATER')
    out = drive(g, menu=[0], party=[4, 'b'])
    out['left'] = item_qty(g, 'FRESH_WATER')
    check(out['parties'] == 2, 'party menu did not reopen after the refusal', **out)
    check(out['left'] == 2, 'drink used without a lesson', **out)
    check('RetiredChampionIncompatibleText' in out['texts'], 'no come-back text', **out)
    return out


@test(S)
def viridian_poke_flute(g):
    """The POKé FLUTE Super Nerd now lives in the Viridian house: YES gives the flute, then the
    explanation; talking again skips to the explanation."""
    set_event(g, 'EVENT_GOT_POKE_FLUTE', False)
    warp(g, 'VIRIDIAN_RETIRED_CHAMPION_HOUSE', 2, 4)
    interact(g, 'up')
    out = drive(g, yes=[True])
    check(event(g, 'EVENT_GOT_POKE_FLUTE'), 'flute event not set', **out)
    check('PokeFluteNerdMtSilverText' in out['texts'] and 'PokeFluteExplanationText' in out['texts'],
          'flute texts missing', **out)
    interact(g, 'up')
    again = drive(g)
    check(again['texts'] == ['PokeFluteExplanationText'], 'second talk not just the explanation', **again)
    return dict(first=out, again=again)
