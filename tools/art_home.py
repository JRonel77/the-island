"""The first night and what follows: campfire, hut, tide pools, clams, and the farmer spearing, eating and sleeping.
Every building stands on posts or walls you can see, and has real depth. Same light and palette as the rest."""
import math, numpy as np
from sprite import *; from iso import *; import art_gather as AG, art_farmer as AF, art_props as AP
from art_cabin import logs, stones, tiles, pal
R = np.random.default_rng
# ---------- fire
def flame(s, x, y, h, w, seed):
    """three tongues, hot in the middle"""
    rng = R(seed); T = [(0, 1.), (-w*.42, .62+.1*rng.random()), (w*.42, .66+.12*rng.random())]; k0 = rng.uniform(-1.2, 1.2)
    for c, a in (('or2', 1.), ('or4', .74), ('or5', .46), ('wh3', .2)):
        for dx, t in T:
            H = h*t*(a**.7); W = w*.40*a*(.65+.35*t)
            for j in range(int(H)):
                q = j/max(H, 1); ww = W*(1-q)**.7*(1+.5*math.sin(q*3.1)); cx = x+dx*(1-q*.5)*a+k0*q*q*1.6
                for i in range(int(round(-ww)), int(round(ww))+1): s.px(cx+i, y-j, c)
RING = ((-10, 0, 3.6, 2.8, 0), (-7, 4, 3.8, 3, 1), (0, 6, 4, 3.1, 1), (7.5, 4, 3.8, 3, 1), (10, 0, 3.5, 2.7, 1)); BACK = ((-6.5, -4, 3.4, 2.6, 0), (0, -5.5, 3.6, 2.7, 1), (6.5, -4, 3.4, 2.6, 0))
def campfire(state, f=0):
    s = Spr(44, 52, 22, 40); x, y = 22, 38
    for a, b, p, q, k in BACK: AG.pebble(s, x+a, y+b, p, q, k)
    s.fill(s.disc(x, y, 8.6, 4.6), 'ws0' if state != 'new' else 'ta0'); s.fill(s.disc(x, y+.4, 6.6, 3.2), 'ln1' if state != 'new' else 'ta1')
    if state == 'out':
        for a, b, c in ((-3, 0, 'sk1'), (-1, 1, 'sk2'), (2, 0, 'wh0'), (3, 1, 'sk1'), (0, -1, 'sk1'), (-4, 1, 'sk0'), (4, -1, 'sk0')): s.px(x+a, y+b, c); s.px(x+a+1, y+b, c)
        AG.limb(s, x-5, y+1, x+3, y-2, 2, 1.4, ('ln2', 'ln1', 'ln0'))
    else:
        w = AG.BR if state == 'new' else ('bk0', 'ln3', 'ln1')
        for a, b, c, d in ((-7, 1, 3, -7), (7, 1, -3, -7), (-2, 3, 1, -8), (4, 3, -1, -7)): AG.limb(s, x+a, y+b, x+c, y+d, 2.4, 1.8, w, .3)
        if state == 'low':
            for a, b, c in ((-3, 0, 'or2'), (-1, 1, 'or4'), (2, 0, 'or2'), (0, -1, 'or0'), (3, 1, 'or0'), (-4, 1, 'rp1')): s.px(x+a, y+b, c); s.px(x+a+1, y+b, c)
            flame(s, x, y, 7+f % 2, 5, f)
        if state == 'on': flame(s, x, y+1, (20, 17, 22, 18)[f], 13, f+3)
    for a, b, p, q, k in RING: AG.pebble(s, x+a, y+b, p, q, k)
    return s.outline().trim()
