"""v1.0 area `deco_mart` (branch 150): decoration marts and the room PC.

    CE_REPO=<tree> runner.py v10_deco_mart --rom <tree's debug ROM> --jobs 1 [-k name]

Shops: Azalea Lumber Yard (beds), Saffron Game Stop (consoles), Goldenrod Flower Shop (plants).
Each is bought through the real menus; the room PC sets up and puts away through the real menus.
"""
import os

from consts import value
from game import event, mon_read, set_event, species_id
from gb import HERE
from overworld import answer, finish, interact, warp, wait_for
from registry import check, test
from visual import text_rows

S = 'v10_deco_mart'
OUT = os.path.join(HERE, '..', 'v10', 'deco_mart')

SHOPS = {
    'lumber': dict(map='AZALEA_LUMBER_YARD', at=(2, 4), face='up', flags=[
        ('DECO_PINK_BED', 'EVENT_DECO_BED_2', 45500), ('DECO_POLKADOT_BED', 'EVENT_DECO_BED_3', 52000),
        ('DECO_PIKACHU_BED', 'EVENT_DECO_BED_4', 65000)]),
    'gamestop': dict(map='SAFFRON_GAME_STOP', at=(5, 5), face='up', flags=[
        ('DECO_SNES', 'EVENT_DECO_SNES', 7500), ('DECO_N64', 'EVENT_DECO_N64', 10000),
        ('DECO_VIRTUAL_BOY', 'EVENT_DECO_VIRTUAL_BOY', 5000), ('DECO_FAMICOM', 'EVENT_DECO_FAMICOM', 5000)]),
    'fanclub': dict(map='POKEMON_FAN_CLUB', at=(4, 2), face='up', flags=[
        ('DECO_PIKACHU_POSTER', 'EVENT_DECO_POSTER_2', 7500), ('DECO_CLEFAIRY_POSTER', 'EVENT_DECO_POSTER_3', 4000),
        ('DECO_JIGGLYPUFF_POSTER', 'EVENT_DECO_POSTER_4', 5000)]),
    'carpets': dict(map='CELADON_DEPT_STORE_4F', at=(14, 3), face='down', flags=[
        ('DECO_RED_CARPET', 'EVENT_DECO_CARPET_1', 12500), ('DECO_BLUE_CARPET', 'EVENT_DECO_CARPET_2', 12500),
        ('DECO_YELLOW_CARPET', 'EVENT_DECO_CARPET_3', 12500), ('DECO_GREEN_CARPET', 'EVENT_DECO_CARPET_4', 12500)]),
    'flower': dict(map='GOLDENROD_FLOWER_SHOP', at=(3, 4), face='left', flags=[
        ('DECO_MAGNAPLANT', 'EVENT_DECO_PLANT_1', 7000), ('DECO_TROPICPLANT', 'EVENT_DECO_PLANT_2', 8000),
        ('DECO_JUMBOPLANT', 'EVENT_DECO_PLANT_3', 10000)]),
}

DOLL_DAYS = [
    [('PIKACHU', 6000), ('CLEFAIRY', 6000), ('GENGAR', 4500), ('VOLTORB', 3000)],
    [('BULBASAUR', 6000), ('ODDISH', 4500), ('WEEDLE', 3000)],
    [('CHARMANDER', 6000), ('MACHOP', 4500), ('GEODUDE', 3000), ('DIGLETT', 3000)],
    [('SQUIRTLE', 6000), ('STARYU', 4500), ('SHELLDER', 3000)],
    [('SURF_PIKACHU', 6000), ('MAGIKARP', 4500), ('TENTACOOL', 3000)],
    [('BIG_SNORLAX', 10000), ('BIG_ONIX', 10000), ('BIG_LAPRAS', 10000)],
    [('JIGGLYPUFF', 6000), ('POLIWAG', 4500), ('GRIMER', 3000)],
]
DAY_NAMES = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat']


