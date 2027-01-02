# The island: design for the real game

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

| You need | Go to | Square | Walk | Bring | It becomes |
|---|---|---|--:|---|---|
| Sharp edge | Shell Beach | I9 | 5 min | bare hands | knife, axe head |
| String and rope | Home Bay | I9 | - | bare hands | cord |
| Strong rope | Vine Wood | H6 | 21 min | stone knife | bridge, ladder, dock |
| Everyday wood | Shell Beach | I9 | 5 min | stone axe | planks, frames |
| Hard wood and charcoal | Oak Wood | I8 | 10 min | stone axe | charcoal, handles, props |
| Light poles and pipes | Bamboo Grove | J8 | 16 min | stone axe | ladder, bellows, pump |
| Thick trunks | Oak Wood | I8 | 10 min | copper axe | bridge, dock, wheel |
| Straight planks | Cedar Slopes | J3 | 78 min | copper axe | cart, barrels, boat |
| Wood that bends | Beech Heights | J4 | 114 min | copper axe | cart wheels |
| Roofing | Reed Marsh | K9 | 22 min | stone knife | hut, bricks |
| Clay | Clay Bank | I8 | 5 min | digging stick | pots, bricks, kiln |
| Lime and mortar | Reef Rocks | K9 | 20 min | cobble, basket | furnace, mill, glass |
| Glue and waterproofing | Shell Beach | I9 | 5 min | stone axe | torches, pitch |
| Copper | Green Stone Mine | K7 | 21 min | cobble, basket | first metal tools |
| Tin | Tin Creek | F8 | 28 min | wooden bowl | bronze |
| Iron, easy way | Black Sand Beach | O7 | 55 min | wooden bowl | iron tools |
| Iron, rich way | Green Stone Mine | K7 | 21 min | bronze pick, ladder, oil lamp, set of mine props, mine pump, dry log | iron tools |
| Cloth | Mulberry Scrub | K8 | 25 min | stone knife | big bellows, sail |
| Lamp oil | Home Bay | I9 | - | fish trap | light in the mine |
| Glass | White Sand Beach | B8 | 53 min | bare hands | glasshouse |
| Furnace clay | White Clay Ground | F7 | 25 min | digging stick | glass furnace |
| Salt | Shell Beach | I9 | 5 min | clay pot | food that keeps |

Fresh water, sticks and willow are right at home.

## 2. Why the island looks like this

I set the outline, the three kinds of rock, the volcano, the wind and which ground is gravel and which is silt. Rules then worked out the rivers, rain, soil and plants, and picked the best tile for each place. I also shaped three areas on purpose, because you need them: the river mud at home, Reed Marsh and Ash Field.

**Flat land, one mountain.** You asked for no terraces. The whole island is a plain, 74% of the land, and only Fire Mountain rises from it. The plain is not perfectly level, or rivers could not run: it falls from about 17 m in the middle to the shore, far too little to see. The story behind it: there were hills here once, and rain wore them down. That is why the ground under the grass still differs from place to place.

| Cause | What it does to the island | What it means for you |
|---|---|---|
| **Three kinds of rock.** Old granite in the west, a volcano in the north-east, a lifted reef of limestone in the south-east | Granite gives tin, quartz sand and white clay. Lava gives iron sand, ash soil and millstones. Limestone gives lime, flint and caves | No single area has everything, so you must explore |
| **Hot lava met the reef** at the edge of the volcano | Copper and iron ore formed along that line. At the real Kamaishi mine in Japan, iron and copper ore lie where limestone touches rock that was once molten [1] | The mine is in one fixed, explainable place |
| **Rain wind from the north-west** | Air drops its rain as it climbs. It starts to climb well before the mountain, and a little at the shore, where the woods slow it down and the air behind piles up. The wet side gets up to about 2,700 mm a year and the driest land about 700 mm | Cedar and big vines in the north-west, dry scrub in the east |
| **Height, on the volcano only** | The air cools 6.5 °C for every 1,000 m. The shore averages 14 °C, the 905 m top about 8 °C | Beech grows only high up on the volcano. Snow closes it in winter |
| **Springs** | Broken lava drinks the rain. It comes out again at the foot of the mountain and gathers into rivers | No streams on the volcano itself. Walk around a river's spring to cross it |
| **Running water** | Rivers cross the plain slowly and drop what they carry | Clay, tin and rich soil are all found where water slows down |
| **Gravel or silt** | Water runs through gravel and stays in silt | Bamboo and vines on damp gravel, meadow and marsh on silt |
| **Salt spray** | Strong on shores facing the wind, weak in the bay | Pines on the coast. Vegetables need distance from the sea |

**There is no coal here, on purpose.** Coal is made from swamp forests buried for millions of years, and none of this island's rocks formed that way. All heat comes from wood and charcoal, so the forest is your fuel tank.

**Size.** 9,379 land tiles, 160 by 120 with the sea. One tile is one step to walk and stands for 60 m of land, so the island stands for about 8 by 5 km. The land is roughly 8 times the whole prototype map. In the game view, east is up and to the right, south is down and to the right.

### What grows where

| Plant cover | Tiles | Share of the land | Where the rules put it |
|---|--:|--:|---|
| Oak and chestnut wood | 2208 | 24% | Medium rain, below the beech line. The default forest |
| Pine shore | 1269 | 14% | Within 2 tiles of the sea, or anywhere salt wind reaches |
| Ash grassland | 1237 | 13% | Volcanic ash on the dry side of the mountain |
| Dry scrub and mulberry | 1152 | 12% | Limestone. Rain sinks through its cracks, so the top stays dry |
| Cedar rainwood | 707 | 8% | More than about 1,700 mm of rain a year |
| Riverside willow and alder | 572 | 6% | Beside rivers and streams |
| Bamboo | 549 | 6% | Loose gravel near water, where roots stay damp but never soaked |
| Bare rock | 504 | 5% | Mountain top, rough shores and the young lava flow in the north-east |
| Vine thicket | 428 | 5% | Coarse gravel right beside water, with more than 1,300 mm of rain a year |
| Open meadow | 385 | 4% | Low silt kept open by floods and grazing |
| Camellia coast | 224 | 2% | Mild low coast, out of the salt wind |
| Beech wood | 118 | 1% | Yearly average below about 10.5 °C with enough rain |
| Reed marsh | 26 | under 1% | Low flat ground that cannot drain |

## 3. Home Bay: your base beside the shore

You asked for the base beside the shore. I gave the river mouth in the south bay rich river mud, then scored every tile on the island from 0 to 100 on ten needs, to test the choice. Home Bay came out best. On a flat island many spots are level and safe, so the last need decides a lot: on day 1 you have no bridge, so stone and ore must be on your side of the river.

| Site | Fresh water | Flat | Safe height | Out of salt wind | Near the shore | Near wood | Good soil | Sun | Room to grow | Ore on this side | Total |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **Home Bay** I9 | 86 | 100 | 100 | 98 | 33 | 100 | 100 | 54 | 100 | 94 | **89** |
| I7 | 86 | 100 | 100 | 100 | 0 | 100 | 80 | 54 | 100 | 100 | **85** |
| J9 | 54 | 100 | 100 | 97 | 41 | 80 | 100 | 49 | 100 | 100 | **85** |
| N8 | 86 | 100 | 100 | 95 | 50 | 67 | 0 | 42 | 99 | 91 | **76** |

**Numbers for Home Bay (square I9):** 7 m above the sea, 8 tiles back from the water, 279 tiles of rich, flat farm soil within 20 minutes. The river next to it carries about 164 litres a second.

**How to lay it out**

| Part | Where | Why |
|---|---|---|
| House | 8 tiles from the water | Storm waves reach 3.5 m. The house stands at 7 m, about 4 m above the river beside it |
| First field | Beside the brook, north-east of the house | River soil, short walk with the water can |
| Kiln, furnaces, charcoal mound | South-east edge, near the beach | The wind blows from the north-west, so smoke goes out to sea |
| Drinking water | Upstream of the animals | Dirt runs downstream |
| Dock | In the bay below the house | The bay and the woods shelter it from the wind |
| Animals | East side, toward Reed Marsh | Grass, water, and room to grow |
| Water wheel (stage 7) | On the main river, north of the bridge | The plain is nearly level, so a ditch about 4 tiles long brings the water in 3 m above the river. That drop gives about 4.8 kW. If half is lost, that is still the steady work of about 32 people |

## 4. All 30 places

### Near home, on the same side of the river

| # | Place | Square | Walk | Height | What you get | Why it is there | What you need |
|--:|---|---|--:|--:|---|---|---|
| 1 | **Home Bay** | I9 | - | 7 m | Fresh water, sticks, willow rods, nettle fibre, fish | Flat ground 7 m above the sea, beside a river. Storm waves and floods stay below it, the woods break the cold wind, river mud makes the best soil, and ore can be reached without a bridge | Nothing |
| 2 | **Shell Beach** | I9 | 5 min | 3 m | Round stones, driftwood, shells, sand, seaweed. Pine logs and resin just behind | The river rolls stones down to the bay and waves drop them here. Black pine is the one tree that stands salt spray | Nothing. An axe for the pines |
| 3 | **Clay Bank** | I8 | 5 min | 8 m | Clay for pots and bricks | Slow water at the edge of a river drops its finest mud | Digging stick |
| 4 | **Oak Wood** | I8 | 10 min | 11 m | Oak logs, thick chestnut logs, *acorns, mushrooms, wild honey* | Medium rain and plenty of sun | Stone axe. Copper axe for thick trunks |
| 5 | **Bamboo Grove** | J8 | 16 min | 9 m | Bamboo poles, *spring shoots* | Warm, sheltered and near water, on loose ground that never stays soaked | Stone axe |
| 6 | **Reef Rocks** | K9 | 20 min | 8 m | Limestone for lime and mortar | The nearest edge of an old reef that earthquakes lifted out of the sea | A stone and a basket |
| 7 | **Reed Marsh** | K9 | 22 min | 4 m | Reeds for roofs and bricks, *wild ducks, rice land* | River water cannot drain from ground this low and flat | Stone knife. A boardwalk makes it quick |
| 8 | **Mulberry Scrub** | K8 | 25 min | 10 m | Bark for cloth, *paper, berries, leaves for silkworms* | Dry lime soil that most trees dislike | Stone knife |
| 9 | **Green Stone Mine** | K7 | 21 min | 15 m | Green ore at the surface, yellow and black ore below | Hot lava pushed against the old reef here. That contact is where copper and iron ore form [1] | A stone for the surface. See "The mine" |
| 10 | **Vine Wood** | H6 | 21 min | 11 m | Vines for rope, *wild grapes, kudzu root* | Damp gravel beside the river with gaps in the trees: water at the roots, something to climb, and light | Stone knife |
| 11 | **Ash Field** | J7 | 18 min | 15 m | *Dark farm soil and grass* | An old flow of hot ash ran out of the volcano and settled here | Nothing. The soil needs treatment first |

