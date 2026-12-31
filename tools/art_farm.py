"""Farm things for the game: animals, crop stages, soil, wooden buildings, fences, visitors, icons."""
import numpy as np
from sprite import *; import art_people as Q, art_props as G, art_wild as W, art_nature as N
from iso import Iso, hsh; from art_cabin import logs, tiles, stones
def roll(m, dx, dy):
    o = np.zeros_like(m); h, w = m.shape; ys, xs = np.where(m); ys, xs = ys+dy, xs+dx; k = (ys >= 0) & (ys < h) & (xs >= 0) & (xs < w); o[ys[k], xs[k]] = True; return o
def vol(s, m, lo, mid, hi, a=2, b=3):
    """round volume lit from the upper right, with a slightly uneven edge between tones"""
    s.fill(m, mid); j = hsh(s.X//3, s.Y//2, 5) % 3 == 0; dark = m & ~roll(m, b, -b//2-1); s.fill(dark | (m & ~roll(m, b+1, -b//2-1) & j), lo); lit = m & ~roll(m, -a, a) & ~dark; s.fill(lit, hi)
class Geo(Spr):
    """draws in one direction, or mirrored; the light stays where it is"""
    def __init__(s, w, h, ox, oy, flip): super().__init__(w, h, w-ox if flip else ox, oy); s.fl = flip; s.GX = s.w-s.X if flip else s.X
    def d(s, x, y, rx, ry=None): ry = ry or rx; return ((s.GX-x)/rx)**2+((s.Y-y)/ry)**2 <= 1
    def dot(s, x, y, c): s.px(s.w-1-x if s.fl else x, y, c)
    def bar(s, x, y0, y1, w, cs):
        for y in range(int(y0), int(y1)+1):
            for i in range(w): X = int(x)+i; s.px(s.w-1-X if s.fl else X, y, cs[min((w-1-i if s.fl else i)*len(cs)//w, len(cs)-1)])
GAIT = ((0,0,0,0), (2,-2,0,1), (0,0,1,1), (-2,2,1,0))       # swing of leg pairs, lift of leg pairs
def cow(back=False, flip=False, f=0, graze=False, calf=False):
    s = Geo(60, 50, 26, 40, flip); a, b, la, lb = GAIT[f]; w = ('wh0','wh1','wh3'); br = ('ws1','ws3','wl2'); yb = (lambda x: 21-(x-24)*.22) if back else (lambda x: 21+(x-24)*.22); up = 1 if f in (1, 3) else 0
    def leg(x, y, dx, l, far): s.bar(x+dx//2, y-9, y-3-l, 4, ('wh0','wh0','wh1','wh1') if far else ('wh0','wh1','wh2','wh2')); s.bar(x+dx, y-3-l, y-l, 4, ('ln3','wl0','wl1','wl1'))
    F = ((17,33,b,lb,1), (34,37,a,la,1), (12,37,a,la,0), (29,41,b,lb,0)) if not back else ((29,33,a,la,1), (12,37,b,lb,1), (34,36,b,lb,0), (17,41,a,la,0))
    for q in F: leg(*q)
    body = np.any([s.d(x, yb(x)-up, 9.5, 8.5) for x in np.linspace(16, 32, 9)], 0)
    if not back: s.fill(s.d(19, 30, 4, 3), 'rp4'); s.dot(18, 33, 'rp3'); s.dot(21, 33, 'rp3')
    vol(s, body, *w, 2, 4)
    sp = np.any([s.d(*q) for q in ((14,19-up,6,5),(25,17-up,5.5,4.5),(30,25-up,4,3.4),(20,27-up,3,2.4))], 0) & body
    if back: sp = np.any([s.d(*q) for q in ((15,22-up,5,5.5),(27,17-up,6,4),(23,26-up,3.4,3))], 0) & body
    vol(s, sp, *br, 1, 2)
    T = [(8,16),(6,18),(5,21),(5,24),(5,27),(6,29)] if not back else [(9,19),(8,22),(8,25),(8,28),(8,31),(9,33)]
    for (x0,y0),(x1,y1) in zip(T, T[1:]): [s.dot(round(x0+(x1-x0)*t), round(y0+(y1-y0)*t)-up, 'wh1') for t in np.linspace(0,1,5)]
    x, y = T[-1]; [s.dot(x+i, y+j-up, 'ws1') for i in (-1,0,1) for j in (0,1,2) if not (j == 2 and i)]
    hx, hy = (43, 22-up) if not graze else (44, 33); 
    if back: hx, hy = 41, 13-up
    s.outline()
    h = Geo(60, 50, 26, 40, flip); nk = np.any([h.d(35+(hx-35)*t, 21+(hy-21)*t, 6, 5.5) for t in np.linspace(0, .7, 5)], 0); vol(h, nk, *w, 1, 3); hd = h.d(hx, hy, 6.2, 6.4)
    for sx in (-1, 1): e = h.d(hx+sx*8, hy-3, 3.4, 2); vol(h, e, *br, 1, 1)
    vol(h, hd, *br, 1, 3)
    if not back:
        h.fill(h.d(hx, hy-1, 1.7, 6), 'wh2'); mz = h.d(hx+.5, hy+5, 5, 3.4); vol(h, mz, 'rp3', 'rp4', 'rp5', 1, 2); h.dot(hx-2, hy+4, 'rp0'); h.dot(hx+2, hy+4, 'rp0')
        for x in (-4, 3): h.dot(hx+x, hy-1, 'ln0'); h.dot(hx+x, hy, 'ln0')
    else: h.fill(h.d(hx, hy+3, 2, 3) & hd, 'wh1')
    if not calf: [h.dot(hx+x, hy+y, c) for x, y, c in ((-4,-7,'wh1'),(-5,-8,'wh1'),(-5,-9,'wh2'),(3,-7,'wh2'),(4,-8,'wh2'),(4,-9,'wh3'))]
    h.outline(); h.ox, h.oy = s.ox, s.oy
    if back: h.blit(s, h.ox, h.oy); return h.trim()
    s.blit(h, s.ox, s.oy); return s.trim()
def sheep(back=False, flip=False, f=0, graze=False, shorn=False):
    s = Geo(46, 40, 20, 32, flip); a, b, la, lb = GAIT[f]; up = 1 if f in (1, 3) else 0; k = -.2 if back else .2
    def leg(x, y, dx, l): s.bar(x+dx, y-7, y-l, 3, ('ln3','ws1','ws3'))
    for q in (((14,27,b//2,lb),(26,30,a//2,la),(10,30,a//2,la),(22,33,b//2,lb)) if not back else ((22,27,a//2,la),(10,30,b//2,lb),(26,29,b//2,lb),(14,33,a//2,la))): leg(*q)
    R = 4.6 if not shorn else 3.2; pts = [(x, 19+(x-18)*k-up) for x in (11,16,21,26)]
    body = np.any([s.d(x, y+dy, R+1.4, R) for x, y in pts for dy in ((-4,0,4) if not shorn else (-1,2))], 0)
    if shorn: vol(s, body, 'wh0', 'rp5', 'wh2', 1, 3)
    else:
        vol(s, body, 'rl3', 'wh2', 'wh3', 2, 4)
        for i, (x, y) in enumerate(((12,14),(18,12),(24,14),(15,19),(21,18),(27,20),(12,23),(18,24),(24,24))): [s.dot(x+dx, int(y+(x-18)*k-up)+dy, 'rl3' if x < 20 else 'wh1') for dx, dy in ((0,0),(1,1),(2,1),(3,0)) if body[min(39,int(y+(x-18)*k-up)+dy), (s.w-1-x-dx) if flip else x+dx]]
    s.outline(); hx, hy = (33, 18-up) if not graze else (34, 27)
    if back: hx, hy = 31, 12-up
    h = Geo(46, 40, 20, 32, flip)
    for sx in (-1, 1): vol(h, h.d(hx+sx*5.5, hy-1, 2.8, 1.6), 'ln3', 'ws2', 'ws4', 1, 1)
    vol(h, h.d(hx, hy+1, 4.3, 5.2), 'ws1', 'ws3', 'ws4', 1, 2)
    if not shorn: vol(h, h.d(hx, hy-4, 4.4, 2.8), 'rl3', 'wh2', 'wh3', 1, 1)
    if not back: [h.dot(hx+x, hy+y, 'ln0') for x, y in ((-2,0),(2,0),(-2,1),(2,1))]; h.dot(hx, hy+4, 'rp4'); h.dot(hx+1, hy+4, 'rp4')
    h.outline()
    if back: h.blit(s, h.ox, h.oy); return h.trim()
    s.blit(h, s.ox, s.oy); return s.trim()
HEN = ['...rrr.......','..rWWWe......','..WkWWe......','.ooWWWe....e.','..rWWWe..eee.','..rWWWWeeeWe.','..wWWWWWWWWe.','..wWWwwwWWWe.','...wWWWwwWe..','....wwwwww...']
HENP = ['...........e.','.........eee.','....eeeeeeWe.','..WWWWWWWWWe.','.rWWWwwwWWWe.','rWkWWWwwwWe..','.ooWwwwwww...']
def hen(c='w', pose=0, flip=False):
    k = dict(r='rp1', o='or1', k='ln0', **(dict(W='wh3', w='wh0', e='wh2') if c == 'w' else dict(W='or2', w='or0', e='or4')))
    legs = (['.....o..o....','....oo.oo....'], ['....o....o...','...oo...oo...'], ['......oo.....','.....ooo.....'], ['.....o..o....','....oo.oo....'])[pose]; rows = (HENP if pose == 3 else HEN)+legs
    if flip: rows = [r[::-1] for r in rows]
    return ascii_spr(rows, k, 6, len(rows)-1).outline().trim()
# ---------- visitors: feet shuffle in two steps; mirrored rows are shaded again
FOX = Q.R('''
..oo......oo..
.oDo.....oDo..
.oooo..ooooo..
.ooooooooooo..
oooooooooooo..
ooooooooooooo.
oooeooooeoooo.
oooeooooeoooo.
owwwwwwwwwwoo.
.wwwwnnwwwwo..
..wwwwwwwww...
...yyyyyyyy...
..yyyyyyyyyy..
..ssyyssssss..
.sssyyssssssw.
.ssssssssssswo
.sssssssssssoo
.oossssssssooo
.oossssssssoo.
..sssssssss...
..sssssssss...
...ddd.ddd....
...ddd.ddd....
...ddd.dddd...
''')
VIS = dict(rabbit=(Q.RABBIT, dict(w='furw',r='red',k='gold'), dict(P='rp4',e='ln0',c='rp5',n='rp2',L='wh2')), fox=(FOX, dict(o='furo',y='gold',s='slate',d='brown',w='furw'), dict(D='ln3',e='ln0',n='ln0')),
 bear=(Q.BEAR, dict(b='furb',g='red',t='cream'), dict(P='sl2',M='ta2',e='ln0',n='ln0')), frog=(Q.FROG, dict(g='green',y='gold'), dict(W='wh3',e='ln0',l='pl0',B='wl1')))
def visitor(name, step=0, flip=False):
    rows, m, fx = VIS[name]; w = max(map(len, rows)); rows = [r.ljust(w, '.') for r in rows]; n = 3
    if step:
        c = w//2; L = lambda r: r[:c]; R = lambda r: r[c:]; b = rows[-n:]
        up = [rows[-n+1+i] if i < n-1 else '.'*w for i in range(n)]; rows = rows[:-n]+[(L(up[i])+R(b[i])) if step == 1 else (L(b[i])+R(up[i])) for i in range(n)]
    if flip: rows = [r[::-1] for r in rows]
    t = Q.shade(rows, m, fx); return t.outline()
# ---------- soil and crops, one 26 x 16 tile
def tile_uv(pad=4): s = Spr(26+2*pad, 17+2*pad, pad, 8+pad); u, v = s.floor(); return s, u, v, (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
WET = {'ws0':'ln1','ws2':'ws0','ta0':'ws1','wl1':'ws2','wl2':'ws3'}
def soil(i=0, wet=False):
    s, u, v, m = tile_uv(0); U = u+i*3; p = (v*2.0+.05*np.sin(u*2*np.pi)) % 1; h = hsh(np.floor(U*5), np.floor(v*2), 3+i); T = lambda n: C[WET[n] if wet else n]; W_ = np.where
    q = W_(p < .2, T('ws0'), W_(p < .4, T('ws2'), W_(p < .72, T('ta0'), T('wl1')))); q = W_((h % 5 == 0) & (p > .4) & (p < .72), T('ws2'), q); q = W_((h % 7 == 1) & (p > .6), T('wl2'), q); s.a[m] = q[m]; return s
def soil_edge(side, i=0):
    """grass creeping over the rim of a dug tile"""
    s, u, v, m = tile_uv(4); rng = np.random.default_rng(i*7+dict(vb=1,ub=2,uf=3,vf=4)[side]); a, b = dict(vb=((0,0),(1,0)), ub=((1,0),(1,1)), uf=((0,0),(0,1)), vf=((0,1),(1,1)))[side]; (x0, y0), (x1, y1) = s.P(*a), s.P(*b); n = int(x1-x0); x = 0
    while x < n:
        w = int(rng.integers(2, 4)); L = int(rng.integers(1, 4))
        for k in range(w):
            if x+k >= n: break
            X = x0+x+k; Y = y0+(y1-y0)*(x+k+.5)/n; ln = L if k == w//2 else max(L-1, 0)
            if side in ('vb', 'ub'):
                for j in range(-1, ln+1): s.px(X, Y+j, 'gr3' if j < ln else 'gr2')
                s.px(X, Y+ln+1, 'ln1')
            else:
                s.px(X, Y, 'wl0' if side == 'vf' else 'ws0'); s.px(X, Y+1, 'gr2')
                if L > 1 and k == w//2: [s.px(X, Y-j, 'gr3' if j == ln-1 else 'gr2') for j in range(ln)]
        x += w
    return s
def at(s, spr, u, v): s.blit(spr, *s.P(u, v))
def big_cabbage(st):
    s = Spr(30, 26, 15, 19)
    if st == 2:
        for x, y, a, b in ((11,15.5,3.6,2.6),(19,15.5,3.6,2.6),(15,17,4.6,2.2)): m = s.disc(x, y, a, b); vol(s, m, 'pl0', 'pl2', 'pl3', 1, 1)
        vol(s, s.disc(15, 13.6, 3.6, 3), 'lf4', 'gr3', 'gr5', 1, 1); s.path([(15,11.5),(15,15)], 'pl2'); s.px(13, 13, 'pl2'); s.px(17, 13, 'pl2'); return s.outline().trim()
    for x, y, a, b in ((9,16,4.4,3.4),(21,16,4.4,3.4),(15,18,6.5,3),(11,12,4,3.4),(20,11.5,4,3.4)): m = s.disc(x, y, a, b); vol(s, m, 'pl1', 'pl2', 'lf5', 1, 2); e = m & ~s.disc(x, y, a-1, b-1); s.fill(e & (s.Y > y), 'pl0')
    h = s.disc(15.3, 13.4, 6, 5.4); vol(s, h, 'lf4', 'gr3', 'gr5', 2, 3); s.path([(15,8.5),(14,12),(15,17)], 'lf5'); s.path([(14,12),(10.5,11)], 'lf5'); s.path([(14.5,13),(18.5,11)], 'lf5'); s.path([(15,15.5),(19,15)], 'lf5'); return s.outline().trim()
def big_pumpkin(st):
    s = Spr(34, 30, 17, 23)
    for x, y, a, b in ((7,17,4,3),(26,13,4,3),(24,20,4,2.6),(10,11,3.6,2.8)) if st > 2 else ((10,18,4,3),(22,16,4,3),(16,13,4,3)): vol(s, s.disc(x, y, a, b), 'pl0', 'pl2', 'pl3', 1, 2)
    s.path([(8,17),(13,20),(22,20),(25,14)], 'pl0')
    if st == 2: vol(s, s.disc(17, 17, 3.6, 3), 'pl2', 'gr3', 'gr5', 1, 1); s.px(17, 13, 'pl0'); return s.outline().trim()
    m = s.disc(17, 15, 8.6, 6.6); vol(s, m, 'or0', 'or2', 'or4', 2, 4)
    for c, k in ((-5.2,.6), (-1.6,.2), (2.4,-.25), (5.8,-.65)):
        for t in np.linspace(-1, 1, 14): x = 17+c*np.sqrt(max(0, 1-(t*.72)**2)); s.px(x, 15+t*5.6, 'or1') if m[int(np.clip(15+t*5.6, 0, 29)), int(x)] else None
    s.px(16, 8, 'pl0'); s.px(17, 8, 'pl1'); s.px(16, 7, 'pl0'); s.px(17, 7, 'pl2'); s.px(18, 6, 'pl2'); s.px(18, 5, 'pl2'); return s.outline().trim()
def crop(kind, st, i=0):
    """st 0 seeds, 1 sprouts, 2 half grown, 3 ripe"""
    s = Spr(60, 60, 14, 40); rng = np.random.default_rng(i*11+st)
    six = [(u, v) for v in (.30, .80) for u in (.86, .53, .20)]
    if st == 0:
        for u, v in six: x, y = s.P(u, v-.02); s.px(x, y, 'sa0'); s.px(x+1, y, 'or3'); s.px(x, y+1, 'ln2'); s.px(x+1, y+1, 'ln2')
        return s.trim()
    j = lambda: rng.uniform(-.05, .05)
    if st == 1:
        for u, v in six if kind in ('carrot', 'wheat') else [(.55, .3), (.3, .75), (.8, .75)]: at(s, W.N_decal([['l...l','ll.ll','.lgl.','..g..','..d..'],['.l..l','.llll','l.gl.','.lg..','..d..']][int(rng.integers(2))], dict(l='gr3' if kind != 'pumpkin' else 'pl3', g='pl2', d='ln2')), u+j()+.05, v-.34)
        return s.trim()
    if kind == 'carrot':
        for u, v in six:
            if st == 2: at(s, W.N_decal(['l..l..','.l.l.l','.gl.l.','..gg..','..gd..'], dict(l='pl3', g='pl1', d='ln2')), u+j()+.05, v-.34)
            else: at(s, W.crop('carrot', int(rng.integers(0, 2))), u+j(), v+.05)
    elif kind == 'wheat':
        for u, v in six:
            if st == 2:
                x, y = s.P(u, v); [[s.px(x+a+b*k*k/20, y-k, 'pl1' if k < 3 else 'pl2' if k < 7 else 'pl3') for k in range(int(rng.integers(7, 11)))] for a, b in ((-3,-.3),(-1,0),(1,.2),(3,.5))]
            else: at(s, W.crop('wheat', int(rng.integers(0, 6))), u, v)
    elif kind == 'cabbage': at(s, big_cabbage(st), .5, .5)
    else: at(s, big_pumpkin(st), .5, .5)
    return s.trim()
# ---------- things built from wood
def hen_house():
    s = Iso(110, 110, 34, 74); U, V, Z, E = 2.0, 1.6, 6, 33; vm = V/2; R, K = 53., 17.
    for u, v in ((.1,V-.1),(U-.1,V-.1),(.1,.1)): s.post(u, v, 0, Z+1, 5)
    s.put('T', Z, lambda u, v, z: (u >= 0) & (u <= U) & (v >= 0) & (v <= V), 'wl1')
    s.put('R', V, lambda u, v, z: (u >= 0) & (u <= U) & (z >= Z) & (z <= E+2), lambda u, v, z: logs(u*14+5, z-Z, True, 3)[0]); s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= V) & (z >= Z) & (z <= R-K*np.abs(v-vm)-3), lambda u, v, z: logs(v*12+20, z-Z, False, 4)[0])
    for u0 in (.02, U-.02): s.post(u0, V+.03, Z-1, E, 4)
    d = lambda u, z: (np.abs(u-.72) < .34) & (z >= Z) & (z <= Z+8+5*np.sqrt(np.clip(1-((u-.72)/.34)**2, 0, 1))); s.put('R', V, lambda u, v, z: (np.abs(u-.72) < .44) & (z >= Z-1) & (z <= Z+10+6*np.sqrt(np.clip(1-((u-.72)/.44)**2, 0, 1))), 'wl4', bias=1); s.put('R', V, lambda u, v, z: d(u, z), lambda u, v, z: np.where(z < Z+3, C['or1'], C['ln0']), bias=2)
    s.put('R', V, lambda u, v, z: (np.abs(u-1.5) < .22) & (z > Z+7) & (z < Z+14), lambda u, v, z: np.where((np.abs(u-1.5) < .15) & (z > Z+8.2) & (z < Z+12.8), np.where(np.abs(u-1.5) < .03, C['wl3'], C['or3']), C['wl4']), bias=1)
    s.put('L', 0, lambda u, v, z: ((v-vm)/.2)**2+((z-41)/3.)**2 <= 1, lambda u, v, z: np.where(((v-vm)/.13)**2+((z-41)/1.9)**2 <= 1, C['ln0'], C['ws4']), bias=1)
    n = .38; s.put('Sv', (R+K*vm, -K), lambda u, v, z: (u >= -n) & (u <= U+n) & (v >= vm) & (v <= V+.42), lambda u, v, z: tiles((v-vm)*26, u*14+9, True, 12))
    s.put('L', -n, lambda u, v, z: (np.abs(v-vm) < vm+.42) & (z <= R-K*np.abs(v-vm)+1) & (z >= R-K*np.abs(v-vm)-4), lambda u, v, z: np.where(z > R-K*np.abs(v-vm)-1.2, C['rs3'], C['ws2'])); s.put('R', V+.42, lambda u, v, z: (u >= -n) & (u <= U+n) & (z <= R-K*(vm+.42)+.6) & (z >= R-K*(vm+.42)-3), 'wl1')
    s.box(-n-.04, vm-.1, U+n+.04, vm+.1, R-1, R+2.6, 'rl4', 'rl2', 'rs2')
    for i in range(9):                                 # ramp with treads
        t = i/8; s.box(.5, V+.05+t*.85, .94, V+.16+t*.85, max(0, Z*(1-t)-1), Z*(1-t)+1, 'wl5' if i % 2 else 'wl3', 'wl1', 'ws1', occ=False)
    s.occ.append(('T', E+4, -n, U+n, 0, V+.42)); s.shadows(); s.lines(); return s.outline().trim()
def cow_shed():
    s = Iso(150, 150, 40, 100); U, V, E = 3.4, 2.4, 42; vm = 1.05; R, K = 71., 17.
    straw = lambda u, v, z: np.where(hsh(np.floor(u*9), np.floor(v*7), 2) % 3 == 0, C['or4'], np.where(hsh(np.floor(u*13), np.floor(v*9), 4) % 4 == 0, C['ta2'], C['or2'])); s.put('T', 1, lambda u, v, z: (u >= 0) & (u <= U) & (v >= 0) & (v <= V), straw)
    s.put('R', .1, lambda u, v, z: (u >= 0) & (u <= U) & (z >= 0) & (z <= E+8), lambda u, v, z: logs(u*14+31, z, False, 6)[0]); s.put('L', U-.05, lambda u, v, z: (v >= 0) & (v <= V) & (z >= 0) & (z <= E+4), lambda u, v, z: logs(v*12+50, z, False, 8)[0])
    s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= V) & (z >= 0) & (z <= R-K*np.abs(v-vm)-3), lambda u, v, z: logs(v*12+20, z, False, 4)[0])
    s.put('L', 0, lambda u, v, z: (np.abs(v-vm) < .3) & (z > 45) & (z < 54), lambda u, v, z: np.where((np.abs(v-vm) < .2) & (z > 46.6) & (z < 52.4), C['ln0'], C['ws4']), bias=1)
    s.put('R', V, lambda u, v, z: (u >= 2.1) & (u <= U) & (z >= 0) & (z <= 13), lambda u, v, z: logs(u*14+5, z, True, 3)[0]); s.box(2.08, V-.1, U, V+.06, 12, 15, 'wl5', 'wl2', 'ws2')
    for u in (.08, 2.1, U-.08): s.post(u, V, 0, E+1, 6)
    s.box(-.2, V-.12, U+.2, V+.1, E-4, E+2, 'wl4', 'wl2', 'ws2', hi='wl5', hil='ws4', occ=False); s.cap('L', -.21, V, E-1, 3)
    n = .45; s.put('Sv', (R+K*vm, -K), lambda u, v, z: (u >= -n) & (u <= U+n) & (v >= vm) & (v <= V+.45), lambda u, v, z: tiles((v-vm)*26, u*14+9, True, 21))
    s.put('L', -n, lambda u, v, z: (v > -.35) & (v < V+.45) & (z <= R-K*np.abs(v-vm)+1) & (z >= R-K*np.abs(v-vm)-5), lambda u, v, z: np.where(z > R-K*np.abs(v-vm)-1.2, C['rs3'], C['ws2'])); s.put('R', V+.45, lambda u, v, z: (u >= -n) & (u <= U+n) & (z <= R-K*(V+.45-vm)+.6) & (z >= R-K*(V+.45-vm)-3.4), 'wl1')
    s.box(-n-.05, vm-.12, U+n+.05, vm+.12, R-1, R+3, 'rl4', 'rl2', 'rs2'); s.stamp(1.1, V-.35, 1, ['...L.oL...','..LoLooLo.','.oLooLoooL','LoooLoooo.','oodoooodoo','.ddoddddd.'], dict(L='or5', o='or3', d='or1'), -5, -5)
    s.occ.append(('T', E+6, -n, U+n, 0, V+.45)); s.shadows(); s.lines(); return s.outline().trim()
def trough(full=True):
    s = Spr(50, 40, 12, 28); G.box(s, 0, 0, 1.6, .7, 0, 8, slats=(4.2,), top=False); P = s.P; T = lambda d, z: s.mask([P(d,d,z),P(1.6-d,d,z),P(1.6-d,.7-d,z),P(d,.7-d,z)]); s.fill(T(0, 8), 'wl4'); I = T(.12, 8); s.fill(I, 'ws0' if not full else 'te0'); u, v = s.floor(8); s.fill(I & (v < .2), 'ln2' if not full else 'sk1')
    if full: s.fill(I & (np.abs(v-.38) < .05) & (np.sin(u*9) > .1), 'te1')
    s.line(P(0,.7,8), P(1.6,.7,8), 'wl5'); s.line(P(0,0,8), P(0,.7,8), 'ws5')
    for u0 in (.3, 1.25): [s.px(*P(u0, .7, z), 'sk1') for z in range(1, 8)]; [s.px(P(u0, .7)[0]+1, P(u0, .7, z)[1], 'sk0') for z in range(1, 8)]
    return s.outline().trim()
def fence_post(h=20): s = Spr(20, 40, 10, 34); G.post(s, 10, 34, h); return s.outline().trim()
def rail(axis='u', i=0):
    s = Spr(40, 50, 12, 34); x1, y1 = (14, -8) if axis == 'u' else (12, 8)
    for zz in (14.5, 6):
        for x in range(x1+1): t = x/x1; y = y1*t-zz+1.1*np.sin(np.pi*t); [s.px(12+x, 34+y-1+j, c) for j, c in enumerate(('wl5' if (x//5+i) % 4 else 'wl4', 'wl2', 'wl0'))]
    return s.outline().trim()
def plank(i=0):
    s, u, v, m = tile_uv(2); k = np.floor(u*3.999+.001).astype(int); h = hsh(k, i, 9); m = (u > .02) & (u < .98) & (v > .04+.03*(h % 3)) & (v < .97-.03*(h//3 % 3)); q = np.where(h % 3 == 0, C['wl4'], np.where(h % 3 == 1, C['rl2'], C['wl3'])); q = np.where((u*3.999) % 1 < .24, C['wl1'], q); q = np.where(((u*3.999) % 1 > .74), np.where(h % 3 == 1, C['rl4'], C['wl5']), q); s.a[m] = q[m]
    lo = roll(m, 0, 1) & ~m; s.a[lo] = C['wl0']; return s.trim()
def cursor(ok=True):
    s = Spr(30, 21, 2, 10); c = 'wh3' if ok else 'rp1'; d = 'ln2'
    for (x, y), k in ((s.P(0, 0), 0), (s.P(1, 0), 1), (s.P(1, 1), 2), (s.P(0, 1), 3)):
        for t in np.linspace(0, .28, 6):
            for a in (((0,0),(1,0)), ((0,0),(0,1)), ((1,0),(1,1)), ((1,0),(0,0)), ((1,1),(1,0)), ((1,1),(0,1)), ((0,1),(0,0)), ((0,1),(1,1)))[2*k:2*k+2]:
                X, Y = s.P(a[0][0]+(a[1][0]-a[0][0])*t, a[0][1]+(a[1][1]-a[0][1])*t); s.px(X, Y+1, d) if s.a[min(int(Y+1), 20), int(np.clip(X, 0, 29))] != C[c] else None; s.px(X, Y, c)
    return s.trim()
def log_item(): return A(['..ddwwwwww..','.LLdbbbbbbw.','LrrLdbbwbbbw','LrLLdbbbbbbb','.LLddbbbbbb.'], dict(L='wl5', r='wl2', d='wl0', w='wl3', b='wl1'))
def A(rows, key): return ascii_spr(rows, key, len(rows[0])//2, len(rows)-1).outline().trim()
def sapling(): return A(['...ll...','..lLLl..','.llLll..','..mlllL.','.mmmll..','...bm...','...b....','..dbd...'], dict(l='lf3', L='lf5', m='lf1', b='wl1', d='ln3'))
# ---------- icons, 12 x 12 or less
def icons():
    g = dict(s='sk0', S='sk1', T='sk2', W='wh3', h='wl4', H='wl2', o='or2', O='or4', d='or0', g='pl1', G='pl3', y='or5', r='rp1', R='rp3', c='wh1', C='wh2', b='wl1', B='wl0', t='te0', L='te1', k='ln3', n='gr3', N='gr5', p='rp4', v='lf5')
    I = dict(axe=['.W....hH..','WSs..shHs.','WSSssshHss','WSSSSshHsT','WSSssshHsT','WSs..shHs.','.W....hH..','......hH..','......hH..','......hb..','......hH..','......Hk..'],
     hoe=['..TSSSShHs','.TWWWSshHs','TWWSsk.hH.','WWS....hH.','WS.....hH.','W......hb.','.......hH.','.......hH.','.......hH.','.......hb.','.......hH.','.......Hk.'],
     ham=['TSSSSSSss.','TWWSSSSSsk','TWSSSSSSsk','TSSSSSSssk','.sskhHkss.','....hH....','....hH....','....hH....','....hb....','....hH....','....Hk....'],
     bag=['...bbbb...','..b....b..','.bhhhhhhb.','bhWhhhhHHb','bhhhhhhHHb','bbbbyybbbb','bhhhyyhHHb','bhhhhhhHHb','bHhhhhHHHb','.bbbbbbbb.'],
     can=['...hhh....','..h...h...','.sSSTTh..T','.sSSSTT.TW','.sSSSSTTT.','.sSSSST...','..sSSS....'], wood=['..kbbbbbb.','.hhkbbbbbb','hHHhkbbHbb','hHhhkbbbbb','.hhkkbbbb.'], hay=['..y.O.y..','.yOyOyOy.','.oOyOyOo.','..rrrrr..','.oOyOyOo.','oOyOOyOyo','oddOodOdo'], coin=['..yyy..','.yNyyo.','yNyOyod','yyyOyod','yyyOyod','.oyyod.','..ddd..'],
     carrot=['....G.G','..G.gG.','...GgG.','..OOg..','.OOo...','OoO....','oo.....'], cabbage=['..NNN..','.NnnnG.','GNnNnnG','GnnNnnG','gGnnnGg','.ggGgg.'], pumpkin=['....g...','...gg...','.oOoOOy.','oOodOdOy','oOodOdOO','doodOdOo','.ddoddo.'], wheat=['..y.y..','.yOyOy.','.OyOyO.','..OOO..','...o...','..rrr..','..ooo..'],
     apple=['...k...','..kgG..','.rRrRp.','rrRRRpR','rrRRRRR','.rrRRR.','..rrr..'], orange=['...g...','..gG...','.oOOOy.','oOOOOyO','ooOOOOO','.ooOOO.','..ooo..'], egg=['..W..','.CWW.','cCCWW','cCCCC','ccCC.'], milk=['..hhh..','..SWT..','..CWW..','.cCWWW.','.cCCWW.','.cCCWW.','.ccCCC.'], wool=['..CWW..','.CWWcWW','CCcWWWW','cCWWcCW','ccCCCC.','.cccc..'],
     honey=['.hhhhh.','..ccc..','.oOyyC.','oOOyyyC','oOOOyyO','dooOOOo','.ddooo.'], bread=['...OOO..','..OyOyO.','.oOOyOOo','oOyOOOoo','ooOOoood','.ddddd..'], drop=['...L...','...L...','..tLL..','.ttLLL.','.ttLWL.','.sttLL.','..stt..'], food=['...k...','..kgG..','.rRrRp.','rrRRRpR','rrRRRRR','.rrRRR.','..rrr..'], heart=['.rR.RR.','rRRRRpR','rRRRRRR','.rRRRR.','..rRR..','...r...'],
     sapling=['..vG..','.vGvG.','..gG..','...h..','.khhk.'], hen=['..rr....','.WWC....','oWkC..C.','.rWWCCWC','.cWWcWWC','..cccc..','...oo...'], cow=['B......B','.bCCCCb.','bbCCCbbb','.kCCkbb.','.bCCbbb.','.pppppR.','.pkpkpR.','..ppp...'], sheep=['.CWWWW..','CWWWWWW.','CWkbbkWW','.CbbbbW.','..kbbk..','..bbbb..','...pp...'],
     fence=['hk....hk','hkhhhhhk','hkHHHHhk','hk....hk','hkhhhhhk','hkHHHHhk','hk....hk'], lamp=['..kkkk..','.kyWyk..','.kOyOk..','..kkk...','...h....','...h....','...h....','..khk...'], barrel=['.ttLLt.','kbhhhHk','sSSSSTs','kbhhhHk','kbhhhHk','sSSSSTs','.kbhHk.'], trough=['k......k','htLLtttH','hhhhhhhH','bbbbbbbB','.k....k.'], plank=['..hhhh.','.hhhhk.','kkkkk..','.HHHHk.','hhhhk..','kkkk...'],
     coop=['...cc....','..cCCc...','.cCCCCc..','cCCCCCCc.','.bkkkbb..','.bkkkbb..','.bkkkbb..'], shed=['..cccccc..','.cCCCCCCc.','cCCCCCCCCc','.h.....h..','.h.y.y.h..','.hyOyOyh..'], moon=['..yy..','.yy...','yyy...','yyy...','.yyyy.','..yy..'], sun=['..y..y.','...yy..','y.yOOy.','..yOOy.y','...yy..','..y..y.'])
    out = {'i_'+k: ascii_spr(r, g, 0, 0).outline().trim() for k, r in I.items()}
    for k, c in (('carrot', ('or1','or3')), ('cabbage', ('pl2','gr3')), ('pumpkin', ('or0','or2')), ('wheat', ('ta2','or5'))):      # paper packet, coloured fold, the crop drawn on the front
        q = ascii_spr(['AAAAAAAAAAA','aaaaaaaaaaa','CCCCCCCCCCc','CCCCCCCCCCc','CCCCCCCCCCc','CCCCCCCCCCc','CCCCCCCCCCc','CCCCCCCCCCc','CCCCCCCCCCc','CCCCCCCCCCc','CCCCCCCCCCc','ccccccccccc'], dict(C='wh2', c='rl3', a=c[0], A=c[1]), 0, 0).outline().trim(); q.ox = q.oy = 0
        m = ascii_spr(I[k], g, 0, 0); m.ox = m.oy = 0; q.blit(m, (q.w-m.w)//2, 3+(q.h-3-m.h)//2); out['i_seed_'+k] = q
    for q in out.values(): q.ox = q.oy = 0
    return out
def everything():
    S = {}
    for fn, nm in ((cow, 'cow'), (sheep, 'sheep')):
        for fc, b, fl in (('se', 0, 0), ('sw', 0, 1), ('ne', 1, 0), ('nw', 1, 1)):
            for f in range(4): S['%s_%s_%d' % (nm, fc, f)] = fn(b, fl, f)
            if not b: S['%s_%s_eat' % (nm, fc)] = fn(b, fl, 0, True)
            if nm == 'sheep':
                for f in range(4): S['shorn_%s_%d' % (fc, f)] = fn(b, fl, f, False, True)
                if not b: S['shorn_%s_eat' % fc] = fn(b, fl, 0, True, True)
    for c in 'wb':
        for p in range(4): S['hen_%s_l%d' % (c, p)] = hen(c, p); S['hen_%s_r%d' % (c, p)] = hen(c, p, True)
    for n in VIS:
        for st in range(3): S['v_%s_r%d' % (n, st)] = visitor(n, st, n == 'bear' or n == 'fox' and False); S['v_%s_l%d' % (n, st)] = visitor(n, st, not (n == 'bear'))
    for i in range(3): S['soil_%d' % i] = soil(i); S['wet_%d' % i] = soil(i, True); S['plank_%d' % i] = plank(i)
    for sd in ('vb', 'ub', 'uf', 'vf'):
        for i in range(3): S['edge_%s_%d' % (sd, i)] = soil_edge(sd, i)
    for k in ('carrot', 'cabbage', 'pumpkin', 'wheat'):
        for st in range(4):
            for i in range(3): S['crop_%s_%d_%d' % (k, st, i)] = crop(k, st, i)
    S.update(hen_house=hen_house(), cow_shed=cow_shed(), trough_full=trough(), trough_dry=trough(False), rain_full=G.barrel('water'), rain_dry=G.barrel('dry'), fence_post=fence_post(), rail_u=rail('u'), rail_v=rail('v'), cursor=cursor(), cursor_bad=cursor(False), log=log_item(), sapling=sapling(), young=W.pine(5, 48))
    S.update(icons()); return S
if __name__ == '__main__':
    import sys; S = everything(); g = Spr(330, 900); g.a[:] = C['gr4']; x = y = 4; rh = 0
    for n, s in S.items():
        if x+s.w > 326: x = 4; y += rh+4; rh = 0
        g.blit(s, x+s.ox, y+s.oy); x += s.w+4; rh = max(rh, s.h)
    im = RGB[g.a[:y+rh+4]]; print(len(S), im.shape); pix.write(sys.argv[1]+'/farm1.png', pix.up(im[:im.shape[0]//2], 4)); pix.write(sys.argv[1]+'/farm2.png', pix.up(im[im.shape[0]//2:], 4))
