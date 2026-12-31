# Game scorecard (30 December 2026)

Pictures: `../game/shots/`. Beside the reference: `../game/shots/beside_reference.png`. Scores are my own judgment. **The user has played it and approved it as a prototype: "perfect it looks great this is a great prototype".** They did not comment on balance, sounds or phone play.

| Criterion | Score | Specific, visible reason |
|---|--:|---|
| Palette | 10 | 0 off-palette and 0 half-clear pixels on screen at morning, both colour changes, evening and night |
| Pixel size | 10 | One whole-number zoom; text and menus use the same pixels as the art |
| Farmer and animals | 9 | Farmer is 28 px in all four facings; cow, sheep and hens read at a glance |
| Match to the reference | 8 | Same roof, log, awning and path treatment. The ground is busier, and there is less clutter around the house than in the reference |
| Evening | 9 | Keeps the warm mood of the reference |
| Night | 8 | Logs, pond and grass stay apart; a few olive patches stand out in the grey grass |
| Menus | 8 | Log frame and paper fit the house; long lists are plain |
| Motion | 7 | Farmer, animals, water, smoke and falling trees move; awnings and hanging pots do not |
| Seedlings | 6 | Seeds and first shoots are tiny specks, hard to tell apart by crop |
| Upright phone | 5 | 26% of a 375 x 812 screen is empty bands above and below the game |

Under 8 and still open: motion, seedlings, upright phone.

---

# Full map scorecard (30 December 2026)

Picture: `../world/map.png` (640 x 400). Beside the reference: `../world/shop_beside_reference.png`. Scores are my own judgment. **The user's words: "the scene looks good but doesnt make sense but it will do for now".** For the game, some objects were moved and everything was given a use; `../world/farm.png` is the map as it is now.

| Criterion | Score | Specific, visible reason |
|---|--:|---|
| No dead space | 10 | 0 void pixels, 0 empty pixels; road, stream, fields and forest all run off the edges |
| Ground variety | 9 | 12 surfaces. In a typical 40 x 40 block no colour covers more than 34%; the flattest block (76%) is open water |
| Palette | 9 | 0 colours outside the 84 |
| Scale and camera | 9 | Same zoom, same two edge directions, sized sprites still within 1 px |
| New sprites | 8 | Pines, well, dock and hay sit well beside the approved ones; butterflies are too small to read |
| Texture match to the reference | 7 | The ground is busier than the reference's flat lawn. That is what the user asked for, but it is a departure |
| Forest | 7 | The back rows are the same pine and round tree repeated in a fairly even line |

---

# Still scene scorecard (30 December 2026, the approved house)

Scene: `scene_native.png` (237 x 355). Beside the reference: `side_by_side.png`. Scores are my own judgment, backed by `tools/score.py`, `tools/tones.py` and `tools/check.py`. **The user approved this version ("looks good now").** They had rejected the two houses before it, both of which I had scored 8 for shapes, so read these with care.

| Criterion | Score | Specific, visible reason |
|---|--:|---|
| Camera | 9 | Same frame and the same two edge directions as the reference |
| Scale | 9 | All nine sprites with a size rule are within 1 px |
| Palette | 7 | Zero colours outside the 84, but too much warm lit wood (11.6% against 8.0%) and too little dark red wood (5.1% against 6.8%) |
| Shapes | 8 | The user pointed out that the side of the house made no structural sense (grey roof hanging over nothing). Now one wall runs corner to corner, with a beam on top and the gable resting on it. The user then caught two front beams at different heights; they are now one attic-floor beam across the front and round the side. The user then caught the roof's right end cut off flat; both roof ends now run past the wall and finish rounded. Straight, thick roofs with blunt ends, stacked logs, crossed corners, short chimney. The white cloth on the porch is redrawn with folds, but is smaller than the reference's two |
| Outlines | 9 | 1 px, dark version of each material |
| Shading | 8 | Logs are round, the porch and eaves cast real shadows. The lit front is still brighter than the reference's |
| Texture | 7 | Clear tone changes 58% against 58% overall, but counting every change it is 62% against 74%, so mine is plainer. The shop half is plainer too (0.63 against 0.65) and roof tiles are larger than the reference's |
| Density | 7 | The reference packs far more clutter under its porch and on its porch roof |
| Mood | 8 | Same warm island in a dark void |

Under 8 and still open: palette, texture, density.
