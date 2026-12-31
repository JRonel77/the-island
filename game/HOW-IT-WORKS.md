# How the game works

Numbers are from `game/src/game.js` on 30 December 2026. All of them are first guesses and easy to change.

## Controls

| Key | What it does |
|---|---|
| Arrow keys, WASD, or a click | Walk |
| E, Space, Enter, or a click | Use what is in front of you |
| 1 to 9, or the mouse wheel | Axe, hoe, can, carrot, wheat, cabbage and pumpkin seeds, young trees, build |
| B / I / H | Build / bag / help |
| F / Q | Eat / drink from the can |
| M / Esc | Sound on or off / close |

## Time

- A day runs from 6:00 to midnight and takes about 5 minutes 45 seconds. Menus stop the clock.
- Evening colours start at 18:00, night at 20:30.
- Sleeping at the house starts the next day. At midnight you fall asleep where you stand.
- From day 3 there is a 22% chance of rain, which waters the crops and fills the troughs.

## Water and food

- Both bars fall slowly, and faster with work. At zero you cannot chop, dig or clear, and you walk slowly.
- Drinking at the well or pond fills the water bar and the can. The can holds 10.
- Sleeping gives 30 food and costs 15 water.

## Wood

- A tree takes 5 hits and drops 4 wood, and sometimes a young tree to plant. Its stump takes 2 hits and gives 1.
- Leave the stump and the tree is back in 5 days. A planted tree is grown in 4.

| Build | Wood | What it does |
|---|--:|---|
| Fence | 1 | Keeps animals off crops. You can hop over |
| Plank path | 1 | You walk 45% faster |
| Water trough | 4 | Holds 8 and waters animals |
| Rain barrel | 4 | Holds 12, full again every morning |
| Lamp | 5 | Light at night |
| Hen house | 12 | Room for 4 more hens |
| Animal shed | 24 | Room for 3 cows or sheep |

With the axe in hand you can take fences, lamps and planks down again and get the wood back.

## Crops

Beds grow overnight only if they were watered that day.

| Crop | Seed price | Watered days | You get | Sells for |
|---|--:|--:|---|--:|
| Carrot | 2 | 3 | 3 | 6 each |
| Wheat | 2 | 3 | 2, and 1 hay | 5 each |
| Cabbage | 4 | 4 | 1 | 11 |
| Pumpkin | 7 | 5 | 1 | 20 |

## Animals

Each needs hay and water every day. A hen gives an egg the next morning, a cow gives milk, a sheep gives wool after every 2 good days. They nibble crops they can reach. You start with 2 hens and 1 sheep.

| Animal | Price | Gives | Sells for |
|---|--:|---|--:|
| Hen | 30 | Egg | 6 |
| Sheep | 70 | Wool | 22 |
| Cow | 110 | Milk | 12 |

Hay comes free from haystacks, 4 a day each, or 3 for 4 coins at the board.

## Everything else on the map

| Thing | Use |
|---|---|
| Stall | Sell anything. Visitors stand here and pay about half as much again |
| Board by the shop | Buy seeds, hay and animals |
| Oven | 2 wheat and 1 wood make bread, which sells for 16 or fills 45 food |
| Fruit trees | 3 apples or oranges every 2 days (3 and 4 coins each) |
| Beehives | 1 honey every 3 days, 10 coins |
| Benches | Rest for an hour, 12 food |
| Table | Opens the build list |

Visitors are a rabbit, a fox, a bear and a frog. Up to 3 wait at once. They come until 18:00 and leave by 19:30.

## Goals

18 small goals teach the game one step at a time, each worth 5 coins: chop, fill the can, water, pick, sell to a visitor, dig, plant, feed a hen, sleep, fence, rain barrel, hen house, buy a hen, bake, animal shed, bring home a cow or sheep, milk or wool, earn 300 coins. A yellow arrow points the way for 10 of them; the building, digging and planting goals, milk or wool, and the coin goal have none.

## Saving

The game saves in the browser every 20 seconds, after sleeping, after building and when you leave the page.