### Farther, on the same side

| # | Place | Square | Walk | Height | What you get | Why it is there | What you need |
|--:|---|---|--:|--:|---|---|---|
| 12 | **Salt Flats** | L10 | 33 min | 4 m | *A sunny place for more salt pans* | Open, flat sand beside dry limestone | Nothing |
| 13 | **Hot Spring** | I5 | 34 min | 13 m | *Warm water: rest, and early seedlings* | Rain sinks into the mountain, warms up inside and comes out at its foot | Nothing |
| 14 | **Black Sand Beach** | O7 | 55 min | 1 m | Iron sand | Waves wash the lava. Light grains are carried off and heavy iron grains stay | Wooden bowl |
| 15 | **White Cape and Bat Cave** | O8 | 52 min | 8 m | *Flint, bat droppings for the fields, wild goats* | Flint grows inside limestone, and rain dissolves limestone into caves | Torch for the cave, rope for the goats |
| 16 | **Glass Rock** | M5 | 76 min | 325 m | Lava millstones, *volcanic glass* | Lava that cooled fast turned to glass. Lava full of gas bubbles stays rough | Iron pick for millstones |
| 17 | **Cedar Slopes** | J3 | 78 min | 348 m | Tall, straight cedar logs | Rain wind hits this slope first | Copper axe |
| 18 | **Beech Heights** | J4 | 114 min | 701 m | Beech for bent wheels | The yearly average here is close to 10 °C, where Japanese beech forest grows [2] | Copper axe. Snow in winter |
| 19 | **Bird Cliffs** | J2 | 82 min | 67 m | *Feathers, eggs, bird droppings* | The sea cuts into the foot of the volcano here. Seabirds nest where nothing can climb | Rope, spring only |
| 20 | **Fire Mountain top** | K4 | 139 min | 905 m | *Sulphur, and a view of the whole island* | Volcanic gas leaves yellow crystals at the vents | A calm day, not in winter |

### Across the river

The river is too deep to wade. You can walk around its spring from day 1, but it takes 93 minutes to Tin Creek instead of 28. The bridge is a shortcut you earn, not a locked door. From stage 2 on you can also tie a **raft**: 32 bamboo poles and 6 ropes float you and 40 kg, on calm days only. The bridge still wins, because it takes the cart. (Raft and bridge are not in the game yet.)

| # | Place | Square | Walk | Height | What you get | Why it is there | What you need |
|--:|---|---|--:|--:|---|---|---|
| 21 | **First Bridge** | H9 | 1 min | 3 m | The way west | The river is narrow here, with firm ground on both sides | See stage 5 |
| 22 | **Camellia Coast** | H9 | 9 min | 8 m | Camellia seed for lamp oil (autumn) | Mild coast, out of the salt wind | Nothing |
| 23 | **West Meadow** | F10 | 23 min | 8 m | *Second farm, large pasture* | Low, flat granite ground | Nothing |
| 24 | **Tin Creek** | F8 | 28 min | 8 m | Tin stone | Granite holds tin. Streams wash it out, and the heaviest grains drop where the water slows [3] | Wooden bowl |
| 25 | **White Clay Ground** | F7 | 25 min | 10 m | White clay that survives great heat | Warm rain rots granite into white clay | Digging stick |
| 26 | **Shell Islet** | E11 | 45 min | 7 m | *Oysters, and nests safe from wild boar* | A sand bar links it to the shore, just below normal sea level | Low tide |
| 27 | **White Sand Beach** | B8 | 53 min | 3 m | Clean white sand for glass | Granite breaks into quartz grains and waves wash the rest away | Nothing |
| 28 | **Windy Point** | D6 | 48 min | 13 m | *Windmill site, lookout* | Nothing stands between this point and the open sea | Nothing |
| 29 | **Giant Cedars** | F3 | 57 min | 14 m | *Very thick cedar* | The wettest forest on the island | Iron saw |
| 30 | **Wild Vines** | E4 | 55 min | 13 m | *Large amounts of vine and wild grape* | A wet stream in the rainy north | Stone knife |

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
| Stone | 20 cm | 36 min |
| Copper | 35 cm | 22 min |
| Bronze | 50 cm | 15 min |
| Iron | Any | 10 min |

### How the forest comes back

Every tree can be felled. Each tree you see stands for a patch 60 m wide.

1. **Shoots.** The stump of a broadleaved tree sprouts again by itself. It needs no other tree.
2. **Seed.** Pine, cedar, fir and old beech do not sprout. The place stays empty until a seed lands there. The chance each day is

   **1/14 × S + 1/112**

   S is how much seed arrives, from 0 to 1. Every living tree of the same family sends exp(−distance ÷ 120 m), and S is 1 when as much arrives as in the untouched forest. So the wait is about two weeks inside a forest. With none left near by it is about 112 days, one year, for the seed that a bird or a storm brings.
3. **Where.** A tree comes back only where one stood, because soil, water and light suited it there. Paths and buildings never get blocked. New conifers appear first beside the ones still standing, and those become parents in turn.
4. **Dug out.** Dig out the stump with a shovel and nothing grows there again. Pine 45 minutes, oak 60, chestnut 90, a thousand-year cedar 8 hours. The roots give firewood.
5. **Never.** The six giant cedars and the great oak do not come back.

**If you cut every tree on the west side** (569 trees on one day, worked out with the real places of all trees):

| Tree | Comes back by | Half are back on day | Nine of ten on day |
|---|---|--:|--:|
| Bamboo | shoots | 7 | 7 |
| Willow | shoots | 28 | 28 |
| Oak | shoots | 42 | 42 |
| Alder | shoots | 42 | 42 |
| Chestnut | shoots | 84 | 84 |
| Camellia | shoots | 84 | 84 |
| Pine | seed | 102 | 157 |
| Cedar | seed | 121 | 202 |
| Fir | seed | 132 | 209 |


After 28, 56, 84, 112, 168 and 224 days 28%, 59%, 83%, 88%, 96%, 98% of the trees are back. A jay carries an acorn 69 m on average and 550 m at most [12]. The 120 m for conifers, the two weeks and the days are my choice, squeezed like everything that grows here.

### Clearing land

Everything that stands in the way of a house can go. You need the wooden shovel.

| Rock | Weighs about | Time | Dry wood | Good stones |
|---|--:|--:|--:|--:|
| Small | 545 kg | 30 min | none | 3 |
| Upright | 1,166 kg | 40 min | none | 4 |
| Middle | 1,482 kg | 60 min | 4 kg | 7 |
| Big | 4,164 kg | 120 min | 8 kg | 14 |


- **Why fire.** Rock carries heat badly. The hot skin swells, the cold inside does not, so it cracks [6]. Not in the rain. The first two sizes in the table can be levered out as they are.
- **Bushes.** With a stone knife you cut one in 6 minutes. The root sends up new shoots, and it is back after 28 days. With the shovel it is gone for good in 10 minutes. One stick each time, one more from the root.
- **A whole plot.** Mark 3 by 3 or 5 by 5 paces with four pegs and a cord. Then you fell, dig, heat, break and carry everything to the edge, and cut off the turf, 6 minutes a tile. The game tells you beforehand how long it takes and which tool is missing. You can stop at any time and go on later.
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

Green Stone Mine is 21 minutes from home, on the line between lava and limestone. Rain has soaked into the top for ages and turned the upper ore green and easy to melt. Below that the ore is unchanged and harder to use. Deepest is the iron.

| Level | Ore | Baskets | What stops you | What solves it |
|---|---|--:|---|---|
| 1. Open face | Green ore (malachite), up to 57% copper when pure | 40 | Weight | Basket, a round stone as a hammer |
| 2. Tunnel | Yellow ore (chalcopyrite), 35% copper when pure | 120 | Hard rock, darkness, falling roof | Bronze pick, oil lamp, ladder, oak props every 4 tiles |
| 3. Deep | Black ore (magnetite), 72% iron when pure | 200 | Ground water fills it, the rock is very hard | Pump, and fire against the rock face |

- **You need about 11 baskets of green ore** for every goal in this document. Level 1 holds 40, so one mistake cannot ruin a game.
- **Fire on the rock.** Miners in many old cultures lit fires against the rock so that it cracked. Some tests suggest the water thrown on afterwards mostly cools the place so people can return sooner [6]. In the game: 1 dry log for each basket, then stay out for 3 hours because of the smoke.
- **Yellow ore must be roasted first.** Roasting drives off sulphur as a poisonous gas. Do it at the mine: the wind carries it south-east over dry scrub, not over your fields.
- **Water.** Level 3 fills again in 2 days if nobody pumps.
- **Ore does not grow back.** Iron sand does, because waves bring more after every storm. That is the choice: the beach is far but never ends, the mine is near and rich but runs out.

