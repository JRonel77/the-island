"""What a cut forest looks like while it comes back: stumps of every kind, stumps with shoots, seedlings, young trees. And the wooden shovel and mixed logs."""
import math, numpy as np
from sprite import *; from iso import hsh; import art_gather as AG, art_island as I, art_home as AH
R = np.random.default_rng; B = I.BARK
def stump(bark, r, h, shoots=None, roots=0, cut=AG.CUT):
    """like AG.stump, but as wide as the tree was. shoots: leaf colours of the new growth"""
    W = int(2*r+30); H = int(h+r+32); cx, by = W//2, H-int(r*.5)-5; s = Spr(W, H, cx, by+1); a, b, c, d = bark
    for k in range(roots):                                                       # roots that stand out of the ground
        ang = math.pi*(k+.5)/roots; x1, y1 = cx+math.cos(ang)*(r+7), by+math.sin(ang)*(r*.46+2.5)
        for i in range(24): t = i/23; w = 3.2*(1-t)+1; s.fill(s.disc(cx+(x1-cx)*(.55+.45*t), by-3*(1-t)**2-1+(y1-by)*(.55+.45*t), w, w*.7), c if math.cos(ang) > .2 else b)
    body = s.disc(cx, by-1, r+.6, r*.46)|((np.abs(s.X-cx) < r) & (s.Y > by-h-1) & (s.Y < by)); s.fill(body, b); s.fill(body & (s.X > cx+r*.2), c); s.fill(body & (s.X > cx+r*.62), d); s.fill(body & (np.sin(s.X*2.1+.6) > .72), a); s.fill(body & (s.X < cx-r*.7), a)
    ty = by-h-1; s.fill(s.disc(cx, ty, r, r*.48), cut[1]); s.fill(s.disc(cx, ty, r-1.6, r*.48-1), cut[0])
    for q in ((.5, .22) if r < 13 else (.84, .64, .45, .27, .12)): s.fill(s.disc(cx+.4, ty, r*q, r*q*.48), cut[1] if q != .22 and q != .12 else cut[2]); r*q > 5 and s.fill(s.disc(cx+.4, ty, r*q-1.2, r*q*.48-.8), cut[0])
    s.path([(cx-r*.5, ty-1), (cx-r*.1, ty)], cut[2]); s.path([(cx+r*.3, ty+1), (cx+r*.6, ty)], cut[2])
    if shoots:
        for x, L in ((-r+1, 11), (-r+4, 16), (0, 9), (r-4, 17), (r-1, 12)):
            for j in range(L): s.px(cx+x+x*j*.03, ty+2-j, 'pl1' if j < 4 else shoots[1])
            for j in range(3, L+1, 3): X = cx+x+x*j*.03; s.px(X-1, ty+2-j, shoots[0]); s.px(X-2, ty+1-j, shoots[1]); s.px(X+1, ty+2-j, shoots[2]); s.px(X+2, ty+1-j, shoots[3])
    return s.outline().trim()
def seedling(kind, seed=0):
    s = Spr(24, 22, 12, 18)
    if kind == 'needle':
        for j in range(11):
            w = max(0, (11-j)*.42-(j % 3)*.7)
            for x in range(-int(w), int(w)+1): s.px(12+x, 17-j-(j > 0), 'pl0' if x < 0 else 'lf1' if x < 2 else 'lf3')
        s.px(12, 18, 'bk0'); s.px(12, 17, 'bk1')
    else:
        for j in range(10): s.px(12, 18-j, 'pl1' if j < 6 else 'lf3')
        for y, d, w in ((13, -1, 4), (12, 1, 4), (9, -1, 3), (8, 1, 4)):
            for i in range(1, w+1): s.px(12+d*i, y-(i > 1), 'lf1' if d < 0 else 'lf4'); i in (2, 3) and s.px(12+d*i, y+1-(i > 1), 'lf0' if d < 0 else 'lf3')
        s.px(12, 7, 'lf5'); s.px(11, 8, 'lf3'); s.px(13, 8, 'lf5')
    return s.outline().trim()
