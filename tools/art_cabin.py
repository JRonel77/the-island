"""The shop: a log cabin in two volumes. Tiles for u,v; px for z."""
import numpy as np
from sprite import *; from iso import *
# main volume
U1, V, UC, R_, K = 3.75, 4.1, 1.875, 113., 17.      # right wall, front wall, ridge line, ridge height, pitch in px per tile
WU, WV0, WV1, WC, WR, WK = -2.45, -.35, 4.1, 2.35, 99.2, 16.2     # cross gable on the left: wall line, back, front, ridge line, ridge height, pitch
VB, KB, EB = -.35, 13., .4                       # back of the house, lower pitch of the long rear slope, its overhang. Rear slope and cross gable rest on ONE side wall at WU
VO = VB-.35
DK, DZ, OV = 5.5, 6, .5                          # deck front, deck height, roof overhang
zmain = lambda u: np.where(u < 0, R_-K*UC+KB*u, R_-K*np.abs(u-UC)); WB = 14.9; Z0, Z1 = 52., 58.5   # attic floor: ONE beam at this height runs along the side wall and right across the front; both roofs stand on it
zwing = lambda v: WR-np.where(v < WC, WB*(WC-v), WK*(v-WC))   # back side runs longer and lower, down to the far corner
SAG = lambda v: -.6*np.sin(np.pi*np.clip((v+.5)/(V+1), 0, 1))
W_ = [7,6,7,7,6,8,6,7,7,6,7,8,6,7,7,6,7,7]; ED = np.concatenate([[0], np.cumsum(W_)])
LOGL = ['ln2','ws1','wl0','wl0','wl1','wl2']; LOGS = ['ln2','ws0','ws1','ws1','ws2','ws3']
def pal(n): return np.array([C[t] for t in n])
def logs(p, z, lit=True, seed=0):
    """stack of round logs. p: px along the log. returns colour, log index"""
    z2 = z+.55*np.sin(p/11.+seed); i = np.clip(np.searchsorted(ED, z2, 'right')-1, 0, len(W_)-1); n = np.take(W_, i); r = z2-ED[i]; q = np.where(r < 1, 0, np.clip(1+np.floor((r-1)/(n-1)*5), 1, 5)).astype(int)
    c = pal(LOGL if lit else LOGS)[q]; g = hsh(np.floor(p/5), i, seed+1); g2 = hsh(np.floor(p/3), i*9+q, seed+2)
    c = np.where((q == 5) & (g % 5 == 0), C['wl4' if lit else 'ws4'], c); c = np.where((q == 5) & (g % 5 > 2), C['wl1' if lit else 'ws2'], c)
    c = np.where((q == 4) & (g2 % 7 == 0), C['wl0' if lit else 'ws1'], c); c = np.where((q == 3) & (g2 % 8 == 0), C['ln3' if lit else 'ws0'], c); c = np.where((q == 2) & (g2 % 9 == 0), C['ln3' if lit else 'ln2'], c)
    kn = (hsh(i, 3, seed) % 48)+7+44*(hsh(i, 5, seed) % 2); d = ((p-kn)/2.2)**2+((r-n*.55)/1.6)**2; k = hsh(i, 9, seed) % 3 == 0
    c = np.where(k & (d < 1), C['wl0' if lit else 'ws0'], c); c = np.where(k & (d < .25), C['ln3' if lit else 'ln2'], c); return c, i
def tiles(d, p, cream, seed, hh=7.2, ww=9.):
    """thick shakes. d: px down the slope, p: px along. each course has a shadow line above, body, bright lip, butt end, dark gap"""
    d = d+.5*np.sin(p/13.+seed); cr = np.floor(d/hh).astype(int); jx = (hsh(cr, 1, seed) % 100)/100*ww; b = p+jx; w = ww*(.86+.28*((hsh(cr, 2, seed) % 10)/10)); t = np.floor(b/w).astype(int); h = hsh(t, cr, seed); x = b-t*w
    y = d-cr*hh+((h % 3)-1)*.3; c = pal(['rl2','rl3','rl2','rl2','rl3','rl1'] if cream else ['rs3','rs3','rs2','rs3','rs2','rs3'])[h % 6]
    s4 = hsh(np.floor(p/2), np.floor(d), seed) % 13; c = np.where(s4 == 0, C['rl1' if cream else 'rs2'], np.where(s4 == 1, C['rl3' if cream else 'rs4'], c))
    c = np.where((y < 1.1), C['rl1' if cream else 'rs2'], c); c = np.where((y >= hh-3.1), pal(['rl4','rl3','rl4'] if cream else ['rs4','rs3','rs4'])[h % 3], c); c = np.where((y >= hh-2.1), C['rl0' if cream else 'rs1'], c)
    c = np.where((x < 1) & (y < hh-1.1), pal(['ta1','ws4','ta0'] if cream else ['rs0','rs1','rs0'])[h % 3], c); c = np.where((y >= hh-1.35), pal(['ln3','ln3','ws0'] if cream else ['ln1','ln1','ln1'])[h % 3], c); return c
