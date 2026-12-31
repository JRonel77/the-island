"""Nature and farm sprites for the full map. Same light, outline and palette rules as the rest."""
import numpy as np
from sprite import *; from iso import Iso, hsh
def pine(seed=1, h=84):
    rng = np.random.default_rng(seed); W2 = 27; s = Spr(2*W2+4, h+8, W2+2, h+4); cx = W2+2; by = h+4
    for j in range(13):
        for i in range(-3, 4): s.px(cx+i, by-j, 'ln3' if i < -1 else 'bk0' if i < 1 else 'bk1' if i < 3 else 'wl0')
    for i in (-4, 4): s.px(cx+i, by, 'bk0')
    n = 6; tops = np.linspace(by-h+2, by-30, n); wid = np.linspace(8, 22, n)+rng.uniform(-1.4, 1.4, n)
    for k in range(n-1, -1, -1):
        y0 = tops[k]; H = 14+k*1.7; w = wid[k]; off = rng.uniform(-1.3, 1.3) if k else 0; cols = {}; x = -int(w)
        while x <= w:                                   # needles hang in uneven pointed tufts
            tw = int(rng.integers(3, 6)); dr = rng.uniform(1.5, 4.5)
            for i in range(tw): cols[x+i] = dr*(1-abs(i-(tw-1)/2)/(tw*.62))
            x += tw
        for x, dr in cols.items():
            q = abs(x-off)/w
            if q > 1.02: continue
            t0 = y0+H*.80*q**1.15; b0 = y0+H*(1-.16*q*q)+dr
            for y in range(int(t0), int(b0)+1):
                e = (x-off)/w+.13*np.sin(y*1.1+k*2)+.10*np.sin(x*1.7+k)+.12*((hsh(x//3, k, seed) % 3)-1)+(.10 if k % 2 else -.06); dp = b0-y; c = 'pl0' if e < -.35 else 'lf0' if e < .18 else 'lf1' if e < .62 else 'lf2'
                if dp < 1.2: c = 'pl0' if e < .1 else 'lf0'
                elif dp < 3 and e > -.2: c = 'lf2' if e < .3 else 'lf4'
                if k and y-t0 < 2.4 and q < .62: c = 'ln4' if e < .2 else 'pl0'       # shade below the tier above
                if hsh(x//2, y//2, seed) % 9 == 0: c = {'pl0':'lf0','lf0':'pl1','lf1':'lf3','lf2':'lf1','lf4':'lf5'}.get(c, c)
                s.px(cx+x, y, c)
    return s.outline().trim()
def rock(seed=1, w=16, h=11):
    rng = np.random.default_rng(seed); s = Spr(w+12, h+10, w/2+6, h+4); cx, by = w/2+6, h+4; m = np.zeros((s.h, s.w), bool)
    for x, y, r in ((0, -h*.42, .40), (-w*.27, -h*.30, .28), (w*.25, -h*.27, .30), (rng.uniform(-3, 3), -h*.62, .24)): m |= s.disc(cx+x, by+y, r*w, r*w*.86)
    m &= s.Y < by; f = (s.X-cx)*.5+(s.Y-by)*1.1+1.3*np.sin(s.X*.9+seed); s.fill(m, 'rl0'); s.fill(m & (f < -h*.22), 'rl2'); s.fill(m & (f < -h*.62), 'rl3'); s.fill(m & ((s.X-cx)*1.0-(s.Y-by)*.35 < -w*.16+1.2*np.sin(s.Y)), 'rs4'); s.fill(m & (s.Y > by-2), 'rs2')
    top = np.zeros_like(m); top[1:] = m[1:] & ~m[:-1]; s.fill(top & (s.X > cx-w*.2), 'rl4'); mo = m & (np.sin(s.X*.8+seed*2)+np.sin(s.Y*1.1+seed) > .9) & (s.Y < by-h*.4); s.fill(mo, 'pl2'); k = int(rng.integers(-3, 4)); s.path([(cx+k, by-h*.6), (cx+k+2, by-h*.38), (cx+k+1, by-h*.2)], 'rs2'); return s.outline().trim()
def tuft(seed=1, n=9, hi=12, reed=False):
    rng = np.random.default_rng(seed); s = Spr(n*2+12, hi+14, n+6, hi+10); by = hi+10
    for i in range(n):
        x = 6+i*1.45+rng.integers(-1, 2); L = int(rng.integers(int(hi*.5), hi+1)*(1-.35*abs(i-n/2)/(n/2))); bend = rng.uniform(-.24, .24)+.03*(i-n/2); c = ('lf1','lf3','lf4','pl2','lf5')[rng.integers(5)]
        for j in range(L): s.px(x+bend*j*j/9, by-j+(i*7+seed) % 3-1, 'pl1' if j < 1 else 'lf1' if j < L*.35 else c)
        if reed and i % 2 == 0:
            for j in range(5): s.px(x+bend*L*L/9, by-L-j, 'wl0' if j else 'wl2'); s.px(x+1+bend*L*L/9, by-L-j, 'wl2')
            s.px(x+bend*L*L/9, by-L-5, 'ta2')
    return s.trim()
def A(rows, ox, **k): return ascii_spr(rows, k, ox, len(rows)-1).outline().trim()
def lily(kind=0):
    r = [['..mmmmm..','.mllllmm.','mllllm...','mmlllmmm.','.dmmmmmd.','..ddddd..'], ['.mmmm.','mlllmm','ml.mmm','.dddd.'], ['....pp...','.mmpwpm..','mllppplmm','mlllllmmm','.dmmmmmd.','..dddd...']][kind]; return N_decal(r, dict(m='pl2', l='gr3', d='pl0', p='rp4', w='wh3'))
def N_decal(rows, key):
    t = Spr(max(map(len, rows)), len(rows)); [t.px(x, y, key[ch]) for y, r in enumerate(rows) for x, ch in enumerate(r) if ch in key]; return t
def crop(kind, seed=0):
    if kind == 'pumpkin': return A([['...g...g....','.gGGg.gGGg..','gGggGoogGgg.','.gg.oOlogGg.','...oOlloo.g.','...doOood...','....dddd....'],['..g....g...','.gGg.ggGg..','gGgGgGgoog.','.g.gg.oOlo.','..g...dood.','.......dd..'],['.g...ggg....','gGg.gGGGg...','.googggoo...','.oOlo.oOlo..','.doOo.dooo..','..ddd..ddd..']][seed % 3], 5, g='pl1', G='pl3', o='or2', O='or3', l='or5', d='or0')
    if kind == 'cabbage': return A([['...llll...','..lLLLml..','.lLmLLLml.','glLmmLLmlg','gGlmLmmlGg','GgGlmmlGgG','.gGGggGGg.','..gg..gg..'],['...lll....','.llLLml...','.lLLmLmlg.','gLmLLmmlGg','gGlmmLlGGg','.gGllgGGg.','..ggGGgg..'],['..llll....','.lLmLLl.g.','glLLmLmlGg','GglmLLmlgG','gGGlmmlGGg','.ggGGGgg..']][seed % 3], 5, l='gr3', L='gr5', m='lf5', g='pl1', G='pl2')
    if kind == 'carrot': return A([['l..l..l','.l.l.l.','.gl.lg.','..gGg..','..oOo..','...o...'],['..l...l','l.l..l.','.lg.gl.','..gGg..','..oOo..']][seed % 2], 3, l='pl3', g='pl1', G='pl2', o='or1', O='or3')
    if kind == 'wheat':
        rng = np.random.default_rng(seed+3); s = Spr(18, 24, 9, 21)
        for i in range(6):
            x = 3+i*2+int(rng.integers(0, 2)); L = int(rng.integers(11, 16)); b = rng.uniform(-.12, .2)
            for j in range(L): s.px(x+b*j*j/12, 21-j, 'ta1' if j < 5 else 'ta2')
            for j in range(5): s.px(x+b*L*L/12-(j % 2), 21-L-j+1, 'or4'); s.px(x+1+b*L*L/12-(j % 2), 21-L-j+1, 'or2' if j < 2 else 'or5')
        return s.trim()
    if kind == 'sprout': return N_decal([['l.l','.g.','.g.'],['ll.l','.gg.','.g..']][seed % 2], dict(l='pl3', g='pl1'))
def stump():
    s = Spr(26, 22, 13, 17); b = s.disc(13, 15, 9, 4) | (s.disc(13, 8, 8, 4) | ((np.abs(s.X-13) < 8.2) & (s.Y > 8) & (s.Y < 15))); s.fill(b, 'bk0'); s.fill(b & (s.X > 14), 'bk1'); s.fill(b & (s.X > 18), 'bk2'); s.fill(b & (np.sin(s.X*2.1) > .75), 'ln3'); s.fill(s.disc(13, 8, 8, 4), 'wl5'); s.fill(s.disc(13, 8, 6, 2.8), 'wl4'); s.fill(s.disc(13.5, 8, 4, 1.8), 'wl5'); s.fill(s.disc(13.5, 8, 2, .9), 'wl3')
    for x in (4, 9, 21): s.px(x, 17, 'bk0'); s.px(x+1, 18, 'bk0')
    s.fill(s.disc(5.5, 13, 2.2, 1.2), 'pl2'); return s.outline().trim()
def haystack(seed=2):
    s = Spr(44, 40, 22, 35); m = (s.disc(22, 24, 17, 14) | s.disc(21, 14, 9, 9) | s.disc(26, 20, 12, 11)) & (s.Y < 35); s.fill(m, 'or4'); s.fill(m & (s.X+2*np.sin(s.Y*.6) < 15), 'or3'); s.fill(m & (s.X+2*np.sin(s.Y*.6) < 9), 'or2'); s.fill(m & (s.X-s.Y*.5 > 16), 'or5'); rng = np.random.default_rng(seed)
    for _ in range(80):
        x, y = rng.integers(4, 41), rng.integers(6, 35)
        if m[y, x]: c = ('or2','sa0','ta2','or1')[rng.integers(4)]; [s.px(x+i, y+i*(1 if x > 22 else -1)//2+i//2, c) for i in range(int(rng.integers(2, 5))) if m[min(y+1, 39), min(x+i, 43)]]
    for x in range(5, 40, 3): [s.px(x+rng.integers(0, 2), 35+j, 'or3') for j in range(int(rng.integers(0, 3)))]
    s.fill(m & (s.Y > 32), 'or1'); return s.outline().trim()
def scarecrow():
    s = Spr(40, 48, 20, 44)
    for j in range(20): [s.px(19+i, 44-j, c) for i, c in enumerate(('wl0','wl2','wl3'))]
    for x in range(4, 36): s.px(x, 21+(x < 8), 'wl4'); s.px(x, 22+(x < 8), 'wl1')
    body = s.mask([(14,19),(26,19),(28,33),(24,35),(20,33),(16,35),(12,33)]); arm = s.mask([(6,19),(15,18),(15,25),(7,25)]) | s.mask([(25,18),(34,19),(33,25),(25,25)]); s.fill(body | arm, 'te0'); s.fill((body | arm) & (s.X < 16), 'sk1'); s.fill(body & (s.X > 24), 'te1')
    for x0, y0, c in ((17,27,'rp2'), (23,22,'or3')): s.fill((s.X > x0) & (s.X < x0+4) & (s.Y > y0) & (s.Y < y0+4), c)
    for x in (5, 6, 33, 34): [s.px(x, 24+j, 'or4' if j % 2 else 'or2') for j in range(4)]
    for x in range(13, 28, 2): [s.px(x, 34+j, 'or4') for j in range(1+x % 3)]
    s.fill(s.disc(20, 14, 5.4, 5), 'wh1'); s.fill(s.disc(21.5, 13.5, 3.8, 4), 'wh2'); s.px(18, 14, 'ln0'); s.px(22, 14, 'ln0'); [s.px(x, 17, 'ln3') for x in (18, 20, 22)]; s.px(20, 15, 'or2')
    s.fill(s.disc(20, 10, 9.5, 2.6), 'ta2'); s.fill(s.disc(20, 10.6, 9, 1.6) & (s.X < 19), 'ta1'); s.fill(s.mask([(14,10),(16,3),(22,2),(26,10)]), 'ta2'); s.fill(s.mask([(14,10),(16,3),(18,3),(17,10)]), 'ta1'); s.fill((np.abs(s.Y-8.5) < 1) & (s.X > 14.5) & (s.X < 25.5), 'rp1'); return s.outline().trim()
def signpost():
    s = Spr(34, 38, 16, 34)
    for j in range(30): [s.px(15+i, 34-j, c) for i, c in enumerate(('ln3','wl1','wl3','wl4'))]
    for y0, d in ((7, 1), (17, -1)):
        for x in range(4, 30):
            t = 0 if (4 < x < 26 if d > 0 else 7 < x < 30) else None; edge = (x-25) if d > 0 else (8-x); lo, hi = (y0+max(edge, 0), y0+8-max(edge, 0))
            for y in range(lo, hi): s.px(x, y, 'wl5' if y == lo else 'wl2' if y == hi-1 else 'wl3' if (x+y*3) % 11 == 0 else 'wl4')
        for x in range(9, 23, 1): 
            if x % 5: s.px(x, y0+3+(x//5) % 2, 'ln3')
    return s.outline().trim()
def well():
    from art_cabin import stones, tiles
    s = Iso(90, 100, 34, 72); a = 1.35
    s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= a) & (z >= 0) & (z <= 13), lambda u, v, z: stones(v*12+7, z, False, 14, 5.4)); s.put('R', a, lambda u, v, z: (u >= 0) & (u <= a) & (z >= 0) & (z <= 13), lambda u, v, z: stones(u*14+31, z, True, 15, 5.4))
    s.box(-.09, -.09, a+.09, a+.09, 13, 16, lambda u, v, z: np.where((np.floor(u*4)+np.floor(v*4)) % 2 == 0, C['rl3'], C['rl2']), 'rl1', 'rs3', hi='rl4', hil='rs4'); s.put('T', 16, lambda u, v, z: (u > .22) & (u < a-.22) & (v > .22) & (v < a-.22), lambda u, v, z: np.where(u-v > .35, C['ln2'], C['ln0']), bias=1)
    for u, v in ((.1, a/2-.1), (a-.1, a/2-.1)): s.post(u, v, 16, 41, 4)
    s.box(0, a/2-.14, a, a/2, 35, 38, 'wl3', 'wl1', 'ws1'); R = 56; K_ = 17
    s.put('Sv', (R+K_*a/2, -K_), lambda u, v, z: (u >= -.38) & (u <= a+.38) & (v >= a/2) & (v <= a+.42), lambda u, v, z: tiles((v-a/2)*26, u*14+9, True, 31)); s.put('L', -.38, lambda u, v, z: (np.abs(v-a/2) < a/2+.42) & (z <= R-K_*np.abs(v-a/2)+1) & (z >= R-K_*np.abs(v-a/2)-4), lambda u, v, z: np.where(z > R-K_*np.abs(v-a/2)-1.2, C['rs3'], C['ws2'])); s.put('R', a+.42, lambda u, v, z: (u >= -.38) & (u <= a+.38) & (z <= R-K_*(a/2+.42)+.6) & (z >= R-K_*(a/2+.42)-3), 'wl1'); s.box(-.42, a/2-.1, a+.42, a/2+.1, R-1, R+2.5, 'rl4', 'rl2', 'rs2')
    s.stamp(a/2, a/2+.1, 30, ['..k..','..k..','.kkk.','k...k','kwwwk','wlLlw','wlllw','.www.'], dict(k='ln3', w='wl0', l='wl3', L='wl5'), -3, 0, 8); s.lines(); return s.outline().trim()
def dock(n=3.2, w=1.15):
    s = Iso(120, 90, 20, 60); pl = lambda u, v, z: np.where((u*3.4) % 1 < .17, C['sl0'], np.where(hsh(np.floor(u*3.4), 0, 4) % 3 == 0, C['rl1'], np.where(hsh(np.floor(u*3.4), 0, 4) % 3 == 1, C['wl4'], C['rl2'])))
    for u in (.9, 2.0, n-.12): s.post(u, w-.02, -5, 2, 4); s.post(u, .1, -5, 1, 4)
    s.box(0, 0, n, w, -1, 2, pl, 'wl1', 'ws1', hi='wl5')
    for u in (n-.12,): s.post(u, w-.04, 2, 8, 4); s.post(u, .1, 2, 8, 4)
    s.lines(); return s.outline().trim()
def duck(): return A(['....ddd.....','...dWWWd....','...dWkWoo...','...dWWWdd...','dd.dwWWd....','dWddwWWWdd..','dWWWWWWWWWd.','.dwWWwwWWWd.','.dwwwwwwWwd.'], 5, d='sl2', W='wh3', w='wh1', k='ln0', o='or3')
def hen(c='w'): return A(['...rr.....','..rWWe....','..WWko....','..WWWe..ee','..wWWWeeWe','..wWWWWWWe','..wwWWWWw.','...wwwww..','....o.o...','....o.o...'], 4, r='rp1', W=dict(w='wh3', b='or2')[c], w=dict(w='wh1', b='or0')[c], e=dict(w='wh2', b='or3')[c], k='ln0', o='or1')
def flowers(c=0, seed=0):
    """loose clump: separate stems of different heights, no box outline"""
    rng = np.random.default_rng(seed*13+c+1); a, b, m = (('rp4','rp2','or5'), ('wh3','wh0','or4'), ('or5','or2','rp0'), ('te2','te0','wh3'), ('rp5','rp3','wh3'))[c % 5]; s = Spr(24, 20, 12, 16)
    for i in range(int(rng.integers(9, 14))): x, y = 12+rng.integers(-8, 8), 16-rng.integers(0, 4); [s.px(x+(j > 1)*rng.integers(-1, 2), y-j, 'pl1' if j < 1 else 'pl2' if j < 2 else 'pl3') for j in range(int(rng.integers(2, 4)))]
    for x, y in sorted(((12+int(rng.integers(-7, 7)), 16-int(rng.integers(0, 5))) for _ in range(int(rng.integers(4, 7)))), key=lambda q: q[1]):
        h = int(rng.integers(3, 7)); [s.px(x, y-j, 'pl0' if j == 0 else 'pl1') for j in range(h)]
        if rng.random() < .7: [s.px(x+dx, y-h+dy, k) for dx, dy, k in ((0,-1,a),(-1,0,b),(1,0,a),(0,1,b),(0,0,m))]
        else: s.px(x, y-h, a); s.px(x+1, y-h, a); s.px(x, y-h+1, b)
    return s.trim()
def butterfly(c=0): a, b = (('or4','or1'), ('wh3','rl1'), ('te2','sk1'))[c % 3]; return N_decal(['a..a','aaba','.bb.','.b..'], dict(a=a, b=b))
