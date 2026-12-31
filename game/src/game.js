'use strict';
// Pear Tree Farm. One canvas at art resolution, scaled by a whole number. Every sprite lands on whole pixels.
const MW = 640, MH = 400, C = D.C, F = D.f;
const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const SX = (u, v) => 146 + 14 * u + 12 * v, SY = (u, v) => 249 - 8 * u + 8 * v;
const UV = (x, y) => { x -= 146; y -= 249; return [(8 * x - 12 * y) / 208, (8 * x + 14 * y) / 208]; };
const clamp = (x, a, b) => x < a ? a : x > b ? b : x, R = Math.round, rnd = (a, b) => a + Math.random() * (b - a), pick = a => a[Math.random() * a.length | 0];
const key = (u, v) => u + ',' + v;

// ---------- pictures: day, dusk and night are palette swaps made once at the start
const rgb = D.pal.map(h => [parseInt(h.slice(1, 3), 16), parseInt(h.slice(3, 5), 16), parseInt(h.slice(5, 7), 16)]);
const lookup = new Map(rgb.map((c, i) => [c[0] << 16 | c[1] << 8 | c[2], i]));
function remap(src, map) {
  const c = mk(src.width, src.height), x = c.getContext('2d'); x.drawImage(src, 0, 0);
  const d = x.getImageData(0, 0, c.width, c.height), a = d.data; let last = -1, t = rgb[0];
  for (let i = 0; i < a.length; i += 4) { if (!a[i + 3]) continue; const k = a[i] << 16 | a[i + 1] << 8 | a[i + 2]; if (k !== last) { last = k; t = rgb[map(lookup.get(k))]; } a[i] = t[0]; a[i + 1] = t[1]; a[i + 2] = t[2]; }
  x.putImageData(d, 0, 0); return c;
}
const PH = [i => i, i => D.dusk[i], i => D.night[i]], shadeOf = i => D.shade[i];
let A = [], AS = [], G = [], G0 = [], FLAT, alpha;
const col = (name, p = 0) => D.pal[PH[p](C[name])];
function spr(x, p, name, px, py) { const f = F[name]; x.drawImage(A[p], f[0], f[1], f[2], f[3], px - f[4], py - f[5], f[2], f[3]); }

// ---------- state
const CROPS = { carrot: { need: 3, buy: 2, sell: 6, food: 14 }, wheat: { need: 3, buy: 2, sell: 5 }, cabbage: { need: 4, buy: 4, sell: 11, food: 18 }, pumpkin: { need: 5, buy: 7, sell: 20 } };
const GOODS = { carrot: ['Carrot', 6, 14], cabbage: ['Cabbage', 11, 18], pumpkin: ['Pumpkin', 20, 0], wheat: ['Wheat', 5, 0], apple: ['Apple', 3, 12], orange: ['Orange', 4, 14], egg: ['Egg', 6, 0], milk: ['Milk', 12, 20], wool: ['Wool', 22, 0], honey: ['Honey', 10, 16], bread: ['Bread', 16, 45] };
const PLURAL = { carrot: 'carrots', cabbage: 'cabbages', pumpkin: 'pumpkins', wheat: 'wheat', apple: 'apples', orange: 'oranges', egg: 'eggs', milk: 'milk', wool: 'wool', honey: 'honey', bread: 'bread', wood: 'wood', hay: 'hay' };
const SLOTS = [['axe', 'Axe'], ['hoe', 'Hoe'], ['can', 'Watering can'], ['seed_carrot', 'Carrot seeds'], ['seed_wheat', 'Wheat seeds'], ['seed_cabbage', 'Cabbage seeds'], ['seed_pumpkin', 'Pumpkin seeds'], ['sapling', 'Young trees'], ['ham', 'Build']];
const BUILD = {
  fence: { name: 'Fence', cost: 1, w: 1, h: 1, icon: 'fence', note: 'Keeps animals off your crops. Walk into it to hop over.' },
  plank: { name: 'Plank path', cost: 1, w: 1, h: 1, icon: 'plank', note: 'You walk faster on planks.' },
  trough: { name: 'Water trough', cost: 4, w: 2, h: 1, icon: 'trough', note: 'Fill it and all your animals can drink.' },
  barrel: { name: 'Rain barrel', cost: 4, w: 1, h: 1, icon: 'barrel', note: 'Holds 12 water. Fills up again every morning.' },
  lamp: { name: 'Lamp', cost: 5, w: 1, h: 1, icon: 'lamp', note: 'Lights the farm at night.' },
  coop: { name: 'Hen house', cost: 12, w: 2, h: 3, icon: 'coop', note: 'Room for 4 more hens.' },
  shed: { name: 'Animal shed', cost: 24, w: 4, h: 3, icon: 'shed', note: 'Room for 3 cows or sheep.' }
};
const CAN = 10, OPEN = 6 * 60, LATE = 24 * 60, SAVE = 'pear-tree-farm-1';
let S, P, movers, items, parts, floats, visitors, built, solids, grid, cam = { x: 0, y: 0 }, mode = 'title', menu = null, place = null, tool = 0, toasts = [], fade = null, clock = 0, hover = null, mouse = { x: 0, y: 0, on: false }, helpOpen = false;
const newState = () => ({ day: 1, t: OPEN + 30, coins: 20, wood: 0, inv: { hay: 4 }, seeds: { carrot: 6, wheat: 4, cabbage: 2, pumpkin: 0 }, sap: 0, can: 0, water: 80, food: 90, tiles: {}, built: [], tree: {}, fruit: {}, hive: {}, hay: {}, saps: [], animals: [], goal: 0, n: {}, rain: false, gone: [] });
const count = (k, n = 1) => { S.n[k] = (S.n[k] || 0) + n; checkGoal(); };
const have = k => k === 'wood' ? S.wood : S.inv[k] || 0;
function give(k, n, x, y) { if (k === 'wood') S.wood += n; else if (k === 'sapling') S.sap += n; else S.inv[k] = (S.inv[k] || 0) + n; if (x !== undefined) floats.push({ icon: k, text: (n > 0 ? '+' : '') + n, x, y, t: 0 }); }

const GOALS = [
  ['Chop down a tree', 'chop', 1, 'tree'], ['Fill your can at the well', 'fill', 1, 'well'], ['Water 4 crops', 'water', 4, 'dry'], ['Pick 3 carrots', 'harvest', 3, 'ripe'], ['Sell to a visitor at the stall', 'sold', 1, 'visitor'],
  ['Dig 3 new beds with the hoe', 'dig', 3, null], ['Plant 3 seeds', 'plant', 3, null], ['Feed a hen some hay', 'fed', 1, 'hen'], ['Sleep at the house', 'slept', 1, 'house'], ['Build 6 pieces of fence', 'fence', 6, null],
  ['Build a rain barrel by your crops', 'barrel', 1, null], ['Build a hen house', 'coop', 1, null], ['Buy a hen at the board', 'hen', 1, 'board'], ['Bake bread in the oven', 'bread', 1, 'oven'], ['Build an animal shed', 'shed', 1, null], ['Bring home a cow or a sheep', 'herd', 1, 'board'], ['Collect milk or wool', 'milkwool', 1, null], ['Earn 300 coins in all', 'earned', 300, null]
];
function checkGoal() { const g = GOALS[S.goal]; if (g && (S.n[g[1]] || 0) >= g[2]) { S.goal++; sound('goal'); const n = GOALS[S.goal]; say(n ? 'Done! Next: ' + n[0].toLowerCase() + '.' : 'Every goal is done. The farm is yours.', 4.5); S.coins += 5; floats.push({ icon: 'coin', text: '+5', x: SX(P.u, P.v), y: SY(P.u, P.v) - 34, t: 0 }); checkGoal(); } }
function say(t, d = 3) { if (toasts.length && toasts[toasts.length - 1].text === t) { toasts[toasts.length - 1].t = 0; return; } toasts = toasts.slice(-1); toasts.push({ text: t, t: 0, d }); document.getElementById('sr').textContent = t; }

// ---------- objects that stand on the map
let OBJ = [];
function prep(o) {
  const b = o.b; if (!o.s) return o; const f = F[o.s]; o.x = R(SX(o.u, o.v) - f[4]) + f[4]; o.y = R(SY(o.u, o.v) - f[5]) + f[5];
  if (b && (b[2] - b[0] > 1 || b[3] - b[1] > 1)) { o.parts = []; for (let i = 0; i < f[2]; i += 4) o.parts.push([i, Math.min(4, f[2] - i), front(b, o.x - f[4] + i + 2)]); }
  o.key = b ? SY((b[0] + b[2]) / 2, (b[1] + b[3]) / 2) : SY(o.u, o.v); return o;
}
function front(b, x) { // screen height of the nearest ground edge of a footprint, at screen column x
  const lx = SX(b[0], b[1]), ly = SY(b[0], b[1]), bx = SX(b[0], b[3]), by = SY(b[0], b[3]), rx = SX(b[2], b[3]), ry = SY(b[2], b[3]);
  return x <= lx ? ly : x < bx ? ly + (by - ly) * (x - lx) / (bx - lx) : x < rx ? by + (ry - by) * (x - bx) / (rx - bx) : ry;
}
const surf = (x, y) => { const r = D.surf[clamp(y >> 2, 0, 99)]; return r[clamp(x >> 2, 0, 159)]; };
const onDock = (u, v) => D.floor.some(f => u > f[3][0] - .3 && u < f[3][2] - .1 && v > f[3][1] + .1 && v < f[3][3] - .1);
const treeState = o => { const t = S.tree[o.i]; return t ? t.s : 0; };
function spriteOf(o) {
  if (o.k === 'tree') return treeState(o) === 1 ? 'stump' : o.s;
  if (o.k === 'fruit') return treeState(o) === 1 ? 'stump' : fruitOn(o) ? o.s : 'bare' + o.n;
  return o.s;
}
const fruitOn = o => S.fruit[o.i] === undefined || S.fruit[o.i] <= 0;
const isGone = o => ((o.k === 'tree' || o.k === 'fruit' || o.k === 'stump') && treeState(o) === 2);
function allObjects() { return OBJ.filter(o => !isGone(o)).concat(built); }
function rebuild() { // everything solid, plus the shapes made from what the player built
  built = []; const fences = new Set(S.built.filter(b => b.k === 'fence').map(b => key(b.u, b.v)));
  for (const b of S.built) {
    const { u, v } = b, add = (s, uu, vv, box, sh, k, solid = 1) => built.push(prep({ s, u: uu, v: vv, b: box, sh, k, solid, ref: b }));
    if (b.k === 'fence') {
      add('fence_post', u + .5, v + .5, [u + .32, v + .32, u + .68, v + .68], 'sh_post', 'fence', 2);
      if (fences.has(key(u + 1, v))) add('rail_u', u + .5, v + .5, [u + .5, v + .42, u + 1.5, v + .58], 'sh_railu', 'rail', 2);
      if (fences.has(key(u, v + 1))) add('rail_v', u + .5, v + .5, [u + .42, v + .5, u + .58, v + 1.5], 'sh_railv', 'rail', 2);
    }
    if (b.k === 'trough') add(b.n > 0 ? 'trough_full' : 'trough_dry', u + .2, v + .15, [u + .2, v + .15, u + 1.8, v + .85], 'sh_trough', 'trough');
    if (b.k === 'barrel') add(b.n > 0 ? 'rain_full' : 'rain_dry', u + .5, v + .55, [u + .2, v + .25, u + .8, v + .85], 'sh_pot', 'barrel');
    if (b.k === 'lamp') add('lamp', u + .5, v + .5, [u + .32, v + .32, u + .68, v + .68], 'sh_lamp', 'lamp');
    if (b.k === 'coop') add('hen_house', u, v + .3, [u, v + .3, u + 2, v + 1.95], 'sh_coop', 'coop');
    if (b.k === 'shed') add('cow_shed', u + .3, v + .3, [u + .3, v + .3, u + 3.7, v + 2.75], 'sh_shed', 'shed');
  }
  for (const s of S.saps) built.push(prep({ s: s.d < 2 ? 'sapling' : 'young', u: s.u + .5, v: s.v + .5, b: [s.u + .3, s.v + .3, s.u + .7, s.v + .7], sh: s.d < 2 ? 'sh_sap' : 'sh_young', k: 'sapling', solid: s.d < 2 ? 0 : 1, ref: s }));
  solids = allObjects().filter(o => o.solid); grid = null;
}
function blocked(u, v, r = .24, hop) { // 0 free, 1 solid, 2 a fence that can be hopped
  const x = SX(u, v), y = SY(u, v); if (x < 6 || x > 634 || y < 34 || y > 397) return 1; if (surf(x, y) === 'w' && !onDock(u, v)) return 1; let f = 0;
  for (const o of solids) { const b = o.b; if (u > b[0] - r && u < b[2] + r && v > b[1] - r && v < b[3] + r) { if (o.solid === 2) f = 2; else return 1; } } return f;
}

// ---------- dug beds and planks are painted straight onto the ground
function paintTiles(list) {
  const near = new Set(); for (const [u, v] of list) for (let a = -1; a < 2; a++) for (let b = -1; b < 2; b++) near.add(key(u + a, v + b));
  const T = [...near].filter(k => S.tiles[k]).map(k => [k.split(',').map(Number), S.tiles[k]]), h = (u, v) => ((u * 7 + v * 13) % 3 + 3) % 3;
  for (let p = 0; p < 3; p++) for (const [g, at] of [[G[p].lit, A[p]], [G[p].sh, AS[p]]]) {
    const x = g.getContext('2d'), put = (n, u, v) => { const f = F[n]; x.drawImage(at, f[0], f[1], f[2], f[3], R(SX(u, v) - f[4]), R(SY(u, v) - f[5]), f[2], f[3]); };
    for (const [[u, v], t] of T) if (!t.plank) put((t.wet ? 'wet_' : 'soil_') + h(u, v), u, v);
    for (const [[u, v], t] of T) if (!t.plank) for (const [a, b, e] of [[0, -1, 'vb'], [1, 0, 'ub'], [-1, 0, 'uf'], [0, 1, 'vf']]) { const q = S.tiles[key(u + a, v + b)]; if (!q || q.plank) put('edge_' + e + '_' + h(u, v), u, v); }
    for (const [[u, v], t] of T) if (t.plank) put('plank_' + h(u, v), u, v);
  }
}
function paintAll() { for (let p = 0; p < 3; p++) { G[p] = { lit: mk(MW, MH), sh: mk(MW, MH) }; G[p].lit.getContext('2d').drawImage(G0[p].lit, 0, 0); G[p].sh.getContext('2d').drawImage(G0[p].sh, 0, 0); } paintTiles(Object.keys(S.tiles).map(k => k.split(',').map(Number))); deco(); }
let DECO = [];
function deco() { DECO = D.deco.filter(d => { const k = key(Math.floor(d[1]), Math.floor(d[2])); return !S.tiles[k] && !S.gone.includes(k); }).map(d => ({ s: d[0], x: R(SX(d[1], d[2])), y: R(SY(d[1], d[2])) })); }
const STAGE = t => { const n = CROPS[t.c].need; return t.g <= 0 ? 0 : t.g >= n ? 3 : t.g / n < .5 ? 1 : 2; };

