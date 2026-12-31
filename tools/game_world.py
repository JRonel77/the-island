"""The playable map: same look, but laid out so each thing has a use. Exports the bare ground, a surface map and every object with its footprint."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import art_nature as N, art_props as G, art_wild as W, art_cabin as H, ground as E, scene as S, world as M, art_farm as A
from ground import K, noise, blob; from iso import hsh
MW, MH, OX, OY = M.MW, M.MH, M.OX, M.OY; bend1, bend2 = M.bend1, M.bend2
EDGE = ([-60, 0, 110, 190, 300, 385, 470, 560, 700], [140, 138, 126, 128, 108, 62, 42, 36, 50])
def kind(u, v):
    X, Y = 14*u+12*v+OX, -8*u+8*v+OY; n, m, e = noise(u, v, 3.4, 101), noise(u, v, 2.7, 102), (noise(u, v, 1.1, 103)-.5)*2; t = np.full(u.shape, K['meadow'])
    t[n > .60] = K['clover']; t[n < .33] = K['tall']; t[m > .69] = K['dry']
    for a, b, ru, rv, sd, k in ((-6.5,3.2,3.2,2.2,51,'clover'), (4.6,17.2,4.2,2.2,52,'clover'), (15.5,20.5,3.6,2.6,53,'clover'), (-3.5,11.2,3.0,2.0,54,'tall'), (18.6,6.9,2.0,1.6,55,'dry'), (26.5,12.0,2.2,1.4,56,'tall'), (18,.6,2.4,1.8,57,'clover'), (9.8,20.5,2.4,1.8,58,'dry'), (22.6,1.2,3.0,1.8,59,'tall')): t[blob(u, v, a, b, ru, rv, sd) < 1] = K[k]
    t[Y < np.interp(X, *EDGE)+15*np.clip(e, -.7, .6)] = K['forest']
    for a, b, ru, rv, sd, k in ((3.2,10.9,3.4,1.9,61,'dirt'), (2.6,5.6,2.2,.95,62,'dirt'), (10.6,7.6,2.4,1.0,63,'dirt'), (7.4,8.4,1.1,1.6,64,'dirt'), (10.4,11.8,2.2,1.0,65,'dirt'), (-1.6,-3.4,5.4,5.2,66,'dry'), (20.4,3.6,2.6,1.2,67,'dirt'), (4.6,-3.4,1.7,1.4,68,'dirt'), (22,10.2,3.2,1.8,69,'dry')):
        q = blob(u, v, a, b, ru, rv, sd, .34)+.13*e+.16*(noise(u, v, .35, 104)-.5); t[(q < 1) & (t != K['forest'])] = K[k]
    t[(u > 5.9+.2*e) & (u < 12.9+.3*e) & (v > 4.0) & (v < 6.45+.1*e)] = K['flag']; t[blob(u, v, -.7, 1.7, 1.75, 1.6, 70, .13) < 1] = K['cobble']
    p = M.pond(u, v); t[p < 1.24+.05*e] = K['shore']; t[p < 1] = K['water']
    q = v-6.3-bend1(u); r = u-6.95-bend2(v); t[((q > .06) & (q < .94)) | ((r > .06) & (r < .94) & (v > 7.0)) | ((np.abs(u-7.45) < .44) & (v > 4.2) & (v < 6.5))] = K['brick']; return t
def bake():
    E.SETS['water'] = ([], 0); E.SETS['water'] = (E.PEBBLE[:1], 0); s = M.World(); s.kind = E.paint(s, kind); u, v = s.floor(); br = s.kind == K['brick']; q = v-6.3-bend1(u); r = u-6.95-bend2(v); main = (q > -.2) & (q < 1.2); s.a[br] = C['pa1']
    N.paint_path(s, u, q, main & (s.kind != K['water'])); N.paint_path(s, v+.17, r, (r > -.25) & (r < 1.25) & (v > 4.2) & ~((q > 0) & (q < 1)) & (s.kind != K['water']))
    far = np.clip(np.hypot((u-7.5)/11, (v-7)/9), 0, 1); gone = noise(u, v, 1.3, 77)
    for a, b, z in ((u, q, main), (v+.17, r, ~main | ((v > 4.2) & (v < 6.4)))):
        cr, k, h = N.brick_ids(a, b); face = z & br & np.isin(s.a, [C['pa2'], C['or4'], C['pa1']]); body = z & br & np.isin(s.a, [C['pa2'], C['or4']])
        for (md, eq), c in (((13,4),'pa1'), ((29,7),'rl2'), ((37,9),'wl3'), ((41,3),'rp5')): s.a[body & (h % md == eq)] = C[c]
        lost = face & (gone*.8+far*.35 > .78) & (h % 3 == 0); s.a[lost] = C['ta2']; s.a[lost & (hsh(s.X//2, s.Y, 3) % 5 == 0)] = C['ta1']; moss = face & (gone < .30) & (h % 5 < 2); s.a[moss] = np.where(hsh(s.X//2, s.Y//2, 4) % 3 == 0, C['pl2'], C['lf5'])[moss]
    for i, (a, b) in enumerate(((-2.6,6.0),(-2.75,5.15),(-2.5,4.3),(-2.8,3.4),(-2.6,2.5),(-2.85,1.6),(-2.6,.8),(-2.8,-.05))):
        x, y = s.P(a, b); m = ((s.X-x)/(6.4+i % 2))**2+((s.Y-y)/(3.4+.3*(i % 3)))**2 <= 1+.12*np.sin(np.arctan2(s.Y-y, s.X-x)*5+i); s.a[m] = C[('rl2','rl1','rl3')[i % 3]]; up = m & ~np.roll(m, 1, 0); s.a[up] = C['rl4']; lo = m & ~np.roll(m, -1, 0); s.a[lo] = C['ta1']; s.a[np.roll(lo, 1, 0) & ~m] = C['gr1']; s.px(x-2, y, 'rl0'); s.px(x+3, y+1, 'rl0')
    [s.blit(W.lily(k), *s.P(a, b, -4)) for k, a, b in ((0,14.6,15.4),(2,13.4,16.2),(1,15.2,14.0),(0,12.3,12.6),(2,15.6,16.0),(1,13.0,17.0),(1,18.6,15.0),(0,14.6,12.6))]; return s
# ---------- shadows as one-colour stencils
def shadow(f, w=260, h=200, ox=170, oy=120):
    t = S.Scene(w, h, ox, oy); m = f(t); q = Spr(w, h, ox, oy); q.a[m] = C['vo0']; return q.trim()
ov = lambda t, *L: np.any([t.disc(t.ox+x, t.oy+y, a, b) for x, y, a, b in L], 0)
slide = lambda t, a, b, h: np.any([t.disc(t.ox-.47*h*k, t.oy-.12*h*k, a, b) for k in np.linspace(0, 1, 9)], 0)
def build():
    SP = A.everything(); OBJ = []; DECO = []; FLOOR = []
    import art_farmer; SP.update(art_farmer.farmer()); g = bake()
    def sh(name, f):
        if 'sh_'+name not in SP: SP['sh_'+name] = shadow(f)
        return 'sh_'+name
    def obj(s, u, v, box=None, shade=None, k='', solid=1, **x): OBJ.append(dict(s=s, u=round(u, 3), v=round(v, 3), k=k, **({'b': [round(q, 2) for q in box]} if box else {}), **({'sh': shade} if shade else {}), **({'solid': 1} if solid else {}), **x))
    rel = lambda u, v, a, b: (u, v, u+a, v+b); r = .3; spot = lambda u, v, r=.3: (u-r, v-r, u+r, v+r)
    Tsh = sh('tree', lambda t: ov(t, (-20,-1,21,9), (-8,0,8,4))); Psh = sh('pine', lambda t: ov(t, (-15,-2,19,7), (-34,-6,11,4), (-5,0,7,4)))
    # house, with the things on its porch
    SP['house'] = S.make_shop(); obj('house', S.HU, S.HV, (5.6, -1.6, 11.95, 4.4), sh('house', lambda t: H.ground_shadow(*t.floor(0))), 'house'); OBJ.append(dict(s='', u=8.2, v=4.6, b=[7.4, 4.3, 9.0, 4.95], solid=1, k=''))
    # work places
    SP.update(well=W.well(), oven=G.oven(), table=G.table(), board=G.board(), stall_back=G.stall()[0], stall_counter=G.stall()[1], stall_front=G.stall()[2], bench=G.bench(), cart=G.cart(), lamp=G.lamp(), hive=G.hive(), firewood=G.firewood(), sign=W.signpost(), scarecrow=W.scarecrow(), stump=W.stump(), dock=W.dock(), duck_l=W.duck())
    q = W.duck(); d = Spr(q.w, q.h, q.w-1-q.ox, q.oy); d.a = q.a[:, ::-1].copy(); SP['duck_r'] = d
    bx = lambda a, b, h: (lambda t: t.shadow_box(0, 0, a, b, h)); lampsh = sh('lamp', lambda t: slide(t, 3, 2, 40))
    obj('well', -1.35, .95, rel(-1.35, .95, 1.35, 1.35), sh('well', lambda t: slide(t, 15, 7, 26)), 'well'); obj('oven', 1.7, 4.2, rel(1.7, 4.2, 2.0, 1.5), sh('oven', bx(2, 1.5, 30)), 'oven'); obj('table', -.06, 3.69, rel(-.06, 3.69, 1.2, .95), sh('table', bx(1.2, .95, 9)), 'table')
    obj('board', 12.75, 5.05, (12.7, 4.85, 14.05, 5.2), sh('board', bx(1.25, .15, 30)), 'board'); obj('bench', 9.0, 10.3, rel(9.0, 10.3, 3.62, .75), sh('bench', bx(3.62, .75, 14)), 'bench'); obj('bench', 23.6, 4.3, rel(23.6, 4.3, 3.62, .75), 'sh_bench', 'bench')
    su, sv = 1.45, 9.3; ssh = sh('stall', lambda t: t.shadow_box(0, .95, 3.7, 1.55, 16) | t.shadow_box(-.25, -.2, 3.9, 1.8, 10)); obj('stall_back', su, sv, (su, sv, su+3.5, sv+.1), ssh, 'stallback', 0); obj('stall_counter', su, sv, (su-.1, sv+.85, su+3.6, sv+1.65), None, 'stall'); obj('stall_front', su, sv, (su-.28, sv+1.5, su+3.78, sv+1.72), None, 'canopy', 0)
    for a, b in ((0, .05), (3.4, .05)): OBJ.append(dict(s='', u=su+a, v=sv+b, b=[su+a-.05, sv+b-.05, su+a+.12, sv+b+.12], solid=1, k=''))
    obj('cart', 9.95, 8.0, rel(9.95, 8.0, 2.02, 1.25), sh('cart', bx(2.02, 1.25, 16)), 'cart'); obj('firewood', .75, 5.6, rel(.75, 5.6, 1.5, .6), sh('wood', bx(1.5, .6, 12)), 'woodpile'); obj('lamp', 15.62, 1.4, spot(15.62, 1.4, .18), lampsh, 'lamp'); obj('lamp', 8.5, 9.4, spot(8.5, 9.4, .18), lampsh, 'lamp')
    obj('sign', 15.4, 7.75, spot(15.4, 7.75, .2), sh('sign', lambda t: slide(t, 3, 2, 24)), 'sign'); obj('scarecrow', -1.5, -5.5, spot(-1.5, -5.5, .2), sh('scare', lambda t: slide(t, 6, 3, 26)), 'scarecrow')
    hsh_ = sh('hive', lambda t: slide(t, 9, 4, 13))
    for a, b in ((4.75,4.3),g.at(502,318),g.at(526,328),g.at(500,338)): obj('hive', a, b, rel(a, b, .68, .62), hsh_, 'hive')
    for i, (a, b) in enumerate(((4.4,-5.0),(5.7,-4.6),(19.4,-.7))): SP['hay%d' % i] = W.haystack((2,5,9)[i]); obj('hay%d' % i, a, b, spot(a, b, .8), sh('hay', lambda t: slide(t, 14, 6, 15)), 'hay')
    # goods and pots around the shop front
    small = lambda n, a, b, h: sh(n, lambda t: slide(t, a, b, h))
    SP.update(crate_cab=G.crate('cab'), crate_apple=G.crate('apple'), barrel_apple=G.barrel('apple'), barrel_lid=G.barrel('lid'), sack_a=G.sack(1), sack_b=G.sack(2), pot_cactus=G.pot('cactus'), pot_herb=G.pot('herb'), pot_flower=G.pot('flower'), basket_apple=G.basket('apple'))
    csh = sh('crate', bx(1.05, .85, 10)); psh = small('pot', 6, 3, 12)
    for n, a, b in (('crate_cab',12.85,2.35),('crate_apple',10.2,4.5)): obj(n, a, b, rel(a, b, 1.05, .85), csh)
    for n, a, b in (('pot_cactus',9.4,5.1),('pot_herb',11.75,5.0),('sack_b',12.3,4.2),('barrel_apple',.75,9.5),('sack_a',.95,10.6),('barrel_lid',-1.9,.9),('pot_flower',.6,2.7),('basket_apple',4.35,5.95)): obj(n, a, b, spot(a, b, .28), psh)
    for i in range(3): SP['bush%d' % i] = G.bush(i)
    bsh = small('bush', 9, 4, 10)
    for i, (n, a, b) in enumerate(((0,14.6,1.9),(2,14.7,3.7),(1,9.2,17.6),(0,-6.2,8.6),(2,21.6,17.5),(0,2.2,14.0),(1,-8.4,1.0))): obj('bush%d' % n, a, b, spot(a, b, .45), bsh, 'bush')
    for i, (a, b, w, h) in enumerate(((16.2,12.2,20,13),(10.6,11.95,14,9),(15.2,18.0,24,15),(16.6,17.7,13,8),(19.3,13.2,16,10),(9.9,16.9,12,8),(-2.4,9.9,22,14),(-1.5,10.4,12,8),(1.9,15.8,18,11),(26.6,3.4,22,14),(27.4,4.0,12,8),(-9.0,7.4,16,10),(6.2,21.2,14,9))):
        SP['rock%d' % i] = W.rock(i+1, w, h); obj('rock%d' % i, a, b, spot(a, b, w/50), sh('rock%d' % (w//6), lambda t, w=w, h=h: slide(t, w*.45, h*.3, h*.6)), 'rock')
    # ---------- trees: any of them can be chopped, the fruit trees also bear
    for i in range(3):
        SP['pine%d' % i] = W.pine(i+1, (84, 74, 92)[i]); SP['oak%d' % i] = N.tree((23, 31, 44)[i], None)
    for i, sd in enumerate((4, 8)):
        SP['apple%d' % i] = N.tree(sd, 'rp'); SP['orange%d' % i] = N.tree(sd, 'or'); SP['bare%d' % i] = N.tree(sd, None)
    for i, (x, y, f) in enumerate(((34,347,'apple'),(80,337,'apple'),(121,318,'apple'),(4,364,'apple'),(620,268,'orange'),(600,345,'orange'),(562,410,'orange'),(212,253,'orange'))): a, b = g.at(x, y); obj('%s%d' % (f, i % 2), a, b, spot(a, b, .32), Tsh, 'fruit', f=f, n=i % 2)
    a, b = g.at(418, 392); obj('oak0', a, b, spot(a, b, .32), Tsh, 'tree')
    rng = np.random.default_rng(12); edge = lambda x: np.interp(x, *EDGE); row = 0
    for y in range(6, 130, 17):
        for x in range(-4+(row % 2)*20, MW+20, 40):
            xx, yy = x+int(rng.integers(-6, 7)), y+int(rng.integers(-4, 5))
            if yy > edge(np.clip(xx, 0, MW))-6 or (196 < xx < 384 and yy > 70): continue
            a, b = g.at(xx, yy); n = '%s%d' % ('pine' if rng.random() < .62 else 'oak', rng.integers(3)); obj(n, a, b, spot(a, b, .3), Psh if n[0] == 'p' else Tsh, 'tree')
        row += 1
    for x, y, n in ((8,408,'pine0'),(636,408,'pine2'),(148,150,'oak1'),(560,72,'oak2'),(262,396,'oak2')): a, b = g.at(x, y); obj(n, a, b, spot(a, b, .3), Psh if n[0] == 'p' else Tsh, 'tree')
    for a, b in ((-3.8,10.6),(26.6,-1.6),(3.2,-7.2)): obj('stump', a, b, spot(a, b, .4), small('stump', 9, 4, 7), 'stump')
    # ---------- small growth: stands up, but can be walked through, and goes when a tile is dug
    for c in range(5):
        for i in range(4): SP['fl%d%d' % (c, i)] = W.flowers(c, i*7+1)
    for i in range(4): SP['tuft%d' % i] = W.tuft(i+20, 9, 12); SP['reed%d' % i] = W.tuft(i, 8, 17, True)
    solid = [o['b'] for o in OBJ if o.get('solid')]; free = lambda a, b: not any(q[0]-.1 < a < q[2]+.1 and q[1]-.1 < b < q[3]+.1 for q in solid)
    for i, (x, y, n, c0, c1) in enumerate(((500,352,9,0,1),(560,318,6,2,4),(232,372,9,1,3),(300,372,7,2,0),(352,338,4,4,1),(466,200,5,1,0),(408,196,4,3,1),(170,144,6,4,1),(182,300,4,1,4),(16,300,6,3,1),(586,60,5,0,4),(560,186,4,2,1),(420,322,4,4,0),(150,392,6,4,2),(632,214,3,0,1),(396,64,4,1,3),(486,96,4,4,1))):
        for k in range(n):
            t, d = k*2.4, 5.2*np.sqrt(k+.3); xx, yy = x+d*1.7*np.cos(t)+rng.uniform(-3, 3), y+d*.85*np.sin(t)+rng.uniform(-2, 2); a, b = g.at(xx, yy)
            if g.kind[int(np.clip(yy, 0, MH-1)), int(np.clip(xx, 0, MW-1))] in (K['meadow'], K['clover'], K['tall'], K['dry'], K['forest']) and free(a, b): DECO.append(['fl%d%d' % (c0 if rng.random() < .72 else c1, rng.integers(4)), round(a, 2), round(b, 2)])
    for i, (a, b) in enumerate(((-3.4,12.6),(-4.8,11.2),(-2.6,13.4),(-5.6,9.6),(1.0,16.9),(25.2,13.2),(26.2,12.8),(21.7,13.0),(19.6,6.6),(16.8,7.9),(8.8,21.8),(12.0,24.6),(-.6,8.2),(4.8,19.3),(21.4,1.2),(23.6,2.6),(16.4,3.8))): DECO.append(['tuft%d' % (i % 4), a, b])
    for i, (a, b) in enumerate(((10.4,16.3),(11.2,17.4),(16.6,16.8),(17.0,16.4),(13.0,11.35),(14.6,11.4),(17.4,13.1),(20.4,16.0),(12.4,18.0))): DECO.append(['reed%d' % (i % 4), a, b])
    FLOOR.append(['dock', 9.75, 13.7, [9.75, 13.7, 12.95, 14.85]])
    kd = g.kind; ch = 'mctdfesgbhwp'; cell = 4; rows = []        # meadow clover tall dry forest earth soil flag cobble shore water brick
    for y in range(0, MH, cell): rows.append(''.join(ch[np.bincount(kd[y:y+cell, x:x+cell].ravel(), minlength=12).argmax()] for x in range(0, MW, cell)))
    wat = kd == K['water']; RP = [[x, y] for y in range(0, MH-6, 7) for x in range((y//7 % 2)*9, MW-10, 19) if wat[y:y+5, max(x-3, 0):x+10].all()]
    for i, r_ in enumerate(E.RIPPLE): SP['rip%d' % i] = r_
    SP['bubble'] = G.bubble('pear'); b = SP['bubble']; b.a[3:13, 3:15] = C['wh2']
    for n, a, b in (('s', 4, 2), ('m', 6, 3), ('l', 14, 5)): sh('o'+n, lambda t, a=a, b=b: ov(t, (-1, 0, a, b)))
    for n in ('hen_house', 'cow_shed', 'trough_full', 'rain_full'): pass
    sh('coop', bx(2.0, 1.6, 26)); sh('shed', bx(3.4, 2.4, 40)); sh('trough', bx(1.6, .7, 8)); sh('post', lambda t: slide(t, 3, 2, 18)); sh('railu', lambda t: t.shadow_box(0, -.05, 1, .05, 12)); sh('railv', lambda t: t.shadow_box(-.05, 0, .05, 1, 12)); sh('sap', lambda t: ov(t, (-2, 0, 4, 2))); sh('young', lambda t: ov(t, (-8, -1, 12, 5)))
    return g, SP, OBJ, DECO, FLOOR, rows, RP
if __name__ == '__main__':
    o = sys.argv[1]; g, SP, OBJ, DECO, FLOOR, rows, RP = build(); print(len(SP), 'sprites', len(OBJ), 'objects', len(DECO), 'deco', len(RP), 'ripples'); pix.write(o+'/gw.png', pix.up(RGB[g.a], 2))
    t = Spr(MW, MH, OX, OY); t.a = g.a.copy(); m = np.zeros((MH, MW), bool)
    for q in OBJ:
        if 'sh' in q: k = Spr(MW, MH, OX, OY); k.blit(SP[q['sh']], *t.P(q['u'], q['v'])); m |= k.a >= 0
    E.shade_ground(t, m); L = [(8*(q['v']-q['u']) if 'b' not in q else 4*(q['b'][3]+q['b'][1]-q['b'][0]-q['b'][2]), q['s'], q['u'], q['v']) for q in OBJ if q['s']]+[(8*(d[2]-d[1]), d[0], d[1], d[2]) for d in DECO]
    [t.blit(SP[f[0]], *t.P(f[1], f[2])) for f in FLOOR]; [t.blit(SP[n], *t.P(u, v)) for _, n, u, v in sorted(L)]; pix.write(o+'/gwo.png', pix.up(RGB[t.a], 3))
