import numpy as np
from sprite import *
WOOD = dict(top='wl3', top2='wl4', gap='wl1', right='wl2', right2='wl1', left='ws1', left2='ws2', hi='wl5', hil='ws4', ln='ln3')
def box(s, u0, v0, u1, v1, z0, z1, k=WOOD, slats=None, topgap=.22, along='u', top=True):
    """three-face box. slats: list of z levels for horizontal board gaps on the sides"""
    P = s.P; R = s.mask([P(u0,v1,z0),P(u1,v1,z0),P(u1,v1,z1),P(u0,v1,z1)]); L = s.mask([P(u0,v0,z0),P(u0,v1,z0),P(u0,v1,z1),P(u0,v0,z1)])
    s.fill(R, k['right']); s.fill(L, k['left']); ur, zr = s.right(v1); vl, zl = s.left(u0)
    s.fill(R & (((ur*2.3+zr*.07) % 1) < .28), k['right2']); s.fill(L & (((vl*2.1+zl*.06) % 1) < .3), k['left2'])
    for z in (slats or []): s.fill(R & (np.abs(zr-z) < .55), 'ln3' if k is WOOD else k['ln']); s.fill(L & (np.abs(zl-z) < .55), 'ln2' if k is WOOD else k['ln'])
    if top:
        T = s.mask([P(u0,v0,z1),P(u1,v0,z1),P(u1,v1,z1),P(u0,v1,z1)]); u, v = s.floor(z1); c = np.floor(((v-v0) if along == 'u' else (u-u0))/(topgap or 1)+.001).astype(int); t = np.array([C[k['top']], C[k['top2']], C[k['top']]])[c%3]
        if topgap: s.cells(T, t, c if along == 'u' else None, k['gap'], c if along != 'u' else None, k['gap'])
        else: s.fill(T, k['top'])
    if k.get('gap') == 'wl1': grain(s, R|L, dict(wl2='wl1', wl1='wl0', ws1='ws0', ws2='ws3', wl3='wl2'), 9)
    s.line(P(u0,v1,z1), P(u1,v1,z1), k['hi']); s.line(P(u0,v0,z1), P(u0,v1,z1), k['hil']); s.line(P(u0,v1,z0), P(u0,v1,z1-1), k['ln'])
    return R, L
def stamp(s, x, y, rows, key):
    for j,r in enumerate(rows):
        for i,ch in enumerate(r):
            if ch in key: s.px(int(x)+i, int(y)+j, key[ch])
ITEM = dict(
 pear=(['..s.','.oL.','.oLo','doLo','ddoo'], dict(s='ln4',o='or2',L='or5',d='or1')), apple=(['.s..','rrLr','drrr','.dr.'], dict(s='ln4',r='rp2',L='rp4',d='rp0')),
 loaf=(['.lLL.','lLoLo','dloll','.ddd.'], dict(l='or2',L='or4',o='or3',d='or0')), cab=(['.gLg.','gLglg','dgLgd','.ddd.'], dict(g='pl2',L='pl3',l='gr3',d='pl1')),
 jar=(['.ww.','.oo.','oLoo','oLoo','dood'], dict(w='wh2',o='or3',L='or5',d='or1')), egg=(['.w.','wWw','dww'], dict(w='wh2',W='wh3',d='wh0')), cheese=(['..LL.','LLLLy','yyoyy','yoyyo'], dict(L='or5',y='or3',o='or1')),
 pumpkin=(['...s...','.oosoo.','oLooooo','oLodoLo','dooodoo','.ddddd.'], dict(s='pl0',o='or2',L='or4',d='or0')), fish=(['.bbb..b','bWbbbbb','.bbb..b'], dict(b='sk1',W='te1')))
def heap(s, pts, kind, rng=None):
    rows, key = ITEM[kind]
    for x, y in pts: stamp(s, x, y, rows, key)
