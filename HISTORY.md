# History

Everything here happened on 30 December 2026. Times are local.

## 1. Measuring the reference (00:43 to 00:53)

The user attached a cottage picture and asked for a game whose screenshots could pass as the same artist's work. Earlier attempts had come out "boxy and generic", so the order was: measure, draw real sprites, compare, and only then write gameplay.

- The picture has no true pixel grid. It works as 237 x 355 art pixels, two image pixels each.
- Building edges run at 30 and 33 degrees, not the usual 2:1.
- Result: 84 colours, 153 listed items and the style bible.
- The user chose "Run the shop", all sprites newly drawn, and a 28 px character.

## 2. The house (00:57 to 01:54)

The first still scene was shown and the house took five more tries.

| The user said | What changed | Kept as |
|---|---|---|
| The house got squished | Gentler roofs, compared by slope and wall width instead of outer size | - |
| Roof looks Chinese, walls look like barn planks, too flat | Redrawn as a log cabin: round stacked logs, crossed corners, heavy beams, deep porch. The drawing page was added so the user could mark up the picture | `notes/round-1` |
| Doesn't make sense structurally | One wall from corner to corner, a beam on top, the gable resting on it | `notes/round-2` |
| Two beams should be one, with an attic behind | One attic-floor beam at one height all the way round | `notes/round-3` |
| The roof's end looks cut off | Both roof ends run past the wall and finish rounded | `notes/round-4` |

"Looks good now." Each lesson became a rule in `bible/style-bible.md`.

`picture.png` in a round folder is the version that was shown. `user_drawing.png` in rounds 1 to 3 is what the user drew on it, which led to the next version.

## 3. The full map (02:00 to 02:05)

The user asked for no dead space and ground that is "not one continouse green block". The island became a 640 x 400 map with 12 kinds of ground, a road, a stream and pond, fields and a forest running off every edge. Kept as `world/map.png` and `notes/round-5`.

## 4. The farming game (02:11 to 02:33)

"The scene looks good but doesnt make sense but it will do for now", and the game changed from running the shop to farming: chop wood, plant crops, care for animals, build with wood, drink and water with water.

- 314 new sprites: farmer, cow, sheep, hens, crops, buildings, tools, icons, menu frames.
- Some objects on the map moved, and everything got a use. The stall and its visitors stayed as the place to sell.
- Added without being asked for: hunger, day and night, rain, coins, goals, bread, honey and fruit.

Problems found while testing are listed under "What Claude got wrong".

The user played it: "perfect it looks great this is a great prototype".

## 5. Tidying the folder (13:20)

Every rebuild command was run again and the screenshots were retaken from the current game. Notes that still described earlier stages were corrected. New: this file, `game/HOW-IT-WORKS.md`, `world/farm.png` and the screenshot tool. The drawing page now shows the farm from the game instead of the earlier map, from the next time it is started (`notes/round-6`).

## 6. The island: design of the real game (13:32 to 13:49)

The user asked for a map "like in harvest moon but its on an island", with the base beside the shore and places to visit for essentials first, "for example a mine, or location where certain trees grow or vines". It "doesnt need to be an art just a document", extensive, "scientific and logic based". They also said the first game "is a style guide only and we will be doing the real game now".

- The island comes from rules. Claude set the outline, three kinds of rock, the mountains and the wind. Scripts then worked out valleys, rivers, rain, soil and plants, and chose the places.
- The base is Home Bay, a terrace at a river mouth. It scored best of the whole island on nine needs.
- 30 places, 103 things to gather or make, seven stages from bare hands to water power and glass.
- Checked by script: nothing is impossible to make, nothing weighs more than what went into it, every place can be reached, and the document, map and data file agree.
- Not checked: whether it is fun, and whether the amounts and distances feel right.
- Chosen by Claude, not by the user: no villagers at first, no dying, a 28-day season, no coal, all place names. The document lists the open questions.

## 7. The walkable island (30 December, 14:10 to 14:20, and 31 December, 00:43 to 01:06)

The user chose "Build the island. I make the walkable island in the prototype's style, no crafting yet", paused it when going out, and continued the next night.

- The whole island is one picture, 3,124 x 1,981 pixels at art size, painted from the same data as the document. Height is real: 16 steps of ground. You can climb one ledge at a time.
- About 1,970 trees, rocks and landmarks, placed by the plant and rock maps.
- Rivers stop you, streams slow you, and the sand bar to Shell Islet opens at low tide. Stay too long and the sea sends you ashore.
- Day, evening and night, a map with 30 places, walking to a place by itself, and saving.
- Tested with real key presses and clicks, and with 19 scripted checks. All 27 places that can be reached on foot on day 1 were walked to. One picture takes about 1 ms to draw.
- Not checked: sounds have not been listened to, it has not been tried on a real phone, and the user has not judged the look or the pace.

## 8. New lava slopes (31 December)

The user had GPT study Fire Mountain, then chose from Claude's options: "Use the mix. I reshape the lava slopes, make cliffs block, and keep other rock as it is."

- 29% of the land, all on the volcano, was reshaped: ramps, broken crags, walls up to 54 px high, and a clear ridge behind the summit. The idea comes from GPT's study; the code is new.
- Outside the volcano not one of 1.7 million height cells changed.
- What is drawn as a wall is now also what stops you. Walls up to 17 px can be hopped, both ways. Higher ones cannot.
- All 27 places can still be walked to: 1,876 minutes together against 1,877 in the document. 99.9% of open ground can be reached, and there is no spot to get stuck in.
- Every place was compared with the old island by eye, at noon. The summit and the mine were also seen at dusk and at night, and the summit at phone size.
- At Bird Cliffs you now arrive 2 tiles from the place's marker, where the player can be seen.
- Not checked: a real phone. The user has not judged the look.

## 9. A flat test (31 December)

The user: "i want to move away from this terreces type of terrain can we make averything flat only generate a test first from a specific part".

- `island/flat-test.html` holds one part, Home Bay up to the mine, with 18 of the 30 places. Every dry spot stands at the same height. The real island was not changed.
- The ground, plants and trails follow the same maps as before. Without ledges, the water needed an edge: rivers, streams and the pond now have the prototype's bank, with stones and plants along them.
- Stepping stones cross the river at First Bridge, in the test only. Without them a third of the part could not be reached.
- Checked: all 18 places can be walked to, no open ground is out of reach, seen by eye at noon, Home Bay also at dusk, at night and at phone size. The normal build still gives the same island.
- If the whole island goes flat, height can no longer explain the weather, the rivers and where trees grow. `island/ISLAND.md` builds on height, so those rules need a new reason.
- A first try had two trees standing in front of the crossing. Fixed.