def _doll_flags(day):
    return [('DECO_%s_DOLL' % n, 'EVENT_DECO_%s_DOLL' % ('SURFING_PIKACHU' if n == 'SURF_PIKACHU' else n), p)
            for n, p in DOLL_DAYS[day]]


SHOPS['dolls'] = dict(map='GOLDENROD_DEPT_STORE_ROOF', at=(3, 1), face='up', day=0, flags=_doll_flags(0))

GREET = {'lumber': ('lumber_greeting', 'ILEX'), 'gamestop': ('gamestop_greeting', 'console'),
         'fanclub': ('fanclub_greeting', 'fan'),
         'carpets': ('celadon_carpet_greeting', 'home goods'), 'dolls': ('dollmachine_greeting', 'vending')}
GOODBYE = {'lumber': 'sleep', 'gamestop': 'gaming', 'fanclub': 'welcome', 'carpets': 'shopping', 'dolls': 'every day'}


def _shot(g, name):
    os.makedirs(OUT, exist_ok=True)
    g.render(True)
    g.frames(2)
    g.screenshot(os.path.join(OUT, name + '.png'))


def _set_money(g, m):
    g.write('wMoney', [m >> 16 & 0xff, m >> 8 & 0xff, m & 0xff])


def _money(g):
    return int.from_bytes(bytes(g.read('wMoney', 3)), 'big')


def _bag(g):
    n = g.read('wNumItems')
    return (n, bytes(g.read('wItems', 3 * n + 1)).hex())


def _box(g):
    """The dialogue box text (rows 12+), joined."""
    return ' | '.join(t.strip('|+-· ').strip() for t in text_rows(g)[12:] if t.strip('|+-· '))


def _set_weekday(g, wd):
    cur = g.read('wCurDay') % 7
    g.write('wStartDay', (g.read('wStartDay') + (wd - cur) % 7) & 0xff)
    g.frames(4)
    check(g.read('wCurDay') % 7 == wd, 'weekday did not stick', want=wd, got=g.read('wCurDay') % 7)


def _enter(g, key, money):
    s = SHOPS[key]
    if 'day' in s:
        _set_weekday(g, s['day'])
    warp(g, s['map'], *s['at'])
    for _, flag, _ in s['flags']:
        set_event(g, flag, False)
    _set_money(g, money)
    interact(g, s['face'])
    if key in GREET:
        g.frames(200)
        box = _box(g)
        _shot(g, GREET[key][0])
        check(GREET[key][1] in box, 'greeting text wrong', shop=key, box=box)
        if key == 'dolls':
            g.press('a', hold=4, after=4)
            g.frames(200)
            box = _box(g)
            _shot(g, 'dollmachine_greeting_p2')
            check('crank' in box, 'greeting page 2 wrong', box=box)
    check(wait_for(g, 'ScrollingMenu', key='b', max_presses=80), 'buy menu never opened', shop=key)
    g.frames(30)


def _cursor_to(g, row, want_deco):
    for _ in range(8):
        if g.read('wMenuCursorY') - 1 == row:
            break
        g.press('down', hold=4, after=10)
    g.frames(20)
    check(g.read('wMenuCursorY') - 1 == row and g.read('wMenuSelection') == value(want_deco),
          'cursor not on the wanted row', row=row, sel=g.read('wMenuSelection'), want=value(want_deco))


def _leave(g, key=None):
    g.press('b', hold=4, after=10)
    if key in GOODBYE:
        g.frames(200)
        box = _box(g)
        check(GOODBYE[key] in box, 'goodbye text wrong', shop=key, box=box)
    check(finish(g, 'b', 200), 'did not regain control after leaving the shop')


