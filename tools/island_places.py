"""Puts every important place on the tile that suits it best, and works out how long it takes to walk there."""
import heapq, math, numpy as np
from island_life import *
STEP = 1.25                                          # tiles walked per game minute on a flat path, measured from the prototype
SLOW = {1: 1.2, 2: 4, 3: 1.35, 4: 1.5, 5: 4, 6: 1.35, 7: 1.25, 8: 1.25, 9: 1.1, 10: 1.05, 11: 1.4, 12: 1.2, 13: 1.0}
ref = lambda x, y: 'ABCDEFGHIJKLMNOP'[int(x)//10] + str(int(y)//10 + 1)

def walk(L, start, bridge=None, cut=False, boards=False, tide=False, back=False, trail=None, worn=.8):
    """game minutes from start to every tile. Hiking speed falls with slope (Tobler). Rivers need a bridge, the reef bar needs low tide"""
    h, P = L['h'], L['plants']; mult = np.vectorize(lambda p: SLOW.get(int(p), 1))(P).astype(float)
    if cut: mult[P == 5] = 1.6
    if boards: mult[P == 2] = 1.0
    if trail is not None: mult[trail] = worn
    ok = L['land'] & ~L['river']
    if tide: ok |= L['bar']; mult[L['bar']] = 1.6
    if bridge is not None: ok[bridge] = True; mult[bridge] = 1
    t = np.full((H, W), np.inf); prev = np.full((H, W, 2), -1); x, y = start; t[y, x] = 0; q = [(0.0, y, x)]
    while q:
        k, y, x = heapq.heappop(q)
        if k > t[y, x]: continue
        for dy, dx in N8:
            a, b = y+dy, x+dx
            if not (0 <= a < H and 0 <= b < W) or not ok[a, b]: continue
            if dy and dx and not (ok[y, b] and ok[a, x]): continue
            d = math.hypot(dx, dy); s = (max(h[a, b], 0) - max(h[y, x], 0))/(M*d)
            if back: s = -s
            if abs(s) > .85: continue
            n = k + d/STEP*(mult[a, b]+mult[y, x])/2/math.exp(-3.5*(abs(s+.05)-.05)) + (1.0 if L['stream'][a, b] else 0)
            if n < t[a, b]: t[a, b] = n; prev[a, b] = (y, x); heapq.heappush(q, (n, a, b))
    return t, prev
def route(prev, x, y):
    out = [(x, y)]
    while prev[y, x][0] >= 0: y, x = prev[y, x]; out.append((int(x), int(y)))
    return out

def places(L):
    h, land, rain, temp, salt, slope, rock, coast, P, S = (L[k] for k in ('h', 'land', 'rain', 'temp', 'salt', 'slope', 'rock', 'coast', 'plants', 'soil')); loose, V = L['loose'], L['mount']; D = lambda x, y: np.hypot(X-x, Y-y)
    near = lambda m, d: np.clip(1 - spread(m, limit=40)/d, 0, 1); s, _, _ = base_score(L); by, bx = np.unravel_index(s.argmax(), s.shape); base = (int(bx), int(by)); lava, lime, gran = rock == 1, rock == 2, (rock == 0) | (rock == 3); far = lambda k: 1 - D(*base)/k
    dense = lambda k: smooth((P == k).astype(float), 4); seam = near(lava, 2.5)*near(lime, 2.5)
    # is a spot in plain view, or does the mountain stand in front of it? down the screen is 12 tiles west for every 14 south; 226 pixels is the mountain's height in the picture
    px = V/V.max()*226; seen = np.ones(land.shape, bool)
    for t in range(1, 12): seen &= px[np.clip(np.round(Y+14*t/18.4), 0, H-1).astype(int), np.clip(np.round(X-12*t/18.4), 0, W-1).astype(int)] - px < 11.3*t + 3
    sc = dict(
        base=s,
        bridge=np.where(L['river'] & (X < 86) & (coast >= 3), 1-D(*base)/20, 0),
        beach=np.where((rock == 4) & (h < 4) & (X > 78) & (X < 100), 1-D(base[0]+3, base[1]+6)/20, 0),
        marsh=dense(2),
        clay=np.where((S == 2) & (X > 79) & (X < 90) & (Y < 78) & (Y > 60), near(L['river'], 3.5)*(1-D(*base)/40), 0),
        bamboo=dense(4)*(1-D(*base)/70)*(X > 90),
        oak=dense(7)*(1-D(*base)/80)*(X > 80),
        vines=dense(5)*np.clip(1-np.hypot(X-79, Y-59)/16, 0, 1)*(X > 70)*(X < 100),
        mine=np.where(land & (V < 6) & (X < 112), seam*near(V > 12, 9)*(1-D(*base)/70), 0),
        lime=np.where(lime & (loose > .10), 1-D(*base)/60, 0),
        flint=np.where(lime & (coast < 7) & (X > 125) & (loose > .15), loose*near(L['sea'], 8), 0),
        saltpan=np.where((rock == 4) & (X > 90), (1700-rain)/2500 + near(rock == 2, 6)*.2 - D(112, 95)/60, 0),
        ash=np.where((S == 5) & (V < 1) & (L['shelf'] > .6) & (L['near_water'] > 1), near(L['near_water'] < 4, 12)*.5 + (1-D(94, 64)/20), 0),
        hot=np.where(lava & (V < 1) & (X < 86) & ~L['stream'], near(L['stream'] | L['river'], 9)*near(V > 3, 7)*np.clip(1-D(*base)/60, 0, 1), 0),
        obsidian=np.where(lava & (h > 260) & (h < 560) & (X > 112) & (Y > 34), (.75-abs(slope-.45))*(1-D(122, 44)/40), 0),
        sulphur=np.where(lava & (h > 800), h/1000, 0),
        beech=dense(8)*(X < 104),
        cedar=dense(6)*(1-D(92, 26)/60)*(X > 84),
        blacksand=np.where((rock == 4) & (X > 128) & (Y < 66), 1-D(144, 56)/50, 0),
        mulberry=np.where((P == 9), near(L['stream'], 9)*(1-D(108, 74)/40), 0),
        camellia=dense(12)*(1-D(68, 86)/50)*(X < 78),
        meadow=np.where((P == 13) & (X < 70), 1-D(56, 90)/40, 0),
        tin=np.where(spread(L['stream'] | L['river'], limit=3) == 1, 1, 0)*np.where(gran & (X < 66) & (loose < .16), 1-D(50, 80)/40, 0),
        whiteclay=np.where(gran & (X < 66) & (loose < .22) & (rain > 1250), (rain/2500)*(1-loose)*(1-D(54, 66)/60), 0),
        whitesand=np.where((rock == 4) & (X < 40), 1-D(20, 72)/60, 0),
        islet=np.where(land & (Y > 102) & (X < 56), 1-D(45, 108)/10, 0),
        giants=dense(6)*(rain/2400)*(X < 74),
        wildvines=dense(5)*(X < 60)*(Y < 40),
        cliffs=np.where(land & (coast <= 2) & (Y < 22) & (slope > .3) & (V > 40) & seen, slope*(1-D(100, 12)/60), 0),
        wind=np.where(land & (X < 40) & (coast >= 4) & (coast < 7), L['salt']*(1-D(32, 47)/40), 0),
    )
    out = {}
    for k, v in sc.items():
        if k not in ('bridge',): v = np.where(L['river'], 0, v)
        y, x = np.unravel_index(np.argmax(v), v.shape); assert v[y, x] > 0, k; out[k] = (int(x), int(y))
    return out
if __name__ == '__main__':
    L = live(build()); PL = places(L); b = PL['base']; br = (PL['bridge'][1], PL['bridge'][0]); t0, _ = walk(L, b); t1, _ = walk(L, b, bridge=br, cut=True, boards=True, tide=True); tb, _ = walk(L, b, bridge=br, cut=True, boards=True, tide=True, back=True)
    for k, (x, y) in PL.items(): print('%-10s %-4s (%3d,%3d) h %3d rain %4d T %4.1f salt %3.1f %-26s %-18s day1 %5.0f  later %4.0f back %4.0f' % (k, ref(x, y), x, y, L['h'][y, x], L['rain'][y, x], L['temp'][y, x], L['salt'][y, x], PLANTS[L['plants'][y, x]], SOILS[L['soil'][y, x]], t0[y, x], t1[y, x], tb[y, x]))
    q = L['flow'][br]*3600*1.5*.6/3.156e7; print('river at bridge m3/s', round(q, 3), 'flow', round(L['flow'][br]), 'reach day1', round(np.isfinite(t0[L['land']]).mean()*100), '% later', round(np.isfinite(t1[L['land']]).mean()*100), '%')
