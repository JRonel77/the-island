"""What the later steps live on: a shingle bank, wild onions, green stone, and the farmyard."""
import math, numpy as np
from sprite import *; from iso import *; import art_gather as AG, art_home as AH, art_farmer as AF
from art_home import pole, stone, thatch, site
def shingle(k):
    """a low bank of round stones the river has rolled down, big ones on top"""
    s = Spr(76, 44, 38, 30); rng = np.random.default_rng(31+k); s.fill(s.disc(38, 25, 32, 8.4), 'ss0')
    L = []
    for _ in range(1500):
        x, y = rng.uniform(8, 68), rng.uniform(17, 36); q = ((x-38)/31)**2+((y-27)/8.6)**2; r = rng.uniform(2.6, 4.6)*(1.12-.35*q)
        if q < 1 and all(math.hypot(x-a, (y-b)*1.5) > (r+c)*.74 for a, b, c in L): L.append((x, y, r))
    for x, y, r in sorted(L, key=lambda q: q[1]): h = 5*(1-((x-38)/31)**2-((y-27)/8.6)**2); AG.pebble(s, x, y-h, r, r*.78, int(x*7+y) % 2)
    return s.outline().trim()
def wonion(k):
    """round leaves in a tuft, a pale ball of flowers"""
    s = Spr(28, 34, 14, 29); rng = np.random.default_rng(5+k)
    for i, (dx, h) in enumerate(((-6, 11), (-3, 15), (0, 13), (3, 16), (6, 10), (-4, 8), (5, 8))):
        for j in range(h): q = j/h; s.px(14+dx*.35+dx*q*q*.9, 28-j, 'pl1' if i % 3 == 0 else 'gr0' if q < .4 else 'gr2')
    for x, y in ((9, 10+k), (19, 8))[:2-k % 2]:
        [s.px(14+(x-14)*j/16, 26-(26-y)*j/16, 'gr1') for j in range(16)]; m = s.disc(x, y, 3.2, 3); s.fill(m, 'rp4'); s.fill(m & (s.X > x), 'rp5'); s.fill(m & (s.Y > y+1), 'rp3'); s.px(x, y-1, 'wh3'); s.px(x+2, y, 'wh2')
    s.fill(s.disc(14, 28, 3.6, 1.8), 'wh1'); s.px(13, 27, 'wh3'); s.px(16, 28, 'rp4'); return s.outline().trim()
def ore(k):
    """a broken block of rock with bands of green copper stone, chips at its foot"""
    s = Spr(60, 48, 30, 38); f = -1 if k else 1; X = lambda x: 30+f*x
    for x, y, a, b, t in ((-9, 28, 10, 9, 0), (8, 27, 11, 10, 1), (-1, 21, 11, 10, 1), (13, 33, 6.5, 5, 0), (-14, 34, 6, 4.6, 1)): stone(s, X(x), y, a, b, t)
    rng = np.random.default_rng(8+k); face = s.a >= 0
    for cx, cy, a, b in ((-10, 26, 5.4, 3), (-3, 19, 5, 3.4), (5, 25, 6.4, 3), (11, 21, 3.4, 2.4), (-1, 30, 4, 2.2), (4, 15, 3, 2)):
        for y in range(int(cy-b-1), int(cy+b+2)):
            for x in range(int(X(cx)-a-1), int(X(cx)+a+2)):
                q = ((x-X(cx))/a)**2+((y-cy)/b)**2+.35*math.sin(x*1.7+y*2.3)
                if q < 1 and face[y, x] and s.a[y, x] != C['ln1']: d = (x-X(cx))*.5-(y-cy); s.a[y, x] = C['te1' if d > 1.6 else 'gr0' if q > .72 else 'te0']
                if q < .1 and face[y, x] and (x+y) % 3 == 0: s.a[y, x] = C['te2']
    for x, y, c in ((-20, 38, 'te0'), (-19, 38, 'te1'), (-6, 38, 'ss2'), (-5, 38, 'te1'), (3, 39, 'te0'), (4, 39, 'te2'), (18, 39, 'ss1'), (22, 37, 'te1')): s.px(X(x), y, c); s.px(X(x), y+1, 'ln2')
    return s.outline().trim()