def _buy(g, key, row, tag, money_check=True, answer_yes=True):
    """Select row, A, handle the confirm. Returns a dict of what was seen."""
    deco, flag, price = SHOPS[key]['flags'][row]
    _cursor_to(g, row, deco)
    r = dict(deco=deco, price=price, money0=_money(g), flag0=event(g, flag), bag0=_bag(g))
    if tag:
        _shot(g, '%s_%s_menu' % (key, tag))
        r['menu'] = [t for t in text_rows(g)[:4]]
    g.press('a', hold=4, after=4)
    hit = g.run_until_any(['YesNoBox', 'JoyWaitAorB'], 200)
    check(hit, 'neither a confirm nor a message', **r)
    if hit == 'YesNoBox':
        r['asked'] = True
        g.frames(30)
        r['confirm'] = _box(g)
        if tag:
            _shot(g, '%s_%s_confirm' % (key, tag))
        answer(g, yes=answer_yes)
    else:
        r['asked'] = False
    pages = []
    for _ in range(8):
        g.frames(200)
        pages.append(_box(g))
        if tag:
            _shot(g, '%s_%s_text_p%d' % (key, tag, len(pages)))
        g.hold('a', True)
        back = g.run_until('ScrollingMenu', 30)
        g.hold('a', False)
        if back:
            break
    else:
        check(False, 'did not return to the buy menu', pages=pages, **r)
    r['text'] = ' // '.join(pages)
    g.frames(30)
    if tag:
        _shot(g, '%s_%s_back_in_menu' % (key, tag))
    r.update(money1=_money(g), flag1=event(g, flag), bag1=_bag(g))
    return r


def _shop_cases(g, key, first_row):
    deco, flag, price = SHOPS[key]['flags'][first_row]
    out = {}
    # 1: buy
    _enter(g, key, 200000)
    _shot(g, '%s_00_buy_menu_with_description' % key)
    r = _buy(g, key, first_row, '01_buy')
    check(r['asked'] and 'costs' in r['confirm'] and str(price) in r['confirm'], 'no confirm text', **r)
    check(not r['flag0'] and r['flag1'], 'flag not set by the purchase', **r)
    check(r['money0'] - r['money1'] == price, 'wrong money taken', **r)
    check(r['bag0'] == r['bag1'], 'bag changed', **r)
    thanks = 'Clunk' if key == 'dolls' else 'Thank you'
    check(thanks in r['text'] and 'room' in r['text'], 'no thanks text', **r)
    out['buy'] = dict(price=price, money=(r['money0'], r['money1']), confirm=r['confirm'], text=r['text'])
    # 2: buy it again: already-owned path (OWNED box is on the menu now)
    r = _buy(g, key, first_row, '02_owned')
    check(not r['asked'], 'asked to buy something already owned', **r)
    check('already have' in r['text'], 'no already-have text', **r)
    check(r['money1'] == r['money0'] and r['flag1'] and r['bag0'] == r['bag1'], 'owned purchase changed state', **r)
    out['owned'] = dict(money=(r['money0'], r['money1']), text=r['text'])
    _leave(g, key)
    # 3: not enough money
    _enter(g, key, price - 1)
    r = _buy(g, key, first_row, '03_poor')
    check(r['asked'], 'poor: no confirm', **r)
    check(not r['flag1'] and r['money1'] == r['money0'] == price - 1 and r['bag0'] == r['bag1'],
          'poor purchase changed state', **r)
    poor = 'Not enough' if key == 'dolls' else 'You can'
    check(poor in r['text'] and (key == 'dolls' or 'afford | that.' in r['text']), 'no poor text', **r)
    out['poor'] = dict(money=(r['money0'], r['money1']), text=r['text'])
    # 3b: exact money works, answering NO changes nothing
    r = _buy(g, key, first_row, None, answer_yes=False)
    check(not r['flag1'] and r['money1'] == r['money0'], 'NO changed state', **r)
    out['no'] = 'ok'
    _leave(g)
    _enter(g, key, price)
    r = _buy(g, key, first_row, None)
    check(r['flag1'] and r['money1'] == 0, 'exact-money purchase failed', **r)
    out['exact'] = 'ok'
    _leave(g)
    return out