## 8. The seven stages

Each stage ends when you have made its list. The materials include everything hidden inside, such as the wood that became the charcoal that melted the copper. Appendix A says how heavy one of each thing is.

### Stage 1: Hands

Land on the beach with nothing but a sack of seed (barley, peas and radish). Pick up what the sea and the river leave behind.

- **Make:** 1 stone knife, 1 stone axe, 1 campfire, 1 fish spear, 1 digging stick, 2 baskets, 1 hut, 1 reed mat.
- **Raw materials, everything included:** 9 reeds, 4 driftwood, 24 nettle stalks, 21 sticks, 8 cobbles, 6 willow rods.
- **Trips at 35 kg each:** Shell Beach 2, Reed Marsh 2.
- **Effort:** about 1.0 days of project work (1 in total so far).
- **What it opens:** A sharp edge. With a knife you can cut willow, reeds and vines, and with an axe you can take trees.

### Stage 2: Stone and cord

Learn fibre. Vines from the river woods become rope, and the first young pines and oaks come down.

- **Make:** 1 stone hoe, 2 ropes, 3 pine torches, 1 wooden bowl, 1 fish trap, 2 drying racks, 1 raised storehouse, 1 drag frame, 1 duck trap, 1 duck pen.
- **Raw materials, everything included:** 12 pine logs, 46 bamboo, 12 reeds, 40 nettle stalks, 15 vines, 2 mixed logs, 16 sticks, 1 oak log, 10 willow rods, 1 cobble, 1 sea shell, 3 pine resin.
- **Trips at 35 kg each:** Shell Beach 4, Bamboo Grove 3, Reed Marsh 2, Vine Wood 1, Oak Wood 1.
- **Effort:** about 3.0 days of project work (4 in total so far).
- **What it opens:** The axe brings in wood to dry for charcoal, and the wooden bowl can wash sand for heavy grains later on.

### Stage 3: Fire and clay

Learn fire. Wood must dry for 6 days before it makes good charcoal, so stack it early. Clay becomes pots, bricks and a kiln.

- **Make:** 6 clay pots, 1 charcoal mound, 1 kiln, 20 fired bricks, 14 quicklime, 4 crucibles, 1 bamboo bellows, 1 ladder, 1 salt pan, 1 hand quern, 1 clay bread oven, 1 compost heap, 1 goat pen.
- **Raw materials, everything included:** 63 clay, 17 oak logs, 57 cobbles, 8 pine logs, 13 reeds, 5 limestone, 5 sand, 24 sticks, 12 vines, 2 mixed logs, 9 bamboo, 12 nettle stalks, 3 willow rods, 2 pine resin.
- **Trips at 35 kg each:** Clay Bank 9, Shell Beach 7, Oak Wood 6, Reed Marsh 2, Reef Rocks 1, Bamboo Grove 1, Vine Wood 1.
- **Effort:** about 5.2 days of project work (9 in total so far).
- **What it opens:** Charcoal and bamboo bellows. An open fire is too cool for metal. Charcoal with blown air reaches 1,200 °C, and copper melts at 1,085 °C.

### Stage 4: Copper

Three baskets of green ore make the first copper: an axe, a wedge and a chisel. Build the dock, and the trading boat starts to call.

- **Make:** 1 bowl furnace, 1 copper axe, 1 copper wedge, 1 copper chisel, 1 boardwalk, 1 dock, 1 cabin: stone base, 1 cabin: log walls, 1 cabin: roof, 1 cabin: fireplace and chimney, 1 plank bed with rope, 1 plank chest, 1 plank table and bench.
- **Raw materials, everything included:** 129 pine logs, 11 thick chestnut logs, 125 cobbles, 45 reeds, 37 clay, 14 oak logs, 36 vines, 12 bamboo, 3 green ore, 24 pine resin, 4 nettle stalks, 4 sticks.
- **Trips at 35 kg each:** Shell Beach 45, Oak Wood 17, Reed Marsh 7, Clay Bank 6, Vine Wood 3, Green Stone Mine 1, Bamboo Grove 1.
- **Effort:** about 14.3 days of project work (23 in total so far).
- **What it opens:** Thick trunks. The bridge needs logs that a stone axe cannot fell in reasonable time.

### Stage 5: Bronze and the bridge

Cross the river. Tin Creek is 28 minutes away instead of 93. Nine parts copper with one part tin make bronze, which melts lower and stays harder.

- **Make:** 1 bridge, 1 bronze axe, 1 bronze pick, 1 bronze saw, 1 bronze sickle, 1 bronze spade, 1 handcart, 2 barrels, 1 set of mine props, 1 mine pump, 2 oil lamps.
- **Raw materials, everything included:** 51 oak logs, 6 thick chestnut logs, 16 pine logs, 15 cedar logs, 46 cobbles, 26 vines, 20 bamboo, 8 green ore, 2 beech logs, 19 sticks, 16 fish, 2 clay, 8 nettle stalks, 18 pine resin, 2 tin stone.
- **Trips at 50 kg each:** Oak Wood 15, Shell Beach 6, Cedar Slopes 3, Vine Wood 2, Green Stone Mine 1, Clay Bank 1, Tin Creek 1, Beech Heights 1, Bamboo Grove 1.
- **Effort:** about 9.1 days of project work (33 in total so far).
- **What it opens:** A bronze pick, props and a pump open the deep mine. A cart carries five times as much.

### Stage 6: Iron

Feed a tall furnace with iron sand or black ore. The iron never melts. It gathers in a soft lump that you hammer clean.

- **Make:** 1 big bellows, 1 tall furnace, 1 forge, 1 iron axe, 1 iron pick, 1 iron saw, 1 plough, 2 bags of iron nails.
- **Raw materials, everything included:** 130 oak logs, 68 clay, 6 cedar logs, 12 iron sand, 6 sand, 6 reeds, 12 cobbles, 3 limestone, 6 vines, 9 sticks, 8 mulberry bark, 8 river water, 12 pine resin.
- **Trips at 100 kg each:** Oak Wood 13, Clay Bank 4, Cedar Slopes 1, Shell Beach 1, Mulberry Scrub 1, Vine Wood 1, Reed Marsh 1, Reef Rocks 1, Black Sand Beach 1.
- **Effort:** about 7.9 days of project work (40 in total so far).
- **What it opens:** Iron teeth and nails for big water-tight timber work, and a plough for heavy soil.

### Stage 7: Water power and glass

Let the river do the work. A wheel grinds grain and saws planks, white sand becomes glass, and you can sail.

- **Make:** 1 water wheel, 1 mill, 1 glass furnace, 1 glasshouse, 1 sailing boat.
- **Raw materials, everything included:** 273 oak logs, 82 cedar logs, 14 thick chestnut logs, 81 clay, 34 saltwort, 30 white clay, 2 lava millstones, 20 iron sand, 17 sand, 48 mulberry bark, 24 vines, 9 limestone, 8 reeds, 7 white sand, 132 pine resin, 24 river water, 8 sticks, 3 cobbles.
- **Trips at 100 kg each:** Oak Wood 33, Cedar Slopes 9, Clay Bank 5, Shell Beach 2, Glass Rock 2, White Clay Ground 2, Salt Flats 2, Black Sand Beach 1, Reed Marsh 1, Reef Rocks 1, White Sand Beach 1, Mulberry Scrub 1, Vine Wood 1.
- **Effort:** about 26.1 days of project work (67 in total so far).
- **What it opens:** The island is yours. From here the goal is balance: the forest, soil and animals must keep up with you.

### How long it takes

| Stage | Name | Gathering | Making | Walking | Carried | Project days | Total so far | Oak logs |
|--:|---|--:|--:|--:|--:|--:|--:|--:|
| 1 | Hands | 2 h | 6 h | 2 h | 152 kg | 1.0 | 1 | 0 |
| 2 | Stone and cord | 8 h | 17 h | 5 h | 402 kg | 3.0 | 4 | 1 |
| 3 | Fire and clay | 14 h | 30 h | 8 h | 893 kg | 5.2 | 9 | 17 |
| 4 | Copper | 39 h | 81 h | 24 h | 2,650 kg | 14.3 | 23 | 14 |
| 5 | Bronze and the bridge | 27 h | 44 h | 20 h | 1,354 kg | 9.1 | 33 | 50 |
| 6 | Iron | 18 h | 49 h | 12 h | 1,881 kg | 7.9 | 40 | 129 |
| 7 | Water power and glass | 51 h | 161 h | 48 h | 5,412 kg | 26.1 | 67 | 273 |

This counts 10 hours of project work in an 18-hour day and leaves 8 for the farm, animals and food. Better axes are counted from the stage after you make them. Waiting is not counted: wood that dries, bricks that bake, fish and vines that come back. You can farm meanwhile, but it will add days. 67 days is about 2.4 seasons. With the prototype's clock that is about 6 hours of real play. Someone new, who explores and makes mistakes, may need twice that: about one game year.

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

**Iron is expensive.** One real smelt at Nittoho in Japan takes about 10 t of iron sand and 12 t of charcoal [8]. One published figure for what comes out is about 2.3 t of good steel [11]. The game is close to that: 10 kg of iron sand and 12 kg of charcoal give a 3 kg lump, which hammers down to 2 kg of iron. One iron bar costs 6 oak logs.

**Nothing comes from nothing.** What you make never weighs more than what went in. Burnt limestone loses 44% of its weight as gas, so 25 kg becomes 14 kg of quicklime.

