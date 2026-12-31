"""Plants the island: every tree, bush, rock and landmark, placed by the plant cover, soil and rock of its tile."""
import math, numpy as np
from sprite import *; import island_ground as G, art_island as I, art_landmarks as M, art_wild as W, art_gather as AG
from ground import noise
K = G.K
# plant cover: (chance a spot is used, space between, [(sprite family, how many versions, weight)])
COVER = {1: (.62, 1.75, [('pine', 5, 1.)]), 2: (.95, .52, [('reed', 3, 1.)]), 3: (.60, 1.95, [('willow', 3, .5), ('alder', 3, .5)]), 4: (.92, .92, [('bamboo', 5, 1.)]), 5: (.85, 1.55, [('vine', 6, .84), ('oak', 6, .16)]), 6: (.90, 1.42, [('cedar', 5, .72), ('fir', 3, .28)]), 7: (.66, 2.05, [('oak', 6, .60), ('chestnut', 4, .40)]), 8: (.82, 1.62, [('beech', 4, .9), ('fir', 3, .1)]), 9: (.46, 1.60, [('mulberry', 4, .42), ('scrub', 4, .58)]), 10: (.13, 1.9, [('scrub', 4, .7), ('alder', 3, .3)]), 11: (0, 2, []), 12: (.70, 1.55, [('camellia', 4, .76), ('oak', 6, .24)]), 13: (.05, 3.4, [('oak', 6, .6), ('chestnut', 4, .4)])}
UNDER = {1: [('grass', 5, .5), ('shrub', 4, .2)], 2: [('grass', 5, .3)], 3: [('fern', 3, .4), ('shrub', 4, .3), ('grass', 5, .4)], 4: [('fern', 3, .3), ('grass', 5, .2)], 5: [('fern', 3, .6), ('shrub', 4, .2)], 6: [('fern', 3, .8), ('fallen', 2, .05)], 7: [('fern', 3, .35), ('shrub', 4, .3), ('grass', 5, .3), ('fallen', 2, .05)], 8: [('fern', 3, .35), ('fallen', 2, .06), ('grass', 5, .3)], 9: [('grass', 5, .5), ('scrub', 4, .3)], 10: [('grass', 5, .9), ('scrub', 4, .1)], 11: [], 12: [('shrub', 4, .5), ('grass', 5, .4), ('flower', 5, .2)], 13: [('flower', 5, .7), ('grass', 5, .9), ('shrub', 4, .08)]}
SOLID = dict(pine=.24, willow=.26, alder=.2, bamboo=.34, vine=.3, oak=.28, chestnut=.27, cedar=.27, fir=.24, beech=.24, mulberry=.24, camellia=.22, giant=.85, windpine=.26, greatoak=.62, stump=.3, fallen=.5)
ROCKS = {0: .22, 1: .34, 2: .52, 3: .30}
TALL = {'pine', 'willow', 'alder', 'bamboo', 'vine', 'oak', 'chestnut', 'cedar', 'fir', 'beech', 'camellia', 'mulberry', 'giant', 'greatoak', 'windpine'}
def fam(n): return n.rstrip('0123456789')
class Grid:
    """remembers what stands where, so nothing grows into its neighbour"""
    def __init__(s): s.c = {}
    def free(s, u, v, r):
        for i in range(int(u-3), int(u+3)+1):
            for j in range(int(v-3), int(v+3)+1):
                for a, b, q in s.c.get((i, j), ()):
                    if (a-u)**2+(b-v)**2 < max(r, q)**2: return False
        return True
    def add(s, u, v, r): s.c.setdefault((int(u), int(v)), []).append((u, v, r))
