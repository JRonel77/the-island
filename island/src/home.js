// ---------- the body, sleep, fire, and everything you build
// All numbers come from tools/island_home.py and tools/island_rules.py. Low bars make work take longer on the clock. They never slow your feet.
const H = D.home, NEAR = 7, BARS = ['food', 'water', 'rest', 'warm'], BARNAME = { food: 'Food', water: 'Water', rest: 'Rest', warm: 'Warmth' }, now = () => (S.day - 1) * 1440 + S.t;
// what each building is: how big, what it looks like now, what E does. big: a building site you can fill bit by bit
const burnAt = (b, n) => Math.floor(clock * 11 + b.id * 5) % n; // which of the n pictures of a flame
const BUILD = {
  campfire: { r: .55, solid: [[0, 0, .36]], look: b => b.lit ? b.fuel < 1 ? 'campfire_low' + burnAt(b, 8) : 'campfire_on' + burnAt(b, 12) : b.fuel > 0 ? 'campfire_new' : 'campfire_out', live: 1, menu: fireMenu, burns: 1, light: 13 },
  hut: { size: H.size.hut, big: 1, live: 1, bed: 1, warm: 'hut', door: [.5, 1.02], look: b => (openRoof(b) ? 'hut_in' : 'hut') + longer(b), menu: homeMenu, strips: roomStrips, wall: thinWalls },
  drying_rack: { size: H.size.drying_rack, slots: 2, tell: 'Wind and air do the work here.', look: b => 'drying_rack' + (!(b.jobs || []).length ? '' : /fish/.test(b.jobs[0].k) ? '_fish' : '_logs'), menu: workMenu },
  salt_pan: { size: H.size.salt_pan, slots: 3, tell: 'The sun dries sea water to salt.', look: b => 'salt_pan' + ((b.jobs || []).length ? b.jobs[0].t > now() ? '_full' : '_salt' : ''), menu: workMenu, live: 1 },
  shed: { size: H.size.shed, big: 1, live: 1, warm: 'shed', look: b => (openRoof(b) ? 'shed_in' : shedLook(b)) + longer(b), menu: storeMenu, door: [.5, 1.02], strips: roomStrips, wall: thinWalls },
  storehouse: { size: H.size.storehouse, big: 1, live: 1, look: b => 'storehouse' + longer(b), menu: storeMenu, door: [.5, 1.02] },
  fish_trap: { r: 1.15, flat: 1, solid: [], place: trapPlace, look: b => 'fish_trap' + (trapped(b) ? 1 : 0), menu: trapMenu },
  bed: { size: H.size.bed, flat: 1, solid: [], snap: 1, place: bedPlace, look: b => b.w >= 1 ? 'bed1' : 'bed0', menu: bedMenu, strips: bedStrips, again: 1 },
  compost_heap: { size: H.size.compost_heap, slots: 2, tell: 'What rots here feeds your beds.', look: b => 'compost_heap' + ((b.jobs || []).length ? b.jobs[0].t > now() ? '_full' : '_ripe' : ''), menu: workMenu, live: 1 },
  oven: { size: H.size.oven, slots: 1, big: 1, tell: 'It bakes with the heat stored in its walls.', look: b => (b.jobs || []).length && b.jobs[0].t > now() ? 'oven_hot' : 'oven', menu: workMenu, live: 1 }
};
const lookOf = b => { const n = b.site && BUILD[b.k].side ? sideSite(b) : !b.site || b.part || BUILD[b.k].slot && b.k === 'fireplace' ? BUILD[b.k].look(b) : b.site.min && F['site_' + b.k + '1'] ? 'site_' + b.k + '1' : 'site_' + b.k; return b.t && !BUILD[b.k].furn && F[n + '_t'] ? n + '_t' : n; }, turnTag = b => b.t ? '_t' : '';
// how much ground a thing takes: longer with every bay, and the other way round when you turned it
const area = q => { if (typeof q === 'string') return BUILD[q].size || [0, 0]; const [U, V] = BUILD[q.k].size || [0, 0]; const L = V + (q.x || 0) * (q.x ? BAY[q.k].d : 0); return q.t ? [L, U] : [U, L]; }, title = k => up1(IT[k].name), nameOf = b => (b.has && b.has.cabin_roof ? 'Log cabin' : b.k === 'fireplace' && !b.site ? 'Fireplace' : title(b.part || b.k)) + (b.site ? ', being built' : '');
let LIFT = null, aside = false, still = [], places0 = null, lowNow = null, tickAcc = 0;