# ---------- reed thatch: long bundles in thick courses, each with a combed, ragged edge
def thatch(d, p, lit, seed, hh=9.):
    """d: px down the slope, p: px along"""
    n = np.floor(p); wave = .8*np.sin(p/9.+seed); rag = hsh(n, 0, seed) % 4; dd = d+wave+rag*.8; cr = np.floor(dd/hh).astype(int); y = dd-cr*hh; h = hsh(n, cr, seed+1) % 9; b = hsh(np.floor(p/5), cr, seed+2) % 4
    A = ('ta0', 'ta1', 'ta2', 'pa1', 'pa2') if lit else ('ws2', 'ta0', 'ta0', 'ta1', 'ta2')
    c = np.where(h < 2, C[A[1]], np.where(h > 6, C[A[3]], C[A[2]])); c = np.where((b == 0) & (h > 1), C[A[1]], c); c = np.where((y > hh*.55) & (h > 4), C[A[4]], np.where((y > hh*.4) & (h > 2), C[A[3]], c)); c = np.where(y < 1.6, C[A[0]], c); c = np.where((y < 3) & (h % 3 == 0), C[A[0]], c); return c
BAY = 1.7                                                                        # how much longer one more bay makes a hut or a store
def hut(n=0):
    """a low hut: driftwood ridge and corner poles, thick reed thatch right down to a knee-high wall, open doorway in the gable"""
    s = Iso(130+int(21*n), 130+int(14*n), 36, 92); U, V, UC, RZ, K, E = 2.7, 2.5+BAY*n, 1.35, 53., 27., 15.; roof = lambda u: RZ-K*np.abs(u-UC); vf = V+.34
    s.put('T', .5, lambda u, v, z: (u >= 0) & (u <= U) & (v >= 0) & (v <= V), 'ws0')
    s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= V) & (z >= 0) & (z < E-1), lambda u, v, z: logs(v*12+7, z, False, 5)[0])
    door = lambda u, z: (np.abs(u-UC) < .44) & (z < 29) & (z >= 0)
    # gable: bundles of reed tied to two cross poles
    def gable(u, v, z):
        p = np.floor(u*14); h = hsh(p, np.floor(z/7), 3) % 7; c = np.where(h < 2, C['ta1'], np.where(h > 5, C['pa1'], C['ta2'])); c = np.where(p % 4 == 0, C['ta0'], c); return np.where(roof(u)-z < 7, np.where(h < 4, C['ta0'], C['ta1']), c)
    s.put('R', V, lambda u, v, z: (u >= 0) & (u <= U) & (z >= 0) & (z < roof(u)-2) & ~door(u, z), gable)
    s.put('R', V-.5, lambda u, v, z: (np.abs(u-UC) < 1.1) & (z >= 0) & (z < np.minimum(34, roof(u)-9)), 'ln0', lit=False); s.put('L', UC-.44, lambda u, v, z: (v > V-.5) & (v < V) & (z >= 0) & (z < 29), 'ln1'); s.put('T', .6, lambda u, v, z: (np.abs(u-UC) < .42) & (v > V-.5) & (v <= V), 'ws2')
    for z0 in (30.5,): s.put('R', V+.05, lambda u, v, z: (z > z0) & (z < z0+3.2) & (roof(u)-3 > z), lambda u, v, z: np.where(z > z0+2.2, C['wh0'], np.where(z > z0+1, C['rl2'], C['sl1'])))
    for u0, h in ((.06, E+3), (UC-.5, 31), (UC+.5, 31), (U-.06, E+3)): s.post(u0, V+.08, 0, h, 4, ('ln3', 'sl0', 'rl1', 'rl2', 'rl3', 'rl1'))
    # roof: the left slope in half shade, thick at the edge; the right slope is seen almost edge-on
    s.put('Su', (RZ-K*UC, K), lambda u, v, z: (u >= -.34) & (u <= UC) & (v >= -.3) & (v <= vf), lambda u, v, z: thatch((UC-u)*32, v*12+30, False, 5), warp=lambda u, v: -.9*np.sin(np.pi*np.clip((v+.3)/(vf+.3), 0, 1)))
    s.put('Su', (RZ+K*UC, -K), lambda u, v, z: (u >= UC) & (u <= U+.34) & (v >= -.3) & (v <= vf), lambda u, v, z: thatch((u-UC)*32, v*12+30, True, 8))
    s.put('R', vf, lambda u, v, z: (u >= -.34) & (u <= U+.34) & (z <= roof(u)+.6) & (z >= roof(u)-7+2.*(np.abs(u-UC) > 1.45)), lambda u, v, z: (lambda d, h: np.where(d < 1.6, C['pa2'], np.where(d > 5.6, C['ta0'], np.where(h < 2, C['ta1'], np.where(h > 5, C['pa1'], C['ta2'])))))(roof(u)-z, hsh(np.floor(u*14), 0, 4) % 8))
    s.put('L', -.34, lambda u, v, z: (v >= -.3) & (v <= vf) & (z <= roof(np.array(-.34))+.6) & (z >= roof(np.array(-.34))-5-(hsh(np.floor(v*12), 0, 6) % 3)), lambda u, v, z: np.where(hsh(np.floor(v*12), 1, 6) % 3 == 0, C['ws3'], C['ta0']))
    # ridge: a second layer of reed held down by crossed driftwood poles
    comb = lambda q, a: lambda u, v, z: (lambda h: np.where(h < 3, C[a[0]], np.where(h > 7, C[a[2]], C[a[1]])))(hsh(np.floor(q(u, v)), np.floor(v*1.6), 9) % 10)
    s.box(UC-.24, -.4, UC+.24, vf+.1, RZ-6, RZ+2.6, comb(lambda u, v: v*12, ('ta2', 'pa1', 'pa2')), comb(lambda u, v: u*14, ('ta1', 'ta2', 'pa1')), comb(lambda u, v: v*12, ('ta0', 'ta1', 'ta2')), hi='pa2', hil='ta2')
    for v0 in (.1, *(1.25+BAY*i for i in range(n+1)), V+.2):
        x, y = s.P(UC, v0, RZ+2); s.k += 1
        for sx in (-1, 1):
            for t in np.linspace(-1, 1, 30):
                X, Y = int(x+sx*t*6), int(y-t*7)
                for i, c in enumerate(('rl3', 'sl2')):
                    if 0 <= Y < s.h and 0 <= X+i < s.w: s.a[Y, X+i] = C[c]; s.F[Y, X+i] = 1e4+v0; s.id[Y, X+i] = s.k
    s.lines(); return s.outline().trim()
