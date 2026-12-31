"""Ducks and goats, wild and kept: the animals, their pens, the duck trap, eggs, milk and dung.
A pen is drawn in parts (ground, back fences, things inside, front fences), so that the animals walk about between them."""
import math, numpy as np
from sprite import *; from iso import *; import art_home as AH, art_gather as AG, art_heaps as HP
from art_home import pole, thatch
from art_cabin import logs
flip = HP.flip
def spr(rows, G, ox=None): n = max(map(len, rows)); return ascii_spr([r.ljust(n, '.') for r in rows], G, n//2 if ox is None else ox, len(rows)-1).outline().trim()
# ---------- goats: small, tough, horns swept back, a beard. Three coats
COATS = [dict(c='wh2', C='wh3', s='wh0', r='wh2', R='wh3', q='wh0', d='sl2'), dict(c='wl2', C='wl4', s='wl0', r='wl2', R='wl4', q='wl0', d='ln3'), dict(c='rs0', C='rs2', s='vo0', r='wh1', R='wh3', q='wh0', d='vo0')]
HEADUP = ['....hh............', '...h.nh...........', '..Cch.n...........', '.CcccEE...........']
GOAT = [HEADUP+['cckccc.........R..', 'nccccc........Rr..', '.bsscCCCCCRRRRRr..', '.b..sccccccrrrrrq.', '.b..sccccccrrrrrq.', '....sccccccrrrrrq.', '....sssccccrrrrqq.', '.....ssssssqqpqq..', '.....cs.s..rq.qr..', '.....ds.d..rq.qd..', '.....d..d..d...d..', '.....n..n..n...n..'],
  HEADUP+['cckccc.........R..', 'nccccc........Rr..', '.bsscCCCCCRRRRRr..', '.b..sccccccrrrrrq.', '.b..sccccccrrrrrq.', '....sccccccrrrrrq.', '....sssccccrrrrqq.', '.....ssssssqqpqq..', '....cs...s.rq..qr.', '....d....sdr....d.', '...d......dd....d.', '...n......n.....n.'],
  ['...............R..', '..............Rr..', '....CCCCCCRRRRRr..', '...cccccccrrrrrrq.', '..ccsccccccrrrrrq.', 'h.ccsccccccrrrrrq.', '.hhcsssccccrrrrqq.', 'nCcEE.sssssqqpqq..', 'Cccc.cs.s..rq.qr..', 'ckc..ds.d..rq.qd..', 'nc...d..d..d...d..', '.b...n..n..n...n..'],
  ['....hh............', '...h.nh...........', '..Cch.n...........', '.CcccEE...........', 'cckccc............', 'nccccCCCCCRRRRR...', '.bsscccccccrrrrrR.', '.b.sccccccrrrrrrrq', '...sssccccrrrrrqqq', '..dcssssssqqqqqdq.', '...nn.......nnn...']]
def goats():
    P = {}
    for k, co in enumerate(COATS):
        G = dict(co, h='sk1' if k != 1 else 'sk2', n='ln0', k='ln0', b=co['s'], E=co['s'], p='rp4')
        for i, r in enumerate(GOAT): q = spr(r, G, 9); P['goat%d_l%d' % (k, i)] = q; P['goat%d_r%d' % (k, i)] = flip(q)
    return P
# ---------- the spot-billed duck, the wild duck of East Asian marshes: brown, a pale face, a dark line through the eye, a yellow tip to the bill
DG = dict(b='ln4', B='ws3', m='ta0', M='ta1', p='wh1', P='wh2', k='ln0', y='or4', w='wh3', t='te0', o='or2', O='or0', l='pl1')
DUCK = [['..bbb.......', '.bbbbb......', '.kkkpp......', 'ykpppp......', '..ppp......B', '..mMpmmmmmbB', '..MmBMBMwwb.', '..mMmBMttBb.', '...mMmMmmm..', '.....o.o....', '....oO.oO...'],
  ['..bbb.......', '.bbbbb......', '.kkkpp......', 'ykpppp......', '..ppp......B', '..mMpmmmmmbB', '..MmBMBMwwb.', '..mMmBMttBb.', '...mMmMmmm..', '....o...o...', '...oO....oO.'],
  ['...........B', '....mmmmmmbB', '...MmBMBMwwb', '..pmMmBMttBb', '.pppMmMmmmm.', '.bpp..o.o...', 'bbkp..o.o...', 'bbky.oO.oO..'],
  ['...bbb.....B', '..mpbbmmmmbB', '..pkkpBMBwwb', '..MppmBMttBb', '..mMmMmMmmm.', '...mmmmmmm..']]
SWIM = ['..bbb.......', '.bbbbb......', '.kkkpp......', 'ykpppp......', '..ppp......B', '..mMpmmmmmbB', '..MmBMBMwwb.', '..mMmBMttBb.', '.T.TTT.TTT.T']
def ducks():
    P = {}
    for i, r in enumerate(DUCK): q = spr(r, DG, 6); P['hen_l%d' % i] = q; P['hen_r%d' % i] = flip(q)
    q = spr(SWIM[:-1], DG, 6); P['duck_l0'] = q; P['duck_r0'] = flip(q); return P
# ---------- pens. P gives the place on the sprite of a point in the pen
class Pen(Spr):
    def __init__(s, U, V, up=60): super().__init__(int(12*V+14*U)+44, int(8*(U+V))+up+24, 20, up+int(8*U)); s.U, s.V = U, V
    def at(s, u, v, z=0): return (s.ox+14*u+12*v, s.oy+8*(v-u)-z)
WOOD = ('wl0', 'wl2', 'wl4'); FAR = ('ws2', 'wl1', 'wl3')
def ground(U, V, seed, wear):
    """bare trodden earth with straw on it, ragged at the edge, grass left in the corners"""
    s = Pen(U, V); u, v = s.floor(); n = hsh(np.floor(u*9), np.floor(v*9), seed) % 12; e = np.minimum(np.minimum(u, U-u), np.minimum(v, V-v)); m = (e > -.12+.03*n/2) & (e > -.1); s.fill(m, 'rl1')
    s.fill(m & (n < 3), 'rl2'); s.fill(m & (n == 5), 'rl0'); s.fill(m & (n == 9), 'ta1'); w = ((u-wear[0])/wear[2])**2+((v-wear[1])/wear[3])**2 < 1; s.fill(w & (n > 3), 'rl0'); s.fill(w & (n == 4), 'ta0')
    rng = np.random.default_rng(seed)
    for _ in range(int(U*V*4)): x, y = s.at(rng.uniform(.2, U-.2), rng.uniform(.2, V-.2)); L = rng.integers(2, 5); d = rng.choice((-1, 1)); [s.px(x+i, y+d*i*.5, 'pa2' if i else 'ta2') for i in range(L)]
    g = m & (e < .2) & (hsh(np.floor(u*6), np.floor(v*6), seed+3) % 5 < 2); s.fill(g, 'gr0'); s.fill(g & (n < 4), 'gr2'); return s.trim()
def rails(U, V, a, b, gate=None, h=13):
    """split rails between posts from a to b (one side of the pen). gate: where the hurdle hangs"""
    s = Pen(U, V); (u0, v0), (u1, v1) = a, b; L = math.hypot(u1-u0, v1-v0); n = max(2, round(L/1.35)); X = lambda t, z: s.at(u0+(u1-u0)*t, v0+(v1-v0)*t, z); lit = v0 == v1; far = (v0 == 0 and v1 == 0) or (u0 == U and u1 == U); T = FAR if far else WOOD if lit else ('ws2', 'wl0', 'wl2')
    k = np.random.default_rng(int(u0*7+v0*3+u1)); T3 = [i/n for i in range(n+1)]
    for i in range(n):                                            # two rails with air between them: you see the goats through it
        for z in (3.5, 9):
            j, q = k.uniform(-.7, .7, 2); (x0, y0), (x1, y1) = X(T3[i], z+j), X(T3[i+1], z+q)
            for x in range(round(x0), round(x1)+1): y = y0+(y1-y0)*(x-x0)/(x1-x0); [s.px(x, y+d, c) for d, c in ((-1, T[2]), (0, T[1]), (1, T[0]), (2, 'ln3'))]
    for i, t in enumerate(T3): pole(s, *X(t, -1), *X(t, h+(i % 2)), 2.8, T, 'ln2'); x, y = X(t, h+(i % 2)); s.px(x-1, y-1, 'wl5'); s.px(x, y-1, 'wl5')
    if gate:                                                      # a woven willow hurdle, tied to its posts with rope
        g0, g1 = gate; 
        for z in np.arange(2, 12, 1): [s.px(*X(t, z), ('ta2', 'ta1', 'pa2', 'ta0')[(int(z)//2+int((t-g0)*L*5)) % 4]) for t in np.linspace(g0, g1, 90)]
        for t in np.linspace(g0, g1, 4): pole(s, *X(t, 0), *X(t, 13), 1.6, ('ta0', 'ta1', 'pa2'), 'ln3')
        for t in (g0, g1): pole(s, *X(t, -1), *X(t, 15), 2.8, T, 'ln2'); [s.px(X(t, z)[0]+i, X(t, z)[1], 'wh2' if i else 'wh0') for z in (4, 10) for i in (-2, -1, 0, 1)]
    return s.outline().trim()
def wicker(U, V, a, b, gate=None):
    """a low fence of willow rods woven round stakes: in front of one stake, behind the next"""
    s = Pen(U, V); (u0, v0), (u1, v1) = a, b; L = math.hypot(u1-u0, v1-v0); lit = v0 == v1; far = v0 == v1 == 0 or u0 == u1 == U; X = lambda t, z=0: s.at(u0+(u1-u0)*t, v0+(v1-v0)*t, z); N = round(L*2); A = ('ta0', 'ta1', 'ta2', 'pa2') if lit and not far else ('ws2', 'ta0', 'ta1', 'ta2')
    for t in np.linspace(0, 1, 420):
        for z in range(0, 9):
            row = z//2; k = int(t*N); q = t*N-k; up = (row+k) % 2; c = A[1 if up else 2] if 0 < q < 1 else A[0]; c = A[0] if z % 2 == 0 else (A[3] if up and .3 < q < .7 else c); s.px(*X(t, z), c)
    for i in range(N+1):
        x, y = X(i/N); x, y = round(x), round(y); h = 10+(i*5) % 3; w = [(j < 1 or (j//2+i) % 2 or j > 8) for j in range(h)]; [(s.px(x, y-j, 'wl4' if lit else 'wl2'), s.px(x-1, y-j, 'wl0' if lit else 'ws1')) for j in range(h) if w[j]]
    if gate:
        for t in gate: pole(s, *X(t, -1), *X(t, 13), 2.4, WOOD, 'ln2')
        m = (gate[0]+gate[1])/2; [s.px(X(m, 6)[0]+i, X(m, 6)[1]-i*.6, 'wh2') for i in (-2, -1, 0, 1, 2)]
    return s.outline().trim()
def trough(A, B, full, h=6, stuff=None):
    """a log split in half and hollowed out, on two bits of wood. Its corner is the anchor"""
    s = Iso(int(14*A+12*B)+20, int(8*(A+B))+h+30, 8, int(8*A)+h+14); W = lambda u, v, z: np.where(np.floor(z) >= h-1, C['wl5'], np.where(np.floor(z) % 3 == 1, C['wl1'], np.where(hsh(np.floor(u*9), np.floor(z), 4) % 6 == 0, C['wl0'], C['wl2'])))
    s.box(0, 0, A, B, 1, h, 'wl4', W, 'ws1'); inn = lambda u, v, z: (u > .11) & (u < A-.1) & (v > .07) & (v < B-.08); s.put('T', h, inn, 'ln2', bias=.3)
    if full: s.put('T', h, lambda u, v, z: (u > .13) & (u < A-.12) & (v > .11) & (v < B-.10), stuff or (lambda u, v, z: (lambda n: np.where(n < 2, C['te2'], np.where(n < 5, C['te1'], C['te0'])))(hsh(np.floor((u+v*.6)*7), np.floor(v*13), 5) % 11)), bias=.6)
    else: s.put('T', h, lambda u, v, z: (u > .13) & (u < A-.12) & (v > .07) & (v < .15), 'ws0', bias=.6)
    return s.outline().trim()
def rack(full, t=False):
    """a hay rack: two crossed frames of poles with cut greens between them"""
    s = Pen(.4, 1., 44) if t else Pen(1., .4, 44); P = (lambda u, v, z=0: s.at(.4-v, 1-u, z)) if t else s.at; T = ('wl0', 'wl2', 'wl4')
    for u in (.05, .95): pole(s, *P(u, 0), *P(u, .4, 19), 2.4, FAR, 'ln2')
    if full:
        r = np.random.default_rng(6)
        for i in range(210):
            u = r.uniform(.02, .98); z = r.uniform(8, 20+5*math.sin(math.pi*u)); v = .2+r.uniform(-1, 1)*.18*(z-4)/14; x, y = P(u, v, z); c = ('pl0', 'pl1', 'gr0', 'gr2', 'pl2', 'gr3')[min(5, int((z-8)/16*4+r.uniform(0, 2.4)))]; d = r.choice((-1, 1)); [s.px(x+d*j, y-j*.8+j*j*.22, c) for j in range(4)]
    for u in (.05, .28, .5, .72, .95): pole(s, *P(u, .2, 5), *P(u, .42, 17), 1.4, T, 'ln3')
    for u in (.05, .95): pole(s, *P(u, .4), *P(u, 0, 19), 2.4, T, 'ln2')
    pole(s, *P(-.06, .42, 17), *P(1.06, .42, 17), 2.2, T, 'ln2'); pole(s, *P(0, .2, 6), *P(1, .2, 6), 1.8, T, 'ln2'); return s.outline().trim()
def byre(A=2., B=1.05):
    """the goats' shelter: log walls behind and beside, open in front, a reed roof that drains into the trough"""
    s = Iso(130, 120, 24, 78); H, E = 31., 17.; k = (E-H)/B; z = lambda v: H+k*v
    s.put('T', .4, lambda u, v, z_: (u >= 0) & (u <= A) & (v >= 0) & (v <= B), lambda u, v, z_: np.where(hsh(np.floor(u*9), np.floor(v*9), 2) % 5 < 2, C['ta1'], np.where(hsh(np.floor(u*9), np.floor(v*9), 2) % 5 == 4, C['ws2'], C['ta0'])))
    s.put('R', .12, lambda u, v, zz: (u >= 0) & (u <= A) & (zz >= 0) & (zz < H-2), lambda u, v, zz: np.where(np.floor(zz) % 6 == 0, C['ln0'], np.where(np.floor(zz) % 6 > 3, C['ws1'], C['ln2'])), lit=False)
    s.put('L', A-.1, lambda u, v, zz: (v >= .1) & (v <= B) & (zz >= 0) & (zz < z(v)-1), lambda u, v, zz: np.where(np.floor(zz) % 6 == 0, C['ln1'], np.where(np.floor(zz) % 6 > 3, C['ws3'], C['ws2'])), lit=False)
    s.put('L', 0, lambda u, v, zz: (v >= 0) & (v <= B) & (zz >= 0) & (zz < z(v)-1), lambda u, v, zz: logs(v*12+7, zz, False, 5)[0])
    for u in (.06, A/2, A-.06): s.post(u, B, 0, E-1, 4)
    s.put('R', B+.06, lambda u, v, zz: (zz > E-4) & (zz < E) & (u >= -.1) & (u <= A+.1), lambda u, v, zz: np.where(zz > E-1.6, C['wl4'], C['wl2']))
    s.put('Sv', (H+3, k), lambda u, v, zz: (u >= -.22) & (u <= A+.22) & (v >= -.12) & (v <= B+.3), lambda u, v, zz: thatch((v+.12)*22, u*14+30, True, 7), warp=lambda u, v: -.7*np.sin(np.pi*np.clip(u/A, 0, 1)))
    f = B+.3; zf = H+3+k*f; s.put('R', f, lambda u, v, zz: (u >= -.22) & (u <= A+.22) & (zz <= zf+.6) & (zz >= zf-4-(hsh(np.floor(u*14), 0, 6) % 3)), lambda u, v, zz: (lambda h: np.where(h < 2, C['ta0'], np.where(h > 5, C['pa1'], C['ta2'])))(hsh(np.floor(u*14), 0, 4) % 8))
    s.put('L', -.22, lambda u, v, zz: (v >= -.12) & (v <= B+.3) & (zz <= H+3+k*v+.6) & (zz >= H+3+k*v-4), lambda u, v, zz: np.where(hsh(np.floor(v*12), 1, 6) % 3 == 0, C['ws3'], C['ta0']))
    pole(s, *s.P(-.26, -.08, H+4), *s.P(A+.26, -.08, H+4), 3.4, ('ta0', 'ta2', 'pa2'), 'ln3'); return s.outline().trim()
def coop(A=1.1, B=.9):
    """a night house for ducks: low, of logs, dry on four stones, a dark door and a plank to walk up"""
    s = Iso(80, 80, 22, 52); E, K, UC = 14., 17., A/2; RZ = E+K*UC+2; roof = lambda u: RZ-K*np.abs(u-UC)
    for u, v in ((.08, B-.04), (A-.08, B-.04), (.06, .1)): s.box(u-.09, v-.09, u+.09, v+.09, 0, 3, 'ss2', 'ss1', 'ss0')
    s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= B) & (z >= 3) & (z < E+1), lambda u, v, z: logs(v*12+7, z-3, False, 5)[0]); s.put('R', B, lambda u, v, z: (u >= 0) & (u <= A) & (z >= 3) & (z < roof(u)-1), lambda u, v, z: logs(u*14+3, z-3, True, 8)[0])
    d = lambda u, z: ((u-UC)/.2)**2+(np.maximum(z-9, 0)/4.4)**2 < 1; s.put('R', B+.01, lambda u, v, z: d(u, z) & (z >= 4), 'ln0', bias=.4); s.put('R', B+.005, lambda u, v, z: ((u-UC)/.27)**2+(np.maximum(z-9, 0)/6)**2 < 1, lambda u, v, z: np.where(z < 3.9, -1, C['wl4']), bias=.2)
    lap = B+.24; s.put('Su', (RZ-K*UC, K), lambda u, v, z: (u >= -.22) & (u <= UC) & (v >= -.14) & (v <= lap), lambda u, v, z: thatch((UC-u)*28, v*12+30, False, 5, 7)); s.put('Su', (RZ+K*UC, -K), lambda u, v, z: (u >= UC) & (u <= A+.22) & (v >= -.14) & (v <= lap), lambda u, v, z: thatch((u-UC)*28, v*12+30, True, 8, 7))
    s.put('R', lap, lambda u, v, z: (u >= -.22) & (u <= A+.22) & (z <= roof(u)+.6) & (z >= roof(u)-3.6), lambda u, v, z: np.where(hsh(np.floor(u*14), 0, 4) % 4 == 0, C['ta1'], np.where(roof(u)-z < 1.4, C['pa2'], C['ta2'])))
    s.put('L', -.22, lambda u, v, z: (v >= -.14) & (v <= lap) & (z <= roof(np.array(-.22))+.6) & (z >= roof(np.array(-.22))-3), 'ta0')
    pole(s, *s.P(UC, -.18, RZ+1), *s.P(UC, lap+.03, RZ+1), 3, ('ta0', 'ta2', 'pa2'), 'ln3'); pole(s, *s.P(UC, B+.04, 4), *s.P(UC, B+.62, 0), 3.4, ('wl2', 'wl3', 'wl5'), 'ln3'); return s.outline().trim()
def dish(full): s = Spr(24, 16, 12, 10); s.fill(s.disc(12, 9, 7.4, 3.8), 'wl1'); s.fill(s.disc(12, 8, 7.4, 3.6), 'wl4'); s.fill(s.disc(12, 8, 5.6, 2.4), 'or3' if full else 'ws2'); [s.px(x, y, c) for x, y, c in (((9, 7, 'or5'), (11, 8, 'wh1'), (13, 7, 'or5'), (14, 9, 'wh1'), (10, 9, 'or1'), (12, 7, 'or1')) if full else ((8, 7, 'ws0'), (9, 7, 'ws0'), (10, 6, 'ws0'), (11, 6, 'ws0')))]; return s.outline().trim()
# what stands where in a pen: (picture, u, v, length along u, along v). animals.js reads the same list
GU, GV, DU, DV = 4., 4.2, 3., 2.6
PARTS = dict(goat_pen=[('gp_back', 0, 0, GU, 0), ('gp_side', GU, 0, 0, GV), ('gp_byre', 1.8, .14, 2., 1.05), ('gp_rack', .4, .3, 1., .4), ('gp_trough', 1.95, 1.5, 1.7, .32), ('gp_left', 0, 0, 0, GV), ('gp_front', 0, GV, GU, 0)],
  duck_pen=[('dp_back', 0, 0, DU, 0), ('dp_side', DU, 0, 0, DV), ('dp_coop', 1.7, .2, 1.1, .9), ('dp_basin', .28, .35, 1., .44), ('dp_dish', .75, 1.35, 0, 0), ('dp_left', 0, 0, 0, DV), ('dp_front', 0, DV, DU, 0)])
def buildings():
    P = dict(gp_ground=ground(GU, GV, 5, (2.3, 2.8, 1.4, .8)), dp_ground=ground(DU, DV, 8, (1.4, 1.5, .9, .7)), gp_byre=byre(), dp_coop=coop())
    for n, f, U, V in (('gp', rails, GU, GV), ('dp', wicker, DU, DV)):
        P[n+'_back'] = f(U, V, (0, 0), (U, 0)); q = f(U, V, (U, 0), (U, V)); P[n+'_side'] = q; q.ox += int(14*U); q.oy -= int(8*U); P[n+'_left'] = f(U, V, (0, 0), (0, V)); q = f(U, V, (0, V), (U, V), (.36, .64)); P[n+'_front'] = q; q.ox += int(12*V); q.oy += int(8*V)
    for k in (0, 1): P['gp_trough%d' % k] = trough(1.7, .32, k); P['gp_rack%d' % k] = rack(k); P['dp_basin%d' % k] = trough(1., .44, k, 5); P['dp_dish%d' % k] = dish(k)
    for k, L in PARTS.items():                                                     # the whole pen in one picture, for every state: 1 food in it, 2 water in it
        U, V = (GU, GV) if k == 'goat_pen' else (DU, DV)
        for st in range(4):
            s = Spr(200, 200, 40, 130); s.blit(P[k[0]+'p_ground'], s.ox, s.oy)
            for n, u, v, A, B in L: n += str(st & 1) if n in ('gp_rack', 'dp_dish') else str(st >> 1) if n in ('gp_trough', 'dp_basin') else ''; s.blit(P[n], s.ox+round(14*u+12*v), s.oy+round(8*(v-u)))
            P[k+str(st)] = s.trim()
        P['site_'+k] = AH.site(U, V, heap='logs')
    P.update(duck_trap0=dtrap(0), duck_trap1=dtrap(1), duck_trap2=dtrap(2)); return P
def dtrap(st):
    """a dome of willow rods over the water's edge, propped up on a stick while it waits. 1 baited, 2 a duck sits in it"""
    s = Spr(46, 40, 22, 30); x, y = 22, 29; d = 0 if st == 2 else 1; up = lambda a: d*(7-(a-(x-14))/4)
    s.fill(s.disc(x, y, 14, 6), 'ta0'); s.fill(s.disc(x, y+.6, 12, 4.6), 'ln3')
    if st == 2: s.blit(flip(spr(DUCK[3], DG, 6)), x, y+2)
    if st == 1: [s.px(x+a, y+b, c) for a, b, c in ((-9, 3, 'wh3'), (-8, 3, 'wh0'), (-6, 4, 'wh3'), (-5, 4, 'sk2'), (-7, 2, 'wh1'), (-3, 4, 'wh2'), (-2, 4, 'sk1'))]
    for k in range(9):                                                             # ribs
        a = -math.pi+math.pi*k/8; bx = x+14*math.cos(a)
        for t in np.linspace(0, 1, 30): s.px(x+(bx-x)*math.sin(t*math.pi/2), y-(17-17*(1-math.cos(t*math.pi/2)))-up(x+(bx-x)*math.sin(t*math.pi/2))+(3.4*math.sin(-a)*t)-1, ('wl2', 'wl4', 'pa2')[k % 3])
    for z in (4, 8, 12, 15):                                                       # hoops
        r = 14*math.sqrt(max(0, 1-(z/17.6)**2))
        for t in np.linspace(0, math.pi, 60): c = math.cos(t); s.px(x+r*c, y-z-up(x+r*c)+3.2*math.sin(t)*r/14, 'ta2' if int(t*9+z) % 2 else 'ta1')
    if d: pole(s, x-12, y+3, x-12, y-6, 1.8, WOOD, 'ln3')
    return s.outline().trim()
def pen_shadow(k, t=False):
    def sh(U, V, L):
        s = Spr(200, 150, 100, 80); p = lambda u, v, z=0: (100+14*u+12*v-z*.62, 80+8*(v-u)-z*.10)
        for u0, v0, u1, v1, h in L: (a, b) = p(u0, v0), p(u1, v1); s.poly([a, b, p(u1, v1, h), p(u0, v0, h)], 'vo0')
        return s.trim()
    U, V, h, L = dict(goat_pen=(GU, GV, 12, [(1.8, .14, 1.8, 1.2, 22), (1.8, 1.2, 3.8, 1.2, 12), (.4, .5, 1.4, .5, 12)]), duck_pen=(DU, DV, 10, [(1.7, .2, 1.7, 1.1, 18), (1.7, 1.1, 2.8, 1.1, 8)]))[k]
    if t: L = [(V-b, U-a, V-d, U-c, q) for a, b, c, d, q in L]; U, V = V, U
    return sh(U, V, [(0, 0, 0, V, h), (0, V, U, V, h*.5)]+L)
def shadows(): return dict(sh_b_goat_pen=pen_shadow('goat_pen'), sh_b_duck_pen=pen_shadow('duck_pen'))
IG = dict(w='wh3', W='wh2', v='wh1', V='wh0', s='sk2', t='te1', T='te2', d='ta0', D='ta1', b='wl2', B='wl4', n='wl0', o='or4', O='or2', y='or5', g='gr0', G='gr2', l='pl0', L='pl2', k='ln0', r='rp1', R='rp3', q='rp0', e='ws1', E='ws3', h='ln3', c='sk0', p='pa2', P='pa1')
I = dict(egg=['....ss....', '...tTTs...', '..tTTwTs..', '..tTTTTs..', '.ttTwTTTs.', '.ttTTTTTs.', '.ttTTTTTs.', '..ttTTTs..', '...ttts...'], roast_egg=['....w..w....', '...w..w.....', '....VV.VV...', '...VWWVvvV..', '..VWWwWWyyV.', '..VvWWWyooyV', '..VvvWWyooyV', '...VvvvWyyV.', '....VVVVVV..'],
  milk=['...wwwwww...', '..RwwWwwwR..', '...RRRRRR...', '..rRRRRRr...', '.rRRRRRRRr..', 'rRRRRRRRRRr.', 'rrRRRRRRRRr.', 'rrrRRRRRrrr.', '.rrrrrrrrr..', '..qrrrrrq...'], dung=['.....d......', '...dDDd.d...', '..eddDdeDd..', '.edDdedDDde.', '.eddeddddDe.', 'eedDDdeedddd', 'eeddddeddde.', '.eee.eeeee..'],
  duck=['...lll......', '..lllll.....', '..kkkvv.....', '.okvvvv.....', '...vvv.....E', '...dDvddddlE', '...DdEDEwwl.', '...dDdEttEl.', '....dDdDdd..', '......O.O...'], duck_trap=['.....PP.....', '...pPpPpP...', '..PnPnPnPp..', '.pPpPpPpPpP.', '.nPnPnPnPnP.', 'pPpPpPpPpPpP', 'PnPnPnPnPnPn', 'kkkkkkkkkkkk', '.b........b.', '.b........b.'],
  duck_pen=['.....pp.....', '...pPpPpP...', '..PpPpPpPp..', '...bbbbbb...', '...bbkkbb...', '.n.bbkkbb.n.', 'PpPpPpPpPpPp', 'pPpPpPpPpPpP', 'PnPnPnPnPnPn', '.n..n..n..n.'], goat_pen=['..pppppppp..', '.pPpPpPpPpP.', 'pPpPpPpPpPpP', '..beeeeeeb..', '..beeeeeeb..', 'B.beeeeeeb.B', 'BBBBBBBBBBBB', 'b..b.bb.b..b', 'BBBBBBBBBBBB', 'b..b....b..b'])
def icons(): return AH.icons(I, IG)
def lying():
    q = spr(I['egg'], IG, 5); m = HP.mound; few = lambda n: HP.lay([(q, x, y) for x, y in ((-6, -3), (5, -4), (0, 1), (-12, 0), (11, 0), (-4, -9), (6, -10))[:n]])
    P = {'d_dung%d' % n: m(n == 2, ('ws0', 'ta0', 'ta1'), 6, ('ln2', 'pa1', 'ws2', 'ta2')) for n in (2, 3)}; s = HP.lay([(q, x, y) for x, y in ((-6, -3), (5, -3), (0, 1))]); P['d_egg2'] = HP.leaves(s, 22).trim(); s = HP.lay([(q, x, y) for x, y in ((-9, -6), (0, -8), (9, -6), (-5, -1), (5, -1), (0, 3), (0, -14), (-13, 0), (13, 0))][:9]); e = spr(I['roast_egg'][2:], IG, 5); P['d_roast_egg2'] = HP.rows(e, True, True); P['d_roast_egg3'] = HP.rows(e, False, True); P['d_egg3'] = HP.leaves(s, 30).trim(); return P
def everything(): P = goats(); P.update(ducks()); P.update(buildings()); P.update(shadows()); P.update(icons()); P.update(lying()); return P
if __name__ == '__main__':
    import sys; P = everything(); AH.sheet(P, sys.argv[1], 420, 3, sorted(P, key=lambda k: (P[k].h > 60, k)) if len(sys.argv) < 3 else sys.argv[2:])