// ---------- standing things on the island
function homeSetup() { still = SO; }
const corner = b => { const [U, V] = area(b); return [b.u - U / 2, b.v - V / 2]; };
// every building has its own directions: a runs along its front, c from its back wall to its door. Turned a quarter (t), its door faces the left side
const ownSize = b => { const [U, V] = area(b); return b.t ? [V, U] : [U, V]; }, out = (b, a, c) => { const [cu, cv] = corner(b), [U, V] = area(b); return b.t ? [cu + U - c, cv + V - a] : [cu + a, cv + c]; }, own = (b, u, v) => { const [cu, cv] = corner(b), [U, V] = area(b); return b.t ? [cv + V - v, cu + U - u] : [u - cu, v - cv]; };
function groundOf(b) { // circles you cannot walk through
  const q = BUILD[b.k], { u, v } = b; if (q.solid) return q.solid.map(([a, c, r]) => [u + a, v + c, r]); const [U, V] = area(b), o = [], n = Math.max(2, Math.ceil((U - .5) / .5)), m = Math.max(2, Math.ceil((V - .5) / .5));
  for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) if (!i || !j || i === n || j === m || (i + j) % 2 === 0 || U > 3) o.push([u - U / 2 + .28 + (U - .56) * i / n, v - V / 2 + .28 + (V - .56) * j / m, U > 3 ? .36 : .3]); return o;
}
// a wide building is drawn in upright strips, each sorted by the wall it stands on, so you can walk round it
// a wide building is cut into strips, so it is cut anew when its look changes
const LOOKED = new WeakMap(); function relook() { if (S.built.some(b => (!b.site || b.part) && BUILD[b.k].live && BUILD[b.k].size && LOOKED.get(b) !== lookKey(b))) raise(); } const lookKey = b => lookOf(b) + (b.k === 'shed' && openRoof(b) ? JSON.stringify([b.store, b.spot]) : '') + aroundKey(b);
function strips(b) {
  const site = b.site, name = lookOf(b), f = F[name], [U, V] = area(b), [cu, cv] = corner(b), x = R(SX(cu, cv)), y = FY(cu, cv), z = hgt(b.u, b.v), one = { x, y, z, w: null, u: b.u, v: b.v, r: 0, b, sh: null, n: '#' + b.k, tree: false };
  LOOKED.set(b, lookKey(b)); if (BUILD[b.k].strips) { const o = BUILD[b.k].strips(b, one); if (ROOFS[b.k]) o.push(...aroundStrips(b, one)); if (b.k === 'shed') LOOKED.set(b, lookKey(b)); return o; } if (!U) return [{ ...one, f, sh: F.sh_om }]; const o = [], [ax, ay, w, h, ox, oy] = f; for (let i = 0; i < w; i += 6) { const n = Math.min(6, w - i), X = clamp(i + n / 2 - ox, 0, 12 * V + 14 * U), d = R(X < 12 * V ? X * 8 / 12 : 8 * V - (X - 12 * V) * 8 / 14); o.push({ ...one, f: [ax + i, ay, n, h, ox - i, oy + d], y: y + d }); } o[0].sh = F['sh_b_' + b.k + longer(b) + turnTag(b)]; o[0].sy = y; return o;
}
// a building in front of you turns see-through, all its strips together
function veilOf(b, px, pf, dt) {
  if (b.vt === clock) return Math.ceil(b.g * 4); b.vt = clock; const [U, V] = area(b), [cu, cv] = corner(b), f = F[lookOf(b)], x = SX(cu, cv), y = FY(cu, cv), X = clamp(px - x, 0, 12 * V + 14 * U), d = X < 12 * V ? X * 8 / 12 : 8 * V - (X - 12 * V) * 8 / 14, top = y - hgt(b.u, b.v) - f[5], foot = pf - P.z;
  // only when it really covers you: at least four of nine points on your body
  let n = 0; if (mode === 'play' && !P.in && pf < y + d && foot > top + 2) for (const a of [-5, 0, 5]) for (const c of [4, 13, 22]) { const i = R(px + a - x + f[4]), j = R(foot - c - top); if (i >= 0 && j >= 0 && i < f[2] && j < f[3] && AT[(f[1] + j) * AW + f[0] + i] !== 255) n++; } const on = n > 3 || inFront(b, x - f[4], top, f[2]); b.g = clamp((b.g || 0) + (on ? 1 : -1) * dt * 5, 0, 1); return Math.ceil(b.g * 4);
}
// what grows back or washes up never does so where a building stands: it waits until the building is gone
const roofed = (o, b, U, V) => !WHAT[o.k].low && !WHAT[o.k].endless && Math.abs(o.u - b.u) < U / 2 + .35 && Math.abs(o.v - b.v) < V / 2 + .35;
// the building you would lay something into from outside. Your own room does not count
const builtOver = (u, v) => S.built.some(b => b.room === undefined && b !== P.room && !(P.room && b.of === P.room.id) && !BUILD[b.k].land && !BUILD[b.k].flat && Math.abs(u - b.u) < area(b)[0] / 2 && Math.abs(v - b.v) < area(b)[1] / 2);
function raise() { // after anything is built, changed or taken away
  for (const L of solids.values()) for (let i = L.length; i--;) if (L[i][3]) L.splice(i, 1); for (const o of still) if (o.under) { o.under = false; o.hide = !!o.bare; if (o.id) dress(o); }
  const add = []; for (const b of S.built) { if (LIFT && LIFT.has(b)) continue; for (const [u, v, r] of BUILD[b.k].wall && BUILD[b.k].wall(b) || groundOf(b)) if (!BUILD[b.k].flat) { const k = (v | 0) * 200 + (u | 0); if (!solids.has(k)) solids.set(k, []); solids.get(k).push([u, v, r, b]); } add.push(...strips(b)); const [U, V] = area(b); if (!BUILD[b.k].land) for (const o of still) if (!o.r && Math.abs(o.u - b.u) < U / 2 + .45 && Math.abs(o.v - b.v) < V / 2 + .45) { if (o.id && !o.cut) { if (roofed(o, b, U, V)) { S.got[o.id] = S.day; o.cut = true; } else if (!isBush(o)) continue; } o.under = true; o.hide = true; } }
  SO = still.concat(add).sort((a, b) => a.y - b.y);
}
// may it stand here? dry, level, nothing in the way, and not on top of yourself
function canStand(k, u, v, t = 0, x = 0) {
  if (BUILD[k].place) return BUILD[k].place(u, v);
  const inn = houseAt(u, v); if (inn) return 'Not inside the ' + roomName(inn) + '.'; const [U, V] = area({ k, t, x }), a = U / 2 + .15, c = V / 2 + .15, cord = S.built.find(b => isPatch(b) && Math.abs(b.u - u) < sizeOf(b) / 2 + a && Math.abs(b.v - v) < sizeOf(b) / 2 + c); if (cord) return 'You are still clearing this land.'; if (S.built.some(q => q.of !== undefined && q.site && !(LIFT && LIFT.has(q)) && Math.abs(q.u - u) < area(q)[0] / 2 + a && Math.abs(q.v - v) < area(q)[1] / 2 + c)) return 'You are building something there.'; const z = hgt(u, v); if (!U) { if (Math.hypot(u - P.u, v - P.v) < .75) return 'Too close to your feet.'; }
  else if (!(LIFT && P.place && P.place.mv) && !aside && P.u > u - a - .1 && P.u < u + a + .1 && P.v > v - c - .1 && P.v < v + c + .1) return 'You stand in the way.';
  const A = U ? a : .4, B_ = U ? c : .4; return landFree(z, u - A, u + A, v - B_, v + B_);
}
// is this piece of land dry, level and empty?
function landFree(z, u0, u1, v0, v1) {
  const n = Math.max(2, Math.ceil((u1 - u0) / .3)), m = Math.max(2, Math.ceil((v1 - v0) / .3)); for (let i = 0; i <= n; i++) for (let j = 0; j <= m; j++) { const x = u0 + (u1 - u0) * i / n, y = v0 + (v1 - v0) * j / m, g = ground(x, y); if (wet(g) || g === BAR || g === STREAM || KIND[g] === 'pool') return 'Too wet here.'; if (crag(x, y) || Math.abs(hgt(x, y) - z) > 5) return 'The ground is not level.'; if (solid(x, y, .1)) return inTheWay(x, y); }
  for (const L of spots.values()) for (const o of L) if (!o.hide && !o.cut && !isBush(o) && o.u > u0 - .2 && o.u < u1 + .2 && o.v > v0 - .2 && o.v < v1 + .2) return 'Pick up what lies here first.'; if (S.drop.some(q => !q.tow && q.u > u0 - .2 && q.u < u1 + .2 && q.v > v0 - .2 && q.v < v1 + .2)) return 'A pile is in the way.'; return '';
}
function startPlace(m) { menu = null; P.path = null; P.goal = null; P.place = { m, u: P.u, v: P.v, why: '' }; const q = (m.k === 'fish_trap' || m.k === 'bed') && openSite(m.k); if (q) P.place = { ...P.place, hint: [q.u, q.v], pu: P.u, pv: P.v }; mouse.moved = false; sound('open'); }
function placeStep() { // the drawing follows the mouse, or stands in front of you
  const p = P.place; if (!p) return; if (p.room) return furnStep(); const mv = p.mv, [U, V] = area({ ...mv, k: p.m.k, t: p.t }), rest = mv && !(mouse.on && mouse.moved) && Math.hypot(P.u - p.pu, P.v - p.pv) < .05; if (mouse.on && mouse.moved) { const gx = clamp(mouse.x + cam.x, 0, GW - 1), gy = clamp(mouse.y + cam.y, 0, GH - 1), z = HM[gy * GW + gx] - 4;[p.u, p.v] = UV(gx, gy + z); } else if (rest) { p.u = mv.u; p.v = mv.v; } else if (p.hint && Math.hypot(P.u - p.pu, P.v - p.pv) < .05) { [p.u, p.v] = p.hint; } else { const d = U ? Math.max(U, V) * .72 + .5 : 1.1; p.u = P.u + P.aim[0] * d; p.v = P.v + P.aim[1] * d; }
  if (BUILD[p.m.k].grid) { const w = [U, V]; p.u = R((p.u - w[0] / 2) * 2) / 2 + w[0] / 2; p.v = R((p.v - w[1] / 2) * 2) / 2 + w[1] / 2; } else if (BUILD[p.m.k].snap) { p.u = Math.floor(p.u) + .5; p.v = Math.floor(p.v) + .5; } else { p.u = R(p.u * 8) / 8; p.v = R(p.v * 8) / 8; } p.why = Math.hypot(p.u - P.u, p.v - P.v) > (mv && !BUILD[p.m.k].place ? H.rebuild[3] : 7) ? 'Too far away.' : mv ? standsAt(mv, p.u, p.v, p.t) : canStand(p.m.k, p.u, p.v, p.t);
}
function placeNow() { const p = P.place; if (!p) return false; if (p.why) { say(p.why, 2); sound('no'); return false; } P.place = null; if (p.room) return putFurn(p); if (p.mv) return moveTo(p.mv, p.u, p.v, p.t); return construct(p.m, p.u, p.v, null, p.t); }
function construct(m, u, v, tag, t) {
  const q = BUILD[m.k]; if (!q.big && !most(m)) { sound('no'); return false; } const b = { id: S.nextId = (S.nextId || 0) + 1, k: m.k, u, v, day: S.day, has: {} }; if (t) b.t = 1; if (tag) tag(b); if (q.burns) { b.fuel = 0; b.lit = false; } if (q.place) { b.su = P.u; b.sv = P.v; }
  if (q.big) { b.site = { got: {}, min: 0 }; S.built.push(b); raise(); fillSite(b); if (siteReady(b)) workSite(b); else { say('Marked out. Bring the parts and put them in.', 4); sound('pick'); save(); } return true; }
  look(u - P.u, v - P.v); P.act = { kind: 'make', t: 0, d: clamp(.8 + m.min * .035, 1, 3), min: m.min * slow() * (m.k === 'bed' && bareAt(u, v) ? CLEAR.bed : 1), hard: m.hard, done() { if (!most(m) || !q.slot && canStand(m.k, u, v, t)) return; for (const k in m.use) spend(k, m.use[k]); if (m.wait) b.ready = now() + m.wait * 60; S.built.push(b); raise(); opened(m); if (m.wait) say('It has to dry for ' + hours(m.wait * 60) + '.', 4); if (q.again && (m.k !== 'bed' || S.did.sown) && mode === 'play' && S.need.rest > 5) startPlace(m); } }; return true;
}
const recipeOf = b => recipe(b.part || b.k), siteNeed = (b, k) => round2(recipeOf(b).use[k] - (b.site.got[k] || 0)), siteReady = b => Object.keys(recipeOf(b).use).every(k => siteNeed(b, k) <= 0);
function fillSite(b) { let n = 0; for (const k in recipeOf(b).use) { const q = Math.min(siteNeed(b, k), count(k)); if (q > 0) { spend(k, q); b.site.got[k] = round2((b.site.got[k] || 0) + q); n += q; } } if (n) { sound('pick'); save(); } return n; }
function workSite(b) { // long work goes in turns of two hours. What you have done stays done
  const m = recipeOf(b), left = m.min - b.site.min, w = Math.min(120, left); if (!siteReady(b)) return; menu = null; look(b.u - P.u, b.v - P.v); P.act = { kind: 'build', t: 0, d: clamp(.8 + w * .02, 1.2, 3.2), min: w * slow(), hard: 1, b, from: b.site.min, w, done() { b.site.min += w; raise(); if (b.site.min >= m.min - .1) { delete b.site; if (b.part) { b.has[b.part] = S.day; delete b.part; } else b.day = S.day; if (BUILD[b.k].side) joinSide(b); else if (BUILD[b.k].joins) joinBay(b); if (m.wait) b.ready = now() + m.wait * 60; raise(); opened(m); } else if (!tired()) workSite(b); } };
}
const tired = () => BARS.some(k => S.need[k] < 12);
function opened(m) { sound('found'); if (!S.did[m.k]) { S.did[m.k] = S.day; if (m.opens) say(m.opens, 5); } save(); }