def pole(s, x0, y0, x1, y1, w=3, tones=('sl2', 'rl2', 'rl3'), rim='ln2'):
    """a round pole from any side: lit on the right and on top, with its own dark edge so that it reads in front of other things"""
    dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy) or 1; t = np.clip(((s.X-x0)*dx+(s.Y-y0)*dy)/L/L, 0, 1); ox, oy = s.X-x0-t*dx, s.Y-y0-t*dy; d = np.hypot(ox, oy); side = (ox*.8-oy*.6)/max(w/2, .5); s.fill(d < w/2+1, rim); s.fill(d < w/2, tones[1]); s.fill((d < w/2) & (side < -.3), tones[0]); s.fill((d < w/2) & (side > .35), tones[2])
def site(U, V, stage=0, heap='drift', U0=0, t=False):
    """a building site: trodden earth, pegs with a cord round them, and what you brought. stage 1 of the hut: the poles stand"""
    A, B = (V, U) if t else (U, V); s = Spr(int(12*B+14*A)+60, int(8*(U+V))+100, 30, 80+int(8*A)); P = (lambda u, v, z=0: (s.ox+14*(V-v)+12*(U-u), s.oy+8*(U-u-V+v)-z)) if t else lambda u, v, z=0: (s.ox+14*u+12*v, s.oy+8*(v-u)-z); rng = R(int(U*10+V)); uu = lambda: ((s.X-s.ox)*8-(s.Y-s.oy)*12)/(14*8+8*12); vv = lambda: ((s.X-s.ox)*8+(s.Y-s.oy)*14)/(14*8+8*12)
    a, b = uu(), vv(); m = (a > .06) & (a < A-.06) & (b > .06) & (b < B-.06); n = hsh(np.floor(a*7), np.floor(b*7), 3) % 9; s.fill(m, 'rl1'); s.fill(m & (n < 3), 'rl2'); s.fill(m & (n == 8), 'ta0'); edge = m & ((a < .16) | (a > A-.16) | (b < .16) | (b > B-.16)) & (n < 5); s.fill(edge, 'ta0')
    post = lambda u, v, h, w=3.2: pole(s, *P(u, v), *P(u, v, h), w)
    cord = lambda p, q: [s.px(round(x), round(y+1.2*math.sin(math.pi*t)), 'wh2' if k % 3 else 'wh0') for k, t in enumerate(np.linspace(0, 1, 90)) for x, y in [(p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t)]]
    C4 = [(0, 0), (U, 0), (U, V), (0, V)]
    if stage:
        M = U/2; h = 27; r = 53; back = lambda v: [post(0+.06, v, h), post(U-.06, v, h), post(M, v, r, 4)]; raf = lambda v: [pole(s, *P(-.2, v, h-6), *P(M, v, r), 2.6), pole(s, *P(U+.2, v, h-6), *P(M, v, r), 2.6)]
        back(.05); raf(.05); [raf(v) for v in (V*.35, V*.68)]; pole(s, *P(U-.06, -.1, h), *P(U-.06, V+.1, h), 2.8); pole(s, *P(M, -.25, r+1), *P(M, V+.25, r+1), 3.8); pole(s, *P(.06, -.1, h), *P(.06, V+.1, h), 2.8); back(V-.05); raf(V-.05)
    else:
        for i in (1, 0, 2): u, v = C4[i]; q = P(u, v); pole(s, *q, q[0], q[1]-8, 2.4)
        for i in range(4): cord(P(*C4[i], 6), P(*C4[(i+1) % 4], 6))
        q = P(*C4[3]); pole(s, *q, q[0], q[1]-8, 2.4)
        x, y = P(U*.62, V*.36)
        for i, (dx, dy) in enumerate(((-9, 0), (-5, 3), (-1, 6), (-4, -1), (0, 2))): pole(s, x+dx-11, y+dy+4, x+dx+12, y+dy-9, 3.2, ('ln4', 'sl2', 'rl3') if i % 2 else ('sl1', 'rl2', 'rl4'))
    return s.outline().trim()
