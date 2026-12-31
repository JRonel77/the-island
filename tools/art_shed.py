"""The storage hut: an open shed on six posts, log walls on three sides, reed roof. What lies in it is what you put in.
Bits of the look: 1 logs and planks, 2 stone and clay, 4 bamboo, reeds and other bundles."""
import math, numpy as np
from sprite import *; from iso import *; import art_home as AH, art_store as AS
from art_home import pole, thatch, site
from art_cabin import logs
U, V, UC, E, K = 3.0, 2.3, 1.5, 38., 21.; RZ = E+3+K*UC; roof = lambda u: RZ-K*np.abs(u-UC); vf = V+.36
def shed(load=0, n=0):
    V = 2.3+AH.BAY*n; vf = V+.36; s = Iso(170+int(21*n), 170+int(14*n), 40, 118)
    s.put('T', .5, lambda u, v, z: (u >= 0) & (u <= U) & (v >= 0) & (v <= V+.12), lambda u, v, z: (lambda h: np.where(h < 2, C['ws2'], np.where(h > 7, C['rl1'], C['ws1'])))(hsh(np.floor(u*7), np.floor(v*7), 3) % 9))
    # inside: back wall of logs in the dark, and the far side wall
    s.put('R', .16, lambda u, v, z: (u >= 0) & (u <= U) & (z >= 0) & (z < roof(u)-3), lambda u, v, z: np.where(np.floor(z) % 7 == 0, C['ln0'], np.where(np.floor(z) % 7 > 4, C['ws1'], C['ln2'])), lit=False)
    s.put('L', U-.14, lambda u, v, z: (v >= .16) & (v <= V) & (z >= 0) & (z < E), lambda u, v, z: np.where(np.floor(z) % 7 == 0, C['ln1'], np.where(np.floor(z) % 7 > 4, C['ws3'], C['ws2'])), lit=False)
    if load & 1:                                                                     # log ends, stacked in the left bay
        for i, (a, h) in enumerate(((.72, 6.4), (1.32, 6.4), (1.02, 13.4), (.72, 20.4), (1.32, 20.4), (1.02, 27.4))):
            s.box(a-.17, max(.3, V-2.), a+.17, V-.42, h-3.4, h+3.4, 'wl1', 'wl0', 'ws1'); s.cap('R', V-.40+.03*(i % 2), a, h, 4.4, i)
    if load & 2:                                                                     # field stones, a heap in the middle bay
        for i, (a, h, p, q) in enumerate(((1.70, 6.8, 4.2, 4), (2.24, 6.8, 4.2, 4), (1.97, 7.2, 4.6, 4.3), (1.82, 13, 4.2, 3.9), (2.12, 13.2, 4, 3.8), (1.97, 18.6, 3.7, 3.4))):
            v0 = V-.26-.06*(i > 2)-.05*(i == 5)
            s.put('R', v0, lambda u, v, z, a=a, h=h, p=p, q=q: ((u-a)*14/p)**2+((z-h)/q)**2 < 1, lambda u, v, z, a=a, h=h, p=p, q=q, n=i: (lambda e, k: np.where(e > .82, C['vo0'], np.where(k > .55, C['sk2'], np.where(k > -.1, C['sk1'], np.where(k > -.9, C['sk0'], C['vo0'])))))(((u-a)*14/p)**2+((z-h)/q)**2, ((u-a)*14/p)*.4+(z-h)/q*.8+(hsh(np.floor(u*14), np.floor(z), n) % 5-2)*.07))
    if load & 4:                                                                     # bamboo and reeds on end, leaning in the right bay, two cords round them
        def cane(u, z, a, tones, sd):
            p = np.floor((u-a)*14+.5); q = (p % 3).astype(int); k = np.floor(p/3); return np.where((np.floor(z)+hsh(k, 0, sd) % 8) % 10 == 0, C[tones[3]], np.choose(q, [C[t] for t in tones[:3]]))
        for a, w, h, v0, A in ((2.50, .30, 35, V-.62, ('pl1', 'pl3', 'gr3', 'gr5')), (2.70, .17, 27, V-.40, ('ta1', 'pa1', 'pa2', 'ta2'))):
            s.put('R', v0, lambda u, v, z, a=a, w=w, h=h: (np.abs(u-a) < w-.05*(np.abs(z-13) < 2.2)) & (z >= .5) & (z < h-(hsh(np.floor(u*14/3), 1, 7) % 6)), lambda u, v, z, a=a, A=A: np.where(np.abs(z-13) < 1.1, C['wh2'], cane(u, z, a, A, int(a*9))))
    # the wall you see from the left: round logs, notched between the posts
    s.put('L', 0, lambda u, v, z: (v >= 0) & (v <= V) & (z >= 0) & (z < E+2), lambda u, v, z: logs(v*12+7, z, False, 5)[0])
    # front: posts, a tie beam, and the open gable with its king post
    tie = lambda z: np.where(z > E+1.8, C['wl4'], np.where(z > E-.6, C['wl2'], C['wl0']))
    s.put('R', V+.05, lambda u, v, z: (z > E-2) & (z < E+3) & (u >= -.12) & (u <= U+.12), lambda u, v, z: tie(z))
    s.put('R', V-.1, lambda u, v, z: (z >= E+3) & (z < roof(u)-3) & (u >= 0) & (u <= U), lambda u, v, z: (lambda p: np.where(p % 4 == 0, C['ws2'], np.where(hsh(p, np.floor(z/7), 3) % 7 < 3, C['ta0'], C['ta1'])))(np.floor(u*14)))
    for u0, h in ((.07, E), (U-.07, E)): s.post(u0, V+.08, 0, h, 5)
    s.post(UC, V+.08, E+2, RZ-5, 4)
    s.post(.0, .06, 0, E, 5, ('ln2', 'ws1', 'ws2', 'ws3', 'ws2'))
    s.box(.1, V-.02, U-.1, V+.12, 0, 4.4, lambda u, v, z: np.where(np.floor(u*14) % 11 == 3, C['wl2'], C['wl4']), lambda u, v, z: np.where(z < 1.4, C['wl0'], np.where((np.floor(u*14) % 13 == 5) & (z < 3), C['wl0'], C['wl2'])), 'ws2')      # a sill keeps the stack in
    s.put('Su', (RZ-K*UC, K), lambda u, v, z: (u >= -.36) & (u <= UC) & (v >= -.28) & (v <= vf), lambda u, v, z: thatch((UC-u)*28, v*12+30, False, 5), warp=lambda u, v: -.9*np.sin(np.pi*np.clip((v+.3)/(vf+.3), 0, 1)))
    s.put('Su', (RZ+K*UC, -K), lambda u, v, z: (u >= UC) & (u <= U+.36) & (v >= -.28) & (v <= vf), lambda u, v, z: thatch((u-UC)*28, v*12+30, True, 8))
    s.put('R', vf, lambda u, v, z: (u >= -.36) & (u <= U+.36) & (z <= roof(u)+.6) & (z >= roof(u)-7+2.*(np.abs(u-UC) > 1.62)), lambda u, v, z: (lambda d, h: np.where(d < 1.6, C['pa2'], np.where(d > 5.6, C['ta0'], np.where(h < 2, C['ta1'], np.where(h > 5, C['pa1'], C['ta2'])))))(roof(u)-z, hsh(np.floor(u*14), 0, 4) % 8))
    s.put('L', -.36, lambda u, v, z: (v >= -.28) & (v <= vf) & (z <= roof(np.array(-.36))+.6) & (z >= roof(np.array(-.36))-5-(hsh(np.floor(v*12), 0, 6) % 3)), lambda u, v, z: np.where(hsh(np.floor(v*12), 1, 6) % 3 == 0, C['ws3'], C['ta0']))
    comb = lambda q, a: lambda u, v, z: (lambda h: np.where(h < 3, C[a[0]], np.where(h > 7, C[a[2]], C[a[1]])))(hsh(np.floor(q(u, v)), np.floor(v*1.6), 9) % 10)
    s.box(UC-.24, -.36, UC+.24, vf+.1, RZ-6, RZ+2.6, comb(lambda u, v: v*12, ('ta2', 'pa1', 'pa2')), comb(lambda u, v: u*14, ('ta1', 'ta2', 'pa1')), comb(lambda u, v: v*12, ('ta0', 'ta1', 'ta2')), hi='pa2', hil='ta2')
    s.lines(); return s.outline().trim()