**Weight.** You carry 20 kg in your hands, 35 kg in a basket, 50 kg with a shoulder pole, 80 kg on a drag frame and 100 kg in a handcart. One log, pole or beam can be dragged on a cord on top of that. The things keep their real weights. A cart needs a path and slopes under 15%. Logs float, so send them down the river when you can.

**Walking.** The times count 1.25 tiles a minute on flat ground, straight from tile to tile. The game walks 1.4, because a real path bends around trees and rocks and comes out longer. Walked in the game, 27 places take 1,519 minutes together against 1,554 here. 19 of them are within 10%. The worst is Bamboo Grove, 12 minutes instead of 16: short walks over open, flat ground hardly bend at all. On screen you always walk at the same speed. Slopes, thick forest and marsh cost more minutes on the clock instead, and a worn path costs 20% fewer. Walking a route often makes a path.

**Forest.** You need about 484 oak logs for all seven stages, which is 97 trees. Counting one tree for every 3 tiles of oak wood, within 30 minutes of home there are about 80 oaks before the bridge and 270 after it. With 42 days to regrow, you can cut about 6 trees a day for ever. Cut faster and you walk farther every week.

**Slopes.** If you clear more than half the trees on the side of the volcano, heavy rain washes the ash soil down into the river. The river runs brown, fish are halved, and the bay loses shellfish until you replant.

**Tides.** The moon takes 28 days, the same as a season. Low water comes about 53 minutes later each day. New moon on day 1 and full moon on day 15 give the lowest water. The bar to Shell Islet is dry only at these times:

| Day of the season | Bar is dry |
|---|---|
| 1 and 15 | 9:40 to 14:25, 22:05 to 24:00 |
| 3 and 17 | 11:30 to 16:10 |
| 5 and 19 | 13:40 to 17:35 |
| 7 and 21 | 16:15 to 18:30 |
| 8 and 22 | 6:00 to 6:45, 17:20 to 19:10 |
| 10 and 24 | 6:00 to 9:10, 18:25 to 21:40 |
| 12 and 26 | 7:10 to 11:35, 19:40 to 24:00 |
| 14 and 28 | 8:45 to 13:30, 21:15 to 24:00 |

**Salt.** Sea water holds about 35 g of salt per litre. Boiling 1 kg of salt out of it takes about 30 kg of firewood on an open fire. A clay salt pan does it with sunshine for free, but only in dry weather.

## 10. The year

Four seasons of 28 days. These are average temperatures at home.

|  | Day 1 | Day 10 | Day 19 | Day 28 | Chance of rain | What it means |
|---|--:|--:|--:|--:|---|---|
| Spring | 6 °C | 11 °C | 16 °C | 21 °C | 25% | Sow cool crops at once, warm crops from about day 10 |
| Summer | 22 °C | 24 °C | 25 °C | 22 °C | 40% in days 1 to 10, then 15% | Early rains, then a dry spell: water every day |
| Autumn | 22 °C | 17 °C | 12 °C | 7 °C | 30% | Storms can push the sea up to 3.5 m. Seeds, nuts and fruit ripen |
| Winter | 6 °C | 4 °C | 3 °C | 6 °C | 35% | Snow above about 300 m in the coldest weeks. Trees rest: the best season for mining and building |

Every 100 m higher is 0.65 °C colder. Beech Heights stays near or below freezing from about Winter 4 to Winter 27.

## 11. Farming

**The rule for growth.** Each crop has a temperature below which it does not grow. Every day it gains the degrees above that line as warmth points. When it has enough, it is ripe. Farmers use the same method and call it growing degree days [9]. The lines for each crop follow published tables where I found one. Cabbage uses the figure for broccoli, and pumpkin the one for squash. The points needed are my own numbers.

Days from sowing to harvest at home, with enough water and food. A dash means it dies of cold or heat first.

| Crop | Grows above | Warmth points | Spring 1 | Spring 15 | Summer 1 | Summer 15 | Autumn 1 | Autumn 15 | You can sow at home from |
|---|---|--:|--:|--:|--:|--:|--:|--:|---|
| Radish | 4.4 °C | 70 | 15 | 7 | 4 | - | 5 | 10 | Winter 24 to Summer 1 and Summer 27 to Autumn 17 |
| Peas | 4.4 °C | 110 | 18 | 10 | - | - | - | 48 | Autumn 4 to Spring 20 |
| Cabbage | 4.4 °C | 135 | 21 | 11 | - | - | 9 | 53 | Summer 27 to Spring 24 |
| Barley | 4.4 °C | 155 | 22 | 13 | - | - | 11 | 56 | Summer 27 to Spring 23 |
| Wheat | 4.4 °C | 185 | 24 | 15 | - | - | 13 | 59 | Summer 25 to Spring 24 |
| Carrot | 3.3 °C | 140 | 19 | 11 | - | - | 9 | 47 | Summer 25 to Spring 27 |
| Onion | 1.7 °C | 195 | 21 | 13 | - | - | 11 | 44 | Summer 24 to Spring 26 |
| Potato | 7.2 °C | 125 | 25 | 13 | - | - | 10 | - | Spring 1 to Spring 27 and Summer 24 to Autumn 6 |
| Pumpkin | 7.2 °C | 170 | - | 16 | 11 | 10 | 16 | - | Spring 9 to Autumn 3 |
| Tomato | 10 °C | 140 | - | 17 | 11 | 10 | - | - | Spring 11 to Summer 28 |
| Soybean | 10 °C | 140 | - | 17 | 11 | 10 | - | - | Spring 9 to Summer 28 |
| Rice | 10 °C | 170 | - | 20 | 13 | 12 | - | - | Spring 11 to Summer 26 |
| Sweet potato | 15.6 °C | 80 | - | 21 | 11 | 9 | - | - | Spring 14 to Summer 24 |

**The rule for feeding.** Growth is held back by whichever food is shortest. Extra nitrogen does not help if phosphorus is missing.

| Crop | Family | Salt it stands, dS/m [4] | Keep from the sea | Water a day | Nitrogen | Phosphorus | Potassium | First seed from |
|---|---|--:|---|---|--:|--:|--:|---|
| Radish | cabbage | 1.2 | 4 tiles | 1 L | 3 | 2 | 4 | your sack |
| Peas | bean | 3.4 | 3 tiles | 1 L | gives 8 | 4 | 4 | your sack |
| Cabbage | cabbage | 1.8 | 3 tiles | 2 L | 12 | 4 | 9 | boat |
| Barley | grain | 8 | 3 tiles | 1 L | 8 | 4 | 4 | your sack |
| Wheat | grain | 6 | 3 tiles | 1 L | 10 | 5 | 5 | boat |
| Carrot | carrot | 1 | 4 tiles | 1 L | 5 | 3 | 9 | boat |
| Onion | onion | 1.2 | 4 tiles | 1 L | 6 | 4 | 6 | wild, Pine shore |
| Potato | tomato | 1.7 | 3 tiles | 2 L | 8 | 4 | 13 | boat |
| Pumpkin | pumpkin | no figure | 4 tiles to be safe | 3 L | 8 | 4 | 11 | boat |
| Tomato | tomato | 2.5 | 3 tiles | 3 L | 9 | 4 | 12 | boat |
| Soybean | bean | 5 | 3 tiles | 2 L | gives 10 | 7 | 6 | wild, West Meadow |
| Rice | grain | 3 | 3 tiles | 5 L | 9 | 4 | 5 | boat |
| Sweet potato | sweet potato | 1.5 | 4 tiles | 1 L | 4 | 3 | 12 | boat |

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
| Main river | Too deep to wade | Bridge | Walk around the spring, 93 min |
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
| 10 | Water, weed and collect more wood | The radishes sown on day 2 are ready about day 16 |

## 15. What I checked, and what I did not

**Checked by the computer**

- Starting with bare hands, all 164 things in the lists can be made. There is no dead end.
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

**Still to draw:** tall furnace, forge, bridge, boardwalk, cart, pump, water wheel, glasshouse. Boar. The bronze and iron tools. Snow and the other seasons.

**What you can do in the game now**