# ---------- the shore at low water
def pool(f):
    """a rock basin that keeps sea water when the tide is out, with fish trapped in it"""
    s = Spr(60, 42, 30, 28); x, y = 30, 24; rk = lambda a, b, p, q, k=0: stone(s, x+a, y+b, p, q, k)
    for q in ((-15, -5, 5.5, 4.6), (-6, -9, 6, 5, 1), (5, -9.5, 6.4, 5.4), (15, -6, 6, 5, 1)): rk(*q)
    m = s.disc(x, y, 17, 8.6); s.fill(m, 'te0'); s.fill(s.disc(x+1.5, y-1, 13.6, 6), 'te1'); s.fill(m & (s.Y < y-5.6), 'sk0'); s.fill(s.disc(x-6, y+3, 5, 1.6), 'sg0')
    for i in (range(-9, -4), range(3, 9)): [s.px(x+j+f, y-3+(j > 0)*5, 'te2') for j in i]
    if f >= 0:
        for a, b, d in ((-5+f, 0, 1), (6-f, -2, -1), (1, 4-f, 1)):
            for i, c in enumerate(('ln1', 'sk0', 'sk1', 'sk0', 'ln1')): s.px(x+a+d*(i-2), y+b, c)
            s.px(x+a-d*3, y+b-1, 'ln1'); s.px(x+a-d*3, y+b+1, 'ln1'); s.px(x+a, y+b+1, 'sk0')
    for q in ((-19, 1, 5, 4.2), (-12, 7, 6, 4.6, 1), (0, 9.5, 6.6, 4.6), (12, 7.5, 6.2, 4.8, 1), (19.5, 1, 5.4, 4.6)): rk(*q)
    for a, b in ((-13, 4), (-11, 4), (1, 6), (14, 4), (12, 5)): s.px(x+a, y+b, 'pl2'); s.px(x+a, y+b+1, 'pl1'); s.px(x+a+1, y+b+1, 'pl0')
    return s.outline().trim()
def stone(s, x, y, a, b, k=0):
    m = s.disc(x, y, a, b); s.fill(m, 'ss1'); s.fill(m & ((s.X-x)/a*.5-(s.Y-y)/b > .1), 'ss2' if not k else 'sl1'); s.fill(m & ((s.X-x)/a*.5-(s.Y-y)/b > .62), 'sl2' if not k else 'sl3'); s.fill(m & ((s.X-x)/a*.5-(s.Y-y)/b < -.55), 'ss0'); o = s.disc(x, y, a+1, b+1) & ~m & (s.Y < y+b*.4); s.fill(o & (s.a >= 0), 'ln1')