## 10. Walking and seeing in the woods (31 December)

The user: "the slow down it is annoying when going on terrain and i cant see things when im going to the woods."

- **Before,** measured on 900 random walks in each version: 4.3 tiles a second on a meadow, 1.6 in a beech wood and 1.0 in a vine thicket. At spots next to trees, about 35% of the player showed.
- **One walking speed.** The feet now always move at the speed they had on a trail, on every kind of ground, 5.4 tiles a second. Hard ground costs more minutes on the game clock instead, so the walking times in the design document still hold (27 walks: 1,891 minutes against 1,877). The pause at a ledge is a third shorter.
- **See-through trees.** Trees in front of the player fade within a fifth of a second. The trunk stays solid and a thin line shows the crown. About 95% of the player shows on the island and 98% in the flat test. The mixed colours are always one of the 84, and drawing takes no longer.
- Both are in the island and in the flat test. Picture: `notes/woods-before-after.png`.
- First try: the fading crowns left a messy pattern of leaves on the ground, and the trunks faded too. Seen by looking at it three times enlarged, and redrawn.

## 11. The whole island flat (31 December)

The user picked, from Claude's options: "Flat, keep volcano. I flatten the whole island and leave only Fire Mountain high."

- Three quarters of the land is now one flat plain. In the game no spot outside the volcano is more than 2 px higher or lower than the one next to it, over 420,310 spots measured. The coast did not change. The volcano is still 905 m high.
- **New reasons.** Height used to decide where plants grow. Now the soil does: gravel lets water through, silt holds it. Rain starts to fall before the mountain. The volcano's broken lava drinks the rain, and it comes out as springs at its foot. `island/ISLAND.md` was rewritten to match.
- **Home.** The base score got a tenth need: ore you can reach without a bridge. Home Bay still comes out best, a few tiles from the old spot.
- **Places.** All 30 are still there. Most are closer: the copper mine is 21 minutes away instead of 37. Seven names that spoke of hills changed: Oak Wood, Bamboo Grove, Vine Wood, Ash Field, White Clay Ground, Windy Point, Wild Vines.
- The volcano was redrawn as lava tongues running downhill.
- Checked: 23 of 23 game checks, 27 of 27 walks (1,519 minutes against 1,554 in the document; 19 within 10%, the worst 25%), all open ground can be reached, no spot to get stuck in, one walking speed on all ground, 97% of the player shows in the woods, and 4,000 old saves start on good ground. All 30 places were looked at at noon, some at dusk, at night and at phone size.
- Not checked: a real phone. The river still cannot be crossed before the bridge, so the west means a walk around its spring.
- The island with terraces, its tools and the flat test are kept in `island/old/`. Picture: `notes/flat-island-before-after.png`.

## 12. Gathering and the first tools (31 December)

The user picked, from Claude's options: "Start gathering. I add picking up, chopping and first tools around Home Bay, nothing past that."

- **What you can do.** Pick up sticks, nettles, stones, shells and driftwood. Make cord, a knife, an axe head, an axe and a basket. Cut willow rods with the knife. Chop pine, oak and bamboo with the axe.
- **Numbers.** Weights, minutes, recipes and days come from `tools/island_rules.py` through the build. Claude added three: 10 kg in bare hands, shoots on an oak stump after 14 days, and a cobble back after one day.
- **The rule from the woods was kept.** Work costs time on the clock, not waiting: a pine is 36 minutes in the game and about 3 seconds for the player.
- **Trees fall away from you.** The logs lie along the line of the fall, never behind a bush and never against a trunk. The stump stays, and the tree comes back after its days.
- **New drawings:** 77, among them the farmer swinging the axe and kneeling, three kinds of nettle clump, osiers, stumps and piles of 1 to 6 logs.
- Checked: 12 of 12 new checks, 18 of 18 with real keys, clicks and taps at desktop and phone size, 23 of 23 island checks, 27 of 27 walks (1,520 minutes against 1,554). Every loose thing can be reached (369). 109 trees were felled, and all their logs could be taken. Looked at by day, at dusk and at night.
- Not checked: a real phone, and how the sounds sound.
- Left out on purpose: campfire, hut, digging stick, food, thirst and sleep. Pines come back by themselves until planting exists. Picture: `notes/gathering.png`.

## 13. Audit of The Long Noon (31 December)

The user brought two files from an earlier project, a design page and a tech tree called The Long Noon, and asked: audit everything, see if the mechanics can be merged, take no art, and keep every combination scientific.

- All 120 technologies and every rule were read and judged. The old design is sound as a system: no dead ends, and its own sums are right. Its materials are not: 20 of the 120 are wrong, for example glass without soda, iron heavier than its ore, or stew with more food in it than went in.
- Result: `island/LONG-NOON-AUDIT.md`. 26 we already have, 27 to take, 25 to correct and take, 18 later, 24 to leave out, mostly the time story and the electricity.
- 48 corrected recipes were written like our own and tested together with them. **Nothing is in the game or in `ISLAND.md` yet.** The user decides first.
- The audit also found nine gaps in our own rules, listed in its section 9. The biggest: nothing to eat on days 1 to 3, and no log cabin anywhere in the plan.

## 14. Building steps 1 to 4 of the audit, alone and overnight (31 December, from 4:40)

The user asked for steps 1 to 4 of the audit to be built without waiting for answers: "i let you do your thing. do the most what you need on your reccomended path always". Every choice made for them is written down here.

### Step 1: the first night

Built: four bars, campfire with real burning times, hut in thatch and driftwood, reed mat, straw cape, fish spear, clams, rock pools, raw water, cooking, sleep, fainting without dying, choosing a building place, building sites you fill bit by bit. Kept as `island/old/step1-first-night.html`.

Choices made for the user:

