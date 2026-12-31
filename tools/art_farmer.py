"""The farmer: four facings, every pose drawn as rows of material letters. Mirrored rows go back through shade(),
so light always falls from the upper right. Tools are separate hand-drawn bits placed at the hands."""
import numpy as np
from sprite import *; import art_people as Q
HEAD_F = Q.KEEPER_SE[:12]
HEAD_B = '''
...rrrrrrr..
..rrrrrrrrr.
.rrrrrrrrrrr
.rrrrrrrrrrr
rrrrrrrrrrdd
hhhhhhhhhhh.
hhhhhhhhhhs.
hhhhhhhhhss.
hhhhhhhhhhs.
.hhhhhhhhs..
..hhhhhhs...
...hhhhs....
'''.strip('\n').split('\n')
BODY_F = '''
..tttsstt...
.ttattttatt.
.ttattttatt.
..taaaaaat..
..aaaaaaaa..
..aaaaaaaa..
..aaPPPPaa..
..aaPPPPaa..
..aaaaaaaa..
..aaaaaaaa..
'''.strip('\n').split('\n')
BODY_B = '''
..tttttttt..
.ttattttatt.
.tttattattt.
..ttaaaatt..
..tttaattt..
..aaaaaaaa..
..aaaPaPaa..
..aaaaPaaa..
..aaaaaaaa..
..aaaaaaaa..
'''.strip('\n').split('\n')
MATS = dict(r='red', h='hair', s='skin', t='teal', a='cream', b='brown', o='boots'); FIX = dict(e='ln0', c='rp3', m='rp2', d='rp0', P='wh1', E='rp3')
CW, CH, BX, BY = 34, 44, 11, 12              # work grid, and where the 12 x 26 figure sits in it
STEP = (2, 1, -1, -2, -1, 1); LIFT = (0, 0, 0, 0, 2, 1); BOB = (0, 0, 1, 0, 0, 1)
class Rows:
    def __init__(s): s.g = [['.']*CW for _ in range(CH)]
    def put(s, rows, x, y):
        for j, r in enumerate(rows):
            for i, ch in enumerate(r):
                if ch != '.': s.g[y+j][x+i] = ch
    def dot(s, x, y, ch):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < CW and 0 <= y < CH: s.g[y][x] = ch
    def limb(s, x0, y0, x1, y1, ch, end, n_end=2):
        """two pixels thick, hand at the end"""
        n = int(max(abs(x1-x0), abs(y1-y0), 1))
        for i in range(n+1):
            t = i/n; x, y = x0+(x1-x0)*t, y0+(y1-y0)*t; c = end if i > n-n_end else ch; s.dot(x, y, c)
            if abs(x1-x0) > abs(y1-y0): s.dot(x, y+1, c)
            else: s.dot(x+1, y, c)
def leg(g, x, dx, dy, lift):
    """short trousers and a boot; the hip stays, the foot moves"""
    top = BY+22; foot = BY+25+dy-lift
    for y in range(top, foot-1): t = (y-top)/max(foot-1-top, 1); X = x+int(round(dx*t)); g.put(['bbb'], X, y)
    g.put(['ooo'], x+dx, foot-1); g.put(['oooo'], x+dx, foot)
def figure(back=False, bob=0, legs=((0,0,0),(0,0,0)), arms=None, blink=False, swing=None, look=0):
    """arms: hand offset of the screen-left and screen-right arm. swing: one point both hands hold"""
    g = Rows(); leg(g, BX+2, *legs[0]); leg(g, BX+7, *legs[1]); y0 = BY-bob; far = None
    if swing and back: far = swing
    if far: [g.limb(BX+x, y0+14, BX+far[0]+d, y0+far[1], 't', 's') for x, d in ((1, 0), (9, 1))]
    g.put(BODY_B if back else BODY_F, BX, y0+12)
    if not swing:
        a, b = arms or ((0, 0), (0, 0)); g.limb(BX+0, y0+14, BX+0+a[0], y0+20+a[1], 't', 's'); g.limb(BX+10, y0+14, BX+10+b[0], y0+20+b[1], 't', 's')
    head = [r for r in (HEAD_B if back else HEAD_F)]
    if blink and not back: head[7] = head[7].replace('e', 's'); head[8] = head[8].replace('e', 'h')
    g.put(head, BX+look, y0)
    if swing and not back: [g.limb(BX+x, y0+14, BX+swing[0]+d, y0+swing[1], 't', 's') for x, d in ((1, 0), (9, 1))]
    return g
def paint(g, flip):
    rows = [''.join(r[::-1] if flip else r) for r in g.g]; t = Q.shade(rows, MATS, FIX); t.ox = 1+(CW-(BX+6) if flip else BX+6); t.oy = 1+BY+25; return t
# ---------- tools: (rows, grip x, grip y) for each direction the tool can point, drawn facing right
HW, HM, HD = 'wl4', 'wl2', 'ln3'; K = dict(d='sk0', s='sk1', S='sk2', W='wh3', h=HW, m=HM, k=HD, r='rp1', R='rp3')
AXE = dict(back=(['.sSW....','dsSWW...','dsSWW...','.dhs....','..hm....','..hm....','...hm...','...hm...','....hm..','....hm..','.....hm.','.....hm.','......hm'], 7, 12),
           up=(['..dsSW.','..dsSWW','..dsSWW','..hsSW.','..hm...','..hm...','.hm....','.hm....','.hm....','hm.....','hm.....','hm.....'], 0, 11),
           fwd=(['.........dd..','hhh......sss.','mmmhhhhhhsss.','...mmmmmmSSSs','.........SSSS','........WWWWW','.........WWW.'], 0, 2))
