"""The full map: continuous ground to every edge, built around the approved shop yard. Writes world/map.png (real size) and previews."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import art_nature as N, art_props as G, art_people as Q, art_wild as W, ground as E, scene as S
from ground import K, noise, blob, band; from iso import hsh
MW, MH, OX, OY = 640, 400, 146, 249
ease = lambda x: .5-.5*np.cos(np.pi*np.clip(x, 0, 1))
bend1 = lambda u: -1.3*ease((u-14)/9)+1.0*ease((-1-u)/8)            # main road across the map
bend2 = lambda v: -1.9*ease((v-12.6)/9)                              # road down to the south
BEDS = [(-5.2, 2.3, -8.4, -6.3, 'pumpkin'), (-5.4, 2.4, -5.6, -3.5, 'cabbage'), (-5.0, 2.2, -2.8, -.9, 'carrot'), (20.2, 27.6, 8.4, 11.2, 'wheat')]
pond = lambda u, v: np.minimum(blob(u, v, 13.6, 14.6, 3.5, 3.1, 41, .16), np.where(u > 14, np.abs(v-14.7-.55*np.sin(u*.75))/(.95+.12*np.sin(u*2.1)), 9.))
def kind(u, v):
    X, Y = 14*u+12*v+OX, -8*u+8*v+OY; n, m, e = noise(u, v, 3.4, 101), noise(u, v, 2.7, 102), (noise(u, v, 1.1, 103)-.5)*2; t = np.full(u.shape, K['meadow'])
    t[n > .60] = K['clover']; t[n < .33] = K['tall']; t[m > .69] = K['dry']
    for a, b, ru, rv, sd, k in ((-6.5,3.2,3.2,2.2,51,'clover'), (4.6,17.2,4.2,2.2,52,'clover'), (15.5,20.5,3.6,2.6,53,'clover'), (-3.5,11.2,3.0,2.0,54,'tall'), (18.6,6.9,2.0,1.6,55,'dry'), (24.5,13.0,2.2,1.4,56,'tall'), (18,.6,2.0,1.6,57,'clover'), (9.8,20.5,2.4,1.8,58,'dry')): t[blob(u, v, a, b, ru, rv, sd) < 1] = K[k]
    edge = np.interp(X, [-60, 0, 110, 190, 300, 385, 470, 560, 700], [134, 132, 118, 124, 108, 66, 44, 38, 52]); t[Y < edge+15*np.clip(e, -.7, .6)] = K['forest']
    for a, b, ru, rv, sd in ((3.2,10.9,3.3,1.7,61), (2.6,5.6,2.2,.95,62), (10.6,7.6,2.4,1.0,63), (7.4,8.4,1.1,1.6,64), (9.6,13.2,1.5,.9,65), (-1.6,-1.0,5.0,8.6,66), (24,9.8,4.5,2.1,67), (3.9,-3.6,1.2,1.4,68)):
        q = blob(u, v, a, b, ru, rv, sd, .34)+.13*e+(.16*(noise(u, v, .35, 104)-.5)); t[(q < 1) & (t != K['forest'])] = K['dirt'] if sd != 66 else K['dry']
    t[(u > 5.9+.2*e) & (u < 12.9+.3*e) & (v > 4.0) & (v < 6.45+.1*e)] = K['flag']; t[(blob(u, v, 21.6, 2.9, 2.7, 2.1, 69, .13) < 1)] = K['cobble']
    for a, b, c, d, _ in BEDS: t[(u > a+.12*e) & (u < b+.12*e) & (v > c+.1*e) & (v < d+.1*e)] = K['soil']
    p = pond(u, v); t[p < 1.24+.05*e] = K['shore']; t[p < 1] = K['water']
    q = v-6.3-bend1(u); r = u-6.95-bend2(v); t[((q > .06) & (q < .94)) | ((r > .06) & (r < .94) & (v > 7.0)) | ((np.abs(u-7.45) < .44) & (v > 4.2) & (v < 6.5))] = K['brick']; return t
class World(S.Scene):
    def __init__(s): super().__init__(MW, MH, OX, OY); s.solid = []
    def oval(s, x, y, rx, ry):
        x0, x1, y0, y1 = [int(q) for q in (max(x-rx-1, 0), min(x+rx+2, s.w), max(y-ry-1, 0), min(y+ry+2, s.h))]
        if x1 > x0 and y1 > y0: s.sh[y0:y1, x0:x1] |= ((s.X[y0:y1, x0:x1]-x)/rx)**2+((s.Y[y0:y1, x0:x1]-y)/ry)**2 <= 1
    def put(s, spr, u, v, sh=None, z=0, d=0):
        """object plus its flat shadow. sh = radius x, radius y, height"""
        x, y = s.P(u, v, z); s.add(spr, u, v, z, d)
        if sh == 'tree': s.oval(x-20, y-1, 21, 9); s.oval(x-8, y, 8, 4)
        elif sh == 'pine': s.oval(x-15, y-2, 19, 7); s.oval(x-34, y-6, 11, 4); s.oval(x-5, y, 7, 4)
        elif sh:
            for t in np.linspace(0, 1, 7): s.oval(x-.47*sh[2]*t, y-.12*sh[2]*t, sh[0], sh[1])
    def at(s, x, y): X, Y = x-s.ox, y-s.oy; return (8*X-12*Y)/208, (8*X+14*Y)/208
def world():
    s = World(); shop = S.make_shop(); s.kind = E.paint(s, kind); u, v = s.floor(); rng = np.random.default_rng(8)
    br = s.kind == K['brick']; q = v-6.3-bend1(u); r = u-6.95-bend2(v); main = (q > -.2) & (q < 1.2); base = s.a.copy(); s.a[br] = C['pa1']
    N.paint_path(s, u, q, main & (s.kind != K['water'])); N.paint_path(s, v+.17, r, (r > -.25) & (r < 1.25) & (v > 4.2) & ~((q > 0) & (q < 1)) & (s.kind != K['water']))
    # the road has been walked on: worn, swapped, mossy and missing bricks, more of them away from the shop
    far = np.clip(np.hypot((u-7.5)/11, (v-7)/9), 0, 1); gone = noise(u, v, 1.3, 77)
    for a, b, z in ((u, q, main), (v+.17, r, ~main | ((v > 4.2) & (v < 6.4)))):
        cr, k, h = N.brick_ids(a, b); face = z & br & np.isin(s.a, [C['pa2'], C['or4'], C['pa1']]); body = z & br & np.isin(s.a, [C['pa2'], C['or4']])
        s.a[body & (h % 13 == 4)] = C['pa1']; s.a[body & (h % 29 == 7)] = C['rl2']; s.a[body & (h % 37 == 9)] = C['wl3']; s.a[body & (h % 41 == 3)] = C['rp5']
        lost = face & (gone*.8+far*.35 > .78) & (h % 3 == 0); s.a[lost] = C['ta2']; s.a[lost & (hsh(s.X//2, s.Y, 3) % 5 == 0)] = C['ta1']; moss = face & (gone < .30) & (h % 5 < 2); s.a[moss] = np.where(hsh(s.X//2, s.Y//2, 4) % 3 == 0, C['pl2'], C['lf5'])[moss]
    # stepping stones from the road up to the farm
    for i, (a, b) in enumerate(((-2.2,5.75),(-2.45,4.9),(-2.15,4.05),(-2.5,3.2),(-2.2,2.35),(-2.45,1.5),(-2.2,.7),(-2.4,-.1))):
        x, y = s.P(a, b); m = ((s.X-x)/(6.4+i % 2))**2+((s.Y-y)/(3.4+.3*(i % 3)))**2 <= 1+.12*np.sin(np.arctan2(s.Y-y, s.X-x)*5+i); s.a[m] = C[('rl2','rl1','rl3')[i % 3]]; up = m & ~np.roll(m, 1, 0); s.a[up] = C['rl4']; lo = m & ~np.roll(m, -1, 0); s.a[lo] = C['ta1']; s.a[np.roll(lo, 1, 0) & ~m] = C['gr1']; s.px(x-2, y, 'rl0'); s.px(x+3, y+1, 'rl0')
    s.bare = s.a.copy(); S.yard_shadows(s)
    # ---------- farm
    for a, b, c, d, k in BEDS:
        rows = np.arange(c+.36, d-.1, .5 if k != 'pumpkin' else 1.0) if k != 'wheat' else np.arange(c+.3, d-.1, .42)
        for j, vv in enumerate(rows[::1 if k in ('wheat', 'carrot') else (1 if k == 'pumpkin' else 2)]):
            for i, uu in enumerate(np.arange(a+.45+.2*(j % 2), b-.25, dict(pumpkin=1.05, cabbage=.86, carrot=.6, wheat=.62)[k])):
                if rng.random() < .07: s.put(W.crop('sprout', i), uu, vv); continue
                s.put(W.crop(k, int(rng.integers(0, 6))), uu, vv+rng.uniform(-.05, .05), (4, 2, 4) if k in ('pumpkin', 'cabbage') else None)
    s.put(W.scarecrow(), -1.4, -5.95, (6, 3, 26)); s.put(W.haystack(), 4.3, -5.0, (15, 6, 16)); s.put(W.haystack(5), 5.6, -4.6, (13, 5, 14)); s.put(G.fence('u', 2, 1.75), -5.5, -.35, (2, 1, 6)); s.put(G.fence('u', 1, 2.3), -.2, -.35); s.put(G.crate('pear'), 3.1, -2.4, (7, 3, 9)); s.put(G.basket('apple'), 2.9, -.9, (5, 2, 5)); s.put(W.hen(), 3.6, -.9, (4, 2, 4)); s.put(W.hen('b'), 4.5, -1.7, (4, 2, 4)); s.put(W.hen(), .9, 1.2, (4, 2, 4))
    # ---------- well yard and wheat side
    s.put(W.well(), 20.9, 2.2, (15, 7, 26)); s.put(G.barrel('lid'), 23.3, 2.9, (5, 3, 9)); s.put(G.pot('flower'), 20.2, 4.0, (5, 2.5, 8)); s.put(W.signpost(), 15.4, 7.75, (3, 2, 24)); s.put(W.haystack(9), 19.0, 9.6, (13, 5, 14)); s.put(G.bench(), 23.6, 4.3); s.put(G.firewood(), 18.1, 1.7, (12, 5, 6))
    # ---------- pond
    s.put(W.dock(), 9.75, 13.7); [s.blit(W.lily(k), *s.P(a, b, -4)) for k, a, b in ((0,14.6,15.4),(2,13.4,16.2),(1,15.2,14.0),(0,12.3,12.6),(2,15.6,16.0),(1,13.0,17.0),(1,18.6,15.0),(0,14.6,12.6))]
    for i, (a, b) in enumerate(((13.8,13.3),(14.9,13.6),(12.6,16.2))): s.put(W.duck(), a, b, (5, 2, 3), z=-4)
    for i, (a, b) in enumerate(((10.4,16.3),(11.2,17.4),(16.6,17.0),(17.0,16.6),(13.0,11.35),(14.6,11.4),(17.4,13.1),(20.4,16.0),(12.4,18.1))): s.put(W.tuft(i, 8, 17, True), a, b)
    for i, (a, b, w, h) in enumerate(((16.2,12.2,20,13),(10.6,11.9,14,9),(15.2,18.2,24,15),(16.6,18.0,13,8),(19.3,13.2,16,10),(9.9,16.9,12,8))): s.put(W.rock(i+1, w, h), a, b, (w*.45, h*.3, h*.6))
    # ---------- orchard, meadow, wild corners
    for i, (x, y, f) in enumerate(((34,347,'rp'),(80,337,'rp'),(121,318,'rp'),(4,362,'rp'),(620,268,'or'),(600,345,'or'),(418,392,None),(562,410,'or'))): a, b = s.at(x, y); s.put(N.tree(i+4, f), a, b, 'tree')
    for x, y in ((520,316),(545,330),(512,338)): a, b = s.at(x, y); s.put(G.hive(), a, b, (9, 4, 13))
    # flowers grow in drifts of one or two colours
    for i, (x, y, n, c0, c1) in enumerate(((500,352,9,0,1),(560,318,6,2,4),(232,372,9,1,3),(300,358,7,2,0),(352,338,4,4,1),(466,200,5,1,0),(408,196,4,3,1),(150,140,6,4,1),(100,152,4,2,2),(182,290,4,1,4),(16,300,6,3,1),(586,60,5,0,4),(560,186,4,2,1),(420,322,4,4,0),(160,392,6,4,2),(632,214,3,0,1),(396,64,4,1,3))):
        for k in range(n):
            t, d = k*2.4, 5.2*np.sqrt(k+.3); xx, yy = x+d*1.7*np.cos(t)+rng.uniform(-3, 3), y+d*.85*np.sin(t)+rng.uniform(-2, 2); a, b = s.at(xx, yy); g = s.kind[int(np.clip(yy, 0, MH-1)), int(np.clip(xx, 0, MW-1))]
            if g in (K['meadow'], K['clover'], K['tall'], K['dry'], K['forest']): s.put(W.flowers(c0 if rng.random() < .72 else c1, i*20+k), a, b)
    for i, (x, y) in enumerate(((506,322),(246,350),(170,276),(478,182),(560,290),(104,134))): a, b = s.at(x, y); s.put(W.butterfly(i), a, b, d=40)
    s.shadow_box(23.6, 4.3, 26.7, 5.2, 14)
    for i, (a, b, w, h) in enumerate(((-2.4,9.9,22,14),(-1.5,10.4,12,8),(1.9,15.8,18,11),(17.0,3.2,13,8),(26.6,3.4,22,14),(27.4,4.0,12,8),(-9.0,7.4,16,10),(6.2,21.2,14,9))): s.put(W.rock(i+7, w, h), a, b, (w*.45, h*.3, h*.6))
    for i, (a, b) in enumerate(((-3.4,12.6),(-4.8,11.2),(-2.6,13.4),(-5.6,9.6),(1.0,16.9),(23.2,12.5),(25.2,13.2),(26.2,12.8),(21.7,13.0),(19.6,6.6),(16.8,7.9),(8.8,21.8),(12.0,24.6),(-.6,8.4),(4.8,19.3))): s.put(W.tuft(i+20, 9, 12), a, b)
    s.put(W.stump(), -3.8, 10.6, (9, 4, 7)); s.put(W.stump(), 26.6, -1.6, (9, 4, 7)); s.put(G.bush(1), 9.2, 17.6, (9, 4, 10)); s.put(G.bush(0), -6.2, 8.6, (9, 4, 10)); s.put(G.bush(2), 21.6, 14.3+3.2, (8, 4, 9)); s.put(G.bush(0), 2.2, 14.0, (9, 4, 10))
    # ---------- forest along the back, denser and darker the further away
    f = [np.interp(x, [-60, 0, 110, 190, 300, 385, 470, 560, 700], [134, 132, 118, 124, 108, 66, 44, 38, 52]) for x in range(MW+80)]; row = 0
    for y in range(4, 128, 15):
        for x in range(-6+(row % 2)*17, MW+20, 34):
            xx, yy = x+rng.integers(-6, 7), y+rng.integers(-4, 5); lim = f[int(np.clip(xx, 0, MW))]-10
            if yy > lim or (205 < xx < 372 and yy > 74): continue
            a, b = s.at(xx, yy); s.put(W.pine(int(rng.integers(1, 40)), int(rng.integers(70, 94))) if rng.random() < .62 else N.tree(int(rng.integers(20, 60)), None), a, b, 'pine')
        row += 1
    for x, y in ((8,404),(636,404)): a, b = s.at(x, y); s.put(W.pine(x % 9+1, 88), a, b, 'pine')
    E.shade_ground(s, s.sh)
    # nearer things over farther ones; the shop is one big piece, so everything is either behind it or in front
    items = s.items; back = [i for i in items if i[4] < -1.55 or (i[3] > 12.9 and i[4] < 4.3)]; s.items = back; S.yard_back(s); s.draw(); s.blit(shop, *s.P(S.HU, S.HV)); s.items = [i for i in items if not (i[4] < -1.55 or (i[3] > 12.9 and i[4] < 4.3))]; S.yard_front(s)
    # the stall is drawn as fixed layers; keep it in step with the rest
    s.draw(); return s
if __name__ == '__main__':
    o = sys.argv[1]; s = world(); assert (s.a >= 0).all(); im = RGB[s.a]; os.makedirs(ROOT+'/world', exist_ok=True); pix.write(ROOT+'/world/map.png', im); pix.write(ROOT+'/world/ground.png', RGB[s.bare]); pix.write(o+'/world.png', pix.up(im, 3)); pix.write(o+'/ground.png', pix.up(RGB[s.bare], 3)); n = np.bincount(s.kind.ravel(), minlength=len(E.KIND)); print({k: round(100*n[i]/n.sum(), 1) for i, k in enumerate(E.KIND)})
