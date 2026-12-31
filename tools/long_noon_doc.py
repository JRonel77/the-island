"""Writes island/LONG-NOON-AUDIT.md: what we can merge from The Long Noon. Change this script or the data next to it, not the document."""
import sys, json, math, os, collections
sys.dont_write_bytecode = True
import island_rules_before_audit as R, island_year as Y, long_noon_recipes as N
from long_noon_verdicts import V, HAVE, TAKE, FIX, LATER, LEAVE, OK, NEAR, NO, FICTION, PLAY
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OLD = json.load(open(HERE+'/long_noon_old.json')); ISL = json.load(open(ROOT+'/island/island.json')); PL = ISL['places']
res = N.check(); g, m, KG = N.merged(); T = {t['id']: t for t in OLD}
assert set(T) == set(V) and all(x[1][1] in PL for x in N.GATHER)
# ---- the old design, tested
def closure(goal, drive='P01', fish='F02'):
    seen, st = set(), [goal]
    while st:
        x = st.pop()
        if x in seen: continue
        seen.add(x); st += T[x]['all']; o = T[x]['one']
        if o: st.append(drive if drive in o else fish if fish in o else o[0])
    return len(seen)
assert (closure('A09'), closure('A10'), closure('L07'), closure('W10')) == (33, 47, 9, 25)
ot = collections.Counter(); omin = 0
for k in ('H02', 'H03', 'H04'):
    for i, n in T[k]['inputs'].items(): ot[i] += 4*n
    omin += 4*T[k]['minutes']
assert (ot['log'], ot['leaf'], ot['cord'], ot['stick'], omin) == (16, 36, 20, 8, 400)
# ---- helpers
def many(d): return ', '.join('%g %s' % (n, PLURAL[i][n > 1] if i in PLURAL else N.long(i) if n <= 1 or N.long(i)[-1] == 's' or i in PLURAL_SAME else N.long(i)+'s') for i, n in d.items())
PLURAL_SAME = {'fish', 'bamboo', 'pitch', 'water', 'resin', 'charcoal', 'driftwood', 'limestone', 'lime', 'flour', 'barley', 'ochre', 'salt', 'wool', 'oil', 'white_sand', 'plant_ash', 'saltwort', 'mulberry_bark', 'paper', 'beeswax', 'cloth', 'shellfish'}
PLURAL = dict(reeds=('bundle of reeds', 'bundles of reeds'), paper=('sheet of paper', 'sheets of paper'), wooden_gears=('pair of wooden gears', 'pairs of wooden gears'), nails=('bag of iron nails', 'bags of iron nails'), saltwort=('bundle of saltwort', 'bundles of saltwort'), clay=('basket of clay', 'baskets of clay'), sand=('basket of sand', 'baskets of sand'))
hm = lambda t: '%g min' % t if t < 120 else '%g h' % round(t/60, 1)
name = lambda i: N.long(i)[0].upper() + N.long(i)[1:]
count = collections.Counter(v[1] for v in V.values()); sci = collections.Counter(v[0] for v in V.values())
raw, build = N.cabin(); src = {x[0]: x for x in g if x[0] != 'fish'}
kg = collections.defaultdict(float); gather = 0
for i, n in raw.items():
    if i == 'rope': i, n = 'vine', n*2
    kg[src[i][1]] += KG[i]*n; gather += n/src[i][2]*src[i][3]*R.speed(i, 4)