@test(S)
def deco_lumber_yard(g):
    """Azalea Lumber Yard: PINK BED then PIKACHU BED (row 3)."""
    out = _shop_cases(g, 'lumber', 0)
    _enter(g, 'lumber', 200000)
    r = _buy(g, 'lumber', 2, '04_pikachu')
    check(r['flag1'] and r['money0'] - r['money1'] == 65000 and r['bag0'] == r['bag1'], 'PIKACHU BED purchase', **r)
    check(not event(g, 'EVENT_DECO_BED_2') and not event(g, 'EVENT_DECO_BED_3'), 'other bed flags set')
    out['pikachu'] = dict(money=(r['money0'], r['money1']), confirm=r['confirm'])
    _leave(g)
    return out


@test(S)
def deco_game_stop(g):
    return _shop_cases(g, 'gamestop', 0)


@test(S)
def deco_fan_club(g):
    return _shop_cases(g, 'fanclub', 0)


@test(S)
def deco_celadon_carpets(g):
    return _shop_cases(g, 'carpets', 0)


@test(S)
def celadon_4f_clerks(g):
    """Both clerks stand behind the counter; the mail clerk still runs the normal mart."""
    warp(g, 'CELADON_DEPT_STORE_4F', 14, 3)
    g.frames(30)
    _shot(g, 'celadon_4f_both_clerks')
    warp(g, 'CELADON_DEPT_STORE_4F', 13, 3)
    interact(g, 'down')
    g.frames(200)
    box = _box(g)
    check('Hello' in box or 'MART' in box or 'help' in box, 'mail clerk greeting missing', box=box)
    rows = ' '.join(text_rows(g))
    check('BUY' in rows and 'SELL' in rows, 'no standard BUY/SELL menu', rows=rows)
    g.press('a', hold=4, after=10)
    g.frames(60)
    rows = ' '.join(text_rows(g))
    check('SURF MAIL' in rows, 'mail clerk does not sell mail', rows=rows)
    return dict(box=box)


def _select_day(day):
    SHOPS['dolls'].update(day=day, flags=_doll_flags(day))


@test(S)
def deco_doll_machine(g):
    """Goldenrod roof machine: stock by weekday, then the full buy cases on Sunday and Friday."""
    out = {}
    for day in range(7):
        _select_day(day)
        _enter(g, 'dolls', 200000)
        want = [value('DECO_%s_DOLL' % n) for n, _ in DOLL_DAYS[day]]
        count = g.read('wCurMartCount')
        items = list(g.read('wCurMartItems', len(want) + 1))
        check(count == len(want) and items == want + [0xff], 'wrong stock', day=day, count=count, items=items)
        _shot(g, 'dollmachine_%s' % DAY_NAMES[day])
        _leave(g, 'dolls')
        out[DAY_NAMES[day]] = count
    for day in (0, 5):
        _select_day(day)
        out['cases_' + DAY_NAMES[day]] = _shop_cases(g, 'dolls', 0)
    _select_day(0)
    return out


@test(S)
def deco_flower_shop(g):
    return _shop_cases(g, 'flower', 0)


# --- room PC --------------------------------------------------------------------------------------
def _pick(g, label, col):
    """Move the cursor to the menu row reading `label` (text from column col) and press A."""
    g.frames(20)
    rows = text_rows(g)
    hit = [i for i, t in enumerate(rows[:15]) if t[col:].split('|')[0].strip(' >') == label]
    for _ in range(4):  # scroll a long menu down until the label shows
        if hit:
            break
        g.press('down', hold=4, after=10)
        g.press('down', hold=4, after=10)
        g.frames(20)
        rows = text_rows(g)
        hit = [i for i, t in enumerate(rows[:15]) if t[col:].split('|')[0].strip(' >') == label]
    check(hit, 'menu entry not on screen', label=label, rows=rows)
    pos = (hit[0] - 2) // 2 + 1
    for _ in range(12):
        if g.read('wMenuCursorY') == pos:
            break
        g.press('down', hold=4, after=10)
    check(g.read('wMenuCursorY') == pos, 'cursor stuck', label=label)
    g.press('a', hold=4, after=10)


