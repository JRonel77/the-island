"""Serves the drawing page on this computer only and saves the marks to notes/round-N/.
A new round starts by itself whenever the map picture changes, so old marks never land on a new picture."""
import base64, hashlib, json, os, shutil, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 4173
PIC, REF, NOTES = (os.path.join(ROOT, *p) for p in (('world', 'farm.png'), ('bible', 'reference_native_palette.png'), ('notes',)))
FILES = {'/': (os.path.join(ROOT, 'tools', 'notes.html'), 'text/html; charset=utf-8'), '/game': (os.path.join(ROOT, 'game', 'index.html'), 'text/html; charset=utf-8'), '/picture.png': (PIC, 'image/png'), '/reference.png': (REF, 'image/png'), '/stage.js': (os.path.join(ROOT, 'tools', 'stage.js'), 'text/javascript; charset=utf-8')}
def current():
    """folder of the round that belongs to the picture as it is now"""
    h = hashlib.sha256(open(PIC, 'rb').read()).hexdigest(); idx = os.path.join(NOTES, 'rounds.json'); r = json.load(open(idx)) if os.path.exists(idx) else []
    if h not in r: r.append(h); os.makedirs(NOTES, exist_ok=True); json.dump(r, open(idx, 'w'), indent=1)
    n = r.index(h)+1; d = os.path.join(NOTES, 'round-%d' % n); os.makedirs(d, exist_ok=True); p = os.path.join(d, 'picture.png')
    if not os.path.exists(p): shutil.copyfile(PIC, p)
    return n, d
class H(BaseHTTPRequestHandler):
    def out(s, code, body, kind='application/json'):
        s.send_response(code); s.send_header('Content-Type', kind); s.send_header('Content-Length', str(len(body))); s.send_header('Cache-Control', 'no-store'); s.end_headers(); s.wfile.write(body)
    def do_GET(s):
        p = s.path.split('?')[0]
        if p in FILES: return s.out(200, open(FILES[p][0], 'rb').read(), FILES[p][1])
        if p == '/marks':
            n, d = current(); f = os.path.join(d, 'marks.json'); m = json.load(open(f))['marks'] if os.path.exists(f) else []
            return s.out(200, json.dumps({'round': n, 'marks': m}).encode())
        s.out(404, b'{}')
    def do_POST(s):
        ok = (s.path == '/marks' or s.path.startswith('/shot/')) and s.headers.get('Origin') in ('http://localhost:%d' % PORT, 'http://127.0.0.1:%d' % PORT); size = int(s.headers.get('Content-Length') or 0)
        if not ok or size > 40_000_000: return s.out(403, b'{}')
        if s.path.startswith('/shot/'):          # screenshots from tools/stage.js
            import shots; name = s.path[6:]
            if name not in shots.NAMES: return s.out(403, b'{}')
            return s.out(200, json.dumps({name: shots.save(name, base64.b64decode(s.rfile.read(size).split(b',', 1)[1]))[:2]}).encode())
        q = json.loads(s.rfile.read(size)); n, d = current()
        if q['round'] != n: return s.out(409, b'{"error":"the picture changed"}')
        for name, data in (('marks.json', json.dumps({'round': n, 'marks': q['marks']}, indent=1).encode()), ('marks.png', base64.b64decode(q['png'].split(',', 1)[1]))):
            t = os.path.join(d, name+'.tmp'); open(t, 'wb').write(data); os.replace(t, os.path.join(d, name))
        s.out(200, json.dumps({'saved': len(q['marks'])}).encode())
    def log_message(s, *a): pass
if __name__ == '__main__': print('drawing page on http://localhost:%d' % PORT, flush=True); ThreadingHTTPServer(('127.0.0.1', PORT), H).serve_forever()
