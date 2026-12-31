"""The name of the game for the title page: ten letters drawn at the real pixel size, lit from the upper right like everything else."""
import numpy as np
from sprite import *; from iso import hsh
H = 37                                                    # room for one letter: capitals 28 px, small letters 19 px, standing on line 31
def blob(s, x, y, rx, ry): return ((s.X-x)/rx)**2+((s.Y-y)/ry)**2 <= 1
def box(s, x0, y0, x1, y1): return (s.X > x0) & (s.X < x1) & (s.Y > y0) & (s.Y < y1)
def ring(s, x, y, rx, ry, ix, iy): return blob(s, x, y, rx, ry) & ~blob(s, x, y, ix, iy)
def foot(s, x0, x1): return box(s, x0-2, 28, x1+2, 31)
def arch(s, x): return (ring(s, x+9, 21.5, 9.5, 9.5, 3.5, 4.5) & (s.Y < 21) & (s.X > x+4)) | box(s, x+12, 20, x+18, 31) | foot(s, x+12.5, x+17.5)
def snake(s, pts, r):
    P = np.array(pts, float); t = np.linspace(0, len(P)-1, 240); d = np.full(s.X.shape, 99.)
    for q in t:
        i = min(int(q), len(P)-2); f = q-i; a, b, c, e = P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, len(P)-1)]
        p = .5*(2*b+(c-a)*f+(2*a-5*b+4*c-e)*f*f+(3*b-a-3*c+e)*f**3); d = np.minimum(d, np.hypot(s.X-p[0], s.Y-p[1]))
    return d < r
def T(s): return box(s, 0, 3, 24, 9) | box(s, 0, 3, 3, 13) | box(s, 21, 3, 24, 13) | box(s, 9, 3, 15, 31) | foot(s, 8, 16)
def h(s): return box(s, 2, 1, 8, 31) | box(s, 0, 1, 8, 4) | foot(s, 2.5, 7.5) | arch(s, 2)
def n(s): return box(s, 2, 12, 8, 31) | box(s, 0, 12, 8, 15) | foot(s, 2.5, 7.5) | arch(s, 2)
def e(s): return ((ring(s, 9.5, 21.5, 9.5, 9.7, 4.2, 5.6) | (box(s, 3, 20.6, 18, 23.4) & blob(s, 9.5, 21.5, 9.5, 9.7))) & ~(box(s, 9.5, 23.4, 20, 26))) 
def I(s): return box(s, 4, 3, 11, 31) | box(s, 0, 3, 15, 7) | box(s, 0, 27, 15, 31)
def S(s): return snake(s, [(14.5, 15.5), (11.5, 14.3), (7, 14.2), (3.6, 17), (6, 20.4), (11, 22.4), (13.2, 25.6), (10, 28.6), (5.4, 28.7), (2.2, 27.2)], 2.75)
def l(s): return box(s, 2, 1, 8, 31) | box(s, 0, 1, 8, 4) | foot(s, 2.5, 7.5)
def a(s): return ring(s, 9, 21.7, 9, 9.5, 3, 4.6) | box(s, 12, 12, 18, 31) | box(s, 12, 28, 20.5, 31)
def d(s): return ring(s, 9, 21.7, 9, 9.5, 3, 4.6) | box(s, 12, 1, 18, 31) | box(s, 10, 1, 18, 4) | box(s, 12, 28, 20.5, 31)
WORD = [(T, 24), (h, 22), (e, 19), (None, 8), (I, 15), (S, 17), (l, 10), (a, 20), (n, 22), (d, 21)]
DEEP = 3                                                  # how thick the letters are
def logo():
    W = sum(w+1 for _, w in WORD)+12; s = Spr(W, H+12); m = np.zeros((s.h, s.w), bool); x = 6
    for f, w in WORD:
        if f: q = Spr(w+3, H); k = f(q); m[3:3+H, x:x+w+3] |= k
        x += w+1
    up = np.zeros_like(m); up[1:] = m[:-1]; dn = np.zeros_like(m); dn[:-1] = m[1:]; lf = np.zeros_like(m); lf[:, 1:] = m[:, :-1]; rt = np.zeros_like(m); rt[:, :-1] = m[:, 1:]
    for i in range(DEEP, 0, -1):                          # the side below, in the shade
        q = np.zeros_like(m); q[i:] = m[:-i]; s.fill(q, 'wl1' if i < DEEP else 'ws1')
    g = hsh(s.X.astype(int)//5, s.Y.astype(int), 3) % 9; y = s.Y-3
    s.fill(m, 'wh2'); s.fill(m & (y > 21), 'wh1'); s.fill(m & (y > 27), 'or5'); s.fill(m & (g == 0) & (y > 6), 'wh1'); s.fill(m & (g == 0) & (y > 21), 'or5'); s.fill(m & (g == 0) & (y > 27), 'or4')
    s.fill(m & ~lf, 'or4'); s.fill(m & ~dn, 'or3'); s.fill(m & ~rt, 'wh3'); s.fill(m & ~up, 'wh3')
    o = s.a >= 0; p = np.pad(o, 1); near = np.zeros_like(o)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): near |= p[1+dy:1+dy+s.h, 1+dx:1+dx+s.w]
    s.fill(near & ~o, 'ln0'); return s.trim()
def pieces(): return dict(ui_logo=logo())
if __name__ == '__main__':
    import sys; t = logo(); b = Spr(t.w+16, t.h+16); b.a[:] = C['gr4']; b.a[:, b.w//2:] = C['te1']; b.blit(t, 8+t.ox, 8+t.oy); pix.write(sys.argv[1], pix.up(b.rgba()[:, :, :3], 5)); print(t.w, t.h)
