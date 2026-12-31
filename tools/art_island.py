"""Trees, bushes, rocks and landmarks of the island. Same light (upper right), outlines and colours as the prototype."""
import math, numpy as np
from sprite import *; from iso import hsh
import art_nature as N, art_wild as W
R = lambda seed: np.random.default_rng(seed)
def lumps(s, L, ramp, seed, X0, X1, Y0, Y1, side=.62, clump=3, dots=.07, ragged=.16):
    """foliage as overlapping leaf masses. L = (x, y, rx, ry) back to front. ramp = 6 tones, dark to light. Returns the mask"""
    best = np.full((s.h, s.w), -9.); own = np.full((s.h, s.w), -1); m = np.zeros((s.h, s.w), bool)
    for i, (x, y, rx, ry) in enumerate(L):
        a = np.arctan2((s.Y-y)/ry, (s.X-x)/rx); e = 1+ragged*(.5*np.sin(a*7+seed+i*2.1)+.35*np.sin(a*13+i*1.7)+.25*np.sin(a*23+i)); d = np.hypot((s.X-x)/rx, (s.Y-y)/ry)/e; q = d < 1
        nx, ny = (s.X-x)/rx, (s.Y-y)/ry; best[q] = (nx*.62-ny*.78)[q]; own[q] = i; m |= q
    gx, gy = (s.X-(X0+X1)/2)/((X1-X0)/2), (s.Y-(Y0+Y1)/2)/((Y1-Y0)/2); e = side*(gx*.55-gy*.62)+(1-side)*best; cx, cy = s.X.astype(int), s.Y.astype(int)
    e = e+.11*(hsh((cx+(cy//2) % 2*2)//clump, cy//2, seed) % 5-2)/2+.06*np.sin(s.X*.8+s.Y*.5); k = np.clip(np.digitize(e, (-.46, -.20, .06, .36, .66)), 0, 5); t = np.array([C[c] for c in ramp]); s.a[m] = t[k][m]
    # a mass in front throws a thin shade on the one behind it
    b = np.zeros_like(m); b[1:] = m[1:] & m[:-1] & (own[1:] < own[:-1]) & (own[1:] >= 0); s.a[b & (hsh(cx//2, cy, seed+3) % 4 > 0)] = t[1]; b = np.zeros_like(m); b[:-1] = m[:-1] & ~m[1:]; s.a[b] = t[0]
    r = np.zeros_like(m); r[:, :-1] = m[:, :-1] & ~m[:, 1:]; s.a[r & (gy < .35) & (k >= 3) & (hsh(cy//2, 3, seed) % 3 > 0)] = t[5]
    rng = R(seed+9)
    for _ in range(int(m.sum()*dots/3)):                     # single leaves
        x, y = int(rng.integers(X0, X1)), int(rng.integers(Y0, Y1))
        if not (0 <= y < s.h-1 and 0 <= x < s.w-1) or not m[y, x]: continue
        q = k[y, x]; s.px(x, y, ramp[min(q+1, 5)] if rng.random() < .6 else ramp[max(q-1, 0)]); 
        if m[y, x+1] and rng.random() < .5: s.px(x+1, y, ramp[min(q+1, 5)])
    return m
def trunk(s, x, y0, y1, w0, w1, tones, seed=1, bend=0, root=2):
    """from the ground y0 up to y1; tones dark to light"""
    for y in range(int(y1), int(y0)+1):
        t = (y0-y)/max(y0-y1, 1); w = w0+(w1-w0)*t+(root*max(0, 1-(y0-y)/3.) if root else 0); c = x+bend*math.sin(t*2.4)
        for i in range(int(round(c-w/2)), int(round(c+w/2))):
            q = (i-(c-w/2))/max(w, 1); k = 0 if q < .22 else 1 if q < .55 else 2 if q < .84 else 3; h = int(hsh(i, y//4, seed)) % 7
            if h == 0: k = max(k-1, 0)
            s.px(i, y, tones[k])
BARK = dict(oak=('ln3','bk0','bk1','bk2'), cedar=('ws1','bk0','bk1','or1'), beech=('rs1','rs4','rl1','rl3'), pine=('ws0','ws2','bk0','or0'), pale=('ws1','ta0','ta1','rl1'), willow=('ln4','ta0','ta1','ta2'))
OAK = ('ln4','lf0','lf1','lf3','lf4','lf5'); CHEST = ('lf0','lf1','lf3','lf4','lf5','gr4'); BEECH = ('lf0','gr0','gr2','lf5','gr3','gr5'); CEDAR = ('ln4','pl0','pl0','lf0','lf1','lf3'); PINE = ('ln4','pl0','lf0','lf1','lf2','pl3'); WILLOW = ('lf0','lf1','lf4','lf5','gr3','gr5'); CAM = ('ln4','pl0','pl0','lf0','pl1','lf2'); MUL = ('ln4','pl1','lf1','pl2','lf4','pl3'); SCRUB = ('ta0','lf0','pl1','lf2','ta2','lf5'); VINE = ('ln4','pl0','pl1','pl2','lf4','pl3')

def crown(seed, w, h, trunk_h, ramp, bark, tw=6, n=13, shape='round', side=.62, fork=True):
    rng = R(seed); W_ = w+20; H = h+trunk_h+22; cx, by = W_/2, H-4; s = Spr(W_, H, cx, by); top = by-trunk_h-h; bot = by-trunk_h
    trunk(s, cx+rng.uniform(-1, 1), by, bot-h*.25, tw, tw*.62, BARK[bark], seed, rng.uniform(-1.6, 1.6))
    if fork:
        for d in (-1, 1):
            x0, y0, x1, y1 = cx+d, bot+2, cx+d*w*.26, bot-h*.20
            for i in range(14): t = i/13; [s.px(x0+(x1-x0)*t+k, y0+(y1-y0)*t**.8, BARK[bark][0 if k == 0 else 1 if d < 0 else 2]) for k in range(3)]
    L = []
    for i in range(n):
        t = (i+.5)/n; y = top+h*(.14+.74*t)+rng.uniform(-2, 2)
        half = dict(round=math.sin(math.pi*(.16+.74*t))**.75, tall=math.sin(math.pi*(.10+.72*t))**.9, flat=.62+.38*math.sin(math.pi*(.2+.7*t)), egg=(.35+.65*t)*(1 if t < .8 else .86))[shape]*w/2
        r = w*rng.uniform(.17, .24); x = cx+(half-r*.75)*(1 if i % 2 else -1)*rng.uniform(.55, 1.05); L.append((x, y, r*1.1, r*.86))
    L += [(cx+rng.uniform(-3, 3), top+h*.55, w*.34, h*.32), (cx+w*.10+rng.uniform(-2, 2), top+h*.30, w*.25, h*.22)]; L.insert(0, (cx, top+h*.52, w*.36, h*.40))
    m = lumps(s, L, ramp, seed, cx-w/2, cx+w/2, top, bot, side)
    return s, m, cx, top, bot, rng
DARK = ('ln4','pl0','lf0','lf1','lf3','lf4'); PALE = ('lf0','lf2','lf4','lf5','gr3','gr5')
def oak(seed): return crown(seed, 50+seed % 3*4, 40+seed % 4*3, 17, DARK if seed % 3 == 1 else OAK, 'oak', 8, 14, 'round')[0].outline().trim()
def chestnut(seed):
    s, m, cx, top, bot, rng = crown(seed+50, 44+seed % 3*3, 52+seed % 2*5, 18, PALE if seed % 2 else CHEST, 'oak', 7, 15, 'tall')
    for _ in range(15):                                       # pale hanging flower tassels
        x, y = int(rng.integers(8, s.w-10)), int(rng.integers(top+4, bot-4))
        if m[y, x] and m[y+3, x]: [s.px(x+(j > 1), y+j, 'sa0' if j < 3 else 'or5') for j in range(int(rng.integers(3, 5)))]; s.px(x-1, y+1, 'lf1')
    return s.outline().trim()
def beech(seed): return crown(seed+90, 40+seed % 3*3, 50+seed % 3*4, 24, BEECH, 'beech', 6, 15, 'egg', .55)[0].outline().trim()
def alder(seed): return crown(seed+130, 28+seed % 3*3, 42+seed % 3*3, 12, OAK, 'pale', 5, 11, 'tall')[0].outline().trim()
def mulberry(seed):
    s, m, cx, top, bot, rng = crown(seed+170, 36+seed % 3*4, 25+seed % 2*3, 9, MUL, 'pale', 6, 9, 'flat')
    for _ in range(9):
        x, y = int(rng.integers(8, s.w-8)), int(rng.integers(top+3, bot-1))
        if m[y, x] and m[y+1, x+1]: s.px(x, y, 'rp0'); s.px(x, y+1, 'ln2'); s.px(x+1, y, 'rp1')
    return s.outline().trim()
def camellia(seed):
    s, m, cx, top, bot, rng = crown(seed+210, 27+seed % 3*3, 27+seed % 2*4, 5, CAM, 'pale', 4, 9, 'egg', .7, False)
    for _ in range(9):
        x, y = int(rng.integers(5, s.w-7)), int(rng.integers(top+2, bot-2))
        if m[y, x] and m[y+2, x+2]: [s.px(x+i, y+j, c) for i, j, c in ((0, 0, 'rp2'), (1, 0, 'rp2'), (0, 1, 'rp1'), (1, 1, 'or4'), (2, 1, 'rp2'), (1, 2, 'rp0'), (0, 2, 'rp0'))]
        elif m[y, x]: s.px(x, y, 'lf5')                       # wax shine
    return s.outline().trim()
def willow(seed):
    rng = R(seed+250); w, h = 50+seed % 3*3, 58; s = Spr(w+10, h+8, w/2+5, h+3); cx, by = w/2+5, h+3; trunk(s, cx-1, by, by-30, 7, 5, BARK['willow'], seed, 2.4); top = 5
    L = [(cx+rng.uniform(-2, 2)+dx*w*.27, top+11+abs(dx)*6, w*.24, 10) for dx in (-1, 1, -.4, .5, 0)]; m = lumps(s, L, WILLOW, seed, cx-w/2, cx+w/2, top, top+34, .6)
    x = -w/2                                                 # long hanging twigs, each its own length
    while x < w/2:
        q = abs(x)/(w/2); y0 = top+10+q*q*10+rng.uniform(-2, 3); ln = (28-8*q)*rng.uniform(.62, 1.12); e = x/(w/2)
        for j in range(int(ln)):
            X, Y = cx+x+math.sin(j*.22+x)*.9+e*j*.10, y0+j; 
            if Y < by-3: k = 1+int(2.2+e*1.8-j/ln*1.2+(hsh(int(x), j//3, seed) % 3-1)*.6); k = max(0, min(5, k)); s.px(X, Y, WILLOW[k]); (j % 5 < 3) and s.px(X+1, Y, WILLOW[max(k-1, 0)])
        x += rng.uniform(1.6, 3.1)
    return s.outline().trim()
def cedar(seed, h=104, w=30, tw=7):
    """Japanese cedar: straight red trunk, narrow spire of drooping cushions"""
    rng = R(seed+290); s = Spr(w+14, h+10, w/2+7, h+4); cx, by = w/2+7, h+4; bare = int(h*.20); trunk(s, cx, by, by-h*.90, tw, 1.5, BARK['cedar'], seed, rng.uniform(-.8, .8), 3)
    for y in range(int(by-bare), int(by)): 
        if y % 3 == seed % 3: s.px(cx-tw*.2+rng.integers(0, 2), y, 'ws1')
    tiers(s, cx, by-h, by-bare, w, seed, rng); return s.outline().trim()
def tiers(s, cx, top, bot, w, seed, rng, gap=9.5):
    """branches of a cedar: many short boughs hanging in tufts, each row shading the one below"""
    H = bot-top; n = int(H/gap); rows = []
    for k in range(n, -1, -1):
        t = k/n; y = top+H*t**.94*.93; half = (w/2)*(.13+.87*t**.74)*rng.uniform(.88, 1.10); x = -half
        while x < half:
            bw = rng.uniform(4.5, 8); q = (x+bw/2)/half; rows.append((y+abs(q)**1.4*gap*.62+rng.uniform(-1.4, 1.4), x, min(bw, half-x+1.5), rng.uniform(.8, 1.25), q, k, t)); x += bw*.80
    for y, x, bw, ln, q, k, t in rows:
        L = (gap*1.10+3)*ln*(.92+.08*min(1, t*3))
        for i in range(int(round(bw))):
            u = (i+.5)/bw; d = L*(1-abs(u-.5)**1.6*2.0); x0 = cx+x+i
            for j in range(int(max(d, 2))):
                v = j/max(L, 1); e = q*.62+(u-.5)*.55+(.40-v)*.75-(.5-t)*-.10+.12*(hsh(int(x0)//2, int(y+j)//2, seed) % 3-1); c = 0 if e < -.52 else 1 if e < -.10 else 3 if e < .22 else 4 if e < .60 else 5
                if j >= int(d)-1: c = min(c, 1)
                s.px(x0, y+j, ('ln4','pl0','pl0','lf0','lf1','lf3')[c])
def giant(seed=1):
    """thousand-year cedar: buttressed trunk, broken top, a crown far above your head"""
    h, w = 172, 62; rng = R(seed+333); s = Spr(w+20, h+12, w/2+10, h+5); cx, by = w/2+10, h+5; trunk(s, cx, by, by-h*.93, 21, 2, BARK['cedar'], seed, 1.2, 0)
    for d, ln in ((-1, 13), (1, 12), (-.35, 5), (.45, 6)):     # roots
        for j in range(16): q = 1-j/16; [s.px(cx+d*(8+ln*q*q)+k-2, by-j+abs(d)*-1+2, BARK['cedar'][0 if k == 0 else 1 if d < 0 else 2 if k < 3 else 3]) for k in range(4)]
    for x0 in (-6, -2, 1, 5):
        for y in range(int(by-h*.42), int(by-1)): 
            if (y+x0*5) % 13 < 9: s.px(cx+x0+math.sin(y*.13+x0)*1.2, y, 'ws1' if x0 < 1 else 'bk0')
    for y in range(int(by-19), int(by-8)): [s.px(cx+x, y, 'ln0' if abs(x+1) < 2 else 'ln3') for x in range(-3, 2) if ((x+1)/3)**2+((y-by+13)/6)**2 < 1]
    tiers(s, cx, by-h, by-h*.36, w, seed, rng, 13); return s.outline().trim()
def blackpine(seed, lean=6, h=62):
    """shore pine: crooked trunk leaning away from the sea wind, flat needle pads with gaps"""
    rng = R(seed+370); w = 58; g = int(max(8, lean*1.7)); s = Spr(w+16+g*2, h+26, w/2+8+g, h+20); cx, by = w/2+8+g, h+20; f = lambda t: cx+lean*(t**1.3)*1.6+math.sin(t*5+seed)*2.4*(1-t*.3)-lean*.4
    for y in range(int(by-h*.86), int(by)+1):
        t = (by-y)/h; c = f(t); wd = 6.5*(1-t)+2+(max(0, 3-(by-y))*.8)
        for i in range(int(round(c-wd/2)), int(round(c+wd/2))): q = (i-c+wd/2)/wd; k = 0 if q < .25 else 1 if q < .55 else 2 if q < .82 else 3; s.px(i, y, BARK['pine'][max(k-1, 0) if hsh(i//2, y//3, seed) % 4 == 0 else k])
    pads = [(.42, -1, 13), (.50, 1, 14), (.64, -1, 12.5), (.70, 1, 14), (.84, -.6, 11), (.88, .8, 12), (.98, .1, 12)]; L = []
    for t, d, r in pads:
        r *= rng.uniform(.82, 1.12); x, y = f(t)+d*r*rng.uniform(.75, 1.05), by-h*t+rng.uniform(-1, 1); x0 = f(t-.07); y0 = by-h*(t-.07)
        for i in range(12): q = i/11; s.px(x0+(x-x0)*q, y0+(y+2-y0)*q, 'ws2'); s.px(x0+(x-x0)*q, y0+(y+1-y0)*q, 'bk0' if d > 0 else 'ws1')
        L += [(x-r*.45, y+1, r*.6, 4.6), (x+r*.45, y+.6, r*.6, 4.4), (x, y-1.8, r*.62, 4.8)]
    m = lumps(s, L, PINE, seed, cx-w/2, cx+w/2, by-h, by-h*.34, .42, 2, .12, .26)
    for y in range(s.h-1):                                    # needles stick up along the pad tops
        for x in range(s.w):
            if y and m[y, x] and not m[y-1, x] and hsh(x, y, seed) % 3 == 0: s.px(x, y-1, 'lf1' if s.a[y, x] in (C['lf2'], C['pl3'], C['lf1']) else 'pl0')
    return s.outline().trim()
def bamboo(seed):
    rng = R(seed+410); w, h = 40, 80; s = Spr(w+18, h+10, w/2+9, h+4); cx, by = w/2+9, h+4; st = sorted((float(rng.uniform(-13, 13)), float(rng.uniform(-5, 2)), float(rng.uniform(.70, 1)), float(rng.uniform(-9, 10))) for _ in range(7+seed % 3)); st.sort(key=lambda q: q[1]); pts = []
    for x, dy, k, b in st:
        L = int(h*k*.94); tone = (('pl1','lf3','gr3'), ('lf0','lf4','pl3'), ('ta0','ta2','sa0'))[int(rng.integers(0, 12)) % 5 % 3]; node = int(rng.integers(7, 10)); at = lambda j: cx+x+b*(j/L)**3.0
        for j in range(L):
            X, Y = at(j), by+dy-j; n = j % node == node-1; s.px(X-1, Y, 'ln4' if n else tone[0]); s.px(X, Y, 'lf0' if n else tone[1]); j < L*.75 and s.px(X+1, Y, 'wh2' if n else tone[2] if j % node < node-2 else tone[1])
        pts += [(at(j), by+dy-j, j/L) for j in range(int(L*.46), L, 4)]
    s.outline()
    for X, Y, t in sorted(pts, key=lambda q: -q[1]):          # sprays of narrow leaves, pointing down and out
        for _ in range(3):
            d = rng.choice((-1, 1)); n = int(rng.integers(3, 7)); y0 = Y+rng.uniform(-3, 3); c = ('lf0','lf1','lf4','pl3','gr3')[min(4, max(0, int(rng.uniform(.6, 3.4)+(X-cx)/14+t*1.2+d*.5)))]
            for j in range(n): s.px(X+d*(j+1), y0+j*j*.10+(j > 1), c); j in (1, 2) and s.px(X+d*(j+1), y0+j*j*.10+1+(j > 1), 'pl0' if d < 0 else 'lf1')
    return s.trim()
def vines(seed):
    """0,3: a tree swallowed by vines  1,4: a heap over rocks with runners  2,5: ropes hanging between two bare trunks"""
    k, rng = seed % 3, R(seed+450)
    def leaf(s, x, y, c, d): [s.px(x+i, y+j, q) for i, j, q in ((0, 0, c), (1, 0, c), (0, 1, d), (1, 1, c), (-1, 0, d), (0, 2, d))]
    if k == 0:
        s, m, cx, top, bot, _ = crown(seed+451, 40, 34, 26, VINE, 'pale', 6, 12, 'round')
        s.outline()
        for x in np.arange(cx-19, cx+19, 3.3):
            y0 = bot-8+abs(x-cx)*-.32; ln = rng.uniform(7, 31)
            for j in range(int(ln)): s.px(x+math.sin(j*.35+x)*1.2, y0+j, 'pl0' if x < cx-4 else 'pl1' if j % 4 else 'pl2')
            for j in range(3, int(ln), 4): leaf(s, x+(j % 8 > 3)*2-1, y0+j, 'pl2' if x < cx else 'lf4', 'pl0' if x < cx else 'pl1')
        for y in range(int(bot-4), int(s.oy)): X = cx+4.2*math.sin(y*.36+seed); (math.cos(y*.36+seed) > -.35) and (s.px(X, y, 'pl2'), s.px(X-1, y, 'pl0'))
        return s.trim()
    elif k == 1:
        w = 50; s = Spr(w+14, 44, w/2+7, 38); cx, by = w/2+7, 38
        L = [(cx+dx*w*.5, by-hy, r, r*.72) for dx, hy, r in ((-.62, 8, 9), (.60, 7, 9), (-.3, 15, 10), (.34, 14, 11), (0, 22, 11), (-.42, 7, 9), (.12, 9, 12), (.42, 6, 8))]; m = lumps(s, L, VINE, seed, cx-w/2, cx+w/2, by-32, by, .6)
        for _ in range(16): x, y = rng.uniform(9, w+4), rng.uniform(8, 33); m[int(y), int(x)] and leaf(s, x, y, 'pl3' if x > cx else 'lf4', 'pl0')
        for _ in range(4): x, y = rng.uniform(14, w-2), rng.uniform(12, 26); m[int(y), int(x)] and [s.px(x, y+j, c) for j, c in enumerate(('rp4', 'rp2', 'rp3', 'rp1', 'rp0'))]
        for d in (-1, 1): [s.px(cx+d*(w*.38+j), by-1+math.sin(j*.7)*1.2, 'pl1') for j in range(11)]; leaf(s, cx+d*(w*.38+9), by-3, 'pl2', 'pl0')
    else:
        s = Spr(64, 80, 32, 75); by = 75; trunk(s, 14, by-3, 12, 6, 4, BARK['pale'], seed, 2); trunk(s, 50, by, 8, 7, 4, BARK['willow'], seed+1, -2)
        for a, b, sag, c in ((16, 20, 22, 0), (22, 30, 27, 1), (30, 26, 18, 2)):
            for i in range(120): t = i/119; x = 15+34*t; y = a+(b-a)*t+sag*4*t*(1-t); s.px(x, y, 'wl0'); s.px(x, y+1, 'wl2' if t > .5 else 'ws1'); i % 17 == 8 and leaf(s, x, y+2, 'lf4' if t > .4 else 'pl2', 'pl0')
        L = [(13, 14, 11, 7), (50, 11, 12, 8), (24, 18, 8, 5), (41, 17, 8, 5)]; lumps(s, L, VINE, seed, 2, 62, 4, 26, .5); s.outline()
        for x, y0, ln in ((8, 18, 22), (18, 20, 17), (45, 18, 26), (55, 16, 20), (59, 14, 10)): [s.px(x+math.sin(j*.4+x), y0+j, 'pl0' if x < 30 else 'pl2') for j in range(ln)]; [leaf(s, x+(j % 8 > 3)*2-1, y0+j, 'lf4' if x > 30 else 'pl2', 'pl0') for j in range(3, ln, 4)]
        for c in (14, 50): [(math.cos(y*.4+c) > -.3) and (s.px(c+3.6*math.sin(y*.4+c), y, 'pl2'), s.px(c-1+3.6*math.sin(y*.4+c), y, 'pl0')) for y in range(26, by-2)]
        return s.trim()
    return s.outline().trim()
def bush(seed, ramp=SCRUB, w=22, h=14, berries=None):
    rng = R(seed+490); w += seed % 3*3; s = Spr(w+10, h+9, w/2+5, h+5); cx, by = w/2+5, h+5; L = [(cx+rng.uniform(-.34, .34)*w, by-h*rng.uniform(.28, .72), w*rng.uniform(.17, .27), h*rng.uniform(.24, .34)) for _ in range(8)]+[(cx, by-h*.36, w*.36, h*.36)]; m = lumps(s, L, ramp, seed, cx-w/2, cx+w/2, by-h, by, .6, 2, .16, .26)
    for _ in range(5):
        x = cx+rng.uniform(-.4, .4)*w; [s.px(x+(j*rng.uniform(-.2, .3)), by-h*.8-j, ramp[3]) for j in range(int(rng.integers(1, 4)))]
        if berries: y = by-rng.uniform(.2, .8)*h; m[int(y), int(x)] and (s.px(x, y, berries), s.px(x+1, y, berries))
    return s.outline().trim()
STONE = dict(lava=('rs0','rs1','rs2','rs3','rs4','rl1'), granite=('rs2','ta0','rl0','rl1','rl2','rl4'), reef=('rs4','rl0','rl2','rl3','wh1','wh2'))
def stone(seed, kind='granite', w=20, h=14):
    """a boulder that broke the way its rock breaks: lava in sharp blocks, granite rounded, reef in worn layers"""
    rng = R(seed*7+{'lava': 1, 'granite': 2, 'reef': 3}[kind]); s = Spr(w+14, h+14, w/2+7, h+6); cx, by = w/2+7, h+8; t = STONE[kind]; m = np.zeros((s.h, s.w), bool); e = np.zeros((s.h, s.w)); foot = by-((s.X-cx)/(w*.5))**2*h*.24-1.1*np.abs(np.sin(s.X*.9+seed*2)); cxi, cyi = s.X.astype(int), s.Y.astype(int)
    if kind == 'granite':
        for x, y, rx, ry in ((0, .42, .44, .46), (-.27, .32, .25, .30), (.27, .34, .25, .33), (rng.uniform(-.14, .14), .66, .26, .30)): q = s.disc(cx+x*w, by-y*h, rx*w, ry*h); m |= q; e[q] = ((s.X-cx-x*w)/(rx*w)*.55-(s.Y-by+y*h)/(ry*h)*.75)[q]
    else:                                                    # a few leaning blocks, each with a left, right and top side
        for i, (dx, dy, k) in enumerate(((-.26, .14, .66), (.28, .10, .62), (.02, .02, 1.0), (-.34, 0, .42), (.36, 0, .40))):
            k *= rng.uniform(.86, 1.08); bw = w*(.27 if i < 3 else .19)*rng.uniform(.9, 1.15); x = cx+(dx+rng.uniform(-.05, .05))*w; b = by-dy*h; hh = h*k*.80; ln = rng.uniform(-.18, .18)*hh; top = b-hh; rd = 1.8 if kind == 'reef' else 0
            body = s.mask([(x-bw, b), (x-bw+ln+rd, top+3), (x+ln, top+5.5), (x+bw+ln-rd, top+2), (x+bw, b)]); left = body & (s.X < x+ln*(b-s.Y)/max(hh, 1)-bw*.12); cap = s.mask([(x-bw+ln+rd, top+3), (x-bw*.15+ln, top-1), (x+bw+ln-rd, top+2), (x+ln, top+5.5)]); m |= body | cap; e[body] = .12; e[left] = -.42; e[cap] = .72
    e = e+.10*(hsh(cxi//2, cyi//2, seed) % 3-1); m &= s.Y < foot; k = np.clip(np.digitize(e, (-.5, -.22, .14, .5, .82)), 0, 5); s.a[m] = np.array([C[c] for c in t])[k][m]
    if kind == 'reef': r = m & ((s.Y+np.sin(s.X*.4+seed)).astype(int) % 4 == 0) & (e < .5) & (hsh(cxi//4, cyi, seed) % 4 > 0); s.a[r] = C[t[1]]; [m[int(y), int(x)] and (s.px(x, y, t[0]), s.px(x+1, y, t[1])) for x, y in zip(rng.uniform(6, w+4, 5), rng.uniform(7, h+4, 5))]
    if kind == 'granite': [m[int(y), int(x)] and s.px(x, y, ('sk2', 'wh2', 'ta0')[i % 3]) for i, (x, y) in enumerate(zip(rng.uniform(6, w+4, 16), rng.uniform(6, h+4, 16)))]
    s.fill(m & (s.Y > foot-1.4), t[0]); mo = m & (np.sin(s.X*.7+seed)+np.sin(s.Y*.9+seed*2) > 1.25) & (e < .6) & (e > -.4); kind != 'reef' and s.fill(mo, 'pl1' if kind == 'granite' else 'lf0'); return s.outline().trim()
def driftwood(seed):
    s = Spr(46, 24, 22, 17); rng = R(seed+520)
    def limb(x0, y0, x1, y1, w0, w1):
        for i in range(60):
            t = i/59; x, y = x0+(x1-x0)*t, y0+(y1-y0)*t+math.sin(t*4+seed)*1.0; w = w0+(w1-w0)*t
            for j in range(int(w)+1): s.px(x, y-w/2+j, ('rl4', 'rl3', 'rl2', 'rl0', 'rs3')[min(4, int(j/w*5))])
    limb(5, 16, 38, 9, 5, 3.4) if seed % 2 else limb(6, 9, 39, 15, 4, 5); limb(20, 11, 27, 3, 2.4, 1.2); limb(30, 11, 40, 6, 2.2, 1); [s.px(rng.integers(8, 34), rng.integers(9, 15), 'rs4') for _ in range(9)]; return s.outline().trim()
def fallen(seed):
    s = Spr(58, 30, 28, 23); rng = R(seed+560); up = seed % 2
    for i in range(130):
        t = i/129; x, y = 6+44*t, (21-13*t if up else 9+11*t)
        for j in range(8): s.px(x, y-4+j, ('bk2', 'or0', 'bk1', 'bk0', 'bk0', 'ln3', 'ws0', 'ws0')[j]); hsh(int(x)//3, j, seed) % 6 == 0 and s.px(x, y-4+j, 'ln3')
        if 20 < i < 105 and np.sin(i*.17+seed)+np.sin(i*.07) > .1: s.px(x, y-4, 'pl2'); s.px(x, y-3, 'pl1'); i % 3 == 0 and s.px(x, y-5, 'pl3')
    ex, ey = (50, 8) if up else (50, 20); s.fill(s.disc(ex, ey, 2.8, 4.4), 'wl4'); s.fill(s.disc(ex, ey, 1.8, 3), 'wl5'); s.fill(s.disc(ex, ey, .8, 1.4), 'wl2')
    for x in (15, 19, 33): [s.px(x+i, (21-13*(x-6)/44 if up else 9+11*(x-6)/44)-1+j, c) for i, j, c in ((0, 0, 'wh2'), (1, 0, 'wh2'), (2, 0, 'rl2'), (0, 1, 'rl1'), (1, 1, 'rl1'))]
    return s.outline().trim()
def fern(seed):
    rng = R(seed+600); s = Spr(34, 22, 17, 18)
    for a in np.linspace(-1.25, 1.25, 8):
        L = rng.uniform(9, 14); a += rng.uniform(-.12, .12)
        for i in range(int(L)): t = i/L; x, y = 17+math.sin(a)*i, 17-math.cos(a)*i*.85+t*t*5; s.px(x, y, 'lf1' if a < 0 else 'lf3'); w = (1-t)*3.2; [s.px(x+d*w*.5, y+abs(d)*.6, ('pl0', 'lf1', 'lf4', 'pl3')[min(3, max(0, int(1.6+a*1.1+t)))]) for d in (-1, 1)]
    return s.trim()
def grass(seed): return W.tuft(seed, 7+seed % 3, 9+seed % 4)
def spr_all():
    """every sprite of the wild island, by name"""
    P = {}
    for i in range(3): P['oak%d' % i] = N.tree((3, 5, 8)[i], None)
    for i in range(3, 6): P['oak%d' % i] = oak(i)
    for n, f, k in (('chestnut', chestnut, 4), ('beech', beech, 4), ('alder', alder, 3), ('mulberry', mulberry, 4), ('camellia', camellia, 4), ('willow', willow, 3), ('bamboo', bamboo, 5), ('vine', vines, 6), ('fern', fern, 3), ('grass', grass, 5), ('drift', driftwood, 2), ('fallen', fallen, 2)):
        for i in range(k): P['%s%d' % (n, i)] = f(i)
    for i in range(5): P['cedar%d' % i] = cedar(i, 92+i*7, 27+i % 3*3)
    for i in range(2): P['giant%d' % i] = giant(i)
    for i in range(5): P['pine%d' % i] = blackpine(i, (7, 4, 9, 2, 6)[i], (58, 66, 50, 70, 62)[i])
    for i in range(4): P['scrub%d' % i] = bush(i); P['shrub%d' % i] = bush(i+10, OAK, 20, 13, ('rp2', None, 'or3', None)[i])
    for k in STONE:
        for i, (w, h) in enumerate(((15, 10), (22, 15), (30, 22), (18, 17))): P['%s%d' % (k, i)] = stone(i+1, k, w, h)
    for i in range(3): P['reed%d' % i] = W.tuft(i+20, 11+i, 17+i, True)
    for i in range(5): P['flower%d' % i] = W.flowers(i, i)
    P['stump0'] = W.stump(); return P
def sheet(P, names, w=460, bg='gr4', gap=6):
    x, y, rh, at = gap, gap, 0, []
    for n in names:
        s = P[n]
        if x+s.w+gap > w: x = gap; y += rh+gap; rh = 0
        at.append((n, x, y)); x += s.w+gap; rh = max(rh, s.h)
    t = Spr(w, y+rh+gap); t.a[:] = C[bg]
    for n, x, y in at: t.blit(P[n], x+P[n].ox, y+P[n].oy)
    return t
if __name__ == '__main__':
    import sys, time; t = time.time(); o = sys.argv[1]; P = spr_all(); P['old_tree'] = N.tree(3); P['old_pine'] = W.pine(1); print(len(P), 'drawings', round(time.time()-t, 1), 's')
    pix.write(o+'/t1.png', pix.up(RGB[sheet(P, ['old_tree', 'old_pine']+['oak3', 'oak4', 'chestnut0', 'chestnut1', 'beech0', 'beech1', 'alder0', 'mulberry0', 'mulberry1', 'camellia0', 'camellia1', 'willow0', 'willow1']).a], 3))
    pix.write(o+'/t2.png', pix.up(RGB[sheet(P, ['cedar0', 'cedar3', 'giant0', 'pine0', 'pine1', 'pine2', 'bamboo0', 'bamboo1', 'vine0', 'vine1', 'vine2', 'vine3', 'vine4']).a], 3))
    pix.write(o+'/t3.png', pix.up(RGB[sheet(P, [n for n in P if n[:-1] in ('scrub', 'shrub', 'lava', 'granite', 'reef', 'drift', 'fallen', 'fern', 'grass', 'reed', 'flower')]).a], 3))
