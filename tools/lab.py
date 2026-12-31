import numpy as np
M1 = np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]])
M2 = np.array([[.2104542553,.7936177850,-.0040720468],[1.9779984951,-2.4285922050,.4505937099],[.0259040371,.7827717662,-.8086757660]])
def mul(a, m): return np.stack([a[...,0]*r[0]+a[...,1]*r[1]+a[...,2]*r[2] for r in m], -1)
def rgb2lab(a):
    c = np.asarray(a, float)/255; l = np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4); return mul(np.cbrt(mul(l, M1)), M2)
def lab2rgb(a):
    l = mul(np.asarray(a, float), np.linalg.inv(M2))**3; c = np.clip(mul(l, np.linalg.inv(M1)), 0, 1)
    return np.round(np.where(c <= .0031308, c*12.92, 1.055*c**(1/2.4)-.055)*255).astype(np.uint8)
def lch(a):
    L = rgb2lab(a); return L[...,0], np.hypot(L[...,1], L[...,2]), np.degrees(np.arctan2(L[...,2], L[...,1])) % 360
def kmeans(X, k, it=25, seed=0):
    rng = np.random.default_rng(seed); C = [X[rng.integers(len(X))]]; d = ((X-C[0])**2).sum(1)
    for _ in range(k-1):
        if d.sum() < 1e-12: break          # region is a single flat colour
        C.append(X[rng.choice(len(X), p=d/d.sum())]); d = np.minimum(d, ((X-C[-1])**2).sum(1))
    C = np.array(C); k = len(C)
    for _ in range(it):
        D = (X**2).sum(1)[:,None] + (C**2).sum(1)[None] - 2*np.stack([(X*c).sum(1) for c in C], 1); lab = D.argmin(1); n = np.bincount(lab, minlength=k)
        N = np.stack([np.bincount(lab, X[:,j], k) for j in range(X.shape[1])], 1); C = np.where(n[:,None] > 0, N/np.maximum(n,1)[:,None], C)
    return C, lab
