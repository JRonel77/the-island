import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix
a = pix.read('reference/original.png').astype(float)[..., :3]; H, W, _ = a.shape
g = a @ [0.299, .587, .114]
dx = np.abs(np.diff(a, axis=1)).sum(2); dy = np.abs(np.diff(a, axis=0)).sum(2)
print('size', W, H, 'unique colours', len(np.unique(a.reshape(-1,3), axis=0)))
flat = (dx < 6).mean(); print('fraction of horizontal neighbours nearly equal: %.3f' % flat)
# A) phase coherence: edge energy folded at period p, for several areas
areas = {'whole':(0,0,W,H),'roof':(120,60,300,240),'tree':(0,295,80,440),'bench':(180,520,320,635),'canopy':(370,315,474,470),'path':(230,370,380,560),'counter':(85,250,300,440),'ottoman':(310,435,378,500),'shrine':(80,445,160,545)}
ps = np.arange(1.2, 8.01, 0.01)
for n,(x0,y0,x1,y1) in areas.items():
    ex = dx[y0:y1, x0:x1-1].sum(0); ey = dy[y0:y1-1, x0:x1].sum(1)
    r = []
    for e in (ex, ey):
        e = e - np.convolve(np.pad(e, 6, mode='edge'), np.ones(13)/13, 'valid'); k = np.arange(len(e))
        s = np.array([abs((e*np.exp(-2j*np.pi*k/p)).sum()) for p in ps]) / (np.sqrt((e**2).sum()*len(e))+1e-9)
        top = [];  o = np.argsort(-s)
        for i in o:
            if all(abs(ps[i]-t[0]) > .12 for t in top): top.append((ps[i], s[i]))
            if len(top) == 4: break
        r.append(' '.join('%.2f(%.2f)' % t for t in top))
    print('%-8s X: %s | Y: %s' % (n, *r))
# B) radial power spectrum: where does real detail stop?
w = np.outer(np.hanning(H), np.hanning(W)); F = np.abs(np.fft.fftshift(np.fft.fft2((g-g.mean())*w)))**2
fy = np.fft.fftshift(np.fft.fftfreq(H)); fx = np.fft.fftshift(np.fft.fftfreq(W)); R = np.hypot(*np.meshgrid(fx, fy))
for lo in np.arange(0.02, 0.5, 0.03):
    m = (R >= lo) & (R < lo+.03); print('freq %.2f-%.2f (period %.1f-%.1fpx) log10 power %.2f' % (lo, lo+.03, 1/(lo+.03), 1/lo, np.log10(F[m].mean())))
# C) edge width: how many px a strong step takes
wid = []
for y in range(0, H, 2):
    row = g[y]; d = np.diff(row); x = 0
    while x < len(d):
        if abs(d[x]) > 4:
            s = np.sign(d[x]); j = x
            while j < len(d) and np.sign(d[j]) == s and abs(d[j]) > 4: j += 1
            if abs(row[j]-row[x]) > 50: wid.append(j-x)
            x = j
        else: x += 1
wid = np.array(wid); print('strong-edge ramp width px:', {int(k): round(float((wid==k).mean()), 3) for k in np.unique(wid)[:8]}, 'mean %.2f' % wid.mean())
