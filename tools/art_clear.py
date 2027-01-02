"""Clearing land: what is left of a bush, rocks that the fire has cracked, the fire itself, and pegs with a cord round a patch."""
import math, numpy as np
from sprite import *; from iso import hsh; import art_fire as FI, art_gather as AG
def bush_stub(seed=0):
    s = Spr(28, 18, 13, 13)
    for i, (x, y, L, d) in enumerate(((6, 12, 5, -.35), (9, 11, 6, -.1), (12, 13, 7, .05), (15, 11, 6, .2), (18, 13, 5, .4), (11, 9, 4, -.2), (16, 9, 5, .1))):
        for j in range(L): X = x+d*j; s.px(X, y-j, 'ws1' if j < 2 else 'ta0'); s.px(X+1, y-j, 'ta1' if x > 11 else 'ta0')
        s.px(x+d*L, y-L, 'wl5'); s.px(x+d*L+1, y-L, 'wl4')
    for x, y in ((4, 13), (8, 14), (20, 12), (17, 14), (22, 14), (12, 14)): s.px(x, y, 'lf1'); s.px(x+1, y-1, 'lf3')
    return s.outline().trim()
def cracked(q, seed):
    """a rock after the fire: black at the foot, and split from top to bottom"""
    s = Spr(q.w, q.h, q.ox, q.oy); s.a = q.a.copy(); m = s.a >= 0; line = s.a == C['ln0']; rng = np.random.default_rng(seed+77); ys, xs = np.where(m)
    dark = {C[a]: C[b] for a, b in (('rl4', 'rl2'), ('rl3', 'rl1'), ('rl2', 'rl0'), ('rl1', 'rs4'), ('rl0', 'rs4'), ('rs4', 'rs2'), ('rs3', 'rs1'), ('rs2', 'rs0'))}
    for y in range(s.h):
        for x in range(s.w):
            if m[y, x] and y > s.h*(.52+.10*math.sin(x*.8+seed)): s.a[y, x] = dark.get(int(s.a[y, x]), s.a[y, x])
    for k in range(2 if q.w < 28 else 3):                          # cracks: a dark line with one light edge
        x = q.w*(.30+.24*k)+rng.uniform(-1, 1); d = rng.choice((-1, 1))
        for y in range(1, q.h-1):
            if rng.random() < .55: x += d
            if rng.random() < .22: d = -d
            i = int(x)
            if 0 < i < q.w-1 and m[y, i]: s.a[y, i] = C['ln1']; m[y, i+1] and rng.random() < .6 and s.a.__setitem__((y, i+1), C['wh1'])
    return s
TONGUES = [[FI.flames(8, 11, h, sd, (3.4, 5.5)) for h in (14, 18)] for sd in (3, 5)]
def blaze(f, w):
    s = Spr(w+20, 44, w/2+10, 38)
    for i, (x, y, h) in enumerate(((-.46, 0, 15), (.46, 0, 14), (-.2, 3, 17), (.2, 3, 19), (0, 4, 14))): FI.lay(s, FI.parts(TONGUES[i % 2][h > 15][(f+i*3) % 8])[0], w/2+10+x*w, 37+y)
    for x, y, d in ((-.42, 2, 6), (-.1, 5, -7), (.2, 4, 7), (.42, 1, -5)): AG.limb(s, w/2+10+x*w-d/2, 38+y, w/2+10+x*w+d/2, 36+y, 2, 1.6, ('bk0', 'ln3', 'ln1'), .2)
    return s.outline().trim()
def rope(n):
    """the cord round a patch of n by n tiles, lying just above the grass. Its anchor is the left corner, like that of a building"""
    s = Spr(26*n+20, 16*n+30, 10, 8*n+15); P = lambda u, v: (s.ox+14*u+12*v, s.oy+8*(v-u)); q = [(0, 0), (n, 0), (n, n), (0, n)]
    for i in range(4):
        (x0, y0), (x1, y1) = P(*q[i]), P(*q[(i+1) % 4]); L = int(abs(x1-x0))
        for k in range(L+1): t = k/L; x, y = x0+(x1-x0)*t, y0+(y1-y0)*t-3+1.6*math.sin(math.pi*t); s.px(round(x), round(y), 'wh3' if k % 4 else 'wh0'); s.px(round(x), round(y)+1, 'ta0' if k % 4 else 'ws1')
    return s
def peg():
    s = Spr(9, 16, 4, 13)
    for j in range(10): s.px(3, 13-j, 'wl0'); s.px(4, 13-j, 'wl2'); s.px(5, 13-j, 'wl4')
    s.px(4, 3, 'wl5'); s.px(5, 3, 'wl5'); s.px(3, 3, 'wl4')
    for x in (3, 4, 5): s.px(x, 7, 'wh3'); s.px(x, 8, 'wh0')
    return s.outline().trim()
K = dict(p='wl4', P='wl2', w='wh3', W='wh0', e='ta0', E='wl1', g='pl2', G='gr3', d='ws2')
ICONS = dict(land5=['p....p......p', 'PwwwwPwwwwwwP', 'P...........P', 'wgGgGgGgGgGgw', 'wGeEeeEeeEeGw', 'wgEeeeeEeeegw', 'wGeeEeeeeEeGw', 'wgeEeeeEeeegw', 'pGGgGgpgGgGGp', 'PwwwwwPwwwwwP', 'P.....P.....P'],
 land3=['p.......p', 'PwwwwwwwP', 'P.......P', 'wgGgGgGgw', 'wGeEeeEGw', 'wgEeeEegw', 'pGgGgGgGp', 'PwwwwwwwP', 'P.......P'])
def everything(SP):
    P = dict(c_bush=bush_stub(), peg=peg(), cord5=rope(5), cord3=rope(3))
    for k in ('granite', 'lava', 'reef'):
        for i in (1, 2): P['k_%s%d' % (k, i)] = cracked(SP['%s%d' % (k, i)], i)
    for f in range(8): P.update({'blaze1_%d' % f: blaze(f, 24), 'blaze2_%d' % f: blaze(f, 36)})
    for k, L in ICONS.items(): P['i_'+k] = ascii_spr(L, K, 0, 0).outline().trim()
    return P
if __name__ == '__main__':
    import sys, island_world as IW, pix
    SP = IW.sprites(); P = everything(SP); [P.update({k: SP[k]}) for k in SP if k.startswith(('granite', 'lava', 'reef')) and len(k) < 9]; W = 330; x = y = 4; rh = 0; M = Spr(W, 420); M.a[:] = C['gr3']
    for k in sorted(P):
        t = P[k]
        if x+t.w > W-4: x = 4; y += rh+5; rh = 0
        M.blit(t, x+t.ox, y+t.oy); x += t.w+6; rh = max(rh, t.h)
    M.a = M.a[:y+rh+4]; pix.write(sys.argv[1], pix.up(RGB[M.a], 3)); print(len(P))