def clam(k):
    """a low bump in wet sand with two breathing holes: somebody lives there"""
    s = Spr(30, 18, 14, 11); s.fill(s.disc(14, 10, 10, 4.6), 'rl2'); s.fill(s.disc(14, 9.6, 8.2, 3.4), 'rl3'); s.fill(s.disc(15, 8.6, 5.4, 2), 'rl4')
    for a, b in (((10, 9), (15, 10)), ((13, 8), (18, 10)))[k]: s.px(a, b, 'ln2'); s.px(a+1, b, 'ln3'); s.px(a, b+1, 'rl1')
    s.blit(AG.W.A(['.wWw.', 'wWpWw', 'cWpWc'], 2, w='wh1', W='wh3', p='rp5', c='sk2'), 19-k*10, 12); return s.trim()
def clam_dug(): s = Spr(28, 16, 13, 10); s.fill(s.disc(13, 9, 8, 3.8), 'rl1'); s.fill(s.disc(13, 9.4, 5.6, 2.4), 'ta0'); [s.px(x, y, c) for x, y, c in ((20, 9, 'rl4'), (21, 10, 'rl3'), (19, 11, 'rl4'), (5, 10, 'rl3'), (6, 11, 'rl4'))]; return s.trim()
def reed_cut():
    s = Spr(20, 10, 9, 7)
    for x, h in ((3, 3), (5, 2), (7, 4), (10, 3), (12, 2), (14, 3)): [s.px(x, 7-j, 'pl1' if j < h-1 else 'ta2') for j in range(h)]
    return s.trim()
# ---------- the farmer
SPEAR = dict(back=(['W............', '.S...........', '..hm.........', '...hm........', '....hm.......', '.....hm......', '......hm.....', '.......hm....', '........hm...', '.........hm..', '..........hm.'], 6, 6),
             up=(['.........S', '........hm', '.......hm.', '......hm..', '.....hm...', '....hm....', '...hm.....', '..hm......', '.hm.......', 'hm........'], 4, 5),
             fwd=(['hm..........', '.hm.........', '..hhm.......', '....hhm.....', '......hhm...', '........hhm.', '..........SW'], 3, 2))
FOOD = (['oOy', '.oO'], 0, 1)
def farmer():
    out = {}
    for face, back, flip in (('se', 0, 0), ('sw', 0, 1), ('ne', 1, 0), ('nw', 1, 1)):
        for i, (d, sw, h, bb) in enumerate((('up', (9, 11), (10, 11), 1), ('up', (8, 9), (9, 8), 1), ('fwd', (11, 18-2*back), (12, 19-2*back), 0))): out['f_%s_spear%d' % (face, i)] = AF.pose(back, flip, SPEAR[d], None, bb, h, swing=sw, legs=((-1, 0, 0), (1, 0, 0)))
        K0 = AF.K; AF.K = dict(K0, o='or1', O='or3', y='or5')
        out['f_%s_eat0' % face] = AF.pose(back, flip, FOOD, None, 0, (9, 11), swing=(8, 13)); out['f_%s_eat1' % face] = AF.pose(back, flip, FOOD, None, 0, (10, 14), swing=(9, 15)); AF.K = K0
    for i in range(2): out['f_sleep%d' % i] = asleep(i)
    return out
