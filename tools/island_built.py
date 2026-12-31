"""What the game can do so far, for section 16 of ISLAND.md. Lists and numbers come from island_home.py, so they cannot drift apart from the game."""
import island_home as H, island_rules as R
n_ = lambda x: ('%.2f' % x).rstrip('0').rstrip('.')
TEXT = {
1: """- **Four bars:** food, water, rest and warmth. A full food bar is 3,600 kcal and a full water bar is 4 litres, which is one hard day of work. The table below shows how fast they fall.
- **Low bars cost time.** Below 30 each one makes work take 20% longer, below 10 it is 50%, and never more than double. Your feet are never slowed. At 0 you faint: five hours are gone, you wake at home, and what you carried lies where you fell. Tools stay with you.
- **Warmth** follows what the air feels like: the day's mean, 4 °C warmer at 15:00 and 4 °C colder at 3:00, plus fire, hut and clothes. You are comfortable in 18 °C asleep, 12 °C at light work and 2 °C at heavy work, because work makes heat.
- **Fire** burns 1.33 kg of dry wood an hour. A stick lasts 45 minutes, a piece of driftwood 7.5 hours. Freshly cut logs are wet and do not burn. Cooking takes its sticks from the fire.
- **Low water** uncovers clams under the sand and leaves fish in the rock pools of Shell Beach. The game tells you the next low water.
- **Raw river water** quenches your thirst and costs a little food, because your stomach has to fight the germs. Near the mouth the river is salty.
- **Building.** You choose the place, the drawing shows where it will stand, and big buildings can be filled bit by bit. Making things uses what lies in piles within a few steps, so you need not carry everything at once. A pile looks like what it holds, in three sizes: one, a few, a lot.
- **Sleep** in the hut, or on the ground by a fire. Eight hours pass in about 4 seconds. Cold, thirst or hunger can wake you.""",
2: """- **Freshness.** Food ages the way fish does: at T degrees it goes (1 + T/10)² times as fast as on ice. The bag and every store say how long a thing still keeps. Salt, smoke and drying change days into weeks or months. The raised storehouse is dark and airy, and food in it ages 30% slower.
- **Storage hut.** Room for 600 kg of wood, stone, reeds and other materials, no food. It stands on the ground, so no post has to carry the load. You see through the open front what lies in it. Press E on it: one picture for each material, with how many there are. Pick one and a second window asks how many to take. It can also bring in the piles that lie in its range, 3 minutes a load, and more from further away.
- **Water.** A clay pot holds 5 litres and a bamboo bottle one. Boiled water costs you no food.
- **Digging.** With a digging stick you take clay from the Clay Bank and sand from the beach, wherever you stand on it.
- **Waiting work.** Pots dry for a day before the embers bake them. Fish and logs hang on the rack, sea water stands in the salt pan. It goes on while you do something else, and it asks nothing of you.
- **Stew** takes any food. The bowls together hold exactly what went into the pot, so cooking adds nothing for free. It does give water and warmth, and it saves you carrying.
- **Rain** falls on 7, 7, 8 and 10 days of spring, summer, autumn and winter, dealt out like cards, so every season gets its share. It puts out open fires and makes you wet, and wet feels 6 °C colder. A straw cape or a roof keeps you dry.
- **Edges.** A stone axe is blunt after 5 trees. Then chopping takes half as long again until you grind it on a cobble for 10 minutes.
- **Loads.** Hands 10 kg, a basket 20 kg, a shoulder pole 30 kg, a drag frame 60 kg.
- **The fish trap** stands in the river near its mouth. Four fish a night swim in, and it holds eight. A full day's work takes about five fish, so set two traps, or eat other things as well.""",
3: """- **Your sack.** You landed with seed for four beds each of radish, peas and barley. Every harvest gives seed for two more beds. Onions start from the wild ones behind Shell Beach: each one you dig gives seed for one bed.
- **Beds.** With a stone hoe you dig beds of one tile, about 10 square metres, in an hour each. They need real soil, three tiles away from the sea and off the paths. Beds that touch grow into one field.
- **Growing** follows chapter 11 exactly. The bed says in how many days its crop will be ripe, and it will not let you sow what the weather would kill.
- **Water.** Pour from pots or bottles: one litre a day for each bed, and the loam holds three days' worth. Rain does it for you. A dry bed does not die, it stands still.
- **Harvest from one bed:** barley 3 kg, dry peas 2 kg, radish 12 kg, onions 15 kg. If the soil lacks something you get less, in step with what is shortest.
- **Compost.** Two bags of reeds and four litres of water rot for 14 days into two loads. One load gives a bed 12 nitrogen, 6 phosphorus and 12 potassium.
- **Bread.** A hand quern turns 1.05 kg of barley into 1 kg of flour in 40 minutes. The clay oven bakes six loaves from 3 kg of flour. A loaf fills almost half the food bar.
- **Chestnuts** fall in autumn, 2 kg from each big tree, once a year. Roast them in the embers.
- **Kindling.** A dry log splits into six sticks with the stone axe, so fires do not depend on what lies in the wood.""",
4: """- **Charcoal.** Eight dry logs under reeds and earth char for two days into five loads. Wood burns at about 900 °C in the open, and copper melts at 1,085 °C, so you need charcoal and moving air.
- **Kiln and furnace.** Forty mud bricks make a kiln that fires crucibles. The clay furnace needs a day to dry. Two bamboo bellows bring the air.
- **Green stone** lies in the open in front of the Green Stone Mine: six blocks, two pieces each, back after 28 days. That is the whole first level for now. You cannot go into the mine yet.
- **Copper tools.** The axe fells a pine in 22 minutes, where stone takes 36. It also fells big chestnuts, one beam of 40 kg each, and cedars, ten logs each. It is sharp for 8 trees. The chisel cuts the notches of the walls. The wedge splits logs into planks.
- **Planks.** Pine needs the copper wedge. Cedar splits so easily that wooden wedges do it too, in 25 minutes and not 8.
- **The log cabin** goes up in four parts, and you see each one grow: the stone base (4 h), sixty notched pine logs (20 h), three chestnut beams with rafters and thatch (12 h), and the fireplace with its chimney (8 h, then two days to dry). You can stop at any time. What is done stays done.
- **Inside.** Walk through the door and the roof lifts away. The house is 6 °C warmer than the air, and a fire in the hearth adds 8 more. The hearth cooks like the campfire, and rain cannot put it out.
- **Bed, table and chest** come from split planks. The bed gives 13 rest an hour. The chest holds 80 kg. At the table you eat what is in your bag, in the chest or in piles near by.
- **Home score.** A table, a chest or shelf, a rug, a pot of twigs, the fireplace and a burning fire count one point each. Every point adds 0.35 rest an hour, so a full house with a plank bed gives 15.1, a mat in a bare hut 9 and bare ground 6.""",
5: """- **Ducks.** Set a duck trap at the edge of the pool on Reed Marsh and bait it with a clam or some grain. One duck a night. You carry it home and put it in the duck pen, which holds six. Eight live on the marsh, and two always stay there.
- **Eggs** follow the light. Ducks lay while the days are longer than the nights, day 9 to about day 60, and most near midsummer: about three and a half eggs a day from six ducks. None in winter.
- **Goats** live on White Cape. Bring a rope and two vines, stand near one and hold them out for 20 minutes. It comes, you slip the rope on, and it walks home behind you. The goat pen holds three. Two always stay wild.
- **Milk.** Each goat gives 0.6 litres a day in spring and early summer, less towards autumn, and none in winter. You need an empty pot or bottle. A litre gives 19 food and 22 water, and it turns sour within two days. If you do not come, the udder holds two days of milk and no more.
- **Food and water.** Goats eat 3 kg of vines, nettles or willow a day each. Reeds count half. Ducks need 100 kcal a day each, which is less than a clam. The rack, the dish and the troughs hold enough for several days, and rain fills the troughs, because the roof drains into them.
- **If you forget them** they give nothing. After three days without food or water one breaks out and goes back to the wild. None of them dies.
- **Dung.** Muck out the pens. Four kilos of dung with one bag of reeds make the same two loads of compost in half the time, because dung has the nitrogen that reeds lack.
- **At night** the ducks sleep in their house and the goats lie down.""",
6: """- **Walk in.** The hut and the storage hut have a door and a floor now, like the cabin. The roof lifts when you go in and closes when you leave. Both keep the rain off.
- **Furniture** goes where you want it, in any hut or house: C, Room. You see the piece before you put it down, R turns it, and the game says why a place will not do. Press E on a piece to move it, turn it or take it apart. Taking apart gives everything back.
- **You cannot lock yourself in.** Every piece must stay within reach from the door, and none may stand in the doorway or against the fire.
- **What there is:** reed mat, bamboo bed, plank bed, table with bench, chest (80 kg), bamboo shelf (40 kg), stool, rug, reed screen and a pot of twigs.
- **Home score in the hut:** table, chest or shelf, rug and twigs, one point each.
- **The storage hut inside.** Each material lies in its own heap. Press E on a heap to take some or to put it somewhere else.
- **Longer buildings.** Hut, storage hut, raised storehouse and cabin can each grow by two bays. Press E on the building and choose \"Make it longer\". A bay adds 1.7 paces, or 2 to the cabin. You choose the back or the front, but the cabin has its chimney behind it and grows only at the door. You can go on using the building while you work.
- **Why a bay costs less** than the first ones: the end wall moves out and is used again, so a bay needs only posts or side logs, rafters and thatch.
- **More room:** a bay adds 450 kg to the storage hut and 220 kg to the raised storehouse, which stands on two more posts for it.""",
7: """- **The range of a storage hut** is 14 paces around it, and 3 more for each bay. While you stand in it, everything that lies or is stored in it counts as if you had it with you: for building, making things, cooking, feeding fires and eating. That goes for piles, storage huts, storehouses, chests and shelves, and for fires and other places to work. Nothing has to go through your bag. A sign at the top right says "In range". Click it, or use the hut's own list, to see the edge as a dashed line. While you choose a place for something, you see it anyway.
- **One press brings it in.** The hut fetches all piles that lie in its range, not only those beside it. Far piles take longer.
- **Moving.** Press E on a building and choose "Move, turn or remove". It can go up to 16 paces in one go, as long as you can walk there. What is in it comes along: furniture, stores, animals, even fish that still hang on the drying rack. It costs no material and a quarter of the first work, two hours at most.
- **Turning.** R gives a building a quarter turn while you place or move it. Its door then faces the lower left and not the lower right. The other two sides would hide the door behind the building.
- **Removing** gives back half of the materials. An odd one counts for you: of 3 cords you get 2. What was stored in it lies on the ground beside it, all of it. Furniture inside gives everything back. Animals go back to the wild. The game tells you all this before you say yes.
- **Not while it is hot.** Put the fire out first, let the kiln finish, and step outside.
- **What cannot be moved:** garden beds, because they are earth, and the fireplace without its cabin. Both can be removed."""}
def now(table, long, lst):
    g = H.game(); d = H.data(); make = {}
    for m in d['make']: q = make.setdefault(m['page'], []); q.append(long(m['k'])) if long(m['k']) not in q and m.get('id') != 'kindling' else None
    rates = table(['An hour of', 'Food', 'Water', 'Rest'], [[a, -H.RATE[k][0], -H.RATE[k][1], b] for a, k, b in (('Sleep', 'sleep', '+%d to +%d' % (min(H.BED.values()), max(v for k, v in H.BED.items() if k == 'ground' or k in g))), ('Standing or light work', 'light', -H.TIRE['light']), ('Walking', 'walk', -H.TIRE['walk']), ('Heavy work', 'heavy', -H.TIRE['heavy']))], (1, 2, 3))
    food = table(['Eat or drink', 'Food', 'Water'], [['Raw river water', H.RAW_WATER['food'], H.RAW_WATER['water']]]+[[long(k)[0].upper()+long(k)[1:], '%+.0f' % v[0], '%+.0f' % v[1]] for k, v in H.eat().items() if k in d['items']], (1, 2))
    return '**What you can do in the game now**\n\n- **Gather:** '+', '.join(long(k) for k in d['gather'])+'.\n'+''.join('- **%s:** %s.\n' % (p, ', '.join(v)) for p, v in make.items())+'\n'.join(TEXT[k] for k in sorted(TEXT) if k <= H.STEP)+"""
- **Weight** counts for materials. Tools always stay with you and weigh nothing in the bag. What you cannot carry you put down, and it stays there.
- **Coming back.** Plants, stones and shells return after the days in Appendix A. Trees follow the rules in chapter 5: shoots, seed, or never. You cannot plant trees yet.
- **Clearing land.** Every tree can be felled. A wooden shovel, carved from one oak log in 90 minutes, digs out stumps, bushes and rocks. To clear a whole plot, mark it with pegs and cord (C, Field), and press E on the cord. Chapter 5 has the numbers. Nothing returns there.

**How fast the bars fall and what fills them** (points of 100)

"""+rates+'\n\n'+food
DONE = ['The first night: bars, fire, hut, first food and sleep', 'Food that lasts: digging stick, rope, clay pots, clean water, stew, salt, drying, storehouse, fish trap, rain', 'Field and kitchen: beds, seeds, water, soil, compost, flour and bread', 'Charcoal, first mine level, copper tools and the log cabin with split-plank bed, table and chest', 'Ducks and goats: trap, pens, eggs, milk and dung', 'Rooms you walk into and furnish, and longer buildings', 'The range of the storage hut, and moving, turning and removing buildings']
ORDER = '\n'.join('%d. %s%s.' % (i+2, '**Built.** ' if i < H.STEP else '**Next.** ' if i == H.STEP else '', q) for i, q in enumerate(DONE))+'\n9. Boats, the bridge and the west.\n10. Iron, animals from the trading boat, water power and glass.'
TODRAW = '**Still to draw:** '+('the kiln, charcoal mound and first furnace, the copper tools, ' if H.STEP < 4 else '')+('rain, ' if H.STEP < 2 else '')+'tall furnace, forge, bridge, boardwalk, cart, pump, water wheel, glasshouse. Boar. The bronze and iron tools. Snow and the other seasons.'