def crate(kind='pear', seed=1):
    s = Spr(50, 50, 22, 34); P = s.P; u, v, h = 1.05, .85, 10; box(s, 0,0,u,v,0,h, slats=(3.2,6.6), top=False)
    for a in ((0,v),(u-.12,v)): x, y = P(*a, 0); [s.px(x+i, y-j-int(i*.57), ('wl1','wl4')[i]) for j in range(1,h) for i in range(2)]
    T = s.mask([P(0,0,h),P(u,0,h),P(u,v,h),P(0,v,h)]); s.fill(T, 'wl4'); I = s.mask([P(.1,.12,h),P(u-.1,.12,h),P(u-.1,v-.12,h),P(.1,v-.12,h)]); s.fill(I, 'ws0'); s.line(P(0,v,h), P(u,v,h), 'wl5'); s.line(P(0,0,h), P(0,v,h), 'ws5')
    x, y = P(.5, .42, h); x, y = int(x), int(y)
    lay = dict(pear=[(0,-8),(5,-8),(-5,-5),(9,-6),(-9,-3),(1,-5),(6,-4),(-4,-1),(1,-1),(-2,2)], apple=[(0,-7),(4,-8),(8,-6),(-4,-5),(1,-4),(5,-4),(-8,-3),(-4,-1),(0,0),(4,-1),(-2,2)], cab=[(1,-8),(6,-7),(-5,-5),(1,-4),(-8,-2),(5,-3),(-3,0),(0,1)], loaf=[(2,-7),(7,-6),(-4,-5),(1,-3),(-8,-2),(5,-2),(-3,1),(1,1)], jar=[(-1,-9),(4,-9),(8,-7),(-5,-6),(0,-5),(5,-4),(-8,-3),(-3,-1),(2,0)], egg=[(0,-6),(4,-7),(8,-5),(-4,-4),(0,-3),(4,-3),(-8,-2),(-4,0),(0,1),(4,0),(-2,3)])[kind]
    heap(s, [(x+a-1, y+b) for a,b in lay], kind); return s.outline().trim()
def barrel(top='lid'):
    s = Spr(30, 34, 15, 27); H = 12
    for j in range(H):
        hw = 4.4+1.9*np.sin(np.pi*(j+1)/(H+1)); 
        for i in range(-8, 8):
            x = i+.5
            if abs(x) > hw: continue
            q = (x+hw)/(2*hw); yb = 2.4*np.sqrt(max(0, 1-(x/hw)**2)); c = 'ws0' if q < .2 else 'ws1' if q < .36 else 'wl1' if q < .55 else 'wl2' if q < .8 else 'wl4'
            if i % 4 == 0 and .1 < q < .95: c = 'ln2' if q < .4 else 'wl0'
            if j in (2, 3, 8, 9): c = 'sk0' if q < .4 else 'sk1' if q < .75 else 'sk2'; c = 'ln1' if j in (3, 9) else c
            s.px(s.ox+i, s.oy-j+yb-3, c)
    e = s.disc(s.ox, s.oy-H-2, 5.2, 2.6); s.fill(e, 'wl4'); i_ = s.disc(s.ox, s.oy-H-2, 3.9, 1.8)
    if top == 'lid': s.fill(i_, 'wl3'); [s.px(s.ox-3+i, s.oy-H-2-int(i*.2), 'wl1') for i in range(6)]; s.px(s.ox, s.oy-H-3, 'wl1'); s.px(s.ox-2, s.oy-H-1, 'wl1')
    elif top == 'water': s.fill(i_, 'te0'); [s.px(s.ox-1+i, s.oy-H-3, 'te1') for i in range(3)]; s.px(s.ox-3, s.oy-H-1, 'te1')
    elif top == 'dry': s.fill(i_, 'ln2'); s.fill(i_ & (s.X > s.ox) & (s.Y > s.oy-H-2), 'ws1')
    else:
        s.fill(i_, 'ln2'); heap(s, [(s.ox-5,s.oy-H-6),(s.ox-1,s.oy-H-8),(s.ox+1,s.oy-H-5),(s.ox-3,s.oy-H-4)], top)
    return s.outline().trim()
def sack(v=0):
    s = Spr(34, 30, 17, 25); pal = [('rl1','rl2','rl3','rl4'),('or1','or2','or3','or5'),('ta0','ta1','ta2','rl3')][v]
    L = [[(17,18,7,6),(13,19,5,5),(21,19,5,5),(17,12,4.5,4)],[(16,19,8,5),(11,20,5,4),(22,20,6,4),(18,14,5,4)],[(17,17,6,7),(14,20,5,4),(20,20,5,4)]][v]; m = np.any([s.disc(*q) for q in L], 0); s.fill(m, pal[2]); s.fill(m & (s.X < 13.5+np.sin(s.Y)*1.2), pal[1]); s.fill(m & (s.X < 11), pal[0]); s.fill(m & (s.Y > 21.5) & (s.X < 20), pal[0]); s.fill(m & s.disc(20,16,3.5,2.6), pal[3])
    for x,y,n in ((13,17,3),(15,20,3),(20,20,2),(23,18,3)): [s.px(x+(j>1), y+j, pal[0]) for j in range(n)]
    y0 = 10 if v != 1 else 12; x0 = 17 if v != 1 else 18
    if v == 2:
        o = s.disc(17,11,5,2.4); s.fill(o, pal[3]); s.fill(s.disc(17,11,3.6,1.5), 'wh2'); s.px(16,10,'wh3'); s.px(18,10,'wh3'); s.px(15,11,'wh1')
    else: stamp(s, x0-4, y0-4, ['l..m.l.','lmlmml.','.lmmm..','..ddd..'], dict(l=pal[3],m=pal[2],d='ln3'))
    return s.outline().trim()