// ---------- can this tile be used?
function footprintClear(u0, v0, w, h, dig) {
  for (let u = u0; u < u0 + w; u++) for (let v = v0; v < v0 + h; v++) {
    if (S.tiles[key(u, v)]) return false;
    for (const [a, b] of [[.5, .5], [.1, .1], [.9, .1], [.1, .9], [.9, .9]]) { const x = SX(u + a, v + b), y = SY(u + a, v + b), s = surf(x, y); if (x < 10 || x > 630 || y < 40 || y > 396) return false; if ('wbhgsp'.includes(s) && (dig || s === 'w' || s === 'b')) return false; }
    for (const o of solids) { const b = o.b, r = o.k === 'tree' || o.k === 'fruit' ? .1 : .02; if (u + 1 > b[0] - r && u < b[2] + r && v + 1 > b[1] - r && v < b[3] + r) return false; }
    for (const s of S.saps) if (s.u === u && s.v === v) return false;
    if (!dig) for (const a of movers) if (a.u > u - .1 && a.u < u + 1.1 && a.v > v - .1 && a.v < v + 1.1) return false;
  } return true;
}

// ---------- sounds, made from short tones
let AC = null, mute = false;
function sound(n) {
  if (mute) return; try {
    AC = AC || new (window.AudioContext || window.webkitAudioContext)(); const t = AC.currentTime;
    const tone = (f, a, d, type = 'square', v = .035, f2) => { const o = AC.createOscillator(), g = AC.createGain(); o.type = type; o.frequency.setValueAtTime(f, t + a); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + a + d); g.gain.setValueAtTime(v, t + a); g.gain.exponentialRampToValueAtTime(.0001, t + a + d); o.connect(g).connect(AC.destination); o.start(t + a); o.stop(t + a + d); };
    const hiss = (a, d, v, hz) => { const b = AC.createBuffer(1, AC.sampleRate * d, AC.sampleRate), q = b.getChannelData(0); for (let i = 0; i < q.length; i++) q[i] = (Math.random() * 2 - 1) * (1 - i / q.length); const s = AC.createBufferSource(), g = AC.createGain(), f = AC.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = hz; g.gain.value = v; s.buffer = b; s.connect(f).connect(g).connect(AC.destination); s.start(t + a); };
    ({ chop: () => { hiss(0, .07, .25, 1400); tone(150, 0, .08, 'triangle', .12, 70); }, fall: () => { hiss(0, .5, .22, 700); tone(110, .3, .2, 'triangle', .14, 45); }, dig: () => hiss(0, .12, .2, 600), water: () => { hiss(0, .3, .08, 2600); }, plant: () => tone(420, 0, .06, 'triangle', .07, 300), pick: () => { tone(520, 0, .06, 'triangle', .08); tone(780, .06, .09, 'triangle', .08); }, coin: () => { tone(980, 0, .06); tone(1310, .06, .16); }, build: () => { hiss(0, .06, .25, 1800); tone(220, 0, .07, 'triangle', .1); hiss(.14, .06, .25, 1800); tone(260, .14, .07, 'triangle', .1); }, no: () => tone(170, 0, .12, 'triangle', .08, 120), goal: () => [523, 659, 784, 1046].forEach((f, i) => tone(f, i * .09, .16, 'triangle', .07)), hen: () => { tone(900, 0, .05, 'triangle', .06, 700); tone(820, .08, .09, 'triangle', .06, 600); }, moo: () => tone(170, 0, .5, 'sawtooth', .03, 120), baa: () => { for (let i = 0; i < 4; i++) tone(330 - i * 8, i * .08, .07, 'sawtooth', .025); }, step: () => hiss(0, .03, .025, 900), drink: () => { tone(300, 0, .07, 'sine', .1, 420); tone(330, .12, .07, 'sine', .1, 460); }, hop: () => tone(300, 0, .12, 'triangle', .06, 560), open: () => tone(600, 0, .04, 'triangle', .05) })[n]?.();
  } catch (e) { mute = true; }
}

// ---------- small bits that fly about: chips, leaves, drops, smoke
function bits(n, x, y, cols, o = {}) { for (let i = 0; i < n; i++) parts.push({ x: x + rnd(-(o.w || 3), o.w || 3), y: y + rnd(-(o.h || 2), o.h || 2), vx: rnd(-(o.sx ?? 22), o.sx ?? 22), vy: rnd(-(o.sy ?? 40), -5) * (o.up ?? 1), g: o.g ?? 130, c: pick(cols), t: 0, d: rnd(.4, .8) * (o.d || 1), s: o.s || (Math.random() < .35 ? 2 : 1), floor: o.floor }); }

// ---------- what the farmer can do with the thing in front
const weary = () => S.water <= 0 ? (say('You are too thirsty to work. Drink at the well, the pond, or press Q.'), sound('no'), true) : S.food <= 0 ? (say('You are too hungry to work. Press F to eat.'), sound('no'), true) : false;
const spend = (w, f) => { S.water = Math.max(0, S.water - w); S.food = Math.max(0, S.food - f); };
function act(kind, dur, hit, fn) { P.act = { kind, t: 0, dur, hit, fn, done: false }; P.path = null; P.walk = 0; }
function hitTree(o) {
  const st = S.tree[o.i] = S.tree[o.i] || { s: 0, hp: 5 }; st.hp--; o.shake = .28; sound('chop'); spend(1.2, 1); const top = SY(o.u, o.v);
  bits(4, o.x + (P.face[1] === 'e' ? -3 : 3), top - 9, ['wl5', 'wl3', 'wl4']); bits(5, o.x, top - 44, ['lf3', 'lf5', 'pl2'], { w: 16, h: 12, sx: 10, sy: 6, g: 34, d: 2.2, floor: top });
  if (st.hp > 0) return; o.fall = { t: 0, dir: P.face[1] === 'e' ? 1 : -1, s: spriteOf(o) }; sound('fall');
}
function felled(o) {
  const st = S.tree[o.i], dir = o.fall.dir, y = SY(o.u, o.v); o.fall = null; st.s = 1; st.hp = 2; st.day = S.day; bits(60, o.x + dir * 34, y - 6, ['lf2', 'lf3', 'lf5', 'pl2', 'pl1'], { w: 24, h: 9, sx: 30, sy: 46, g: 80, d: 2, floor: y + 6 });
  for (let i = 0; i < 4; i++) items.push({ k: 'wood', u: o.u, v: o.v, x: o.x + dir * (12 + i * 11), y: y - 3 + rnd(-4, 4), z: 9, vz: rnd(30, 60), t: 0 }); if (Math.random() < .6 || !S.n.chop) items.push({ k: 'sapling', x: o.x + dir * 24, y: y + 4, z: 14, vz: 70, t: 0 });
  rebuild(); count('chop');
}
function hitStump(o) { const st = S.tree[o.i] = S.tree[o.i] || { s: 1, hp: 2 }; if (o.k === 'stump' && st.s === 0) { st.s = 1; st.hp = 2; } st.hp--; o.shake = .25; sound('chop'); spend(1, 1); bits(6, o.x, SY(o.u, o.v) - 7, ['wl5', 'wl3', 'bk1']); if (st.hp <= 0) { st.s = 2; items.push({ k: 'wood', x: o.x, y: SY(o.u, o.v), z: 6, vz: 60, t: 0 }); rebuild(); } }
function fill(x, y) { const thirsty = S.water < 95; S.water = 100; const f = S.can < CAN; S.can = CAN; sound(thirsty ? 'drink' : 'water'); bits(6, x, y, ['te1', 'te0', 'wh3'], { sy: 26 }); say(f && thirsty ? 'You drink and fill the can.' : f ? 'The can is full.' : 'You take a long drink.', 2); if (f) count('fill'); }
const fruitTools = () => SLOTS[tool][0] === 'axe';
function actionsFor(o) { // -> { label, run, dim }
  const k = o.k, near = { x: o.x, y: o.y };
  if (o.fall) return null; if (k === 'tree' || k === 'fruit' || k === 'stump') {
    const st = o.k === 'stump' ? 1 : treeState(o);
    if (st === 1) return { label: 'Clear the stump', icon: 'axe', run: () => weary() || act('axe', .5, .3, () => hitStump(o)), again: 1 };
    if (k === 'fruit' && !fruitTools()) { if (!fruitOn(o)) return { label: 'Fruit in ' + S.fruit[o.i] + (S.fruit[o.i] > 1 ? ' days' : ' day'), dim: 1 }; return { label: 'Pick ' + PLURAL[o.f], icon: o.f, run: () => act('sow', .35, .2, () => { S.fruit[o.i] = 2; sound('pick'); bits(6, o.x, o.y - 40, ['lf3', 'lf5'], { w: 14, h: 8, sx: 8, sy: 4, g: 40, d: 2 }); give(o.f, 3, o.x, o.y - 34); count('fruit'); }) }; }
    return { label: 'Chop', icon: 'axe', run: () => { if (weary() || o.fall) return; act('axe', .5, .3, () => hitTree(o)); }, again: 1 };
  }
  if (k === 'well') return { label: 'Drink and fill can', icon: 'drop', run: () => act('drink', .5, .25, () => fill(o.x + 2, o.y - 14)) };
  if (k === 'barrel') return o.ref.n > 0 ? { label: 'Fill can (' + o.ref.n + ' left)', icon: 'can', run: () => { const n = Math.min(CAN - S.can, o.ref.n); if (!n) return say('Your can is already full.', 2); act('can', .4, .2, () => { S.can += n; o.ref.n -= n; sound('water'); rebuild(); }); } } : { label: 'Empty until morning', dim: 1 };
  if (k === 'trough') return o.ref.n >= 8 ? { label: 'Full of water', dim: 1 } : { label: 'Fill the trough', icon: 'can', run: () => { if (!S.can) { say('Your can is empty. Fill it at the well or the pond.'); return sound('no'); } act('can', .5, .25, () => { const n = Math.min(S.can, 8 - o.ref.n); S.can -= n; o.ref.n += n; sound('water'); bits(8, o.x + 14, o.y - 8, ['te1', 'te0', 'wh3'], { w: 6, sy: 20 }); rebuild(); troughs(); }); } };
  if (k === 'house') return { label: S.t < 17 * 60 ? 'Sleep until morning' : 'Go to bed', icon: 'moon', run: () => sleep(), at: [SX(7.1, 4.4), SY(7.1, 4.4) - 40] };
  if (k === 'board') return { label: 'Buy seeds and animals', icon: 'coin', run: openBoard };
  if (k === 'stall') return { label: 'Sell from your bag', icon: 'coin', run: openStall, at: [o.x + 34, o.y - 26] };
  if (k === 'oven') return { label: 'Bake bread: 2 wheat, 1 wood', icon: 'bread', at: [o.x + 28, o.y - 40], run: () => { if (have('wheat') < 2 || S.wood < 1) { say('Bread needs 2 wheat and 1 wood.'); return sound('no'); } act('sow', .5, .25, () => { S.inv.wheat -= 2; S.wood--; sound('build'); o.bake = 2.2; say('The bread is in the oven.', 2); }); } };
  if (k === 'hive') { const d = S.hive[o.i] || 0; return d > 0 ? { label: 'Honey in ' + d + (d > 1 ? ' days' : ' day'), dim: 1 } : { label: 'Take honey', icon: 'honey', run: () => act('sow', .4, .2, () => { S.hive[o.i] = 3; sound('pick'); give('honey', 1, o.x + 6, o.y - 24); }) }; }
  if (k === 'hay') { const n = 4 - (S.hay[o.i] || 0); return n > 0 ? { label: 'Take hay (' + n + ' left today)', icon: 'hay', run: () => act('sow', .3, .15, () => { S.hay[o.i] = (S.hay[o.i] || 0) + 1; sound('dig'); give('hay', 1, o.x, o.y - 26); }), again: 1 } : { label: 'No more hay today', dim: 1 }; }
  if (k === 'bench') return { label: 'Rest for an hour', icon: 'heart', run: () => { fade = { t: 0, mid: () => { S.t = Math.min(LATE - 1, S.t + 60); S.food = Math.min(100, S.food + 12); say('You sit down for an hour and feel better.'); } }; }, at: [o.x + 24, o.y - 30] };
  if (k === 'table') return { label: 'Plan something to build', icon: 'ham', run: openBuild };
  if (k === 'sapling') return { label: (o.ref.d >= 4 ? 'Grown' : 'Grows into a tree in ' + (4 - o.ref.d) + (o.ref.d === 3 ? ' day' : ' days')), dim: 1 };
  if ((k === 'fence' || k === 'lamp') && o.ref && SLOTS[tool][0] === 'axe') return { label: 'Take it down', icon: 'axe', run: () => act('axe', .5, .3, () => { sound('chop'); S.built.splice(S.built.indexOf(o.ref), 1); give('wood', BUILD[o.ref.k].cost, o.x, o.y - 20); bits(6, o.x, o.y - 8, ['wl5', 'wl3']); rebuild(); }) };
  return null;
}
function animalAction(a) {
  const nm = a.k === 'hen' ? 'hen' : a.k;
  if (a.prod && a.k === 'cow') return { label: 'Milk the cow', icon: 'milk', run: () => act('sow', .5, .3, () => { a.prod = 0; sound('moo'); give('milk', 1, a.x, a.y - 30); count('milkwool'); }) };
  if (a.prod && a.k === 'sheep') return { label: 'Shear the sheep', icon: 'wool', run: () => act('sow', .5, .3, () => { a.prod = 0; a.grow = 0; a.shorn = true; sound('baa'); bits(12, a.x, a.y - 14, ['wh3', 'wh2', 'rl3'], { w: 10 }); give('wool', 1, a.x, a.y - 26); count('milkwool'); }) };
  if (!a.fed && have('hay')) return { label: 'Feed the ' + nm, icon: 'hay', run: () => act('sow', .4, .2, () => { S.inv.hay--; a.fed = true; a.mode = 'eat'; a.t = 2.4; a.love = Math.min(5, a.love + .5); sound(a.k === 'hen' ? 'hen' : a.k === 'cow' ? 'moo' : 'baa'); floats.push({ icon: 'heart', x: a.x, y: a.y - 26, t: 0 }); count('fed'); }) };
  if (!a.wat && S.can) return { label: 'Give the ' + nm + ' water', icon: 'can', run: () => act('can', .4, .2, () => { S.can--; a.wat = true; sound('water'); bits(6, a.x, a.y - 4, ['te1', 'te0']); floats.push({ icon: 'heart', x: a.x, y: a.y - 26, t: 0 }); }) };
  if (!a.pet) return { label: 'Pet the ' + nm, icon: 'heart', run: () => act('sow', .4, .2, () => { a.pet = true; a.love = Math.min(5, a.love + .5); sound(a.k === 'hen' ? 'hen' : a.k === 'cow' ? 'moo' : 'baa'); floats.push({ icon: 'heart', x: a.x, y: a.y - 26, t: 0 }); }) };
  return { label: !a.fed ? 'Needs hay from a haystack' : !a.wat ? 'Needs water' : 'Happy', dim: 1 };
}
function visitorAction(g) {
  if (g.state !== 'wait') return null; const w = g.want, n = PLURAL[w.k], ok = have(w.k) >= w.n;
  return ok ? { label: 'Sell ' + w.n + ' ' + (w.n > 1 ? n : GOODS[w.k][0].toLowerCase()) + ' for ' + w.pay, icon: w.k, run: () => act('sow', .4, .2, () => { S.inv[w.k] -= w.n; earn(w.pay, g.x, g.y - 34); g.state = 'go'; g.happy = 1; g.path = route(g.u, g.v, ...g.home); count('sold'); }) } : { label: 'Wants ' + w.n + ' ' + (w.n > 1 ? n : GOODS[w.k][0].toLowerCase()), dim: 1 };
}
function earn(n, x, y) { S.coins += n; sound('coin'); floats.push({ icon: 'coin', text: '+' + n, x, y, t: 0 }); count('earned', n); }
function tileAction(u, v) {
  const k = key(u, v), t = S.tiles[k], sl = SLOTS[tool][0], cx = SX(u + .5, v + .5), cy = SY(u + .5, v + .5);
  if (t && !t.plank) {
    if (t.c) {
      const c = CROPS[t.c];
      if (STAGE(t) === 3) return { label: 'Pick ' + PLURAL[t.c], icon: t.c, again: 1, run: () => act('sow', .3, .15, () => { const n = t.c === 'carrot' ? 3 : t.c === 'wheat' ? 2 : 1; give(t.c, n, cx, cy - 12); if (t.c === 'wheat') give('hay', 1, cx + 8, cy - 4); bits(6, cx, cy, ['ta0', 'ws2', 'pl2']); t.c = null; t.g = 0; sound('pick'); count('harvest', n); }) };
      if (t.wet) return { label: 'Ripe in ' + (c.need - t.g) + (c.need - t.g > 1 ? ' days' : ' day'), dim: 1 };
      return { label: 'Water', icon: 'can', again: 1, run: () => water(u, v, t) };
    }
    if (sl.startsWith('seed_')) { const c = sl.slice(5); if (!S.seeds[c]) return { label: 'No ' + c + ' seeds. Buy some at the board', dim: 1 }; return { label: 'Plant ' + PLURAL[c], icon: sl, again: 1, run: () => act('sow', .3, .15, () => { S.seeds[c]--; t.c = c; t.g = 0; sound('plant'); bits(4, cx, cy, ['ta0', 'or4']); count('plant'); }) }; }
    if (!t.wet && sl === 'can') return { label: 'Water', icon: 'can', again: 1, run: () => water(u, v, t) };
    return { label: 'Empty bed. Pick seeds: 4 to 7', dim: 1 };
  }
  if (t) return sl === 'axe' ? { label: 'Lift the planks', icon: 'axe', run: () => act('axe', .5, .3, () => { delete S.tiles[k]; sound('chop'); give('wood', 1, cx, cy - 10); paintAll(); }) } : null;
  if (sl === 'hoe') return footprintClear(u, v, 1, 1, true) ? { label: 'Dig a bed', icon: 'hoe', again: 1, run: () => { if (weary()) return; act('hoe', .45, .28, () => { S.tiles[k] = { c: null, g: 0, wet: S.rain }; spend(1, 1); sound('dig'); bits(9, cx, cy, ['ta0', 'ws2', 'ws0', 'gr3'], { w: 8, h: 4 }); paintTiles([[u, v]]); deco(); count('dig'); }); } } : null;
  if (sl === 'sapling') return S.sap && footprintClear(u, v, 1, 1, true) ? { label: 'Plant a tree', icon: 'sapling', run: () => act('sow', .3, .15, () => { S.sap--; S.saps.push({ u, v, d: 0 }); S.gone.push(k); sound('plant'); rebuild(); deco(); }) } : null;
  return null;
}
function water(u, v, t) { if (!S.can) { say('Your can is empty. Fill it at the well or the pond.'); return sound('no'); } act('can', .42, .2, () => { S.can--; t.wet = true; spend(.4, .3); sound('water'); const x = SX(u + .5, v + .5), y = SY(u + .5, v + .5); bits(10, x, y - 8, ['te1', 'te0', 'te2'], { w: 8, h: 3, sx: 8, sy: 8 }); paintTiles([[u, v]]); count('water'); }); }