def plant(seed=5):
    F = G.F or G.fields(); L, PL = F['L'], F['PL']; rng = np.random.default_rng(seed); out = []; big, small = Grid(), Grid(); one = lambda n, u, v: float(G.at(n, np.array([u]), np.array([v]))[0]); wet = lambda u, v: one('river', u, v) or one('stream', u, v) or not one('LAND', u, v)
    def level(u, v, r, slope=4.2):
        # on the volcano's slopes ground may lean a little, but nothing grows on the face of a wall
        z = one('Z', u, v); lean = 2.5 if one('W', u, v) < .04 else slope; return not one('FACE', u, v) and all(abs(one('Z', u+a*r, v+b*r)-z) < lean and not one('FACE', u+a*r, v+b*r) and not wet(u+a*r, v+b*r) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, -.7)))
    ring = [(math.cos(t)*k, math.sin(t)*k) for k in (.5, .75, 1.) for t in np.arange(0, 6.28, .4)]
    def apart(u, v, r):
        """room for your feet between a trunk or boulder and a rock wall, so no corner can trap you"""
        d = r+.12+.4; return one('W', u, v) < .04 or not any(one('FACE', u+a*d, v+b*d) for a, b in ring)
    def put(n, u, v, r=None, solid=None): f = fam(n); out.append((n, u, v, one('Z', u, v), SOLID.get(f, 0) if solid is None else solid)); r and big.add(u, v, r)
    def shown(u, v, up=8):
        """is it in sight, or does land that lies in front hide it? straight down the screen is 12 west for every 14 south"""
        t = np.linspace(.02, .6, 30); return bool(np.all(G.at('Z', u-12*t, v+14*t)-one('Z', u, v) < 208*t+up))
    ROOM = dict(mine=(38, 50), batcave=(38, 44), wreck=(46, 40), warm=(24, 30), reefrock=(28, 34), cliffrock=(30, 40), giant=(18, 120), windpine=(18, 40), greatoak=(24, 60), glass=(12, 26)); STAND = {}; taken = []
    def blocks(n, u, v):
        """would this landmark stand in front of a place where you arrive, or on top of another one?"""
        w, h = ROOM.get(fam(n), (8, 10)); x, f = 14*u+12*v, 8*(v-u); z = one('Z', u, v)
        return any(math.hypot(a-u, b-v) < .85 for a, b in taken) or any(8*(b-a) < f+2 and abs(14*a+12*b-x) < w+7 and -h < (8*(b-a)-one('Z', a, b))-(f-z) < 26 for a, b in STAND.values())
    def near(k, du, dv, r=.5, trail=False, n=None):
        """closest level ground in plain sight to a wished spot beside a place"""
        x, y = PL[k][0]+.5+du, PL[k][1]+.5+dv; best = None
        for a in np.linspace(0, 6.5, 24):
            for t in np.linspace(0, 6.28, 14 if a < 3 else 26):
                u, v = x+a*math.cos(t), y+a*math.sin(t)
                if level(u, v, r, 9 if trail else 4.2) and (trail or one('DT', u, v) > min(r+.15, .55)) and shown(u, v, 11 if trail and one('W', u, v) > .04 else 8) and not (n and blocks(n, u, v)): return u, v
        return x, y
    STAND.update({k: (PL[k][0]+.5, PL[k][1]+.5) if k == 'bridge' else near(k, 0, 0, .3, True) for k in PL})           # where you arrive
    # landmarks first; everything else keeps its distance
    def mark(n, k, du, dv, r, solid, foot=.5): u, v = near(k, du, dv, foot, n=n); taken.append((u, v)); put(n, u, v, r, solid); return u, v
    MARK = dict(mine=mark('mine', 'mine', .6, -2.2, 2.7, 1.7, .9), cave=mark('batcave', 'flint', -3.4, 1.0, 2.7, 1.6, .9), wreck=mark('wreck', 'flint', G.COVES['flint'][0]-.5, G.COVES['flint'][1]-.3, 3.0, 1.1, .5))
    mark('warm', 'hot', .2, -2.0, 1.8, 1.0); mark('greatoak', 'oak', .3, -1.2, 2.6, .62); mark('reefrock', 'lime', .4, -1.8, 2.1, 1.2); mark('cliffrock', 'cliffs', 1.8, 3.2, 2.2, 1.3)
    for i, (a, b) in enumerate(((-1.4, -1.2), (1.5, -.6), (.2, -2.4), (-2.6, .8), (2.6, 1.6))): mark('glass%d' % (i % 3), 'obsidian', a, b, .9, .45)
    for i, (a, b) in enumerate(((-1.3, -.6), (1.2, .5), (.4, -1.7), (-.6, 1.6))): mark('vent%d' % (i % 2), 'sulphur', a, b, .9, 0)
    for i, (a, b) in enumerate(((-1.8, -1.6), (2.2, -1.0), (.3, -3.6), (-3.8, .8), (3.2, 2.0), (-1.0, 3.6))): mark('giant%d' % (i % 2), 'giants', a, b, 2.4, .85, .7)
    for i, (a, b) in enumerate(((-1.6, -1.2), (1.4, -1.0), (.2, 2.0), (2.8, 1.2), (-2.8, 1.4), (-.4, -3.0))): mark('windpine%d' % (i % 3), 'wind', a, b, 1.8, .26)
    for i, (a, b) in enumerate(((.9, .2), (-.6, .7), (1.8, -.7), (-1.9, .4))): mark('nest', 'cliffs', a, b, .7, 0, .3)
    b = PL['base']; clear = lambda u, v: math.hypot(u-b[0]-.5, v-b[1]-.5) < 3.4 or any(math.hypot(u-PL[k][0]-.5, v-PL[k][1]-.5) < r for k, r in (('mine', 1.8), ('flint', 2.0), ('hot', 2.4), ('saltpan', 3), ('sulphur', 3), ('clay', 1.7), ('whiteclay', 2.4), ('tin', 1.8), ('ash', 2.8), ('obsidian', 1.6), ('meadow', 3), ('lime', 1.6), ('bridge', 1.5), ('oak', 1.6), ('giants', 1.2), ('wind', 1.2)))
    def hides(u, v, h):
        """would this crown cover a trail behind it?"""
        for q in range(12, h, 9):
            for x in (-12, 0, 12):
                a, c = u+(8*x-12*q)/208*0+(8*x+12*-q*-1)/208, v+(8*x-14*q)/208
                if one('DT', a, c) < .40: return True
        return False
    # what must stay in sight, as boxes on the screen: x, flat height, land height, half width, height
    sight = lambda u, v, w, t: (14*u+12*v, 8*(v-u), one('Z', u, v), w, t); wide = dict(mine=(38, 34), batcave=(38, 34), wreck=(46, 28), warm=(24, 22), reefrock=(26, 24), cliffrock=(26, 24), glass=(12, 16), vent=(12, 10), nest=(8, 8), giant=(9, 24), greatoak=(10, 24))
    seen = [sight(*STAND[k], 20, 30) for k in PL]+[sight(u, v, *wide[fam(n)]) for n, u, v, z, s_ in out if fam(n) in wide]
    def covers(u, v, h):
        """would it stand in front of a landmark? heights count: a bush on a ledge hides what stands below it"""
        x, f, z, _, _ = sight(u, v, 0, 0); w = 22 if h > 30 else 12
        return any(b < f+2 and abs(a-x) < w+hw and -h < (b-k)-(f-z) < t for a, b, k, hw, t in seen)
    g = .60; c = [(a, b_) for a in np.arange(0, G.TW, g) for b_ in np.arange(0, G.TH_, g)]; rng.shuffle(c); c = np.array(c); c += rng.random(c.shape)*g; ok = G.at('LAND', c[:, 0], c[:, 1]); c = c[ok]; P = L['plants'][c[:, 1].astype(int), c[:, 0].astype(int)]; KD = G.surface(c[:, 0], c[:, 1]); dens = noise(c[:, 0], c[:, 1], 4.2, 401); fine = noise(c[:, 0], c[:, 1], 1.4, 402); DT = G.at('DT', c[:, 0], c[:, 1]); DS = G.at('dsea', c[:, 0], c[:, 1]); SL = L['slope']; r1 = rng.random(len(c)); r2 = rng.random(len(c)); r3 = rng.random(len(c))
    def choose(tab, x):
        t = sum(q[2] for q in tab); x *= t
        for n, k, w in tab:
            if x < w: return '%s%d' % (n, int(x/w*k*7.3) % k)
            x -= w
        return None
    HIGH = dict(cedar=100, fir=74, oak=52, chestnut=62, beech=66, pine=58, willow=54, bamboo=70, vine=48, alder=46, camellia=36, mulberry=42)
    sandy = [K[k] for k in ('sand', 'wsand', 'bsand')]; bare = [K[k] for k in ('clay', 'wclay', 'salt', 'pool', 'gravel', 'dirt', 'sulph')]
    for i, (u, v) in enumerate(c):
        p = int(P[i]); 
        if p == 0 or KD[i] in bare or DT[i] < .62 or KD[i] in sandy or clear(u, v): continue
        pr, sp, tab = COVER[p]; q = pr*(1.35 if dens[i] > .46 else .55 if dens[i] > .34 else .16)
        if p in (2, 4): q = pr*(1 if fine[i] > .36 else .25)
        if not tab or r1[i] > q*(.12 if one('FLOW', u, v) > .5 else 1): continue
        n = choose(tab, r2[i]); f = fam(n); sp *= .86+.3*r3[i]
        if not big.free(u, v, sp) or not level(u, v, .30 if f in TALL else .22): continue
        if f in HIGH and (hides(u, v, HIGH[f]) and r3[i] > .06 ) or covers(u, v, HIGH.get(f, 18)): continue
        if apart(u, v, SOLID.get(f, 0)): put(n, u, v, sp)
    m = np.argwhere(L['plants'] == 2)                       # the marsh stands thick with reeds
    for y, x in np.repeat(m, 9, 0):
        u, v = x+rng.random(), y+rng.random()
        if one('DT', u, v) > .5 and small.free(u, v, .36) and level(u, v, .15) and int(G.surface(np.array([u]), np.array([v]))[0]) != K['pool']: small.add(u, v, .36); put('reed%d' % rng.integers(3), u, v)
    for i, (u, v) in enumerate(c):                          # rocks break the way their mountain does
        p = int(P[i]); y, x = int(v), int(u); rk = int(L['rock'][y, x]); steep = SL[y, x]
        if KD[i] in bare or KD[i] in sandy and r1[i] > .05 or DT[i] < .72 or clear(u, v): continue
        q = .20 if p == 11 else .055+.10*min(steep, .8) if p in (9, 10) else .012+.05*min(steep, .8)
        if r2[i] > q or (one('CAP', u, v) > .25 or one('BACK', u, v) > .3) and r3[i] > .12: continue           # boulders keep off the ridges, so their edge stays clear
        k = int(r3[i]**1.7*4); kind = {1: 'lava', 2: 'reef'}.get(rk, 'granite')
        if big.free(u, v, .75) and level(u, v, .28) and not covers(u, v, 18) and apart(u, v, ROCKS[(0, 3, 1, 2)[k]]): put('%s%d' % (kind, (0, 3, 1, 2)[k]), u, v, .8, ROCKS[(0, 3, 1, 2)[k]])
    logs = []
    for i, (u, v) in enumerate(c[::-1]):                    # what grows between
        j = len(c)-1-i; p = int(P[j])
        if DT[j] < .42 or KD[j] in bare: continue
        if KD[j] in sandy:
            if r1[j] < .018 and DS[j] < 1.5 and DS[j] > .5 and small.free(u, v, 2) and big.free(u, v, 3.2) and level(u, v, .35): put('drift%d' % (r2[j] < .5), u, v, 1.4)
            continue
        if r1[j] > .30 or not UNDER.get(p) or not small.free(u, v, .55) or not big.free(u, v, .34) or (clear(u, v) and r2[j] > .3) or not level(u, v, .16): continue
        n = choose(UNDER[p], r2[j])
        if fam(n) == 'fallen':
            if not (big.free(u, v, 1.3) and level(u, v, .6)) or any(math.hypot(u-a, v-b_) < 9 for a, b_ in logs): continue
            logs.append((u, v))
        small.add(u, v, .55); put(n, u, v)
    # on flat land the water's edge is where things grow thick
    DW = G.at('DW', c[:, 0], c[:, 1]); wild = [('grass', 5, .42), ('fern', 3, .26), ('flower', 5, .22), ('shrub', 4, .10)]
    for i, (u, v) in enumerate(c):
        if not .18 < DW[i] < .85 or DS[i] < 1.2 or DT[i] < .5 or KD[i] in bare or KD[i] in sandy or r3[i] > .55 or clear(u, v) and r1[i] > .5 or not small.free(u, v, .5) or not big.free(u, v, .34) or not level(u, v, .14): continue
        small.add(u, v, .5); put(choose(wild, r2[i]), u, v)
    gather(out, c, KD, DT, DS, DW, P, small, level, covers, one, PL, sandy, bare, HIGH)
    return out, MARK, STAND
