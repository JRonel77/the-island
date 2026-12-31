import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import art_nature as N, art_people as Q, art_props as G, art_cabin as H
def hull(p):
    p = sorted(set((round(a,3), round(b,3)) for a,b in p)); cr = lambda o,a,b: (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0]); h = []
    for seq in (p, p[::-1]):
        k = []
        for q in seq:
            while len(k) > 1 and cr(k[-2], k[-1], q) <= 0: k.pop()
            k.append(q)
        h += k[:-1]
    return h
def teeth(n, rng, lo, hi):
    o = []
    while len(o) < n:
        h = rng.integers(lo, hi+1); w = rng.integers(3, 6); pk = rng.integers(1, w-1) if w > 2 else 0
        o += [int(round(h*(1-abs(i-pk)/(w*.62)))) if abs(i-pk) else h for i in range(w)]
    return np.maximum(np.array(o[:n]), 0)
class Scene(Spr):
    def __init__(s, w=237, h=355, ox=-44, oy=229): super().__init__(w, h, ox, oy); s.sh = np.zeros((h, w), bool); s.items = []
    def shadow_box(s, u0, v0, u1, v1, h, z=0):
        f = [s.P(u0,v0,z), s.P(u1,v0,z), s.P(u1,v1,z), s.P(u0,v1,z)]; return s.mask(hull(f+[(x-.47*h, y-.12*h) for x,y in f]))
    def shadow_oval(s, u, v, rx, ry, h, z=0):
        x, y = s.P(u,v,z); m = np.zeros((s.h, s.w), bool)
        for t in np.linspace(0,1,12): m |= s.disc(x-.47*h*t, y-.12*h*t, rx, ry)
        return m
    def add(s, spr, u, v, z=0, d=0, at=None): s.items.append((8*(v-u)+d if at is None else at, len(s.items), spr, u, v, z))
    def draw(s):
        for _,_,sp,u,v,z in sorted(s.items, key=lambda q: q[:2]): s.blit(sp, *s.P(u,v,z))
        s.items = []
UM, V0, V1 = 16., -2.6, 13.
def ground(s, rng):
    s.a[:] = C['vo0']; u, v = s.floor(); isl = (u > 0) & (u < UM) & (v > V0) & (v < V1); s.a[isl] = C['gr4']
    # sand, painted as uneven blobs
    for cu, cv, r in ((9.4,10.1,1.0),(10.2,9.4,.8),(8.7,9.2,.6),(3.4,7.75,.6),(13.4,5.4,.7)):
        d = np.sqrt(((u-cu)*1.05)**2+(v-cv)**2)+.12*np.sin(np.arctan2(v-cv,u-cu)*5+cu); s.a[isl & (d < r)] = C['sa0']
    for cu, cv, r in ((4.6,12.2,.8),(1.2,5.2,.6),(11.4,8.9,.7)): d = np.sqrt((u-cu)**2+(v-cv)**2)+.1*np.sin(np.arctan2(v-cv,u-cu)*4); s.a[isl & (d < r)] = C['gr5']
    b = (v > 6.3) & (v < 7.3); N.paint_path(s, u, v-6.3, isl & (v > 6.1) & (v < 7.5)); N.paint_path(s, v+.17, u-6.95, isl & (u > 6.7) & (u < 8.2) & (v > 4.2) & ~b & ((v < 6.36) | (v > 7.24)))
    marks = [('V1',1.6,5.4),('V2',4.9,5.4),('V3',5.7,5.0),('V2',9.4,5.3),('V1',11.2,5.2),('V3',12.6,5.7),('V1',9.1,8.1),('V2',8.6,11.4),('V3',9.6,11.3),('V1',5.7,12.5),('V2',6.2,11.1),('V3',2.5,12.55),('V2',6.1,8.4),('V1',.8,8.3),('V3',14.3,4.2),('V1',13.8,2.9),('V2',.5,5.8),('V3',2.0,3.6),('V1',5.2,8.2),('V2',10.9,10.2)]
    for k,a,c in marks: x, y = s.P(a,c); s.blit(N.decal(getattr(N,k)), x, y)
    for a,c in ((9.0,5.6),(10.6,4.8),(5.9,5.7),(8.3,8.9),(6.4,12.2),(3.0,12.3),(1.5,8.5),(14.4,3.3),(12.0,8.3),(9.9,10.9),(4.1,5.9),(.9,3.9),(5.1,11.3),(13.0,4.6)): x, y = s.P(a,c); s.blit(N.decal(N.TICK2 if int(a*3)%2 else N.TICK), x, y)
    for k,a,c in ((0,9.9,9.6),(1,9.1,9.8),(0,8.6,10.6),(1,9.8,10.5),(0,11.6,8.3),(1,6.0,8.9),(0,12.6,5.1)): x, y = s.P(a,c); s.blit(N.decal(N.PUFF1 if k else N.PUFF, N.PKEY), x-6, y-3)
def fringe(s, rng):
    up, dn, up2 = teeth(s.w, rng, 2, 7), teeth(s.w, rng, 2, 7), teeth(s.w, rng, 3, 6)
    for x in range(s.w):
        e = s.oy+8*(x+.5-s.ox)/12 if x < s.ox+12*V1 else s.oy+8*V1-8*(x+.5-s.ox-12*V1)/14; y0, y1 = int(e)-4-up[x], int(e)+6+dn[x]
        for y in range(y0, min(y1, s.h)): s.a[y, x] = C['gr0']
        # far right edge: blades stand up against the void
        v = (x+.5-s.ox-14*UM)/12
        if V0 < v < V1:
            e = s.oy-8*UM+8*v
            for y in range(int(e)-up2[x], int(e)+1): s.a[y, x] = C['gr0'] if up2[x] > 3 else C['gr2']
