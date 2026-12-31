"""The island of the real game, worked out from rules: rock, height, wind, rain, rivers, warmth, salt, soil, plants.
The land is a flat plain with one high mountain, the volcano.
x = tiles east, y = tiles south. One tile is one step to walk and stands for 60 m of land. Heights in metres."""
import heapq, math, numpy as np
W, H, M = 160, 120, 60.0
Y, X = np.mgrid[0:H, 0:W].astype(float)
SEA_T, LAPSE, SEA_RAIN = 14.0, 6.5, 1500.0          # yearly mean C at the shore, C lost per 1000 m, mm of rain on flat land

def noise(seed, cell, octaves=3):
    out = np.zeros((H, W)); amp = 1; tot = 0
    for o in range(octaves):
        c = cell / 2**o; r = np.random.default_rng(seed * 97 + o); g = r.random((int(H/c)+3, int(W/c)+3)) * 2 - 1
        u, v = X/c, Y/c; i, j = u.astype(int), v.astype(int); a, b = u-i, v-j; a, b = a*a*(3-2*a), b*b*(3-2*b)
        out += amp * ((g[j, i]*(1-a) + g[j, i+1]*a)*(1-b) + (g[j+1, i]*(1-a) + g[j+1, i+1]*a)*b); tot += amp; amp *= .5
    return out / tot
def blob(cx, cy, rx, ry, p=2.0): return np.exp(-(((X-cx)/rx)**2 + ((Y-cy)/ry)**2)**(p/2))
def smooth(a, n=1):
    for _ in range(n):
        p = np.pad(a, 1, 'edge'); a = (p[1:-1, 1:-1]*4 + p[:-2, 1:-1]*2 + p[2:, 1:-1]*2 + p[1:-1, :-2]*2 + p[1:-1, 2:]*2 + p[:-2, :-2] + p[:-2, 2:] + p[2:, :-2] + p[2:, 2:]) / 16
    return a
def spread(mask, cost=None, limit=1e9):
    """distance in tiles from every tile of the mask"""
    d = np.full((H, W), np.inf); q = []
    for y, x in zip(*np.nonzero(mask)): d[y, x] = 0; q.append((0.0, int(y), int(x)))
    heapq.heapify(q)
    while q:
        k, y, x = heapq.heappop(q)
        if k > d[y, x] or k > limit: continue
        for dy, dx in N8:
            a, b = y+dy, x+dx
            if 0 <= a < H and 0 <= b < W:
                n = k + math.hypot(dx, dy)
                if n < d[a, b]: d[a, b] = n; heapq.heappush(q, (n, a, b))
    return d
N8 = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]

def drain(h, sea):
    """fill every hollow so water can leave, and give each tile the neighbour its water runs to"""
    fill = np.where((~sea), np.inf, h); q = [(h[y, x], y, x) for y, x in zip(*np.nonzero(sea))]; q = [(float(a), int(b), int(c)) for a, b, c in q]; heapq.heapify(q); done = sea.copy(); down = np.full((H, W, 2), -1); order = []
    while q:
        k, y, x = heapq.heappop(q)
        for dy, dx in N8:
            a, b = y+dy, x+dx
            if 0 <= a < H and 0 <= b < W and not done[a, b]: done[a, b] = True; fill[a, b] = max(h[a, b], k + .02); down[a, b] = (y, x); order.append((a, b)); heapq.heappush(q, (float(fill[a, b]), a, b))
    for y, x in order:                                                         # steepest way down
        best = 0
        for dy, dx in N8:
            a, b = y+dy, x+dx
            if 0 <= a < H and 0 <= b < W:
                s = (fill[y, x]-fill[a, b]) / math.hypot(dx, dy)
                if s > best: best = s; down[y, x] = (a, b)
    return fill, done, order, down
