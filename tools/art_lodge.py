"""The log cabin in its four parts, what stands inside it, and the charcoal mound, kiln and copper furnace it needs.
The cabin is round logs that cross at the corners on a ring of field stones, under thick straight thatch on three chestnut beams whose ends show.
Footprint 4 by 4.65 tiles; the anchor is its left corner. The strip v 0 to .65 behind the house belongs to the chimney."""
import math, numpy as np
from sprite import *; from iso import *; import art_gather as AG, art_farmer as AF, art_home as AH
from art_home import thatch, pole, site, flame
from art_cabin import logs, stones, pal, ED, W_
R = np.random.default_rng
U, V0, V, TH = 4., .65, 4.65, .35; UC = U/2; B = 7; NL = 6; WT = B+int(ED[NL]); K = 20.; RZ = WT+K*(UC)+4; D0, D1 = 1.42, 2.58; DH = B+27; OV = .42; CH = RZ+20; C0, C1 = 1.32, 2.68; LOW = B
FOOT = (U, V)
even = lambda p, z: logs(p, z-B)[1] % 2 == 0
def lg(p, z, lit, seed): return logs(p, z-B, lit, seed)[0]
roof = lambda u: RZ-K*np.abs(u-UC)
door = lambda u, z: (u > D0) & (u < D1) & (z < DH)
def frame(): return Iso(170, 220, 30, 162)
def stone_ring(s, top=B, gap=True, way=None):
    """the foundation: a ring of field stones, open at the door"""
    s.put('T', 1, lambda u, v, z: (u >= .1) & (u <= U-.1) & (v >= V0+.1) & (v <= V-.02), floor)
    s.put('R', V0+TH, lambda u, v, z: (u >= TH) & (u <= U-TH) & (z >= 1) & (z < top), lambda u, v, z: stones(u*14, z, True, 6, 5.)); s.put('L', U-TH, lambda u, v, z: (v >= V0+TH) & (v <= V-TH) & (z >= 1) & (z < top) & (~((v > way[0]) & (v < way[1])) if way else True), lambda u, v, z: stones(v*12, z, False, 7, 5.))
    ring = lambda u, v, z: (u >= 0) & (u <= U) & (v >= V0) & (v <= V) & ((u < TH) | (u > U-TH) | (v < V0+TH) | (v > V-TH)) & ~((u > D0) & (u < D1) & (v > V-TH-.1))
    if top <= B: s.put('T', top, ring, lambda u, v, z: stones(u*14+40, v*12+9, True, 9, 5.))
    s.put('L', 0, lambda u, v, z: (v >= V0) & (v <= V) & (z >= 0) & (z < B), lambda u, v, z: stones(v*12, z, False, 4, 5.)); s.put('R', V, lambda u, v, z: (u >= 0) & (u <= U) & (z >= 0) & (z < B) & ~((u > D0) & (u < D1)), lambda u, v, z: stones(u*14, z, True, 3, 5.))
    s.put('L', D1, lambda u, v, z: (v >= V-TH) & (v <= V) & (z >= 1) & (z < B), lambda u, v, z: stones(v*12, z, False, 12, 5.))
def floor(u, v, z):
    """trodden clay with bits of straw"""
    h = hsh(np.floor(u*9), np.floor(v*9), 11) % 23; n = np.sin(u*2.1+1)+np.sin(v*1.7+u); return np.where(h == 0, C['pa1'], np.where(h == 1, C['ws3'], np.where(n > 1.1, C['rl3'], np.where(n < -1., C['rl1'], C['rl2']))))
def ends(s, top, ext=.34, back=True):
    """the round ends of the crossing logs: every second log of each wall runs past the corner"""
    for i, n in enumerate(W_):
        zc = B+ED[i]+n/2+.3
        if B+ED[i+1] > top+.5: break
        if i % 2 == 0: s.cap('R', V+ext, .19, zc, n/2-.1, i); s.cap('R', V+ext, U-.19, zc, n/2-.1, i)
        else:
            s.cap('L', -ext, V-.17, zc, n/2-.1, i)
            if back: s.cap('L', -ext, V0+.17, zc, n/2-.1, i)
def walls(s, top, ext=.34, gable=False):
    """two outer faces and two inner ones, all to the same log. top: height"""
    wt = lambda u: np.maximum(top, np.where(gable, roof(u)-3, 0)); L = lambda q: lambda u, v, z: q(u, v, z)
    s.put('R', V0+TH, lambda u, v, z: (u >= TH) & (u <= U-TH) & (z >= B) & (z < top), lambda u, v, z: lg(u*14+30, z, False, 8)); s.put('L', U-TH, lambda u, v, z: (v >= V0+TH) & (v <= V-TH) & (z >= B) & (z < top), lambda u, v, z: lg(v*12+60, z, False, 9))
    s.put('L', 0, lambda u, v, z: (z >= B) & (z < top) & (v >= V0-np.where(even(v*12, z), ext, 0)) & (v <= V+np.where(even(v*12, z), ext, 0)), lambda u, v, z: lg(v*12, z, False, 2))
    s.put('R', V, lambda u, v, z: (z >= B) & (z < wt(u)) & ((not gable) | (z < roof(u)-3)) & (u >= -np.where(even(u*14, z) | (z > WT), 0, ext)) & (u <= U+np.where(even(u*14, z) | (z > WT), 0, ext)) & ~door(u, z), lambda u, v, z: np.where(u < .03, lg(u*14, z, False, 4), lg(u*14, z, True, 4)))
    if not gable:      # the round tops of the last logs
        t = lambda f: lambda u, v, z: (lambda q: np.select([q < .2, q < .55, q < .8], [C['wl1'], C['wl4'], C['wl3']], C['wl1']))(f(u, v))
        s.put('T', top, lambda u, v, z: (v >= V0) & (v <= V0+TH) & (u >= 0) & (u <= U), t(lambda u, v: (v-V0)/TH)); s.put('T', top, lambda u, v, z: (u >= U-TH) & (u <= U) & (v >= V0) & (v <= V), t(lambda u, v: 1-(u-U+TH)/TH))
        s.put('T', top, lambda u, v, z: (u >= 0) & (u <= TH) & (v >= V0) & (v <= V), t(lambda u, v: 1-u/TH)); s.put('T', top, lambda u, v, z: (v >= V-TH) & (v <= V) & (u >= 0) & (u <= U) & ((top > DH) | (u < D0) | (u > D1)), t(lambda u, v: (v-V+TH)/TH))
    if top < DH: s.put('L', D1, lambda u, v, z: (v >= V-TH) & (v <= V) & (z >= B) & (z < top), lambda u, v, z: lg(v*12+7, z, False, 5))
