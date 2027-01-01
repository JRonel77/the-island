"""Everything you can gather or make in the real game, with real weights and heat. Run it to check that nothing is impossible.
GATHER: item, place, how many, minutes of work, needs, days to come back (0 = does not run out, None = finite), what it is
MAKE:   item, how many, where, from what, minutes of work, hours of waiting, heat in C (0 = no fire), needs"""
import json, math, collections
STAGES = ['Hands', 'Stone and cord', 'Fire and clay', 'Copper', 'Bronze and the bridge', 'Iron', 'Water power and glass']
KG = dict(stick=1, cobble=2, driftwood=10, shells=1, ramie=1, willow=1, water=1, blade=.3, cord=.1, axehead=1.2, stone_axe=2, reeds=5, basket=1.5, campfire=0, dig_stick=1, hut=0,
  pine_log=10, oak_log=10, mixed_log=10, shovel=2.5, land3=0, land5=0, bamboo=2, vine=2, rope=1, resin=.2, torch=.8, stone_hoe=2, bowl=1, fish_trap=3, drying_rack=0, seaweed=5,
  clay=5, sand=5, dry_log=6.5, pot=1.5, mound=0, charcoal=2, mud_brick=2.5, kiln=0, brick=2.2, limestone=5, lime=1, mortar=5, crucible=1, bellows=6, ladder=10, salt_pan=0, bed=0, sea_water=10, salt=.1,
  green_ore=5, bowl_furnace=0, copper=1, copper_axe=2, copper_wedge=1, copper_chisel=.5, plank=5, beam=40, pitch=1, boardwalk=0, bridge=0, dock=0,
  tinstone=1, tin=1, bronze=1, bronze_axe=2, bronze_pick=2.5, bronze_saw=1, bronze_sickle=1, spade=2, sawn_plank=3.5, cedar_log=10, beech_log=10, handcart=0, barrel=8, props=0, pump=0, camellia_seed=1, oil=.3, lamp=1.5,
  mulberry_bark=1, cloth=.5, yellow_ore=5, roasted_ore=4, iron_sand=5, black_ore=5, big_bellows=0, shaft_furnace=0, forge=0, bloom=3, iron=1, iron_axe=2, iron_pick=2.5, plough=20, iron_saw=2, nails=1,
  fish=1, white_sand=5, white_clay=5, saltwort=5, plant_ash=1, glass=1, glass_furnace=0, millstone=60, water_wheel=0, mill=0, glasshouse=0, ship=0,
  # accepted from the audit of The Long Noon, 31 December 2026
  shellfish=1, chestnut=1, barley=1, radish=1, peas=1, onion=1, roast_fish=.6, roast_clams=1.6, roast_chestnuts=.9, clean_water=1, dried_fish=.25, smoked_fish=.4, flour=1, bread=.7, compost=4,
  spear=1.5, reed_mat=3, straw_cape=3, bottle=.4, shoulder_pole=2.5, drag_frame=8, quern=8, storehouse=0, shed=0, sand_filter=0, compost_heap=0, oven=0, bamboo_bed=0, raft=0, cabin_base=0, cabin_walls=0, cabin_roof=0, fireplace=0, plank_bed=0, chest=0, table=0,
  # the animals
  hut_bay=0, shed_bay=0, store_bay=0, cabin_bay=0, shed_side=0, cabin_side=0, stool=0, rug=0, shelf=0, vase=0, screen=0, duck=1.1, duck_trap=0, duck_pen=0, goat_pen=0, egg=.06, roast_egg=.06, milk=1, dung=1)
