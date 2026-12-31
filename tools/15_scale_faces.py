import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix, lab
a = pix.read('reference/original.png')[..., :3]; L = lab.rgb2lab(a); n = pix.read('bible/reference_native_palette.png')
print('-- face lightness (median Oklab L) by direction'); R = []
for name, t, r, l in (('table',(50,462,66,474),(50,482,72,486),(24,466,40,476)), ('white box right',(262,292,284,300),(274,306,290,316),(256,308,264,318)), ('kiosk',None,(110,462,118,528),(90,492,104,520)), ('canopy',(410,330,450,360),None,(384,347,430,368)), ('roofs',None,(95,205,160,260),(190,140,250,220)), ('chimney',(125,84,150,96),(148,103,158,118),(118,102,138,122)), ('pink box',(376,262,388,268),(383,274,391,284),(372,270,379,282)), ('tree crown',None,(30,320,70,370),(2,325,16,375)), ('ottoman',(330,466,362,474),(350,482,366,488),(320,474,332,482))):
    v = [np.median(L[y0:y1, x0:x1, 0]) if b else np.nan for b in (t, r, l) for x0,y0,x1,y1 in [b or (0,0,1,1)]]; R.append(v); print('  %-16s top %.2f  right %.2f  left %.2f  left/right %.2f' % (name, *v, v[2]/v[1]))
R = np.array(R); print('  median left/right %.2f, right/top %.2f' % (np.nanmedian(R[:,2]/R[:,1]), np.nanmedian(R[:,1]/R[:,0])))
print('-- heights in art px and what each would make a 1.7 m adult')
E = []
for name, y0, y1, m in (('fence post, middle left',469,514,1.1),('fence post, middle right',451,494,1.1),('fence post, lower left',510,548,1.1),('fence post, lower right',537,578,1.1),('fence post, back',268,312,1.1),('table front corner',478,496,.75),('bench front post',598,629,.7),('ottoman front corner',477,498,.45),('canopy pole, left',350,424,2.2),('canopy pole, front',386,466,2.2)):
    h = (y1-y0)/2; E.append(h/m*1.7); print('  %-26s %4.1f  -> adult %.0f' % (name, h, E[-1]))
print('  median adult height %.0f art px, middle half %.0f-%.0f' % (np.median(E), *np.percentile(E,[25,75])))
k = 4; im = pix.up(n, k).copy(); pix.write('bible/reference_native_x4.png', im); col = {24:(120,220,255), 28:(255,255,255), 32:(255,120,200)}
for bx, by, who in ((128,232,'path'), (44,262,'table'), (84,292,'kiosk'), (165,288,'bench'), (112,196,'deck'), (176,228,'cart')):
    for j, h in enumerate((24,28,32)):
        x = (bx+j*7)*k; y1 = by*k; y0 = (by-h)*k; im[y0-2:y1+2, x-3:x+5] = (20,12,14); im[y0:y1, x-1:x+3] = col[h]
        for yy in (y0, y1-3): im[yy-1:yy+4, x-7:x+9] = (20,12,14); im[yy:yy+3, x-6:x+8] = col[h]
        im[y0-17:y0-4, x-9:x+9] = (20,12,14); pix.text(im, x-7, y0-15, h, col[h])
pix.write('bible/character_height_options.png', im)