def doorway(s, glow=False):
    """heavy jambs and one lintel log; the dark room behind"""
    s.put('R', V-TH, lambda u, v, z: door(u, z) & (z >= 1), lambda u, v, z: np.where((z < 9) & glow, C['or1'], np.where((z < 16) & glow, C['ws0'], C['ln0'])), lit=False); s.put('L', D1, lambda u, v, z: (v > V-TH) & (v < V) & (z >= 1) & (z < DH), lambda u, v, z: C['wl1'] if False else np.where(z % 7 < 1, C['ln1'], C['ws1']))
    s.put('T', 1, lambda u, v, z: (u > D0) & (u < D1) & (v > V-TH) & (v <= V+.02), lambda u, v, z: np.where(u > D1-.4, C['rl3'], C['rl1']), bias=.6)
    for u0 in (D0-.12, D1+.12): s.post(u0, V+.1, 0, DH+1, 5)
    s.box(D0-.34, V, D1+.34, V+.2, DH, DH+7, 'wl5', lambda u, v, z: np.select([z > DH+5.6, z > DH+3.6, z > DH+1.2], [C['wl5'], C['wl4'], C['wl2']], C['ln3']), 'ws2'); s.cap('L', D0-.36, V+.1, DH+3.4, 3.3)
    # a reed curtain, rolled up under the lintel
    s.put('R', V+.06, lambda u, v, z: (u > D0+.02) & (u < D1-.02) & (z > DH-5) & (z < DH), lambda u, v, z: np.where(np.floor(u*14) % 5 == 2, C['rl1'], np.where(z > DH-1.6, C['ta1'], np.where(z < DH-4, C['ta0'], np.where(np.floor(u*14) % 2 == 0, C['ta2'], C['pa1'])))))
def hole(s, kind, c, a0, a1, z0, z1, glow=False):
    """a small window without glass: thick frame, two bars, a sill"""
    lit = kind == 'R'; ax = (lambda u, v: u) if lit else (lambda u, v: v); f = 14 if lit else 12; g = .08 if lit else -.08; fr = ('wl5', 'wl3', 'wl1') if lit else ('ws4', 'ws3', 'ws1'); m = (a0+a1)/2
    s.put(kind, c+g*.3, lambda u, v, z: (ax(u, v) > a0) & (ax(u, v) < a1) & (z > z0) & (z < z1), lambda u, v, z: np.where(np.abs(np.abs(ax(u, v)-m)-(a1-a0)/6) < .045, C[fr[1]], np.where(z > z1-3, C['ln1'], C[('or4' if z is None else 'or3') if glow else 'ln0'])), lit=False)
    ring = lambda u, v, z: (ax(u, v) > a0-.2) & (ax(u, v) < a1+.2) & (z > z0-1) & (z < z1+3) & ~((ax(u, v) > a0) & (ax(u, v) < a1) & (z > z0) & (z < z1)); s.put(kind, c+g, ring, lambda u, v, z: np.where(z > z1+2, C[fr[0]], np.where(z < z1, np.where(np.floor(ax(u, v)*f) % 3 == 0, C[fr[2]], C[fr[1]]), C[fr[1]])))
    if lit: s.box(a0-.3, c, a1+.3, c+.2, z0-4, z0-.5, 'wl5', 'wl2', 'ws2', hi='wl5')
    else: s.box(c-.2, a0-.3, c, a1+.3, z0-4, z0-.5, 'ws5', 'wl2', 'ws2', hil='ws5')
def roofing(s):
    vb, vf, uo = V0-.32, V+OV, .46; eaves = roof(np.array(-uo))
    # three chestnut beams carry it: the ridge and one on each long wall. Their ends show under the edge
    s.put('Su', (RZ-K*UC, K), lambda u, v, z: (u >= -uo) & (u <= UC) & (v >= vb) & (v <= vf), lambda u, v, z: thatch((UC-u)*25, v*12+30, False, 5)); s.occ.append(('Su', (RZ-K*UC, K), -uo, UC, vb, vf))
    s.put('Su', (RZ+K*UC, -K), lambda u, v, z: (u >= UC) & (u <= U+uo) & (v >= vb) & (v <= vf), lambda u, v, z: thatch((u-UC)*25, v*12+30, True, 8)); s.occ.append(('Su', (RZ+K*UC, -K), UC, U+uo, vb, vf))
    T = 10.
    def cut(u, v, z): d, h = roof(u)-z, hsh(np.floor(u*14), 0, 4) % 8; return np.where(d < 1.7, C['pa2'], np.where(d > T-1.8, C['ws2'], np.where(np.abs(d-5) < .7, C['ta0'], np.where(h < 2, C['ta1'], np.where(h > 5, C['pa1'], C['ta2'])))))
    s.put('R', vf, lambda u, v, z: (u >= -uo) & (u <= U+uo) & (z <= roof(u)+.6) & (z >= roof(u)-T), cut)
    s.put('L', -uo, lambda u, v, z: (v >= vb) & (v <= vf) & (z <= eaves+.6) & (z >= eaves-8-(hsh(np.floor(v*12), 0, 6) % 3)), lambda u, v, z: np.where(eaves-z < 1, C['ta2'], np.where(np.abs(eaves-z-4) < .6, C['ws2'], np.where(hsh(np.floor(v*12), 1, 6) % 3 == 0, C['ws3'], C['ta0']))))
    for u0, dz, r in ((UC, 16.5, 5), (.12, 15.5, 4.3), (U-.12, 15.5, 4.3)): s.cap('R', vf+.05, u0, float(roof(np.array(u0)))-dz, r)
    comb = lambda q, a: lambda u, v, z: (lambda h: np.where(h < 3, C[a[0]], np.where(h > 7, C[a[2]], C[a[1]])))(hsh(np.floor(q(u, v)), np.floor(v*1.6), 9) % 10)
    s.box(UC-.3, vb-.08, UC+.3, vf+.08, RZ-7, RZ+3, comb(lambda u, v: v*12, ('ta2', 'pa1', 'pa2')), comb(lambda u, v: u*14, ('ta1', 'ta2', 'pa1')), comb(lambda u, v: v*12, ('ta0', 'ta1', 'ta2')), hi='pa2', hil='ta2')
    for v0 in (vb+.35, *np.arange(V0+1.35, vf-.9, 1.4), vf-.3):       # split poles hold the ridge down
        x, y = s.P(UC, v0, RZ+2.5); s.k += 1
        for sx in (-1, 1):
            for t in np.linspace(-1, 1, 34):
                X, Y = int(x+sx*t*7), int(y-t*8)
                for i, c in enumerate(('wl4', 'wl1')):
                    if 0 <= Y < s.h and 0 <= X+i < s.w: s.a[Y, X+i] = C[c]; s.F[Y, X+i] = 1e4+v0; s.id[Y, X+i] = s.k
