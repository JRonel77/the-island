# Style bible

Reference: `reference/original.png` (474 x 711). All sizes are in **art pixels** (1 art pixel = 2 image pixels) unless marked "image px".
Status tags: **MEASURED** = computed from the file or read off a ruled enlargement. **GUESS** = my judgement, please correct.

Files: `reference_native_x4.png` (real-size image, enlarged 4x), `reference_native_palette.png` (real size, 237 x 355), `palette.png` / `palette.json` (84 colours), `inventory_map.png` + `inventory.md` (153 numbered items), `character_height_options.png`, `crops/` (81 crops at 8x).

## Decisions (30 December 2026)

- **Game:** a farming game: chop wood, grow crops, look after animals, build with wood, drink and water with water. It began as "run the shop"; the stall and its visitors stayed as the place to sell.
- **Source:** style reference only. Every sprite is newly drawn; nothing is cut from the reference.
- **Character height:** 28 art px, confirmed.
- **Must keep:** never answered in words. Treated as: light, palette, dense porch. Two parts were later overruled by the user: roofs are straight and heavy, not crooked, and the ground is varied, not a quiet flat lawn.
- **Approved:** the log cabin ("looks good"), then the game as a whole ("perfect it looks great this is a great prototype").

## 0. What the file really is

| Finding | Evidence | Status |
|---|---|---|
| There is no pixel grid | Grid test scores 0.89 (1.0 = no grid). The same test on known grids, blurred and noisy, scores 0.34-0.56 and finds the right size every time | MEASURED |
| Best fit is 1 art px = 2 image px, giving 237 x 355 | Thin lines are 1.97 image px wide (median of 24,532). At this scale 95% of line pixels survive, against 91% at 1.5, 84% at 2.5 and 77% at 3 | MEASURED |
| The file was a JPEG and was resized | Edge energy repeats at exactly 8.00 and 4.00 px. Bright edges undershoot by about 10% of their contrast | MEASURED |
| It is a smooth line drawing in a pixel-art mood, not hand-placed pixels | No repeated steps on diagonals; unreadable lettering; several props that are no clear object | GUESS on origin (looks AI-made or redrawn) |

**Rule:** copy the shapes, colours, light and density. Do not copy the blur, halos or gibberish text.

## 1. Camera

| Point | Measurement | Rule | Status |
|---|---|---|---|
| View | Isometric-like, no vanishing point: parallel edges stay parallel from bench to roof | Orthographic, seen from above | MEASURED |
| Lines rising to the right | 30.25 deg median (9 good edges, 28.75-31.5) = 1 up per 1.71 across | Step runs **2,2,2,1** repeating | MEASURED |
| Lines falling to the right | 33.25 deg median (12 edges, 32.25-35.0) = 1 down per 1.53 across | Step runs **2,1** repeating | MEASURED |
| Not standard 2:1 | 2:1 would be 26.57 deg. The method recovers known angles within 0.1 deg | Never use plain 2,2,2 steps for building edges | MEASURED |
| Elevation | About 38 deg above the horizon, turned about 43 deg | Verticals stay exactly vertical | MEASURED (derived) |
| Ground tile | No tile grid is visible. The path is 13.5-15 tall in a vertical slice | Diamond **26 x 16**, edges (14,-8) and (12,8). Path = 1 tile wide with nibbled edges | GUESS, built from the angles |
| Screen and zoom | 237 x 355. That is 9 tiles wide, and 8.5 characters wide x 12.7 tall at 28 px | Keep this zoom. A landscape game shows more ground, not bigger pixels | MEASURED / character part GUESS |

## 2. Scale

**There is no person in the picture.** The only creature on the ground is a cream rabbit figure, 7 x 15. Assuming real-world furniture sizes, a 1.7 m adult would be about 32 tall (middle half 30-35).
Proposed character: **28 tall, 14 wide, head 11 tall (2.5 heads)**. **GUESS.** See `character_height_options.png` for 24, 28 and 32.

| Thing | Art px | In characters (28) | Status |
|---|--:|--:|---|
| Whole house, ground to ridge on screen | 173 x 203 | 7.3 | MEASURED |
| Roof pitch: rise per tile of half-depth | about 10-15 px on the reference; keep new buildings under 20 | - | MEASURED by eye from the ridge and eave ends / limit GUESS |
| Big tree / its trunk | 69 / 23 tall | 2.5 / 0.8 | MEASURED |
| Canopy pole | 37-40 | 1.4 | MEASURED |
| Stone kiosk, front corner without base | 37 | 1.3 | MEASURED |
| Door | none visible | 1.25 (35 px) | GUESS |
| Desk with picture, whole sprite | 30 x 31 | 1.1 | MEASURED |
| Potted cactus | 12 x 25 | 0.9 | MEASURED |
| Left window | 17 x 25 | 0.9 | MEASURED |
| Fence post | 19-22 | 0.75 | MEASURED |
| Bench post / bench length | 15 / 62 wide | 0.55 | MEASURED |
| Barrel pot | 8 x 15 | 0.55 | MEASURED |
| White box, front edge / whole sprite | 11 / 22 x 22 | 0.4 / 0.8 | MEASURED |
| Ottoman, front corner | 10 | 0.4 | MEASURED |
| Table, front corner | 9 | 0.3 | MEASURED |
| Vehicle: hand cart body | 44 x 35, cropped by the edge | 1.3 | MEASURED |