// ---------- finding what is in front
const DIR = { se: [1, .6], sw: [-1, .6], ne: [1, -.6], nw: [-1, -.6] };
const boxDist = (b, u, v) => Math.hypot(Math.max(b[0] - u, 0, u - b[2]), Math.max(b[1] - v, 0, v - b[3]));
const boxMid = b => [clamp(P.u, b[0], b[2]), clamp(P.v, b[1], b[3])];
const USE = new Set(['tree', 'fruit', 'stump', 'well', 'barrel', 'trough', 'house', 'board', 'stall', 'oven', 'hive', 'hay', 'bench', 'table', 'sapling', 'fence', 'lamp']);
function targetNear() {
  let best = null, bd = 1.05; const px = SX(P.u, P.v), py = SY(P.u, P.v), [dx, dy] = P.aim, L = Math.hypot(dx, dy) || 1;
  const consider = (d, x, y, make, bonus = 0) => { const ax = x - px, ay = (y - py) * 1.4, l = Math.hypot(ax, ay) || 1, c = (ax * dx + ay * dy * 1.4) / (l * Math.hypot(dx, dy * 1.4)); if (l > 6 && c < .1) return; const s = d + (1 - (l > 6 ? c : 1)) * .35 - bonus; if (d < .95 && s < bd) { const a = make(); if (a) { bd = s; best = a; } } };
  for (const g of visitors) if (g.state === 'wait') consider(Math.max(0, Math.hypot(g.u - P.u, g.v - P.v) - 1.3), g.x, g.y, () => wrap(visitorAction(g), g.x, g.y - 42, g), .25);
  for (const a of S.animals) if (!a.in) consider(Math.max(0, Math.hypot(a.u - P.u, a.v - P.v) - (a.k === 'hen' ? .25 : .7)), a.x, a.y, () => wrap(animalAction(a), a.x, a.y - (a.k === 'hen' ? 18 : 36), a), .1);
  for (const o of allObjects()) {
    if (!USE.has(o.k) || !o.b) continue; if (o.k === 'house') { const d = Math.hypot(P.u - 7.1, P.v - 4.7); if (d < 1.3) consider(d * .4, SX(7.1, 3.6), SY(7.1, 3.6), () => wrap(actionsFor(o), SX(7, 4) - 4, SY(7, 4) - 44, o)); continue; }
    const d = boxDist(o.b, P.u, P.v); if (d > 1) continue; const [mu, mv] = boxMid(o.b); consider(d, SX(mu, mv), SY(mu, mv), () => { const a = actionsFor(o); return a && wrap(a, a.at ? a.at[0] : o.x, a.at ? a.at[1] : o.y - Math.min(F[spriteOf(o)][3], 34) - 6, o); });
  }
  const n = Math.hypot(dx, dy * 1.4), tx = px + dx / n * 15, ty = py + dy / n * 12, [tu, tv] = UV(tx, ty), u = Math.floor(tu), v = Math.floor(tv), here = [Math.floor(P.u), Math.floor(P.v)];
  if (best && bd < .42) return best;
  const T = tileAction(u, v); if (T && !(best && T.dim)) return tileWrap(T, u, v); const H = tileAction(...here); if (H && !H.dim && !best) return tileWrap(H, ...here); if (best) return best;
  if (surf(px + dx / n * 14, py + dy / n * 10) === 'w' || surf(px + dx / n * 22, py + dy / n * 15) === 'w') return wrap({ label: 'Drink and fill can', icon: 'drop', run: () => act('drink', .5, .25, () => fill(px + dx / n * 18, py + dy / n * 13)) }, px + dx / n * 18, py + dy / n * 13 - 14);
  return null;
}
const wrap = (a, x, y, o) => a && { ...a, x, y, o }, tileWrap = (a, u, v) => ({ ...a, x: SX(u + .5, v + .5), y: SY(u + .5, v + .5) - 20, tile: [u, v] });

// ---------- finding a way round things
const GU = -14, GV = -24, GN = 106, GM = 118;
function makeGrid() { grid = new Uint8Array(GN * GM); for (let i = 0; i < GN; i++) for (let j = 0; j < GM; j++) grid[i * GM + j] = blocked(GU + i * .5, GV + j * .5, .26) ? 1 : 0; }
function route(u0, v0, u1, v1, reach = 0) { // breadth-first with diagonal steps; stops within reach of the goal
  if (!grid) makeGrid(); const ci = u => clamp(R((u - GU) * 2), 0, GN - 1), cj = v => clamp(R((v - GV) * 2), 0, GM - 1), s = ci(u0) * GM + cj(v0), gi = ci(u1), gj = cj(v1), from = new Int32Array(GN * GM).fill(-1), q = [s]; from[s] = s; let best = s, bd = 1e9;
  for (let h = 0; h < q.length; h++) {
    const c = q[h], i = c / GM | 0, j = c % GM, d = Math.hypot(i - gi, j - gj); if (d < bd) { bd = d; best = c; } if (d <= reach * 2 + .01) break;
    for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]]) { const x = i + a, y = j + b; if (x < 0 || y < 0 || x >= GN || y >= GM) continue; const n = x * GM + y; if (from[n] >= 0 || grid[n]) continue; if (a && b && (grid[(i + a) * GM + j] || grid[i * GM + y])) continue; from[n] = c; q.push(n); }
  }
  const p = []; for (let c = best; c !== from[c]; c = from[c]) p.unshift([GU + (c / GM | 0) * .5, GV + (c % GM) * .5]); return p;
}
function follow(m, sp, dt) { // move along m.path at sp px per second, returns true when there
  if (!m.path || !m.path.length) return true; const [u, v] = m.path[0], dx = SX(u, v) - SX(m.u, m.v), dy = SY(u, v) - SY(m.u, m.v), d = Math.hypot(dx, dy * 1.4); if (d < 2) { m.path.shift(); return !m.path.length; }
  const s = Math.min(1, sp * dt / d); m.u += (u - m.u) * s; m.v += (v - m.v) * s; m.dx = dx; m.dy = dy; return false;
}

