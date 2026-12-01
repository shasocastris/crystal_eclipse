"""End credits and the boot copyright screen.

    runner.py v10_credits --jobs 1
"""
import os

from game import rom_byte
from gb import HERE, Game, _lib
from registry import check, test
from visual import text_rows, tilemap

S = 'v10_credits'
OUT = os.path.join(HERE, '..', 'v10', 'credits')
SHOTS = {'STAFF': 'staff', 'GRAPHICS DESIGN': 'graphics', 'SCRIPT DESIGN': 'script'}


def _shot(g, name):
    os.makedirs(OUT, exist_ok=True)
    g.render(True)
    g.frames(2)
    g.screenshot(os.path.join(OUT, name + '.png'))
    g.render(False)


def _copyright_lines(g):
    """CopyrightString's tile rows, split at <NEXT> ($4e), up to '@' ($50)."""
    raw = bytes(rom_byte(g, 'CopyrightString', 0, 80))
    return [list(x) for x in raw[:raw.index(0x50)].split(b'\x4e')]


def _vram_rows(g, rows):
    """BG map 0 rows, read during VBlank (VRAM reads give $ff while the LCD is drawing)."""
    check(g.run_until('VBlank', 3), 'no VBlank')
    return {r: list(g.read(0x9800 + r * 32, 20)) for r in rows}


def _start_credits(g):
    """Set the screen up as the Hall of Fame does, then enter Credits (b = 0) without returning."""
    check(g.run_until('PlayerEvents', 60), 'not at PlayerEvents')
    g.call('InitDisplayForRedCredits')  # fonts; the credits load only their own GFX
    bank, target = g.addr('Credits')
    sp, ret = g.reg('sp') - 2, g.reg('pc')
    g.write(sp, ret & 0xff)
    g.write(sp + 1, ret >> 8)
    g.set_reg('sp', sp)
    g.write('hFarCallSavedA', 0)
    g.write('hFarCallSavedL', 0)
    g.write('hFarCallSavedH', 0)
    g.set_reg('bc', 0)
    g.set_reg('af', bank << 8)
    g.set_reg('hl', target)
    g.set_reg('pc', g.syms['FarCall_hl'][1])


@test(S)
def credits_pages_reach_screen(g):
    """Every page the credits upload reaches VRAM whole, including pages that change the palette
    (STAFF, GRAPHICS DESIGN, SCRIPT DESIGN lost rows 12+), and the copyright is drawn as raw tiles."""
    _start_credits(g)
    rows = range(5, 17)
    pages, missing, shots = 0, [], dict(SHOTS)
    copyright_rows = None
    while True:
        hit = g.run_until_any(['ParseCredits.wait', 'Credits_TheEnd'], 3000)
        if hit != 'ParseCredits.wait':
            break
        check(g.run_until('Credits_UpdateGFXRequestPath', 60), 'jumptable stuck after a page upload',
              page=pages)
        tm = tilemap(g)
        snap = {r: list(tm[r]) for r in rows}
        text = [t.strip() for t in text_rows(g)[5:17] if t.strip()]
        vram = _vram_rows(g, rows)
        lost = [r for r in rows if snap[r] != vram[r]]
        if lost:
            missing.append(dict(page=pages, text=text, rows=lost))
        if snap[8][2] == 0x60:  # copyright: three rows from (2, 8)
            copyright_rows = [snap[r][2:2 + n] for r, n in zip((8, 10, 12), map(len, _copyright_lines(g)))]
            _shot(g, 'copyright')
        for key, name in list(shots.items()):
            if text and text[-1 if key == 'STAFF' else 0] == key:
                _shot(g, name)
                del shots[key]
        pages += 1
        _lib.sb_step(g.h)
    out = dict(pages=pages, missing=missing, reached_the_end=hit == 'Credits_TheEnd', unshot=list(shots))
    check(hit == 'Credits_TheEnd', 'credits never reached The End', **out)
    check(pages >= 40, 'too few pages uploaded', **out)
    check(not missing, 'page rows never reached VRAM', **out)
    check(not shots, 'pages not seen', **out)
    check(copyright_rows == _copyright_lines(g), 'copyright tiles wrong', got=copyright_rows,
          want=_copyright_lines(g))
    return out


@test(S)
def copyright_boot_screen(g):
    """From power-on, the splash copyright shows CopyrightString's raw tiles at (2, 7), (2, 9), (2, 11)
    in the tilemap and VRAM (n-gram codes $60-$7e once turned them into text fragments)."""
    b = Game(rom=g.rom, render=True)
    try:
        check(b.run_until('Copyright', 1200), 'boot never reached the copyright')
        b.frames(30)  # drawn and uploaded; it stays up for 100 frames
        os.makedirs(OUT, exist_ok=True)
        b.screenshot(os.path.join(OUT, 'boot_copyright.png'))
        want = _copyright_lines(b)
        tm = tilemap(b)
        vram = _vram_rows(b, (7, 9, 11))
        got = [tm[r][2:2 + len(w)] for r, w in zip((7, 9, 11), want)]
        got_vram = [vram[r][2:2 + len(w)] for r, w in zip((7, 9, 11), want)]
        out = dict(want=want, tilemap=got, vram=got_vram)
        check(got == want, 'copyright tilemap wrong', **out)
        check(got_vram == want, 'copyright never reached VRAM', **out)
        return out
    finally:
        b.close()
