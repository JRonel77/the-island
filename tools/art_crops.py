"""The four crops, drawn by hand from how the real plants look. One bed is one tile with two rows; its left corner is the anchor.
Barley: a fringe of thin blades, then tufts, then gold ears that hang over and drag long hairs.
Onion: a thread bent like a hook, then round hollow leaves, then a bulb half out of the soil with its leaves fallen over. That is how a farmer knows it is ready.
Peas: round leaves in pairs beside a stick, then vines with white flowers, then fat hanging pods.
Radish: two notched leaves on a red stem, then a rosette, then a red shoulder above the soil.
Two big plants a row, not three small ones: in a whole field each must still stand alone, with soil between."""
import numpy as np
from sprite import *
K = dict(d='pl0', g='gr0', G='gr2', L='gr3', H='gr5', o='lf1', O='lf3', y='pl3',          # leaves: dark, mid, lit, bright
         s='ws3', S='wl2', T='wl4',                                                       # sticks
         r='rp0', R='rp1', P='rp3', w='wh1', W='wh3', k='ln1',                            # radish
         b='bk0', B='or1', N='pa1', M='pa2', t='ta1', u='ta2', p='pa1',                   # onion skin, dry leaves
         a='wl2', A='wl4', e='or3', E='or5', Y='sa0', c='wl3', q='te0')                   # barley
