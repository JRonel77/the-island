"""Draws the plain working map and writes the data file the real game can load.
Run: python island_map.py   ->  island/island_map.png, island/island.json"""
import json, os, subprocess, sys
from island_places import *; import island_rules as R, island_year as Yr
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Z = 10
NAMES = [('base', 'Home Bay'), ('beach', 'Shell Beach'), ('clay', 'Clay Bank'), ('oak', 'Oak Wood'), ('bamboo', 'Bamboo Grove'), ('lime', 'Reef Rocks'), ('marsh', 'Reed Marsh'), ('mulberry', 'Mulberry Scrub'), ('mine', 'Green Stone Mine'), ('vines', 'Vine Wood'), ('ash', 'Ash Field'), ('saltpan', 'Salt Flats'), ('hot', 'Hot Spring'), ('blacksand', 'Black Sand Beach'), ('flint', 'White Cape and Bat Cave'), ('obsidian', 'Glass Rock'), ('cedar', 'Cedar Slopes'), ('beech', 'Beech Heights'), ('cliffs', 'Bird Cliffs'), ('sulphur', 'Fire Mountain top'),
  ('bridge', 'First Bridge'), ('camellia', 'Camellia Coast'), ('meadow', 'West Meadow'), ('tin', 'Tin Creek'), ('whiteclay', 'White Clay Ground'), ('islet', 'Shell Islet'), ('whitesand', 'White Sand Beach'), ('wind', 'Windy Point'), ('giants', 'Giant Cedars'), ('wildvines', 'Wild Vines')]
WEST = 20
FILL = ['#9cc3d5', '#8fb996', '#b9b36a', '#bfe0b0', '#cfe06a', '#e07bbd', '#2f7f73', '#7fa650', '#d9a441', '#dcc58f', '#efe6a3', '#a39a9c', '#f0957a', '#e4f2c4']
KEY = [1, 12, 13, 3, 2, 4, 7, 5, 9, 10, 6, 8, 11]

def world():
    L = live(build()); PL = places(L); b = PL['base']; br = (PL['bridge'][1], PL['bridge'][0]); late = dict(bridge=br, cut=True, boards=True, tide=True)
    return L, PL, br, walk(L, b), walk(L, b, back=True), walk(L, b, **late), walk(L, b, back=True, **late)
