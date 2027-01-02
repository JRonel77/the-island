"""Food that lasts: drying rack, salt pan, raised storehouse, fish trap, piles, digging poses and pictures for the bag.
Posts stand on the ground, floors rest on beams, roofs rest on walls. Same light and palette as the rest."""
import math, numpy as np
from sprite import *; from iso import *; import art_gather as AG, art_farmer as AF, art_home as AH
from art_home import pole, thatch, site
WOODP = ('wl0', 'wl2', 'wl4'); CANE = ('gr4', 'pa1', 'pa2')
def frame(U, V, up, pad=8, t=False):
    if t: s, P = frame(V, U, up, pad); return s, lambda u, v, z=0: P(V-v, U-u, z)
    s = Spr(int(14*U+12*V)+2*pad, int(8*(U+V))+up+2*pad, pad, up+pad+int(8*U)); return s, (lambda u, v, z=0: (s.ox+14*u+12*v, s.oy+8*(v-u)-z))
def fish_hung(s, x, y):
    """split open and hung by the tail"""
    for j, r in enumerate(('T.T', '.T.', 'sSV', 'sSV', 'sWV', 'sSV', 'sWV', 'sSV', '.K.')):
        for i, ch in enumerate(r):
            if ch != '.': s.px(x+i-1, y+j, dict(T='sk0', s='sk0', S='sk1', V='wh1', W='rp5', K='ln1')[ch])
def rack(load='', t=False):
    """two pairs of crossed legs with rails between them. Fish hang from the top rail, logs lie across the lower ones"""
    U, V = 1.7, .8; s, P = frame(U, V, 44, t=t); H = 34; a0, a1 = (.38, U-.38) if load == 'logs' else (.1, U-.1)
    back = lambda u: pole(s, *P(u, V*.5-.42, 0), *P(u, V*.5+.06, H+5), 3); front = lambda u: pole(s, *P(u, V*.5+.42, 0), *P(u, V*.5-.06, H+5), 3); rail = lambda v, z, w=3: pole(s, *P(a0-.12, v, z), *P(a1+.12, v, z), w)
    back(a1); back(a0); rail(.12, 10)
    if load == 'logs':
        for vs, z in (((.12, .40, .68), 14), ((.26, .54), 19.5), ((.40,), 25)):
            for v in vs:
                a, b = P(-.12, v, z), P(U+.12, v, z); pole(s, *a, *b, 5.6, ('sl0', 'sl1', 'rl2'), 'ln2'); m = s.disc(a[0], a[1], 2.9, 3.3); s.fill(s.disc(a[0], a[1], 3.9, 4.3) & (s.X < a[0]+1), 'ln2'); s.fill(m, 'wl4'); s.fill(s.disc(a[0], a[1], 1.7, 2), 'wl3'); s.px(a[0], a[1], 'wl1')
    rail(V-.12, 10); front(a1); front(a0); rail(V*.5, H, 3.4)
    if load == 'fish':
        for t in np.linspace(.36, U-.36, 4): x, y = P(t, V*.5, H-1); fish_hung(s, int(round(x)), int(round(y)))
    for u in (a0, a1):
        x, y = P(u, V*.5, H); [s.px(x+a, y+b, c) for a, b, c in ((-1, 0, 'wh2'), (0, 1, 'wh0'), (1, 0, 'wh2'), (0, -1, 'wh2'), (1, 2, 'wh0'), (-1, 2, 'wh0'))]
    return s.outline().trim()