def onion_cut(): s = Spr(16, 10, 8, 7); [s.px(x, y, c) for x, y, c in ((5, 6, 'pl1'), (6, 5, 'pl1'), (8, 6, 'gr0'), (9, 5, 'gr2'), (10, 6, 'pl0'), (7, 7, 'ta0'), (8, 7, 'ta1'), (9, 7, 'ta0'))]; return s.trim()
def ore_cut(k=0): s = Spr(44, 26, 22, 18); [stone(s, *q) for q in ((12, 15, 6, 4.4, 0), (24, 13, 8, 5.6, 1), (33, 17, 5, 3.6, 0), (20, 19, 4.4, 3, 1))]; [s.px(x, y, 'te1') for x, y in ((21, 12), (22, 12), (27, 14), (13, 14), (33, 16))]; return s.outline().trim()
def ground(): P = {'shingle%d' % k: shingle(k) for k in range(2)}; P.update({'wonion%d' % k: wonion(k) for k in range(2)}); P.update({'ore%d' % k: ore(k) for k in range(2)}); P.update(c_wonion=onion_cut(), c_ore=ore_cut()); return P
# ---------- the field. One bed is one tile; its corner is the anchor. Crops stand in two rows, so that you can walk between them
import art_farm as FA
def blade(s, x, y, h, bend, tones):
    for j in range(h): q = j/max(h-1, 1); s.px(round(x+bend*q*q), y-j, tones[0] if q < .3 else tones[1] if q < .75 else tones[2])
def plant(k, st, i, rng):
    """one plant; its foot is the anchor"""
    s = Spr(30, 40, 14, 32); x, y = 14, 32; r = lambda a, b: int(rng.integers(a, b+1))
    if st == 0: s.px(x, y, 'ln2'); s.px(x+1, y, 'ws0'); s.px(x, y-1, 'wl2'); return s
    if st == 1:
        for a, b in {'barley': ((-2, -1), (0, 0), (2, 1)), 'onion': ((-1, -1), (1, 1))}.get(k, ()): blade(s, x+a, y, r(3, 5), b, ('pl1', 'pl2', 'gr3'))
        if k in ('radish', 'peas'): [s.px(x+a, y+b, c) for a, b, c in ((0, 0, 'pl0'), (0, -1, 'pl1'), (-1, -2, 'gr2'), (1, -2, 'gr3'), (-2, -3, 'gr3'), (2, -3, 'gr4'), (-2, -2, 'pl2'), (2, -2, 'gr2'))]
        return s
    ripe = st == 3
    if k == 'barley':
        T = ('pa1', 'pa2', 'pa2') if ripe else ('pl1', 'pl2', 'gr3')
        for a, b in ((-4, -2), (-2, -1), (0, 0), (2, 1), (4, 2)):
            h = r(12, 15) if ripe else r(7, 10); blade(s, x+a, y, h, b, T)
            if ripe:
                hx, hy = round(x+a+b), y-h
                for j, c in enumerate(('or4', 'or5', 'or4', 'pa1', 'ta1')): s.px(hx, hy-3+j, c); s.px(hx+1, hy-2+j, 'ta2' if j % 2 else 'pa2')
                s.px(hx-1, hy-5, 'pa2'); s.px(hx+1, hy-6, 'pa2'); s.px(hx+2, hy-4, 'pa2')
    elif k == 'onion':
        for a, b in ((-2, -3), (-1, -1), (0, 1), (1, 2), (2, 4)): blade(s, x+a*.6, y-(3 if ripe else 0), r(9, 12) if ripe else r(6, 8), b, ('pl1', 'gr0', 'gr2'))
        if ripe: m = s.disc(x, y-1, 3.4, 2.9); s.fill(m, 'or1'); s.fill(m & (s.X > x), 'or3'); s.fill(m & (s.X < x-1.5), 'bk1'); s.px(x+1, y-3, 'or5'); s.px(x, y-4, 'wh1')
    elif k == 'radish':
        L = ((-5, -3), (-3, -6), (0, -7), (3, -6), (5, -3)) if ripe else ((-3, -2), (-1, -4), (2, -4), (3, -2))
        for n, (a, b) in enumerate(L):
            m = s.disc(x+a, y+b-(2 if ripe else 0), 2.6 if ripe else 1.9, 1.9); s.fill(m, 'pl2' if n % 2 else 'gr2'); s.fill(m & (s.Y > y+b-(2 if ripe else 0)), 'pl1'); s.px(x+a+1, y+b-1-(2 if ripe else 0), 'gr4'); s.path([(x, y-2), (x+a*.6, y+b*.6)], 'pl3')
        if ripe: m = s.disc(x, y-1, 3.2, 2.7); s.fill(m, 'rp3'); s.fill(m & (s.X > x), 'rp4'); s.fill(m & (s.Y > y), 'rp2'); s.px(x+1, y-3, 'wh3')
    elif k == 'peas':
        H = 19 if ripe else 11
        pole(s, x-3, y, x, y-H, 1.4, ('sl1', 'rl2', 'rl3')); pole(s, x+4, y, x, y-H, 1.4, ('sl1', 'rl2', 'rl3'))
        for j in range(1, H-1, 2 if ripe else 3):
            a = round(3.4*math.sin(j*1.1+i)*(1-j/H*.5)); m = s.disc(x+a, y-j, 2.2, 1.7); s.fill(m, ('pl2', 'gr2', 'pl1')[j % 3]); s.px(x+a+1, y-j-1, 'gr4')
        if ripe:
            for a, b in ((-4, -6), (3, -9), (-1, -13), (4, -4)): [s.px(x+a+c, y+b+d, t) for c, d, t in ((0, 0, 'gr5'), (0, 1, 'gr4'), (1, 1, 'gr5'), (1, 2, 'gr3'), (0, -1, 'pl0'))]
        else: [s.px(x+a, y+b, 'wh3') for a, b in ((-2, -7), (3, -5))]
    return s
