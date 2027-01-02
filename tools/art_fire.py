"""Fire that moves like fire: hot in the middle, tongues that run upwards, tear off and go out. Every flame is a ring of pictures, so it never jumps.
How: a hill of heat, highest just above the wood. A pattern of hot and cool patches drifts up through it and eats into its edge, more the higher it gets. The heat of a point picks one of five colours."""
import numpy as np
from sprite import *
HEAT = ((.16, 'or1'), (.26, 'or2'), (.45, 'or4'), (.68, 'or5'), (.94, 'wh3'))
def patches(seed, nx, ny):
    """soft random patches that repeat after ny rows, so a flame that has drifted through them all starts again"""
    g = np.random.default_rng(seed).random((ny, nx))
    def at(x, y):
        x0, y0 = np.floor(x).astype(int), np.floor(y).astype(int); a, b = x-x0, y-y0; a, b = a*a*(3-2*a), b*b*(3-2*b); G = lambda i, j: g[j % ny, i % nx]
        return (G(x0, y0)*(1-a)+G(x0+1, y0)*a)*(1-b)+(G(x0, y0+1)*(1-a)+G(x0+1, y0+1)*a)*b
    return at
def flames(n, w, h, seed, cell=(4.2, 7.), tongues=3, calm=1.):
    """n pictures of a flame w wide and h high: arrays of colours, -1 is nothing. The middle of the last row is where it stands"""
    W, T = int(w)+7, int(h*1.3)+4; X, Y = np.meshgrid(np.arange(W)+.5-W/2, T-1-np.arange(T)+.5); ny = 4; big, small = patches(seed, 9, ny), patches(seed+1, 13, ny*2); out = []
    for f in range(n):
        t = f/n*ny; q = Y/h; sway = (big(np.full_like(X, 3.3), q*1.6-t+40)-.5)*w*.34*q
        x = (X-sway)/(w/2); body = np.clip(1-np.abs(x)**1.7/np.clip(.86+.9*np.minimum(q, .2)-.85*np.maximum(q-.2, 0), .1, 2)**1.7, 0, 1)      # narrower towards the top
        nar = 1+.5*np.clip(q, 0, 1.2); a = big(X*nar/cell[0]+20, Y/cell[1]-t+40); b = small(X*nar/cell[0]*1.9+20, Y/cell[1]*2-t*2+40)
        heat = body*(1.2-.92*q)+(a-.5)*(.3+1.25*q)*calm+(b-.5)*(.12+.5*q)*calm-.05; heat[body <= 0] = 0; heat *= np.clip(Y/1.6+.35, 0, 1)
        im = np.full((T, W), -1, int)
        for lim, c in HEAT: im[heat > lim] = C[c]
        # a single point of fire is a spark: bright, not dark
        for y in range(1, T-1):
            for i in range(1, W-1):
                if im[y, i] >= 0 and not any(im[y+d, i+e] >= 0 for d, e in ((0, 1), (1, 0), (0, -1), (-1, 0))): im[y, i] = C['or4'] if (y*7+i*3+seed) % 3 else -1
        # no holes: what is shut in on all sides glows darker
        e = im < 0; m = np.zeros_like(e); m[0] = m[:, 0] = m[:, -1] = True
        while True:
            g = m.copy(); g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]; g &= e
            if (g == m).all(): break
            m = g
        im[e & ~m & (Y > 1)] = C['or2']
        for _ in range(3): g = np.pad(im >= 0, 1); im[(im < 0) & (g[:-2, 1:-1]*1+g[2:, 1:-1]+g[1:-1, :-2]+g[1:-1, 2:] > 2)] = C['or2']      # nor narrow slits
        out.append(im)
    return out
def parts(im):
    """the flame that stands on the wood, and the bits that have torn off"""
    m = np.zeros(im.shape, bool); m[-3:] = im[-3:] >= 0
    while True:
        g = m.copy(); g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]; g &= im >= 0
        if (g == m).all(): break
        m = g
    return np.where(m, im, -1), np.where(m, -1, im)
def lay(s, im, x, y):
    """puts one flame into a picture, standing at x, y"""
    h, w = im.shape; x0, y0 = int(round(x-w/2)), int(round(y))-h+1
    for j in range(h):
        for i in range(w):
            if im[j, i] >= 0: s.px(x0+i, y0+j, int(im[j, i]))
def alone(im, line=True):
    """a flame by itself, to be laid over something that burns"""
    h, w = im.shape; a, b = parts(im); s = Spr(w+2, h+2, w//2+1, h); lay(s, a, w//2+1, h); s = s.outline() if line else s; lay(s, b, w//2+1, h); return s
def size(L):
    """the pictures of one flame take turns in one place, so they are cut alike"""
    x0, x1, y0, y1 = [f(g) for f, g in ((min, [np.where(q.a >= 0)[1].min() for q in L]), (max, [np.where(q.a >= 0)[1].max()+1 for q in L]), (min, [np.where(q.a >= 0)[0].min() for q in L]), (max, [np.where(q.a >= 0)[0].max()+1 for q in L]))]; out = []
    for q in L: t = Spr(int(x1-x0), int(y1-y0), int(q.ox-x0), int(q.oy-y0)); t.a = q.a[y0:y1, x0:x1].copy(); out.append(t)
    return out
# ---------- smoke: a puff swells, its lee side thins out, a hook is left, then crumbs. Light from the upper right
def puff(seed, r, stage, of=8):
    g = np.random.default_rng(seed); q = stage/(of-1); n = 17; s = Spr(n, n, n//2, n//2); c = n/2; X, Y = s.X-c+.0, s.Y-c+.0
    R = r*(.42+.58*min(1, q*2.2)); m = np.zeros((n, n), bool); L = [(0, 0, R*.86)]+[(np.cos(a)*R*.5, np.sin(a)*R*.42, R*g.uniform(.45, .62)) for a in g.uniform(0, 6.28)+np.arange(3)*2.1]
    for x, y, k in L: m |= (X-x)**2+(Y-y)**2 <= k*k
    if q > .4: e = (q-.4)/.6; a = g.uniform(2.2, 3.6); m &= (X-np.cos(a)*R*(1.25-e*.95))**2+(Y+np.sin(a)*R*(1.25-e*.95)*-1)**2 > (R*(.35+.62*e))**2
    if q > .8: m &= ((s.X.astype(int)*3+s.Y.astype(int)*5+seed) % 4 > 0)
    light = (X-Y)/max(R, 1); s.a[m] = np.where(light > .55, C['sg1'], np.where(light > -.75, C['sg0'], C['sk2']))[m]
    return s.trim() if m.any() else None
N = 12
def everything():
    P = {}
    for k, w, h, seed, n, cell in (('hearth', 13, 12, 3, N, (3.4, 5)), ('kiln', 14, 10, 8, N, (3.4, 5)), ('furnace', 12, 13, 2, N, (3.4, 5))):
        for i, q in enumerate(size([alone(im, k != 'hearth') for im in flames(n, w, h, seed, cell)])): P['flame_%s%d' % (k, i)] = q
    for k, r in (('puff', 4.6), ('wisp', 2.7)):
        for v in range(3):
            last = None
            for i in range(8): last = puff(v*7+1, r, i) or last; P['%s%d_%d' % (k, v, i)] = last
    return P
