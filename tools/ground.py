"""Ground for the full map. Every pixel belongs to one of twelve surfaces, each with its own hand-made texture.
Palette indexes only: tones are hard-edged patches, never blends. Edges of grassy surfaces are ragged like blades."""
import numpy as np
from sprite import *; import art_nature as N
from iso import hsh
KIND = ['meadow','clover','tall','dry','forest','dirt','soil','flag','cobble','shore','water','brick']; K = {k: i for i, k in enumerate(KIND)}
GS = dict(SHADE); GS.update({C[a]: C[b] for a, b in (q.split('>') for q in 'gr1>gr0 gr0>lf0 lf0>ln4 pl3>pl1 pl2>pl1 pl1>pl0 pl0>ln4 te1>te0 te2>te0 te0>sk1 sk2>sk1 sk1>sk0 sg0>te0 ws0>ln2 ln3>ln2 rs0>ln1 rl0>ta0 bk0>wl0 bk1>bk0 bk2>bk0 rp3>rp2 rp4>rp2 rp5>rp3'.split())})
def shade_ground(s, m):
    o = s.a.copy()
    for k in np.unique(s.a[m]):
        if k in GS: o[m & (s.a == k)] = GS[k]
    s.a = o
def noise(u, v, size, seed):
    R = np.random.default_rng(seed).random((97, 97)); a, b = u/size+40, v/size+40; i, j = np.floor(a).astype(int), np.floor(b).astype(int); f, g = a-i, b-j; f, g = f*f*(3-2*f), g*g*(3-2*g); q = lambda x, y: R[x % 97, y % 97]
    return (q(i,j)*(1-f)+q(i+1,j)*f)*(1-g)+(q(i,j+1)*(1-f)+q(i+1,j+1)*f)*g
def pick(h, names): return np.array([C[n] for n in names])[h % len(names)]
def voronoi(a, b, cell, seed):
    """nearest and second-nearest distance, id and offset of irregular cells"""
    J = np.random.default_rng(seed).uniform(.18, .82, (89, 89, 2)); gx, gy = np.floor(a/cell).astype(int), np.floor(b/cell).astype(int); d0 = np.full(a.shape, 9.); d1 = d0.copy(); I = np.zeros(a.shape, int); cx0 = np.zeros(a.shape); cy0 = cx0.copy()
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            i, j = gx+dx, gy+dy; cx, cy = (i+J[i % 89, j % 89, 0])*cell, (j+J[i % 89, j % 89, 1])*cell; d = np.maximum(np.abs(a-cx), np.abs(b-cy))*.55+np.hypot(a-cx, b-cy)*.45; n = d < d0
            d1 = np.where(n, d0, np.minimum(d1, d)); d0 = np.where(n, d, d0); I = np.where(n, hsh(i, j, seed), I); cx0 = np.where(n, cx, cx0); cy0 = np.where(n, cy, cy0)
    return d0, d1, I, cx0, cy0
def blob(u, v, cu, cv, ru, rv, seed, rough=.22):
    """<1 inside an uneven patch"""
    t = np.arctan2((v-cv)/rv, (u-cu)/ru); return np.hypot((u-cu)/ru, (v-cv)/rv)+rough*(noise(u, v, .9, seed)-.5)*2+.07*np.sin(t*5+seed)+.05*np.sin(t*3+seed*2)
def band(p, q, lo, hi, seed): e = .16*(noise(p, q, .8, seed)-.5)*2; return (q > lo+e) & (q < hi+e)

