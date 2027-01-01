"""Every building turned a quarter: what faced you on the right then faces you on the left. Name of a turned picture: the old one and _t.
Nothing is mirrored as a picture. The same walls, posts and roofs are put up again with the two ground axes swapped,
on the real 14 and 12 pixel axes, and the light still comes from the right: a wall that turns to the left gets the shaded tones, one that turns to the right the lit ones."""
import contextlib, numpy as np
from sprite import *; from iso import *; import iso, art_home as AH, art_store as AS, art_shed as SH, art_yard as AY, art_lodge as LO, art_animals as AA, art_inside as AI, art_side as AW
M = lambda t: {C[a]: C[b] for a, b in (l.split('>') for l in t.split())}
DARK = M('wl5>ws4 wl4>ws3 wl3>ws2 wl2>ws2 wl1>ws1 wl0>ws0 rl4>rl2 rl3>rl1 rl2>rl0 rl1>ws3 pa2>ta2 pa1>ta1 ta2>ta1 ta1>ta0 ta0>ws2 wh3>wh1 wh2>wh0 wh1>wh0 wh0>ws5 sl5>sl3 sl4>sl2 sl3>sl1 sl2>sl0 sl1>ss1 sl0>ss0')
LIGHT = M('ws0>wl0 ws1>wl1 ws2>wl2 ws3>wl3 ws4>wl4 ws5>wl5 ta0>ta2 ta1>pa1 ta2>pa2 ss0>sl0 ss1>sl1 ss2>sl2 rl1>rl3 rl0>rl2 rl2>rl3 sl0>sl2 sl1>sl3 wh0>wh2 wh1>wh2')
def tone(t, m): o = t.copy(); [o.__setitem__(t == a, b) for a, b in m.items()]; return o
MODE = [None, 0]                                                                 # what the wall painters should do now, and how often one was asked
def flips(f, at, stretch=False):
    """logs, stones and thatch know a lit and a shaded side; at: which argument that is"""
    def g(*a, **k):
        if MODE[0]:
            MODE[1] += 1; a = list(a); v = a[at] if len(a) > at else True; v = {'dark': False, 'light': True, 'flip': not v}[MODE[0]]
            if len(a) > at: a[at] = v
            else: k['lit'] = v
            if stretch: a[1] = a[1]*(14/12)
        return f(*a, **k)
    return g
class Turn(Iso):
    A = B = 1.                                                                    # how far the thing reaches along u and v before it is turned
    def __init__(s, w, h, ox, oy): b = int(oy-8*s.A+8*s.B)+12; super().__init__(int(14*s.B+12*s.A)+130, b+int(8*s.A)+60, 65, b); s.raw = False; s.done = []
    def xy(s, u, v): return s.B-v, s.A-u                                          # and uv: back again
    def uv(s, u, v): return s.A-v, s.B-u
    def P(s, u, v, z=0):
        if not s.raw: u, v = s.B-v, s.A-u
        return super().P(u, v, z)
    @contextlib.contextmanager
    def plain(s):
        keep, m = s.raw, MODE[0]; s.raw = True; MODE[0] = None
        try: yield
        finally: s.raw = keep; MODE[0] = m
    def put(s, kind, c, mask, tex, warp=None, gid=None, bias=0., lit=None):
        if s.raw: return super().put(kind, c, mask, tex, warp, gid, bias, lit)
        A, B = s.A, s.B; back = lambda f: lambda u, v, z: f(A-v, B-u, z)
        k, d = {'T': ('T', c), 'R': ('L', B-c if kind == 'R' else 0), 'L': ('R', A-c if kind == 'L' else 0), 'Su': ('Sv', (c[0]+c[1]*A, -c[1]) if kind == 'Su' else 0), 'Sv': ('Su', (c[0]+c[1]*B, -c[1]) if kind == 'Sv' else 0)}[kind]
        mode = None if kind == 'T' else 'flip' if kind[0] == 'S' else 'dark' if kind == 'R' or lit is False else 'light'; hand = None if lit is False or kind == 'T' else DARK if kind == 'R' else LIGHT if kind == 'L' else None
        def paint(u, v, z):
            MODE[:] = [mode, 0]
            try: t = tex(A-v, B-u, z) if callable(tex) else np.full(u.shape, ci(tex))
            finally: n = MODE[1]; MODE[0] = None
            return tone(np.asarray(t), hand) if hand and not n else np.asarray(t)
        with s.plain(): return super().put(k, d, back(mask), paint, (lambda u, v: warp(A-v, B-u)) if warp else None, gid, bias, lit)
    def box(s, u0, v0, u1, v1, z0, z1, top, right, left, hi=None, hil=None, gid=None, occ=True):
        if s.raw: return super().box(u0, v0, u1, v1, z0, z1, top, right, left, hi, hil, gid, occ)
        if hil and not hi: hi, hil = ('wl5' if hil[:2] == 'ws' else hil), None
        n = len(s.occ); t = (lambda u, v, z: top(s.A-v, s.B-u, z)) if callable(top) else top
        with s.plain(): g = super().box(s.B-v1, s.A-u1, s.B-v0, s.A-u0, z0, z1, t, right, left, hi, hil, gid, occ)
        s.done += s.occ[n:]; del s.occ[n:]; return g
    def cap(s, kind, c, a0, z0, r, seed=0):
        with s.plain(): return super().cap('L', s.B-c, s.A-a0, z0, r, seed) if kind == 'R' else super().cap('R', s.A-c, s.B-a0, z0, r, seed)
    def post(s, u, v, *a, **k):
        u, v = s.xy(u, v)
        with s.plain(): super().post(u, v, *a, **k)
    def stamp(s, u, v, z, *a, **k):
        u, v = s.xy(u, v)
        with s.plain(): super().stamp(u, v, z, *a, **k)
    def sprite(s, o, u, v, z=0):
        u, v = s.xy(u, v)
        with s.plain(): super().sprite(o, u, v, z)
    def shadows(s):
        A, B = s.A, s.B; s.occ = s.done+[('T', o[1], B-o[5], B-o[4], A-o[3], A-o[2]) if o[0] == 'T' else ('Sv' if o[0] == 'Su' else 'Su', (o[1][0]+o[1][1]*(A if o[0] == 'Su' else B), -o[1][1]), B-o[5], B-o[4], A-o[3], A-o[2]) for o in s.occ]; return super().shadows()
