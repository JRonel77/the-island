import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sprite import *; import art_nature as N, art_people as Q, art_cabin as H
o = sys.argv[1]; which = sys.argv[2:] or ['tree','path','keeper','shop']
if 'tree' in which: compare(o+'/r_tree.png', N.tree(), (0,293,82,436), 8)
if 'path' in which: compare(o+'/r_path.png', N.path_strip(), (240,360,392,466), 6)
if 'keeper' in which: k = Q.keeper(); print('keeper', k.trim().w, k.trim().h); compare(o+'/r_keeper.png', k, (340,262,400,330), 14)
if 'shop' in which: h = H.full_shop(); print('shop', h.w, h.h); compare(o+'/r_shop.png', h, (4,30,356,440), 4, 'vo0')