def pan(state=''):
    U, V, h, r = 1.9, 1.5, 6, .2; s = Iso(80, 60, 14, 32); n = lambda A, sd: lambda u, v, z: (lambda q: np.where(q < 2, C[A[0]], np.where(q > 7, C[A[2]], C[A[1]])))(hsh(np.floor(u*5+z*.4), np.floor(v*5+z*.3), sd) % 10); IN = lambda u, v: (u > r) & (u < U-r) & (v > r) & (v < V-r)
    s.put('T', h, lambda u, v, z: (u >= 0) & (u <= U) & (v >= 0) & (v <= V) & ~IN(u, v), n(('ta2', 'pa1', 'pa2'), 1)); s.put('R', V, lambda u, v, z: (u >= 0) & (u <= U) & (z >= 0) & (z <= h), n(('ta1', 'ta2', 'ta1'), 2)); s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= V) & (z >= 0) & (z <= h), n(('ta0', 'ws3', 'ta0'), 3))
    lv = 3.6 if state == 'full' else 2; g = s.put('T', lv, lambda u, v, z: IN(u, v), (lambda u, v, z: np.where((hsh(np.floor(u*3), np.floor(v*9), 4) % 7 == 0), C['te2'], C['te1'])) if state == 'full' else (lambda u, v, z: np.where(hsh(np.floor(u*6), np.floor(v*6), 5) % 6 == 0, C['wh1'], np.where(hsh(np.floor(u*14), np.floor(v*12), 6) % 5 == 0, C['wh2'], C['wh3']))) if state == 'salt' else n(('ta1', 'ta2', 'ta2'), 7))
    s.put('R', r, lambda u, v, z: (u > r) & (u < U-r) & (z > lv) & (z <= h), 'ta0'); s.put('L', U-r, lambda u, v, z: (v > r) & (v < V-r) & (z > lv) & (z <= h), 'ta0'); s.lines()
    if state == 'salt':
        for u, v, k in ((.7, .6, 3), (1.25, .95, 4), (1.2, .5, 2.6)): x, y = s.P(u, v, 3); m = s.disc(x, y-1, k, k*.7); s.fill(m, 'wh3'); s.fill(m & (s.X < x-1), 'wh1')
    return s.outline().trim()