LONG = dict(hut_bay='hut extension', shed_bay='storage hut extension', store_bay='storehouse extension', cabin_bay='cabin extension', shed_side='storage side room', cabin_side='cabin side room', stool='log stool', rug='reed rug', shelf='bamboo shelf', vase='pot of twigs', screen='reed screen', duck='live duck', egg='duck egg', roast_egg='roast egg', milk='goat milk', dung='dung', shed='storage hut', shovel='wooden shovel', land3='small plot', land5='house plot', mixed_log='mixed log', raft='bamboo raft', bed='garden bed', compost_heap='compost heap', stone_hoe='stone hoe', roast_chestnuts='roast chestnut', axehead='stone axe head', dig_stick='digging stick', blade='stone knife', cord='nettle cord', ramie='nettle stalks', willow='willow rods', shells='sea shell', beam='thick chestnut log', green_ore='green ore', yellow_ore='yellow ore', black_ore='black ore', roasted_ore='roasted ore', tinstone='tin stone', bloom='raw iron bloom', spade='bronze spade', props='set of mine props', pump='mine pump', plant_ash='saltwort ash', spear='fish spear', bottle='bamboo bottle', drag_frame='drag frame', quern='hand quern', storehouse='raised storehouse', oven='clay bread oven', bamboo_bed='raised bamboo bed', cabin_base='cabin: stone base', cabin_walls='cabin: log walls', cabin_roof='cabin: roof', fireplace='cabin: fireplace and chimney', plank_bed='plank bed with rope', chest='plank chest', table='plank table and bench', barley='barley grain', peas='dry peas', roast_clams='roast clams', shellfish='clams', mound='charcoal mound', ship='sailing boat', lime='quicklime', shaft_furnace='tall furnace', dry_log='dry log', bellows='bamboo bellows', bowl='wooden bowl', resin='pine resin', pot='clay pot', brick='fired brick', nails='bag of iron nails', cloth='bark cloth', plank='split plank', water='river water', sea_water='sea water', lamp='oil lamp', oil='lamp oil', iron='iron bar', copper='copper bar', bronze='bronze bar', tin='tin bar', vine='vine', torch='pine torch', millstone='lava millstone')
long = lambda i: LONG.get(i, i.replace('_', ' '))
G = lambda *a: a
GATHER = [
 G('duck','marsh',1,5,['duck_trap'],1,'one a night in a baited basket at the edge of the pool'), G('egg','base',2,1,['duck_pen'],1,'from your duck pen while the days are longer than the nights'), G('milk','base',1.8,24,['goat_pen','pot'],1,'three goats, spring to autumn'), G('dung','base',2,10,['goat_pen'],1,'from the floor of a pen'),
 G('stick','base',1,1,[],3,'fallen branches under the willows'), G('ramie','base',1,2,[],7,'tall nettle on damp river banks, one of the strongest plant fibres'), G('willow','base',1,2,['blade'],14,'rods from riverside willow'), G('water','base',10,1,[],0,'the main river, upstream of the tide'),
 G('cobble','beach',1,1,[],0,'round stones rolled down by the river'), G('driftwood','beach',1,4,[],2,'new pieces after every storm'), G('shells','beach',1,1,[],2,'clam and oyster shell, almost pure lime'), G('sand','beach',1,2,[],0,'mixed beach sand'), G('sea_water','beach',1,1,['pot'],0,'35 g of salt in every litre'), G('seaweed','beach',1,3,[],3,'kelp thrown up by storms'),
 G('pine_log','beach',6,36,['stone_axe'],56,'black pine, the only tree here that stands salt spray'), G('resin','beach',5,10,['stone_axe'],7,'sap from a cut in pine bark'),
 G('fish','base',4,5,['fish_trap'],1,'from the trap at the river mouth'), G('reeds','marsh',1,4,['blade'],14,'thatch, mats and straw for bricks'), G('clay','clay',1,5,['dig_stick'],0,'river mud, sticky and fine'), G('bamboo','bamboo',1,3,['stone_axe'],7,'light, hollow and strong'), G('oak_log','oak',5,45,['stone_axe'],42,'heavy wood, the best charcoal'),
 G('beam','oak',1,60,['copper_axe'],84,'thick chestnut trunk, slow to rot'), G('vine','vines',1,4,['blade'],10,'kudzu and wisteria'), G('mixed_log','oak',4,28,['stone_axe'],42,'fir, beech, alder, willow, mulberry, camellia: good to dry and burn'), G('limestone','lime',1,6,['cobble','basket'],0,'old reef'),
 G('shellfish','beach',1,8,[],2,'clams under wet sand, at low water'), G('fish','beach',1,25,['spear'],1,'speared in a tide pool at low water'), G('chestnut','oak',2,8,[],112,'autumn, under the chestnut trees'),
 G('barley','base',3,15,['stone_hoe'],0,'from your own bed'), G('radish','base',12,20,['stone_hoe'],0,'from your own bed'), G('peas','base',2,20,['stone_hoe'],0,'from your own bed'), G('onion','base',15,20,['stone_hoe'],0,'from your own bed'),
 G('green_ore','mine',1,10,['cobble','basket'],None,'malachite, green copper stone at the surface'), G('yellow_ore','mine',1,15,['bronze_pick','ladder','lamp','props'],None,'chalcopyrite, below the weathered zone'), G('black_ore','mine',1,20,['bronze_pick','ladder','lamp','props','pump','dry_log'],None,'magnetite, deepest, under water'),
 G('mulberry_bark','mulberry',1,4,['blade'],14,'paper mulberry'), G('cedar_log','cedar',10,40,['copper_axe'],84,'tall, straight, splits cleanly'), G('beech_log','beech',5,40,['copper_axe'],84,'bends when steamed'),
 G('tinstone','tin',1,60,['bowl'],0,'cassiterite, heavy black grains in the gravel'), G('camellia_seed','camellia',1,6,[],112,'autumn, a third of the seed is oil'), G('white_clay','whiteclay',1,5,['dig_stick'],0,'rotted granite, stands great heat'), G('white_sand','whitesand',1,2,[],0,'clean quartz'),
 G('saltwort','saltpan',1,6,['blade'],28,'a salty shore plant, its ash is rich in soda'), G('iron_sand','blacksand',1,8,['bowl'],2,'magnetite grains washed out of lava'), G('millstone','obsidian',1,120,['iron_pick'],None,'rough lava that keeps its bite')]
