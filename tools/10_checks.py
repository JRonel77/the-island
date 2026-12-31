import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix, lab
a = pix.read('reference/original.png')[..., :3]; f = a.astype(float); g = f[...,0]*.299+f[...,1]*.587+f[...,2]*.114
A = np.arange(12, 48.01, .25)
def prof(s, t, sign, q=1.5):
    r = np.radians(t); Y, X = np.mgrid[0:s.shape[0], 0:s.shape[1]]; d = X*np.sin(r)*sign + Y*np.cos(r); b = np.round((d-d.min())*q).astype(int).ravel()
    n = np.bincount(b); return n, np.bincount(b, s.ravel())/np.maximum(n,1)
def best(s, sign):
    r = []
    for t in A: n, m = prof(s, t, sign); r.append((n*(m-s.mean())**2).sum())
    return A[int(np.argmax(r))]
print('-- control: known synthetic lines through the same estimator')
Y, X = np.mgrid[0:50, 0:70]; rng = np.random.default_rng(1)
for t in (26.57, 30, 33.25):
    for sign in (1, -1):
        r = np.radians(t); d = X*np.sin(r)*sign + Y*np.cos(r); s = 150 + 60*np.tanh((np.cos(d*2*np.pi/14)-.6)*4) + rng.normal(0, 6, X.shape); print('  true %.2f %s -> %.2f' % (t, 'rise' if sign > 0 else 'fall', best(s, sign)))
print('-- course spacing by projection (vertical px = perpendicular / cos angle)')
for n, (x0,y0,x1,y1), t, sg in (('main roof, near ridge',(200,90,255,130),33.25,-1), ('main roof, middle',(190,130,255,190),33.25,-1), ('main roof, low',(182,190,225,250),33.25,-1), ('gable roof',(105,195,160,262),30.25,1), ('porch planks',(222,262,300,305),30.25,1), ('path A courses',(255,395,350,455),30.25,1), ('path B courses',(240,475,325,535),33.25,-1), ('bench rails',(232,565,300,615),30.25,1)):
    s = g[y0:y1, x0:x1]; c, m = prof(s, t, sg, 2); ok = c > c.max()*.25; m = np.where(ok, m, np.nan); m = np.convolve(np.nan_to_num(m, nan=np.nanmean(m)), [.25,.5,.25], 'same')
    v = [i for i in range(2,len(m)-2) if ok[i] and m[i] == m[i-2:i+3].min() and np.nanmax(m[max(0,i-9):i+10])-m[i] > 6]; d = np.diff(v)/2/np.cos(np.radians(t)); print('  %-22s vertical spacing px %s  median %.1f = %.1f art px' % (n, np.round(d,1).tolist(), np.median(d) if len(d) else 0, (np.median(d) if len(d) else 0)/2))
print('-- edge softness: 10-90%% width')
def ew(p0, p1, k=12):
    t = np.linspace(0,1,400); xs = p0[0]+(p1[0]-p0[0])*t; ys = p0[1]+(p1[1]-p0[1])*t; x0 = xs.astype(int); y0 = ys.astype(int); u = xs-x0; w = ys-y0
    v = g[y0,x0]*(1-u)*(1-w)+g[y0,x0+1]*u*(1-w)+g[y0+1,x0]*(1-u)*w+g[y0+1,x0+1]*u*w; n = (v-v.min())/(v.max()-v.min()); L = np.hypot(p1[0]-p0[0], p1[1]-p0[1]); return ((n > .1) & (n < .9)).mean()*L
print('  cart shadow edge', ['%.1f' % ew(p, q) for p, q in (((372,462),(384,444)), ((392,470),(402,452)), ((358,452),(368,434)))]); print('  canopy top/side seam', ['%.1f' % ew(p, q) for p, q in (((398,340),(392,352)), ((420,352),(414,364)))]); print('  leaf light/dark seam', ['%.1f' % ew(p, q) for p, q in (((22,315),(34,315)), ((10,365),(24,365)))])
print('-- extra colours')
L = lab.rgb2lab(a)
for l in '''roof blue tint|225,140,245,155
roof blue tint 2|170,75,185,100
V marks|278,398,290,414
puff|385,528,405,546
puff rim|356,508,376,516
leaf highlight|40,345,60,366
leaf right rim|68,355,79,375
planter leaf|396,368,408,382
hang plant leaf|444,238,458,250
blue sign|340,276,358,292
pillow|85,410,102,424
window red|80,222,90,250
window red R|275,162,292,190
orange cushion|325,442,360,462
jug|430,430,446,446
heart poster|118,480,140,515
plaque|122,465,136,478
table jug blue|60,443,70,454
statue|298,292,316,318
hive jar|196,268,210,288
garland|300,98,312,126
flower|158,384,172,396
rug|170,366,198,388
base tan|250,322,275,348
cabinet|322,332,352,358
counter|180,325,245,360
wheel|384,424,396,436
cloth green-grey|238,345,262,362
fascia|200,300,300,328
snow shadow|330,205,400,245
chimney lit|146,98,160,122
chimney shade|116,95,142,128
chimney top|118,79,160,100
bush|428,284,444,298
flowerbed leaf|156,412,180,436
back slope|0,262,24,300
canopy stitch|398,335,430,360
outline canopy|426,320,472,356
sticks|52,432,66,446'''.split('\n'):
    n, b = l.split('|'); x0,y0,x1,y1 = map(int, b.split(',')); X = L[y0:y1, x0:x1].reshape(-1,3); C, lb = lab.kmeans(X, 5, 15); w = np.bincount(lb, minlength=len(C))/len(lb); o = np.argsort(C[:,0]); c = lab.lab2rgb(C)
    print('%-18s' % n, ' '.join('#%02x%02x%02x:%d' % (*c[i], 100*w[i]) for i in o))
