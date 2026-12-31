"""One natural sight for each place that needs one, plus the wild animals you can already see. Nothing here is man-made except the old wreck."""
import math, numpy as np
from sprite import *; from iso import hsh
import art_island as I, art_wild as W
R = np.random.default_rng
def outcrop(kind, seed, w, h, mouth=None, ore=False):
    """a rock face standing out of the hill, broken into tall leaning blocks. mouth = (x, width, height) of a cave"""
    rng = R(seed); s = Spr(w+20, h+20, w/2+10, h+10); cx, by = w/2+10, h+12; t = I.STONE[kind]; m = np.zeros((s.h, s.w), bool); e = np.zeros((s.h, s.w)); X, Y = s.X.astype(int), s.Y.astype(int)
    foot = by-((s.X-cx)/(w*.5))**2*7-1.4*np.abs(np.sin(s.X*.7+seed)); n = 9; order = sorted(range(n), key=lambda i: -abs(i-(n-1)/2)*0+(i*5) % 7)
    for z in (0, 1, 2):                                     # three rows, back row tallest
        for i in range(n-z):
            x = cx+((i+.5)/(n-z)-.5)*w*(1-.05*z)+rng.uniform(-2, 2); q = abs((x-cx)/(w/2)); hh = h*(1-.62*q**2.2)*(1, .72, .40)[z]*rng.uniform(.86, 1.05); bw = w/(n-z)*rng.uniform(.62, .82); ln = (cx-x)*.10+rng.uniform(-2, 2); top = by-hh; b = by+1
            body = s.mask([(x-bw, b), (x-bw+ln, top+4), (x+ln*1.2, top+7), (x+bw+ln, top+3), (x+bw, b)]); cap = s.mask([(x-bw+ln, top+4), (x-bw*.2+ln, top), (x+bw+ln, top+3), (x+ln*1.2, top+7)]); left = body & (s.X < x-bw*.10+ln*np.clip((b-s.Y)/max(hh, 1), 0, 1))
            m |= body | cap; e[body] = .16-.05*z; e[left] = -.36; e[cap] = .74; r = body & (np.abs(s.X-x-ln*.5) < .6) & (hsh(Y//3, i+z*9, seed) % 3 > 0); e[r] = -.62
    e = e+.09*(hsh(X//2, Y//2, seed) % 3-1)-np.clip((s.Y-by+9)/22, 0, .35); m &= s.Y < foot; k = np.clip(np.digitize(e, (-.5, -.22, .14, .5, .82)), 0, 5); s.a[m] = np.array([C[c] for c in t])[k][m]
    if kind == 'reef': r = m & ((s.Y+1.3*np.sin(s.X*.16+seed)).astype(int) % 6 == 0) & (e < .5) & (hsh(X//7, Y, seed) % 5 > 0); s.a[r] = C[t[1]]; r2 = np.roll(r, 1, 0) & m & (hsh(X//5, Y, 3) % 2 == 0); s.a[r2] = C[t[4]]
    if ore:                                                 # copper weathers green, iron rusts; both run down from the seam
        for x0, y0, ln in ((-.30, .60, 17), (-.16, .74, 21), (.24, .70, 24), (.33, .52, 15), (.10, .86, 12), (.40, .36, 9)):
            x = cx+x0*w; y = by-y0*h
            for j in range(ln): 
                a = math.sin(j*.5+x0*9)*1.2; wd = 3 if j < ln*.4 else 2 if j < ln*.75 else 1
                for i in range(wd): X_, Y_ = int(x+a+i), int(y+j); m[Y_, X_] and s.px(X_, Y_, ('te2' if i == wd-1 and j < 5 else 'te1' if (j+i) % 4 else 'te0') if i or wd == 1 else 'te0')
        for x0, y0, ln in ((-.06, .56, 10), (.17, .50, 12), (-.38, .34, 8)):
            for j in range(ln): X_, Y_ = int(cx+x0*w+math.sin(j*.7)), int(by-y0*h+j); m[Y_, X_] and (s.px(X_, Y_, 'or1' if j % 3 else 'or3'), s.px(X_+1, Y_, 'or0'))
    if mouth:
        mx, mw, mh = mouth; c = cx+mx*w; q = (((s.X-c)/(mw/2+.8*np.sin(s.Y*.8)))**2+(np.clip(by-3-s.Y, 0, 99)/(mh+1.2*np.sin(s.X*.9)))**2.4 < 1) & (s.Y < foot-1); rim = np.zeros_like(q)
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (-2, 0), (2, 0), (0, -2)): rim |= np.roll(np.roll(q, dx, 1), dy, 0)
        s.fill(rim & ~q & m, t[1]); s.fill(np.roll(q, -2, 1) & ~q & m, t[0]); s.fill(q, 'ln0'); s.fill(q & (s.Y > by-mh*.42) & (s.X > c-mw*.1), 'vo0'); s.fill(q & (s.Y > foot-4) & (np.abs(s.X-c) < mw*.34), 'ln1'); s.fill(q & (s.X < c-mw*.30) & (s.Y > by-mh*.7), 'ln1')
        for i in range(3): x = c+(i-1)*mw*.24; [s.px(x, by-3-mh+2+j+abs(i-1)*3, t[1]) for j in range(4-i % 2*2)]
    top = m & ~np.roll(m, 1, 0); s.a[top & (e > -.2)] = C[t[5]]
    if kind != 'reef':
        for x in range(8, s.w-8):
            col = np.nonzero(m[:, x])[0]
            if len(col) and hsh(x//5, 0, seed) % 3 == 0: [s.px(x, col[0]+j, ('pl2', 'pl1', 'lf0')[j]) for j in range(1+x % 3)]; s.px(x, col[0]-1, 'lf4')
    return s.outline().trim()
def glass(seed, w=30, h=26):
    """volcanic glass: black, sharp, with bright edges where it catches the sky"""
    rng = R(seed); s = Spr(w+12, h+12, w/2+6, h+6); cx, by = w/2+6, h+7
    for x0, k, ln in ((-.34, .50, -5), (.34, .56, 5), (-.16, .92, -3), (.17, .80, 4), (.0, .62, 0), (-.40, .26, -5), (.42, .28, 4)):
        x = cx+x0*w; hh = h*k*rng.uniform(.9, 1.1); b = w*.13; s.fill(s.mask([(x-b, by), (x+ln-1, by-hh), (x+b, by)]), 'ln0'); s.fill(s.mask([(x+ln*.2, by), (x+ln-.5, by-hh), (x+b, by)]), 'vo0'); s.line((x+ln, by-hh), (x+b-1, by-2), 'sk0'); s.line((x+ln, by-hh+2), (x+ln*.4+b*.4, by-hh*.4), 'sk2'); s.px(x+ln, by-hh+1, 'wh3')
    s.a[(s.Y > by-2-1.5*np.sin(s.X*.9)) & (s.a >= 0) & (np.abs(s.X-cx) > w*.34)] = -1; return s.outline().trim()
def vent(seed):
    """crack in the summit crusted with yellow crystals"""
    s = Spr(44, 26, 22, 18); a = np.arctan2(s.Y-14, s.X-22); d = np.hypot((s.X-22)/17, (s.Y-14)/8)/(1+.10*np.sin(a*5+seed)+.07*np.sin(a*11)); e = (s.X-22)*.03-(s.Y-14)*.09+.16*(hsh(s.X.astype(int)//2, s.Y.astype(int)//2, seed) % 3-1); m = d < 1; s.fill(m, 'or3'); s.fill(m & (e > -.25), 'or5'); s.fill(m & (e > .25), 'sa0'); s.fill(m & (e < -.6), 'or1'); s.fill(m & (d > .86) & (s.Y > 15), 'rs2')
    s.fill(s.disc(22, 13, 6, 2.7), 'or1'); s.fill(s.disc(22, 13.4, 4.8, 1.9), 'ln0'); [s.px(x, y, 'wh3') for x, y in ((12, 11), (31, 10), (27, 18), (17, 9), (35, 14))]; return s.outline().trim()
def wreck():
    """ribs of an old ship, half buried, keel to the sea"""
    s = Spr(120, 74, 56, 58)
    def rib(x, y, hh, side, k):
        for j in range(hh):
            t = j/hh; X = x+side*(math.sin(t*1.9)*13); Y = y-j; w = 3 if t < .7 else 2
            for i in range(w): s.px(X+i, Y, ('ws1', 'ws3', 'rl1')[i] if side > 0 else ('ws0', 'ws1', 'ws3')[i])
            if j == hh-1: s.px(X, Y, 'rl3'); s.px(X+1, Y, 'rl3')
        k and [s.px(x+side*(math.sin(t*1.9)*13)+1, y-t*hh, 'wl0') for t in (.3, .55)]
    n = 6
    for i in range(n): rib(26+i*13, 48-i*5.2, (24, 34, 37, 30, 35, 19)[i], -1, i % 2)
    for i in range(96): x = 14+i; y = 55-i*.40; [s.px(x, y+j, c) for j, c in enumerate(('rl1', 'ws3', 'ws1', 'ws0'))]; hsh(i//5, 0, 3) % 4 == 0 and s.px(x, y, 'rl3')
    for y0, a, b in ((-15, 1, 3.6), (-23, 1, 2.7)):         # two planks still nailed on
        for i in range(int(13*a), int(13*b)): x = 26+i-8; y = 48-i*.40+y0; [s.px(x, y+j, c) for j, c in enumerate(('rl0', 'ws2', 'ws2', 'ws0'))]
    for i in range(n): rib(30+i*13, 53-i*5.2, (13, 27, 31, 12, 26, 17)[i], 1, i % 2 == 0)
    for i in range(30): t = i/29; x = 96+t*16; y = 22-t*15+t*t*2; [s.px(x+j, y, c) for j, c in enumerate(('ws1', 'ws3', 'rl1'))]
    s.outline()
    for x in range(8, 112):                                 # sand has drifted up around it
        y0 = 58-(x-14)*.40; n_ = 1+hsh(x//4, 0, 8) % 4; [s.px(x, y0-j+1, 'rl4' if j else 'rl2') for j in range(int(n_)) if hsh(x, j, 9) % 3]
    return s.trim()
def nest():
    s = Spr(22, 14, 11, 10); s.fill(s.disc(11, 7, 8, 4), 'ta0'); s.fill(s.disc(11.5, 6.4, 7, 3), 'ta2'); s.fill(s.disc(11, 6, 5, 2), 'ln3'); [s.fill(s.disc(x, y, 1.7, 1.5), c) for x, y, c in ((9, 5.6, 'wh1'), (12.4, 5.4, 'wh2'), (11, 6.8, 'wh2'))]; [s.px(x, y, 'or3') for x, y in ((4, 8), (17, 6), (15, 9), (7, 10))]; return s.outline().trim()
def flip(s): t = Spr(s.w, s.h, s.w-1-s.ox, s.oy); t.a = s.a[:, ::-1].copy(); return t
def animals():
    G = dict(W='wh3', w='wh1', g='sk2', d='sk0', k='ln0', o='or3', O='or1', b='wl2', B='wl0', h='ta1', c='wh2', s='wh0', p='rp4', n='ln3')
    A = lambda rows, ox: ascii_spr(rows, G, ox, len(rows)-1).outline().trim(); P = {}
    gull = [['...WW......', '..WkWW.....', 'ooWWWWgg...', '.OwWWgggg..', '...wWWgggdd', '....wwww.k.', '....o.o....'], ['...........', '...WW......', 'ooWkWWggg..', '.OWWWggggg.', '...wWWWggdd', '....wwww.k.', '....o.o....']]
    fly = [['d.........d', 'gd.......dg', '.ggW...Wgg.', '..WWWWWWW..', '...oWWWg...', '.....w.....'], ['...........', '...WWWWW...', '.gggWWWggg.', 'gd.oWWWg.dg', 'd....w....d', '...........'], ['...........', '.....W.....', '..ooWWWg...', '.gWWWWWWWg.', 'gg...w...gg', 'd.........d']]
    goat = [['.nn...........', '..nh..........', '.ccch.........', 'ckccc.......c.', 'cccccccccccccc', '.s.ccccccccccs', '.h.scccccccccs', '....sccccccsss', '....ssssssss..', '....cs....cs..', '....cs....cs..', '....n.....n...'], ['.nn...........', '..nh..........', '.ccch.........', 'ckccc.......c.', 'cccccccccccccc', '.s.ccccccccccs', '.h.scccccccccs', '....sccccccsss', '....ssssssss..', '...cs......cs.', '..cs.......cs.', '..n.........n.'], ['...........c..', '...cccccccccc.', '..ccccccccccs.', '..sccccccccccs', '.cccsccccccsss', 'cccc.ssssssss.', 'kccs.cs...cs..', 'ccn..cs...cs..', '.h...n....n...']]
    for n, L, ox in (('gull', gull, 5), ('fly', fly, 5), ('goat', goat, 7)):
        for i, r in enumerate(L): q = A(r, ox); P['%s_l%d' % (n, i)] = q; P['%s_r%d' % (n, i)] = flip(q)
    d = W.duck(); P['duck_l0'] = d; P['duck_r0'] = flip(d)
    for i in range(3): b = W.butterfly(i); P['butterfly%d_0' % i] = b; P['butterfly%d_1' % i] = W.N_decal(['.aa.', '.ab.', '.bb.', '.b..'], dict(a=('or4', 'wh3', 'te2')[i], b=('or1', 'rl1', 'sk1')[i]))
    return P
def landmarks():
    P = dict(mine=outcrop('granite', 5, 104, 62, (-.03, 22, 27), True), batcave=outcrop('reef', 8, 96, 58, (.06, 27, 24)), warm=outcrop('lava', 3, 58, 34), cliffrock=outcrop('lava', 12, 74, 52), reefrock=outcrop('reef', 4, 70, 40), wreck=wreck(), vent0=vent(1), vent1=vent(4), nest=nest(), glass0=glass(1), glass1=glass(2, 40, 36), glass2=glass(5, 24, 19))
    s, m, cx, top, bot, rng = I.crown(77, 92, 62, 24, I.OAK, 'oak', 15, 21, 'round'); P['greatoak'] = s.outline().trim()
    for i in range(3): P['windpine%d' % i] = I.blackpine(i+20, 17+i*2, 46+i*5)
    P.update(animals()); return P
if __name__ == '__main__':
    import sys; o = sys.argv[1]; P = landmarks(); pix.write(o+'/t4.png', pix.up(RGB[I.sheet(P, list(P), 460).a], 3))