def build():
    L = {}
    # --- outline: one island, a sheltered bay in the south, a lifted reef cape in the south-east, a tidal islet in the south-west
    f = 1 - ((X-80)/68)**2 - ((Y-55)/45)**2 + .26*noise(1, 24) + .17*noise(2, 9)
    f = np.maximum(f, 1.05 - ((X-128)/19)**2 - ((Y-84)/13)**2 + .24*noise(3, 9))
    f -= 1.5*blob(82, 109, 13.5, 21, 3) + .5*blob(22, 52, 9, 7) + .55*blob(76, 8, 9, 9) + .5*blob(146, 66, 8, 7)
    islet = 1 - ((X-45)/6.5)**2 - ((Y-108)/4.5)**2 + .25*noise(4, 7)
    # --- mountains
    r = np.hypot((X-106), (Y-37)*1.08); cone = 1010*np.exp(-(r/19.5)**1.45) - 190*np.exp(-(r/3.2)**2)
    hills = blob(44, 44, 25, 15, 2.4) * (345 + 210*np.abs(noise(5, 13)) + 60*noise(6, 5))
    hills = np.maximum(hills, blob(62, 30, 20, 9, 2.2) * (300 + 160*np.abs(noise(7, 11))))
    cape = 118 / (1 + np.exp(-(f-.22)*16)) * (blob(126, 82, 21, 17, 5))
    inland = np.clip(f, 0, 1)
    low = 6 + 95*np.clip(inland-.10, 0, 1)**1.25 + 16*noise(8, 8)*np.clip(inland*3, 0, 1)
    h = np.maximum.reduce([low + cone, low + hills, low*.4 + cape*1.05]) + 9*noise(9, 5)*np.clip(inland*4, 0, 1)
    # --- the old valley: a trough from the saddle down to the bay
    path = [(78, 36), (80, 48), (76, 58), (80, 68), (77, 78), (82, 92)]; d = np.full((H, W), 1e9); t = np.zeros((H, W))
    for k, ((x0, y0), (x1, y1)) in enumerate(zip(path, path[1:])):
        q = np.clip(((X-x0)*(x1-x0) + (Y-y0)*(y1-y0)) / ((x1-x0)**2 + (y1-y0)**2), 0, 1); e = np.hypot(X-x0-q*(x1-x0), Y-y0-q*(y1-y0)); t = np.where(e < d, (k+q)/5, t); d = np.minimum(d, e)
    floor = 3 + 235*(1-t)**2.1; w = np.exp(-(d/(3.2+7.5*t))**2); h = h*(1-w) + np.minimum(h, floor + 2.2*d)*w
    h = h * np.clip(f/.10, 0, 1)**.55
    bog = blob(100, 84, 6.5, 7, 3); h = h*(1-bog) + np.minimum(h, 2.2 + .25*np.abs(noise(14, 4)))*bog
    step = blob(88, 80.5, 8.5, 8.5, 5) * (h > 0); h = h*(1-step) + (5.4 + .16*(86-Y) + .5*noise(15, 5))*step          # old beach lifted by earthquakes, topped with river mud
    shelf = blob(95, 57, 8.5, 5, 5); h = h*(1-shelf) + (150 + 2.2*(60-Y) + 3*noise(16, 5))*shelf          # flat top of an old ash flow at the foot of the volcano
    h = np.where(f > 0, np.maximum(h, .6), -np.clip(-f*42, .5, 60))
    h = np.where((islet > 0) & (h < 2), np.maximum(h, 2 + 9*np.clip(islet, 0, 1)), h)
    bar = np.hypot(X - (45 + (Y-104)*-.25), 0) < 1.6; bar &= (Y > 88) & (Y < 109) & (h < 0); L['bar'] = bar; h = np.where(bar, -.45, h)
    land = h > 0; L['sea'] = sea = ~land
    # --- rock, by how each part was made
    rock = np.full((H, W), 0)                                                   # 0 granite  1 lava  2 limestone  3 river mud  4 sand
    lava = (r + 4*noise(10, 9) < 31) | ((X > 100) & (Y < 66)); lime = (X + 6*noise(11, 12) > 101) & (Y + 5*noise(12, 12) > 60) & ~(r < 24.5 + 3*noise(13, 7))
    rock[lava | (shelf > .4)] = 1; rock[lime & (shelf < .4)] = 2
    coast = spread(sea, limit=60)
    # --- 40 rounds of rain: water cuts valleys where a lot of it runs down a steep slope, and slopes creep smooth
    for k in range(40):
        fl, _, order, down = drain(h, sea); acc = np.where(land, 1.0, 0.0)
        for y, x in sorted(order, key=lambda c: -fl[c]):
            a, b = down[y, x]
            if land[a, b]: acc[a, b] += acc[y, x]
        yy, xx = np.nonzero(land); dn = down[yy, xx]; fall = np.zeros((H, W)); fall[yy, xx] = np.maximum(0, h[yy, xx] - np.maximum(h[dn[:, 0], dn[:, 1]], 0)); hard = np.where(rock == 2, .7, np.where(rock == 1, .75, 1.0))
        h = np.where(land, np.maximum(h - np.minimum(.30*fall, .017*hard*np.sqrt(acc)*fall), .6), h); s2 = smooth(h); h = np.where(land & (smooth(land.astype(float)) > .99), h*.93 + s2*.07, h)
    # --- fill hollows, then let water run downhill
    fill, _, order, down = drain(h, sea)
    h = np.where(land, fill, h)
    # --- long ago there were hills here. Rain has worn them down to a plain that falls only a few metres on its way to the sea.
    # what they left behind is the ground under the grass: coarse gravel where slopes were steep, fine silt where they were not
    ease = lambda q: (lambda c: c*c*(3-2*c))(np.clip(q, 0., 1.)); gy, gx = np.gradient(np.maximum(h, 0)); loose = np.where(land, np.hypot(gx, gy)/M, 0)
    plain = np.where(h < 7, h, 7 + 11*(1-np.exp(-(np.maximum(h, 7)-7)/140)))
    # the volcano alone still stands. Its slopes run out into the plain; in the north the sea cuts into its foot
    foot = r + 2.5*noise(24, 10); low = 170*(np.clip(foot-8, 0, None)/22)**2*(.25 + .75*ease((Y-14)/14)); V = np.where(land, np.clip(h-low-plain, 0, None)*(1-ease((foot-27)/4)), 0); V = np.where(land & (coast > 1), smooth(V), V)
    fill, _, order, down = drain(np.where(land, plain+V, h), sea); h = np.where(land, fill, h); L['loose'], L['mount'] = loose, V
    shelf = blob(95, 65.5, 8.5, 4, 5)*(V < 1); rock[(shelf > .4) & land & (rock != 2)] = 1                      # an old ash flow that ran out onto the plain
    L['bog'], L['step'], L['shelf'] = bog, step, shelf
    # --- wind from the north-west: air loses rain as it climbs and dries as it sinks. It starts to climb well before the mountain,
    # and a little at the shore, where the rough forest slows it down and the air behind it piles up
    far = smooth(V, 60); hs = np.maximum(smooth(V, 5), far*1.6) + 135*ease(spread(sea & (X+Y < 118), limit=30)/14); wet = np.full((H, W), 1.0); rain = np.zeros((H, W)); wx, wy = 1/math.sqrt(2), 1/math.sqrt(2)
    moist = np.ones((H, W))
    for s in range(W+H):
        for x in range(max(0, s-H+1), min(W, s+1)):
            y = s-x; px, py = max(0, x-1), max(0, y-1); m = moist[py, px] if (x and y) else 1.0; up = hs[y, x]-hs[py, px] if (x and y) else 0
            m = m + (1-m)*.012; drop = max(0, up)*.00115*m; moist[y, x] = m-drop; rain[y, x] = SEA_RAIN*(m*.80 + drop*17 + .20)
    rain = smooth(rain, 4); L['rain'] = np.where(land, rain, 0)
    acc = np.where(land, rain/1500, 0.0)
    for y, x in sorted(order, key=lambda c: -fill[c]):
        a, b = down[y, x]
        if land[a, b]: acc[a, b] += acc[y, x]
    L['flow'] = acc
    gy, gx = np.gradient(np.maximum(h, 0)); slope = np.hypot(gx, gy)/M; L['slope'] = np.where(land, slope, 0)
    L['temp'] = SEA_T - LAPSE*np.maximum(h, 0)/1000
    # --- salt spray: strong on shores that face the wind
    expo = np.zeros((H, W))
    for x in range(W):
        for y in range(H):
            if land[y, x]:
                k = 1; 
                while k < 26 and x-k >= 0 and y-k >= 0 and land[y-k, x-k]: k += 1
                expo[y, x] = math.exp(-k/4.5)
    L['salt'] = np.where(land, 7*expo + 5.5*np.exp(-(coast-1)/1.6), 0)          # dS/m, a soil salt scale farmers use
    flat = loose < .10; sandy = land & (h < 7.2) & (coast <= 3.2) & flat; rock[sandy] = 4
    mud = land & (h < 9) & (d < 10) & flat & ~sandy & (coast > 2); mud |= (step > .5) & ~sandy; rock[mud] = 3
    L.update(h=h, land=land, rock=rock, coast=coast, down=down, crater=r, valley=d, cone=cone, f=f)
    river = land & (acc > 330) & (V < 3); L['river'] = river; L['stream'] = land & (acc > 85) & ~river & (V < 3)          # broken lava drinks the rain; it comes out again as springs at the foot
    L['near_water'] = spread(river | L['stream'], limit=40)
    return L