// ---------- what you own: in the bag, and in piles within a few steps. Making things takes from the piles first
const round2 = x => Math.round(x * 100) / 100, nearPiles = k => { const close = inHand(); return S.drop.filter(q => q.k === k && !q.wait && !(q.ready > now()) && close(q)); }, nearStores = () => { const close = inHand(); return S.built.filter(b => b.store && !b.site && H.store && H.store[b.k] && close(b)); };
function count(k) { return round2((S.bag[k] || 0) + nearPiles(k).reduce((a, q) => a + q.n, 0) + nearStores().reduce((a, b) => a + (b.store[k] || 0), 0)); }
function spend(k, n) { for (const q of nearPiles(k)) { const m = Math.min(n, q.n); q.n = round2(q.n - m); n = round2(n - m); if (q.n <= 0) S.drop.splice(S.drop.indexOf(q), 1); if (n <= 0) return; } for (const b of nearStores()) if (b.store[k]) { const m = Math.min(n, b.store[k]); n = round2(n - m); if (!(b.store[k] = round2(b.store[k] - m))) { delete b.store[k]; if (b.age) delete b.age[k]; } if (n <= 0) return; } if (n > 0 && !(S.bag[k] = round2((S.bag[k] || 0) - n))) delete S.bag[k]; }
const isAt = (b, k) => b.k === k || BUILD[b.k].same === k, station = k => { const close = inHand(); return S.built.filter(b => isAt(b, k) && !b.site && !(b.ready > now()) && close(b) && (!BUILD[k].burns || b.lit) && freeSlot(b)).sort((a, b) => edgeOf(a) - edgeOf(b))[0] || null; }, hasTool = k => /^cabin_/.test(k) ? S.built.some(b => b.k === 'cabin_base' && (k === 'cabin_base' ? !b.site || b.part : b.has[k]) && inHand()(b)) : count(k) >= 1 || !!(BUILD[k] && S.built.some(b => b.k === k && !b.site && inHand()(b)));

