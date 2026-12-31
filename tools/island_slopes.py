"""The volcano's slopes, the only high ground on the island: crags, short walls and grassy ramps that run out into the flat plain.
The idea and the numbers for shape, light and joints come from GPT's Fire Mountain study; masks tied to one picture were replaced by rules that work anywhere.
One mask, FACE, says what is a rock face. The drawing, the walking, the planting and the route finder all read it, so what looks like a wall is a wall."""
import math, numpy as np
ease = lambda q: (lambda c: c*c*(3-2*c))(np.clip(q, 0., 1.))
HOP = 17                                                     # the highest wall you can hop, in pixels
LADDER = 'ln4 pl0 lf0 lf1 lf2 lf3 lf4 lf5 pl3 gr3 gr4 gr5 sa0'.split()
STONE = {1: 'ln1 rs0 rs1 rs2 rs3 rs4 rl0 rl1 rl2 rl3 rl4', 2: 'rs1 rs3 rl0 rl1 rl2 rl3 rl4 wh0 wh1 wh2 wh3', 0: 'ln1 rs1 rs3 rs4 rl0 rl1 sl3 rl2 rl3 rl4 wh0', 3: 'ln1 ln2 ws0 ws1 ws2 wl1 wl2 wl3 ta2 rl3 rl4'}

TOP = (106.5, 37.5)                                          # the middle of the crater, in tiles
def flows(G, u, v, px, seed=4):
    """lava that ran down and set hard: long tongues with steep sides and a blunt end, and grassy gullies between them. Walls run downhill, so they never make steps around the mountain.
    Gives the extra height in pixels, and how fresh (bare) the lava is"""
    rng = np.random.default_rng(seed); du, dv = u-TOP[0], v-TOP[1]; r = np.hypot(du, dv); th = np.arctan2(dv, du); nz = lambda s, k: G.noise(u, v, s, k)-.5; D = np.zeros_like(r); fresh = np.zeros_like(r); n = 13; jag = .9*nz(2.3, 611)+.5*nz(.8, 612)
    for i in range(n):
        a0 = (i+.5+rng.uniform(-.28, .28))*2*np.pi/n; r0 = rng.uniform(4.2, 8.5); r1 = rng.uniform(14, 27); wide = rng.uniform(1.0, 1.9); high = rng.uniform(13, 27); k, ph, sw = rng.uniform(.28, .5), rng.uniform(0, 6.28), rng.uniform(.10, .2); new = rng.random() < .5
        a = th-a0-sw*np.sin(r*k+ph); a = (a+np.pi) % (2*np.pi)-np.pi; far = np.clip((r-r0)/(r1-r0), 0, 1); w = wide*(.55+.85*far); d = a*np.maximum(r, 1)+jag; q = np.hypot(d/w, np.clip((r-(r1-1.5*w))/(1.5*w), 0, None)); rise = ease((r-r0)/4.5)*(np.abs(a) < 1.2)
        h = high*rise*(1-ease((q-.80)/.30))*(.86+.4*nz(1.9, 613+i)); m = h > D; D = np.where(m, h, D)
        if new: fresh = np.maximum(fresh, rise*(q < .98))
    # loose crags: a block of harder rock that sticks out of the slope. Small and scattered
    done = []
    for _ in range(400):
        if len(done) == 24: break
        a, R = rng.uniform(0, 6.28), rng.uniform(7, 25); x, y, rr = TOP[0]+R*math.cos(a), TOP[1]+R*math.sin(a), rng.uniform(.8, 1.7); j, i = int(y*G.S), int(x*G.S)
        if not (0 <= j < G.FH and 0 <= i < G.FW) or px[j, i] < 14 or D[j, i] > 3 or G.F['DT'][j, i] < .6 or any(math.hypot(x-p, y-t) < 3.6 for p, t in done): continue
        done.append((x, y)); q = np.hypot((u-x)/rr, (v-y)/rr)+.5*jag; h = np.clip(px[j, i]+9-px, 0, 20)*(1-ease((q-.8)/.25)); D = np.maximum(D, h)
    return D-13*(1-ease((r-1.6)/2.2)), fresh                 # and a shallow bowl at the very top