def stones(a, b, lit, seed, cell=6.):
    """fieldstone: rounded stones, light top edge, dark mortar"""
    J = np.random.default_rng(seed).uniform(.2, .8, (64, 64, 2)); gx, gy = np.floor(a/cell).astype(int), np.floor(b/cell).astype(int); D = []; I = []; T = []
    for dx in (-1,0,1):
        for dy in (-1,0,1): i, j = (gx+dx) % 64, (gy+dy) % 64; cx, cy = (gx+dx+J[i,j,0])*cell, (gy+dy+J[i,j,1])*cell; D.append(np.sqrt(((a-cx)*.85)**2+((b-cy)*1.12)**2)); I.append(i*64+j); T.append(b-cy)
    D, I, T = map(np.array, (D, I, T)); o = np.argsort(D, 0); d0, d1 = np.take_along_axis(D, o[:1], 0)[0], np.take_along_axis(D, o[1:2], 0)[0]; i = np.take_along_axis(I, o[:1], 0)[0]; t = np.take_along_axis(T, o[:1], 0)[0]; h = hsh(i, 0, seed)
    c = pal(['sl2','sl3','sl1','sl3','sl2'] if lit else ['ss1','ws2','ss2','ss1','ws1'])[h % 5]; c = np.where(t > 1.3, pal(['sl4','sl3','sl2','sl4','sl3'] if lit else ['ss2','ws3','ws4','ss2','ws2'])[h % 5], c); c = np.where(t < -1.6, pal(['sl1','sl1','sl0','sl2','sl1'] if lit else ['ss0','ws1','ss1','ss0','ws0'])[h % 5], c)
    return np.where(d1-d0 < 1.05, C['ln3' if lit else 'ln1'], c)
def rake(s, kind, c, line, lo, hi, cream, T, foot=-99., tip=None):
    """heavy roof edge on a gable: fat tile ends, dark gap, thick beam. line(a) = roof height along the wall axis a"""
    lit = kind == 'R'; foot_from = -9 if lit else V
    def parts(u, v, z): a = u if kind == 'R' else v; p = a*(14 if kind == 'R' else 12); t = np.floor(p/4.6); x = p-t*4.6; return a, line(a)+1.6-z-.9*(np.abs(x-2.3) > 1.5), t, x
    def tex(u, v, z):
        a, d, t, x = parts(u, v, z); h = hsh(t, 0, 7); A = pal(['rl4','rl3','rl4','rl2']) if lit else pal(['rs3','rs4','rs3','rs2']); B = pal(['rl2','rl1','rl2','rl1']) if lit else pal(['rs2','rs2','rs1','rs1'])
        o = np.where(d < 2.4, A[h % 4], B[h % 4]); o = np.where((x < 1) & (d > .8), C['ln5' if lit else 'ln1'], o); o = np.where(d > 4.6, C['ln3' if lit else 'ln2'], o); bm = ('wl4','wl2','wl1','wl0') if lit else ('ws4','ws3','ws2','ws1'); n = T-5.6
        for i, k in enumerate(bm): o = np.where(d > 5.6+n*(0, .2, .5, .8)[i], C[k], o)
        return np.where((d > 7) & (d < T-1) & (hsh(np.floor(a*4), np.floor(d), 3) % 6 == 0), C[bm[2]], o)
    def mask(u, v, z):
        a, d, t, x = parts(u, v, z); m = (a >= lo+(0 if lit else .036*d+.1*(d < 1.2)+.1*(d > T-1.6))) & (d >= 0)   # far end rounded, cut square to the slope
        if tip is None: return m & (a <= hi) & (d <= T) & (z >= np.where(a > foot_from, foot, -99.))
        k = np.clip((a-tip)/(hi-tip), 0, 1); th = T-4.5*k; end = hi-.033*d-.09*(d < 1.2)-.09*(d > th-1.6); return m & (a <= end) & (d <= th) & ((z >= foot) | (a > tip))
    s.put(kind, c, mask, tex)