MAKE = [
 G('blade',1,'hands',dict(cobble=1),3,0,0,[]), G('cord',1,'hands',dict(ramie=2),4,0,0,[]), G('axehead',1,'hands',dict(cobble=1),40,0,0,[]), G('stone_axe',1,'hands',dict(axehead=1,stick=1,cord=2),10,0,0,[]), G('campfire',1,'hands',dict(stick=4,cobble=6,cord=1),20,0,0,[]),
 G('dig_stick',1,'campfire',dict(stick=2),8,0,300,['blade']), G('basket',1,'hands',dict(willow=3),25,0,0,['blade']), G('hut',1,'hands',dict(driftwood=4,stick=12,reeds=8,cord=6),120,0,0,['blade']),
 G('rope',1,'hands',dict(vine=2),12,0,0,[]), G('torch',1,'hands',dict(stick=1,resin=1),4,0,0,[]), G('bed',1,'hands',dict(),60,0,0,['stone_hoe']), G('stone_hoe',1,'hands',dict(cobble=1,stick=1,cord=2),20,0,0,['blade']), G('bowl',1,'campfire',dict(oak_log=1),60,0,400,['shells','stone_axe']), G('fish_trap',1,'hands',dict(bamboo=2,vine=1),30,0,0,['blade']), G('drying_rack',1,'hands',dict(bamboo=6,cord=6),30,0,0,[]),
 G('dry_log',5,'drying_rack',dict(oak_log=5),5,144,0,[]), G('dry_log',5,'drying_rack',dict(pine_log=5),5,144,0,[]), G('dry_log',5,'drying_rack',dict(mixed_log=5),5,144,0,[]), G('shovel',1,'hands',dict(oak_log=1),90,0,0,['stone_axe','blade']), G('land3',1,'hands',dict(stick=4,cord=2),5,0,0,['shovel']), G('land5',1,'hands',dict(stick=4,cord=2),10,0,0,['shovel']), G('pot',3,'campfire',dict(clay=1,sand=.2,stick=8),45,36,750,[]), G('mound',1,'hands',dict(reeds=4),90,0,0,['dig_stick']), G('charcoal',5,'mound',dict(dry_log=8),40,48,450,[]),
 G('mud_brick',2,'hands',dict(clay=1,reeds=.1),6,48,0,[]), G('kiln',1,'hands',dict(mud_brick=40,cobble=20,clay=6),180,48,0,[]), G('brick',10,'kiln',dict(mud_brick=10,dry_log=4),20,24,950,[]), G('lime',14,'kiln',dict(limestone=5,dry_log=8),30,24,900,[]), G('lime',2,'kiln',dict(shells=4,dry_log=1.5),10,24,900,[]),
 G('mortar',1,'hands',dict(lime=1,sand=.7,water=1),8,0,0,[]), G('crucible',2,'kiln',dict(clay=.4,sand=.2,dry_log=.5),25,24,1000,[]), G('bellows',1,'hands',dict(bamboo=4,rope=1,resin=2,cord=4),60,0,0,['blade']), G('ladder',1,'hands',dict(bamboo=5,rope=2),30,0,0,[]), G('salt_pan',1,'hands',dict(clay=12,cobble=10),120,48,0,['dig_stick']), G('salt',3,'salt_pan',dict(sea_water=1),2,72,0,[]),
 G('bowl_furnace',1,'hands',dict(clay=6,cobble=12),60,24,0,[]), G('copper',1,'bowl_furnace',dict(green_ore=1,charcoal=2,crucible=.1),25,2,1200,['bellows']), G('copper',1,'bowl_furnace',dict(roasted_ore=1,charcoal=2,crucible=.1),25,2,1200,['bellows']), G('roasted_ore',1,'hands',dict(yellow_ore=1,dry_log=1),10,48,650,[]),
 G('copper_axe',1,'bowl_furnace',dict(copper=1.5,stick=1,cord=2,charcoal=1),40,0,1085,['bellows']), G('copper_wedge',1,'bowl_furnace',dict(copper=1,charcoal=.5),20,0,1085,['bellows']), G('copper_chisel',1,'bowl_furnace',dict(copper=.5,charcoal=.5),20,0,1085,['bellows']),
 G('plank',1,'hands',dict(pine_log=1),15,0,0,['copper_wedge']), G('plank',1,'hands',dict(cedar_log=1),8,0,0,['copper_wedge']), G('plank',1,'hands',dict(cedar_log=1),25,0,0,['stone_axe']), G('pitch',1,'campfire',dict(resin=6),10,2,180,['pot']), G('boardwalk',1,'hands',dict(plank=16,bamboo=12,rope=2),120,0,0,[]), G('dock',1,'hands',dict(beam=8,plank=20,rope=6,pitch=4),360,0,0,['copper_chisel']), G('bridge',1,'hands',dict(beam=6,plank=16,rope=8,cobble=40),360,0,0,['copper_chisel']),
 G('tin',1,'bowl_furnace',dict(tinstone=2,charcoal=1.5,crucible=.1),20,2,1150,['bellows']), G('bronze',10,'bowl_furnace',dict(copper=9,tin=1,charcoal=3,crucible=1),30,2,1050,['bellows']), G('bronze_axe',1,'bowl_furnace',dict(bronze=1.5,stick=1,cord=2,charcoal=1),40,0,1000,['bellows']), G('bronze_pick',1,'bowl_furnace',dict(bronze=2,stick=1,charcoal=1),40,0,1000,['bellows']), G('bronze_saw',1,'bowl_furnace',dict(bronze=1,stick=1,charcoal=1),60,0,1000,['bellows']), G('bronze_sickle',1,'bowl_furnace',dict(bronze=1,stick=1,charcoal=.5),30,0,1000,['bellows']), G('spade',1,'bowl_furnace',dict(bronze=1.5,stick=1,charcoal=1),30,0,1000,['bellows']),
 G('sawn_plank',2,'hands',dict(cedar_log=1),12,0,0,['bronze_saw']), G('sawn_plank',2,'hands',dict(pine_log=1),14,0,0,['bronze_saw']), G('barrel',1,'hands',dict(sawn_plank=3,bamboo=1),60,0,0,['bronze_saw']), G('handcart',1,'hands',dict(sawn_plank=8,beech_log=2,oak_log=2,bronze=1,rope=1),240,0,0,['bronze_saw','campfire']), G('props',1,'hands',dict(oak_log=12),90,0,0,['bronze_axe']), G('pump',1,'hands',dict(bamboo=16,sawn_plank=10,rope=4,pitch=3,barrel=2),240,0,0,['bronze_saw']), G('oil',1,'campfire',dict(fish=4),20,2,100,['pot']), G('oil',1,'hands',dict(camellia_seed=1),15,0,0,['cobble']), G('lamp',1,'hands',dict(pot=1,oil=2,cord=1),5,0,0,[]),
 G('cloth',1,'hands',dict(mulberry_bark=2),30,12,0,['pot']), G('big_bellows',1,'hands',dict(sawn_plank=12,cloth=4,pitch=2,rope=2),180,0,0,['bronze_saw']), G('shaft_furnace',1,'hands',dict(brick=80,clay=12,mortar=4),300,72,0,[]), G('bloom',1,'shaft_furnace',dict(iron_sand=2,charcoal=6),60,12,1200,['big_bellows']), G('bloom',1,'shaft_furnace',dict(black_ore=2,charcoal=6),60,12,1200,['big_bellows']), G('forge',1,'hands',dict(brick=30,mortar=4,cobble=10),120,24,0,[]), G('iron',2,'forge',dict(bloom=1,charcoal=1.5),40,0,1250,['bellows']),
 G('iron_axe',1,'forge',dict(iron=1.5,stick=1,charcoal=1),40,0,1100,['bellows']), G('iron_pick',1,'forge',dict(iron=2,stick=1,charcoal=1),40,0,1100,['bellows']), G('iron_saw',1,'forge',dict(iron=2,stick=1,charcoal=1),70,0,1100,['bellows']), G('plough',1,'forge',dict(iron=4,oak_log=2,rope=1,charcoal=2),120,0,1100,['bellows']), G('nails',1,'forge',dict(iron=1,charcoal=.5),30,0,1100,['bellows']),
 G('water_wheel',1,'hands',dict(sawn_plank=40,beam=4,iron=6,pitch=6,nails=2),600,0,0,['iron_saw']), G('mill',1,'hands',dict(millstone=2,beam=4,sawn_plank=20,brick=60,mortar=10,nails=2),600,0,0,['water_wheel']), G('plant_ash',1,'campfire',dict(saltwort=1),10,24,650,[]), G('glass_furnace',1,'hands',dict(white_clay=30,brick=60,mortar=6),360,72,0,['kiln']), G('glass',6,'glass_furnace',dict(white_sand=1,plant_ash=5,charcoal=6),40,12,1200,['big_bellows']),
 G('glasshouse',1,'hands',dict(glass=40,sawn_plank=24,nails=2,brick=40,mortar=8),480,0,0,['iron_saw']), G('ship',1,'hands',dict(sawn_plank=80,beam=6,nails=8,pitch=16,cloth=24,rope=12),1200,0,0,['iron_saw','dock']),
 # accepted from the audit: food and rest from the first night on, a store, a field kitchen, and the log cabin
 G('spear',1,'campfire',dict(stick=2,cord=1),20,0,300,['blade']), G('reed_mat',1,'hands',dict(reeds=1,cord=2),30,0,0,['blade']), G('straw_cape',1,'hands',dict(reeds=1,cord=4),60,0,0,['blade']), G('roast_fish',1,'campfire',dict(fish=1,stick=.5),15,0,150,[]), G('roast_clams',1,'campfire',dict(shellfish=2,stick=.5),10,0,150,[]), G('roast_chestnuts',1,'campfire',dict(chestnut=1,stick=.5),15,0,150,[]),
 G('bottle',2,'hands',dict(bamboo=1),10,0,0,['stone_axe']), G('shoulder_pole',1,'hands',dict(bamboo=1,rope=1),20,0,0,['blade']), G('drag_frame',1,'hands',dict(bamboo=4,rope=2),40,0,0,['stone_axe']), G('bamboo_bed',1,'hands',dict(bamboo=8,cord=8,reeds=1),60,0,0,['stone_axe']), G('shed',1,'hands',dict(mixed_log=8,bamboo=6,reeds=8,cord=6),180,0,0,['stone_axe']), G('storehouse',1,'hands',dict(pine_log=12,bamboo=20,reeds=10,rope=3),300,0,0,['stone_axe']),
 G('clean_water',4,'campfire',dict(water=4,stick=1),3,.5,100,['pot']), G('dried_fish',4,'drying_rack',dict(fish=4,salt=4),20,72,0,['blade']), G('smoked_fish',4,'drying_rack',dict(fish=4,salt=4,stick=4),20,4,80,['blade']),
 G('compost_heap',1,'hands',dict(stick=8,cord=2),30,0,0,[]), G('compost',2,'compost_heap',dict(reeds=2,water=4),20,336,0,[]), G('compost',2,'compost_heap',dict(reeds=1,dung=4,water=2),20,168,0,[]), G('duck_trap',1,'hands',dict(willow=4,cord=2,stick=2),45,0,0,['blade']), G('duck_pen',1,'hands',dict(willow=6,bamboo=8,stick=10,mixed_log=2,reeds=2,cord=4),300,0,0,['stone_axe']), G('goat_pen',1,'hands',dict(pine_log=8,mixed_log=2,willow=3,reeds=5,rope=3),480,0,0,['stone_axe']), G('roast_egg',3,'campfire',dict(egg=3,stick=1),10,0,100,[]), G('quern',1,'hands',dict(cobble=6),150,0,0,[]), G('flour',1,'hands',dict(barley=1.05),40,0,0,['quern']), G('oven',1,'hands',dict(clay=12,cobble=20,sand=4,reeds=1),150,72,0,['dig_stick']), G('bread',6,'oven',dict(flour=3,water=2,stick=6),40,2,230,[]),
 G('sand_filter',1,'hands',dict(pot=1,sand=3,cobble=3,bamboo=1),40,168,0,[]),
 G('raft',1,'hands',dict(bamboo=32,rope=6),150,0,0,['stone_axe']), G('cabin_base',1,'hands',dict(cobble=60,clay=6),240,0,0,[]), G('cabin_walls',1,'hands',dict(pine_log=60,clay=10,reeds=3),1200,0,0,['cabin_base','copper_axe','copper_chisel']), G('cabin_roof',1,'hands',dict(beam=3,pine_log=16,reeds=40,rope=6),720,0,0,['cabin_walls','ladder','copper_axe']), G('fireplace',1,'hands',dict(cobble=50,clay=14),480,48,0,['cabin_walls']),
 G('plank_bed',1,'hands',dict(plank=6,rope=3,reeds=2),150,0,0,['copper_wedge','copper_axe']), G('chest',1,'hands',dict(plank=5,rope=1),90,0,0,['copper_wedge','copper_axe']), G('table',1,'hands',dict(plank=6,oak_log=1),120,0,0,['copper_wedge','copper_axe']),
 # one more bay: two posts, a pair of rafters and thatch. A cabin with a roof took a copper axe and a ladder, so its extension does not ask for them again. The end wall moves out and is used again. And light furniture for any room
 G('hut_bay',1,'hands',dict(driftwood=2,stick=8,reeds=6,cord=4),80,0,0,['hut','blade']), G('shed_bay',1,'hands',dict(mixed_log=5,bamboo=4,reeds=6,cord=4),130,0,0,['shed','stone_axe']), G('store_bay',1,'hands',dict(pine_log=8,bamboo=12,reeds=7,rope=2),210,0,0,['storehouse','stone_axe']), G('cabin_bay',1,'hands',dict(cobble=16,clay=6,pine_log=24,beam=2,reeds=20,rope=3),720,0,0,['cabin_roof','copper_chisel']),
 # a side room leans on the long wall of the house, so it needs three low walls and one slope. Storage hut: 3.7 of its 6.9 square paces. Cabin: 7.4 paces of wall, two to four logs high
 G('shed_side',1,'hands',dict(mixed_log=4,bamboo=3,reeds=5,cord=4),110,0,0,['shed','stone_axe']), G('cabin_side',1,'hands',dict(cobble=30,clay=6,pine_log=20,beam=1,reeds=14,rope=2),600,0,0,['cabin_roof','copper_chisel']),
 G('stool',1,'hands',dict(mixed_log=1),20,0,0,['stone_axe']), G('rug',1,'hands',dict(reeds=2,cord=3),60,0,0,['blade']), G('shelf',1,'hands',dict(bamboo=4,cord=4),45,0,0,['stone_axe']), G('screen',1,'hands',dict(bamboo=2,reeds=1,cord=3),40,0,0,['stone_axe']), G('vase',1,'hands',dict(pot=1,willow=2),5,0,0,['blade'])]