def gather(out, c, KD, DT, DS, DW, P, small, level, covers, one, PL, sandy, bare, HIGH):
    """what you pick up in the first stage. It comes last and rolls its own dice, so nothing planted before it moves"""
    rng = np.random.default_rng(905); r = rng.random((len(c), 3)); foot, lie, same = Grid(), Grid(), {}; ROOM = dict(drift=1.35, osier=1.15, nettle=.8, stick=.9, cobble=.75, shell=.75); b = PL['base']; tall = {}
    for n, u, v, z, s in out:
        if s: foot.add(u, v, s+.24)
        if fam(n) in TALL: tall.setdefault((int(u)//4, int(v)//4), []).append((14*u+12*v, 8*(v-u)-z, HIGH.get(fam(n), 90)))
    def hidden(u, v):
        """behind a crown? then you would never find it"""
        x, y = 14*u+12*v, 8*(v-u)-one('Z', u, v); return any(0 < f-y < h-6 and abs(a-x) < 21 for i in range(-2, 3) for j in range(-2, 4) for a, f, h in tall.get((int(u)//4+i, int(v)//4+j), ()))
    def lay(n, k, u, v, gap, h=0, wide=.14):
        """gap: how far to the next one of the same kind; ROOM: how far to anything else that lies about"""
        mine = same.setdefault(n, Grid())
        if math.hypot(u-b[0]-.5, v-b[1]-.5) < 2.4 or not mine.free(u, v, gap) or not lie.free(u, v, ROOM[n]) or not foot.free(u, v, .2) or not small.free(u, v, .3) or not level(u, v, wide) or one('DT', u, v) < .34 or hidden(u, v) or h and covers(u, v, h): return False
        mine.add(u, v, gap); lie.add(u, v, ROOM[n]); out.append(('%s%d' % (n, rng.integers(k)), u, v, one('Z', u, v), 0)); return True
    WL = G.at('river', c[:, 0], c[:, 1]) | G.at('stream', c[:, 0], c[:, 1]); mouth = [(u, v) for (u, v), w, d in zip(c, WL, DS) if w and d < 3]
    for i, (u, v) in enumerate(c):
        if KD[i] in sandy:                                  # the river rolls stones to its mouth; waves leave shells and wood
            m = min((math.hypot(u-a, v-d) for a, d in mouth), default=99); bay = math.hypot(u-PL['beach'][0]-.5, v-PL['beach'][1]-.5) < 11      # a bay catches what drifts by
            if .5 < DS[i] < 1.8 and r[i, 1] < (.30 if bay else .08) and lay('drift', 2, u, v, 3, 0, .3): continue
            if m < 9 and .3 < DS[i] < 1.9 and r[i, 0] < .70-.05*m: lay('cobble', 3, u, v, 1.1)
            elif .3 < DS[i] < 1.3 and r[i, 0] > (.84 if bay else .93): lay('shell', 3, u, v, 1.5)
        elif KD[i] not in bare and .22 < DW[i] < 1.5 and P[i] != 2 and DS[i] > 1.2:                    # damp banks
            if DW[i] < .95 and r[i, 0] < .30: lay('osier', 2, u, v, 2.8, 26)
            elif r[i, 1] < .60: lay('nettle', 3, u, v, 1.0, 18)
    for n, u, v, z, s in [q for q in out if fam(q[0]) in ('oak', 'willow', 'alder', 'chestnut')]:        # fallen branches lie on the open side of the tree
        for t in rng.uniform(-.6, 2.2, 5):
            if lay('stick', 3, u-math.sin(t)*rng.uniform(.5, 1.5)+.1, v+math.cos(t)*rng.uniform(.6, 1.6), 1.1): break
    shore(out, c, KD, DT, DS, one, PL, sandy, level, foot, lie, small)
    yard(out, KD, PL, sandy, bare, one, level, foot, lie, small)
def shore(out, c, KD, DT, DS, one, PL, sandy, level, foot, lie, small):
    """what low water uncovers on Shell Beach: rock pools with fish and clams under the sand. Last again, with its own dice"""
    rng = np.random.default_rng(906); a, b = PL['beach'][0]+.5, PL['beach'][1]+.5; pools, clams = [], []; c = np.argwhere(np.ones((74, 80)))[:, ::-1]*.3+[a-1, b-9]; c = c+rng.uniform(-.1, .1, c.shape); KD = G.surface(c[:, 0], c[:, 1]); DS = G.at('dsea', c[:, 0], c[:, 1]); DT = G.at('DT', c[:, 0], c[:, 1]); order = rng.permutation(len(c))     # this side of the river only
    for i in order:
        u, v = c[i]
        if KD[i] in sandy and .6 < DS[i] < 1.6 and 1.5 < math.hypot(u-a, v-b) < 22 and DT[i] > .9 and all(math.hypot(u-p, v-q) > 4.6 for p, q in pools) and level(u, v, .5) and foot.free(u, v, .75) and lie.free(u, v, 1.0): pools.append((u, v)); foot.add(u, v, .8); lie.add(u, v, .8); out.append(('pool0', u, v, one('Z', u, v), .72))
        if len(pools) == 4: break
    # a bay catches what drifts by: wood for a hut and stones for a fire on this side of the river too
    for n, k, most, gap, r, d0, d1 in (('drift', 2, 7, 2.2, .8, .5, 2.4), ('cobble', 3, 8, 1.2, .42, .4, 2.4)):
        got = [(u, v) for q, u, v, _, _ in out if fam(q) == n and (not n == 'drift' or u > a-2)]; new = 0
        for i in order:
            u, v = c[i]
            if new == most: break
            if KD[i] in sandy and d0 < DS[i] < d1 and math.hypot(u-a, v-b) < 17 and DT[i] > .34 and all(math.hypot(u-p, v-q) > gap for p, q in got) and all(math.hypot(u-p, v-q) > r for p, q in clams) and level(u, v, .3 if n == 'drift' else .14) and foot.free(u, v, .3) and lie.free(u, v, r): got.append((u, v)); lie.add(u, v, r); new += 1; out.append(('%s%d' % (n, rng.integers(k)), u, v, one('Z', u, v), 0))
    for i in order:
        u, v = c[i]
        if KD[i] in sandy and .25 < DS[i] < 1.3 and math.hypot(u-a, v-b) < 24 and DT[i] > .34 and all(math.hypot(u-p, v-q) > 1.3 for p, q in clams) and level(u, v, .16) and foot.free(u, v, .3) and lie.free(u, v, .4): clams.append((u, v)); out.append(('clam%d' % rng.integers(2), u, v, one('Z', u, v), 0))
        if len(clams) == 14: break
    # nettles stand thick on the damp banks round the first camp, because ten cords hold a hut together
    a, b = PL['base'][0]+.5, PL['base'][1]+.5; e = np.argwhere(np.ones((50, 60)))[:, ::-1]*.5+[a-12, b-14]; e = e+rng.uniform(-.2, .2, e.shape); kd = G.surface(e[:, 0], e[:, 1]); ds, dt, dw = (G.at(q, e[:, 0], e[:, 1]) for q in ('dsea', 'DT', 'DW')); bare = [G.KIND.index(q) for q in ('clay', 'wclay', 'salt', 'pool', 'gravel', 'dirt', 'sulph')]; got = [(u, v) for q, u, v, _, _ in out if fam(q) == 'nettle']; new = 0
    for i in rng.permutation(len(e)):
        u, v = e[i]
        if new == 12: break
        if kd[i] not in sandy+bare and .22 < dw[i] < 1.7 and ds[i] > 1.2 and dt[i] > .4 and math.hypot(u-a, v-b) > 2.4 and all(math.hypot(u-p, v-q) > .85 for p, q in got) and level(u, v, .14) and foot.free(u, v, .2) and lie.free(u, v, .7) and small.free(u, v, .2): got.append((u, v)); lie.add(u, v, .7); new += 1; out.append(('nettle%d' % rng.integers(3), u, v, one('Z', u, v), 0))
def yard(out, KD_, PL, sandy, bare, one, level, foot, lie, small):
    """what the later steps live on: a stand of black pine behind the beach, a shingle bank where the river drops its stones, wild onions, and green stone at the mine. Last again, with its own dice"""
    rng = np.random.default_rng(907); a, b = PL['base'][0]+.5, PL['base'][1]+.5
    def field(u0, u1, v0, v1, d=.4): e = np.array([(u, v) for u in np.arange(u0, u1, d) for v in np.arange(v0, v1, d)])+rng.uniform(-.12, .12, (int(np.ceil((u1-u0)/d-1e-9))*int(np.ceil((v1-v0)/d-1e-9)), 2)); return e, G.surface(e[:, 0], e[:, 1]), {q: G.at(q, e[:, 0], e[:, 1]) for q in ('dsea', 'DT', 'DW')}
    e, kd, f = field(a-2, a+22, b-14, b+10); trees = [(u, v) for q, u, v, _, s in out if s and fam(q) in TALL]
    ok = [i for i in range(len(e)) if kd[i] not in sandy+bare and 1.2 < f['dsea'][i] < 11 and f['DW'][i] > .8 and f['DT'][i] > .9 and 7.5 < math.hypot(e[i][0]-a, e[i][1]-b) < 17]; p = e[ok]
    n = np.array([(np.hypot(p[:, 0]-u, p[:, 1]-v) < 4.5).sum() for u, v in p]); A = p[np.argmax(n-4*np.hypot(p[:, 0]-a, p[:, 1]-b))]; got = []
    for i in np.argsort(np.hypot(p[:, 0]-A[0], p[:, 1]-A[1])+rng.uniform(0, 1.2, len(p))):
        u, v = p[i]
        if len(got) == 20: break
        if all(math.hypot(u-x, v-y) > 1.75 for x, y in got) and all(math.hypot(u-x, v-y) > 1.5 for x, y in trees) and level(u, v, .3) and foot.free(u, v, .5) and lie.free(u, v, .6): got.append((u, v)); foot.add(u, v, .5); out.append(('pine%d' % rng.integers(5), u, v, one('Z', u, v), .24))
    k = 0
    for i in rng.permutation(len(p)):
        u, v = p[i]
        if k == 6: break
        if math.hypot(u-A[0], v-A[1]) < 9 and all(math.hypot(u-x, v-y) > .9 for x, y in got) and level(u, v, .14) and foot.free(u, v, .3) and lie.free(u, v, .9) and small.free(u, v, .2): lie.add(u, v, 1.6); k += 1; out.append(('wonion%d' % (k % 2), u, v, one('Z', u, v), 0))
    m = PL['beach']; e, kd, f = field(m[0], m[0]+15, m[1]-7, m[1]+7, .2); k = 0; river = [(u, v) for u, v in e if one('river', u, v)] or [(m[0], m[1])]
    for i in np.argsort([min(math.hypot(u-x, v-y) for x, y in river) for u, v in e]):
        u, v = e[i]
        if k == 2: break
        if kd[i] in sandy and .5 < f['dsea'][i] < 2.8 and f['DT'][i] > .8 and level(u, v, .4) and foot.free(u, v, .55) and lie.free(u, v, .8) and (not k or math.hypot(u-last[0], v-last[1]) > 3): last = (u, v); foot.add(u, v, .8); lie.add(u, v, 1.1); k += 1; out.append(('shingle%d' % (k-1), u, v, one('Z', u, v), .55))
    print('shingle', k); m = PL['mine']; e, kd, f = field(m[0]-6, m[0]+7, m[1]-6, m[1]+7, .3); k = []
    for i in np.argsort(np.hypot(e[:, 0]-m[0]-.5, e[:, 1]-m[1]-.5)):
        u, v = e[i]
        if len(k) == 6: break
        if f['DT'][i] > .7 and f['DW'][i] > .5 and math.hypot(u-m[0]-.5, v-m[1]-.5) > 2.7 and level(u, v, .4) and foot.free(u, v, .75) and lie.free(u, v, .8) and all(math.hypot(u-x, v-y) > 3 for x, y in k): k.append((u, v)); foot.add(u, v, .6); out.append(('ore%d' % (len(k) % 2), u, v, one('Z', u, v), .42))
    print('yard: pines', len(got), 'round', [round(float(q), 1) for q in A], 'ore', len(k))
def sprites():
    P = I.spr_all(); P.update({'fir%d' % i: W.pine(i+1, (84, 72, 92)[i]) for i in range(3)}); P.update(M.landmarks()); P.update(AG.ground()); P.update(__import__('art_home').ground()); P.update(__import__('art_yard').ground()); return P
def shade_kinds():
    """shadow shapes: one dark patch falling to the left"""
    def sh(L): 
        s = Spr(190, 70, 120, 35); m = np.any([s.disc(120+x, 35+y, a, b) for x, y, a, b in L], 0); s.a[m] = C['vo0']; return s.trim()
    return dict(sh_tree=sh([(-20, -1, 21, 9), (-8, 0, 8, 4)]), sh_tall=sh([(-15, -2, 19, 7), (-34, -6, 11, 4), (-5, 0, 7, 4)]), sh_pine=sh([(-18, -3, 17, 7), (-30, -2, 11, 5), (-5, 0, 7, 3)]), sh_mid=sh([(-10, -1, 13, 6), (-3, 0, 6, 3)]), sh_os=sh([(-1, 0, 6, 2.6)]), sh_om=sh([(-3, 0, 11, 4)]), sh_ol=sh([(-5, -1, 17, 6)]), sh_big=sh([(-34, -3, 34, 14), (-10, 0, 16, 8)]), sh_rock=sh([(-12, -1, 52, 12)]), sh_cane=sh([(-9, -1, 17, 6)]))
SHADOW = dict(oak='tree', chestnut='tree', beech='tree', willow='tree', alder='mid', mulberry='mid', camellia='mid', cedar='tall', fir='tall', pine='pine', windpine='pine', bamboo='cane', vine='mid', giant='big', greatoak='big', scrub='om', shrub='om', fallen='ol', drift='ol', nettle='os', osier='om', stick='os', mine='rock', batcave='rock', cliffrock='rock', reefrock='rock', warm='rock', wreck='ol', glass='om', lava='om', granite='om', reef='om')
def draw(Gp, Hp, objs, SP, part, frame=0):
    """the finished look of a window, the same way the game does it: shadows, then back to front, hidden by nearer land"""
    px, py, pw, ph = part; x0, y0, _, _ = G.F['box']; img = G.view(Gp, frame).copy(); idx = np.full((ph, pw), -1); SH = shade_kinds(); g = np.array([G.E.GS.get(i, i) for i in range(84)]); shm = np.zeros((ph, pw), bool)
    at = [(8*(v-u)-y0-py, 14*u+12*v-x0-px, z, n) for n, u, v, z, _ in objs]; at = sorted((f, x, z, n) for f, x, z, n in at if -110 < x < pw+110 and -40 < f-z < ph+190)
    def put(s, x, f, z, tol, to, val=None):
        a, b = int(round(x))-round(s.ox), int(round(f-z))-round(s.oy); xa, ya, xb, yb = max(a, 0), max(b, 0), min(a+s.w, pw), min(b+s.h, ph)
        if xb <= xa or yb <= ya: return
        q = s.a[ya-b:yb-b, xa-a:xb-a]; h = Hp[ya:yb, xa:xb].astype(int)-4; Y = np.arange(ya, yb)[:, None]; m = (q >= 0) & ((np.abs(h-z) < 3) if val else (Y+h <= f+tol))
        if val: to[ya:yb, xa:xb] |= m
        else: to[ya:yb, xa:xb][m] = q[m]
    for f, x, z, n in at:
        k = SHADOW.get(fam(n)); k and put(SH['sh_'+k], x, f, z, 0, shm, True)
    m = shm & (Gp < 84); img[m] = RGB[g[Gp[m]]]
    for f, x, z, n in at: put(SP[n], x, f, z, 7, idx)
    img[idx >= 0] = RGB[idx[idx >= 0]]; return img
if __name__ == '__main__':
    import sys, time; from collections import Counter; t = time.time(); o = sys.argv[1]; G.fields(); objs, MARK, _ = plant(); SP = sprites(); print(len(objs), 'things', round(time.time()-t, 1), 's', dict(Counter(fam(q[0]) for q in objs))); x0, y0, x1, y1 = G.F['box']
    if len(sys.argv) > 2:
        for k in sys.argv[2:]:
            u, v = G.F['PL'][k]; z = float(G.F['Z'][int((v+.5)*G.S), int((u+.5)*G.S)]); X, Y = int(14*(u+.5)+12*(v+.5))-x0, int(-8*(u+.5)+8*(v+.5)-z)-y0; w, h = 480, 300; part = (X-w//2, Y-h//2, w, h); Gp, Hp = G.bake(part=part); pix.write(o+'/w_%s.png' % k, pix.up(draw(Gp, Hp, objs, SP, part), 2))
    else: part = (0, 0, x1-x0, y1-y0); Gp, Hp = G.bake(); img = draw(Gp, Hp, objs, SP, part); pix.write(o+'/w_all.png', img); 
    print(round(time.time()-t, 1), 's')
