"""Longer buildings, the insides of the hut and the storage hut, and furniture that can stand two ways.
_x1 and _x2: one or two bays longer. _t: the same piece turned a quarter. Anchor of everything: its left corner."""
import math, numpy as np
from sprite import *; from iso import *; import art_home as AH, art_store as AS, art_shed as SH, art_lodge as LO, art_gather as AG
from art_home import thatch, pole, site, BAY
from art_cabin import logs
CBAY = 2.
def lodge(n, f):
    """draws a cabin that is n bays longer: the drawings in art_lodge all read their length from one name"""
    keep = LO.V, LO.frame; LO.V = keep[0]+CBAY*n; LO.frame = lambda: Iso(170+int(26*n), 220+int(17*n), 30, 162)
    try: return f()
    finally: LO.V, LO.frame = keep
# ---------- insides: the roof and the two near walls are taken away
def earth(u, v, z):
    h = hsh(np.floor(u*9), np.floor(v*9), 11) % 23; n = np.sin(u*2.3+1)+np.sin(v*1.9+u); return np.where(h == 0, C['pa1'], np.where(h == 1, C['ws3'], np.where(n > 1.1, C['rl3'], np.where(n < -1., C['rl1'], C['rl2']))))
WOOD = ('ln3', 'sl0', 'rl1', 'rl2', 'rl3', 'rl1'); WOODL = ('ln2', 'ws1', 'ws2', 'ws3', 'ws2')
def hut_in(n=0):
    """the back gable of reed bundles, the low far wall of driftwood logs, and a post at every bay"""
    U, V, UC, RZ, K, E = 2.7, 2.5+BAY*n, 1.35, 53., 27., 15.; s = Iso(130+int(21*n), 130+int(14*n), 36, 92); roof = lambda u: RZ-K*np.abs(u-UC); H = E+5
    s.put('T', .5, lambda u, v, z: (u >= 0) & (u <= U) & (v >= 0) & (v <= V), earth)
    def gable(u, v, z):
        p = np.floor(u*14); h = hsh(p, np.floor(z/7), 3) % 7; c = np.where(h < 2, C['ta1'], np.where(h > 5, C['pa2'], C['pa1'])); return np.where(p % 4 == 0, C['ta0'], np.where(roof(u)-z < 5, C['ta1'], c))
    s.put('R', .12, lambda u, v, z: (u >= 0) & (u <= U) & (z >= 0) & (z < roof(u)-2), gable)
    for z0 in (14, 31): s.put('R', .16, lambda u, v, z, z0=z0: (z > z0) & (z < z0+3.2) & (roof(u)-3 > z) & (u >= 0) & (u <= U), lambda u, v, z, z0=z0: np.where(z > z0+2.2, C['wh0'], np.where(z > z0+1, C['rl2'], C['sl1'])))
    s.put('R', .2, lambda u, v, z: (np.abs(roof(u)-z) < 2.2) & (u >= 0) & (u <= U), lambda u, v, z: np.where(roof(u)-z < -.6, C['rl3'], C['rl1']))                       # the last pair of rafters
    s.put('L', U-.12, lambda u, v, z: (v >= .12) & (v <= V) & (z >= 0) & (z < H), lambda u, v, z: logs(v*12+7, z, False, 5)[0]); s.put('T', H, lambda u, v, z: (u >= U-.12) & (u <= U+.06) & (v >= .05) & (v <= V), 'rl3')
    s.put('R', V, lambda u, v, z: (u >= U-.14) & (u <= U+.02) & (z >= 0) & (z < H), 'rl2'); s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= .12) & (z >= 0) & (z < roof(0.)-2), 'ta0')
    s.post(UC, .2, 0, RZ-3, 4, WOOD); s.post(.06, .2, 0, roof(.1)-2, 4, WOOD)
    for v in (.2, *(1.25+BAY*i for i in range(n+1)), V-.06): s.post(U-.16, v, 0, H+3, 4, WOOD)
    s.lines(); return s.outline().trim()