GOALS = [dict(blade=1,stone_axe=1,campfire=1,spear=1,dig_stick=1,basket=2,hut=1,reed_mat=1), dict(stone_hoe=1,rope=2,torch=3,bowl=1,fish_trap=1,drying_rack=2,storehouse=1,drag_frame=1,duck_trap=1,duck_pen=1), dict(pot=6,mound=1,kiln=1,brick=20,lime=14,crucible=4,bellows=1,ladder=1,salt_pan=1,quern=1,oven=1,compost_heap=1,goat_pen=1),
  dict(bowl_furnace=1,copper_axe=1,copper_wedge=1,copper_chisel=1,boardwalk=1,dock=1,cabin_base=1,cabin_walls=1,cabin_roof=1,fireplace=1,plank_bed=1,chest=1,table=1), dict(bridge=1,bronze_axe=1,bronze_pick=1,bronze_saw=1,bronze_sickle=1,spade=1,handcart=1,barrel=2,props=1,pump=1,lamp=2), dict(big_bellows=1,shaft_furnace=1,forge=1,iron_axe=1,iron_pick=1,iron_saw=1,plough=1,nails=2), dict(water_wheel=1,mill=1,glass_furnace=1,glasshouse=1,ship=1)]
TOOLS = {'hut_bay','shed_bay','store_bay','cabin_bay','shed_side','cabin_side','stool','rug','shelf','vase','screen','duck_trap','duck_pen','goat_pen','bed','shovel','land3','land5','spear','reed_mat','straw_cape','shoulder_pole','drag_frame','quern','storehouse','shed','compost_heap','oven','sand_filter','bamboo_bed','cabin_base','cabin_walls','cabin_roof','fireplace','plank_bed','chest','table','blade','stone_axe','campfire','dig_stick','basket','hut','stone_hoe','bowl','fish_trap','drying_rack','mound','kiln','bellows','ladder','salt_pan','bowl_furnace','copper_axe','copper_wedge','copper_chisel','bridge','boardwalk','dock','bronze_axe','bronze_pick','bronze_saw','bronze_sickle','spade','handcart','props','pump','lamp','big_bellows','shaft_furnace','forge','iron_axe','iron_pick','iron_saw','plough','water_wheel','mill','glass_furnace','glasshouse','ship'}
AXE = dict(stone=36, copper=22, bronze=15, iron=10)  # minutes for one pine of 6 logs
BEST = ['stone']*4+['copper', 'bronze', 'iron']      # the axe you own when each stage starts
def speed(item, stage):
    """GATHER gives minutes with the first axe that works. A better axe needs a smaller share of that"""
    a = AXE[BEST[stage]]
    return a/AXE['stone'] if item in ('pine_log', 'oak_log') else min(1, a/AXE['copper']) if item in ('beam', 'cedar_log', 'beech_log') else 1
