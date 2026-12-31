import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix, lab
P = json.load(open('bible/palette.json')); names = [(k, i) for k in P for i in range(len(P[k]))]; H = list(dict.fromkeys(h for k in P for h in P[k]))
rgb = np.array([[int(h[i:i+2],16) for i in (1,3,5)] for h in H]); C = lab.rgb2lab(rgb)
D = np.sqrt(((C[:,None]-C[None])**2).sum(2)) + np.eye(len(C)); print(len(H), 'colours; closest pairs:', [(H[i], H[j], round(D[i,j],3)) for i, j in sorted({tuple(sorted(np.unravel_index(k, D.shape))) for k in np.argsort(D.ravel())[:12]})])
n = pix.read('bible/reference_native_237x355.png'); X = lab.rgb2lab(n)
d = np.stack([((X-c)**2).sum(2) for c in C]); q = d.argmin(0); e = np.sqrt(d.min(0))
v = H.index('#3b282c'); lum = n[...,0]*.299+n[...,1]*.587+n[...,2]*.114   # resize ringing: darker than the void and touching it -> void
for _ in range(1):
    m = np.pad(q == v, 1); near = m[:-2,1:-1]|m[2:,1:-1]|m[1:-1,:-2]|m[1:-1,2:]; fix = near & (lum < 44) & (q != v); q[fix] = v; print('ringing pixels returned to void:', int(fix.sum()))
pix.write('bible/reference_native_palette.png', rgb[q].astype(np.uint8))
print('distance to palette (Oklab): mean %.3f  p95 %.3f  p99 %.3f  share over .05: %.2f%%' % (e.mean(), *np.percentile(e,[95,99]), 100*(e>.05).mean()))
bad = X[e > .045]; K, lb = lab.kmeans(bad, 8, 15); print('worst leftovers', [('#%02x%02x%02x' % tuple(c), int(m)) for c, m in zip(lab.lab2rgb(K), np.bincount(lb, minlength=len(K)))])
cnt = np.bincount(q.ravel(), minlength=len(H)); tot = cnt.sum(); print('\nshare of picture by ramp')
sh = {}; seen = set()
for k in P: s = np.array([0 if h in seen else cnt[H.index(h)] for h in P[k]]); seen |= set(P[k]); sh[k] = 100*s.sum()/tot; print('  %-12s %5.1f%%  %s' % (k, sh[k], ' '.join('%s %.1f' % (h, 100*v/tot) for h, v in zip(P[k], s))))
# hue / lightness story per ramp
print('\nhue shift dark -> light')
for k in P:
    L, Ch, Hu = lab.lch(np.array([[int(h[i:i+2],16) for i in (1,3,5)] for h in P[k]])); print('  %-12s L %.2f->%.2f  C %.3f->%.3f  hue %3.0f->%3.0f' % (k, L[0], L[-1], Ch[0], Ch[-1], Hu[0], Hu[-1]))
# swatch sheet
S = 58; W = 150+6*(S+8)+10; im = np.full((len(P)*(S+22)+16, W, 3), 32, np.uint8); y = 10
for k in P:
    pix.text(im, 8, y+18, k.replace('_',' '), (240,230,200)); pix.text(im, 8, y+36, '%.1f%%' % sh[k], (170,160,140))
    for i, h in enumerate(P[k]):
        x = 150+i*(S+8); im[y:y+S, x:x+S] = [int(h[t:t+2],16) for t in (1,3,5)]; pix.text(im, x+1, y+S+4, h, (230,230,230))
    y += S+22
pix.write('bible/palette.png', im)