// ---------- days
const roomHens = () => 2 + 4 * S.built.filter(b => b.k === 'coop').length, roomHerd = () => 3 * S.built.filter(b => b.k === 'shed').length;
const hens = () => S.animals.filter(a => a.k === 'hen').length, herd = () => S.animals.filter(a => a.k !== 'hen').length;
function troughs() { for (const b of S.built) if (b.k === 'trough') for (const a of S.animals) if (!a.wat && b.n > 0) { b.n--; a.wat = true; } rebuild(); }
function addAnimal(k, u, v, c) { const a = { k, u, v, hu: u, hv: v, c: c || 'w', face: 'se', mode: 'idle', t: rnd(.5, 2), f: 0, fed: false, wat: false, pet: false, love: 1, prod: 0, grow: 2, x: SX(u, v), y: SY(u, v) }; S.animals.push(a); return a; }
function sleep(forced) {
  fade = { t: 0, mid: () => {
    let grew = 0, dry = 0, eggs = 0; for (const k in S.tiles) { const t = S.tiles[k]; if (t.c && STAGE(t) < 3) { if (t.wet) { t.g++; grew++; } else dry++; } t.wet = false; }
    for (const a of S.animals) { const ok = a.fed && a.wat; if (ok) { a.love = Math.min(5, a.love + .3); if (a.k === 'hen') { eggs++; items.push({ k: 'egg', x: a.x + 4, y: a.y + 2, z: 0, vz: 0, t: 0, still: 1 }); } else if (a.k === 'cow') a.prod = 1; else { a.grow++; if (a.grow >= 2) { a.shorn = false; a.prod = 1; } } } else a.love = Math.max(0, a.love - .5); a.fed = a.wat = a.pet = false; a.in = false; }
    for (const o of [S.fruit, S.hive]) for (const k in o) if (--o[k] <= 0) delete o[k]; S.hay = {}; for (const s of S.saps) s.d++; const up = S.saps.filter(s => s.d >= 4); S.saps = S.saps.filter(s => s.d < 4); for (const s of up) growTree(s.u + .5, s.v + .5);
    S.day++; S.t = OPEN; S.food = Math.min(100, S.food + 30); S.water = Math.max(25, S.water - 15); S.rain = S.day > 2 && Math.random() < .22; for (const k in S.tree) { const t = S.tree[k], o = OBJ.find(q => q.i == k); if (t.s === 1 && o.k !== 'stump' && S.day - t.day >= 5) delete S.tree[k]; }
    for (const b of S.built) if (b.k === 'barrel') b.n = 12; if (S.rain) { for (const k in S.tiles) S.tiles[k].wet = true; for (const b of S.built) if (b.k === 'trough') b.n = 8; }
    P.u = 7.1; P.v = 5.3; P.face = 'se'; P.aim = [0, 1]; P.path = null; visitors = []; S.next = OPEN + 40; rebuild(); troughs(); paintAll(); if (!S.n.slept) S.n.slept = 0; count('slept');
    say((forced ? 'You fell asleep on your feet. ' : '') + 'Day ' + S.day + '. ' + (S.rain ? 'It rains, so your crops are watered. ' : '') + (grew ? grew + (grew > 1 ? ' beds grew. ' : ' bed grew. ') : '') + (dry ? dry + (dry > 1 ? ' were dry.' : ' was dry.') : '') + (eggs ? ' ' + eggs + (eggs > 1 ? ' eggs' : ' egg') + ' to collect.' : ''), 5); save();
  } };
}
function growTree(u, v) { const n = 1000 + Math.max(0, ...S.planted.map(p => p.i - 999)); const p = { i: n, u, v, s: 'pine' + (n % 3) }; S.planted.push(p); addTree(p); }
function addTree(p) { OBJ.push(prep({ i: p.i, s: p.s, u: p.u, v: p.v, b: [p.u - .3, p.v - .3, p.u + .3, p.v + .3], sh: 'sh_pine', k: 'tree', solid: 1 })); }
function save() { try { localStorage.setItem(SAVE, JSON.stringify({ ...S, pu: P.u, pv: P.v, tool, drop: items.map(i => ({ ...i, x: R(i.x), y: R(i.y) })) })); } catch (e) { } }
function load() { try { return JSON.parse(localStorage.getItem(SAVE)); } catch (e) { return null; } }
function begin(s) {
  S = s || newState(); S.planted = S.planted || []; OBJ = D.obj.map((o, i) => prep({ ...o, i })); S.planted.forEach(addTree); P = { u: s ? s.pu : 8.3, v: s ? s.pv : 5.5, face: 'se', aim: [1, .6], walk: 0, act: null, path: null, hop: null, blink: 2, x: 0, y: 0 }; tool = s ? s.tool : 0; movers = []; items = (s && s.drop) || []; parts = []; floats = []; visitors = []; built = []; toasts = [];
  if (!s) {
    const bed = (u, v, c, g) => S.tiles[key(u, v)] = { c, g, wet: false }; for (let i = 0; i < 4; i++) bed(-4 + i, -3, 'carrot', 3); for (let i = 0; i < 4; i++) bed(-4 + i, -4, 'cabbage', i < 2 ? 3 : 2); bed(-4, -2, 'wheat', 1); bed(-3, -2, 'wheat', 1); bed(-2, -2, null, 0); bed(-1, -2, null, 0);
    for (let u = 20; u < 24; u++) for (let v = 9; v < 11; v++) bed(u, v, 'wheat', v === 9 || u < 22 ? 3 : 2);
    for (let i = 0; i < 4; i++) S.built.push({ k: 'fence', u: 17 + i, v: 1 }); for (let i = 0; i < 2; i++) S.built.push({ k: 'fence', u: 17, v: 2 + i }); S.built.push({ k: 'fence', u: 23, v: 1 }, { k: 'fence', u: 24, v: 1 });
    addAnimal('hen', 1.2, 1.4, 'w'); addAnimal('hen', 2.4, -.6, 'b'); addAnimal('sheep', 19.6, 3.6).grow = 1;
  }
  S.next = S.next || S.t + 12; rebuild(); paintAll();
}

// ---------- menus
function openMenu(m) { menu = m; menu.sel = Math.max(0, m.rows.findIndex(r => r.ok !== false)); P.path = null; sound('open'); }
function openBoard() {
  const buy = (icon, name, price, note, ok, why, fn) => ({ icon, name, price, note: ok ? note : why, ok: ok && S.coins >= price, why: ok ? 'That costs ' + price + ' coins. You have ' + S.coins + '.' : why, fn: () => { S.coins -= price; sound('coin'); fn(); openBoardKeep(); } });
  const seed = (c, d) => buy('seed_' + c, GOODS[c][0] + ' seeds', CROPS[c].buy, 'Ripe after ' + CROPS[c].need + ' watered days. You have ' + S.seeds[c] + '.', true, '', () => { S.seeds[c]++; });
  const fullA = S.built.some(b => b.k === 'shed') ? 'The shed is full. Build another one.' : 'Build an animal shed first. It has room for 3.', roomA = roomHerd() > herd(), roomH = roomHens() > hens(), home = (k, d) => { const b = S.built.find(b => b.k === k); return b ? [b.u + (k === 'coop' ? .7 : 1.2), b.v + (k === 'coop' ? 3.3 : 3.3)] : d; };
  openMenu({ title: 'Farm board', coins: 1, rows: [seed('carrot'), seed('wheat'), seed('cabbage'), seed('pumpkin'), buy('hay', '3 hay', 4, 'Food for any animal.', true, '', () => give('hay', 3)),
    buy('hen', 'Hen', 30, 'Lays an egg after a day with hay and water.', roomH, S.built.some(b => b.k === 'coop') ? 'The hen house is full. Build another one.' : 'Build a hen house first. It has room for 4 more.', () => { const [u, v] = home('coop', [1.5, 1]); addAnimal('hen', u, v, pick(['w', 'b'])); sound('hen'); count('hen'); }),
    buy('sheep', 'Sheep', 70, 'Wool after every 2 good days.', roomA, fullA, () => { const [u, v] = home('shed', [20, 3]); addAnimal('sheep', u, v); sound('baa'); count('herd'); }),
    buy('cow', 'Cow', 110, 'Milk after every good day.', roomA, fullA, () => { const [u, v] = home('shed', [20, 3]); addAnimal('cow', u, v); sound('moo'); count('herd'); })] });
}
function openBoardKeep() { const s = menu.sel; openBoard(); menu.sel = s; }
function openStall() {
  const rows = Object.keys(GOODS).filter(k => have(k) > 0).map(k => ({ icon: k, name: GOODS[k][0], n: have(k), price: GOODS[k][1], note: 'Sell one. Visitors pay about half as much again.', ok: true, fn: () => { const s = menu.sel; S.inv[k]--; earn(GOODS[k][1], SX(P.u, P.v), SY(P.u, P.v) - 34); openStall(); menu.sel = clamp(s, 0, menu.rows.length - 1); } }));
  openMenu({ title: 'Sell at the stall', coins: 1, rows, empty: 'Your bag has nothing to sell yet. Pick some crops or fruit first.' });
}
function openBuild() { openMenu({ title: 'Build with wood', wood: 1, rows: Object.keys(BUILD).map(k => { const b = BUILD[k]; return { icon: b.icon, name: b.name, wood: b.cost, note: b.note, ok: S.wood >= b.cost, why: 'That needs ' + b.cost + ' wood. You have ' + S.wood + '. Chop some trees.', fn: () => { menu = null; place = { k }; tool = 8; say('Choose a spot, then press E or click. Esc stops.', 4); } }; }) }); }
function openBag() {
  const rows = ['wood', 'hay', ...Object.keys(GOODS)].filter(k => have(k) > 0).map(k => { const f = GOODS[k] && GOODS[k][2]; return { icon: k, name: k === 'wood' ? 'Wood' : k === 'hay' ? 'Hay' : GOODS[k][0], n: have(k), note: k === 'wood' ? 'For building and for the oven.' : k === 'hay' ? 'Animals eat this.' : f ? 'Eat one.' : k === 'wheat' ? 'Bake it into bread at the oven.' : 'Sell this at the stall.', ok: true, fn: () => { if (!f) return; const s = menu.sel; eat(k); openBag(); menu.sel = clamp(s, 0, menu.rows.length - 1); } }; });
  openMenu({ title: 'Your bag', rows, empty: 'Your bag is empty.' });
}
function openHelp() { openMenu({ title: 'How to play', help: ['Walk: arrow keys or WASD, or click.', 'Use what is in front of you: E, Space, or click it.', 'Tools and seeds: keys 1 to 9, or click a slot.', 'Build: B.  Bag: I.  Eat: F.  Drink from the can: Q.', 'Crops grow overnight if you watered them.', 'Animals need hay and water every day.', 'Sound on or off: M.  Close: Esc.'], rows: [{ name: 'Back to the farm', ok: true, fn: () => { menu = null; } }, { name: 'Start a new farm', ok: true, note: 'This erases the farm you have now.', fn: () => openMenu({ title: 'Start again?', help: ['Your farm on day ' + S.day + ' will be erased.', 'This cannot be undone.'], rows: [{ name: 'Keep my farm', ok: true, fn: () => { menu = null; } }, { name: 'Erase it and start again', ok: true, fn: () => { menu = null; try { localStorage.removeItem(SAVE); } catch (e) { } begin(null); } }] }) }] }); }
function eat(k) { if (!k) { k = Object.keys(GOODS).filter(q => GOODS[q][2] && have(q)).sort((a, b) => GOODS[a][1] - GOODS[b][1])[0]; if (!k) { say('You have nothing to eat. Pick apples or carrots.'); return sound('no'); } } if (S.food >= 99) return say('You are not hungry.', 2); S.inv[k]--; S.food = Math.min(100, S.food + GOODS[k][2]); sound('pick'); floats.push({ icon: k, text: 'yum', x: SX(P.u, P.v), y: SY(P.u, P.v) - 34, t: 0 }); }
function drink() { if (!S.can) { say('Your can is empty. Fill it at the well or the pond.'); return sound('no'); } if (S.water >= 99) return say('You are not thirsty.', 2); act('drink', .5, .25, () => { S.can--; S.water = Math.min(100, S.water + 20); sound('drink'); }); }

