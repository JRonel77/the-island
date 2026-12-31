"""The picture of the program: the hut on its island. Drawn at 16, 20, 24 and 32 real pixels; larger sizes repeat pixels and never smooth them."""
import sys, struct, zlib, numpy as np
from sprite import *; import art_home
def small(n):
    k = n/32; s = Spr(n, n); E = lambda y, rx, ry: s.disc(n/2, y*k, rx*k, ry*k); d = s.disc(n/2, n/2, n/2-1); s.fill(d, 'te0'); s.fill(E(21, 13.8, 8) & d, 'te1'); s.fill(E(20.6, 12.6, 6.8) & d, 'wh3'); s.fill(E(20, 11.8, 6.2) & d, 'sa0'); s.fill(E(19.4, 10.2, 5) & d, 'gr3'); s.fill(E(18.6, 8, 3.6) & d, 'gr4')
    p = np.pad(d, 1); near = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]; h = art_home.everything()['i_hut'].trim(); h.ox = h.oy = 0; s.blit(h, n//2-h.w//2, max(1, round(20.5*k)-h.h+(2 if n < 24 else 0))); s.fill(near & ~d, 'ln0'); return s.rgba()
def at(n):
    b = next(q for q in (32, 24, 20, 16) if n % q == 0); return small(b).repeat(n//b, 0).repeat(n//b, 1)
def png(a):
    raw = b''.join(b'\0'+r.tobytes() for r in a); c = lambda t, b: struct.pack('>I', len(b))+t+b+struct.pack('>I', zlib.crc32(t+b)); return b'\x89PNG\r\n\x1a\n'+c(b'IHDR', struct.pack('>IIBBBBB', a.shape[1], a.shape[0], 8, 6, 0, 0, 0))+c(b'IDAT', zlib.compress(raw, 9))+c(b'IEND', b'')
def dib(a):                                               # the older kind of icon picture that every Windows reads at small sizes
    n = len(a); row = (n+31)//32*4; q = a[::-1, :, [2, 1, 0, 3]].tobytes(); m = b''.join(np.packbits(r[:, 3] == 0).tobytes().ljust(row, b'\0') for r in a[::-1]); return struct.pack('<IiiHHIIiiII', 40, n, 2*n, 1, 32, 0, len(q)+len(m), 0, 0, 0, 0)+q+m
if __name__ == '__main__': open(sys.argv[1], 'wb').write(png(at(256)))
