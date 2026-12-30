"""Story mail: GiveStoryMail shows a letter, then files it in the PC mailbox.

Covers each letter from its giver to its reward (Elm, Kurt, Randy, Mahogany Granny, Petrel, Bill's little
sister, Mr. Fuji, the Dragon's Den Gramps, Daisy). With a full mailbox the letter is still shown, no stored mail changes, and the scene carries on.

Run: runner.py v10_story_mail -k v10_story_mail --jobs 1 (without -k, imported suites run too)
Screenshots go to docs/regression/v10/story_mail/.
"""
import os
import tempfile

import gb
from consts import value
from game import event, mon_read, mon_write, set_engine, set_event, species_id, rom_byte
from overworld import answer, face, in_control, interact, item_qty, has_key_item, pick_party, set_item, set_key_item, warp
from registry import check, test
from suite_save import boot_to_main_menu, continue_game, save_via_menu
from v10_kurt_chain import filler, write_mailbox
from v10_kurt_mail import MAIL_LEN, _mailbox, enc
from v10_overworld import item_id, raw_warp, screen_has, text_rows
from v10_story import run_script, solo_party, step

EVID = os.path.join(gb.HERE, '..', 'v10', 'story_mail')
CAPACITY = value('MAILBOX_CAPACITY')
PRYCE = (5, 3)


def shot(g, name):
    os.makedirs(EVID, exist_ok=True)
    g.screenshot(os.path.join(EVID, name + '.png'))


def _play(g, tag, answers=(), limit=1500):
    """Advance a scene, giving `answers` in order and then YES, until control returns. Picks party slot 2 and backs out of other
    menus. Returns (screens, letters shown)."""
    labels = ['ReadAnyMail.loop', 'YesNoBox', 'PartyMenuSelect', 'Script_verticalmenu']
    answers = list(answers)
    screens, letters = [], 0
    for _ in range(limit):
        # in_control runs frames without watching for menus, so only ask between scripts
        if not g.read('wScriptRunning') and in_control(g, 4):
            return screens, letters
        hit = g.run_until_any(labels, 4)
        if hit is None:
            s = '\n'.join(text_rows(g))
            if not screens or screens[-1] != s:
                screens.append(s)
                if 'MAILBOX' in s:
                    shot(g, tag + '_mailbox_text')
            # watch every frame, even while B is held, or the next B cancels a menu we missed
            g.hold('b', True)
            hit = g.run_until_any(labels, 3)
            g.hold('b', False)
            if hit is None:
                continue
        if hit == 'ReadAnyMail.loop':
            letters += 1
            g.frames(30)
            screens.append('LETTER\n' + '\n'.join(text_rows(g)))
            shot(g, tag + '_letter')
            g.press('b', hold=4, after=20)
        elif hit == 'PartyMenuSelect':
            pick_party(g, 1)
        elif hit == 'Script_verticalmenu':
            g.frames(30)
            screens.append('\n'.join(text_rows(g)))
            shot(g, tag + '_menu')
            g.press('b', hold=4, after=10)
        else:
            screens.append('\n'.join(text_rows(g)))
            g.frames(8)     # the box ignores keys for its first few frames
            answer(g, yes=answers.pop(0) if answers else True)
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
    out = _play(g, tag, answers=(True, False))      # take it, no nickname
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


def _stored(g, mail, sender, line1, line2, species=0):
    """The newest mailbox entry must be exactly this letter."""
    marks = {'!': 0xe7, '.': 0xe8, "'m": 0xd2, "'t": 0xd5}
    msg = []
    for i, line in enumerate((line1, line2)):
        msg += [0x4e] if i else []
        while line:
            k = next((k for k in marks if line.startswith(k)), None)
            msg += [marks[k]] if k else enc(line[0])
            line = line[len(k) if k else 1:]
    want = msg + [0x50] * (33 - len(msg)) + [marks.get(c) or enc(c)[0] for c in sender] + [0x50] * (8 - len(sender))
    want += [0, 0, 0, 0, species, mail]
    got = _mailbox(g)[1][-1]
    check(got == want, 'stored letter differs', got=got, want=want)