def storehouse(stage=2, n=0):
    """raised on six posts with flat mouse stones, a floor of beams, walls of upright bamboo between pine posts, thick reed roof"""
    s = Iso(150+int(21*n), 170+int(14*n), 40, 126); U, V, UC, F0, F1 = 2.6, 2.3+AH.BAY*n, 1.3, 20, 27; RZ, K, E = 86., 25., 54.; roof = lambda u: RZ-K*np.abs(u-UC); vf = V+.32
    s.put('T', .5, lambda u, v, z: (u >= .1) & (u <= U) & (v >= 0) & (v <= V-.05), 'ws1', lit=False)
    for u in (U-.1, UC, .1):
        for v in (.1, *(2.2+AH.BAY*i for i in range(n+1))):
            s.post(u, v, 0, F0, 6); x, y = s.P(u, v, F0-3); s.k += 1; m = s.disc(x, y, 6, 2.6); a, b = s.xy(u, v) if hasattr(s, 'xy') else (u, v); f = -12*a+14*b+F0+1; q = m & (f > s.F); s.a[q] = np.where(s.Y[q] < y, C['sl3'], C['sl1']); s.F[q] = f; s.id[q] = s.k; s.lit[q] = True
    s.box(-.08, -.08, U+.08, V+.08, F0, F1, lambda u, v, z: np.where(np.floor(v*12) % 4 == 0, C['wl1'], C['wl3']), lambda u, v, z: np.where(z > F1-2.2, C['wl4'], np.where(z < F0+1.8, C['wl0'], C['wl2'])), lambda u, v, z: np.where(z > F1-2.2, C['ws4'], np.where(z < F0+1.8, C['ws0'], C['ws2'])))
    s.cap('R', V+.1, .2, F0+3.4, 3.6); s.cap('R', V+.1, UC, F0+3.4, 3.6, 1); s.cap('R', V+.1, U-.2, F0+3.4, 3.6)
    door = lambda u, z: (np.abs(u-UC) < .40) & (z < 52) & (z >= F1)
    if stage > 1:
        def cane(p, z, lit, sd):
            q = np.floor(p) % 4; k = np.floor(p/4); A = ('ta0', 'pa1', 'pa2', 'pa1') if lit else ('ws1', 'ta0', 'ta1', 'ta0'); c = np.choose(q.astype(int), [C[a] for a in A]); return np.where((np.floor(z)+hsh(k, 0, sd) % 9) % 11 == 0, C['ta1' if lit else 'ws2'], c)
        s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= V) & (z >= F1) & (z < E-3), lambda u, v, z: cane(v*12, z, False, 2)); s.put('R', V, lambda u, v, z: (u >= 0) & (u <= U) & (z >= F1) & (z < roof(u)-2) & ~door(u, z), lambda u, v, z: cane(u*14, z, True, 3))
        s.put('R', V-.3, lambda u, v, z: door(u, z), lambda u, v, z: np.where(np.floor(u*14) % 4 == 0, C['ln1'], C['ws1']), lit=False); s.put('L', UC-.4, lambda u, v, z: (v > V-.3) & (v < V) & (z >= F1) & (z < 52), 'ln2'); s.put('T', F1+.3, lambda u, v, z: (np.abs(u-UC) < .4) & (v > V-.3) & (v <= V), 'ws2')
        for z0 in (E-2,): s.put('R', V+.05, lambda u, v, z: (z > z0) & (z < z0+4) & (u >= -.05) & (u <= U+.05), lambda u, v, z: np.where(z > z0+2.8, C['wl4'], np.where(z > z0+1.2, C['wl2'], C['wl0'])))
    for u0, h in ((.05, E), (UC-.47, 53), (UC+.47, 53), (U-.05, E)): s.post(u0, V+.08, F1, h, 4)
    s.post(.0, .06, F1, E, 4, ('ln2', 'ws1', 'ws2', 'ws3', 'ws2'))
    if stage > 1:
        s.put('Su', (RZ-K*UC, K), lambda u, v, z: (u >= -.34) & (u <= UC) & (v >= -.28) & (v <= vf), lambda u, v, z: thatch((UC-u)*32, v*12+30, False, 5), warp=lambda u, v: -.9*np.sin(np.pi*np.clip((v+.3)/(vf+.3), 0, 1))); s.put('Su', (RZ+K*UC, -K), lambda u, v, z: (u >= UC) & (u <= U+.34) & (v >= -.28) & (v <= vf), lambda u, v, z: thatch((u-UC)*32, v*12+30, True, 8))
        s.put('R', vf, lambda u, v, z: (u >= -.34) & (u <= U+.34) & (z <= roof(u)+.6) & (z >= roof(u)-7+2.*(np.abs(u-UC) > 1.42)), lambda u, v, z: (lambda d, h: np.where(d < 1.6, C['pa2'], np.where(d > 5.6, C['ta0'], np.where(h < 2, C['ta1'], np.where(h > 5, C['pa1'], C['ta2'])))))(roof(u)-z, hsh(np.floor(u*14), 0, 4) % 8))
        s.put('L', -.34, lambda u, v, z: (v >= -.28) & (v <= vf) & (z <= roof(np.array(-.34))+.6) & (z >= roof(np.array(-.34))-5-(hsh(np.floor(v*12), 0, 6) % 3)), lambda u, v, z: np.where(hsh(np.floor(v*12), 1, 6) % 3 == 0, C['ws3'], C['ta0']))
        comb = lambda q, a: lambda u, v, z: (lambda h: np.where(h < 3, C[a[0]], np.where(h > 7, C[a[2]], C[a[1]])))(hsh(np.floor(q(u, v)), np.floor(v*1.6), 9) % 10)
        s.box(UC-.24, -.36, UC+.24, vf+.1, RZ-6, RZ+2.6, comb(lambda u, v: v*12, ('ta2', 'pa1', 'pa2')), comb(lambda u, v: u*14, ('ta1', 'ta2', 'pa1')), comb(lambda u, v: v*12, ('ta0', 'ta1', 'ta2')), hi='pa2', hil='ta2')
    s.lines(); o = s.outline()
    # a notched log leans against the floor beam as a stair
    x0, y0 = s.P(UC, V+.62, 0); x1, y1 = s.P(UC, V+.1, F1+1); pole(o, x0, y0, x1, y1, 6, WOODP, 'ln2')
    for t in (.16, .38, .6, .82): x, y = x0+(x1-x0)*t, y0+(y1-y0)*t; [o.px(x+i, y, 'ln2') for i in range(-2, 3)]; [o.px(x+i, y-1, 'wl5') for i in range(-2, 3)]
    return o.trim()
