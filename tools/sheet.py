import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import art_nature as N, art_people as Q, art_props as G
def sheet(items, path, W=230, k=5, bg='gr4'):
    s = Spr(W, 700); s.a[:] = ci(bg); x = y = 4; rh = 0
    for t in items:
        t = t.trim() if (t.a >= 0).any() else t
        if x+t.w > W-4: x = 4; y += rh+5; rh = 0
        s.blit(t, x+t.ox, y+t.oy); x += t.w+6; rh = max(rh, t.h)
    s.a = s.a[:y+rh+4]; s.h = y+rh+4; pix.write(path, pix.up(RGB[s.a], k))
if __name__ == '__main__':
    o = sys.argv[1]; w = sys.argv[2]
    if w == 'people': sheet([Q.keeper(), Q.rabbit(), Q.fox_back(), Q.bear(), Q.frog(), G.bubble('pear'), G.bubble('loaf')], o+'/s_people.png', 120, 9)
    if w == 'goods': sheet([G.crate(k) for k in ('pear','apple','cab','loaf','jar','egg')]+[G.barrel(t) for t in ('lid','apple','pear')]+[G.sack(i) for i in range(3)]+[G.pot(k) for k in ('flower','herb','cactus','bush')]+[G.bush(i) for i in range(3)]+[G.hive()], o+'/s_goods.png', 170, 7)
    if w == 'big': b, c, f = G.stall(); t = Spr(b.w, b.h, b.ox, b.oy); [t.blit(q, t.ox, t.oy) for q in (b, c, f)]; sheet([t, G.oven(), G.cart(), G.table(), G.bench(), G.board(), G.lamp(), G.fence('v',2), G.fence('u',2), G.birds()], o+'/s_big.png', 230, 6)