def low(U, V, h, tex, door=None, side=True, way=None):
    """the near walls cut down so that you can see in"""
    s = Iso(150+int(12*V), 110+int(8*V), 36, 92)
    on = lambda v: (v < way[0]) | (v > way[1]) if way else v > -9
    if side: s.put('L', 0, lambda u, v, z: (v >= .12) & (v <= V) & (z >= 0) & (z < h) & on(v), lambda u, v, z: tex(v*12, z, False)); s.put('T', h, lambda u, v, z: (u >= 0) & (u <= .14) & (v >= .12) & (v <= V) & on(v), 'rl3')
    if way: s.put('R', way[0], lambda u, v, z: (u >= 0) & (u <= .14) & (z >= 0) & (z < h), 'wl2')
    ok = (lambda u: (u < door[0]) | (u > door[1])) if door else (lambda u: u > -9)
    s.put('R', V, lambda u, v, z: (u >= 0) & (u <= U) & (z >= 0) & (z < h) & ok(u), lambda u, v, z: tex(u*14, z, True)); s.put('T', h, lambda u, v, z: (v >= V-.14) & (v <= V) & (u >= 0) & (u <= U) & ok(u), 'pa1' if door else 'rl3')
    if door: s.put('L', door[1], lambda u, v, z: (v >= V-.14) & (v <= V) & (z >= 0) & (z < h), 'ta0')
    return s
def hut_front(n=0):
    U, V = 2.7, 2.5+BAY*n; reed = lambda p, z, lit: np.where(np.floor(p) % 4 == 0, C['ta0'], np.where(hsh(np.floor(p), np.floor(z/7), 3) % 7 < 2, C['ta1'], C['ta2'])) if lit else logs(p+7, z, False, 5)[0]
    s = low(U, V, 6, reed, (.91, 1.79))
    for u0 in (.06, .85, 1.85, U-.06): s.post(u0, V+.06, 0, 11, 4, WOOD)
    for i in range(n+1): s.post(.05, 1.25+BAY*i, 0, 9, 4, WOODL)
    s.lines(); return s.outline().trim()
def shed_in(n=0, way=None):
    """way: a side room opens in the right wall, which is then cut down"""
    U, V, E = 3., 2.3+BAY*n, 38.; s = Iso(170+int(21*n), 170+int(14*n), 40, 118); wl = lambda f, lit, sd: lambda u, v, z: logs(f(u, v), z, lit, sd)[0]
    s.put('T', .5, lambda u, v, z: (u >= 0) & (u <= U) & (v >= 0) & (v <= V), earth)
    s.put('R', .14, lambda u, v, z: (u >= 0) & (u <= U) & (z >= 0) & (z < E), wl(lambda u, v: u*14+20, True, 8)); s.put('T', E, lambda u, v, z: (u >= 0) & (u <= U) & (v >= 0) & (v <= .14), 'wl4')
    H = E if way is None else 7; on = lambda v: (v < way[0]) | (v > way[1]) if way else v > -9
    s.put('L', U-.14, lambda u, v, z: (v >= .14) & (v <= V) & (z >= 0) & (z < H) & on(v), wl(lambda u, v: v*12+60, False, 9)); s.put('T', H, lambda u, v, z: (u >= U-.14) & (u <= U) & (v >= 0) & (v <= V) & on(v), 'wl4')
    s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= .14) & (z >= 0) & (z < E), 'ws2'); s.put('R', V, lambda u, v, z: (u >= U-.14) & (u <= U) & (z >= 0) & (z < H), 'wl2')
    if way: s.put('R', way[0], lambda u, v, z: (u >= U-.14) & (u <= U) & (z >= 0) & (z < H), 'wl2'); s.post(U-.07, way[0]-.06, 0, 14, 5); way[1] > V-.1 or s.post(U-.07, way[1]+.08, 0, 14, 5)
    s.post(U/2, .2, 0, E+2, 5); s.post(.06, .2, 0, E+2, 5)
    for v in (.2, *(1.15+BAY*i for i in range(n+1)), V-.05):
        if way is None or v < .3 or not way[0]-.2 < v < way[1]+.2: s.post(U-.18, v, 0, E+3 if way is None or v < .3 else 14, 5)
    s.lines(); return (AH.passage(s, .5, lambda u, v: (u > U-.1) & (v > way[0]) & (v < way[1])) if way else s.outline()).trim()
