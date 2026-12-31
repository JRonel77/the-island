"""The island's ground as one big pixel picture, plus the height grid the game walks on.
The land is flat. Only the volcano rises from it; its slopes are shaped in island_slopes.py. Every pixel looks down until it meets the ground, so nothing overlaps wrongly.
Values in the picture: 0-83 palette colour, 84-167 the same colour already lying in a cliff's shadow, 168 and up moving water (see CODES)."""
import sys, math, multiprocessing as mp, numpy as np
from sprite import *; import ground as E, art_nature as N, island_places as IP
from iso import hsh, LU, LV; from ground import noise, voronoi; import island_slopes as SL_
S = 16; TW, TH_ = IP.W, IP.H; FW, FH = TW*S, TH_*S; STEP = 14; WATER = -4
PEAK = 226                                                 # the volcano's height in the picture, in pixels
CODES = dict(sea=168, river=200, fall=216, bar=224)       # 32 bands of surf, 16 of flow, 8 of falling water, 4 tones of the tidal bar
SHOW = 84
KIND = ['meadow','clover','tall','dry','forest','needle','moss','litter','mud','pool','ash','lava','granite','reef','red','sand','wsand','bsand','dirt','clay','wclay','salt','gravel','sulph']; K = {k: i for i, k in enumerate(KIND)}
GRASSY = ('meadow','clover','tall','dry','forest','needle','moss','litter','mud'); GR = np.array([k in GRASSY for k in KIND])

def blur(a, r):
    for ax in (0, 1):
        c = np.cumsum(np.pad(a.astype(np.float64), [(r+1, r) if i == ax else (0, 0) for i in (0, 1)], 'edge'), ax); n = 2*r+1; a = (np.take(c, range(n, c.shape[ax]), ax)-np.take(c, range(0, c.shape[ax]-n), ax))/n
    return a
def finer(a):
    """tile values to fine samples, straight lines between tile middles"""
    q = lambda n, m: np.clip((np.arange(n)+.5)/S-.5, 0, m-1); y, x = q(FH, TH_), q(FW, TW); j, i = np.minimum(y.astype(int), TH_-2), np.minimum(x.astype(int), TW-2); g, f = (y-j)[:, None], (x-i)[None]
    return (a[j][:, i]*(1-f)+a[j][:, i+1]*f)*(1-g)+(a[j+1][:, i]*(1-f)+a[j+1][:, i+1]*f)*g
block = lambda a: np.repeat(np.repeat(a, S, 0), S, 1)
def reach(m, far):
    """distance in tiles to the nearest True, up to far; worked out on half samples"""
    q = m[::2, ::2]; h, w = q.shape; s = S//2; r = int(far*s)+1; big = 1e6; d = np.where(q, 0., big)
    for ax in (1,):
        x = np.arange(w)[None]; a = np.maximum.accumulate(np.where(q, x, -big), 1); b = np.minimum.accumulate(np.where(q, x, big)[:, ::-1], 1)[:, ::-1]; d = np.minimum(x-a, b-x)
    d2 = np.minimum(d, big)**2; o = d2.copy()
    for k in range(1, r+1): o[k:] = np.minimum(o[k:], d2[:-k]+k*k); o[:-k] = np.minimum(o[:-k], d2[k:]+k*k)
    o = np.minimum(np.sqrt(o)/s, far); return np.repeat(np.repeat(o, 2, 0), 2, 1)
def soften(p, n=2):
    p = np.array(p, float)
    for _ in range(n): q = p.copy(); q[1:-1] = (p[:-2]+2*p[1:-1]+p[2:])/4; p = q
    return p
def walkline(p, gap=.12):
    """evenly spaced points along a bent line, with the distance travelled"""
    d = np.hypot(*np.diff(p, axis=0).T); c = np.r_[0, np.cumsum(d)]; t = np.arange(0, c[-1], gap); return np.c_[np.interp(t, c, p[:, 0]), np.interp(t, c, p[:, 1])], t
def stamp(pts, vals, far, D, *out):
    """keep, for every fine sample near the line, the closest point's values"""
    r = int(far*S)+1
    for k, (u, v) in enumerate(pts):
        x, y = int(u*S), int(v*S); x0, x1, y0, y1 = max(x-r, 0), min(x+r+1, FW), max(y-r, 0), min(y+r+1, FH)
        if x1 <= x0 or y1 <= y0: continue
        d = np.hypot((np.arange(x0, x1)+.5)/S-u, ((np.arange(y0, y1)+.5)/S-v)[:, None]); q = D[y0:y1, x0:x1]; m = d < q; q[m] = d[m]
        for o, w in zip(out, vals): o[y0:y1, x0:x1][m] = w[k]

F = {}
def network(L, PL, br, west):
    """one web of narrow trails: each new one joins the trails that are already there. Kept in island/trails.json until the land changes"""
    import hashlib, json, os
    f = ROOT+'/island/trails.json'; key = hashlib.sha256(L['h'].round(2).tobytes()+repr(sorted(PL.items())).encode()).hexdigest()[:16]
    if os.path.exists(f):
        q = json.load(open(f))
        if q['key'] == key: return q['trails']
    b = PL['base']; used = np.zeros((TH_, TW), bool); out = {}; near = sorted((k for k in PL if k not in ('base', 'bridge')), key=lambda k: (k in west, math.hypot(PL[k][0]-b[0], PL[k][1]-b[1])))
    for k in near:
        w = k in west; _, p = IP.walk(L, b, bridge=br if w else None, boards=w, tide=w, trail=used if used.any() else None, worn=.45); r = [(int(x), int(y)) for x, y in IP.route(p, *PL[k])][::-1]; out[k] = r
        for x, y in r: used[y, x] = True
    json.dump(dict(about='Trails from home to every place, as tiles', key=key, trails=out), open(f, 'w'), separators=(',', ':')); return out