def haul(load): t = {p: math.ceil(k/load) for p, k in kg.items()}; return sum(t.values()), sum(c*2*PL[p]['walk_later'] for p, c in t.items())/60
total = sum(kg.values()); (tb, wb), (tc, wc) = haul(25), haul(100)
keep = lambda T_, ice=14: ice/N.rot(T_)
D = math.sqrt(2*5e-7/(2*math.pi/(365*86400))); swing = 11*math.exp(-2/D)          # yearly temperature wave 2 m down
FOODS = [('barley', 'Barley grain'), ('flour', 'Flour'), ('acorn', 'Acorns, leached first'), ('chestnut', 'Chestnuts'), ('egg', 'Eggs'), ('sweet_potato', 'Sweet potatoes'), ('potato', 'Potatoes'), ('goat_milk', 'Goat milk'), ('fish', 'Fish'), ('carrot', 'Carrots'), ('cabbage', 'Cabbage'), ('shellfish', 'Clams, in the shell'), ('radish', 'Radishes')]
food, water = res['food'], res['water']
L = []; w = L.append
def table(head, rows, right=()):
    w('| '+' | '.join(head)+' |'); w('|'+'|'.join('--:' if i in right else '---' for i in range(len(head)))+'|')
    for r in rows: assert len(r) == len(head), r; w('| '+' | '.join(str(c) for c in r)+' |')
    w('')
# ---- the document
w('# The Long Noon: what we can merge into the island\n')
w('Audit, 31 December 2026. I read the whole design page (24,000 words) and the Tech Tree sheet. **Only rules were taken. No art, no colours and no pictures**: the art folders next to it were not opened, and the art chapter was not used. Your files are unchanged, and nothing here is in the game yet.\n')
w('## 1. The short answer\n')
w('**Yes, it can be merged, and it fills real gaps.** The two designs fit together well, because each is strong where the other is weak:\n')
w('- **The Long Noon is strong on daily life:** body, sleep, food that goes bad, a home that matters, repair, storage. Our island has almost none of that written down.\n- **Our island is strong on materials:** real ores, heat, weight, seasons, tides. That is exactly where The Long Noon is weakest.\n')
w('So: **take the life rules, keep our materials, and correct the recipes.** Of its 120 technologies:\n')
table(['Verdict', 'How many', 'Meaning'], [[HAVE, count[HAVE], 'We already have it, usually with better science'], [TAKE, count[TAKE], 'The idea is sound. Only names change'], [FIX, count[FIX], 'Good idea, wrong recipe. Corrected in section 5'], [LATER, count[LATER], 'Fits, but needs visitors, glass or a bigger house first'], [LEAVE, count[LEAVE], 'The time-travel story, most of the electricity, and things flat land does not need']], (1,))
w('For the science alone: %d are right, %d nearly right, %d wrong, %d are pure fiction, and %d are game rules that science cannot judge.\n' % (sci[OK], sci[NEAR], sci[NO], sci[FICTION], sci[PLAY]))
w('## 2. Is the old design sound?\n')
w('As a system, yes. I tested it by script:\n')
w('- All 120 technologies can be reached. Nothing goes in a circle and nothing is a dead end.\n- The page and the sheet agree on all 120: same ingredients, same minutes.\n- Its own sums are right: 33 steps to the first ending, 47 to the second, 9 to the bed, 25 to the shower, and the cottage bill of 16 logs and 400 minutes.\n')
w('The weak side is the materials. There are 31 of them and most are too general: one "stone", one "fiber", one "ore", one "seed" for every plant. That is why so many combinations cannot be real.\n')
w('## 3. The combinations that cannot be real\n')
w('Ordered by how much they matter.\n')
table(['Old combination', 'Why it fails', 'What is right'], [
 ['2 sand + 1 charcoal = 2 glass', 'Pure sand needs about 1,700 °C. No furnace here gets there [9]', 'Sand with **soda and lime**. Ash of the saltwort plant holds both. With it, sand melts at the 1,200 °C we can reach'],
 ['2 ore + 1 charcoal = 2 iron', 'Weight from nothing. Even the best ore is only 72% iron, and much stays in the slag', '10 kg of iron sand + 12 kg of charcoal = 3 kg raw lump = 2 kg of iron (ours)'],
 ['2 logs = 4 charcoal', 'Charcoal weighs 4 to 6 times **less** than its wood', '52 kg of dry logs = 10 kg (ours)'],
 ['1 fruit = 2 seeds for grain, roots, dye or fruit', 'A seed only grows into its own kind', 'Each crop has its own seed (ours)'],
 ['1 fish + 1 root = 2 bowls worth 90', 'The parts are worth 72 when roasted. A pot cannot add food', 'A stew is the sum of its parts. Then **any** mix works'],
 ['Coil + iron + glass = fridge', 'Cold needs a sealed gas and a compressor', 'Root cellar, or a wet pot-in-pot cooler in dry weather'],
 ['Glass + wire + iron + charcoal = battery', 'No chemistry in it that can store a charge', 'Leave it out. The river runs day and night, so there is nothing to store'],
 ['Glass + wire + iron = electric lamp', 'The thread burns up at once unless the bulb is empty of air [13]', 'Oil lamp (ours)'],
 ['1 clay + 1 cord + 1 fruit = lamp for 6 hours', 'Fruit is mostly water', 'Fish oil or camellia oil (ours)'],
 ['2 tiles + 2 charcoal + 1 sand = clean water at once', 'Charcoal improves taste. It does not kill germs', 'Slow sand filter: a living film grows in the sand over some weeks and stops 80 to 98% of gut bacteria [3]. Boiling is safer'],
 ['Fish dried in 6 hours', 'Split fish takes 2 to 5 sunny days [4]', 'Salt first, then 3 dry days'],
 ['Compost in 24 hours', '2 to 3 weeks at the very fastest [6]', '14 days (ours)'],
 ['Fruit tree in 5 days', 'Years', 'Wild chestnuts at once, planted trees after 84 days, fruit only in their season'],
 ['Honey every 2 days', 'Bees fill the combs once, over a whole summer', 'Once a year, 5 kg a hive, and leave them half'],
 ['Dugout boat in 90 minutes', 'With stone tools it took at least three people 17 days, more than 300 hours of work together [12]', 'Bamboo raft, 2.5 hours'],
 ['Flowers + water = wall paint', 'Lime destroys most plant colours [11]', 'Lime with rusty earth, charcoal or green ore']])
