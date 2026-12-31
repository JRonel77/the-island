import numpy as np
from sprite import *
MAT = dict(skin=('rp4','rp5','rp5'), hair=('ln3','wl0','bk2'), teal=('sk1','te0','te1'), cream=('wh0','wh1','wh2'), brown=('ws0','ws2','ws3'), boots=('ln0','ln3','wl1'), red=('rp0','rp2','rp3'), gold=('or1','or3','or5'), shirt=('wl1','wl3','wl4'))
def shade(rows, mats, fixed, left=.34):
    """rows of material letters -> tones: left third of every material run dark, last pixel light. fixed letters keep one colour"""
    w = max(map(len, rows)); t = Spr(w+2, len(rows)+2, w//2+1, len(rows)+1)
    for y, r in enumerate(rows):
        r = r.ljust(w, '.'); xs = [i for i,ch in enumerate(r) if ch != '.']
        if not xs: continue
        x = 0
        while x < w:
            ch = r[x]; e = x
            while e < w and r[e] == ch: e += 1
            if ch in mats:
                lo, mid, hi = MAT[mats[ch]]; a, b = min(i for i in range(w) if r[i] == ch), max(i for i in range(w) if r[i] == ch); n = b-a+1
                for i in range(x, e): q = (i-a)/max(n,1)+(0,.07,.02,-.06,.05)[(y*3+n)%5]*(n > 6); t.px(i+1, y+1, lo if q < left and n > 2 else hi if i == b and n > 3 else mid)
            elif ch in fixed:
                for i in range(x, e): t.px(i+1, y+1, fixed[ch])
            x = e
    return t
KEEPER_SE = '''
..rrrrrrr...
.rrrrrrrrr..
rrrrrrrrrrr.
rrrrrrrrrrrr
.ddddddddddd
hhhhshhhshh.
hhhsssssssh.
hhsssessses.
hhsssessses.
.hscsssssc..
..ssssmsss..
...ssssss...
..tttsstt...
.ttattttatt.
.ttattttatt.
tttaaaaaattt
ttaaaaaaaatt
ttaaaaaaaatt
ttaaPPPPaatt
ssaaPPPPaass
ssaaaaaaaass
..aaaaaaaa..
..bbbb.bbb..
..bbb..bbb..
..ooo..ooo..
..oooo.oooo.
'''.strip('\n').split('\n')
def keeper():
    t = shade(KEEPER_SE, dict(r='red',h='hair',s='skin',t='teal',a='cream',b='brown',o='boots'), dict(e='ln0',c='rp3',m='rp2',d='rp0',P='wh1'))
    # round 3: cap seam and shine, loose hair, apron pocket and fold, boot shine
    for x,y,c in ((9,2,'rp4'),(10,2,'rp4'),(11,3,'rp4'),(7,2,'rp1'),(6,3,'rp1'),(2,8,'ws0'),(3,7,'wl1'),(5,7,'wl1'),(6,7,'wl2'),(6,18,'sl3'),(7,18,'sl3'),(8,18,'sl3'),(9,18,'sl3'),(6,19,'sl3'),(9,19,'wh1'),(8,21,'wh1'),(4,21,'sl2'),(10,25,'wl2')): t.px(x, y, c)
    return t.outline()
MAT.update(furw=('wh1','wh2','wh3'), furo=('or1','or2','or3'), furb=('wl0','wl1','wl2'), green=('pl1','pl2','pl3'), slate=('ln1','sk0','sk1'), pink=('rp2','rp4','rp5'), purple=('ss0','ss2','rs3'))
R = lambda t: t.strip('\n').split('\n')
RABBIT = R('''
...ww...ww..
..wwPw..wPw.
..wwPw..wPw.
..wwPw..wPw.
..wwPw..wPw.
...www.www..
..wwwwwwwww.
.wwwwwwwwwww
.wwwwwwwwwww
.wwwwewwwew.
.wwwwewwwew.
.wwcwwwnwwc.
..wwwwwwwww.
...wwwwwww..
...kkkkkkk..
..rrrrrrrr..
.wrrrrrrrrw.
.wrrrrrrrrw.
.wwrrrrrrww.
..rrrrrrrrr.
..rrrrrrrrr.
.rrrrrrrrrrr
.rLrLrLrLrLr
...ww..ww...
...ww..ww...
...www.www..
''')
FOX_BACK = R('''
.oo.....oo.....
.oDo...oDo.....
.ooo...ooo.....
.ooooooooo.....
ooooooooooo....
ooooooooooo....
ooooooooooo....
ooooooooooo....
ooooooooooo....
.ooooooooo.....
..ooooooo......
.yyyyyyyyy.....
.sssssssss.....
sssssssssss....
sssssssssss....
sssssssssss....
sssssssssss.ww.
sssssssssssowww
oosssssssoooow.
oossssssooooo..
..sssssooooo...
..sssssoooo....
..ssssssoo.....
...ddd.ddd.....
...ddd.ddd.....
...ddd.ddd.....
''')
BEAR = R('''
..bb......bb..
.bbbb....bbbb.
.bPbbbbbbbbPb.
.bbbbbbbbbbbb.
bbbbbbbbbbbbb.
bbbbbbbbbbbbb.
bbebbbebbbbbb.
bbebbbebbbbbb.
bMMMMMbbbbbbb.
bMMnMMMbbbbb..
.MMMMMMbbbbb..
..MMMMbbbbb...
.gggggggggg...
gggggggggggg..
bbggggggggbbb.
bbbbtttttbbbbb
bbbtttttttbbbb
bbbtttttttbbbb
bbbtttttttbbbb
bbbtttttttbbb.
.bbtttttttbb..
..btttttttbb..
..bbbbbbbbbb..
..bbbb.bbbbb..
..bbbb.bbbbb..
.bbbbb.bbbbb..
''')
FROG = R('''
.gg......gg.
gWegg..ggWeg
geeggggggeeg
gggggggggggg
gggggggggggg
gllllllllllg
.gglgggglgg.
..gggggggg..
..yyyyyyyy..
.yyyyyyyyyy.
.gyyyyByyyg.
.gyyyyyyyyg.
.ggyyyByygg.
..yyyyyyyy..
..yyyyyyyy..
...gg..gg...
..ggg..ggg..
.gggg..gggg.
''')
def rabbit(): return shade(RABBIT, dict(w='furw',r='red',k='gold'), dict(P='rp4',e='ln0',c='rp5',n='rp2',L='wh2')).outline()
def fox_back(): return shade(FOX_BACK, dict(o='furo',y='gold',s='slate',d='brown',w='furw'), dict(D='ln3')).outline()
def bear(): return shade(BEAR, dict(b='furb',g='red',t='cream'), dict(P='sl2',M='ta2',e='ln0',n='ln0')).outline()
def frog(): return shade(FROG, dict(g='green',y='gold'), dict(W='wh3',e='ln0',l='pl0',B='wl1')).outline()