def whole(q):
    """without specks: a part of fewer than eight pixels that touches nothing is a rounding slip, not a thing"""
    m = q.a >= 0; seen = np.zeros_like(m)
    for j, i in zip(*np.where(m)):
        if seen[j, i]: continue
        st = [(j, i)]; seen[j, i] = True; part = []
        while st:
            y, x = st.pop(); part.append((y, x))
            for b, a in ((y+1, x), (y-1, x), (y, x+1), (y, x-1)):
                if 0 <= b < q.h and 0 <= a < q.w and m[b, a] and not seen[b, a]: seen[b, a] = True; st.append((b, a))
        if len(part) < 8:
            for y, x in part: q.a[y, x] = -1
    return q.trim()
def turned(A, B, f):
    """draw f once more, turned. A, B: its length along u and along v"""
    kind = type('Turn', (Turn,), dict(A=A, B=B)); new = dict(Iso=kind, logs=lambda g: flips(g, 2), stones=lambda g: flips(g, 2), thatch=lambda g: flips(g, 2, True)); keep = []
    for m in (AH, AS, SH, AY, LO, AA, AI, AW):
        for n, g in new.items():
            if n in m.__dict__: keep.append((m, n, m.__dict__[n])); setattr(m, n, g if n == 'Iso' else g(m.__dict__[n]))
    try: return f()
    finally: [setattr(m, n, q) for m, n, q in keep]
def pens():
    """the fences are drawn again for the turned pen, with the gate on the left; what stands inside is turned piece by piece"""
    P = {}; GU, GV, DU, DV = AA.GU, AA.GV, AA.DU, AA.DV
    for n, f, U, V in (('gp', AA.rails, GU, GV), ('dp', AA.wicker, DU, DV)):
        P[n+'_side'] = f(V, U, (0, 0), (V, 0)); q = P[n+'_back'] = f(V, U, (V, 0), (V, U)); q.ox += int(14*V); q.oy -= int(8*V); P[n+'_front'] = f(V, U, (0, 0), (0, U), (.36, .64)); q = P[n+'_left'] = f(V, U, (0, U), (V, U)); q.ox += int(12*U); q.oy += int(8*U)
    P.update(gp_ground=AA.ground(GV, GU, 5, (GV-2.8, GU-2.3, .8, 1.4)), dp_ground=AA.ground(DV, DU, 8, (DV-1.5, DU-1.4, .7, .9)), gp_byre=turned(2., 1.05, AA.byre), dp_coop=turned(1.1, .9, AA.coop))
    for k in (0, 1): P['gp_trough%d' % k] = turned(1.7, .32, lambda: AA.trough(1.7, .32, k)); P['gp_rack%d' % k] = AA.rack(k, True); P['dp_basin%d' % k] = turned(1., .44, lambda: AA.trough(1., .44, k, 5)); P['dp_dish%d' % k] = AA.dish(k)
    for k, L in AA.PARTS.items():
        U, V = (GU, GV) if k == 'goat_pen' else (DU, DV); P['site_'+k] = site_(U, V)
        for st in range(4):
            s = Spr(220, 200, 40, 130); s.blit(P[k[0]+'p_ground'], s.ox, s.oy)
            for n, u, v, A, B in L: n += str(st & 1) if n in ('gp_rack', 'dp_dish') else str(st >> 1) if n in ('gp_trough', 'dp_basin') else ''; u, v = V-v-B, U-u-A; s.blit(P[n], s.ox+round(14*u+12*v), s.oy+round(8*(v-u)))
            P[k+str(st)] = s.trim()
        P['sh_b_'+k] = AA.pen_shadow(k, True)
    return P