// ---------- the body
const start = { food: 72, water: 60, rest: 95, warm: 75 };
function homeBegin() {
  S.need = Object.assign({}, start, S.need); S.built = (S.built || []).filter(b => BUILD[b.k] && IT[b.k]).filter((b, i, L) => !BUILD[b.k].side || L.some(q => q.id === b.of)); for (const b of S.built) { b.has = b.has || {}; b.g = 0; delete b.vt; } S.warned = S.warned || {}; S.age = S.age || {}; S.wear = S.wear || {}; S.wet = S.wet || 0; S.sack = S.sack || { ...H.sack }; S.nuts = S.nuts || {}; oldBeds(); for (const b of S.built) if (b.k === 'bed') bedBegin(b); S.seed = S.seed || 1 + Math.floor(Math.random() * 1e6); rained = raining(); P.place = null; P.bed = null; placeWas = null; P.in = null; P.room = roomNow(); roomWas = P.room; inWas = null; tickAcc = 0; lowNow = null; raise(); shore();
}
const air = () => warmth(S.day, metres(P.u, P.v)) + H.swing * Math.cos(2 * Math.PI * (S.t / 60 - 15) / 24);
// what it feels like, and why. That list is shown when you press V
function feels(mode = 'light') {
  const b = indoors(), lodge = b && b.k === 'cabin_base', L = [['The air', R(air())]]; let fire = null; for (const q of S.built) if (q.lit && !q.site && (lodge ? q.room === b.id : q.room === undefined || P.room === lodgeOf(q))) { const d = Math.hypot(q.u - (b ? b.u : P.u), q.v - (b ? b.v : P.v)) - (b ? Math.max(...area(b)) / 2 : 0); if (d < 2.6 && (!fire || d < fire.d)) fire = { d }; }
  if (b) L.push([lodge ? 'Log cabin' : up1(IT[b.k].name), H.feel[BUILD[b.k].warm]]); if (fire && lodge) L.push(['Fire in the hearth', H.feel.hearth]); else if (fire) L.push(!b && mode !== 'sleep' && fire.d < 1.7 ? ['Right beside a fire', H.feel.close] : [b ? 'Fire at the door' : 'A fire near by', H.feel.fire]); if (S.wet > .05) L.push([S.wet > .6 ? 'Wet through' : 'Damp', Math.min(-1, R(H.feel.wet * S.wet))]); if (S.bag.straw_cape) L.push(['Straw cape', H.feel.straw_cape]); return { t: L.reduce((a, q) => a + q[1], 0), L };
}
const slow = () => Math.min(2, 1 + BARS.reduce((a, k) => a + (S.need[k] < 10 ? .5 : S.need[k] < 30 ? .2 : 0), 0));
const doing = () => { const a = P.act; return !a ? P.walk > 0 ? 'walk' : 'light' : a.kind === 'sleep' ? 'sleep' : a.kind === 'sit' ? 'sit' : a.hard || a.kind === 'chop' || a.kind === 'dig' ? 'heavy' : 'light'; };
// what lasts. S.full: protein and fibre your stomach still works on. S.moist: the salts that keep water in you. S.deep: hours of good sleep you still profit from. While there is a lot of it, that bar falls slower
const LASTS = { food: 'full', water: 'moist', rest: 'deep' }, sateOf = k => k === 'stew' ? S.brew ?? 60 : H.sate[k] || 0, easing = (k = 'food') => H[LASTS[k]].slow * Math.min(1, (S[LASTS[k]] || 0) / H[LASTS[k]].most), fullFor = g => g / H.full.rate * 60, lastFor = k => (S[LASTS[k]] || 0) / H[LASTS[k]].rate * 60;
function wane(k, h) { const q = H[k], a = S[k] || 0, b = Math.max(0, a - q.rate * h), sum = g => g <= q.most ? g * g / (2 * q.most * q.rate) : q.most / (2 * q.rate) + (g - q.most) / q.rate; S[k] = b; return q.slow * (sum(a) - sum(b)); } // the hours it saves you
const digest = h => wane('full', h), store1 = (k, n) => { S[k] = Math.min(H[k].cap, (S[k] || 0) + n); }, roughly = m => m < 15 ? '' : hours(m < 45 ? R(m / 15) * 15 : R(m / 60) * 60), holds = k => roughly(fullFor(sateOf(k))), quenches = k => roughly((H.quench[k] || 0) / H.moist.rate * 60);
// a cold, hungry or thirsty night does not go deep
const soundness = bed => H.sound[bed] + (homely() / (H.homely || 1)) * H.cosy, restless = () => ['warm', 'food', 'water'].find(k => S.need[k] < 30);
const lastText = () => { const L = ['food', 'water', 'rest'].filter(k => lastFor(k) >= 15).map(k => ({ food: 'hunger', water: 'thirst', rest: 'tiredness' })[k] + ' ' + R(easing(k) * 100) + '% for ' + hours(R(lastFor(k) / 5) * 5)); return L.length ? ' Slower for now: ' + L.join(', ') + '.' : ''; };
function tick(min) { // everything that follows the clock
  if (min <= 0) return; const h = min / 60, w = doing(), n = S.need, rate = H.rate[w === 'sit' ? 'light' : w], T = feels(w).t; n.food -= rate[0] * (h - digest(h)); n.water -= rate[1] * (h - wane('moist', h)) * (air() > 25 ? 1.5 : 1); if (w === 'sleep') { n.rest += (H.bed[bedHere()] + homely()) * (n.warm < 30 ? .6 : 1) * h; if (!restless()) store1('deep', soundness(bedHere()) * h); } else n.rest -= (H.tire[w] || 4) * (h - wane('deep', h));
  const d = T - H.comfy[w]; n.warm += (d < 0 ? .5 * d : Math.min(20, 1.5 * d)) * h; for (const k of BARS) n[k] = clamp(n[k], 0, 100);
  for (const b of S.built) if (b.lit && (b.fuel -= H.burn * h) <= 0) { b.fuel = 0; b.lit = false; }
  if (H.step > 1) { spoil(h); weather(min); }
  if (P.act && P.act.kind === 'sleep') return; for (const k of BARS) { const v = n[k]; if (v > 40) delete S.warned[k]; else if (v < 10 && S.warned[k] !== 2) { S.warned[k] = 2; say({ food: 'You are starving. ' + foodHint() + '.', water: 'You are parched. Drink soon.', rest: 'You can hardly stand. Sleep: V, or in your hut.', warm: 'You are freezing. ' + warmHint() }[k], 5); sound('no'); } else if (v < 30 && !S.warned[k]) { S.warned[k] = 1; say({ food: 'You are hungry. ' + foodHint() + '.', water: 'You are thirsty. Work takes longer.', rest: 'You are tired. Work takes longer. Sleep soon.', warm: 'You are cold. ' + warmHint() }[k], 4); } }
  const out = BARS.find(k => n[k] <= 0); if (out && !fade) collapse(out);
}
const warmHint = () => raining() ? 'Get under a roof.' : 'Light a fire and sit beside it.';
// nobody dies. You lose five hours, wake at home, and what you carried lies where you fell
const homeSpot = () => { const b = S.built.filter(q => q.has.cabin_roof).pop() || S.built.filter(q => !q.site && BUILD[q.k].bed).pop() || S.built.filter(q => q.k === 'campfire' && !q.site).pop(); if (!b) return freeSpot(PLACE.base.u, PLACE.base.v); return doorOf(b); };
const doorOf = b => { if (b.su) return freeSpot(b.su, b.sv); const q = BUILD[b.k], [U, V] = area(b), [cu, cv] = corner(b); if (b.room !== undefined && lodgeOf(b)) return standBy(b); if (!q.door) return freeSpot(b.u - .8, b.v + .6); const [A, B_] = ownSize(b), [u, v] = out(b, A * q.door[0], B_ * q.door[1] + .45); return test(u, v, hgt(u, v)) ? freeSpot(u, v) : [u, v]; };
function collapse(why) {
  const text = { food: 'You fainted from hunger.', water: 'You fainted from thirst.', rest: 'You fell asleep on your feet.', warm: 'You were too cold to go on.' }[why]; menu = null; P.act = null; P.path = null; P.place = null; P.in = null; fade = { t: 0, mid() { dropTow(true); if (S.bag.duck) { delete S.bag.duck; makeWild(); } for (const k in S.bag) if (!ISTOOL[k]) { const q = clearSpot(P.u, P.v, 2.4) || [P.u, P.v]; lay(k, S.bag[k], q[0], q[1], 0, S.age[k]); delete S.bag[k]; delete S.age[k]; } const q = homeSpot(); P.u = q[0]; P.v = q[1]; P.z = hgt(P.u, P.v); S.t += 300; for (const b of S.built) if (b.lit && (b.fuel -= H.burn * 5) <= 0) { b.fuel = 0; b.lit = false; } for (const k of BARS) S.need[k] = Math.max(S.need[k], 35); S.warned = {}; if (why === 'food') fainted(); say(text + ' Five hours are gone. What you carried lies where you fell.' + (why === 'food' ? ' The note shows how to get food.' : ''), 7); save(); } };
}
// ---------- eating, drinking, sleeping
const brack = s => s ? ' (' + s + ')' : '', gives = k => [H.eat[k][0] ? 'food +' + R(H.eat[k][0]) + brack(holds(k)) : '', H.eat[k][1] >= 10 ? 'water +' + R(H.eat[k][1]) + brack(quenches(k)) : ''].filter(s => s).join(', ');
const tells = k => { const a = holds(k), b = quenches(k); return (a && b ? 'Fills you for ' + a + ' and keeps thirst off for ' + b : a ? 'Fills you for ' + a : b ? 'Keeps thirst off for ' + b : 'Quenches, but does not last') + '.'; };
const eatText = k => k === 'milk' ? 'Drink milk' : k === 'stew' ? 'Eat stew' : (H.eat[k][0] ? 'Eat ' : 'Drink ') + IT[k].name;
const eatHere = k => { if (!P.act && !(S.bag[k] > 0) && count(k) >= 1) { spend(k, 1); S.bag[k] = 1; } return eat(k); }; // from the bag, or from what lies within reach
function eat(k) {
  const q = H.eat[k]; if (!q || !S.bag[k] || P.act) return false; const from = menu; menu = null; P.path = null; P.walk = 0; P.act = { kind: 'eat', t: 0, d: .9, min: 5, done() { if (!S.bag[k]) return; const m = Math.min(1, S.bag[k]); if (!(S.bag[k] = round2(S.bag[k] - m))) { delete S.bag[k]; delete S.age[k]; } if (sateOf(k)) store1('full', sateOf(k) * m); if (H.quench[k]) store1('moist', H.quench[k] * m); feed(q[0] * m, q[1] * m); if (sateOf(k) >= 50 && !S.did.full) { S.did.full = S.day; say('That keeps you full. The pale line on the food bar shows for how long.', 6); } if (k === 'stew') S.need.warm = Math.min(100, S.need.warm + 8 * m); S.did[q[0] ? 'ate' : 'drink'] = S.did[q[0] ? 'ate' : 'drink'] || S.day; sound(q[0] ? 'eat' : 'gulp'); if (from && from.kind === 'list') openList(from.make, from.at); } }; return true;
}
function feed(food, water) { const y = FY(P.u, P.v) - P.z; for (const [k, n, i] of [['food', food, 0], ['water', water, 1]]) if (n) { const a = S.need[k]; S.need[k] = clamp(a + n, 0, 100); if (Math.abs(n) >= 1) floats.push({ k: 'b_' + k, s: (n > 0 ? '+' : '') + R(n), x: SX(P.u, P.v), y: y - 30 - i * 13, t: 0 }); } }
const fresh = (u, v) => { const g = ground(u, v); return g === STREAM || g === RIVER && seaDist[tile(u, v)] > 2; };
function drink(t) { look(t.u - P.u, t.v - P.v); P.act = { kind: 'kneel', t: 0, d: .9, min: 3, done() { feed(H.raw.food, H.raw.water); sound('gulp'); if (!S.did.drink) { S.did.drink = S.day; say('Raw river water. It quenches your thirst, and costs a little food: your stomach fights the germs.', 6); } save(); } }; return true; }
const deepText = (bed, n) => 'Each hour of sleep keeps you rested for ' + hours(R((H.sound[bed] + n * H.cosy) * 12) * 5) + '. ';
function sleep(b, bed) { if (S.need.rest > 88) { say('You are not tired.', 2.5); return false; } menu = null; P.path = null; if (b) { S.did.slept = S.did.slept || S.day; enter(b, bed); } P.act = { kind: 'sleep', t: 0, d: 1e9, from: now(), done() { } }; sound('open'); return true; }
function sit(min) { menu = null; P.path = null; P.act = { kind: 'sit', t: 0, d: 1.6, min, done() { } }; return true; }
function sleeping(dt) { // two and a half hours of sleep in a second
  const a = P.act, n = S.need; S.t += 150 * dt; a.t += dt; const h = (now() - a.from) / 60, day = S.t > 330 && S.t < 1140; if (h < .5) return; const why = n.warm < 9 ? 'The cold wakes you.' : n.water < 9 ? 'Thirst wakes you.' : n.food < 6 ? 'Hunger wakes you.' : n.rest >= 99 || day && n.rest > 85 ? 'You slept ' + R(h) + ' hours.' + (restless() ? ' Badly, because you are ' + { warm: 'cold', food: 'hungry', water: 'thirsty' }[restless()] + '.' : lastFor('rest') >= 60 ? ' You will tire slower for ' + roughly(lastFor('rest')) + '.' : '') : h > 14 ? 'You slept long enough.' : ''; if (why) wakeUp(why);
}
function wakeUp(why) { if (P.act && P.act.kind === 'sleep') P.act = null; P.in = null; P.bed = null; if (why) { say(why + ' It is ' + hhmm(S.t % 1440) + '.', 4); } save(); }