def eave(s, kind, c, z0, lo, hi, cream, T=8.):
    """blunt eave: row of tile butts over a beam, seen from the front"""
    lit = kind == 'R'; f = 14 if lit else 12
    def tex(u, v, z):
        p = (u if lit else v)*f; t = np.floor(p/8.3); x = p-t*8.3; d = z0-z; h = hsh(t, 1, 3); o = np.where(d < 1.2, pal(['rl4','rl3'] if cream else ['rs4','rs3'])[h % 2], pal(['rl2','rl1','rl2'] if cream else ['rs2','rs1','rs2'])[h % 3]); o = np.where(x < 1, C['ln5' if cream else 'ln1'], o); e = 3.6+(h % 3)*.5
        o = np.where(d > e, C['ln2'], o); return np.where(d > e+1, np.where(d < e+2.2, C['wl2' if lit else 'ws3'], C['wl0' if lit else 'ws1']), o)
    s.put(kind, c, lambda u, v, z: ((u if lit else v) >= lo) & ((u if lit else v) <= hi) & (z <= z0) & (z >= z0-T), tex)
def window(s, kind, c, a0, a1, z0, z1, glass, seed=0):
    """deep window: frame stands proud, panes sit back, thick sill"""
    lit = kind == 'R'; g = -.1 if kind == 'L' else .1; ax = lambda u, v: u if lit else v; f = 14 if lit else 12; fr = ('wl4','wl2','wl1','ln3') if lit else ('ws4','ws3','ws2','ln2'); W2 = 2.6/f
    s.put(kind, c+g*.2, lambda u, v, z: (ax(u,v) > a0+W2) & (ax(u,v) < a1-W2) & (z > z0+2.5) & (z < z1-2.5), lambda u, v, z: panes(ax(u,v)*f, z, a0*f, a1*f, z0, z1, glass, fr))
    ring = lambda u, v, z: (ax(u,v) >= a0) & (ax(u,v) <= a1) & (z >= z0) & (z <= z1) & ~((ax(u,v) > a0+W2) & (ax(u,v) < a1-W2) & (z > z0+2.5) & (z < z1-2.5))
    s.put(kind, c+g, ring, lambda u, v, z: np.where(z > z1-1, C[fr[0]], np.where((ax(u,v)-a0)*f < 1.1, C[fr[2]], np.where((a1-ax(u,v))*f < 1.1, C[fr[0]], C[fr[1]]))))
    if lit: s.box(a0-.12, c, a1+.12, c+.24, z0-3, z0, 'wl5', 'wl2', 'ws2', hi='wl5')
    else: s.box(c-.24, a0-.12, c, a1+.12, z0-3, z0, 'ws5', 'wl2', 'ws2', hil='ws5')
def panes(p, z, p0, p1, z0, z1, glass, fr):
    m = (p0+p1)/2; h = z0+(z1-z0)*.52; o = np.full(p.shape, C[glass[0]]); o = np.where(z < h, C[glass[1]], o); o = np.where(p < p0+4, C[glass[2]], o); o = np.where(z > z1-4, C['ln2'], o)
    o = np.where(np.abs(p-m) < .9, C[fr[1]], o); o = np.where(np.abs(z-h) < .9, C[fr[1]], o); return np.where((np.abs((p-p0)+(z-z0)*1.1-14) < 1) & (z > h) & (p < m), C[glass[3]], o)

