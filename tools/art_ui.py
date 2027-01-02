"""Menu pieces in the same hand: log frames, paper with flecks, tool slots. Edges are tiled, never stretched."""
import numpy as np
from sprite import *; from iso import hsh
def paper(s, m, seed=1):
    s.fill(m, 'wh2'); h = hsh(s.X.astype(int)//2, s.Y.astype(int), seed) % 71; s.fill(m & (h == 0), 'wh1'); s.fill(m & (h == 1), 'wh3')
def beam(s, x0, y0, x1, y1, horiz, seed):
    """round log seen from the side, 6 px thick with its lines"""
    for y in range(y0, y1):
        for x in range(x0, x1):
            q, p = (y-y0, x) if horiz else (x-x0, y); n = (y1-y0) if horiz else (x1-x0); t = ('ln3','wl5','wl4','wl3','wl2','wl1','ln3') if horiz else ('ln3','wl1','wl2','wl3','wl4','wl5','ln3'); c = t[int(q*7/n)]; g = int(hsh(p//4, q, seed)) % 11
            if 0 < q < n-1 and g == 0: c = {'wl5':'wl4','wl4':'wl3','wl3':'wl2','wl2':'wl1','wl1':'wl0'}.get(c, c)
            s.a[y, x] = C[c]
def panel(n=48, b=10):
    s = Spr(n, n); m = (s.X > 3) & (s.X < n-3) & (s.Y > 3) & (s.Y < n-3); paper(s, m); s.fill(m & ((s.Y < 9) | (s.X > n-9)), 'wh0'); s.fill(m & (s.Y < 8), 'rl1')
    beam(s, 2, 1, n-2, 8, True, 3); beam(s, 2, n-8, n-2, n-1, True, 5); beam(s, 1, 2, 8, n-2, False, 7); beam(s, n-8, 2, n-1, n-2, False, 9)
    for x, y in ((0,0),(n-9,0),(0,n-9),(n-9,n-9)):          # crossed log ends, tied with cord
        d = s.disc(x+4.5, y+4.5, 4.5); s.fill(d, 'ln3'); s.fill(s.disc(x+4.5, y+4.5, 3.6), 'wl3'); s.fill(s.disc(x+4.5, y+4.5, 2.6), 'wl5'); s.fill(s.disc(x+4.5, y+4.5, 1.5), 'wl3'); s.px(x+4, y+4, 'wl1'); s.px(x+6, y+2, 'wh1')
    return s
def plate(n=24):
    """small dark board behind light lettering"""
    s = Spr(n, n); m = (s.X > 1) & (s.X < n-1) & (s.Y > 1) & (s.Y < n-1); s.fill(m, 'ws0'); h = hsh(s.X.astype(int)//3, s.Y.astype(int), 4) % 17; s.fill(m & (h == 0), 'ln2'); s.fill(m & (h == 1), 'ws1')
    e = np.zeros_like(m); e[1:-1, 1:-1] = True; r = ((s.X < 2) | (s.X > n-2) | (s.Y < 2) | (s.Y > n-2)); s.fill(r, 'ln0'); s.fill((s.Y > 1) & (s.Y < 2.6) & (s.X > 2) & (s.X < n-2), 'wl1'); s.fill((s.Y > n-3) & (s.Y < n-2) & (s.X > 2) & (s.X < n-2), 'ln2')
    for x, y in ((0,0),(n-1,0),(0,n-1),(n-1,n-1)): s.a[y, x] = -1
    return s
def note(n=24):
    s = Spr(n, n); m = (s.X > 1) & (s.X < n-1) & (s.Y > 1) & (s.Y < n-1); r = np.ones_like(m); s.fill(r, 'ln5'); paper(s, m, 6); s.fill(m & (s.Y > n-3), 'wh0'); s.fill(m & (s.X > n-3), 'wh1')
    for x, y in ((0,0),(n-1,0),(0,n-1),(n-1,n-1)): s.a[y, x] = -1
    return s
def slot(on=False):
    n = 20; s = Spr(n, n); s.a[:] = C['ln3']; m = (s.X > 1) & (s.X < n-1) & (s.Y > 1) & (s.Y < n-1); s.fill(m, 'wl4' if not on else 'or5'); s.fill(m & (s.Y > n-3), 'wl2' if not on else 'or3'); s.fill(m & (s.X < 2.6), 'wl2' if not on else 'or3'); i = (s.X > 3) & (s.X < n-3) & (s.Y > 3) & (s.Y < n-3); s.fill(i, 'rl3' if not on else 'wh2'); s.fill(i & (s.Y < 4.6), 'rl1' if not on else 'wh1'); s.fill(i & (s.X > n-4.6), 'rl2' if not on else 'wh1'); h = hsh(s.X.astype(int)//2, s.Y.astype(int), 8) % 23; s.fill(i & (h == 0), 'rl2' if not on else 'wh1')
    for x, y in ((0,0),(n-1,0),(0,n-1),(n-1,n-1)): s.a[y, x] = -1
    return s
def btn():
    """a button you can press: the same wood frame with light paper in it. The darker slot stays for things lying in a store"""
    s = slot(); i = (s.X > 3) & (s.X < 17) & (s.Y > 3) & (s.Y < 17); s.fill(i, 'wh1'); s.fill(i & (s.Y < 4.6), 'wh0'); s.fill(i & (s.X > 15.4), 'wh0'); h = hsh(s.X.astype(int)//2, s.Y.astype(int), 8) % 23; s.fill(i & (h == 0), 'wh0'); return s
def bar():
    s = Spr(46, 9); s.a[:] = C['ln0']; m = (s.X > 1) & (s.X < 45) & (s.Y > 1) & (s.Y < 8); s.fill(m, 'ws0'); s.fill(m & (s.Y < 2.6), 'ln2')
    for x, y in ((0,0),(45,0),(0,8),(45,8)): s.a[y, x] = -1
    return s
KEY = dict(W='wh3', y='or5', O='or4', o='or2', d='or0')
def arrow(d='d'):
    """big guide arrow; four hand-lit versions so the light stays at the upper right"""
    D = ['....yyyyW....','....OyyyW....','....OyyyW....','....OOyyW....','....OOyyy....','oooOOOyyyyyyy','.oOOOOyyyyyW.','..oOOOOyyyW..','...oOOOyyy...','....oOOOy....','.....oOO.....','......o......']
    U = ['......W......','.....OyW.....','....OOyyW....','...OOOyyyW...','..oOOOyyyyW..','.oOOOOyyyyyW.','oooooOyyydddd','....oOyyy....','....oOyyy....','....oOOyy....','....oOOyy....','....ooooo....']
    R = ['.....yW.....','.....yyW....','.....yyyW...','WWWWWyyyyW..','yyyyyyyyyyW.','OOOOyyyyyyyy','OOOOOOOOOOo.','oooooOOOOo..','.....OOOo...','.....OOo....','.....oo.....']
    L = ['.....yW.....','....yyW.....','...OyyW.....','..OOyyyWWWWW','.OOOyyyyyyyy','OOOOOyyyyyyy','.oOOOOOOOOOO','..oOOOoooooo','...oOOo.....','....oOo.....','.....oo.....']
    return ascii_spr(dict(d=D, u=U, l=L, r=R)[d], KEY).outline().trim()
ICONS = dict(   # one picture for each thing you do with a building
    move=['.....y.....','....yyy....','...yyOyy...','.....O.....','..y..O..y..','.yyOOOOOyy.','..o..O..o..','.....O.....','...ooOoo...','....ooo....','.....o.....'],
    turn=['...yyyyy...','..yyOOOyy..','.yyO...Oyy.','.yO.....yyW','.yO....yyyyy','.OO.....yyy.','.Oo......y..','.ooo........','..ooo...oo..','...ooOOOo...','....oooo....'],
    back=['.....y.....','....yy.....','...yyy.....','..yyyyyyyy.','.yyyyyyyyyy','..OOOOOOOO.','...OOo.....','....oo.....','.....o.....'],
    go_in=['.....llllll','.....lddddl','..y..lddddl','..yy.lddddl','yyyyyydddul','yyyyyyyddul','OOOOOOdddul','..OO.lddddl','..o..lddddl','.....lddddl','.....llllll'],
    eye=['....yyyyy....','..yywwwwwyy..','.ywwwoOowwwy.','ywwwwOKOwwwwy','.ywwwoOowwwy.','..yywwwwwyy..','....yyyyy....'],
    apart=['.sss.......','ssSSs......','sSSSSsw....','sSSSwws....','.sSwwss....','..wwsss....','.wwk.......','wwk........','wk......ppp','....ppppPP.','.ppPPPP....'])
ICKEY = dict(KEY, K='ln0', l='wl3', d='ln1', u='wl5', s='sl2', S='sl4', w='wl4', k='wl1', p='wl5', P='wl3')
def icons(): return {'i_'+k: ascii_spr([r.ljust(max(map(len, v)), '.') for r in v], ICKEY).outline().trim() for k, v in ICONS.items()}
def pieces(): return dict(icons(), ui_btn=btn(), ui_arrow=arrow(), ui_arrow_l=arrow('l'), ui_arrow_r=arrow('r'), ui_arrow_u=arrow('u'), ui_panel=panel(), ui_plate=plate(), ui_note=note(), ui_slot=slot(), ui_slot_on=slot(True), ui_bar=bar())