def soft(q):
    """a leafy plant gets a green edge, not a brown one"""
    a = q.a; m = a >= 0; p = np.pad(m, 1); e = ~m & (p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]); q.a[e] = C['pl0']; return q
def row(k, st, r):
    """three plants of one row, drawn from the bed's left corner"""
    s = Spr(64, 60, 16, 44); rng = np.random.default_rng(st*7+r*3+len(k)); v = (.27, .77)[r]
    for i, u in enumerate((.86, .52, .18)): q = plant(k, st, i, rng); x, y = s.P(u+rng.uniform(-.04, .04), v); s.blit(q if st < 2 else soft(q) if k == 'peas' else q.outline(), round(x), round(y))
    if st == 4: pass
    return s.trim()
def withered(r):
    s = Spr(64, 60, 16, 44); rng = np.random.default_rng(40+r)
    for u in (.86, .52, .18):
        q = Spr(30, 40, 14, 32); [blade(q, 14+a, 32, int(rng.integers(3, 6)), b, ('ta0', 'ta1', 'ta2')) for a, b in ((-2, -4), (0, 3), (2, 4))]; x, y = s.P(u, (.27, .77)[r]); s.blit(q.outline(), round(x), round(y))
    return s.trim()
def bed(wet): return FA.soil(0, wet).trim()
def rim(side):
    """grass creeping over one side of a bed. Only drawn where no other bed touches it"""
    return FA.soil_edge(side, 1).trim()
def field():
    P = {'bed0': bed(False), 'bed1': bed(True)}; P.update({'rim_'+q: rim(q) for q in ('vb', 'ub', 'uf', 'vf')})
    for k in ('radish', 'peas', 'barley', 'onion'):
        for st in range(4):
            for r in range(2): P['cr_%s%d_%d' % (k, st, r)] = row(k, st, r)
    for r in range(2): P['cr_dead_%d' % r] = withered(r)
    return P