// ---------- lists with buttons: a fire, a hut, a building site, your own body
const doneList = [];
const amount = (k, q) => k === 'crucible' && q < 1 ? 'a crucible' : fine(q) + ' ' + many(k, q), needsOf = m => [...Object.entries(m.use).map(([k, q]) => ({ k, n: q, have: count(k), s: amount(k, q), ok: count(k) >= q })), ...m.needs.map(k => ({ k, s: IT[k].name, ok: hasTool(k) }))], needText = (m, all) => { const L = needsOf(m).filter(o => all || !o.ok); return L.length ? 'needs ' + L.map(o => o.s).join(', ') : 'needs more wood on the fire'; };
const row = (icon, text, note, ok, fn) => ({ icon, text, note, ok, fn });
const at0 = k => S.built.find(b => isAt(b, k) && !b.site && inHand()(b)) || { k };
const fine = n => Number.isInteger(n) ? String(n) : String(Math.round(n * 100) / 100), hours = m => m >= 2880 ? Math.round(m / 1440) + ' days' : m < 60 ? R(m) + ' min' : Math.floor(m / 60) + ' h' + (m % 60 >= 5 ? ' ' + R(m % 60) + ' min' : '');
function homeMenu(b) {
  const q = bedIn(b), bed = q && q.k, s = homeScore(b), keep = P.in; P.in = b; const T = R(feels('sleep').t); P.in = keep;
  return { title: title(b.k), text: scoreText(s), rows: [row('b_rest', 'Sleep', S.need.rest > 88 ? 'you are not tired' : T < 8 ? 'it will be cold' : 'until you are rested', S.need.rest <= 88, () => sleep(b)), goRow(b), bayRow(b), ...insideFacts(T, bed || 'ground', s.n)] };
}
const insideFacts = (T, bed, n) => under1('Inside', [row('b_warm', 'It feels like', T + ' °C', null, null), row(bed === 'ground' ? 'sun' : bed, bed === 'ground' ? 'The bare floor' : title(bed), fine(round1(H.bed[bed] + n * H.homely)) + ' rest an hour', null, null), row('moon', 'An hour of sleep lasts', hours(R((H.sound[bed] + n * H.cosy) * 12) * 5), null, null)]);
function siteMenu(b) {
  const m = recipeOf(b), all = Object.keys(m.use), ready = siteReady(b), can = all.some(k => siteNeed(b, k) > 0 && count(k) > 0);
  const what = b.part || b.k; return { title: title(what) + ', being built', text: ready ? 'Everything is here. ' + hours((m.min - b.site.min) * slow()) + ' of work left.' : 'It needs more parts. ' + (hutsHere().length ? 'All that lies in the range of your storage hut counts too.' : 'Piles within a few steps count too.'), rows: [ready ? row(what, 'Work on it', 'two hours at a time', true, () => workSite(b)) : row('hand', 'Put in what is here', can ? '' : 'nothing that fits', can, () => { fillSite(b); if (siteReady(b)) sound('found'); }), ...under1('What it takes', all.map(k => ({ ...row(k, up1(many(k, 2)), fine(b.site.got[k] || 0) + ' of ' + fine(m.use[k]) + (siteNeed(b, k) > 0 && count(k) ? ', ' + fine(count(k)) + ' here' : ''), false, null), done: siteNeed(b, k) <= 0 }))), ...(BUILD[b.k].joins || BUILD[b.k].slot ? [] : b.part ? [handleRow(b)] : [{ ...row('move', 'Move it', turns(b.k) ? 'R turns it' : '', true, () => startMove(b)), lay: 'foot' }]), ...([{ lay: 'foot', ...row('apart', b.part ? 'Give up this part' : 'Take it apart', 'you get everything back', true, () => { for (const k in b.site.got) if (b.site.got[k]) { const q = clearSpot(P.u, P.v, 2.4) || [P.u, P.v]; lay(k, b.site.got[k], q[0], q[1]); } if (b.part) { delete b.part; delete b.site; } else S.built.splice(S.built.indexOf(b), 1); menu = null; raise(); sound('pick'); save(); }) }]), ...(b.part ? lodgeMenu(b).rows : [])] };
}
function bodyMenu() {
  const n = S.need, w = feels(), foods = Object.keys(H.eat).filter(k => S.bag[k] || count(k) >= 1), say1 = { food: v => v < 10 ? 'starving' : v < 30 ? 'hungry' : v < 65 ? 'could eat' : 'full', water: v => v < 10 ? 'parched' : v < 30 ? 'thirsty' : v < 65 ? 'could drink' : 'fine', rest: v => v < 10 ? 'worn out' : v < 30 ? 'tired' : v < 65 ? 'fine' : 'rested', warm: v => v < 10 ? 'freezing' : v < 30 ? 'cold' : v < 65 ? 'chilly' : 'warm' };
  return { title: 'How you feel', text: 'It feels like ' + R(w.t) + ' °C: ' + w.L.map(([a, b], i) => i ? a.toLowerCase() + ' ' + (b > 0 ? '+' : '') + b : 'air ' + b).join(', ') + '.' + (slow() > 1 ? ' Work takes ' + R((slow() - 1) * 100) + '% longer.' : '') + lastText() + (foods.length ? ' In brackets: how long it lasts.' : ''), rows: [...BARS.map(k => row('b_' + k, BARNAME[k], R(n[k]) + ' of 100, ' + say1[k](n[k]), null, null)), row('basket', 'Food within reach', foodFor(), null, null), ...(foods.some(k => H.eat[k][0]) ? [] : [row('fish', 'Find food', foodHint(), !!foodStep(), () => { const q = foodStep(); menu = null; if (q) goalGo(q); })]), ...under1('Eat and drink', foods.map(k => row(k, eatText(k) + ' (' + fine(count(k)) + ')', gives(k), H.eat[k][0] ? n.food < 97 : n.water < 97, () => eatHere(k)))), ...under1('Rest', [row('b_rest', 'Sleep here on the ground', n.rest > 88 ? 'you are not tired' : indoors() ? 'on the floor' : 'in the open', n.rest <= 88, () => sleep(null)), row('sun', 'Wait an hour', '', true, () => sit(60))])] };
}
const openBody = () => openList(bodyMenu), openBuilt = b => openList(b.site ? () => siteMenu(b) : () => BUILD[b.k].menu(b), b);
const iconFit = (n, x, y) => { if (F['i_' + n]) icon(n, x, y); };
const COLS = { food: ['or4', 'or2'], water: ['te1', 'te0'], rest: ['lf4', 'lf2'], warm: ['rp3', 'rp1'] };
function meter(k, x, y, w, h) { const v = S.need[k], n = R((w - 2) * v / 100), low = v < 30 && Math.floor(clock * 3) % 2; rect('ln0', x, y, w, h); rect('ws0', x + 1, y + 1, w - 2, h - 2); if (n > 0) { rect(low ? 'wh3' : COLS[k][0], x + 1, y + 1, n, h - 2); rect(low ? 'wh1' : COLS[k][1], x + 1, y + h - 2, n, 1); } const q = LASTS[k]; if (q && S[q] > 0) rect('wh3', x + 1, y + 1, Math.ceil((w - 2) * S[q] / H[q].cap), 1); }
function drawBars() { const w = 96, x = 4, y = 40; nine('ui_plate', x, y, w, 34, 6); BARS.forEach((k, i) => { const a = x + 7 + (i % 2) * 43, b = y + 6 + (i >> 1) * 12; iconFit('b_' + k, a + 5, b + 5); meter(k, a + 12, b + 2, 28, 6); }); hot.push({ x, y, w, h: 34, fn: openBody }); }