def shed_front(n=0, way=None):
    U, V = 3., 2.3+BAY*n; s = low(U, V, 7, lambda p, z, lit: logs(p+7, z, lit, 5)[0], (-1, 9), way=way)
    s.box(.1, V-.02, U-.1, V+.12, 0, 3.4, lambda u, v, z: np.where(np.floor(u*14) % 11 == 3, C['wl2'], C['wl4']), lambda u, v, z: np.where(z < 1.4, C['wl0'], C['wl2']), 'ws2')
    for u0 in (.07, U-.07): s.post(u0, V+.08, 0, 14, 5)
    for i in range(n+1):
        if not way or not way[0]-.2 < 1.15+BAY*i < way[1]+.2: s.post(.03, 1.15+BAY*i, 0, 10, 5, WOODL)
    if way: [s.post(.03, v0, 0, 14, 5) for v0 in (way[0]-.0, way[1]+.08) if v0 < V-.05]
    s.lines(); return s.outline().trim()
# ---------- furniture. T turns a piece: what faced you on the left then faces you on the right, so the light stays right
class T:
    def __init__(q, a, b, t, h=40):
        q.a, q.b, q.t = a, b, t; U, V = (b, a) if t else (a, b); q.U, q.V = U, V; q.s = Iso(int(14*U+12*V)+40, int(8*(U+V))+h+30, 18, int(8*U)+h+12)
    def xy(q, u, v): return (q.b-v, q.a-u) if q.t else (u, v)
    def uv(q, u, v): return (q.a-v, q.b-u) if q.t else (u, v)                    # and back
    def P(q, u, v, z=0): return q.s.P(*q.xy(u, v), z)
    def box(q, u0, v0, u1, v1, z0, z1, top, right, left, **k):
        if q.t: u0, v0, u1, v1 = q.b-v1, q.a-u1, q.b-v0, q.a-u0
        t = (lambda u, v, z, f=top: f(*q.uv(u, v), z)) if callable(top) else top; q.s.box(u0, v0, u1, v1, z0, z1, t, right, left, **k)
    def top(q, z, mask, tex, warp=None, bias=0.): g = lambda f: (lambda u, v, zz: f(*q.uv(u, v), zz)) if callable(f) else f; q.s.put('T', z, g(mask), g(tex), warp=(lambda u, v: warp(*q.uv(u, v))) if warp else None, bias=bias)
    def head(q, u, v, z):
        o = q.o; x, y = q.P(u, v, z); o.fill(o.disc(x, y, 4.4, 3.8), 'ln2'); o.fill(o.disc(x+.3, y+1, 3.4, 2.6), 'pa1'); o.fill(o.disc(x, y-1, 3.6, 2.3), 'bk1'); o.px(int(x-1), int(y+1), 'ln2'); o.px(int(x+2), int(y+1), 'ln2')
    def done(q): q.s.lines(); q.o = q.s.outline(); return q.o
EDGE = lambda z1, c0, c1: lambda u, v, z: np.where(z > z1-1.2, C[c0], C[c1])
straw = lambda u, v, z: (lambda h: np.where(h < 3, C['ta2'], np.where(h > 7, C['pa2'], C['pa1'])))(hsh(np.floor(u*14), np.floor(v*5), 2) % 10)
def cover(q, z, v0=.7):
    a, b = q.a, q.b; q.top(z, lambda u, v, z_: (u > .1) & (u < a-.1) & (v > v0) & (v < b-.1), lambda u, v, z_: np.where(np.floor(v*12) % 4 == 0, C['ta1'], np.where(hsh(np.floor(u*14), np.floor(v*4), 6) % 3 == 0, C['ta2'], C['pa1'])), warp=lambda u, v: 3.4*np.sin(np.pi*np.clip((u-.1)/(a-.2), 0, 1)), bias=4)