def frame(t=False):
    """half built: posts, tie beams, ridge and rafters stand"""
    s = site(U, V, t=t); W = Spr(150, 150, 36, 112); P = (lambda u, v, z=0: (W.ox+14*(V-v)+12*(U-u), W.oy+8*(U-u-V+v)-z)) if t else lambda u, v, z=0: (W.ox+14*u+12*v, W.oy+8*(v-u)-z); W.blit(s, W.ox, W.oy)
    for v in (.06, V-.06):
        for u in (U-.06, .06): pole(W, *P(u, v), *P(u, v, E), 5, AS.WOODP)
        pole(W, *P(-.14, v, E), *P(U+.14, v, E), 4, AS.WOODP); pole(W, *P(UC, v, E), *P(UC, v, RZ-2), 4, AS.WOODP)
    for u in (U-.06, .06): pole(W, *P(u, -.2, E+2), *P(u, V+.2, E+2), 3.4, AS.WOODP)
    pole(W, *P(UC, -.28, RZ), *P(UC, vf, RZ), 4, AS.WOODP)
    for v in (.06, V*.36, V*.66, V-.06):
        for a in (U+.3, -.3): pole(W, *P(a, v, E-1.4), *P(UC, v, RZ+1), 2.6, AS.CANE)
    return W.outline().trim()
