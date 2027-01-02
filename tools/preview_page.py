"""Shows the guide page on this Mac before it goes online: python3 tools/preview_page.py [port]. Then open http://127.0.0.1:4190/guide/
Builds a fresh copy in a temporary folder, with the game beside it. Nothing goes online. Saves made there stay apart from the saves of the game."""
import sys, re, os, shutil, pathlib, tempfile, http.server
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import build_page as B
out = pathlib.Path(tempfile.gettempdir())/'island-page'; out.mkdir(exist_ok=True); (out/'desktop').mkdir(exist_ok=True); B.build(out); shutil.copyfile(B.ROOT/'island'/'index.html', out/'index.html')
for p in (B.ROOT/'desktop').glob('icon.png'): shutil.copyfile(p, out/'desktop'/'icon.png')
class H(http.server.SimpleHTTPRequestHandler): # hands out parts of a file, as GitHub does: films need that to jump to a moment
    def __init__(s, *a, **k): super().__init__(*a, directory=str(out), **k)
    def log_message(s, *a): pass
    def do_GET(s):
        m, f = re.match(r'bytes=(\d+)-(\d*)$', s.headers.get('Range', '')), s.translate_path(s.path)
        if not m or not os.path.isfile(f): return super().do_GET()
        n = os.path.getsize(f); a, b = int(m[1]), min(int(m[2] or n-1), n-1)
        if a > b: return s.send_error(416)
        s.send_response(206); s.send_header('Content-Type', s.guess_type(f)); s.send_header('Accept-Ranges', 'bytes'); s.send_header('Content-Range', 'bytes %d-%d/%d' % (a, b, n)); s.send_header('Content-Length', str(b-a+1)); s.end_headers()
        with open(f, 'rb') as q:
            q.seek(a); left = b-a+1
            while left > 0:
                c = q.read(min(65536, left)); left -= len(c)
                try: s.wfile.write(c)
                except (BrokenPipeError, ConnectionResetError): return
port = int((sys.argv[1:] or [4190])[0]); print('http://127.0.0.1:%d/guide/' % port, flush=True); http.server.ThreadingHTTPServer(('127.0.0.1', port), H).serve_forever()
