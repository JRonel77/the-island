"""Clearing land: rocks, bushes, turf and marked patches. The game uses these numbers (island/src/land.js). Running this file prints the table and checks it.
Rocks. A person about 28 px tall is 1.65 m, so a pixel is 6 cm and a rock's drawing gives its size and weight. What a digging stick and arms can lever out is dug out.
A bigger one is heated with a wood fire first. Rock is a bad conductor: the hot skin swells, the cold inside does not, so it cracks and flakes off (fire-setting, source 6 of ISLAND.md).
Granite helps, because the quartz in it swells suddenly at 573 C. Then a round stone breaks it along the cracks.
Chosen for the game, not measured: the minutes, the kilos of wood (really it would be far more) and how many of the pieces are good round building stones."""
PX = 1.65/28; DENSITY = 2600
# one entry for each of the four drawings: radius in tiles, minutes, cobbles you can use, kg of dry wood for the fire
ROCK = [dict(r=.22, min=30, n=3, fire=0), dict(r=.34, min=60, n=7, fire=4), dict(r=.52, min=120, n=14, fire=8), dict(r=.30, min=40, n=4, fire=0)]
SIZE = [(17, 11), (24, 15), (34, 21), (20, 17)]                  # px wide and high, as drawn
KINDS = ('granite', 'lava', 'reef')
BUSH = dict(dig=10, cut=6, back=28, sticks=1)                    # cut: the root sends up new shoots, like every bush. dig: gone for good, one stick more from the root
TURF = 6                                                         # minutes for a tile of grass. A garden bed takes 60, but it is dug a spade deep
LOOSE, CARRY = 3, 3                                              # minutes for a small thing, and for each load you carry to the edge
PATCH = dict(land3=3, land5=5)                                   # tiles along each side
BED = .5                                                         # a bed on cleared land takes half the time: the turf is off already
def weight(i): w, h = SIZE[i]; return round(w*PX*(w*.62*PX)*h*PX*.52*DENSITY)                  # half an ellipsoid and a bit, kg
def data(): return dict(rock=ROCK, kinds=KINDS, bush=BUSH, turf=TURF, loose=LOOSE, carry=CARRY, patch=PATCH, bed=BED)
def check():
    for i, q in enumerate(ROCK): assert q['n']*2 < weight(i), ('more stone comes out than went in', i)
    assert all(a['min'] < b['min'] and a['n'] < b['n'] for a, b in zip(*[iter(sorted(ROCK, key=lambda q: q['r']))]*2))
    return [(q['r'], weight(i), q['min'], q['n'], q['fire']) for i, q in enumerate(ROCK)]
if __name__ == '__main__':
    for q in check(): print('radius %.2f  about %5d kg  %3d min  %2d cobbles  %d kg of wood' % q)
    print('an empty patch of grass:', {k: '%d min' % (n*n*TURF) for k, n in PATCH.items()})
