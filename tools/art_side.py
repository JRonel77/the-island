"""Side rooms: a low room on posts or logs against the long wall of the cabin or the storage hut. Its roof starts under the eaves of the big one
and falls away from it. The big roof stays as it is. l: on the left of the door, r: on the right. _t: turned a quarter.
A side room is its own picture and stands beside the house, so it fits a house of any length. Anchor: its own left corner."""
import numpy as np
from sprite import *; from iso import *; import island_home as IH, art_home as AH, art_shed as SH, art_lodge as LO, art_inside as AI
from art_home import thatch, pole
from art_cabin import logs, stones
# U: width of the house. c0, L: where the room starts along the long wall, and how long it is. W: how far it reaches out. way: the opening in the wall of the house
# H0, K: height of its roof at the wall of the house, and the fall for each tile. o: overhang. T: wall. B: stone base. th: thickness of the roof
NUM = lambda k: (lambda q: dict(c0=float(q['c']), L=q['d'], W=float(q['w']), way=q['way']))(IH.SIDES[k])            # the sizes the game counts with
KIND = dict(cabin=dict(U=4., **NUM('cabin_base'), H0=44.8, K=8.2, o=.15, ov=.24, T=.35, B=7, th=5.4, eave=(LO.RZ-LO.K*2, LO.K, .46, LO.V0-.32, LO.V+LO.OV, 8), wall=LO.WT, col=(5, 8)),
            shed=dict(U=3., **NUM('shed'), H0=35.2, K=7.9, o=.16, ov=.2, T=.14, B=0, th=4.6, eave=(SH.RZ-SH.K*1.5, SH.K, .36, -.28, SH.V+.36, 5), wall=38, col=(5, 8)))
class Q:                                                                         # one side of one house: a counts outward from the long wall
    def __init__(q, kind, side):
        q.__dict__.update(KIND[kind]); q.kind, q.side, q.left = kind, side, side == 'l'; q.c1 = q.c0+q.L; q.u0, q.u1 = (-q.W, 0.) if q.left else (q.U, q.U+q.W)
        q.a = (lambda u: -u) if q.left else (lambda u: u-q.U); q.u = (lambda a: -a) if q.left else (lambda a: q.U+a); q.z = lambda u: q.H0-q.K*q.a(u); q.h = lambda u: q.z(u)-q.th
        q.su = (q.H0, q.K) if q.left else (q.H0+q.K*q.U, -q.K); q.sw = (q.H0-q.th, q.K) if q.left else (q.H0-q.th+q.K*q.U, -q.K); q.out = q.u(q.W)
    def frame(q): return Iso(260, 260, 80, 170)
    def anchor(q, s): return s.P(q.u1, q.c1) if hasattr(s, 'raw') else s.P(q.u0, q.c0)
    def done(q, s, keep=None):
        s.lines(); own = s.id > keep if keep else None; house = (s.id > 0) & ~own if keep else None
        if keep: s.a[house] = -1
        x, y = q.anchor(s); s.outline()
        if keep: s.a[house] = -1                                                 # the edge of the big roof stays clean
        s.ox, s.oy = x, y; return s.trim()
