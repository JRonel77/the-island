"""Everything you pick up, cut or make in the first stage: things on the ground, what is left after cutting,
piles you put down, pictures for the bag, and the farmer kneeling and swinging a stone axe."""
import math, numpy as np
from sprite import *; from iso import hsh; import art_farmer as AF, art_wild as W
R = np.random.default_rng
def limb(s, x0, y0, x1, y1, w0, w1, tones, wob=.8, seed=0):
    """a branch: lit from above, darker below"""
    n = int(max(abs(x1-x0), abs(y1-y0))*2)+2
    for i in range(n):
        t = i/(n-1); x, y = x0+(x1-x0)*t, y0+(y1-y0)*t+math.sin(t*5+seed)*wob; w = w0+(w1-w0)*t
        for j in range(max(1, int(round(w)))): s.px(x, y-w/2+j, tones[min(len(tones)-1, int(j/max(w, 1)*len(tones)))])
# ---------- on the ground
BR = ('wl4', 'wl2', 'wl0')
def stick(seed):
    s = Spr(34, 20, 16, 13)
    if seed == 0: limb(s, 5, 14, 27, 8, 2.6, 1.6, BR, .7, 0); limb(s, 14, 11, 18, 5, 1.4, 1, BR, 0); limb(s, 20, 10, 26, 12, 1.4, 1, BR, .3)
    elif seed == 1: limb(s, 6, 8, 28, 14, 2.6, 1.6, BR, .7, 2); limb(s, 17, 10, 23, 6, 1.4, 1, BR, 0); limb(s, 11, 9, 8, 5, 1.2, 1, BR, 0)
    else: limb(s, 5, 12, 25, 11, 2.4, 1.6, BR, .9, 4); limb(s, 8, 15, 27, 7, 2.2, 1.4, BR, .5, 1); limb(s, 21, 9, 24, 5, 1.2, 1, BR, 0)
    s.px(5 if seed != 1 else 6, 14 if seed == 0 else 8 if seed == 1 else 12, 'wl5'); return s.outline().trim()
LEAF = dict(big=['nNN..', 'GnNNn', '.GnNN', '..GnN', '...G.'], mid=['nN..', 'GnNn', '.GnN', '..G.'], top=['nN.', 'GnN', '..n'], low=['gn.', 'gGn', '.gG'])
def nettle(seed):
    """a crowd of leafy stems: broad drooping leaves in pairs, widest in the middle, a small star of young leaves on top"""
    s = Spr(40, 36, 19, 31); K = dict(g='pl0', G='gr0', n='gr2', N='gr3', M='gr4')
    for x, y, h, far in (((9, 3, 14, 1), (25, 3, 15, 1), (17, 2, 21, 0), (12, 0, 15, 0), (23, 0, 17, 0)), ((12, 3, 16, 1), (21, 3, 20, 1), (15, 0, 13, 0), (24, 0, 14, 0)), ((8, 3, 15, 1), (18, 4, 20, 1), (28, 3, 16, 1), (12, 1, 17, 0), (23, 1, 20, 0), (17, 0, 13, 0)))[seed]:
        dark = str.maketrans('NnGM', 'nGgN') if far else {}; b = 31-y
        for j in range(h): s.px(x, b-j, 'pl0' if j % 5 < 3 or far else 'gr0')
        for k, name in enumerate(('low', 'big', 'mid', 'mid', 'top')):
            at = b-(3, 7, 11, 15, 18)[k]
            if at < b-h+2: break
            if at < b-h+5: name = 'top'
            L = [q.translate(dark) for q in LEAF[name]]; w = len(L[0]); turn = (k+x) % 2
            right, left = ascii_spr(L, K, 0, 0), ascii_spr([q[::-1].translate(str.maketrans('Nn', 'nG')) for q in L], K, w-1, 0)
            s.blit(right, x+1, at-1-turn); s.blit(left, x-1, at-2+turn)
            if name == 'big' and not far: s.px(x+(2 if turn else -2), at+3, 'ta2'); s.px(x+(2 if turn else -2), at+4, 'ta2')
        s.blit(ascii_spr([q.translate(dark) for q in ('.M.', 'NMN', 'nNn')], K, 1, 1), x, b-h)
    return s.outline().trim()
