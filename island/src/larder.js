// ---------- food that lasts: freshness, water, digging, drying, storing, the fish trap, rain, and an edge that wears off
// Numbers come from tools/island_home.py. Food ages by the rule for fish: at T degrees it goes (1 + T/10) squared times as fast as on ice.
Object.assign(H.eat, { clean_water: [H.clean.food, H.clean.water], stew: [H.stew.food, H.stew.water] });
function mixAge(o, key, have, n, age = 0) { if (!(n > 0)) return; const a = ((o[key] || 0) * have + (age || 0) * n) / (have + n); if (a > .0005) o[key] = a; else delete o[key]; }
const spoilRate = (k, T, f = 1) => H.keep[k] ? (1 + Math.max(0, T) / 10) ** 2 / (H.keep[k] * 24) * f : 0;          // share of its life in an hour
const keepsFor = (k, age, f = 1) => { const r = spoilRate(k, warmth(S.day, metres(P.u, P.v)), f); return r ? (1 - (age || 0)) / r : 0; };          // hours
const keepText = (k, age, f) => { const h = keepsFor(k, age, f); return !h ? '' : h > 48 ? 'keeps ' + R(h / 24) + ' days' : 'keeps ' + Math.max(1, R(h)) + ' h'; };
function spoil(h) { // everything you own grows older, wherever it lies
  const T = air(), bad = {}; const go = (o, key, k, f, drop) => { const r = spoilRate(k, T, f); if (!r) return; o[key] = (o[key] || 0) + r * h; if (o[key] >= 1) { drop(); bad[k] = 1; } };
  for (const k in S.bag) go(S.age, k, k, 1, () => { delete S.bag[k]; delete S.age[k]; }); for (const d of S.drop.slice()) go(d, 'age', d.k, 1, () => S.drop.splice(S.drop.indexOf(d), 1)); for (const b of S.built) if (b.store) for (const k in b.store) go(b.age = b.age || {}, k, k, (H.store[b.k] || [0, 1])[1], () => { delete b.store[k]; delete b.age[k]; });
  const L = Object.keys(bad); if (L.length) { say(up1(L.map(k => many(k, 2)).join(' and ')) + ' went bad and had to be thrown away.', 5); sound('no'); }
}