# ---------- small ground marks, drawn by hand
D = lambda rows, **k: N.decal(rows, k)
FLOWER = [D(['.a.','aca','.a.','.s.'], a=a, c=c, s='pl2') for a, c in (('wh3','or4'),('rp4','or5'),('or4','rp1'),('te1','wh3'),('rp3','wh2'))]
FLOW2 = [D(['a..a','.s.s'], a=a, s='pl2') for a in ('wh3','rp4','or4','te1')]+[D(['.a...','aca.a','.a..s','.s..s'], a=a, c='or5', s='pl2') for a in ('wh3','rp5')]
CLOVER = [D(['.c.','ccc','.d.'], c='gr3', d='pl2'), D(['cc..','cc.c','.d.d'], c='gr3', d='pl2'), D(['.w.','ccc','.d.'], w='wh2', c='gr3', d='pl2')]
VEE = [D(r, m='gr2') for r in (N.V1, N.V2, N.V3)]+[D(r, m='gr2') for r in (N.TICK, N.TICK2)]
PUFFS = [N.decal(N.PUFF, N.PKEY), N.decal(N.PUFF1, N.PKEY)]
BLADES = [D(['..l....','l.l..l.','l.ml.l.','.mmmlm.','.dmdmd.'], l='gr3', m='lf4', d='lf2'), D(['....l..','.l..l.l','.ml.m.l','.mmmm.m','..dmdmd'], l='gr3', m='lf4', d='lf2'), D(['.l...','.l.l.','lm.ml','mmmm.','.dd..'], l='lf5', m='lf3', d='lf1')]
STRAW = [D(['l..l.','.l.ml','.mml.'], l='sa0', m='ta2'), D(['.l..','l.l.','mmm.'], l='or5', m='ta2'), D(['l.','.m'], l='sa0', m='ta2')]
PEBBLE = [D(['.ab.','abbc','.dd.'], a='rl4', b='rl2', c='rl1', d='ta0'), D(['ab','dd'], a='rl4', b='rl2', d='ta1'), D(['.a..b','abcab','.dd.d'], a='rl4', b='rl2', c='rl1', d='ta0')]
CRACK = [D(['m...','.mm.','...m'], m='ta1'), D(['.mm','m..'], m='ta1'), D(['l.l.l'], l='pa2')]
LEAF = [D(['.a.','abb','.b.'], a=a, b=b) for a, b in (('or3','or1'),('or2','or0'),('rp3','rp0'),('ta2','ta1'))]+[D(['a.','ba'], a=a, b=b) for a, b in (('or4','or1'),('rp2','rp0'))]
TWIG = [D(['a....','.aa.b','...aa'], a='ta0', b='ta0'), D(['..b.','aaaa'], a='ta0', b='wl2')]
FERN = [D(['l...l','.l.l.','l.m.l','.mmm.','..d..'], l='lf3', m='lf1', d='pl0'), D(['.l.l.','lmlml','.mdm.'], l='lf4', m='lf2', d='pl0')]
SHROOM = [D(['.rr.','rwrr','.ss.','.ss.'], r='rp1', w='wh2', s='wh1'), D(['.oo....','oooo.o.','.s..ooo','.s...s.'], o='or2', s='wh1')]
RIPPLE = [D(['.lll..','l...ll'], l='te1'), D(['lll..ll'], l='te1'), D(['..w','lll'], l='te1', w='wh3'), D(['ll'], l='te1')]
SETS = dict(meadow=(VEE*3+PUFFS+FLOW2[:2], .8), clover=(CLOVER*3+FLOWER+FLOW2+VEE[:2], 1.6), tall=(BLADES, 1.9), dry=(STRAW*2+VEE[:2]+PEBBLE[1:2], .95), forest=(LEAF*3+TWIG+FERN*3+SHROOM, 1.35), dirt=(PEBBLE+CRACK*3+STRAW[:2], 1.5), shore=(PEBBLE*2+CRACK, .9), water=(RIPPLE, 1.5), soil=(PEBBLE[1:2]+STRAW[2:], .25), cobble=(CLOVER[:1], .12), flag=(CLOVER[:2]+VEE[3:], .3))