| Choice | Why |
|---|---|
| A day lasts 12 minutes while you stand. Walking keeps its quick pace on screen and costs the document's minutes, work costs its true minutes. A busy day passes in 2 to 4 real minutes | The user chose 12 minutes, and wants quick feet. Slowing the clock while walking would have made every distance in the document wrong |
| Fainting instead of dying: five hours lost, tools kept, load left where you fell | Hard enough to matter, and nothing is lost for good |
| A hut needs 6 cords, not 10 | Ten took a computer player a whole day to twist |
| A rock pool holds two fish | One fish a pool did not feed a person |
| More driftwood, cobbles and nettles near Home Bay, and pools and clams on Shell Beach | The near beach had 2 pieces of driftwood. The next ones lay across the river, 100 minutes away |
| Making things uses piles within a few steps | A hut weighs far more than you can carry |

### Step 2: food that lasts

Built: food that ages, rain, wet clothes, a digging stick for clay and sand, rope from vines, clay pots that dry before they bake, bamboo bottles, boiled water, stew, salt pan and salt, drying rack for fish and logs, smoked and dried fish, fish trap, raised storehouse, shoulder pole, drag frame, bamboo bed, an axe that goes blunt. Kept as `island/old/step2-food-that-lasts.html`.

Choices made for the user:

| Choice | Why |
|---|---|
| Twenty young pines stand behind Shell Beach, 6 to 12 minutes from home | The document always said pines grow there. The map had one. The storehouse and the cabin need about 20 trees |
| A shingle bank at the river mouth never runs out of stones | Later buildings need about 180 cobbles, and 16 lay near home |
| A felled pine leaves four dry sticks, an oak three | Loose sticks near home ran out in a week of fires. Dead lower branches really are dry |
| The fish trap catches four fish a night and holds eight, and you can set up to three | A day's work takes about five fish. Two a night left a computer player hungry |
| Rain falls on a fixed number of days a season, dealt out like cards | A season always gets its rain. Pure chance can skip it |
| River water has to be in a pot or bottle. It cannot lie in a pile | Water needs something to be in |
| Dried and smoked fish go on the rack and wait there, with two places per rack | You can plan your day round it |
| Salt pan with three places | One made a computer player wait six days for four bags of salt |
| Green copper stone and wild onions are already on the map but cannot be taken yet | They belong to steps 3 and 4 |

### Step 3: field and kitchen

Built: stone hoe, garden beds, radish, peas, barley and onions in four stages each, seed, watering, rain on beds, plant food in the soil, crop rotation, compost heap, hand quern, flour, clay oven, bread, chestnuts in autumn, kindling. Kept as `island/old/step3-field-and-kitchen.html`.

A computer player starting on day 4 dug six beds and baked its first bread on day 30. In a repeat with fainting counted it had bread on day 31 and fainted twice from hunger, on days 15 and 18.

Choices made for the user:

| Choice | Why |
|---|---|
| You land with seed for four beds each of radish, peas and barley. Old saves get it too | Without seed there is no field, and those three are the ones the document says are in your sack |
| One bed gives 3 kg barley, 2 kg peas, 12 kg radish or 15 kg onions | About what 10 square metres of hand-worked land gives (3, 2, 12 and 15 tonnes a hectare). This closes the audit's gap about harvest amounts |
| Every harvest gives seed for two more beds, and seed never spoils | Real farmers kept seed back. Counting grains by hand would be a chore |
| A dry bed stands still and does not die | You may go away for a few days |
| Watering does up to six beds in one go | Pouring bed by bed is dull |
| The list shows what will not ripen and does not let you sow it | You can plan, and never lose seed to a rule you could not know |
| The hoe tool stays in hand: after one bed you can place the next at once | A field is many beds |

### Step 4: charcoal, copper and the log cabin

Built: charcoal mound, mud bricks, kiln, crucible, bamboo bellows, clay furnace, copper, copper axe, wedge and chisel, planks, chestnut beams and cedar logs, ladder, the log cabin in four parts with a room you walk into, plank bed, table with bench, chest, home score. Kept as `island/old/step4-log-cabin.html`.

A computer player starting on day 20 with a hut and simple tools had its first copper on day 45, the copper axe on day 54, the finished house on day 64 and all furniture on day 68. That was 54 real minutes of play. It fainted three times while building the house, twice from tiredness and once from hunger: it had run out of firewood and kept felling oaks to cook its fish, past both warnings. Much of the time it waited for logs to dry, which a person would spend in the field.

Choices made for the user:

| Choice | Why |
|---|---|
| Round logs that cross at the corners, on a ring of field stones, under thick straight thatch on three beams whose ends show | The user's corrections to the first house: beefy, real depth, nothing upswept, every roof edge resting on something |
| The roof lifts when you walk in. No separate indoor screen | You see house and island as one place, and nothing blocks the view |
| Bed, table, chest and fireplace have fixed places in the room | The room is small. Free placing would soon block the door |
| The parts of the house go on one building, and you can stop at any time | 44 hours of work in all |
| Cabin +6 °C, fire in the hearth +8, bed 13 rest an hour | Thick logs and a chimney beat reeds and an open fire. The numbers are set by hand |
| Home score: table, chest, fireplace, burning fire. Each gives half a point more rest an hour | The Long Noon's idea, with a small and honest effect |
| The first mine level is the green stone in the open in front of the mine, 12 pieces every 28 days | Three pieces are enough for all copper tools. Going inside needs props, lamps and a pump, which come later |
| Bed, chest and table need the roof first | Rain would ruin them |
| A clump of reeds gives three bundles, it was one | The island had 26 bundles and one furnished cabin needs 45 |
| Cedar also splits with wooden wedges, 25 minutes and not 8. The raft is in the rules but not in the game | The last two gaps from section 9 of the audit. No boats were to be started |
| A building turns see-through only when it really covers you, or stands in front of your open room | The hut faded even when it hid nothing |

### Clearing land and a forest that grows back

The user, 31 December 2026: "are all trees cuttable. because i want to clear asection for building also can i like prepare the land for building if i want like i till the land using the shovel like on minecraft", then "i want all trees cuttable so work out the math for the spawn location and spawn rate if i manage to cut down every tree on one side".

Built: every tree can be felled, a wooden shovel digs out stumps, and the forest comes back by shoots or by seed. The mathematics is in chapter 5 of `island/ISLAND.md` and in `tools/island_regrow.py`. The game and the calculation agree: half the pines of the west side are back on day 105 in the game and 104 on paper, half the cedars on day 126 and 129. Both are dice, so another run differs by a few days. Kept as `island/old/forest-clearing.html`.

Choices made for the user:

