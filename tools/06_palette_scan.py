"""Palette discovery. Flat pixels only (local colour range small) so JPEG halos and anti-aliased edges do not
create fake colours; line cores sampled separately. Clusters per hand-placed material sample region."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix, lab
a = pix.read('reference/original.png')[..., :3]; L = lab.rgb2lab(a); f = a.astype(int)
P = np.pad(f, ((1,1),(1,1),(0,0)), mode='edge'); st = np.stack([P[1+dy:1+dy+f.shape[0], 1+dx:1+dx+f.shape[1]] for dy in (-1,0,1) for dx in (-1,0,1)])
flat = (st.max(0)-st.min(0)).sum(2)
R = {l.split('|')[0]: tuple(map(int, l.strip().split('|')[1].split(','))) for l in '''void|10,40,110,75
void_low|10,640,130,700
grass_lit|225,470,300,490
grass_shade_cast|350,400,440,460
fringe|190,640,250,680
path|225,470,300,520
roof_shade|185,130,270,240
roof_lit|85,200,150,265
roof_ridge|160,45,260,110
wall_shade|25,205,60,295
wall_lit|236,195,315,235
plank_porch|200,255,320,310
plank_porch_shade|160,262,200,285
deck_shade|175,385,225,425
deck_lit|240,360,300,405
table_top|50,455,78,480
table_shade|18,460,42,485
ottoman|316,438,374,498
tree_leaf|25,300,75,385
tree_leaf_shade|0,320,20,380
trunk|25,395,48,432
canopy_top|395,320,470,380
canopy_side|376,345,445,385
snow|335,180,400,235
white_box|255,285,295,325
kiosk_lit|108,455,152,530
kiosk_shade|88,465,107,525
pink_box|370,262,392,286
sack|212,243,250,275
cart|386,392,430,430
window|62,212,92,262
hang_pot|430,214,448,236
sand|362,468,416,495
blue|78,408,104,424
cactus|300,346,312,376
fence_post|363,540,371,576
bench|190,585,310,620'''.split('\n') for l in [l]}
for n,(x0,y0,x1,y1) in R.items():
    s = L[y0:y1, x0:x1].reshape(-1,3); fl = flat[y0:y1, x0:x1].ravel(); t = np.percentile(fl, 65); X = s[fl <= max(t, 24)]
    C, lb = lab.kmeans(X, min(6, max(3, len(X)//40)), 20); w = np.bincount(lb, minlength=len(C))/len(lb); o = np.argsort(C[:,0]); rgb = lab.lab2rgb(C)
    LL, CC, HH = lab.lch(rgb); dk = np.percentile(s[:,0], 2); core = lab.lab2rgb(np.median(s[s[:,0] <= dk], 0)[None])[0]
    print('%-18s line #%02x%02x%02x |' % (n, *core), ' '.join('#%02x%02x%02x %2.0f%% L%.2f C%.2f h%03.0f |' % (*rgb[i], 100*w[i], LL[i], CC[i], HH[i]) for i in o if w[i] > .04))
g = f.reshape(-1,3); print('darkest px', g[g.sum(1).argmin()], 'lightest', g[g.sum(1).argmax()], 'pure black', int((g.max(1)==0).sum()), 'near black<=8', int((g.max(1)<=8).sum()), 'pure white', int((g.min(1)==255).sum()), 'near white>=250', int((g.min(1)>=250).sum()))
