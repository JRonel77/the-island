"""Packs the game as a Windows program: python3 tools/pack_windows.py <unpacked electron win32-x64 folder> <empty work folder>
Result: send/The Island for Windows.zip. Nothing is compiled; Electron's own program is renamed and gets this game's icon and description."""
import sys, struct, shutil, pathlib, zipfile, time
from art_appicon import at, png, dib
ROOT = pathlib.Path(__file__).resolve().parent.parent; NAME, VER = 'The Island', (0, 4, 0, 0); t0 = time.time()
def leaves(b):                                            # every resource: (kind, name, language) -> where its size and place are written
    pe = struct.unpack_from('<I', b, 60)[0]; assert b[pe:pe+4] == b'PE\0\0'; nsec, osz = struct.unpack_from('<H', b, pe+6)[0], struct.unpack_from('<H', b, pe+20)[0]; opt = pe+24; assert struct.unpack_from('<H', b, opt)[0] == 0x20b; dirs = opt+112; rva = struct.unpack_from('<I', b, dirs+16)[0]; S = [struct.unpack_from('<IIII', b, opt+osz+40*i+8) for i in range(nsec)]
    off = lambda r: next(p+r-v for vs, v, rs, p in S if v <= r < v+max(vs, rs)); base = off(rva); out = {}
    def walk(o, key):
        a, c = struct.unpack_from('<HH', b, base+o+12)
        for i in range(a+c):
            n, q = struct.unpack_from('<II', b, base+o+16+8*i)
            if n >> 31: p = base+(n & 0x7fffffff); l = struct.unpack_from('<H', b, p)[0]; n = b[p+2:p+2+2*l].decode('utf-16le')
            if q >> 31: walk(q & 0x7fffffff, key+(n,))
            else: r, z = struct.unpack_from('<II', b, base+q); out[key+(n,)] = (base+q, off(r), z)
    walk(0, ()); return out, dirs
def put(b, leaf, data):
    e, p, z = leaf; assert len(data) <= z, ('too large', len(data), z); b[p:p+z] = data.ljust(z, b'\0'); struct.pack_into('<I', b, e+4, len(data))
def node(key, val=b'', kids=(), text=False):
    pad = lambda q: q+b'\0'*(-len(q) % 4); q = pad(b'\0'*6+(key+'\0').encode('utf-16le'))+val
    for k in kids: q = pad(q)+k
    return struct.pack('<HHH', len(q), len(val)//2 if text else len(val), int(text))+q[6:]
def version():
    v = '.'.join(map(str, VER)); s = [node(k, (t+'\0').encode('utf-16le'), text=True) for k, t in dict(FileDescription=NAME, FileVersion=v, InternalName=NAME, OriginalFilename=NAME+'.exe', ProductName=NAME, ProductVersion=v).items()]
    hi, lo = VER[0] << 16 | VER[1], VER[2] << 16 | VER[3]; fixed = struct.pack('<13I', 0xFEEF04BD, 0x10000, hi, lo, hi, lo, 0x3f, 0, 0x40004, 1, 0, 0, 0)
    return node('VS_VERSION_INFO', fixed, [node('StringFileInfo', kids=[node('040904b0', kids=s, text=True)], text=True), node('VarFileInfo', kids=[node('Translation', struct.pack('<HH', 0x409, 1200))], text=True)])
def dress(path):
    b = bytearray(path.read_bytes()); L, dirs = leaves(b); cert = struct.unpack_from('<II', b, dirs+32); print('signature in it:', cert)
    if cert[0]: del b[cert[0]:]; struct.pack_into('<II', b, dirs+32, 0, 0)          # a changed program may not carry the old signature
    done = []
    for key, (e, p, z) in [(k, q) for k, q in L.items() if k[0] == 14]:
        for i in range(struct.unpack_from('<H', b, p+4)[0]):
            o = p+6+14*i; w, h, c, _, planes, bits, size, n = struct.unpack_from('<BBBBHHIH', b, o); w = w or 256; leaf = next(q for k, q in L.items() if k[0] == 3 and k[1] == n); a = at(w); d = dib(a) if w < 256 and len(dib(a)) <= leaf[2] else png(a); put(b, leaf, d); struct.pack_into('<BBHHI', b, o+2, 0, 0, 1, 32, len(d)); done.append(w)
    put(b, next(q for k, q in L.items() if k[0] == 16), version()); path.write_bytes(b); print('icons', done)
if __name__ == '__main__':
    SRC, WORK = map(pathlib.Path, sys.argv[1:3]); out = WORK/NAME; assert not out.exists(), 'work folder is not empty'; shutil.copytree(SRC, out); (out/'electron.exe').rename(out/(NAME+'.exe')); (out/'electron_wer.dll').rename(out/(NAME+'_wer.dll')); (out/'resources'/'default_app.asar').unlink(); (out/'LICENSE').rename(out/'LICENSE.electron.txt'); app = out/'resources'/'app'; app.mkdir()
    for n in ('main.js', 'package.json'): shutil.copyfile(ROOT/'desktop'/n, app/n)
    (app/'icon.png').write_bytes(png(at(256))); shutil.copyfile(ROOT/'island'/'index.html', app/'index.html'); dress(out/(NAME+'.exe'))
    (out/'READ ME FIRST.txt').write_text('THE ISLAND\r\n\r\n1. Unzip the whole folder first. Do not start the game from inside the zip.\r\n   Updating? Close the game and use the new folder. Your saves stay on this PC.\r\n2. Double-click "The Island.exe".\r\n3. If Windows says "Windows protected your PC": the program is not signed.\r\n   If you got it from someone you trust, click "More info", then "Run anyway".\r\n\r\nF11 makes it full screen. H opens the menu with all keys.\r\nThe game saves itself. It needs no internet.\r\nFor Windows 10 or 11, 64-bit.\r\n', newline='')
    z = ROOT/'send'/(NAME+' for Windows.zip'); z.unlink(missing_ok=True)
    with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as Z:
        for p in sorted(out.rglob('*')):
            if p.is_file() and not p.name.startswith('.'): Z.write(p, NAME+'/'+p.relative_to(out).as_posix())
    print(z.name, round(z.stat().st_size/1048576, 1), 'MB', round(time.time()-t0, 1), 's')
