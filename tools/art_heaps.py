"""What a material looks like when it lies on the ground: a few of it, and a lot of it. One of it is the picture from the bag.
Names: d_<thing>2 a few, d_<thing>3 a lot. Things that were bundles or heaps already get their larger sizes here too."""
import math, numpy as np
from sprite import *; from iso import *
import art_gather as AG, art_home as AH, art_store as AS, art_yard as AY, art_lodge as AL
KEYS = {}; GREEN = ('pl2', 'pl3', 'gr3')                       # fresh bamboo, as its logs are
for m in (AH, AY, AS, AL):
    for k, r in m.I.items(): KEYS[k] = (r, m.G)
def one(k, skip=0):
    """a single thing, without the steam that a picture in the bag may have above it"""
    if k in ('cord', 'axehead', 'shells'): q = AG.icons()['i_'+k]
    else: r, g = KEYS[k]; q = ascii_spr(r[skip:], g, 0, 0).outline().trim()
    q.ox, q.oy = q.w//2, q.h-1; return q
def flip(q): t = Spr(q.w, q.h, q.w-1-q.ox, q.oy); t.a = q.a[:, ::-1].copy(); return t
def lay(L, w=96, h=80):
    """finished pictures, the far ones first; each keeps its own dark edge"""
    s = Spr(w, h, w//2, h-16)
    for q, x, y in L: s.blit(q, s.ox+x, s.oy+y)
    return s
def leaves(s, w, dy=0):
    """broad leaves under food, so that it does not lie in the dirt"""
    t = Spr(s.w, s.h, s.ox, s.oy); n = 5 if w > 16 else 3
    for i in range(n):
        x = s.ox+(i-(n-1)/2)*w*1.5/n; y = s.oy-2+dy+(2 if i % 2 else -2); a, b = w*.52, 5.2; m = t.disc(x, y, a, b); t.fill(m, 'gr0'); t.fill(m & (t.Y < y-1.6), 'gr2'); t.fill(m & (np.abs(t.Y-y-(t.X-x)*.08) < .55), 'gr3')
        for j in range(-3, 4): t.px(x+j*a/4, y+2, 'pl0')
    o = t.outline(); q = s.a >= 0; o.a[q] = s.a[q]; return o
def rows(q, few, food=False, many=((-13, -9), (0, -10), (13, -8), (-7, -13), (7, -14), (-18, -3), (-6, -3), (6, -4), (18, -2), (0, -9), (-11, 1), (1, 2), (12, 2))):
    """things of one kind put down side by side, and on top of each other where they lie well"""
    f = q.w/13.; g = q.h/11.; P = [((-6, -4), (6, -5), (0, 1)), many][0 if few else 1]
    if not few: P = sorted(P, key=lambda p: p[1])
    s = lay([(flip(q) if (i*5) % 3 == 1 else q, round(x*f), round(y*(.55+.45*g))) for i, (x, y) in enumerate(P)]); return (leaves(s, 13*f if few else 24*f) if food else s).trim()
STAND = ((-12, -11), (0, -12), (12, -11), (-18, -5), (-6, -6), (6, -5), (18, -6), (-12, 1), (0, 1), (12, 0))     # vessels stand, they are not piled
def grains(few, r, tones, seed, long=1., food=False, chip=False):
    """a heap of small pieces, each with its own light and shadow"""
    rng = np.random.default_rng(seed); W, H = (12, 9) if few else (20, 15); s = Spr(70, 56, 35, 40); P = []
    y = -H
    while y <= 3:
        t = (y+H)/(H+3); half = W*min(1, .25+1.05*math.sqrt(t))*(1 if t < .82 else 1-.9*(t-.82)); x = -half+rng.uniform(0, r)
        while x <= half: P.append((x, y+rng.uniform(-.7, .7))); x += r*1.75*(long**.5)
        y += r*1.05
    m = s.disc(s.ox, s.oy-H*.32, W*.9, H*.72); s.fill(m, tones[3])
    for i, (x, y) in enumerate(P):
        cx, cy = s.ox+x, s.oy+y; a = r*rng.uniform(.88, 1.12)
        if long > 1:                                                                  # pods lie every way
            an = rng.choice([-.5, -.2, .25, .55, 1.1]); X = (s.X-cx)*math.cos(an)+(s.Y-cy)*math.sin(an); Y = -(s.X-cx)*math.sin(an)+(s.Y-cy)*math.cos(an); d = (X/(a*long))**2+(Y/a)**2; h = -Y/a
        elif chip: k = rng.uniform(.5, 1.3); d = np.maximum(np.abs(s.X-cx)*k+np.abs(s.Y-cy)*.6, np.abs(s.Y-cy)*1.15)/a; d = d*d; h = ((s.X-cx)*.5-(s.Y-cy))/a
        else: d = ((s.X-cx)/a)**2+((s.Y-cy)/(a*.88))**2; h = ((s.X-cx)*.45-(s.Y-cy))/a
        s.fill(d < 1.55, tones[3]); m = d < 1; s.fill(m, tones[1]); s.fill(m & (h > .42), tones[0]); s.fill(m & (h < -.5), tones[2])
    if food: s = leaves(s, 13 if few else 22); return s.trim()
    return s.outline().trim()
def powder(few, t, seed, food=False):
    """flour, salt, earth: a smooth cone with a lit side and a foot that runs out"""
    W, H = (11, 9) if few else (18, 15); s = Spr(60, 50, 30, 36); rng = np.random.default_rng(seed); X, Y = s.X-s.ox, s.oy+2-s.Y
    half = W*np.clip(1-Y/(H+2), 0, 1)**.72+np.where(Y < 2, 1.5, 0); wob = (hsh(np.floor(s.Y/2), 0, seed) % 3)-1; m = (Y > -2-3*np.sqrt(np.clip(1-(X/W)**2, 0, 1))+2) & (Y < H) & (np.abs(X) < half+wob*.5); q = X/np.maximum(half, 1)
    s.fill(m, t[1]); s.fill(m & (q > .12), t[0]); s.fill(m & (q < -.45), t[2]); s.fill(m & (Y < 1.2) & (q < .3), t[2])
    for _ in range(10 if few else 26):
        x, y = s.ox+int(rng.uniform(-W, W)), s.oy-int(rng.uniform(-2, H-1))
        if 0 <= y < s.h and s.a[y, x] >= 0: s.px(x, y, t[int(rng.integers(0, 4))]); s.a[y, min(x+1, s.w-1)] >= 0 and s.px(x+1, y, t[int(rng.integers(1, 3))])
    if food: return leaves(s, 15 if few else 24, 3).trim()
    return s.outline().trim()
def rocks(few, spots=()):
    """field stones or ore: big ones below, one on top"""
    P = ((13, 13, 4.4, 3.4, 0), (24, 12.5, 4.6, 3.4, 1), (18.5, 17, 5, 3.8, 1)) if few else ((14, 16, 4.6, 3.6, 0), (24, 15, 4.8, 3.6, 1), (34, 16, 4.6, 3.6, 0), (19, 11, 4.6, 3.6, 1), (29, 11, 4.8, 3.6, 0), (24, 7, 4.6, 3.6, 1), (9, 21, 4.8, 3.6, 0), (19, 21, 5, 3.8, 1), (29, 20.5, 5, 3.8, 0), (39, 21, 4.8, 3.6, 1), (14, 26, 5, 3.8, 1), (24.5, 26, 5.2, 4, 0), (35, 26, 5, 3.8, 1))
    s = Spr(50, 40, 24, 24 if not few else 17)
    for i, (x, y, a, b, k) in enumerate(P):
        AG.pebble(s, x, y, a, b, k)
        if spots:
            for j, (dx, dy) in enumerate(((-2, -1), (-1, -1), (-1, 0), (-2, 0), (1, 1), (2, 1), (1, 0), (1, -2), (2, -2), (0, 2))):
                if (i*3+j) % 4 != 0: s.px(x+dx, y+dy, spots[(i+j) % len(spots)])
        # a dark seam below each stone keeps the heap from melting together
        m = s.disc(x, y, a, b) & ~s.disc(x, y-1, a, b); s.fill(m, 'vo0')
    return s.outline().trim()
def planks(few):
    """sawn boards stacked flat, with laths between the layers so that air gets in"""
    s = Iso(110, 90, 40, 56); n = 2 if few else 4; z = 0.
    for lv in range(n):
        for v in (.22, 1.55): s.box(.0, v, 1.12, v+.13, z, z+1.4, 'ws2', 'ws1', 'ws0')
        z += 1.4
        for i in range(3 if (few and lv) or not few else 3):
            if few and lv == 1 and i == 2: continue
            if not few and lv == 3 and i == 0: continue
            u = .02+i*.37; e = .05*((i*2+lv) % 3)
            s.box(u, e, u+.34, 1.9+e*.6, z, z+2.4, lambda u_, v, z_, i=i, lv=lv: np.where(hsh(np.floor(u_*14), np.floor(v*3), i*7+lv) % 6 == 0, C['wl4'], C['wl5']), lambda u_, v, z_: np.where(hsh(np.floor(u_*14), 0, 3) % 4 == 0, C['wl2'], C['wl4']), lambda u_, v, z_: np.where(hsh(np.floor(v*4), 0, 2) % 5 == 0, C['wl0'], C['wl2']))
        z += 2.4
    s.lines(); return s.outline().trim()
def ladders(n):
    """bamboo ladders lying flat, tied rungs"""
    s = None; W = Spr(80, 60, 40, 40)
    for k in range(n):
        t = Spr(80, 60, 40, 40); X = lambda a, b, k=k: (14+a*46+b*9+k*2, 40-a*20+b*7-k*5)
        for i in range(6): a = .08+i*.168; AH.pole(t, *X(a, 0), *X(a, 1), 2, GREEN, 'pl0')
        for b in (0, 1): AH.pole(t, *X(0, b), *X(1, b), 2.6, GREEN, 'ln4')
        for i in range(6):
            for b in (0, 1): x, y = X(.08+i*.168, b); t.px(x, y, 'wh2'); t.px(x, y+1, 'wh0')
        q = t.a >= 0; W.a[q] = t.a[q]
    return W.trim()
def bundles(q, few):
    """tied bundles laid on each other"""
    return lay([(q, x, y) for x, y in (((-3, -4), (3, 1), (0, -7)) if few else ((-7, -7), (0, -3), (7, 1), (-3, -12), (4, -8), (0, -16)))], 90, 80).trim()
def mats(n): return AG.pile(n, 3.4, ('pa2', 'pa1', 'ta2', 'ta0'), ('ta2', 'pa1', 'ta0'))
def sheaves(few): return bundles(AG.bundle(('or5', 'pa2', 'pa1', 'ta1'), 9, tip='or5'), few)
def mound(few, t, seed, bits=()):
    """dug earth: clods as the spade throws them, small ones rolled to the foot. t: shade, middle, light"""
    W, H, nr = (16, 12, 5) if few else (22, 17, 6); s = Spr(64, 48, 32, 38); rng = np.random.default_rng(seed); s.fill(s.disc(32, 38-H*.36, W*.86, H*.62), t[1])
    for lv in range(nr):
        y = 38-H*(1-(lv+.6)/nr); half = W*(.22+.72*((lv+.6)/nr)**.7); n = max(1, int(half/2.6))
        for i in range(n):
            x = 32+(i-(n-1)/2)*(2*half/max(n, 1))+rng.uniform(-1, 1); a = rng.uniform(3.2, 4.6); b = a*.74; yy = y+rng.uniform(-.8, .8); m = s.disc(x, yy, a, b); h = ((s.X-x)*.5-(s.Y-yy))/a
            s.fill(m, t[1]); s.fill(m & (h > .38), t[2]); s.fill(m & (h < -.46), t[0])
    for _ in range(8 if few else 14):
        x, y = 32+int(rng.uniform(-W-2, W+2)), 38-int(rng.uniform(-1, 3)); s.fill(s.disc(x, y, 1.4, 1.1), t[int(rng.integers(0, 3))])
    for _ in range(14 if few else 34):
        x, y = 32+int(rng.uniform(-W, W)), 38-int(rng.uniform(0, H))
        if bits and s.a[y, x] >= 0: c = bits[int(rng.integers(0, len(bits)))]; s.px(x, y, c); s.a[y, x+1] >= 0 and rng.random() < .5 and s.px(x+1, y, c)
    return s.outline().trim()
CH = dict(chestnut=(2.5, ('rl2', 'wl0', 'bk0', 'ln2'), 3), roast_chestnuts=(2.4, ('or4', 'bk2', 'wl0', 'ln2'), 5))
def heaps():
    P = {}
    for i, few in ((2, True), (3, False)):
        n = lambda k: 'd_%s%d' % (k, i)
        for k in ('fish', 'roast_fish', 'dried_fish', 'bread', 'radish', 'onion', 'roast_clams', 'resin'): P[n(k)] = rows(one(k), few, k != 'resin')
        P[n('smoked_fish')] = rows(one('smoked_fish', 3), few, True)
        for k in ('cord', 'rope', 'axehead', 'copper'): P[n(k)] = rows(one(k), few)
        for k, c in (('pot', 0), ('bottle', 0), ('crucible', 0), ('bellows', 0), ('stew', 3)): P[n(k)] = rows(one(k, c), few, False, STAND)
        for k, (r, t, sd) in CH.items(): P[n(k)] = grains(few, r, t, sd, food=True)
        P[n('shells')] = grains(few, 3.1, ('wh3', 'wh2', 'wh0', 'ws4'), 4); P[n('shellfish')] = grains(few, 3.3, ('sk2', 'sk1', 'sk0', 'rs0'), 8, food=True)
        P[n('peas')] = grains(few, 1.9, ('gr4', 'gr2', 'pl2', 'pl0'), 6, 2.6, food=True); P[n('charcoal')] = grains(few, 3.2, ('rs2', 'rs0', 'vo0', 'ln0'), 7, chip=True)
        P[n('flour')] = powder(few, ('wh3', 'wh2', 'wh1', 'rl4'), 1, True); P[n('salt')] = powder(few, ('wh3', 'sg1', 'sg0', 'te1'), 2, True)
        P[n('compost')] = mound(few, ('vo0', 'ln1', 'ws0'), 3, ('ln4', 'pl0', 'ta1', 'pl1')); P[n('clay')] = mound(few, ('bk1', 'wl2', 'or1'), 1); P[n('sand')] = mound(few, ('rl2', 'rl3', 'rl4'), 2, ('rl1', 'wh1'))
        P[n('green_ore')] = rocks(few, ('te0', 'te1', 'te2')); P[n('plank')] = planks(few); P[n('ladder')] = ladders(2 if few else 4); P[n('barley')] = sheaves(few); P[n('reed_mat')] = mats(3 if few else 6)
        for k, q in dict(AG.ground(), **AS.ground(), **AH.ground()).items():
            if k in ('d_ramie', 'd_willow', 'd_vine', 'd_reeds'): P[k+str(i)] = bundles(q, few)
    P['d_cobble3'] = rocks(False); P['d_stick3'] = lay([(AG.heap('stick'), 0+x, y) for x, y in ((-5, -5), (5, -4), (0, -9), (-2, 1), (3, -13))]).trim(); P['d_ladder1'] = ladders(1)
    return P
def everything(): return heaps()
if __name__ == '__main__':
    import sys; P = everything(); AH.sheet(P, sys.argv[1], 330, 4, sorted(P))