def asleep(f):
    """on the side, head on an arm, cap off beside it"""
    s = Spr(44, 26, 20, 18); key = dict(h='wl0', H='wl2', s='rl4', S='rp4', t='te1', T='te0', w='te2', a='wh2', A='wh1', b='bk0', o='ln3', e='ln2', r='rp1', R='rp2')
    rows = (['..............ttt...........', '..HHHHs....ttwttttaaa.......', '.HHHHHss.tttttttaaaaaabbbb..', 'HHHHHseSStttttaaaaaaaabbbbo.', 'hHHHHssSssttTaaaaaaAAAbbbooo', 'hhHHHsssssssTTaaaAAA..bbbooo', '.hhhh.ssssssTTAAAA......ooo.'], ['............tttt............', '..HHHHs....twttttttaaa......', '.HHHHHss.ttttttttaaaaabbbb..', 'HHHHHseSStttttaaaaaaaabbbbo.', 'hHHHHssSssttTaaaaaaAAAbbbooo', 'hhHHHsssssssTTaaaAAA..bbbooo', '.hhhh.ssssssTTAAAA......ooo.'])[f]
    q = ascii_spr(rows, key, 13, 6).outline(); s.blit(q, 22, 20); s.blit(ascii_spr(['.rRR.', 'rrRRR', 'rrrrr'], key, 0, 0).outline(), 1, 13); return s.trim()
# ---------- pictures for the bag
G = dict(s='sk0', S='sk1', T='sk2', w='wh0', W='wh3', V='wh2', v='wh1', h='wl4', H='wl2', d='wl0', l='wl5', k='ln3', K='ln0', g='pl0', G='gr0', n='gr2', N='gr4', r='bk0', R='bk2', c='rl2', C='rl4', x='rl0', p='rp5', o='ta2', t='ta1', q='ta0', y='or5', O='or3', u='or1', e='te1', E='te2', f='te0', P='pa2', a='or2', b='rp1', B='rp3', m='sl2', M='sl3')
I = dict(
 reeds=['.P..P...P...', '.Po.oP.oP.P.', '..o.oo.o.oo.', '..oo.o.oo.o.', '...oooooo...', '...vVVVV....', '...cvvvv....', '...otoot....', '..otoo.ot...', '..to.ot.ot..', '.ot..to..o..'],
 shellfish=['....TTTT....', '..sTSTSTT...', '.sSTSTSTST..', 'sSSTSSTSSTT.', 'sSSSSSSSSST.', '.kkkkkkkkk..', 'sWVVVVVVVWs.', '.sSVppVVSs..', '..sssSSss...'],
 fish=['.......TT....', '..sTTTTTT..s.', '.sSTTTSSSs.sS', 'sKSSTSSSTSsS.', 'sSSSSSTSSSsS.', '.VVSSSSSs.sS.', '..VVVVs....s.', '....ss.......'],
 roast_fish=['h..........h.', '.h..uOOu..h..', '..uOOOyOu.u..', '.uKOyOOOOuOu.', '.uOOOuOOyOOu.', '..uOOOOOu.uu.', '...uuuuu.....', '.h........h..'],
 roast_clams=['....VVVV....', '..VWVWVWV...', '.VWVWVWVWV..', 'wVWVVWVVWVV.', '.kkkkkkkkk..', 'wOyOOyOyOOw.', '.wuOyyOOuw..', '..wwwwwww...'],
 spear=['..........TW', '.........STW', '.........SS.', '........vV..', '.......vV...', '......hH....', '.....hH.....', '....hH......', '...hH.......', '..hH........', '.hH.........', 'hH..........'],
 dig_stick=['.......HH...', '......hHd...', '......hH....', '.....hH.....', '.....hH.....', '....hH......', '....hH......', '...hH.......', '...dK.......', '..dK........', '..K.........'],
 reed_mat=['..oPoPoPoP..', '.oPoPoPoPo..', '.PoPoPoPoPo.', 'vVvVvVvVvVv.', 'oPoPoPoPoPo.', 'PoPoPoPoPoP.', 'vVvVvVvVvVv.', '.oPoPoPoPoP.', '.tototototo.'],
 straw_cape=['....vVVv....', '...oPooPo...', '..oPoPoPoo..', '.tooPooPoot.', '.oPoooPoPoo.', 'toPoPooPooPt', 'oototoototoo', 'oPoPoPooPoPo', '.t.o.t.o.t..'],
 campfire=['.....O......', '....Oy......', '...OyyO.O...', '...OyWyOO...', '..OyyWWyO...', '..OyWWWyO...', '.sTOyyyOTs..', 'sST.HhH.TSs.', 'ssSThHhTSss.', '..ssSTTsss..'],
 hut=['.....hoh....', '.....oPo....', '....oPoPo...', '...oPoPoPo..', '...toPoPot..', '..oPo.k.oPo.', '.toPokkkoPot', '.oPo.kKk.oPo', '..h..kKk..h.', '..h..kKk..h.'],
 b_food=['...hHH....', '..OOuuh...', '.OyOOOu...', 'OyOOOOOu..', 'OOOOOOOu..', 'uOOOOOu...', '.uuuuu.VV.', '......VVW.', '.......VV.'], b_rest=['...yyy....', '..yy......', '.yyy..kkk.', '.yyy....k.', '.yyy...k..', '.yyyy.kkk.', '..yyyyyy..', '....yyy...'], b_warm=['....O.....', '...OO..O..', '..OyO.OO..', '..OyyOyO..', '.OyyWyyOO.', '.OyWWWyyO.', '.OyWWWyO..', '..OyWyO...', '...OOO....'], b_water=['....E.....', '....EE....', '...eEE....', '..eeEEE...', '.eeEEWEE..', '.eeEEWEE..', '.feeEEEe..', '..feeee...', '...fff....'])