def _pc_decoration(g):
    warp(g, 'PLAYERS_HOUSE_2F', 2, 2)
    interact(g, 'up')
    check(wait_for(g, 'DoNthMenu', key='b', max_presses=60), 'PC menu never opened')
    _pick(g, 'DECORATION', 1)
    g.frames(20)


def _pc_item(g, category, entry, slot, want, side=False):
    _pick(g, category, 6)
    _pick(g, entry, 1)
    if side:  # ornaments ask which side; the first option is the right side
        g.frames(200)
        g.press('a', hold=4, after=10)
    for _ in range(80):
        if g.read(slot) == want:
            break
        g.press('b', hold=3, after=8)
    check(g.read(slot) == want, 'slot not updated', slot=slot, got=g.read(slot), want=want)
    g.frames(40)


def _pc_leave(g):
    for _ in range(30):
        if g.run_until('PlayerEvents', 6):
            break
        g.press('b', hold=3, after=8)
    check(finish(g, 'b', 300), 'no control after leaving the PC')
    g.frames(30)


@test(S)
def deco_room_pc(g):
    """Buy a bed, a plant and a console in the three shops, set all three up through the room PC,
    then put the bed away."""
    out = {}
    base_bag = _bag(g)
    for key, row in (('lumber', 0), ('flower', 0), ('gamestop', 0), ('fanclub', 0), ('carpets', 0)):
        _enter(g, key, 200000)
        r = _buy(g, key, row, None)
        check(r['flag1'], 'purchase failed', shop=key, **r)
        _leave(g)
    check(_bag(g) == base_bag, 'bag changed over the five purchases')
    check(event(g, 'EVENT_DECO_BED_2') and event(g, 'EVENT_DECO_PLANT_1') and event(g, 'EVENT_DECO_SNES')
          and event(g, 'EVENT_DECO_POSTER_2') and event(g, 'EVENT_DECO_CARPET_1'),
          'flags missing after buying')
    _select_day(0)
    _enter(g, 'dolls', 200000)
    r = _buy(g, 'dolls', 0, None)
    check(r['flag1'], 'doll purchase failed', **r)
    _leave(g)
    _select_day(5)
    _enter(g, 'dolls', 200000)
    r = _buy(g, 'dolls', 0, None)
    check(r['flag1'], 'big doll purchase failed', **r)
    _leave(g)
    _select_day(0)
    out['bought'] = 'PINK BED, MAGNAPLANT, SUPER NES, PIKACHU POSTER, RED CARPET, PIKACHU DOLL, BIG SNORLAX DOLL'
    warp(g, 'PLAYERS_HOUSE_2F', 2, 2)
    _shot(g, 'room_00_before')
    _pc_decoration(g)
    _shot(g, 'room_01_pc_categories')
    _pc_item(g, 'BED', 'PINK BED', 'wDecoBed', value('DECO_PINK_BED'))
    _pc_item(g, 'PLANT', 'MAGNAPLANT', 'wDecoPlant', value('DECO_MAGNAPLANT'))
    _shot(g, 'room_02_pc_after_plant')
    _pc_item(g, 'GAME CONSOLE', 'SUPER NES', 'wDecoConsole', value('DECO_SNES'))
    _pc_item(g, 'POSTER', 'PIKACHU POSTER', 'wDecoPoster', value('DECO_PIKACHU_POSTER'))
    _pc_item(g, 'CARPET', 'RED CARPET', 'wDecoCarpet', value('DECO_RED_CARPET'))
    _pc_item(g, 'ORNAMENT', 'PIKACHU DOLL', 'wDecoRightOrnament', value('DECO_PIKACHU_DOLL'), side=True)
    _pc_item(g, 'BIG DOLL', 'BIG SNORLAX', 'wDecoBigDoll', value('DECO_BIG_SNORLAX_DOLL'))
    out['slots'] = dict(ornament=g.read('wDecoRightOrnament'), big_doll=g.read('wDecoBigDoll'), bed=g.read('wDecoBed'), plant=g.read('wDecoPlant'), console=g.read('wDecoConsole'),
                        poster=g.read('wDecoPoster'), carpet=g.read('wDecoCarpet'))
    _pc_leave(g)
    _shot(g, 'room_03_bed_plant_console_set_up')
    _shot(g, 'room_05_poster_set_up')
    _shot(g, 'room_06_carpet_set_up')
    _shot(g, 'room_07_dolls_set_up')
    check(g.read('wMapNumber') == value('MAP_PLAYERS_HOUSE_2F'), 'not in the room')
    out['after_reload'] = dict(bed=g.read('wDecoBed'), plant=g.read('wDecoPlant'), console=g.read('wDecoConsole'))
    # put the bed away
    _pc_decoration(g)
    _pc_item(g, 'BED', 'PUT IT AWAY', 'wDecoBed', 0)
    check(g.read('wDecoPlant') == value('DECO_MAGNAPLANT') and g.read('wDecoConsole') == value('DECO_SNES'),
          'put away touched the other slots')
    _pc_leave(g)
    _shot(g, 'room_04_bed_put_away')
    out['bed_put_away'] = dict(bed=g.read('wDecoBed'), plant=g.read('wDecoPlant'), console=g.read('wDecoConsole'))
    check(event(g, 'EVENT_DECO_BED_2'), 'put-away cleared the ownership flag')
    return out


