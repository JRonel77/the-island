"""Print native silhouettes of key corners so their step runs can be read off."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix, lab
n = pix.read('bible/reference_native_237x355.png'); L = lab.rgb2lab(n)
G = [lab.rgb2lab(np.array(c)) for c in ([221,230,143],[245,231,161],[157,159,115],[149,161,107],[59,40,44],[225,225,146],[193,192,118])]
def show(name, x0,y0,x1,y1, bg, t=.055):
    s = L[y0//2:y1//2, x0//2:x1//2]; m = np.ones(s.shape[:2], bool)
    for b in bg: m &= np.sqrt(((s-G[b])**2).sum(2)) > t
    print('\n'+name+'  native %dx%d' % (m.shape[1], m.shape[0]))
    for r in m: 
        k = np.flatnonzero(r); print(''.join('#' if v else '.' for v in r), '' if not len(k) else 'x%d w%d' % (k[0], k[-1]-k[0]+1))
show('fence post cap', 358,532,374,556, (0,1,5)); show('ottoman', 312,436,378,502, (0,1,2,5,6)); show('table', 14,428,84,500, (0,1,2,5)); show('canopy front-left corner', 370,328,404,362, (0,1,5,2)); show('awning 2 vs void', 340,172,406,232, (4,)); show('tree right side lobes', 0,0,2,2, (0,)); show('cactus pot base', 290,360,320,400, (0,2,5)); show('main roof left tail', 4,150,60,216, (4,))