LOAD = [35, 35, 35, 35, 50, 100, 100]               # kg per trip: basket, shoulder pole, then handcart

AUTUMN_ONLY = {'camellia_seed', 'chestnut', 'roast_chestnuts'}
def order(without=()):
    """start with empty hands and keep adding whatever has become possible"""
    have, steps = {'hands'}, []
    while True:
        new = {g[0] for g in GATHER if g[0] not in have and g[0] not in without and all(n in have for n in g[4])} | {m[0] for m in MAKE if m[0] not in have and m[2] in have and all(i in have for i in m[3]) and all(n in have for n in m[7])}
        if not new: return have, steps
        have |= new; steps.append(sorted(new))
def bill(goals, own):
    """raw things needed for a list of goals. Tools you own are not made twice, tools you need but lack are added"""
    raw, hands, wait, made = collections.Counter(), 0.0, 0.0, collections.Counter(); own = set(own)
    first = {}
    for m in MAKE: first.setdefault(m[0], m)
    src = {g[0]: g for g in GATHER}
    def need(i, n):
        nonlocal hands
        if i == 'hands': return
        if i in TOOLS:
            if i in own: return
            own.add(i); n = 1
        if i in src:
            for t in src[i][4]: need(t, src[i][2] and (n if t in ('dry_log',) else 1))
            raw[i] += n; return
        m = first[i]; k = n/m[1]; need(m[2], 1); hands += k*m[4]; made[i] += n
        for t in m[7]: need(t, 1)
        for a, b in m[3].items(): need(a, b*k)
    for i, n in goals.items():
        if i in TOOLS: need(i, 1); [own.discard(i) or need(i, 1) for _ in range(n-1)]
        else: need(i, n)
    return raw, hands, own, made