// ---------- the shore at low water: clams under the sand, fish in the rock pools
const LOWT = -.1, seaNow = () => sea(S.day, S.t / 60), tideLow = () => seaNow() < LOWT;
function shore() { const q = tideLow(); if (q === lowNow) return; lowNow = q; for (const L of spots.values()) for (const o of L) if (o.k === 'clam' || o.k === 'pool') { if (S.got[o.id] === undefined) { if (o.k === 'clam') o.hide = !q; else o.f = q ? o.was[0] : F.c_pool; } } }
// the first whole minute at which the sea is low, counted on the clock and not from now, so that it does not move while you wait
function lowAt() { const a = Math.ceil(S.t); for (let t = a; t < a + 1440; t++) if (sea(S.day + Math.floor(t / 1440), (t % 1440) / 60) < LOWT) return t; return a + 1440; }
const nextLow = () => { const t = lowAt(); return 'Low water in ' + hours(Math.max(1, Math.ceil(t - S.t))) + ', at ' + hhmm(t % 1440) + '.'; };

// ---------- each moment, and seeing it
function homeStep(before) { let m = now() - before; while (m > 0) { const q = Math.min(5, m); tick(q); m -= q; } shore(); placeStep(); if (P.act && P.act.kind === 'sleep' && Math.random() < .035) { const q = P.in && (P.bed || bedIn(P.in)) || P; floats.push({ k: null, s: 'z', x: SX(q.u, q.v) + rnd(-2, 8), y: FY(q.u, q.v) - P.z - (q !== P ? 26 : 14), t: 0 }); }; }
function drawGhost() { // where the thing you are placing would stand, with its side rooms
  const p = P.place; if (!p) return; const mv = !p.room && p.mv, q = mv && { ...mv, u: p.u, v: p.v, t: p.t ? 1 : 0 }, L = mv ? wingsOf(mv).map(w => { const [u, v] = out(q, ...own(mv, w.u, w.v)); return { ...p, u, v, m: { k: w.k }, mv: { ...w, t: p.t } }; }) : []; for (const w of L) if (w.mv.dir > 0) ghostOf(w); ghostOf(p); for (const w of L) if (w.mv.dir < 0) ghostOf(w);
}
function ghostOf(p) {
  const like = p.mv && !p.room ? { ...p.mv, t: p.t } : { k: p.m.k, has: {}, lit: false, fuel: 1, id: 0, t: p.t, store: p.mv && p.mv.store }, [U, V] = p.heap ? [0, 0] : area(like), f = p.heap ? p.heap.f : F[lookOf(like)], x = R(SX(p.u - U / 2, p.v - V / 2)), y = FY(p.u - U / 2, p.v - V / 2) - hgt(p.u, p.v), [ax, ay, w, h, ox, oy] = f, X0 = x - ox - cam.x, Y0 = R(y) - oy - cam.y; const c = p.why ? C.rp1 : C.wh3;
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) { const q = AT[(ay + j) * AW + ax + i], a = X0 + i, b = Y0 + j; if (q === 255 || a < 0 || b < 0 || a >= VW || b >= VH || (a + b) % 2) continue; B[b * VW + a] = p.why ? C.rp2 : q; } const m = U ? [[0, 0], [U, 0], [U, V], [0, V]] : [[-.45, -.45], [.45, -.45], [.45, .45], [-.45, .45]]; m.forEach((q, i) => { const r = m[(i + 1) % 4], n = 60; for (let t = 0; t <= n; t++) if (t % 6 < 4) { const u = p.u - U / 2 + q[0] + (r[0] - q[0]) * t / n, v = p.v - V / 2 + q[1] + (r[1] - q[1]) * t / n; dot(SX(u, v), FY(u, v) - hgt(p.u, p.v), c); } });
}
