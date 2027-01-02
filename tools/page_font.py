"""Turns the letters of tools/font.py into a web font for the headings of the guide page. Ten pixels to the line, so 20, 30, 40 pixels high stay sharp: python3 tools/page_font.py <file.ttf>"""
import sys, struct, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import font
U = 100 # one pixel of a letter
def outline(rows): # the edge of all filled pixels together, so no thin lines show between them
    on, E = {(x, y) for y, r in enumerate(rows) for x, c in enumerate(r) if c == '#'}, {}
    for x, y in on:
        for dx, dy, a, b in ((0, -1, (x, y), (x+1, y)), (1, 0, (x+1, y), (x+1, y+1)), (0, 1, (x+1, y+1), (x, y+1)), (-1, 0, (x, y+1), (x, y))):
            if (x+dx, y+dy) not in on: E.setdefault(a, []).append(b)
    out = []
    while E:
        a = min(E); p, d, c = a, None, []
        while True:
            L = E[p]; q = L[0] if len(L) == 1 or d is None else min(L, key=lambda q: -(d[0]*(q[1]-p[1])-d[1]*(q[0]-p[0]))); L.remove(q)
            if not L: del E[p]
            e = (q[0]-p[0], q[1]-p[1])
            if e != d: c.append(p)
            p, d = q, e
            if p == a: break
        out.append([(x*U, (7-y)*U) for x, y in c])
    return out
def glyf(cs):
    if not cs: return b'', (0, 0, 0, 0)
    P = [p for c in cs for p in c]; X, Y = [p[0] for p in P], [p[1] for p in P]; box = (min(X), min(Y), max(X), max(Y)); ends, n = [], -1
    for c in cs: n += len(c); ends.append(n)
    dx = [b-a for a, b in zip([0]+X, X)]; dy = [b-a for a, b in zip([0]+Y, Y)]
    b = struct.pack('>hhhhh', len(cs), *box)+struct.pack('>%dH' % len(ends), *ends)+struct.pack('>H', 0)+bytes([1]*len(P))+struct.pack('>%dh' % len(dx), *dx)+struct.pack('>%dh' % len(dy), *dy); return b+bytes(-len(b) % 4), box
def ttf():
    ch = sorted((c for c in font.F if len(c) == 1), key=ord); G = [([], 500)]+[(outline(font.F[c]), (max(map(len, font.F[c]))+1)*U) for c in ch]; g, loca, H, boxes = b'', [0], [], []
    for cs, w in G: b, box = glyf(cs); g += b; loca.append(len(g)); H.append((w, box[0])); boxes += [box] if cs else []
    n = len(G); bb = [min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)]; seg, i = [], 0
    while i < len(ch): # runs of letters that follow each other
        j = i
        while j+1 < len(ch) and ord(ch[j+1]) == ord(ch[j])+1: j += 1
        seg.append((ord(ch[i]), ord(ch[j]), (i+1-ord(ch[i])) % 65536)); i = j+1
    seg.append((65535, 65535, 1)); k = len(seg); import math; e = int(math.log2(k)); s4 = struct.pack('>HHHH', 2*k, 2*2**e, e, 2*k-2*2**e)+b''.join(struct.pack('>H', s[1]) for s in seg)+b'\0\0'+b''.join(struct.pack('>H', s[0]) for s in seg)+b''.join(struct.pack('>H', s[2]) for s in seg)+bytes(2*k); cmap = struct.pack('>HHHHL', 0, 1, 3, 1, 12)+struct.pack('>HHH', 4, 6+len(s4), 0)+s4
    names = [(1, 'The Island'), (2, 'Regular'), (3, 'The Island letters 1'), (4, 'The Island'), (5, 'Version 1.0'), (6, 'TheIsland-Regular')]; st, rec = b'', b''
    for i, t in names: q = t.encode('utf-16-be'); rec += struct.pack('>HHHHHH', 3, 1, 1033, i, len(q), len(st)); st += q
    T = {'cmap': cmap, 'glyf': g, 'head': struct.pack('>LLLLHHQQhhhhHHhhh', 0x10000, 0x10000, 0, 0x5F0F3CF5, 3, 1000, 0, 0, *bb, 0, 8, 2, 1, 0), 'hhea': struct.pack('>LhhhHhhhhhh4hhH', 0x10000, 900, -200, 0, max(w for w, _ in H), 0, 0, bb[2], 1, 0, 0, 0, 0, 0, 0, 0, n), 'hmtx': b''.join(struct.pack('>Hh', *h) for h in H), 'loca': struct.pack('>%dL' % (n+1), *loca), 'maxp': struct.pack('>LH13H', 0x10000, n, 200, 30, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0, 0), 'name': struct.pack('>HHH', 0, len(names), 6+len(rec))+rec+st,
         'OS/2': struct.pack('>HhHHHhhhhhhhhhhh10sLLLL4sHHHhhhHHLLhhHHH', 4, 500, 400, 5, 0, 500, 500, 0, 100, 500, 500, 0, 400, 100, 300, 0, bytes(10), 1, 0, 0, 0, b'ISLE', 64, ord(ch[0]), min(ord(ch[-1]), 65535), 900, -200, 0, 900, 200, 1, 0, 500, 700, 0, 32, 1), 'post': struct.pack('>LLhhLLLLL', 0x30000, 0, -100, 100, 0, 0, 0, 0, 0)}
    def chk(b): b += bytes(-len(b) % 4); return sum(struct.unpack('>%dL' % (len(b)//4), b)) & 0xFFFFFFFF
    m = len(T); e = int(math.log2(m)); off, tab, body = 12+16*m, b'', b''
    for t in sorted(T): b = T[t]; tab += t.encode()+struct.pack('>LLL', chk(b), off+len(body), len(b)); body += b+bytes(-len(b) % 4)
    f = struct.pack('>LHHHH', 0x10000, m, 16*2**e, e, 16*m-16*2**e)+tab+body; a = (0xB1B0AFBA-chk(f)) & 0xFFFFFFFF; i = 12+16*m+body.index(T['head'])+8; return f[:i]+struct.pack('>L', a)+f[i+4:]
if __name__ == '__main__': pathlib.Path(sys.argv[1]).write_bytes(ttf()); print(len(ttf()))