| Choice | Why |
|---|---|
| A tree comes back only where one stood | Soil and light suited it there, and paths, places and buildings can never be blocked |
| Broadleaved trees sprout from the stump, conifers and old beech need seed from living trees | That is how they do it. So a cleared pine wood takes about twice as long as one felled pine |
| Even with no tree left there is a small chance each day | Birds and storms bring seed, so you can never lose a kind of tree for good |
| A dug-out place stays free for ever | You asked for land to build on |
| The seven old giants can be felled after a warning, and never return | "All trees". A thousand years do not come back |
| Fir, beech, alder, willow, mulberry and camellia all give mixed logs, for drying and burning | Six more kinds of wood would fill the bag for nothing |
| Roots and more dead branches give sticks | True, and it eases the lack of firewood |
| No digging of holes and no raising of land | You wanted flat land |

### Clearing rocks, bushes and whole plots

The user, 31 December 2026: "lets now do the clearing of rocks and the land also the bushes". Kept as `island/old/land-clearing.html`.

Choices made for the user:

| Choice | Why |
|---|---|
| Big rocks need a wood fire first, small ones only the shovel | People broke rock with fire long before they had metal, and it gives dry wood another use |
| Rocks give building stones | A cabin base takes 60 and the chimney 50 |
| A bush you cut returns after 28 days, a bush you dig out does not | The same rule as for trees |
| "The land" became a plot you mark with pegs and cord, 3 by 3 or 5 by 5 paces | One order in place of twenty. 5 by 5 holds the cabin |
| You work through the plot by yourself, any key stops it | You see every tree fall, and nothing is lost when you stop |
| What comes out lies in piles at the edge | The plot is free to build on at once |
| Bare earth stays bare | You asked for land to build on |
| Reeds, wild onions and green stone cannot be marked | There are few of them and you need them |
| Only pegs and cord, no levelling | The land is flat already |

### A storage hut

The user, 31 December 2026: "i want a storage hut where i can put my materials". Kept as `island/old/storage-hut.html`.

Choices made for the user:

| Choice | Why |
|---|---|
| 8 mixed logs, 6 bamboo, 8 reeds, 6 cords, 3 hours | Cheaper than the raised storehouse, and mixed logs had little use so far |
| 600 kg, twice the raised storehouse | It stands on the ground. 600 kg are the 60 logs of a cabin wall |
| No food in it | So the raised storehouse keeps its purpose |
| One row brings in all piles within 7 paces, 3 minutes a load | Carrying each pile by hand is a chore |
| The front is open and shows wood, stone and bundles | You see from outside what you have |
| The Make page tells the weight of big buildings and that you can bring the parts bit by bit | The game never said so |

### The storage window

The user, 31 December 2026: "optimize the ui of the storage hut show only one material and make it icons the make it open a new window of how much to take out". Kept as `island/old/storage-window.html`.

Choices made for the user:

| Choice | Why |
|---|---|
| The raised storehouse and the cabin chest get the same window | One way to learn, not three |
| Putting in asks how many too, and one button still puts everything in | The same window works both ways |
| The amount starts at the most you can carry | That is what you want on most trips |
| A small line names the picture you point at | A picture alone does not say its weight |

### Heaps on the ground

The user, 31 December 2026: "Draw the heaps". Kept as `island/old/heaps.html`.

Choices made for the user:

| Choice | Why |
|---|---|
| Three steps: one, a few, a lot | You see roughly how much lies there without pointing at it |
| One of a thing still shows the picture from the bag | One really is one |
| Food lies on broad leaves | Nobody puts bread in the dirt |
| Pots, bowls and bottles stand side by side | They would break in a pile |
| Things you put down go further apart when there is room | The heaps are wider and would cover each other |

### Ducks and goats

The user, 31 December 2026: "ill be heading out what can we build next so ill leave you here". Claude chose animals, because the user's first wish for the game was "chop wood plant crops take care of animals" and that last part was still missing. Kept as `island/old/animals.html`.

Choices made for the user:

| Choice | Why |
|---|---|
| Only animals that already live on the island | No boat is needed, and it gives Reed Marsh and White Cape a use |
| Goats come for vines, not salt | They live beside the sea, so they have salt. Reports on food and salt as a lure disagree, so this is a choice, not a fact |
| No animal dies. Neglected ones leave after three days | The game is not about losing things |
| Pens hold food and water for days, and rain fills the troughs | You can go to the mine without running home every evening |
| All caught ducks lay | Telling drakes from ducks would only waste nights |
| No slaughter | The user asked to take care of them |
| Eggs follow day length, milk follows the kids born in spring | That is what both do |
| Six ducks and three goats at most, and some always stay wild | The wild ones must be able to go on |

Not built: kids and ducklings, hair and felt, cheese, bees, boar, and the animals from the trading boat.

Numbers: water for goats was checked in the Merck Veterinary Manual. Milk, eggs and dung are estimates. The page with a milk study for a small African breed and one on goat manure did not open.

### Rooms, furniture and longer buildings

> "Can we do the extensions of hutts storages and houses and I want to be able to enter the hut and storage so I can customize the inside"

| Choice Claude made | Why |
|---|---|
| Buildings grow in length only, by up to two bays | A bay is how timber and thatch buildings really grow. A side room needs a second roof and a valley between the two |
| Hut and stores grow at the back or the front, the cabin only at the front | The chimney stands behind the cabin |
| The building stays in use while you work, and the end wall is used again | So a bay costs less than the first ones |
| Furniture stands anywhere, in steps of an eighth of a pace, in two directions | Free, but still tidy |
| Taking furniture apart gives everything back | Trying things out should cost nothing but a little time |
| Every piece must stay reachable from the door | Otherwise you can lock yourself in |
| Bed, table and chest from planks no longer need a cabin | You asked to furnish the hut |
| A new page "Room" in the list of things to make. The fish trap moved to "Food" | "Home" was too full |
| Rug and twigs count for the home score. A point gives 0.35 rest, not 0.5 | There are six points now, not four. A full cabin gives 15.1 instead of 15 |
| The storage hut feels 1 °C warmer than outside | It has a roof but no front wall |

Not built: side rooms, a way into the raised storehouse (its floor is full of goods), and a rack for tools.

### The range of the storage hut, and moving, turning and removing

> "Also I want a feature that the storage hut has a range and everything in it's range means I don't need to put my things in my bag and I be able to build freely in that range it includes everything that needs materials also I want to be able to move infrastructure and rotate them once it's built and a feature to remove them also having 50% of the built materials as a return and for things that store materials they'll just go in the ground after it's removed"

