"""Packs every sprite, the ground and the layout into one HTML file: game/index.html"""
import sys, os, json, base64; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import game_world as GW, art_ui, font, nightfall as NF, ground as E
o = sys.argv[1]; g, SP, OBJ, DECO, FLOOR, rows, RP = GW.build(); SP.update(art_ui.pieces())
names = sorted(SP, key=lambda n: (-SP[n].h, n)); W = 1024; x = y = rh = 0; pos = {}
for n in names:
    s = SP[n]
    if x+s.w+1 > W: x = 0; y += rh+1; rh = 0
    pos[n] = (x, y); x += s.w+1; rh = max(rh, s.h)
A = Spr(W, y+rh+1)
for n in names: (x, y), s = pos[n], SP[n]; A.a[y:y+s.h, x:x+s.w] = s.a
os.makedirs(ROOT+'/game', exist_ok=True); pix.write(ROOT+'/game/sprites.png', A.rgba()); pix.write(ROOT+'/game/ground.png', RGB[g.a])
b64 = lambda p: 'data:image/png;base64,'+base64.b64encode(open(p, 'rb').read()).decode()
sh = list(range(len(HEX)))
for k, v in E.GS.items(): sh[k] = int(v)
D = dict(pal=HEX, C={k: int(v) for k, v in C.items()}, f={n: [int(q) for q in (*pos[n], SP[n].w, SP[n].h, round(SP[n].ox), round(SP[n].oy))] for n in names}, obj=OBJ, deco=DECO, floor=FLOOR, surf=rows, rip=RP, font=font.F, shade=sh, dusk=NF.DUSK, night=NF.NIGHT)
js = open(ROOT+'/game/src/game.js').read(); page = open(ROOT+'/game/src/page.html').read()
out = page.replace('/*DATA*/', 'const D='+json.dumps(D, separators=(',', ':'), default=float)+';const IMG={a:"'+b64(ROOT+'/game/sprites.png')+'",g:"'+b64(ROOT+'/game/ground.png')+'"};').replace('/*GAME*/', js)
open(ROOT+'/game/index.html', 'w').write(out); print('sprites', len(SP), 'atlas', A.w, 'x', A.h, 'html', len(out)//1024, 'KB')
if len(sys.argv) > 2:
    P = art_ui.pieces(); t = Spr(200, 80); t.a[:] = C['gr4']; x = 4
    for n, s in P.items(): t.blit(s, x+s.ox, 4+s.oy); x += s.w+4
    pix.write(o+'/ui.png', pix.up(RGB[t.a], 5))