if __name__ == '__main__':
    import sys, pix; L = build(); print('land tiles', int(L['land'].sum()), 'peak', round(L['h'].max()), 'at', np.unravel_index(L['h'].argmax(), (H, W))[::-1], 'rain', L['rain'][L['land']].min().round(), L['rain'].max().round(), 'river', int(L['river'].sum()), 'stream', int(L['stream'].sum()))
    c = np.array([[176, 160, 150], [130, 105, 115], [215, 210, 190], [170, 150, 110], [235, 220, 160]], float)[L['rock']]; sh = np.gradient(L['h'])[1]*.012; c = c*(1+np.clip(sh, -.35, .35))[..., None]; c[L['sea']] = (120, 170, 190); c[L['bar']] = (170, 200, 190); c[L['stream']] = (110, 160, 220); c[L['river']] = (30, 80, 200)
    z = L['h']; pix.write(sys.argv[1]+'/isl_a.png', pix.up(np.clip(c, 0, 255), 6)); g = np.clip(z/950*255, 0, 255); pix.write(sys.argv[1]+'/isl_h.png', pix.up(np.where(L['land'], g, 60), 3)); g = np.clip((L['rain']-600)/2600*255, 0, 255); pix.write(sys.argv[1]+'/isl_r.png', pix.up(g, 3))