HOE = dict(back=(['.dsS....','.dhsS...','..hmSW..','..hm.W..','..hm....','...hm...','...hm...','....hm..','....hm..','.....hm.','.....hm.','......hm'], 7, 11),
           up=(['..dsSS.','..hmsSS','..hm.SW','..hm..W','.hm....','.hm....','.hm....','.hm....','hm.....','hm.....','hm.....','hm.....'], 0, 11),
           fwd=(['...........d.','hhhh......dss','mmmmhhhhhhhsS','....mmmmmmmsS','..........sSS','..........SSW','..........WW.'], 0, 2))
HAMMER = dict(back=(['dsss....','dssSSS..','.hmSSW..','..hm....','..hm....','...hm...','...hm...','....hm..','.....hm.','......hm'], 7, 9),
              up=(['dsssSS.','dssSSSW','dssSSSW','..hm...','..hm...','.hm....','.hm....','.hm....','hm.....','hm.....'], 0, 9),
              fwd=(['.........dss.','hhh......ssS.','mmmhhhhhhssS.','...mmmmmmsSS.','.........sSS.','.........SSW.','.........SWW.'], 0, 2))
CAN = (['....hhh......','...h...h.....','..dsssSSs....','..dssSSSs..sW','..dsssSSSssS.','..dssSSSSs...','..ddsssSs....'], 4, 2)
CAN_T = (['...hhh.......','..h...hs.....','.dssSSSs.....','.dsssSSSs....','.ddssSSSSss..','...dsssSs.ssS','.....dss....W'], 4, 2)
CUP = (['sSSW','dsSW','.dS.'], 1, 1); SEED = (['.or','ro.'], 1, 0)
def tool(rows, gx, gy, flip, key=None):
    key = dict(K, **(key or {})); rows = [r.ljust(max(map(len, rows)), '.') for r in rows]
    if flip: rows = [r[::-1] for r in rows]; gx = len(rows[0])-1-gx
    return ascii_spr(rows, key, gx, gy).outline()
def pose(back, flip, kind=None, tdir=None, bob=0, hand=(0, 0), **kw):
    body = paint(figure(back, bob, **kw), flip).outline(); s = Spr(72, 72, 36, 56); 
    if not kind: s.blit(body, 36, 56); return s.trim()
    rows, gx, gy = kind[tdir] if isinstance(kind, dict) else kind; t = tool(rows, gx, gy, flip); hx, hy = hand; x = 36+(hx-6+.0)*(-1 if flip else 1); y = 56+(hy-25)-bob
    if back: s.blit(t, x, y); s.blit(body, 36, 56)
    else: s.blit(body, 36, 56); s.blit(t, x, y); 
    return s.trim()
def farmer():
    """name -> sprite. facings: se sw ne nw"""
    out = {}
    for face, back, flip in (('se', 0, 0), ('sw', 0, 1), ('ne', 1, 0), ('nw', 1, 1)):
        k = -1 if back else 1; out['f_%s_idle0' % face] = pose(back, flip); out['f_%s_idle1' % face] = pose(back, flip, bob=-1 if 0 else 0, arms=((0, -1), (0, -1)), look=0); out['f_%s_blink' % face] = pose(back, flip, blink=True)
        for i in range(6):
            a, b = STEP[i], STEP[(i+3) % 6]; f = lambda q, l: (int(np.sign(q))*(1 if abs(q) > 1 else 0), int(np.sign(q)*k) if abs(q) > 1 else 0, l); A = (a, 0 if a*k > 0 else -1); B = (b, 0 if b*k > 0 else -1)
            out['f_%s_walk%d' % (face, i)] = pose(back, flip, bob=BOB[i], legs=(f(a, LIFT[i]), f(b, LIFT[(i+3) % 6])), arms=((-a, -(abs(a) > 1)), (-b, -(abs(b) > 1))))
        for name, T in (('axe', AXE), ('hoe', HOE), ('ham', HAMMER)):
            for i, (d, sw, h, bb) in enumerate((('back', (1, 8), (2, 8), 1), ('up', (8, 7), (9, 7), 1), ('fwd', (12, (17 if name == 'hoe' else 15)-2*back), (13, (18 if name == 'hoe' else 15)-2*back), 0))):
                out['f_%s_%s%d' % (face, name, i)] = pose(back, flip, T, d, bb, h, swing=sw, legs=((-1, 0, 0), (1, 0, 0)))
        for i, c in enumerate((CAN, CAN_T)): out['f_%s_can%d' % (face, i)] = pose(back, flip, c, None, 0, (13, 15+i), swing=(11, 16))
        out['f_%s_sow' % face] = pose(back, flip, SEED, None, 0, (14, 18), swing=(12, 17)); out['f_%s_drink' % face] = pose(back, flip, CUP, None, 0, (9, 10), swing=(8, 12))
    return out
if __name__ == '__main__':
    import sys; F = farmer(); W = 21*30; g = Spr(W, 4*52); g.a[:] = C['gr4']
    for r, face in enumerate(('se', 'sw', 'ne', 'nw')):
        for c, k in enumerate([k for k in F if k.startswith('f_'+face)]): g.blit(F[k], 16+c*30, r*52+44)
    print(len(F)); im = RGB[g.a]; pix.write(sys.argv[1]+'/farmer1.png', pix.up(im[:, :9*30+4], 5)); pix.write(sys.argv[1]+'/farmer2.png', pix.up(im[:, 9*30:], 4))
