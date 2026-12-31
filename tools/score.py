import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import lab
m, r = pix.read(ROOT+'/bible/scene_native.png'), pix.read(ROOT+'/bible/reference_native_palette.png')
K = {tuple(RGB[i]): i for i in range(len(HEX))}; ix = lambda im: np.array([K[tuple(p)] for p in im.reshape(-1,3)]).reshape(im.shape[:2]); a, b = ix(m), ix(r); v = C['vo0']
G = dict(void=['void'], dark_line=['line'], wood_shade=['wood_shade'], wood_lit=['wood_lit','bark'], stone=['stone_shade','stone_lit'], roof_shade=['roof_shade'], roof_lit=['roof_lit'], grass=['grass'], sand_path=['sand','path'], leaf_plant=['leaf','plant'], teal_sign=['teal','sign'], slate=['slate'], white=['white'], red_pink=['red_pink'], orange=['orange'], tan=['tan'])
print('share of picture %      mine   ref'); used = set()
for g, rs in G.items(): ids = [IX[h] for q in rs for h in RAMPS[q] if h not in used]; used |= {h for q in rs for h in RAMPS[q]}; print('  %-18s %5.1f %5.1f' % (g, 100*np.isin(a, ids).mean(), 100*np.isin(b, ids).mean()))
for n, z in (('mine', a), ('ref', b)):
    isl = z != v; e = (z[:-1,:-1] != z[1:,:-1]) | (z[:-1,:-1] != z[:-1,1:]); L = lab.rgb2lab(RGB[z])[...,0]
    top = isl.copy(); top[215:] = False; bot = isl.copy(); bot[:215] = False
    print('%-5s changing pixels: whole %.2f, shop half %.2f, yard half %.2f | lightness p10 %.2f p50 %.2f p90 %.2f | colours used %d | shop half p10 %.2f p50 %.2f' % (n, e[isl[:-1,:-1]].mean(), e[top[:-1,:-1]].mean(), e[bot[:-1,:-1]].mean(), *np.percentile(L[isl],[10,50,90]), len(np.unique(z)), *np.percentile(L[top],[10,50])))

def big(z, t=.05):
    L = lab.rgb2lab(RGB[z]).reshape(z.shape+(3,)); d = lambda p, q: np.sqrt(((p-q)**2).sum(-1)); return (d(L[:-1,:-1], L[1:,:-1]) > t) | (d(L[:-1,:-1], L[:-1,1:]) > t)
for n, z in (('mine', a), ('ref', b)):
    e = big(z); isl = (z != v)[:-1,:-1]; t = isl.copy(); t[215:] = False; y = isl.copy(); y[:215] = False; print('%-5s clear changes only (over .05 Oklab): whole %.2f, shop half %.2f, yard half %.2f' % (n, e[isl].mean(), e[t].mean(), e[y].mean()))