- **Gather:** live duck, duck egg, goat milk, dung, stick, nettle stalks, willow rods, river water, cobble, driftwood, sea shell, sand, sea water, pine log, pine resin, fish, reeds, clay, bamboo, oak log, thick chestnut log, vine, mixed log, clams, chestnut, barley grain, radish, dry peas, onion, green ore, cedar log.
- **Parts:** nettle cord, stone axe head, rope, clay pot, bamboo bottle, dry log, salt, charcoal, mud brick, crucible, copper bar, ladder, split plank.
- **Tools:** stone knife, stone axe, basket, fish spear, straw cape, digging stick, wooden shovel, shoulder pole, drag frame, stone hoe, hand quern, bamboo bellows, copper axe, copper wedge, copper chisel.
- **Home:** campfire, hut, drying rack, salt pan, storage hut, raised storehouse, clay bread oven, charcoal mound, kiln, bowl furnace, cabin: stone base, cabin: log walls, cabin: roof, cabin: fireplace and chimney, hut extension, storage hut extension, storehouse extension, cabin extension.
- **Room:** reed mat, raised bamboo bed, plank bed with rope, plank table and bench, plank chest, storage side room, cabin side room, log stool, reed rug, bamboo shelf, reed screen, pot of twigs.
- **Food:** roast clams, roast fish, clean water, dried fish, smoked fish, fish trap, flour, roast chestnut, bread, roast egg.
- **Field:** house plot, small plot, garden bed, compost, compost heap, duck trap, duck pen, goat pen.
- **Four bars:** food, water, rest and warmth. A full food bar is 3,600 kcal and a full water bar is 4 litres, which is one hard day of work. The table below shows how fast they fall.
- **What keeps you full.** After a meal the food bar falls slower for a while. Protein and fibre do that, so a roast fish holds hunger off for about 6 hours and an onion for about 1. Your stomach works through 20 g of the two in an hour and holds 160 g, which is 8 hours. With 80 g or more in it the bar falls a third slower, with less the effect fades. The pale line on a bar shows how much is left. A stew keeps you as full as what went into it. Simplified: a real body covers the difference from its reserves, and the game does not count those.
- **What holds thirst off.** Plain water quenches and runs through you. Potassium and sodium keep water in the body, so after goat milk or stew the water bar falls slower for about 4 hours, after a radish for 3 and an onion for 2. The effect is a third at most and 6 hours at most. Salty clams and dry, salted fish give nothing.
- **What keeps you rested.** Each hour of sleep makes you tire slower later: 20 minutes of it on the ground, 40 on a reed mat, 65 in a bamboo bed, 90 in a plank bed, and 3 more for each point of the home score. The effect is a third at most and 14 hours at most. If you sleep while warmth, food or water is under 30, it gives nothing.
- **Low bars cost time.** Below 30 each one makes work take 20% longer, below 10 it is 50%, and never more than double. Your feet are never slowed. At 0 you faint: five hours are gone, you wake at home, and what you carried lies where you fell. Tools stay with you.
- **Warmth** follows what the air feels like: the day's mean, 4 °C warmer at 15:00 and 4 °C colder at 3:00, plus fire, hut and clothes. You are comfortable in 18 °C asleep, 12 °C at light work and 2 °C at heavy work, because work makes heat.
- **Fire** burns 1.33 kg of dry wood an hour. A stick lasts 45 minutes, a piece of driftwood 7.5 hours. Freshly cut logs are wet and do not burn. Cooking takes its sticks from the fire.
- **Low water** uncovers clams under the sand and leaves fish in the rock pools of Shell Beach. The game tells you the next low water.
- **Raw river water** quenches your thirst and costs a little food, because your stomach has to fight the germs. Near the mouth the river is salty.
- **Building.** You choose the place, the drawing shows where it will stand, and big buildings can be filled bit by bit. Making things uses what lies in piles within a few steps, so you need not carry everything at once. A pile looks like what it holds, in three sizes: one, a few, a lot.
- **Sleep** in the hut, or on the ground by a fire. Eight hours pass in about 4 seconds. Cold, thirst or hunger can wake you.
- **Freshness.** Food ages the way fish does: at T degrees it goes (1 + T/10)² times as fast as on ice. The bag and every store say how long a thing still keeps. Salt, smoke and drying change days into weeks or months. The raised storehouse is dark and airy, and food in it ages 30% slower.
- **Storage hut.** Room for 600 kg of wood, stone, reeds and other materials, no food. It stands on the ground, so no post has to carry the load. You see through the open front what lies in it. Press E on it: one picture for each material, with how many there are. Pick one and a second window asks how many to take. It can also bring in the piles that lie in its range, 3 minutes a load, and more from further away.
- **Water.** A clay pot holds 5 litres and a bamboo bottle one. Boiled water costs you no food.
- **Digging.** With a digging stick you take clay from the Clay Bank and sand from the beach, wherever you stand on it.
- **Wet ground.** Rain darkens the earth and fills its hollows. Sand, ash and lava drain and keep no puddles. Puddles shrink over the next hours, and still water mirrors houses, trees, people and fire. Feet leave prints on wet earth, and fainter ones on wet grass. None of this slows you down.
- **Sun and firelight.** The sun takes its real path for 35 degrees north: long shadows in the morning and evening, short ones at noon, longer in winter. Under rain clouds there are none and the colours turn duller. At night trees, houses and people stand in the way of the firelight and throw shadows.
- **Fire and smoke.** Flames are drawn in twelve pictures that run on without a jump. A low fire burns smaller. Smoke leaves in puffs, swells, and bends with a wind that slowly changes. Only what burns has flames or smoke.
- **Sound.** Every step is made anew, by foot and by ground: earth, sand, rock, wet ground and the wooden floor of the cabin. Two steps in a row are never alike. The slider stands on the title page and in Help, N is off and on, and the setting is kept.
- **Around the house** you see what you own: firewood by weight (from 1, 25 and 70 kg), an onion string from three onions, a basket with the food you have most of, the old axe in the chopping block once you have a copper one, and moss after 20 and 45 days. Stores near the house count, and a storage hut whose range touches it. Only the house you live in shows this. Nothing stands in the way.
- **Cold nights.** With only a hut, the fire outside carries you through. Before bed the note asks for enough wood to last until morning, and by day in winter for the straw cape.
- **Waiting work.** Pots dry for a day before the embers bake them. Fish and logs hang on the rack, sea water stands in the salt pan. It goes on while you do something else, and it asks nothing of you.
- **Stew** takes any food. The bowls together hold exactly what went into the pot, so cooking adds nothing for free. It does give water and warmth, and it saves you carrying.
- **Rain** falls on 7, 7, 8 and 10 days of spring, summer, autumn and winter, dealt out like cards, so every season gets its share. It puts out open fires and makes you wet, and wet feels 6 °C colder. A straw cape or a roof keeps you dry.
- **Edges.** A stone axe is blunt after 5 trees. Then chopping takes half as long again until you grind it on a cobble for 10 minutes.
- **Loads.** Hands 20 kg, a basket 35 kg, a shoulder pole 50 kg, a drag frame 80 kg. One log can be dragged on top of that.
- **The fish trap** stands in the river near its mouth. Four fish a night swim in, and it holds eight. A full day's work takes about four fish, so set two traps, or eat other things as well.
- **The note teaches this.** After the first night its goals go on: two traps, a bottle, a hoe and a garden bed. When you are hungry, thirsty, cold or tired, it names the quickest step that helps. It also tells you to roast fish while it is dry, because rain puts out an open fire.
- **Your sack.** You landed with seed for four beds each of radish, peas and barley. Every harvest gives seed for two more beds. Onions start from the wild ones behind Shell Beach: each one you dig gives seed for one bed.
- **Beds.** With a stone hoe you dig beds of one tile, about 10 square metres, in an hour each. They need real soil, three tiles away from the sea and off the paths. Beds that touch grow into one field.
- **Growing** follows chapter 11 exactly. The bed says in how many days its crop will be ripe, and it will not let you sow what the weather would kill.
- **Water.** Pour from pots or bottles: one litre a day for each bed, and the loam holds three days' worth. Rain does it for you. A dry bed does not die, it stands still.
- **Harvest from one bed:** barley 3 kg, dry peas 2 kg, radish 12 kg, onions 15 kg. If the soil lacks something you get less, in step with what is shortest.
- **Compost.** Two bags of reeds and four litres of water rot for 14 days into two loads. One load gives a bed 12 nitrogen, 6 phosphorus and 12 potassium.
- **Bread.** A hand quern turns 1.05 kg of barley into 1 kg of flour in 40 minutes. The clay oven bakes six loaves from 3 kg of flour. A loaf fills almost half the food bar.
- **Chestnuts** fall in autumn, 2 kg from each big tree, once a year. Roast them in the embers.
- **Kindling.** A dry log splits into six sticks with the stone axe, so fires do not depend on what lies in the wood.
- **Charcoal.** Eight dry logs under reeds and earth char for two days into five loads. Wood burns at about 900 °C in the open, and copper melts at 1,085 °C, so you need charcoal and moving air.
- **Kiln and furnace.** Forty mud bricks make a kiln that fires crucibles. The clay furnace needs a day to dry. Two bamboo bellows bring the air.
- **Green stone** lies in the open in front of the Green Stone Mine: six blocks, two pieces each, back after 28 days. That is the whole first level for now. You cannot go into the mine yet.
- **Copper tools.** The axe fells a pine in 22 minutes, where stone takes 36. It also fells big chestnuts, one beam of 40 kg each, and cedars, ten logs each. It is sharp for 8 trees. The chisel cuts the notches of the walls. The wedge splits logs into planks.
- **Planks.** Pine needs the copper wedge. Cedar splits so easily that wooden wedges do it too, in 25 minutes and not 8.
- **The log cabin** goes up in four parts, and you see each one grow: the stone base (4 h), sixty notched pine logs (20 h), three chestnut beams with rafters and thatch (12 h), and the fireplace with its chimney (8 h, then two days to dry). You can stop at any time. What is done stays done.
- **Inside.** Walk through the door and the roof lifts away. The house is 6 °C warmer than the air, and a fire in the hearth adds 8 more. The hearth cooks like the campfire, and rain cannot put it out.
- **Bed, table and chest** come from split planks. The bed gives 13 rest an hour. The chest holds 80 kg. At the table you eat what is in your bag, in the chest or in piles near by.
- **Home score.** A table, a chest or shelf, a rug, a pot of twigs, the fireplace and a burning fire count one point each. Every point adds 0.35 rest an hour, so a full house with a plank bed gives 15.1, a mat in a bare hut 9 and bare ground 6.
- **Ducks.** Set a duck trap at the edge of the pool on Reed Marsh and bait it with a clam or some grain. One duck a night. You carry it home and put it in the duck pen, which holds six. Eight live on the marsh, and two always stay there.
- **Eggs** follow the light. Ducks lay while the days are longer than the nights, day 9 to about day 60, and most near midsummer: about three and a half eggs a day from six ducks. None in winter.
- **Goats** live on White Cape. Bring a rope and two vines, stand near one and hold them out for 20 minutes. It comes, you slip the rope on, and it walks home behind you. The goat pen holds three. Two always stay wild.
- **Milk.** Each goat gives 0.6 litres a day in spring and early summer, less towards autumn, and none in winter. You need an empty pot or bottle. A litre gives 19 food and 22 water, and it turns sour within two days. If you do not come, the udder holds two days of milk and no more.
- **Food and water.** Goats eat 3 kg of vines, nettles or willow a day each. Reeds count half. Ducks need 100 kcal a day each, which is less than a clam. The rack, the dish and the troughs hold enough for several days, and rain fills the troughs, because the roof drains into them.
- **If you forget them** they give nothing. After three days without food or water one breaks out and goes back to the wild. None of them dies.
- **Dung.** Muck out the pens. Four kilos of dung with one bag of reeds make the same two loads of compost in half the time, because dung has the nitrogen that reeds lack.
- **At night** the ducks sleep in their house and the goats lie down.
- **Walk in.** The hut and the storage hut have a door and a floor now, like the cabin. The roof lifts when you go in and closes when you leave. Both keep the rain off.
- **Furniture** goes where you want it, in any hut or house: C, Room. You see the piece before you put it down, R turns it, and the game says why a place will not do. Press E on a piece to move it, turn it or take it apart. Taking apart gives everything back.
- **You cannot lock yourself in.** Every piece must stay within reach from the door, and none may stand in the doorway or against the fire.
- **What there is:** reed mat, bamboo bed, plank bed, table with bench, chest (80 kg), bamboo shelf (40 kg), stool, rug, reed screen and a pot of twigs.
- **Home score in the hut:** table, chest or shelf, rug and twigs, one point each.
- **The storage hut inside.** Each material lies in its own heap. Press E on a heap to take some or to put it somewhere else.
- **Longer buildings.** Hut, storage hut, raised storehouse and cabin can each grow by two bays. Press E on the building and choose "Make it longer". A bay adds 1.7 paces, or 2 to the cabin. You choose the back or the front, but the cabin has its chimney behind it and grows only at the door. You can go on using the building while you work.
- **Why a bay costs less** than the first ones: the end wall moves out and is used again, so a bay needs only posts or side logs, rafters and thatch.
- **Side rooms.** Storage hut and cabin can each get a low room on the left and on the right, under a roof of its own that starts below the big one. Press E on the building and choose "Add a side room". An opening in the long wall leads into it, and you furnish it like any other room. The storage hut holds 320 kg more with each one, and its range stays the same. It needs level, free ground on that side. It moves, turns and comes down together with the building.
- **More room:** a bay adds 450 kg to the storage hut and 220 kg to the raised storehouse, which stands on two more posts for it.
- **The range of a storage hut** is 14 paces around it, and 3 more for each bay. While you stand in it, everything that lies or is stored in it counts as if you had it with you: for building, making things, cooking, feeding fires and eating. That goes for piles, storage huts, storehouses, chests and shelves, and for fires and other places to work. Nothing has to go through your bag. A sign at the top right says "In range". Click it, or use the hut's own list, to see the edge as a dashed line. While you choose a place for something, you see it anyway.
- **One press brings it in.** The hut fetches all piles that lie in its range, not only those beside it. Far piles take longer.
- **Moving.** Press E on a building and choose "Move, turn or remove". It can go up to 16 paces in one go, as long as you can walk there. What is in it comes along: furniture, stores, animals, even fish that still hang on the drying rack. It costs no material and a quarter of the first work, two hours at most.
- **Turning.** R gives a building a quarter turn while you place or move it. Its door then faces the lower left and not the lower right. The other two sides would hide the door behind the building.
- **Removing** gives back half of the materials. An odd one counts for you: of 3 cords you get 2. What was stored in it lies on the ground beside it, all of it. Furniture inside gives everything back. Animals go back to the wild. The game tells you all this before you say yes.
- **Not while it is hot.** Put the fire out first, let the kiln finish, and step outside.
- **What cannot be moved:** garden beds, because they are earth, and the fireplace without its cabin. Both can be removed.
- **Weight** counts for materials. Tools always stay with you and weigh nothing in the bag. What you cannot carry you put down, and it stays there.
- **Coming back.** Plants, stones and shells return after the days in Appendix A. Trees follow the rules in chapter 5: shoots, seed, or never. You cannot plant trees yet.
- **Clearing land.** Every tree can be felled. A wooden shovel, carved from one oak log in 90 minutes, digs out stumps, bushes and rocks. To clear a whole plot, mark it with pegs and cord (C, Home or Field), and press E on the cord. Chapter 5 has the numbers. Nothing returns there. Nothing grows back under a building either, and logs never land in one. When the building is gone, sticks, stones and plants need their usual days to return.

