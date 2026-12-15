"""Mom's phone gifts (item-only records), driven through MomTriesToBuySomething.

    runner.py v10_mom_items --jobs 1
"""
from consts import value
from overworld import settle, warp
from registry import check, test

S = 'v10_mom_items'


def _money(g, m):
    g.write('wMomsMoney', [m >> 16 & 0xff, m >> 8 & 0xff, m & 0xff])


def _balance(g):
    return int.from_bytes(bytes(g.read('wMomsMoney', 3)), 'big')


def _pc(g):
    n = g.read('wNumPCItems')
    raw = g.read('wPCItems', n * 3)
    return [(raw[3 * i] << 8 | raw[3 * i + 1], raw[3 * i + 2]) for i in range(n)]


def _case(g, which, money, item, cost):
    warp(g, 'ROUTE_34', 11, 14)
    g.write('wNumPCItems', 0)
    g.write('wPCItems', 0xff)
    g.write('wMomSavingMoney', 1 << 7 | 1 << 2)
    _money(g, money)
    g.write('wWhichMomItem', which)
    r = g.call('MomTriesToBuySomething')
    check(r['carry'], 'Mom did not call', which=which)
    check(g.run_until('MomBuysItem_DeductFunds', 600), 'Mom script never ran', which=which)
    settle(g, 1800)
    check((value(item), 1) in _pc(g), 'item not in the PC', pc=_pc(g), want=item)
    check(_balance(g) == money - cost, 'wrong balance', got=_balance(g), want=money - cost)
    check(g.read('wWhichMomItem') == which + 1, 'index not advanced', got=g.read('wWhichMomItem'))


def _setup(g, which, money, trigger=23000):
    warp(g, 'ROUTE_34', 11, 14)
    g.write('wNumPCItems', 0)
    g.write('wPCItems', 0xff)
    g.write('wMomSavingMoney', 1 << 7 | 1 << 2)
    _money(g, money)
    g.write('wWhichMomItem', which)
    g.write('wMomItemTriggerBalance', [trigger >> 16 & 0xff, trigger >> 8 & 0xff, trigger & 0xff])


def _trigger(g):
    return int.from_bytes(bytes(g.read('wMomItemTriggerBalance', 3)), 'big')


FILLERS = ['HP_UP', 'PROTEIN', 'IRON', 'CARBOS', 'CALCIUM', 'ZINC']


@test(S)
def first_item(g):
    _case(g, 0, 1000, 'SUPER_POTION', 600)


@test(S)
def last_item(g):
    _setup(g, 29, 231350)
    r = g.call('MomTriesToBuySomething')
    check(r['carry'], 'Mom did not call')
    check(g.run_until('MomBuysItem_DeductFunds', 600), 'Mom script never ran')
    settle(g, 1800)
    check(_pc(g) == [(value('RARE_CANDY'), 1)], 'not the rare candy', pc=_pc(g))
    check(_balance(g) == 231350 - 4300, 'wrong balance', got=_balance(g))
    check(g.read('wWhichMomItem') == 30, 'index not advanced', got=g.read('wWhichMomItem'))
    check(_trigger(g) == 231350 - 4300 + 23000, 'trigger not set', got=_trigger(g))


@test(S)
def filler_pass(g):
    _setup(g, 30, 24000)
    r = g.call('MomTriesToBuySomething')
    check(r['carry'], 'Mom did not call')
    check(g.run_until('MomBuysItem_DeductFunds', 600), 'Mom script never ran')
    settle(g, 1800)
    pc = _pc(g)
    got = [n for n in FILLERS if (value(n), 1) in pc]
    check(len(pc) == 1 and len(got) == 1, 'expected one vitamin', pc=pc)
    check(_balance(g) == 24000 - 8800, 'wrong balance', got=_balance(g))
    check(_trigger(g) == 46000, 'trigger not advanced', got=_trigger(g))
    check(g.read('wWhichMomItem') == 30, 'index changed', got=g.read('wWhichMomItem'))


@test(S)
def filler_below(g):
    _setup(g, 30, 22999)
    r = g.call('MomTriesToBuySomething')
    check(not r['carry'], 'Mom called below the trigger')
    check(_balance(g) == 22999, 'balance changed', got=_balance(g))
    check(_trigger(g) == 23000, 'trigger changed', got=_trigger(g))
    check(_pc(g) == [], 'item given', pc=_pc(g))


@test(S)
def no_filler_during_list(g):
    _setup(g, 5, 11000, trigger=5000)
    r = g.call('MomTriesToBuySomething')
    check(not r['carry'], 'Mom called during the list')
    check(_balance(g) == 11000, 'balance changed', got=_balance(g))
    check(_trigger(g) == 5000, 'trigger changed', got=_trigger(g))
    check(g.read('wWhichMomItem') == 5, 'index changed', got=g.read('wWhichMomItem'))
    check(_pc(g) == [], 'item given', pc=_pc(g))
