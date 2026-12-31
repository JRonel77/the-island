"""Pixel sprite toolkit. Every sprite is an integer grid of palette indexes (-1 = clear). No blending exists here,
so an off-palette colour cannot be produced. World axes: u rises right (14,-8), v falls right (12,8), z is up."""
import json, os, numpy as np, pix
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAMPS = json.load(open(ROOT+'/bible/palette.json')); HEX = list(dict.fromkeys(h for r in RAMPS.values() for h in r))
RGB = np.array([[int(h[i:i+2],16) for i in (1,3,5)] for h in HEX], np.uint8); IX = {h:i for i,h in enumerate(HEX)}
SHORT = dict(void='vo', line='ln', wood_shade='ws', wood_lit='wl', orange='or', bark='bk', stone_shade='ss', stone_lit='sl', roof_shade='rs', roof_lit='rl', grass='gr', sand='sa', path='pa', leaf='lf', plant='pl', teal='te', slate='sk', white='wh', sign='sg', red_pink='rp', tan='ta')
C = {SHORT[r]+str(i): IX[h] for r in RAMPS for i,h in enumerate(RAMPS[r])}
# line colour for each material: (normal side, lit right side)
LN = {}
for r, d, l in (('wood_shade','ln2','ln2'),('wood_lit','ln3','ln5'),('orange','ln3','ln5'),('bark','ln3','ln3'),('stone_lit','ln3','ln5'),('red_pink','ln3','ln5'),('stone_shade','ln1','ln1'),('roof_shade','ln1','ln1'),('slate','ln1','ln1'),
                ('roof_lit','ln4','ln5'),('leaf','ln4','ln4'),('plant','ln4','ln4'),('teal','ln4','ln4'),('tan','ln4','ln5'),('grass','ln4','ln4'),('sand','ln5','ln5'),('path','ln5','ln5'),('white','ln5','ln5'),('sign','ln5','ln5'),('line','ln0','ln0'),('void','ln0','ln0')):
    for h in RAMPS[r]: LN.setdefault(IX[h], (C[d], C[l]))
def ci(c): return C[c] if isinstance(c, str) else c

class Spr:
    def __init__(s, w, h, ox=0, oy=0):
        s.w, s.h, s.ox, s.oy = w, h, ox, oy; s.a = np.full((h, w), -1, int); Y, X = np.mgrid[:h, :w]; s.X, s.Y = X+.5, Y+.5
    def P(s, u, v, z=0): return (s.ox+14*u+12*v, s.oy-8*u+8*v-z)
    def px(s, x, y, c):
        x, y = int(np.floor(x)), int(np.floor(y))
        if 0 <= x < s.w and 0 <= y < s.h: s.a[y, x] = ci(c)
    def mask(s, pts):
        m = np.zeros((s.h, s.w), bool); n = len(pts)
        for i in range(n):
            (x0,y0), (x1,y1) = pts[i], pts[(i+1)%n]
            if y0 == y1: continue
            c = (s.Y >= min(y0,y1)) & (s.Y < max(y0,y1)); m ^= c & (s.X < x0+(s.Y-y0)*(x1-x0)/(y1-y0))
        return m
    def fill(s, m, c): s.a[m] = c[m] if isinstance(c, np.ndarray) else ci(c)
    def poly(s, pts, c): m = s.mask(pts); s.fill(m, c); return m
    def line(s, p, q, c):
        n = int(max(abs(q[0]-p[0]), abs(q[1]-p[1])))+1
        for i in range(n+1): t = i/max(n,1); s.px(p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, c)
    def path(s, pts, c):
        for p, q in zip(pts, pts[1:]): s.line(p, q, c)
    def disc(s, x, y, rx, ry=None): ry = ry or rx; return ((s.X-x)/rx)**2+((s.Y-y)/ry)**2 <= 1
    # inverse maps: which world point does each pixel show on a plane
    def left(s, u0): v = (s.X-s.ox-14*u0)/12; return v, s.oy-8*u0+8*v-s.Y          # wall facing left  -> (v, z)
    def right(s, v0): u = (s.X-s.ox-12*v0)/14; return u, s.oy+8*v0-8*u-s.Y         # wall facing right -> (u, z)
    def floor(s, z0=0): X, Y = s.X-s.ox, s.Y-s.oy+z0; return (8*X-12*Y)/208, (8*X+14*Y)/208
    def cells(s, m, tone, idc=None, lc=None, idj=None, lj=None):
        """tone per pixel, then 1px lines wherever the course id changes downward or the joint id changes rightward"""
        s.a[m] = tone[m]
        if idj is not None: d = np.zeros_like(m); d[:, :-1] = m[:, :-1] & m[:, 1:] & (idj[:, :-1] != idj[:, 1:]) & (idc[:, :-1] == idc[:, 1:] if idc is not None else True); s.a[d] = ci(lj)
        if idc is not None: d = np.zeros_like(m); d[:-1] = m[:-1] & m[1:] & (idc[:-1] != idc[1:]); s.a[d] = ci(lc)
    def splat(s, F, ns=700, nt=700):
        """curved surface: forward-sample F(s,t)->(x,y), return per-pixel s, t and mask"""
        S, T = np.meshgrid(np.linspace(0,1,ns), np.linspace(0,1,nt)); x, y = F(S, T); ok = np.isfinite(x) & np.isfinite(y); x = np.where(ok, x, -9); y = np.where(ok, y, -9)
        xi, yi = np.floor(x).astype(int), np.floor(y).astype(int); ok &= (xi >= 0) & (xi < s.w) & (yi >= 0) & (yi < s.h); k = (yi*s.w+xi)[ok]
        n = np.bincount(k, minlength=s.w*s.h); q = np.maximum(n, 1); g = lambda V: (np.bincount(k, V[ok], s.w*s.h)/q).reshape(s.h, s.w); return g(S), g(T), n.reshape(s.h, s.w) > 0
    def outline(s, skip=(), under=None):
        """1px line outside the shape, coloured from the material it touches; 4-neighbours only, so corners stay clipped"""
        a = np.pad(s.a, 1, constant_values=-1); o = a[1:-1, 1:-1].copy()
        for dy, dx, lit in ((0,-1,1), (1,0,0), (0,1,0), (-1,0,0)):      # neighbour that owns the pixel; owner on the left = lit right edge
            nb = a[1+dy:1+dy+s.h, 1+dx:1+dx+s.w]; m = (o == -1) & (s.a == -1) & (nb >= 0); 
            for k in np.unique(nb[m]):
                if HEX[k] in skip: continue
                o[m & (nb == k)] = LN[k][lit]
        s.a = o; return s
    def rgba(s): o = np.zeros((s.h, s.w, 4), np.uint8); m = s.a >= 0; o[m, :3] = RGB[s.a[m]]; o[m, 3] = 255; return o
    def trim(s):
        ys, xs = np.where(s.a >= 0); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1; t = Spr(x1-x0, y1-y0, s.ox-x0, s.oy-y0); t.a = s.a[y0:y1, x0:x1].copy(); return t
    def save(s, name): pix.write('%s/sprites/%s.png' % (ROOT, name), s.rgba()); return s
    def blit(s, o, x, y):
        """draw sprite o with its world origin at pixel x,y"""
        x, y = int(round(x-o.ox)), int(round(y-o.oy)); x0, y0, x1, y1 = max(x,0), max(y,0), min(x+o.w, s.w), min(y+o.h, s.h)
        if x1 <= x0 or y1 <= y0: return
        q = o.a[y0-y:y1-y, x0-x:x1-x]; r = s.a[y0:y1, x0:x1]; r[q >= 0] = q[q >= 0]