lg = lambda p, z, lit, seed, B: logs(p, z-B, lit, seed)[0]
round_ = lambda f: lambda u, v, z: (lambda q: np.select([q < .2, q < .55, q < .8], [C['wl1'], C['wl4'], C['wl3']], C['wl1']))(f(u, v))
def outside(kind, side, lit=False):
    q = Q(kind, side); s = q.frame(); B = q.B; cab = kind == 'cabin'; keep = None
    if q.left:                                                                   # the parts of the big house that can cover it: its wall and its eaves
        a, k, uo, vb, vf, f = q.eave; e = a-k*uo; s.put('L', 0, lambda u, v, z: (v >= vb+.3) & (v <= vf-.3) & (z >= 0) & (z < q.wall), 'ws2')
        s.put('Su', (a, k), lambda u, v, z: (u >= -uo) & (u <= q.U/2) & (v >= vb) & (v <= vf), 'ta1'); s.occ.append(('Su', (a, k), -uo, q.U/2, vb, vf)); s.put('L', -uo, lambda u, v, z: (v >= vb) & (v <= vf) & (z <= e+.6) & (z >= e-f-(hsh(np.floor(v*12), 0, 6) % 3)), 'ta0'); keep = s.k
    ext = .3 if cab else 0; even = lambda p, z: logs(p, z-B)[1] % 2 == 0; wide = lambda u, z: np.where(even(u*14, z) | (z < B), 0, ext)
    # the front wall, higher towards the house, and the long low wall
    s.put('R', q.c1, lambda u, v, z: (q.a(u) >= 0) & (q.a(u) <= q.W+wide(u, z)) & (z >= B) & (z < q.h(u)), lambda u, v, z: lg(u*14+(9 if q.left else 23), z, True, q.col[0], B))
    if q.left: s.put('L', q.out, lambda u, v, z: (z >= B) & (z < q.h(q.out)) & (v >= q.c0-np.where(even(v*12, z), ext, 0)) & (v <= q.c1+np.where(even(v*12, z), ext, 0)), lambda u, v, z: lg(v*12+(31 if cab else 7), z, False, q.col[1], B))
    if B:
        s.put('R', q.c1, lambda u, v, z: (q.a(u) >= 0) & (q.a(u) <= q.W) & (z >= 0) & (z < B), lambda u, v, z: stones(u*14+50, z, True, 6, 5.))
        if q.left: s.put('L', q.out, lambda u, v, z: (v >= q.c0) & (v <= q.c1) & (z >= 0) & (z < B), lambda u, v, z: stones(v*12+20, z, False, 7, 5.))
    if cab:
        for i, n in enumerate(LO.W_):                                            # log ends at the corners, up to the eaves
            zc = B+LO.ED[i]+n/2+.3
            if B+LO.ED[i+1] > q.h(q.out)+1.5: break
            if i % 2 == 0: s.cap('R', q.c1+ext, q.u(q.W-.19), zc, n/2-.1, i)
            elif q.left: s.cap('L', q.out-ext, q.c1-.17, zc, n/2-.1, i); s.cap('L', q.out-ext, q.c0+.17, zc, n/2-.1, i)
        m = q.u(.66); LO.hole(s, 'R', q.c1, m-.3, m+.3, 16, 24, lit)
    else:
        s.post(q.u(q.W-.07), q.c1+.06, 0, q.h(q.u(q.W-.07))+1, 5)
        if q.left: s.post(q.out, q.c0+.06, 0, q.h(q.out), 5, ('ln2', 'ws1', 'ws2', 'ws3', 'ws2')); s.post(q.out-.02, q.c0+1.15, 0, q.h(q.out), 4, AI.WOODL)
    # the roof: one slope of reed, from under the big eaves down to a log plate
    ob, of = q.c0-q.ov, q.c1+q.ov; end = q.W+q.o; on = lambda u, v: (q.a(u) >= -.05) & (q.a(u) <= end) & (v >= ob) & (v <= of); e1 = q.H0-q.K*end; T = q.th
    s.put('Su', q.su, lambda u, v, z: on(u, v), lambda u, v, z: thatch(q.a(u)*17+3, v*12+(12 if cab else 44), not q.left, 6, 8.)); s.occ.append(('Su', q.su, min(q.u(0), q.u(end)), max(q.u(0), q.u(end)), ob, of))
    s.put('R', of, lambda u, v, z: (q.a(u) >= 0) & (q.a(u) <= end) & (z <= q.z(u)+.6) & (z >= q.z(u)-T), lambda u, v, z: (lambda d, h: np.where(d < 1.6, C['pa2'], np.where(d > T-1.3, C['ws2' if cab else 'ta0'], np.where(h < 2, C['ta1'], np.where(h > 5, C['pa1'], C['ta2'])))))(q.z(u)-z, hsh(np.floor(u*14), 0, 4) % 8))
    if q.left: s.put('L', q.u(end), lambda u, v, z: (v >= ob) & (v <= of) & (z <= e1+.6) & (z >= e1-T+1.5-(hsh(np.floor(v*12), 0, 6) % 2)), lambda u, v, z: np.where(e1-z < 1, C['ta2'], np.where(hsh(np.floor(v*12), 1, 6) % 3 == 0, C['ws3'], C['ta0'])))
    if cab: [s.cap('R', of+.04, q.u(a), q.z(q.u(a))-T-2.6, 3.4) for a in (q.W-.12,)]
    # split poles lie on the reeds and hold them down
    for a in (.62, q.W-.28):
        s.put('Su', (q.su[0]+1, q.su[1]), lambda u, v, z, a=a: on(u, v) & (np.abs(q.a(u)-a) < .07), lambda u, v, z, a=a: np.where((q.a(u) < a) == q.left, C['wl3' if q.left else 'wl4'], C['ws2' if q.left else 'wl1']), bias=.6)
    s.shadows(); return q.done(s, keep)