def icons(I=I, G=G):
    out = {'i_'+k: ascii_spr(r, G, 0, 0).outline().trim() for k, r in I.items()}
    for q in out.values(): q.ox = q.oy = 0
    return out
def ground():
    P = {'pool%d' % f: pool(f) for f in range(2)}; P.update({'clam%d' % k: clam(k) for k in range(2)}); P.update(c_clam=clam_dug(), c_reed=reed_cut(), c_pool=pool(-1), d_reeds=AG.bundle(('ta2', 'pa1', 'ta1', 'ta0'), 7, tip='pa2')); return P
def buildings():
    P = dict(campfire_new=campfire('new'), campfire_out=campfire('out'), hut=hut(), site_hut=site(2.7, 2.5), site_hut1=site(2.7, 2.5, 1)); P.update({'campfire_on%d' % f: campfire('on', f) for f in range(4)}); P.update({'campfire_low%d' % f: campfire('low', f) for f in range(2)}); return P
def shadow(U, V, h):
    """what a building throws on the ground: its own floor, drawn out to the left. The middle of the picture is its left corner"""
    s = Spr(260, 130, 130, 65); pts = [(14*u+12*v-k*h*.62, 8*(v-u)-k*h*.10) for k in (0, 1) for u, v in ((0, 0), (U, 0), (U, V), (0, V))]; P = sorted(pts)
    def half(L):
        o = []
        for p in L:
            while len(o) > 1 and (o[-1][0]-o[-2][0])*(p[1]-o[-2][1])-(o[-1][1]-o[-2][1])*(p[0]-o[-2][0]) <= 0: o.pop()
            o.append(p)
        return o
    H = half(P)[:-1]+half(P[::-1])[:-1]; m = np.ones(s.a.shape, bool)
    for (a, b), (c, d) in zip(H, H[1:]+H[:1]): m &= (c-a)*(s.Y-65-b)-(d-b)*(s.X-130-a) >= 0
    s.a[m] = C['vo0']; return s.trim()
def passage(s, z, on):
    """outline, but no line across an opening. on(u, v): the floor at height z that goes on in the next picture"""
    was = s.a.copy(); s.outline(); u, v, _ = s.plane('T', z); u, v = s.uv(u, v) if hasattr(s, 'raw') else (u, v); s.a[(was < 0) & (s.a >= 0) & on(u, v)] = -1; return s
def shadows(): return dict(sh_b_hut=shadow(2.7, 2.5, 44))
def everything(): P = ground(); P.update(shadows()); P.update(buildings()); P.update(farmer()); P.update(icons()); return P
def sheet(P, path, w=330, k=4, order=None):
    s = Spr(w, 900); s.a[:] = C['gr4']; x, y, rh = 4, 4, 0
    for n in order or P:
        q = P[n]
        if x+q.w > w-4: x = 4; y += rh+4; rh = 0
        s.blit(q, x+q.ox, y+q.oy); x += q.w+4; rh = max(rh, q.h)
    pix.write(path, pix.up(RGB[s.a[:y+rh+4]], k))
if __name__ == '__main__':
    import sys; sheet(everything(), sys.argv[1])