def svg(L, PL, t0, t1):
    o = []; A = o.append; mw, mh = W*Z, H*Z; ox, oy = 46, 86; tw, th = mw+ox+640, mh+oy+34; P = L['plants']; h = L['h']; T = lambda x, y, s, z=22, w=400, a='start', c='#22303a': A(f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" text-anchor="{a}" fill="{c}">{s}</text>')
    A(f'<svg xmlns="http://www.w3.org/2000/svg" width="{tw}" height="{th}" font-family="Helvetica, Arial, sans-serif"><rect width="{tw}" height="{th}" fill="#ffffff"/>'); T(ox, 38, 'The island: working map', 30, 700); T(ox+400, 38, 'North is up. One square is 10 x 10 tiles, about 8 minutes of flat walking in game time.', 20)
    A(f'<g transform="translate({ox},{oy})">'); A(f'<rect width="{mw}" height="{mh}" fill="{FILL[0]}"/>')
    shade = np.gradient(h)[1]
    for y in range(H):
        x = 0
        while x < W:
            k = int(P[y, x]); e = x
            while e < W and int(P[y, e]) == k: e += 1
            if k: A(f'<rect x="{x*Z}" y="{y*Z}" width="{(e-x)*Z+.5}" height="{Z+.5}" fill="{FILL[k]}"/>')
            x = e
    for y, x in zip(*np.nonzero(L['bar'])): A(f'<rect x="{x*Z}" y="{y*Z}" width="{Z}" height="{Z}" fill="#d8dcc0"/>')
    lv = np.where(L['land'], (h//100).astype(int), -1); d = []; coast = []
    for y in range(H):
        for x in range(W):
            for ex, ey, a in ((x+1, y, f'M{(x+1)*Z} {y*Z}v{Z}'), (x, y+1, f'M{x*Z} {(y+1)*Z}h{Z}')):
                if ex < W and ey < H and lv[ey, ex] != lv[y, x]: (coast if -1 in (lv[ey, ex], lv[y, x]) else d).append(a)
    A(f'<path d="{"".join(d)}" stroke="#4b4038" stroke-opacity=".38" stroke-width="1.6" fill="none"/>'); A(f'<path d="{"".join(coast)}" stroke="#3d6475" stroke-width="2.4" fill="none"/>')
    for m, w, c in ((L['stream'], 4, '#5a9fd6'), (L['river'], 8, '#2a6fb8')):
        for y, x in zip(*np.nonzero(m)): a, b = L['down'][y, x]; A(f'<path d="M{x*Z+5} {y*Z+5}L{b*Z+5} {a*Z+5}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')
    for i in range(1, 16): A(f'<path d="M{i*100} 0V{mh}" stroke="#fff" stroke-opacity=".45" stroke-width="1.5"/>')
    for i in range(1, 12): A(f'<path d="M0 {i*100}H{mw}" stroke="#fff" stroke-opacity=".45" stroke-width="1.5"/>')
    for k in ('mine', 'vines', 'whitesand', 'tin', 'blacksand', 'cedar'):
        r = route(t1[1], *PL[k]); A('<path d="M' + 'L'.join(f'{x*Z+5} {y*Z+5}' for x, y in r) + '" stroke="#7a2a1a" stroke-width="3.4" stroke-dasharray="9 7" fill="none" stroke-opacity=".85"/>')
    for i, (k, n) in enumerate(NAMES):
        x, y = PL[k][0]*Z+5, PL[k][1]*Z+5; home = k == 'base'; x -= 34*(k == 'bridge'); A(f'<circle cx="{x}" cy="{y}" r="{20 if home else 16}" fill="{"#c0301c" if home else "#22303a"}" stroke="#fff" stroke-width="3"/>'); T(x, y+7, i+1, 20, 700, 'middle', '#fff')
    A('<path d="M60 60L170 170M170 170l-10 -34M170 170l-34 -10" stroke="#22303a" stroke-width="6" fill="none"/>'); T(190, 110, 'Rain wind', 22, 700); T(190, 136, 'from the north-west', 20)
    A(f'<path d="M60 {mh-50}h100M60 {mh-60}v20M160 {mh-60}v20" stroke="#22303a" stroke-width="4"/>'); T(60, mh-72, '10 tiles = 8 min', 20); A('</g>')
    for i in range(16): T(ox+i*100+50, oy-8, 'ABCDEFGHIJKLMNOP'[i], 22, 700, 'middle')
    for i in range(12): T(ox-22, oy+i*100+57, i+1, 22, 700, 'middle')
    lx = ox+mw+34; y = oy+18; T(lx, y, 'Places', 24, 700); T(lx+455, y, 'Walk from home', 18, 400, 'end'); y += 8
    for i, (k, n) in enumerate(NAMES):
        if i in (0, WEST): y += 24+8*(i > 0); T(lx, y, 'Home side (east of the river)' if i == 0 else 'Across the river (west), after the bridge', 18, 700, c='#7a2a1a'); y += 4
        y += 25; px, py = PL[k]; T(lx+24, y, i+1, 19, 700, 'end'); T(lx+36, y, n, 20); T(lx+350, y, ref(px, py), 19, 400, 'end', '#5a6872'); t = (t1 if i >= WEST else t0)[0][py, px]; T(lx+455, y, '-' if k == 'base' else f'{max(1, round(t))} min', 19, 400, 'end', '#5a6872')
    y += 40; T(lx, y, 'What grows there', 24, 700); y += 10
    for i, k in enumerate(KEY): c = i % 2; yy = y + 26*(i//2) + 8; A(f'<rect x="{lx+c*285}" y="{yy}" width="22" height="18" fill="{FILL[k]}" stroke="#22303a" stroke-width="1"/>'); T(lx+30+c*285, yy+15, PLANTS[k].capitalize(), 17)
    y += 26*7+30
    for s in ('Brown lines: every 100 m of height. Dashed red: walking routes.', 'Pale strip to Shell Islet: dry at low tide only.'): T(lx, y, s, 17); y += 23
    A('</svg>'); return '\n'.join(o), y
def data(L, PL, t0, b0, t1, b1):
    ab = '~pmwbVCoBsg#c.'; tm = lambda t, k: None if not np.isfinite(t[0][PL[k][1], PL[k][0]]) else round(float(t[0][PL[k][1], PL[k][0]]))
    return dict(about='The island of the real game. x = tiles east, y = tiles south. One tile is one step and stands for 60 m of land.', size=[W, H], walk_tiles_per_minute=STEP, plants=dict(zip(ab, PLANTS)), plant_rows=[''.join(ab[k] for k in r) for r in L['plants']], soils=dict(enumerate(SOILS)), soil_rows=[''.join(map(str, r)) for r in L['soil']], height_m=[[int(round(v)) for v in r] for r in np.where(L['land'], L['h'], -1)],
        river=[[int(x), int(y)] for y, x in zip(*np.nonzero(L['river']))], stream=[[int(x), int(y)] for y, x in zip(*np.nonzero(L['stream']))], tidal_bar=[[int(x), int(y)] for y, x in zip(*np.nonzero(L['bar']))],
        places={k: dict(name=n, square=ref(*PL[k]), x=PL[k][0], y=PL[k][1], height_m=int(round(L['h'][PL[k][1], PL[k][0]])), rain_mm=int(round(L['rain'][PL[k][1], PL[k][0]], -1)), yearly_C=round(float(L['temp'][PL[k][1], PL[k][0]]), 1), soil=SOILS[L['soil'][PL[k][1], PL[k][0]]], walk_day_1=tm(t0, k), walk_later=tm(t1, k)) for k, n in NAMES},
        stages=R.STAGES, goals=R.GOALS, weights_kg=R.KG, minutes_per_pine=R.AXE, gather=[dict(zip(('item', 'place', 'amount', 'minutes', 'needs', 'back_in_days', 'note'), g)) for g in R.GATHER], make=[dict(zip(('item', 'amount', 'at', 'from', 'minutes', 'wait_hours', 'heat_C', 'needs'), m)) for m in R.MAKE],
        crops={k: dict(zip(('grows_above_C', 'warmth_points', 'salt_limit_dS_m', 'water_L_day', 'takes_N_P_K', 'family', 'dies_below_C', 'fails_above_C'), v)) for k, v in Yr.CROPS.items()})
if __name__ == '__main__':
    R.check(); L, PL, br, t0, b0, t1, b1 = world(); os.makedirs(ROOT+'/island', exist_ok=True); s, y = svg(L, PL, t0, t1); f = sys.argv[1]+'/island_map.svg'; open(f, 'w').write(s); subprocess.run(['sips', '-s', 'format', 'png', f, '--out', ROOT+'/island/island_map.png'], check=True, capture_output=True)
    json.dump(data(L, PL, t0, b0, t1, b1), open(ROOT+'/island/island.json', 'w'), separators=(',', ':')); print('legend ends at', y, 'of', H*Z+120, '| places', len(NAMES), '| json KB', os.path.getsize(ROOT+'/island/island.json')//1024); assert set(PL) == {k for k, _ in NAMES}