def reed_mat(t, on=False):
    a, b = .8, 1.7; q = T(a, b, t, 20)
    q.box(0, 0, a, b, 0, 1.2, lambda u, v, z: np.where((v < .1) | (v > b-.1) | (u < .07) | (u > a-.07), C['te1'], np.where(np.floor(v*12) % 6 == 0, C['ta1'], np.where(np.floor(u*14) % 2 == 0, C['pa1'], C['pa2']))), 'ta1', 'ta0', occ=False)
    if on: cover(q, 3)
    o = q.done()
    if on: q.head(.4, .4, 4)
    return o.trim()
def bamboo_bed(t, on=False):
    a, b = .9, 1.8; q = T(a, b, t, 26); cane = ('gr4', 'pa2')
    for u0, v0 in ((.02, .06), (a-.16, .06), (.02, b-.2), (a-.16, b-.2)): q.box(u0, v0, u0+.14, v0+.14, 0, 9, 'pa2', 'gr4', 'gr2', occ=False)
    q.box(0, 0, a, b, 6, 9, lambda u, v, z: np.where(np.floor(v*12) % 3 == 0, C['gr3'], C['pa2']), EDGE(9, 'pa2', 'gr4'), EDGE(9, 'gr4', 'gr2'))
    q.top(9.6, lambda u, v, z: (u > .08) & (u < a-.08) & (v > .1) & (v < b-.1), straw); q.top(11, lambda u, v, z: (u > .16) & (u < a-.16) & (v > .14) & (v < .46), lambda u, v, z: np.where(v > .41, C['wh1'], C['wh3']), bias=2)
    if on: cover(q, 12.4, .62)
    o = q.done()
    if on: q.head(.45, .36, 12.5)
    return o.trim()
wood = LO.grain
def plank_bed(t, on=False):
    a, b = 1., 1.95; q = T(a, b, t, 34)
    q.box(.06, .1, a-.06, b-.06, 6, 10, wood(lambda u, v, z: v*12), EDGE(10, 'wl5', 'wl2'), EDGE(10, 'ws4', 'ws2')); q.top(10.5, lambda u, v, z: (u > .1) & (u < a-.1) & (v > .15) & (v < b-.12), straw, warp=lambda u, v: 1.6*np.sqrt(np.clip(np.minimum(np.minimum(u-.1, a-.1-u), np.minimum(v-.15, b-.12-v))*7, 0, 1)))
    q.top(12, lambda u, v, z: (u > .2) & (u < a-.2) & (v > .22) & (v < .6), lambda u, v, z: np.where(v > .54, C['wh1'], C['wh3']), bias=2)
    if on: cover(q, 14)
    for u0, v0, h in ((0, 0, 21), (a-.14, 0, 21), (0, b-.14, 13), (a-.14, b-.14, 13)): q.box(u0, v0, u0+.14, v0+.14, 0, h, 'wl5', 'wl3', 'ws2', hi='wl5', occ=False)
    q.box(.1, 0, a-.08, .1, 9, 18, 'wl5', wood(lambda u, v, z: z*1.1), wood(lambda u, v, z: z*1.1, False) if t else 'ws2', hi='wl5'); o = q.done()
    if on: q.head(.5, .44, 13)
    return o.trim()
def table(t):
    """a table for one, and a bench on the wall side"""
    a, b = 1.22, 1.2; q = T(a, b, t, 26)
    for u0, v0 in ((.1, .1), (.57, .1), (.1, b-.28), (.57, b-.28)): q.box(u0, v0, u0+.15, v0+.15, 0, 13, 'wl4', 'wl2', 'ws1', occ=False)
    q.box(0, 0, .82, b, 13, 16, wood(lambda u, v, z: u*14), EDGE(16, 'wl5', 'wl2'), EDGE(16, 'ws4', 'ws2'))
    for v0 in (.12, b-.3): q.box(.96, v0, 1.18, v0+.16, 0, 7, 'wl2', 'wl1', 'ws1', occ=False)
    q.box(.9, 0, a, b, 7, 10, wood(lambda u, v, z: u*14), EDGE(10, 'wl5', 'wl2'), EDGE(10, 'ws4', 'ws2')); o = q.done()
    x, y = q.P(.42, .6, 16); o.fill(o.disc(x, y, 4, 2.4), 'ln2'); o.fill(o.disc(x, y-.6, 3.2, 1.6), 'wl4'); o.fill(o.disc(x, y-.4, 2.2, 1), 'or4'); return o.trim()
