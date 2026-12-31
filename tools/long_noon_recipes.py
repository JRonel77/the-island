"""Proposed recipes from the audit of The Long Noon, corrected and written like island_rules.py. NOT in the game yet.
Running it adds them to our rules in memory and tests the whole: no dead ends, no weight from nothing, right stage, no food energy from nothing."""
import math, island_rules_before_audit as R
G = lambda *a: a
KG = dict(shellfish=1, chestnut=1, acorn=1, barley=1, wool=.5, honey=1, beeswax=.3, saltwort=5, ochre=1,
  reed_mat=3, straw_cape=3, clean_water=1, roast_fish=.6, spear=1.5, fishing_line=.2, bottle=.4, shoulder_pole=2.5, bamboo_bed=0, raft=0, noon_stick=0, tide_pole=0, storehouse=0, quern=8, oven=0, flour=1, bread=.7, acorn_meal=.9,
  dried_fish=.25, smoked_fish=.4, privy=0, sand_filter=0, pot_cooler=0, pipe=0, cellar=0, loom=0, ramie_cloth=.5, paint=4, paper=.05, notebook=.2, flute=.3, log_hive=0,
  cabin_base=0, cabin_walls=0, cabin_roof=0, fireplace=0, bed=0, chest=0, table=0, quilt=3.5, waxed_coat=2.5, tent=6, signal_flag=0, wooden_gears=8, sawmill=0, windmill=0, plant_ash=1)
LONG = dict(noon_stick='noon stick (sundial)', oven='clay bread oven', quern='hand quern', pipe='bamboo water pipe', privy='dry privy', pot_cooler='pot-in-pot cooler', cellar='root cellar', bottle='bamboo bottle', flute='bamboo flute', spear='fish spear',
  storehouse='raised storehouse', cabin_base='cabin: stone base', cabin_walls='cabin: log walls', cabin_roof='cabin: roof', fireplace='cabin: fireplace and chimney', bed='rope bed', wooden_gears='pair of wooden gears', plant_ash='saltwort ash',
  bamboo_bed='raised bamboo bed', chest='wooden chest', table='table and bench', signal_flag='signal flag', barley='barley grain', ochre='red or yellow earth', paint='lime paint', raft='bamboo raft', acorn_meal='acorn meal', ramie_cloth='nettle cloth', loom='simple loom')
long = lambda i: LONG.get(i, R.long(i))
# stage it belongs to (1 to 7), then the same columns as island_rules.GATHER
GATHER = [
 (1, G('shellfish','beach',1,8,[],2,'clams at low water')), (1, G('fish','beach',1,25,['spear'],1,'speared in a tide pool at low water')), (1, G('acorn','oak',1,3,[],112,'autumn')), (1, G('chestnut','oak',1,4,[],112,'autumn')), (2, G('barley','base',1,6,[],0,'from your own bed')),
 (3, G('ochre','mine',1,3,[],0,'rusty earth on top of the ore, iron oxide')), (3, G('honey','oak',5,60,['log_hive'],112,'once a year, in autumn. Leave the bees half')), (3, G('beeswax','oak',1,10,['log_hive'],112,'from the same combs')),
 (4, G('wool','base',2,20,['dock'],112,'your sheep, late spring')), (6, G('saltwort','saltpan',1,6,['blade'],28,'a salty shore plant. Its ash is rich in soda'))]