def spire(seed, h, w, tw, bark):
    """a young cedar or fir: the same hanging boughs down to the ground, on a thin trunk"""
    rng = R(seed+900); s = Spr(w+14, h+10, w/2+7, h+4); cx, by = w/2+7, h+4; I.trunk(s, cx, by, by-h*.9, tw, 1.2, B[bark], seed, 0, 1); I.tiers(s, cx, by-h, by-h*.10, w, seed, rng, 6.5); return s.outline().trim()
def young_pine(seed, h=42):
    rng = R(seed+940); s = Spr(40, h+10, 20, h+5); cx, by = 20, h+5
    for j in range(9): [s.px(cx+i, by-j, 'bk0' if i < 0 else 'bk1' if i < 1 else 'bk2') for i in (-1, 0, 1)]
    n = 4
    for k in range(n-1, -1, -1):
        y0 = by-h+k*(h-13)/n; H = 12+k*1.4; w = 4.5+k*2.7+rng.uniform(-.6, .6); cols = {}; x = -int(w)
        while x <= w:
            q = int(rng.integers(2, 5)); dr = rng.uniform(1, 3)
            for i in range(q): cols[x+i] = dr*(1-abs(i-(q-1)/2)/(q*.7))
            x += q
        for x, dr in cols.items():
            q = abs(x)/w
            if q > 1.05: continue
            for y in range(int(y0+H*.8*q**1.15), int(y0+H*(1-.16*q*q)+dr)+1):
                e = x/w+.12*((hsh((x+40)//2, k, seed) % 3)-1); dp = y0+H*(1-.16*q*q)+dr-y; c = 'pl0' if e < -.35 else 'lf0' if e < .15 else 'lf1' if e < .6 else 'lf2'
                if dp < 1.2: c = 'pl0' if e < .1 else 'lf0'
                elif dp < 2.6 and e > -.2: c = 'lf2' if e < .3 else 'lf4'
                if k and y-(y0+H*.8*q**1.15) < 1.8 and q < .55: c = 'ln4' if e < .2 else 'pl0'
                s.px(cx+x, y, c)
    return s.outline().trim()
def bush(seed, w, h, tr, ramp, bark, shape): return I.crown(seed+960, w, h, tr, ramp, bark, 3, 8, shape, .62, False)[0].outline().trim()
def cane():
    s = Spr(34, 44, 16, 38)
    for x, y, L, d in ((8, 34, 20, -.06), (13, 32, 27, .02), (19, 33, 23, .05), (11, 38, 24, -.02), (17, 38, 30, .04), (23, 36, 18, .1)):
        for j in range(L): X = x+d*j; s.px(X, y-j, 'pl1' if j % 6 == 5 else 'pl2'); s.px(X+1, y-j, 'lf0' if j % 6 == 5 else 'pl3')
        for j in range(L//2, L, 4):
            for i in range(1, 4): s.px(x+d*j-i, y-j+i//2, 'lf1'); s.px(x+d*j+1+i, y-j-1+i//2, 'lf4')
    return s.outline().trim()
G = dict(AH.G)
ICONS = dict(shovel=['.........hh.', '........hHd.', '.......hHd..', '......hH....', '.....hH.....', '..hhhH......', '.hllHd......', 'hllHHd......', 'hlHHd.......', 'hHHd........', '.dd.........'],
 mixed_log=['......hBBB..', '...hhBBBAAA.', '.hhBBAABAAAa', 'hllhAAAAAaaa', 'hlHlhAAaaa..', 'hllhaaa.....', '.hh.........'])
def everything():
    P = dict(c_fir=stump(B['cedar'], 8, 7), c_beech=stump(B['beech'], 9, 7), c_alder=stump(B['pale'], 6, 6), c_alder_shoots=stump(B['pale'], 6, 6, ('lf0', 'lf1', 'lf3', 'lf4')), c_willow=stump(B['willow'], 8, 8), c_willow_shoots=stump(B['willow'], 8, 8, ('lf1', 'lf4', 'lf5', 'gr3')),
      c_mulberry=stump(B['pale'], 7, 6), c_mulberry_shoots=stump(B['pale'], 7, 6, ('pl1', 'lf1', 'pl2', 'pl3')), c_camellia=stump(B['pale'], 5, 5), c_camellia_shoots=stump(B['pale'], 5, 5, ('pl0', 'lf0', 'pl1', 'lf2')), c_vine=stump(B['pale'], 7, 6), c_vine_shoots=stump(B['pale'], 7, 6, ('pl0', 'pl1', 'pl2', 'lf4')),
      c_chestnut_shoots=stump(AG.OAKB, 12, 8, ('lf1', 'lf3', 'lf4', 'lf5')), c_giant=stump(B['cedar'], 23, 13, None, 6), c_greatoak=stump(B['oak'], 19, 11, None, 5),
      s_needle=seedling('needle'), s_leaf=seedling('leaf'), y_bamboo=cane())
    for i in (0, 1): P.update({'y_pine%d' % i: young_pine(i, 40+i*5), 'y_cedar%d' % i: spire(i, 48+i*6, 17, 3, 'cedar'), 'y_fir%d' % i: spire(i+5, 40+i*5, 20, 3, 'cedar'), 'y_oak%d' % i: bush(i, 26, 23, 10, I.OAK, 'oak', 'round'), 'y_chestnut%d' % i: bush(i+10, 23, 29, 9, I.CHEST, 'oak', 'tall'), 'y_beech%d' % i: bush(i+20, 22, 27, 11, I.BEECH, 'beech', 'egg'),
      'y_alder%d' % i: bush(i+30, 17, 26, 7, I.OAK, 'pale', 'tall'), 'y_mulberry%d' % i: bush(i+40, 22, 17, 6, I.MUL, 'pale', 'flat'), 'y_willow%d' % i: bush(i+50, 26, 20, 11, I.WILLOW, 'willow', 'round'), 'y_camellia%d' % i: bush(i+60, 16, 17, 4, I.CAM, 'pale', 'egg'), 'y_vine%d' % i: bush(i+70, 23, 20, 11, I.VINE, 'pale', 'round')})
    for n in range(1, 7): P['d_mixed_log%d' % n] = AG.pile(n, 3.2, ('rl1', 'ta1', 'ta0', 'ws1'), AG.CUT)
    g = dict(G, h='wl4', H='wl2', d='wl0', l='wl5', a='ws1', A='ta0', B='ta1')
    for k, L in ICONS.items(): P['i_'+k] = ascii_spr(L, g, 0, 0).outline().trim()
    return P
if __name__ == '__main__':
    import sys
    P = everything(); L = sorted(P, key=lambda k: (k[0], -P[k].h)); W = 760; x = y = rh = 0; M = Spr(W, 420); M.a[:] = C['gr3']
    for k in L:
        s = P[k]
        if x+s.w+4 > W: x = 0; y += rh+4; rh = 0
        q = s.a >= 0; M.a[y:y+s.h, x:x+s.w][q] = s.a[q]; x += s.w+4; rh = max(rh, s.h)
    import zlib, struct; pal = np.array([[int(h.lstrip('#')[i:i+2], 16) for i in (0, 2, 4)] for h in HEX], np.uint8); im = pal[M.a[:y+rh+2]].repeat(2, 0).repeat(2, 1); raw = b''.join(b'\0'+r.tobytes() for r in im); ch = lambda t, d: struct.pack('>I', len(d))+t+d+struct.pack('>I', zlib.crc32(t+d))
    open(sys.argv[1], 'wb').write(b'\x89PNG\r\n\x1a\n'+ch(b'IHDR', struct.pack('>IIBBBBB', im.shape[1], im.shape[0], 8, 2, 0, 0, 0))+ch(b'IDAT', zlib.compress(raw))+ch(b'IEND', b'')); print(len(P), 'drawings', L)