Kept as `island/old/range-and-moving-fixed.html`. The copy without "fixed" is the version before the audit.

| Choice Claude made | Why |
|---|---|
| The range is 14 paces, and 3 more for every bay | About a screen across: room for a yard, but not for the whole bay |
| Eating and places to work count in the range too | "everything that needs materials" |
| Two directions only: door to the lower right or the lower left | The other two would hide the door behind the building |
| Moving and turning cost time but no material: a quarter of the first work, two hours at most | It should be easy to change your mind |
| Up to 16 paces in one go, and only where you can walk | You carry the parts there |
| An odd number of materials is rounded up when you remove something | 50% of 3 cords is not a whole cord |
| Furniture inside still gives everything back | That rule was there before, and trying out rooms should stay free |
| Animals go back to the wild when their pen is removed | They cannot lie on the ground like wood |
| Not while a fire burns, a kiln works or you stand inside | It would make no sense |

Not possible: moving garden beds (they are earth) and the fireplace without its cabin.

## What Claude got wrong

### Mistakes the user caught

| Mistake | Why it happened | Now |
|---|---|---|
| The first house was squished. Its roofs were about twice as steep as the reference's and the building was too shallow | Only the outer width and height were compared. Claude had scored it 8 for shapes and 9 for scale | Fixed |
| The roof looked Chinese | The reference's roof flares gently at its ends and is thick. Claude exaggerated the flare into thin upturned tips, lost the thickness, and wrote "sweep up and out like a tail" into the style bible as a rule | Fixed, rule replaced |
| Flat walls that looked like barn planks | The reference does have vertical boards, but inside heavy frames and beams with deep shadows. Claude copied the boards and left out what gives them depth. The user chose stacked logs instead | Fixed |
| A side roof with nothing under it | Drawn as separate shapes, without asking what holds the roof up | Fixed |
| Two front beams at different heights | No thought given to what is inside the house: the beam is the attic floor | Fixed |
| The roof, beam and floor cut off on one straight line | The corners were not compared with the reference up close. The left end had the same fault, which Claude noticed only after this one was pointed out | Fixed |
| Walking through woods, over slopes and through marsh was annoyingly slow | A realistic rule (hikers slow down there) was turned into slow feet, up to four times slower, and never judged as play | Fixed: one speed, the clock pays |
| In the woods you could not see yourself or what was around you | A thin outline was thought to be enough. The checks only asked whether landmarks and trails were in view, not the player | Fixed: trees in front fade. Now measured |
| The map layout doesn't make sense | Objects were placed to fill the space, not where a farm would need them | **Still wrong.** Things were given a use, but the farm was not rearranged |

### Mistakes in what Claude reported

- **"All checks pass."** Every house the user sent back had passed the automatic checks. They test size and colour, not whether a building looks right.
- **Scores too high.** The first two houses both got 8 for shapes, and the user rejected both.
- **The kinder number.** Claude reported that detail matches the reference, 58% against 58%. That counts only clear changes of tone. Counting every change it is 62% against 74%, so the first scene is plainer than the reference.
- **"The phone view fits well now."** It did not. The empty bands on an upright phone were about half the screen and are still about a quarter. The first version of this file also said it was fixed. **Still wrong.**
- **Drawings "saved to the project".** The user drew with the side pane's own pen, so nothing was saved here, and Claude did not say so. The three drawings were recovered from the chat afterwards.
- **An out-of-date folder.** After the game was finished, the screenshots, the drawing page and several notes still showed earlier stages. This was put right only when the user asked. Even then one old rule for vertical wall boards was missed, and was found while writing this list.

### Mistakes Claude found while testing the game, all fixed

- At night the pond and the grass were nearly the same colour.
- The axe, hoe and hammer pictures looked alike.
- Clicks made while the farmer was busy were lost.
- Cows walked off before the farmer reached them to milk, and animals could wander to the edge of the map.
- A full animal shed told the player to build a shed first.
- The tool bar covered the farmer.
- The guide arrow was too small, and the first one was hidden behind the welcome message.
- "New farm" erased the old farm without asking.

### Mistakes in the island design, found before it was shown

| What was wrong | Cause | State |
|---|---|---|
| Mine lamps needed camellia seed, which ripens only in autumn, so a player could wait months | The recipe was written without looking at the calendar | Fixed with fish oil. A check now covers this |
| Clay and tin were placed in the river itself, and beech on the dry side of the mountain | The placing rules were too loose | Fixed |
| Crops lived through the winter | No cold limit in the first crop rules | Fixed |
| The map and the document gave different walking times for four places | One used day 1, the other a later day | Fixed. All 30 now compared by script |
| The day count was about 5 days too long | It used stone-axe speed even after better axes | Fixed: 57 days, not 63 |
| "3 tonnes of iron" was credited to a source that does not say it | Written from memory of a search | Fixed with a source that gives 2.3 t of steel |
| Vine height and cedar rainfall did not match the map | Typed by hand | Fixed. They now come from the data |

### Mistakes in the walkable island, found while building it

