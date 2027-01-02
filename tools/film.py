"""Films real play in the game, one picture at a time, with the game's own sounds: python3 tools/film.py <work folder> [scene ...]
The scenes are in tools/film.js. Each scene becomes <work folder>/<scene>.mkv, without loss and at the size of the game's own pixels. tools/trailer.py cuts them.
Nothing here changes the game: it films a copy, in a hidden Chrome, with no save of anybody."""
import sys, json, shutil, pathlib, tempfile, threading, subprocess, http.server
from concurrent.futures import ThreadPoolExecutor
ROOT = pathlib.Path(__file__).resolve().parent.parent; CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'; FF = shutil.which('ffmpeg') or '/opt/homebrew/bin/ffmpeg'
# every picture is drawn without the graphics card: reading it back from there could take a fifth of a second per picture
# the copy gets a few openings the game itself does not need: a free camera, a screen without buttons, and a sound clock that follows the pictures
OPEN = [
 ('window.ISLE = {', 'window.INNER = { sound, text, rim, nine, width, rect, img, icon, lines, X, F, bayer, cvs, drawLabel, drawGoal, drawBars, wake, say, set fade(f) { fade = f; }, set card(c) { card = c; }, set toasts(t) { toasts = t; }, set mark(m) { mark = m; }, get parts() { return parts; }, get AC() { return AC; }, get VOL() { return VOL; }, clearHot: () => { hot = []; } }; window.ISLE = {'),
 ('cam.x = clamp(R(x) - (VW >> 1), 0, GW - VW)', 'if (window.CAM) [x, y] = CAM(x, y); cam.x = clamp(R(x) - (VW >> 1), 0, GW - VW)'),
 ("menu.kind !== 'map')) hud();", "menu.kind !== 'map')) { if (window.HUD) HUD(hud); else hud(); }"),
 ('waves = { g, f };', 'waves = window.FILMWAVES ? FILMWAVES(g, f) : { g, f };')]
HEAD = "<script>{ let a = 20270102; Math.random = () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; window.requestAnimationFrame = () => 0; const gc = HTMLCanvasElement.prototype.getContext; HTMLCanvasElement.prototype.getContext = function (k, o) { return gc.call(this, k, k === '2d' ? { ...o, willReadFrequently: true } : o); }; for (const [k, v] of [['innerWidth', %d], ['innerHeight', %d], ['devicePixelRatio', 1]]) Object.defineProperty(window, k, { value: v, configurable: true, writable: true }); localStorage.clear(); }</script>"
def game():
    s = (ROOT/'island'/'index.html').read_text()
    for a, b in OPEN:
        if s.count(a) != 1: sys.exit('the game changed, this opening no longer fits (%d): %s' % (s.count(a), a))
        s = s.replace(a, b)
    return s
def shoot(work, names, jobs=4):
    page, js, pipes, said, had, done = game(), (ROOT/'tools'/'film.js').read_text(), {}, {}, set(), {n: threading.Event() for n in names}
    class H(http.server.BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'
        def log_message(self, *a): pass
        def send(self, b=b'', t='text/plain'): self.send_response(200); self.send_header('Content-Type', t); self.send_header('Content-Length', str(len(b))); self.end_headers(); self.wfile.write(b)
        def do_GET(self):
            n = self.path[1:]
            if n in done: self.send(page.replace('<head>', '<head>'+HEAD % (480, 270), 1).replace('</body>', "<script>onerror = (m, f, l) => { fetch('/end/%s', { method: 'POST', body: 'ERR ' + m + ' line ' + l }); };</script><script>" % n+js+'</script><script>FILM(%s)</script></body>' % json.dumps(n)).encode(), 'text/html; charset=utf-8')
            else: self.send()
        def do_POST(self):
            k = int(self.headers['Content-Length']); b = self.rfile.read(k); path, _, no = self.path.partition('?'); _, what, n, *q = path.split('/')
            if len(b) < k or no and (n, no) in had: return self.send()
            had.add((n, no))
            if what == 'start': pipes[n] = subprocess.Popen([FF, '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', q[0], '-r', q[1], '-i', '-', '-c:v', 'libx264rgb', '-preset', 'veryfast', '-qp', '0', str(work/(n+'.v.mkv'))], stdin=subprocess.PIPE)
            elif what == 'frames': pipes[n].stdin.write(b)
            elif what == 'sound': (work/(n+'.wav')).write_bytes(b)
            elif what == 'still': (work/(n+'.png')).write_bytes(b)
            elif what == 'end': said[n] = b.decode(); done[n].set()
            self.send()
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); srv.daemon_threads = True; threading.Thread(target=srv.serve_forever, daemon=True).start()
    def one(n):
        t = tempfile.mkdtemp(prefix='film-'); p = subprocess.Popen([CHROME, '--headless=new', '--user-data-dir='+t, '--no-first-run', '--mute-audio', '--disable-background-networking', '--disable-background-timer-throttling', '--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows', '--window-size=900,700', 'http://127.0.0.1:%d/%s' % (srv.server_port, n)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        ok = done[n].wait(30); p.terminate(); p.wait(); shutil.rmtree(t, ignore_errors=True); q = pipes.pop(n, None)
        if q:
            q.stdin.close(); q.wait(); v, w = work/(n+'.v.mkv'), work/(n+'.wav'); subprocess.run([FF, '-v', 'error', '-y', '-i', str(v)]+(['-i', str(w)] if w.exists() else [])+['-c:v', 'copy']+(['-c:a', 'pcm_s16le', '-shortest'] if w.exists() else [])+[str(work/(n+'.mkv'))], check=True); v.unlink(); w.unlink(missing_ok=True)
        return n+': '+(said.get(n, '') if ok else 'NO END after 30 s')
    with ThreadPoolExecutor(jobs) as ex: out = list(ex.map(one, names))
    srv.shutdown(); return out
if __name__ == '__main__':
    work = pathlib.Path(sys.argv[1]); work.mkdir(parents=True, exist_ok=True); print('\n'.join(shoot(work, sys.argv[2:])))
