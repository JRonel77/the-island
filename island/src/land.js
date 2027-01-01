// ---------- clearing land: rocks, bushes, and whole patches you mark with pegs and cord. Numbers: tools/island_clear.py
const CLEAR = D.clear, isRock = o => CLEAR.kinds.includes(o.k), isBush = o => o.k === 'shrub' || o.k === 'scrub', isHeap = o => o.k === 'vine' && /[14]$/.test(o.n), rockOf = o => CLEAR.rock[+/\d$/.exec(o.n)[0]];
for (const k of CLEAR.kinds) WHAT[k] = { i: 'cobble', land: 1, name: 'Rock' }; for (const k of ['shrub', 'scrub']) WHAT[k] = { i: 'stick', land: 1, name: 'Bush' };
const cutter = () => S.bag.blade || S.bag.stone_axe || S.bag.copper_axe;
// what a rock, a bush or any dug-out place looks like today. True when that is all there is to say about it
function landDress(o) {
  if (o.r && !isTree(o)) clearGround(o); if (S.dug[o.id]) { [o.f, o.sh, o.w, o.tree] = o.was; o.cut = o.hide = true; return true; } if (!WHAT[o.k].land) return false;
  [o.f, o.sh, o.w, o.tree] = o.was; o.hide = !!o.under; o.cut = false; if (isRock(o)) { if (S.grub[o.id] && F['k_' + o.n]) o.f = F['k_' + o.n]; return true; }
  if (S.got[o.id] !== undefined) { if (o.under) S.got[o.id] = S.day; if (S.day - S.got[o.id] >= CLEAR.bush.back) delete S.got[o.id]; else { o.cut = true; o.f = F.c_bush; o.sh = null; } } return true;
}
// dry wood within reach, in kilos, and burning it: small sticks first
const dryWood = () => Object.entries(H.wood).reduce((a, [k, kg]) => a + (IT[k] ? Math.floor(count(k)) * kg : 0), 0);
function burnWood(kg) { for (const [k, w] of Object.entries(H.wood).sort((a, b) => a[1] - b[1])) { if (!IT[k]) continue; const n = Math.min(Math.floor(count(k)), Math.ceil(kg / w - 1e-6)); if (n > 0) { spend(k, n); kg -= n * w; } if (kg <= 0) return; } }
const rockLeft = o => rockOf(o).min - (S.grub[o.id] || 0), span = m => m >= 90 ? hours(m) : R(m) + ' min';
function landWord(o) {
  if (isBush(o)) return S.bag.shovel ? { s: 'Dig out the bush   ' + R(CLEAR.bush.dig * slow()) + ' min', ok: true, calm: true } : cutter() ? { s: 'Cut the bush   ' + R(CLEAR.bush.cut * slow()) + ' min', ok: true, calm: true } : { s: 'Bush. Needs a stone knife.', ok: false, dull: true };
  const q = rockOf(o); if (!S.bag.shovel) return { s: 'Rock. Needs a shovel.', ok: false, dull: true }; if (q.fire && !S.grub[o.id] && dryWood() < q.fire) return { s: 'Big rock. Needs ' + q.fire + ' kg of dry wood.', ok: false, calm: true };
  return { s: (q.fire ? S.grub[o.id] ? 'Break the cracked rock   ' : 'Heat and break the rock   ' : 'Dig out the rock   ') + span(rockLeft(o) * slow()), ok: true, calm: true };
}
function landUse(o) {
  if (isBush(o)) { if (S.bag.shovel) return digOut(o); if (!cutter()) { say('You need a stone knife to cut it.', 3); sound('no'); return false; } look(o.u - P.u, o.v - P.v); P.act = { kind: 'kneel', t: 0, d: .9, min: CLEAR.bush.cut * slow(), done() { S.got[o.id] = S.day; dress(o); layNear('stick', CLEAR.bush.sticks, o); sound('cut'); chips(6, o.x, o.y - o.z - 5, ['gr0', 'gr3', 'pl2']); if (!S.did.bush) { S.did.bush = S.day; say('The roots stay in the ground, so it grows again. A shovel digs it out for good.', 5); } } }; return true; }
  if (!S.bag.shovel) { say('You need a shovel to get under it: C, Tools.', 4); sound('no'); return false; } const q = rockOf(o); if (!q.fire || S.grub[o.id]) return breakRock(o);
  if (dryWood() < q.fire) { say('Too big to lever out. Heat cracks it: bring ' + q.fire + ' kg of dry wood, sticks or logs.', 5); sound('no'); return false; } if (raining()) { say('The rain would put the fire out.', 3); sound('no'); return false; }
  look(o.u - P.u, o.v - P.v); P.act = { kind: 'kneel', t: 0, d: 1, min: 10 * slow(), done() { sound('fire'); P.act = { kind: 'sit', t: 0, d: 3, min: q.min / 2 - 10, hot: o, done() { burnWood(q.fire); S.grub[o.id] = q.min / 2; dress(o); sound('knap'); chips(14, o.x, o.y - o.z - 8, ['rl3', 'rl1', 'wh1', 'or4']); if (!S.did.crack) { S.did.crack = S.day; say('The hot skin of the rock swells, the cold inside does not. It cracks.', 5); } breakRock(o); } }; } }; return true;
}
function breakRock(o) { // in turns of an hour, like a stump
  const q = rockOf(o), left = rockLeft(o), w = Math.min(60, left); look(o.u - P.u, o.v - P.v); P.act = { kind: q.fire ? 'build' : 'dig', t: 0, d: clamp(.9 + w * .03, 1.1, 2.6), min: w * slow(), hard: 1, done() {
    S.grub[o.id] = (S.grub[o.id] || 0) + w; sound('knap'); chips(10, o.x, o.y - o.z - 5, ['rl3', 'rl1', 'sk1', 'wh1']); if (rockLeft(o) > .1) { dress(o); if (tired()) say('You are too worn out to go on. What is done stays done.', 4); else breakRock(o); return; }
    delete S.grub[o.id]; S.dug[o.id] = S.day; dress(o); sound('fall'); layNear('cobble', q.n, o); if (!S.did.rock) { S.did.rock = S.day; say(q.n + ' good stones. The place is free and stays free.', 5); } } }; return true;
}
// lies beside the place it came from; while you clear a patch it goes straight to the edge
function layNear(k, n, o) { if (P.clear) return void layEdge(P.clear, k, n); const q = clearSpot(o.u, o.v, 2, .3) || [P.u, P.v]; lay(k, n, q[0], q[1]); }

