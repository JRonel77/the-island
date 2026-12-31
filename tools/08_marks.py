"""Outline colours, shadows, repeat spacing, fringe, coverage."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix, lab
a = pix.read('reference/original.png')[..., :3]; f = a.astype(float); g = f[...,0]*.299+f[...,1]*.587+f[...,2]*.114; L = lab.rgb2lab(a)
hx = lambda c: '#%02x%02x%02x' % tuple(int(round(v)) for v in c)
print('-- outline vs fill, sampled across short segments (x,y -> direction)')
S = {'bench post lit R edge':(218,600,232,612,'x'),'ottoman R edge':(362,455,380,465,'x'),'ottoman L edge':(312,455,326,465,'x'),'table L edge':(12,462,26,472,'x'),'table R edge':(70,462,86,470,'x'),'canopy back edge':(440,322,452,350,'y'),'white box 1 top edge':(140,324,160,342,'y'),'snow top vs void':(350,168,366,186,'y'),'tree R edge':(72,350,86,362,'x'),'tree L-top edge':(30,290,44,304,'y'),'path edge (none?)':(262,440,280,470,'y'),'main ridge vs void':(200,55,216,80,'y'),'kiosk R edge':(146,480,162,500,'x'),'cart pole':(370,390,384,410,'x'),'fence low post':(360,550,374,570,'x'),'cactus pot':(290,372,304,384,'x'),'school desk R':(228,500,246,512,'x')}
for n,(x0,y0,x1,y1,ax) in S.items():
    s = f[y0:y1, x0:x1]; s = s if ax == 'x' else s.transpose(1,0,2); lum = s[...,0]*.299+s[...,1]*.587+s[...,2]*.114
    i = lum.argmin(1); core = np.median(s[np.arange(len(s)), i], 0); print('  %-24s outline %s L%.2f' % (n, hx(core), lab.rgb2lab(core)[0]))
print('-- cast shadow vs lit grass'); lit = np.median(a[475:492, 262:290].reshape(-1,3), 0)
for n,(x0,y0,x1,y1) in {'cart':(352,412,372,424),'ottoman':(318,484,336,494),'table':(14,470,24,480),'kiosk':(66,502,84,512),'tree':(8,420,20,436),'bench':(210,612,216,622),'school desk':(186,528,196,536),'cactus':(289,390,296,396)}.items():
    c = np.median(a[y0:y1, x0:x1].reshape(-1,3), 0); print('  %-12s %s  ratio to lit grass %s' % (n, hx(c), np.round(c/lit,2)))
e = g[405:425, 335:356]; print('  cart shadow edge ramp (px):', [round(float((np.abs(np.diff(r)) > 6).sum()),0) for r in e[::4]])
def valleys(v, d=14):
    o = []; 
    for i in range(2, len(v)-2):
        if v[i] <= v[i-1] and v[i] < v[i+1] and max(v[max(0,i-5):i+1]) - v[i] > d and max(v[i:i+6]) - v[i] > d: o.append(i)
    return np.array(o)
print('-- repeat spacing in image px (vertical distance between dark lines)')
for n, xs, y0, y1 in (('main roof courses', range(190,262,8), 100, 235), ('gable roof courses', range(95,160,6), 165, 265), ('porch planks', range(225,300,8), 255, 310), ('path A joints', range(255,360,8), 385, 455)):
    d = np.concatenate([np.diff(valleys(g[y0:y1, x])) for x in xs]); print('  %-20s n=%3d p25 %.0f median %.0f p75 %.0f max %.0f' % (n, len(d), *np.percentile(d,[25,50,75]), d.max()))
for n, ys, x0, x1 in (('main roof uprights', range(120,235,8), 180, 262), ('gable roof uprights', range(180,262,7), 90, 170), ('left wall boards (x)', range(215,262,6), 25, 60), ('bench slats (x)', range(552,566,3), 228, 275), ('path A joints (x)', range(400,440,5), 240, 360)):
    d = np.concatenate([np.diff(valleys(g[y, x0:x1], 7 if 'wall' in n else 14)) for y in ys]); print('  %-20s n=%3d p25 %.0f median %.0f p75 %.0f max %.0f' % (n, len(d), *np.percentile(d,[25,50,75]), d.max()))
print('-- grass fringe'); C = {'lit': lab.rgb2lab(np.array([221,230,143])), 'fr': lab.rgb2lab(np.array([149,161,107])), 'void': lab.rgb2lab(np.array([59,40,44]))}
cl = np.stack([((L-c)**2).sum(2) for c in C.values()]).argmin(0)
top, bot = [], []
for x in range(235, 474):
    col = cl[:, x]; v = 710
    while col[v] == 2: v -= 1
    u = v
    while u > 0 and col[u] != 0: u -= 1
    top.append(u); bot.append(v)
for n, c in (('grass->fringe', np.array(top,float)), ('fringe->void', np.array(bot,float))):
    x = np.arange(len(c)); m = np.abs(c-np.median(c)) < 400; p = np.polyfit(x[m], c[m], 1); r = c-np.polyval(p, x); r[np.abs(r) > 40] = 0
    pk = [i for i in range(2,len(r)-2) if r[i] == r[i-2:i+3].min() and r[i] < -1]; print('  %-14s island edge slope %.1f deg  blade amplitude p10-p90 %.0fpx  tips %d, spacing median %.0fpx' % (n, np.degrees(np.arctan(-p[0])), np.percentile(r,90)-np.percentile(r,10), len(pk), np.median(np.diff(pk))))
print('  fringe band depth median %.0f px' % np.median(np.array(bot)-np.array(top)))
void = (np.sqrt(((L-C['void'])**2).sum(2)) < .035).mean(); gl = (np.sqrt(((L-C['lit'])**2).sum(2)) < .06).mean(); fr = (np.sqrt(((L-C['fr'])**2).sum(2)) < .05).mean()
print('-- coverage: void %.0f%%  bare lit grass %.0f%%  fringe and shadow green %.0f%%  everything else %.0f%%' % (100*void, 100*gl, 100*fr, 100*(1-void-gl-fr)))