# ---------- buildings of the yard
def heap_box(state='', t=False):
    """four posts, sticks laid crosswise between them, and what is rotting inside"""
    U, V, H = (1.1, 1.3, 15) if t else (1.3, 1.1, 15); s = Spr(62, 58, 13, 34); P = lambda u, v, z=0: (s.ox+14*u+12*v, s.oy+8*(v-u)-z)
    post = lambda u, v: pole(s, *P(u, v), *P(u, v, H+3), 3, ('wl0', 'wl2', 'wl4')); 
    for z in (3, 7, 11): pole(s, *P(-.05, 0, z), *P(U+.05, 0, z), 2.6, ('ws1', 'wl1', 'wl2')); pole(s, *P(U, -.05, z+1.5), *P(U, V+.05, z+1.5), 2.6, ('ws1', 'wl1', 'wl2'))
    post(0, 0); post(U, 0)
    if state:
        T = ('pl1', 'gr2', 'pa1') if state == 'full' else ('ln2', 'ws0', 'ws1')
        for j in range(34):
            for i in range(62):
                X, Y = i-s.ox, j+4-s.oy; z = 11; u = (8*X-12*(Y+z))/208; v = (8*X+14*(Y+z))/208
                if .05 < u < U-.05 and .05 < v < V-.05: h = hsh(np.floor(u*12), np.floor(v*9), 4) % 7; d = int(4*math.sin(math.pi*u/U)*math.sin(math.pi*v/V)); [s.px(i, j+4-e, T[0] if h < 2 else T[2] if h > 5 else T[1]) for e in range(d+1)]
    for z in (2.5, 7, 11.5): pole(s, *P(0, -.05, z), *P(0, V+.05, z), 2.8, ('ws1', 'ws3', 'wl2')); pole(s, *P(-.05, V, z+1.2), *P(U+.05, V, z+1.2), 2.8, ('wl1', 'wl3', 'wl5'))
    post(U, V); post(0, V); return s.outline().trim()