**How fast the bars fall and what fills them** (points of 100)

| An hour of | Food | Water | Rest |
|---|--:|--:|--:|
| Sleep | -2 | -2 | +6 to +13 |
| Standing or light work | -4 | -4 | -4 |
| Walking | -6 | -5 | -4 |
| Heavy work | -10 | -9 | -6 |


| Eat or drink | Food | Water | Keeps you full | Holds thirst off |
|---|--:|--:|--:|--:|
| Raw river water | -2 | 50 | - | - |
| Roast fish | +18 | +6 | 6 h | 1 h |
| Roast clams | +9 | +12 | 3 h | - |
| Roast chestnut | +34 | +4 | 2 h | 1 h |
| Dried fish | +17 | -4 | 6 h | - |
| Smoked fish | +17 | -2 | 6 h | - |
| Radish | +4 | +23 | 1 h | 3 h |
| Onion | +11 | +20 | 1 h | 2 h |
| Bread | +48 | +8 | 5 h | 27 min |
| Roast egg | +2 | +1 | 21 min | - |
| Goat milk | +19 | +22 | 2 h | 4 h |


**Order I suggest building in**

1. **Built, see `index.html`.** The island you can walk on: flat land, rivers, one volcano, tides, day and night, with trees and rocks to look at.
2. **Built.** The first night: bars, fire, hut, first food and sleep.
3. **Built.** Food that lasts: digging stick, rope, clay pots, clean water, stew, salt, drying, storehouse, fish trap, rain.
4. **Built.** Field and kitchen: beds, seeds, water, soil, compost, flour and bread.
5. **Built.** Charcoal, first mine level, copper tools and the log cabin with split-plank bed, table and chest.
6. **Built.** Ducks and goats: trap, pens, eggs, milk and dung.
7. **Built.** Rooms you walk into and furnish, longer buildings, and side rooms.
8. **Built.** The range of the storage hut, and moving, turning and removing buildings.
9. Boats, the bridge and the west.
10. Iron, animals from the trading boat, water power and glass.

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

| Thing | Place | Each time | Work | Needs | Comes back |
|---|---|---|---|---|---|
| Live duck | Reed Marsh | 1 (1.1 kg) | 5 min | duck trap | 1 day |
| Duck egg | Home Bay | 2 (0.1 kg) | 1 min | duck pen | 1 day |
| Goat milk | Home Bay | 1.8 (1.8 kg) | 24 min | goat pen, clay pot | 1 day |
| Dung | Home Bay | 2 (2 kg) | 10 min | goat pen | 1 day |
| Stick | Home Bay | 1 (1 kg) | 1 min | bare hands | 3 days |
| Nettle stalks | Home Bay | 1 (1 kg) | 2 min | bare hands | 7 days |
| Willow rods | Home Bay | 1 (1 kg) | 2 min | stone knife | 14 days |
| River water | Home Bay | 10 (10 kg) | 1 min | bare hands | always |
| Cobble | Shell Beach | 1 (2 kg) | 1 min | bare hands | always |
| Driftwood | Shell Beach | 1 (10 kg) | 4 min | bare hands | 2 days |
| Sea shell | Shell Beach | 1 (1 kg) | 1 min | bare hands | 2 days |
| Sand | Shell Beach | 1 (5 kg) | 2 min | bare hands | always |
| Sea water | Shell Beach | 1 (10 kg) | 1 min | clay pot | always |
| Seaweed | Shell Beach | 1 (5 kg) | 3 min | bare hands | 3 days |
| Pine log | Shell Beach | 6 (60 kg) | 36 min | stone axe | 56 days |
| Pine resin | Shell Beach | 5 (1 kg) | 10 min | stone axe | 7 days |
| Fish | Home Bay | 4 (4 kg) | 5 min | fish trap | 1 day |
| Reeds | Reed Marsh | 1 (5 kg) | 4 min | stone knife | 14 days |
| Clay | Clay Bank | 1 (5 kg) | 5 min | digging stick | always |
| Bamboo | Bamboo Grove | 1 (2 kg) | 3 min | stone axe | 7 days |
| Oak log | Oak Wood | 5 (50 kg) | 45 min | stone axe | 42 days |
| Thick chestnut log | Oak Wood | 1 (40 kg) | 60 min | copper axe | 84 days |
| Vine | Vine Wood | 1 (2 kg) | 4 min | stone knife | 10 days |
| Mixed log | Oak Wood | 4 (40 kg) | 28 min | stone axe | 42 days |
| Limestone | Reef Rocks | 1 (5 kg) | 6 min | cobble, basket | always |
| Clams | Shell Beach | 1 (1 kg) | 8 min | bare hands | 2 days |
| Fish | Shell Beach | 1 (1 kg) | 25 min | fish spear | 1 day |
| Chestnut | Oak Wood | 2 (2 kg) | 8 min | bare hands | 112 days |
| Barley grain | Home Bay | 3 (3 kg) | 15 min | stone hoe | always |
| Radish | Home Bay | 12 (12 kg) | 20 min | stone hoe | always |
| Dry peas | Home Bay | 2 (2 kg) | 20 min | stone hoe | always |
| Onion | Home Bay | 15 (15 kg) | 20 min | stone hoe | always |
| Green ore | Green Stone Mine | 1 (5 kg) | 10 min | cobble, basket | never |
| Yellow ore | Green Stone Mine | 1 (5 kg) | 15 min | bronze pick, ladder, oil lamp, set of mine props | never |
| Black ore | Green Stone Mine | 1 (5 kg) | 20 min | bronze pick, ladder, oil lamp, set of mine props, mine pump, dry log | never |
| Mulberry bark | Mulberry Scrub | 1 (1 kg) | 4 min | stone knife | 14 days |
| Cedar log | Cedar Slopes | 10 (100 kg) | 40 min | copper axe | 84 days |
| Beech log | Beech Heights | 5 (50 kg) | 40 min | copper axe | 84 days |
| Tin stone | Tin Creek | 1 (1 kg) | 60 min | wooden bowl | always |
| Camellia seed | Camellia Coast | 1 (1 kg) | 6 min | bare hands | 112 days |
| White clay | White Clay Ground | 1 (5 kg) | 5 min | digging stick | always |
| White sand | White Sand Beach | 1 (5 kg) | 2 min | bare hands | always |
| Saltwort | Salt Flats | 1 (5 kg) | 6 min | stone knife | 28 days |
| Iron sand | Black Sand Beach | 1 (5 kg) | 8 min | wooden bowl | 2 days |
| Lava millstone | Glass Rock | 1 (60 kg) | 120 min | iron pick | never |

