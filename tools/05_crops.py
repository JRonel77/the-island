import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix
SP = sys.argv[1]; a = pix.read('reference/original.png')[..., :3]; n = pix.read('bible/reference_native_237x355.png')
tiles = []
for l in open('tools/items.txt'):
    if l[0] == '#' or not l.strip(): continue
    i, name, b = l.strip().split('|'); x0,y0,x1,y1 = map(int, b.split(',')); x0 -= x0%2; y0 -= y0%2
    w, h = (x1-x0+1)//2, (y1-y0+1)//2; w = min(w, 237-x0//2); h = min(h, 355-y0//2)
    c = pix.up(n[y0//2:y0//2+h, x0//2:x0//2+w], 8); pix.write('bible/crops/%s.png' % i, c)
    k = 4; o = pix.up(a[y0:y0+2*h, x0:x0+2*w], k); m = pix.up(n[y0//2:y0//2+h, x0//2:x0//2+w], 2*k); H, W = o.shape[:2]
    t = np.full((H+18, 2*W+6, 3), 20, np.uint8); t[18:, :W] = o; t[18:, W+6:] = m; pix.text(t, 2, 3, i.replace('_',' '), k=2); tiles.append(t)
tiles.sort(key=lambda t: -t.shape[0]); sheets = []; MW, MH = 1400, 1000
for t in tiles:
    th, tw = t.shape[:2]
    for s in sheets:
        ok = False
        for sh in s['rows']:
            if sh['x']+tw <= MW and th <= sh['h']: sh['i'].append((sh['x'], sh['y'], t)); sh['x'] += tw+10; ok = True; break
        if ok: break
        if s['y']+th <= MH: s['rows'].append({'x':tw+10,'y':s['y'],'h':th,'i':[(0,s['y'],t)]}); s['y'] += th+8; ok = True
        if ok: break
    else: sheets.append({'y':th+8,'rows':[{'x':tw+10,'y':0,'h':th,'i':[(0,0,t)]}]})
for j, s in enumerate(sheets):
    im = np.full((max(s['y'],10), MW, 3), 60, np.uint8)
    for r in s['rows']:
        for x,y,t in r['i']: hh, ww = min(t.shape[0], im.shape[0]-y), min(t.shape[1], MW-x); im[y:y+hh, x:x+ww] = t[:hh, :ww]
    pix.write('%s/sheet%02d.png' % (SP, j), im)
print(len(tiles), 'crops', len(sheets), 'sheets')