def pot(kind='flower'):
    s = Spr(34, 44, 17, 38); w = [5,5,5,4,4,4,3,3]
    for j,hw in enumerate(w):
        for i in range(-hw, hw): q = (i+hw)/(2*hw); s.px(17+i, 30+j, ('ws2' if q < .3 else 'bk0' if q < .5 else 'bk2' if q < .85 else 'or1') if j > 2 else ('bk0' if q < .3 else 'or1' if q < .75 else 'or2'))
    for i in range(-4, 5): s.px(17+i, 33, 'ln3' if i < 1 else 'bk0')
    if kind == 'flower':
        m = np.any([s.disc(*q) for q in ((17,25,5,4.4),(13,27,3.4,3),(21,26.5,3.6,3),(18,21.5,3.2,3))], 0); s.fill(m, 'pl2'); s.fill(m & (s.X < 14), 'pl1'); s.fill(m & (s.Y > 28), 'pl1')
        for x,y in ((13,24),(18,20),(20,25),(16,26)): stamp(s, x-1, y-1, ['.r.','rLr','.d.'], dict(r='rp3',L='or5',d='rp2'))
    elif kind == 'herb':
        m = np.any([s.disc(*q) for q in ((17,26,5,4.4),(12.5,23,2.4,4.6),(22,22,2.4,5.4),(17,19,2.4,5))], 0); s.fill(m, 'pl2'); s.fill(m & (s.X < 13), 'pl1'); s.fill(m & (s.Y > 28), 'pl1')
        for x,y,n in ((12,21,7),(15,20,8),(18,18,9),(21,20,8)): [s.px(x, y+j, 'pl0') for j in range(0, n) if j%3 != 1]
        for x,y in ((16,15),(12,19),(22,18),(19,23),(14,25),(20,27)): stamp(s, x, y, ['l.','ll'], dict(l='pl3'))
    elif kind == 'cactus':
        for a,b,x,w_ in ((16,30,15,4),(21,25,12,2),(18,23,20,2)):
            for y in range(a, b): [s.px(x+i, y, 'pl1' if i == 0 else 'pl3' if i == w_-1 else 'pl2') for i in range(w_)]
        for x in (12,13,14): s.px(x, 25, 'pl1'); s.px(x, 24, 'pl2')
        for x in (19,20,21): s.px(x, 23, 'pl1'); s.px(x, 22, 'pl3')
        for x,y in ((16,18),(17,21),(16,24),(17,27),(13,22),(20,19)): s.px(x, y, 'gr5')
        stamp(s, 15, 15, ['rLr.','.rrd'], dict(r='rp3',L='rp5',d='rp2'))
    else:
        m = np.any([s.disc(*q) for q in ((17,27,6.4,3.4),(13.5,25,3.4,2.8),(20.5,24.5,3.4,2.8),(17,22.5,3.2,2.8))], 0); s.fill(m, 'lf3'); s.fill(m & (s.X < 13), 'lf1'); s.fill(m & (s.Y > 28), 'lf1')
        for x,y in ((15,21),(19,23),(17,26),(21,26)): stamp(s, x, y, ['ll.','.dl'], dict(l='lf5',d='lf1'))
    return s.outline().trim()
def hive():
    """two white boxes, lid, honey jar on top; same box size as the reference's white boxes"""
    s = Spr(50, 56, 20, 44); W = dict(top='wh3', top2='wh2', gap='wh1', right='wh2', right2='wh2', left='wh0', left2='wh0', hi='wh3', hil='wh2', ln='ta1')
    for a in ((.05,.05),(.05,.5),(.56,.5)): x, y = s.P(*a); [s.px(x+i, y-j, 'wl1' if i else 'ln3') for j in range(3) for i in range(2)]
    R, L = box(s, 0,0,.68,.62,2,7, W, topgap=0); u, z = s.right(.62); s.fill(R & (u > .2) & (u < .48) & (z < 4.6) & (z > 3.2), 'ln3'); s.fill(R & (z > 6), 'ta2'); s.fill(L & (s.left(0)[1] > 6), 'sl2')
    R, L = box(s, .03,.03,.65,.59,7,11, W, topgap=0); u, z = s.right(.59); s.fill(R & (np.abs(z-9.2) < .5) & (u > .2) & (u < .54), 'wh1')
    box(s, -.04,-.04,.72,.66,11,13, W, topgap=0); x, y = s.P(.38,.3,13); stamp(s, x-3, y-7, ['.www.','.ttt.','oooLo','ooLoo','dooLo','dooo.'], dict(w='wh2',t='wl2',o='or3',L='or5',d='or1')); x, y = s.P(.6,.54,13); s.px(x, y, 'sg0')
    return s.outline().trim()