**Where scale is cheated (MEASURED):** the table is knee-high (it would fit a 20 px adult), yet the basket on it is 12 x 14, half a character tall. Fences and benches are oversized. Roof tiles are as big as the table is tall. Small props are enlarged until they read; big furniture is squashed.

## 3. Shapes

| Object | Corners and curves | Status |
|---|---|---|
| Fence and bench posts | Row widths from the top: **3, 5, 6, 6...** then straight sides | MEASURED |
| Ottoman | Left edge moves in by **2,2,2,2,1,1,1,1,1,1** per row, then vertical | MEASURED |
| White awnings | Big soft corners, row insets **4,3,2,0**; wavy top edge; dripping hem with uneven drips 3-8 long | MEASURED |
| Blue canopy | Rounded corners; scallops 9-10 wide with a small point between them | MEASURED |
| Pots | Taper to the base with insets **2,2,3,3,5** | MEASURED |
| Tree crown | 8-9 round lobes 12-20 wide, never a circle or oval | MEASURED |
| Boxes, tables, desks | Corners clipped by 1 px, never a hard 90 deg point | MEASURED |
| Roofs | **Thick, blunt and heavy: a row of stubby tile ends, then a deep beam, then shadow on the wall. Slopes run nearly straight and edges wobble by a pixel. Never a thin upturned tail: it reads as a Chinese roof (user, 30 Dec 2026)** | MEASURED |
| Kiosk | Straight sides, lumpy hand-cut top | MEASURED |
| Straightness | Long beams are straight; everything loose (roofs, cloth, sacks, stones, path edges) wobbles by 1-2 | MEASURED |
| Symmetry | Nothing is mirrored. Bench ends, windows and pots all differ left to right | MEASURED |
| Weight | Chunky: posts 6-8 wide, rails 3-4, table legs 4-5 | MEASURED |

## 4. Outlines