def _talk(g, name, x, y, direction, tag, letters=0, before=None):
    warp(g, name, x, y, before=before)
    n = _mailbox(g)[0]
    interact(g, direction)
    screens, seen = _play(g, tag)
    check(screens, 'nobody there', map=name)
    check(seen == letters and _mailbox(g)[0] == n + letters, 'wrong number of letters', map=name,
          seen=seen, want=letters, added=_mailbox(g)[0] - n)
    return screens


def _reward_once(g, item, flag, where, tag):
    """The recipient gives `item` once, sets `flag`, and gives nothing the next time."""
    set_item(g, item, 0)
    _talk(g, *where, tag + '_reward')
    check(item_qty(g, item) == 1 and event(g, flag), 'no reward', item=item, qty=item_qty(g, item))
    _talk(g, *where, tag + '_again')
    check(item_qty(g, item) == 1, 'reward given twice', item=item)


def _no_reward(g, item, flag, where, tag):
    set_item(g, item, 0)
    set_event(g, flag, False)
    _talk(g, *where, tag + '_no_letter')
    check(item_qty(g, item) == 0 and not event(g, flag), 'reward without the letter', item=item)


@test('v10_story_mail')
def kurt_to_day_care(g):
    g.render(True)
    mail = item_id(g, 'LOVELY_MAIL')
    gramps = ('DAY_CARE', 3, 3, 'left')
    set_event(g, 'EVENT_GOT_KURTS_MAIL', False)
    _no_reward(g, 'LUCKY_EGG', 'EVENT_GOT_LUCKY_EGG', gramps, 'kurt')
    # Granny looks after Pokemon without the LUCKY EGG
    warp(g, 'DAY_CARE', 4, 3)
    interact(g, 'right')
    check(g.run_until('DayCareLady', 60), 'Granny did not offer the Day-Care')
    screens, _ = _play(g, 'kurt_granny')

    def before(g):
        set_event(g, 'EVENT_CLEARED_SLOWPOKE_WELL')
        set_event(g, 'EVENT_KURTS_HOUSE_DRAGONITE')
        set_event(g, 'EVENT_KURT_GAVE_YOU_EXP_SHARE', False)
    _talk(g, 'KURTS_HOUSE', 3, 3, 'up', 'kurt', letters=1, before=before)
    check(event(g, 'EVENT_GOT_KURTS_MAIL') and event(g, 'EVENT_KURT_GAVE_YOU_EXP_SHARE'), 'Kurt flags')
    _stored(g, mail, 'KURT', 'ROCKETS are near', 'Guard your EGGS')
    _talk(g, 'KURTS_HOUSE', 3, 3, 'up', 'kurt_again')
    _reward_once(g, 'LUCKY_EGG', 'EVENT_GOT_LUCKY_EGG', gramps, 'kurt')


@test('v10_story_mail')
def mahogany_granny_to_theater(g):
    g.render(True)
    mail = item_id(g, 'LITEBLUEMAIL')
    theater = ('DANCE_THEATER', 3, 7, 'up')
    for n in ('EVENT_GOT_MAHOGANY_GRANNYS_MAIL', 'EVENT_BEAT_PRYCE', 'EVENT_MAHOGANY_MART_ROCKETS'):
        set_event(g, n, False)
    set_event(g, 'EVENT_MAHOGANY_MART_OWNERS')
    _no_reward(g, 'MIST_STONE', 'EVENT_GOT_MIST_STONE_FROM_DANCE_THEATER_GRANNY', theater, 'granny')
    # before Pryce the Rocket still stands at the counter
    check(screen_has(_talk(g, 'MAHOGANY_MART_1F', 4, 4, 'up', 'granny_rocket',
                           before=lambda g: set_event(g, 'EVENT_DECIDED_TO_HELP_LANCE')), 'Arrgh'), 'no Rocket')
    solo_party(g)
    warp(g, 'MAHOGANY_GYM', PRYCE[0], PRYCE[1] + 1)
    interact(g, 'up')
    rec = run_script(g, battle='win')
    check(len(rec['battles']) == 1 and event(g, 'EVENT_BEAT_PRYCE'), 'Pryce not beaten', **rec)
    check(event(g, 'EVENT_MAHOGANY_MART_ROCKETS') and not event(g, 'EVENT_MAHOGANY_MART_OWNERS'),
          'the shop did not change hands')
    _talk(g, 'MAHOGANY_MART_1F', 2, 3, 'left', 'granny', letters=1)
    check(event(g, 'EVENT_GOT_MAHOGANY_GRANNYS_MAIL'), 'letter flag not set')
    _stored(g, mail, 'GRANNY', 'ROCKETS used my', "shop! I'm safe.")
    # the Rocket is gone and her shop opens
    warp(g, 'MAHOGANY_MART_1F', 4, 4)
    interact(g, 'up')
    check(in_control(g, 20), 'the Rocket is still at the counter')
    warp(g, 'MAHOGANY_MART_1F', 2, 3)
    interact(g, 'left')
    check(g.run_until('OpenMartDialog', 60), 'her shop does not open')
    _play(g, 'granny_shop')
    _reward_once(g, 'MIST_STONE', 'EVENT_GOT_MIST_STONE_FROM_DANCE_THEATER_GRANNY', theater, 'granny')


