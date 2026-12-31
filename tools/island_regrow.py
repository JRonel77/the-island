"""How the forest comes back after you cut it. The game uses these numbers (island/src/forest.js); run this file to simulate cutting one side of the island.
One tile is 60 m. Two ways back:
  shoots: the stump of a broadleaved tree sends up new shoots, so it needs no other tree. It is a tree again after `days`.
  seed:   conifers and old beeches do not sprout. The place stays empty until a seed lands, then the tree grows for `days`.
          chance per day = FULL * min(1, S) + FAR,   S = sum over living trees of the same family of exp(-distance / reach), divided by what that sum was before you came
What it rests on: broadleaved trees sprout from the stump, conifers do not and old beech hardly; that is common forestry knowledge, I could not open a source to quote.
Jays carry acorns 69 m on average and 550 m at most (Pons and Pausas 2007, read). So seed travels one or two tiles, and now and then far.
Chosen for the game, not measured: the reach of 2 tiles (120 m), FULL, FAR and the days, which are squeezed like everything that grows here."""
import json, math, random, re, collections, pathlib
FULL, FAR, REACH = 1/14, 1/112, 2.0            # a seed every two weeks inside a forest, once a year from far away (birds, storms)
SHOOTS = dict(bamboo=7, willow=28, oak=42, alder=42, mulberry=42, vine=42, chestnut=84, camellia=84)
SEED = dict(pine=42, windpine=42, cedar=70, fir=70, beech=70)
FAMILY = dict(windpine='pine', giant='cedar', greatoak='oak')
NEVER = ('giant', 'greatoak')                  # a thousand years do not come back
def data(): return dict(full=FULL, far=FAR, reach=REACH, shoots=SHOOTS, seed=SEED, family=FAMILY, never=NEVER)
def trees():
    s = (pathlib.Path(__file__).resolve().parent.parent/'island/index.html').read_text(); dec = json.JSONDecoder(); names = json.loads(re.search(r'"names":(\[.*?\])', s).group(1)); obj, _ = dec.raw_decode(s[s.index('"obj":')+6:])
    return [(re.sub(r'\d+$', '', names[n]), u/64, v/64) for n, u, v, z, r in obj if re.sub(r'\d+$', '', names[n]) in {*SHOOTS, *SEED, *NEVER} and names[n] not in ('vine1', 'vine4')]      # those two are heaps of vines over rocks, not trees
def simulate(T, cut, days, seed=1):
    """cut: indexes felled on day 0. Returns for every tree the day it stands again (None: not within `days`)"""
    rng = random.Random(seed); fam = lambda k: FAMILY.get(k, k); back = {}; near = {}
    for i in cut:
        k, u, v = T[i]
        if k in SHOOTS: back[i] = SHOOTS[k]
        elif k in SEED: near[i] = [(j, math.exp(-math.hypot(T[j][1]-u, T[j][2]-v)/REACH)) for j in range(len(T)) if j != i and fam(T[j][0]) == fam(k)]
    base = {}
    for f in {fam(T[i][0]) for i in near}:
        I = [i for i, t in enumerate(T) if fam(t[0]) == f]; base[f] = sum(math.exp(-math.dist(T[i][1:], T[j][1:])/REACH) for i in I for j in I if i != j)/len(I)
    gone = set(cut)
    for d in range(1, days+1):
        alive = lambda j: j not in gone or j in back and back[j] <= d
        for i in near:
            if i in back: continue
            S = sum(w for j, w in near[i] if alive(j))/base[fam(T[i][0])]
            if rng.random() < FULL*min(1, S)+FAR: back[i] = d+SEED[T[i][0]]
    return back
def summary(runs=8):
    """for the document: every tree west of the middle cut on one day"""
    T = trees(); cut = [i for i, t in enumerate(T) if t[1] < 81.5]; seeds = [t for t in T if FAMILY.get(t[0], t[0]) in SEED]; c2 = [i for i, t in enumerate(seeds) if t[1] < 81.5]; out = collections.defaultdict(list)
    for i in cut:
        if T[i][0] in SHOOTS: out[T[i][0]] += [SHOOTS[T[i][0]]]*runs
    for r in range(runs):
        b = simulate(seeds, c2, 700, r)
        for i in c2: out[seeds[i][0]].append(b.get(i, 9999))
    A = sorted(q for L in out.values() for q in L); q = lambda k, p: sorted(out[k])[int(len(out[k])*p)]
    return dict(n=len(cut), half={k: q(k, .5) for k in out}, late={k: q(k, .9) for k in out}, back={d: round(100*sum(x <= d for x in A)/len(A)) for d in (28, 56, 84, 112, 168, 224)})
if __name__ == '__main__':
    T = trees(); print(len(T), 'trees and vine trees')
    for name, side in (('one tree at a time', None), ('west side', lambda u, v: u < 81.5), ('east side', lambda u, v: u >= 81.5), ('whole island', lambda u, v: True)):
        out = collections.defaultdict(list); RUNS = 20
        for r in range(RUNS):
            if side is None:
                for i in random.Random(r).sample(range(len(T)), 40): out[T[i][0]].append(simulate(T, [i], 700, r).get(i))
            else:
                cut = [i for i, t in enumerate(T) if side(*t[1:])]; b = simulate(T, cut, 700, r)
                for i in cut: out[T[i][0]].append(b.get(i))
        A = [q if q is not None else 9999 for L in out.values() for q in L]
        print('\n%s: %d trees. Back after 28, 56, 84, 112, 168, 224 days: %s' % (name, len(A)//RUNS, ' '.join('%.0f%%' % (100*sum(q <= d for q in A)/len(A)) for d in (28, 56, 84, 112, 168, 224))))
        for k in sorted(out, key=lambda k: k in SEED):
            L = sorted(q if q is not None else 9999 for q in out[k]); print('  %-9s %5.1f trees  half back day %4d   nine of ten day %4d' % (k, len(L)/RUNS, L[len(L)//2], L[int(len(L)*.9)]))