def chimney(s, top):
    s.put('R', V0, lambda u, v, z: (u >= C0) & (u <= C1) & (z >= 0) & (z < top), lambda u, v, z: stones(u*14+20, z, True, 3)); s.put('L', C0, lambda u, v, z: (v >= 0) & (v <= V0) & (z >= 0) & (z < top), lambda u, v, z: stones(v*12+90, z, False, 8)); s.occ.append(('T', top, C0, C1, 0, V0))
    if top >= CH: s.box(C0-.13, -.13, C1+.13, V0+.13, top, top+5, 'sl4', lambda u, v, z: np.where((u*14) % 7 < 1, C['sl0'], C['sl3']), lambda u, v, z: np.where((v*12) % 6 < 1, C['ln1'], C['ss1']), hi='rl4', hil='sl2'); s.put('T', top+5, lambda u, v, z: (u > C0+.2) & (u < C1-.2) & (v > .16) & (v < V0-.16), 'ln0', bias=.5)
    else: s.put('T', top, lambda u, v, z: (u >= C0) & (u <= C1) & (v >= 0) & (v <= V0), lambda u, v, z: stones(u*14, v*12, True, 5, 5.))
def rafters(o):
    """the beams and rafters before the thatch: drawn back to front over the finished walls"""
    P = o.P; T = ('wl1', 'wl3', 'wl5'); G = ('ws1', 'ws3', 'wl3'); rz = RZ-9; L = lambda a, b, w=3, t=T: pole(o, *P(*a), *P(*b), w, t)
    def pair(v, w=3): L((U+.4, v, WT-7), (UC, v, rz), w, G); L((-.4, v, WT-7), (UC, v, rz), w)
    L((U-.12, V0-.3, WT+2), (U-.12, V+.4, WT+2), 5, G); L((UC, V0+.1, WT), (UC, V0+.1, rz-3), 5); pair(V0+.1)
    for v in (V0+.8, V0+1.5, V0+2.2): pair(v)
    L((UC, V0-.35, rz-2), (UC, V+.45, rz-2), 6.5); 
    for v in (V0+2.9,): pair(v)
    L((UC, V-.15, WT), (UC, V-.15, rz-3), 5); L((.12, V0-.3, WT+2), (.12, V+.4, WT+2), 5); pair(V-.1)
    for u, z, r in ((UC, rz-2, 3.6), (.12, WT+2, 3.), (U-.12, WT+2, 3.)): x, y = P(u, V+.45, z); m = o.disc(x, y, r, r); o.fill(o.disc(x, y, r+1, r+1), 'ln3'); o.fill(m, 'wl4'); o.fill(o.disc(x, y, r*.45, r*.45), 'wl2')
    return o
def cabin(stage, chim='', lit=False):
    """1 stone base, 1w walls half way, 2 walls, 2r rafters, 3 thatched. chim: h half built, c finished"""
    s = frame(); 
    if chim: chimney(s, CH if chim == 'c' else 40)
    if stage == '1': stone_ring(s)
    elif stage == '1w': stone_ring(s, B+.1); walls(s, B+int(ED[3])); ends(s, B+int(ED[3]))
    else:
        stone_ring(s, B+.1); walls(s, WT, gable=stage == '3'); ends(s, WT if stage != '3' else B+int(ED[NL-1])); [hole(s, 'L', 0, 2.1+q, 3.15+q, B+8, B+19, lit) for q in np.arange(0, V-4.6, 2.)]
        if stage == '3': doorway(s, lit); roofing(s); s.shadows()
        else: s.box(D0-.34, V, D1+.34, V+.2, DH, DH+7, 'wl5', lambda u, v, z: np.select([z > DH+5.6, z > DH+3.6, z > DH+1.2], [C['wl5'], C['wl4'], C['wl2']], C['ln3']), 'ws2'); [s.post(u0, V+.1, 0, DH+1, 5) for u0 in (D0-.12, D1+.12)]
    s.lines()
    if stage == '2r': s = rafters(s)
    return s.outline().trim()