@test('v10_story_mail')
def bills_sister_to_fuchsia(g):
    g.render(True)
    mail, eevee = item_id(g, 'PORTRAITMAIL'), species_id(g, 'EEVEE')
    fuchsia = ('BILLS_OLDER_SISTERS_HOUSE', 3, 3, 'left')
    set_event(g, 'EVENT_GOT_BILLS_SISTERS_MAIL', False)
    _no_reward(g, 'EVIOLITE', 'EVENT_GOT_EVIOLITE_FROM_BILLS_OLDER_SISTER', fuchsia, 'sister')

    def talk(tag, letters, away):
        # she wanders one step around (5,4): try from below until the talk lands
        warp(g, 'BILLS_FAMILYS_HOUSE', 5, 5, before=lambda g: set_event(g, 'EVENT_MET_BILL', away))
        n = _mailbox(g)[0]
        for _ in range(60):
            interact(g, 'up')
            if g.read('wScriptRunning'):
                break
            g.frames(20)
        screens, seen = _play(g, tag)
        check(screen_has(screens, 'BILL') or screen_has(screens, 'number') or seen, 'talked to nobody')
        check(seen == letters and _mailbox(g)[0] == n + letters, 'wrong number of letters', seen=seen, want=letters)
    talk('sister_away', 0, True)
    check(not event(g, 'EVENT_GOT_BILLS_SISTERS_MAIL'), 'letter given before Bill is home')
    talk('sister', 1, False)
    check(event(g, 'EVENT_GOT_BILLS_SISTERS_MAIL'), 'letter flag not set')
    _stored(g, mail, 'SIS', 'BILL is home! He', 'brought EEVEE!', species=eevee)
    talk('sister_again', 0, False)
    _reward_once(g, 'EVIOLITE', 'EVENT_GOT_EVIOLITE_FROM_BILLS_OLDER_SISTER', fuchsia, 'sister')


@test('v10_story_mail', 'story_raid')
def petrels_orders(g):
    g.render(True)
    mail = item_id(g, 'MORPH_MAIL')
    n = _mailbox(g)[0]
    solo_party(g)
    warp(g, 'FAST_SHIP_CABINS_SE_SSE_CAPTAINS_CABIN', 5, 30)
    check(step(g, 'up'), 'Petrel did not start')
    rec = run_script(g, battle='win')
    check('PetrelShipDroppedMailText' in rec['texts'], 'no dropped mail', texts=rec['texts'])
    check(_mailbox(g)[0] == n + 1, 'letter not filed', before=n, after=_mailbox(g)[0])
    _stored(g, mail, 'ROCKET', 'Cargo goes under', 'SAFFRON CITY.')
    check(event(g, 'EVENT_FAST_SHIP_HAS_ARRIVED') and rec['pos'] == (2, 19), 'the ship scene did not finish', **rec)
    shot(g, 'petrel_after')
    return rec['texts']


