"""Line angle per region: sweep angle, project brightness along it, keep the angle whose profile has most contrast."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix
a = pix.read('reference/original.png')[..., :3].astype(float); g = a[...,0]*.299+a[...,1]*.587+a[...,2]*.114
def best(box, sign):
    x0,y0,x1,y1 = box; s = g[y0:y1, x0:x1]; Y, X = np.mgrid[0:s.shape[0], 0:s.shape[1]]; r = []
    A = np.arange(12, 48.01, .25)
    for t in A:
        q = np.radians(t); d = X*np.sin(q)*sign + Y*np.cos(q); b = np.round((d-d.min())*1.5).astype(int).ravel()
        n = np.bincount(b); m = np.bincount(b, s.ravel())/np.maximum(n,1); r.append((n*(m-s.mean())**2).sum()/((s-s.mean())**2).sum())
    r = np.array(r); i = r.argmax(); return A[i], r[i]
up = {'bench front rail':(232,565,300,615),'porch planks':(215,270,300,308),'porch front beam':(200,290,305,322),'deck lit edge':(245,372,292,412),'path A':(250,398,370,452),'gable ridge':(75,115,170,175),'balcony beam':(225,190,320,240),'kiosk base':(112,512,156,544),'table right':(48,466,76,486),'white box 2 right':(268,296,296,322),'desk right':(212,520,236,545)}
dn = {'bench left rail':(194,592,218,622),'porch left beam':(142,285,192,320),'deck shade edge':(165,405,202,432),'path B':(240,475,325,535),'fence low rails':(327,515,360,560),'fence back rails':(406,240,450,292),'main ridge':(160,42,280,128),'main roof courses':(185,130,262,200),'left wall beams':(30,265,100,325),'cart body':(392,425,440,462),'table left':(19,464,43,486),'canopy back edge':(425,322,473,356)}
for lab, D, s in (('rising to the right', up, 1), ('falling to the right', dn, -1)):
    v = []
    for n, b in D.items(): t, c = best(b, s); v.append(t); print('%-22s %5.2f deg  slope 1:%.2f  fit %.2f' % (n, t, 1/np.tan(np.radians(t)), c))
    v = np.array(v); print('== %s: median %.2f  range %.2f-%.2f -> camera elevation %.1f deg if yaw is 45' % (lab, np.median(v), v.min(), v.max(), np.degrees(np.arcsin(np.tan(np.radians(np.median(v)))))))