# flat shores that a place needs: offset from its marker, half sizes in tiles, ground. The old ship, the iron sand and the salt pans
COVES = dict(flint=(-.4, 13.8, 2.9, 2.4, 'sand'), blacksand=(-.4, .8, 3.0, 3.8, 'bsand'), saltpan=(.4, -.4, 4.4, 2.1, 'sand'))
def fields():
    L = IP.live(IP.build()); PL = IP.places(L); b = PL['base']; br = (PL['bridge'][1], PL['bridge'][0]); t0, p0 = IP.walk(L, b); t1, p1 = IP.walk(L, b, bridge=br, cut=True, boards=True, tide=True); land = L['land']
    v, u = (np.mgrid[0:FH, 0:FW]+.5)/S; h = np.where(land, L['mount'], np.nan)
    for _ in range(4):                                     # carry the mountain's height a little way out to sea, so its cliffs keep their height
        p = np.pad(h, 1, constant_values=np.nan); s = np.stack([p[1+a:1+a+TH_, 1+c:1+c+TW] for a, c in IP.N8]); n = np.isfinite(s).sum(0); h = np.where(np.isnan(h) & (n > 0), np.nansum(s, 0)/np.maximum(n, 1), h)
    hf = blur(finer(np.nan_to_num(h, nan=0)), 9); px = PEAK*np.clip(hf/L['mount'].max(), 0, 1); wob = (noise(u, v, 1.7, 201)-.5)*.62+(noise(u, v, .6, 202)-.5)*.20; q = .5+px/STEP; q = q+wob*np.clip((q-.6)/1.2, 0, 1)
    ld = blur(block(land).astype(float), 7)+.30*(noise(u, v, 1.1, 203)-.5)+.10*(noise(u, v, .4, 204)-.5); LAND = ld > .5; T = np.floor(q).astype(int); q0 = q
    T = sum((blur(T >= k, 5) > .5).astype(int) for k in range(1, T.max()+1)); T[~LAND] = 0
    # rivers and streams as smooth lines that never climb
    RD, SDst = np.full((FH, FW), 9.), np.full((FH, FW), 9.); RL, SL, RA, SA = (np.zeros((FH, FW)) for _ in range(4)); wet = L['river'] | L['stream']; fed = np.zeros_like(wet); lines = []
    for y, x in zip(*np.nonzero(wet)): fed[tuple(L['down'][y, x])] = True
    for y, x in zip(*np.nonzero(wet & ~fed)):
        c = [(x+.5, y+.5)]; a = (y, x)
        while land[a]:
            a = tuple(L['down'][a]); c.append((a[1]+.5, a[0]+.5))
            if len(c) > 400: break
        lines.append((np.array(c), None))
    lines.sort(key=lambda c: len(c[0]))
    for c, _ in lines:
        p, t = walkline(soften(c, 3)); i, j = np.clip((p[:, 0]*S).astype(int), 0, FW-1), np.clip((p[:, 1]*S).astype(int), 0, FH-1); lv = np.minimum.accumulate(T[j, i]); big = L['river'][np.clip((p[:, 1]).astype(int), 0, TH_-1), np.clip(p[:, 0].astype(int), 0, TW-1)] | ~LAND[j, i]; first = np.argmax(big) if big.any() else len(p); out = np.nonzero(LAND[j, i])[0]; end = out[-1]+8 if len(out) else 0
        if first < len(p): stamp(p[first:end], (lv[first:end], t[first:end]), .95, RD, RL, RA)
        stamp(p[:min(first+6, end)], (lv[:min(first+6, end)], t[:min(first+6, end)]), .5, SDst, SL, SA)
    river = (RD < .66+.16*(noise(u, v, .9, 205)-.5)) & LAND; stream = (SDst < .27+.12*(noise(u, v, .7, 206)-.5)) & LAND & ~river
    # trails: the day-1 walk to every place on the home side, and the later walk to every place in the west
    west = ('camellia','meadow','tin','whiteclay','islet','whitesand','wind','giants','wildvines'); DT = np.full((FH, FW), 9.); ZT = np.zeros((FH, FW)); trails = {}; px = px*LAND; Zf = px.copy()
    dsea = reach(~LAND, 4.); slope = (T == 0) & LAND; Zf[slope] = (WATER*np.clip(1-dsea/.9, 0, 1))[slope]; Zf[~LAND] = WATER
    def carve(c, far=.55):
        p, t = walkline(soften(c, 3)); i, j = np.clip((p[:, 0]*S).astype(int), 0, FW-1), np.clip((p[:, 1]*S).astype(int), 0, FH-1); z = np.maximum(Zf[j, i], 0); w = 13
        for _ in range(2): e = np.pad(z, w, 'edge'); z = np.convolve(e, np.ones(2*w+1)/(2*w+1), 'valid')
        stamp(p, (z,), far, DT, ZT); return p
    for k, r in network(L, PL, br, west).items(): trails[k] = carve([(x+.5, y+.5) for x, y in r])
    Z = Zf.copy(); tr = (DT < .55) & LAND & (dsea > .9); Z[tr] = ZT[tr]
    for f in (np.minimum, np.maximum):                      # no spikes thinner than a third of a tile
        for ax in (0, 1): Z = f.reduce([np.roll(Z, k, ax) for k in range(-2, 3)])
    fl = RL*STEP+WATER; Z[river] = fl[river]; ford = stream; Z[ford] = np.minimum(Z[ford], np.maximum(SL[ford]*STEP, 0))-2.5; Z[~LAND] = WATER
    bar = (blur(block(L['bar']).astype(float), 6)+.25*(noise(u, v, .8, 207)-.5) > .5) & ~LAND
    dland = reach(LAND | bar, 4.6); lava = blur(finer((L['rock'] == 1).astype(float)), 14); lime = blur(finer((L['rock'] == 2).astype(float)), 10); earth = blur(finer((((L['rock'] >= 3) | ((L['h'] < 16) & (L['rock'] != 2))) & (L['slope'] < .5) | (L['h'] < 5)).astype(float)), 20)
    f4 = lambda a: a.astype(np.float32); gb = blur(Z, 7); gu, gv = np.zeros_like(gb), np.zeros_like(gb); gu[:, 2:-2] = gb[:, 4:]-gb[:, :-4]; gv[2:-2] = gb[4:]-gb[:-4]
    F.update(L=L, PL=PL, Z=f4(Z), T=T.astype(np.int8), LAND=LAND, river=river, stream=stream, bar=bar, dsea=f4(dsea), dland=f4(dland), DT=f4(DT), RA=f4(np.where(river, RA, SA)), lit=blur(np.clip(gu+gv, -14, 14), 7) < 0, lava=f4(lava), lime=f4(lime), earth=f4(earth), trails=trails, t0=t0, t1=t1, p0=p0, p1=p1, br=br)
    F['DW'] = f4(reach(river | stream, 2.)); F['MT'] = f4(blur((hf > 1.5).astype(float), 5)); F['bold'] = f4(blur(finer(np.where(land, L['loose'], 0)), 14))
    SL_.reshape(sys.modules[__name__], px, u, v); Z = F['Z']                                            # the volcano: crags in place of steps
    x, y = 14*u+12*v, -8*u+8*v-Z; m = LAND | bar; F['box'] = (int(x[m].min())-330, int(y[m].min())-230, int(x[m].max())+330, int(y[m].max())+230); return F