site_ = lambda U, V, stage=0: AH.site(U, V, stage, t=True)
def everything():
    P = {}; B1, B2 = AH.BAY, AI.CBAY; hw = LO.HEARTHBOX
    for n in (0, 1, 2):
        x = '_x%d' % n if n else ''; h, s, t, c = 2.5+B1*n, 2.3+B1*n, 2.3+B1*n, 4.65+B2*n
        P.update({'hut'+x: turned(2.7, h, lambda: AH.hut(n)), 'hut_in'+x: turned(2.7, h, lambda: AI.hut_in(n)), 'hut_front'+x: turned(2.7, h, lambda: AI.hut_front(n)), 'shed_in'+x: turned(3., s, lambda: AI.shed_in(n)), 'shed_front'+x: turned(3., s, lambda: AI.shed_front(n)), 'storehouse'+x: turned(2.6, t, lambda: AS.storehouse(2, n))}); P.update({'shed%d%s' % (k, x): turned(3., s, lambda: SH.shed(k, n)) for k in range(8)})
        L = lambda f: turned(4., c, lambda: AI.lodge(n, f)); P.update({'cabin3'+x: L(lambda: LO.cabin('3')), 'cabin3c'+x: L(lambda: LO.cabin('3', 'c')), 'cabin3c_lit'+x: L(lambda: LO.cabin('3', 'c', True)), 'cabin_in'+x: L(LO.inside), 'cabin_inc'+x: L(lambda: LO.inside('c')), 'cabin_front'+x: L(LO.front)}); P.update({'cabin_inf%d%s' % (i, x): L(lambda: LO.inside('c', i)) for i in range(3)})
        P.update({'sh_b_hut'+x: AH.shadow(h, 2.7, 44), 'sh_b_shed'+x: AH.shadow(s, 3., 60), 'sh_b_storehouse'+x: AH.shadow(t, 2.6, 74), 'sh_b_cabin_base'+x: AH.shadow(c, 4., 62)})
        if n: continue
        for st in ('1', '1w'): P['cabin'+st] = L(lambda: LO.cabin(st))
        for st, ch in [(a, b) for a in ('2', '2r', '3') for b in ('', 'h', 'c')]: P['cabin'+st+ch] = whole(L(lambda: LO.cabin(st, ch)))
        P['cabin_inh'] = L(lambda: LO.inside('h')); P['hearth_box'] = LO.hearth_box(P['cabin_in'], P['cabin_inc'], 4.65-hw[1]-hw[3], 4.-hw[0]-hw[2])
    P.update({k: turned(1.9, 1.5, lambda: AS.pan(q)) for k, q in (('salt_pan', ''), ('salt_pan_full', 'full'), ('salt_pan_salt', 'salt'))}); P.update({k: AS.rack(q, True) for k, q in (('drying_rack', ''), ('drying_rack_fish', 'fish'), ('drying_rack_logs', 'logs'))})
    P.update(compost_heap=AY.heap_box('', True), compost_heap_full=AY.heap_box('full', True), compost_heap_ripe=AY.heap_box('ripe', True), oven=AY.oven(False, True), oven_hot=AY.oven(True, True), kiln=LO.kiln(False, True), kiln_hot=LO.kiln(True, True), site_shed1=SH.frame(True))
    for k, U, V in (('hut', 2.7, 2.5), ('shed', 3., 2.3), ('storehouse', 2.6, 2.3), ('cabin_base', 4., 4.65), ('oven', 1.7, 1.5), ('kiln', 1.7, 1.5), ('hut_bay', 2.7, B1), ('shed_bay', 3., B1), ('store_bay', 2.6, B1), ('cabin_bay', 4., B2)): P['site_'+k] = site_(U, V)
    P['site_hut1'] = site_(2.7, 2.5, 1)
    for k, U, V in (('hut_bay', 2.7, B1), ('shed_bay', 3., B1), ('store_bay', 2.6, B1), ('cabin_bay', 4., B2)): P['site_'+k+'1'] = site_(U, V, 1); P['sh_b_'+k] = AH.shadow(V, U, 1)
    P['site_storehouse1'] = turned(2.6, 2.3, lambda: AS.storehouse(1)); P.update(pens())
    P.update(sh_b_drying_rack=AH.shadow(.8, 1.7, 26), sh_b_salt_pan=AH.shadow(1.5, 1.9, 5), sh_b_compost_heap=AH.shadow(1.1, 1.3, 14), sh_b_oven=AH.shadow(1.5, 1.7, 26), sh_b_kiln=AH.shadow(1.5, 1.7, 36))
    P = {k+'_t': q for k, q in P.items()}; return P
if __name__ == '__main__':
    import sys; P = everything(); AH.sheet(P, sys.argv[1], 760, 2, [k for k in P if any(k.startswith(a) for a in sys.argv[2:])] or None)