def bricks(size, wet):
    """mud bricks set out on the ground to dry, with gaps for the wind. size 0: a handful, 1: a floor of them, 2: a second layer across the first"""
    T, R_, L_, H1 = (('sl1', 'wl0', 'ws1', 'sl2') if wet else ('sl4', 'sl2', 'sl0', 'sl5')); nu, nv = ((3, 2), (4, 4), (5, 4))[size]; a, b, z = .30, .21, 4.; du, dv = .38, .30
    s = Iso(90, 70, 40, 40); u0, v0 = -nu*du/2, -nv*dv/2; k = 0
    def one(u, v, w, d, z0, n):
        t = lambda q, c, e: (lambda u_, v_, z_: np.where(hsh(np.floor(u_*14), np.floor(v_*12), n) % 7 == 0, C[e], C[c])); s.box(u, v, u+w, v+d, z0, z0+z, t(0, T, R_), R_, L_, hi=H1)
    for j in range(nv):
        for i in range(nu):
            if size == 0 and (i, j) == (2, 0): continue
            k += 1; one(u0+i*du+.02*(k % 3), v0+j*dv+.015*(k*5 % 3), a, b, 0, k)
    if size == 2:
        for i in range(5):
            for j in range(2): k += 1; one(u0+.10+i*.37, v0+.12+j*.52, b, a+.04, z+.2, k)
    s.lines(); return s.outline().trim()
I = dict(shed=['.....Po.....', '...PoPoPo...', '.PoPoPoPoPo.', 'PoPoPoPoPoPo', '.HkkkkkkkkH.', '.HkkkkkkPkH.', '.HklkkSkPPH.', '.HlHlSsSPPH.', '.HHHHHHHHHd.'])
def everything():
    P = {'shed%d' % k: shed(k) for k in range(8)}; P.update(site_shed=site(U, V), site_shed1=frame(), sh_b_shed=AH.shadow(U, V, 60)); P.update(AH.icons(I, AH.G)); P.update({'d_mud_brick%d' % (k+1): bricks(k, False) for k in range(3)}); P.update({'d_mud_brick_wet%d' % (k+1): bricks(k, True) for k in range(3)}); return P
if __name__ == '__main__':
    import sys; P = everything(); AH.sheet(P, sys.argv[1], 420, 3)