w('## 4. The rules of play, one by one\n')
w('This is where The Long Noon has most to give.\n')
w('### Body and time\n')
MECH = ['Rule in The Long Noon', 'Verdict', 'On our island']
table(MECH, [
 ['Ten bars: food, water, energy, bladder, hygiene, comfort, fun, company, shelter, surroundings', 'Take four', '**Food, Water, Rest, Warmth.** Real, and each one gives a reason to build something. Comfort and surroundings become one home score. See section 6'],
 ['Below 30 a warning, below 10 serious, and the warning only comes back after you recover', TAKE, 'As it is'],
 ['Low bars make **work take longer**, not walking', TAKE, 'Fits your wish of one steady walking speed. The cost goes on the clock'],
 ['Nobody dies. You collapse, lose some hours and wake at home, and your load waits where you dropped it', TAKE, 'As it is'],
 ['Hard work costs more food, water and rest', TAKE, 'With real numbers, section 6'],
 ['Sleep: a better bed gives rest faster. Wet, cold or noisy sleep gives less', TAKE, 'Reed mat, raised bamboo bed, rope bed, wool quilt. Cold comes from the real night temperature'],
 ['Day of 19 real minutes, with pause and faster speeds', 'Take part', 'Ours is 7.7 minutes. With meals and sleep that is too short. I suggest **12**, and time runs faster while you sleep or do long work'],
 ['List of eight orders, and a person who acts on their own', LEAVE, 'You steer the farmer yourself. We only take "make 5 of these" in one go'],
 ['Before you start, see the time, the cost and what is missing', TAKE, 'Tapping a missing part opens its recipe'],
 ['Stopped work keeps its progress', TAKE, 'A half-cut tree already works this way'],
 ['Fires, drying and growing go on while you are away', TAKE, 'Kiln, charcoal, drying rack. Nothing runs while the game is closed'],
 ['Mood, two character traits, daily wishes, life goals', LATER, 'First the body must work well']])
