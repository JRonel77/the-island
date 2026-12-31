"""save every sprite, then check it: palette, size against the scale table, tones/texture, silhouette sheet"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import art_nature as N, art_people as Q, art_props as G, art_cabin as H
o = sys.argv[1]
def stall():
    b, c, f = G.stall(); t = Spr(b.w, b.h, b.ox, b.oy); [t.blit(q, t.ox, t.oy) for q in (b, c, f)]; return t.trim()
S = dict(shop=H.full_shop(), stall=stall(), keeper=Q.keeper(), rabbit=Q.rabbit(), fox_back=Q.fox_back(), bear=Q.bear(), frog=Q.frog(),
 tree_a=N.tree(2), tree_b=N.tree(5), tree_c=N.tree(8), oven=G.oven(), cart=G.cart(), table=G.table(), bench=G.bench(), board=G.board(), lamp=G.lamp(), hive=G.hive(), firewood=G.firewood(),
 fence_v=G.fence('v',1), fence_u=G.fence('u',1), basket_egg=G.basket('egg'), basket_apple=G.basket('apple'), basket_loaf=G.basket('loaf'), bubble=G.bubble('pear'))
S.update({'crate_'+k: G.crate(k) for k in ('pear','apple','cab','loaf','jar','egg')}); S.update({'barrel_'+k: G.barrel(k) for k in ('lid','apple','pear')}); S.update({'sack_%d' % i: G.sack(i) for i in range(3)}); S.update({'pot_'+k: G.pot(k) for k in ('flower','herb','cactus','bush')}); S.update({'bush_%d' % i: G.bush(i) for i in range(3)})
# scale table (art px): name -> (axis, low, high)
# ground tiles, cut from the painted ground as true 26x16 diamonds; at least 3 of each
import scene as Z
def tile(kind, i):
    g = Spr(150, 120, 20, 70); g.a[:] = C['gr4']; u, v = g.floor(); r = np.random.default_rng(i*5+7)
    if kind == 'path_u': N.paint_path(g, u+i*1.7, v, (u > -2) & (u < 9))
    if kind == 'path_v': N.paint_path(g, v+i*1.7, u, (v > -4) & (v < 6))
    if kind == 'sand': g.a[np.sqrt((u-.5)**2+(v-.5)**2)+.1*np.sin(np.arctan2(v-.5,u-.5)*(4+i)+i) < .47] = C['sa0']
    x, y = g.P(.5,.5)
    if kind == 'grass':
        if i < 3: g.blit(N.decal((N.V1,N.V2,N.V3)[i]), x-5+3*i, y-3+i)
        if i in (1, 3): g.blit(N.decal(N.TICK2 if i == 1 else N.TICK), x+5, y+1)
    if kind == 'puff': g.blit(N.decal((N.PUFF,N.PUFF1,[q[::-1] for q in N.PUFF])[i], N.PKEY), x-6, y-3)
    m = g.mask([g.P(0,0),g.P(1,0),g.P(1,1),g.P(0,1)]); g.a[~m] = -1; return g.trim()
for kind, n in (('grass',4),('path_u',3),('path_v',3),('sand',3),('puff',3)): S.update({'tile_%s_%s' % (kind, 'abcd'[i]): tile(kind, i) for i in range(n)})
_z = Z.Scene(); _z.a[:] = -1; Z.fringe(_z, np.random.default_rng(4)); _z.a[:225] = -1

for i, x in enumerate((2, 26, 50, 116, 140, 164)):
    q = _z.a[:, x:x+24]; ys = np.where((q >= 0).any(1))[0]; t = Spr(24, ys[-1]-ys[0]+1); t.a = q[ys[0]:ys[-1]+1].copy(); S['fringe_%s_%s' % ('left' if i < 3 else 'right', 'abc'[i%3])] = t

# the full map: new sprites, three or more of each common one, and three tiles of every ground surface
import art_wild as W, world as M
S.update({'pine_%s' % 'abc'[i]: W.pine(*q) for i, q in enumerate(((1,84),(2,72),(3,92)))}); S.update({'rock_%s' % 'abc'[i]: W.rock(*q) for i, q in enumerate(((1,16,11),(2,22,14),(4,11,7)))}); S.update({'grass_tuft_%s' % 'abc'[i]: W.tuft(i+1, 9, 12) for i in range(3)}); S.update({'reeds_%s' % 'abc'[i]: W.tuft(i+3, 8, 17, True) for i in range(3)}); S.update({'flowers_%s' % 'abcde'[i]: W.flowers(i, i) for i in range(5)}); S.update({'lily_%s' % 'abc'[i]: W.lily(i) for i in range(3)}); S.update({'butterfly_%s' % 'abc'[i]: W.butterfly(i) for i in range(3)})
S.update({'crop_%s_%s' % (k, 'abc'[i]): W.crop(k, i) for k, n in (('pumpkin',3),('cabbage',3),('carrot',2),('wheat',3),('sprout',2)) for i in range(n)}); S.update({'haystack_%s' % 'abc'[i]: W.haystack(q) for i, q in enumerate((2,5,9))})
S.update(stump=W.stump(), scarecrow=W.scarecrow(), signpost=W.signpost(), well=W.well(), dock=W.dock(), duck=W.duck(), hen_white=W.hen(), hen_brown=W.hen('b'), tree_apple=N.tree(4,'rp'), tree_orange=N.tree(5,'or'))
_w = M.world(); _k = _w.kind; dia = Spr(26, 17, 0, 8); dm = dia.mask([(0,8),(14,0),(26,8),(12,16)]); short = []
for ki, kn in enumerate(M.E.KIND):
    got = []
    for y in range(0, _w.h-17, 3):
        for x in range(0, _w.w-26, 5):
            if len(got) < 40 and (_k[y:y+17, x:x+26][dm] == ki).mean() > (.97 if kn != 'brick' else .8): got.append((x, y))
    for i, (x, y) in enumerate(got[::max(1, len(got)//3)][:3]):
        t = Spr(26, 17, 0, 8); t.a[dm] = _w.bare[y:y+17, x:x+26][dm]; S['ground_%s_%s' % (kn, 'abc'[i])] = t
    if len(got) < 3: short.append((kn, len(got)))
im = pix.read(ROOT+'/world/map.png')[..., :3]; P_ = set(map(tuple, RGB.tolist())); off = sum(tuple(p) not in P_ for p in np.unique(im.reshape(-1, 3), axis=0).tolist()); void = int((im == RGB[C['vo0']]).all(-1).sum())
print('map', im.shape[1], 'x', im.shape[0], '| colours off palette:', off, '| dead-space pixels:', void, '| empty pixels:', int((_w.a < 0).sum()), '| surfaces short of 3 tiles:', short)
g = _w.bare; b = [max(np.bincount(g[y:y+40, x:x+40].ravel()))/1600 for y in range(0, 400, 40) for x in range(0, 640, 40)]; print('biggest single colour in any 40x40 block of ground: worst %.0f%%, typical %.0f%%' % (max(b)*100, np.median(b)*100))
# from the bible's table, plus or minus 1 px. barrel, cart body and hive are the nearest listed objects, not the same ones
SC = dict(keeper=[('h',27,29),('w',13,15)], pot_cactus=[('h',24,26),('w',11,13)], hive=[('w',21,23)], bench=[('w',61,63)], shop=[('w',172,174),('h',202,204)], tree_a=[('h',68,70)], tree_b=[('h',68,70)], tree_c=[('h',68,70)], table=[('w',29,31)])
pal = set(map(tuple, RGB.tolist())); bad = 0; print('%-13s %-9s tones change  size check' % ('sprite','w x h'))
for n, s in S.items():
    s.save(n); im = pix.read(ROOT+'/sprites/%s.png' % n); a = im[..., 3] if im.shape[2] == 4 else np.full(im.shape[:2], 255); off = [p for p in map(tuple, im[a > 0][:, :3].tolist()) if p not in pal]; bad += len(off) + int(((a > 0) & (a < 255)).sum())
    m = s.a >= 0; e = (s.a[:-1,:-1] != s.a[1:,:-1]) | (s.a[:-1,:-1] != s.a[:-1,1:]); r = ' '.join('%s %d in %d-%d %s' % (x, v, lo, hi, 'ok' if lo <= v <= hi else 'FAIL') for x, lo, hi in SC.get(n, []) for v in [s.h if x == 'h' else s.w])
    print('%-13s %3dx%-5d %4d  %.2f   %s' % (n, s.w, s.h, len(np.unique(s.a[m])), e[m[:-1,:-1]].mean(), r))
import json; json.dump({n: dict(w=int(s.w), h=int(s.h), anchor=[int(s.ox), int(s.oy)]) for n, s in S.items()}, open(ROOT+'/sprites/sprites.json','w'), indent=1)
print('sprites', len(S), '| off-palette or half-clear pixels:', bad)
W = 420; g = np.full((1600, W, 3), 230, np.uint8); x = y = 4; rh = 0
for n, s in S.items():
    if x+s.w > W-4: x = 4; y += rh+6; rh = 0
    g[y:y+s.h, x:x+s.w][s.a >= 0] = 0; x += s.w+6; rh = max(rh, s.h)
pix.write(o+'/silhouettes.png', pix.up(g[:y+rh+4], 3))

# holes: clear pixels fully enclosed by a crown would let the lawn show through
for n in ('tree_a','tree_b','tree_c'):
    q = S[n].a[:46] >= 0; h = sum(1 for y in range(1,45) for x in range(1,q.shape[1]-1) if not q[y,x] and q[y,:x].any() and q[y,x+1:].any() and q[:y,x].any() and S[n].a[y+1:46,x].max() >= 0 and q[y-1,x]+q[y+1,x]+q[y,x-1]+q[y,x+1] >= 3); print(n, 'pinholes in crown:', h)
# contact sheet of everything
W = 420; g = Spr(W, 1600); g.a[:] = C['gr4']; x = y = 4; rh = 0
for n, s in sorted(S.items(), key=lambda q: -q[1].h):
    if x+s.w > W-4: x = 4; y += rh+5; rh = 0
    g.blit(s, x+s.ox, y+s.oy); x += s.w+5; rh = max(rh, s.h)
pix.write(ROOT+'/bible/sprite_sheet_x4.png', pix.up(RGB[g.a[:y+rh+4]], 4))

print('roof rise per tile: main %.0f, wing %.0f (limit 20) %s' % (H.K, H.WK, 'ok' if max(H.K, H.WK) < 20 else 'FAIL'))
