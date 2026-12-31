"""Width of thin dark lines: full width at half depth of dark valleys, across both axes."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pix
a = pix.read('reference/original.png').astype(float)[..., :3]; g = a[...,0]*.299+a[...,1]*.587+a[...,2]*.114
def valleys(G, depth=28):
    out = []
    for row in G:
        n = len(row)
        for x in range(4, n-4):
            if row[x] <= row[x-1] and row[x] < row[x+1]:
                l = x
                while l > 0 and x-l < 7 and row[l-1] >= row[l]: l -= 1
                r = x
                while r < n-1 and r-x < 7 and row[r+1] >= row[r]: r += 1
                sh = min(row[l], row[r])
                if sh-row[x] < depth: continue
                half = (sh+row[x])/2; i = x
                while row[i] < half: i -= 1
                L = i + (row[i]-half)/(row[i]-row[i+1]); i = x
                while row[i] < half: i += 1
                Rr = i - (row[i]-half)/(row[i]-row[i-1]); out.append(Rr-L)
    return np.array(out)
for n,(x0,y0,x1,y1) in {'whole':(0,0,474,711),'roof tiles':(150,60,300,200),'bench':(180,520,320,635),'fence':(300,505,390,580),'tree':(0,295,80,440),'canopy':(370,315,474,470),'table':(15,430,80,495)}.items():
    s = g[y0:y1, x0:x1]; v = np.concatenate([valleys(s), valleys(s.T)])
    print('%-10s n=%5d  dark line width px: p10 %.2f  median %.2f  p75 %.2f  p90 %.2f' % (n, len(v), *np.percentile(v,[10,50,75,90])))