| What was wrong | Cause | State |
|---|---|---|
| Trails were wide roads shaped like a star around the house | Each place got its own trail | Fixed: one shared web of narrow trails |
| Cliffs looked like walls someone had built, earth banks like boards | One brick pattern for every rock | Fixed: each rock breaks in its own way |
| Rocks looked like small castles, giant cedars had a floating tip, crowns were cut off at the edge | Drawn without looking at them large | Fixed, redrawn |
| The sea looked like camouflage | Too many dark patches | Fixed: few, short swells |
| Trees hid the mine, the cave and the trails | Trees were placed without asking what they stand in front of. The first fix ignored height, so it missed trees on ledges | Fixed: the rule now compares real screen positions |
| The shipwreck stood on a cliff, there was no black sand on Black Sand Beach, and salt was painted over a bank | The places were never looked at one by one | Fixed: three small flat shores were cut into the bank |
| At Bird Cliffs the player arrived behind a rock | Caused by the fix for the line above it | Fixed |
| Walks took a third longer than the document says | The walker cut corners straight up slopes, the 20% bonus for trails was missing, and real paths bend around ledges | Fixed: 1,881 minutes against 1,877 for 27 places |
| A lamp's glow around the player at night, with no lamp | Copied from the prototype | Removed |
| The game would not start, and a line of the build stopped working | Twice, a comment was put in the middle of a long line and switched off the rest | Fixed. The build now stops if the game script is broken |
| A build hung for two minutes | One half waited for the other after it had failed | Fixed: it stops with the error |
| Fire Mountain looked like a stack of stairs | Every step was 14 px high with the same upright wall, all the way up. Found by GPT's audit ("Fire Mountain Handoff" in the copy folder) | Fixed on 31 December 2026, in section 8. The user has not judged it yet |
| Cliffs almost never stopped you | The land was cut into single steps, and a single step can always be hopped | Fixed on the volcano, where walls over 17 px block. **On limestone, soil and granite single ledges can still be hopped**, because the user chose to keep other rock as it is |
| Walks stopped halfway to the Ash Shelf | The walker looked past the point it was heading for and saw a wall there | Fixed: it looks no further than that point |
| A hop could land on the edge of a wall | Only the ground before the landing spot was tested | Fixed: the landing spot itself is tested |
| The birds' rock hid the player at Bird Cliffs, for the second time | The land under it had changed and the rock had not moved | Fixed: the rock stands behind the arrival spot |
| A comment in the middle of a long line, for the third time | Same habit as before | Caught before it ran |
| The check "no walking through cliffs" failed now and then for no reason | It sometimes started inside a wall, where nobody can stand | Fixed: it starts on real ground and measures the hop. It then passed 12 times in a row |

### Mistakes while making the island flat, found before it was shown

| What was wrong | Cause | State |
|---|---|---|
| The volcano showed rings all the way up, terraces again | Its height was still cut into levels | Fixed: smooth height, with lava tongues on it |
| Bamboo and vines nearly disappeared | Their rules looked for slopes | Fixed: they look for gravel and water |
| Home jumped to the other side of the river, away from all ore | On flat land nearly every shore scores well, and no need spoke of ore | Fixed with the tenth need |
| Salt pans and the hot spring moved far away | Their scores relied on height | Fixed |
| River mud covered the whole plain | The mud rule meant "low ground", and now all ground is low | Fixed: tied to the soil map |
| Bird Cliffs lay behind the mountain, so the player was only an outline | The place was chosen by the shape of the land, not by what you can see | Fixed: only cliffs in plain view count. **Third time this place hid the player** |
| Three fallen trees lay in a heap by the river | Each was placed without looking at the others | Fixed: at least 9 tiles apart |
| One spot on the volcano could trap the player between a boulder and a wall | Boulders were placed without asking whether feet still fit | Fixed. The first repair, closing narrow gaps in the rock, did not help, because the boulder made the gap |

### Mistakes while adding gathering, found before it was shown

| What was wrong | Cause | State |
|---|---|---|
| The first draft was built straight into the file the user plays, and it did not draw: one missing word | Every other build had worked, so nobody thought about it. The check before building only looks for broken grammar, not for missing names | The old file was put back within minutes. Drafts now go to a separate folder until they work |
| Nettles looked like small fir trees, twice | Drawn stem by stem with a dark edge around each, which is how a fir reads. After the first repair Claude called them good too early, on a drawing sheet and not in the game | Fixed: one leafy clump with broad leaves |
| Too few stones and nettles near home | Driftwood and osiers kept everything within 3 to 4 tiles away, not only their own kind | Fixed |
| The farmer stood inside the bush they were cutting | They walked to the exact spot of the thing | Fixed: they stop in front of it |
| Logs landed behind bushes and across the next trunk | Only the ground was checked, not what stands in front | Fixed |
| A flat dark green triangle beside the clay at home | A scrap of forest floor between clay and path. It was already there on the flat island, and Claude had looked past it | Fixed |
| The quick rebuild was broken | The new placing asked for a map layer that the kept copy did not hold | Fixed: quick and full builds give the same file |

Claude also told the user at the pause that ground, cliffs and trees were "drawn" when they still had the faults above. That was corrected in the same conversation.

### Mistakes while writing the audit, found before it was shown

| What was wrong | Cause | State |
|---|---|---|
| The bamboo raft would have sunk under the farmer | The number of poles was guessed | Fixed: 32 poles, and the script now checks that it floats |
| An electric water heater was called "wasteful" | An opinion written as science. River power is free | Fixed |
| "We agreed: nobody at first" about visitors | It was Claude's own assumption. The user never answered that question | Fixed: now "our plan so far" |
| A source link led to a missing page | Taken from a search result without opening it | Fixed: another page, opened and read |
| Soda from seaweed in our own glass recipe, perhaps ten times too generous | Never checked when the island was designed | Found by this audit. Repair proposed, not yet made |

### Mistakes while building the first night, found before it was shown

| Mistake | Cause | Now |
|---|---|---|
| The right half of the hut was missing | Its strips stood on fractions of a pixel | Fixed and looked at |
| Footprints crashed the game after a step | A new function had the same name as an old one and replaced it | Renamed. The build now stops if a name is used twice |
| A new campfire could never burn | It started without a number for its wood | Fixed, checked by a test |
| Most clams and pools lay across the river, out of reach | They were placed by distance, not by walking | Placed on the near side. A test walks to every one |
| "Reedss" in a label | A plural rule that added an s to everything | Fixed |
| The first computer player seemed to prove the game too hard | It waited all night for low water, burned its building wood and cooked without enough fire | The player was wrong in five ways, the game in two (driftwood, nettles). Both fixed |

### Mistakes while building step 2, found before it was shown

| Mistake | Cause | Now |
|---|---|---|
| Cooking could fail without a word when the fire burned low during the work | The wood was only counted at the end. This was already in step 1 | Fixed: the wood is set aside at the start. A test covers it |
| The draft did not start at all | Two script files used the same name | Fixed. The build now reads all scripts together before it writes anything |
| Firewood, pines and stones near home did not match the document | Step 1 only counted what the hut needed | Planted, and walked to by the computer player |
| "River waters" and "clays" in lists | The plural rule again | Fixed |
| **The released step 2 painted the salt pan wrongly**, a little smeared | Buildings that change their look were drawn whole once for every slice. I looked at the pan and did not see it. The tall oven of step 3 made it obvious | Fixed in step 3. A new check compares every wide building with its drawing |
| The computer player got stuck five times | It left a list open, searched the whole shore, burned what it needed | All five were its own faults. It now stops itself and says where |

### Mistakes while building step 3, found before it was shown