def paint(s, kind, water_z=-4, seed=11):
    """kind(u,v) -> surface number per pixel. Fills s.a and returns the surface map."""
    rng = np.random.default_rng(seed); u, v = s.floor(); tooth = np.zeros(s.w, int); i = 0
    while i < s.w: w = rng.integers(2, 5); tooth[i:i+w] = rng.integers(0, 6); i += w
    uj, vj = (8*(s.X-s.ox)-12*(s.Y+tooth[None]-s.oy))/208, (8*(s.X-s.ox)+14*(s.Y+tooth[None]-s.oy))/208
    t0, tj = kind(u, v), kind(uj, vj); soft = lambda t: np.isin(t, [K[k] for k in ('meadow','clover','tall','dry','forest')]); t = np.where(soft(t0) & soft(tj), tj, t0)
    # drop scraps of forest floor that the blades cut off from the forest
    fo = t == K['forest']; keep = np.zeros_like(fo); keep[0] = fo[0]
    while True:
        g = keep.copy(); g[1:] |= keep[:-1]; g[:-1] |= keep[1:]; g[:, 1:] |= keep[:, :-1]; g[:, :-1] |= keep[:, 1:]; g &= fo
        if (g == keep).all(): break
        keep = g
    if keep.any(): t = np.where(fo & ~keep, K['tall'], t)
    n = .62*noise(uj, vj, 2.6, 5)+.38*noise(uj, vj, 1.0, 6); f = noise(uj, vj, .55, 7); a = np.zeros(s.a.shape, int); is_ = lambda k: t == K[k]
    sel = lambda k, c: np.copyto(a, c, where=is_(k)); W = np.where; c = lambda name: C[name]
    sel('meadow', W(n > .62, c('gr5'), W(n < .41, c('gr3'), c('gr4'))))
    sel('clover', W(n > .6, c('gr3'), W(n < .4, c('pl3'), c('lf5')))); sel('tall', W(n > .56, c('lf5'), W(n < .4, c('lf3'), c('lf4'))))
    sel('dry', W(n > .57, c('sa0'), W(n < .4, c('lf5'), c('gr5')))); sel('forest', W(n > .6, c('gr1'), W(n < .42, c('lf0'), c('gr0'))))
    # small patches one tone darker or lighter, so no surface runs flat for long
    f2 = .7*f+.3*noise(uj, vj, .28, 8); src = a.copy(); gr = np.isin(t, [K[k] for k in ('meadow','clover','tall','dry','forest')])
    for k0, d, l in (('gr4','gr3','gr5'),('gr5','gr4','sa0'),('gr3','gr2','gr4'),('lf5','lf4','pl3'),('lf4','lf3','lf5'),('lf3','lf2','lf4'),('pl3','lf5','gr3'),('sa0','gr5','sa0'),('gr1','gr0','gr2'),('gr0','lf0','gr1'),('lf0','ln4','gr0')):
        z = gr & (src == C[k0]); a[z & (f2 > .69)] = C[d]; a[z & (f2 < .27)] = C[l]
    n2 = .6*noise(u, v, 1.7, 15)+.4*noise(u, v, .6, 16); sel('dirt', W(n2 > .6, c('pa2'), W(n2 < .38, c('ta2'), c('pa1')))); sp = hsh(s.X//2, s.Y, 41) % 37; sel('dirt', W(sp == 0, c('ta2'), W(sp == 1, c('pa2'), W(sp == 2, c('or4'), a)))); sel('shore', W(n2 > .58, c('ta2'), W(n2 < .4, c('ta0'), c('ta1'))))
    # tilled soil: ridges along u, lit from the upper right, broken by clods
    p = (v*2.0+.05*np.sin(u*4)) % 1; h = hsh(np.floor(u*5), np.floor(v*2), 3); q = W(p < .2, c('ws0'), W(p < .4, c('ws2'), W(p < .72, c('ta0'), c('wl1')))); q = W((h % 5 == 0) & (p > .4) & (p < .72), c('ws2'), q); q = W((h % 7 == 1) & (p > .6), c('wl2'), q); sel('soil', q)
    # flagstones with grass in the joints, and smaller cool cobbles
    for name, cell, gap, tones, hi, lo, joint, sd in (('flag', .74, .055, ('rl2','rl3','rl1','rl2','sl3'), 'rl4', 'rl0', 'gr1', 21), ('cobble', .4, .04, ('rs4','rl1','sk2','rl0','rs3','sl2'), 'rl3', 'rs2', 'rs0', 22)):
        d0, d1, I, cx, cy = voronoi(u, v, cell, sd); up = (u-cx)-(v-cy); o = pick(I, tones); o = W((up > cell*.34) & (d1-d0 > gap*1.7), c(hi), o); o = W((up < -cell*.42), c(lo), o); o = W(d1-d0 < gap, c(joint), o); o = W((hsh(np.floor(u*9), np.floor(v*9), sd) % 19 == 0) & (d1-d0 > gap*2), c(lo), o); sel(name, o)
        if name == 'flag': loose = is_('flag') & (I % 6 == 0); a[loose] = W(n > .5, c('gr4'), c('gr3'))[loose]
    # short blades wherever one grass tone meets another, so patches read as growth and not as stains
    gm = soft(t); up2 = a.copy(); up2[2:] = a[:-2]; e = gm & np.roll(gm, 2, 0) & (a != up2) & (hsh(s.X, s.Y//5, 17) % 3 == 0); a = W(e, up2, a)
    bl = gm & (hsh(s.X, s.Y//2, 19) % 61 == 0) & ~is_('forest'); dk = {C[p]: C[q] for p, q in (('gr4','gr3'),('gr5','gr4'),('gr3','gr2'),('lf5','lf4'),('lf4','lf3'),('lf3','lf2'),('pl3','lf4'),('sa0','gr5'))}; src = a.copy()
    for k0, k1 in dk.items(): a[bl & (src == k0)] = k1
    # water lies lower than the land: far banks show an earth face, near banks hide the edge
    uw, vw = s.floor(water_z); low = kind(uw, vw) == K['water']; wat = is_('water'); deep = noise(uw, vw, 1.9, 31)*.7+noise(uw*1.0, vw*2.2, .7, 32)*.3
    face = wat & ~low; a[wat & low] = W(deep > .56, c('te0'), W(deep < .33, c('sg0'), c('te0')))[wat & low]
    g = np.zeros_like(wat); ys = np.arange(s.h)[:, None]*np.ones(s.w, int)[None]; top = np.zeros(s.a.shape, int); run = np.zeros(s.w, int)
    for y in range(s.h): run = W(face[y], run+1, 0); top[y] = run
    a[face] = W(top == 1, c('ta2'), W(top == 2, c('wl2'), W(hsh(s.X//3, 0, 5) % 3 == 0, c('ws1'), c('wl0'))))[face]
    under = np.zeros_like(wat)
    for k in (1, 2): under[k:] |= face[:-k]
    under &= wat & low; a[under] = c('sk1'); rim = np.zeros_like(wat); rim[3:] = face[:-3]; a[rim & wat & low & (hsh(s.X//2, 1, 6) % 4 > 0)] = c('te1')
    near = np.zeros_like(wat); near[:-1] = wat[:-1] & ~wat[1:]; a[near] = c('te1')
    s.a = a
    # scattered marks: jittered grid, chosen by surface, never on an edge
    step = 9
    for gy in range(0, s.h, step):
        for gx in range(0, s.w, step+2):
            x, y = gx+int(rng.integers(0, step)), gy+int(rng.integers(0, step-2)); r = rng.random(); pickr = int(rng.integers(0, 999))
            if x >= s.w-8 or y >= s.h-8 or x < 1 or y < 1: continue
            k = KIND[t[y, x]]
            if k not in SETS or (t[y:y+6, x:x+8] != t[y, x]).any() or face[y:y+6, x:x+8].any(): continue
            L, dens = SETS[k]
            if r < dens*.5: d = L[pickr % len(L)]; s.blit(d, x, y)
    # ragged dark lip where grass meets bare ground on its lower side
    hard = np.isin(t, [K[k] for k in ('dirt','soil','flag','cobble','shore')]); lip = np.zeros_like(hard); lip[1:] = hard[:-1] & soft(t)[1:]; s.a[lip & (np.sin(s.X*.7)+np.sin(s.X*.31) > -.6)] = c('gr1'); lip[:] = 0; lip[:-1] = hard[:-1] & soft(t)[1:]; s.a[lip & (hsh(s.X//2, 0, 9) % 3 > 0)] = c('ta1')
    up = np.zeros_like(hard); up[1:] = soft(t)[:-1] & hard[1:]; s.a[up & (tooth[None]*np.ones((s.h, 1)) > 2)] = c('gr2'); return t