def inside(kind, side, low=False):
    """the floor and the walls behind it. The two near walls are in the other picture. low: the back wall is cut down too, where the house goes on behind it"""
    q = Q(kind, side); q.h, q.sw = (lambda u: 7+0*u, (7, 0)) if low else (q.h, q.sw); s = q.frame(); B, T, cab = q.B, q.T, kind == 'cabin'; lo, hi = q.u0, q.u1; f = LO.floor if cab else AI.earth; v0 = q.c0+T; zf = 1 if cab else .5
    s.put('T', zf, lambda u, v, z: (u >= lo+.02-.12*((not q.left) & (v > q.way[0]) & (v < q.way[1]))) & (u <= hi) & (v >= q.c0+.02) & (v <= q.c1-.02), lambda u, v, z: f(u+5, v+3, z)); end = lambda u: q.a(u) > q.W-T
    s.put('R', v0, lambda u, v, z: (u >= lo) & (u <= hi) & (z >= max(B, zf)) & (z < q.h(u)) & ~end(u), lambda u, v, z: lg(u*14+30, z, True, 8, B))
    s.put('Su', q.sw, lambda u, v, z: (u >= lo) & (u <= hi) & (v >= q.c0) & (v <= v0), round_(lambda u, v: (v-q.c0)/T) if cab else 'wl4')
    if B: s.put('R', v0, lambda u, v, z: (u >= lo) & (u <= hi) & (z >= zf) & (z < B), lambda u, v, z: stones(u*14+9, z, True, 6, 5.))
    if q.left:
        s.put('L', lo, lambda u, v, z: (v >= q.c0) & (v <= v0) & (z >= 0) & (z < q.h(lo)), (lambda u, v, z: np.where(z < B, stones(v*12, z, False, 7, 5.), lg(v*12, z, False, 2, B))) if cab else 'ws2')
        s.put('R', v0, lambda u, v, z: end(u) & (u <= hi) & (u >= lo) & (z >= B) & (z < q.h(u)), sawn(lambda u, v: (u-lo)/T, B) if cab else 'wl2')
    else:
        a, h = hi-T, q.h(hi); s.put('L', a, lambda u, v, z: (v >= v0) & (v <= q.c1-T) & (z >= max(B, zf)) & (z < h), lambda u, v, z: lg(v*12+60, z, False, 9, B)); s.put('T', h, lambda u, v, z: (u >= a) & (u <= hi) & (v >= q.c0) & (v <= q.c1), round_(lambda u, v: 1-(u-a)/T) if cab else 'wl4')
        if B: s.put('L', a, lambda u, v, z: (v >= v0) & (v <= q.c1-T) & (z >= zf) & (z < B), lambda u, v, z: stones(v*12, z, False, 7, 5.))
        s.put('L', a, lambda u, v, z: (v >= q.c1-T) & (v <= q.c1) & (z >= 0) & (z < h), sawn(lambda u, v: (v-q.c1+T)/T, B) if cab else 'ws2'); s.put('R', q.c1, lambda u, v, z: (u >= a) & (u <= hi) & (z >= 0) & (z < h), (lambda u, v, z: np.where(z < B, stones(u*14, z, True, 3, 5.), lg(u*14, z, True, 4, B))) if cab else 'wl2')
    if cab: m = q.u(.72); LO.hole(s, 'R', v0, m-.3, m+.3, 16, 25)
    else:
        s.post(q.u(q.W-.12), v0+.06, 0, q.h(q.u(q.W-.12))+1, 4)
        if not q.left: [s.post(hi-T-.04, v, 0, q.h(hi)+2, 4) for v in (q.c0+1.15, q.c1-.06)]
    w0, w1 = q.way; s.lines(); k = s.k
    if q.left:                                                                   # the floor of the opening, laid over the wall that the picture of the house still shows there
        d = lambda z: (z-zf)/(8+8*14/12); s.put('L', 0, lambda u, v, z: (v > w0) & (v < w1) & (z >= zf-1) & (z <= (B or 7)+1.6), lambda u, v, z: f(d(z)+5, v-d(z)*14/12+3, z), bias=9)
    x, y = q.anchor(s); AH.passage(s, zf, lambda u, v: (v > w0-.5) & (v < w1+.06) & ((u > -.12) & (u < .8) if q.left else (u < q.U+.1))); s.ox, s.oy = x, y; return s.trim()