RADISH = {
 1: ((['gL...Lg', '.GLrLG.', 'gG.r.Lg', '...r...'], 3),
     (['.gL.Lg.', 'GG.r.GL', '.GLrLG.', '...r...'], 3)),
 2: ((['....GL...', '.gG.GLG..', 'gGLgGgGL.', 'dgGLgGLGg', '.ddgGgGd.', '...drPd..', '....R....'], 4),
     (['...gL....', '..gGLg.GL', '.GL.GgGLG', 'gGLgGgGgd', '.dgGgGd..', '...dRr...', '....R....'], 4)),
 3: ((['..GL...gL..', '.gGGL.gGGL.', '.dGgGLGLGG.', '.gGLdGGGgL.', '..dGGdGLGd.', '...gGdGGd..', '....gRGd...', '...RRPPP...', '..rRRRPWP..', '..rRRRPPP..', '...rRRRP...', '....wWw....'], 5),
     (['...gL..GL..', '..gGGLgGGL.', '.gGLGdGGLG.', '.dGGgLGgGg.', '..gGLGGdLd.', '...dGGdG...', '....dGRg...', '...RRPPP...', '..rRRPWPP..', '..rRRRPPP..', '...rRRRP...', '....wWw....'], 5)),
}
ONION = {
 1: ((['.gL....', 'g..L...', 'g..k.gL', 'g...g.k', 'd...g..', '....d..'], 2),
     (['....gL.', '.gLg..L', 'g..g..k', 'g.kg...', 'd..d...'], 2)),
 2: ((['.g......L.', '.gG..G..L.', '..G..L.GL.', '..gG.L.G.L', 'g..G.LgGGL', '.g.gGLGgL.', '..ggGLGG..', '...dGLGg..', '...dwWw...', '....wW....'], 5),
     (['.....L....', '.g...L..G.', '.gG.GL..L.', '..G.GL.GL.', '..gGGLgG.G', 'L..gGLGgL.', '.gGgGLGG..', '...dGLg...', '...dwWw...', '....wW....'], 5)),
 3: ((['.....uu.....', '...ttGGu....', '..u.dtGu.u..', '.t...BG.p...', '.t...BM.....', 't...BNMB....', '...BBNMNB...', '..bBNNMMNB..', '..bBNNMNNB..', '..bBBNNNBB..', '...bBNNBB...', '....bbBb....', '.....w.w....'], 6),
     (['....uup.....', '...uGGuu....', '..t.tGGd.u..', '.u...GB...t.', 'u....BM...t.', '....BNMB....', '...BBNMNB...', '..bBBNMMNB..', '..bBNNMNNB..', '..bBNNNNBB..', '...bBBNNB...', '....bBbb....', '....w.w.....'], 6)),
}
PEAS = {
 1: ((['..S....', '..T....', '..S....', '..S..gL', '.LS.gGL', 'gGS..d.', 'dgS.dd.', '..Sdd..', '..sd...'], 2),
     (['..T....', '..S....', '..S.gL.', '..T.GGL', '..S..d.', 'gLS.d..', '.GGdd..', '..sd...'], 2)),
 2: ((['.....T.....', '.....S.....', '....SS.....', '.....S.....', '.....TL....', '....gSG....', '....dSGL...', '...gGSg....', '..gGWWSL...', '..dgGWgGL..', '..gGGdSgL..', '.gGLgGSGGL.', '.dGgdWWgGd.', '.gGLGgWGLg.', '..dgd.Sdgd.', '......s....'], 5),
     (['.....S.....', '.....T.....', '.....SS....', '.....S.....', '....LS.....', '....GSg....', '...gGSGL...', '...dgSGg...', '..gGLSgGL..', '..gGgWWgd..', '.dgGGgWGL..', '.gGLdSgGGL.', '.gGWWGLgGd.', '.dgGWgSGLg.', '..dgd.Sdd..', '......s....'], 5)),
 3: ((['.....T.....', '.....S.....', '....gGg....', '...gGgHo...', '...dgdHHd..', '..gGgdLHd..', '..HdggdHg..', '.dHHdgGdgg.', '.gLHdGggGd.', '.dgHdgdHgg.', 'gGgdgGdHHd.', 'dgHogggLHdg', 'gdHHdGgdHdG', 'ggLHdggGdgd', '.dgHdgd.gd.', '..d.d.S.d..', '......s....'], 5),
     (['.....S.....', '.....T.....', '....gGg....', '..gHogGg...', '..dHHdgd...', '..gLHdGgg..', '..ggHdgHd..', '.gGdggdHHd.', '.dggGgdLHd.', '.gHdgGgdHg.', 'ggHHdgGggd.', 'dgLHdgdHgGg', 'gGgHdGdHHdg', 'dgggGgdLHdd', '.dgdgdg.Hd.', '..d...S.d..', '......s....'], 5)),
}
BARLEY = {   # a whole tuft is one piece; the ears hang over to both sides
 2: ((['L......L.', '.g.L..G..', '.gG.L.G.L', 'L.gGL.GG.', '.g.gLGg..', '.ggGGLG.L', '..dgGGgG.', '..dgGLg..', '...dgGd..'], 4),
     (['..L......', '...G.L..L', 'L..G.L.G.', '.g.gGLGG.', '..g.GLg.L', 'L.ggGGLG.', '.ggdGGgg.', '..dgGLd..', '...dgd...'], 4)),
 3: ((['...EY......', '.eEEe..EY..', 'eEYca.EEYe.', 'Y.eEa.cEcE.', 'Y.Y.caAY.YY', '.Y..aAa.Y..', '....aAc....', '....cAa....', '.....aAc...', '.....cAa...', '.....aAd...', '.....d.d...'], 5),
     (['.....EY....', '....EEYe...', '.YE.cEeYY..', 'eEEcaA.E.Y.', 'Y.eAcaA.Y..', '.Y..AaA....', '....AcAa...', '....aAc....', '....dAc....', '....d.d....'], 5),
     (['......EY...', '.....eEYe..', '...E.cEcE..', '..eEYaA.YE.', '.eEcEca..Y.', '.Y.Y.aA.Y..', 'Y..Y.cAa...', '.....aAa...', '....aAc....', '....cAa....', '....aAa....', '....dAc....', '....d.d....'], 5)),
}
ROOT_PLANTS = dict(radish=RADISH, onion=ONION, peas=PEAS)
def cut(q):
    """one drawing out of its rows; its foot is the anchor"""
    rows, ax = q; s = Spr(max(map(len, rows)), len(rows), ax, len(rows)-1)
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch in K: s.a[y, x] = C[K[ch]]
    return s
def rim(s, c='pl0'):
    """a dark edge only where the light does not come from: left of the plant and under it. Thin leaves stay thin, and two plants never melt into one"""
    t = Spr(s.w+2, s.h+2, s.ox+1, s.oy+1); t.a[1:-1, 1:-1] = s.a; m = t.a >= 0; e = np.zeros_like(m); e[:, :-1] |= m[:, 1:]; e[1:] |= m[:-1]; t.a[e & ~m] = C[c]; return t