def trap(full=0):
    """a long basket of split bamboo lying in the river between two posts, its mouth against the stream"""
    s = Spr(64, 50, 32, 32); x0, y0, x1, y1 = 14, 34, 46, 26
    pole(s, 18, 36, 18, 16, 3, WOODP); L = math.hypot(x1-x0, y1-y0)
    for t in np.linspace(0, 1, 110):
        x, y = x0+(x1-x0)*t, y0+(y1-y0)*t; w = 8.2-4.6*t**1.5
        for j in np.arange(-w, w+.5, .5):
            q = j/w; k = int(t*22); c = ('pa2' if q < -.45 else 'pa1' if q < .15 else 'ta1' if q < .6 else 'ta0'); c = 'ta0' if (k+int((q+1)*4)) % 2 and q > -.7 else c; s.px(x, y+j, c)
    m = s.disc(x0, y0, 3.6, 8.2); s.fill(m, 'pa2'); s.fill(s.disc(x0, y0, 2.4, 6.6), 'ln2'); s.fill(s.disc(x0+.6, y0+1, 1.4, 4), 'ln1')
    if full: [s.px(a, b, c) for a, b, c in ((26, 26, 'wh2'), (27, 26, 'sk2'), (28, 27, 'sk1'), (32, 26, 'wh2'), (33, 26, 'sk2'), (30, 29, 'sk1'), (31, 29, 'wh2'), (36, 26, 'sk2'), (24, 30, 'wh1'), (25, 30, 'sk1'))]
    pole(s, 45, 36, 45, 12, 3, WOODP); [s.px(44+i, 21+j, 'wh2' if j else 'wh0') for i in range(4) for j in range(2)]; [s.px(17+i, 25+j, 'wh2' if j else 'wh0') for i in range(4) for j in range(2)]
    o = s.outline(); wl = lambda x: 38-(x-14)*.22
    q = (o.a >= 0) & (o.Y > wl(o.X)); o.a[q] = -1                      # what is under water is hidden
    for x in range(11, 52):
        if x % 7 < 4: o.px(x, int(wl(x))+1, 'te2')
        if x % 9 < 3: o.px(x, int(wl(x))+2, 'sk2')
    return o.trim()
def mound(t, seed, bits=()):
    s = Spr(36, 24, 17, 17); rng = np.random.default_rng(seed); s.fill(s.disc(17, 16, 12, 5), t[1])
    for x, y, a, b in ((12, 13, 7, 5), (22, 13, 7, 5), (17, 10, 7.5, 5.4)): m = s.disc(x, y, a, b); s.fill(m, t[1]); s.fill(m & (s.X < x-2), t[0]); s.fill(m & (s.X > x) & (s.Y < y), t[2])
    for _ in range(9): x, y = rng.integers(8, 27), rng.integers(8, 18); s.a[y, x] >= 0 and s.px(x, y, t[int(rng.integers(0, 3))])
    return s.outline().trim()
DIG = dict(mid=(['hhh.......', 'mmmhhh....', '...mmmhhh.', '......mmhK', '.........K'], 3, 1), up=(['.........h', '........hm', '.......hm.', '......hm..', '.....hm...', '....hm....', '...hm.....', '..hm......', '.hm.......'], 5, 4), fwd=(['h.........', 'hm........', '.hm.......', '..hm......', '...hm.....', '....hm....', '.....hm...', '......hm..', '.......hK.', '........K.'], 2, 2))
def farmer():
    out = {}; K0 = AF.K; AF.K = dict(K0, K='ln2')
    for face, back, flip in (('se', 0, 0), ('sw', 0, 1), ('ne', 1, 0), ('nw', 1, 1)):
        for i, (d, sw, h, bb) in enumerate((('up', (9, 11), (10, 11), 1), ('fwd', (11, 17-2*back), (12, 18-2*back), 0), ('mid', (10, 14-back), (11, 14-back), 0))): out['f_%s_dig%d' % (face, i)] = AF.pose(back, flip, DIG[d], None, bb, h, swing=sw, legs=((-1, 0, 0), (1, 0, 0)))
    AF.K = K0; return out