sawn = lambda f, B: lambda u, v, z: (lambda q: np.where(q < .16, C['ln3'], np.where(q > .8, C['wl3'], np.where(np.abs(f(u, v)-.5) < .18, C['wl3'], C['wl5']))))(((z-B) % 6.7)/6.7)
def front(kind, side):
    """the near walls, cut down so that you can see in"""
    q = Q(kind, side); s = q.frame(); T, cab = q.T, kind == 'cabin'; lo, hi = q.u0, q.u1; h = 7; far = hi if q.left else hi-T
    tex = (lambda p, z, lit, sd: stones(p, z, lit, sd, 5.)) if cab else (lambda p, z, lit, sd: logs(p+7, z, lit, 5)[0]); top = (lambda u, v, z: stones(u*14+40, v*12+9, True, 9, 5.)) if cab else 'rl3'
    s.put('R', q.c1, lambda u, v, z: (u >= lo) & (u <= far) & (z >= 0) & (z < h), lambda u, v, z: tex(u*14+50, z, True, 6)); s.put('T', h, lambda u, v, z: (u >= lo) & (u <= far) & (v >= q.c1-T) & (v <= q.c1), top)
    if q.left: s.put('L', lo, lambda u, v, z: (v >= q.c0+T) & (v <= q.c1) & (z >= 0) & (z < h), lambda u, v, z: tex(v*12+20, z, False, 7)); s.put('T', h, lambda u, v, z: (u >= lo) & (u <= lo+T) & (v >= q.c0+T) & (v <= q.c1), top)
    if not cab:
        s.post(q.u(q.W-.07) if q.left else q.u(.1), q.c1+.06, 0, 12, 5)
        if q.left: s.post(lo+.03, q.c0+1.15, 0, 10, 5, AI.WOODL)
    return q.done(s)
def half(kind, side):
    """half built: the lowest course lies, posts carry a plate, and the rafters lean on the wall of the house"""
    q = Q(kind, side); s = q.frame(); T, cab = q.T, kind == 'cabin'; lo, hi = q.u0, q.u1; h = 7 if cab else 6.6; P = s.P; ring = lambda u, v: (u >= lo) & (u <= hi) & (v >= q.c0) & (v <= q.c1) & ((q.a(u) > q.W-T) | (v < q.c0+T) | (v > q.c1-T))
    tex = (lambda p, z, lit, sd: stones(p, z, lit, sd, 5.)) if cab else (lambda p, z, lit, sd: logs(p+7, z, lit, 5)[0])
    s.put('T', .5, lambda u, v, z: (u >= lo) & (u <= hi) & (v >= q.c0) & (v <= q.c1), lambda u, v, z: AI.earth(u+5, v+3, z)); s.put('T', h, lambda u, v, z: ring(u, v), (lambda u, v, z: stones(u*14+40, v*12+9, True, 9, 5.)) if cab else 'wl4')
    s.put('R', q.c0+T, lambda u, v, z: (u >= lo) & (u <= hi) & (q.a(u) < q.W-T) & (z > .5) & (z < h), lambda u, v, z: tex(u*14+9, z, True, 6)); s.put('R', q.c1, lambda u, v, z: (u >= lo) & (u <= hi) & (z >= 0) & (z < h), lambda u, v, z: tex(u*14+50, z, True, 6))
    if q.left: s.put('L', lo, lambda u, v, z: (v >= q.c0) & (v <= q.c1) & (z >= 0) & (z < h), lambda u, v, z: tex(v*12+20, z, False, 7))
    else: s.put('L', hi-T, lambda u, v, z: (v >= q.c0+T) & (v <= q.c1-T) & (z > .5) & (z < h), lambda u, v, z: tex(v*12+20, z, False, 7))
    s.lines(); A, D = ('wl1', 'wl3', 'wl5'), ('ws1', 'ws3', 'wl3'); o = q.u(q.W-.12); top = q.h(o); X = (q.c0+.1, (q.c0+q.c1)/2, q.c1-.1); L = lambda a, b, w=3, t=A: pole(s, *P(*a), *P(*b), w, t)
    for v in X: L((o, v, h-1), (o, v, top), 4)
    L((o, q.c0-.2, top), (o, q.c1+.2, top), 4)
    for v in np.linspace(q.c0+.1, q.c1-.1, 5 if cab else 4): L((q.u(q.W+.12), v, q.z(q.u(q.W+.12))-2), (q.u(.12), v, q.z(q.u(.12))-3), 2.8, D if q.left else A)
    x, y = q.anchor(s); s.outline(); s.ox, s.oy = x, y; return s.trim()
