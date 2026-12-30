"""Old/new ROM check of the $0f/$24 routines: compare_old_new.py old|new (see docs/designs/rom0_0f_24_handoff.md)"""
import os,sys
HARNESS=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../harness'))
sys.path.insert(0,HARNESS)
from gb import REPO
OUT=os.path.join(os.path.dirname(REPO),'rom0_moves_run')+'/'
from fixtures import fixture
import v10_battle as vb, v10_overworld as vo
from v10_overworld import text_rows
k=sys.argv[1]; g=fixture('debug_party',rom={'old':OUT+'old/crystal_eclipse_debug.gbc','new':REPO+'/crystal_eclipse_debug.gbc'}[k]); base=g.state()
def sec(n,f):
    g.load(base)
    try: print(k,n,f(),flush=True)
    except Exception as e: print(k,n,'EXC',type(e).__name__,str(e)[:300],flush=True)
def clock(lab):
    def f():
        g.write('wStringBuffer2',[2,9,30,0]); g.call(lab)
        return g.read('wStartDay'),g.read('wStartHour'),g.read('wStartMinute'),g.read('wSeason')
    return f
sec('InitTimeOfDay',clock('InitTimeOfDay')); sec('InitDayOfWeek',clock('InitDayOfWeek'))
def entrance():
    r=[]
    for c in range(256):
        g.write('wPlayerTileCollision',c)
        if g.call('CheckStandingOnEntrance')['f']&0x80: r.append(hex(c))
    return r
sec('entrance',entrance)
sec('phone reached',lambda:g.run_until('CheckStandingOnEntrance',1200))
def hide(): g.write('wShadowOAM',[7]*160); g.call('HideSprites'); return bytes(g.read('wShadowOAM',160)).hex()[:16]
sec('HideSprites',hide)
def gear():
    g.press('start',after=30)
    for _ in range(10):
        rows=text_rows(g); c=2*g.read('wMenuCursorY')
        if c<18 and 'GEAR' in rows[c]: break
        g.press('down',after=8)
    g.hold('a',True); hit=g.run_until('ClearVBank1',60); g.hold('a',False); g.frames(60)
    v=[sum(g.read_vram(1,a,0x1000)) for a in(0x8000,0x9000)]
    return 'ClearVBank1 hit',hit,v,'exit',vo._exit_pokegear(g)
sec('pokegear',gear)
def battle(win):
    def f():
        vb.start_battle(g,trainer=('YOUNGSTER',1),lead_level=20)
        # start_battle leaves the L100 EXP, so one KO would level 20->100; 5/4*20^3 is L20 exactly
        vb.mon_write(g,0,'MON_EXP',list((10000).to_bytes(3,'big')))
        g.write('wDebugFlags',g.read('wDebugFlags')&~(1<<vb.value('DEBUG_BATTLE_F'))&0xff)
        if not win: vb.set_party_count(g,1)
        bank=g.read('wMapScriptsBank')
        t=min((g.addr(n)[1],n) for n in g.syms if '.' not in n and n.endswith('Text') and g.addr(n)[0]==bank)
        for p in('wWinTextPointer','wLossTextPointer'): g.write(p,[t[0]&0xff,t[0]>>8])
        labs=['PrintWinLossText','TerminateExpBarSound','PlayStereoCry','HideSprites','LoadBattleMenu','CleanUpBattleRAM','PartyMenuSelect','YesNoBox']
        seen=set(); rows=None; f0=g.frame; res=None
        while g.frame<f0+12000:
            h=g.run_until_any(labs,20)
            if h is None:
                g.hold('a',True); h=g.run_until_any(labs,3); g.hold('a',False)
            if h is None: continue
            seen.add(h)
            if h=='CleanUpBattleRAM': res=g.read('wBattleResult')&3; break
            if h=='YesNoBox': g.frames(4); g.press('b',hold=4,after=10)
            elif h=='LoadBattleMenu':
                if win: g.write('wEnemyMonHP',[0,1]); g.write('wEnemyMonType',[0,0]); g.write('wBattleMonHP',g.read('wBattleMonMaxHP',2))
                else:
                    g.write('wBattleMonHP',[0,1]); g.write('wBattleMonPP',[0]*4)
                    for p in('wEnemyMonHP','wEnemyMonMaxHP'): g.write(p,[0x27,0x0f])
                g.hold('a',True); g.run_until_any(['CleanUpBattleRAM'],3); g.hold('a',False)
            elif h=='PrintWinLossText':
                g.frames(60); rows=[r for r in text_rows(g)[12:] if r.strip()]
            else: g.frames(1)
        return sorted(seen),'result',res,t[1],rows,'money',bytes(g.read('wMoney',3)).hex()
    return f
sec('battle win',battle(True)); sec('battle loss',battle(False))