@test('v10_story_mail')
def mr_fuji_to_oak(g):
    g.render(True)
    mail = item_id(g, 'SURF_MAIL')
    oak, fuji = ('OAKS_LAB', 4, 3, 'up'), ('SOUL_HOUSE', 4, 3, 'up')
    set_key_item(g, 'ORANGE_PASS', False)
    set_event(g, 'EVENT_GOT_MR_FUJIS_MAIL', False)
    set_event(g, 'EVENT_BEAT_ROCKET_EXECUTIVEM_2', False)
    _talk(g, *fuji, 'fuji_early')
    check(not event(g, 'EVENT_GOT_MR_FUJIS_MAIL'), 'letter before the Radio Tower is cleared')
    set_event(g, 'EVENT_BEAT_ROCKET_EXECUTIVEM_2')
    _talk(g, *fuji, 'fuji', letters=1)
    check(event(g, 'EVENT_GOT_MR_FUJIS_MAIL'), 'letter flag not set')
    _stored(g, mail, 'MR.FUJI', 'LAVENDER is safe', 'Thank this kid!')
    _talk(g, *fuji, 'fuji_again')
    base = g.state()
    # a first visit, and one long after Mt. Silver opened
    for tag, late in (('fuji_first', False), ('fuji_late', True)):
        g.load(base)
        for n in ('EVENT_TALKED_TO_OAK_IN_KANTO', 'EVENT_OPENED_MT_SILVER', 'EVENT_GOT_GS_BALL_FROM_OAK'):
            set_event(g, n, late)
        check(screen_has(_talk(g, *oak, tag), 'ORANGE'), 'Oak never mentions the pass', late=late)
        check(has_key_item(g, 'ORANGE_PASS'), 'no ORANGE PASS', late=late)
        check(not screen_has(_talk(g, *oak, tag + '_again'), 'MR.FUJI'), 'Oak reads the letter twice', late=late)


@test('v10_story_mail')
def dragons_den_to_hollow(g):
    g.render(True)
    mail = item_id(g, 'BLUESKY_MAIL')
    tutor = ('ICE_PATH_HOLLOW_2F', 13, 4, 'left')
    for n in ('EVENT_GOT_DRAGONS_DEN_MAIL', 'EVENT_HOLLOW_TUTOR_READ_MAIL',
              'EVENT_BLACKTHORN_CITY_GRAMPS_NOT_BLOCKING_DRAGONS_DEN'):
        set_event(g, n, False)
    set_event(g, 'EVENT_BLACKTHORN_CITY_GRAMPS_BLOCKS_DRAGONS_DEN')
    set_item(g, 'DRAGON_SCALE', 1)
    scr = _talk(g, *tutor, 'den_no_letter')
    check(screen_has(scr, 'Leave me be') and not screen_has(scr, 'OUTRAGE'), 'he teaches without the letter', screens=scr)
    gramps = ('BLACKTHORN_CITY', 21, 3, 'up')
    _talk(g, *gramps, 'den', letters=1)
    check(event(g, 'EVENT_GOT_DRAGONS_DEN_MAIL'), 'letter flag not set')
    _stored(g, mail, 'GRAMPS', 'Come home. I was', 'wrong that day.')
    check(screen_has(_talk(g, *gramps, 'den_again'), 'You may enter'), 'he should still let the player in')
    scr = _talk(g, *tutor, 'den_read')
    check(screen_has(scr, 'Stubborn') and screen_has(scr, 'EXTREMESPEED'), 'no lesson after the letter', screens=scr)
    scr = _talk(g, *tutor, 'den_later')
    check(not screen_has(scr, 'Stubborn') and screen_has(scr, 'EXTREMESPEED'), 'later visits are wrong', screens=scr)
    check(item_qty(g, 'DRAGON_SCALE') == 1, 'backing out cost a DRAGON SCALE')


def _hour(g, h):
    g.write('wStartHour', (g.read('wStartHour') + h - g.read('hHours')) % 24)
    g.frames(70)
    check(g.read('hHours') == h, 'hour did not stick', want=h, got=g.read('hHours'))