// ---------- input
const K = new Set(); let useDown = false, useWait = 0;
const cvs = document.getElementById('c'), X = cvs.getContext('2d'); let VW = 320, VH = 240, SC = 3, dpr = 1;
function size() {
  dpr = window.devicePixelRatio || 1; const w = innerWidth * dpr, h = innerHeight * dpr; let s = Math.max(1, Math.ceil(w / MW), Math.ceil(h / MH), R(h / 330)); if (w / s < 244) s = Math.max(1, Math.floor(w / 244)); SC = s; VW = Math.min(MW, Math.ceil(w / s)); VH = Math.min(MH, Math.ceil(h / s));
  cvs.width = VW; cvs.height = VH; cvs.style.width = VW * s / dpr + 'px'; cvs.style.height = VH * s / dpr + 'px'; cvs.style.left = Math.max(0, Math.floor((w - VW * s) / 2)) / dpr + 'px'; cvs.style.top = Math.max(0, Math.floor((h - VH * s) / 2)) / dpr + 'px'; for (const c of [shc, lit, mix, msk]) { c.width = VW; c.height = VH; } X.imageSmoothingEnabled = false;
}
const shc = mk(8, 8), lit = mk(8, 8), mix = mk(8, 8), msk = mk(8, 8), sil = mk(64, 80);
const at = e => { const b = cvs.getBoundingClientRect(); return [Math.floor((e.clientX - b.left) / b.width * VW), Math.floor((e.clientY - b.top) / b.height * VH)]; };
addEventListener('resize', size);
addEventListener('keydown', e => {
  if (e.metaKey || e.ctrlKey || e.altKey) return; const k = e.key.toLowerCase(); if (['arrowup', 'arrowdown', 'arrowleft', 'arrowright', ' ', 'tab'].includes(k)) e.preventDefault(); if (e.repeat && !menu) return; mouse.on = false; if (fade) return;
  if (mode === 'title') { if (['enter', ' ', 'e'].includes(k)) titleGo(titleSel); if (['arrowdown', 's', 'arrowup', 'w'].includes(k) && load()) titleSel = 1 - titleSel; return; }
  if (menu) { const n = menu.rows.length; if (k === 'escape' || k === 'i' || k === 'b' || k === 'h') { menu = null; sound('open'); } else if (n && (k === 'arrowdown' || k === 's')) menu.sel = (menu.sel + 1) % n; else if (n && (k === 'arrowup' || k === 'w')) menu.sel = (menu.sel + n - 1) % n; else if (['enter', ' ', 'e'].includes(k) && !e.repeat) choose(menu.sel); return; }
  if (k === 'escape') { if (place) place = null; else openHelp(); return; } if (k >= '1' && k <= '9') { setTool(+k - 1); return; }
  if (k === 'b') return openBuild(); if (k === 'i' || k === 'tab') return openBag(); if (k === 'h') return openHelp(); if (k === 'f') return eat(); if (k === 'q') { if (!P.act) drink(); return; } if (k === 'm') { mute = !mute; return say(mute ? 'Sound off.' : 'Sound on.', 1.5); }
  if (['e', ' ', 'enter'].includes(k)) { useDown = true; use(); } else { K.add(k); P.path = null; P.goal = null; P.next = null; }
});
addEventListener('keyup', e => { const k = e.key.toLowerCase(); K.delete(k); if (['e', ' ', 'enter'].includes(k)) useDown = false; });
addEventListener('blur', () => { K.clear(); useDown = false; if (S && mode === 'play') save(); });
document.addEventListener('visibilitychange', () => { if (document.hidden && S && mode === 'play') save(); });
cvs.addEventListener('pointermove', e => { [mouse.x, mouse.y] = at(e); mouse.on = true; if (menu) { const i = rowAt(mouse.x, mouse.y); if (i >= 0) menu.sel = i; } if (mode === 'title') { const i = titleHit(mouse.x, mouse.y); if (i >= 0) titleSel = i; } });
cvs.addEventListener('pointerdown', e => {
  cvs.focus(); [mouse.x, mouse.y] = at(e); mouse.on = true; if (fade || e.button) return; if (mode === 'title') { const i = titleHit(mouse.x, mouse.y); if (i >= 0) titleGo(i); return; }
  if (menu) { const i = rowAt(mouse.x, mouse.y); if (i >= 0) choose(i); else if (!menu.box || mouse.x < menu.box[0] || mouse.x > menu.box[0] + menu.box[2] || mouse.y < menu.box[1] || mouse.y > menu.box[1] + menu.box[3] || (mouse.x > menu.box[0] + menu.box[2] - 26 && mouse.y < menu.box[1] + 26)) menu = null; return; }
  for (const h of hot) if (mouse.x >= h.x && mouse.x < h.x + h.w && mouse.y >= h.y && mouse.y < h.y + h.h) return h.fn();
  click(mouse.x + cam.x, mouse.y + cam.y);
});
cvs.addEventListener('wheel', e => { e.preventDefault(); if (mode === 'play' && !menu && Math.abs(e.deltaY) > 2 && performance.now() > (size.w || 0)) { size.w = performance.now() + 90; setTool((tool + (e.deltaY > 0 ? 1 : 8)) % 9); } }, { passive: false });
cvs.addEventListener('contextmenu', e => { e.preventDefault(); place = null; });
function setTool(i) { tool = i; if (i !== 8) place = null; sound('open'); if (i === 8) openBuild(); }
function choose(i) { const r = menu.rows[i]; if (!r) return; menu.sel = i; if (r.ok === false) { say(r.why || 'Not yet.', 3); return sound('no'); } r.fn(); }
function use() { if (place) return build(...placeSpot()); if (P.act || P.hop) return; const t = targetNear(); if (t && t.run) { faceTo(t.o ? t.o.x : t.x, t.o ? t.o.y : t.y + 20); t.run(); } }
function faceTo(x, y) { const dx = x - SX(P.u, P.v), dy = y - SY(P.u, P.v); if (Math.hypot(dx, dy) < 3) return; P.face = (dy < -3 ? 'n' : 's') + (dx < 0 ? 'w' : 'e'); P.aim = [dx, dy]; }
function objectAt(x, y) { // topmost thing whose pixels are under the pointer
  let best = null; const seen = (n, ox, oy) => { const f = F[n], a = x - ox + f[4], b = y - oy + f[5]; return a >= 0 && b >= 0 && a < f[2] && b < f[3] && alpha[(f[1] + b) * 1024 + f[0] + a]; };
  for (const g of visitors) if (g.state === 'wait' && x > g.x - 9 && x < g.x + 9 && y > g.y - 44 && y < g.y + 3) return { g }; for (const a of S.animals) { const r = a.k === 'hen' ? 9 : 20; if (!a.in && x > a.x - r && x < a.x + r && y > a.y - r * 1.4 && y < a.y + 5) return { a }; }
  for (const o of allObjects()) if (o.s && USE.has(o.k) && seen(spriteOf(o), o.x, o.y) && (!best || o.key > best.o.key)) best = { o }; return best;
}
function click(x, y) {
  if (place) return build(...placeSpot()); if (P.act || P.hop) { P.next = [x, y]; return; } const h = objectAt(x, y); let [u, v] = UV(x, y);
  const go = (b, reach, then, m) => { P.path = route(P.u, P.v, (b[0] + b[2]) / 2, (b[1] + b[3]) / 2, 0); P.goal = { b, reach, then, m, tries: 0 }; };
  if (h && h.o && h.o.k === 'house') return go([7.1, 5.2, 7.1, 5.2], .5, () => { P.aim = [0, -1]; P.face = 'ne'; const a = actionsFor(h.o); a.run(); });
  if (h && h.o) return go(h.o.b, .8, () => { const a = actionsFor(h.o); faceTo(h.o.x, h.o.y); if (a && a.run) a.run(); else if (a) say(a.label + '.', 2); });
  if (h) { const m = h.a || h.g; return go([m.u, m.v, m.u, m.v], h.g ? 1.4 : 1, () => { const a = h.a ? animalAction(m) : visitorAction(m); faceTo(m.x, m.y); if (a && a.run) a.run(); else if (a) say(a.label + '.', 2); }, m); }
  const tu = Math.floor(u), tv = Math.floor(v), T = tileAction(tu, tv); if (T && T.run) return go([tu + .2, tv + .2, tu + .8, tv + .8], .7, () => { faceTo(SX(tu + .5, tv + .5), SY(tu + .5, tv + .5)); const a = tileAction(tu, tv); if (a && a.run) a.run(); });
  if (surf(x, y) === 'w' && !onDock(u, v)) return go([u, v, u, v], 1.5, () => { faceTo(x, y); act('drink', .5, .25, () => fill(SX(P.u, P.v) + P.aim[0] * .3, SY(P.u, P.v) + 6)); }); P.goal = null; P.path = route(P.u, P.v, u, v); if (!P.path.length) P.path = null;
}
function placeSpot() { const b = BUILD[place.k]; let u, v; if (mouse.on) [u, v] = UV(mouse.x + cam.x, mouse.y + cam.y); else { const n = Math.hypot(P.aim[0], P.aim[1] * 1.4); [u, v] = UV(SX(P.u, P.v) + P.aim[0] / n * (12 + 9 * b.w), SY(P.u, P.v) + P.aim[1] / n * (9 + 7 * b.w)); } return [Math.floor(u - (b.w - 1) / 2), Math.floor(v - (b.h - 1) / 2)]; }
const canPlace = (u, v) => { const b = BUILD[place.k]; return footprintClear(u, v, b.w, b.h, false) && Math.hypot(u + b.w / 2 - P.u, v + b.h / 2 - P.v) < 9 && S.wood >= b.cost; };
function build(u, v) {
  const k = place.k, b = BUILD[k]; if (P.act) return; if (S.wood < b.cost) { place = null; say('You need ' + b.cost + ' wood for that. Chop some trees.'); return sound('no'); } if (!canPlace(u, v)) { say('There is no room there. Try open grass near you.', 2); return sound('no'); }
  faceTo(SX(u + b.w / 2, v + b.h / 2), SY(u + b.w / 2, v + b.h / 2)); act('ham', .5, .3, () => {
    S.wood -= b.cost; for (let i = 0; i < b.w; i++) for (let j = 0; j < b.h; j++) S.gone.push(key(u + i, v + j)); if (k === 'plank') { S.tiles[key(u, v)] = { plank: 1 }; paintTiles([[u, v]]); } else S.built.push({ k, u, v, n: k === 'barrel' ? 12 : 0 }); sound('build'); bits(8, SX(u + b.w / 2, v + b.h / 2), SY(u + b.w / 2, v + b.h / 2), ['wl5', 'wl3', 'ta2'], { w: 8 * b.w }); rebuild(); deco(); count(k);
    if (S.wood < b.cost || b.cost > 1) place = null; if (!place) save();
  });
}

// ---------- each moment
function step(dt) {
  clock += dt; if (fade) { const b = fade.t; fade.t += dt; if (b < .7 && fade.t >= .7) fade.mid(); if (fade.t > 1.5) fade = null; if (b < .7) return; }
  for (const q of toasts) q.t += dt; toasts = toasts.filter(q => q.t < q.d); for (const f of floats) f.t += dt; floats = floats.filter(f => f.t < 1.3);
  for (const b of parts) { b.t += dt; b.vy += b.g * dt; b.x += b.vx * dt; b.y += b.vy * dt; if (b.floor && b.y > b.floor) { b.y = b.floor; b.vx = b.vy = b.g = 0; } } parts = parts.filter(b => b.t < b.d);
  for (const o of OBJ) { if (o.shake) o.shake = Math.max(0, o.shake - dt); if (o.fall) { o.fall.t += dt; if (o.fall.t > .62) felled(o); } if (o.bake) { o.bake -= dt; if (Math.random() < dt * 14) parts.push({ x: o.x + 11, y: o.y - 50, vx: rnd(2, 7), vy: rnd(-14, -8), g: -2, c: pick(['wh1', 'rl3', 'wh2']), t: 0, d: 1.4, s: 2 }); if (o.bake <= 0) { o.bake = 0; sound('goal'); give('bread', 1, o.x + 30, o.y - 34); say('The bread is ready.', 2); count('bread'); } } }
  if (Math.random() < dt * 3) parts.push({ x: 244 + rnd(-2, 2), y: 62, vx: rnd(1, 6), vy: rnd(-12, -7), g: -1, c: pick(['wh1', 'rl3', 'wh0']), t: 0, d: rnd(1.4, 2.6), s: pick([2, 2, 3]) });
  if (mode !== 'play' || menu) { ambient(dt); return; }
  S.t += dt / .32; S.water = Math.max(0, S.water - dt * .19); S.food = Math.max(0, S.food - dt * .13); if (S.water < 15 && !S.wd) { S.wd = 1; say('You are thirsty. Drink at the well, or press Q to drink from the can.'); } if (S.water > 30) S.wd = 0; if (S.food < 15 && !S.fd) { S.fd = 1; say('You are hungry. Press F to eat something.'); } if (S.food > 30) S.fd = 0;
  if ((S.sv = (S.sv || 0) + dt) > 20) { S.sv = 0; save(); } if (S.t >= LATE) return sleep(true); farmer(dt); ambient(dt); visitorStep(dt); itemStep(dt);
}
function farmer(dt) {
  P.blink -= dt; if (P.blink < -.12) P.blink = rnd(1.5, 4); if (P.hop) { const h = P.hop; h.t += dt / .34; const t = Math.min(1, h.t); P.u = h.u0 + (h.u1 - h.u0) * t; P.v = h.v0 + (h.v1 - h.v0) * t; P.z = R(Math.sin(t * Math.PI) * 15); if (t >= 1) { P.hop = null; P.z = 0; sound('step'); } return; } P.z = 0;
  if (P.act) { const a = P.act; a.t += dt; if (!a.done && a.t >= a.hit) { a.done = true; a.fn(); } if (a.t >= a.dur) { P.act = null; if (P.next && !menu) { const n = P.next; P.next = null; click(...n); return; } if (useDown && !menu) { const t = targetNear(); if (t && t.run && t.again) t.run(); else if (place) build(...placeSpot()); } } return; }
  let dx = (K.has('d') || K.has('arrowright') ? 1 : 0) - (K.has('a') || K.has('arrowleft') ? 1 : 0), dy = (K.has('s') || K.has('arrowdown') ? 1 : 0) - (K.has('w') || K.has('arrowup') ? 1 : 0); const plank = S.tiles[key(Math.floor(P.u), Math.floor(P.v))], sp = (S.water <= 0 || S.food <= 0 ? 34 : 60) * (plank && plank.plank ? 1.45 : 1);
  if (dx || dy) { P.path = null; const L = Math.hypot(dx, dy), vx = dx / L * sp, vy = dy / L * sp * .68; walk(vx * dt, vy * dt); look(vx, vy); P.walk += dt; if (Math.floor(P.walk * 3.3) !== Math.floor((P.walk - dt) * 3.3)) sound('step'); }
  else if (P.path && P.path.length) {
    const g = P.goal; if (g && g.m) g.b = [g.m.u, g.m.v, g.m.u, g.m.v]; if (g && boxDist(g.b, P.u, P.v) < g.reach) { P.path = null; P.goal = null; P.walk = 0; g.then(); return; } follow(P, sp, dt); if (P.dx !== undefined) look(P.dx, P.dy); P.walk += dt;
    if (!P.path.length) { P.walk = 0; const q = P.goal; if (q && q.m && q.tries++ < 8 && boxDist(q.b, P.u, P.v) >= q.reach) { P.path = route(P.u, P.v, q.m.u, q.m.v); if (P.path.length) return; } P.goal = null; P.path = null; if (q && boxDist(q.b, P.u, P.v) < q.reach + .5) q.then(); else if (q) say('You cannot get there from here.', 2); }
  } else { if (P.goal && P.path) { const g = P.goal; P.goal = P.path = null; if (boxDist(g.b, P.u, P.v) < g.reach + .5) g.then(); } P.walk = 0; }
}
function look(dx, dy) { P.aim = [dx, dy]; const n = Math.abs(dy) < 3 ? P.face[0] : dy < 0 ? 'n' : 's', e = Math.abs(dx) < 3 ? P.face[1] : dx < 0 ? 'w' : 'e'; P.face = n + e; }
function walk(dx, dy) {
  const x = SX(P.u, P.v), y = SY(P.u, P.v), tryTo = (a, b) => { const [u, v] = UV(x + a, y + b), q = blocked(u, v); if (!q || (blocked(P.u, P.v) && boxOut(u, v))) { P.u = u; P.v = v; return 0; } return q; }; const q = tryTo(dx, dy); if (!q) { P.push = 0; return; }
  if (q === 2) { P.push = (P.push || 0) + 1; if (P.push > 10) { const L = Math.hypot(dx, dy); for (const d of [18, 22, 27]) { const [u, v] = UV(x + dx / L * d, y + dy / L * d * .9); if (!blocked(u, v)) { P.hop = { u0: P.u, v0: P.v, u1: u, v1: v, t: 0 }; P.push = 0; sound('hop'); return; } } } }
  // slide along whatever is in the way: try the two ground directions, then a small sidestep
  const s = Math.hypot(dx, dy), along = [[14, -8], [12, 8]].map(([a, b]) => { const l = Math.hypot(a, b), k = (dx * a + dy * b) / (l * l); return [a * k, b * k]; }).sort((a, b) => Math.hypot(...b) - Math.hypot(...a)); for (const [a, b] of along) if (Math.hypot(a, b) > s * .2 && !tryTo(a, b)) return;
}
const boxOut = (u, v) => { const x = SX(u, v), y = SY(u, v); return x > 6 && x < 634 && y > 34 && y < 397 && surf(x, y) !== 'w'; };
const inPen = (u, v) => { const x = SX(u, v), y = SY(u, v); return x > 26 && x < 612 && y > 66 && y < 386 && surf(x, y) !== 'w'; };
function itemStep(dt) {
  const px = SX(P.u, P.v), py = SY(P.u, P.v); for (const i of items) { i.t += dt; if (i.z > 0 || i.vz > 0) { i.vz -= 240 * dt; i.z = Math.max(0, i.z + i.vz * dt); if (!i.z) i.vz = i.vz < -40 ? -i.vz * .35 : 0; } const d = Math.hypot(i.x - px, (i.y - py) * 1.4); if (i.t > .7 && d < (i.still ? 22 : 74)) { const s = Math.min(1, (i.t * 60 + 60) * dt / Math.max(d, 1)); i.x += (px - i.x) * s; i.y += (py - i.y) * s; if (d < 9) { i.dead = 1; give(i.k, 1, px, py - 34); sound('pick'); } } } items = items.filter(i => !i.dead);
}
function ambient(dt) {
  if (!S) return; const night = S.t > 20 * 60 + 15, homeOf = a => S.built.find(b => b.k === (a.k === 'hen' ? 'coop' : 'shed'));
  for (const a of S.animals) {
    if (a.in) { if (!night) a.in = false; else continue; } a.t -= dt; const sp = a.k === 'hen' ? 17 : 11, h = homeOf(a);
    if (night && h) { const tu = h.u + (a.k === 'hen' ? .7 : 1.2), tv = h.v + 3; if (Math.hypot(a.u - tu, a.v - tv) < 1 || S.t > 21.5 * 60) { a.in = true; a.u = tu; a.v = tv + .2; continue; } if (a.mode !== 'home') { a.mode = 'home'; a.path = route(a.u, a.v, tu, tv + .2); } if (follow(a, sp * 1.6, dt)) a.mode = 'idle'; a.face = (a.dy < 0 ? 'n' : 's') + (a.dx < 0 ? 'w' : 'e'); a.f += dt * 6; }
    else if (a.mode === 'walk') { const [u, v] = UV(SX(a.u, a.v) + a.gx * sp * dt, SY(a.u, a.v) + a.gy * sp * dt); if (blocked(u, v, a.k === 'hen' ? .2 : .85) && !blocked(a.u, a.v, a.k === 'hen' ? .2 : .85)) a.t = 0; else if (inPen(u, v)) { a.u = u; a.v = v; } else a.t = 0; a.f += dt * (a.k === 'hen' ? 9 : 5); }
    if (a.t <= 0) { const r = Math.random(), hu = h ? h.u + 1 : a.hu, hv = h ? h.v + 4 : a.hv; if (r < .42) { a.mode = 'eat'; a.t = rnd(1.2, 3); } else if (r < .55) { a.mode = 'idle'; a.t = rnd(.6, 1.8); } else { a.mode = 'walk'; a.t = rnd(.8, 2.4); let g = rnd(0, 6.283); const far = Math.hypot(a.u - hu, a.v - hv) > (a.k === 'hen' ? 4.5 : 4) || !inPen(a.u + a.gx * 1.5, a.v); a.gx = Math.cos(g); a.gy = Math.sin(g) * .6; if (far) { const x = SX(hu, hv) - SX(a.u, a.v), y = SY(hu, hv) - SY(a.u, a.v), l = Math.hypot(x, y); a.gx = x / l; a.gy = y / l; } if (a.k !== 'hen') { a.gx = Math.sign(a.gx || 1) * .85; a.gy = Math.sign(a.gy || 1) * .5; } a.face = (a.gy < 0 ? 'n' : 's') + (a.gx < 0 ? 'w' : 'e'); } }
    if (a.mode === 'eat' && mode === 'play') { const t = S.tiles[key(Math.floor(a.u), Math.floor(a.v))]; if (t && t.c && t.g > 0 && Math.random() < dt * .22) { t.g--; sound(a.k === 'hen' ? 'hen' : 'baa'); bits(5, a.x, a.y - 3, ['pl2', 'pl3']); say('A ' + a.k + ' is eating your ' + PLURAL[t.c] + '. A fence would keep it out.'); } }
    a.x = R(SX(a.u, a.v)); a.y = R(SY(a.u, a.v));
  }
  for (const d of ducks) { d.t -= dt; if (d.t < 0) { d.t = rnd(1.5, 5); const g = rnd(0, 6.283), s = Math.random() < .35 ? 0 : 7; d.vx = Math.cos(g) * s; d.vy = Math.sin(g) * s * .6; } const x = d.x + d.vx * dt, y = d.y + d.vy * dt; if ([[0, 0], [-9, -4], [9, -4], [0, 6], [-8, 5], [8, 5]].every(([a, b]) => surf(x + a, y + b) === 'w') && !(x > 442 && x < 510 && y > 238 && y < 296)) { d.x = x; d.y = y; if (Math.abs(d.vx) > 1) d.l = d.vx < 0; } else d.t = 0; }
  if (S.rain && Math.random() < dt * 60) for (let i = 0; i < 2; i++) parts.push({ x: cam.x + rnd(0, VW), y: cam.y + rnd(0, VH), vx: 0, vy: 0, g: 0, c: 'te1', t: 0, d: .16, s: 2, ring: 1 });
}
const ducks = [{ x: 497, y: 246 }, { x: 518, y: 239 }, { x: 517, y: 281 }].map(d => ({ ...d, vx: 0, vy: 0, t: 1, l: true }));