# ---------- inside: the roof and the front walls are taken away
HEARTH = (1.36, 2.64, V0+TH, V0+TH+.5)
def inside(chim='', f=None, way=None):
    """way: a side room opens in the right wall. That wall is then cut down to its stones, so that you see into the room behind it"""
    s = frame(); stone_ring(s, B+.1, way=way); tall = way is None
    s.put('R', V0+TH, lambda u, v, z: (u >= TH) & (u <= U-TH) & (z >= B) & (z < WT), lambda u, v, z: lg(u*14+30, z, True, 8))
    t = lambda f_: lambda u, v, z: (lambda q: np.select([q < .2, q < .55, q < .8], [C['wl1'], C['wl4'], C['wl3']], C['wl1']))(f_(u, v))
    s.put('T', WT, lambda u, v, z: (v >= V0) & (v <= V0+TH) & (u >= 0) & (u <= U), t(lambda u, v: (v-V0)/TH))
    sawn = lambda f_: lambda u, v, z: (lambda i, q: np.where(q < .16, C['ln3'], np.where(q > .8, C['wl3'], np.where(np.abs(f_(u, v)-.5) < .18, C['wl3'], C['wl5']))))(logs(u*0, z-B)[1], ((z-B) % 6.7)/6.7)
    s.put('R', V0+TH, lambda u, v, z: (u >= 0) & (u <= TH) & (z >= B) & (z < WT), sawn(lambda u, v: u/TH)); s.put('L', 0, lambda u, v, z: (v >= V0) & (v <= V0+TH) & (z >= 0) & (z < WT), lambda u, v, z: lg(v*12, z, False, 2))
    if tall:
        s.put('L', U-TH, lambda u, v, z: (v >= V0+TH) & (v <= V-TH) & (z >= B) & (z < WT), lambda u, v, z: lg(v*12+60, z, False, 9)); s.put('T', WT, lambda u, v, z: (u >= U-TH) & (u <= U) & (v >= V0) & (v <= V), t(lambda u, v: 1-(u-U+TH)/TH)); s.put('L', U-TH, lambda u, v, z: (v >= V-TH) & (v <= V) & (z >= B) & (z < WT), sawn(lambda u, v: (v-V+TH)/TH))
        s.put('R', V, lambda u, v, z: (u >= U-TH) & (u <= U) & (z >= 0) & (z < WT), lambda u, v, z: lg(u*14, z, True, 4)); [hole(s, 'L', U-TH, 2.3+q, 3.3+q, B+13, B+25) for q in np.arange(0, V-4.6, 2.)]
    else:
        st = lambda u, v, z: stones(u*14+40, v*12+9, True, 9, 5.); on = lambda v: (v < way[0]) | (v > way[1])
        s.put('T', LOW, lambda u, v, z: (u >= U-TH) & (u <= U) & (v >= V0+TH) & (v <= V) & on(v), st); s.put('T', 1, lambda u, v, z: (u >= U-TH) & (u <= U+.02) & ~on(v), floor)
        s.put('R', way[0], lambda u, v, z: (u >= U-TH) & (u <= U) & (z >= 1) & (z < LOW), lambda u, v, z: stones(u*14, z, True, 12, 5.)); s.put('R', V, lambda u, v, z: (u >= U-TH) & (u <= U) & (z >= 0) & (z < LOW), lambda u, v, z: stones(u*14, z, True, 3, 5.))
        s.put('R', V0+TH, lambda u, v, z: (u >= U-TH) & (u <= U) & (z >= B) & (z < WT), sawn(lambda u, v: (u-U+TH)/TH)); [s.post(U-TH/2, v0, 0, 15, 5) for v0 in (way[0]-.1, way[1]+.12)]
    if chim:
        a, b, c, d = HEARTH; h = 40 if chim == 'h' else WT; m = (a+b)/2
        s.put('R', d, lambda u, v, z: (u >= a+np.maximum(0, z-26)*.012) & (u <= b-np.maximum(0, z-26)*.012) & (z >= 1) & (z < h) & ~((np.abs(u-m) < .4) & (z < 13+5*np.sqrt(np.clip(1-((u-m)/.4)**2, 0, 1)))), lambda u, v, z: stones(u*14+20, z, True, 3)); s.put('L', a, lambda u, v, z: (v >= c) & (v <= d) & (z >= 1) & (z < 26), lambda u, v, z: stones(v*12+90, z, False, 8)); s.put('T', 26, lambda u, v, z: (u >= a) & (u <= b) & (v >= c) & (v <= d), 'sl3')
        if h > 40: s.put('T', h, lambda u, v, z: (u >= a+.26) & (u <= b-.26) & (v >= c) & (v <= d), lambda u, v, z: stones(u*14, v*12, True, 5, 5.))
        s.put('R', d-.4, lambda u, v, z: (np.abs(u-m) < .45) & (z >= 1) & (z < 19), 'or0' if f is not None else 'ln0', lit=False); s.put('T', 1.5, lambda u, v, z: (np.abs(u-m) < .4) & (v > c) & (v < d+.02), lambda u, v, z: np.where(hsh(np.floor(u*14), np.floor(v*12), 2) % 3 == 0, C['or2'] if f is not None else C['sk1'], C['ws0']))
        s.box(a-.1, d-.05, b+.1, d+.14, 24, 27, 'wl5', 'wl3', 'ws2', hi='wl5'); s.box(a-.06, d, b+.06, d+.3, 1, 3, 'sl3', 'sl1', 'ss0', hi='sl4', occ=False)
    s.lines()
    if chim and f is not None: x, y = s.P((a+b)/2, d-.12, 3); flame(s, x, y, (12, 10, 13, 11)[f % 4], 9, f+3)
    return (s.outline() if tall else AH.passage(s, 1, lambda u, v: (u > U-.1) & (v > way[0]) & (v < way[1]))).trim()