// ---------- rain. Each season has its number of rainy days, dealt out like cards
const mulberry = a => () => { a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const dealt = {}; function rainOn(day) { // null, or [from, to] in minutes of that day
  const s = Math.floor((day - 1) / 28), key = S.seed + ':' + s; if (!dealt[key]) { const r = mulberry(S.seed * 131 + s * 977), L = [...Array(28).keys()].filter(d => s || d > 1); for (let i = L.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [L[i], L[j]] = [L[j], L[i]]; } const m = {}; for (const d of L.slice(0, H.wet[s % 4])) { const a = 240 + r() * 660; m[s * 28 + d + 1] = [R(a), R(Math.min(1439, a + 300 + r() * 300))]; } dealt[key] = m; } return dealt[key][day] || null;
}
const raining = () => { if (H.step < 2) return false; const q = rainOn(S.day); return !!q && S.t >= q[0] && S.t < q[1]; };
let rained = false; function weather(min) {
  const r = raining(), dry = indoors() || !r || S.bag.straw_cape; if (r !== rained) { rained = r; if (!(P.act && P.act.kind === 'sleep')) say(r ? 'It starts to rain.' + (S.bag.straw_cape ? '' : ' You will get wet and cold.') : 'The rain has stopped.', 4); }
  S.wet = clamp((S.wet || 0) + (r && !dry ? min / 30 : -min / (S.built.some(b => b.lit && Math.hypot(b.u - P.u, b.v - P.v) < 2.6) ? 40 : 180)), 0, 1);
  for (const b of S.built) if (b.lit && !BUILD[b.k].roof) { b.soak = r ? (b.soak || 0) + min : 0; if (b.soak > 60) { b.lit = false; b.soak = 0; raise(); say('The rain put out your fire.', 4); } }
}
function drawRain() { // streaks falling a little to the left, and rings where they land
  if (!raining()) return; const n = VW * VH / 620 | 0, t = clock * 1.35, c1 = C.te2, c2 = C.wh2, c3 = C.sk2; for (let i = 0; i < n; i++) { const p = t * (1 + i % 5 * .06) + i * .6180339, q = p % 1, m = Math.floor(p), h = Math.imul(i * 7919 + m * 104729, 2654435761) >>> 0, x0 = h % (VW + 60), y1 = (h >>> 9) % (VH + 40), y = y1 - (1 - q) * 150, x = x0 - q * 30 | 0; if (q < .93) { for (let j = 0; j < 6; j++) { const a = x - (j >> 1), b = (y | 0) + j; if (a >= 0 && b >= 0 && a < VW && b < VH) B[b * VW + a] = i % 3 ? c1 : c2; } } else { const a = x0 - 30, b = y1; for (const [d, e] of [[-2, 0], [2, 0], [-1, -1], [1, -1], [0, 1]]) { const f = a + d, g = b + e; if (f >= 0 && g >= 0 && f < VW && g < VH) B[g * VW + f] = c3; } } }
}

// ---------- water in pots and bottles
const litres = () => Object.entries(H.litres).reduce((a, [k, n]) => a + (S.bag[k] || 0) * n, 0), held = () => (S.bag.water || 0) + (S.bag.clean_water || 0) + (S.bag.milk || 0) + 10 * (S.bag.sea_water || 0), roomFor = () => IT.water ? Math.max(0, litres() - held()) : 0;
const spare = k => Math.max(0, Math.floor(Math.min(roomFor() / (k === 'sea_water' ? 10 : 1), (cap() - burden()) / IT[k].kg) + 1e-6));
const salty = (u, v) => { const g = ground(u, v); return g === SEA || g === RIVER && seaDist[tile(u, v)] <= 2; };
function waterAt() { // river water in reach, or the sea when you have empty pots
  const can = S.need.water < 90 || spareSafe('water'), sea = spareSafe('sea_water'); if (!can && !sea) return null; for (const r of [.25, .5, .75]) for (const t of [0, .7, -.7, 1.4, -1.4]) { const a = P.aim[0] * Math.cos(t) - P.aim[1] * Math.sin(t), b = P.aim[1] * Math.cos(t) + P.aim[0] * Math.sin(t), u = P.u + a * r, v = P.v + b * r; if (can && fresh(u, v)) return { water: 1, u, v }; if (sea && salty(u, v)) return { water: 1, sea: 1, u, v }; } return null;
}
function spill() { for (const [k, l] of [['water', 1], ['clean_water', 1], ['sea_water', 10], ['milk', 1]]) while (S.bag[k] && held() > litres() + 1e-6) if ((S.bag[k] = round2(S.bag[k] - 1)) <= 0) delete S.bag[k]; } // water needs something to be in
const spareSafe = k => IT[k] ? spare(k) : 0;
function fill(t, k, n) { look(t.u - P.u, t.v - P.v); menu = null; P.act = { kind: 'kneel', t: 0, d: .8, min: 1 + n * .3, done() { n = Math.min(n, spare(k)); if (n > 0) gain(k, n, P.u, P.v); sound('gulp'); } }; return true; }
function waterUse(t) { if (t.sea) return fill(t, 'sea_water', spare('sea_water')); const n = spareSafe('water'); if (!n) return roomFor() >= 1 && S.need.water >= 90 ? (tooHeavy('water'), false) : drink(t); openList(() => ({ title: 'River water', text: 'Your pots and bottles hold ' + litres() + ' litres. ' + fine(round2(held())) + ' are full.', rows: [row('b_water', 'Drink', S.need.water < 97 ? '+' + H.raw.water + ' water, ' + H.raw.food + ' food' : 'you are not thirsty', S.need.water < 97, () => { menu = null; drink(t); }), row('water', 'Fill with ' + n + ' litre' + (n > 1 ? 's' : ''), 'boil it at a fire', n > 0, () => fill(t, 'water', n))] })); return true; }

// ---------- digging where you stand
const DIG = { clay: 'clay', wclay: 'clay', sand: 'sand', wsand: 'sand' };
function digAt() { if (!S.bag.dig_stick || P.path || P.walk > 0 || P.hop) return null; const u = P.u + P.aim[0] * .45, v = P.v + P.aim[1] * .45, k = DIG[KIND[ground(u, v)]]; return k && IT[k] && !wet(ground(u, v)) ? { dig: k, u, v } : null; }
function digUse(t) { const k = t.dig; if (!fits(k)) return tooHeavy(k), false; look(t.u - P.u, t.v - P.v); P.act = { kind: 'dig', t: 0, d: 1.1, min: D.gather[k].min * slow(), hard: 1, done() { if (fits(k) > 0) gain(k, 1, t.u, t.v); sound('cut'); chips(8, SX(t.u, t.v), FY(t.u, t.v) - hgt(t.u, t.v) - 3, k === 'clay' ? ['rp1', 'wl2', 'or0'] : ['rl4', 'rl3', 'rl2']); } }; return true; }

// ---------- the edge of an axe
const isBlunt = k => !!H.sharp && !!H.sharp[k] && (S.wear[k] || 0) >= H.sharp[k], edgeText = k => !H.sharp[k] ? 'You have one. A second would not help you.' : isBlunt(k) ? 'It is blunt. Chopping takes half as long again.' : 'Sharp for ' + (H.sharp[k] - (S.wear[k] || 0)) + ' more tree' + (H.sharp[k] - (S.wear[k] || 0) > 1 ? 's' : '') + '.';
function sharpen(k) { if (!count('cobble')) { say('You need a cobble to grind it on.', 3); sound('no'); return false; } menu = null; P.act = { kind: 'make', t: 0, d: 1.4, min: H.grind * slow(), stone: 1, done() { S.wear[k] = 0; say('Sharp again.', 2.5); sound('found'); } }; return true; }

// ---------- things that need time: they wait in the rack, in the pan, in the embers or on the ground
const waits = m => m.wait > 2 || m.wait >= 1 && !!BUILD[m.at] && !!BUILD[m.at].slots, slots = b => BUILD[b.k].slots || 0, freeSlot = b => !slots(b) || (b.jobs || []).length < slots(b);
function jobRows(b) { return (b.jobs || []).map(j => { const left = j.t - now(), n = Math.min(j.n, fits(j.k)); return left > 0 ? row(j.k, up1(many(j.k, j.n)) + (j.n > 1 ? ' ×' + j.n : ''), 'ready in ' + hours(left), false, () => { }) : row(j.k, 'Take ' + many(j.k, j.n) + (j.n > 1 ? ' (' + fine(j.n) + ')' : ''), n < 1 ? 'too heavy' : n < j.n ? 'you can carry ' + n : 'ready', n > 0, () => { const q = Math.min(j.n, fits(j.k)); if (q < 1) return; gain(j.k, q, P.u, P.v); j.n = round2(j.n - q); if (j.n <= 0) b.jobs.splice(b.jobs.indexOf(j), 1); sound('pick'); raise(); if (recipe(j.k)) opened(recipe(j.k)); }); }); }
function workMenu(b) { const n = slots(b), u = (b.jobs || []).length; return { title: title(b.k), text: b.ready > now() ? 'Still drying. Ready in ' + hours(b.ready - now()) + '.' : BUILD[b.k].tell + (n > 1 ? ' Places in use: ' + u + ' of ' + n + '.' : ''), rows: b.ready > now() ? [row('sun', 'Wait an hour', '', true, () => sit(60))] : [...jobRows(b), ...recipeRows(b.k)] }; }

// ---------- stores and the fish trap
// kg it holds, with every bay you added
const capOf = b => H.store[b.k][0] + (b.x ? b.x * BAY[b.k].kg : 0) + (SIDE[b.k] ? wingsOf(b).length * SIDE[b.k].kg : 0);
const loadOf = b => round1(Object.entries(b.store || {}).reduce((a, [k, n]) => a + IT[k].kg * n, 0));
// the storage hut takes materials: no tools, no water, nothing that you eat or that rots
const isStuff = k => !ISTOOL[k] && !/water$|^milk$|^duck$/.test(k) && !H.eat[k] && !H.keep[k], takes = (b, k) => !ISTOOL[k] && !/water$|^milk$|^duck$/.test(k) && (!H.store[b.k][2] || isStuff(k)), roomIn = (b, k) => Math.max(0, Math.floor((capOf(b) - loadOf(b)) / Math.max(.01, IT[k].kg) + 1e-6));
// what you see in it from outside: 1 wood, 2 stone and earth, 4 bamboo, reeds and other bundles
function shedLook(b) { let q = 0; for (const k in b.store || {}) q |= /log|plank|beam|driftwood|stick|charcoal|props/.test(k) ? 1 : /cobble|clay|sand|ore|brick|lime|crucible|copper|salt|shells|pot$|axehead|resin/.test(k) ? 2 : 4; return 'shed' + q; }
const gatherIn = b => b.k === 'shed' ? reachOf(b) : NEAR;
const strewn = b => S.drop.filter(q => takes(b, q.k) && !q.wait && !(q.ready > now()) && roomIn(b, q.k) > 0 && Math.hypot(q.u - b.u, q.v - b.v) < gatherIn(b));
// piles that still dry near by: they stay outside until they are ready
const drying = b => S.drop.filter(q => q.ready > now() && takes(b, q.k) && Math.hypot(q.u - b.u, q.v - b.v) < gatherIn(b));
// carry in the piles that lie around it. It costs the walks to and fro, one for each load
const haulMin = (L, b) => L.reduce((a, q) => a + loadsOf(q) * CLEAR.carry * Math.max(1, Math.hypot(q.u - b.u, q.v - b.v) / NEAR), 0) * slow();
function haul(b) {
  const L = strewn(b); if (!L.length) { sound('no'); return; } menu = null; look(b.u - P.u, b.v - P.v);
  P.act = { kind: 'make', t: 0, d: clamp(.8 + L.length * .2, 1, 3), min: haulMin(L, b), hard: 1, done() { let n = 0; for (const q of L) { if (!S.drop.includes(q)) continue; const m = Math.min(q.n, roomIn(b, q.k)); if (m <= 0) continue; b.store = b.store || {}; b.store[q.k] = round2((b.store[q.k] || 0) + m); n += m * IT[q.k].kg; if ((q.n = round2(q.n - m)) <= 0) S.drop.splice(S.drop.indexOf(q), 1); } raise(); sound('pick'); say(R(n) + ' kg brought in. ' + loadOf(b) + ' of ' + capOf(b) + ' kg.', 4); save(); } };
}
function moveIn(b, k, n) { if (!takes(b, k)) { sound('no'); return; } n = Math.min(n, S.bag[k] || 0, Math.floor((capOf(b) - loadOf(b)) / Math.max(.01, IT[k].kg) + 1e-6)); if (n <= 0) { sound('no'); return; } b.store = b.store || {}; b.age = b.age || {}; mixAge(b.age, k, b.store[k] || 0, n, S.age[k]); b.store[k] = round2((b.store[k] || 0) + n); if (!(S.bag[k] = round2(S.bag[k] - n))) { delete S.bag[k]; delete S.age[k]; } spill(); sound('pick'); }
function moveOut(b, k, n) { n = Math.min(n, b.store[k] || 0, fits(k)); if (n <= 0) return tooHeavy(k); gain(k, n, P.u, P.v, (b.age || {})[k]); if (!(b.store[k] = round2(b.store[k] - n))) { delete b.store[k]; if (b.age) delete b.age[k]; } sound('pick'); }
// a store shows one picture for each thing in it, with how many there are. A click opens a second window: how many do you want?
function storeMenu(b) {
  const f = H.store[b.k], mine = Object.keys(IT).filter(k => S.bag[k] && takes(b, k)), out = f[2] ? strewn(b) : [], its = Object.keys(IT).filter(k => (b.store || {})[k]), note = k => { const t = keepText(k, (b.age || {})[k], f[1]); return t ? ', ' + t : ''; }, each = k => IT[k].kg ? ', ' + IT[k].kg + ' kg each' : '';
  return { title: title(b.k), text: '', grid: b, kg: loadOf(b), max: capOf(b), rows: [
    ...its.map(k => ({ ...row(k, up1(many(k, 2)), fine(b.store[k]) + ' here' + each(k) + note(k), true, () => openAmount(b, k, -1)), sec: 0, n: b.store[k] })),
    ...mine.map(k => ({ ...row(k, up1(many(k, 2)), fine(S.bag[k]) + ' in your bag' + each(k), roomIn(b, k) > 0, () => openAmount(b, k, 1)), sec: 1, n: S.bag[k] })),
    ...(mine.length ? [{ ...row('bag', 'Put all in', 'Everything in your bag that belongs here', mine.some(k => roomIn(b, k) > 0), () => mine.forEach(k => { if (roomIn(b, k) > 0) moveIn(b, k, S.bag[k]); })), sec: 2 }] : []),
    ...(out.length ? [{ ...row('hand', 'Bring in piles, ' + hours(haulMin(out, b)), tired() ? 'You are too tired' : 'The piles that lie in its range', !tired(), () => haul(b)), sec: 2 }] : []),
    ...(b.room !== undefined ? furnRows(b) : [...(ROOM[b.k] && P.room !== b ? [goRow(b)] : []), ...(BAY[b.k] ? [bayRow(b)] : []), ...(SIDE[b.k] ? [sideRow(b)] : [])]).map(r => ({ ...r, note: r.note || { 'Go in': 'Walk in and see what lies there', 'Make it longer': 'One more bay, for ' + (BAY[b.k] || {}).kg + ' kg more', 'Add a side room': 'A low room at its side, for ' + (SIDE[b.k] || {}).kg + ' kg more', 'Move it': 'Put it in another place', 'Turn it': 'A quarter turn' }[r.text], sec: 2 }))] };
}
function drawStore(q) {
  const W = Math.min(VW - 6, 268), cols = Math.floor((W - 28) / 24), L = [0, 1].map(s => q.rows.filter(r => r.sec === s)), B_ = q.rows.filter(r => r.sec === 2), at2 = []; let bw = 0, bl = 0; for (const r of B_) { const w = width(r.text) + 14; if (bw && bw + w > W - 28) { bw = 0; bl++; } at2.push([bw, bl]); bw += w + 4; } const bagRows = Math.ceil(L[1].length / cols), fixed = 62 + (bagRows ? 14 + bagRows * 24 : 0) + 17 + (B_.length ? 21 + bl * 19 : 0) + 4, all = Math.max(1, Math.ceil(L[0].length / cols)), show = clamp(Math.floor((VH - 8 - fixed) / 24), 1, all), HH = fixed + show * 24, x = (VW - W) >> 1, y = (VH - HH) >> 1;
  menu.box = [x, y, W, HH]; menu.hit = []; menu.rows = q.rows; menu.cells = []; menu.top = 0; menu.fit = q.rows.length; menu.sel = clamp(menu.sel, 0, Math.max(0, q.rows.length - 1));
  nine('ui_panel', x, y, W, HH, 10); text(q.title, x + 16, y + 14, 'rp0'); text('×', x + W - 20, y + 14, 'rp0'); const kg = R(q.kg) + ' of ' + q.max + ' kg'; text(kg, x + W - 30 - width(kg), y + 14, q.kg > q.max - 1 ? 'rp0' : 'ta0'); rect('wh0', x + 15, y + 25, W - 30, 1);
  rect('ln0', x + 15, y + 30, W - 30, 7); rect('ws0', x + 16, y + 31, W - 32, 5); const p = R((W - 32) * clamp(q.kg / q.max, 0, 1)); if (p) { rect('or4', x + 16, y + 31, p, 5); rect('or2', x + 16, y + 35, p, 1); }
  // the mouse picks what it points at, but only when it moves, so that the keys keep what they picked
  const cell = (r, a, b, w, h) => { const i = q.rows.indexOf(r); menu.cells[i] = [a, b, w, h]; menu.hit.push([a, b, w, h, () => { menu.sel = i; run(r); }]); if (mouse.on && (menu.mx !== mouse.x || menu.my !== mouse.y) && mouse.x >= a && mouse.x < a + w && mouse.y >= b && mouse.y < b + h) menu.sel = i; };
  const sel = q.rows[menu.sel], at0 = L[0].indexOf(sel); menu.row0 = clamp(menu.row0 || 0, 0, all - show); if (at0 >= 0) menu.row0 = clamp(menu.row0, Math.floor(at0 / cols) - show + 1, Math.floor(at0 / cols)); const todo = [];
  let b = y + 42; text('Stored here', x + 15, b, 'ta0'); { const Y = drying(q.grid); if (Y.length) { const k = Y[0].k, Z = Y.filter(d => d.k === k), s = fine(Z.reduce((n, d) => n + d.n, 0)) + ' ' + many(k, 2) + ' drying outside'; text(s, x + W - 16 - width(s), b, 'rp0'); } } if (!L[0].length) text('Nothing yet.', x + 15, b + 16, 'ln2'); b += 12;
  L[0].forEach((r, i) => { const j = Math.floor(i / cols) - menu.row0; if (j >= 0 && j < show) todo.push([r, x + 14 + i % cols * 24, b + j * 24]); else menu.cells[q.rows.indexOf(r)] = [x + 14 + i % cols * 24, b + j * 24, 22, 22]; });
  if (all > show) { const g = (dy, up) => { for (let i = 0; i < 3; i++) rect('ta0', x + W - 22 + (up ? 2 - i : i), dy + i, up ? 1 + 2 * i : 5 - 2 * i, 1); menu.hit.push([x + W - 30, dy - 5, 20, 12, () => { menu.row0 += up ? -1 : 1; menu.sel = clamp(menu.sel + (up ? -cols : cols), 0, L[0].length - 1); }]); }; if (menu.row0 > 0) g(y + 44, true); if (menu.row0 + show < all) g(b + show * 24 - 1, false); }
  b += show * 24; if (bagRows) { text('In your bag', x + 15, b + 2, 'ta0'); b += 14; L[1].forEach((r, i) => todo.push([r, x + 14 + i % cols * 24, b + Math.floor(i / cols) * 24])); b += bagRows * 24; }
  todo.forEach(([r, a, c]) => cell(r, a, c, 22, 22)); const btn = B_.map((r, i) => { const w = width(r.text) + 14, o = [r, x + 14 + at2[i][0], b + 15 + at2[i][1] * 19, w]; cell(r, o[1], o[2], w, 17); return o; }); menu.mx = mouse.x; menu.my = mouse.y;
  const on = q.rows[menu.sel]; todo.forEach(([r, a, c]) => { nine(r === on ? 'ui_slot_on' : 'ui_slot', a, c, 22, 22, 5); iconFit(r.icon, a + 11, c + 11); const s = fine(r.n); rim(s, a + 20 - width(s), c + 13, 'wh3', 'ln0'); }); btn.forEach(([r, a, c, w]) => { nine(r === on ? 'ui_slot_on' : 'ui_slot', a, c, w, 17, 5); text(r.text, a + 7, c + 5, r.ok ? 'ln2' : 'wl2'); });
  if (on) { const s = on.sec === 2 ? on.note + '.' : on.text + ': ' + on.note + (on.ok ? '' : '. No room'); text(lines(s, W - 30)[0], x + 15, b + 3, 'ln2'); }
}
// from one picture to the next, whichever way the key points
function gridKey(k) {
  const d = { arrowup: [0, -1], w: [0, -1], arrowdown: [0, 1], s: [0, 1], arrowleft: [-1, 0], a: [-1, 0], arrowright: [1, 0], d: [1, 0] }[k]; if (!d) { if (['enter', ' ', 'e'].includes(k) && menu.rows[menu.sel]) run(menu.rows[menu.sel]); return; }
  const c = menu.cells[menu.sel]; if (!c) return; const mx = c[0] + Math.min(c[2], 22) / 2, my = c[1] + c[3] / 2; let best = -1, bd = 1e9; menu.cells.forEach((q, i) => { if (i === menu.sel) return; const a = q[0] + Math.min(q[2], 22) / 2 - mx, b = q[1] + q[3] / 2 - my, along = a * d[0] + b * d[1], off = Math.abs(a * d[1]) + Math.abs(b * d[0]); if (along < 3 || d[0] && off > 6) return; const s = along + off * (d[0] ? 9 : .5); if (s < bd) { bd = s; best = i; } }); if (best >= 0) { menu.sel = best; sound('open'); }
}
// ---------- how many: way -1 takes out, 1 puts in. It starts with as many as you can take along
const mostOf = q => q.way < 0 ? Math.min((q.b.store || {})[q.k] || 0, Math.max(0, fits(q.k))) : Math.min(S.bag[q.k] || 0, roomIn(q.b, q.k));
function openAmount(b, k, way) { const amt = { b, k, way }; amt.n = mostOf(amt); menu = { kind: 'list', amt, back: menu, hit: [], sel: 0, make: () => ({ title: '', text: '', rows: [] }) }; sound('open'); }
function setAmount(n) { const m = mostOf(menu.amt), q = clamp(Math.round(n), Math.min(1, m), m); if (q !== menu.amt.n) { menu.amt.n = q; sound('open'); } }
function closeAmount() { const a = menu.amt, m = menu.back; menu = m; const i = m.make().rows.findIndex(r => r.icon === a.k && r.sec === (a.way < 0 ? 0 : 1)); if (i >= 0) m.sel = i; m.mx = mouse.x; m.my = mouse.y; }
function doAmount() { const a = menu.amt; if (!(a.n > 0)) { sound('no'); return; } closeAmount(); (a.way < 0 ? moveOut : moveIn)(a.b, a.k, a.n); save(); }
function amountKey(k) { const n = menu.amt.n, d = { arrowleft: -1, a: -1, arrowright: 1, d: 1, arrowup: 10, w: 10, arrowdown: -10, s: -10 }[k]; if (d) setAmount(n + d); else if (['enter', ' ', 'e'].includes(k)) doAmount(); }
function drawAmount() {
  const me = menu; menu = me.back; drawList(); menu = me;
  const a = me.amt, most = mostOf(a), have = a.way < 0 ? (a.b.store || {})[a.k] || 0 : S.bag[a.k] || 0, kg = IT[a.k].kg, W = Math.min(VW - 14, 204), HH = 140, x = (VW - W) >> 1, y = (VH - HH) >> 1; a.n = Math.min(a.n, most); me.box = [x, y, W, HH]; me.hit = []; me.rows = [];
  nine('ui_panel', x, y, W, HH, 10); text(a.way < 0 ? 'Take out' : 'Put in', x + 16, y + 14, 'rp0'); text('×', x + W - 20, y + 14, 'rp0'); rect('wh0', x + 15, y + 25, W - 30, 1);
  nine('ui_slot_on', x + 15, y + 31, 22, 22, 5); iconFit(a.k, x + 26, y + 42); text(up1(many(a.k, 2)), x + 43, y + 33, 'ln2'); const now_ = a.way < 0 ? burden() : loadOf(a.b), top = a.way < 0 ? cap() : capOf(a.b); text(most > 0 ? (a.way < 0 ? 'Then you carry ' : 'Then it holds ') + fine(round1(now_ + a.n * kg)) + ' of ' + top + ' kg' : a.way < 0 ? 'Too heavy, you carry ' + burden() + ' of ' + top + ' kg' : 'No room left', x + 43, y + 44, most > 0 ? 'ta0' : 'rp0');
  const small = (s, bx, by, w, on, fn) => { nine('ui_slot', bx, by, w, 17, 5); text(s, bx + ((w - width(s)) >> 1), by + 5, on ? 'ln2' : 'wl2'); if (on) me.hit.push([bx, by, w, 17, fn]); };
  const s = fine(a.n) + ' of ' + fine(have); text(s, x + ((W - width(s)) >> 1), y + 59, 'rp0'); small('-', x + 15, y + 66, 19, a.n > 1, () => setAmount(a.n - 1)); small('+', x + W - 34, y + 66, 19, a.n < most, () => setAmount(a.n + 1));
  // the bar shows all there is; the pale part is more than you can take
  const x0 = x + 40, w = W - 80, px = n => R((w - 2) * n / Math.max(have, 1)); rect('ln0', x0, y + 71, w, 8); rect('ws0', x0 + 1, y + 72, w - 2, 6); if (most < have) rect('wh0', x0 + 1 + px(most), y + 72, w - 2 - px(most), 6); if (a.n > 0) { rect('or4', x0 + 1, y + 72, px(a.n), 6); rect('or2', x0 + 1, y + 77, px(a.n), 1); } const kx = clamp(x0 + px(a.n) - 1, x0 - 1, x0 + w - 4); rect('ln0', kx, y + 68, 5, 14); rect('wh3', kx + 1, y + 69, 3, 12);
  me.slide = q => setAmount((q - x0) / (w - 2) * have); me.hit.push([x0 - 3, y + 66, w + 6, 18, () => { me.drag = true; me.slide(mouse.x); }]);
  const third = (W - 38) / 3 | 0, more = most > 1; small('One', x + 15, y + 88, third, most >= 1, () => setAmount(1)); small('Half', x + 19 + third, y + 88, third, more, () => setAmount(most / 2)); small(most < have ? 'Most' : 'All', x + 23 + 2 * third, y + 88, third, more, () => setAmount(most));
  const go = (a.way < 0 ? 'Take ' : 'Put in ') + fine(a.n); nine(a.n > 0 ? 'ui_slot_on' : 'ui_slot', x + 15, y + 109, W - 90, 17, 5); text(go, x + 15 + ((W - 90 - width(go)) >> 1), y + 114, a.n > 0 ? 'ln1' : 'wl2'); me.hit.push([x + 15, y + 109, W - 90, 17, doAmount]); small('Back', x + W - 71, y + 109, 56, true, () => { closeAmount(); sound('open'); });
}
const trapped = b => b.store && b.store.fish || 0;
function trapMenu(b) { const n = trapped(b); return { title: title(b.k), text: n ? 'Something splashes in it.' : 'Empty. ' + H.trap[0] + ' fish swim in each night, ' + H.trap[1] + ' fit in. Two traps feed you well.', rows: [row('fish', n ? 'Take ' + n + ' fish' : 'No fish', n && !fits('fish') ? 'too heavy' : '', n > 0 && fits('fish') > 0, () => { moveOut(b, 'fish', n); S.did.trapfish = S.did.trapfish || S.day; sound('splash'); raise(); })] }; }
function trapPlace(u, v) { if (ground(u, v) !== RIVER) return 'It belongs in the river.'; if (seaDist[tile(u, v)] > 9) return 'Too far up the river. The fish are near the mouth.'; let ok = false; for (let a = 0; a < 6.28 && !ok; a += .3) for (const r of [.7, 1.1, 1.5]) { const x = u + Math.cos(a) * r, y = v + Math.sin(a) * r; if (!test(x, y, hgt(x, y)) && Math.hypot(x - P.u, y - P.v) < 6) ok = true; } if (!ok) return 'You must reach it from the bank.'; if (S.built.some(b => b.k === 'fish_trap' && Math.hypot(b.u - u, b.v - v) < 3)) return 'Too close to the other trap.'; if (S.built.filter(b => b.k === 'fish_trap').length > 2) return 'Three traps are all this river can feed.'; return ''; }
function newDay() { // once every midnight
  forestDay(); if (H.step > 2) fieldDay(); if (H.step > 4) animalDay();
  for (const b of S.built) if (!b.site && b.k === 'fish_trap') { b.store = b.store || {}; b.age = {}; b.store.fish = Math.min(H.trap[1], (b.store.fish || 0) + H.trap[0]); }
}

// ---------- stew: any food you have. The bowls hold exactly what went in
// S.brew: grams of protein and fibre in one bowl, the mean of all stew there is
const stewAll = () => (S.bag.stew || 0) + S.drop.reduce((a, q) => a + (q.k === 'stew' ? q.n : 0), 0) + S.built.reduce((a, b) => a + (b.store && b.store.stew || 0), 0);
const RAWFOOD = () => Object.keys(H.kcal).filter(k => IT[k] && k !== 'flour'); let stewPot = {};
function stewMenu(b) {
  const L = RAWFOOD().filter(k => count(k) > 0), sum = L.reduce((a, k) => a + Math.min(stewPot[k] || 0, count(k)) * H.kcal[k], 0), n = Math.max(0, Math.round(sum / H.stew.food * 10) / 10), kg = L.reduce((a, k) => a + Math.min(stewPot[k] || 0, count(k)), 0), g0 = L.reduce((a, k) => a + Math.min(stewPot[k] || 0, count(k)) * (H.rawsate[k] || 0), 0), w = Math.ceil(n * .5), have = count('water') + count('clean_water'), fuel = Math.max(.5, n * H.stew.fuel), why = n < .5 ? 'put something in' : have < w ? 'needs ' + w + ' litres of water' : b.fuel < fuel ? 'the fire needs more wood' : '';
  return { title: 'Stew', text: 'One pot takes 4 kg. The bowls hold what you put in, no more and no less. So far ' + fine(round1(kg)) + ' kg: ' + fine(n) + ' bowl' + (n === 1 ? '' : 's') + ' of ' + H.stew.food + ' food' + (n >= .5 && g0 / n >= 5 ? ', and one fills you for ' + hours(R(fullFor(g0 / n) / 15) * 15) : '') + '.', rows: [...L.map(k => { const q = stewPot[k] || 0, more = kg + 1 <= 4.01 && count(k) >= q + 1; return row(k, up1(many(k, 2)) + ': ' + fine(q) + ' of ' + fine(count(k)), more ? 'one more' : q ? 'take them out' : 'the pot is full', more || q > 0, () => { stewPot[k] = more ? q + 1 : 0; sound('pick'); }); }), row('stew', 'Cook it', why || R(H.stew.min * slow()) + ' min', !why, () => { menu = null; look(b.u - P.u, b.v - P.v); b.fuel = round2(b.fuel - fuel); P.act = { kind: 'make', t: 0, d: 1.8, min: H.stew.min * slow(), done() { const old = stewAll(); S.brew = (old * (S.brew ?? 60) + g0) / (old + n); for (const k of L) if (stewPot[k]) spend(k, Math.min(stewPot[k], count(k))); let q = w; const r = Math.min(q, count('water')); if (r) spend('water', r); if (q - r > 0) spend('clean_water', q - r); stewPot = {}; const t = Math.min(n, (cap() - burden()) / IT.stew.kg); const g = Math.floor(t * 10) / 10; if (g > 0) gain('stew', g, P.u, P.v); if (n - g > .05) { const p = clearSpot(P.u, P.v, 2.4) || [P.u, P.v]; lay('stew', round1(n - g), p[0], p[1]); } sound('found'); if (!S.did.stew) { S.did.stew = S.day; say('Hot stew. It warms you when you eat it.', 4); } openList(() => BUILD[b.k].menu(b), b); } }; })] };
}