| Rule | Evidence | Status |
|---|---|---|
| Lines are 1 art px, always a **dark version of the material**, never black | Roof #40262e, dark wall #4e1d1b, warm wood #632c14, olive on canopy and leaves #5d4722 | MEASURED |
| The line is lighter on the lit side | Table left edge L 0.36, right edge L 0.47 (#844c20) | MEASURED |
| Inside lines exist too: plank gaps, tile joints, box lids, about one step lighter than the outer line | Every wood and stone crop | MEASURED |
| **Light objects on the void have no outline** | Awnings, birds, ridge and fringe show a dark rim of about 10% of contrast. That is resize ringing, not drawing | MEASURED |
| No outline at all on path, grass marks, puffs, shadows and grass fringe | Path joints are only one tone darker (#e1a267 on #f4b77b) | MEASURED |

## 5. Shading

| Point | Measurement | Rule | Status |
|---|---|---|---|
| Light | Every left face is dark, every right face is lit, every shadow falls left | Light from the **upper right** | MEASURED |
| Face values | Right is 0.92 of top; left is 0.75 of right (wood, stone and roofs 0.68-0.74; white and pink 0.85-0.87; the ottoman is an exception at 0.93) | Top lightest, right close behind, **left clearly darker** | MEASURED |
| Colour of shade | Lit wood hue 41-57, shaded wood hue 23-34; lit stone hue 44-76, shaded stone hue 4-12 | Shade turns **red-purple**; light turns **gold** | MEASURED |
| Tones | 3-6 per material: 3 on plain props, 5 on roofs and sacks. Tiny props under about 10 px get 2 | Any prop over 10 px has at least 3 tones | MEASURED |
| Blending | Flat hard bands; soft fades only on sacks and the gable's shaded side | Draw fades as 3 bands | MEASURED / band rule GUESS |
| Dithering | None found | Banned | MEASURED |
| Highlights | 1 px light line on the top edge of beams, rails and boxes; lumps get one soft patch. Its position varies (left on the front sack and loaf, lower right on the gourd) | Tan or cream, never white on wood. Place patches toward the light, upper right | MEASURED / placement rule GUESS |
| Cast shadow | Grass times (0.71, 0.69, 0.80), the same under 6 of the 8 objects sampled: #9da074 | One flat tone, hard edge, no outline, follows the object's shape | MEASURED |
| Anti-aliasing | Hidden by the resize | None, except single corner pixels on large curves | GUESS |

## 6. Textures

| Material | Exact marks | Hiding repetition | Status |
|---|---|---|---|
| Grass | One flat colour covers 80% of all lit grass. Check marks 5-8 x 2-4 in #b5bb6e, about 1 per 2-3 tiles. Lobed puffs 12 x 6, pale rim and darker base | Large empty gaps; marks cluster in twos and threes | MEASURED |
| Lawn edge | Two layers of pointed blades: lit grass over #95a16b. Band 11 deep, tips every 3, blades 4-5 tall | Blade height and spacing always vary | MEASURED |
| Path | Bricks 5 x 4 with rounded corners, joints one tone darker, about 4 courses. Edges nibbled, no border | Offset joints, 2-3 tones, odd wide brick | MEASURED |
| Shaded roof | Courses 6-7 apart at top and bottom, 10-11 mid-slope. Tiles 8-11 wide. 5 purple-grey tones | Tone picked per tile; every joint slants differently | MEASURED |
| Lit roof | Same, in cream; courses bow down; ridge cap of thick blocks with a lit top and a darker lip | A few tiles split in half | MEASURED |
| Wall planks | Vertical boards 2-4 wide, 1 tone apart, 1 px dark gaps, set in heavy frames. **In the reference only: our walls are round stacked logs (section 12, rule 3)** | Board width varies | MEASURED |
| Floor and porch planks | About 3 wide, 1 px gaps along the scene angle, short end joints | Joints staggered, light battens cross them | MEASURED |
| Stone | Rounded 5-7 px polygons, 3 tones, 1 px joint | No two stones alike | MEASURED |
| Leaves | Flat mass with about 12 small clumps (3-5 px, light top, dark base) and tiny dark ticks | Irregular scatter, dense middle | MEASURED |
| Cloth | Flat top, one shade tone, faint streaks; folds only at the hem | Uneven drips or scallops | MEASURED |
| Glass | Flat pink #ac5d5e or dark panes, no shine | Panes differ | MEASURED |
| Metal | Barely present: slate greys, 2 tones | - | MEASURED |
| Water | Not in the picture. Proposal: teal ramp, flat, with short check marks like the grass | - | GUESS |

## 7. Characters

No people to measure, so this section began as a **GUESS** built from the rules above. The farmer in the game follows it, and the user approved the result.
- 28 x 14, 2.5 heads. Eyes 1 x 2 in #371811, 3-4 px apart, no whites. No nose; mouth 1 px or none.
- Hair is one solid lump with 3 tones, a 1 px light edge on the right and 2-3 points at the hem.
- Mitten hands 2 x 2, legs 3 wide, feet 4 wide. Simple coat, apron or scarf shapes.
- Outline is a dark version of each part's own colour. Left third of the body in shade.
- To stand out: use teal, cream or red-pink clothing. Those ramps cover only about 5% of the picture, against roughly 30% brown.

## 8. Composition

- MEASURED: void covers 33% of the picture, grass 15%, and the warm brown, stone and roof ramps (lines included) about 40%.
- MEASURED: 150 named items besides void, lawn and fringe. More than half sit on or against the house.
- By eye: the lawn props stand apart with clear grass around each, while the porch overlaps 4-5 layers deep.
- Focal point is the cream roof against the purple roof, then the white boxes and awnings. GUESS.
- The scene is one floating island on a flat void. The point of the island is centred low.

## 9. Mood

Late warm daylight on the object, night-like void behind it. No glow, fog, particles or weather. MEASURED (absence). Accents are rare: teal 1.0%, slate 0.2%, sign blue 0.2%, strong green #686c22 0.2%.

## 10. UI

None in the picture, so this is our own design. As built: frames of round logs with crossed ends, cream paper inside, clipped corners, a pixel font with 7 px capitals and 5 px small letters, pictures up to 13 x 14 in the same ramps. Details under **Game**, at the end.

## 11. Motion

The picture is still, so this is our own design. As built: farmer walks 6 frames at 10 a second and stands with 2 frames at 1.4 a second plus a blink; hens step at 9 a second, cows and sheep at 5, visitors at 7; tree crowns shift 1 px in slow gusts; water glints drift 1 px; ducks bob 1 px; the oven fire flickers and the chimney smokes. Not built: moving awning hem and flags, swinging pots, birds.

## 12. The 10 rules that would ruin the look if broken

1. Light from the upper right: left faces dark and purple, right faces warm.
2. Building angles 30 and 33 deg (steps 2,2,2,1 and 2,1), never plain 2:1.
3. Roofs are thick slabs with blunt ends. Tiles are uneven and edges wobble by a pixel, but eaves never flick upward.
   Our buildings are log cabins: walls of round stacked logs with crossed ends at the corners, heavy beams and posts, deep windows and overhangs. Never flat vertical boards (user, 30 Dec 2026).
   Buildings must stand up: every roof edge rests on a wall, beam or post that can be seen, and a gable spans its wall from corner to corner (user, 30 Dec 2026).
   A floor level is ONE beam at ONE height all the way round, even where two roofs meet. Both roofs stand on it, the attic is behind it (user, 30 Dec 2026).
   Roof edges run past the wall and end in a blunt, rounded tip cut square to the slope. Never stop a roof, beam and floor on the same vertical line: it looks sliced (user, 30 Dec 2026).
4. Outlines are dark colour, 1 px, never black.
5. No outline on ground marks, path or shadows, or on light objects against the void.
6. No empty void and no single-colour lawn: ground is varied everywhere (user, 30 Dec 2026). The flat void and lawn belong to the reference and the first still scene only.
7. Shadows are one flat olive tone, hard-edged, falling left.
8. Every prop over 10 px has 3 or more tones, a light top edge and at least one odd detail.
9. Teal, slate, white and pink stay rare.
10. Nothing mirrored, nothing evenly spaced, no 90 deg corner left unclipped.

## 13. What I am unsure about

- Interiors: none are shown and none are drawn. (Doors, water, menus, night and the character were unsure too; they are now drawn and approved.)
- Whether to keep the 30/33 split. It is real, but it means a sprite cannot simply be flipped to face the other way.
- Counts above about 8 in the inventory are by eye. Box sizes are within 1-2 art px.
- What some porch props are (items 48-52, 56-59). I would replace them with clear objects of the same size and colour.
- The palette fits the real-size image closely (mean error 0.013 in Oklab, 99% under 0.05), but some very small tints were merged.

## 14. Item inventory

Numbers match `inventory_map.png`. Size is the first example of each item.

| # | Item | Count | Size (art px, W x H) | Colour ramps | Corners | Outline | Shading and notes |
|--:|---|--:|---|---|---|---|---|
| 1 | Void backdrop | 1 | 237 x 15 | void #3b282c | none | none | One flat colour. No stars, no gradient |
| 2 | Main roof, shaded slope | 1 | 86 x 108 | roof_shade + #40262e lines | courses curve, tiles wobbly | #40262e | 5 tones placed per tile, no light direction inside a tile |
| 3 | Main roof, left tail | 1 | 64 x 65 | roof_shade | sweeping concave curve | #40262e | Tiles stretch into long smears near the tip |
| 4 | Main roof tile-end row, left | 1 | 34 x 19 | tan, roof_shade | small round nubs | #40262e | About 12 nubs, one light tone and one dark each |
| 5 | Cream ridge cap | 1 | 68 x 50 | roof_lit top 2 tones | clipped tiles | #844c20 joints, none against void | Two tile rows, joints every 7-10 art px |
| 6 | Gable edge trim, cream and tan strips | 1 | 41 x 68 | roof_lit, wood_lit | wobbly | #632c14 | 3 thin strips side by side, broken highlights |
| 7 | Right eave tip | 1 | 34 x 26 | roof_lit, wood_shade | upturned curve, round end | #371811 | About 14 tile ends, light and mid alternate |
| 8 | Cream gable roof, lit slope | 1 | 59 x 86 | roof_lit | courses bow downward | #5d4722 | 3-4 tones, odd tiles darker; right edge fades to a shade tone |
| 9 | Gable roof thick ridge cap | 1 | 58 x 42 | roof_lit #ecd3a4 + #b79b7d underside | clipped blocks | #5d4722 | Top face light, front lip 2 tones darker |
| 10 | Brick chimney | 1 | 24 x 26 | stone_lit, bark, orange | sharp, bricks wobbly | #632c14 | 3 faces: orange cap, red-brown left, bright right |
| 11 | Left gable wall, plank siding | 1 | 57 x 98 | wood_shade | straight verticals | #4e1d1b | Boards 2-4 art px wide, neighbours differ by 1 tone |
| 12 | Left wall trim beams | 4 | 35 x 32 | wood_shade #835550 top edge | straight | #4e1d1b | 1px light top edge, dark lower edge |
| 13 | Left wall window | 1 | 17 x 25 | red_pink #ac5d5e, wood_shade | sharp | #4e1d1b | 4 panes, top pair pink, bottom pair dark |
| 14 | Left eave beam | 1 | 32 x 15 | wood_shade, line | straight | #371811 | 2 tones |
| 15 | Wall bow or bone shape | 1 | 10 x 8 | wood_shade #976c62 | round ends | #4e1d1b | Flat, 2 tones |
| 16 | Wall basket | 1 | 10 x 11 | orange | round | #632c14 | 3 tones, brightest prop on the dark wall |
| 17 | Wall disc | 1 | 6 x 10 | wood_shade, orange | round 1,1 steps | #4e1d1b | 2 tones and a small face-like mark |
| 18 | Small ball under disc | 1 | 4 x 4 | bark | round | none | 2 tones |
| 19 | Blue-violet wall panel | 1 | 8 x 14 | roof_shade | sharp | #40262e | Shaded blue accent |
| 20 | Wall lamp or bottle, stacked | 1 | 6 x 14 | bark, orange | rounded, waisted | #4e1d1b | 3 stacked segments |
| 21 | Grey hood on wall | 1 | 9 x 6 | slate | half dome | #40262e | 2 tones |
| 22 | Dark oval on wall | 1 | 5 x 6 | wood_shade | round | none | 1 tone lower than the wall |
| 23 | Pink-grey curved board behind tree | 1 | 8 x 17 | wood_shade #976c62 | curved top | #4e1d1b | 2 tones |
| 24 | Upper right wall | 1 | 48 x 52 | wood_shade, wood_lit | sharp triangle | #4e1d1b | Planks plus frame |
| 25 | Upper right windows | 2 | 11 x 16 | red_pink, wood_lit | sharp | #4e1d1b | Lattice of 4-6 panes, light sill 1px #e3a577 |
| 26 | Small grey lattice window | 1 | 6 x 8 | slate, line | arched top | #371811 | Grey accent, 5 art px wide |
| 27 | Balcony beams | 3 | 58 x 35 | wood_lit, orange | straight | #632c14 | 3 stacked beams, bright 1px top edge |
| 28 | Porch roof planks, lit | 1 | 88 x 46 | wood_lit, orange | straight | #8e5530 | About 14 planks, 3 art px each, joints offset |
| 29 | Porch roof planks, shaded corner | 1 | 24 x 14 | wood_shade | straight | #5e2c29 | Same planks in shade of the gable |
| 30 | Porch roof cross battens | 3 | 21 x 14 | orange #f4bc6e | sharp | #8e5530 | 1px light line, breaks plank rhythm |
| 31 | Porch roof beam with dentils | 1 | 98 x 42 | bark, line | sharp | #371811 | Small blocks every 3-4 art px along the front |
| 32 | Yellow sack, front | 1 | 20 x 18 | orange | round, lumpy | #632c14 | 5 tones, soft light spot, strokes at the shaded end |
| 33 | Yellow sack, back | 1 | 25 x 17 | orange | round, lumpy | #632c14 | Same recipe, larger |
| 34 | Ribbed jar | 1 | 7 x 11 | leaf, tan | round | #5d4722 | 4 ribs, 3 tones |
| 35 | Round plate | 1 | 10 x 9 | white, plant | round 2,1,1,2 | #371811 | Thick white rim, green-tan centre |
| 36 | Pink framed picture | 1 | 10 x 12 | red_pink, line | sharp | #371811 | Partly hidden; pink 2px frame |
| 37 | Grey hanging funnel | 1 | 8 x 12 | slate | flared | #40262e | 2 tones |
| 38 | Dark counter | 1 | 40 x 30 | wood_shade | sharp | #371811 | Top one tone lighter than front; 7 small front panels |
| 39 | Round dishes in shade | 2 | 14 x 10 | wood_shade | round | #4e1d1b | Low contrast, reads as clutter |
| 40 | White box, left | 1 | 20 x 21 | white | clipped 1px, soft | #844c20, thin | Top L.96, right .88, left .77; 3 lid lines |
| 41 | White box, right | 1 | 22 x 22 | white | clipped 1px, soft | #844c20, thin | Same design, pink left face, small tick marks |
| 42 | Tan crate under white box | 1 | 23 x 19 | tan | sharp | #5d4722 | 2 faces, 2 tones each |
| 43 | Red striped cloth under box | 1 | 12 x 12 | red_pink | loose | #4e1d1b | 3 diagonal stripes |
| 44 | Deck, shaded boards | 1 | 48 x 45 | wood_shade, stone_shade | sharp | #5e2c29 | Boards 5 x 10 art px, purple drift toward the wall |
| 45 | Deck, lit boards | 1 | 42 x 42 | tan, roof_lit | sharp | #88533c | Long slabs, 3 tones |
| 46 | Deck edge trim and corner post | 1 | 38 x 19 | wood_shade, stone_lit | sharp | #371811 | Pale corner cap, step 5 art px high |
| 47 | Orange loaf shape | 1 | 15 x 12 | orange, stone_lit | very round | #632c14 | Light spot upper left, drips along the front |
| 48 | Produce crate | 1 | 34 x 28 | orange, wood_lit | sharp frame | #632c14 | Slatted front, open top |
| 49 | Pale fingers or roots in crate | 1 | 7 x 9 | white, stone_lit | round tips | #844c20 | 3 lobes |
| 50 | Grey ball in crate | 1 | 9 x 9 | slate | round | #40262e | 2 tones |
| 51 | Dark green-grey cloth in crate | 1 | 12 x 10 | slate, line | folded | #40262e | 3 vertical folds |
| 52 | Stacked post | 1 | 13 x 27 | orange, stone_shade | round stones on a dark cube | #632c14 | 3 stones, then cube |
| 53 | Corner flower pot | 1 | 12 x 10 | orange, bark | heart-like | #844c20 | Leaf handle at right |
| 54 | Tan radio | 1 | 8 x 9 | tan, orange | clipped 1px | #632c14 | Dark oval hole |
| 55 | Red shelf under radio | 1 | 14 x 9 | red_pink, tan | round left end | #632c14 | 2 tones and a red stripe |
| 56 | Brown brick crate | 1 | 18 x 16 | stone_lit, red_pink | sharp, woven | #632c14 | Bricks 3 x 2 art px |
| 57 | Grey figurines | 2 | 7 x 14 | white, slate | round | #40262e | Black cap on the taller one |
| 58 | Tan roll on cabinet | 1 | 11 x 10 | tan, roof_lit | round ends | #5d4722 | 2 tones |
| 59 | Tan cabinet | 1 | 16 x 18 | tan, orange | sharp | #5d4722 | 3 x 3 dot panel, tiny feet |
| 60 | Potted cactus | 1 | 12 x 25 | plant, wood_shade | round tips | #5d4722 | 3 arms, 2 greens, light left strip |
| 61 | White awning, front | 1 | 34 x 40 | white | big round, dripping hem | #844c20 against awning, none on void | 3 flat tones, 9 drips along the hem |
| 62 | White awning, back | 1 | 37 x 38 | white | big round, dripping hem | none against void | Cloud-like top edge |
| 63 | Grey-green dots on awnings | 5 | 4 x 3 | grass, slate | round | none | 3-4 art px, only marks on the white |
| 64 | Stall posts and wall | 4 | 6 x 27 | wood_shade, wood_lit | straight | #371811 | Lit strip on the right side of each post |
| 65 | Stall counter goods, yellow and green | 1 | 15 x 11 | orange, plant | lumpy | #632c14 | Small clutter |
| 66 | Blue sign, unreadable text | 1 | 14 x 11 | sign, teal | round ends | #844c20 | Marks look like letters but spell nothing |
| 67 | Stall platform planks | 1 | 40 x 24 | wood_lit, wood_shade | sharp | #371811 | About 11 planks, 3-4 art px each |
| 68 | Back step | 1 | 9 x 15 | wood_lit | sharp | #371811 | 3 planks |
| 69 | Pink box | 1 | 11 x 14 | red_pink, white | clipped 1px | #632c14 | Pale lid overhang; right .76, left .69 |
| 70 | White knob above pink box | 1 | 4 x 2 | slate | round | none | 3 art px |
| 71 | Cream rabbit figure | 1 | 7 x 16 | white, stone_lit | round | #844c20 | Only creature on the ground: 7 x 15 art px |
| 72 | Small blue bag | 1 | 5 x 6 | sign, slate | round | #40262e | 2 tones |
| 73 | Potted flowers | 1 | 9 x 9 | plant, orange | round | #5d4722 | 2 tones each |
| 74 | Pole with flag | 1 | 7 x 28 | wood_lit, bark | round cap | #371811 | Left third dark, right third light |
| 75 | Cloth flag | 1 | 12 x 10 | stone_lit, wood_lit | flared, curled | #371811 | 3 tones |
| 76 | Pole with arms | 1 | 6 x 54 | wood_lit, bark | round cap | #371811 | Same recipe |
| 77 | Cross arms | 3 | 8 x 8 | wood_lit | round ends | #371811 | Slope at the scene angle |
| 78 | Green bulbs | 4 | 4 x 4 | plant, white | round | none | 4 art px, light upper left |
| 79 | Birds | 3 | 4 x 4 | white #ead3b0 | arcs | none | 3-4 art px, 1-2 px thick |
| 80 | Hanging orange pot | 1 | 8 x 13 | orange, bark | round lid, tapered | #632c14 | 4 tones, highlight right of centre |
| 81 | Hanging potted plant | 1 | 8 x 12 | plant, tan | lumpy top | #5d4722 | 3 greens |
| 82 | White beads on string | 4 | 2 x 4 | slate, white | round | none | 2-3 art px |
| 83 | Bare branch and white knob | 1 | 6 x 30 | bark, white | curved | #371811 | Tree cropped by the picture edge |
| 84 | Back fence | 1 | 29 x 40 | wood_lit, bark | round post tops | #371811 | 2 rails, bright 1px top edge |
| 85 | Round bush | 1 | 8 x 8 | leaf | round | #5d4722 | 3 tones, soft shadow left |
| 86 | Bush by back fence, grass blades | 6 | 12 x 8 | grass #95a16b | pointed | none | Blades 4-6 art px tall |
| 87 | Blue canopy | 1 | 50 x 35 | teal | soft round, scalloped hem | #5d4722 above, #6a696f below | Top flat, side 1 tone; faint tan streaks |
| 88 | Canopy scallops | 9 | 48 x 19 | teal #93ada8 | round scallops | #5d4722 | Each about 9-10 art px wide |
| 89 | Canopy poles | 4 | 2 x 37 | wood_shade, line | straight | #371811 | 2-3 art px thick, 2 tones |
| 90 | Yellow under-hem trim | 1 | 17 x 8 | orange, sand | scalloped | #844c20 | Peeks out under the blue |
| 91 | Hanging planters | 2 | 10 x 12 | wood_lit, plant #686c22 | round | #632c14 | Strong green used only here |
| 92 | Cart body | 1 | 44 x 35 | wood_shade | sharp | #371811 | Left side deep purple, right side orange-brown |
| 93 | Cart boxes | 3 | 16 x 14 | wood_shade | sharp | #371811 | Each 1 tone apart |
| 94 | Cart rails and shelves | 2 | 30 x 25 | orange, wood_lit | straight | #632c14 | Light 1px top edges |
| 95 | Jugs and bowls on cart | 4 | 8 x 11 | orange, bark | round | #632c14 | 2-3 tones and one highlight |
| 96 | Cart wheels | 3 | 5 x 6 | line, wood_shade | round | #371811 | 5 art px, pale hub ring |
| 97 | Planks behind cart front | 1 | 13 x 10 | bark, wood_lit | sharp | #632c14 | 4 short boards |
| 98 | Cart cast shadow | 1 | 54 x 42 | grass #9da074 | follows object shape | none | Single flat tone, hard edge, falls left |
| 99 | Ottoman | 1 | 28 x 30 | orange, bark | rounded 2,2,2,1,1,1 | #844c20 | Cushion, slab, 4 stub legs; 5 tones |
| 100 | Ottoman cushion | 1 | 18 x 12 | orange | clipped, soft | #844c20 | Folded front, 1px light line |
| 101 | Sand patches | 2 | 28 x 16 | sand #faeba5 | blobby | none | 1 tone, no edge line |
| 102 | Ground puffs | 7 | 13 x 7 | grass | 2 round lobes | none | About 12 x 6 art px; pale rim, darker base |
| 103 | Grass V marks | 20 | 6 x 3 | grass #b5bb6e | check mark | none | 5-8 x 2-4 art px, spaced 12-30 art px apart |
| 104 | Tiny grass ticks | 14 | 2 x 4 | grass #b5bb6e | 2 x 3 px | none | Single strokes |
| 105 | Brick path, rising right | 1 | 88 x 53 | path | nibbled edge | joints #e1a267 only | Joints one tone darker; bricks 5 x 4 art px |
| 106 | Brick path, falling right | 1 | 120 x 76 | path | nibbled edge | joints #e1a267 only | Same recipe, runs to the island edge |
| 107 | Brick path, top right | 1 | 25 x 19 | path | nibbled edge | joints only | Continues behind the canopy |
| 108 | Loose path stones, left | 1 | 18 x 20 | path, sand | round | #d09761 | Larger rounded stones |
| 109 | Path edge shadow | 2 | 18 x 18 | grass #95a16b | follows path | none | 1-2 art px dark green on the lower left edge |
| 110 | Middle fence | 1 | 28 x 32 | wood_lit, bark | post top 3,5,6 | #632c14 | 3 posts, 2 rails, turns a corner |
| 111 | Lower right fence | 1 | 26 x 34 | wood_lit, bark | post top 3,5,6 | #632c14 | 2 posts, 2 rails that sag 1px |
| 112 | Basket at fence | 1 | 9 x 12 | wood_lit, plant | sharp | #5d4722 | Grey front, green top |
| 113 | Barrel pot | 1 | 8 x 15 | orange, bark | round lid with knob | #632c14 | 3 tones, no cast shadow |
| 114 | Desk with picture | 1 | 30 x 31 | wood_lit, wood_shade | clipped 1px | #632c14 | Tray, back board, 4 legs |
| 115 | Picture on desk | 1 | 8 x 10 | slate, red_pink | sharp | #40262e | White-grey 1px frame, red blur inside |
| 116 | Papers and tool in tray | 3 | 8 x 6 | slate, orange | sharp | #632c14 | Tiny |
| 117 | Low bench desk | 1 | 30 x 26 | wood_lit, wood_shade | sharp, tapered foot | #632c14 | Arch back with dark hole |
| 118 | Twig beside low desk | 1 | 9 x 6 | line | straight | none | 1px line |
| 119 | Slatted bench | 1 | 62 x 54 | wood_lit, bark | round post tops | #632c14 | About 15 back slats, 3 front rails, 3 posts |
| 120 | Stone kiosk | 1 | 34 x 46 | stone_lit, stone_shade | wobbly top, straight sides | #632c14 | Left face purple, right face warm |
| 121 | Kiosk stone pattern | 40 | 23 x 38 | stone_lit | rounded polygons | #88533c | Stones 5-7 art px, 3 tones mixed |
| 122 | Kiosk yellow disc | 1 | 6 x 8 | tan, orange | round | #40262e | 2 tones |
| 123 | Kiosk picture plaque | 1 | 7 x 9 | slate | sharp | #40262e | Pale frame, 3 grey tones |
| 124 | Heart poster | 1 | 14 x 22 | sand, orange | clipped 1px | #632c14 | Cream sheet, orange heart, 4 corner pins |
| 125 | Kiosk base slab | 1 | 36 x 20 | stone_lit #ecd3a4, stone_shade | rounded front | #88533c | Light top, brick rim |
| 126 | Purple rock by kiosk | 1 | 7 x 6 | stone_shade | round | #40262e | 2 tones |
| 127 | Table | 1 | 30 x 24 | wood_lit, wood_shade | clipped 1px | #632c14 | Top, right apron, purple left apron, 4 legs |
| 128 | Basket on table | 1 | 12 x 14 | stone_lit | round | #632c14 | Handle, 4 tones |
| 129 | Jug with blue mouth | 1 | 8 x 10 | stone_lit, slate #aa9da8 | round | #632c14 | Only cool accent on the lawn's left side |
| 130 | Sticks on table | 1 | 8 x 8 | wood_shade | round ends | #371811 | 2 logs |
| 131 | Bucket on stump | 1 | 12 x 22 | bark, wood_lit | round rim | #371811 | Dark fruit on top |
| 132 | Wooden slab | 1 | 20 x 22 | orange, wood_lit | clipped | #632c14 | Light top, thin front board, wedge legs |
| 133 | Big tree crown | 1 | 40 x 46 | leaf | 8-9 round lobes | #5d4722 | 2 flat tones: left third dark, rest light, wavy border |
| 134 | Crown highlights | 12 | 5 x 4 | leaf #d2cb72 | clumps | none | 3-5 art px, light top and dark base |
| 135 | Tree trunk | 1 | 26 x 24 | bark, wood_lit | curved, forked | #371811 | 5 branches, bright stroke right of centre |
| 136 | Gourd hanging in tree | 1 | 8 x 10 | bark, orange | round | #632c14 | 3 tones, highlight lower right |
| 137 | Tree cast shadow | 1 | 24 x 9 | grass #9da074 | soft blob shape | none | Falls left |
| 138 | Trunk at left edge | 1 | 4 x 21 | bark, tan | round | #632c14 | Second tree or post, cropped |
| 139 | Grey rocks and purple earth | 1 | 16 x 23 | slate, wood_shade | round | none | 3 tones, low contrast |
| 140 | Lettered sign board | 1 | 26 x 33 | wood_shade, wood_lit | sharp, scroll top | #371811 | Raised pseudo letters in 2 rows |
| 141 | Yellow ball on sign | 1 | 6 x 5 | orange | round | #632c14 | 2 tones |
| 142 | Olive plants on post | 2 | 6 x 5 | plant | round | #5d4722 | 2 tones |
| 143 | Bed box | 1 | 32 x 24 | wood_shade, stone_shade | sharp | #371811 | Dark side, open top |
| 144 | Pale cloth in bed | 2 | 14 x 8 | white, stone_lit | wavy | #40262e | 2 tones |
| 145 | Blue pillow | 1 | 9 x 8 | slate | pointed oval | #40262e | 3 diagonal strokes |
| 146 | Lawn patch with bright leaves | 1 | 12 x 6 | grass, plant | blobby | none | Small bright spot |
| 147 | Orange flower on post | 1 | 6 x 14 | orange, wood_lit | petals | #632c14 | 8 petals, 6 art px wide |
| 148 | Flower planter | 1 | 12 x 18 | plant, orange, wood_shade | lumpy | #5d4722 | Leaf mass on a dark box |
| 149 | Blue slope behind house | 1 | 12 x 14 | slate, red_pink | sharp | #40262e | Cropped; reads as another roof |
| 150 | Brown planks behind house | 1 | 12 x 15 | wood_shade, tan | sharp | #371811 | Cropped |
| 151 | Island lawn | 1 | 237 x 180 | grass #dde68d | see fringe | none | 80% of lit grass is one single colour |
| 152 | Prop cast shadows | 9 | 30 x 15 | grass #9da074 | follow object | none | One flat tone, left side only |
| 153 | Grass fringe | 1 | 237 x 92 | grass #95a16b | pointed blades | none | Band 11 art px deep, tips every 3 art px, 4-5 art px tall |

## Full map (added 30 December 2026)

The user asked for no dead space and ground that is "not one continuous green block". These rules are my own design, not measured from the reference, which shows one island of flat lawn.

- The map is 640 x 400 at the same zoom. Ground reaches every edge. No void, no grass fringe.
- Twelve surfaces: meadow, clover, tall grass, dry grass, forest floor, dirt, tilled soil, flagstone, cobble, shore, water, orange brick. Each uses its own palette tones and its own hand-drawn marks.
- Each grass has three main tones in uneven patches, with smaller patches one tone up or down. Tones meet along ragged blades, never a smooth line and never a blend.
- Grass overhangs bare ground with a dark lip on the far side and a thin dark line on the near side.
- Water sits 4 px lower than land: an earth face shows on the far bank only.
- The brick road is worn: swapped, missing and mossy bricks, more of them further from the shop.
- Flowers grow in drifts of one or two colours, as single stems. No outlined flower clumps.
- `tools/check.py` reports the largest share of one colour in any 40 x 40 block of ground. Keep the typical block under 40%.

## Game (added 30 December 2026)

**Pixels.** The canvas is drawn at art size and enlarged by one whole number for the whole screen: art, text and menus share one pixel size. Nothing is rotated, stretched or faded. A falling tree is its own pixel rows, each moved by whole pixels. Fades and light edges are 4 x 4 dot patterns, never half-clear pixels.

**Farmer.** 28 px tall, four facings. Per facing: 2 standing frames, a blink, 6 walking, 3 each for axe, hoe and hammer (back, up, down), 2 for the can, 1 sowing, 1 drinking. When something hides the farmer, a one-pixel cream outline shows through.

**Buildings the player makes** follow the house: round logs, one straight roof slope, thick posts under every roof edge, tan tiles.

**Evening and night** swap each of the 84 colours for another of the 84 (`tools/nightfall.py`). Evening is worked out from a warm shift. Night is chosen by hand: cool blue-grey grass, dark plum logs that still show each log, dark olive leaves, and a pond lighter than the grass. An automatic night made the pond and grass the same grey. Lamps, the oven, the windows and the farmer show the evening colours inside a dotted circle.

**Shadows** are stamped once as a single shape in the ground's own darker tones, so they never double up.

**Guide arrow.** One 14 px yellow arrow, drawn four times (down, up, left, right) so the light stays at the upper right. It waits at the screen edge when the goal is out of view.

**Menus.** Log frames with crossed ends, cream paper, dark plank boards for the counters. Edges are repeated, never stretched. Capitals are 7 px, small letters 5 px. Tool pictures stand upright so axe, hoe and hammer differ by the shape of the head.

## Island (added 31 December 2026)

**Height.** The land is flat. No terraces, steps or ledges (user, 31 December 2026). Only Fire Mountain rises, 226 px high. Never cut its height into even levels: seen from the side they become rings, which are terraces again.

**Flat ground stays interesting** through what lies on it: soil patches, grass, flowers, stones, woods with clearings, streams, trails. Water has a bank with stones and plants. Shores take turns: sand, or rough rock of the kind that lies there.

**Spread the big things.** Two fallen trees never lie within 9 tiles of each other.

**Lava slopes** are tongues that ran downhill, with steep sides and blunt ends, plus loose crags and ramps. A ridge reads by three things: a lit edge, shade behind it, and paler land beyond. Made in `tools/island_slopes.py`.

**What looks like a rock wall on lava stops you.** One mask is used for drawing, walking and planting. Up to 17 px can be hopped. Keep trees and boulders a body's width away from a wall, or the corner becomes a trap.

**Cliffs break like their rock.** Lava stands in columns, reef limestone lies in flat beds, granite is rounded blocks, earth is soft with stones and roots. Never one brick pattern for all.

**Trees.** Each kind has its own outline: oak wide and low, beech tall and pale, cedar a narrow cone of hanging shelves, black pine flat plates, bamboo many thin poles, willow hanging strands. Leave room around the crown so no edge is cut off.

**Rocks** are lumps with a broken foot, half sunk in grass. No flat bottoms, no even teeth on top.

**In sight.** Nothing tall stands in front of a landmark, a trail or the spot where the player arrives. Compare positions on the screen, with height counted.

**Trees in front of the player** fade: leaves almost gone, a thin line for the crown, the trunk solid. Every mixed colour is rounded to one of the 84. Never hide the player behind an outline alone (user, 31 December 2026).

**Things you can take** (`tools/art_gather.py`). Small, with one dark outline around the whole thing, never around each stem or leaf inside it. Nettles are one leafy clump with broad drooping leaves: outlined stem by stem they turn into little fir trees. Osiers are a fan of brown rods on a knotty foot. Stones are blue-grey and smooth, so they differ from the brown boulders you cannot take. A thing within reach gets a thin pale edge and a wooden label.

**Cut and piled.** A stump shows a pale cut top. Piles grow with the number of logs, up to 6, ends towards the viewer: pine reddish, oak dark, bamboo green. The falling tree is the tree's own drawing, turned pixel by pixel without mixed colours. Logs never land behind a bush or against a trunk.

**Sea.** A few short swells on one calm colour. Pale bands and a broken white line follow the shore.

**Night** has no glow without a lamp. The farmer alone keeps the evening colours, so you can find them.