// ---------- visitors come along the roads, wait at the stall, and leave happy
const SPOTS = [[2.1, 11.6], [3.6, 11.6], [5.1, 11.6]], GATES = [[505, 392], [84, 392], [630, 52]].map(q => UV(...q));
function visitorStep(dt) {
  if (S.t > S.next && S.t < 18 * 60 && visitors.length < 3) {
    const spot = [0, 1, 2].find(i => !visitors.some(g => g.spot === i && g.state !== 'go')), names = ['rabbit', 'fox', 'bear', 'frog'].filter(n => !visitors.some(g => g.n === n)), pool = ['carrot', 'carrot', 'apple']; if (S.day > 1) pool.push('cabbage', 'orange', 'egg', 'wheat'); if (S.day > 2) pool.push('honey', 'bread', 'pumpkin'); if (S.animals.some(a => a.k === 'cow')) pool.push('milk', 'milk'); if (S.animals.some(a => a.k === 'sheep')) pool.push('wool'); for (const k in GOODS) if (have(k) > 1) pool.push(k);
    if (spot !== undefined && names.length) { const g = pick(GATES), k = S.n.sold ? pick(pool) : 'carrot', n = GOODS[k][1] > 9 ? 1 : pick([1, 2, 2, 3]), v = { n: pick(names), u: g[0], v: g[1], home: g, spot, state: 'come', want: { k, n, pay: Math.ceil(GOODS[k][1] * n * 1.5) }, f: 0, l: false }; v.path = route(v.u, v.v, ...SPOTS[spot]); visitors.push(v); } S.next = S.t + rnd(55, 130);
  }
  for (const g of visitors) { if (g.state !== 'wait') { const done = follow(g, 30, dt); g.f += dt; g.l = (g.dx || 0) < 0; if (done) { if (g.state === 'come') { g.state = 'wait'; g.f = 0; } else g.dead = 1; } } else if (S.t > 19.5 * 60) { g.state = 'go'; g.path = route(g.u, g.v, ...g.home); } g.x = R(SX(g.u, g.v)); g.y = R(SY(g.u, g.v)); } visitors = visitors.filter(g => !g.dead);
}

// ---------- drawing the farm
const bayer = [0, 8, 2, 10, 12, 4, 14, 6, 3, 11, 1, 9, 15, 7, 13, 5], tones = []; for (let l = 0; l <= 16; l++) { const c = mk(4, 4), x = c.getContext('2d'); x.fillStyle = '#000'; bayer.forEach((b, i) => { if (b < l) x.fillRect(i % 4, i >> 2, 1, 1); }); tones.push(c); }
const pools = {}; function pool(rx, ry) { const k = rx + ',' + ry; if (pools[k]) return pools[k]; const c = mk(rx * 2, ry * 2), x = c.getContext('2d'); x.fillStyle = '#000'; for (let j = 0; j < ry * 2; j++) for (let i = 0; i < rx * 2; i++) { const d = Math.hypot((i - rx + .5) / rx, (j - ry + .5) / ry) + .03 * Math.sin(Math.atan2(j - ry, i - rx) * 7); if (d < .74 || (d < 1 && bayer[(j & 3) * 4 + (i & 3)] < (1 - d) / .26 * 16)) x.fillRect(i, j, 1, 1); } return pools[k] = c; }
function scene(x, p) {
  const cx = cam.x, cy = cam.y, list = [], L = [], vis = (px, py, f) => px - f[4] < cx + VW && px - f[4] + f[2] > cx && py - f[5] < cy + VH && py - f[5] + f[3] > cy; x.drawImage(G[p].lit, -cx, -cy);
  const sh = shc.getContext('2d'); sh.globalCompositeOperation = 'source-over'; sh.clearRect(0, 0, VW, VH); const stencil = (n, a, b) => { const f = F[n]; sh.drawImage(A[0], f[0], f[1], f[2], f[3], a - f[4] - cx, b - f[5] - cy, f[2], f[3]); };
  const objs = allObjects(); for (const o of objs) if (o.sh && !o.fall) { if ((o.k === 'tree' || o.k === 'fruit') && treeState(o) === 1) stencil('sh_stump', o.x, o.y); else stencil(o.sh, o.x, o.y); }
  if (P.x) stencil('sh_os', P.x, P.gy); for (const a of S.animals) if (!a.in) stencil(a.k === 'hen' ? 'sh_os' : 'sh_ol', a.x, a.y); for (const g of visitors) if (g.x) stencil('sh_om', g.x, g.y); for (const i of items) stencil('sh_os', R(i.x), R(i.y)); sh.globalCompositeOperation = 'source-in'; sh.drawImage(G[p].sh, -cx, -cy); x.drawImage(shc, 0, 0);
  // water glints drift between three drawings
  D.rip.forEach(([a, b], i) => { const t = (clock * .55 + i * .37) % 3; if (t < 1.7) spr(x, p, 'rip' + ((i + (t | 0)) % 4), a - cx + (t > .8 ? 1 : 0), b - cy); }); for (const f of D.floor) spr(x, p, f[0], R(SX(f[1], f[2])) - cx, R(SY(f[1], f[2])) - cy);
  for (const o of objs) {
    if (!o.s) continue; const n = spriteOf(o), f = F[n]; if (o.fall) { L.push({ k: o.key + .5, fall: o }); continue; } if (!vis(o.x, o.y, f)) continue; const dx = o.shake ? (Math.floor(o.shake * 28) % 2 ? 1 : -1) : 0;
    if (o.parts) for (const q of o.parts) L.push({ k: q[2], n, x: o.x + dx, y: o.y, cx: q[0], cw: q[1], o }); else L.push({ k: o.key, n, x: o.x + dx, y: o.y, o, wind: (o.k === 'tree' || o.k === 'fruit') && f[3] > 40 && !dx ? Math.sin(clock * .9 + o.u * .7 - o.v * .5) > .5 : 0 });
  }
  for (const d of DECO) if (vis(d.x, d.y, F[d.s])) L.push({ k: d.y, n: d.s, x: d.x, y: d.y });
  for (const k in S.tiles) { const t = S.tiles[k]; if (!t.c) continue; const [u, v] = k.split(',').map(Number), a = R(SX(u, v)), b = R(SY(u, v)); if (a > cx - 40 && a < cx + VW + 20 && b > cy - 30 && b < cy + VH + 40) L.push({ k: b, n: 'crop_' + t.c + '_' + STAGE(t) + '_' + (((u * 5 + v * 3) % 3 + 3) % 3), x: a, y: b }); }
  // moving figures: judged against each big thing at their own column, so they never get sliced
  const boxed = objs.filter(o => o.parts || (o.b && o.s && F[o.s][3] > 24)), mover = (px, py, w, q) => { let lo = py, hi = 1e9; for (const o of boxed) { const f = F[spriteOf(o)]; if (px + w < o.x - f[4] || px - w > o.x - f[4] + f[2] || py < o.y - f[5] - 4 || py - 40 > o.y - f[5] + f[3]) continue; const fr = o.parts ? front(o.b, px) : o.key; const ks = o.parts ? o.parts.filter(r => o.x - f[4] + r[0] + 4 > px - w && o.x - f[4] + r[0] < px + w).map(r => r[2]) : [o.key]; if (!ks.length) continue; if (py > fr) lo = Math.max(lo, Math.max(...ks) + .01); else hi = Math.min(hi, Math.min(...ks) - .01); } q.k = lo > py ? lo : Math.min(lo, hi); L.push(q); };
  for (const a of S.animals) if (!a.in) { const w = a.mode === 'walk' || a.mode === 'home'; let n; if (a.k === 'hen') n = 'hen_' + a.c + '_' + (a.face[1] === 'w' ? 'l' : 'r') + (a.mode === 'eat' ? (Math.floor(clock * 3 + a.hu) % 3 ? 3 : 0) : w ? 1 + Math.floor(a.f) % 2 : 0); else { const base = a.k === 'sheep' && a.shorn ? 'shorn' : a.k; n = base + '_' + (a.mode === 'eat' ? a.face.replace('n', 's') + '_eat' : a.face + '_' + (w ? Math.floor(a.f) % 4 : 0)); } mover(a.x, a.y, a.k === 'hen' ? 5 : 14, { n, x: a.x, y: a.y }); }
  for (const g of visitors) if (g.x) { const w = g.state !== 'wait', s = w ? [0, 1, 0, 2][Math.floor(g.f * 7) % 4] : 0, bob = !w && Math.floor(clock * 1.6 + g.spot) % 4 === 0 ? 0 : 0; mover(g.x, g.y, 6, { n: 'v_' + g.n + '_' + (g.l ? 'l' : 'r') + s, x: g.x, y: g.y - (s ? 1 : 0) + bob }); }
  for (const i of items) mover(R(i.x), R(i.y), 4, { n: i.k === 'wood' ? 'log' : i.k === 'sapling' ? 'sapling' : 'i_' + i.k, x: R(i.x) - (i.k === 'egg' ? 3 : 0), y: R(i.y - i.z) - (i.k === 'egg' ? 6 : 0) }); for (const d of ducks) L.push({ k: d.y, n: d.l ? 'duck_l' : 'duck_r', x: R(d.x), y: R(d.y) + (Math.floor(clock * 1.5 + d.x) % 2 ? 1 : 0) });
  let me = null; if (mode === 'play' || P.x) { me = { n: pose(), x: P.x, y: P.gy - (P.z || 0), me: 1 }; mover(P.x, P.gy, 6, me); }
  L.sort((a, b) => a.k - b.k); const one = (c, q, ox, oy) => { if (q.fall) return falling(c, p, q.fall, ox, oy); const f = F[q.n], a = q.x - f[4] - ox, b = q.y - f[5] - oy; if (q.cw) c.drawImage(A[p], f[0] + q.cx, f[1], q.cw, f[3], a + q.cx, b, q.cw, f[3]); else if (q.wind) { const h = Math.floor(f[3] * .42); c.drawImage(A[p], f[0], f[1], f[2], h, a + 1, b, f[2], h); c.drawImage(A[p], f[0], f[1] + h, f[2], f[3] - h, a, b + h, f[2], f[3] - h); } else c.drawImage(A[p], f[0], f[1], f[2], f[3], a, b, f[2], f[3]); };
  for (const q of L) one(x, q, cx, cy);
  if (me) { // when a tree or roof covers the farmer, their shape still shows through it
    const i = L.indexOf(me), ox = P.x - 32, oy = P.gy - 66, big = L.slice(i + 1).filter(q => q.o && F[q.n][3] > 34 && q.x - F[q.n][4] < P.x + 8 && q.x - F[q.n][4] + F[q.n][2] > P.x - 8 && q.y - F[q.n][5] < P.gy && q.y > P.gy - 30); if (big.length) { const s = sil.getContext('2d'); s.globalCompositeOperation = 'source-over'; s.clearRect(0, 0, 64, 80); for (const q of big) one(s, q, ox, oy); s.globalCompositeOperation = 'source-in'; const f = F[me.n], t = mk(64, 80), tx = t.getContext('2d'); tx.drawImage(FLAT, f[0], f[1], f[2], f[3], me.x - f[4] - ox, me.y - f[5] - oy, f[2], f[3]); s.drawImage(t, 0, 0); x.drawImage(sil, ox - cx, oy - cy); }
  }
  const ov = OBJ.find(o => o.k === 'oven'); if (ov) for (let i = 0; i < 6; i++) { const a = Math.floor(clock * 7 + i * 1.7) % 4; x.fillStyle = D.pal[C[['or5', 'or4', 'or3', 'sa0'][(i + a) % 4]]]; x.fillRect(249 + i * 2 - cx, 263 - i - a % 2 - cy - (i % 2), 1, 1 + a % 2); }
  for (const b of parts) { x.fillStyle = col(b.c, p); if (b.ring) { x.fillRect(R(b.x) - cx - 1, R(b.y) - cy, 1, 1); x.fillRect(R(b.x) - cx + 1, R(b.y) - cy, 1, 1); } else x.fillRect(R(b.x) - cx, R(b.y) - cy, b.s, b.s); }
}
function falling(c, p, o, ox, oy) { const f = F[o.fall.s], t = Math.min(1, o.fall.t / .62), e = t * t, H = f[3]; for (let r = 0; r < H; r += 2) { const up = (H - r) / H, dx = R(o.fall.dir * up * e * H * .95), dy = R(up * H * (1 - Math.sqrt(Math.max(0, 1 - e * e * .92)))); c.drawImage(A[p], f[0], f[1] + r, f[2], 2, o.x - f[4] + dx - ox, o.y - f[5] + r + dy - oy, f[2], 2); } }
function pose() {
  const f = 'f_' + P.face + '_', a = P.act; if (P.hop) return f + 'walk0'; if (a) { const t = a.t / a.dur; if (a.kind === 'axe' || a.kind === 'hoe' || a.kind === 'ham') return f + a.kind + (t < .38 ? 0 : t < .58 ? 1 : 2); if (a.kind === 'can') return f + 'can' + (t < .3 ? 0 : 1); return f + (a.kind === 'drink' ? 'drink' : 'sow'); }
  if (P.walk > 0) return f + 'walk' + Math.floor(P.walk * 10) % 6; if (P.blink < 0) return f + 'blink'; return f + 'idle' + (Math.floor(clock * 1.4) % 2);
}
const phase = () => { const t = S.t, a = 18 * 60, b = 20.5 * 60; return t < a ? [0, 0, 0] : t < a + 24 ? [0, 1, (t - a) / 24] : t < b ? [1, 1, 0] : t < b + 24 ? [1, 2, (t - b) / 24] : [2, 2, 0]; };
function lamps() { const L = []; for (const o of allObjects()) if (o.k === 'lamp') L.push([o.x + 10, o.y - 12, 46, 36], [o.x + 14, o.y - 52, 11, 11]); L.push([331, 116, 10, 12], [235, 176, 10, 14], [322, 187, 17, 14], [288, 218, 34, 26], [256, 272, 26, 18], [P.x, P.gy - 12, 25, 21]); return L; }
function rain(x, p) { x.fillStyle = col('te1', p); for (let i = 0; i < VW * VH / 900; i++) { const a = (i * 97 + Math.floor(clock * 60) * 1) % VW, b = (i * 61 + Math.floor(clock * 230) + i * i % 37) % (VH + 8) - 6; x.fillRect(VW - a, b, 1, 5); } }
function draw() {
  P.x = R(SX(P.u, P.v)); P.gy = R(SY(P.u, P.v)); cam.x = clamp(P.x - (VW >> 1), 0, MW - VW); cam.y = clamp(P.gy - 14 - (VH >> 1), 0, MH - VH); if (mode === 'title') { cam.x = clamp(300 - (VW >> 1), 0, MW - VW); cam.y = clamp(215 - (VH >> 1), 0, MH - VH); }
  const [p, q, m] = phase(); scene(X, p); if (S.rain) rain(X, p);
  const over = (ph, mask) => { const c = mix.getContext('2d'); c.globalCompositeOperation = 'source-over'; scene(c, ph); if (S.rain) rain(c, ph); c.globalCompositeOperation = 'destination-in'; mask(c); X.drawImage(mix, 0, 0); };
  if (m > 0) over(q, c => { c.fillStyle = c.createPattern(tones[clamp(R(m * 16), 0, 16)], 'repeat'); c.fillRect(0, 0, VW, VH); });
  if (p === 2 || q === 2 && m > .4) over(p === 2 || m > .4 ? 1 : 0, c => { const k = msk.getContext('2d'); k.clearRect(0, 0, VW, VH); for (const [a, b, rx, ry] of lamps()) k.drawImage(pool(rx, ry), a - rx - cam.x, b - ry - cam.y); c.drawImage(msk, 0, 0); });
}