def reshape(G, px, u, v):
    """works on the fine grid of island_ground.fields(): new heights, where they apply, and the rock faces"""
    F, S, blur = G.F, G.S, G.blur; nz = lambda s, k: G.noise(u, v, s, k)-.5; wet = G.reach(F['river'] | F['stream'], 4.)
    w = ease(F['MT']*1.6)*ease((F['dsea']-.5)/.9)*ease((wet-.35)/.9); w[w < .04] = 0; trail = blur((F['DT'] < .5).astype(float), 5)
    D, fresh = flows(G, u, v, px); D = D*np.where(D > 0, ease(px/9), 1)*(1-ease(trail/.6)); F['FLOW'] = (fresh*(w > .3)*(trail < .4)).astype(np.float32)
    z = blur(px, 3)+D+ease(px/20)*(4.5*nz(3.4, 684)+2.2*nz(1.5, 685)); Z = F['Z']*(1-w)+np.maximum(z, 0)*w; gv, gu = np.gradient(blur(D, 1), 1./S); local = ease((blur(np.hypot(gu, gv), 1)-6)/9)
    # a face is ground that drops steeply: toward you, to the side, or away from you
    gv, gu = np.gradient(blur(Z, 1), 1./S); dy = (14*gv-12*gu)/208; dx = 8*(gu+gv)/208; rough = G.noise(u, v, .63, 745)-.5; steep = np.hypot(dx*1.5, dy); lo = local*w
    face = ((-dy > .73+rough*.32) | (steep > 1.15+rough*.37)) & ((lo > .17) | (steep > 2)) & (w > 0) & (F['DT'] > .5) & F['LAND'] & (trail < .5)
    face = blur(face.astype(float), 1) > .5
    # height of the whole wall at every point of it: follow the slope to its top and its foot
    j, i = np.nonzero(face); n = np.hypot(gu, gv)+1e-6; du, dv = gu/n, gv/n; ends = []
    for s in (1, -1):
        y, x = j+.5, i+.5; live = np.ones(len(j), bool)
        for _ in range(64):
            a, b = np.clip(y.astype(int), 0, G.FH-1), np.clip(x.astype(int), 0, G.FW-1); live &= face[a, b]
            if not live.any(): break
            y = y+np.where(live, dv[a, b]*s, 0); x = x+np.where(live, du[a, b]*s, 0)
        ends.append(Z[np.clip(y.astype(int), 0, G.FH-1), np.clip(x.astype(int), 0, G.FW-1)])
    tall = np.zeros_like(Z); tall[j, i] = ends[0]-ends[1]; low = face & (tall < 6); face &= ~low      # a wrinkle of a few pixels is no wall
    face &= blur(face.astype(float), 2) > .42; face &= blur(face.astype(float), 6) > .12; face &= blur(face.astype(float), 12) > .10                                             # and neither is a speck
    # a sliver of ground between two walls, narrower than your feet, is wall too: you could hop in and not out
    thin = ~face & (blur(face.astype(float), 6) > .25)
    if thin.any():
        opened = lambda m, r: blur((blur(m.astype(float), r) > .999).astype(float), r) > 1e-9
        face |= thin & ~opened(~face, 3) & (F['DT'] > .5) & (trail < .5) & (w > .3)
    # ground that is not a wall must be walkable: ease the spots that are too steep to walk and too small to be a wall
    for _ in range(8):
        hop = np.maximum(np.abs(np.roll(Z, -2, 0)-Z), np.abs(np.roll(Z, -2, 1)-Z)); hot = (hop > 3.6) & ~face & ~np.roll(face, -2, 0) & ~np.roll(face, -2, 1) & (w > 0)
        if not hot.any(): break
        k = np.minimum(blur(hot.astype(float), 3)*6, 1)*np.minimum(w*4, 1)*~face; Z = Z*(1-k)+blur(Z, 3)*k
    # ridges: land that falls away behind an edge lies in shade, paler where it lies much lower; the edge itself catches light.
    # one screen row up is 12/208 tile east and 14/208 north, so looking along that line tells what stands in front of or behind a point
    zb = blur(Z, 2).astype(np.float32); y0, x0 = [int(k.min()) for k in np.nonzero(w > .04)]; y1, x1 = [int(k.max())+1 for k in np.nonzero(w > .04)]; here = zb[y0:y1, x0:x1]; yy, xx = np.arange(y0, y1), np.arange(x0, x1)
    def row(k): return zb[np.clip(yy+round(k*14*S/208), 0, G.FH-1)][:, np.clip(xx-round(k*12*S/208), 0, G.FW-1)]
    back = np.zeros_like(here); far = back.copy(); cap = back.copy(); hump = back.copy()
    for k in range(2, 100, 3):
        d = row(k)-here; far = np.maximum(far, d)
        if k < 60: back = np.maximum(back, (d-3)*np.float32(np.exp(-k/24.)))
        if k < 13: hump = np.maximum(hump, d)
    for k in range(3, 18, 2): cap = np.maximum(cap, (here-row(-k)-4)*np.float32(np.exp(-k/9.)))
    full = lambda a: (lambda o: (o.__setitem__((slice(y0, y1), slice(x0, x1)), a), o)[1])(np.zeros(Z.shape, np.float32)); on = ease(w/.4)
    F.update(BACK=full(np.clip(back/7., 0, 1.15))*on, FAR=full(ease((far-26)/34.))*on, CAP=full(ease(cap/3.2)*(1-ease((hump-1.5)/3.5)))*on)
    F.update(Zs=np.where(w > .04, Z, F['Z']).astype(np.float32), Z=Z.astype(np.float32), W=w.astype(np.float32), FACE=face, TALL=tall.astype(np.float32), ROUGH=rough.astype(np.float32))

