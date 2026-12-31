"""Save every sprite the game uses that is not already in sprites/, then check palette, half-clear pixels, tones and the farmer's height."""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import art_farmer, art_farm, art_ui
S = {}; S.update(art_farmer.farmer()); S.update(art_farm.everything()); S.update(art_ui.pieces()); d = ROOT+'/sprites/game'; os.makedirs(d, exist_ok=True); pal = set(map(tuple, RGB.tolist())); bad = 0; plain = []
for n, s in S.items():
    pix.write('%s/%s.png' % (d, n), s.rgba()); im = pix.read('%s/%s.png' % (d, n)); a = im[..., 3]; bad += sum(p not in pal for p in map(tuple, im[a > 0][:, :3].tolist()))+int(((a > 0) & (a < 255)).sum())
    m = s.a >= 0; t = len(np.unique(s.a[m]))
    if t < 4 and not n.startswith(('edge', 'cursor', 'ui_arrow')): plain.append((n, t))
json.dump({n: dict(w=int(s.w), h=int(s.h), anchor=[int(s.ox), int(s.oy)]) for n, s in S.items()}, open(d+'/sprites.json', 'w'), indent=1)
print('game sprites', len(S), '| off-palette or half-clear pixels:', bad, '| fewer than 4 tones:', plain, '| farmer height', {f: S['f_'+f+'_idle0'].h for f in ('se','sw','ne','nw')})
W = 640; g = Spr(W, 1400); g.a[:] = C['gr4']; x = y = 4; rh = 0
for n, s in sorted(S.items(), key=lambda q: -q[1].h):
    if x+s.w > W-4: x = 4; y += rh+4; rh = 0
    g.blit(s, x+s.ox, y+s.oy); x += s.w+4; rh = max(rh, s.h)
pix.write(ROOT+'/bible/game_sheet_x3.png', pix.up(RGB[g.a[:y+rh+4]], 3))