// ---------- writing and menus, at the same pixel size as the art
const texts = new Map();
function width(s) { let w = 0; for (const ch of s) w += (D.font[ch] || D.font['?'])[0].length + 1; return w - 1; }
function text(x, s, a, b, c) { s = String(s); const k = c + s; let t = texts.get(k); if (!t) { t = mk(Math.max(1, width(s)), 9); const g = t.getContext('2d'); g.fillStyle = D.pal[C[c]]; let o = 0; for (const ch of s) { const r = D.font[ch] || D.font['?']; r.forEach((q, j) => { for (let i = 0; i < q.length; i++) if (q[i] === '#') g.fillRect(o + i, j, 1, 1); }); o += r[0].length + 1; } if (texts.size > 600) texts.clear(); texts.set(k, t); } x.drawImage(t, a, b); return t.width; }
function rim(x, s, a, b, c, e) { for (const [i, j] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) text(x, s, a + i, b + j, e); text(x, s, a, b, c); }
function lines(s, w) { const o = []; let l = ''; for (const q of s.split(' ')) { const n = l ? l + ' ' + q : q; if (l && width(n) > w) { o.push(l); l = q; } else l = n; } if (l) o.push(l); return o; }
function nine(x, n, a, b, w, h, e) { // corners as drawn, edges and middle tiled
  const f = F[n], s = f[2], m = s - 2 * e, seg = L => { const o = [[0, 0, e]]; for (let i = e; i < L - e; i += m) o.push([e, i, Math.min(m, L - e - i)]); o.push([s - e, L - e, e]); return o; };
  for (const [sy, dy, hh] of seg(h)) for (const [sx, dx, ww] of seg(w)) x.drawImage(A[0], f[0] + sx, f[1] + sy, ww, hh, a + dx, b + dy, ww, hh);
}
const icon = (x, n, cx, cy) => { const f = F['i_' + n]; x.drawImage(A[0], f[0], f[1], f[2], f[3], cx - (f[2] >> 1), cy - (f[3] >> 1), f[2], f[3]); };
let hot = [], barTop = false;
function bar(a, b, v, c, hi, low, ic) { spr(X, 0, 'ui_bar', a + 9, b); const w = R(42 * v / 100); if (v > 20 || Math.floor(clock * 3) % 2) { X.fillStyle = D.pal[C[c]]; X.fillRect(a + 11, b + 2, w, 5); X.fillStyle = D.pal[C[hi]]; X.fillRect(a + 11, b + 2, w, 1); X.fillStyle = D.pal[C[low]]; X.fillRect(a + 11, b + 6, w, 1); } icon(X, ic, a + 5, b + 4); }
function bubbleAt(ic, x, y) { const f = F.bubble; X.drawImage(A[0], f[0], f[1], f[2], f[3], x - 8, y - f[3], f[2], f[3]); icon(X, ic, x - 8 + (f[2] >> 1), y - f[3] + 8); }
function hud() {
  hot = []; const cx = cam.x, cy = cam.y;
  // over the farm: what animals and visitors need
  for (const a of S.animals) if (!a.in && S.t < 20.5 * 60) { const n = a.prod ? (a.k === 'cow' ? 'milk' : 'wool') : !a.fed ? 'hay' : !a.wat ? 'drop' : null; if (n && Math.hypot(a.x - P.x, a.y - P.gy) < 110) bubbleAt(n, a.x - cx, a.y - cy - (a.k === 'hen' ? 15 : 30) - (Math.floor(clock * 2 + a.hu) % 2)); }
  for (const g of visitors) if (g.state === 'wait') { const x = g.x - cx, y = g.y - cy - 31; bubbleAt(g.want.k, x, y); if (g.want.n > 1) { rim(X, g.want.n, x + 5, y - 10, 'ln2', 'wh3'); } }
  for (const f of floats) { const x = R(f.x - cx), y = R(f.y - cy - Math.min(f.t, .6) * 18), w = f.text ? width(f.text) + 14 : 0; if (F['i_' + f.icon]) icon(X, f.icon, x - (w >> 1) + 4, y); if (f.text) { for (const [a, b] of [[-1, 0], [1, 0], [0, -1], [0, 1]]) text(X, f.text, x - (w >> 1) + 13 + a, y - 3 + b, 'ln0'); text(X, f.text, x - (w >> 1) + 13, y - 3, 'wh3'); } }
  const goal = GOALS[S.goal]; if (goal && !place) { const q = pointer(goal[3]); if (q) { // off screen, the arrow waits at the edge and points the way
    const x = q[0] - cx, y = q[1] - cy, x2 = clamp(x, 12, VW - 12), y2 = clamp(y, barTop ? 100 : 58, VH - 55), b = Math.floor(clock * 2.5) % 2, dx = Math.abs(x - x2) < 8 ? 0 : x - x2, dy = Math.abs(y - y2) < 20 ? 0 : y - y2, d = !dx && !dy ? '' : Math.abs(dx) >= Math.abs(dy) ? (dx < 0 ? '_l' : '_r') : dy < 0 ? '_u' : '', f = F['ui_arrow' + d];
    X.drawImage(A[0], f[0], f[1], f[2], f[3], R(x2) - (f[2] >> 1) + (d === '_l' ? -b : d === '_r' ? b : 0), R(y2) - (d === '_l' || d === '_r' ? f[3] >> 1 : f[3]) + (d === '_l' || d === '_r' ? 0 : b), f[2], f[3]); } }
  if (place) { const [u, v] = placeSpot(), b = BUILD[place.k], ok = canPlace(u, v); for (let i = 0; i < b.w; i++) for (let j = 0; j < b.h; j++) spr(X, 0, ok ? 'cursor' : 'cursor_bad', R(SX(u + i, v + j)) - cx, R(SY(u + i, v + j)) - cy); ghost(place.k, u, v, cx, cy); }
  let T = null; if (!P.act && !menu && !place && !fade) { T = targetNear(); if (T) { if (T.tile) spr(X, 0, T.dim ? 'cursor_bad' : 'cursor', R(SX(...T.tile)) - cx, R(SY(...T.tile)) - cy); const lb = T.label, w = width(lb) + (T.dim ? 10 : 22), x = clamp(R(T.x - cx) - (w >> 1), 2, VW - w - 2), y = clamp(R(T.y - cy) - 14, 40, VH - 60); nine(X, 'ui_note', x, y, w, 15, 4); if (!T.dim) { X.fillStyle = D.pal[C.ln3]; X.fillRect(x + 4, y + 3, 9, 9); text(X, 'E', x + 7, y + 4, 'wh3'); } text(X, lb, x + (T.dim ? 5 : 17), y + 4, T.dim ? 'ta0' : 'ln2'); } }
  // top left: day, time, coins, wood
  const h = Math.floor(S.t / 60) % 24, mi = Math.floor(S.t % 60 / 10) * 10, tm = 'Day ' + S.day + '   ' + h + ':' + String(mi).padStart(2, '0'); nine(X, 'ui_plate', 4, 4, 96, 34, 6); icon(X, S.t > 18.4 * 60 ? 'moon' : S.rain ? 'drop' : 'sun', 14, 14); text(X, tm, 24, 11, 'wh2'); icon(X, 'coin', 14, 28); text(X, S.coins, 23, 25, 'or5'); icon(X, 'wood', 58, 28); text(X, S.wood, 67, 25, 'wl5');
  // top right: water and food
  nine(X, 'ui_plate', VW - 70, 4, 66, 34, 6); bar(VW - 65, 9, S.water, 'te0', 'te1', 'sk1', 'drop'); bar(VW - 65, 23, S.food, 'or2', 'or4', 'or0', 'food'); hot.push({ x: VW - 70, y: 4, w: 66, h: 17, fn: () => P.act || drink() }, { x: VW - 70, y: 21, w: 66, h: 17, fn: () => eat() });
  if (goal) { const n = Math.min(S.n[goal[1]] || 0, goal[2]), s = goal[0] + (goal[2] > 1 ? '  ' + n + '/' + goal[2] : ''), w = width(s) + 12; if (VW > 330) { const x = clamp((VW - w) >> 1, 104, Math.max(104, VW - 74 - w)); nine(X, 'ui_note', x, 5, w, 16, 4); text(X, s, x + 6, 9, 'ln2'); } else { nine(X, 'ui_note', 4, 41, w, 16, 4); text(X, s, 10, 45, 'ln2'); } }
  // tools along the bottom
  const low = P.gy - cam.y; if (low > VH - 34) barTop = true; else if (low < VH - 58) barTop = false; const n = SLOTS.length, x0 = (VW - n * 21 - (VW > 243 ? 48 : 0)) >> 1, y0 = barTop ? (VW > 330 ? 44 : 62) : VH - 25; SLOTS.forEach(([k], i) => { const x = x0 + i * 21, on = i === tool; spr(X, 0, on ? 'ui_slot_on' : 'ui_slot', x, y0 - (on ? 2 : 0)); icon(X, k, x + 10, y0 + 9 - (on ? 2 : 0)); const q = k === 'can' ? S.can : k === 'sapling' ? S.sap : k.startsWith('seed_') ? S.seeds[k.slice(5)] : null; if (q !== null) { const w = width(String(q)); X.fillStyle = D.pal[C.ln3]; X.fillRect(x + 18 - w - 1, y0 + 11 - (on ? 2 : 0), w + 2, 8); text(X, q, x + 18 - w, y0 + 12 - (on ? 2 : 0), q ? 'wh3' : 'rp4'); } hot.push({ x, y: y0 - 2, w: 21, h: 24, fn: () => setTool(i) }); });
  const bx = x0 + n * 21 + 6; if (bx + 42 < VW) { spr(X, 0, 'ui_slot', bx, y0); icon(X, 'bag', bx + 10, y0 + 9); hot.push({ x: bx, y: y0, w: 20, h: 20, fn: openBag }); spr(X, 0, 'ui_slot', bx + 21, y0); text(X, '?', bx + 29, y0 + 6, 'ln2'); hot.push({ x: bx + 21, y: y0, w: 20, h: 20, fn: openHelp }); }
  const over = mouse.on && mouse.y > y0 - 2 && mouse.y < y0 + 22; if (over && !menu) { const i = Math.floor((mouse.x - x0) / 21); let s = i >= 0 && i < n ? SLOTS[i][1] + '  ' + (i + 1) : mouse.x >= bx && mouse.x < bx + 20 ? 'Bag  I' : mouse.x >= bx + 21 && mouse.x < bx + 41 ? 'Help  H' : ''; if (s && bx + 42 < VW || i >= 0 && i < n) { const w = width(s) + 10, x = clamp(mouse.x - (w >> 1), 2, VW - w - 2), y = barTop ? y0 + 23 : y0 - 20; nine(X, 'ui_plate', x, y, w, 16, 5); text(X, s, x + 5, y + 4, 'wh2'); } }
  if (toasts.length && !menu) { const s = lines(toasts[toasts.length - 1].text, Math.min(VW - 40, 250)), w = Math.max(...s.map(width)) + 16, hh = s.length * 11 + 9, x = (VW - w) >> 1, y = barTop ? y0 + 26 + (over ? 18 : 0) : y0 - hh - 6 - (over ? 18 : 0); nine(X, 'ui_plate', x, y, w, hh, 6); s.forEach((l, i) => text(X, l, x + 8, y + 6 + i * 11, 'wh2')); }
}
function ghost(k, u, v, cx, cy) { const G_ = { fence: ['fence_post', .5, .5], trough: ['trough_dry', .2, .15], barrel: ['rain_full', .5, .55], lamp: ['lamp', .5, .5], coop: ['hen_house', 0, .3], shed: ['cow_shed', .3, .3], plank: ['plank_0', 0, 0] }[k], f = F[G_[0]], t = mk(f[2], f[3]), c = t.getContext('2d'); c.drawImage(A[0], f[0], f[1], f[2], f[3], 0, 0, f[2], f[3]); c.globalCompositeOperation = 'destination-in'; c.fillStyle = c.createPattern(tones[10], 'repeat'); c.fillRect(0, 0, f[2], f[3]); X.drawImage(t, R(SX(u + G_[1], v + G_[2]) - f[4]) - cx, R(SY(u + G_[1], v + G_[2]) - f[5]) - cy); }
function pointer(k) {
  if (!k) return null; const near = L => L.sort((a, b) => Math.hypot(a[0] - P.x, a[1] - P.gy) - Math.hypot(b[0] - P.x, b[1] - P.gy))[0];
  if (k === 'tree') return near(OBJ.filter(o => o.k === 'tree' && !treeState(o) && o.y > 60 && !o.fall).map(o => [o.x, o.y - 30, 0])); if (k === 'dry' || k === 'ripe') return near(Object.keys(S.tiles).filter(q => { const t = S.tiles[q]; return t.c && (k === 'ripe' ? STAGE(t) === 3 && t.c === 'carrot' : STAGE(t) < 3 && !t.wet); }).map(q => { const [u, v] = q.split(',').map(Number); return [R(SX(u + .5, v + .5)), R(SY(u + .5, v + .5)) - 14]; }));
  if (k === 'visitor') return near(visitors.filter(g => g.state === 'wait').map(g => [g.x, g.y - 54])) || [R(SX(3.2, 10.3)), R(SY(3.2, 10.3)) - 24]; if (k === 'hen') return near(S.animals.filter(a => a.k === 'hen' && !a.in).map(a => [a.x, a.y - 36])); if (k === 'house') return [R(SX(6.7, 3.2)), R(SY(6.7, 3.2)) - 48]; if (k === 'oven') return [252, 226]; const o = OBJ.find(q => q.k === k); return o && [o.x - F[o.s][4] + (F[o.s][2] >> 1), o.y - F[o.s][5] - 2];
}
function rowAt(x, y) { if (!menu || !menu.hits) return -1; const h = menu.hits.find(h => x >= h[0] && x < h[0] + h[2] && y >= h[1] && y < h[1] + h[3]); return h ? h[4] : -1; }
function drawMenu() {
  const m = menu, W = Math.min(VW - 12, 226), rh = 17, help = (m.help || []).flatMap(l => lines(l, W - 34)), note = m.rows[m.sel] && m.rows[m.sel].note, nl = 2, H = 40 + help.length * 11 + (help.length ? 5 : 0) + m.rows.length * rh + (m.rows.some(r => r.note) ? nl * 11 + 6 : 0) + (m.rows.length ? 0 : 26), x = (VW - W) >> 1, y = Math.max(3, (VH - H) >> 1);
  nine(X, 'ui_panel', x, y, W, H, 10); m.box = [x, y, W, H]; text(X, m.title, x + 17, y + 14, 'rp0'); if (m.coins) { icon(X, 'coin', x + W - 54, y + 17); text(X, S.coins, x + W - 45, y + 14, 'ln2'); } if (m.wood) { icon(X, 'wood', x + W - 54, y + 17); text(X, S.wood, x + W - 45, y + 14, 'ln2'); } text(X, '×', x + W - 20, y + 14, 'rp0');
  X.fillStyle = D.pal[C.wh0]; X.fillRect(x + 15, y + 25, W - 30, 1); let yy = y + 30; for (const l of help) { text(X, l, x + 17, yy, 'ln2'); yy += 11; } if (help.length) yy += 5; m.hits = [];
  m.rows.forEach((r, i) => { const on = i === m.sel; if (on) { X.fillStyle = D.pal[C.or5]; X.fillRect(x + 13, yy, W - 26, rh - 1); X.fillStyle = D.pal[C.sa0]; X.fillRect(x + 13, yy, W - 26, 1); X.fillStyle = D.pal[C.or3]; X.fillRect(x + 13, yy + rh - 2, W - 26, 1); } if (r.icon) icon(X, r.icon, x + 24, yy + 8); const c = r.ok === false ? 'ta1' : 'ln2'; let w = text(X, r.name, x + (r.icon ? 36 : 18), yy + 5, c); if (r.n) text(X, '×' + r.n, x + 40 + w, yy + 5, 'ta0'); const pr = r.price || r.wood; if (pr) { text(X, pr, x + W - 30, yy + 5, r.ok === false ? 'rp1' : 'ln2'); icon(X, r.wood ? 'wood' : 'coin', x + W - 39, yy + 8); } m.hits.push([x + 13, yy, W - 26, rh, i]); yy += rh; });
  if (!m.rows.length) lines(m.empty, W - 34).forEach((l, i) => text(X, l, x + 17, yy + i * 11, 'ln2')); else if (note) lines(note, W - 34).slice(0, nl).forEach((l, i) => text(X, l, x + 17, yy + 5 + i * 11, 'ta0'));
  if (toasts.length) { const s = lines(toasts[toasts.length - 1].text, VW - 40), w = Math.max(...s.map(width)) + 16, hh = s.length * 11 + 9; nine(X, 'ui_plate', (VW - w) >> 1, VH - hh - 4, w, hh, 6); s.forEach((l, i) => text(X, l, ((VW - w) >> 1) + 8, VH - hh + 2 + i * 11, 'wh2')); }
}
let titleSel = 0, titleBoxes = [];
let sure = false;
const titleRows = () => sure ? ['Keep my farm', 'Erase it'] : load() ? ['Carry on', 'New farm'] : ['Start farming'];
function titleHit(x, y) { return titleBoxes.findIndex(b => x >= b[0] && x < b[0] + b[2] && y >= b[1] && y < b[1] + b[3]); }
function titleGo(i) { const s = load(), rows = titleRows(); if (!rows[i]) i = 0; sound('goal'); if (rows[i] === 'New farm') { sure = true; titleSel = 0; return; } if (rows[i] === 'Keep my farm') { sure = false; titleSel = 0; return; } if (rows[i] === 'Erase it') { sure = false; fade = null; try { localStorage.removeItem(SAVE); } catch (e) { } begin(null); } else begin(s); mode = 'play'; say(S.day === 1 && !s ? 'Welcome to your farm. Follow the yellow arrow.' : 'Welcome back. It is day ' + S.day + '.', 4); }
function drawTitle() {
  const W = Math.min(VW - 12, 236), rows = titleRows(), t = (sure ? ['Start a new farm? Your farm on', 'day ' + S.day + ' will be erased for good.', '', '', ''] : ['Chop wood, grow crops, look after animals', 'and build up the farm.', '', 'Walk with the arrow keys, WASD or a click.', 'Press E to use what is in front of you.']).flatMap(l => l ? lines(l, W - 32) : ['']), H = 56 + t.length * 11 + rows.length * 19, x = (VW - W) >> 1, y = (VH - H) >> 1; nine(X, 'ui_panel', x, y, W, H, 10);
  const ti = 'Pear Tree Farm', tw = width(ti); text(X, ti, x + ((W - tw) >> 1), y + 17, 'rp0'); ['hen', 'carrot', 'axe'].forEach((n, i) => { icon(X, n, x + (W >> 1) - (tw >> 1) - 14 - i * 15, y + 20); }); ['cow', 'pumpkin', 'can'].forEach((n, i) => icon(X, n, x + (W >> 1) + (tw >> 1) + 14 + i * 15, y + 20));
  X.fillStyle = D.pal[C.wh0]; X.fillRect(x + 15, y + 30, W - 30, 1); t.forEach((l, i) => l && text(X, l, x + ((W - width(l)) >> 1), y + 37 + i * 11, 'ln2')); titleBoxes = []; rows.forEach((r, i) => { const w = 92, a = x + ((W - w) >> 1), b = y + 42 + t.length * 11 + i * 19; nine(X, i === titleSel ? 'ui_slot_on' : 'ui_slot', a, b, w, 17, 5); text(X, r, a + ((w - width(r)) >> 1), b + 5, 'ln2'); titleBoxes.push([a, b, w, 17]); });
}
function drawFade() { const t = fade.t, k = t < .7 ? t / .6 : (1.5 - t) / .6, l = clamp(R(k * 16), 0, 16); X.fillStyle = X.createPattern(tones[l], 'repeat'); X.save(); const c = mix.getContext('2d'); c.globalCompositeOperation = 'source-over'; c.clearRect(0, 0, VW, VH); c.fillStyle = c.createPattern(tones[l], 'repeat'); c.fillRect(0, 0, VW, VH); c.globalCompositeOperation = 'source-in'; c.fillStyle = D.pal[C.vo0]; c.fillRect(0, 0, VW, VH); X.restore(); X.drawImage(mix, 0, 0); }
function frame() { draw(); if (mode === 'title') drawTitle(); else { hud(); if (menu) drawMenu(); } if (fade) drawFade(); }
let lastT = 0; function loop(t) { const dt = Math.min(.05, (t - lastT) / 1000 || 0); lastT = t; step(dt); frame(); requestAnimationFrame(loop); }
function outlines(d, w, h) { // one-pixel cream edge of every farmer pose, shown when something covers the farmer
  const c = mk(w, h), x = c.getContext('2d'); x.fillStyle = D.pal[C.wh2]; for (const n in F) if (n.startsWith('f_')) { const [a, b, fw, fh] = F[n], on = (i, j) => i >= 0 && j >= 0 && i < fw && j < fh && d[((b + j) * w + a + i) * 4 + 3]; for (let j = 0; j < fh; j++) for (let i = 0; i < fw; i++) if (on(i, j) && !(on(i - 1, j) && on(i + 1, j) && on(i, j - 1) && on(i, j + 1))) x.fillRect(a + i, b + j, 1, 1); } return c;
}
const pic = s => new Promise((y, n) => { const i = new Image(); i.onload = () => y(i); i.onerror = n; i.src = s; });
(async () => {
  const [a, g] = await Promise.all([pic(IMG.a), pic(IMG.g)]); const base = mk(a.width, a.height), bx = base.getContext('2d', { willReadFrequently: true }); bx.drawImage(a, 0, 0); const d = bx.getImageData(0, 0, a.width, a.height).data; alpha = new Uint8Array(a.width * a.height); for (let i = 0; i < alpha.length; i++) alpha[i] = d[i * 4 + 3] ? 1 : 0;
  const shA = remap(a, shadeOf), shG = remap(g, shadeOf); for (let p = 0; p < 3; p++) { A[p] = p ? remap(a, PH[p]) : base; AS[p] = p ? remap(shA, PH[p]) : shA; G0[p] = { lit: remap(g, PH[p]), sh: remap(shG, PH[p]) }; } FLAT = outlines(d, a.width, a.height);
  size(); begin(load()); requestAnimationFrame(loop); window.FARM = { get grid() { if (!grid) makeGrid(); return grid; }, GU, GV, GN, GM, get OBJ() { return OBJ; }, USE, surf, allObjects, actionsFor, tileAction, get items() { return items; }, animalAction, visitorAction, openBuild, openBoard, openStall, openBag, openHelp, choose, get K() { return K; },  get S() { return S; }, get P() { return P; }, step, frame, draw, begin, get visitors() { return visitors; }, get menu() { return menu; }, set mode(m) { mode = m; }, targetNear, route, blocked, setTool, use, count, GOALS, get view() { return [VW, VH, SC, cam.x, cam.y]; }, click, build, set place(k) { place = k ? { k } : null; }, rebuild, sleep, X, D };
})();
