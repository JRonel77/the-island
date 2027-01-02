"""What gathers around a home that is lived in: a stack of firewood, the old stone axe in the chopping block, a string of onions, a basket with food, moss.
All of it stands for something you own, see island/src/around.js. R: along a wall that faces the light, L: along one in half shade."""
import numpy as np
from sprite import *; from iso import hsh
def stack(face, n, rows, D=.36, seed=3):
    """round wood laid in rows against a wall, n in the lowest row, each row in the hollows of the one below. What you see are the ends, and the bark of the outer ones"""
    s = Spr(90, 90, 45, 60); g = np.random.default_rng(seed); k = 8/14 if face == 'R' else -8/12; back = (-12, -8) if face == 'R' else (14, -8); X, Y = s.X-45, s.Y-60; P_, Z = X, -Y-X*k
    END, RIM, MID = (('wl5', 'pa2', 'wl5', 'pa1'), 'wl1', 'wl3') if face == 'R' else (('wl3', 'wl4', 'wl3', 'wl2'), 'ws2', 'ws3')
    BARK = ('wl2', 'wl1', 'ln3') if face == 'R' else ('wl1', 'ws2', 'ln2')
    for j in range(rows):
        for i in (range(n-j % 2)[::-1] if face == 'R' else range(n-j % 2)):
            r = 2.45+.3*g.random(); p, z = i*4.9+j % 2*2.45+2.5+g.uniform(-.25, .25), j*4.1+2.3; T = np.arange(1, 0, -.06)
            for t in T:
                a, b = P_-back[0]*D*t, Z+(back[1]+back[0]*k)*D*t; m = (a-p)**2+(b-z)**2 <= r*r; h = b-z; s.a[m] = np.where(h[m] > r*.45, C[BARK[0]], np.where(h[m] > -r*.3, C[BARK[1]], C[BARK[2]]))
            d = np.hypot(P_-p, Z-z); s.a[d <= r] = C[RIM]; s.a[d <= r-.75] = C[END[int(g.integers(0, 4))]]; s.a[d <= .6] = C[MID]
            e = (d > r) & (d <= r+.8) & (s.a >= 0) & (Z < z+1.); s.a[e] = C['ln3' if face == 'R' else 'ln2']
    return s.outline().trim()
K = dict(b='ln3', h='sl0', i='rl1', H='rl2', j='rl3', l='wh1', d='ws3', D='ws2', g='gr1', G='gr3', e='lf1', f='lf2', F='lf4', o='or1', O='or3', y='or5', n='ws2', N='wl1', q='wl3', r='rp1', R='rp2', p='rp3', w='wh3', s='sk1', S='sk2', T='sg1', t='ta1', u='ta2', a='or4', A='pa2', m='lf1', M='gr0', x='gr2', c='gr4')
FILL = dict(onion=('.oOyOoOy.', 'oOyoOOyoO'), chestnut=('.nNqnNnN.', 'nNnNqnNnN'), peas=('.eGFeGFe.', 'eFeGFeFGe'), radish=('.rRwrRgr.', 'rRrRwRrRr'), barley=('.uAuyAuA.', 'uAyuAuyAu'), fish=('.sSTsSTs.', 'sSTSsSTSs'))
def basket(kind):
    """a willow basket, full"""
    return ascii_spr(['..'+FILL[kind][0]+'..', '.'+FILL[kind][1][0]+FILL[kind][1]+FILL[kind][1][-1]+'.', 'hiHjHjHjlHlHh', 'hHiHiHjHjHjli', '.iHiHjHiHjHj.', '.hHiHiHjHiHi.', '..HiHiHiHjH..', '..hhihihihi..'], K, 6, 7).outline().trim()
def onions():
    """a plait of onions, hung up by their dry leaves"""
    return ascii_spr(['...u....', '..tuA...', '...tu...', '..ouyO..', '.oOyoOy.', '.ooOyoO.', '..oOyO..', '.oOyoOy.', '.ooOooO.', '..oOyO..', '.oOyoOy.', '..oO.oO.', '...oOy..', '...ooO..'], K, 4, 13).outline().trim()
def block(flip=False):
    """a chopping block with the old stone axe in it, a few chips around"""
    s = Spr(40, 40, 18, 30); cx, cy = 18, 29
    for y in range(7): s.fill(s.disc(cx, cy-y, 6.6, 3.4), 'wl1'); 
    X, Y = s.X, s.Y; m = s.a >= 0; s.a[m] = np.where(X[m] < cx-3, C['ws2'], np.where(X[m] > cx+3, C['wl2'], C['wl1'])); s.a[m & (hsh(X.astype(int), 0, 5) % 4 == 0)] = C['ln3']
    s.fill(s.disc(cx, cy-7, 6.4, 3.2), 'wl3'); s.fill(s.disc(cx+.3, cy-7.2, 5.2, 2.5), 'wl5'); s.fill(s.disc(cx, cy-7, 2.6, 1.2), 'wl4'); [s.px(cx+a, cy+b_, c) for a, b_, c in ((-9, 2, 'wl5'), (-8, 2, 'wl4'), (8, 3, 'wl5'), (10, 0, 'pa2'), (3, 5, 'wl4'), (-4, 5, 'wl5'))]
    t = ascii_spr(['..........hm', '.........hm.', '........hm..', '.......hm...', '......hm....', '..ds.hm.....', '.dscbm......', 'dsSSc.......', 'sSSW........', '.SW.........'], dict(d='sk0', s='sk1', S='sk2', W='wh0', c='wh1', b='rl1', h='wl4', m='wl2'), 1, 9)
    o = s.outline(); o.blit(t.outline(), cx-1, cy-7); return o.trim()
MOSS = dict(stone=(['.xM.....', 'MxMMx...', '.mMMxMM.', '...mMMMx', '.....mM.'], ['..M...', '.MxM..', 'mMMxM.', '..mMM.']),
 roof=(['..xMx.......', '.MxcMxM.....', 'mMMxMxMMx...', 'mmMMMxMcMxM.', '.mmMMMxMMMxM', '...mmMMMxMMM', '.....mmMMM..'], ['..xM....', '.MxcMx..', 'mMMxMMM.', '.mmMMxMx', '...mmMM.'], ['.xM..', 'MxMMx', 'mMMM.', '.mm..']))
def moss(rows, face):
    """a cushion of moss on a slanting line: down to the right on the shaded side, up to the right on the other"""
    if face == 'R': rows = [r[::-1] for r in rows]
    k = dict(m='pl0', M='lf1', x='lf2', c='lf3') if face == 'L' else dict(m='lf1', M='lf2', x='lf3', c='lf4'); q = ascii_spr(rows, k, len(rows[0])//2, len(rows)//2); return q.trim()
def everything():
    P = {}
    for f in 'RL':
        for i, q in ((1, (3, 1)), (2, (3, 3)), (3, (3, 4))): P['home_wood%d_%s' % (i, f)] = stack(f, *q)
        for n, L in MOSS.items():
            for i, r in enumerate(L, 1): P['home_moss_%s%d_%s' % (n, i, f)] = moss(r, f)
    P.update({'home_basket_'+k: basket(k) for k in FILL}); P.update(home_onions=onions(), home_block=block()); return P
