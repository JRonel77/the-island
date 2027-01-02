"""Makes the films of the guide page: python3 tools/trailer.py <work folder of tools/film.py> [trailer] [loop] [steps] [does] [readme], all when none is named. They go to page/films/.
trailer: the order, the lengths and the titles are in CUT. loop: the silent moving picture behind the title. steps: the eight clips of the first day.
does: the clips of what you can do. readme: the two pictures of the GitHub front page, one that moves and one with a button on it.
Scenes that are missing in the work folder are filmed first. Empty the work folder after a new version of the game, then everything is filmed again."""
import sys, subprocess, pathlib
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import film
CUT = [ # scene, first second, length, title from tools/film.js
 ('t1_ashore', .3, 5.2, 'a'), ('t2_drift', 0, 1.15, 'b'), ('t2_nettle', 0, 1.1, 'b'), ('t2_cobble', 0, 1, 'b'), ('t3_chop', .9, 2.8, 'c'), ('t4_dusk', .2, 6.6, 'd'), ('t5_rain', .4, 2.5, 'e'), ('t6_spear2', .3, 2, 'e'), ('t7_farm', .2, 5.2, 'f'), ('t8_copper', .1, 2.9, 'g'), ('t9_cabin', 0, 5.6, 'h'), ('t10_inside', .2, 2.9, 'i'),
 ('t11_giants', .2, 2, 'j'), ('t11_hot', .2, 1.7, 'j'), ('t11_glass', .2, 1.8, 'j'), ('t11_cave', .2, 2, 'j'), ('t11_fire', .2, 2.2, 'j'), ('t12_end', .2, 5.4, None)]
LOOP = [('t1_ashore', 1.2, 4.6), ('t3_chop', 1.2, 2.5), ('t4_dusk', 1.4, 5.2), ('t9_cabin', .8, 5)]
DOES = dict(survive=[('t5_rain', .3, 4), ('t4_dusk', 1.6, 5.4)], farm=[('t7_farm', .1, 5.8)], home=[('t9_cabin', 0, 6.3)], copper=[('t8_copper', 0, 3.5)], explore=[(n, 0, 2.6) for n in ('t11_giants', 't11_hot', 't11_glass', 't11_salt', 't11_cave', 't11_cliffs', 't11_fire')])
MOVES = [('t3_chop', 1.3, 2.3), ('t4_dusk', 2.2, 3.6), ('t7_farm', .2, 3.6), ('t9_cabin', .6, 3.4)]
STEPS = ['s1_collect', 's2_knife', 's3_axe', 's4_fire', 's5_food', 's6_basket', 's7_hut', 's8_daily']
W, H, FPS, CRF = 1920, 1080, 60, 28
def need(work, names):
    miss = [n for n in names if not (work/(n+'.mkv')).exists()]
    if miss: print('\n'.join(film.shoot(work, miss)))
def ff(*a):
    r = subprocess.run([film.FF, '-v', 'error', '-y', *map(str, a)], capture_output=True, text=True)
    if r.returncode: sys.exit('ffmpeg: '+r.stderr[:600])
