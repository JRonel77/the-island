import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix, lab
P = json.load(open('bible/palette.json')); a = pix.read('reference/original.png')[..., :3]; L = lab.rgb2lab(a); H, W = L.shape[:2]
rows = [l.rstrip('\n').split('|') for l in open('tools/inventory.txt') if l.strip() and l[0] != '#']
for r in rows: assert len(r) == 7, r; assert all(h in sum(P.values(), []) or h == '#672712' for h in __import__('re').findall(r'#[0-9a-f]{6}', r[3])), r
BG = {'Void backdrop','Island lawn','Grass fringe'}; cov = np.zeros((H, W), bool); m = pix.up(a, 2).copy(); lab_at = []
md = ['| # | Item | Count | Size (art px, W x H) | Colour ramps | Corners | Outline | Shading and notes |','|--:|---|--:|---|---|---|---|---|']
for i, (n, c, bx, col, cor, ol, no) in enumerate(rows, 1):
    B = [tuple(map(int, b.split(','))) for b in bx.split(';')]
    for x0,y0,x1,y1 in B:
        if n not in BG and not n.startswith('Brick path'): cov[y0:y1, x0:x1] = True   # path boxes are mostly lawn, so they never count as cover
        if n not in BG and not n.startswith('Brick path'): 
            for t in (y0*2, y1*2-1): m[np.clip(t,0,2*H-1), x0*2:x1*2:2] = (255,255,255)
            for t in (x0*2, x1*2-1): m[y0*2:y1*2:2, np.clip(t,0,2*W-1)] = (255,255,255)
    x0,y0,x1,y1 = B[0]; lab_at.append((i, x0*2+2, y0*2+2))
    md.append('| %d | %s | %s | %d x %d | %s | %s | %s | %s |' % (i, n, c, round((x1-x0)/2), round((y1-y0)/2), col, cor, ol, no))
for i, x, y in lab_at:
    w = 4*len(str(i))*2+2; m[y:y+14, x:x+w] = (20,12,14); pix.text(m, x+2, y+2, i, (255,240,170))
pix.write('bible/inventory_map.png', m); open('bible/inventory.md','w').write('\n'.join(md)+'\n')
hexs = lambda *h: [lab.rgb2lab(np.array([int(x[i:i+2],16) for i in (1,3,5)])) for x in h]
plain = np.min([np.sqrt(((L-c)**2).sum(2)) for c in hexs('#3b282c','#dde68d','#e8eba0','#95a16b','#9da074','#cfd883','#faeba5')], 0) < .055
plain |= np.min([np.sqrt(((L-c)**2).sum(2)) for c in hexs('#e1a267','#f4b77b','#d09761')], 0) < .07
left = ~cov & ~plain; print(len(rows), 'rows; pixels that are neither background nor inside a listed item: %.2f%%' % (100*left.mean()))
blk = left[:H//12*12, :W//12*12].reshape(H//12, 12, W//12, 12).sum((1,3)); idx = np.argwhere(blk > 40); print('blocks to look at (x,y,count):', [(int(x*12), int(y*12), int(blk[y,x])) for y, x in idx])
v = a.copy(); v[~left] = v[~left]//4; pix.write(sys.argv[1]+'/left.png', pix.up(v, 2))