def _groom(g, daisy, tag):
    """Happiness gained by party slot 2 (not the follower) from low, middle and high."""
    out = []
    for start in (50, 150, 210):
        set_engine(g, 'ENGINE_DAISYS_GROOMING', False)
        mon_write(g, 1, 'MON_HAPPINESS', start)
        _talk(g, *daisy, tag)
        out.append(mon_read(g, 1, 'MON_HAPPINESS')[0] - start)
    return out


@test('v10_story_mail')
def daisy_to_blue(g):
    g.render(True)
    mail = item_id(g, 'MUSIC_MAIL')
    daisy = ('BLUES_HOUSE', 2, 4, 'up')
    blue = ('VIRIDIAN_GYM', 5, 4, 'up')
    for n in ('EVENT_GOT_DAISYS_MAIL', 'EVENT_GAVE_BLUE_DAISYS_MAIL', 'EVENT_VIRIDIAN_GYM_BLUE'):
        set_event(g, n, False)
    set_engine(g, 'ENGINE_EARTHBADGE')
    check(screen_has(_talk(g, *blue, 'blue_no_letter'), 'better not'), 'Blue without the letter')
    _hour(g, 10)
    _talk(g, *daisy, 'daisy', letters=1)
    check(event(g, 'EVENT_GOT_DAISYS_MAIL'), 'letter flag not set')
    _stored(g, mail, 'DAISY', 'BLUE! Tea at 3PM', "Don't be late!")
    _talk(g, *daisy, 'daisy_again')
    _hour(g, 15)
    r = {'before': _groom(g, daisy, 'daisy_groom')}
    base = g.state()
    # delivered on a later visit
    check(screen_has(_talk(g, *blue, 'blue_later'), 'from my sis'), 'Blue ignores the letter')
    check(event(g, 'EVENT_GAVE_BLUE_DAISYS_MAIL'), 'delivery flag not set')
    check(not screen_has(_talk(g, *blue, 'blue_again'), 'from my sis'), 'Blue reads it twice')
    r['after'] = _groom(g, daisy, 'daisy_best')
    check(r == {'before': [10, 10, 4], 'after': [20, 20, 10]}, 'grooming gains are wrong', **r)
    # delivered straight after the battle
    g.load(base)
    set_engine(g, 'ENGINE_EARTHBADGE', False)
    solo_party(g)
    warp(g, *blue[:3])
    interact(g, 'up')
    rec = run_script(g, battle='win')
    check('LeaderBlueDaisysMailText' in rec['texts'] and event(g, 'EVENT_GAVE_BLUE_DAISYS_MAIL'),
          'Blue ignores the letter after the battle', texts=rec['texts'])
    return r