def nettle_cut():
    s = Spr(24, 12, 11, 9)
    for x, h in ((4, 3), (7, 4), (10, 2), (13, 4), (16, 3)): [s.px(x, 9-j, 'pl0' if j < h-1 else 'gr3') for j in range(h)]
    for x in (5, 11, 15): s.px(x, 9, 'gr0'); s.px(x+1, 9, 'gr2')
    return s.trim()
ROD = ('or1', 'or0', 'bk0', 'bk0')
def osier(seed):
    """willow cut back every winter: a knotty stool that sends up long straight rods"""
    rng = R(seed+70); s = Spr(44, 42, 22, 36); by = 36; n = 8+seed
    rods = sorted([(i/(n-1)*2-1+rng.uniform(-.06, .06), rng.uniform(20, 29)) for i in range(n)], key=lambda q: -abs(q[0]))
    for a, L in rods:
        c = ROD[0 if a > .35 else 1 if a > -.25 else 2]
        for j in range(int(L*(1-.18*abs(a)))):
            t = j/L; x, y = 22+a*4+a*12*t**1.15, by-3-j; s.px(x, y, c if t > .12 else 'bk0')
            if t > .3 and j % 3 == int(abs(a)*7) % 3: d = 1 if (j//3) % 2 else -1; s.px(x+d, y, 'gr0' if d > 0 else 'pl0'); s.px(x+2*d, y-1, 'gr2' if d > 0 else 'gr0'); s.px(x+2*d, y-2, 'gr3' if d > 0 else 'gr0')
        s.px(22+a*4+a*12, by-3-int(L*(1-.18*abs(a))), 'gr3')
    stool(s, by); return s.outline().trim()
def stool(s, by):
    for x, y, r in ((18, by-2, 3), (26, by-2, 3), (22, by-2.4, 3.6)): s.fill(s.disc(x, y, r, 2.6), 'bk0')
    for x, y in ((18, by-4), (22, by-5), (23, by-5), (26, by-4), (27, by-4)): s.px(x, y, 'bk2')
    for x in (17, 21, 25): s.px(x, by-1, 'ln3')
def osier_cut():
    s = Spr(44, 42, 22, 36)
    for x, h in ((16, 3), (18, 5), (20, 4), (22, 6), (24, 4), (26, 5), (28, 3)): [s.px(x, 33-j, 'or0' if j < h-1 else 'wl5') for j in range(h)]
    stool(s, 36); return s.outline().trim()
def pebble(s, x, y, a, b, k=0):
    """one stone rounded by the river: grey, lit from the upper right"""
    m = s.disc(x, y, a, b); s.fill(m, 'sk1'); s.fill(m & ((s.X-x)/a*.55-(s.Y-y)/b < -.35), 'sk0'); s.fill(m & ((s.X-x)/a*.6-(s.Y-y)/b > .55), 'sk2')
    if k: s.fill(m & ((s.X-x)/a*.6-(s.Y-y)/b > .92), 'wh0')
def cobble(seed):
    s = Spr(28, 18, 13, 13)
    for q in (((12, 10, 5.2, 3.8, 1),), ((8.5, 9.5, 4.2, 3.2, 0), (16, 11, 4.6, 3.4, 1)), ((11, 7.5, 3.6, 2.8, 0), (7.5, 11, 3.8, 3, 1), (15.5, 10.8, 5, 3.6, 1)))[seed]: pebble(s, *q)
    return s.outline().trim()
def shell(seed):
    if seed == 0: return W.A(['..wWWWw..', '.wWpWpWW.', 'wWpWWpWWw', 'cWpWWpWWc', '.cWpWpWc.', '..cwWwc..', '...cwc...'], 4, w='wh2', W='wh3', p='rp5', c='wh0')
    if seed == 1: return W.A(['...wWWw...', '.wWWWWWWw.', 'wWWwwWWWWw', 'cwWWWwwWWc', '.ccwwwwcc.'], 5, w='wh1', W='wh3', c='sk2')
    return W.A(['..wWw.......', '.wWpWw..wW..', 'wWpWpWw.WpWw', 'cWpWpWc.cWWc', '.cwWwc...cc.'], 6, w='wh2', W='wh3', p='rp5', c='wh0')
# ---------- what is left after cutting
def stump(bark, cut, r=8, h=7, shoots=0):
    s = Spr(34, 40, 17, 33); by = 32; a, b, c, d = bark; body = s.disc(17, by-1, r+.6, r*.46)|((np.abs(s.X-17) < r) & (s.Y > by-h-1) & (s.Y < by)); s.fill(body, b); s.fill(body & (s.X > 17+r*.2), c); s.fill(body & (s.X > 17+r*.62), d); s.fill(body & (np.sin(s.X*2.1+.6) > .72), a); s.fill(body & (s.X < 17-r*.7), a)
    ty = by-h-1; s.fill(s.disc(17, ty, r, r*.48), cut[1]); s.fill(s.disc(17, ty, r-1.6, r*.48-1), cut[0]); s.fill(s.disc(17.4, ty, r*.5, r*.24), cut[1]); s.fill(s.disc(17.4, ty, r*.22, r*.12), cut[2])
    s.path([(17-r*.5, ty-1), (17-r*.1, ty)], cut[2]); s.path([(17+r*.3, ty+1), (17+r*.6, ty)], cut[2])                       # a stone axe chews, it leaves no clean cut
    for x, y in ((17-r-1, by+1), (17-r*.3, by+2.4), (17+r, by+1)): s.px(x, y, b); s.px(x+1, y, a)
    if shoots:
        for x, L in ((17-r+1, 11), (17-r+4, 15), (17, 9), (17+r-4, 16), (17+r-1, 12)):
            for j in range(L): s.px(x+(x-17)*j*.022, ty+2-j, 'pl1' if j < 4 else 'lf1')
            for j in range(3, L+1, 3): X = x+(x-17)*j*.022; s.px(X-1, ty+2-j, 'lf0'); s.px(X-2, ty+1-j, 'lf1'); s.px(X+1, ty+2-j, 'lf4'); s.px(X+2, ty+1-j, 'lf5')
    return s.outline().trim()
OAKB, PINEB = ('ws0', 'ws2', 'ws4', 'ws5'), ('ln3', 'bk0', 'bk1', 'bk2'); CUT = ('wl5', 'wl4', 'wl2')
def bamboo_cut():
    s = Spr(34, 24, 16, 19)
    for x, y, h in ((8, 14, 5), (14, 12, 7), (20, 13, 5), (11, 18, 6), (17, 19, 7), (23, 17, 5)):
        for j in range(h): s.px(x, y-j, 'pl1'); s.px(x+1, y-j, 'pl2'); s.px(x+2, y-j, 'pl3')
        s.px(x, y-h, 'gr4'); s.px(x+1, y-h, 'ln4'); s.px(x+2, y-h, 'gr5'); s.px(x, y-2, 'lf0'); s.px(x+1, y-2, 'lf0'); s.px(x+2, y-2, 'pl1')
    return s.outline().trim()
# ---------- piles you put down
def roll(s, v, z, r, tones, end, L=.62, nodes=False, seed=0):
    """a log that lies along the right-hand axis: you see its side and its cut left end"""
    (x0, y0), (x1, y1) = s.P(-L, v, z+r), s.P(L, v, z+r)
    for x in range(int(x0), int(x1)+1):
        y = y0+(x-x0)*(y1-y0)/(x1-x0)
        for j in range(int(-r-1), int(r+2)):
            Y = int(np.floor(y+j)); q = (Y+.5-y)/r
            if abs(q) > 1.05: continue
            k = 0 if q < -.62 else 1 if q < -.15 else 2 if q < .4 else 3; c = tones[k]
            if nodes and int(x-x0+seed*5) % 11 == 0: c = tones[3]
            elif not nodes and hsh(x//3, j+9, seed) % 7 == 0: c = tones[min(3, k+1)]
            s.px(x, Y, c)
    m = s.disc(x0, y0, r*.72, r+.2); s.fill(m, end[1]); 
    if r > 2: s.fill(s.disc(x0, y0, r*.72-1, r-.9), end[0]); s.px(x0-.3, y0, end[2]); s.px(x0-.3, y0-1, end[2])
    else: s.px(x0, y0, end[2])
def pile(n, r, tones, end, nodes=False, per=1):
    rows = {1: [1], 2: [2], 3: [2, 1], 4: [3, 1], 5: [3, 2], 6: [3, 2, 1]}[n]; s = Spr(70, 52, 34, 36); step = (2*r+1)/13.6
    for lv, k in enumerate(rows):
        for i in range(k):
            t = Spr(s.w, s.h, s.ox, s.oy); roll(t, (i-(k-1)/2)*step, lv*(r*1.62), r, tones, end, .62, nodes, lv*5+i); t.outline(); q = t.a >= 0; s.a[q] = t.a[q]
    return s.trim()
LOGS = dict(pine_log=(3.4, ('bk2', 'bk1', 'bk0', 'ln3'), CUT), oak_log=(3.4, ('ws5', 'ws4', 'ws2', 'ws0'), CUT), bamboo=(1.7, ('gr3', 'pl3', 'pl2', 'pl1'), ('gr5', 'gr4', 'ln4')))
def bundle(tones, seed, tie='wh1', tip=None):
    """cut stalks laid together and tied round the middle"""
    s = Spr(40, 24, 19, 17); rng = R(seed)
    for i in range(9):
        o = (i-4)*.75; a, b = rng.uniform(-2, 1), rng.uniform(-1, 3)
        for x in np.arange(5+a, 33+b, .5):
            f = abs(x-18)/15; s.px(x, 16-(x-5)*.28+o*(.62+f*.6), tones[(i+int(x)//7) % len(tones)] if i < 6 else tones[-1])
        if tip: s.px(33+b, 16-(28+b)*.28+o*1.1, tip); s.px(34+b, 16-(29+b)*.28+o*1.1, tip)
    for j in range(-3, 4): s.px(18, 12.4+j, tie); s.px(19, 12.1+j, 'rl2')
    return s.outline().trim()
def heap(kind):
    s = Spr(42, 28, 20, 20)
    if kind == 'cobble': [pebble(s, *q) for q in ((13, 13, 4.4, 3.4, 0), (25, 12.5, 4.6, 3.4, 1), (19, 9.5, 4.8, 3.6, 1), (9, 17, 4.6, 3.4, 0), (18.5, 17, 5, 3.8, 1), (28, 17, 4.8, 3.6, 1))]; return s.outline().trim()
    for x0, y0, x1, y1, k in ((8, 12, 32, 9, 0), (7, 19, 31, 10, 1), (9, 10, 33, 17, 2), (6, 16, 30, 15, 3), (11, 20, 34, 13, 4)):
        t = Spr(s.w, s.h, s.ox, s.oy); limb(t, x0, y0, x1, y1, 2.4, 1.6, BR, .6, k); t.outline(); q = t.a >= 0; s.a[q] = t.a[q]
    return s.trim()
def ground():
    P = {}
    for i in range(3): P['stick%d' % i] = stick(i); P['nettle%d' % i] = nettle(i); P['cobble%d' % i] = cobble(i); P['shell%d' % i] = shell(i)
    for i in range(2): P['osier%d' % i] = osier(i)
    P.update(c_nettle=nettle_cut(), c_osier=osier_cut(), c_pine=stump(PINEB, CUT, 7, 6), c_oak=stump(OAKB, CUT, 9, 7), c_oak_shoots=stump(OAKB, CUT, 9, 7, 1), c_bamboo=bamboo_cut())
    for k, (r, t, e) in LOGS.items():
        for n in range(1, 7): P['d_%s%d' % (k, n)] = pile(n, r, t, e, k == 'bamboo')
    P.update(d_ramie=bundle(('gr2', 'gr0', 'pl2', 'pl0'), 3, tip='gr3'), d_willow=bundle(('rp3', 'or1', 'or0', 'bk0'), 5, tip='gr2'), d_stick=heap('stick'), d_cobble=heap('cobble')); return P
# ---------- pictures for the bag, 12 x 12 or less
def icons():
    g = dict(s='sk0', S='sk1', T='sk2', w='wh0', W='wh3', V='wh2', v='wh1', h='wl4', H='wl2', d='wl0', l='wl5', k='ln3', K='ln0', g='pl0', G='gr0', n='gr2', N='gr4', r='bk0', R='bk2', q='or1', Q='rp3', a='ws1', A='ws3', B='ws5', c='rl2', C='rl4', x='rl0', p='rp5', y='pl1', Y='pl3', m='pl2', o='ta2', t='ta1', b='rs3')
    I = dict(
     stick=['.........hh.', '....h...hH..', '....hH.hH...', '.....hhH....', '....hHH.hh..', '...hHdhhH...', '..hHd.......', '.hHd........', 'lHd.........'],
     ramie=['...N..N.....', '..nNn.nN.N..', '..GnN.Gn.nN.', '.gGn.gnN.Gn.', '..gGn.Gn.g..', '...gG.g.nG..', '...vVVVv....', '...cvvvc....', '..gg.g.gg...', '..g..g..g...'],
     willow=['q..Q.q..Q...', '.q.Q.q.Q....', '.q.Q.q.Q.Q..', '..qQ.qQ.Q...', '..qQqqQQ....', '...vVVV.....', '...cvvv.....', '..rqqQQ.....', '..rq.qQQ....', '.rq..q.Q....', '.r...r..Q...'],
     cobble=['...STTT...', '..SSTTTT..', '.sSSSTTWT.', 'sSSSSSTTTT', 'sSSSSSSTTT', 'ssSSSSSSTS', '.sssSSSSS.', '..ssssss..'],
     shells=['...wVVw...', '..VWpWWV..', '.VWpWWpWV.', 'VWpWWWpWWV', 'wWpWWpWWVw', '.wVpWpWVw.', '..wVVVVw..', '...wwww...'],
     driftwood=['.......C....', '...C..Cc.CC.', '....Cc.CCc..', '.CCCCCCCcx..', 'CCcccccxx...', 'cxxxxxb.....', '.bbb........'],
     pine_log=['......RRRR..', '...RRRRrrrr.', '.hhRrrrRrrrr', 'hllhrrrrrrkk', 'hlHlhrrkkk..', 'hllhkkk.....', '.hh.........'],
     oak_log=['......BBBB..', '...BBBBAAAA.', '.hhBAAABAAAa', 'hllhAAAAAaaa', 'hlHlhAAaaa..', 'hllhaaa.....', '.hh.........'],
     bamboo=['.........NY.', '........Nmy.', '.......Yy...', '......Nm..NY', '.....Nmy.Nm.', '....gg..gg..', '...Nm..Nm...', '..Nm..Nmy...', '.gg..gg.....', 'Nm..Nm......'],
     cord=['..vVVVVv....', '.vVcccVVv...', 'vVcvVVvcVv..', 'vVcV..VcVv..', 'cVcvVVvcVc..', '.cVcccVVc...', '..cVVVVcvv..', '...cccc..Vv.', '..........V.'],
     axehead=['...TTTT...', '..STTTTTT.', '.sSSTTTTTW', 'ssSSSSTTTW', 'sSSSSSSTTW', 'ssSSSSSSTW', '.ssSSSSSS.', '..ssss....'],
     blade=['.......TW.', '......STW.', '.....STW..', '....SSTW..', '...sSTW...', '...sSW....', '..vVv.....', '..Vcv.....', '.hHv......', 'hHd.......', 'Hd........'],
     stone_axe=['..TTT.....', '.STTTThl..', 'sSSTTVvHT.', 'sSSSSvVcTT', 'ssSSSVvcST', '.sss.hHds.', '.....hH...', '....hHd...', '....hH....', '...hHd....', '...hH.....', '...Hd.....'],
     basket=['...hhhh...', '..h....h..', '.h......H.', 'lhlhlhlhlH', 'HlHlHlHlHd', 'hHhHhHhHhd', '.HlHlHlHd.', '.hHhHhHhd.', '..dddddd..'],
     hand=['...VpV....', '..VpVpVV..', '..VpVpVpV.', '..VpVpVpV.', 'pV.pppppp.', 'Vppppppppp', '.Vpppppp..', '..Vpppp...', '...cccc...'])
    out = {'i_'+k: ascii_spr(r, g, 0, 0).outline().trim() for k, r in I.items()}
    for q in out.values(): q.ox = q.oy = 0
    return out
# ---------- the farmer at work
K = dict(d='sk0', s='sk1', S='sk2', W='wh0', c='wh1', b='rl1', h='wl4', m='wl2')
SAXE = dict(back=(['..dsS...', '.ddsSS..', '.dsscSW.', '..dbcS..', '...bc...', '..hm....', '...hm...', '...hm...', '....hm..', '....hm..', '.....hm.', '.....hm.', '......hm'], 7, 12),
            up=(['...dsS.', '..ddsSW', '..dscSW', '..bcsS.', '..bc...', '..hm...', '.hm....', '.hm....', '.hm....', 'hm.....', 'hm.....', 'hm.....'], 0, 11),
            mid=(['......bds...', '......bcssS.', '.....hmcssSW', '....hm..sSSW', '...hm....SW.', '..hm........', '.hm.........', 'hm..........'], 0, 7),
            fwd=(['.........dds.', 'hhh.....bcssS', 'mmmhhhhhcbssS', '...mmmmmbcsSS', '.........sSSW', '..........SW.'], 0, 2))
def farmer():
    out = {}
    for face, back, flip in (('se', 0, 0), ('sw', 0, 1), ('ne', 1, 0), ('nw', 1, 1)):
        for i, (d, sw, h, bb) in enumerate((('back', (1, 8), (2, 8), 1), ('up', (8, 7), (9, 7), 1), ('fwd', (12, 15-2*back), (13, 15-2*back), 0), ('mid', (11, 11-back), (12, 11-back), 0))): out['f_%s_sax%d' % (face, i)] = AF.pose(back, flip, AF_tool(d), None, bb, h, swing=sw, legs=((-1, 0, 0), (1, 0, 0)))
        for i, hands in enumerate(((11, 19), (9, 17))): out['f_%s_kneel%d' % (face, i)] = kneel(back, flip, hands)
    return out
def kneel(back, flip, hands):
    """down on one knee, bent over what lies on the ground"""
    g = AF.figure(back, -6, swing=None if back else hands, arms=((1, 0), (2, 1)), look=2, legs=((0, 0, 0), (0, 0, 0))); X, Y = AF.BX, AF.BY
    for y in range(Y+24, AF.CH): g.g[y] = ['.']*AF.CW
    g.put(['bbbbaaaabbb.', 'obbb.bbbbbb.', 'ooo..ooooo..'] if not back else ['.bbaaaaaabb.', 'obbb.bbbbbo.', 'ooo...ooooo.'], X, Y+23)
    if not back: g.limb(X+9, Y+20, X+hands[0]+1, Y+6+hands[1]-3, 't', 's'); g.limb(X+2, Y+20, X+hands[0]-1, Y+6+hands[1]-3, 't', 's')
    s = Spr(72, 72, 36, 56); s.blit(AF.paint(g, flip).outline(), 36, 56); return s.trim()
def AF_tool(d): return SAXE[d]
def everything(): P = ground(); P.update(icons()); P.update(farmer()); return P
if __name__ == '__main__':
    import sys; P = everything(); G_ = [n for n in P if not n.startswith(('i_', 'f_'))]; s = Spr(330, 250); s.a[:] = C['gr4']; s.a[:26] = C['rl4']; x, y, rh = 4, 4, 0
    order = [n for n in G_ if n.startswith(('cobble', 'shell'))]+[n for n in G_ if not n.startswith(('cobble', 'shell'))]+[n for n in P if n.startswith('i_')]+[n for n in P if n.startswith('f_')]
    for n in order:
        q = P[n]
        if x+q.w > s.w-4 or n in ('stick0', 'i_stick', 'f_se_sax0'): x = 4; y += rh+4; rh = 0
        s.blit(q, x+q.ox, y+q.oy); x += q.w+4; rh = max(rh, q.h)
    print(len(P), y+rh); pix.write(sys.argv[1], pix.up(RGB[s.a[:min(250, y+rh+4)]], 4))