def chest(t):
    a, b = .85, .7; q = T(a, b, t, 24); side = lambda c0, c1, c2: lambda u, v, z: np.where(z % 4 < .9, C[c0], np.where(hsh(np.floor(z/4), np.floor((u+v)*5), 3) % 4 == 0, C[c1], C[c2]))
    q.box(0, 0, a, b, 0, 11, 'wl4', side('ws0', 'wl1', 'wl2'), side('ln2', 'ws1', 'ws2')); q.box(-.05, -.05, a+.05, b+.05, 11, 14, wood(lambda u, v, z: v*12), EDGE(14, 'wl5', 'wl2'), EDGE(14, 'ws4', 'ws2')); o = q.done()
    for u0 in (.2, a-.2): x, y = q.P(u0, b+.05, 12.5); [o.px(int(x)+i, int(y)+j-6, ('ta1' if t else 'ta2') if j % 3 else 'ws1') for i in (0, 1) for j in range(15)]
    x, y = q.P(a/2, b+.05, 8); o.fill(o.disc(x, y, 1.6, 1.6), 'ln1'); o.px(int(x), int(y), 'or4'); return o.trim()
def stool():
    """one slice of a trunk, bark on"""
    s = Spr(30, 30, 9, 16); cx, cy, w, h = s.ox+6.5, s.oy, 6.6, 9; X, Y = s.X, s.Y; x = (X-cx)/w; k = 3.4*np.sqrt(np.clip(1-x*x, 0, 1)); z = cy+k-Y; m = (np.abs(x) <= 1) & (z >= 0) & (z <= h)
    c = np.where(x < -.35, C['ws1'], np.where(x < .3, C['wl1'], C['wl2'])); c = np.where(hsh(X, Y//3, 4) % 5 == 0, C['ws0'], c); s.a[m] = c[m]
    for r, c in ((1, 'wl2'), (.86, 'wl5'), (.6, 'wl3'), (.44, 'wl5'), (.18, 'wl2')): s.fill(s.disc(cx, cy-h, w*r, 3.5*r), c)
    return s.outline().trim()
def rug(t):
    """woven reed with dark bands: the stalks are dyed in marsh mud"""
    a, b = 1.1, 1.6; q = T(a, b, t, 16); band = lambda v: np.floor(np.abs(v-b/2)*12)
    q.box(0, 0, a, b, 0, 1, lambda u, v, z: np.where((v < .08) | (v > b-.08), np.where(np.floor(u*14) % 2 == 0, C['pa2'], C['ta1']), np.where((band(v) == 6) | (band(v) == 7), np.where(np.floor(u*7+(band(v) == 6)) % 2 == 0, C['rp1'], C['pa1']), np.where(band(v) == 4, C['wl1'], np.where((np.abs(u-a/2)/.36+np.abs(v-b/2)/.24 < 1), np.where(np.abs(u-a/2)/.36+np.abs(v-b/2)/.24 < .45, C['pa2'], C['rp1']), np.where((np.floor(u*14)+np.floor(v*12)) % 3 == 0, C['ta2'], C['pa1']))))), 'ta1', 'ta0', occ=False)
    return q.done().trim()
POT = ['..oooo..', '.oPkkro.', '..Prrs..', '.oPPrrs.', 'oPPPrrrs', 'oPPrrrrs', '.oPrrrs.', '..ssss..']; BSK = ['.hHHHHh.', 'hyHyHyHd', 'dHyHyHyd', 'hyHyHyHd', 'dHyHyHyd', '.dddddd.']
def small(rows): return ascii_spr(rows, LO.G, 4, len(rows)-1).outline()
def shelf(t, full):
    """three boards of split bamboo between four poles. Open to the room"""
    a, b, H = .45, 1.3, 36; q = T(a, b, t, 50); W = .1
    for u0 in (a-W, 0):
        for v0 in (0, b-W): q.box(u0, v0, u0+W, v0+W, 0, H, 'pa2', 'gr4', 'gr2', hi='pa2', hil='gr4', occ=False)
    for z in (4, 15, 27): q.box(.02, .02, a-.02, b-.02, z, z+2, lambda u, v, z_: np.where(np.floor(v*12) % 3 == 0, C['ta1'], C['pa1']), EDGE(z+2, 'pa2', 'ta1'), EDGE(z+2, 'pa1', 'ta0'), occ=False)
    if full:
        for v, z, r in ((.38, 6, BSK), (.92, 6, BSK), (.32, 17, POT), (.68, 17, POT), (.99, 17, BSK), (.5, 29, BSK), (.95, 29, POT)): q.s.sprite(small(r), *q.xy(.2, v), z)
    return q.done().trim()
def screen(t):
    """a light wall of woven reed in a bamboo frame"""
    a, b, H = .12, 1.5, 33; q = T(a, b, t, 48); weave = lambda f, c0, c1, c2: lambda u, v, z: (lambda p: np.where((z < 3) | (z > H-3) | (np.floor(p) % 9 < 2), C[c0], np.where((np.floor(p/2)+np.floor(z/3)) % 2 == 0, C[c1], C[c2])))(f(u, v))
    q.box(0, 0, a, b, 0, H, 'pa2', weave(lambda u, v: u*14, 'gr4', 'pa2', 'pa1'), weave(lambda u, v: v*12, 'gr2', 'ta1', 'ta0'), hi='pa2', hil='gr4')
    for v0 in (.2, b-.3): q.box(-.16, v0, a+.16, v0+.1, 0, 3, 'pa2', 'gr3', 'gr2', occ=False)
    return q.done().trim()
def vase():
    """a clay pot with willow twigs in it"""
    return ascii_spr(['......v.....', '..v..VV..v..', '..VV.vn.VV..', '...Vn.nVv...', '.vV.n.n.nVv.', '..VVn.nnV...', '....nnnn....', '....oooo....', '...oPkkro...', '....Prrs....', '...oPPrrs...', '..oPPPrrrs..', '..oPPrrrrs..', '...oPrrrs...', '....ssss....'], dict(LO.G, v='gr5', V='gr3', n='wl1'), 5, 13).outline().trim()
# ---------- pictures for the bag
I = dict(
 stool=['..hhhhhh..', '.hyyHHyyh.', 'hyHyyyyHyh', '.hyyHHyyh.', 'dHhhhhhhdd', 'ddHdHdddHd', 'dHdddHdddd', 'ddHdddHddd', '.dddddddd.'],
 rug=['pppppppppp', 'rPrPrPrPrP', 'oooooooooo', 'pppprrpppp', 'ppprPPrppp', 'pppprrpppp', 'oooooooooo', 'PrPrPrPrPr', 'pppppppppp'],
 shelf=['G........G', 'G.oo..TT.G', 'GGGGGGGGGG', 'g........g', 'G.TT..oo.G', 'GGGGGGGGGG', 'g........g', 'G..TT.TT.G', 'GGGGGGGGGG', 'g........g'],
 screen=['GGGGGGGGGG', 'GpPpGpPpPG', 'GPpPGPpPpG', 'GpPpGpPpPG', 'GPpPGPpPpG', 'GpPpGpPpPG', 'GPpPGPpPpG', 'GGGGGGGGGG', 'g...g....g'],
 vase=['.v..v...v.', '..V.V.vV..', '.vVnVnV...', '...nnnv...', '...oooo...', '..oPkkr...', '...Prr....', '..oPPrr...', '..PPrrr...', '...ssss...'])
def icons():
    P = AH.icons(I, dict(LO.G, v='gr5', V='gr3', r='rp1', p='ta2')); return P
def plus(o, up=False):
    """a building's picture with a cross: more of the same. up: the cross in the upper left corner, where a low roof leaves room"""
    if up: s = Spr(o.w+4, o.h+5, 0, 0); s.a[5:, 4:] = o.a; x = y = 0
    else: s = Spr(max(o.w, 12)+3, max(o.h, 12)+3, 0, 0); s.a[:o.h, :o.w] = o.a; x, y = s.w-9, s.h-9
    s.fill((s.X >= x) & (s.X < x+9) & (s.Y >= y+2) & (s.Y < y+7), 'ln1'); s.fill((s.X >= x+2) & (s.X < x+7) & (s.Y >= y) & (s.Y < y+9), 'ln1'); s.fill((s.X >= x+1) & (s.X < x+8) & (s.Y >= y+3) & (s.Y < y+6), 'gr5'); s.fill((s.X >= x+3) & (s.X < x+6) & (s.Y >= y+1) & (s.Y < y+8), 'gr5'); s = s.trim(); s.ox = s.oy = 0; return s
def everything(SP):
    P = {}
    for n in (0, 1, 2):
        x = '_x%d' % n if n else ''; P.update({'hut_in'+x: hut_in(n), 'hut_front'+x: hut_front(n), 'shed_in'+x: shed_in(n), 'shed_front'+x: shed_front(n)})
        if not n: continue
        P['hut'+x] = AH.hut(n); P['storehouse'+x] = AS.storehouse(2, n); P.update({'shed%d%s' % (k, x): SH.shed(k, n) for k in range(8)})
        P.update({'cabin3'+x: lodge(n, lambda: LO.cabin('3')), 'cabin3c'+x: lodge(n, lambda: LO.cabin('3', 'c')), 'cabin3c_lit'+x: lodge(n, lambda: LO.cabin('3', 'c', True)), 'cabin_in'+x: lodge(n, LO.inside), 'cabin_inc'+x: lodge(n, lambda: LO.inside('c')), 'cabin_front'+x: lodge(n, LO.front)}); P.update({'cabin_inf%d%s' % (i, x): lodge(n, lambda: LO.inside('c', i)) for i in range(3)})
        P.update({'sh_b_hut'+x: AH.shadow(2.7, 2.5+BAY*n, 44), 'sh_b_shed'+x: AH.shadow(3., 2.3+BAY*n, 60), 'sh_b_storehouse'+x: AH.shadow(2.6, 2.3+BAY*n, 74), 'sh_b_cabin_base'+x: AH.shadow(4., 4.65+CBAY*n, 62)})
    for k, U, D in (('hut_bay', 2.7, BAY), ('shed_bay', 3., BAY), ('store_bay', 2.6, BAY), ('cabin_bay', 4., CBAY)): P['site_'+k] = site(U, D); P['site_'+k+'1'] = site(U, D, 1); P['sh_b_'+k] = AH.shadow(U, D, 1)
    for t, x in ((False, ''), (True, '_t')): P.update({'reed_mat'+x: reed_mat(t), 'reed_mat_on'+x: reed_mat(t, True), 'bamboo_bed'+x: bamboo_bed(t), 'bamboo_bed_on'+x: bamboo_bed(t, True), 'plank_bed'+x: plank_bed(t), 'plank_bed_on'+x: plank_bed(t, True), 'table'+x: table(t), 'chest'+x: chest(t), 'rug'+x: rug(t), 'shelf0'+x: shelf(t, False), 'shelf1'+x: shelf(t, True), 'screen'+x: screen(t)})
    P.update(stool=stool(), vase=vase()); P.update(icons()); P.update({'i_'+k: plus(SP['i_'+o]) for k, o in (('hut_bay', 'hut'), ('shed_bay', 'shed'), ('store_bay', 'storehouse'), ('cabin_bay', 'cabin_roof'))}); return P
if __name__ == '__main__':
    import sys; SP = {}; SP.update(AH.icons()); SP.update(AS.icons()); SP.update(LO.icons()); SP.update(AH.icons(SH.I, AH.G)); P = everything(SP); w = sys.argv[2:] or list(P); AH.sheet({k: q for k, q in P.items() if any(k.startswith(a) for a in w)}, sys.argv[1], 520, 2)