def post(s, x, y, h=20):
    """fence post, 6 wide inside its outline; top steps 4 then 6"""
    x, y = int(x), int(y)
    for j in range(h):
        for i in range(6):
            if j == h-1 and i in (0, 5): continue
            c = ('ln3','wl0','wl2','wl2','wl5','wl4')[i]
            if j >= h-2: c = ('wl1','wl2','wl4','wl5','wl5','wl4')[i]
            elif (j*7+i*3) % 23 == 0 and 1 < i < 5: c = 'wl1'
            s.px(x-3+i, y-j, c)
def fence(axis='v', n=2, span=2.0, h=20):
    s = Spr(int(n*span*14)+40, int(n*span*8)+60, 14, 40 if axis == 'v' else int(n*span*8)+40); pts = [s.P(0, i*span) if axis == 'v' else s.P(i*span, 0) for i in range(n+1)]
    for k,(p,q) in enumerate(zip(pts, pts[1:])):
        for zz in (14.5, 6):
            for i in range(int(q[0]-p[0])+1):
                t = i/(q[0]-p[0]); x = p[0]+i; y = p[1]+(q[1]-p[1])*t-zz+1.3*np.sin(np.pi*t)*(1 if k%2 == 0 else .4)
                for j,c in enumerate(('wl5' if (i//5+k)%4 else 'wl4','wl2','wl0')): s.px(x, y-1+j, c)
    for x,y in pts: post(s, x, y, h+(int(x)%2))
    return s.outline().trim()
def table():
    s = Spr(70, 60, 24, 42); P = s.P; u, v, h = 1.2, .95, 9
    for a in ((.06,.12),(u-.2,.12),(.06,v-.1),(u-.2,v-.1)): x, y = P(*a); [s.px(x+i, y-j, ('ln3','wl1','wl3')[i]) for j in range(h) for i in range(3)]
    box(s, 0,0,u,v,h-4,h, topgap=.25)
    x, y = P(.4,.42,h); stamp(s, x-5, y-10, ['...bbbb....','..b....b...','.b......b..','.bLoLoLob..','bwwWwwwwwb.','bdwdwwdwWb.','.dwwdwwdw..','.ddwdwdww..','..ddddww...'], dict(b='wl0',L='or5',o='or2',w='wl3',W='wl5',d='wl1'))
    x, y = P(.92,.42,h); stamp(s, x-3, y-9, ['..oo...','.dooL..','..oo...','.dooo.h','dbbbbLh','dbbbbbh','dbwwbbh','.dbbbo.','..ddd..'], dict(o='wh1',L='wh3',d='wh0',b='sk1',w='te1',h='sk0'))
    x, y = P(.85,.78,h); heap(s, [(x-2,y-4)], 'loaf'); return s.outline().trim()
def board():
    """chalk board on legs: a pear, three coins; pictures only, no lettering"""
    s = Spr(40, 62, 12, 52); P = s.P
    for a,zz in ((0,0),(1.1,0)): x, y = P(a,0); [s.px(x+i, y-j, ('ln3','wl2')[i]) for j in range(8) for i in range(2)]
    R = s.mask([P(0,0,5),P(1.25,0,5),P(1.25,0,31),P(0,0,31)]); s.fill(R, 'wl3'); u, z = s.right(0); s.fill(R & (u < .1), 'wl1'); s.fill(R & (z < 7), 'wl1'); I = R & (u > .15) & (u < 1.12) & (z > 8) & (z < 28); s.fill(I, 'rs1'); s.fill(I & (u < .22), 'ln1'); grain(s, I, dict(rs1='rs0'), 7); s.line(P(0,0,31), P(1.25,0,31), 'wl5')
    x, y = P(.62,0,19); stamp(s, x-3, y-6, ['...g..','..w...','..ww..','.wooW.','.wooW.','..WW..'], dict(g='pl2',w='wh1',o='or3',W='wh2'))
    for i in range(3): x, y = P(.35+i*.27,0,12); stamp(s, x, y-1, ['yy','oy'], dict(y='or5',o='or2'))
    cr = s.right(0); arch = ((cr[0] > .08) & (cr[0] < 1.17) & (cr[1] >= 31) & (cr[1] < 32+5.5*np.sin(np.pi*np.clip((cr[0]-.08)/1.09,0,1))**.7)); s.fill(arch, 'wl2'); up = arch.copy(); up[1:] &= ~arch[:-1]; s.fill(up, 'wl5'); x, y = P(.62,0,33); stamp(s, x-1, y-2, ['yy','oy'], dict(y='or5',o='or2'))
    L = s.mask([P(0,0,5),P(0,-.18,5),P(0,-.18,30),P(0,0,31)]); s.fill(L, 'ws1'); return s.outline().trim()
def voronoi(s, m, a, b, cell, tones, lc, seed):
    """rounded stones: jittered grid seeds on face coordinates a,b (px units)"""
    rng = np.random.default_rng(seed); best = np.full(m.shape, 1e9); idm = np.zeros(m.shape, int); gx, gy = np.floor(a/cell).astype(int), np.floor(b/cell).astype(int); J = rng.uniform(.12,.88,(64,64,2))
    for dx in (-1,0,1):
        for dy in (-1,0,1):
            i, j = (gx+dx)%64, (gy+dy)%64; px_, py_ = (gx+dx+J[i,j,0])*cell, (gy+dy+J[i,j,1])*cell; d = (a-px_)**2+((b-py_)*1.12)**2; q = d < best; best[q] = d[q]; idm[q] = (i*64+j)[q]
    s.fill(m, np.array([C[t] for t in tones])[(idm*7+idm//64) % len(tones)]); r = np.zeros_like(m); r[:, :-1] |= m[:, :-1] & m[:, 1:] & (idm[:, :-1] != idm[:, 1:]); r[:-1] |= m[:-1] & m[1:] & (idm[:-1] != idm[1:]); s.a[r] = C[lc]
def oven():
    s = Spr(90, 90, 28, 66); P = s.P; u, v, h = 2.0, 1.5, 27
    box(s, -.18,-.12,u+.18,v+.2,0,4, dict(top='rl4',top2='rl4',gap='rl2',right='sl3',right2='sl2',left='ss1',left2='ss0',hi='rl4',hil='sl3',ln='ln3'), topgap=0)
    top = lambda t: h+7*np.sin(np.pi*np.clip(t,0,1))**.8
    U, z = s.right(v); R = (U >= 0) & (U <= u) & (z >= 4) & (z < top(U/u)); voronoi(s, R, U*14, z, 5.6, ['sl1','sl2','sl3','sl2','sl4','sl1'], 'sl0', 3)
    Vv, zl = s.left(0); L = (Vv >= 0) & (Vv <= v) & (zl >= 4) & (zl < h-1); voronoi(s, L, Vv*12+90, zl, 5.6, ['ss1','ss0','ss2','ss1'], 'ln1', 5)
    # vaulted top, seen above the front face
    for i,t in enumerate(np.linspace(0,1,120)):
        for k in np.linspace(0,1,60):
            x, y = P(t*u, v-k*v, top(t)); s.px(x, y-.01, ('sl4' if t > .55 else 'sl3' if t > .3 else 'sl1') if (int(t*7)+int(k*4)*3)%5 else 'sl2')
    for t0 in (.18,.36,.56,.78): [s.px(*P(t0*u+.03*np.sin(k*5), v-k*v, top(t0)), 'sl0') for k in np.linspace(.04,1,40)]
    for k0 in (.3,.62,.9): [s.px(*P(t*u, v-k0*v, top(t)), 'sl0') for t in np.linspace(.02,.98,90)]
    for t in np.linspace(0,1,120): x, y = P(t*u, v, top(t)); s.px(x, y, 'rl4' if t > .3 else 'sl3')
    # arched mouth with embers, iron lip and a loaf
    c = u*.52; q = np.abs(U-c)/.52; M = R & (q < 1) & (z > 8) & (z < 13+11*np.sqrt(np.clip(1-q**2,0,1))); E = R & (q < 1.24) & (z > 6) & (z < 14.5+13*np.sqrt(np.clip(1-(q/1.24)**2,0,1))); s.fill(E, 'sl4'); s.fill(E & (((U*5).astype(int)+(z/4).astype(int))%2 == 0), 'sl3'); s.fill(E & (U < c-.45), 'sl1'); s.fill(M, 'ln0'); s.fill(M & (z < 13), 'or0'); s.fill(M & (z < 11.5) & (np.abs(U-c) < .4), 'or2'); s.fill(M & (z < 10) & (np.abs(U-c) < .26), 'or5'); s.fill(M & (z < 9), 'ln3')
    s.line(P(c-.68,v+.12,7), P(c+.68,v+.12,7), 'rl4'); s.line(P(c-.68,v+.12,6), P(c+.68,v+.12,6), 'sl1')
    # pipe
    x, y = P(.45,.35,h+4); x, y = int(x), int(y)
    for j in range(17): [s.px(x-3+i, y-j, ('sk0','sk0','sk1','sk1','sk2')[i] if j not in (6,13) else 'ln1') for i in range(5)]
    for i in range(7): s.px(x-4+i, y-17, 'sk1' if i > 2 else 'sk0'); s.px(x-4+i, y-18, 'sk2' if i > 3 else 'sk1')
    return s.outline().trim()
def cart():
    s = Spr(90, 70, 26, 46); P = s.P; u, v = 2.02, 1.25
    def wheel(x, y, r=6):
        for a in np.linspace(0, 2*np.pi, 60): 
            for d in (0, 1): s.px(x+(r-d)*np.cos(a), y+(r-d)*np.sin(a), 'ln0' if d == 0 else ('wl2' if np.cos(a) > 0 else 'ws1'))
        for a in np.arange(0, np.pi, np.pi/4): s.line((x-(r-2)*np.cos(a), y-(r-2)*np.sin(a)), (x+(r-2)*np.cos(a), y+(r-2)*np.sin(a)), 'wl1')
        for i,j in ((0,0),(-1,0),(0,-1),(-1,-1)): s.px(x+i, y+j, 'wl4')
    x, y = P(.5,0,6); wheel(x, y); x, y = P(u-.1,v,0); [s.px(x+i, y-j, ('ln3','wl2')[i]) for j in range(9) for i in range(2)]
    box(s, 0,0,u,v,7,16, slats=(11.5,), top=False); T = s.mask([P(0,0,16),P(u,0,16),P(u,v,16),P(0,v,16)]); s.fill(T, 'wl4'); I = s.mask([P(.1,.12,16),P(u-.1,.12,16),P(u-.1,v-.12,16),P(.1,v-.12,16)]); s.fill(I, 'ln2'); s.line(P(0,v,16), P(u,v,16), 'wl5'); s.line(P(0,0,16), P(0,v,16), 'ws5')
    x, y = P(1.0,.55,16); heap(s, [(x+5,y-12),(x-1,y-9),(x-7,y-6),(x+9,y-8),(x+3,y-5),(x-13,y-2),(x-3,y-2),(x-8,y+1)], 'pumpkin')
    x, y = P(.66,v+.05,6); wheel(x, y, 7); s.line(P(u,v*.3,13), P(u+.9,v*.3,15), 'wl3'); s.line(P(u,v*.3,12), P(u+.9,v*.3,14), 'wl1'); s.line(P(u,v*.9,13), P(u+.9,v*.9,15), 'wl4'); s.line(P(u,v*.9,12), P(u+.9,v*.9,14), 'wl1'); return s.outline().trim()
def bench():
    s = Spr(90, 84, 14, 68); P = s.P; u, v = 3.62, .75
    for a in ((.05,.08),(u-.2,.08)): x, y = P(*a); [s.px(x+i, y-j, ('ln3','wl1','wl3')[i]) for j in range(20) for i in range(3)]
    for z0 in (11.5, 16.5):
        R = s.mask([P(0,.14,z0),P(u,.14,z0),P(u,.14,z0+4),P(0,.14,z0+4)]); s.fill(R, 'wl2'); s.line(P(0,.14,z0+4), P(u,.14,z0+4), 'wl5'); s.line(P(0,.14,z0), P(u,.14,z0), 'ln3'); [s.px(*P(q,.14,z0+1.6), 'wl1') for q in np.linspace(.3,u-.3,17) if int(q*7)%3]
    for a in ((.05,v-.05),(u-.2,v-.05)): x, y = P(*a); [s.px(x+i, y-j, ('ln3','wl1','wl4')[i]) for j in range(9) for i in range(3)]
    box(s, 0,.1,u,v,7,10, topgap=.22); return s.outline().trim()
def lamp():
    s = Spr(40, 80, 14, 72)
    for j in range(56): [s.px(14-2+i, 72-j, ('ln3','wl0','wl2','wl4')[i] if (j*5+i)%19 else 'wl1') for i in range(4)]
    stamp(s, 11, 13, ['.wwww.','wWWWWl'], dict(w='wl2',W='wl4',l='wl4')); [s.px(16+i, 19-int(i*.57), 'wl4') for i in range(13)]; [s.px(16+i, 20-int(i*.57), 'wl1') for i in range(13)]; [s.px(16+i, 26-int(i*1.2), 'wl1') for i in range(8)]
    stamp(s, 24, 14, ['...d...','..ddd..','.dsssd.','ddddddd','doLLood','doLWLod','doLWLod','doLLood','ddddddd','.dsssd.'], dict(d='ln0',s='sk1',o='or2',L='or5',W='wh2')); return s.outline().trim()
def bush(v=0):
    s = Spr(40, 34, 20, 30); L = [[(20,20,8,7),(13,23,6,5),(27,23,6,5),(17,16,5,4)],[(20,22,9,6),(12,24,5,4),(28,24,5,4),(23,17,5,4),(16,18,4,3.5)],[(20,21,6,7),(15,24,5,4),(25,24,5,4)]][v]; r = ('lf0','lf2','lf4','lf5') if v != 1 else ('pl0','pl1','pl2','pl3')
    m = np.any([s.disc(*q) for q in L], 0); s.fill(m, r[1]); q = np.any([s.disc(a+2.4,b-1.4,c*.82,d*.8) for a,b,c,d in L], 0) & m; s.fill(q, r[2]); s.fill(m & (s.X < 13+2*np.sin(s.Y*.9)), r[0]); s.fill(m & (s.Y > 26.4), r[0])
    for x,y in ((18,17),(24,20),(21,24),(28,22),(16,22)): 
        if m[y,x]: stamp(s, x, y, ['ll.','lll','.d.'], dict(l=r[3],d=r[1]))
    if v == 2: [stamp(s, x, y, ['rr','dr'], dict(r='rp3',d='rp0')) for x,y in ((17,19),(22,17),(24,23),(15,24))]
    return s.outline().trim()
def stall():
    """the shop counter: teal canopy, four poles, goods in bins"""
    s = Spr(110, 130, 26, 100); P = s.P; U, V = 3.5, 1.5; back, cnt = Spr(110,130,26,100), Spr(110,130,26,100)
    def pole(t, u, v, h): x, y = t.P(u,v); [t.px(x+i, y-j, ('ln3','wl0','wl3')[i]) for j in range(int(h)) for i in range(3)]
    pole(back, 0, .05, 45); pole(back, U-.1, .05, 45)
    k = dict(WOOD, right='wl2', right2='wl1'); R, L = box(cnt, 0,.95,U,V,0,11, k, topgap=.3); u, z = cnt.right(V)
    cnt.fill(R & (np.floor(u*14) % 5 == 0), 'wl0'); cnt.fill(R & (z > 8.5), 'wl3'); cnt.fill(R & (z > 7.5) & (z < 8.5), 'ln3'); cnt.fill(R & (z < 2), 'wl0'); box(cnt, -.1,.88,U+.1,V+.12,10,13, topgap=.32)
    sg = R & (u > .32) & (u < 1.12) & (z > .8) & (z < 9); cnt.fill(sg, 'wh1'); cnt.fill(sg & (u > .37) & (u < 1.07) & (z > 1.6) & (z < 8.2), 'wh2'); x, y = P(.72,V,4.8); stamp(cnt, x-2, y-3, ['..g.','.oo.','.oOo','ooOo','.oo.'], dict(g='pl0',o='or2',O='or5'))
    for i,(kind,n) in enumerate((('pear',[(0,-6),(4,-7),(8,-7),(2,-3),(6,-4)]),('cab',[(0,-5),(5,-6),(1,-2),(6,-3)]),('loaf',[(0,-5),(5,-6),(1,-2),(6,-3)]),('apple',[(0,-5),(4,-6),(8,-6),(2,-2),(6,-3)]))):
        a = .05+i*.87; box(cnt, a,1.0,a+.78,V+.02,13,16, dict(WOOD,right='wl3',right2='wl4'), top=False); t = cnt.mask([P(a+.05,1.04,16),P(a+.73,1.04,16),P(a+.73,V-.02,16),P(a+.05,V-.02,16)]); cnt.fill(t, 'ln2'); x, y = P(a+.05, 1.34, 16); heap(cnt, [(x+p,y+q) for p,q in n], kind)
    fr = Spr(110,130,26,100); pole(fr, 0, V, 41); pole(fr, U-.1, V, 41)
    # canopy: soft-cornered cloth, sagging between poles, scalloped hem
    zc = lambda S,T: 53-6*T-2.0*np.sin(np.pi*S)*np.sin(np.pi*T)
    def F(S,T): u = -.28+S*(U+.56); v = -.2+T*(V+.36); k = .9*(np.maximum(0,.12-S)/.12+np.maximum(0,S-.88)/.12)**2; return P(u, v, zc(S,T)-k*2)
    S, T, m = fr.splat(F, 900, 500); st = (np.floor(S*7+.03*np.sin(T*7)).astype(int) % 2 == 1); fr.fill(m, 'te2'); fr.fill(m & st, 'wh1'); fr.fill(m & st & (T+.05*np.sin(S*40) < .55), 'rl4'); fr.fill(m & ~st & (T+.05*np.sin(S*31) > .6), 'te1')
    e = np.zeros_like(m); e[:, :-1] = m[:, :-1] & m[:, 1:] & (st[:, :-1] != st[:, 1:]); fr.fill(e, 'rl2'); grain(fr, m, dict(te2='te1', rl4='rl3', wh1='rl3', te1='te2'), 9)
    hem = {}
    for q in np.linspace(0,1,400): x, y = F(np.array(q),np.array(1.)); hem.setdefault(int(x), int(y))
    prof = [3,4,5,5,5,5,5,4,3]; xs = sorted(hem)
    for i,x in enumerate(xs):
        d = prof[i%9]; q = int(np.clip((i+.5)/len(xs), 0, .999)*7) % 2; [fr.px(x, hem[x]+j, ('rl4' if q else 'te1') if j == 0 else ('rl1' if q else 'te0')) for j in range(d)]; fr.px(x, hem[x]+d, 'ln4')
        if i%9 == 0: fr.px(x, hem[x]+d, 'or4'); fr.px(x, hem[x]+d+1, 'or1')
    left = {}
    for q in np.linspace(0,1,200): x, y = F(np.array(0.),np.array(q)); left.setdefault(int(x), int(y))
    for i,x in enumerate(sorted(left)): d = [4,5,6,6,5][i%5]; [fr.px(x, left[x]+j, 'te0' if j < 3 else 'sk1') for j in range(1,d)]; fr.px(x, left[x]+d, 'ln4')
    return back.outline(), cnt.outline(), fr.outline()
def birds(): s = Spr(32, 14); stamp(s, 0, 1, ['ww..','..ww','...w'], dict(w='wh1')); stamp(s, 9, 0, ['..ww','ww..','w...'], dict(w='wh1')); stamp(s, 20, 5, ['.ww.','w..w'], dict(w='wh0')); return s
def bubble(kind='pear'):
    s = Spr(24, 26, 6, 21); stamp(s, 1, 1, ['..wwwwwwwwwwww..','.wwwwwwwwwwwwww.']+['wwwwwwwwwwwwwwww']*12+['.wwwwwwwwwwwwww.','..wwwwwwwwwwww..','.....www........','.....ww.........','.....w..........'], dict(w='wh2')); 
    for x in range(3,15): s.px(x, 16, 'wh1')
    rows, key = ITEM[kind]; stamp(s, 9-len(rows[0])//2, 8-len(rows)//2+1, rows, key); return s.outline().trim()

def firewood():
    s = Spr(50, 40, 14, 28); P = s.P
    for r in range(3):
        for i in range(4-r):
            u = .2+i*.4+r*.2; x, y = P(u, .8, 3+r*4.6); x0, y0 = P(u, .1, 3+r*4.6)
            for t in np.linspace(0, 1, 16): m = s.disc(x0+(x-x0)*t, y0+(y-y0)*t, 3, 2.9); s.fill(m, 'ws1'); s.fill(m & (s.Y < y0+(y-y0)*t-1), 'ws3' if (i+r)%2 else 'wl1')
            s.fill(s.disc(x, y, 3.1, 3), 'wl0'); s.fill(s.disc(x, y, 2.2, 2.1), 'wl4' if (i+r)%2 else 'wl3'); s.px(x, y, 'wl1'); s.px(x-1, y, 'wl2')
    return s.outline().trim()
def basket(kind='egg'):
    s = Spr(24, 24, 11, 19)
    for j,(a,b) in enumerate(((3,18),(3,18),(4,17),(4,17),(5,16),(6,15))):
        for i in range(a,b+1): q = (i-a)/(b-a); s.px(i, 12+j, ('wl1' if q < .35 else 'wl3') if (i+j*2)%3 else ('wl0' if q < .35 else 'wl1') if j else 'wl5')
    heap(s, [(4,9),(8,8),(12,9),(6,10),(10,10)] if kind == 'egg' else [(3,8),(8,7),(11,9)], kind)
    for a in np.linspace(np.pi, 2*np.pi, 26): s.px(11+6.5*np.cos(a), 10+7*np.sin(a), 'wl1' if np.cos(a) < 0 else 'wl3')
    return s.outline().trim()
