"""Pixel grid with depth. Every surface knows where it is in the world, so overlaps, 1px lines and hard cast shadows come from
real positions. Output is still palette indexes only: no blending, no smoothing."""
import numpy as np
from sprite import *
LU, LV = .0112, .0262          # sun: per px of height, tiles moved toward the light (matches the measured shadow offset)
def hsh(a, b=0, s=0): return ((np.asarray(a).astype(np.int64)*73856093) ^ (np.asarray(b).astype(np.int64)*19349663) ^ (s*83492791)) & 0xffff
class Iso(Spr):
    def __init__(s, w, h, ox, oy):
        super().__init__(w, h, ox, oy); s.F = np.full((h, w), -1e9); s.id = np.zeros((h, w), int); s.k = 0; s.pu, s.pv, s.pz = (np.zeros((h, w)) for _ in range(3)); s.lit = np.zeros((h, w), bool); s.occ = []
    def plane(s, kind, c, warp=None):
        X, Y = s.X-s.ox, s.Y-s.oy; Y0 = Y
        for _ in range(4 if warp else 1):
            if kind == 'L': u = np.full_like(X, c); v = (X-14*c)/12; z = -8*c+8*v-Y
            if kind == 'R': v = np.full_like(X, c); u = (X-12*c)/14; z = -8*u+8*c-Y
            if kind == 'T': u = (8*X-12*(Y+c))/208; v = (8*X+14*(Y+c))/208; z = np.full_like(X, c)
            if kind == 'Sv': a, k = c; v = (Y+a+8*X/14)/(96/14+8-k); u = (X-12*v)/14; z = a+k*v
            if kind == 'Su': a, k = c; u = (8*X/12-a-Y)/(8+112/12+k); v = (X-14*u)/12; z = a+k*u
            if warp: w = warp(u, v); Y = Y0+w
        return u, v, z+(w if warp else 0)
    def put(s, kind, c, mask, tex, warp=None, gid=None, bias=0., lit=None):
        """mask(u,v,z) -> bool, tex(u,v,z) -> palette index array (or name); nearest surface wins"""
        u, v, z = s.plane(kind, c, warp); m = mask(u, v, z); f = -12*u+14*v+z+bias; q = m & (f > s.F+1e-6); t = tex(u, v, z) if callable(tex) else tex
        if isinstance(t, str): t = np.full(q.shape, C[t])
        q &= t >= 0
        if gid is None: s.k += 1; gid = s.k
        s.a[q] = t[q]; s.F[q] = f[q]; s.id[q] = gid; s.pu[q] = u[q]; s.pv[q] = v[q]; s.pz[q] = z[q]; s.lit[q] = (kind != 'L') if lit is None else lit; return gid
    def box(s, u0, v0, u1, v1, z0, z1, top, right, left, hi=None, hil=None, gid=None, occ=True):
        """solid block, three visible faces, 1px lit upper edges"""
        n = lambda t: t if callable(t) else (lambda u, v, z: np.full(u.shape, C[t])); T, R_, L_ = n(top), n(right), n(left)
        if hi: r0 = R_; R_ = lambda u, v, z: np.where(z > z1-1.01, C[hi], r0(u, v, z))
        if hil: l0 = L_; L_ = lambda u, v, z: np.where(z > z1-1.01, C[hil], l0(u, v, z))
        g = s.put('T', z1, lambda u, v, z: (u >= u0) & (u <= u1) & (v >= v0) & (v <= v1), T, gid=gid); s.put('R', v1, lambda u, v, z: (u >= u0) & (u <= u1) & (z >= z0) & (z <= z1), R_, gid=g); s.put('L', u0, lambda u, v, z: (v >= v0) & (v <= v1) & (z >= z0) & (z <= z1), L_, gid=g)
        if occ: s.occ.append(('T', z1, u0, u1, v0, v1))
        return g
    def cap(s, kind, c, a0, z0, r, seed=0):
        """round sawn log end with rings"""
        rho = r/14.5; key = ('wl5','wl3','wl4','ln3') if kind == 'R' else ('ws4','ws1','ws3','ln2')
        d = lambda u, v, z: np.sqrt((((u if kind == 'R' else v)-a0)/rho)**2+((z-z0)/r)**2)
        return s.put(kind, c, lambda u, v, z: d(u, v, z) <= 1, lambda u, v, z: np.select([d(u,v,z) < .32, d(u,v,z) < .52, d(u,v,z) < .8], [C[key[(seed+1)%2]], C[key[1]], C[key[2]]], C[key[3]]), bias=.5)
    def post(s, u, v, z0, z1, w=5, key=('ln3','wl0','wl1','wl2','wl4','wl3','wl1')):
        """upright log: round shading across its width, a few bark nicks"""
        x, y = s.P(u, v); x = int(round(x-w/2)); s.k += 1
        for j in range(int(z0), int(z1)):
            for i in range(w):
                yy = int(np.floor(y-j)); xx = x+i; f = -12*u+14*v+j
                if 0 <= yy < s.h and 0 <= xx < s.w and f > s.F[yy, xx]:
                    c = key[int((i+.5)/w*len(key))]; n = hsh(j//3, i, 5+x) % 17
                    if n == 0 and 0 < i < w-1: c = 'wl0'
                    s.a[yy, xx] = C[c]; s.F[yy, xx] = f; s.id[yy, xx] = s.k; s.pu[yy, xx], s.pv[yy, xx], s.pz[yy, xx] = u, v, j; s.lit[yy, xx] = True
    def stamp(s, u, v, z, rows, key, dx=0, dy=0, bias=2.):
        """small hand-drawn detail placed at a world point"""
        x, y = s.P(u, v, z); x, y = int(round(x+dx)), int(round(y+dy)); s.k += 1; f = -12*u+14*v+z+bias
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch in key and 0 <= y+j < s.h and 0 <= x+i < s.w and f > s.F[y+j, x+i]: s.a[y+j, x+i] = ci(key[ch]); s.F[y+j, x+i] = f; s.id[y+j, x+i] = s.k; s.lit[y+j, x+i] = False
    def sprite(s, o, u, v, z=0):
        """stand a finished sprite in the world: nearer posts and walls still cover it"""
        bx, by = s.P(u, v, z); x0, y0 = int(round(bx-o.ox)), int(round(by-o.oy)); s.k += 1
        for j, i in zip(*np.where(o.a >= 0)):
            y, x = y0+j, x0+i; f = -12*u+14*v+z+max(0, o.oy-j)
            if 0 <= y < s.h and 0 <= x < s.w and f > s.F[y, x]: s.a[y, x] = o.a[j, i]; s.F[y, x] = f; s.id[y, x] = s.k
    def shadows(s):
        # the sun, plus a second steeper test: ground right under a roof stays dark too
        sh = np.zeros((s.h, s.w), bool)
        for o, g in [(o, g) for o in s.occ for g in (1., .25)]:
            LU, LV = g*globals()['LU'], g*globals()['LV']; k = o[0]; u, v, z = s.pu, s.pv, s.pz
            if k == 'T': t = o[1]-z
            elif k == 'Sv': a, q = o[1]; t = (a+q*v-z)/(1-q*LV)
            else: a, q = o[1]; t = (a+q*u-z)/(1-q*LU)
            U_, V_ = u+LU*t, v+LV*t; sh |= (t > 2.2) & (U_ > o[2]) & (U_ < o[3]) & (V_ > o[4]) & (V_ < o[5])
        sh &= s.lit & (s.a >= 0); cast(s, sh); return sh
    def lines(s, thr=3.):
        """1px line on the farther surface wherever two objects overlap, coloured from the nearer one"""
        a, out = s.a, s.a.copy()
        for dy, dx, l in ((0,-1,1),(1,0,0),(0,1,0),(-1,0,0)):
            na, nf, ni = (np.roll(np.roll(q, -dy, 0), -dx, 1) for q in (a, s.F, s.id)); m = (a >= 0) & (na >= 0) & (ni != s.id) & (nf > s.F+thr); 
            for k in np.unique(na[m]): out[m & (na == k)] = LN[k][l]
        s.a = out