| Mistake | Cause | Now |
|---|---|---|
| The dug earth of the beds could not be seen, only the plants | The game hides what lies lower than its anchor, which is right for trees and wrong for earth | Fixed. Earth is painted as ground, with shadows on it. A test covers it |
| Every bed had its own ragged grass edge, so a field looked torn | I drew one bed and never two side by side | Fixed: grass only where no other bed touches |
| Firewood ran out again once there was an oven | Sticks come back slowly and the oven burns six | A dry log now splits into six sticks |
| "Ready in 336 h" | Hours for everything | Days from two days up |
| Peas looked like dark beetles | A brown outline round every small leaf | Green outline |
| The computer player left 98 logs lying in the wood and cut more | It only looked near home | Its own fault, fixed |

### Mistakes while building step 4, found before it was shown

| Mistake | Cause | Now |
|---|---|---|
| The left window sat so high that the thatch covered it | Drawn for the wall without the roof | Lower |
| The chimney was cut off at the top of its drawing | The sheet was too small | Larger sheet |
| The cut ends of the walls had holes you could see through | I had drawn the outer and inner faces but not the thickness between them | Sawn log ends, one per log |
| A tree behind the house showed through a corner of the room | The wall strips were sorted by the outer edge of the wall, not the inner one | Fixed |
| The front wall of the open room hid the floor, and table and chest ran together | Too much wall, one wood colour for everything | Wall cut down to its stones, darker chest, smaller table |
| The game did not start: green stone had no picture | A note of mine said the picture existed. It did not | Drawn |
| The island had too few reeds for a cabin roof | The rules check that things can be made, not that there is enough of them | Three bundles a clump |
| On the page for the roof the last line ran into the one above | The longest recipe so far | Lines move closer, a check covers it |
| While you slept, the hut in front covered the room | The rule only asked whether you were hidden | Fixed, with a check |
| "It never fainted", written about the computer player in steps 3 and 4 | I had not counted. When I did, it was two and three times | Corrected above. Faints are now counted by watching the game's own message |
| All old copies in `island/old/` used the same save as the game. Opening one could crash, or drop the cabin and save over it | I copied the file without thinking of the save inside the browser | Fixed: every copy has a slot of its own. `tools/keep_copy.py` does it for new ones |
| The computer player burned its own dry logs, made bricks two at a time and felled every pine for firewood | Its own faults, not the game's | Fixed |

### Mistakes around clearing land

| Mistake | Cause | Now |
|---|---|---|
| A stump blocked its place for ever, so felling trees never made room to build | I tested felling and building apart, never together. The user's question showed it | Fixed, with a check |
| I told the user every tree could be felled. A third of the vine-covered trees could not | The game allowed two of the four drawings of such trees, and my check left out the other two in the same way | Fixed in the next version, and the check now covers all of them |
| The number of trees on the west side counted heaps of vines as trees | Both are called vine in the data | Heaps are left out now |
| The test game opened in front of the user's own, and the user clicked in it | I opened it without looking which tab was in front | Tests run in a tab behind. The user's save was never touched |
| The user, 31 December 2026: "the countdown for the tidepool seems broken". The time of the next low water crept up minute by minute and then jumped back, 1:16 to 1:21 and then 1:12 | I searched for it in steps of ten minutes, counted from the present moment, so it was up to ten minutes late and moved along with the clock | Fixed. It now gives the wait and one fixed time, "Low water in 3 h 36 min, at 1:12." A new check tries every minute of a year |
| The game froze when the user stood in front of sand they could dig, 31 December 2026 | The spot has no picture, and the code that draws a light edge round things expected one. My digging check never drew a frame. The next frame was only ordered after the last one had worked, so one error stopped everything | Fixed. A failed frame no longer stops the game, and a new check draws a frame in front of every kind of thing you can use. The copies in `island/old` from step 2 on still have the fault |
| Mud bricks seemed to disappear, 31 December 2026: "i made mud bricks but seems like it dissappear" | Nothing was lost: 44 bricks lay drying in front of the hut. But a heap without its own drawing was shown as its small bag picture, so 44 bricks looked like one, 11 pixels wide. The message only said when they would be ready, not where they were | Fixed. Bricks are drawn set out on the ground, dark while wet and pale when dry, in three sizes. The message says where they lie, and the storage window says how many dry outside. The other heaps were drawn after that |
| A check said cedars come back too early | Six runs were too few, chance alone did it | Sixteen runs. The rule was right |

### Mistakes while adding animals, found before it was shown

| Mistake | Cause | Now |
|---|---|---|
| The fences were so solid that the animals could not be seen | I drew them on a sheet, without anything behind them | Two rails with air between, and a deeper goat pen |
| The duck pen took the computer player 16 nights | It asked for 24 willow rods, and willow grows back in two weeks. Point 13 below, again | 6 rods and split bamboo. One night |
| The game stopped when animals went hungry | The message asked for the name of a thing that is not a thing you can own | Fixed, with a check |
| You could stand inside the duck pen | Buildings up to 3 paces wide are blocked with gaps | Pens are blocked without gaps |
| The rope could not be seen | The goat walked so close that its body hid it | It follows half a pace further back |

### Mistakes while adding rooms, found before it was shown

| Mistake | Cause | State |
|---|---|---|
| Turned furniture had its top in the wrong place | I turned the drawing the wrong way round | Fixed and looked at |
| You could wake up locked in behind your own furniture | I only checked the spot where you stood when you put a piece down. The computer player got stuck for days | Every piece must now be reachable from the door |
| An extension at the back could wall you in | You stand in the new part while you build it, behind the furniture | You are set down at the door, and the game says when furniture blocks the new part |
| The game refused a place only after the work was done | The check came too late | It says so while you choose |
| A piece suggested against a wall jumped and then did not fit | The last step to the wall was not in the grid | Fixed, with a check |
| The recipe page "Home" was too full to read | Four new recipes on a full page | A new page for rooms |

### Mistakes while adding range and moving, found before it was shown

| Mistake | Cause | State |
|---|---|---|
| Beams of the raised storehouse and log ends of the cabin poked through the thatch, also in the version you have been playing | They lay in the shade, and I did not look closely. Turned to the light they showed | Fixed for both directions, looked at enlarged |
| The ring around the hut could hardly be seen | I drew it under the trees with single dots | A dashed line over everything |
| You could not turn a hut while standing at its door | The game saw you as an obstacle | You step aside |
| With a finger you could not have moved anything | A tap put the building down at once. That was so for new buildings on a phone all along | A tap moves the outline, the button puts it down |
| The game forgot on saving that you had switched the ring on | The save lists every field by name and I left this one out | Fixed, with a check |