# --- doll collector: Goldenrod roof fisher ---------------------------------------------------------
ALL_DOLLS = [n for day in DOLL_DAYS for n, _ in day]
SURF_SET = ['SURF', 'THUNDERBOLT', 'QUICK_ATTACK', 'THUNDER_WAVE']


def _own_dolls(g, missing=None):
    for n in ALL_DOLLS:
        set_event(g, 'EVENT_DECO_%s_DOLL' % ('SURFING_PIKACHU' if n == 'SURF_PIKACHU' else n), n != missing)
    set_event(g, 'EVENT_GOT_SURF_PIKACHU', False)


def _talk_fisher(g, shot=None):
    """Talk to the roof fisher; decline nicknames. Returns (all text seen, nickname asked)."""
    interact(g, 'left')
    pages, asked = [], False
    for _ in range(200):
        if g.run_until_any(['YesNoBox'], 30):
            asked = True
            answer(g, yes=False)
            continue
        if g.read('wScriptRunning') == 0 and g.read('wMapStatus') == 2:
            break
        box = _box(g)
        if box and (not pages or pages[-1] != box):
            pages.append(box)
            if shot and len(pages) in (1, 2):
                _shot(g, '%s_p%d' % (shot, len(pages)))
        g.press('b', hold=3, after=3)
    check(finish(g, 'b', 100), 'no control after the fisher')
    return ' // '.join(pages), asked


def _expected_pp(g):
    return [g.call('GetMoveAttribute', a=value('MOVE_PP'), hl=mid)['a'] for mid in _move_ids(g)]


def _move_ids(g):
    return [g.call('GetMoveIDFromIndex', hl=value(m))['a'] for m in SURF_SET]


def _check_party_pika(g, slot):
    pika = species_id(g, 'PIKACHU')
    check(g.read('wPartySpecies+%d' % slot) == pika, 'party slot is not PIKACHU', slot=slot)
    check(mon_read(g, slot, 'MON_LEVEL')[0] == 25, 'level is not 25', lv=mon_read(g, slot, 'MON_LEVEL'))
    check(list(mon_read(g, slot, 'MON_MOVES', 4)) == _move_ids(g), 'wrong moves',
          got=list(mon_read(g, slot, 'MON_MOVES', 4)))
    check(list(mon_read(g, slot, 'MON_PP', 4)) == _expected_pp(g), 'wrong PP',
          got=list(mon_read(g, slot, 'MON_PP', 4)), want=_expected_pp(g))


def _box_mon(g, box, slot):
    r = g.call('GetStorageBoxMon', bc=box << 8 | slot)
    return dict(found=not r['zero'], species=g.read('wBufferMonSpecies'), level=g.read('wBufferMonLevel'),
                moves=list(g.read('wBufferMonMoves', 4)), pp=list(g.read('wBufferMonPP', 4)))


