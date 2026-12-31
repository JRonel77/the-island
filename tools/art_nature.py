import numpy as np
from sprite import *

def tree(seed=1, fruit='or', dx=0):
    rng = np.random.default_rng(seed); s = Spr(56, 84, 28, 76); tx = lambda x: 28+(x-28)*.86; ty = lambda y: 8+(y-4)*.92
    # trunk: row table (y, left edge, right edge) bottom up, then forked limbs
    rows = {75:(20,35),74:(21,34),73:(22,33),72:(23,32),71:(23,32),70:(24,32),69:(24,31),68:(24,31),67:(24,31),66:(24,32),65:(23,32),64:(23,32),63:(22,33),62:(22,34),61:(21,35),60:(20,36)}
    for y,(l,r) in rows.items():
        for x in range(l, r+1): q = (x-l)/(r-l); s.px(x, y, 'wl0' if q < .2 else 'bk0' if q < .55 else 'bk1' if q < .75 else 'bk2' if q < .92 else 'bk0')
    for x,y,n,c in ((29,60,5,'or1'),(30,64,4,'wl4'),(29,68,3,'or1'),(30,71,2,'or1'),(26,62,4,'wl0'),(27,66,4,'wl0'),(25,70,4,'ln3'),(28,72,3,'wl0'),(32,60,3,'wl0'),(23,62,2,'ln3')):
        for j in range(n): s.px(x+(j>n//2), y+j, c)
    for x in (21,22,27,28,33): s.px(x, 75, -1)
    def limb(pts, w, lt=None):
        for p, q in zip(pts, pts[1:]):
            for i in range(13):
                t = i/12; x = p[0]+(q[0]-p[0])*t; y = p[1]+(q[1]-p[1])*t
                for k in range(w): s.px(x+k, y, 'ln3' if k == 0 and w > 2 else (lt or 'bk2') if k == w-1 else 'bk0')
    limb([(22,62),(18,57),(15,50)], 3); limb([(25,61),(23,50)], 3, 'or1'); limb([(29,61),(32,50)], 3, 'wl4'); limb([(33,62),(37,57),(40,50)], 3, 'or1')
    # crown: union of uneven lobes; the lit part is its own set of lobes so the light border is wavy
    L = [(25,11,7),(32,12,6.5),(17,15,6),(39,18,6.5),(12,22,6),(44,26,6),(9,30,6.5),(46,34,6),(12,39,6.5),(43,42,6.5),(20,47,6.5),(28,49,6.5),(36,48,6.2),(14,45,5.5),(27,28,16),(28,20,12)]
    T = [(29,11,5.5),(33,13,6),(39,19,6.3),(44,27,5.8),(46,34,5.6),(42,42,6.2),(35,46,6),(28,45,5),(24,18,5),(20,25,5.5),(18,33,4.5),(23,39,5.5),(33,28,13)]
    r2 = np.random.default_rng(seed*7+1); jx, jy, jr = r2.uniform(-2.6,2.6,16), r2.uniform(-2.2,2.2,16), r2.uniform(-.9,1.1,16); jx[14:] = jy[14:] = 0; jy[:2] = 0; jr[:2] = .4; jy[2:4] = np.abs(jy[2:4])
    L = [(tx(x+jx[i]), ty(min(y+jy[i], 49)), r*.86+jr[i]) for i,(x,y,r) in enumerate(L)]; T = [(tx(x+jx[i%14]*.5), ty(y+jy[i%14]*.4), r*.86) for i,(x,y,r) in enumerate(T)]
    L.append((28, 37, 12.5)); crown = np.any([s.disc(x+dx,y,r,r*.94) for x,y,r in L], 0); lit = np.any([s.disc(x+dx,y,r,r*.94) for x,y,r in T], 0) & crown
    wob = np.sin(s.X*.55+seed)*1.6+np.sin(s.X*.23+2)*1.5
    s.fill(crown, 'lf0'); s.fill(lit, 'lf3'); s.fill(lit & (s.Y+wob < 23), 'lf4'); s.fill(lit & (s.Y+wob > 40), 'lf2')
    e = np.zeros_like(crown); e[:, :-2] = lit[:, :-2] & ~crown[:, 2:]; s.fill(e & (s.Y > 9) & (s.Y < 40) & (np.sin(s.Y*.9) > -.5), 'lf5')     # broken light rim on the right
    b = np.zeros_like(crown); b[:-3] = lit[:-3] & ~crown[3:]; s.fill(b, 'lf1'); b[:] = 0; b[:-1] = crown[:-1] & ~crown[1:]; s.fill(b, 'lf0')
    # ragged underside: small leaf tufts hang over the limbs
    for x,y,w,h in ((14,50,4,3),(19,51,4,3),(25,52,5,3),(32,52,4,3),(37,50,4,3)):
        for j in range(h):
            for i in range(w-j): s.px(x+i+dx+(j+1)//2, y+j, 'lf0' if j == h-1 or x < 24 else 'lf1')
    # scallop arcs hint at lobes inside the lit mass
    for x,y,r in ((33,22,5),(28,31,4)):
        for a in np.linspace(.35, 1.25, 7): s.px(x+dx+r*np.cos(a), y+r*np.sin(a)*.8, 'lf2' if y < 35 else 'lf1')
    clumps = [['.ll..','llll.','.dlld','...d.'],['.ll','lld','.d.'],['ll.ll','.lldd','..d..'],['.l.','lll','dd.']]
    spots = [(33,9),(27,16),(41,17),(35,24),(25,25),(43,27),(31,31),(39,34),(22,34),(29,39)]
    for x,y in spots:
        x = int(tx(x)); y = int(ty(y)); x += rng.integers(-1,2); y += rng.integers(-1,2)+2; clump = clumps[rng.integers(4)]
        for j,r in enumerate(clump):
            for i,ch in enumerate(r):
                if ch != '.' and lit[min(y+j,83), min(x+i+dx,55)]: s.px(x+i+dx, y+j, 'lf5' if ch == 'l' else 'lf1')
    for _ in range(34):
        x, y = rng.integers(8,48), rng.integers(6,46)
        if lit[y,x] and s.a[y,x] in (C['lf3'],C['lf4'],C['lf2']): s.px(x, y, 'lf1'); 
        elif crown[y,x] and not lit[y,x]: s.px(x, y, 'lf1'); s.px(x+1, y, 'lf1')
    grain(s, crown, dict(lf3='lf4', lf4='lf3', lf2='lf1', lf0='lf1'), 23)
    if fruit:
        f = ['.mm.','dmlm','dmmm','.dd.']; key = {'or':dict(d='or1',m='or2',l='or4'), 'rp':dict(d='rp0',m='rp2',l='rp4')}[fruit]
        for x,y in [(int(tx(a+rng.integers(-2,3))), int(ty(b+rng.integers(-2,3)))) for a,b in ((30,18),(38,25),(23,31),(34,36),(42,34),(13,30),(18,20))]:
            for j,r in enumerate(f):
                for i,ch in enumerate(r):
                    if ch != '.': s.px(x+i+dx, y+3+j, key[ch])
            s.px(x+1+dx, y+2, 'ln4'); s.px(x+2+dx, y+7, 'lf1'); s.px(x+1+dx, y+7, 'lf1')
    return s.outline().trim()

# ---------- ground ----------
def brick_ids(u, v, rng_seed=3):
    """running-bond bricks along the first axis; returns course id, brick id, tone"""
    w = .02*np.sin(u*5.1+1)+.012*np.sin(u*13); vv = v+w; cr = np.floor(vv*3.6).astype(int); off = np.array([.0,.23,.09,.31,.16,.05,.27])[cr % 7]
    uu = u+off+.05*np.sin(cr*2.3)+(vv*3.6-cr-.5)*.10; ln = .47; k = np.floor(uu/ln).astype(int); h = (cr*73856093 ^ k*19349663 ^ rng_seed*83492791) & 0xffff
    return cr, k, h
def path_mask(u, v, lo=0., hi=1.):
    cr, k, h = brick_ids(u, v); ed = .022*np.sin(u*29+3)+.016*np.sin(u*47); nib = ((h % 4) == 0)*.07
    return (v > lo+.02+ed+nib*(v < .3)) & (v < hi-.02+ed-nib*(v > .7))
def paint_path(s, u, v, region):
    """u runs along the path, v across it (0..1)"""
    m = path_mask(u, v) & region; cr, k, h = brick_ids(u, v); t = np.full(s.a.shape, C['pa2']); t[h % 7 == 1] = C['or4']; t[h % 11 == 2] = C['pa1']
    s.cells(m, t, cr, 'pa1', k+cr*1000, 'pa0');
    hl = np.zeros_like(m); hl[1:] = m[1:] & (cr[1:] != cr[:-1]); s.a[hl & (h % 3 == 0) & (s.a == C['pa2'])] = C['or4'] 
    # lower edge gets a darker lip, matching the reference's nibbled border
    lo = np.zeros_like(m); lo[:-1] = m[:-1] & ~m[1:]; s.a[lo & region] = C['pa1']; lo[:] = 0; lo[1:] = m[1:] & ~m[:-1] ; q = lo & region & (np.sin(s.X*1.3) > .2); s.a[q] = C['pa1']
    lip = np.zeros_like(m); lip[1:] = m[:-1] & ~m[1:]; q = lip & region & np.isin(s.a, [C['gr4'], C['gr5']]); s.a[q & (np.sin(s.X*.7)+np.sin(s.X*.31) > -.7)] = C['gr2']; return m
V1 = ['m.....m','mm...mm','.mm.mm.','...m...']; V2 = ['m......','mm...mm','.mmmmm.','..mm...']; V3 = ['.....mm','mm..mm.','.mmmm..','..mm...']; TICK = ['m','m']; TICK2 = ['.m','m.']
def decal(rows, key=dict(m='gr2')): t = Spr(max(map(len,rows)), len(rows)); [t.px(x, y, key[ch]) for y,r in enumerate(rows) for x,ch in enumerate(r) if ch in key]; return t
PUFF = ['..lll...lll..','.lmmml.lmmml.','lmmdmmlmmdmml','lmddmmmmddmml','.dddddddddddd','..ddddd.dddd.']
PUFF1 = ['..llll..','.lmmmml.','lmmddmml','lmdmmddl','.dddddd.']
PKEY = dict(l='gr5', m='gr3', d='gr2')

def path_strip():
    s = Spr(120, 78, 6, 58); s.a[:] = C['gr4']; u, v = s.floor(); paint_path(s, u, v, (u > -1) & (u < 7)); 
    for r,x,y in ((V1,18,20),(V2,34,8),(V1,72,52),(V3,90,44),(TICK,50,66),(V2,100,60)): s.blit(decal(r), x, y)
    s.blit(decal(PUFF, PKEY), 84, 64); return s