def smooth(G, a, u, v):
    """reads the grid between its samples, so slopes show no stair pattern"""
    y, x = np.clip(v*G.S-.5, 0, G.FH-1.01), np.clip(u*G.S-.5, 0, G.FW-1.01); j, i = y.astype(int), x.astype(int); g, f = y-j, x-i
    return (a[j, i]*(1-f)+a[j, i+1]*f)*(1-g)+(a[j+1, i]*(1-f)+a[j+1, i+1]*f)*g
def pblur(a, r):
    for ax, l in enumerate((round(2*r), round(r*1.55))):
        c = np.cumsum(np.pad(a.astype(float), [(l+1, l) if k == ax else (0, 0) for k in (0, 1)], 'edge'), ax); a = (np.take(c, range(2*l+1, c.shape[ax]), ax)-np.take(c, range(c.shape[ax]-2*l-1), ax))/(2*l+1)
    return a

def draw(G, x0, y0, w, h, marks):
    """one window of the picture on the reshaped slopes: colours, heights, and where it counts"""
    F, C, K, hsh, noise = G.F, G.C, G.K, G.hsh, G.noise; M = 30; X0, Y0, W2, H2 = x0-M, y0-M, w+2*M, h+2*M; crop = lambda a: a[M:-M, M:-M]
    ramp = lambda keys, t: np.array([C[k] for k in keys.split()])[np.clip(t.astype(int), 0, len(keys.split())-1)]; SH = np.array([G.E.GS.get(i, i) for i in range(84)])
    Y, X = np.mgrid[:H2, :W2]; yy, xx = np.mgrid[-20:H2+250:.5, -24:W2+25]; fl = yy+Y0; fx = xx+X0+.5; uu, vv = (8*fx-12*fl)/208, (8*fx+14*fl)/208; ww = smooth(G, F['W'], uu, vv)
    if not (ww > .04).any(): return None
    # from the front backwards, the first ground that reaches each pixel is the one you see
    z = smooth(G, F['Z'], uu, vv); rev = np.minimum.accumulate((yy-z)[::-1], 0)[::-1]; b = np.column_stack([np.interp(np.arange(H2)+.5, rev[:, 24+i], np.arange(len(z))) for i in range(W2)]); i = np.clip(b.astype(int), 0, len(z)-2); f = b-i; proj = lambda a: a[i, X+24]*(1-f)+a[i+1, X+24]*f
    U, V, El, Wp = proj(uu), proj(vv), proj(z), proj(ww); gx, gy = X+X0, Y+Y0; tooth = hsh(gx[0]//3+(hsh(gx[0]//7) % 2), 0, 77) % 6; uj, vj = U-12*tooth[None]/208, V+14*tooth[None]/208
    t0, tj = G.surface(U, V), G.surface(uj, vj); GR = G.GR; t = np.where(GR[t0] & GR[tj] & (np.abs(smooth(G, F['Z'], uj, vj)-El) < 2.5), tj, t0); a = G.colours(t, U, V, uj, vj, gx, gy); grass = GR[t]; path = t == K['dirt']
    e = a.copy(); e[2:] = a[:-2]; g2 = grass & np.roll(grass, 2, 0) & (a != e) & (hsh(gx, gy//5, 17) % 3 == 0); a = np.where(g2, e, a)
    grad = lambda q: np.gradient(q, .5, 1.); dy, dx = grad(pblur(z, 1.2)); by, bx = grad(pblur(z, 6)); sv, su = proj(-dy), proj(-dx); rough = noise(U, V, .63, 745)-.5; fine = noise(U, V, .25, 749)-.5; light = proj(-bx*1.55+by*.42)+.33*su+rough*.24
    front = (G.at('FACE', U, V)) & (sv > -.18) & ~path
    rank = np.full(84, -1.)
    for j, k in enumerate(LADDER): rank[C[k]] = j
    for k, j in (('gr0', 4), ('gr1', 5), ('gr2', 8), ('pl2', 5)): rank[C[k]] = j
    m = grass & ~front & (rank[a] >= 0); a[m] = ramp(' '.join(LADDER), np.round(rank[a]+np.clip(light*2.6, -2.2, 1.0)+rough*.9+fine*.4))[m]
    bl = grass & ~front & (hsh(gx, gy//2, 19) % 53 == 0); s0 = a.copy()
    for p, q in (('gr4', 'gr3'), ('gr5', 'gr4'), ('gr3', 'gr2'), ('lf5', 'lf4'), ('lf4', 'lf3'), ('lf3', 'lf2'), ('pl3', 'lf4'), ('sa0', 'gr5')): a[bl & (s0 == C[p])] = C[q]
    s = G.Spr(W2, H2); s.a = a
    for name, n, (mx, my) in marks: s.blit(G.MARKS[name][n], mx-X0, my-Y0)
    a = s.a; shade = (light < -.5) & ~path & ~front & ~m
    # stone breaks along uneven upright seams; the tones follow the rock below
    ex = gx+.9*(noise(gx, gy, 7, 797)-.5)+.55*(noise(gx, gy, 4, 799)-.5); ey = gy*.62+1.6*rough; d0, d1, ids, mx, my = G.voronoi(ex, ey, 8.1, 66); dif = d1-d0; lit = np.clip(su*.38+light*.36, -.75, .42)
    st = 3.95+lit*2.05+.59*(ids % 3-1)+.48*rough+.38*fine; st += np.where(ex > mx+1.5, 1., 0)+np.where(ey < my-2.6, .9, 0); st -= np.where(dif < 1.11, 1.72, 0)+np.where(ey > my+2.7, .85, 0); st = np.where(lit < -.2, st-.5, st); edge = front & ~np.roll(front, 1, 0); foot = front & ~np.roll(front, -1, 0); st += edge*1.15-foot*1.7-.52*(ex < mx-2)+.72*((ex > mx+1.9) & (ey < my+1) & (dif > 1.6))
    # a wall seen edge-on is a few pixels wide: no black seams there, or it looks like a crack in the ground
    thin = front & ~(np.roll(front, 4, 1) & np.roll(front, -4, 1)); st = np.maximum(st, np.where(thin, 2.6+.8*(ids % 2), .8))
    lv, lm, er = G.at('lava', U, V), G.at('lime', U, V), G.at('earth', U, V); rk = np.where(lv > .35, 1, np.where(er > .5, 3, np.where(lm > .45, 2, 0)))
    for r, ks in STONE.items(): m = front & (rk == r); a[m] = ramp(ks, st)[m]
    for k in range(3): m = front & np.roll(grass & ~front, k+1, 0) & (hsh(gx//2, 0, 76) % 5 > k); a[m] = np.where(lit > .05, C['lf4'], C['lf0'])[m]
    # grass darkens beside higher ground, brightest along an open edge
    hh = pblur(El, .55); near = lambda q, x, y: np.roll(q, (-y, -x), (0, 1)); oc = np.zeros_like(hh)
    for x_, y_, k in ((-1, 0, .5), (-1, -1, .29), (0, -1, .12), (-1, 1, .09)):
        best = np.zeros_like(hh)
        for n in (2, 4, 6, 8, 11, 15, 19, 24): r = n*np.hypot(x_, y_); best = np.maximum(best, ((near(hh, n*x_, n*y_)-hh)-.39*r)/(3+.27*r))
        oc += np.minimum(1.25, best)*k
    sun = sum(np.clip((hh-near(hh, p*5, r*5)-2.8)/4, 0, 1)/3 for p, r in ((1, 0), (1, 1), (0, 1)))
    toe = np.zeros_like(hh)
    for x_, y_ in ((-1, 0), (-1, -1), (0, -1)):
        for k in range(1, 10): toe = np.maximum(toe, near(front, x_*k, y_*k)*(near(hh, x_*k, y_*k) > hh+.26*k)*(1-k/10)**1.4)
    toe = pblur(toe, 1); r0 = rank[a]; lev = r0-np.round(6.2*oc-1.65*sun+.8*(noise(gx, gy*1.4, 6, 723)-.5)+.85*(noise(gx, gy*1.6, 16, 615)-.5)); lev = np.where(toe > 0, np.maximum(2, lev-np.round(3.3*toe)), lev); m = (r0 >= 0) & grass & ~front & (r0 != lev); a[m] = ramp(' '.join(LADDER), lev)[m]
    # the ridge: light along the edge, shade behind it, and a pale far side
    bk, fr, cp = proj(smooth(G, F['BACK'], uu, vv)), proj(smooth(G, F['FAR'], uu, vv)), proj(smooth(G, F['CAP'], uu, vv)); s1, s2 = noise(gx, gy*2., 18, 124)-.5, noise(gx, gy*1.8, 5.2, 631)-.5; tone = STONE[1].split(); rs = np.full(84, -1.)
    for j, k in enumerate(tone): rs[C[k]] = j
    r1 = rs[a]; m = (r1 >= 0) & ~front & ~path & (t != K['sulph']) & ((bk > .12) | (cp > .12)); lev = 3.5+(r1-3.5)*(1-.5*np.minimum(bk, 1))-2.3*bk+1.1*fr+2.7*cp*(.75+s2)+(1.3*s1+.7*s2)*np.maximum(bk, cp); a[m] = ramp(STONE[1], np.round(lev))[m]
    m = (r1 >= 0) & ~front & ~path & (fr > .55+.5*s2) & (bk > .1); a[m] = ramp('rs2 rs3 rs4 sk1 sk1 sk2', np.round(1.9+1.3*s1+.8*s2+.4*(r1-3.6)-1.2*bk))[m]
    r0 = rank[a]; m = grass & ~front & (r0 >= 0) & ((bk > .15) | (cp > .2)); a[m] = ramp(' '.join(LADDER), np.round(r0-2.8*bk-.6*fr+1.6*cp+.8*s2))[m]; shade |= grass & ~front & (r0 < 0) & (bk > .45+.4*s2)
    jump = np.zeros_like(El); jump[2:] = El[2:]-El[:-2]; m = (jump > 3) & (cp > .35) & ~front & ~path & (s2 > -.3); a[m & (r1 >= 0)] = C['rl4']; a[m & grass] = C['gr5']
    m = ~grass & ~front & ~path & (toe > .3); shade |= m; a = np.where(shade, SH[a]+G.SHOW, a)
    return crop(a).astype(np.uint8), np.clip(np.round(crop(El)+4), 0, 255).astype(np.uint8), crop(Wp) > .04

