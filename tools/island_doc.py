"""Writes island/ISLAND.md. All numbers come from the other island scripts, so text and data cannot drift apart.
Run island_map.py first (it writes island.json), then: python island_doc.py"""
import json, math
from island_map import *
steps=R.check(); L,PL,br,t0,b0,t1,b1=world(); D=json.load(open(ROOT+'/island/island.json')); P=D['places']; NUM={k:i+1 for i,(k,_) in enumerate(NAMES)}; long=R.long
q=lambda v: ('%g'%round(v,1)); cap=lambda s:s[0].upper()+s[1:]
def table(head, rows, right=()): return '| '+' | '.join(head)+' |\n|'+'|'.join('--:' if i in right else '---' for i in range(len(head)))+'|\n'+'\n'.join('| '+' | '.join(str(c) for c in r)+' |' for r in rows)+'\n'
COUNT=('shell','log','basket','rack','barrel','lamp','pot','crucible','stick','cobble','vine','brick','plank','bar','millstone','cord','rope','bloom','ladder')
def many(i,n):
    s=long(i); s=s.replace('set of','sets of').replace('bag of','bags of') if n>1 else s; return s+'es' if n>1 and s.endswith('torch') else s+'s' if n>1 and s.endswith(COUNT) else s
lst=lambda d: ', '.join(f'{q(n)} {many(i,n)}' for i,n in d.items())
B=R.budget(t0[0],t1[0],b0[0],b1[0],PL); cum=0; tot=sum(b['days'] for b in B)
walkt=lambda k: P[k]['walk_later'] if k in [n for n,_ in NAMES[WEST:]]+['bridge'] else P[k]['walk_day_1']
SITE={
'base':('Fresh water, sticks, willow rods, nettle fibre, fish','Flat ground 7 m above the sea, beside a river. Storm waves and floods stay below it, the woods break the cold wind, river mud makes the best soil, and ore can be reached without a bridge','Nothing'),
'beach':('Round stones, driftwood, shells, sand, seaweed. Pine logs and resin just behind','The river rolls stones down to the bay and waves drop them here. Black pine is the one tree that stands salt spray','Nothing. An axe for the pines'),
'clay':('Clay for pots and bricks','Slow water at the edge of a river drops its finest mud','Digging stick'),
'oak':('Oak logs, thick chestnut logs, *acorns, mushrooms, wild honey*','Medium rain and plenty of sun','Stone axe. Copper axe for thick trunks'),
'bamboo':('Bamboo poles, *spring shoots*','Warm, sheltered and near water, on loose ground that never stays soaked','Stone axe'),
'lime':('Limestone for lime and mortar','The nearest edge of an old reef that earthquakes lifted out of the sea','A stone and a basket'),
'marsh':('Reeds for roofs and bricks, *wild ducks, rice land*','River water cannot drain from ground this low and flat','Stone knife. A boardwalk makes it quick'),
'mulberry':('Bark for cloth, *paper, berries, leaves for silkworms*','Dry lime soil that most trees dislike','Stone knife'),
'mine':('Green ore at the surface, yellow and black ore below','Hot lava pushed against the old reef here. That contact is where copper and iron ore form [1]','A stone for the surface. See "The mine"'),
'vines':('Vines for rope, *wild grapes, kudzu root*','Damp gravel beside the river with gaps in the trees: water at the roots, something to climb, and light','Stone knife'),
'ash':('*Dark farm soil and grass*','An old flow of hot ash ran out of the volcano and settled here','Nothing. The soil needs treatment first'),
'saltpan':('*A sunny place for more salt pans*','Open, flat sand beside dry limestone','Nothing'),
'hot':('*Warm water: rest, and early seedlings*','Rain sinks into the mountain, warms up inside and comes out at its foot','Nothing'),
'blacksand':('Iron sand','Waves wash the lava. Light grains are carried off and heavy iron grains stay','Wooden bowl'),
'flint':('*Flint, bat droppings for the fields, wild goats*','Flint grows inside limestone, and rain dissolves limestone into caves','Torch for the cave, rope for the goats'),
'obsidian':('Lava millstones, *volcanic glass*','Lava that cooled fast turned to glass. Lava full of gas bubbles stays rough','Iron pick for millstones'),
'cedar':('Tall, straight cedar logs','Rain wind hits this slope first','Copper axe'),
'beech':('Beech for bent wheels','The yearly average here is close to 10 °C, where Japanese beech forest grows [2]','Copper axe. Snow in winter'),
'cliffs':('*Feathers, eggs, bird droppings*','The sea cuts into the foot of the volcano here. Seabirds nest where nothing can climb','Rope, spring only'),
'sulphur':('*Sulphur, and a view of the whole island*','Volcanic gas leaves yellow crystals at the vents','A calm day, not in winter'),
'bridge':('The way west','The river is narrow here, with firm ground on both sides','See stage 5'),
'camellia':('Camellia seed for lamp oil (autumn)','Mild coast, out of the salt wind','Nothing'),
'meadow':('*Second farm, large pasture*','Low, flat granite ground','Nothing'),
'tin':('Tin stone','Granite holds tin. Streams wash it out, and the heaviest grains drop where the water slows [3]','Wooden bowl'),
'whiteclay':('White clay that survives great heat','Warm rain rots granite into white clay','Digging stick'),
'islet':('*Oysters, and nests safe from wild boar*','A sand bar links it to the shore, just below normal sea level','Low tide'),
'whitesand':('Clean white sand for glass','Granite breaks into quartz grains and waves wash the rest away','Nothing'),
'wind':('*Windmill site, lookout*','Nothing stands between this point and the open sea','Nothing'),
'giants':('*Very thick cedar*','The wettest forest on the island','Iron saw'),
'wildvines':('*Large amounts of vine and wild grape*','A wet stream in the rainy north','Stone knife')}
def site(keys): return table(['#','Place','Square','Walk','Height','What you get','Why it is there','What you need'],[[NUM[k],'**'+P[k]['name']+'**',P[k]['square'],'-' if k=='base' else f"{max(1,walkt(k))} min",f"{P[k]['height_m']} m",*SITE[k]] for k in keys],(0,3,4))
assert set(SITE)==set(P)
near=[k for k,_ in NAMES[:11]]; farl=[k for k,_ in NAMES[11:WEST]]; west=[k for k,_ in NAMES[WEST:]]
# recipes
def rec(m): return [cap(long(m[0])),q(m[1]),lst(m[3]) ,long(m[2]) if m[2]!='hands' else 'by hand',f'{m[6]} °C' if m[6] else '-',f'{m[4]} min'+(f', then {m[5]} h' if m[5] else ''),', '.join(long(n) for n in m[7]) or '-']
def gat(g): return [cap(long(g[0])),P[g[1]]['name'],f'{g[2]} ({q(g[2]*R.KG[g[0]])} kg)',f'{g[3]} min',', '.join(long(n) for n in g[4]) or 'bare hands','always' if g[5]==0 else 'never' if g[5] is None else '1 day' if g[5]==1 else f'{g[5]} days']
STORY=[
('Land on the beach with nothing but a sack of seed (barley, peas and radish). Pick up what the sea and the river leave behind.','A sharp edge. With a knife you can cut willow, reeds and vines, and with an axe you can take trees.'),
('Learn fibre. Vines from the river woods become rope, and the first young pines and oaks come down.','The axe brings in wood to dry for charcoal, and the wooden bowl can wash sand for heavy grains later on.'),
('Learn fire. Wood must dry for 6 days before it makes good charcoal, so stack it early. Clay becomes pots, bricks and a kiln.','Charcoal and bamboo bellows. An open fire is too cool for metal. Charcoal with blown air reaches 1,200 °C, and copper melts at 1,085 °C.'),
('Three baskets of green ore make the first copper: an axe, a wedge and a chisel. Build the dock, and the trading boat starts to call.','Thick trunks. The bridge needs logs that a stone axe cannot fell in reasonable time.'),
('Cross the river. Tin Creek is '+str(P['tin']['walk_later'])+' minutes away instead of '+str(P['tin']['walk_day_1'])+'. Nine parts copper with one part tin make bronze, which melts lower and stays harder.','A bronze pick, props and a pump open the deep mine. A cart carries five times as much.'),
('Feed a tall furnace with iron sand or black ore. The iron never melts. It gathers in a soft lump that you hammer clean.','Iron teeth and nails for big water-tight timber work, and a plough for heavy soil.'),
('Let the river do the work. A wheel grinds grain and saws planks, white sand becomes glass, and you can sail.','The island is yours. From here the goal is balance: the forest, soil and animals must keep up with you.')]
def stages():
    global cum; out=''
    for k,b in enumerate(B):
        cum+=b['days']; tr=', '.join(f"{P[p]['name']} {n}" for p,n in sorted(b['trips'].items(),key=lambda c:-c[1])); raw={i:n for i,n in b['raw'].items() if n>=1}
        out+=f"### Stage {k+1}: {R.STAGES[k]}\n\n{STORY[k][0]}\n\n- **Make:** {lst(R.GOALS[k])}.\n- **Raw materials, everything included:** {lst({i:math.ceil(n-1e-9) for i,n in sorted(raw.items(),key=lambda c:-c[1]*R.KG[c[0]])})}.\n- **Trips at {R.LOAD[k]} kg each:** {tr}.\n- **Effort:** about {b['days']:.1f} days of project work ({cum:.0f} in total so far).\n- **What it opens:** {STORY[k][1]}\n\n"
    return out
