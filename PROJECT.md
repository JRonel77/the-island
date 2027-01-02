# The island game, and its prototype Pear Tree Farm

**Where things stand, 2 January 2027.** The real game is a farming and crafting game on an island, in the spirit of Harvest Moon, built on real science and logic. Built so far: **you can walk the whole island, gather, chop, make tools, light a fire, cook, build a hut and sleep in it, keep food, make salt and pots, dig a field, grow barley, peas, radish and onions, bake bread, make charcoal, melt copper, and build a log cabin you can walk into, with a fireplace, bed, table and chest, catch wild ducks and goats, and keep them for eggs, milk and dung**. You can furnish your rooms, make buildings longer, add side rooms, move, turn and remove them, and build from everything in the range of a storage hut without carrying it. Four bars show food, water, rest and warmth, and a note teaches a beginner how to eat every day. The land is flat and only Fire Mountain rises from it. You walk at one speed on all ground, and trees and buildings in front of you turn see-through. Section 16 of `ISLAND.md` lists all you can do.

**Play:** open `island/index.html` in a browser. It is one file and needs nothing else. Arrow keys, WASD or a click to walk, M for the map, H for the menu. Q goes to the next thing in reach, hold Tab to see everything you can use. E, Space or a click picks things up and chops. B opens the bag, C the page for making things, V shows how you feel, Z sleeps. When you build, E or a click sets it down and Esc cancels.

**Read:** `island/ISLAND.md`. It says where everything is, why it is there, and what you need before you can make the next thing.

Pear Tree Farm, the prototype below, is now **the style guide only**: it shows how the real game should look.

## The island

