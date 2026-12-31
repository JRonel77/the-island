"""Tiny PNG + pixel helpers (numpy only). Run with Blender's python, which ships numpy."""
import zlib, struct, numpy as np

def read(path):
    d = open(path, 'rb').read(); assert d[:8] == b'\x89PNG\r\n\x1a\n'
    i = 8; idat = b''; plte = trns = None
    while i < len(d):
        n, t = struct.unpack('>I4s', d[i:i+8]); c = d[i+8:i+8+n]; i += 12+n
        if t == b'IHDR': w, h, bd, ct, _, _, il = struct.unpack('>IIBBBBB', c); assert bd == 8 and il == 0
        elif t == b'IDAT': idat += c
        elif t == b'PLTE': plte = np.frombuffer(c, np.uint8).reshape(-1, 3)
        elif t == b'tRNS': trns = c
    ch = {0:1, 2:3, 3:1, 4:2, 6:4}[ct]; raw = zlib.decompress(idat); st = w*ch
    out = np.zeros((h, st), np.uint8); prev = bytearray(st)
    for y in range(h):
        f = raw[y*(st+1)]; line = bytearray(raw[y*(st+1)+1:(y+1)*(st+1)])
        if f == 1:
            for x in range(ch, st): line[x] = (line[x]+line[x-ch]) & 255
        elif f == 2:
            for x in range(st): line[x] = (line[x]+prev[x]) & 255
        elif f == 3:
            for x in range(st): line[x] = (line[x]+(((line[x-ch] if x>=ch else 0)+prev[x])>>1)) & 255
        elif f == 4:
            for x in range(st):
                a = line[x-ch] if x>=ch else 0; b = prev[x]; c_ = prev[x-ch] if x>=ch else 0
                p = a+b-c_; pa, pb, pc = abs(p-a), abs(p-b), abs(p-c_)
                line[x] = (line[x]+(a if pa<=pb and pa<=pc else b if pb<=pc else c_)) & 255
        out[y] = np.frombuffer(bytes(line), np.uint8); prev = line
    a = out.reshape(h, w, ch)
    if ct == 3: a = plte[a[..., 0]]
    return a

def write(path, a):
    a = np.asarray(a, np.uint8)
    if a.ndim == 2: a = np.repeat(a[..., None], 3, 2)
    h, w, ch = a.shape
    raw = b''.join(b'\0' + a[y].tobytes() for y in range(h))
    ck = lambda t, c: struct.pack('>I', len(c)) + t + c + struct.pack('>I', zlib.crc32(t+c) & 0xffffffff)
    open(path, 'wb').write(b'\x89PNG\r\n\x1a\n' + ck(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, {3:2, 4:6}[ch], 0, 0, 0))
                           + ck(b'IDAT', zlib.compress(raw, 9)) + ck(b'IEND', b''))

def up(a, k): return np.repeat(np.repeat(a, k, 0), k, 1)

FONT = {k: v.split() for k, v in {
'0':'111 101 101 101 111','1':'010 110 010 010 111','2':'111 001 111 100 111','3':'111 001 111 001 111','4':'101 101 111 001 001','5':'111 100 111 001 111','6':'111 100 111 101 111','7':'111 001 010 010 010','8':'111 101 111 101 111','9':'111 101 111 001 111',
'A':'010 101 111 101 101','B':'110 101 110 101 110','C':'011 100 100 100 011','D':'110 101 101 101 110','E':'111 100 110 100 111','F':'111 100 110 100 100','G':'011 100 101 101 011','H':'101 101 111 101 101','I':'111 010 010 010 111','J':'001 001 001 101 010','K':'101 101 110 101 101','L':'100 100 100 100 111','M':'101 111 111 101 101','N':'110 101 101 101 101','O':'010 101 101 101 010','P':'110 101 110 100 100','Q':'010 101 101 111 011','R':'110 101 110 101 101','S':'011 100 010 001 110','T':'111 010 010 010 010','U':'101 101 101 101 111','V':'101 101 101 101 010','W':'101 101 111 111 101','X':'101 101 010 101 101','Y':'101 101 010 010 010','Z':'111 001 010 100 111',
'-':'000 000 111 000 000','.':'000 000 000 000 010',':':'000 010 000 010 000','/':'001 001 010 100 100','%':'101 001 010 100 101','#':'101 111 101 111 101','(':'010 100 100 100 010',')':'010 001 001 001 010','=':'000 111 000 111 000','+':'000 010 111 010 000',' ':'000 000 000 000 000'}.items()}
def text(img, x, y, s, col=(255,255,255), k=2):
    for ch in str(s).upper():
        for j, row in enumerate(FONT.get(ch, FONT[' '])):
            for i, b in enumerate(row):
                if b == '1': img[max(0,y+j*k):y+j*k+k, max(0,x+i*k):x+i*k+k] = col
        x += 4*k
    return x
def ruled(a, x0, y0, w, h, k, step=10):
    m = 26; o = np.full((h*k+m, w*k+m, 3), 30, np.uint8); o[m:, m:] = up(a[y0:y0+h, x0:x0+w], k)[:h*k, :w*k]
    for x in range((x0+step-1)//step*step, x0+w, step):
        o[m-6:m, m+(x-x0)*k] = 255
        if x % (2*step) == 0: text(o, m+(x-x0)*k-10, 6, x)
        o[m::6, m+(x-x0)*k] = 255 - o[m::6, m+(x-x0)*k]//2
    for y in range((y0+step-1)//step*step, y0+h, step):
        o[m+(y-y0)*k, m-6:m] = 255; text(o, 0, m+(y-y0)*k-4, y); o[m+(y-y0)*k, m::6] = 255 - o[m+(y-y0)*k, m::6]//2
    return o
