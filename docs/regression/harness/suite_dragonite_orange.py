"""DRAGONITE_ORANGE (branch 138): Dragon/Fairy Dragonite from a Dragonair that levels in the Orange Islands."""
from battle import set_party_mon
from consts import value
from game import species_index
from overworld import finish, party_moves, warp
from registry import check, test
from suite_evolve_location import SLOT, _evo_target, _start_call

FORMS = ('DRAGONITE', 'DRAGONITE_KANTO', 'DRAGONITE_ORANGE')


def _name(idx):
    return idx if idx is None else next((n for n in FORMS if value(n) == idx), hex(idx))


@test('dragonite_orange')
def dragonair_by_region(g):
    """Lv55 Dragonair: Orange -> DRAGONITE_ORANGE, Kanto -> DRAGONITE_KANTO, Johto -> DRAGONITE; Lv54 nothing."""
    seen = {}
    for level, cases in ((55, (('ORANGE_REGION', 'DRAGONITE_ORANGE'), ('KANTO_REGION', 'DRAGONITE_KANTO'),
                               ('JOHTO_REGION', 'DRAGONITE'))),
                         (54, (('ORANGE_REGION', None), ('KANTO_REGION', None), ('JOHTO_REGION', None)))):
        set_party_mon(g, SLOT, species='DRAGONAIR', level=level, happiness=0)
        base = g.state()
        for region, want in cases:
            g.load(base)
            g.write('wCurRegion', value(region))
            got = _name(_evo_target(g))
            seen['L%d/%s' % (level, region)] = got
            check(got == want, 'wrong evolution', level=level, region=region, want=want, got=got)
    return seen


@test('dragonite_orange')
def orange_end_to_end(g):
    """Warp onto Shamouti Island and evolve: Dragon/Fairy, learns MOONBLAST, marks only its own form caught."""
    set_party_mon(g, SLOT, species='DRAGONAIR', level=55, happiness=0, moves=('WRAP', 'LEER'))
    warp(g, 'SHAMOUTI_ISLAND', 22, 14)
    check(g.read('wCurRegion') == value('ORANGE_REGION'), 'Shamouti is not ORANGE_REGION',
          got=g.read('wCurRegion'))

    def caught(form):
        return not g.call('CheckCaughtFormIndex', de=value(form))['zero']

    before = {f: caught(f) for f in FORMS}
    g.write('wCurPartyMon', SLOT)
    g.write('wForceEvolution', 0)
    _start_call(g, 'EvolvePokemon')
    check(finish(g, 'a', 600), 'never regained control after evolving')
    got = species_index(g, SLOT)
    check(got == value('DRAGONITE_ORANGE'), 'wrong species after the scene', got=_name(got))
    moves = party_moves(g, SLOT)
    check(value('MOONBLAST') in moves, 'MOONBLAST not learned on evolving', moves=moves)
    check(value('WING_ATTACK') not in moves, 'learned Wing Attack', moves=moves)

    g.write('wCurSpecies', g.read('wPartySpecies+%d' % SLOT))
    g.call('GetBaseData')
    types = (g.read('wBaseType1'), g.read('wBaseType2'))
    check(types == (value('DRAGON'), value('FAIRY')), 'wrong types', types=types)

    after = {f: caught(f) for f in FORMS}
    check(after['DRAGONITE_ORANGE'], 'Orange form not marked caught', before=before, after=after)
    check(after['DRAGONITE_KANTO'] == before['DRAGONITE_KANTO'], 'Kanto form flag changed',
          before=before, after=after)
    check(after['DRAGONITE'] == before['DRAGONITE'], 'base form flag changed', before=before, after=after)
    shared = not g.call('CheckCaughtMonIndex', de=value('DRAGONITE'))['zero']
    check(shared, 'shared Dragonite dex bit not set')
    return {'moves': moves, 'types': types, 'before': before, 'after': after}


@test('dragonite_orange')
def nth_variant(g):
    """Pokedex_GetNthVariant walks every variant of a base, then reports none."""
    cases = [('DRAGONITE', 1, 'DRAGONITE_KANTO'), ('DRAGONITE', 2, 'DRAGONITE_ORANGE'), ('DRAGONITE', 3, None),
             ('CORSOLA', 1, 'CORSOLA_KANTO'), ('CORSOLA', 2, None), ('PIKACHU', 1, None),
             ('RAICHU', 1, 'RAICHU_ORANGE'), ('WEEZING', 1, 'WEEZING_KANTO'), ('WEEZING', 2, None)]
    out = {}
    for base, n, want in cases:
        r = g.call('Pokedex_GetNthVariant', a=n, de=value(base), bc=0x1234)
        got = r['de'] if r['carry'] else None
        out['%s/%d' % (base, n)] = hex(got) if got else None
        check(got == (value(want) if want else None), 'wrong nth variant', base=base, n=n, want=want,
              got=hex(r['de']), carry=r['carry'])
        if not r['carry']:
            check(r['de'] == value(base), 'de changed on a miss', base=base, n=n, de=hex(r['de']))
        check(r['bc'] == 0x1234, 'bc clobbered', base=base, n=n, bc=hex(r['bc']))
    return out


@test('dragonite_orange')
def dex_form_cycle(g):
    """With DRAGONITE under the dex cursor, START's toggle steps base -> Kanto -> Orange -> base."""
    g.write('wDexListingScrollOffset', 0)
    g.write('wDexListingScrollOffset+1', 0)
    g.write('wDexListingCursor', 0)
    g.write('wPokedexOrder', value('DRAGONITE') & 0xff)
    g.write('wPokedexOrder+1', value('DRAGONITE') >> 8)
    seq = []
    toggle = 0
    for _ in range(5):
        g.write('wPokedexVariantToggle', toggle)
        r = g.call('Pokedex_GetDisplayedMon')
        toggle = g.read('wPokedexVariantToggle')
        temp = g.call('GetPokemonIndexFromID', a=g.read('wTempSpecies'))['hl']
        check(temp == r['hl'], 'wTempSpecies disagrees with hl', hl=hex(r['hl']), temp=hex(temp))
        seq.append((_name(r['hl']), toggle))
        toggle += 1  # what .toggle_form's inc [hl] does
    want = [('DRAGONITE', 0), ('DRAGONITE_KANTO', 1), ('DRAGONITE_ORANGE', 2), ('DRAGONITE', 0),
            ('DRAGONITE_KANTO', 1)]
    check(seq == want, 'wrong form cycle', got=seq, want=want)
    return seq