def at(name, u, v): return F[name][np.clip((v*S).astype(int), 0, FH-1), np.clip((u*S).astype(int), 0, FW-1)]

def surface(u, v):
    """which ground lies here"""
    L, PL = F['L'], F['PL']; j = lambda s: (noise(u, v, 1.3, s)-.5)*1.5+(noise(u, v, .45, s+1)-.5)*.5; iu, iv = np.clip((u+j(301)).astype(int), 0, TW-1), np.clip((v+j(303)).astype(int), 0, TH_-1)
    P = L['plants'][iv, iu]; rk = L['rock'][iv, iu]; n, m, e = noise(u, v, 3.4, 101), noise(u, v, 2.7, 102), noise(u, v, 1.1, 103); t = np.full(u.shape, K['meadow']); W = np.where; k = K; lime = at('lime', u, v)
    mead = W(m > .69, k['dry'], W(n > .60, k['clover'], W(n < .33, k['tall'], k['meadow']))); d = {13: mead, 12: W(n > .52, k['clover'], W(m < .4, k['tall'], k['meadow'])), 3: W(n > .55, k['clover'], k['tall']), 1: W(n > .57, k['dry'], W(n < .42, k['needle'], k['tall'])), 2: W(n+.3*e > .78, k['tall'], k['mud']),
        4: W(n > .58, k['tall'], k['litter']), 5: W(n > .52, k['tall'], k['forest']), 6: W(n > .66, k['tall'], k['moss']), 7: W(n > .60, W(m > .55, k['meadow'], k['clover']), W(n > .50, k['tall'], k['forest'])), 8: W(n > .66, k['tall'], k['litter']), 9: W(n > .56, k['dry'], W(m > .60, k['red'], W(m < .34, k['reef'], W(e > .52, k['dry'], k['tall'])))), 10: W(n > .47, k['dry'], W(m > .52, k['tall'], k['ash'])), 11: W(rk == 1, k['lava'], W(rk == 2, k['reef'], k['granite']))}
    for q, s in d.items(): t = W(P == q, s, t)
    T0 = (at('T', u, v) == 0); ds = at('dsea', u, v); sand = T0 & (ds < 1.7+1.6*(n-.35)+.5*(e-.5)) & at('LAND', u, v); lv = at('lava', u, v); west = np.hypot(u-F['PL']['whitesand'][0], v-F['PL']['whitesand'][1]) < 13+6*(m-.5)
    t = W(sand, W(west, k['wsand'], W(lv+.25*(e-.5) > .42, k['bsand'], k['sand'])), t)
    # where waves come in hard over rough ground they carry the sand off and leave bare rock
    bold = sand & ~west & (at('bold', u, v)+.10*(n-.5)+.16*(m-.5) > .21); t = W(bold & (ds < 1.25+.7*(m-.4)+.4*(e-.5)), W(lv > .42, k['lava'], W(lime > .45, k['reef'], k['granite'])), W(bold, W(e > .5, k['tall'], k['dry']), t))
    def spot(name, ru, rv, kind, sd, du=0, dv=0, only=None):
        x, y = PL[name]; q = E.blob(u, v, x+.5+du, y+.5+dv, ru, rv, sd, .34)+.2*(e-.5); m_ = q < 1; 
        if only is not None: m_ &= only
        t[m_] = k[kind]
    for n, (cn, (cu, cv, ru, rv, kd)) in enumerate(COVES.items()): spot(cn, ru+.2, rv+.2, kd, 78+n, cu-.5, cv-.5, T0)
    t = W((at('FLOW', u, v) > .5) & (ds > .3), k['lava'], t)
    t[(t == k['forest']) & (np.hypot(u-PL['clay'][0]-.5, v-PL['clay'][1]-.5) < 4)] = k['tall']            # no scrap of dark forest floor between the clay and the path
    spot('clay', 1.9, 1.5, 'clay', 61); spot('whiteclay', 2.8, 2.0, 'wclay', 62); spot('whiteclay', 1.3, 1.0, 'wclay', 63, 3.2, -1.6); spot('saltpan', 3.0, 1.7, 'salt', 64, 0, -.4, T0); spot('sulphur', 2.0, 1.7, 'sulph', 65); spot('mine', 1.7, 1.5, 'gravel', 66); spot('hot', 2.6, 2.2, 'gravel', 67); spot('hot', 1.35, 1.05, 'pool', 74, 0, .1); spot('marsh', 1.2, 1.0, 'pool', 75, 1.6, .5); spot('marsh', 2.1, 1.5, 'pool', 76, -1.5, 1.3); spot('ash', 3.2, 2.2, 'ash', 68); spot('lime', 2.0, 1.6, 'reef', 69); spot('tin', 2.0, 1.4, 'gravel', 70); spot('obsidian', 2.2, 1.8, 'lava', 71); spot('flint', 1.8, 1.5, 'reef', 72); spot('oak', 1.5, 1.2, 'tall', 73)
    gravel = (at('stream', u, v) | at('river', u, v)); t[gravel] = k['gravel']
    dt = at('DT', u, v); t[(dt < .17+.20*(noise(u, v, .6, 305)-.5)+.10*(noise(u, v, .2, 306)-.5)) & ~np.isin(t, (k['sand'], k['wsand'], k['bsand'], k['pool']))] = k['dirt']; return t