w('### Things, food and tools\n')
table(MECH, [
 ['Six slots, ten things in each', LEAVE, 'We count kilos. A log and a leaf are not equal'],
 ['Crafting uses stores nearby', TAKE, 'Everything within about 12 steps of where you work'],
 ['"Always keep at least 5 of this"', TAKE, 'So you never burn your last seed or cord'],
 ['Food goes bad, oldest is used first', FIX, 'One formula with the real temperature, section 6. Cold months keep food longer, and that is a reason to plan'],
 ['River water and clean water never mix', TAKE, 'Raw water for plants and animals, boiled water to drink'],
 ['Tools get blunt, are never lost, and are sharpened', TAKE, 'Ours never wear out, a hole in our rules. Stone axe: grind it every 5 trees. Copper 8, bronze 15, iron 30. My starting numbers'],
 ['Machines need service after 40 hours', LATER, 'Wooden gears and the wheel, stage 7'],
 ['Learn by making it once. No points, no locks', HAVE, 'Same idea as ours'],
 ['Two ways to reach one goal', HAVE, 'Our section 13. We should add more'],
 ['Six skills that make you up to 15% faster', TAKE, 'Practice really does that. Small, and only on the clock'],
 ['Every upgrade must change a route, a decision or a habit', TAKE, 'A good test for everything we add']])
w('### House\n')
table(MECH, [
 ['Floor by tile, walls by edge, any shape you like', LATER, 'You want a beefy log cabin. Free-form walls would look like the flat ones you rejected. First **one real cabin, built in 4 parts that you can see go up**'],
 ['Rooms are found automatically and get a score', FIX, 'One home score with visible reasons: dry, warm, light, chimney, bed, table, food in store'],
 ['A good home gives better sleep', TAKE, 'This makes the cabin worth its %d logs' % raw['pine_log']],
 ['A fire indoors needs a vent', TAKE, 'Real danger, real reason for a chimney'],
 ['Noise, privacy and who can see you', LEAVE, 'Only matters with other people'],
 ['Dirt marks and daily sweeping', LEAVE, 'Work without a decision'],
 ['Taking a building down returns half', TAKE, 'Logs and stones yes, clay no']])
w('### Island and world\n')
bag = [7, 4, 3, 8, 10]
table(MECH, [
 ['Two fixed low tides every day', LEAVE, 'Our tides follow the moon. We take the **warning 30 minutes before** the water returns'],
 ['Weather drawn from a shuffled bag, so luck never runs wild', TAKE, 'With our own chances of rain: %d rainy days in spring, %d in summer, most of them early, %d in autumn including 2 storms, %d in winter' % (bag[0], bag[1]+bag[2], bag[3], bag[4])],
 ['Hot days, rain and gales each change what is wise to do', TAKE, 'Rain waters the field and stops drying and open fires'],
 ['Fish live in a pool with a limit, and recover if left alone', TAKE, 'Better than ours. More traps in one place then catch no more fish'],
 ['Most things return every dawn', LEAVE, 'Ours return at their own natural speed'],
 ['Animals take food left outside', TAKE, 'Crows, mice, boar. A reason for the storehouse'],
 ['Events always have a cause you can see', TAKE, 'At most one a day. No bad luck out of nowhere'],
 ['Three visitors, trust, a lodger with chores', LATER, 'Our plan so far is nobody at first. They fit after the dock'],
 ['Barter without money', TAKE, 'For the trading boat, section 7'],
 ['Machines share the power of one wheel', TAKE, 'In real kilowatts, section 7'],
 ['Electric network', LEAVE, 'Generator possible, lamp and battery not. See the questions at the end'],
 ['Time story: stopped watch, frozen food, message to the future', LEAVE, 'Not science. It is a good story, so this one is your call'],
 ['Two endings', LEAVE, 'Ours stays open'],
 ['A sheet that shows how many hours you won back', TAKE, 'Every season: hours spent carrying, gathering, making, resting. You see what your cart or your well did for you']])