def oven(hot=False, t=False):
    """a clay dome on a base of field stones, with an arched mouth and a lid of wood beside it"""
    from art_cabin import stones; U, V, H = (1.5, 1.7, 11) if t else (1.7, 1.5, 11); d = -1 if t else 1; s = Iso(90, 84, 20, 52)
    s.box(0, 0, U, V, 0, H, lambda u, v, z: np.where(hsh(np.floor(u*4), np.floor(v*4), 2) % 4 == 0, C['sl3'], C['rl2']), lambda u, v, z: stones(u*14, z, True, 4), lambda u, v, z: stones(v*12+30, z, False, 6), hi='rl3', hil='sl2'); s.lines(); o = s.outline()
    cx, cy = s.P(U/2, V/2, H); cy += 2; a, h = 15.5, 19
    for j in range(o.h):
        for i in range(o.w):
            x, y = (i-cx)/a, (cy-j)/h; low = -.42*math.sqrt(max(0, 1-x*x))
            if abs(x) <= 1 and low <= y <= math.sqrt(max(0, 1-x*x))**.9:
                L = .62*x+.55*y+.05*math.sin(i*1.3+j*.9); n = hsh(np.array(i//3), np.array(j//2), 5) % 11; o.px(i, j, 'ta0' if L < -.32 else 'ta1' if L < 0 else 'ta2' if L < .42 else 'pa1' if L < .8 else 'pa2')
                if n == 0: o.px(i, j, 'ta1' if L > 0 else 'ws3')
    f = d; d = np.zeros((o.h, o.w), bool)
    for j in range(o.h):
        for i in range(o.w): x, y = (i-cx)/a, (cy-j)/h; d[j, i] = abs(x) <= 1 and -.42*math.sqrt(max(0, 1-x*x)) <= y <= math.sqrt(max(0, 1-x*x))**.9
    e = d & ~(np.roll(d, 1, 0) & np.roll(d, -1, 0) & np.roll(d, 1, 1) & np.roll(d, -1, 1)); o.a[e] = C['ln3']
    mx, my = cx+4.5*f, cy+4.5
    for j in range(o.h):
        for i in range(o.w):
            x, y = i-mx, my-j-.25*(i-mx)*f
            if -1 <= y and (x/6.4)**2+(max(y, 0)/9.6)**2 < 1: o.px(i, j, 'ln3' if (x/4.7)**2+(max(y, 0)/7.6)**2 >= 1 else ('or1' if y < 2 else 'or3' if y < 3.4 else 'rp1') if hot else 'ln1' if y > 1 else 'ws0')
    for x, y, c in ((-6, 15, 'ws2'), (-5, 14, 'ws2'), (-4, 13, 'ws2'), (5, 16, 'ta1'), (6, 15, 'ta1'), (7, 13, 'ta1')): o.px(cx+x, cy-y, c)
    return o.outline().trim() if False else o.trim()
def buildings():
    P = field(); P.update(compost_heap=heap_box(), compost_heap_full=heap_box('full'), compost_heap_ripe=heap_box('ripe'), oven=oven(), oven_hot=oven(True), site_oven=site(1.7, 1.5)); return P
def shadows(): return dict(sh_b_compost_heap=AH.shadow(1.3, 1.1, 14), sh_b_oven=AH.shadow(1.7, 1.5, 26))
G = dict(AH.G, j='rp1', J='rp3', i='rp4', z='ws1', Z='ta0')
I = dict(
 radish=['..nG.Gn...', '.nGn.nGn..', '..nGGGn...', '...GgG....', '...JiJ....', '..JiiWJ...', '..JJiiJ...', '..jJJJj...', '...jJj....', '....w.....', '....w.....'],
 peas=['......nN..', '....nNNn..', '...nNPNn..', '..nNPPn...', '..nPNPn...', '.nNPPn....', '.nPPNn....', 'nNNNn.....', 'GnnG......', 'G.........'],
 barley=['......y.y.', '.....yOy..', '..y.yOPy..', '.yOyyPOy..', 'yOPyOPy...', '.yPOyoy...', '..yoyPt...', '...tot....', '...to.....', '..to......', '..t.......'],
 onion=['....n.....', '...nGn....', '...GnG....', '....C.....', '...uOu....', '..uOOyu...', '.uuOOyOu..', '.uuOOOOu..', '.ruuOOu...', '..ruuu....', '...www....'],
 chestnut=['....dH....', '...HHHH...', '..HuHHlH..', '.HuuHHHlH.', '.HuHHHHHH.', '.dHHHHHHd.', '.dddHHddd.', '..CCCCCC..'],
 roast_chestnuts=['...w..w...', '..w..w....', '...HH.HH..', '..HuyHyyH.', '.HuyyHuHH.', '.dHuHHHyH.', '.ddHHdHHd.', '..dddddd..'],
 stone_hoe=['.STTTs....', 'sSSTTTvHh.', '.ssSSvVHd.', '...ss.hHd.', '.....hHd..', '.....hH...', '....hHd...', '....hH....', '...hHd....', '...hH.....', '..hHd.....', '..hH......'],
 quern=['...hh.....', '...HH.....', '...HH.....', '.STHHTTT..', 'sSSTTTTTS.', 'sSSSSSSSS.', '.ssssssss.', 'STTTTTTTTT', 'sSSSSSSSSS', '.ssssssss.'],
 flour=['....vVv...', '...vVcv...', '..CWWWWC..', '.cCWWWWCc.', '.cCCWWCCc.', 'xcCCCCCCcx', 'xcCCPCCCcx', 'xccCCCCccx', '.xxccccxx.'],
 bread=['...OOOO...', '.OOyyyyOO.', 'uOyuOyuOyu', 'uOOuOOuOOu', 'ruOOOOOOur', 'rruuuuuurr', '.rrrrrrrr.'],
 bed=['.....GG....', '...GGzzGG..', '.GGzoZzoGG.', 'GzoZzoZzzGG', 'GGzzoZzoZzG', '.GGzoZzzGG.', '...GGzoGG..', '.....GG....'],
 compost=['....zZz...', '..zZzgzZ..', '.zZgzZzgz.', 'zzZzzgzZzz', 'KzzgzZzzgK', '.KKzzzzKK.', '...KKKK...'],
 compost_heap=['H........H', 'HHggnggnHH', 'HlllllllHd', 'H.zgzzg.Hd', 'HlllllllHd', 'H.zzgzz.Hd', 'HlllllllHd', 'H........H'],
 oven=['....qooo..', '...qooPPo.', '..qooooPPo', '..qokkkooo', '..qkOOkooo', '.sSkOykTTs', '.SsSTsSTsS', '.sSsSSsSss'],
 drop=['....E.....', '....E.....', '...EEe....', '..EWEEe...', '..EWEEe...', '.EEEEEee..', '.EEEEEee..', '..EEEee...', '...eee....'])
def icons(): return AH.icons(I, G)
def everything(): P = ground(); P.update(buildings()); P.update(shadows()); P.update(icons()); return P
if __name__ == '__main__':
    import sys; AH.sheet(everything(), sys.argv[1], 330, 4)