// ---------- a marked patch
const sizeOf = b => CLEAR.patch[b.k], within = (b, u, v, m = 0) => Math.abs(u - b.u) <= sizeOf(b) / 2 + m && Math.abs(v - b.v) <= sizeOf(b) / 2 + m, isPatch = b => !!CLEAR.patch[b.k], KEEPERS = { reed: 'Reeds grow here. You will need them.', wonion: 'Wild onions grow here. Leave them.', ore: 'Green stone lies here. Leave it.', clam: 'Clams live here.', pool: 'Too wet here.', shingle: 'Nothing but stones.', giant: 'The old tree stands here.', greatoak: 'The old tree stands here.' };
for (const k in CLEAR.patch) if (IT[k]) { const n = CLEAR.patch[k]; BUILD[k] = { size: [n, n], flat: 1, solid: [], grid: 1, land: 1, place: (u, v) => patchPlace(k, u, v), look: () => 'cord' + n, menu: patchMenu, strips: patchStrips }; }
function patchPlace(k, u, v) {
  const b = { k, u, v }, h = sizeOf(b) / 2, z = hgt(u, v); for (let y = -h; y <= h + .01; y += .25) for (let x = -h; x <= h + .01; x += .25) { const g = ground(u + x, v + y); if (wet(g) || g === BAR || g === STREAM || KIND[g] === 'pool') return 'Too wet here.'; if (crag(u + x, v + y) || Math.abs(hgt(u + x, v + y) - z) > 5) return 'The ground is not level.'; }
  for (const q of S.built) { if (q.room !== undefined) continue; const [U, V] = area(q), a = U ? U / 2 : BUILD[q.k].r, c = U ? V / 2 : a; if (Math.abs(q.u - u) < a + h && Math.abs(q.v - v) < c + h) return isPatch(q) ? 'You have marked this already.' : nameOf(q) + ' stands here.'; }
  for (const o of still) { const d = Math.hypot(Math.max(0, Math.abs(o.u - u) - h), Math.max(0, Math.abs(o.v - v) - h)) - o.r; if (d > (o.r ? .12 : .21) || S.dug[o.id]) continue; if (!o.id) { if (o.r || /^(vent|nest)/.test(o.n)) return 'Not here.'; continue; } if (KEEPERS[o.k] && !(WOODS.never.includes(o.k) && o.cut)) return KEEPERS[o.k]; if (WHAT[o.k].no) return 'Not here.'; } return '';
}
// everything in a patch that has to go: trees, stumps, rocks, bushes, and what can be picked up
function patchThings(b) { const h = sizeOf(b) / 2, L = []; for (const Q of spots.values()) for (const o of Q) if (!S.dug[o.id] && Math.abs(o.u - b.u) < h + 1 && Math.abs(o.v - b.v) < h + 1 && Math.hypot(Math.max(0, Math.abs(o.u - b.u) - h), Math.max(0, Math.abs(o.v - b.v) - h)) < (o.r ? o.r + .12 : .21)) L.push(o); return L; }
const patchPiles = b => S.drop.filter(q => !q.tow && within(b, q.u, q.v, .2) && !(q.ready > now())), GRASS = { meadow: 1, clover: 1, tall: 1, dry: 1, forest: 1, needle: 1, moss: 1, litter: 1, mud: 1, ash: 1, red: 1 };
const loadsOf = q => Math.max(1, Math.ceil(q.n * IT[q.k].kg / cap() - 1e-6)), rowAt = (b, i) => b.v - sizeOf(b) / 2 + i + .5;
function rowMin(b, i) { let n = 0; const w = sizeOf(b); for (let x = 0; x < w; x++) { const u = b.u - w / 2 + x + .5, v = rowAt(b, i); if (GRASS[KIND[ground(u, v)]] && !bareAt(u, v)) n++; } return n * CLEAR.turf; }
// what one thing in a patch costs, in minutes, and why it cannot be done now
function chore(o) {
  if (isRock(o)) { const q = rockOf(o); return { min: rockLeft(o), why: !S.bag.shovel ? 'shovel' : q.fire && !S.grub[o.id] ? dryWood() < q.fire ? 'wood' : raining() ? 'rain' : '' : '' }; } if (isBush(o)) return { min: CLEAR.bush.dig, why: S.bag.shovel ? '' : 'shovel' };
  if (isTree(o)) { const up = o.k === 'vine' ? hewn(o) === undefined && !isHeap(o) : !o.cut, w = o.k === 'vine' ? WHAT.vinetree : WHAT[o.k]; return { min: (up ? cost(w) : 0) + digMin(o) - (S.grub[o.id] || 0), why: up && !S.bag[axeOf(w)] ? w.tool : S.bag.shovel ? '' : 'shovel' }; } return { min: o.cut || o.hide ? 0 : CLEAR.loose, why: '' };
}
// all the work that is left, with the walking to and fro
function patchMin(b) { let m = 0; const s = slow(); for (const o of patchThings(b)) m += chore(o).min * s + (isTree(o) && !o.cut ? 24 : o.r ? 10 : 6); for (const q of patchPiles(b)) m += loadsOf(q) * CLEAR.carry * s + 5; for (let i = b.rows || 0; i < sizeOf(b); i++) m += rowMin(b, i) * s + 6; return m; }
const WHYNOT = { shovel: 'a shovel', wood: 'dry wood to heat a big rock', rain: 'dry weather to heat a big rock', stone_axe: 'a stone axe', copper_axe: 'a copper axe', far: 'another way to get there' };
function patchText(b) {
  const n = {}; for (const o of patchThings(b)) { const k = isRock(o) ? 'rock' : isBush(o) ? 'bush' : isTree(o) ? o.cut && hewn(o) !== undefined ? 'stump' : isHeap(o) ? 'vine heap' : treeName(o) : o.k === 'fallen' ? 'rotten log' : 'small thing'; if (o.k === 'bamboo') n.bamboo = (n.bamboo || 0) + 1; else n[k] = (n[k] || 0) + 1; }
  const L = Object.entries(n).sort((x, y) => y[1] - x[1]).map(([k, i]) => i + ' ' + (i === 1 || k === 'bamboo' ? k : k === 'bush' ? 'bushes' : k === 'beech' ? 'beeches' : k + 's')), need = [...new Set(patchThings(b).map(o => chore(o).why).filter(Boolean))].map(k => WHYNOT[k]), m = patchMin(b); return (L.length ? 'Still in it: ' + L.join(', ') + '. ' : 'Only grass is left. ') + 'About ' + hours(m) + ' of work.' + (need.length ? ' You need ' + need.join(', and ') + '.' : '');
}
function patchMenu(b) { return { title: nameOf(b), text: patchText(b), rows: [row(b.k, 'Clear it', 'any key stops you', true, () => { menu = null; P.clear = b; P.skipped = new Set(); P.why = new Set(); }), row('hand', 'Pull out the pegs', 'you get them back', true, () => { menu = null; unmark(b); say('The cord is off. What you have cleared stays clear.', 3); })] }; }
function unmark(b) { S.built.splice(S.built.indexOf(b), 1); if (b.rows) S.land.push([b.u, b.v, sizeOf(b), b.rows]); for (const [k, n] of Object.entries(recipe(b.k).use)) { if (fits(k) >= n) gain(k, n, P.u, P.v); else layEdge(b, k, n); } if (P.clear === b) P.clear = null; paintLand(); raise(); sound('pick'); save(); }
// the cord lies on the grass, so everything in the patch stands in front of it; the pegs stand
function patchStrips(b, one) { const h = sizeOf(b) / 2, far = FY(b.u + h, b.v - h); return [{ ...one, f: F['cord' + 2 * h], y: far - 9, flat: one.y, soil: 1, inside: 1 }, ...[[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([x, y]) => ({ ...one, f: F.peg, x: R(SX(b.u + x * h, b.v + y * h)), y: FY(b.u + x * h, b.v + y * h), z: hgt(b.u + x * h, b.v + y * h), inside: 1 }))]; }
// the nearest free place just outside the cord, on a pile of the same kind if there is one
function edgeSpot(b, k) {
  const h = sizeOf(b) / 2, taken = (u, v) => S.built.some(q => q !== b && isPatch(q) && within(q, u, v, .3)), p = S.drop.filter(q => q.k === k && !q.tow && !q.wait && !(q.ready > now()) && !within(b, q.u, q.v, .2) && within(b, q.u, q.v, 1.6)).sort((x, y) => Math.hypot(x.u - P.u, x.v - P.v) - Math.hypot(y.u - P.u, y.v - P.v))[0]; if (p) return [p.u, p.v]; let best = null, bd = 1e9;
  for (const out of [.6, 1.1, 1.6]) { for (let i = 0; i < 4; i++) for (let t = -h; t <= h; t += .5) { const [u, v] = [[t, h + out], [-h - out, t], [h + out, t], [t, -h - out]][i], x = b.u + u, y = b.v + v; if (test(x, y, hgt(x, y)) || solid(x, y, .3) || ground(x, y) === BAR || KIND[ground(x, y)] === 'pool' || builtOver(x, y) || taken(x, y) || S.drop.some(d => Math.hypot(d.u - x, d.v - y) < .65)) continue; const d = Math.hypot(x - P.u, y - P.v) + i * .8 + (dimAt(x, y) ? 6 : 0); if (d < bd && direct(x, y, x - Math.sign(u) * (Math.abs(u) > h ? out : 0), y - Math.sign(v) * (Math.abs(v) > h ? out : 0))) { bd = d; best = [x, y]; } } if (best) return best; } return [P.u, P.v];
}
function layEdge(b, k, n, age = 0) { const q = edgeSpot(b, k); lay(k, n, q[0], q[1], 0, age); }
// go there, then do it. What you cannot reach is left for later
function goThen(t, fn, id) {
  const g = t.free ? [t.u, t.v] : standFor(t), r = route(P.u, P.v, ...g, 26000); P.goal = null; P.skip = P.stuck = P.again = 0; P.path = r.path.slice(1); const end = P.path.length ? P.path[P.path.length - 1] : [P.u, P.v]; if (direct(...end, ...g)) P.path.push(g);
  P.then = () => { if (Math.hypot(t.u - P.u, t.v - P.v) - (t.r || 0) > (t.free ? 2.6 : REACH + .3)) { P.skipped.add(id); P.why.add('far'); return; } P.at = null; if (fn() === false) P.skipped.add(id); }; if (!P.path.length) { const f = P.then; P.path = P.then = null; f(); }
}
function takeIt(o) { // a loose thing or a plant: pulled up, and laid at the edge
  const b = P.clear, w = WHAT[o.k]; look(o.u - P.u, o.v - P.v); P.act = { kind: 'kneel', t: 0, d: .5, min: CLEAR.loose * slow(), done() { const n = o.cut || o.hide ? 0 : w.n; if (o.k === 'vine') S.got[o.id] = S.day; else { S.dug[o.id] = S.day; delete S.got[o.id]; } dress(o); if (n && IT[w.i]) layEdge(b, w.i, n); sound('pick'); chips(4, o.x, o.y - o.z - 4, ['gr0', 'gr3', 'wl2']); } }; return true;
}
function stopClear() { if (!P.clear) return; P.clear = null; if (P.then) P.path = P.then = null; }
function patchStep() { // the next thing to do in the patch you are clearing
  const b = P.clear; if (!b || P.act || P.path || P.hop || menu || fade || mode !== 'play') return; if (!S.built.includes(b)) { P.clear = null; return; } if ([...busy].some(o => o.fall)) return; if (tired()) { P.clear = null; say('You are too worn out to go on. What is done stays done.', 4); return; }
  const L = patchThings(b), far = o => Math.hypot(o.u - P.u, o.v - P.v) - (o.r || 0); for (const o of L) if (!o.r && (o.cut || o.hide) && !isBush(o)) { S.dug[o.id] = S.day; delete S.got[o.id]; dress(o); }
  const can = L.filter(o => !S.dug[o.id] && !P.skipped.has(o.id)).sort((x, y) => far(x) - far(y)); for (const o of can) { const c = chore(o); if (c.why) { P.why.add(c.why); continue; } const vines = o.k === 'vine' && !o.cut; return void goThen(o, () => vines || !o.r ? isBush(o) ? digOut(o) : takeIt(o) : o.k === 'fallen' ? takeIt(o) : isRock(o) ? landUse(o) : o.cut && !(o.k === 'vine' && hewn(o) === undefined && !isHeap(o)) ? digOut(o) : use(o), o.id); }
  if (S.drop.some(q => q.wait)) return; const q = patchPiles(b).filter(q => !P.skipped.has(q)).sort((x, y) => far(x) - far(y))[0]; if (q) return void goThen(q, () => { const n = loadsOf(q); P.act = { kind: 'kneel', t: 0, d: clamp(.4 + n * .15, .5, 1.6), min: n * CLEAR.carry * slow(), done() { const i = S.drop.indexOf(q); if (i < 0) return; S.drop.splice(i, 1); layEdge(b, q.k, q.n, q.age || 0); sound('pick'); } }; return true; }, q);
  const rest = patchThings(b); if (rest.length) { P.clear = null; const w = [...new Set(rest.map(o => chore(o).why || 'far'))]; say('Stopped. To go on you need ' + w.map(k => WHYNOT[k]).join(', and ') + '.', 6); sound('no'); return; }
  b.rows = b.rows || 0; if (b.rows >= sizeOf(b)) return landDone(b); const v = rowAt(b, b.rows), w = sizeOf(b), m = rowMin(b, b.rows), side = b.rows % 2 ? 1 : -1; goThen({ u: b.u + side * (w / 2 - 1), v, free: 1 }, () => { look(-side, 0); P.act = { kind: 'dig', t: 0, d: m ? clamp(.6 + m * .03, .8, 1.8) : .3, min: Math.max(1, m) * slow(), hard: 1, done() { b.rows++; paintLand(); sound('cut'); for (let i = 0; i < w; i++) chips(3, SX(b.u - w / 2 + i + .5, v), FY(b.u - w / 2 + i + .5, v) - hgt(b.u, v) - 2, ['gr0', 'gr3', 'ta1', 'ws2']); if (b.rows >= w) landDone(b); } }; return true; }, 'row' + b.rows);
}
function landDone(b) { const w = sizeOf(b); P.clear = null; unmark(b); sound('found'); say('Clear and level, ' + w + ' by ' + w + ' paces. Nothing grows back here.' + (S.did.land ? '' : ' Build on it, or dig beds in half the time.'), 6); S.did.land = S.did.land || S.day; save(); }

// ---------- bare earth: the ground itself is painted anew, so shadows, rain and night fall on it like everywhere else
let turned = new Map();
const landList = () => [...S.land, ...S.built.filter(b => isPatch(b) && b.rows).map(b => [b.u, b.v, sizeOf(b), b.rows])];
const inRows = ([a, b, w, n], u, v) => u >= a - w / 2 && u < a + w / 2 && v >= b - w / 2 && v < b - w / 2 + n, bareAt = (u, v) => landList().some(q => inRows(q, u, v));
const grain = (x, y, s) => { let h = Math.imul(x | 0, 374761393) + Math.imul(y | 0, 668265263) + Math.imul(s, 1274126177) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; }, soft = (x, y, s) => { const a = Math.floor(x), b = Math.floor(y), p = x - a, q = y - b, f = t => t * t * (3 - 2 * t), P_ = f(p), Q = f(q); return (grain(a, b, s) * (1 - P_) + grain(a + 1, b, s) * P_) * (1 - Q) + (grain(a, b + 1, s) * (1 - P_) + grain(a + 1, b + 1, s) * P_) * Q; };
// colours from dark to light, then stones and straw, for each kind of soil
const EARTH = { loam: ['ws2', 'ta0', 'ta1', 'ta2', 'rl2', 'lf4'], ash: ['rs2', 'rs3', 'rs4', 'rl0', 'sk1', 'ta1'], red: ['rp0', 'ta0', 'ta1', 'or1', 'rl3', 'ta2'] };
function paintLand() {
  for (const [i, c] of turned) G[i] = c; turned = new Map(); const L = landList(); for (const o of still) if (!o.id) { const bare = !o.r && /^(grass|fern|flower)/.test(o.n) && bareAt(o.u, o.v); if (bare !== !!o.bare) { o.bare = bare; o.hide = bare || !!o.under; } } if (!L.length) return;
  const hole = (u, v) => { const j = .13; for (const q of L) if (inRows(q, u, v)) { const e = (soft(u * 5, v * 5, 5) - .5) * .5 + .02; for (const [a, b] of [[e + j, 0], [-e - j, 0], [0, e + j], [0, -e - j]]) if (!L.some(q => inRows(q, u + a, v + b))) return false; return true; } return false; };
  for (const [a, b, w, n] of L) { const X0 = R(SX(a - w / 2, b - w / 2)) - 1, X1 = R(SX(a + w / 2, b - w / 2 + n)) + 1, Y0 = R(FY(a + w / 2, b - w / 2) - hgt(a, b)) - 6, Y1 = R(FY(a - w / 2, b - w / 2 + n) - hgt(a, b)) + 6; for (let y = Y0; y <= Y1; y++) for (let x = X0; x <= X1; x++) {
    const i = y * GW + x; if (turned.has(i) || G[i] > 83) continue; const [u, v] = UV(x, y + HM[i] - 4); if (!hole(u, v)) continue; const k = KIND[ground(u, v)]; if (!GRASS[k]) continue; const [u1, v1] = UV(x, y - 1 + HM[i] - 4), top = !hole(u1, v1), E = EARTH[k === 'ash' ? 'ash' : k === 'red' ? 'red' : 'loam'];
    // broad damp and dry patches, small clods, then single stones and bits of straw
    const t = soft(u * 1.3, v * 1.3, 1) * .5 + soft(u * 4, v * 4, 2) * .32 + soft(x / 3, y / 2, 3) * .30, r = grain(x, y, 4), c2 = grain(x >> 1, y, 6); let c = t < .40 ? 1 : t < .70 ? 2 : 3; if (c2 < .07) c = Math.max(0, c - 1); else if (c2 > .95) c = Math.min(3, c + 1); if (r < .006) c = 4; else if (r > .993) c = 5; turned.set(i, G[i]); G[i] = C[E[top ? 0 : c]]; } }
}
function landBegin() { S.land = (S.land || []).filter(q => q.length === 4); P.clear = null; paintLand(); }
// flames while a rock is heated, drawn in front of it
function landFire(S2) { const a = P.act; if (!a || !a.hot) return; const o = a.hot, big = rockOf(o).min > 90 ? 2 : 1; S2.push({ y: o.y + (big > 1 ? 5 : 3), x: o.x, z: o.z, f: F['blaze' + big + '_' + Math.floor(clock * 8) % 3], top: 6 }); if (Math.random() < .25) parts.push({ x: o.x + rnd(-8, 8), y: o.y - o.z - rnd(14, 24), vx: rnd(0, 6), vy: rnd(-18, -9), g: -2, c: pick(['wh0', 'rl2', 'rl1']), t: 0, d: rnd(.8, 1.6), s: pick([1, 2]) }); }