def check():
    have, steps = order(); every = set(KG); miss = every - have; assert not miss, ('cannot be made: ', miss); bad = []
    for m in MAKE:
        i = sum(KG[a]*b for a, b in m[3].items()); o = KG[m[0]]*m[1]
        if o > i + 1e-6: bad.append((m[0], round(i, 1), o))
    assert not bad, ('weighs more than what went in: ', bad); lost = every - order(AUTUMN_ONLY)[0] - AUTUMN_ONLY; assert not lost, ('stuck until autumn: ', lost)
    for g in ('green_ore', 'tinstone', 'clay'): assert len(order({g})[0]) < len(have), 'the check itself is broken'      # taking away a key thing must leave gaps
    return steps
def budget(t_day1, t_later, back1, back2, PL, minutes_a_day=600):
    """work, walking and days for each stage"""
    own, out = set(), []; src = {g[0]: g for g in GATHER}
    for k, g in enumerate(GOALS):
        raw, hands, own, made = bill(g, own); go, ret = (t_day1, back1) if k < 4 else (t_later, back2); place = collections.defaultdict(float); work = 0
        for i, n in raw.items(): place[src[i][1]] += n*KG[i]; work += n/src[i][2]*src[i][3]*speed(i, k)
        trips = {p: math.ceil(m/LOAD[k]) for p, m in place.items() if p != 'base'}; walk = sum(c*(go[PL[p][1], PL[p][0]] + ret[PL[p][1], PL[p][0]]) for p, c in trips.items())
        out.append(dict(stage=k, raw=dict(raw), kg=round(sum(place.values())), trips=trips, gather=round(work), hands=round(hands), walk=round(walk), days=(work+hands+walk)/minutes_a_day, made=dict(made)))
    return out
if __name__ == '__main__':
    st = check(); print('all', len(KG), 'things can be made, in', len(st), 'rounds')
    for i, s in enumerate(st): print(i+1, ', '.join(s))
