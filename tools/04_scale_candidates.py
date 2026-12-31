import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix
p = float(sys.argv[1]); outdir = sys.argv[2]
a = pix.read('reference/original.png')[..., :3]; f = a.astype(float); g = f[...,0]*.299+f[...,1]*.587+f[...,2]*.114; H, W = g.shape
k = 9; P = np.pad(g, k//2, mode='edge'); c = np.cumsum(np.cumsum(np.pad(P,((1,0),(1,0))),0),1); mean = (c[k:,k:]-c[:-k,k:]-c[k:,:-k]+c[:-k,:-k])/k**2
h, w = int(H/p), int(W/p); ye = np.round(np.arange(h+1)*p).astype(int); xe = np.round(np.arange(w+1)*p).astype(int)
near = a[np.minimum((np.arange(h)*p+p/2).astype(int),H-1)][:, np.minimum((np.arange(w)*p+p/2).astype(int),W-1)]
keep = np.zeros((h,w,3), np.uint8)
for y in range(h):
    for x in range(w):
        cg = g[ye[y]:ye[y+1], xe[x]:xe[x+1]].ravel(); d = cg - mean[ye[y]:ye[y+1], xe[x]:xe[x+1]].ravel()
        i = int(np.argmin(d)) if d.min() < -14 and (d < -5).mean() >= .5 else int(np.argsort(cg)[len(cg)//2])
        keep[y,x] = a[ye[y]:ye[y+1], xe[x]:xe[x+1]].reshape(-1,3)[i]
line = (g < mean-22); yy = np.minimum((np.arange(H)/p).astype(int),h-1); xx = np.minimum((np.arange(W)/p).astype(int),w-1)
for n, s in (('nearest', near), ('line-keeping pick', keep)):
    r = s[yy][:, xx].astype(float); rg = r[...,0]*.299+r[...,1]*.587+r[...,2]*.114
    print('art px %.1f -> %dx%d  %-18s RMSE %.1f  line pixels kept %.0f%%  non-line turned dark %.1f%%' % (p, w, h, n, np.sqrt(((r-f)**2).mean()), 100*(rg[line] < (mean-12)[line]).mean(), 100*(rg[~line] < (mean-22)[~line]).mean()))
def crop(s, x0, y0, ww, hh, size): 
    q = s[int(y0/p):int((y0+hh)/p), int(x0/p):int((x0+ww)/p)]; z = max(1, int(size/q.shape[1])); return pix.up(q, z)
pix.write('%s/scale_%s_near.png' % (outdir, sys.argv[1]), crop(near, 190, 460, 200, 180, 800)); pix.write('%s/scale_%s_keep.png' % (outdir, sys.argv[1]), crop(keep, 190, 460, 200, 180, 800))
pix.write('%s/full_%s_keep.png' % (outdir, sys.argv[1]), keep); pix.write('%s/full_%s_near.png' % (outdir, sys.argv[1]), near)