def front(way=None):
    """the two front walls, cut down to one log so that you can see in. way: a side room opens in the left one"""
    on = lambda v: (v < way[0]) | (v > way[1]) if way else v > -9
    s = frame(); t = lambda f_: lambda u, v, z: (lambda q: np.select([q < .2, q < .55, q < .8], [C['wl1'], C['wl5'], C['wl4']], C['wl1']))(f_(u, v))
    s.put('L', 0, lambda u, v, z: (v >= V0+TH) & (v <= V) & (z >= 0) & (z < B) & on(v), lambda u, v, z: stones(v*12, z, False, 4, 5.)); s.put('R', V, lambda u, v, z: (u >= 0) & (u <= U-TH) & (z >= 0) & (z < B) & ~((u > D0) & (u < D1)), lambda u, v, z: stones(u*14, z, True, 3, 5.))
    s.put('T', LOW, lambda u, v, z: (u >= 0) & (u <= TH) & (v >= V0+TH) & (v <= V) & on(v), lambda u, v, z: stones(u*14+40, v*12+9, True, 9, 5.)); s.put('T', LOW, lambda u, v, z: (v >= V-TH) & (v <= V) & (u >= 0) & (u <= U-TH) & ~((u > D0) & (u < D1)), lambda u, v, z: stones(u*14+40, v*12+9, True, 9, 5.)); s.put('L', D1, lambda u, v, z: (v >= V-TH) & (v <= V) & (z >= 0) & (z < LOW), lambda u, v, z: stones(v*12, z, False, 12, 5.))
    if way: s.put('R', way[0], lambda u, v, z: (u >= 0) & (u <= TH) & (z >= 0) & (z < LOW), lambda u, v, z: stones(u*14, z, True, 12, 5.)); [s.post(TH/2, v0, 0, 15, 5) for v0 in (way[0]-.1, way[1]+.12)]
    s.lines(); return s.outline().trim()
# ---------- furniture from split planks: thick boards with a torn grain, pegged
def grain(f, lit=True): return lambda u, v, z: (lambda p, h: np.where(p % 5 < .9, C['wl0' if lit else 'ws0'], np.where(h == 0, C['wl2' if lit else 'ws1'], C['wl4' if lit else 'ws3'])))(f(u, v, z), hsh(np.floor(f(u, v, z)/5), np.floor((u+v)*5), 3) % 5)
def plank_bed(on=False):
    a, b = 1., 1.95; s = Iso(74, 70, 14, 34)
    s.box(.06, .1, a-.06, b-.06, 6, 10, grain(lambda u, v, z: v*12), lambda u, v, z: np.where(z > 8.8, C['wl5'], C['wl2']), lambda u, v, z: np.where(z > 8.8, C['ws4'], C['ws2']))
    puff = lambda u, v: 1.6*np.sqrt(np.clip(np.minimum(np.minimum(u-.1, a-.1-u), np.minimum(v-.15, b-.12-v))*7, 0, 1)); s.put('T', 10.5, lambda u, v, z: (u > .1) & (u < a-.1) & (v > .15) & (v < b-.12), lambda u, v, z: (lambda h: np.where(h < 3, C['ta2'], np.where(h > 7, C['pa2'], C['pa1'])))(hsh(np.floor(u*14), np.floor(v*5), 2) % 10), warp=puff)
    s.put('T', 12, lambda u, v, z: (u > .2) & (u < a-.2) & (v > .22) & (v < .6), lambda u, v, z: np.where(v > .54, C['wh1'], C['wh3']), bias=2)
    if on: s.put('T', 14, lambda u, v, z: (u > .14) & (u < a-.14) & (v > .72) & (v < b-.14), lambda u, v, z: np.where(np.floor(v*12) % 4 == 0, C['ta1'], np.where(hsh(np.floor(u*14), np.floor(v*4), 6) % 3 == 0, C['ta2'], C['pa1'])), warp=lambda u, v: 3*np.sin(np.pi*np.clip((u-.14)/(a-.28), 0, 1)), bias=3)
    for u0, v0, h in ((0, 0, 21), (a-.12, 0, 21), (0, b-.12, 13), (a-.12, b-.12, 13)): s.box(u0, v0, u0+.14, v0+.14, 0, h, 'wl5', 'wl3', 'ws2', hi='wl5', occ=False)
    s.box(.1, 0, a-.08, .1, 9, 18, 'wl5', grain(lambda u, v, z: z*1.1), 'ws2', hi='wl5'); s.lines(); o = s.outline()
    if on: x, y = s.P(.5, .44, 13); o.fill(o.disc(x, y, 4.4, 3.8), 'ln2'); o.fill(o.disc(x+.3, y+1, 3.4, 2.6), 'pa1'); o.fill(o.disc(x, y-1, 3.6, 2.3), 'bk1'); o.px(int(x-1), int(y+1), 'ln2'); o.px(int(x+2), int(y+1), 'ln2')
    return o.trim()
def table():
    a, b = .82, 1.2; s = Iso(70, 60, 14, 30)
    for u0, v0 in ((.1, .1), (a-.25, .1), (.1, b-.28), (a-.25, b-.28)): s.box(u0, v0, u0+.15, v0+.15, 0, 13, 'wl4', 'wl2', 'ws1', occ=False)
    s.box(0, 0, a, b, 13, 16, grain(lambda u, v, z: u*14), lambda u, v, z: np.where(z > 14.9, C['wl5'], C['wl2']), lambda u, v, z: np.where(z > 14.9, C['ws4'], C['ws2'])); s.lines(); o = s.outline()
    x, y = s.P(.42, .6, 16); o.fill(o.disc(x, y, 4, 2.4), 'ln2'); o.fill(o.disc(x, y-.6, 3.2, 1.6), 'wl4'); o.fill(o.disc(x, y-.4, 2.2, 1), 'or4'); return o.trim()
def bench():
    s = Iso(56, 50, 12, 22); b = 1.2
    for v0 in (.12, b-.3): s.box(.06, v0, .3, v0+.16, 0, 7, 'wl2', 'wl1', 'ws1', occ=False)
    s.box(0, 0, .32, b, 7, 10, grain(lambda u, v, z: u*14), lambda u, v, z: np.where(z > 8.9, C['wl5'], C['wl2']), lambda u, v, z: np.where(z > 8.9, C['ws4'], C['ws2'])); s.lines(); return s.outline().trim()