| Path | What it is |
|---|---|
| `island/index.html` | The walkable island. Built file: change `island/src/` or the tools below and rebuild |
| `island/src/island.js`, `page.html` | The game code and its page |
| `island/src/gather.js` | Picking up, chopping, the bag and making things. Joined to `island.js` when building |
| `island/src/home.js` | Bars, warmth, fire, sleep, buildings and their lists |
| `island/src/cabin.js` | The cabin in the game: its parts, walls and hearth. Also mound, kiln and copper furnace |
| `island/src/inside.js` | Rooms you walk into, furniture you place, turn and move, heaps in the storage hut, home score, and longer buildings |
| `island/src/around.js` | What you see around the house you live in: firewood, onions, a basket, the old axe, moss. Each follows from what you own |
| `island/src/side.js` | Side rooms of cabin and storage hut: where they fit, the opening, their walls and floor |
| `island/src/light.js` | Light and weather on the land: wet ground, puddles that mirror, footprints, shadows from the sun and from fires |
| `island/src/lists.js` | Every list window: groups, boxes, the strip below, scrolling, and the work and fire windows |
| `island/src/point.js` | What the mouse or a finger picks, outlines, Q for the next thing, and Tab or the eye to show everything |
| `island/src/guide.js` | The goals with their marker, from the first knife to food that comes back every day, what the note says when you are hungry, cold or tired, the six quick slots, the buttons with their keys, and dragging a log |
| `island/src/title.js` | The title page, the four saves, and saves as files |
| `tools/art_title.py` | The lettering of the title |
| `send/The Island.html` | The same game, ready to give to someone. One file, no installing. Made anew with every build |
| `send/The Island with my save.html`, `tools/with_save.py` | The same with your progress inside, day 41 on 2026-12-31. Not made anew by itself |
| `send/The Island for Windows.zip` | The game as a Windows program, to give to someone, version 0.4.0. Not made anew by itself: run `tools/pack_windows.py` after a change |
| `send/The Island for Mac (Apple silicon).zip`, `tools/pack_mac.py` | The same as a Mac app for M1 and newer, macOS 13 or newer, version 0.4.0. Not made anew by itself |
| https://github.com/JRonel77/the-island | The public copy, put up on 2026-12-31. Play page: https://jronel77.github.io/the-island/ . Downloads are under Releases. Does not follow changes here by itself |
| `tools/build_page.py`, `page/pictures/` | The guide for friends (https://jronel77.github.io/the-island/guide/) and the GitHub front page, both from one text. Add each new version to UPDATES and change NEXT there |
| `desktop/`, `tools/pack_windows.py`, `tools/art_appicon.py` | The program's window, the packing (needs the unpacked Electron 45.8.3 win32-x64 folder and an empty work folder) and its icon |
| `island/src/reach.js` | The range of the storage hut, and moving, turning and removing buildings |
| `island/src/forest.js` | How trees come back, the shovel, and clearing land |
| `island/src/land.js` | Rocks, bushes, plots marked with pegs and cord, bare earth |
| `island/src/animals.js` | Ducks and goats: trap, rope, pens, feeding, eggs, milk, and how they move about |
| `island/trails.json` | The shared web of trails. Made again when the island's shape changes |
| `island/old/` | Earlier versions: the island with terraces (`terraced-island.html`, its tools and data in the zip), the flat test of Home Bay, `gathering-only.html`, and one copy after every step since. Each copy has its own save, apart from the game's |
| `island/ISLAND.md` | The design document. Written by a script: change `tools/island_doc.py`, not this file |
| `island/LONG-NOON-AUDIT.md` | What can be merged from the user's earlier design, The Long Noon. Steps 1 to 4 of its section 10 are in the game, steps 5 and 6 are not |
| `island/island_map.png` | Plain working map with the 30 places |
| `island/island.json` | The same island as data for the game: ground, height, rivers, places, recipes, crops |
| `tools/island_land.py`, `island_life.py` | Shape the land, rivers and rain; soils and plants |
| `tools/island_places.py` | Chooses the base and the 30 places, works out walking times |
| `tools/island_rules.py` | Everything you gather and make. Running it checks for dead ends |
| `tools/island_home.py` | The body, fire and food in numbers, the texts, and which recipes the game offers. Running it checks them |
| `tools/island_built.py` | What the game can do so far, for the document |
| `tools/art_crops.py` | The four crops at every stage, and the garden beds |
| `tools/art_fire.py` | Flames and smoke for hearth, kiln, furnace, campfire and chimney |
| `tools/art_around.py` | Firewood stacks, onion string, baskets, chopping block, moss |
| `tools/art_home.py` | Campfire, hut, building sites, pools, and the farmer eating, spearing and sleeping |
| `tools/art_lodge.py` | Draws the log cabin in all its stages, its inside, the furniture, charcoal mound, kiln and copper furnace |
| `tools/island_regrow.py` | The mathematics of regrowth. Running it simulates cutting one side, the other, and the whole island |
| `tools/art_regrow.py` | Stumps, shoots, seedlings, young trees, shovel, mixed logs |
| `tools/art_inside.py` | The rooms of hut, storage hut and longer cabins, all furniture in two directions, and the frames of the extensions |
| `tools/art_side.py` | The side rooms from outside, from inside and half built, on both sides |
| `tools/art_turned.py` | Every building with a front, turned a quarter: the same drawing code with the two ground directions swapped and the light kept on the right |
| `tools/art_shed.py` | The storage hut: eight looks, one for each mix of what lies in it, and its frame. Also mud bricks set out to dry |
| `tools/art_heaps.py` | Every material lying on the ground, a few of it and a lot of it |
| `tools/art_animals.py` | Goats, wild ducks, both pens in parts, the duck trap, eggs, milk, dung |
| `tools/island_clear.py` | Rocks, bushes and turf in numbers: minutes, wood, stones |
| `tools/art_clear.py` | Cracked rocks, the fire, pegs and cord, cut bushes |
| `tools/island_year.py` | Temperature, crops and tides |
| `tools/long_noon_recipes.py`, `long_noon_verdicts.py`, `long_noon_doc.py`, `long_noon_old.json` | The audit: corrected recipes with their checks, a verdict for each of the 120 old technologies, the script that writes the document, and the old recipes as data |
| `tools/island_map.py`, `island_doc.py` | Draw the map and write the data file; write the document |
| `tools/island_ground.py` | Paints the ground, shores, rivers, sea and trails |
| `tools/island_slopes.py` | Shapes the volcano: lava tongues, crags and ramps. Marks the rock walls that block walking |
| `tools/art_island.py`, `art_landmarks.py` | Trees, plants and rocks; mine, cave, wreck, vents and animals |
| `tools/art_gather.py` | Sticks, nettles, osiers, stones, shells, stumps, piles of logs, pictures for the bag, the farmer chopping and kneeling |
| `tools/island_world.py` | Decides what stands where, and keeps trees out of the way of paths and landmarks |
| `tools/build_island.py`, `parse.js` | Packs the walkable island; stops first if the game script is broken |
| `tools/home_test.js` | 14 checks on bars, fire, sleep and buildings: `await HOMETEST()` |
| `tools/food_test.js` | 24 checks on freshness, rain, water, drying, storing, loads, and how long food, drink and sleep last: `await FOODTEST()` |
| `tools/field_test.js` | 13 checks on beds, crops, soil, compost, bread and how wide buildings are painted: `await FIELDTEST()` |
| `tools/cabin_test.js` | 14 checks on charcoal, copper, planks, and the cabin: its parts, walls, door, warmth, bed, chest and saving: `await CABINTEST()` |
| `tools/forest_test.js` | 9 checks on felling, regrowth and digging out stumps: `await FORESTTEST()` |
| `tools/land_test.js` | 11 checks on rocks, bushes, marked plots, and nothing growing or landing inside buildings: `await LANDTEST()` |
| `tools/room_test.js` | 17 checks on rooms, furniture, beds, heaps, extensions and old saves: `await ROOMTEST()` |
| `tools/side_test.js` | 14 checks on side rooms: `await SIDETEST()` |
| `tools/ui_test.js` | 9 checks on windows and pointing: no row twice, a reason for what cannot be done, clicks take what you see, Q, Tab, swipe and cancel: `await UITEST()`, with `true` for a finger |
| `tools/page_pictures.py` | Takes the pictures of the guide page from the game itself |
| `tools/film.py`, `tools/film.js` | Film real play in a copy of the game, one picture at a time, with the game's own sounds. Every scene is written down in `film.js`. `python3 tools/film.py <work folder> <scene>` |
| `tools/trailer.py`, `page/films/` | Cuts the trailer, the moving picture behind the title, the eight clips of the first day, the clips of what you can do, and the two pictures of the GitHub front page. Run it after a new version, with an empty work folder |
| `tools/page_font.py` | Turns the letters of the game into a web font for the headings of the guide page |
| `tools/preview_page.py` | Shows the guide page on this Mac before it goes online: http://127.0.0.1:4190/guide/ |
| `tools/feel_test.js` | 7 checks on footsteps, the volume slider, working movements and their speed, fire and smoke, crops, and the things around the house: `await FEELTEST()` |
| `tools/light_test.js` | 6 checks on wet ground, sun, firelight and footprints: `await LIGHTTEST()` |
| `tools/guide_test.js` | 10 checks on dragging, quick slots, page Now and the goals: `await GUIDETEST()`. `await LIVETEST()` lets a beginner who does only what the note says live 14 days on three islands. `await WINTERTEST()` lets it live ten winter days with only a hut |
| `tools/art_tow.py` | Logs, poles and beams on a cord, in four directions |
| `tools/title_test.js` | 11 checks on the title page and the four saves: `await TITLETEST()`. It puts your saves back afterwards |
| `tools/window_test.js` | draws every window in many states and finds words that run into each other; also the bowl furnace with the storage range: `await WINDOWTEST()`, at a normal and at a phone size |
| `tools/reach_test.js` | 22 checks on the range, moving, turning, removing, turned rooms and touch: `await REACHTEST()` |
| `tools/animal_test.js` | 10 checks on the trap, pens, feeding, eggs, milk, hunger and leading a goat: `await ANIMALTEST()` |
| `tools/play_long_test.js` | A computer player that is told what to own and works out the rest: `PLAYLONG(['pot', 'storehouse'])`, after `play_test.js` |
| `tools/keep_copy.py` | Keeps a copy of the game in `island/old/` with its own save: `python3 tools/keep_copy.py step5-name` |
| `tools/play_test.js` | A computer player that starts with nothing and keeps a diary: `await PLAYTEST()` |
| `tools/island_test.js` | 23 checks. Paste it in the browser console with the island open |
| `tools/gather_test.js` | 12 checks on gathering and making. Paste it too, then type `await GATHERTEST()` |

To rebuild after a change (`<out>` is any folder for the temporary drawing):

    PY=/Applications/Blender.app/Contents/Resources/4.5/python/bin/python3.11
    $PY tools/island_rules.py      # stops with a message if something cannot be made
    $PY tools/island_map.py <out>  # map and island.json
    $PY tools/island_doc.py        # ISLAND.md
    $PY tools/build_island.py      # island/index.html, about 17 seconds; 3 if only the game code changed

# The prototype: Pear Tree Farm

A farming game drawn in the style of `reference/original.png`. Every sprite is new; nothing is cut from the reference. Chop wood, grow crops, look after animals, build with wood, drink and water with water.

**Play:** open `game/index.html` in a browser. It is one file and needs nothing else.

**Status:** finished as a prototype, approved by the user ("perfect it looks great this is a great prototype"). Balance, sounds and play on a real phone are untested, and upright phones show empty bands above and below the game.

## Read about the prototype

| Read this | For |
|---|---|
| `HISTORY.md` | What was done on both games, in order, why things changed, and what Claude got wrong |
| `game/HOW-IT-WORKS.md` | Controls, rules, prices and timings of the game |
| `bible/style-bible.md` | The drawing rules. New art must follow them |
| `bible/scorecard.md` | How good each part is, and what is still weak |

## What is in the folder

| Path | What it is |
|---|---|
| `game/index.html` | The game. Built file: change `game/src/` and rebuild, do not edit it by hand |
| `game/src/game.js`, `game/src/page.html` | The game code and its page |
| `game/sprites.png`, `game/ground.png` | The two pictures packed into the game |
| `game/shots/` | Screenshots at whole-number zoom, and `beside_reference.png` |
| `world/farm.png`, `world/farm_x3.png` | **The map as it is now**, on the first morning |
| `world/map.png`, `world/shop_beside_reference.png` | The earlier still map, before the game moved some objects |
| `world/ground.png` | The earlier map's ground with nothing on it |
| `sprites/` | 150 sprites at real size: house, trees, props, visitors, 12 ground surfaces. `sprites.json` has sizes and ground points. Sheet: `bible/sprite_sheet_x4.png` |
| `sprites/game/` | 314 sprites drawn for the game: farmer, animals, crops, buildings, icons, menu frames. Sheet: `bible/game_sheet_x3.png` |
| `bible/palette.json`, `bible/palette.png` | The 84 colours |
| `bible/inventory.md`, `bible/crops/` | Everything measured in the reference |
| `bible/scene_native.png`, `bible/side_by_side.png` | The first still scene |
| `notes/round-N/` | One folder for each version shown on the drawing page. `user_drawing.png` is what the user drew on that version. `marks.png` and `marks.json` hold drawings made with the page's own pen |
| `reference/original.png` | The user's picture |

## Tools

| Path | What it does |
|---|---|
| `tools/sprite.py`, `iso.py`, `pix.py`, `lab.py` | Pixel toolkit, angles, image files, colour distance |
| `tools/art_cabin.py` | The house |
| `tools/art_nature.py`, `art_wild.py`, `art_props.py`, `art_people.py` | Trees and plants, wild and farm things, props, visitors |
| `tools/art_farmer.py`, `art_farm.py`, `art_ui.py`, `font.py` | Farmer, animals and crops and buildings, menus, letters |
| `tools/ground.py`, `world.py`, `game_world.py` | Ground surfaces, the earlier map, the game's map |
| `tools/nightfall.py` | Evening and night colours |
| `tools/build_game.py`, `check_game.py` | Packs the game; saves and checks its sprites |
| `tools/check.py`, `score.py`, `tones.py`, `scene.py`, `sheet.py`, `first4.py` | Checks, comparison with the reference, first still scene, early sprite sheets |
| `tools/notes_server.py`, `notes.html` | The drawing page on http://localhost:4173, and the game on http://localhost:4173/game |
| `tools/stage.js`, `shots.py` | Retake the screenshots |
| `tools/01_...` to `15_...`, `items.txt`, `inventory.txt` | The measuring scripts and lists behind the style bible |

## Rebuild

Blender's Python already has numpy. `<out>` is any folder for previews.

    PY=/Applications/Blender.app/Contents/Resources/4.5/python/bin/python3.11
    $PY tools/build_game.py <out>  # game/index.html
    $PY tools/check_game.py        # sprites/game, colours, farmer height
    $PY tools/world.py <out>       # earlier map; run before check.py
    $PY tools/check.py <out>       # sprites, colours, sizes, silhouettes
    $PY tools/scene.py <out>       # first still scene
    $PY tools/score.py             # colours and detail against the reference
    $PY tools/notes_server.py      # drawing page and game

To retake the screenshots, start the notes server, open the game from it and follow the note at the top of `tools/stage.js`.

Your saved farm lives in the browser, not in this folder. The side pane and the opened file keep separate farms.