# stage, then the same columns as island_rules.MAKE, then the old idea it comes from
MAKE = [
 (1, G('reed_mat',1,'hands',dict(reeds=1,cord=2),30,0,0,['blade']), 'L01'), (1, G('straw_cape',1,'hands',dict(reeds=1,cord=4),60,0,0,['blade']), 'L04'), (1, G('roast_fish',1,'campfire',dict(fish=1,stick=.5),15,0,150,[]), 'F01'), (1, G('noon_stick',1,'hands',dict(stick=1,cobble=12),10,0,0,[]), 'A02'),
 (1, G('spear',1,'campfire',dict(stick=2,cord=1),20,0,300,['blade']), 'F02'), (2, G('fishing_line',1,'hands',dict(cord=3,shells=1),30,0,0,['blade']), 'F03'), (2, G('bottle',2,'hands',dict(bamboo=1),10,0,0,['stone_axe']), 'W01'), (2, G('shoulder_pole',1,'hands',dict(bamboo=1,rope=1),20,0,0,['blade']), 'G04'),
 (2, G('bamboo_bed',1,'hands',dict(bamboo=8,cord=8,reed_mat=1),60,0,0,['stone_axe']), 'L03'), (2, G('raft',1,'hands',dict(bamboo=32,rope=6),150,0,0,['stone_axe']), 'X06'), (2, G('tide_pole',1,'hands',dict(bamboo=1,cobble=3,cord=1),10,0,0,[]), 'X02'), (2, G('quern',1,'hands',dict(cobble=6),150,0,0,[]), 'G06'),
 (2, G('flour',1,'hands',dict(barley=1.05),40,0,0,['quern']), 'G06'), (2, G('acorn_meal',1,'hands',dict(acorn=2,water=10),40,72,0,['basket','quern']), None), (2, G('flute',1,'hands',dict(bamboo=1),40,0,0,['blade']), 'R09'),
 (2, G('storehouse',1,'hands',dict(pine_log=12,bamboo=20,reeds=10,rope=3),300,0,0,['stone_axe']), 'R02'), (2, G('privy',1,'hands',dict(bamboo=8,reeds=4,cord=6),90,0,0,['dig_stick']), 'W07'),
 (3, G('clean_water',4,'campfire',dict(water=4,stick=1),3,.5,100,['pot']), 'W05'), (3, G('dried_fish',4,'drying_rack',dict(fish=4,salt=4),20,72,0,['blade']), 'F04'), (3, G('smoked_fish',4,'drying_rack',dict(fish=4,salt=4,stick=4),20,4,80,['blade']), 'F07'), (3, G('oven',1,'hands',dict(clay=12,cobble=20,sand=4,reeds=1),150,72,0,['dig_stick']), 'F09'),
 (3, G('bread',6,'oven',dict(flour=3,water=2,stick=6),40,2,230,[]), 'F09'), (3, G('sand_filter',1,'hands',dict(pot=1,sand=3,cobble=3,bamboo=1),40,168,0,[]), 'W08'), (3, G('pot_cooler',1,'hands',dict(pot=2,sand=1,water=2),10,0,0,[]), 'F10'), (3, G('cellar',1,'hands',dict(oak_log=10,reeds=6),960,0,0,['dig_stick']), 'F10'),
 (3, G('log_hive',1,'hands',dict(oak_log=2,reeds=1),120,0,0,['stone_axe','torch']), 'G10'), (3, G('paint',1,'hands',dict(lime=1,water=3,ochre=.3),15,0,0,['pot']), 'R07'), (3, G('paper',10,'campfire',dict(mulberry_bark=2,water=5,stick=2),120,48,100,['pot']), 'A07'), (3, G('notebook',1,'hands',dict(paper=10,cord=1,charcoal=.1),15,0,0,[]), 'S01'),
 (3, G('pipe',1,'hands',dict(bamboo=10,rope=1,resin=3),90,0,0,['stone_axe']), 'W09'), (3, G('loom',1,'hands',dict(bamboo=6,cord=10),90,0,0,['blade']), 'L05'), (3, G('ramie_cloth',1,'loom',dict(ramie=12),480,0,0,[]), 'L05'), (3, G('tent',1,'hands',dict(cloth=8,rope=2,bamboo=3),90,0,0,['blade']), 'X07'),
 (4, G('cabin_base',1,'hands',dict(cobble=60,clay=6),240,0,0,[]), 'H07'), (4, G('cabin_walls',1,'hands',dict(pine_log=60,clay=10,reeds=3),1200,0,0,['cabin_base','copper_axe','copper_chisel']), 'H03'), (4, G('cabin_roof',1,'hands',dict(beam=3,pine_log=16,reeds=40,rope=6),720,0,0,['cabin_walls','ladder','copper_axe']), 'H04'), (4, G('fireplace',1,'hands',dict(cobble=50,clay=14),480,48,0,['cabin_walls']), 'H05'),
 (4, G('signal_flag',1,'hands',dict(cloth=2,bamboo=1,cord=2),15,0,0,['dock']), 'S04'), (4, G('quilt',1,'hands',dict(cloth=4,wool=4,cord=2),120,0,0,['blade']), 'L09'), (4, G('waxed_coat',1,'campfire',dict(cloth=5,beeswax=1,oil=1),90,0,60,[]), 'L10'),
 (5, G('bed',1,'hands',dict(sawn_plank=8,rope=3,reeds=2),180,0,0,['bronze_saw']), 'L07'), (5, G('chest',1,'hands',dict(sawn_plank=5,bamboo=1),90,0,0,['bronze_saw']), 'R02'), (5, G('table',1,'hands',dict(sawn_plank=8,oak_log=1),120,0,0,['bronze_saw']), 'R03'), (5, G('wooden_gears',1,'hands',dict(beech_log=1,oak_log=1),240,0,0,['bronze_saw','copper_chisel']), 'M07'),
 (7, G('sawmill',1,'hands',dict(sawn_plank=16,beam=2,wooden_gears=1,iron=2,nails=1),480,0,0,['water_wheel','iron_saw']), 'T10'), (7, G('windmill',1,'hands',dict(beam=6,sawn_plank=30,cloth=16,wooden_gears=2,millstone=2,nails=2,rope=4),900,0,0,['iron_saw']), 'P02'),
 (7, G('plant_ash',1,'campfire',dict(saltwort=1),10,24,650,[]), 'M05'), (7, G('glass',6,'glass_furnace',dict(white_sand=1,plant_ash=5,charcoal=6),40,12,1200,['big_bellows']), 'M05')]