def ascii_spr(rows, key, ox=0, oy=0):
    w = max(map(len, rows)); t = Spr(w+2, len(rows)+2, ox+1, oy+1)
    for y, r in enumerate(rows):
        for x, ch in enumerate(r):
            if ch in key: t.a[y+1, x+1] = ci(key[ch])
    return t
def compare(name, mine, crop_box, k=6, bg='gr4'):
    """my sprite and the closest reference crop (real-size, palette-locked) at the same zoom"""
    n = pix.read(ROOT+'/bible/reference_native_palette.png'); x0,y0,x1,y1 = [v//2 for v in crop_box]; r = n[y0:y1, x0:x1]
    m = np.empty((mine.h+8, mine.w+8, 3), np.uint8); m[:] = RGB[ci(bg)]; q = mine.a >= 0; m[4:-4, 4:-4][q] = RGB[mine.a[q]]
    H = max(r.shape[0], m.shape[0]); o = np.full((H, r.shape[1]+m.shape[1]+3, 3), 20, np.uint8); o[:m.shape[0], :m.shape[1]] = m; o[:r.shape[0], m.shape[1]+3:] = r; pix.write(name, pix.up(o, k))

# colour each pixel turns into when a shadow falls on it (always another palette colour)
SHADE = {C[a]: C[b] for a, b in (l.split('>') for l in '''gr4>gr1 gr5>gr1 gr3>gr1 gr2>gr0 sa0>gr1 pa2>wl3 pa1>wl2 or4>wl3 wl5>wl3 rl4>rl1 rl3>rl1 rl2>rl0 rl1>rl0 rl0>ta0 wl4>wl2 wl3>wl2 wl2>wl1 wl1>wl0 wl0>ln3 or5>or3 or3>or1 or2>or1 or1>or0 wh3>wh1 wh2>wh1 wh1>wh0 wh0>sl2 ta2>ta1 ta1>ta0 ta0>ws1 sl4>sl2 sl3>sl2 sl2>sl1 sl1>sl0 sl0>ws1 ws5>ws3 ws4>ws3 ws3>ws2 ws2>ws1 ws1>ws0 rs4>rs2 rs3>rs2 rs2>rs1 rs1>rs0 lf5>lf2 lf4>lf1 lf3>lf1 lf2>lf0 te2>te0 te1>te0 rp5>rp3 rp4>rp3 rp3>rp2 rp2>rp0'''.split())}
def cast(s, m): 
    for k in np.unique(s.a[m]):
        if k in SHADE: s.a[m & (s.a == k)] = -2-SHADE[k]
    s.a = np.where(s.a <= -2, -2-s.a, s.a)

def grain(s, m, table, every=13, horiz=True, seed=1):
    """short hand-placed-looking dashes: 2px marks one tone away, on a scattered but fixed pattern"""
    Y, X = np.mgrid[:s.h, :s.w]; h = (X*73+Y*151+(X*Y)%89*7+seed*31) % (every*4) < 4; d = np.zeros_like(h)
    base = ((X//2*37+Y*101+seed*17+(X//2*Y)%53) % every == 0) if horiz else ((X*37+Y//3*101+seed*17+(X*(Y//3))%53) % every == 0); t = {C[a]: C[b] for a,b in table.items()}; src = s.a.copy()
    for k,v in t.items(): s.a[m & base & (src == k)] = v