TONE = dict(needle=('ta2','ta1','lf0'), moss=('pl1','lf0','pl0'), litter=('or3','ta2','ta1'), mud=('pl1','ta0','ws1'), ash=('rs4','rs3','rs2'), red=('sl3','sl2','sl1'), sand=('wh2','rl4','rl3'), wsand=('wh3','wh2','wh1'), bsand=('rs3','rs1','rs2'), dirt=('pa2','pa1','ta2'), clay=('rp4','sl3','sl2'), wclay=('wh3','wh2','rl4'), salt=('wh3','sg1','wh2'), sulph=('sa0','or5','or3'))
SPECK = dict(needle=('ta0','ta1','ta2'), moss=('lf3','lf1','pl0'), litter=('or1','or4','ta0'), mud=('ws0','lf1','pl0'), ash=('rs4','rs1','rl0'), red=('sl1','sl4','sl2'), sand=('rl2','wh3','rl3'), wsand=('wh1','wh3','rl4'), bsand=('rs0','rs4','rs0'), dirt=('ta2','pa2','or4'), clay=('sl1','rp5','sl2'), wclay=('rl4','wh3','rl3'), salt=('wh1','wh3','sg0'), sulph=('or2','wh3','or4'))
def colours(t, u, v, uj, vj, X, Y):
    """colour of every flat pixel; the grass recipe is the prototype's"""
    W = np.where; c = lambda q: C[q]; a = np.zeros(t.shape, int); is_ = lambda k: t == K[k]; sel = lambda k, q: np.copyto(a, q, where=is_(k)); n = .62*noise(uj, vj, 2.6, 5)+.38*noise(uj, vj, 1.0, 6); f = noise(uj, vj, .55, 7); n2 = .6*noise(u, v, 1.7, 15)+.4*noise(u, v, .6, 16)
    sel('meadow', W(n > .62, c('gr5'), W(n < .41, c('gr3'), c('gr4')))); sel('clover', W(n > .6, c('gr3'), W(n < .4, c('pl3'), c('lf5')))); sel('tall', W(n > .56, c('lf5'), W(n < .4, c('lf3'), c('lf4')))); sel('dry', W(n > .57, c('sa0'), W(n < .4, c('lf5'), c('gr5')))); sel('forest', W(n > .6, c('gr1'), W(n < .42, c('lf0'), c('gr0'))))
    f2 = .7*f+.3*noise(uj, vj, .28, 8); src = a.copy(); gr = np.isin(t, [K[k] for k in ('meadow','clover','tall','dry','forest')])
    for k0, d, l in (('gr4','gr3','gr5'),('gr5','gr4','sa0'),('gr3','gr2','gr4'),('lf5','lf4','pl3'),('lf4','lf3','lf5'),('lf3','lf2','lf4'),('pl3','lf5','gr3'),('sa0','gr5','sa0'),('gr1','gr0','gr2'),('gr0','lf0','gr1'),('lf0','ln4','gr0')):
        z = gr & (src == C[k0]); a[z & (f2 > .69)] = C[d]; a[z & (f2 < .27)] = C[l]
    f3 = .55*n2+.45*noise(u, v, .33, 18); h = hsh(X//2, Y, 41) % 41
    for k, (hi, mid, lo) in TONE.items():
        q = f3 if not GR[K[k]] else .5*n+.5*f2; z = W(q > .57, c(hi), W(q < .43, c(lo), c(mid))); s1, s2, s3 = SPECK[k]; z = W(h == 0, c(s1), W(h == 1, c(s2), W(h == 2, c(s3), z))); sel(k, z)
    # beach sand lies in soft ripples; it is darker where the waves reach
    ds = at('dsea', u, v); wetb = ds < .34+.12*(f-.5); rip = (np.sin((ds*13+3*noise(u, v, 1.5, 19))) > .86) & (n2 > .5); 
    for k, d, w_ in (('sand','rl3','rl2'), ('wsand','wh1','wh0'), ('bsand','rs1','rs0')): a[is_(k) & rip] = C[d]; a[is_(k) & wetb] = C[w_]
    # bare rock: uneven slabs with one-pixel cracks
    for k, cell, gap, tones, hi, lo, joint, sd in (('lava', .95, .05, ('rs2','rs3','rs2','rs1','rs3'), 'rs4', 'rs1', 'rs0', 31), ('granite', 1.15, .045, ('rl1','rl2','rl1','sl3','rl2'), 'rl3', 'rl0', 'ta0', 32), ('reef', 1.05, .045, ('rl4','wh1','rl3','rl4','wh1'), 'wh2', 'rl2', 'rl1', 33), ('gravel', .27, .03, ('rl2','rs4','rl1','sk2','rl3','rl0'), 'rl4', 'rs3', 'rs2', 34)):
        z = is_(k)
        if not z.any(): continue
        d0, d1, I, cx, cy = voronoi(u, v, cell, sd); up = (u-cx)-(v-cy); o = E.pick(I, tones); o = W((up > cell*.36) & (d1-d0 > gap*1.7), c(hi), o); o = W(up < -cell*.40, c(lo), o); o = W(d1-d0 < gap, c(joint), o); o = W((hsh(np.floor(u*9), np.floor(v*9), sd) % 23 == 0) & (d1-d0 > gap*2), c(lo), o); a[z] = o[z]
        if k != 'gravel': g = z & (I % 7 == 0) & (d1-d0 < gap*3.4) & (d1-d0 >= gap); a[g] = W(f > .5, c('pl2'), c('lf4'))[g]
    sel('pool', W(n > .55, c('sg0'), c('te0'))); return a
ROCK = {0: (('rl2','rl1','sl3','rl0'), 'rl4', 'ta0', ('rs4','rs3','sk1','rs2'), 'rl0', 'rs1'), 1: (('rs4','rs3','rl0','rs2'), 'rl1', 'rs1', ('rs2','rs1','rs1','rs0'), 'rs3', 'ln1'), 2: (('rl4','rl3','wh1','rl2'), 'wh2', 'rl0', ('rl1','rl0','rl1','rs4'), 'rl2', 'rs2'), 3: (('wl3','ta2','wl2','wl3'), 'wl4', 'wl0', ('ws2','ws1','wl0','ws1'), 'wl1', 'ws0')}
def faces(m, u, v, dep, X, Y, lit):
    """cliff faces: lit on the right, plum in shade on the left; rounded blocks in rock, streaks and stones in earth"""
    L = F['L']; W = np.where; o = np.zeros(m.shape, int); T = at('T', u, v).astype(int); lv, lm, er = at('lava', u, v), at('lime', u, v), at('earth', u, v); rk = W(lv > .5, 1, W(lm > .45, 2, 0)); earth = er > .5
    for r, (lt, lh, lj, dk, dh, dj) in ROCK.items():
        z = m & (W(earth, 3, rk) == r)
        if not z.any(): continue
        if r == 3:
            wav = dep+1.6*np.sin(X*.21)+1.1*np.sin(X*.53+2); g = noise(X/7., dep/3.2, 1., 61); e0, e1, I2, ex, ey = voronoi(X*1., dep*1.3+T*31, 8.5, 45); st = (I2 % 5 < 2) & (e0 < 1.5+(I2 % 3)*.55); up = st & (dep*1.3+T*31 < ey-.2)
            q = lambda t: W(g > .60, C[t[1]], W(g < .36, C[t[2]], C[t[0]])); a = W(lit, q(('wl2','wl3','wl1')), q(('ws1','ws2','ws0'))); a = W((np.abs(wav-6.5) < .7) | (np.abs(wav-10.5) < .5), W(lit, C['wl1'], C['ws0']), a); a = W(dep < 2.5, W(lit, C['ta2'], C['wl0']), a)
            a = W(st, W(up, W(lit, C['rl3'], C['rs4']), W(lit, C['rl1'], C['rs2'])), a); a = W((hsh(X//2, 0, 71) % 11 == 0) & (dep < 4+hsh(X//2, 0, 72) % 5) & (dep >= 2), W(lit, C['wl0'], C['ln2']), a)
        else:
            ab = dep-T*STEP; along = X+0.; lo = lambda q, d: W(lit, C[q], C[d])
            if r == 1:                                     # cooled lava stands in upright columns, broken at different heights
                cw = 5; wob = (hsh(np.floor(ab/9), 0, 3) % 2); k0 = np.floor((along+wob)/cw).astype(int); w2 = hsh(k0, 0, 21) % 3; f0 = (along+wob)-k0*cw; tn = hsh(k0, np.floor(ab/(7+w2*2)).astype(int), 22) % 4; a = lo('rl0', 'rs1'); a = W(tn == 1, lo('rs4', 'rs2'), a); a = W(tn == 2, lo('rs3', 'rs1'), a); a = W(tn == 3, lo('rl0', 'rs2'), a); a = W(f0 >= 3.9, lo('rl1', 'rs3'), a); a = W(f0 < 1, lo('rs1', 'rs0'), a); br = np.floor((ab+w2*3)/(8+w2)); a = W(np.abs((ab+w2*3)-(br+.5)*(8+w2)) < .5, lo('rs2', 'rs0'), a); a = W(dep < 1.5+(hsh(k0, 0, 23) % 3 == 0), lo('rl1', 'rs4'), a)
            elif r == 2:                                   # old reef lies in level beds, worn back between the hard ones
                yy_ = ab+1.0*np.sin(X*.13)+.6*np.sin(X*.37+1); bd = np.floor(yy_/4.6).astype(int); f0 = yy_-bd*4.6; tn = hsh(bd, X//(14+bd % 3*5), 24) % 4; a = lo('rl4', 'rl1'); a = W(tn == 1, lo('rl3', 'rl0'), a); a = W(tn == 2, lo('wh1', 'rl1'), a); a = W(f0 < 1, lo('wh2', 'rl2'), a); a = W(f0 > 3.6, lo('rl1', 'rs3'), a); ck = (X+bd*7+hsh(bd, 0, 25) % 9) % (17+bd % 4*3) == 0; a = W(ck & (f0 < 3.7), lo('rl0', 'rs2'), a); a = W((hsh(X//3, np.floor(yy_).astype(int)//2, 26) % 47 == 0), lo('rl0', 'rs2'), a)
            else:                                          # granite weathers into big rounded blocks
                d0, d1, I, cx, cy = voronoi(along, ab*1.2, 12.5, 44); ed_ = d1-d0; up = (along-cx)*.5*W(lit, 1, -.4)-(ab*1.2-cy)*1.0; a = E.pick(I, ('rl1', 'rl2', 'sl3', 'rl1')); sh2 = E.pick(I, ('rs4', 'sk1', 'rs3', 'rs4')); a = W(lit, a, sh2); a = W(up > 3.2, lo('rl3', 'rl0'), a); a = W(up < -4.2, lo('rl0', 'rs2'), a); a = W(ed_ < 1.3, lo('ta0', 'rs1'), a); a = W(hsh(X, Y, 27) % 29 == 0, lo('rl4', 'sk2'), a); a = W(dep < 1.5, lo('rl4', 'rl0'), a)
        o[z] = a[z]
    return o

def banks(a, t, wet, small, sea, X, Y, marks, x0, y0):
    """water lies a little lower than flat land: the far bank shows its earth, the near bank hides the edge. The prototype's pond, for rivers and streams"""
    W = np.where; c = lambda q: C[q]; a = a.copy(); h, w = a.shape; run = np.zeros(w, int); top = np.zeros(a.shape, int); above = np.zeros(a.shape, int); last = np.full(w, K['meadow'])
    for y in range(h): last = W(wet[y], last, t[y]); run = W(wet[y], run+1, 0); top[y] = run; above[y] = last
    sandy = np.isin(above, [K[k] for k in ('sand', 'wsand', 'salt', 'reef', 'wclay')]); rocky = np.isin(above, [K[k] for k in ('gravel', 'lava', 'granite', 'bsand', 'ash')]); tone = lambda e, s, r: W(sandy, c(s), W(rocky, c(r), c(e)))
    r = hsh(X//3, 0, 5) % 3; high = W(small, 3, 4); far = wet & (top > 0) & (top <= high); shore = np.zeros(a.shape, bool); shore[1:] = sea[:-1]; far &= ~(shore & wet)
    face = W(top == 1, tone('ta2', 'rl4', 'rl1'), W(top == 2, tone('wl2', 'rl2', 'rs4'), W(r == 0, tone('ws1', 'rl1', 'rs2'), tone('wl0', 'rl1', 'rs1')))); a[far] = face[far]
    under = wet & (top == high+1); a[under] = c('sk1'); gl = wet & (top == high+2) & (hsh(X//2, 1, 6) % 4 > 0); a[gl] = c('te1')
    hang = far & GR[above] & (top <= hsh(X//2, 0, 12) % 4) & (hsh(X, 0, 13) % 4 > 0); a[hang] = W(top == 1, c('lf4'), c('lf1'))[hang]        # grass hangs over the far bank
    land = ~wet & ~sea; right = np.zeros(a.shape, bool); right[:, :-1] = wet[:, :-1] & land[:, 1:]; left = np.zeros(a.shape, bool); left[:, 1:] = wet[:, 1:] & land[:, :-1]; a[right & ~far] = c('sk1'); a[left & ~far] = c('te2')
    near = np.zeros(a.shape, bool); near[:-1] = wet[:-1] & land[1:]; a[near & ~far] = c('te1')
    for k in range(1, 4):                                  # blades of the near bank stand in front of the water
        m = np.zeros(a.shape, bool); m[:-k] = near[k-1:-1] if k > 1 else near[:-1]; g = np.zeros(a.shape, bool); g[:-k] = GR[t[k:]]; z = m & g & wet & ~far & (hsh(X, 0, 29) % 7 >= k+2); a[z] = c('lf4' if k > 1 else 'lf2')
    s = Spr(w, h); s.a = a
    for name, i, (mx, my) in marks:
        if name in BANK: s.blit(MARKS[name][i], mx-x0, my-y0)
    return s.a
def box_of(cx, cy): x0, y0, _, _ = F['box']; return x0+cx, y0+cy
def chunk(job):
    x0, y0, w, h, marks = job; M = 14; X, Y = np.meshgrid(np.arange(x0-M, x0+w+M), np.arange(y0-M, y0+h+M)); X = X.astype(int); Y = Y.astype(int); sh = X.shape; fx, fy = X+.5, Y+.5; UV = lambda z, x=fx, y=fy: ((8*x-12*(y+z))/208, (8*x+14*(y+z))/208); Z = F['Zs']                # the stepped land; the reshaped slopes are laid over it at the end
    look = lambda u, v: np.where((u >= 0) & (v >= 0) & (u < TW) & (v < TH_), Z[np.clip((v*S).astype(int), 0, FH-1), np.clip((u*S).astype(int), 0, FW-1)], WATER)
    sx, sy = fx[::4, ::4], fy[::4, ::4]; top = WATER
    for z in range(236, WATER, -4):
        if (look(*UV(z, sx, sy)) >= z-4).any(): top = z+6; break
    zh = np.full(sh, float(WATER)); dep = np.zeros(sh); left = np.arange(fx.size); xx, yy = fx.ravel(), fy.ravel(); zr, dr = zh.ravel(), dep.ravel()
    for z in range(int(top), WATER-1, -1):
        g = look(*UV(z, xx[left], yy[left])); hit = g >= z-.5
        if hit.any(): k = left[hit]; dr[k] = g[hit]-z; zr[k] = np.where(g[hit]-z < 1, g[hit], z); left = left[~hit]
        if not len(left): break
    u, v = UV(zh); face = (dep >= 1.) & (zh+dep-look(u-.17, v+.20) > 4.5); inside = (u >= 0) & (v >= 0) & (u < TW) & (v < TH_)
    tooth = np.zeros(sh[1], int); xs = X[0]; tooth = (hsh(xs//3+(hsh(xs//7) % 2), 0, 77) % 6); uj, vj = UV(zh, fx, fy+tooth[None])
    t0, tj = surface(u, v), surface(uj, vj); same = np.abs(look(uj, vj)-zh) < 2; t = np.where(GR[t0] & GR[tj] & same, tj, t0); a = colours(t, u, v, uj, vj, X, Y); g0 = GR[t] & ~face
    # short blades where two grass tones meet
    up2 = a.copy(); up2[2:] = a[:-2]; e = g0 & np.roll(g0, 2, 0) & (a != up2) & (hsh(X, Y//5, 17) % 3 == 0) & (np.abs(zh-np.roll(zh, 2, 0)) < 3); a = np.where(e, up2, a)
    bl = g0 & (hsh(X, Y//2, 19) % 61 == 0) & (t != K['forest']); src = a.copy()
    for p, q in (('gr4','gr3'),('gr5','gr4'),('gr3','gr2'),('lf5','lf4'),('lf4','lf3'),('lf3','lf2'),('pl3','lf4'),('sa0','gr5')): a[bl & (src == C[p])] = C[q]
    # small growth and litter
    s = Spr(sh[1], sh[0]); s.a = a
    for name, i, (mx, my) in marks:
        if name not in BANK: s.blit(MARKS[name][i], mx-(x0-M), my-(y0-M))
    a = s.a
    # grass meets bare ground with a ragged dark lip
    hard = ~GR[t] & ~face; soft = g0; lip = np.zeros(sh, bool); near = np.abs(zh-np.roll(zh, 1, 0)) < 2; lip[1:] = hard[:-1] & soft[1:]; a[lip & near & (np.sin(X*.7)+np.sin(X*.31) > -.6) & (t != K['forest'])] = C['gr1']; up = np.zeros(sh, bool); up[1:] = soft[:-1] & hard[1:]; a[up & near & (tooth[None]*np.ones((sh[0], 1)) > 2)] = C['gr2']
    # water
    LA = at('LAND', u, v) & inside; sea = ~LA & ~face; dl = np.where(inside, at('dland', u, v), 4.6); n5 = noise(u, v, 1.2, 51); n6 = noise(u*1., v*1.9, .8, 52); deep = noise(u, v*1.3, 5.5, 53)*.65+noise(u, v*1.6, 1.8, 54)*.35
    sw = noise((X+Y*.7)/46., (Y-X*.12)/5.2, 1., 57); wv = np.where((sw > .845) & (deep > .5), C['sk1'], C['te0']); wv = np.where((sw < .165) & (deep < .52), C['sg0'], wv); q = dl+.55*(n5-.5); band = np.clip((q*8).astype(int), 0, 31); a = np.where(sea, np.where(q < 3.9, np.where((n6 > .72) & (band > 8), C['te0'], CODES['sea']+band), wv), a)
    ba = at('bar', u, v) & inside & ~face; a = np.where(ba, CODES['bar']+np.clip((noise(u, v, .8, 55)*4+(hsh(X//2, Y, 5) % 9 == 0)).astype(int), 0, 3), a)
    rv, st = at('river', u, v) & inside, at('stream', u, v) & inside; ra = at('RA', u, v); lane = hsh(np.floor((u+v*.6)*7), 0, 9) % 5; dq = noise(u, v, .7, 56); wat = rv & ~face; flow = CODES['river']+((ra*5+lane*3.1).astype(int) % 16); a = np.where(wat, np.where((lane < 2) & (dq > .42), flow, np.where(dq > .62, C['sg0'], C['te0'])), a); wt = st & ~face; a = np.where(wt, np.where(lane < 2, flow, np.where(dq > .5, C['sg0'], C['te1'])), a); anyw = wat | wt
    pool = (t == K['pool']) & ~face
    a = banks(a, t, anyw | pool, wt, sea | ba, X, Y, marks, x0-M, y0-M)
    # cliff faces, with grass hanging over the edge and a dark foot
    if face.any():
        lit = at('lit', u, v); fc = faces(face, u, v, dep, X, Y, lit); a[face] = fc[face]; fw = face & (rv | st); a[fw] = (CODES['fall']+((dep+hsh(X//2, 0, 8) % 8).astype(int) % 8))[fw]
        tt = surface(u, np.maximum(v-.12, 0)); hang = face & ~fw & GR[tt] & (dep < 2+hsh(X//2, 0, 12) % 5) & (hsh(X, 0, 13) % 4 > 0); a[hang] = np.where(lit, np.where(dep < 2, C['lf4'], C['lf1']), np.where(dep < 2, C['lf1'], C['ln4']))[hang]
        foot = np.zeros(sh, bool); foot[:-1] = face[:-1] & ~face[1:]; a[foot & ~fw] = np.where(lit, C['ws1'], C['ln1'])[foot & ~fw]; und = np.zeros(sh, bool); und[1:] = face[:-1] & ~face[1:]; wfoot = (und | np.roll(und, 1, 0)) & (sea | anyw); a[wfoot] = C['wh3']
    # shadow of higher ground: the sun stands to the upper right
    dark = np.zeros(sh, bool)
    for q in (3, 6, 10, 14, 20, 28, 38, 50, 64): dark |= look(u+LU*q, v+LV*q) > zh+q
    dark &= ~face & inside; idx = dark & (a < 84)
    if idx.any(): g = np.array([E.GS.get(i, i) for i in range(84)]); a[idx] = g[a[idx]]+SHOW
    # far rim of a step: a light edge with blades standing against the lower ground behind it
    drop = np.zeros(sh); drop[1:] = zh[1:]-zh[:-1]; rim = (drop > 5) & ~face & ~np.roll(face, 1, 0); a[rim & (a < 84) & g0] = C['gr5']; a[rim & ~g0 & (a < 84) & hard & ~sea & ~anyw] = C['rl4']; 
    for k in range(1, 4): m = np.zeros(sh, bool); m[:-k] = (rim & g0)[k:]; b = hsh(X, 0, 23) % 5; z = m & (b >= k+1) & (zh < np.roll(zh, -k, 0)-4); a[z] = np.where(k > 1, C['lf4'], C['lf2'])[()] if False else C['lf4' if k > 1 else 'lf2']
    a, zh = a[M:-M, M:-M].astype(np.uint8), np.clip(np.round(zh[M:-M, M:-M]+4), 0, 255).astype(np.uint8); new = SL_.draw(sys.modules[__name__], x0, y0, w, h, marks)
    if new: a, zh = np.where(new[2], new[0], a), np.where(new[2], new[1], zh)
    return a, zh

# ---------- small marks; the first group is the prototype's
D = E.D
SHELL = [D(['.a.','aba','.c.'], a='wh3', b='rp5', c='rl2'), D(['aa','bb'], a='wh3', b='rl1'), D(['.aa.','abba','cccc'], a='rp5', b='rp3', c='ta1')]
WEED = [D(['g..g.','.gg.g','g.gg.'], g='pl0'), D(['.g.gg','gg.g.'], g='lf0')]
DRIFT = [D(['.....aaa','..aabbbc','aabbcc..','.cc.....'], a='rl4', b='rl2', c='ta0'), D(['aab...','.bbcab','...cc.'], a='rl3', b='rl1', c='ta0')]
CONE = [D(['ab','bc'], a='wl4', b='wl2', c='wl0')]; SHARD = [D(['.a','ab','bb'], a='sk2', b='ln0'), D(['.a.','abb','.bb'], a='sk1', b='ln1')]; GOLD = [D(['.a.','aba','.b.'], a='sa0', b='or4'), D(['a.','ba'], a='wh3', b='or5')]
FLINT = [D(['.ab.','abbc','.cc.'], a='sk2', b='sk0', c='rs0')]; HEATHER = [D(['p.p.p','.g.g.','.ggg.'], p='rp3', g='pl1')]
SETS = {k: E.SETS[k] for k in ('meadow','clover','tall','dry','forest','dirt')}
SETS.update(needle=(CONE*2+E.STRAW[1:]+E.TWIG, .9), moss=(E.FERN*4+E.SHROOM+E.TWIG, 1.35), litter=(E.LEAF*4+E.TWIG+E.SHROOM[:1], 1.5), mud=(E.BLADES+E.CLOVER[:1], .8), ash=(E.STRAW*2+E.PEBBLE[1:2]+HEATHER, .9), red=(E.PEBBLE+E.STRAW, .9), reef=(FLINT+E.CLOVER[:1]+E.FLOW2[:1], .35), sand=(SHELL+E.PEBBLE[:2]+WEED+DRIFT, .42), wsand=(SHELL+DRIFT[:1], .28), bsand=(E.PEBBLE[1:2]+SHARD[:1], .4), lava=(SHARD[1:]+E.CLOVER[:1], .2), granite=(E.CLOVER[:1]+E.PEBBLE[1:2], .25), clay=(E.PEBBLE[1:2]+E.CRACK, .5), wclay=(E.PEBBLE[1:2], .3), salt=(E.PEBBLE[1:2], .2), gravel=(E.PEBBLE[:1], .2), sulph=(GOLD, 1.2))
# stones that lie along a bank, and flat ones to cross a stream on
BANK = dict(bank=[D(['..aab..','.aabbc.','abbbccd','.dccdd.'], a='rl4', b='rl2', c='rl0', d='rs2'), D(['.aab.','abbcc','.ddd.'], a='rl3', b='rl1', c='rs4', d='rs1'), D(['..ab....','.abbc.aa','abbccabc','.ddd.ddd'], a='rl4', b='rl2', c='rl0', d='rs2'), D(['.ab.','abbc','.dd.'], a='wh1', b='rl3', c='rl1', d='rs3')],
    step=[D(['...aaaa...','.aaabbbbb.','aabbbbbbcc','cbbbbbbccc','.cccccccc.','..eeeeee..'], a='rl4', b='rl3', c='rl0', e='sk1'), D(['..aaaaa..','aabbbbbb.','abbbbbbcc','.bbbbccc.','..ccccc..','...eeee..'], a='wh1', b='rl3', c='rl0', e='sk1')])
MARKS = {k: v[0] for k, v in SETS.items()}; MARKS.update(BANK)
def bank_marks(rng):
    out = []; g = .42; u, v = np.meshgrid(np.arange(0, TW, g), np.arange(0, TH_, g)); u = (u+rng.random(u.shape)*g).ravel(); v = (v+rng.random(v.shape)*g).ravel(); d = at('DW', u, v); few = noise(u, v, 2.2, 88); ok = (d > .04) & (d < .30) & (at('dsea', u, v) > .8) & (at('DT', u, v) > .5) & at('LAND', u, v) & (rng.random(u.size) < W3(few)); put = lambda a, b: (int(round(14*a+12*b)), int(round(-8*a+8*b)))
    for a, b in zip(u[ok], v[ok]): x, y = put(a, b); out.append(('bank', int(rng.integers(0, len(BANK['bank']))), (x-3, y-2)))
    done = []
    for p in F['trails'].values():                         # a trail that meets a stream goes on over stones
        q = at('stream', p[:, 0], p[:, 1]) & ~at('river', p[:, 0], p[:, 1])
        for a, b in p[q]:
            if all((a-x)**2+(b-y)**2 > .62**2 for x, y in done): done.append((a, b)); x, y = put(a, b); out.append(('step', len(done) % 2, (x-5, y-1)))
    return out
W3 = lambda q: np.where(q > .58, .75, np.where(q > .42, .28, .05))
def scatter(seed=11):
    """where every small mark goes, worked out once so chunks agree at their edges"""
    rng = np.random.default_rng(seed); g = .56; u, v = np.meshgrid(np.arange(0, TW, g), np.arange(0, TH_, g)); u = (u+rng.random(u.shape)*g*.9).ravel(); v = (v+rng.random(v.shape)*g*.9).ravel(); r, p = rng.random(u.size), rng.integers(0, 9999, u.size); ok = at('LAND', u, v) & ~at('river', u, v) & ~at('stream', u, v); u, v, r, p = u[ok], v[ok], r[ok], p[ok]; t = surface(u, v); z = at('Z', u, v)
    for du, dv in ((.32,.32), (.5,.2), (0,.35), (-.1,-.1)): q = at('Z', u+du, v+dv); ok2 = (np.abs(q-z) < np.where(at('W', u, v) > .04, 4, 1.5)) & (surface(u+du, v+dv) == t) & ~at('FACE', u+du, v+dv); z = np.where(ok2, z, -99)
    out = []
    for a, b, k, zz, rr, pp in zip(u, v, t, z, r, p):
        k = KIND[k]
        if zz < -50 or k not in SETS: continue
        L_, dens = SETS[k]
        if rr < dens*.55: out.append((k, int(pp) % len(L_), (int(round(14*a+12*b)), int(round(-8*a+8*b-zz)))))
    return out+bank_marks(rng)
def bake(workers=8, part=None):
    """part = (x, y, w, h) in map pixels draws only that window"""
    if not F: fields()
    x0, y0, x1, y1 = F['box']; px, py, pw, ph = part or (0, 0, x1-x0, y1-y0); G, Hg = np.zeros((ph, pw), np.uint8), np.zeros((ph, pw), np.uint8); cw, ch = 300, 220; ms = scatter(); mxy = np.array([m[2] for m in ms]); jobs = []
    for y in range(0, ph, ch):
        for x in range(0, pw, cw):
            w, h = min(cw, pw-x), min(ch, ph-y); X, Y = x0+px+x, y0+py+y; k = np.nonzero((mxy[:, 0] > X-30) & (mxy[:, 0] < X+w+20) & (mxy[:, 1] > Y-30) & (mxy[:, 1] < Y+h+20))[0]; jobs.append(((X, Y, w, h, [ms[i] for i in k]), (x, y, w, h)))
    with mp.get_context('fork').Pool(workers) as pool:
        for (x, y, w, h), (a, z) in zip([j[1] for j in jobs], pool.imap(chunk, [j[0] for j in jobs])): G[y:y+h, x:x+w] = a; Hg[y:y+h, x:x+w] = z
    return G, Hg
def view(G, frame=0):
    """turns the picture's values into colours for looking at it"""
    lut = np.arange(256) % 84; b = np.arange(32); f = frame*2; sea = np.where(b < 2, C['wh3'], np.where(b < 4, C['te2'], np.where(((b+f) % 9 == 0) & (b < 22), C['sg1'], np.where(b < 13, C['te1'], np.where(b < 20, C['sg0'], C['te0']))))); lut[168:200] = sea; lut[200:216] = np.where((np.arange(16)-f) % 16 < 3, C['te1'], C['te0']); lut[216:224] = [C[('wh3','te2','te1','wh3','te2','sg1','te1','te2')[(i-f) % 8]] for i in range(8)]; lut[224:228] = [C[k] for k in ('rl2','rl3','rl2','rl1')]; lut[228:] = 0
    return RGB[lut[G]]
if __name__ == '__main__':
    import sys, time; t = time.time(); fields(); print('fields', round(time.time()-t, 1), 's; picture', F['box'][2]-F['box'][0], 'x', F['box'][3]-F['box'][1]); x0, y0, _, _ = F['box']; o = sys.argv[1]
    for k in sys.argv[2:]:
        u, v = F['PL'][k]; z = float(F['Z'][int((v+.5)*S), int((u+.5)*S)]); X, Y = int(14*(u+.5)+12*(v+.5))-x0, int(-8*(u+.5)+8*(v+.5)-z)-y0; w, h = 460, 300; G, _ = bake(part=(X-w//2, Y-h//2, w, h)); pix.write(o+'/g_%s.png' % k, pix.up(view(G), 2)); print(k, round(time.time()-t, 1), 's')
    if len(sys.argv) == 2: G, _ = bake(); pix.write(o+'/g_all.png', view(G)[::2, ::2]); print('all', round(time.time()-t, 1), 's')