def _check_box_pika(g, box, slot):
    m = _box_mon(g, box, slot)
    check(m['found'] and m['species'] == species_id(g, 'PIKACHU'), 'no PIKACHU in the box slot', box=box, slot=slot, **m)
    check(m['level'] == 25, 'box level is not 25', **m)
    check(m['moves'] == _move_ids(g), 'wrong box moves', want=_move_ids(g), **m)
    check(m['pp'] == _expected_pp(g), 'wrong box PP', want=_expected_pp(g), **m)
    return m


def _set_party(g, n):
    g.write('wPartyCount', n)
    g.write('wPartySpecies+%d' % n, 0xff)


def _fill_box(g, box):
    g.call('GetStorageBoxMon', bc=0 << 8 | 1)  # party mon 1 into wBufferMon
    for slot in range(1, 21):
        g.write('wBufferMonBox', box)
        g.write('wBufferMonSlot', slot)
        g.call('UpdateStorageBoxMonFromTemp')
        check(g.call('GetStorageBoxMon', bc=box << 8 | slot)['zero'] is False, 'fill failed', slot=slot)


def _roof(g, missing=None):
    warp(g, 'GOLDENROD_DEPT_STORE_ROOF', 3, 1)
    _own_dolls(g, missing)


@test(S)
def doll_collector_incomplete(g):
    _roof(g, missing='BIG_LAPRAS')
    n = g.read('wPartyCount')
    text, asked = _talk_fisher(g, 'fisher_incomplete')
    check('collect all the' in text and 'dolls' in text and 'Whoa' not in text, 'not the old text', text=text)
    check(not asked and g.read('wPartyCount') == n and not event(g, 'EVENT_GOT_SURF_PIKACHU'),
          'incomplete collection got a reward')
    return dict(text=text)


@test(S)
def doll_collector_party(g):
    _roof(g)
    _set_party(g, 5)
    text, asked = _talk_fisher(g, 'fisher_party')
    check('Whoa' in text and 'received' in text, 'reward text wrong', text=text)
    check(g.read('wPartyCount') == 6 and event(g, 'EVENT_GOT_SURF_PIKACHU'), 'no Pikachu or flag')
    _check_party_pika(g, 5)
    _shot(g, 'fisher_party_after')
    text2, asked2 = _talk_fisher(g, 'fisher_party_again')
    check('loves the water' in text2 and not asked2 and g.read('wPartyCount') == 6, 'second talk wrong', text=text2)
    return dict(text=text, again=text2)


@test(S)
def doll_collector_party_full(g):
    _roof(g)
    check(g.read('wPartyCount') == 6, 'party is not full')
    box = g.read('wCurBox') + 1
    text, asked = _talk_fisher(g, 'fisher_pc')
    check('BILL' in text and event(g, 'EVENT_GOT_SURF_PIKACHU') and g.read('wPartyCount') == 6,
          'not sent to the PC', text=text)
    check(g.read('wBufferMonBox') == box, 'not the active box', box=g.read('wBufferMonBox'), want=box)
    m = _check_box_pika(g, box, g.read('wBufferMonSlot'))
    return dict(text=text, mon=m)


@test(S)
def doll_collector_next_box(g):
    _roof(g)
    box = g.read('wCurBox') + 1
    _fill_box(g, box)
    text, asked = _talk_fisher(g, 'fisher_next_box')
    check('BILL' in text and event(g, 'EVENT_GOT_SURF_PIKACHU'), 'not sent to the PC', text=text)
    check(g.read('wBufferMonBox') != box and g.read('wBufferMonBox') != 0, 'stayed in the full box',
          box=g.read('wBufferMonBox'))
    m = _check_box_pika(g, g.read('wBufferMonBox'), g.read('wBufferMonSlot'))
    return dict(text=text, box=g.read('wBufferMonBox'), mon=m)
