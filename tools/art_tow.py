"""One log, driftwood pole or beam that you drag behind you on a cord, in the four ways it can lie on the ground.
0 up to the right, 1 level, 2 down to the right, 3 straight up. The light comes from the upper right, so nothing is mirrored."""
import math, numpy as np
from sprite import *; from iso import hsh; import art_gather as AG
CUT = AG.CUT
KINDS = dict(pine_log=(3.4, ('bk2', 'bk1', 'bk0', 'ln3'), CUT), oak_log=(3.4, ('ws5', 'ws4', 'ws2', 'ws0'), CUT), dry_log=(3.4, ('sl0', 'sl1', 'rl1', 'rl2'), ('wl4', 'wl3', 'wl1')), cedar_log=(3.4, ('or1', 'rs3', 'rs1', 'ln3'), CUT), mixed_log=(3.2, ('rl1', 'ta1', 'ta0', 'ws1'), CUT),
             beam=(4.6, ('wl4', 'ws3', 'ws2', 'ws0'), ('wl5', 'wl4', 'wl2')), driftwood=(2.9, ('rl4', 'rl3', 'rl2', 'rl0'), ('rl3', 'rl2', 'rs3')))
WAY = [(17.4, -9.9), (23, 0), (14.9, 9.9), (0, -15.5)]                          # one log length on the ground, seen from above at our angle
def lying(way, r, tones, end, k=1., snag=False, seed=0):
    """a round log from its near, cut end to its far end. The side towards the upper right is lit"""
    s = Spr(64, 64, 32, 34); dx, dy = WAY[way][0]*k, WAY[way][1]*k; a = np.array([32-dx/2, 34-r-dy/2]); b = np.array([32+dx/2, 34-r+dy/2]); near, far = (a, b) if a[1] >= b[1] else (b, a)
    if way == 1: near, far = a, b
    d = far-near; L = math.hypot(*d); d = d/L; n = np.array([-d[1], d[0]]); lit = np.array([.45, -.89]); n = n if n @ lit > 0 else -n
    X, Y = s.X-near[0], s.Y-near[1]; along, side = X*d[0]+Y*d[1], X*n[0]+Y*n[1]; w = r*(1-.22*np.clip(along/L, 0, 1) if snag else 1.); bend = np.sin(along/L*4+seed)*.9 if snag else 0; q = (side-bend)/w
    m = (along > 0) & (along < L) & (np.abs(q) < 1.02); K = np.where(q > .55, 0, np.where(q > .1, 1, np.where(q > -.5, 2, 3))); K = np.where(hsh((along//3).astype(int), (side+9).astype(int), 3+seed) % 7 == 0, np.minimum(3, K+1), K)
    s.a[m] = np.array([C[c] for c in tones])[K][m]
    e = s.disc(near[0], near[1], *((r*.72, r) if way != 3 else (r-.3, r*.78))); s.fill(e, end[1]); s.fill(s.disc(near[0], near[1], *((max(.9, r*.72-1), r-.9) if way != 3 else (r-.9, max(.9, r*.78-1)))), end[0]); s.px(near[0], near[1], end[2])
    if snag:                                                                    # two broken branches, always on the lit side
        for t, h in ((.42, 6), (.74, 4.5)):
            p = near+d*L*t+n*(r-.6); g = n*.8+np.array([.35, -.35]); g = g/math.hypot(*g)
            for i in range(int(h*2)): c = p+g*i/2; s.px(c[0], c[1], 'rl3'); s.px(c[0]+1, c[1], 'rl4' if i < h else 'rl3'); s.px(c[0]-1, c[1]+.5, 'rl1')
    return s.outline().trim()
def everything():
    P = {}
    for i, (k, (r, t, e)) in enumerate(KINDS.items()):
        for w in range(4): P['tow_%s%d' % (k, w)] = lying(w, r, t, e, 1.5 if k == 'beam' else 1.45 if k == 'driftwood' else 1.05, k == 'driftwood', i)
    return P
if __name__ == '__main__':
    import sys, pix; P = everything(); W = 4*46; o = np.zeros((len(KINDS)*38, W), int)+C['gr3']
    for i, k in enumerate(KINDS):
        for w in range(4): q = P['tow_%s%d' % (k, w)]; y, x = i*38+(38-q.h)//2, w*46+(46-q.w)//2; m = q.a >= 0; o[y:y+q.h, x:x+q.w][m] = q.a[m]
    pix.write(sys.argv[1], pix.up(RGB[o], 4))