OCC = []
def full_shop(goods=False):
    s = Iso(250, 270, 60, 185); P = s.P; vf, ub, UT = V+OV, WU-.5, U1+1.08; ZW = zwing(vf)
    # ---------- walls: stacked logs, crossing at the corners
    even = lambda i: i % 2 == 0
    def wallL(u0, v0, v1, top, seed, ext=.32, base=0, foot=6, back=0):
        s.put('L', u0, lambda u, v, z: (v >= v0-np.where(even(logs(v*12, z)[1]) & (z < 51), back, 0)) & (z >= base+foot) & (z < top(v)) & (v <= v1+np.where(even(logs(v*12, z)[1]) & (z < 56), ext, 0)), lambda u, v, z: logs(v*12, z, False, seed)[0])
        if foot: s.put('L', u0-.06, lambda u, v, z: (v >= v0) & (v <= v1+.1) & (z >= base) & (z <= base+foot+2), lambda u, v, z: stones(v*12, z, False, 4, 5.))
    def wallR(v0, u0, u1, top, seed, l=.32, r=.32, base=0, zx=55):
        s.put('R', v0, lambda u, v, z: (z >= base) & (z < top(u)) & (u >= u0-np.where(even(logs(u*14, z)[1]) | (z > zx), 0, l)) & (u <= u1+np.where(z > Z1-2, .42, np.where(even(logs(u*14, z)[1]) | (z > zx), 0, r))), lambda u, v, z: np.where((z > Z1-1) | (u > .1), logs(u*14, z, False, seed)[0], logs(u*14, z, True, seed)[0]))
    def ends(u0, v0, z0, z1, left=True, front=True, ext=.32):
        for i, n in enumerate(W_):
            zc = ED[i]+n/2+.3
            if not z0 < zc < z1: continue
            if i % 2 == 0 and front: s.cap('R', v0+ext, u0+.2, zc, n/2-.1, i)
            if i % 2 == 1 and left: s.cap('L', u0-ext, v0-.2, zc, n/2-.1, i)
    zside = zwing
    wallL(WU, VB, WV1, lambda v: zside(v)-1, 2, back=.32); ends(WU, V, DZ, 49)
    front = lambda u: np.where(u < 0, float(zwing(np.array(V)))-3, zmain(u)-1)
    wallR(V, WU, U1, front, 4, zx=50); ends(U1-.4, V, DZ, 49, left=False)
    # far corner: the back wall's logs poke through, so the corner is visibly tied together
    for i in range(1, 8, 2): s.cap('L', WU-.3, VB+.2, ED[i]+W_[i]/2+.3, W_[i]/2-.1, i)
    # attic floor: side beam, then the single front beam lapping over it. The front one carries the cream eave AND the big gable
    s.box(WU-.17, VB-.2, WU, V+.3, Z0, Z1, 'ws4', 'wl2', lambda u, v, z: np.select([z > Z1-1, z > Z1-3, z > Z1-5, z > Z0+1], [C['ws5'], C['ws4'], C['ws3'], C['ws2']], C['ws0']), hil='ws5')
    barkf = lambda u, z: hsh(np.floor(u*14/6), np.floor(z), 8) % 7
    s.box(ub, V, U1+.36, vf+.03, Z0, Z1, lambda u, v, z: np.where((v-V)*14.9 % 3.6 < 1.05, C['wl0'], C['wl2']), lambda u, v, z: np.where((barkf(u, z) == 0) & (z > Z0+1.5) & (z < Z1-2), C['wl1'], np.select([z > Z1-1.1, z > Z1-2.6, z > Z1-4.4, z > Z0+1], [C['wl5'], C['wl4'], C['wl3'], C['wl1']], C['ln3'])), 'ws1'); s.cap('L', ub-.03, vf-.22, (Z0+Z1)/2, 3.9)
    s.post(WU+.02, vf-.14, DZ, Z0); s.post(U1+.16, vf-.08, Z1, Z1+9)   # corner post below, stub post carrying the roof's outer end
    # ---------- openings
    window(s, 'L', WU, 1.4, 2.8, 18, 42, ('rp1','ws0','rp0','rp2'))
    window(s, 'L', WU, 1.3, 2.22, 61, 72.5, ('or3','or1','or2','or4'))
    window(s, 'R', V, 1.62, 2.98, 61.5, 81, ('or3','or2','or3','or5'))
    # door: heavy frame, arched teal planks, strap hinges
    d0, d1 = -1.98, -.82; s.box(d0-.2, WV1, d0, WV1+.2, DZ, 45, 'wl4', 'wl3', 'ws2'); s.box(d1, WV1, d1+.2, WV1+.2, DZ, 45, 'wl4', 'wl3', 'ws2'); s.box(d0-.36, WV1, d1+.36, WV1+.26, 43, 48, 'wl5', 'wl2', 'ws2', hi='wl5')
    def door(u, v, z):
        p = (u-d0)*14; b = np.floor(p/3.3); o = np.where(hsh(b, 0, 2) % 2 == 0, C['te0'], C['sk1']); o = np.where(p-b*3.3 < 1, C['sk0'], o); o = np.where(p > 14.6, C['te1'], o); o = np.where((np.abs(z-14) < 1) | (np.abs(z-35.5) < 1), C['ln1'], o)
        w = (p > 4) & (p < 13) & (z > 23) & (z < 33); o = np.where(w, C['ln3'], o); o = np.where((p > 5) & (p < 12) & (z > 24.2) & (z < 32), C['or4'], o); o = np.where((p > 5) & (p < 7) & (z > 24.2) & (z < 32), C['or3'], o); o = np.where(w & ((np.abs(p-8.5) < .6) | (np.abs(z-28) < .6)), C['ln3'], o); return np.where((np.abs(p-13.4) < 1) & (np.abs(z-19.5) < 1), C['or5'], o)
    s.put('R', WV1+.04, lambda u, v, z: (u > d0) & (u < d1) & (z > DZ) & (z < 43), door)
    # shop hatch: dark recess with shelves, thick counter, swing-up goods
    o0, o1 = .66, 3.4; s.put('R', V-.0, lambda u, v, z: (u > o0) & (u < o1) & (z > 18) & (z < 47), lambda u, v, z: np.where((z > 30) & (z < 31.5), C['wl1'], np.where((z > 29) & (z <= 30), C['ln1'], np.where((u-o0)*14 < 3, C['ln2'], np.where(hsh(np.floor(u*14/4), 0, 3) % 3 == 0, C['ln2'], C['ws0'])))), bias=.3, lit=False)
    from art_props import ITEM
    for i, (k, zz) in enumerate((('jar',31.5),('cab',31.5),('jar',31.5),('loaf',31.5),('apple',31.5),('jar',31.5),('pear',31.5))): rows, key = ITEM[k]; s.stamp(o0+.2+i*.385, V+.02, zz, rows, key, 0, -len(rows))
    for u0 in (o0-.2, o1): s.box(u0, V, u0+.2, V+.18, 14, 48, 'wl4', 'wl3', 'ws2')
    s.box(o0-.3, V, o1+.3, V+.72, 14, 19, lambda u, v, z: np.where(((v-V)*30) % 5 < 1, C['wl2'], C['wl4']), 'wl2', 'ws2', hi='wl5'); s.box(o0-.2, V, o1+.2, V+.6, DZ, 14, 'wl1', lambda u, v, z: np.where((u*14) % 5 < 1, C['ln3'], C['wl0']), 'ws1')
    for i, (k, uu) in enumerate((('pear',.82),('pear',1.05),('loaf',1.45),('loaf',1.8),('cab',2.25),('egg',2.6),('egg',2.8),('apple',3.05),('apple',3.27))): rows, key = ITEM[k]; s.stamp(uu, V+.5, 19, rows, key, 0, -len(rows)+1, bias=5)
    # ---------- roofs
    F0 = lambda v: (vf-v)*12
    s.put('Su', (R_-K*UC, K), lambda u, v, z: (u >= -.5) & (u <= UC) & (v >= VO) & (v <= vf), lambda u, v, z: tiles((UC-u)*25-6, v*12+40, False, 11), warp=lambda u, v: SAG(v)); s.occ.append(('Su', (R_-K*UC, K), -.5, UC, VO, vf)); s.occ.append(('Su', (R_+K*UC, -K), UC, UT-.1, VO, vf))
    s.put('Su', (R_-K*UC, KB), lambda u, v, z: (u >= WU-EB) & (u <= -.02) & (v >= VO) & (v <= WC) & (z >= zwing(v)-.5), lambda u, v, z: tiles(UC*25-6-u*21, v*12+40, False, 11)); s.occ.append(('Su', (R_-K*UC, KB), WU-EB, 0, VO, WC))
    s.put('Sv', (WR+WK*WC, -WK), lambda u, v, z: (u >= ub) & (u <= np.where(v > V-.05, -.42, UC)) & (v >= WC) & (v <= vf), lambda u, v, z: tiles((v-WC)*26-4.3, u*14+60, True, 23), warp=lambda u, v: -.5*np.sin(np.pi*np.clip((u-ub)/3.4, 0, 1))); s.occ.append(('Sv', (WR+WK*WC, -WK), ub, .6, WC, vf))
    # far side of the main roof is almost edge-on: a sliver of lit tiles
    s.put('Su', (R_+K*UC, -K), lambda u, v, z: (u >= UC) & (u <= UT-.12) & (v >= VO) & (v <= vf), lambda u, v, z: tiles((u-UC)*25, v*12, True, 5))
    # heavy edges
    rake(s, 'R', vf, zmain, -.5, UT, True, 14., Z1, tip=U1+.2); rake(s, 'L', ub, zwing, VO, vf, False, 11.5, Z1); eave(s, 'R', vf, ZW+1, ub, -.45, True, 4.8)
    # purlin ends poke out under the edges
    for uu, dz in ((UC, 18.5), (.45, 17.5), (U1-.35, 17.5)): s.cap('R', vf+.04, uu, float(zmain(np.array(uu)))-dz, 3.6)
    for vv, dz in ((WC, 14.), (VB+.25, 14.)): s.cap('L', ub-.04, vv, float(zwing(np.array(vv)))-dz, 3.4)
    # ridge caps: solid boxed blocks
    def cap_tex(ax, f, names, seed): return lambda u, v, z: (lambda p: np.where((p % 12.3) < 1, C[names[2]], pal(names[:2])[hsh(np.floor(p/12.3), 0, seed) % 2]))((u if ax == 'u' else v)*f+50)
    def und(t, zb_, c): return lambda u, v, z: np.where(z < zb_(u, v)+1.05, C[c], t(u, v, z))
    sg = lambda u, v: SAG(v); zt = R_+2.5
    s.put('T', zt, lambda u, v, z: (np.abs(u-UC) <= .23) & (v >= VO-.15) & (v <= vf+.12), cap_tex('v', 12, ('rl4','rl3','ln5'), 2), warp=sg); s.put('L', UC-.23, lambda u, v, z: (v >= VO-.15) & (v <= vf+.12) & (z <= zt+SAG(v)+.3) & (z >= zt-5.4+SAG(v)), und(cap_tex('v', 12, ('rs3','rs2','ln1'), 2), lambda u, v: zt-5.4+SAG(v), 'ln1')); s.put('R', vf+.12, lambda u, v, z: (np.abs(u-UC) <= .23) & (z <= zt) & (z >= zt-5.4), lambda u, v, z: np.where(z > zt-1.2, C['rl4'], C['rl2']))
    w2 = lambda u, v: -.5*np.sin(np.pi*np.clip((u-ub)/3.4, 0, 1)); zr = WR+2.5; ue = float((WR-(R_-K*UC))/K)+.25; md = lambda u: u <= ue
    s.put('T', zr, lambda u, v, z: (np.abs(v-WC) <= .23) & (u >= ub-.14) & md(u), cap_tex('u', 14, ('rl4','rl4','ln5'), 4), warp=w2); s.put('R', WC+.23, lambda u, v, z: (u >= ub-.14) & md(u) & (z <= zr+w2(u,v)+.3) & (z >= zr-5+w2(u,v)), und(cap_tex('u', 14, ('rl2','rl1','ln3'), 4), lambda u, v: zr-5+w2(u,v), 'ln3')); s.put('L', ub-.14, lambda u, v, z: (np.abs(v-WC) <= .23) & (z <= zr) & (z >= zr-5), lambda u, v, z: np.where(z > zr-1.2, C['rl2'], C['sl2']))
    # ---------- fieldstone chimney through the long slope
    c0, c1, e0, e1, zc = -.85, .15, -.25, .75, 104.
    s.put('R', e1, lambda u, v, z: (u >= c0) & (u <= c1) & (z >= 60) & (z <= zc), lambda u, v, z: stones(u*14+20, z, True, 3)); s.put('L', c0, lambda u, v, z: (v >= e0) & (v <= e1) & (z >= 60) & (z <= zc), lambda u, v, z: stones(v*12+90, z, False, 8)); s.occ.append(('T', zc, c0, c1, e0, e1)); s.occ.append(('T', 90, c0, c1, e0, e1))
    s.box(c0-.13, e0-.13, c1+.13, e1+.13, zc, zc+5, 'sl4', lambda u, v, z: np.where((u*14) % 6 < 1, C['sl0'], C['sl3']), lambda u, v, z: np.where((v*12) % 6 < 1, C['ln1'], C['ss1']), hi='rl4', hil='sl2'); s.put('T', zc+5, lambda u, v, z: (u > c0+.16) & (u < c1-.16) & (v > e0+.16) & (v < e1-.16), 'ln0', bias=.5)
    # ---------- porch: jutting plank roof on log posts
    pv, vp, za, zb = V+1.15, V+.42, 51., 44.; kp = (zb-za)/(pv-vp); pr = lambda u, v, z: np.select([((v-V)*22+.4*np.sin(u*4)) % 3.6 < 1, (np.abs(((u+.35) % 1.65)-.8) < .075), hsh(np.floor((v-V)*22/3.6), np.floor(u*1.3), 2) % 3 == 0], [C['wl0'], C['wl4'], C['wl3']], C['wl2'])
    s.put('Sv', (za-kp*vp, kp), lambda u, v, z: (u >= .1) & (u <= U1+.26) & (v >= vp) & (v <= pv), pr); s.occ.append(('Sv', (za-kp*vp, kp), (.1), U1+.26, vp, pv))
    s.put('R', pv, lambda u, v, z: (u >= .1) & (u <= U1+.26) & (z <= zb+.5) & (z >= zb-6), lambda u, v, z: np.where(z > zb-.8, C['wl5'], np.where(z > zb-2, C['wl2'], np.where(((u*14) % 6.2 < 1.2) | (z < zb-5), C['ln3'], np.where(z > zb-3, C['wl1'], C['wl0']))))); s.put('L', .1, lambda u, v, z: (v >= vp) & (v <= pv) & (z <= za+kp*(v-vp)+.5) & (z >= za+kp*(v-vp)-5), lambda u, v, z: np.where(z > za+kp*(v-vp)-1, C['ws4'], C['ws1']))
    for uu in (.3, 2.1, U1+.08): s.post(uu, pv-.16, DZ, zb-5)
    # white quilt folded over the porch roof: plump top, soft lip, hem in scallops
    q0, q1 = 2.15, U1+.36; qv = vp+.16; ed = lambda u, v: np.clip(np.minimum(np.minimum(u-q0, q1-u)*14, (v-qv)*14), 0, 3.6); puff = lambda u, v: 3.8*np.sqrt(ed(u, v)/3.6)+.7*np.sin(u*4.2+.6)
    crease = lambda u, v: np.abs((u-q0)*14-(v-qv)*9-13-1.2*np.sin(v*8)) < .6
    s.put('Sv', (za-kp*vp, kp), lambda u, v, z: (u >= q0) & (u <= q1) & (v >= qv) & (v <= pv+.14), lambda u, v, z: np.where(crease(u, v), C['wh1'], np.where((v > pv+.03) | (u < q0+.1), C['wh2'], np.where(hsh(np.floor(u*14/2), np.floor(v*12), 6) % 23 == 0, C['wh2'], C['wh3']))), warp=puff, lit=False)
    hem = lambda u: 8.5+2.2*np.abs(np.sin(u*4.6+.4))+(hsh(np.floor(u*14/3), 0, 4) % 3)*.9; lip = lambda u: zb+puff(u, np.full_like(u, pv+.14))
    s.put('R', pv+.14, lambda u, v, z: (u >= q0+.03) & (u <= q1-.03) & (z <= lip(u)+.4) & (z >= lip(u)-hem(u)), lambda u, v, z: (lambda d, f: np.where(d > hem(u)-1.3, C['wh0'], np.where((f < 1.2) & (d > 2.5), C['wh0'], np.where((f < 3) | (d > hem(u)-3.2), C['wh1'], C['wh2']))))(lip(u)-z, (u*14+1.1*np.sin(z*.5)) % 8.6), lit=False)
    s.put('L', q0, lambda u, v, z: (v >= qv) & (v <= pv+.14) & (z >= za+kp*(v-vp)) & (z <= za+kp*(v-vp)+1.8), 'wh1')
    # ---------- deck: thick planks on a log frame
    D0 = WU-.1; D1 = U1+.25
    def deck(u, v, z):
        cr = np.floor((v-WV1)/.3+.05*np.sin(u*3)); k = np.floor((u+np.take([0,.55,.2,.8,.35,.65,.1], cr.astype(int) % 7))/1.2); h = hsh(cr, k, 3); o = pal(['rl1','rl2','ta1','rl1'])[h % 4]; o = np.where(((v-WV1)/.3+.05*np.sin(u*3)) % 1 < .2, C['sl0'], o); return np.where(((u+np.take([0,.55,.2,.8,.35,.65,.1], cr.astype(int) % 7)) % 1.2) < .07, C['sl0'], o)
    s.put('T', DZ, lambda u, v, z: (u >= D0) & (u <= D1) & (v >= WV1) & (v <= DK), deck)
    s.put('R', DK, lambda u, v, z: (u >= D0) & (u <= D1) & (z <= DZ) & (z >= -1), lambda u, v, z: np.select([z > 5, z > 3.6, z > 2, z > .6], [C['wl5'], C['wl3'], C['wl2'], C['wl1']], C['ln3'])); s.put('L', D0, lambda u, v, z: (v >= WV1) & (v <= DK) & (z <= DZ) & (z >= -1), lambda u, v, z: np.select([z > 5, z > 3, z > .6], [C['ws4'], C['ws2'], C['ws1']], C['ln2']))
    for uu in (WU+.15, -.7, .9, 2.5, U1+.02): s.cap('R', DK+.06, uu, 1.4, 3.3)
    st0, st1 = -.62, .55; s.box(st0, DK, st1, DK+.42, -1, 2.6, 'rl3', 'wl2', 'ws1', hi='wl5', occ=False)
    # small things that make it lived in
    s.stamp(2.3, V+.3, Z1, ['..r..y..r...','.ggrggyggrg.','gGgggGgggGgg','dwwwwwwwwwwd','dmmmmmmmmmmd','.dddddddddd.'], dict(r='rp3', y='or5', g='pl1', G='pl3', d='ln3', w='wl5', m='wl3'), -6, -5, 14)
    s.stamp(WU-.12, 3.55, 40, ['..dd...','..d....','.doo...','dolLo..','dolLLo.','dolLLo.','dollLo.','.doooo.','..ddd..'], dict(d='ln3', o='or0', l='or3', L='or5'), -3, 0, 14)
    for q, (g0, g1, g2) in enumerate((('pl1','pl2','pl3'), ('or1','or2','or4'), ('pl0','pl1','pl2'))): s.stamp(WU-.12, .1+q*.38, 47, ['..d..','.dtd.','.agb.','aagbc','aggbc','.agb.','..g..'], dict(d='ln2', t='ta1', a=g0, g=g1, b=g2, c=g2), -2, 0, 16)
    s.stamp(-.24, vf+.04, Z0+1, ['....d.....','....d.....','..dddddd..','.dwwwwwwd.','dwwwggwwwd','dwwwpwwwwd','dwwppPwwwd','dwwpppPwwd','dwwpppPwwd','.dwwppwwd.','..dddddd..'], dict(d='ln3', w='wh2', g='pl0', p='or2', P='or5'), -5, 0, 8)
    OCC[:] = s.occ; s.shadows(); s.lines()
    # moss on the lit roof's lips
    p = np.floor(s.pu*14/3).astype(int); m = (s.a == C['rl4']) & (s.pu < UC-.5) & (s.pv > WC+.4) & (s.pz < WR) & (hsh(p, np.floor(s.pz/7), 9) % 11 == 0); s.a[m] = C['pl2']; m2 = np.zeros_like(m); m2[:-1] = m[1:]; s.a[m2 & np.isin(s.a, [C['rl2'], C['rl3']])] = C['pl1']
    s.outline(skip=RAMPS['roof_lit'][2:]+RAMPS['line'])
    if goods:
        import art_props as G
        for sp, u, v in goods(G): s.sprite(sp, u, v, DZ)
    return s.trim()
def ground_shadow(u, v):
    """which ground points (house coordinates) the building keeps the sun off"""
    m = np.zeros(u.shape, bool)
    for o in OCC:
        if o[0] == 'T': t = np.full(u.shape, float(o[1]))
        elif o[0] == 'Sv': t = (o[1][0]+o[1][1]*v)/(1-o[1][1]*LV)
        else: t = (o[1][0]+o[1][1]*u)/(1-o[1][1]*LU)
        m |= (t > 2) & (u+LU*t > o[2]) & (u+LU*t < o[3]) & (v+LV*t > o[4]) & (v+LV*t < o[5])
    return m