OLD = {'glass', 'fish'}                                                          # old things that get a second or a corrected way
SEASONAL = {'acorn', 'chestnut', 'honey', 'beeswax', 'wool'}
# food: energy in one kg as you gather it (after shells, bones and peel), kcal. Usual food-table values, rounded
KCAL = dict(barley=3500, flour=3450, acorn=2000, honey=3040, chestnut=1230, egg=1250, sweet_potato=820, potato=730, goat_milk=690, fish=660, carrot=370, cabbage=210, pumpkin=210, shellfish=160, radish=145, bamboo_shoot=110)
DAY = 3600                                                                      # kcal in a full Food bar: one hard-working day
RATE = dict(sleep=(2, 2), light=(4, 4), walk=(6, 5), heavy=(10, 9))             # points an hour: food, water. 1 food point = 36 kcal, 1 water point = 40 ml
HOURS = dict(sleep=8, light=9, walk=4, heavy=3)
rot = lambda T: (1 + .1*max(T, 0))**2                                           # how many times faster fish spoils than in ice

def merged():
    """our rules plus the new ones; the saltwort glass replaces the seaweed glass"""
    g = R.GATHER + [x[1] for x in GATHER]; m = [x for x in R.MAKE if x[0] != 'glass'] + [x[1] for x in MAKE]; kg = {**R.KG, **KG}; return g, m, kg
def reach(stage, without=()):
    """what you can have by the end of a stage"""
    tools = set().union(*[set(x) for x in R.GOALS[:stage]]); late = {x[1][0] for x in GATHER+MAKE if x[0] > stage and x[1][0] not in OLD} | (R.TOOLS - tools) | set(without); g, m, kg = merged(); have = {'hands'}
    while True:
        new = {x[0] for x in g if x[0] not in have | late and all(n in have for n in x[4])} | {x[0] for x in m if x[0] not in have | late and x[2] in have and all(i in have for i in x[3]) and all(n in have for n in x[7])}
        if not new: return have
        have |= new