def piece(work, i, c): # one shot, cut to length, every pixel of the game made larger by a whole number
    n, a, d, _ = c; f = work/('_%02d.mkv' % i); ff('-i', work/(n+'.mkv'), '-filter_complex', '[0:v]trim=%.3f:%.3f,setpts=PTS-STARTPTS,scale=%d:%d:flags=neighbor,setsar=1,format=yuv444p[v];[0:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS,afade=t=in:d=0.1,afade=t=out:st=%.3f:d=0.12[a]' % (a, a+d, W, H, a, a+d, d-.12), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', 4, '-c:a', 'pcm_s16le', f); return f
def trailer(work, out):
    need(work, [c[0] for c in CUT])
    if not (work/'title_logo.png').exists(): print(film.shoot(work, ['titles'])[0])
    with ThreadPoolExecutor(4) as ex: P = list(ex.map(lambda q: piece(work, *q), enumerate(CUT)))
    (work/'_list.txt').write_text(''.join("file '%s'\n" % p for p in P)); t, signs = 0, []
    for n, a, d, title in CUT:
        if title and signs and signs[-1][0] == title: signs[-1][2] = t+d
        elif title: signs.append([title, t, t+d])
        t += d
    end = t-CUT[-1][2]; inp, fc, last = ['-f', 'concat', '-safe', '0', '-i', work/'_list.txt'], [], '0:v'
    L = [(work/('title_%s.png' % n), 6, 'H-h-84', a+.15, b-.05) for n, a, b in signs]+[(work/'title_logo.png', 6, '270', end+.5, t+1), (work/'title_k.png', 6, '540', end+1.1, t+1)]
    for j, (png, k, y, a, b) in enumerate(L, 1):
        inp += ['-loop', '1', '-framerate', FPS, '-t', '%.2f' % (b-a), '-i', png]; fc.append("[%d:v]scale=iw*%d:ih*%d:flags=neighbor,format=yuva444p,fade=t=in:st=0:d=0.25:alpha=1,fade=t=out:st=%.2f:d=0.25:alpha=1,setpts=PTS+%.3f/TB[s%d];[%s][s%d]overlay=(W-w)/2:%s:enable='between(t,%.3f,%.3f)':eof_action=pass:format=yuv444[o%d]" % (j, k, k, b-a-.27, a, j, last, j, y, a, b, j)); last = 'o%d' % j
    fc.append('[%s]fade=t=in:d=0.5,fade=t=out:st=%.2f:d=0.5,format=yuv420p[vo];[0:a]volume=8dB,alimiter=limit=0.85,afade=t=out:st=%.2f:d=0.9[ao]' % (last, t-.5, t-.9))
    ff(*inp, '-filter_complex', ';'.join(fc), '-map', '[vo]', '-map', '[ao]', '-r', FPS, '-c:v', 'libx264', '-preset', 'medium', '-crf', CRF, '-profile:v', 'high', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-t', '%.2f' % t, out/'trailer.mp4')
    for p in P: p.unlink()
    (work/'_list.txt').unlink(); return t
def poster(f, sec): ff('-ss', sec, '-i', f, '-frames:v', 1, '-q:v', 4, '-update', 1, f.with_suffix('.jpg'))
def meld(work, f, shots, size, crf, sec): # shots that melt into each other, the last one into the first, so nobody sees where it starts again
    need(work, [c[0] for c in shots]); m, n = .5, len(shots); inp, fc = [], []
    for i, (name, a, d) in enumerate(shots): inp += ['-i', work/(name+'.mkv')]; fc.append('[%d:v]trim=%.3f:%.3f,setpts=PTS-STARTPTS,fps=30,scale=%s:flags=neighbor,setsar=1,format=yuv444p,settb=1/30[q%d]' % (i, a, a+d, size, i))
    fc.append('[q0]split[q0a][q0b];[q0b]trim=0:%.3f,setpts=PTS-STARTPTS[tail];[q0a]trim=%.3f,setpts=PTS-STARTPTS[c0]' % (m, m)); t, last = shots[0][2]-m, 'c0'
    for i in range(1, n+1): fc.append('[%s][%s]xfade=transition=fade:duration=%.2f:offset=%.3f[c%d]' % (last, 'tail' if i == n else 'q%d' % i, m, t-m, i)); last = 'c%d' % i; t += (shots[i][2] if i < n else m)-m
    ff(*inp, '-filter_complex', ';'.join(fc)+';[%s]format=yuv420p[v]' % last, '-map', '[v]', '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-movflags', '+faststart', f); poster(f, sec)
def readme(work, out):
    need(work, [c[0] for c in MOVES]+['t4_dusk']); inp = []
    for n, a, d in MOVES: inp += ['-ss', a, '-t', d, '-i', work/(n+'.mkv')]
    k = len(MOVES); ff(*inp, '-filter_complex', ''.join('[%d:v]fps=10,scale=iw*2:ih*2:flags=neighbor,setsar=1[q%d];' % (i, i) for i in range(k))+''.join('[q%d]' % i for i in range(k))+'concat=n=%d:v=1[c];[c]split[a][b];[a]palettegen=max_colors=160[p];[b][p]paletteuse=dither=none:diff_mode=rectangle' % k, out/'island.gif')
    if not (work/'title_l.png').exists(): print(film.shoot(work, ['titles'])[0])
    ff('-ss', 5.2, '-i', work/'t4_dusk.mkv', '-i', work/'title_l.png', '-filter_complex', '[0:v]scale=iw*4:ih*4:flags=neighbor[a];[1:v]scale=iw*6:ih*6:flags=neighbor[b];[a][b]overlay=(W-w)/2:H-h-70', '-frames:v', 1, '-q:v', 4, '-update', 1, out/'watch.jpg')
    ff('-ss', 5.2, '-i', work/'t4_dusk.mkv', '-vf', 'scale=iw*4:ih*4:flags=neighbor', '-frames:v', 1, '-q:v', 4, '-update', 1, out/'trailer.jpg')
def step(work, out, i, name): # twice the size of the game's pixels: every colour stays exactly where it belongs, and the page makes it larger
    f = out/('step_%d.mp4' % i); ff('-i', work/(name+'.mkv'), '-an', '-vf', 'fps=30,scale=iw*2:ih*2:flags=neighbor,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', 20, '-movflags', '+faststart', f); poster(f, POSTER[i-1])
POSTER = [.95, 2.4, 4.8, 10.5, 5.2, 3.7, 8.1, 6.2] # the second that says most
if __name__ == '__main__':
    work, what, out = pathlib.Path(sys.argv[1]), sys.argv[2:] or ['trailer', 'loop', 'steps', 'does', 'readme'], film.ROOT/'page'/'films'; work.mkdir(parents=True, exist_ok=True); out.mkdir(parents=True, exist_ok=True); J = []
    if 'trailer' in what: print('trailer %.1f s' % trailer(work, out))
    if 'loop' in what: J.append((meld, work, out/'loop.mp4', LOOP, '1280:720', 31, 1))
    if 'does' in what: need(work, [c[0] for L in DOES.values() for c in L]); J += [(meld, work, out/('do_%s.mp4' % n), L, '960:540' if n == 'explore' else '768:432', 26, 1 if n == 'explore' else L[0][2]-1) for n, L in DOES.items()]
    if 'steps' in what: need(work, STEPS); J += [(step, work, out, i, n) for i, n in enumerate(STEPS, 1)]
    if 'readme' in what: J.append((readme, work, out))
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda q: q[0](*q[1:]), J))
    for f in sorted(out.glob('[a-z]*')): print('%-16s %6.0f kB' % (f.name, f.stat().st_size/1e3))