@test('v10_story_mail')
def kenya_delivery(g):
    """Randy's letter is shown and copied, and KENYA keeps it; the man on Route 31 accepts it; Randy pays up."""
    g.render(True)
    mail, spearow = item_id(g, 'FLOWER_MAIL'), species_id(g, 'SPEAROW')
    done = 'EVENT_GOT_TM50_SHADOW_CLAW'
    for n in ('EVENT_GOT_KENYA', 'EVENT_GAVE_KENYA', 'EVENT_GOT_EON_MAIL_FROM_RANDY', done):
        set_event(g, n, False)
    solo_party(g)
    boxed = _mailbox(g)

    def talk(where, tag):
        warp(g, *where[:3])
        interact(g, where[3])
        return _play(g, tag)
    randy, man = ('ROUTE_35_GOLDENROD_GATE', 1, 4, 'left'), ('ROUTE_31', 17, 8, 'up')
    check(screen_has(talk(man, 'kenya_asleep')[0], 'Zzzz'), 'the man should be asleep')
    # with a full mailbox: still shown, KENYA still holds it, nothing stored changes
    base = g.state()
    write_mailbox(g, [filler(i, mail) for i in range(CAPACITY)])
    full = _mailbox(g)
    scr, letters = talk(randy, 'kenya_full')
    check(letters == 1 and screen_has(scr, 'is full') and _mailbox(g) == full, 'full mailbox went wrong', letters=letters)
    check(mon_read(g, 1, 'MON_ITEM')[0] == mail, 'KENYA lost her MAIL')
    g.load(base)
    scr, letters = talk(randy, 'kenya')
    check(letters == 1 and event(g, 'EVENT_GOT_KENYA'), 'the letter was not shown once', letters=letters)
    check(g.read('wPartyCount') == 2 and mon_read(g, 1, 'MON_ITEM')[0] == mail, 'no KENYA with FLOWER MAIL')
    held = g.read('sPartyMail+%d' % MAIL_LEN, MAIL_LEN)
    check(_mailbox(g) == (boxed[0] + 1, boxed[1] + [held]), 'the mailbox copy differs from KENYA\'s MAIL')
    check(screen_has(scr, 'A copy was put in'), 'no mailbox message')
    # `next` packs letter pairs, so compare with the ROM's bytes and read the words off the screen
    want = rom_byte(g, 'GiftSpearowMail', 2, 33)
    want = list(want[:want.index(0x50) + 1])
    check(held[:len(want)] == want and held[0x21:0x26] == enc('RANDY') and held[-2:] == [spearow, mail],
          'KENYA holds the wrong letter', held=held, want=want)
    shown = [s for s in scr if s.startswith('LETTER')]
    check(screen_has(shown, 'DARK CAVE has a', 'lower level', 'RANDY'), 'the letter reads wrong', shown=shown)
    check(talk(randy, 'kenya_again')[1] == 0 and _mailbox(g)[0] == boxed[0] + 1, 'the letter was given again')
    check(g.read('wPartyCount') == 2, 'a second KENYA')
    scr, _ = talk(man, 'kenya_man')         # hands over party slot 2
    check(event(g, 'EVENT_GAVE_KENYA') and event(g, done) and g.read('wPartyCount') == 1,
          'the man did not take KENYA', party=g.read('wPartyCount'), screens=scr[-3:])
    set_item(g, 'EON_MAIL', 0)
    talk(randy, 'kenya_reward')
    check(item_qty(g, 'EON_MAIL') == 1 and event(g, 'EVENT_GOT_EON_MAIL_FROM_RANDY'), 'no EON MAIL from Randy')
    talk(randy, 'kenya_done')
    check(item_qty(g, 'EON_MAIL') == 1, 'EON MAIL given twice')


@test('v10_story_mail')
def mailbox_holds_twelve(g):
    """Twelve letters fit, the PC's list stays inside its buffer, and all survive a save and reload."""
    g.render(True)
    check(CAPACITY == 12, 'capacity changed', capacity=CAPACITY)
    mail = item_id(g, 'FLOWER_MAIL')
    letters = [filler(i, mail) for i in range(CAPACITY)]
    write_mailbox(g, letters)
    end = g.syms['wListPointer'][1]
    list_end = g.syms['wMailboxItems'][1] + CAPACITY + 1
    check(list_end <= end, 'the PC list runs past its buffer', list_end=hex(list_end), next=hex(end))
    after = g.read('wListPointer', 4)
    g.call('InitMail')
    check(g.read('wMailboxItems', CAPACITY + 1) == list(range(1, CAPACITY + 1)) + [0xff], 'PC list is wrong')
    check(g.read('wListPointer', 4) == after, 'the PC list overwrote its neighbours')
    save_via_menu(g)
    with tempfile.TemporaryDirectory() as d:
        bat = os.path.join(d, 'a.sav')
        g.save_battery(bat)
        g2 = boot_to_main_menu(bat)
        continue_game(g2)
        g2.frames(2)
        check(_mailbox(g2) == (CAPACITY, letters), 'the mailbox changed over a save and reload', got=_mailbox(g2)[0])
        check(g2.call('GetItemIndexFromID', a=mail)['hl'] == value('FLOWER_MAIL'), 'the mail type was lost')
        g2.call('DeleteMailFromPC', bc=0)
        check(_mailbox(g2) == (CAPACITY - 1, letters[1:]), 'deleting the first letter broke the rest')
        g2.close()