def chest():
    a, b = .85, .7; s = Iso(50, 50, 12, 28); s.box(0, 0, a, b, 0, 11, 'wl4', lambda u, v, z: np.where(z % 4 < .9, C['ws0'], np.where(hsh(np.floor(z/4), np.floor(u*5), 3) % 4 == 0, C['wl1'], C['wl2'])), lambda u, v, z: np.where(z % 4 < .9, C['ln2'], C['ws2'])); s.box(-.05, -.05, a+.05, b+.05, 11, 14, grain(lambda u, v, z: v*12), lambda u, v, z: np.where(z > 12.9, C['wl5'], C['wl2']), lambda u, v, z: np.where(z > 12.9, C['ws4'], C['ws2'])); s.lines(); o = s.outline()
    for u0 in (.2, a-.2): x, y = s.P(u0, b+.05, 12.5); [o.px(int(x)+i, int(y)+j-6, 'ta2' if j % 3 else 'ws1') for i in (0, 1) for j in range(15)]
    x, y = s.P(a/2, b+.05, 8); o.fill(o.disc(x, y, 1.6, 1.6), 'ln1'); o.px(int(x), int(y), 'or4'); return o.trim()
# ---------- charcoal, kiln, copper
def mound(state=''):
    """a heap of logs under reeds and earth. Little air gets in, so the wood chars and does not burn"""
    s = Spr(84, 110, 16, 66); X, Y = s.X, s.Y; cx, cy = s.ox+22, s.oy+1; a, h = 21., 23.
    x = (X-cx)/a; y = (cy-Y)/h; r2 = 1-x*x; top = np.sqrt(np.clip(r2, 0, 1))**1.1; low = -.43*np.sqrt(np.clip(r2, 0, 1)); m = (np.abs(x) <= 1) & (y >= low) & (y <= top); L = .6*x+.6*y+.07*np.sin(X*1.1+Y*.7)
    n = hsh(X//3, Y//2, 7) % 9; c = np.where(L < -.25, C['ws0'], np.where(L < .1, C['ws1'], np.where(L < .5, C['wl0'], C['wl1']))); c = np.where(n == 0, C['ln2'], c); c = np.where((n == 1) & (L > 0), C['ta1'], c); s.a[m] = c[m]
    for i in range(46): q = R(i); t = q.uniform(-.92, .92); yy = q.uniform(-.3, .95)*math.sqrt(1-t*t); X0, Y0 = int(cx+t*a), int(cy-yy*h); [s.px(X0+j*(1 if t > 0 else -1), Y0+j, ('gr2', 'gr3', 'pl2')[(i+j) % 3]) for j in range(int(q.integers(2, 4)))]
    for ang in (-.75, -.25, .3, .8): x0, y0 = cx+math.sin(ang)*a*.86, cy+.36*h*math.cos(ang); s.fill(s.disc(x0, y0, 2.4, 2), 'ln1'); s.px(int(x0), int(y0), 'or1' if state == 'on' else 'ln0')
    if state == 'open':
        q = s.disc(cx+3, cy+1, 11, 8.5); s.fill(q, 'ln0'); [pole(s, cx+3+dx-6, cy+1+dy+2, cx+3+dx+6, cy+1+dy-3, 3, ('ln0', 'ln1', 'sk1'), 'ln0') for dx, dy in ((-3, 4), (2, 2), (-1, -1), (4, -3))]
    s.fill(s.disc(cx, cy-h+2, 4, 2.4), 'ln1'); o = s.outline()
    return o.trim()
def kiln(hot=False, turn=False):
    """an updraught kiln: fire hole below, pots above on a grate, mud bricks laid in rings and daubed with clay"""
    s = Spr(76, 96, 14, 56); X, Y = s.X, s.Y; cx, cy = s.ox+19.5, s.oy+1; H = 38
    t = (cy-Y)/H; w = 18.5-5.5*np.clip(t, 0, 1)**1.4; x = (X-cx)/w; k = 8*np.sqrt(np.clip(1-x*x, 0, 1)); z = cy+k*.95-Y; m = (np.abs(x) <= 1) & (z >= 0) & (z <= H)
    c = np.floor(z/4.4).astype(int); ang = np.arcsin(np.clip(x, -1, 1)); p = ang*11+(c % 2)*2.7; b = np.floor(p/5.4); fx, fz = p-b*5.4, z-c*4.4; h = hsh(b, c, 5) % 6; L = .75*x+.1; J = (fx < 1) | (fz < 1)
    q = np.where(L < -.35, pal(['rs1', 'rs2', 'rs1', 'ws2', 'rs2', 'rs1'])[h], np.where(L < .35, pal(['rs2', 'rs3', 'ws3', 'rs3', 'rs2', 'rs3'])[h], pal(['rs3', 'rs4', 'rs3', 'or1', 'rs4', 'rs3'])[h])); q = np.where(J, np.where(L < 0, C['ln2'], C['ta0']), q); q = np.where((fz > 3.4) & ~J & (L > .1), C['rs4'], q); s.a[m] = q[m]
    tw = 13.; s.fill(s.disc(cx, cy-H, tw, 5.6), 'ta1'); s.fill(s.disc(cx, cy-H, tw, 5.6) & (s.X > cx+3), 'ta2'); s.fill(s.disc(cx, cy-H-.3, tw-3, 3.9), 'or1' if hot else 'ln1'); s.fill(s.disc(cx, cy-H+1.2, tw-4, 2.6), 'or3' if hot else 'ws0')
    d = -1 if turn else 1; mx, my = cx+4*d, cy+7
    for j in range(s.h):
        for i in range(s.w):
            dx, dy = (i-mx)*d, my-j-.3*(i-mx)*d
            if -1 <= dy and (dx/7.2)**2+(max(dy, 0)/11.5)**2 < 1: e = (dx/5.2)**2+(max(dy, 0)/9.2)**2; s.px(i, j, 'ta1' if e >= 1 and dx > 0 else 'ws2' if e >= 1 else ('or2' if dy < 2 else 'or4' if dy < 4 else 'or1' if dy < 6 else 'rp1') if hot else 'ln1' if dy > 1 else 'ws0')
    o = s.outline()
    if hot: flame(o, cx, cy-H, 9, 8, 4)
    return o.trim()
def furnace(state=''):
    """a clay shaft in a ring of stones. Two bamboo pumps push air in through a clay pipe"""
    s = Spr(90, 74, 16, 44); cx, cy = s.ox+12, s.oy; H = 17; P = lambda u, v, z=0: (s.ox+14*u+12*v, s.oy+8*(v-u)-z)
    if state != 'bare':
        for i, (u, v) in enumerate(((1.55, .25), (1.95, .45))): x, y = P(u, v); pole(s, x, y, x, y-19, 5.5, ('pl1', 'gr3', 'gr5'), 'pl0'); [s.px(int(x)+d, int(y-z), 'pl0') for z in (6, 13) for d in (-2, -1, 0, 1, 2)]; z1 = 27 if (i == 0) == (state != 'hot2') else 22; pole(s, x, y-20, x, y-z1, 1.6, ('wl1', 'wl3', 'wl4')); pole(s, x-3, y-z1, x+3, y-z1, 2, ('wl1', 'wl3', 'wl5'))
        x, y = P(1.5, .45, 3); pole(s, x+3, y+1, cx+10, cy+1, 2.6, ('ta0', 'ta1', 'pa1'), 'ws1')
    for a, b, p, q in ((-11, -3, 4, 3.2), (-4, -7, 4, 3.2), (5, -7, 4.2, 3.2), (11.5, -3, 3.8, 3)): AG.pebble(s, cx+a, cy+b, p, q, 1)
    X, Y = s.X, s.Y; t = np.clip((cy-Y)/H, 0, 1); w = 10.5-2.5*t; x = (X-cx)/w; z = cy+4.6*np.sqrt(np.clip(1-x*x, 0, 1))-Y; m = (np.abs(x) <= 1) & (z >= 0) & (z <= H); L = .8*x+.05*np.sin(X*1.7+Y); c = np.where(L < -.4, C['ws2'], np.where(L < .1, C['ta0'], np.where(L < .6, C['ta1'], C['ta2']))); c = np.where(hsh(X//4, Y//3, 3) % 7 == 0, C['ws3'], c); c = np.where((z > H-6) & (hsh(X//2, 0, 5) % 3 == 0), C['ln3'], c); s.a[m] = c[m]
    s.fill(s.disc(cx, cy-H, 8.2, 3.7), 'pa1'); s.fill(s.disc(cx, cy-H, 6, 2.5), 'or4' if 'hot' in state else 'ln1'); s.fill(s.disc(cx, cy-H+.8, 4.2, 1.4), 'wh3' if 'hot' in state else 'ln0')
    for a, b, p, q in ((-12, 3.5, 4.2, 3.4), (-5, 7, 4.4, 3.4), (4, 7.4, 4.2, 3.4), (11, 4, 4, 3.2)): AG.pebble(s, cx+a, cy+b, p, q, 0)
    o = s.outline()
    if 'hot' in state: flame(o, cx, cy-H, 10 if state == 'hot' else 13, 7, 5 if state == 'hot' else 9)
    return o.trim()
def beam():
    """one squared chestnut trunk, too heavy for a basket"""
    s = Iso(80, 60, 14, 36); s.box(0, 0, .42, 2.1, 0, 7, 'wl5', lambda u, v, z: np.where(np.abs(u-.21)+np.abs(z-3.5)/16 < .12, C['wl2'], np.where(np.abs(u-.21)+np.abs(z-3.5)/16 < .2, C['wl5'], C['wl4'])), lambda u, v, z: np.where(hsh(np.floor(v*4), np.floor(z/2), 3) % 4 == 0, C['ws2'], C['ws3']), hi='wl5', occ=False); s.lines(); o = s.outline().trim(); o.ox += 13; o.oy += 7; return o
HEARTHBOX = (1.36, 1., 1.28, .5)                                              # where the fireplace stands: its corner and its size
def hearth_box(a, b, u, v):
    """the fireplace alone: what differs between the room without it and with it. Its anchor is its own left corner"""
    assert (a.w, a.h, a.ox, a.oy) == (b.w, b.h, b.ox, b.oy); q = Spr(b.w, b.h, b.ox-round(14*u+12*v), b.oy-round(8*(v-u))); m = a.a != b.a; q.a[m] = b.a[m]; return q
def everything():
    P = {}
    for st in ('1', '1w'): P['cabin'+st] = cabin(st)
    for st in ('2', '2r', '3'):
        for ch in ('', 'h', 'c'): P['cabin'+st+ch] = cabin(st, ch)
    P['cabin3c_lit'] = cabin('3', 'c', True); P['cabin_in'] = inside(); P['cabin_inh'] = inside('h'); P['cabin_inc'] = inside('c'); P.update({'cabin_inf%d' % i: inside('c', i) for i in range(3)}); P['cabin_front'] = front(); P['hearth_box'] = hearth_box(P['cabin_in'], P['cabin_inc'], HEARTHBOX[0], HEARTHBOX[1])
    for n in range(1, 7): P['d_cedar_log%d' % n] = AG.pile(n, 3.4, ('or1', 'rs3', 'rs1', 'ln3'), AG.CUT)
    P['d_beam'] = beam()
    P['site_cabin_base'] = site(U, V); P['sh_b_cabin_base'] = AH.shadow(U, V, 62)
    P.update(plank_bed=plank_bed(), plank_bed_on=plank_bed(True), table=table(), bench=bench(), chest=chest(), mound=mound(), mound_on=mound('on'), mound_open=mound('open'), kiln=kiln(), kiln_hot=kiln(True), bowl_furnace=furnace('bare'), bowl_furnace_b=furnace(), bowl_furnace_hot0=furnace('hot'), bowl_furnace_hot1=furnace('hot2'), site_kiln=site(1.7, 1.5))
    P.update(sh_b_mound=AH.shadow(1.8, 1.7, 20), sh_b_kiln=AH.shadow(1.7, 1.5, 36)); P.update(icons()); P['c_chestnut'] = AG.stump(AG.OAKB, AG.CUT, 12, 8); P['c_cedar'] = AG.stump(AG.PINEB, AG.CUT, 11, 8); return P
G = dict(AH.G, j='rs1', J='rs3', i='rs4', z='ws1', Z='ta0', m='te1', M='te2', q='sa1' if 'sa1' in C else 'gr5', a='sl2', A='sl4')
I = dict(
 green_ore=['...xxxx...', '..xsMMsx..', '.xsMMmssx.', 'xssmmsMMsx', 'xMsssMMmsx', 'xMmssmmssx', '.xmssssMx.', '..xxxxxx..'],
 charcoal=['....xx....', '..xxqqx...', '.xKKxqKxx.', 'xKkKKxkKqx', 'xkKxxKKkKx', '.xKkKqxKx.', '..xxKKkx..', '....xxx...'],
 mud_brick=['...ooooo..', '..oPPPPor.', '.oPPPPorr.', 'oooooorrr.', 'orrorrrr..', 'orrorrr...', 'orrrrr....', 'rrrrr.....'],
 crucible=['..TTTTTT..', '.TxKKKKxs.', '.TTxxxxSs.', '.TSSSSSSs.', '..TSSSSs..', '..TSSSSs..', '...TSSs...', '...ssss...'],
 bellows=['..H....H..', '..HH..HH..', '...h...h..', '..GGG.GGG.', '..GgG.GgG.', '..nnn.nnn.', '..GgG.GgG.', '..GgG.GgGt', '..nnn.nnnT', '..GgG.GgGt'],
 ladder=['.G....G...', '.G....g...', '.GnnnnG...', '..G....G..', '..g....G..', '..GnnnnG..', '..G....g..', '...G....G.', '...GnnnnG.', '...g....G.', '...G....G.'],
 copper=['..........', '....ii....', '..iiWiiJ..', '.iWiiiiJJ.', 'iiiiiiJJJj', '.JJJJJJJj.', '..jjjjjj..'],
 copper_axe=['.iiJ...hH.', 'iWiiJJhHd.', 'iiiiJhHd..', 'iiiJhHJ...', '.iJhHjj...', '..hHd.....', '.hHd......', 'hHd.......', 'Hd........'],
 copper_wedge=['...iiii...', '..iWiiJ...', '..iiiJJ...', '..iiiJj...', '...iiJj...', '...iiJ....', '...iJj....', '....Jj....', '....J.....'],
 copper_chisel=['.......iW.', '......iiJ.', '.....iJj..', '....hJj...', '...hHd....', '..hHd.....', '.hHd......', 'hHd.......', 'dd........'],
 plank=['.......hHH', '.....hHHyd', '...hHHyHd.', '.hHHyHHd..', 'hHyHHHd...', 'HHHHd.....', 'dHHd......', '.dd.......'],
 beam=['......hhH.', '....hhHHHd', '..hhHHHHHd', '.yyHHHHHd.', 'yHHyHHHd..', 'yHhyHHd...', 'yHHyHd....', '.yyyd.....'],
 cedar_log=['......jjJ.', '....jjJJJj', '..jjJJJJj.', '.yyJJJJj..', 'yiiyJJj...', 'yiiyJj....', '.yyj......'],
 mound=['....w.....', '...w..w...', '....zz....', '..zzZnzz..', '.zZnzzzGz.', '.zzzGzznz.', 'zznzzzzzzz', 'zKzzKzzKzz'],
 kiln=['...oooo...', '..okkkko..', '..JiJJiJ..', '..iJJiJJ..', '.JJiJJiJj.', '.iJkkkJJj.', '.JikOkiJj.', '.JJkykJJj.', '..jjjjjj..'],
 bowl_furnace=['...yOy....', '..oOyOo.G.', '..PkkkPrG.', '..oPPPor.G', '..oPPorrtG', '.TsooorsTT', 'TSsSTsSTsS', '.ssSSsSSs.'],
 cabin_base=['....sTTs..', '..sTTSSTTs', 'sTTs..sTSs', 'TSs..sTTs.', 'sTTssTSs..', '.sSTTSs...', '...sss....'],
 cabin_walls=['....hHHHh.', '..hHHHHHHh', 'yHhddddhHy', 'hHHHhhHHHh', 'yHddddddHy', 'hHHHHHHHHh', 'yHdddddddy', 'hHHHHHHHHh'],
 cabin_roof=['....yP....', '...yPPo...', '..yPoPPo..', '.yPPoPoPo.', 'yPoPPPoPPo', 'ooooooooro', '.hHd..hHd.', '.hHd..hHd.'],
 fireplace=['..sTTTTs..', '..TSsSTS..', '..sTTSsT..', '.hHHHHHHh.', '.TSxxxxTS.', '.sxxOyxxs.', '.TxOyOOxT.', '.SxHHHHxS.'],
 plank_bed=['H.........', 'HH.....hh.', 'HCCPP...H.', 'HCCCPPPP..', 'HPPPPPPPPH', '.HHPPPPPPH', '.H.HHHPPHH', '.H....HHHH', '.......H.H'],
 chest=['..hhhhhhh.', '.hyyyyyyHh', 'hHHHHHHHHd', 'dddddddddd', 'HHhHOHhHHd', 'HHhHkHhHHd', 'dddddddddd', 'HHhHHHhHHd', 'dddddddddd'],
 table=['..hhhhhhhh', '.hyyyyyyHd', 'hHHHHHHHdd', 'dddddddd.d', '.H.d..H..d', '.H....H..d', '.H....H...', '.H....H...'])
def icons(): return AH.icons(I, G)
if __name__ == '__main__':
    import sys; AH.sheet(everything(), sys.argv[1], 560, 2)
