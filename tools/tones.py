import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *
K = {tuple(RGB[i]): i for i in range(len(HEX))}; ix = lambda p: np.array([K[tuple(q)] for q in pix.read(ROOT+p)[...,:3].reshape(-1,3)]).reshape(355,237)
a, b = ix('/bible/scene_native.png'), ix('/bible/reference_native_palette.png'); tot = 355*237
for r in ('rl','rs','ws','wl','ss','sl','ln','bk','or','rp','ta','lf','pl'):
    n = [k for k in C if k[:2] == r]; print(r, ' '.join('%s %.1f/%.1f' % (k[2:], 100*(a == C[k]).sum()/tot, 100*(b == C[k]).sum()/tot) for k in n))
