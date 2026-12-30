"""Story mail: GiveStoryMail shows a letter, then files it in the PC mailbox.

Elm's letter comes with the starter; Mr. Pokemon mentions it. With a full mailbox the letter is
still shown, no stored mail changes, and the scene carries on.

Run: runner.py v10_story_mail -k v10_story_mail --jobs 1 (without -k, imported suites run too)
Screenshots go to docs/regression/v10/story_mail/.
"""
import os

import gb
from game import event, set_event
from overworld import answer, face, in_control, warp
from registry import check, test
from v10_kurt_chain import filler, write_mailbox
from v10_kurt_mail import MAIL_LEN, _mailbox, enc
from v10_overworld import item_id, raw_warp, screen_has, text_rows

EVID = os.path.join(gb.HERE, '..', 'v10', 'story_mail')
CAPACITY = 10


def shot(g, name):
    os.makedirs(EVID, exist_ok=True)
    g.screenshot(os.path.join(EVID, name + '.png'))


def _play(g, tag, limit=500):
    """Advance a scene, saying YES, until control returns. Returns (screens, letters shown)."""
    screens, letters = [], 0
    for _ in range(limit):
        if in_control(g, 4):
            return screens, letters
        hit = g.run_until_any(['ReadAnyMail.loop', 'YesNoBox'], 4)
        if hit == 'ReadAnyMail.loop':
            letters += 1
            g.frames(30)
            screens.append('LETTER\n' + '\n'.join(text_rows(g)))
            shot(g, tag + '_letter')
            g.press('b', hold=4, after=20)
            continue
        s = '\n'.join(text_rows(g))
        if not screens or screens[-1] != s:
            screens.append(s)
            if 'MAILBOX' in s:
                shot(g, tag + '_mailbox_text')
        if hit == 'YesNoBox':
            answer(g, yes=True)
            continue
        if 'MAIL.' in s or 'EEVEE' in s:
            shot(g, '%s_text_%d' % (tag, len(screens)))
        g.press('b', hold=3, after=3)
    shot(g, tag + '_stuck')
    raise AssertionError('scene never returned control: ' + screens[-1])


def _starter(g, tag):
    """Take Cyndaquil from Elm's table with only one Pokemon in the party."""
    g.write('wPartyCount', 1)
    g.write('wPartySpecies+1', 0xff)

    def before(g):
        g.write('wElmsLabSceneID', 1)       # SCENE_ELMSLAB_CANT_LEAVE
        for n in ('EVENT_GOT_A_POKEMON_FROM_ELM', 'EVENT_CYNDAQUIL_POKEBALL_IN_ELMS_LAB'):
            set_event(g, n, False)
        set_event(g, 'EVENT_COP_IN_ELMS_LAB', True)
    warp(g, 'ELMS_LAB', 6, 4, before=before)
    face(g, 'up')
    g.frames(2)
    g.press('a', hold=4, after=10)
    out = _play(g, tag)
    shot(g, tag + '_after')
    check(event(g, 'EVENT_GOT_A_POKEMON_FROM_ELM'), 'the starter scene did not finish')
    check(g.read('wPartyCount') == 2, 'no starter', count=g.read('wPartyCount'))
    return out


@test('v10_story_mail')
def elm_letter(g):
    g.render(True)
    eon = item_id(g, 'EON_MAIL')
    n0, old = _mailbox(g)
    screens, letters = _starter(g, 'elm')
    n1, new = _mailbox(g)
    r = {'letters': letters, 'before': n0, 'after': n1}
    check(letters == 1, 'the letter should open once', **r)
    check(n1 == n0 + 1 and new[:n0] == old, 'mailbox is wrong', **r)
    want = enc('EEVEE evolves in|new places') + [0xe7, 0x50]
    want += [0x50] * (33 - len(want)) + enc('ELM@@@@@') + [0] * 5 + [eon]
    check(len(want) == MAIL_LEN and new[-1] == want, 'stored letter differs', got=new[-1], want=want, **r)
    check(screen_has(screens, 'in your PC'), 'no mailbox message', screens=screens, **r)
    return r


@test('v10_story_mail')
def elm_letter_full_mailbox(g):
    g.render(True)
    eon = item_id(g, 'EON_MAIL')
    write_mailbox(g, [filler(i, eon) for i in range(CAPACITY)])
    before = _mailbox(g)
    after_gap = g.read('sMailboxes+%d' % (CAPACITY * MAIL_LEN), MAIL_LEN)
    screens, letters = _starter(g, 'full')
    r = {'letters': letters}
    check(letters == 1, 'the letter should open once', **r)
    check(_mailbox(g) == before, 'a full mailbox was changed', **r)
    check(g.read('sMailboxes+%d' % (CAPACITY * MAIL_LEN), MAIL_LEN) == after_gap, 'wrote past the mailbox', **r)
    check(screen_has(screens, 'is full'), 'no mailbox-full message', screens=screens, **r)
    return r


@test('v10_story_mail')
def mr_pokemon_reads_it(g):
    g.render(True)

    def before(g):
        g.write('wMrPokemonsHouseSceneID', 0)
        set_event(g, 'EVENT_MR_POKEMONS_HOUSE_OAK', False)
        set_event(g, 'EVENT_GOT_MYSTERY_EGG_FROM_MR_POKEMON', False)
    raw_warp(g, 'MR_POKEMONS_HOUSE', 3, 7, before=before)
    g.frames(60)
    screens, letters = _play(g, 'mrpokemon')
    check(event(g, 'EVENT_GOT_MYSTERY_EGG_FROM_MR_POKEMON'), 'no egg')
    check(letters == 0, 'he should not open the letter screen')
    check(screen_has(screens, 'EEVEE'), 'he never mentions the letter', screens=screens)
    return {'screens': len(screens)}