w('## 5. The corrected recipes\n')
w('Written in the same form as our own list and tested together with it: **%d new things, %d recipes**. No dead ends, nothing weighs more than what went in, no fire is asked for more heat than it has, the raft floats, and water gets enough wood to boil. A recipe in brackets shows the old idea it comes from. "Stage" is where it first makes sense. Amounts and minutes are my starting values. One fish, flour or river water is 1 kg, one salt 100 g, one basket of clay or sand 5 kg.\n' % (res['new'], res['recipes']))
rows = []
for st, x, idea in sorted(N.MAKE, key=lambda a: a[0]):
    where = {'hands': 'by hand'}.get(x[2], N.long(x[2])); t = hm(x[4]) + (', then %g h' % x[5] if x[5] else '')
    rows.append([st, '**%s**%s%s' % (name(x[0]), ' x%d' % x[1] if x[1] > 1 else '', ' (%s)' % idea if idea else ''), many(x[3]), where + (', %d °C' % x[6] if x[6] else ''), t, ', '.join(N.long(i) for i in x[7]) or '-'])
table(['Stage', 'Makes', 'From', 'Where', 'Time', 'Needs'], rows, (0,))
w('New things to gather:\n')
table(['Stage', 'Thing', 'Place', 'Each time', 'Work', 'Needs', 'Comes back', 'Note'], [[st, name(x[0]), PL[x[1]]['name'], '%d (%g kg)' % (x[2], KG[x[0]]*x[2]), '%d min' % x[3], ', '.join(N.long(i) for i in x[4]) or 'bare hands', '%d day%s' % (x[5], 's'*(x[5] > 1)) if x[5] else 'always', x[6]] for st, x in N.GATHER], (0,))
w('### The log cabin\n')
w('Our document jumps from a hut to a glasshouse. There is no cabin in it, although the house in the prototype is a beefy log cabin after your corrections. This is the biggest gap The Long Noon points to.\n')
w('- **Four parts:** stone base, log walls, roof, fireplace with chimney.\n- **Material:** %s. Together about %s kg.\n- **Work:** %d hours of building and %d hours of gathering.\n- **Carrying:** %d trips and %d hours of walking with baskets, or %d trips and %d hours with the handcart. A clear reason to make the cart first, or to build one part at a time.\n' % (many(raw), format(round(total), ','), round(build/60), round(gather/60), tb, round(wb), tc, round(wc)))
w('## 6. The four bars in real numbers\n')
w('**Food.** A full bar is one hard-working day: %s kcal. That agrees with the FAO range for an active life, 2 to 2.4 times what the body burns at rest [14], for an adult who burns about 1,650 kcal a day at rest. One point is 36 kcal.\n' % format(N.DAY, ','))
table(['An hour of', 'Food', 'Water'], [['Sleep', -N.RATE['sleep'][0], -N.RATE['sleep'][1]], ['Light work', -N.RATE['light'][0], -N.RATE['light'][1]], ['Walking', -N.RATE['walk'][0], -N.RATE['walk'][1]], ['Chopping, digging, carrying', -N.RATE['heavy'][0], -N.RATE['heavy'][1]]], (1, 2))
w('A day of 8 hours sleep, 9 light, 4 walking and 3 heavy costs **%d food and %d water**, so about one full bar of each. A full water bar is 4 litres, and part of it comes in with the food. Above 25 °C water costs half as much again.\n' % (food, water))
w('**What feeds you for one day**, if you eat nothing else:\n')
table(['Food', 'Energy in 1 kg as gathered', 'Points for 1 kg', 'Needed for one day'], [[lab, format(N.KCAL[k], ',')+' kcal', round(N.KCAL[k]/36), '%.1f kg' % (N.DAY/N.KCAL[k])] for k, lab in FOODS], (1, 2, 3))
w('This makes choices logical by itself. Radishes are quick but cannot feed you. Grain is worth the wait. Five or six speared fish are a day\'s food and cost about %.1f hours of fishing. All seven stages, 55 days, take about %s kcal: %d fish, or %d kg of barley.\n' % (N.DAY/N.KCAL['fish']*25/60, format(round(55*N.DAY, -3), ','), round(55*N.DAY/N.KCAL['fish']), round(55*N.DAY/N.KCAL['barley'])))
w('**Any stew works.** Put in any food you have. The bowl gives the sum of what went in, plus water and warmth. So we never need a list of "allowed" combinations, and nothing appears from nothing.\n')
w('**Freshness.** Fish spoils (1 + temperature / 10)² times faster than on ice. This fits the FAO table for chilled fish [15]. For a fish that keeps 14 days on ice, our climate means:\n')
days = [('Spring 1', 0), ('Spring 28', 27), ('Summer 19', 46), ('Autumn 28', 83), ('Winter 19', 102)]
table(['Day', 'Average temperature', 'Fresh fish keeps'], [[n, '%d °C' % round(Y.warmth(d)), '%.1f days' % keep(Y.warmth(d))] for n, d in days], (1, 2))
w('The Long Noon said 12 hours, always. Other foods use the same formula with their own best keeping time. A cellar dug 2 m deep stays between about %d and %d °C all year, while the air swings from 3 to 25. That is good for roots and grain, and only a small help for fish. Fish wants salt and smoke.\n' % (round(14-swing), round(14+swing)))
w('**Rest.** From The Long Noon: awake costs 4 an hour, heavy work 6. A mat gives 9 an hour, a raised bamboo bed 11, a rope bed 13, with a wool quilt 15.\n')
def felt(air, *x): return air + sum(x)
cold = lambda f: max(0, 18-f)*.5
w('**Warmth.** Take the air temperature. Wet clothes cost 6 °C, wind 5. A fire adds 6, a hut 3, a cabin with a fire 14, a straw cape 3, a wool quilt 10. Below 18 °C while you rest, the bar drops half a point an hour for every degree. While you work hard you only need about 2 °C. The first night of spring is around 2 °C:\n')
nights = [('On the beach', felt(2)), ('Hut', felt(2, 3)), ('Hut, fire at the door', felt(2, 3, 6)), ('Cabin with fire', felt(2, 14)), ('Cabin with fire, wool quilt', felt(2, 14, 10))]
table(['Where you sleep', 'Feels like', 'Warmth lost in 8 hours'], [[a, '%d °C' % f, round(cold(f)*8) or 'none'] for a, f in nights], (1, 2))
w('These warmth numbers are my own first guess, to be tuned by playing.\n')
w('**A rule for all waiting times.** Our year has 112 days instead of 365, so everything that follows the year runs about 3.3 times faster: growing, compost, ripening. Everything that follows the day keeps its real time: sleep, drying in the sun, food going bad. Work and fire keep their real time too. Trees are the one big exception: for the sake of play they grow in 42 to 84 days instead of decades, and planted fruit trees follow them.\n')
w('## 7. Power and trade\n')
kw = 4.8*.5
w('**Power.** The Long Noon gives a wheel "2 drive" and lets machines share it. We can use real numbers: our wheel has 4.8 kW of water, and about half, **%.1f kW**, reaches the machines. A grown person keeps up about 0.075 kW.\n' % kw)
table(['Machine', 'Takes'], [['Millstones', '1.5 kW'], ['Saw', '2 kW'], ['Hammer for iron', '1 kW'], ['Furnace bellows', '0.5 kW']], (1,))
w('So hammer and bellows can run together, but not the saw and the millstones. You decide what the river does today. The loads are my estimates.\n')
w('**Trade.** Fair price = the minutes of work inside a thing, everything included except walking. The computer works it out from the recipes, so nobody has to invent prices:\n')
table(['Thing', 'Minutes of work inside one'], [[name(i), round(N.minutes(i))] for i in ('cobble', 'cord', 'clay', 'pot', 'basket', 'cloth', 'flour', 'copper', 'bronze', 'iron')], (1,))
w('## 8. All 120 technologies\n')
w('"Old recipe" is what The Long Noon asked for. The last column is what I propose.\n')
BR = collections.OrderedDict()
for t in OLD: BR.setdefault(t['branch'], []).append(t)
short = lambda d: ', '.join('%d %s' % (n, {'coal': 'charcoal'}.get(i, i)) for i, n in d.items()) or '-'
for b, ts in BR.items():
    w('### %s\n' % b); table(['', 'Name', 'Old recipe', 'Science', 'Verdict', 'On our island'], [[t['id'], t['name'], '%s; %d min' % (short(t['inputs']), t['minutes']), V[t['id']][0], '**%s**' % V[t['id']][1] if V[t['id']][1] in (TAKE, FIX) else V[t['id']][1], V[t['id']][2]] for t in ts])