def minutes(item, seen=()):
    """work inside one of a thing, without walking"""
    g, m, _ = merged(); a = [x for x in g if x[0] == item]
    if a: return a[0][3]/a[0][2]
    r = [x for x in m if x[0] == item][0]; return (r[4] + sum(minutes(i)*n for i, n in r[3].items()))/r[1]
def cabin():
    """the whole log cabin: raw things, kilos, trips, hours"""
    parts = [x[1] for x in MAKE if x[1][0] in ('cabin_base', 'cabin_walls', 'cabin_roof', 'fireplace')]; raw = {}
    for p in parts:
        for i, n in p[3].items(): raw[i] = raw.get(i, 0) + n
    return raw, sum(p[4] for p in parts)
def reach_free(stage):
    """what the tools of a stage would allow, whatever stage a new recipe was filed under"""
    keep = list(GATHER), list(MAKE)
    GATHER[:] = [(1, x[1]) for x in GATHER]; MAKE[:] = [(1, x[1], x[2]) for x in MAKE]
    try: return reach(stage)
    finally: GATHER[:], MAKE[:] = keep
def check():
    g, m, kg = merged(); bad = []; early = {}
    for x in m:
        i = sum(kg[a]*b for a, b in x[3].items()); o = kg[x[0]]*x[1]
        if o > i + 1e-6: bad.append((x[0], round(i, 2), o))
    assert not bad, ('weighs more than what went in', bad)
    names = {x[1][0] for x in GATHER+MAKE} - OLD; assert names == set(KG), names ^ set(KG)
    for s in range(1, 8):
        have = reach(s); miss = {x[1][0] for x in GATHER+MAKE if x[0] <= s} - have; assert not miss, ('not possible in stage', s, miss)
        soon = {x[1][0] for x in MAKE if x[0] == s and x[1][0] not in OLD} & reach_free(s-1) if s > 1 else set()
        if soon: early[s] = sorted(soon)
    full = reach(7); assert not set(kg) - full, ('dead end', set(kg) - full)
    tied = set(kg) - reach(7, SEASONAL) - SEASONAL; assert not tied & set(R.KG), ('an old thing now waits for a season', tied & set(R.KG))
    assert 'glass' not in reach(7, {'saltwort'}), 'the check itself is broken'
    for x in MAKE:                                                              # heat: no recipe hotter than the fire it uses
        top = dict(campfire=750, drying_rack=750, oven=1000, glass_furnace=1250).get(x[1][2]); assert not top or x[1][6] <= top, x[1]
    poles = [x[1][3]['bamboo'] for x in MAKE if x[1][0] == 'raft'][0]; lift = poles*R.KG['bamboo']*(1/.35 - 1); assert lift >= 70 + 40, ('the raft sinks', lift)      # hollow bamboo weighs about 0.35 kg a litre
    boil = [x[1] for x in MAKE if x[1][0] == 'clean_water'][0]; assert boil[3]['stick']/boil[1] >= .23, 'too little wood to boil the water'                       # 0.7 kg for 3 litres on an open fire
    e = {**KCAL}; assert e['flour'] <= e['barley']*1.05, 'flour holds more energy than grain'
    f = sum(RATE[k][0]*h for k, h in HOURS.items()); w = sum(RATE[k][1]*h for k, h in HOURS.items()); assert 90 < f < 115 and 90 < w < 110, (f, w)
    return dict(early=early, new=len(KG), recipes=len(MAKE), tied=sorted(tied), food=f, water=w)
if __name__ == '__main__':
    print(check()); raw, t = cabin(); kg = merged()[2]; src = {x[0]: x[1] for x in merged()[0]}
    print('cabin', raw, 'kg', sum(kg[i]*n for i, n in raw.items()), 'hours', t/60)
    for i in 'cobble stick shellfish cord fish clay reeds basket pine_log flour bread cloth pot charcoal copper bronze iron glass'.split(): print(i, round(minutes(i), 1), end=' | ')
