"""What grows on each tile, what the soil is, and where each important place belongs. Every choice is a rule or a score."""
import math, numpy as np
from island_land import *
PLANTS = ['sea', 'pine shore', 'reed marsh', 'riverside willow and alder', 'bamboo', 'vine thicket', 'cedar rainwood', 'oak and chestnut wood', 'beech wood', 'dry scrub and mulberry', 'ash grassland', 'bare rock', 'camellia coast', 'open meadow']
SOILS = ['sea', 'beach sand', 'river loam', 'marsh clay', 'granite sand-loam', 'ash soil', 'red lime clay', 'bare rock']
PH = [0, 6.5, 6.3, 5.0, 5.5, 5.2, 7.4, 0]

def live(L):
    h, land, rain, temp, salt, slope, rock, coast, water = (L[k] for k in ('h', 'land', 'rain', 'temp', 'salt', 'slope', 'rock', 'coast', 'near_water')); n = noise(21, 6); loose, V = L['loose'], L['mount']        # on flat ground the soil decides: loose gravel lets water through, silt holds it
    P = np.full((H, W), 7); put = lambda m, k: P.__setitem__(land & m, k)
    put((rock == 2) & (rain < 1700 + 120*n), 9); put((rock == 1) & (rain < 1230 + 100*n), 10); put(rain > 1760 + 120*n, 6)
    put((V < 1) & (coast > 3) & (coast < 10 + 4*n) & (salt < 2.4) & (rock != 2) & (Y > 60), 12)
    put((rock == 0) & (h < 9.2) & (Y > 76) & (coast > 4) & (n > -.12) & (salt < 1.6), 13)
    put((V < 60) & (rain > 1200) & (water < 5.5) & (loose > .035) & (loose < .30) & (h > 7.4) & (noise(22, 9) > -.05), 4)
    put((temp < 10.45 + .25*n) & (rain > 1080 + 60*n), 8)
    put((water < 3.3) & (loose > .19) & (rain > 1300) & (V < 200) & (h > 9.6) & (noise(23, 8) > -.12), 5)
    put((water <= 1) & (h < 190) & (P != 5), 3)
    put((salt > 2.7) | (coast <= 2.2), 1); put((rock == 1) & ((h > 800) | (slope > .80) | ((X > 108) & (Y < 34) & (h > 330))), 11); put((slope > .85), 11)
    put((L['step'] > .5) & (coast > 3) & (water > 1), 13); put((L['shelf'] > .5) & (rock == 1) & (water > 1), 10); marsh = (L['bog'] > .45) & (h < 5) & (coast > 2.2) & (L['step'] < .5); put(marsh, 2)
    P[L['sea']] = 0
    S = np.where(rock == 2, 6, np.where(rock == 1, 5, 4)); S = np.where(rock == 3, 2, S); S = np.where(rock == 4, 1, S); S = np.where(P == 2, 3, S); S = np.where((P == 11) | (slope > .55), 7, S); S[L['sea']] = 0
    L['plants'], L['soil'] = P, S; return L

def room(L, r=7):
    """how much of a 15 x 15 square is dry, flat and not salty"""
    m = L['land'] & (L['plants'] != 2) & (L['slope'] < .08) & (L['h'] > 3.5) & (L['h'] < 25) & (L['salt'] < 3) & ~L['river'] & ~L['stream'] & (L['coast'] >= 3)
    c = np.cumsum(np.cumsum(np.pad(m.astype(float), ((r+1, r), (r+1, r))), 0), 1); k = 2*r+1; return (c[k:, k:] - c[:-k, k:] - c[k:, :-k] + c[:-k, :-k]) / k**2
def on_foot(L):
    """steps to the nearest seam between lava and limestone, where ore is found, without crossing a river"""
    q = (spread(L['rock'] == 1, limit=3) < 2) & (spread(L['rock'] == 2, limit=3) < 2) & (L['mount'] < 6) & (X < 112); go = L['land'] & ~L['river']; d = np.where(q & go, 0., 400.)
    for _ in range(170): p = np.pad(d, 1, constant_values=400.); d = np.where(go, np.minimum(d, np.minimum(np.minimum(p[:-2, 1:-1], p[2:, 1:-1]), np.minimum(p[1:-1, :-2], p[1:-1, 2:]))+1), 400.)
    return d
def base_score(L):
    """the first home: fresh water, flat, above storm waves, out of the wind, little salt, wood and beach near, soil that can feed you"""
    h, land = L['h'], L['land']; near = lambda m, d: np.clip(1 - spread(m, limit=30)/d, 0, 1); flat = smooth((L['slope'] < .07).astype(float)*land, 3)
    parts = dict(water=near(L['river'] | L['stream'], 14), flat=flat, high=np.clip((h-2.5)/2.5, 0, 1)*np.clip((40-h)/20, 0, 1), shelter=np.clip(1-L['salt']/5, 0, 1), shore=near(L['sea'], 12), wood=near(np.isin(L['plants'], (7, 12, 1, 4)), 12), soil=near(L['soil'] == 2, 10), sun=np.clip(.5 + np.gradient(-L['h'])[0]/10, 0, 1), room=np.clip(room(L)/.7, 0, 1), ore=np.clip(1.4 - on_foot(L)/70, 0, 1))
    w = dict(water=3, flat=2, high=3, shelter=2, shore=2, wood=1.5, soil=2.5, sun=1, room=3, ore=2.5); s = sum(parts[k]*w[k] for k in w)/sum(w.values())
    ok = land & (L['plants'] != 2) & (h > 3.5) & (L['coast'] >= 3) & (L['near_water'] > 1.5) & (flat > .8)
    return np.where(ok, s, 0), parts, w
if __name__ == '__main__':
    import sys, pix; L = live(build()); land = L['land']
    print('rain percentiles', np.percentile(L['rain'][land], [5, 25, 50, 75, 95]).round()); print({p: int((L['plants'] == i).sum()) for i, p in enumerate(PLANTS)}); print({p: int((L['soil'] == i).sum()) for i, p in enumerate(SOILS)})
    s, parts, w = base_score(L); t = s.copy()
    for k in range(7):
        y, x = np.unravel_index(t.argmax(), t.shape); print('base', k, (int(x), int(y)), round(float(t[y, x]), 3), 'h', round(L['h'][y, x], 1), {a: round(float(b[y, x]), 2) for a, b in parts.items()}); t[(X-x)**2 + (Y-y)**2 < 120] = 0
    C = np.array([[120, 170, 190], [70, 130, 95], [150, 170, 90], [120, 190, 120], [170, 210, 90], [200, 80, 160], [25, 85, 75], [90, 130, 50], [180, 150, 60], [205, 185, 120], [225, 215, 130], [110, 100, 105], [215, 110, 90], [200, 225, 140]], float)[L['plants']]
    sh = np.gradient(L['h'])[1]*.012; C = C*(1+np.clip(sh, -.3, .3))[..., None]; C[L['stream']] = (110, 160, 220); C[L['river']] = (30, 80, 200); C[L['bar']] = (170, 200, 190); pix.write(sys.argv[1]+'/isl_p.png', pix.up(np.clip(C, 0, 255), 6))