SEED = dict(barley=[(.10+.115*i, 'pa2' if i % 2 else 'or4') for i in range(8)], onion=[(.12+.15*i, 'ln0') for i in range(6)], peas=[(.2, 'gr3'), (.48, 'gr4'), (.76, 'gr3')], radish=[(.16+.17*i, 'rp2') for i in range(5)])
def seeds(k, r):
    """the open furrow on the day of sowing. Pea sticks stand from the start"""
    s = Spr(64, 60, 16, 44); v = (.27, .77)[r]
    for i in range(0, 26): x, y = s.P(.04+i*.036, v); s.px(round(x), round(y)+1, 'ln1')
    for u, c in SEED[k]:
        x, y = s.P(u, v); s.px(round(x), round(y), c)
        if k == 'peas': s.px(round(x)+1, round(y), 'gr5'); s.px(round(x), round(y)+1, 'pl1'); s.px(round(x)+1, round(y)+1, 'pl2')
    if k == 'peas':
        for n, u in enumerate((.3, .8)):
            x, y = s.P(u, v); [s.px(round(x), round(y)-j, 'T' and ('wl4' if (j+n) % 4 == 1 else 'wl2')) for j in range(9+n+r)]; s.px(round(x)+1, round(y)-6-n, 'wl3'); s.px(round(x)-1, round(y)-4-r, 'ws3')
    return s
def row(k, st, r):
    s = Spr(64, 60, 16, 44); v = (.27, .77)[r]
    if st == 0: return seeds(k, r).trim()
    if k == 'barley' and st == 1:
        for i in range(9):
            x, y = s.P(.95-i*.11, v); h = (4, 6, 5, 3, 6, 4, 5, 6, 4)[(i+r*4) % 9]; x, y = round(x), round(y)
            for j in range(h): s.px(x+(1 if j == h-1 and i % 2 else 0), y-j, 'pl0' if j == 0 else 'gr2' if j < h-2 else 'gr4')
        return s.trim()
    if k == 'barley': L = [(u, n) for n, u in enumerate((.84, .5, .16))]; D = BARLEY[st]
    else: L = [(u, n) for n, u in enumerate((.76, .26))]; D = ROOT_PLANTS[k][st]
    for u, n in L:
        q = cut(D[(n+r) % len(D)]); x, y = s.P(u, v); x, y = round(x), round(y)+(1 if k != 'barley' else 0)
        s.blit(q if st == 1 else rim(q, 'wl0' if k == 'barley' and st == 3 else 'pl0'), x, y)
    return s.trim()
def withered(r):
    """a killed plant keeps its stalk: brown, bent over, lying on the soil"""
    s = Spr(64, 60, 16, 44)
    for n, u in enumerate((.76, .26)):
        q = ((['...tt....', '..t..t...', '.t.t..tu.', 't..tt..t.', '....bt.t.', '....bu...'], 4), (['....tu...', '.tt...t..', 't..tt..t.', 't...bt..t', '....b....'], 4))[(n+r) % 2]; x, y = s.P(u, (.27, .77)[r]); s.blit(rim(cut(q), 'ln1'), round(x), round(y)+1)
    return s.trim()
def grass(side):
    """grass creeping over one side of a bed: short, so that the back row of sprouts still stands on soil"""
    from art_farm import tile_uv
    s = tile_uv(4)[0]; rng = np.random.default_rng(dict(vb=11, ub=12, uf=13, vf=14)[side]); a, b = dict(vb=((0, 0), (1, 0)), ub=((1, 0), (1, 1)), uf=((0, 0), (0, 1)), vf=((0, 1), (1, 1)))[side]; (x0, y0), (x1, y1) = s.P(*a), s.P(*b); n = int(x1-x0)
    for i in range(n):
        X = x0+i; Y = y0+(y1-y0)*(i+.5)/n; L = int(rng.choice((0, 0, 1, 1, 2)))
        if side in ('vb', 'ub'):
            for j in range(-1, L+1): s.px(X, Y+j, 'gr3' if j == L and L else 'gr2')
            s.px(X, Y+L+1, 'ln1')
        else:
            s.px(X, Y, 'wl0' if side == 'vf' else 'ws0'); s.px(X, Y+1, 'gr2')
            if L: s.px(X, Y, 'gr3' if L > 1 else 'gr2')
            if L > 1: s.px(X, Y-1, 'gr3')
    return s.trim()
def everything(): P = {'cr_%s%d_%d' % (k, st, r): row(k, st, r) for k in ('radish', 'peas', 'barley', 'onion') for st in range(4) for r in range(2)}; P.update({'cr_dead_%d' % r: withered(r) for r in range(2)}); return P