w('## 9. What this audit found wrong in our own rules\n')
w('Comparing goes both ways. These are mistakes or gaps in my island document. **Repaired since, on 31 December 2026,** when steps 1 to 4 were built. The raft is so far only in the document, not in the game.\n')
table(['Problem', 'Repair'], [
 ['**Nothing to eat on days 1 to 3.** The first food is the fish trap on day 4, and nothing in stage 1 can catch a fish', 'Clams and a fish spear in stage 1'],
 ['**No log cabin at all** between the hut and the end', 'The four parts in section 5'],
 ['**Hunger, thirst and cold "make you slow"**, although you said slowdown is annoying', 'Work takes longer on the clock. Walking stays the same'],
 ['**Soda from seaweed is far too generous,** perhaps ten times. Seaweed ash really was used for glass, but it holds only 1 to 8% soda. Saltwort ash reaches 20 to 30% [16]', 'Saltwort from the Salt Flats: 5 kg of ash for 6 kg of glass'],
 ['**No harvest amounts.** The document says when crops ripen, not how much you get', 'Must be set before farming, with the energy table above'],
 ['**Tools never wear out**', 'Sharpening, section 4'],
 ['**The river gate has a hole.** Anyone with bamboo and rope would build a raft', 'Allow it: stage 2, 32 poles to carry you and 40 kg, calm days only. The bridge still wins, because it takes the cart'],
 ['**Clay pots do not dry before firing.** A damp pot bursts', 'One more day of drying'],
 ['**Planks need a copper wedge.** Stone-age people split straight logs with wooden wedges too', 'Allow it for cedar, but slower']])