G = dict(AH.G, j='rp1', J='wl2', i='or0', z='ws2', Z='ws4', D='sg0' if 'sg0' in C else 'te0')
I = dict(
 vine=['...nN...nN..', '.nNGnnnNGn..', '.Gn.gGn..Gn.', 'nN.nN..n..n.', 'Gn.GnN.nN.nN', '.n..Gn.Gn.Gn', '.nN..n..n.n.', '.GnnNGnnNnn.', '...Gn..Gn...'],
 rope=['...HlllHd...', '..HldddlHd..', '.HldHllHdlH.', '.lHdl..dlHl.', '.HldHl.HldH.', '.dHldlHldHd.', '..dHlddlHd..', '...dHlHHd.ll', '.....dd..lH.', '........lH..'],
 clay=['....iii.....', '..iiJJJii...', '.jiJJJJJii..', '.jjiJJiiJJi.', 'jjiiJJJJiiij', 'jjjiijiiijjj', '.jjjjjjjjjj.', '..kkkkkkkk..'],
 sand=['.....C......', '....CCCC....', '...cCWCCC...', '..xcCCCCcC..', '.xccCcCCCCC.', 'xxcccCCcCCcC', '.xxxccxccxx.'],
 resin=['...uOu....', '..uOyOu...', '..OyWyO...', '..OyyOOu..', '.uOOyyOu..', '.uuOOOuu..', '..uuuuu...', '....u.....'],
 water=['.RRRRRRRR.', '.reEEEEer.', '..rRRRRr..', '.rRRRRRRr.', 'rRRRRRRRRr', 'rrRRRRRRRr', 'rrrRRRRRrr', '.rrrrRRrr.', '..rrrrrr..'],
 sea_water=['.RRRRRRRR.', '.rEWEEWEr.', '..rRRRRr..', '.rRRRRRRr.', 'rRRRWWRRRr', 'rrRWRRRRRr', 'rrrRWWRRrr', '.rrrrRRrr.', '..rrrrrr..'],
 pot=['..RRRRRR..', '.RkkkkkkR.', '..rRRRRr..', '.rRRRRRRr.', 'rRRROORRRr', 'rrRRRRRRRr', 'rrrRRRRRrr', '.rrrrRRrr.', '..rrrrrr..'],
 salt=['.....W......', '....WWV.....', '...VWWWV.W..', '..vWWVWWWV..', '.wVWWWWVWWV.', 'wvVVWVWWWVVw', '.wwvvvvvvww.', '...wwwwww...'],
 clean_water=['..W..W....', '.W..W..W..', '..W..W....', '.RRRRRRRR.', '.reWEEWer.', '..rRRRRr..', '.rRRRRRRr.', 'rRRRRRRRRr', 'rrrRRRRRrr', '.rrrrRRrr.', '..rrrrrr..'],
 bottle=['...hH.....', '...HH.....', '..nPPN....', '..gPPn....', '..GNNg....', '..nPPN....', '..nPPN....', '..nPNn....', '..GNNg....', '..nPPN....', '..gPnn....', '...ggg....'],
 dry_log=['......CCCC..', '...CCCCcccc.', '.hhCcccCcccc', 'hllhccccccxx', 'hlHlhccxxx..', 'hllhxxx.....', '.hh.........'],
 dried_fish=['v..........v', '.v..tooo...v', '..vtooPoot.t', '..tKoPoooPto', '.tooooPooto.', '..ttooottt.t', '....ttt.....'],
 smoked_fish=['....w..w....', '...w..w.....', '....w..w....', '...uuiu...u.', '.uuOiuiOu.uu', 'uKuiOuOiuuOi', '.uiuOiuOiuu.', '..uuiuiuu.uu', '....uuu.....'],
 stew=['...W..W.....', '....W..W....', '...W..W.....', '.rRRRRRRRr..', 'rOnOyOGOOur.', '.rRRRRRRRr..', '.rRRRRRRRr..', '..rrRRRrr...', '...rrrrr....'],
 shoulder_pole=['...HHHHHH...', '.HHddddddHH.', 'Hd..........H'[:12], 'v.........dv', 'v..........v', 'vv........vv', 'h.h......h.h', 'lHlH....lHlH', 'HlHd....HlHd', '.dd......dd.'],
 drag_frame=['.........HH.', '........Hd..', '.HH....Hd...', 'hHd...HdH...', '..H.lHd..H..', '..lHdH..HHH.', '..HdH.HHd...', '.HdHHHd.....', 'HdHHd.......', 'dHd.........'],
 bamboo_bed=['........PP..', '......PPooP.', '....PPooPPoP', '..PPooPPooPn', 'PPooPPooPn.n', 'noPPooPn...n', 'n.noPn......', 'n...n.......', '....n.......'],
 drying_rack=['HHHHHHHHHHHH', '.H.S.S.S.Hd.', '.HsTsTsTsHd.', '.HsSsSsSsHd.', '.H.s.s.s.Hd.', 'HHHHHHHHHHHH', '.H..S..S.Hd.', 'H..sT.sT..Hd', 'H..sS.sS..Hd', 'H...s..s...H'],
 fish_trap=['.......HH...', '..PP...Hd...', '.PkkPoPHPo..', 'PkkkoPoPoPoo', 'PkkkPoPoPoPo', 'PkkkoPoPoPt.', '.PkkPotHtt..', '..PP...Hd...', 'E.EEE.EEE.EE'],
 salt_pan=['............', '...oPPPPo...', '.oPWWVWWPPo.', 'oPWVWWWVWWPo', 'toPWWVWWWPot', '.ttoPPPPott.', '...tttttt...'],
 storehouse=['.....Po.....', '...PoPoPo...', '.PoPoPoPoPo.', 'PoPoPoPoPoPo', '..NgNkkgNg..', '..NgNkkgNg..', '..NgNkkgNg..', '.HHHHHHHHHd.', '..H..H..Hd..', '..H..H..Hd..'],
 sun=['.....y.....', '.y...O...y.', '..y.....y..', '....yyy....', '...yyWyy...', 'yO.yWWyy.Oy', '...yyyyy...', '....yyy....', '..y.....y..', '.y...O...y.', '.....y.....'],
 bag=['....vVv.....', '...vV.Vv....', '..hHHHHHd...', '.hHHllHHHd..', '.hHlHHlHHd..', 'hHHHHHHHHHd.', 'hHHHHHHHHHd.', '.dHHHHHHHd..', '..ddddddd...'])