def hearths(V=4.65):
    """what a fireplace adds to the empty room, for a cabin with a side room on the right: only the points that differ. Anchor: the left corner of the cabin"""
    base = LO.inside(); P = {}
    for n, a in (('h', ('h',)), ('c', ('c',)), *(('f%d' % i, ('c', i)) for i in range(3))):
        q = LO.inside(*a); o = Spr(q.w, q.h, q.ox, q.oy); dx, dy = int(base.ox-q.ox), int(base.oy-q.oy); b = np.full((q.h, q.w), -1)
        for j in range(q.h):
            for i in range(q.w):
                y, x = j+dy, i+dx
                if 0 <= y < base.h and 0 <= x < base.w: b[j, i] = base.a[y, x]
        m = q.a != b; o.a[m] = q.a[m]; P['cabin_fire_'+n] = o.trim()
    f = [P['cabin_fire_f%d' % i] for i in range(3)]; x0, y0, x1, y1 = max(q.ox for q in f), max(q.oy for q in f), max(q.w-q.ox for q in f), max(q.h-q.oy for q in f)        # the three pictures of the fire take turns, so they are of one size
    for i, q in enumerate(f): o = P['cabin_fire_f%d' % i] = Spr(int(round(x0+x1)), int(round(y0+y1)), x0, y0); o.blit(q, int(round(x0)), int(round(y0)))
    return P
WAYS = [(n, o) for n in (0, 1, 2) for o in range(n+1)]                           # a storage hut with n bays; the side room starts at bay o
def pictures(x_=lambda A, B, f: f()):
    P = {}; cab, sh = KIND['cabin'], KIND['shed']; tag = lambda n: '_x%d' % n if n else ''
    for k, A, B in (('cabin', 4., 4.65), ('shed', 3., 2.3)):
        for d in 'lr':
            n = k+'_side_'+d; P.update({n: x_(A, B, lambda: outside(k, d)), n+'_in': x_(A, B, lambda: inside(k, d)), n+'_front': x_(A, B, lambda: front(k, d)), 'site_'+n+'1': x_(A, B, lambda: half(k, d))})
            if n == 'shed_side_l': P[n+'_in_low'] = x_(A, B, lambda: inside(k, d, True))
            if k == 'cabin': P[n+'_lit'] = x_(A, B, lambda: outside(k, d, True))
    for n in (0, 1, 2):
        B = 4.65+AI.CBAY*n; P['cabin_in_r'+tag(n)] = x_(4., B, lambda: AI.lodge(n, lambda: LO.inside(way=cab['way']))); P['cabin_front_l'+tag(n)] = x_(4., B, lambda: AI.lodge(n, lambda: LO.front(cab['way'])))
    for n, o in WAYS:
        w = tuple(a+AH.BAY*o for a in sh['way']); B = 2.3+AH.BAY*n; P['shed_in_r%d%s' % (o, tag(n))] = x_(3., B, lambda: AI.shed_in(n, w)); P['shed_front_l%d%s' % (o, tag(n))] = x_(3., B, lambda: AI.shed_front(n, w))
    P.update(x_(4., 4.65, hearths)); return P
I = dict(shed_side=['.......Po...', '.....PoPoPo.', '...PoPoPoPoP', '....HkkkkkkH', '..PoHkkkkkPH', '.PoPHlkkSkPH', 'PoPoHllSsSPH', '.HhhHHHHHHHd'], cabin_side=['.......Po...', '.....PoPoPo.', '...PoPoPoPoP', '..PoPoPoPoPo', '....HhhhhhhH', '..PoHhhkkhhH', '.PoPHhhkkhhH', 'PoPoHHHkkHHH', '.HhhHhhkkhhd'])
def everything():
    P = pictures(); P.update({k+'_t': q for k, q in pictures(T_).items()})
    for k in KIND:
        W, L = KIND[k]['W'], KIND[k]['L']; P.update({'site_%s_side' % k: AH.site(W, L), 'site_%s_side_t' % k: AH.site(W, L, t=True), 'sh_b_%s_side' % k: AH.shadow(W, L, 26), 'sh_b_%s_side_t' % k: AH.shadow(L, W, 26)})
    P.update({k: AI.plus(q, True) for k, q in AH.icons(I, AH.G).items()}); return P
def T_(A, B, f): import art_turned; return art_turned.turned(A, B, f)
if __name__ == '__main__':
    import sys; P = everything(); AH.sheet({k: q for k, q in P.items() if not sys.argv[2:] or any(k.startswith(a) for a in sys.argv[2:])}, sys.argv[1], 620, 2)