w('## 10. Suggested order\n')
w('Each step can be played before the next one starts.\n')
table(['Step', 'What comes in', 'Why then'], [
 ['1. **The first night**', 'Campfire, spear, clams, roast fish, hut, reed mat, four bars, sleep, 12-minute day', 'It is the next step in our plan anyway, and it makes gathering matter'],
 ['2. **Food that lasts**', 'Pots, boiled water, free stew, freshness, salt and smoke, storehouse, rain, sharpening', 'Now one good day helps the next'],
 ['3. **Field and kitchen**', 'Crops with harvest amounts, quern, oven, bread, compost', 'Grain only pays off with a store'],
 ['4. **The log cabin**', 'Four parts, bed, table, chest, home score', 'Needs the copper axe'],
 ['5. **Boat and barter**', 'Dock, flag, prices from work, sheep, wool quilt', 'You have things worth trading'],
 ['6. **River power**', 'Wheel, wooden gears, shared kilowatts, sawmill, glass', 'The end of our seven stages']])
w('## 11. For you to decide\n')
table(['Question', 'What I suggest', 'Why'], [
 ['Four bars or all ten?', '**Four**, plus one home score', 'Each of the four has a real cause and a real answer. Bladder, hygiene, fun and company mostly add errands when you live alone'],
 ['The time story?', '**Leave it out**', 'You want science and logic. The stick in the sun keeps its nicest scene, the noon shadow'],
 ['Electricity after stage 7?', '**No**', 'A generator is possible here. Lamps are not, and neither is a good battery, so there would be little to use it for'],
 ['Visitors?', '**After the dock**', 'They need a house, spare food and something to trade']])