## Appendix B: everything you make

A part number means a thing lasts: 0.1 crucible means one crucible is good for ten melts.

| Makes | Amount | From | Where | Heat | Time | Tools and helpers |
|---|---|---|---|---|---|---|
| Stone knife | 1 (0.3 kg) | 1 cobble | by hand | - | 3 min | - |
| Nettle cord | 1 (0.1 kg) | 2 nettle stalks | by hand | - | 4 min | - |
| Stone axe head | 1 (1.2 kg) | 1 cobble | by hand | - | 40 min | - |
| Stone axe | 1 (2 kg) | 1 stone axe head, 1 stick, 2 nettle cords | by hand | - | 10 min | - |
| Campfire | 1 | 4 sticks, 6 cobbles, 1 nettle cord | by hand | - | 20 min | - |
| Digging stick | 1 (1 kg) | 2 sticks | campfire | 300 °C | 8 min | stone knife |
| Basket | 1 (1.5 kg) | 3 willow rods | by hand | - | 25 min | stone knife |
| Hut | 1 | 4 driftwood, 12 sticks, 8 reeds, 6 nettle cords | by hand | - | 120 min | stone knife |
| Rope | 1 (1 kg) | 2 vines | by hand | - | 12 min | - |
| Pine torch | 1 (0.8 kg) | 1 stick, 1 pine resin | by hand | - | 4 min | - |
| Garden bed | 1 |  | by hand | - | 60 min | stone hoe |
| Stone hoe | 1 (2 kg) | 1 cobble, 1 stick, 2 nettle cords | by hand | - | 20 min | stone knife |
| Wooden bowl | 1 (1 kg) | 1 oak log | campfire | 400 °C | 60 min | sea shell, stone axe |
| Fish trap | 1 (3 kg) | 2 bamboo, 1 vine | by hand | - | 30 min | stone knife |
| Drying rack | 1 | 6 bamboo, 6 nettle cords | by hand | - | 30 min | - |
| Dry log | 5 (32.5 kg) | 5 oak logs | drying rack | - | 5 min, then 144 h | - |
| Dry log | 5 (32.5 kg) | 5 pine logs | drying rack | - | 5 min, then 144 h | - |
| Dry log | 5 (32.5 kg) | 5 mixed logs | drying rack | - | 5 min, then 144 h | - |
| Wooden shovel | 1 (2.5 kg) | 1 oak log | by hand | - | 90 min | stone axe, stone knife |
| Small plot | 1 | 4 sticks, 2 nettle cords | by hand | - | 5 min | wooden shovel |
| House plot | 1 | 4 sticks, 2 nettle cords | by hand | - | 10 min | wooden shovel |
| Clay pot | 3 (4.5 kg) | 1 clay, 0.2 sand, 8 sticks | campfire | 750 °C | 45 min, then 36 h | - |
| Charcoal mound | 1 | 4 reeds | by hand | - | 90 min | digging stick |
| Charcoal | 5 (10 kg) | 8 dry logs | charcoal mound | 450 °C | 40 min, then 48 h | - |
| Mud brick | 2 (5 kg) | 1 clay, 0.1 reeds | by hand | - | 6 min, then 48 h | - |
| Kiln | 1 | 40 mud bricks, 20 cobbles, 6 clay | by hand | - | 180 min, then 48 h | - |
| Fired brick | 10 (22 kg) | 10 mud bricks, 4 dry logs | kiln | 950 °C | 20 min, then 24 h | - |
| Quicklime | 14 (14 kg) | 5 limestone, 8 dry logs | kiln | 900 °C | 30 min, then 24 h | - |
| Quicklime | 2 (2 kg) | 4 sea shells, 1.5 dry logs | kiln | 900 °C | 10 min, then 24 h | - |
| Mortar | 1 (5 kg) | 1 quicklime, 0.7 sand, 1 river water | by hand | - | 8 min | - |
| Crucible | 2 (2 kg) | 0.4 clay, 0.2 sand, 0.5 dry log | kiln | 1000 °C | 25 min, then 24 h | - |
| Bamboo bellows | 1 (6 kg) | 4 bamboo, 1 rope, 2 pine resin, 4 nettle cords | by hand | - | 60 min | stone knife |
| Ladder | 1 (10 kg) | 5 bamboo, 2 ropes | by hand | - | 30 min | - |
| Salt pan | 1 | 12 clay, 10 cobbles | by hand | - | 120 min, then 48 h | digging stick |
| Salt | 3 (0.3 kg) | 1 sea water | salt pan | - | 2 min, then 72 h | - |
| Bowl furnace | 1 | 6 clay, 12 cobbles | by hand | - | 60 min, then 24 h | - |
| Copper bar | 1 (1 kg) | 1 green ore, 2 charcoal, 0.1 crucible | bowl furnace | 1200 °C | 25 min, then 2 h | bamboo bellows |
| Copper bar | 1 (1 kg) | 1 roasted ore, 2 charcoal, 0.1 crucible | bowl furnace | 1200 °C | 25 min, then 2 h | bamboo bellows |
| Roasted ore | 1 (4 kg) | 1 yellow ore, 1 dry log | by hand | 650 °C | 10 min, then 48 h | - |
| Copper axe | 1 (2 kg) | 1.5 copper bars, 1 stick, 2 nettle cords, 1 charcoal | bowl furnace | 1085 °C | 40 min | bamboo bellows |
| Copper wedge | 1 (1 kg) | 1 copper bar, 0.5 charcoal | bowl furnace | 1085 °C | 20 min | bamboo bellows |
| Copper chisel | 1 (0.5 kg) | 0.5 copper bar, 0.5 charcoal | bowl furnace | 1085 °C | 20 min | bamboo bellows |
| Split plank | 1 (5 kg) | 1 pine log | by hand | - | 15 min | copper wedge |
| Split plank | 1 (5 kg) | 1 cedar log | by hand | - | 8 min | copper wedge |
| Split plank | 1 (5 kg) | 1 cedar log | by hand | - | 25 min | stone axe |
| Pitch | 1 (1 kg) | 6 pine resin | campfire | 180 °C | 10 min, then 2 h | clay pot |
| Boardwalk | 1 | 16 split planks, 12 bamboo, 2 ropes | by hand | - | 120 min | - |
| Dock | 1 | 8 thick chestnut logs, 20 split planks, 6 ropes, 4 pitch | by hand | - | 360 min | copper chisel |
| Bridge | 1 | 6 thick chestnut logs, 16 split planks, 8 ropes, 40 cobbles | by hand | - | 360 min | copper chisel |
| Tin bar | 1 (1 kg) | 2 tin stone, 1.5 charcoal, 0.1 crucible | bowl furnace | 1150 °C | 20 min, then 2 h | bamboo bellows |
| Bronze bar | 10 (10 kg) | 9 copper bars, 1 tin bar, 3 charcoal, 1 crucible | bowl furnace | 1050 °C | 30 min, then 2 h | bamboo bellows |
| Bronze axe | 1 (2 kg) | 1.5 bronze bars, 1 stick, 2 nettle cords, 1 charcoal | bowl furnace | 1000 °C | 40 min | bamboo bellows |
| Bronze pick | 1 (2.5 kg) | 2 bronze bars, 1 stick, 1 charcoal | bowl furnace | 1000 °C | 40 min | bamboo bellows |
| Bronze saw | 1 (1 kg) | 1 bronze bar, 1 stick, 1 charcoal | bowl furnace | 1000 °C | 60 min | bamboo bellows |
| Bronze sickle | 1 (1 kg) | 1 bronze bar, 1 stick, 0.5 charcoal | bowl furnace | 1000 °C | 30 min | bamboo bellows |
| Bronze spade | 1 (2 kg) | 1.5 bronze bars, 1 stick, 1 charcoal | bowl furnace | 1000 °C | 30 min | bamboo bellows |
| Sawn plank | 2 (7 kg) | 1 cedar log | by hand | - | 12 min | bronze saw |
| Sawn plank | 2 (7 kg) | 1 pine log | by hand | - | 14 min | bronze saw |
| Barrel | 1 (8 kg) | 3 sawn planks, 1 bamboo | by hand | - | 60 min | bronze saw |
| Handcart | 1 | 8 sawn planks, 2 beech logs, 2 oak logs, 1 bronze bar, 1 rope | by hand | - | 240 min | bronze saw, campfire |
| Set of mine props | 1 | 12 oak logs | by hand | - | 90 min | bronze axe |
| Mine pump | 1 | 16 bamboo, 10 sawn planks, 4 ropes, 3 pitch, 2 barrels | by hand | - | 240 min | bronze saw |
| Lamp oil | 1 (0.3 kg) | 4 fish | campfire | 100 °C | 20 min, then 2 h | clay pot |
| Lamp oil | 1 (0.3 kg) | 1 camellia seed | by hand | - | 15 min | cobble |
| Oil lamp | 1 (1.5 kg) | 1 clay pot, 2 lamp oil, 1 nettle cord | by hand | - | 5 min | - |
| Bark cloth | 1 (0.5 kg) | 2 mulberry bark | by hand | - | 30 min, then 12 h | clay pot |
| Big bellows | 1 | 12 sawn planks, 4 bark cloth, 2 pitch, 2 ropes | by hand | - | 180 min | bronze saw |
| Tall furnace | 1 | 80 fired bricks, 12 clay, 4 mortar | by hand | - | 300 min, then 72 h | - |
| Raw iron bloom | 1 (3 kg) | 2 iron sand, 6 charcoal | tall furnace | 1200 °C | 60 min, then 12 h | big bellows |
| Raw iron bloom | 1 (3 kg) | 2 black ore, 6 charcoal | tall furnace | 1200 °C | 60 min, then 12 h | big bellows |
| Forge | 1 | 30 fired bricks, 4 mortar, 10 cobbles | by hand | - | 120 min, then 24 h | - |
| Iron bar | 2 (2 kg) | 1 raw iron bloom, 1.5 charcoal | forge | 1250 °C | 40 min | bamboo bellows |
| Iron axe | 1 (2 kg) | 1.5 iron bars, 1 stick, 1 charcoal | forge | 1100 °C | 40 min | bamboo bellows |
| Iron pick | 1 (2.5 kg) | 2 iron bars, 1 stick, 1 charcoal | forge | 1100 °C | 40 min | bamboo bellows |
| Iron saw | 1 (2 kg) | 2 iron bars, 1 stick, 1 charcoal | forge | 1100 °C | 70 min | bamboo bellows |
| Plough | 1 (20 kg) | 4 iron bars, 2 oak logs, 1 rope, 2 charcoal | forge | 1100 °C | 120 min | bamboo bellows |
| Bag of iron nails | 1 (1 kg) | 1 iron bar, 0.5 charcoal | forge | 1100 °C | 30 min | bamboo bellows |
| Water wheel | 1 | 40 sawn planks, 4 thick chestnut logs, 6 iron bars, 6 pitch, 2 bags of iron nails | by hand | - | 600 min | iron saw |
| Mill | 1 | 2 lava millstones, 4 thick chestnut logs, 20 sawn planks, 60 fired bricks, 10 mortar, 2 bags of iron nails | by hand | - | 600 min | water wheel |
| Saltwort ash | 1 (1 kg) | 1 saltwort | campfire | 650 °C | 10 min, then 24 h | - |
| Glass furnace | 1 | 30 white clay, 60 fired bricks, 6 mortar | by hand | - | 360 min, then 72 h | kiln |
| Glass | 6 (6 kg) | 1 white sand, 5 saltwort ash, 6 charcoal | glass furnace | 1200 °C | 40 min, then 12 h | big bellows |
| Glasshouse | 1 | 40 glass, 24 sawn planks, 2 bags of iron nails, 40 fired bricks, 8 mortar | by hand | - | 480 min | iron saw |
| Sailing boat | 1 | 80 sawn planks, 6 thick chestnut logs, 8 bags of iron nails, 16 pitch, 24 bark cloth, 12 ropes | by hand | - | 1200 min | iron saw, dock |
| Fish spear | 1 (1.5 kg) | 2 sticks, 1 nettle cord | campfire | 300 °C | 20 min | stone knife |
| Reed mat | 1 (3 kg) | 1 reeds, 2 nettle cords | by hand | - | 30 min | stone knife |
| Straw cape | 1 (3 kg) | 1 reeds, 4 nettle cords | by hand | - | 60 min | stone knife |
| Roast fish | 1 (0.6 kg) | 1 fish, 0.5 stick | campfire | 150 °C | 15 min | - |
| Roast clams | 1 (1.6 kg) | 2 clams, 0.5 stick | campfire | 150 °C | 10 min | - |
| Roast chestnut | 1 (0.9 kg) | 1 chestnut, 0.5 stick | campfire | 150 °C | 15 min | - |
| Bamboo bottle | 2 (0.8 kg) | 1 bamboo | by hand | - | 10 min | stone axe |
| Shoulder pole | 1 (2.5 kg) | 1 bamboo, 1 rope | by hand | - | 20 min | stone knife |
| Drag frame | 1 (8 kg) | 4 bamboo, 2 ropes | by hand | - | 40 min | stone axe |
| Raised bamboo bed | 1 | 8 bamboo, 8 nettle cords, 1 reeds | by hand | - | 60 min | stone axe |
| Storage hut | 1 | 8 mixed logs, 6 bamboo, 8 reeds, 6 nettle cords | by hand | - | 180 min | stone axe |
| Raised storehouse | 1 | 12 pine logs, 20 bamboo, 10 reeds, 3 ropes | by hand | - | 300 min | stone axe |
| Clean water | 4 (4 kg) | 4 river water, 1 stick | campfire | 100 °C | 3 min, then 0.5 h | clay pot |
| Dried fish | 4 (1 kg) | 4 fish, 4 salt | drying rack | - | 20 min, then 72 h | stone knife |
| Smoked fish | 4 (1.6 kg) | 4 fish, 4 salt, 4 sticks | drying rack | 80 °C | 20 min, then 4 h | stone knife |
| Compost heap | 1 | 8 sticks, 2 nettle cords | by hand | - | 30 min | - |
| Compost | 2 (8 kg) | 2 reeds, 4 river water | compost heap | - | 20 min, then 336 h | - |
| Compost | 2 (8 kg) | 1 reeds, 4 dung, 2 river water | compost heap | - | 20 min, then 168 h | - |
| Duck trap | 1 | 4 willow rods, 2 nettle cords, 2 sticks | by hand | - | 45 min | stone knife |
| Duck pen | 1 | 6 willow rods, 8 bamboo, 10 sticks, 2 mixed logs, 2 reeds, 4 nettle cords | by hand | - | 300 min | stone axe |
| Goat pen | 1 | 8 pine logs, 2 mixed logs, 3 willow rods, 5 reeds, 3 ropes | by hand | - | 480 min | stone axe |
| Roast egg | 3 (0.2 kg) | 3 duck egg, 1 stick | campfire | 100 °C | 10 min | - |
| Hand quern | 1 (8 kg) | 6 cobbles | by hand | - | 150 min | - |
| Flour | 1 (1 kg) | 1.1 barley grain | by hand | - | 40 min | hand quern |
| Clay bread oven | 1 | 12 clay, 20 cobbles, 4 sand, 1 reeds | by hand | - | 150 min, then 72 h | digging stick |
| Bread | 6 (4.2 kg) | 3 flour, 2 river water, 6 sticks | clay bread oven | 230 °C | 40 min, then 2 h | - |
| Sand filter | 1 | 1 clay pot, 3 sand, 3 cobbles, 1 bamboo | by hand | - | 40 min, then 168 h | - |
| Bamboo raft | 1 | 32 bamboo, 6 ropes | by hand | - | 150 min | stone axe |
| Cabin: stone base | 1 | 60 cobbles, 6 clay | by hand | - | 240 min | - |
| Cabin: log walls | 1 | 60 pine logs, 10 clay, 3 reeds | by hand | - | 1200 min | cabin: stone base, copper axe, copper chisel |
| Cabin: roof | 1 | 3 thick chestnut logs, 16 pine logs, 40 reeds, 6 ropes | by hand | - | 720 min | cabin: log walls, ladder, copper axe |
| Cabin: fireplace and chimney | 1 | 50 cobbles, 14 clay | by hand | - | 480 min, then 48 h | cabin: log walls |
| Plank bed with rope | 1 | 6 split planks, 3 ropes, 2 reeds | by hand | - | 150 min | copper wedge, copper axe |
| Plank chest | 1 | 5 split planks, 1 rope | by hand | - | 90 min | copper wedge, copper axe |
| Plank table and bench | 1 | 6 split planks, 1 oak log | by hand | - | 120 min | copper wedge, copper axe |
| Hut extension | 1 | 2 driftwood, 8 sticks, 6 reeds, 4 nettle cords | by hand | - | 80 min | hut, stone knife |
| Storage hut extension | 1 | 5 mixed logs, 4 bamboo, 6 reeds, 4 nettle cords | by hand | - | 130 min | storage hut, stone axe |
| Storehouse extension | 1 | 8 pine logs, 12 bamboo, 7 reeds, 2 ropes | by hand | - | 210 min | raised storehouse, stone axe |
| Cabin extension | 1 | 16 cobbles, 6 clay, 24 pine logs, 2 thick chestnut logs, 20 reeds, 3 ropes | by hand | - | 720 min | cabin: roof, copper chisel |
| Storage side room | 1 | 4 mixed logs, 3 bamboo, 5 reeds, 4 nettle cords | by hand | - | 110 min | storage hut, stone axe |
| Cabin side room | 1 | 30 cobbles, 6 clay, 20 pine logs, 1 thick chestnut log, 14 reeds, 2 ropes | by hand | - | 600 min | cabin: roof, copper chisel |
| Log stool | 1 | 1 mixed log | by hand | - | 20 min | stone axe |
| Reed rug | 1 | 2 reeds, 3 nettle cords | by hand | - | 60 min | stone knife |
| Bamboo shelf | 1 | 4 bamboo, 4 nettle cords | by hand | - | 45 min | stone axe |
| Reed screen | 1 | 2 bamboo, 1 reeds, 3 nettle cords | by hand | - | 40 min | stone axe |
| Pot of twigs | 1 | 1 clay pot, 2 willow rods | by hand | - | 5 min | stone knife |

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