HU, HV = 8.1, -1.2
def make_shop(): return H.full_shop(lambda G: [(G.barrel('pear'), 2.85, 5.0), (G.pot('flower'), -.36, 4.7), (G.basket('egg'), 1.2, 5.12)])
def yard_shadows(s):
    """one shared shadow layer, so overlaps never darken twice"""
    P, sb, so = s.P, s.shadow_box, s.shadow_oval; gu, gv = s.floor(0); s.sh |= H.ground_shadow(gu-HU, gv-HV)
    x, y = P(2.36,2.76); s.sh |= s.disc(x-20, y-1, 21, 9) | s.disc(x-8, y, 8, 4)
    for q in ((1.7,4.2,3.7,5.7,30),(4.75,4.3,5.43,4.92,13),(1.45,10.25,5.15,10.85,16),(1.2,9.1,5.35,11.1,10),(.75,5.6,2.25,6.2,12),(12.85,2.35,13.9,3.2,10),(10.2,4.45,11.25,5.3,10),(4.0,5.85,4.6,6.05,5),(9.95,8.0,11.97,9.25,16),(12.75,4.95,14.0,5.1,30),(8.35,9.8,8.55,12.6,18),(-.06,3.69,1.95,3.7,9),(3.95,11.85,7.55,12.5,14),(.35,9.75,.55,12.9,18),(15.5,1.35,15.7,5.4,18)): s.sh |= sb(*q)
    for q in ((.95,9.2,7,3.5,18),(1.0,10.35,6,3,12),(15.62,1.4,3,2,40),(9.3,5.0,6,3,12),(11.75,4.95,6,3,14),(4.9,4.6,6,3,12),(3.35,11.75,6,3,16),(2.15,12.1,5,2.5,10),(7.5,10.3,6,3,16),(8.75,6.8,7,3.4,18),(12.3,4.4,6,3,10),(14.6,1.9,9,4,10),(14.7,3.7,8,4,9)): s.sh |= so(*q)
def yard_back(s): s.add(G.fence('v', 2, 2.0), 15.6, 1.35); s.add(G.bush(0), 14.6, 1.9); s.add(G.bush(2), 14.7, 3.7); s.add(G.lamp(), 15.62, 1.4, d=9)
def yard_front(s, bubble=True):
    s.add(N.tree(2), 2.36, 2.76); s.add(G.hive(), 4.75, 4.3); s.add(G.oven(), 1.7, 4.2, d=6); s.add(G.pot('cactus'), 9.3, 5.0); s.add(G.pot('herb'), 11.75, 4.95)
    s.add(G.cart(), 9.95, 8.0, d=5); s.add(G.board(), 12.75, 5.05); s.add(G.fence('v', 1, 2.5), 8.45, 9.9); s.add(G.table(), -.06, 3.69); s.add(G.bench(), 3.95, 11.75, d=-6); s.add(G.fence('v', 2, 1.55), .45, 9.8, d=14)
    s.add(G.barrel('apple'), .75, 9.3); s.add(G.sack(1), .95, 10.5)
    su, sv = 1.45, 9.3; b, c, f = G.stall(); s.add(b, su, sv, at=60); s.add(Q.keeper(), su+1.72, sv+.8, at=61); s.add(c, su, sv, at=62); s.add(f, su, sv, at=63)
    s.add(Q.fox_back(), 3.35, 11.75); s.add(Q.frog(), 2.15, 12.1); s.add(Q.rabbit(), 7.5, 10.3); s.add(Q.bear(), 8.75, 6.8)
    s.add(G.crate('cab'), 12.85, 2.35); s.add(G.sack(2), 12.3, 4.4); s.add(G.firewood(), .75, 5.6, d=2); s.add(G.basket('loaf'), 6.7, 12.2, 10, d=24); s.add(G.crate('apple'), 10.2, 4.45); s.add(G.basket('apple'), 4.35, 5.95)
    if bubble: s.add(G.bubble('loaf'), 7.6, 10.3, 31, d=99)
def scene(seed=4, bubble=True):
    rng = np.random.default_rng(seed); s = Scene(); ground(s, rng); fringe(s, rng); shop = make_shop(); yard_shadows(s)
    cast(s, s.sh & np.isin(s.a, [C[c] for c in ('gr4','gr5','gr3','gr2','sa0','pa2','pa1','pa0','or4','wl5')]))
    yard_back(s); s.draw(); s.blit(shop, *s.P(HU, HV)); s.blit(G.birds(), 196, 30); yard_front(s, bubble); s.draw(); return s
if __name__ == '__main__':
    o = sys.argv[1]; s = scene(); assert (s.a >= 0).all(); im = RGB[s.a]; pix.write(ROOT+'/bible/scene_native.png', im); pix.write(o+'/scene.png', pix.up(im, 4))
    r = pix.read(ROOT+'/bible/reference_native_palette.png'); g = np.full((355, 8, 3), 12, np.uint8); pix.write(ROOT+'/bible/side_by_side.png', pix.up(np.concatenate([im, g, r], 1), 3))
