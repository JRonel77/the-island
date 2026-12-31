"""Is the rim darker than the void a drawn outline or resize ringing? Ringing scales with edge contrast; a drawn line does not."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix, lab, json
a = pix.read('reference/original.png')[..., :3].astype(float); g = a[...,0]*.299+a[...,1]*.587+a[...,2]*.114; V = np.median(g[640:700, 10:130])
print('void luminance %.0f' % V)
def walk(name, p, d, n=16):   # from inside object outward into void
    v = np.array([g[int(round(p[1]+d[1]*i)), int(round(p[0]+d[0]*i))] for i in range(n)]); return v
for name, pts, d in (('snow top', [(x,184) for x in range(352,362,2)], (0,-1)), ('snow right', [(398,y) for y in range(206,216,2)], (1,0)), ('birds', [(425,125),(437,124),(447,130)], (0,-1)), ('ridge cap', [(x, int(52+(x-180)*.655)) for x in range(190,250,10)], (.45,-.9)), ('fringe', [(x,0) for x in ()], (0,1)), ('roof purple tail', [(60,170),(70,163),(110,122),(100,132)], (-.7,-.7)), ('pole lit side', [(326,y) for y in range(120,140,4)], (1,0)), ('orange pot', [(444,y) for y in range(220,232,3)], (1,0))):
    if not pts: continue
    M = [walk(name, p, d) for p in pts]; inside = np.median([m[:3].max() for m in M]); rim = np.median([m.min() for m in M]); wd = np.median([(m < V-6).sum() for m in M]); print('  %-18s inside %3.0f  rim min %3.0f  dip below void %3.0f  dip/contrast %.2f  rim width %.0fpx' % (name, inside, rim, V-rim, (V-rim)/max(1,inside-V), wd))
b = []
for x in range(10, 470, 6):
    y = 700
    while g[y,x] < V+30: y -= 1
    b.append((g[y-4,x], g[y:y+7,x].min()))
b = np.array(b); print('  %-18s inside %3.0f  rim min %3.0f  dip below void %3.0f  dip/contrast %.2f' % ('grass fringe', np.median(b[:,0]), np.median(b[:,1]), V-np.median(b[:,1]), (V-np.median(b[:,1]))/(np.median(b[:,0])-V)))
G = 221; r = []
for y in range(545, 570): row = g[y, 371:384]; r.append((g[y,362:371].min(), row.max()))
r = np.array(r); print('  light halo on ground beside dark post: peak %.0f' % np.median(r[:,1]))
for n, xs, y0 in (('bench post foot', range(216,226), 627), ('table leg', range(41,48), 494)):
    print('  halo below', n, [int(np.median([g[y0+i, x] for x in xs])) for i in range(0,9)], '(plain grass %.0f)' % np.median(g[475:492,262:290]))
# path width and tile fit
Lb = lab.rgb2lab(a); P = [lab.rgb2lab(np.array([int(h[i:i+2],16) for i in (1,3,5)])) for h in ('#e1a267','#f4b77b','#d09761')]; m = np.min([np.sqrt(((Lb-c)**2).sum(2)) for c in P], 0) < .06
print('path A vertical width px', [int(m[int(456-(x-250)*.583)-34:int(456-(x-250)*.583)+34, x].sum()) for x in range(255,345,10)])
print('path B vertical width px', [int(m[int(490+(x-240)*.655)-34:int(490+(x-240)*.655)+30, x].sum()) for x in range(245,300,8)])