w('## 12. What I did not check\n')
w('- Whether it is fun. Four bars, a 12-minute day and the cabin price have to be played.\n- The numbers I marked as mine: warmth, tool wear, machine loads and all minutes.\n- Food energies are usual food-table values, rounded. I did not look each one up again.\n- For honey I only found one study of the Asian honeybee, and it does not say how often honey was taken.\n- I opened the pages on fish spoilage, sand filters, seaweed ash and the dugout myself. The other sources I read as search summaries.\n')
w('## Sources\n')
for i, s in enumerate([
 'Boiling water: [CDC, how to make water safe](https://www.cdc.gov/water-emergency/about/index.html)',
 'Storage of toilet waste: [EcoSanRes fact sheet 5](https://susana.org/_resources/documents/default/2-323-esr-factsheet-5-en.pdf) and [SSWM, dehydration and storage](https://sswm.info/humanitarian-crises/camps/sanitation/collection-and-storage-treatment/dehydration-and-storage)',
 'Slow sand filters: [CDC fact sheet](https://stacks.cdc.gov/view/cdc/41390) and [University of South Florida booklet](https://www.usf.edu/nsf-ires/documents/mccannprojectsupplementary/bsf-booklet.pdf)',
 'Drying fish: [FAO, drying of fermented fish](https://www.fao.org/3/t0685e/T0685E06.htm)',
 'Smoking fish: [FAO, artisanal fish smoking](https://www.fao.org/flw-in-fish-value-chains/value-chain/flw-in-fish-value-chainsvalue-chainprocessing-storage/artisanal-fish-smoking/es/)',
 'Compost: [University of California](https://ucanr.edu/sites/mgfresno/files/380455.pdf) and [UMass Extension](https://www.umass.edu/agriculture-food-environment/vegetable/fact-sheets/compost-production-analysis-regulation)',
 'The saying about fruit trees: [Japanese proverbs](https://en.wikiquote.org/wiki/Japanese_proverbs)',
 'Honey from log hives: [comparison of hive types, 2025](https://link.springer.com/10.1007/s44187-025-00704-z), and [FAO on the Asian honeybee](https://www.fao.org/4/x0083e/x0083e05.htm)',
 'Glass: [Soda-lime glass](https://en.wikipedia.org/wiki/Soda%E2%80%93lime_glass)',
 'Wooden teeth in mills: [Newhall Mill](https://www.newhallmill.uk/stone-nut-gear-wheel/)',
 'Colours that survive lime: [Building Conservation, limewash](https://buildingconservation.com/articles/decorative-protective-limewash/decorative-protective-limewash.htm)',
 'Dugout boat with stone tools: [Pennsylvania dugout canoe project](https://pahistoricpreservation.com/experimental-archaeology-the-historical-and-museum-commission-building-dugout-canoe/). The hours are my sum of its days and people',
 'Light bulbs and vacuum: [Sprengel pump](https://en.wikipedia.org/wiki/Sprengel_pump) and [Rutgers, Edison Papers](https://edison.rutgers.edu/life-of-edison/biographical-essays/lighting/the-platinum-filament-lamp)',
 'Energy for an active life: [FAO, human energy requirements](https://www.fao.org/4/Y5686e/y5686e07.htm)',
 'Spoilage and temperature: [FAO, quality changes and shelf life of chilled fish](https://www.fao.org/3/v7180e/v7180e07.htm). The simple formula is mine. It gives the same days as the table at 5, 10 and 15 °C',
 'Plant ash and seaweed ash: [Glasswort](https://en.wikipedia.org/wiki/Glasswort), [Salsola soda](https://en.wikipedia.org/wiki/Soda_inermis) and [17th-century glass making](https://verre-histoire.org/colloques/innovations/pages/p301_01_dungworth.html)',
 '[MIT D-Lab, clay pot coolers in Mali](https://d-lab.mit.edu/sites/default/files/inline-files/GHTC%20-%20Evaluation%20of%20Low-Cost%20Evaporative%20Cooling%20Technologies%20for%20Improved%20Vegetable%20Storage%20in%20Mali.pdf)',
 '[Open source all-iron battery 2.0](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9041250/)'], 1): w('%d. %s' % (i, s))
out = '\n'.join(L).replace('\n\n\n', '\n\n')+'\n'; open(ROOT+'/island/LONG-NOON-AUDIT.md', 'w').write(out); print(len(out), 'characters,', len(L), 'lines;', dict(count), dict(sci), 'cabin', round(total), 'kg', round(build/60), round(gather/60), (tb, round(wb, 1)), (tc, round(wc, 1)))
