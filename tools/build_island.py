"""Packs the whole island into one file you can open in a browser: island/index.html"""
import os, re, sys, glob, json, zlib, base64, time, pickle, hashlib, tempfile, multiprocessing as mp, numpy as np
t0 = time.time(); from sprite import *; import island_ground as G, island_world as IW, art_farmer, art_farm, art_ui, art_gather, font, nightfall as NF, island_places as IP, island_home as IH, art_home, art_fire, art_around, art_store, art_yard, art_lodge, art_regrow, island_regrow, art_clear, island_clear, art_shed, art_turned, art_heaps, art_animals, art_inside, art_title, art_tow, art_side
TEXT = dict(base='Flat land by the river, safe from storm waves. Your house will stand here.', beach='Round stones, driftwood and shells.', clay='Fine river mud that will make pots and bricks.', oak='Oak and chestnut, for tools, beams and charcoal.', bamboo='Poles and pipes that grow back in a week.', lime='Limestone, lifted out of the sea by earthquakes.', marsh='Reeds for roofs. Wild ducks live here.', mulberry='Bark that will make cloth.', mine='Green streaks in the rock: copper.', vines='Vines for rope. They need water, and a tree to climb.', ash='Dark soil from an old flow of volcanic ash.', saltpan='Flat, sunny sand where sea water dries to salt.', hot='Rain that sank into the volcano comes out warm.', blacksand='Waves wash the lava and leave the iron behind.', flint='Flint, bats and wild goats. An old ship lies on the shore.', obsidian='Lava that cooled so fast it turned to glass.', cedar='Tall, straight trees that like the rain.', beech='Cool enough up here for beech.', cliffs='Sea birds nest where nothing can climb.', sulphur='905 m up. Volcanic gas leaves yellow crystals.', bridge='The river is narrow here. A bridge would fit.', camellia='Red flowers. The seeds give lamp oil.', meadow='Open grass, good for a second farm.', tin='Heavy black grains settle where the water slows.', whiteclay='Rotten granite: white clay that stands great heat.', islet='Oysters, and nests safe from wild boar.', whitesand='Pure sand, good for making glass.', wind='Nothing stands between here and the open sea.', giants='Trees a thousand years old.', wildvines='More vines than you could ever use.')
# what each thing is, where it lies and what it opens: island_home.py. Weights, minutes, days and recipes: island_rules.py
SCRIPTS = ('island', 'gather', 'home', 'larder', 'lists', 'point', 'field', 'cabin', 'forest', 'land', 'animals', 'inside', 'side', 'around', 'reach', 'light', 'guide', 'title')
z64 = lambda a: base64.b64encode(zlib.compress(a.tobytes(), 9)).decode()
def small_map(Gp, objs, k=8):
    """the whole island at one eighth size, from the most common colour of each 8 x 8 square, with the trees dotted in"""
    x0, y0, _, _ = G.F['box']; h, w = Gp.shape[0]//k, Gp.shape[1]//k; v = np.arange(256) % 84; b = np.arange(32); v[168:200] = np.where(b < 3, C['wh3'], np.where(b < 14, C['te1'], C['te0'])); v[200:216] = C['te1']; v[216:224] = C['wh3']; v[224:228] = C['rl2']; v[228:] = C['te0']; v[C['sk1']] = C['te0']; v[C['sg0']] = C['te0']
    q = v[Gp[:h*k, :w*k]].reshape(h, k, w, k).transpose(0, 2, 1, 3).reshape(h*w, k*k); n = np.bincount((np.arange(h*w)[:, None]*84+q).ravel(), minlength=h*w*84).reshape(h*w, 84); n[:, [C['te1'], C['wh3'], C['pa2'], C['pa1']]] *= 2; o = n.argmax(1).reshape(h, w); s = Spr(w, h); s.a = o; land = ~np.isin(o, [C['te0'], C['te1'], C['wh3']]); D = dict(oak='lf1', chestnut='lf2', beech='gr0', cedar='pl0', fir='pl0', giant='ln4', pine='pl0', bamboo='pl2', vine='lf0', camellia='pl0', mulberry='pl1', willow='lf3', alder='lf1', scrub='ta1', greatoak='lf0', windpine='pl0')
    tr = np.isin(o, [C['pa2'], C['pa1'], C['ta2']])
    for nme, u, vv, z, _ in sorted(objs, key=lambda q: q[2]-q[1]):
        f = IW.fam(nme)
        if f in D:
            x, y = int((14*u+12*vv-x0)//k), int((8*(vv-u)-y0-z)//k)
            for dx, dy, c in ((0, 0, D[f]), (0, -1, D[f]), (1, -1, {'pl0': 'lf0', 'lf1': 'lf3', 'lf2': 'lf4', 'gr0': 'gr2', 'ln4': 'pl0'}.get(D[f], D[f]))):
                if 0 <= y+dy < h and 0 <= x+dx < w and not tr[y+dy, x+dx]: s.px(x+dx, y+dy, c)
    return s
if __name__ == '__main__':
    import shutil, subprocess
    dest = ROOT+'/island/index.html'
    for q in sys.argv[1:]:
        if q.endswith('.html'): dest = q                  # or build to another file, for checking
    if shutil.which('osascript'):                         # stop at once if the game script is broken, for example by a // comment in the middle of a line
        q = ' '.join(k+': '+subprocess.run(['osascript', '-l', 'JavaScript', ROOT+'/tools/parse.js', ROOT+'/island/src/'+k+'.js'], capture_output=True, text=True).stdout.strip() for k in SCRIPTS); print(q)
        if 'BROKEN' in q: sys.exit(1)
        # the scripts become one, so a name used twice would quietly replace the first one
        both = os.path.join(tempfile.gettempdir(), 'island-scripts-%d.js' % os.getpid()); open(both, 'w').write('\n'.join(open(ROOT+'/island/src/'+k+'.js').read() for k in SCRIPTS)); q = subprocess.run(['osascript', '-l', 'JavaScript', ROOT+'/tools/parse.js', both], capture_output=True, text=True).stdout.strip(); os.remove(both)
        if 'BROKEN' in q: print('together:', q); sys.exit(1)
        seen = {}
        for k in SCRIPTS:
            for n in re.findall(r'^(?:let [^;\n]*; )?(?:async )?function (\w+)', open(ROOT+'/island/src/'+k+'.js').read(), re.M):
                if n in seen: print('BROKEN: function', n, 'is in', seen[n], 'and', k); sys.exit(1)
                seen[n] = k
    print(IH.check())
    # b is closed on this side, so a failed planting stops the build instead of hanging it
    # the finished land is kept in the temporary folder, so a change to the game script alone builds in a few seconds
    # only the files that shape the land and the plants on it; art_home and island_home change nothing there
    key = hashlib.sha256(b''.join(open(q, 'rb').read() for q in sorted(q for q in glob.glob(ROOT+'/tools/*.py') if os.path.basename(q) not in ('art_home.py', 'art_store.py', 'art_yard.py', 'art_crops.py', 'art_fire.py', 'art_around.py', 'art_lodge.py', 'art_regrow.py', 'island_regrow.py', 'art_clear.py', 'art_shed.py', 'art_heaps.py', 'art_animals.py', 'art_inside.py', 'art_turned.py', 'art_title.py', 'art_tow.py', 'art_side.py', 'island_clear.py', 'keep_copy.py', 'island_built.py', 'island_home.py', 'build_island.py', 'island_rules.py', 'island_doc.py', 'long_noon_doc.py', 'long_noon_recipes.py', 'long_noon_verdicts.py'))+[ROOT+'/island/trails.json'])).hexdigest()[:20]; pre = 'island-land-'; keep = os.path.join(tempfile.gettempdir(), pre+key+'.pickle')
    if os.path.exists(keep): G.F.update(pickle.load(open(keep, 'rb'))); F = G.F; Gp, Hp, objs, MARK, STAND = F.pop('made')
    else:
        G.fields(); F = G.F; ctx = mp.get_context('fork'); a, b = ctx.Pipe(); job = ctx.Process(target=lambda: (a.close(), b.send(IW.plant()), b.close())); job.start(); b.close(); Gp, Hp = G.bake(); objs, MARK, STAND = a.recv(); job.join()
        for q in glob.glob(os.path.join(tempfile.gettempdir(), pre+'*.pickle')): os.remove(q)
        # only the large maps that are read further down; the rest would fill 400 MB
        use = ('DT', 'FACE', 'FLOW', 'LAND', 'T', 'Z', 'bar', 'bold', 'dsea', 'lava', 'lime', 'river', 'stream'); small = {k: q for k, q in F.items() if k in use or getattr(q, 'nbytes', 0) < 1e6}
        pickle.dump(dict(small, made=(Gp, Hp, objs, MARK, STAND)), open(keep, 'wb'), 4)
    print('arrive beside the marker:', {k: (round(q[0]-F['PL'][k][0]-.5, 1), round(q[1]-F['PL'][k][1]-.5, 1)) for k, q in STAND.items() if abs(q[0]-F['PL'][k][0]-.5)+abs(q[1]-F['PL'][k][1]-.5) > .3}); print('ground and plants', round(time.time()-t0, 1), 's')
    SP = IW.sprites(); SP.update(IW.shade_kinds()); SP.update({k: v for k, v in art_farmer.farmer().items() if k[5:].startswith(('idle', 'walk', 'blink'))}); SP.update(art_ui.pieces()); SP.update(art_title.pieces()); SP.update(art_fire.everything()); SP.update(art_around.everything()); E = art_farm.everything(); SP.update({k: E[k] for k in ('i_sun', 'i_moon', 'i_drop')}); SP.update(art_gather.icons()); SP.update(art_gather.farmer()); SP.update(art_home.everything()); SP.update(art_store.everything()); SP.update(art_yard.everything()); SP.update(art_lodge.everything()); SP.update(art_regrow.everything()); SP.update(art_clear.everything(SP)); SP.update(art_shed.everything()); SP.update(art_heaps.everything()); SP.update(art_animals.everything()); SP.update(art_inside.everything(SP)); SP.update(art_turned.everything()); SP.update(art_tow.everything()); SP.update(art_side.everything()); SP['map'] = small_map(Gp, objs)
    names = sorted(SP, key=lambda n: (-SP[n].h, n)); W = 1024; x = y = rh = 0; pos = {}
    for n in names:
        s = SP[n]
        if x+s.w+1 > W: x = 0; y += rh+1; rh = 0
        pos[n] = (x, y); x += s.w+1; rh = max(rh, s.h)
    A = np.full((y+rh+1, W), 255, np.uint8)
    for n in names: (x, y), s = pos[n], SP[n]; A[y:y+s.h, x:x+s.w] = np.where(s.a < 0, 255, s.a)
    # the land you walk on, eight samples a tile: height in pixels, and what the ground is
    v, u = (np.mgrid[0:G.TH_*8, 0:G.TW*8]+.5)/8; wz = np.clip(np.round(G.at('Z', u, v)+4), 0, 255).astype(np.uint8); wk = np.zeros(u.shape, np.uint8)
    for j in range(0, u.shape[0], 160): wk[j:j+160] = G.surface(u[j:j+160], v[j:j+160])
    wk[G.at('stream', u, v)] = 26; wk[G.at('river', u, v)] = 25; wk[~G.at('LAND', u, v)] = 24; wk[G.at('bar', u, v)] = 27; wk[(G.at('DT', u, v) < .5) & (wk < 24)] += 128                          # +128: on or right beside a trail
    wk[G.at('FACE', u, v) & (wk < 24)] += 64                                # +64: the face of a rock wall, nowhere to stand
    L = F['L']; met = np.clip(np.where(L['land'], L['h'], 0).round(), 0, 999).astype('<u2'); cover = np.where(L['land'], L['plants'], 0).astype(np.uint8); x0, y0, _, _ = F['box']; sh = list(range(84))
    for k, q in G.E.GS.items(): sh[k] = int(q)
    r = json.load(open(ROOT+'/island/island.json')); fams = sorted({IW.fam(o[0]) for o in objs}); on = sorted({o[0] for o in objs}); ix = {n: i for i, n in enumerate(on)}
    font.F['°'] = ['.#.', '#.#', '.#.']; font.F['%'] = ['##..#', '##..#', '...#.', '..#..', '.#...', '#..##', '#..##']
    D = dict(pal=HEX, C={k: int(q) for k, q in C.items()}, f={n: [int(q) for q in (*pos[n], SP[n].w, SP[n].h, round(SP[n].ox), round(SP[n].oy))] for n in names}, aw=W, gw=Gp.shape[1], gh=Gp.shape[0], x0=x0, y0=y0, tw=G.TW, th=G.TH_, names=on, shadow={n: 'sh_'+IW.SHADOW[IW.fam(n)] for n in on if IW.fam(n) in IW.SHADOW}, wind=[n for n in on if IW.fam(n) in ('oak', 'chestnut', 'beech', 'willow', 'alder', 'bamboo', 'camellia', 'mulberry', 'pine', 'windpine', 'reed', 'vine', 'nettle', 'osier')],
        obj=[[ix[n], int(round(uu*64)), int(round(vv*64)), int(round(z)), int(round(s*100))] for n, uu, vv, z, s in objs], places=[dict(k=k, name=p['name'], sq=p['square'], u=round(STAND[k][0], 2), v=round(STAND[k][1], 2), h=p['height_m'], text=TEXT[k]) for k, p in r['places'].items()], cover=['the sea']+[n for c, n in r['plants'].items() if n != 'sea'], slow=[IP.SLOW.get(i, 1) for i in range(14)], kinds=G.KIND, shade=sh, dusk=NF.DUSK, night=NF.NIGHT, font=font.F, mark={k: [round(q, 2) for q in p] for k, p in MARK.items()},
        grow=island_regrow.data(), clear=island_clear.data(), **IH.data())
    raw = dict(atlas=A, ground=Gp, high=Hp, wz=wz, wk=wk, met=met, cover=cover); B = {k: z64(q) for k, q in raw.items()}; js = '\n'.join(open(ROOT+'/island/src/'+k+'.js').read() for k in SCRIPTS); page = open(ROOT+'/island/src/page.html').read()
    out = page.replace('/*DATA*/', 'const D='+json.dumps(D, separators=(',', ':'), default=float)+';const BIN='+json.dumps(B)+';').replace('/*GAME*/', js); open(dest, 'w').write(out)
    if dest == ROOT+'/island/index.html': os.makedirs(ROOT+'/send', exist_ok=True); open(ROOT+'/send/The Island.html', 'w').write(out)   # the one file to give to a friend
    print(len(objs), 'things', len(SP), 'drawings', 'atlas', A.shape[1], 'x', A.shape[0], 'ground', Gp.shape[1], 'x', Gp.shape[0], {k: len(q)//1024 for k, q in B.items()}, 'KB; file', round(len(out)/1048576, 2), 'MB', round(time.time()-t0, 1), 's')
