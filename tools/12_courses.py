"""Dark-line spacing down a column, averaged along the local line direction over +-5px so uprights cancel."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix
a = pix.read('reference/original.png')[..., :3].astype(float); g = a[...,0]*.299+a[...,1]*.587+a[...,2]*.114
def col(x, y0, y1, ang, half=5):
    r = []
    for y in range(y0, y1): r.append(np.mean([g[int(round(y+dx*np.tan(np.radians(ang)))), x+dx] for dx in range(-half, half+1)]))
    r = np.array(r); return [y0+i for i in range(3, len(r)-3) if r[i] == r[i-3:i+4].min() and min(r[max(0,i-7):i].max(), r[i+1:i+8].max())-r[i] > 9]
for n, xs, y0, y1, ang in (('main roof', (190,200,210,220,230), 75, 245, 33), ('gable roof', (110,120,130,140,150), 160, 268, -27), ('porch planks', (225,240,255,270,285), 255, 315, -30), ('path A', (265,285,305,325,345), 380, 462, -30), ('path B', (250,265,285,300), 465, 550, 33)):
    al = []
    for x in xs: v = col(x, y0, y1, ang); d = np.diff(v); al += d.tolist(); print('%-13s x=%d lines at y %s' % (n, x, v))
    print('   gaps px median %.1f p25 %.1f p75 %.1f -> art px %.1f' % (np.median(al), *np.percentile(al,[25,75]), np.median(al)/2))