def icons(): return AH.icons(I, G)
def ground():
    P = dict(d_clay=mound(('rp1', 'wl2', 'or1'), 1), d_sand=mound(('rl2', 'rl3', 'rl4'), 2), d_vine=AG.bundle(('gr2', 'pl1', 'gr0', 'wl1'), 11, tip='gr3'))
    for n in range(1, 7): P['d_dry_log%d' % n] = AG.pile(n, 3.4, ('sl0', 'sl1', 'rl1', 'rl2'), ('wl4', 'wl3', 'wl1'))
    return P
def buildings():
    P = dict(drying_rack=rack(), drying_rack_fish=rack('fish'), drying_rack_logs=rack('logs'), salt_pan=pan(), salt_pan_full=pan('full'), salt_pan_salt=pan('salt'), storehouse=storehouse(), site_storehouse=site(2.6, 2.3), site_storehouse1=storehouse(1), fish_trap0=trap(), fish_trap1=trap(1)); return P
def shadows(): return dict(sh_b_drying_rack=AH.shadow(1.7, .8, 26), sh_b_salt_pan=AH.shadow(1.9, 1.5, 5), sh_b_storehouse=AH.shadow(2.6, 2.3, 74))
def everything(): P = ground(); P.update(shadows()); P.update(buildings()); P.update(farmer()); P.update(icons()); return P
if __name__ == '__main__':
    import sys; P = everything(); AH.sheet(P, sys.argv[1], 330, 4)