### Mistakes in range and moving that were released, found when the user asked for an audit

> "Audit our new changes make sure it works"

All 158 checks had passed. These were in the released game for a short time:

| Mistake | Cause | State |
|---|---|---|
| You could be stuck for good inside the storehouse, kiln, oven or a pen | While you carry a building you can walk through the place it stood. If you then cancelled, it came back around you | You are set down at its side. A save in which you were stuck sets you free |
| A hut you had carried through its old place was not put down: "Go outside first" | The game still counted you as inside | Fixed |
| R made the outline jump away from the mouse pointer | Any key switched from mouse to keys | R leaves the mouse alone |
| The text before removing a cabin left out the half you get for its fireplace | It only counted the house itself | It lists all you get |
| Piles lay so close together after removing that you could not tell them apart, and in a very full hut on top of each other | The space between them was half the width of a pile | They lie 1.7 paces apart |
| "Bring it bit by bit" was shown although everything was in range | An old text I had not looked at again | "In range: nothing to carry." |

### The bowl furnace, words over words

> "the ui of the bowl furnace has overlapping words optimize it"
> "also include that the bowl furnce dont work with the storage range"

| Mistake | Cause | State |
|---|---|---|
| "Copper axe" and "Copper bar" lay under their own list of materials | A name and a long note share one line, and nothing checked that both fit | Each need is a small picture with a green or red mark; the recipe you picked is written out below |
| It looked as if the furnace did not use the storage hut | The range worked, but the line listed everything a recipe needs, also what you had. The one thing missing, the bellows, could not be told apart | Only what is missing is red or named, and the window says "Storage in range" |
| On a phone, notes in the campfire, the fireplace, the duck trap, the pens and one cabin recipe ran into the names too | The same | Shorter notes. `tools/window_test.js` now draws every window and looks for it |

### The title page and four saves (2026-12-31)

> "can you make a title page and a save data page where i can toggle my save data also can we migrate to godot so i can send the game"

Title page: drawn lettering (`tools/art_title.py`), your own home behind it in late light, Carry on, New game, Save data, Help, Sound. Save data: four places, play, copy, erase after asking, out to a file and in from a file. The one save from before is place 1. In the game both are under Help. My choices: four places; a new game always takes an empty place, so nothing is ever written over; only things this game knows are read from a file. Godot is not started: the game code would have to be rewritten (269 KB of JavaScript), and one file can already be sent. Kept as `island/old/title-and-saves.html`.

> "can you include my save data here my progress"

`send/The Island with my save.html` carries the progress of day 41 inside. When it is first opened the save goes into an empty place, never over another. My mistake, seen only with a real save: the dashed line of the storage range was also drawn on the title page. Fixed.

### A Windows program (2026-12-31)

> "i want to send the game to my friend hes using windows can we package this as an executable"

`send/The Island for Windows.zip`: Electron 45.8.3 (downloaded with the user's yes, checksums matched) with the empty game inside, own name, icon and description. No network, one window, F11 for full screen. The same window was tested on this Mac with Electron's Mac version. It has not been run on Windows, and it is not signed, so Windows will warn.

### A Mac app (2026-12-31)

> "can you package also for mac so i can send it to my mac peeps"

`send/The Island for Mac (Apple silicon).zip`, made by `tools/pack_mac.py` from the same Electron. Unzipped fresh and run on this Mac. Sealed without an Apple account, so macOS refuses the first start until the person allows it in System Settings. Intel Macs need a second download, not made yet. My first test started the app behind other windows and showed 1 frame per second; a speed test only counts with the window in front.

### What to do differently

1. Put new art beside the reference and compare the parts, corners and ends, not only the outer size.
2. Ask what holds each roof up and what is inside before drawing a building.
3. Passing checks means the size and colours are right, nothing more.
4. Say "better" when something is better, and "fixed" only after looking at it again.
5. Open each source again before quoting a number from it.
6. Take numbers in a document from the data, not from memory.
7. After a rule has placed things, visit every place and look. Scripts found none of the hidden caves and beaches.
8. Keep comments on their own line.
9. When a big rule changes, search for every other rule that leaned on it. Here height was hidden inside plants, soil, places and names.
10. Build drafts in a separate folder. The file the user plays changes only when it works.
11. Judge a small sprite in the game at real size, not on a sheet.
12. Open a source before linking it.
13. Count what the island holds before asking for a lot of one thing.
14. "Never" needs a counter. Do not write it from a log that would not have shown it.
15. When the player can move things, check every place they can end up in, not only the one they start from.
16. Try every new control with keys, mouse and finger. Checks that call the game's functions directly do not see a control that cannot be reached.
17. Before a release, play each new thing through once with real keys and clicks, and do in the middle of it what a player might do: walk off, cancel, open the bag.
18. A refusal names only what is missing, never the whole list.

## Still open

**The real game:** the questions in section 17 of `island/ISLAND.md`. Steps 1 to 4 of the audit are built (31 December 2026), and so are ducks and goats, rooms, furniture, longer buildings, the range of the storage hut, and moving, turning and removing. The user has said nothing about these yet. Boats, bridge, bronze and river power are not to be started without the user.

- The numbers for bars, warmth, rest and work are set by hand and by a computer player. No person has judged them. Food and firewood look tight: the computer player fainted from hunger in both long runs.
- You cannot go into the mine yet.
- Trees cannot be planted yet.
- About 130 pine logs stand within a short walk of Home Bay and a cabin takes 93, so a second house means longer walks.
- `island/old/step2-food-that-lasts.html` paints the salt pan smeared. Later versions do not.

**The prototype:**

- Upright phones show empty bands above and below the game: 26% of a 375 x 812 screen.
- The house still has more bright wood than the reference (11.6% of the first scene against 8.0%) and less dark red wood (5.1% against 6.8%), and there is less clutter around the porch.

- Balance of hunger, prices and day length has not been judged by the user.
- Sounds have not been listened to. Phones were only tried in a simulated screen.
- Seedlings are tiny and hard to tell apart.
- Awnings and hanging pots do not move.
- The user's remark that the layout "doesnt make sense" was eased by giving things a use, not by rearranging the farm.