# crops
SALTD=[5.5*math.exp(-(c-1)/1.6) for c in range(1,9)]
def crops():
    rows=[]
    for c,v in Yr.CROPS.items():
        g=[Yr.grow(c,d) for d in (0,14,28,42,56)]; w=' and '.join(Yr.name(a)+' to '+Yr.name(b) for a,b in Yr.runs(Yr.window(c)) if b-a>=5); dist=next((i+1 for i,s in enumerate(SALTD) if s<=v[2]),None) if v[2] else None
        rows.append([c,v[5],f'{v[0]:g} °C',v[1],*[x or '-' for x in g],w,f'{v[2]:g} dS/m' if v[2] else 'not known',f'{dist}' if dist else '-',f'{v[3]} L'])
    return table(['Crop','Family','Grows above','Warmth points','Spring 1','Spring 15','Summer 1','Summer 15','Autumn 1','Sow at home','Salt it stands [4]','Tiles from the sea','Water a day'],rows,(3,4,5,6,7,8,11))
f=lambda h: '%d:%02d'%(int(h),round(h%1*60)//5*5)
tide=table(['Day of the season','Bar is dry'],[[' and '.join(str(x) for x in d),', '.join(f'{f(a)} to {f(b)}' for a,b in Yr.open_hours(d[0]) if b-a>.25)] for d in ((1,15),(3,17),(5,19),(7,21),(8,22),(10,24),(12,26),(14,28))])
s,parts,w=base_score(L); t=s.copy(); sites=[]
for k in range(4): y,x=np.unravel_index(t.argmax(),t.shape); sites.append((ref(x,y),x,y,t[y,x],{a:parts[a][y,x] for a in parts})); t[(X-x)**2+(Y-y)**2<220]=0
hd=dict(water='Fresh water',flat='Flat',high='Safe height',shelter='Out of salt wind',shore='Near the shore',wood='Near wood',soil='Good soil',sun='Sun',room='Room to grow',ore='Ore on this side')
sitet=table(['Site']+[hd[k] for k in hd]+['Total'],[[('**Home Bay** ' if i==0 else '')+a]+[f'{100*p[k]:.0f}' for k in hd]+[f'**{100*v:.0f}**'] for i,(a,x,y,v,p) in enumerate(sites)],tuple(range(1,12)))
ok=lambda k,lim,tt: int(((L['plants']==k)&(tt[0]<lim)).sum()); o1,o2=ok(7,30,t0),ok(7,30,t1); land=int(L['land'].sum()); Q=L['flow'][br]*M*M*1.5*.6/3.156e7; kW=Q*9.81*3
raw10,_,_,_=R.bill({'iron':10},R.TOOLS); cu=sum(b['raw'].get('green_ore',0) for b in B); oak=[b['raw'].get('oak_log',0) for b in B]; good=L['land']&(L['slope']<.12)&(L['coast']>3)&~L['river']&~L['stream']&(L['salt']<3)&(L['plants']!=2); farm=int((good&(L['soil']==2)&(t1[0]<20)).sum())
rain=L['rain'][L['land']]; day_h=5.76/60
# how far upstream the main river lies 3 m higher than at the bridge
hr=[float(L['h'][br])]; at=br
while hr[-1]<hr[0]+3:
    up=[(y,x) for y,x in zip(*np.nonzero(L['river'])) if tuple(L['down'][y,x])==tuple(at)]; assert up,'the river ends before it has fallen 3 m'
    at=max(up,key=lambda c:L['flow'][c]); hr.append(float(L['h'][at]))
ditch=len(hr)-1
print(dict(oak30=(o1,o2),land=land,Q=Q,kW=kW,cu=cu,oak=oak,tot=tot,farm=farm,rain=(rain.min(),rain.max()),peak=L['h'].max(),raw10=raw10,sites=[(a,round(v,2)) for a,x,y,v,p in sites]))
SEED=dict(Radish='your sack',Peas='your sack',Barley='your sack',Cabbage='boat',Wheat='boat',Carrot='boat',Onion='wild, Pine shore',Potato='boat',Pumpkin='boat',Tomato='boat',Soybean='wild, West Meadow',Rice='boat')
SEED['Sweet potato']='boat'
def crop1():
    rows=[]
    for c,v in Yr.CROPS.items():
        r=[x for x in Yr.runs(Yr.window(c)) if (x[1]-x[0])%112>=5]; rows.append([c,f'{v[0]:g} °C',v[1],*[Yr.grow(c,d) or '-' for d in (0,14,28,42,56,70)],' and '.join(Yr.name(a)+' to '+Yr.name(b) for a,b in r)])
    return table(['Crop','Grows above','Warmth points','Spring 1','Spring 15','Summer 1','Summer 15','Autumn 1','Autumn 15','You can sow at home from'],rows,range(2,9))
def crop2():
    rows=[]
    for c,v in Yr.CROPS.items():
        d=next((i+1 for i,s in enumerate(SALTD) if s<=v[2]),None) if v[2] else None; n=v[4]; rows.append([c,v[5],f'{v[2]:g}' if v[2] else 'no figure',f'{max(3,d)} tiles' if d else '4 tiles to be safe',f'{v[3]} L',f'gives {-n[0]}' if n[0]<0 else n[0],n[1],n[2],SEED[c]])
    return table(['Crop','Family','Salt it stands, dS/m [4]','Keep from the sea','Water a day','Nitrogen','Phosphorus','Potassium','First seed from'],rows,(2,5,6,7))
ESS=[('Sharp edge','cobble','beach','knife, axe head'),('String and rope','ramie','base','cord'),('Strong rope','vine','vines','bridge, ladder, dock'),('Everyday wood','pine_log','beach','planks, frames'),('Hard wood and charcoal','oak_log','oak','charcoal, handles, props'),('Light poles and pipes','bamboo','bamboo','ladder, bellows, pump'),('Thick trunks','beam','oak','bridge, dock, wheel'),('Straight planks','cedar_log','cedar','cart, barrels, boat'),('Wood that bends','beech_log','beech','cart wheels'),('Roofing','reeds','marsh','hut, bricks'),('Clay','clay','clay','pots, bricks, kiln'),('Lime and mortar','limestone','lime','furnace, mill, glass'),('Glue and waterproofing','resin','beach','torches, pitch'),('Copper','green_ore','mine','first metal tools'),('Tin','tinstone','tin','bronze'),('Iron, easy way','iron_sand','blacksand','iron tools'),('Iron, rich way','black_ore','mine','iron tools'),('Cloth','mulberry_bark','mulberry','big bellows, sail'),('Lamp oil','fish','base','light in the mine'),('Glass','white_sand','whitesand','glasshouse'),('Furnace clay','white_clay','whiteclay','glass furnace'),('Salt','sea_water','beach','food that keeps')]
src={g[0]:g for g in R.GATHER if g[1]!='beach' or g[0]!='fish'}
ess=table(['You need','Go to','Square','Walk','Bring','It becomes'],[[n,P[p]['name'],P[p]['square'],'-' if p=='base' else f'{walkt(p)} min',', '.join(long(x) for x in src[i][4]) or 'bare hands',u] for n,i,p,u in ESS],(3,))
for n,i,p,u in ESS: assert src[i][1]==p,(i,p)
plants=table(['Plant cover','Tiles','Share of the land','Where the rules put it'],[[cap(PLANTS[k]),int((L['plants']==k).sum()),f"{100*(L['plants']==k).sum()/land:.0f}%".replace('0%','under 1%') if (L['plants']==k).sum()<land*.005 else f"{100*(L['plants']==k).sum()/land:.0f}%",r] for k,r in sorted(((7,'Medium rain, below the beech line. The default forest'),(1,'Within 2 tiles of the sea, or anywhere salt wind reaches'),(9,'Limestone. Rain sinks through its cracks, so the top stays dry'),(10,'Volcanic ash on the dry side of the mountain'),(6,f"More than about {round(L['rain'][L['plants']==6].min(),-2):,.0f} mm of rain a year"),(3,'Beside rivers and streams'),(11,'Mountain top, rough shores and the young lava flow in the north-east'),(4,'Loose gravel near water, where roots stay damp but never soaked'),(13,'Low silt kept open by floods and grazing'),(8,'Yearly average below about 10.5 °C with enough rain'),(5,'Coarse gravel right beside water, with more than 1,300 mm of rain a year'),(12,'Mild low coast, out of the salt wind'),(2,'Low flat ground that cannot drain')),key=lambda c:-(L['plants']==c[0]).sum())],(1,2))
clim=table(['','Day 1','Day 10','Day 19','Day 28','Chance of rain','What it means'],[[Yr.SEASONS[s]]+[f'{Yr.warmth(s*28+d):.0f} °C' for d in (0,9,18,27)]+[c,m] for s,c,m in ((0,'25%','Sow cool crops at once, warm crops from about day 10'),(1,'40% in days 1 to 10, then 15%','Early rains, then a dry spell: water every day'),(2,'30%','Storms can push the sea up to 3.5 m. Seeds, nuts and fruit ripen'),(3,'35%','Snow above about 300 m in the coldest weeks. Trees rest: the best season for mining and building'))],(1,2,3,4))
recipes=table(['Makes','Amount','From','Where','Heat','Time','Tools and helpers'],[[r[0],f'{r[1]} ({q(m[1]*R.KG[m[0]])} kg)' if R.KG[m[0]] else r[1],*r[2:]] for m in R.MAKE for r in [rec(m)]])
gathers=table(['Thing','Place','Each time','Work','Needs','Comes back'],[gat(g) for g in R.GATHER])
eff=[]; c=0
for k,b in enumerate(B): c+=b['days']; eff.append([k+1,R.STAGES[k],f"{b['gather']/60:.0f} h",f"{b['hands']/60:.0f} h",f"{b['walk']/60:.0f} h",f"{b['kg']:,} kg",f"{b['days']:.1f}",f'{c:.0f}',f"{oak[k]:.0f}"])
efft=table(['Stage','Name','Gathering','Making','Walking','Carried','Project days','Total so far','Oak logs'],eff,(0,2,3,4,5,6,7,8)); alloak=sum(oak)
from island_built import now as NOW_, ORDER, TODRAW; NOW=NOW_(table, long, lst)
import island_clear as IC; IC.check(); CL=IC.data(); CLR=table(['Rock', 'Weighs about', 'Time', 'Dry wood', 'Good stones'], [[n, '%s kg' % format(IC.weight(i), ','), '%d min' % IC.ROCK[i]['min'], '%d kg' % IC.ROCK[i]['fire'] if IC.ROCK[i]['fire'] else 'none', IC.ROCK[i]['n']] for n, i in (('Small', 0), ('Upright', 3), ('Middle', 1), ('Big', 2))], (1, 2, 3, 4))
import island_regrow; RG=island_regrow.summary(); RGN=dict(pine='Pine', cedar='Cedar', fir='Fir', oak='Oak', chestnut='Chestnut', alder='Alder', willow='Willow', camellia='Camellia', bamboo='Bamboo')
RGT=table(['Tree', 'Comes back by', 'Half are back on day', 'Nine of ten on day'], [[v, 'seed' if k in island_regrow.SEED else 'shoots', RG['half'][k], RG['late'][k]] for k, v in sorted(RGN.items(), key=lambda q: RG['half'][q[0]]) if k in RG['half']], (2, 3)); RGB=', '.join('%d%%' % v for v in RG['back'].values())
txt=f"""# The island: design for the real game

Working document, 30 December 2026. The farm we already built is now the **style guide only**: it says how things look. This document says how the real game works: where everything is, why it is there, and what you must find before you can make the next thing.

![Working map](island_map.png)

**The idea in four lines**

- You start on a beach with nothing. Your base is beside the shore, at the mouth of a river.
- Every material has one natural reason to be where it is. If you understand the reason, you can guess where to look.
- Every tool opens the next place. Nothing is blocked by a magic wall. It is blocked by water, darkness, hardness, heat, weight or distance.
- What you take must grow back, or you run short.

**How to read it.** A number in brackets such as [3] points to a source at the end. Other facts about nature are general knowledge. Amounts, days and minutes are my starting values for the game, and they are meant to be tuned. Things in *italics* are extras: useful, but never needed to move forward.

## 1. Essentials: what you need and where to get it

Squares match the map. Walking times are one way from home, in game minutes. East of the river they are for day 1. West of the river they count from when the bridge is built.

{ess}
Fresh water, sticks and willow are right at home.

## 2. Why the island looks like this

I set the outline, the three kinds of rock, the volcano, the wind and which ground is gravel and which is silt. Rules then worked out the rivers, rain, soil and plants, and picked the best tile for each place. I also shaped three areas on purpose, because you need them: the river mud at home, Reed Marsh and Ash Field.

**Flat land, one mountain.** You asked for no terraces. The whole island is a plain, {(L['mount']<1)[L['land']].mean()*100:.0f}% of the land, and only Fire Mountain rises from it. The plain is not perfectly level, or rivers could not run: it falls from about {L['h'][L['land']&(L['mount']<1)].max():.0f} m in the middle to the shore, far too little to see. The story behind it: there were hills here once, and rain wore them down. That is why the ground under the grass still differs from place to place.

| Cause | What it does to the island | What it means for you |
|---|---|---|
| **Three kinds of rock.** Old granite in the west, a volcano in the north-east, a lifted reef of limestone in the south-east | Granite gives tin, quartz sand and white clay. Lava gives iron sand, ash soil and millstones. Limestone gives lime, flint and caves | No single area has everything, so you must explore |
| **Hot lava met the reef** at the edge of the volcano | Copper and iron ore formed along that line. At the real Kamaishi mine in Japan, iron and copper ore lie where limestone touches rock that was once molten [1] | The mine is in one fixed, explainable place |
| **Rain wind from the north-west** | Air drops its rain as it climbs. It starts to climb well before the mountain, and a little at the shore, where the woods slow it down and the air behind piles up. The wet side gets up to about {round(rain.max(),-2):,.0f} mm a year and the driest land about {round(rain.min(),-2):,.0f} mm | Cedar and big vines in the north-west, dry scrub in the east |
| **Height, on the volcano only** | The air cools 6.5 °C for every 1,000 m. The shore averages 14 °C, the {L['h'].max():.0f} m top about 8 °C | Beech grows only high up on the volcano. Snow closes it in winter |
| **Springs** | Broken lava drinks the rain. It comes out again at the foot of the mountain and gathers into rivers | No streams on the volcano itself. Walk around a river's spring to cross it |
| **Running water** | Rivers cross the plain slowly and drop what they carry | Clay, tin and rich soil are all found where water slows down |
| **Gravel or silt** | Water runs through gravel and stays in silt | Bamboo and vines on damp gravel, meadow and marsh on silt |
| **Salt spray** | Strong on shores facing the wind, weak in the bay | Pines on the coast. Vegetables need distance from the sea |

**There is no coal here, on purpose.** Coal is made from swamp forests buried for millions of years, and none of this island's rocks formed that way. All heat comes from wood and charcoal, so the forest is your fuel tank.

**Size.** {land:,} land tiles, 160 by 120 with the sea. One tile is one step to walk and stands for 60 m of land, so the island stands for about 8 by 5 km. The land is roughly 8 times the whole prototype map. In the game view, east is up and to the right, south is down and to the right.

### What grows where

{plants}
## 3. Home Bay: your base beside the shore

You asked for the base beside the shore. I gave the river mouth in the south bay rich river mud, then scored every tile on the island from 0 to 100 on ten needs, to test the choice. Home Bay came out best. On a flat island many spots are level and safe, so the last need decides a lot: on day 1 you have no bridge, so stone and ore must be on your side of the river.

{sitet}
**Numbers for Home Bay (square I9):** 7 m above the sea, {int(L['coast'][PL['base'][1],PL['base'][0]])} tiles back from the water, {farm} tiles of rich, flat farm soil within 20 minutes. The river next to it carries about {Q*1000:.0f} litres a second.

**How to lay it out**

| Part | Where | Why |
|---|---|---|
| House | {int(L['coast'][PL['base'][1],PL['base'][0]])} tiles from the water | Storm waves reach 3.5 m. The house stands at 7 m, about {L['h'][PL['base'][1],PL['base'][0]]-L['h'][br]:.0f} m above the river beside it |
| First field | Beside the brook, north-east of the house | River soil, short walk with the water can |
| Kiln, furnaces, charcoal mound | South-east edge, near the beach | The wind blows from the north-west, so smoke goes out to sea |
| Drinking water | Upstream of the animals | Dirt runs downstream |
| Dock | In the bay below the house | The bay and the woods shelter it from the wind |
| Animals | East side, toward Reed Marsh | Grass, water, and room to grow |
| Water wheel (stage 7) | On the main river, north of the bridge | The plain is nearly level, so a ditch about {ditch} tiles long brings the water in 3 m above the river. That drop gives about {kW:.1f} kW. If half is lost, that is still the steady work of about {kW*500/75:.0f} people |

## 4. All 30 places

### Near home, on the same side of the river

{site(near)}
### Farther, on the same side

{site(farl)}
### Across the river

The river is too deep to wade. You can walk around its spring from day 1, but it takes {P['tin']['walk_day_1']} minutes to Tin Creek instead of {P['tin']['walk_later']}. The bridge is a shortcut you earn, not a locked door. From stage 2 on you can also tie a **raft**: 32 bamboo poles and 6 ropes float you and 40 kg, on calm days only. The bridge still wins, because it takes the cart. (Raft and bridge are not in the game yet.)

{site(west)}
## 5. Trees

| Tree | Where | Why there | Best use | After you cut it |
|---|---|---|---|---|
| Black pine | All shores | Stands salt and poor sand | Planks, resin, torches, pitch | Does not sprout. Needs a seed from a living pine near by, then 42 days |
| Oak | Oak Wood and the middle of the island | Medium rain, sun | Best charcoal, tool handles, props | Grows new shoots from the stump, 42 days |
| Chestnut | Mixed in with oak | Well-drained soil | Posts and beams: the wood resists rot. Nuts in autumn | New shoots from the stump, thick again after 84 days |
| Cedar | Cedar Slopes, Giant Cedars | Heavy rain | Straight planks, barrels, boats | Does not sprout. A seed, then 70 days |
| Beech | Beech Heights | Cool air | Steamed and bent into wheels | Too old to sprout. A seed, then 70 days |
| Bamboo | Bamboo Grove | Warm, damp, sheltered | Poles, pipes, bellows, ladders | Back in 7 days, unless you dig out the roots |
| Willow | River banks | Wet feet | Baskets. Its roots hold the bank together | Rods are back in 14 days, a whole tree in 28 |
| *Alder* | River banks | Wet, poor soil | Its roots add nitrogen, so it repairs tired soil | New shoots, 42 days |
| Paper mulberry | Mulberry Scrub | Dry lime soil | Cloth and paper | Bark is back in 14 days |
| Camellia | Camellia Coast | Mild winters | Lamp oil | Seeds every autumn. New shoots, 84 days |

**How big a tree you can cut** depends on the axe. Tests with copies of old tools agree that stone takes far more time and effort than bronze, iron or steel [5]. The exact numbers here are mine.

| Axe | Thickest trunk | Time for one pine |
|---|--:|--:|
| Stone | 20 cm | {R.AXE['stone']} min |
| Copper | 35 cm | {R.AXE['copper']} min |
| Bronze | 50 cm | {R.AXE['bronze']} min |
| Iron | Any | {R.AXE['iron']} min |

### How the forest comes back

Every tree can be felled. Each tree you see stands for a patch 60 m wide.

1. **Shoots.** The stump of a broadleaved tree sprouts again by itself. It needs no other tree.
2. **Seed.** Pine, cedar, fir and old beech do not sprout. The place stays empty until a seed lands there. The chance each day is

   **1/14 × S + 1/112**

   S is how much seed arrives, from 0 to 1. Every living tree of the same family sends exp(−distance ÷ 120 m), and S is 1 when as much arrives as in the untouched forest. So the wait is about two weeks inside a forest. With none left near by it is about 112 days, one year, for the seed that a bird or a storm brings.
3. **Where.** A tree comes back only where one stood, because soil, water and light suited it there. Paths and buildings never get blocked. New conifers appear first beside the ones still standing, and those become parents in turn.
4. **Dug out.** Dig out the stump with a shovel and nothing grows there again. Pine 45 minutes, oak 60, chestnut 90, a thousand-year cedar 8 hours. The roots give firewood.
5. **Never.** The six giant cedars and the great oak do not come back.

**If you cut every tree on the west side** ({RG['n']} trees on one day, worked out with the real places of all trees):

{RGT}

After 28, 56, 84, 112, 168 and 224 days {RGB} of the trees are back. A jay carries an acorn 69 m on average and 550 m at most [12]. The 120 m for conifers, the two weeks and the days are my choice, squeezed like everything that grows here.

### Clearing land

Everything that stands in the way of a house can go. You need the wooden shovel.

{CLR}

- **Why fire.** Rock carries heat badly. The hot skin swells, the cold inside does not, so it cracks [6]. Not in the rain. The first two sizes in the table can be levered out as they are.
- **Bushes.** With a stone knife you cut one in {CL['bush']['cut']} minutes. The root sends up new shoots, and it is back after {CL['bush']['back']} days. With the shovel it is gone for good in {CL['bush']['dig']} minutes. One stick each time, one more from the root.
- **A whole plot.** Mark 3 by 3 or 5 by 5 paces with four pegs and a cord. Then you fell, dig, heat, break and carry everything to the edge, and cut off the turf, {CL['turf']} minutes a tile. The game tells you beforehand how long it takes and which tool is missing. You can stop at any time and go on later.
- **Afterwards** nothing grows back there. A garden bed takes half the time, because the turf is off.
- **Not to be marked:** wet ground, reeds, wild onions, green stone, the old giants before you have felled them, and the places on the map.

The minutes, the wood and the number of stones are my choice. Real fire-setting takes far more wood.

## 6. Vines

A vine needs three things at once: damp roots, something to climb, and light. That is why they fill the gaps in the woods beside a river, and why Vine Wood is the place to go. In the game a vine grows on a tile only if:

1. water is within 3 tiles, the ground is gravel, and the area gets more than 1,300 mm of rain a year,
2. a tree, rock or fence stands next to it,
3. the tile is beside a gap in the trees.

You can use the rule yourself. Cut one tree beside a stream and vines move into the gap in about 14 days. Cut every tree and the vines die too, because they have nothing to climb. At home, a fence beside the brook makes a vine garden.

| Vine | Where | Gives | Season | Watch out |
|---|---|---|---|---|
| Kudzu | Vine Wood | Rope, starch from the root, animal feed. Adds nitrogen to soil | Spring to autumn | Smothers young trees if you never cut it |
| Wisteria | Vine Wood, Wild Vines | The strongest rope, for bridge and dock | All year | Slow: 20 days |
| *Wild grape* | Wild Vines, forest edges | Fruit, juice, vinegar | Autumn | Birds take it if you wait |
| *Akebia* | Bamboo Grove edges | Fine baskets, sweet fruit | Fruit in autumn | |
| *Wild yam* | Oak Wood edges | Filling root | Autumn and winter | Leave the top of the root and it grows back |

## 7. The mine

Green Stone Mine is {P['mine']['walk_day_1']} minutes from home, on the line between lava and limestone. Rain has soaked into the top for ages and turned the upper ore green and easy to melt. Below that the ore is unchanged and harder to use. Deepest is the iron.

| Level | Ore | Baskets | What stops you | What solves it |
|---|---|--:|---|---|
| 1. Open face | Green ore (malachite), up to 57% copper when pure | 40 | Weight | Basket, a round stone as a hammer |
| 2. Tunnel | Yellow ore (chalcopyrite), 35% copper when pure | 120 | Hard rock, darkness, falling roof | Bronze pick, oil lamp, ladder, oak props every 4 tiles |
| 3. Deep | Black ore (magnetite), 72% iron when pure | 200 | Ground water fills it, the rock is very hard | Pump, and fire against the rock face |

- **You need about {math.ceil(cu)} baskets of green ore** for every goal in this document. Level 1 holds 40, so one mistake cannot ruin a game.
- **Fire on the rock.** Miners in many old cultures lit fires against the rock so that it cracked. Some tests suggest the water thrown on afterwards mostly cools the place so people can return sooner [6]. In the game: 1 dry log for each basket, then stay out for 3 hours because of the smoke.
- **Yellow ore must be roasted first.** Roasting drives off sulphur as a poisonous gas. Do it at the mine: the wind carries it south-east over dry scrub, not over your fields.
- **Water.** Level 3 fills again in 2 days if nobody pumps.
- **Ore does not grow back.** Iron sand does, because waves bring more after every storm. That is the choice: the beach is far but never ends, the mine is near and rich but runs out.

## 8. The seven stages

Each stage ends when you have made its list. The materials include everything hidden inside, such as the wood that became the charcoal that melted the copper. Appendix A says how heavy one of each thing is.

{stages()}### How long it takes

{efft}
This counts 10 hours of project work in an 18-hour day and leaves 8 for the farm, animals and food. Better axes are counted from the stage after you make them. Waiting is not counted: wood that dries, bricks that bake, fish and vines that come back. You can farm meanwhile, but it will add days. {tot:.0f} days is about {tot/28:.1f} seasons. With the prototype's clock that is about {tot*5.76/60:.0f} hours of real play. Someone new, who explores and makes mistakes, may need twice that: about one game year.

## 9. The rules of the world

These are the rules the game should follow everywhere, so that a player can reason things out.

**Heat.** Each fire has a limit. If the fire is too cool, nothing happens, however long you wait.

| Fire | Reaches | Good for |
|---|--:|---|
| Campfire | 750 °C | Cooking, simple pots, pitch |
| Charcoal mound (little air) | 450 °C | Charcoal |
| Clay kiln | 1,000 °C | Bricks, lime (needs about 900 °C), crucibles |
| Bowl furnace with bellows | 1,200 °C | Copper (melts at 1,085 °C), tin (232 °C), bronze (about 1,000 °C) |
| Tall furnace with big bellows | 1,250 °C | Iron. Pure iron melts at 1,538 °C, so it only softens and must be hammered |

**Fuel.** Good charcoal burners get 1 t of charcoal from 4 t of air-dry wood, and 1 from 6 is more common [7]. The game uses about 1 from 5. Wet wood gives nothing, so logs dry for 6 days first.

**Iron is expensive.** One real smelt at Nittoho in Japan takes about 10 t of iron sand and 12 t of charcoal [8]. One published figure for what comes out is about 2.3 t of good steel [11]. The game is close to that: 10 kg of iron sand and 12 kg of charcoal give a 3 kg lump, which hammers down to 2 kg of iron. One iron bar costs {raw10['oak_log']/10:.0f} oak logs.

**Nothing comes from nothing.** What you make never weighs more than what went in. Burnt limestone loses 44% of its weight as gas, so 25 kg becomes 14 kg of quicklime.

**Weight.** You carry 20 kg in your hands, 35 kg in a basket, 50 kg with a shoulder pole, 80 kg on a drag frame and 100 kg in a handcart. One log, pole or beam can be dragged on a cord on top of that. The things keep their real weights. A cart needs a path and slopes under 15%. Logs float, so send them down the river when you can.

**Walking.** The times count 1.25 tiles a minute on flat ground, straight from tile to tile. The game walks 1.4, because a real path bends around trees and rocks and comes out longer. Walked in the game, 27 places take 1,519 minutes together against 1,554 here. 19 of them are within 10%. The worst is Bamboo Grove, 12 minutes instead of 16: short walks over open, flat ground hardly bend at all. On screen you always walk at the same speed. Slopes, thick forest and marsh cost more minutes on the clock instead, and a worn path costs 20% fewer. Walking a route often makes a path.

**Forest.** You need about {alloak:.0f} oak logs for all seven stages, which is {alloak/5:.0f} trees. Counting one tree for every 3 tiles of oak wood, within 30 minutes of home there are about {o1//3} oaks before the bridge and {o2//3} after it. With 42 days to regrow, you can cut about {o2/3/42:.0f} trees a day for ever. Cut faster and you walk farther every week.

**Slopes.** If you clear more than half the trees on the side of the volcano, heavy rain washes the ash soil down into the river. The river runs brown, fish are halved, and the bay loses shellfish until you replant.

**Tides.** The moon takes 28 days, the same as a season. Low water comes about 53 minutes later each day. New moon on day 1 and full moon on day 15 give the lowest water. The bar to Shell Islet is dry only at these times:

{tide}
**Salt.** Sea water holds about 35 g of salt per litre. Boiling 1 kg of salt out of it takes about 30 kg of firewood on an open fire. A clay salt pan does it with sunshine for free, but only in dry weather.

## 10. The year

Four seasons of 28 days. These are average temperatures at home.

{clim}
Every 100 m higher is 0.65 °C colder. Beech Heights stays near or below freezing from about Winter 4 to Winter 27.

## 11. Farming

**The rule for growth.** Each crop has a temperature below which it does not grow. Every day it gains the degrees above that line as warmth points. When it has enough, it is ripe. Farmers use the same method and call it growing degree days [9]. The lines for each crop follow published tables where I found one. Cabbage uses the figure for broccoli, and pumpkin the one for squash. The points needed are my own numbers.

Days from sowing to harvest at home, with enough water and food. A dash means it dies of cold or heat first.

{crop1()}
**The rule for feeding.** Growth is held back by whichever food is shortest. Extra nitrogen does not help if phosphorus is missing.

{crop2()}
Growing peas and beans puts nitrogen back. Planting the same family twice in a row on one bed costs 20% of the harvest, because its pests are waiting in the soil. A good four-step order is **beans, cabbage, grain, potato**.

| Soil | Where | Nitrogen | Phosphorus | Potassium | Acid or lime (pH) | Holds water | How to use it |
|---|---|--:|--:|--:|--:|--:|---|
| River loam | Home Bay | 60 | 50 | 60 | 6.3 | 3 days | Everything |
| Granite sand-loam | The west and Oak Wood | 35 | 35 | 45 | 5.5 | 2 days | Potatoes, pasture. Add compost |
| Ash soil | Ash Field | 65 | 10 | 45 | 5.2 | 4 days | Poor at first. Ash soil locks up phosphorus, so farmers add lime and a lot of phosphate [10]. Lime plus bat droppings turn it into the best soil on the island |
| Red lime clay | East and White Cape | 30 | 30 | 50 | 7.4 | 3 days | Barley, peas, mulberry |
| Marsh clay | Reed Marsh | 80 | 40 | 40 | 5.0 | Always wet | Rice, or drain it |
| Beach sand | Shores | 5 | 10 | 20 | 6.5 | 1 day | Nothing, until you add seaweed for years |

| Plant food | Adds | From |
|---|---|---|
| Compost | A little of everything | Farm waste, 14 days |
| Animal dung | Nitrogen, some of the rest | Your animals. With reeds it makes compost in 7 days, not 14 |
| Seaweed | Potassium | Shell Beach. Rinse it first or it adds salt |
| Fish scraps | Nitrogen and phosphorus | Your fish trap |
| Bat droppings | Phosphorus and nitrogen | Bat Cave |
| Wood ash | Potassium, and less acid soil | Any fire |
| Lime | Less acid soil | Kiln |

## 12. Animals

Large farm animals do not appear on small islands by themselves, so they come by boat after you build the dock. Until then you tame what lives here. **Duck and goat are in the game**, section 16 says how they work.

| Animal | From | When | Eats and drinks a day | Gives |
|---|---|---|---|---|
| Duck | Wild on Reed Marsh | Stage 2: a trap, a pen and clams or grain | 100 kcal, 0.5 L. It finds the rest itself | Eggs, eats slugs in the rice |
| Goat | Left by an old shipwreck, living wild on White Cape | Stage 3: a pen, a rope and vines | 3 kg of greens, 3 L | Milk, dung. Hair and clearing scrub later |
| Honeybee | Hollow oaks | Stage 3: smoke and a box | Flowers within 10 tiles | Honey, wax, bigger fruit and pumpkin harvests |
| Hen | Trading boat | Stage 4 | 0.12 kg, 0.25 L | Eggs |
| Sheep | Trading boat | Stage 4 | 2 kg, 5 L | Wool. Shear once a year, in late spring |
| Cow | Trading boat | Stage 5: a barn | 12 kg, 50 L | Milk after a calf, dung, pulls the plough |

A cow drinks five full cans a day. Carrying that by hand is hard, so a bamboo pipe from the brook is worth building first.

Wild boar live in the oak woods. They dig up fields at night, most of all in autumn when acorns run out. A fence or a ditch stops them.

## 13. What can block you, and two ways past each

| Block | The real reason | Main answer | Other way |
|---|---|---|---|
| Main river | Too deep to wade | Bridge | Walk around the spring, {P['tin']['walk_day_1']} min |
| Reed Marsh | Soft mud | Boardwalk | Go around, or cross slowly |
| Vine Wood | Tangled growth | Cut a path | Walk around it |
| Thick trunks | A stone axe is too weak | Copper axe | Burn through the base, one day a tree |
| Dark tunnel | No light | Fish oil or camellia oil lamp | Pine torch: smoky, 20 minutes at a time |
| Flooded level 3 | Ground water | Pump | Use iron sand instead |
| Hard rock | Pick too soft | Bronze or iron pick | Fire against the rock |
| Shell Islet | High tide | Read the tide table | Boat |
| Mountain in winter | Cold and snow | Warm cloak from goat hair or wool | Wait for spring |
| Heavy loads | Your back | Handcart and paths | Float logs, or use a boat |

## 14. Your first ten days

| Day | Do this | Why |
|--:|---|---|
| 1 | Walk Shell Beach. Collect stones, driftwood and shells. Make a knife, cord and an axe. Light a fire | Tools first, and warmth: the average is only 6 °C |
| 2 | Cut reeds at the marsh. Build the hut. Sow barley, peas and radish by the brook | Barley and peas start in cool soil |
| 3 | Follow the river to Vine Wood and back. Make rope | The longest walk so far. You pass Clay Bank on the way |
| 4 | Cut bamboo and set a fish trap at the river mouth. Build drying racks | Food that comes every day |
| 5 | Cut oak and stack it to dry | It needs 6 days, so start early |
| 6 | Dig clay. Make pots and the first mud bricks | Pots let you boil and store water |
| 7 | Rain day, or explore east to Reef Rocks and the mine | Find the green stones. You cannot melt them yet |
| 8 | More clay. Build the kiln walls | They need 2 days to dry |
| 9 | Build the charcoal mound | You need it as soon as the wood is dry |
| 10 | Water, weed and collect more wood | The radishes sown on day 2 are ready about day {2+Yr.grow('Radish',1)} |

## 15. What I checked, and what I did not

**Checked by the computer**

- Starting with bare hands, all {len(R.KG)} things in the lists can be made. There is no dead end.
- That is still true without anything that exists only in autumn, so nobody waits months for one item.
- Taking away a key material does leave gaps, so the check really catches mistakes.
- Nothing weighs more than what went into it.
- All 30 places can be reached on foot, with the bar to Shell Islet at low tide.

**Not checked**

- Whether it is fun. Days and amounts have to be played.
- The extras in italics, animals, soil numbers, chance of rain and mine sizes. They are designed but not simulated.
- Copper from hand-picked ore, tin per hour of washing and all building sizes are my estimates.

## 16. From this document to the real game

**We keep** the look of the prototype: 84 colours, light from the upper right, log cabins, farmer, night, letters and menu frames. Also the cow, sheep, hens, crops, pines, well, dock and bread oven.

**Drawn for the walkable island:** oak, cedar, beech, chestnut, camellia, mulberry, alder, willow, black pine, bamboo and vines. Limestone, lava, granite and earth faces, the copper mine, bat cave, volcanic glass, sulphur vents and shipwreck. Duck, goat and gull.

{TODRAW}

{NOW}

**Order I suggest building in**

1. **Built, see `index.html`.** The island you can walk on: flat land, rivers, one volcano, tides, day and night, with trees and rocks to look at.
{ORDER}

Each step can be played before the next one starts. The map, places and recipes are already in `island.json`, so the game can load them directly.

## 17. Things for you to decide

| Question | What I assumed |
|---|---|
| Do other people live on the island? | Nobody at first. A trading boat comes after the dock |
| Can you die? | No. When a bar is empty you faint, lose five hours and wake at home. What you carried lies where you fell. Low bars make work take longer. They never slow your walk |
| How long is a day? | 12 real minutes while you stand still. Work and walking cost their true minutes on top, so a busy day passes in 2 to 4 |
| Is the ending open? | Yes. After stage 7 you simply live well there |
| What is the island called? | No name yet |

## Appendix A: everything you gather

Loose things such as clay, sand or ore are counted in baskets or handfuls. The weight in brackets shows how much one is. Minutes for trees are with the first axe that can cut them.

{gathers}
## Appendix B: everything you make

A part number means a thing lasts: 0.1 crucible means one crucible is good for ten melts.

{recipes}
## Sources

1. Iron and copper ore at the contact of limestone and hot rock: [Kamaishi mine, Mining Geology, vol. 16](https://www.jstage.jst.go.jp/article/shigenchishitsu1951/16/76-77/16_76-77_116/_article/-char/en). Having a young volcano do this right at the surface is my simplification.
2. Beech forest and the 10 °C line, given as its southern limit in Japan: [The Quaternary Research, vol. 17 no. 4](https://www.jstage.jst.go.jp/browse/jaqua/17/4/_contents)
3. Tin from granite, carried a few kilometres by streams: [US Geological Survey, alluvial placer tin](https://pubs.usgs.gov/bul/b1693/html/bull3pke.htm)
4. Salt that crops can stand: [FAO, crop salt tolerance data](https://www.fao.org/4/Y4263E/y4263e0e.htm)
5. Stone against metal axes: [Forests 2023, 14, 202](https://www.mdpi.com/1999-4907/14/2/202)
6. Fire against rock: [Fire-setting](https://en.wikipedia.org/wiki/Fire-setting)
7. Charcoal from wood: [FAO, Simple technologies for charcoal making](https://www.fao.org/4/X5328E/x5328e07.htm)
8. Iron sand and charcoal at Nittoho: [Japan Tourism Agency text on raw materials](https://www.mlit.go.jp/tagengo-db/common/001780530.docx)
9. Growing degree days and crop base temperatures: [Midwestern Regional Climate Center](https://mrcc.purdue.edu/resources/growing-degree-day-description)
10. Volcanic ash soil and phosphorus: [JIRCAS review](https://www.jircas.go.jp/sites/default/files/publication/jarq/47-04-02_0.pdf)
11. Steel from one smelt: [Tatara furnace](https://en.wikipedia.org/wiki/Tatara_(furnace))
12. How far jays carry acorns: [Pons and Pausas 2007, Oecologia](https://www.uv.es/jgpausas/papers/PonsPausas2007-Oecol_acorn-dispersal.pdf)
13. What goats eat and drink: [Merck Veterinary Manual](https://www.merckvetmanual.com/management-and-nutrition/nutrition-goats/nutritional-requirements-of-goats). Milk of a small wild goat, eggs of a wild duck and the weight of dung are my estimates, without a source I could open
"""
open(ROOT+'/island/ISLAND.md','w').write(txt); print(len(txt.split()),'words',txt.count('\n'),'lines')
