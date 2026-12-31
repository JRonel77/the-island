"""Within-cell variance test. For period p and phase, cut the window into p-sized cells and compare the
variance left inside cells at the best phase with the average over phases. True pixel art -> ratio far below 1."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix
A = pix.read('reference/original.png').astype(float)[..., :3]
def score(w, p, axis):
    w = w if axis else w.transpose(1, 0, 2); n = w.shape[1]; out = []
    c = np.concatenate([np.zeros((w.shape[0],1,3)), np.cumsum(w,1)],1); c2 = np.concatenate([np.zeros((w.shape[0],1,3)), np.cumsum(w**2,1)],1)
    for ph in np.arange(0, p, .25):
        e = np.unique(np.clip(np.round(np.arange(ph-p, n+p, p)).astype(int), 0, n)); k = np.diff(e)
        s = np.diff(c[:, e], axis=1); s2 = np.diff(c2[:, e], axis=1)
        out.append((s2 - s*s/k[None,:,None]).sum())
    out = np.array(out); return out.min()/out.mean()
def run(img, label, size=72):
    ps = np.arange(1.75, 6.01, .05); H, W, _ = img.shape; rows = []
    for y in range(0, H-size+1, size):
        for x in range(0, W-size+1, size):
            w = img[y:y+size, x:x+size]
            if w.std() < 12: continue
            r = [(score(w,p,0)+score(w,p,1))/2 for p in ps]; i = int(np.argmin(r)); rows.append((ps[i], r[i]))
    r = np.array(rows); h, e = np.histogram(r[:,0], np.arange(1.7, 6.2, .5))
    print('%-34s windows %2d  best-period median %.2f IQR %.2f-%.2f  coherence ratio median %.3f' % (label, len(r), np.median(r[:,0]), *np.percentile(r[:,0],[25,75]), np.median(r[:,1])))
    print('    period histogram', dict(zip(['%.1f' % v for v in e[:-1]], h.tolist())))
run(A, 'REFERENCE')
def blur(a, s):
    k = np.exp(-np.arange(-3,4)**2/(2*s*s)); k /= k.sum()
    for ax in (0,1): a = np.apply_along_axis(lambda v: np.convolve(np.pad(v,3,mode='edge'),k,'valid'), ax, a)
    return a
H, W, _ = A.shape; rng = np.random.default_rng(0)
for p in (2.0, 3.0, 2.6):
    h, w = int(H/p), int(W/p); s = A[(np.arange(h)*p+p/2).astype(int)][:, (np.arange(w)*p+p/2).astype(int)]
    c = s[np.minimum((np.arange(H)/p).astype(int),h-1)][:, np.minimum((np.arange(W)/p).astype(int),w-1)]
    run(c, 'CONTROL clean grid %.1f' % p); run(blur(c,.7)+rng.normal(0,4,c.shape), 'CONTROL blurred+noisy grid %.1f' % p)
