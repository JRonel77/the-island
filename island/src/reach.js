
// ---------- the range of the storage hut, and moving, turning and taking apart what you built
// Numbers: tools/island_home.py (REACH, REBUILD). Turned pictures: tools/art_turned.py.
// In the range of a storage hut everything lying or stored there is at hand: you make, build, cook and feed from it without carrying it in your bag
const reachOf = b => H.reach[0] + (b.x || 0) * H.reach[1], inRange = (b, q) => Math.hypot(q.u - b.u, q.v - b.v) < reachOf(b), hutsHere = () => S.built.filter(b => b.k === 'shed' && !b.site && inRange(b, P));
const inHand = () => { const L = hutsHere(); return q => Math.hypot(q.u - P.u, q.v - P.v) < NEAR || L.some(b => inRange(b, q)); };
const showsReach = () => { const p = P.place; if (p && p.room) return []; const mv = p && p.mv, L = S.built.filter(b => b.k === 'shed' && !b.site && b !== mv && (p || S.ring)); if (p && p.m.k === 'shed') L.push({ k: 'shed', x: mv ? mv.x : 0, u: p.u, v: p.v }); return L; };
function drawReach() { // a dashed line round everything that is at hand
  if (mode === 'play') for (const b of showsReach()) { const r = reachOf(b), x = SX(b.u, b.v) - cam.x, y = FY(b.u, b.v) - cam.y; if (x < -14 * r * 1.5 || x > VW + 14 * r * 1.5 || y < -r * 14 || y > VH + r * 14) continue; const n = R(r * 11) * 12; for (let i = 0; i < n; i++) { if (i % 12 > 6) continue; const a = i / n * 2 * Math.PI, u = b.u + Math.cos(a) * r, v = b.v + Math.sin(a) * r; if (u < 1 || v < 1 || u > D.tw - 1 || v > D.th - 1) continue; const X_ = SX(u, v), Y_ = FY(u, v) - hgt(u, v); dot(X_, Y_ + 1, C.ln3, 2); dot(X_, Y_ - 1, i % 12 ? C.wh3 : C.wh2, 2); } }
}
function reachSign() { // a small sign under the buttons while you stand in a range
  if (P.place || menu || !hutsHere().length) return; const s = 'In range', W = width(s) + 27, x = VW - 4 - W, y = btnEnd; nine('ui_plate', x, y, W, 19, 6); icon('shed', x + 12, y + 10); text(s, x + 21, y + 6, 'wh2'); hot.push({ x, y, w: W, h: 19, fn: () => { S.ring = S.ring ? 0 : 1; sound('open'); save(); } });
}

// ---------- which buildings can be handled, and what it costs. A quarter of the first work, two hours at most
const turns = k => !!BUILD[k].furn && !FURN[k].round || !!F['sh_b_' + k + '_t'], fixedK = k => !!(BUILD[k].furn || BUILD[k].joins || BUILD[k].land || BUILD[k].slot || k === 'bed');
const madeOf = b => [b.k, ...PARTS.filter(k => b.has && b.has[k]), ...Array(b.x || 0).fill(b.x ? BAY[b.k].k : ''), ...(SIDE[b.k] ? wingsOf(b).map(w => w.k) : [])].map(recipe).filter(Boolean), handleMin = b => b.site && !b.part ? 5 : Math.min(H.rebuild[1], madeOf(b).reduce((a, m) => a + m.min, 0) * H.rebuild[0]);
const hotNow = b => b.lit || contents(b).some(q => q.lit) ? 'put the fire out first' : /^(mound|kiln|bowl_furnace|oven)$/.test(b.k) && working(b) ? 'it is hot, wait until it is done' : '';
const whyStill = b => hotNow(b) || (bayOf(b) ? 'finish the new part first' : P.room === b ? 'go outside first' : tired() ? 'you are too tired' : ''), whyMove = b => whyStill(b) || (b.ready > now() ? 'it has to dry first' : '');
// a question asked as if the building were not there
function without(b, ask) { if (!b) return ask(); const all = S.built, set = new Set([b, ...belongs(b)]), own1 = LIFT !== null && LIFT.has(b), was = LIFT; if (!own1) { LIFT = set; raise(); } S.built = all.filter(q => !set.has(q)); const was1 = aside; aside = true; try { return ask(); } finally { aside = was1; S.built = all; if (!own1) { LIFT = was; raise(); } } }
// if it now stands where you stood, you have stepped out of its way: to its door, or to the nearest free ground
function stepOut(b) { const [U, V] = area(b); if (!solid(P.u, P.v) && !(Math.abs(P.u - b.u) < U / 2 + .1 && Math.abs(P.v - b.v) < V / 2 + .1) && houseAt(P.u, P.v) !== b) return; let q = doorOf(b); if (test(...q, hgt(...q)) || solid(...q)) { q = null; for (let d = .5; d < 6 && !q; d += .25) for (let a = 0; a < 6.28 && !q; a += .3) { const u = b.u + Math.cos(a) * (U / 2 + d), v = b.v + Math.sin(a) * (V / 2 + d); if (!test(u, v, hgt(u, v)) && !solid(u, v) && !roomAt(u, v)) q = [u, v]; } } if (q) { [P.u, P.v] = q; P.z = hgt(P.u, P.v); look(b.u - P.u, b.v - P.v); } }
const wayOut = b => { if (!ROOM[b.k] || !standing(b)) return ''; const [u, v] = doorOut(b); return test(u, v, hgt(u, v)) || solid(u, v) ? 'You could not get to the door.' : ''; };
function startMove(b, t) { const why = whyMove(b); if (why) { say(up1(why) + '.', 3); sound('no'); return false; } menu = null; P.path = null; P.goal = null; P.act = null; P.at = null; P.place = { m: { k: b.k }, mv: b, u: b.u, v: b.v, t: t === undefined ? b.t || 0 : t, pu: P.u, pv: P.v, why: '' }; mouse.moved = false; K.clear(); roomStep(); sound('open'); return true; }
// what stands inside goes along: it keeps its place in the room, whichever way the house faces
function relocate(b, u, v, t) {
  const L = belongs(b), was = { ...b }, turn = !!t !== !!b.t, at1 = L.map(q => own(was, q.u, q.v)), heaps = Object.entries(b.spot || {}).map(([k, q]) => [k, own(was, ...q)]), r4 = x => Math.round(x * 1e4) / 1e4;
  b.u = u; b.v = v; if (t) b.t = 1; else delete b.t; L.forEach((q, i) => { [q.u, q.v] = out(b, ...at1[i]).map(r4); if (turn) { if (q.t) delete q.t; else q.t = 1; if (BUILD[q.k].furn) q.t = q.t ? 1 : 0; } }); if (b.spot) b.spot = Object.fromEntries(heaps.map(([k, q]) => [k, out(b, ...q).map(r4)]));
  if (b.su !== undefined) { b.su = P.u; b.sv = P.v; } delete b.vt; b.g = 0; FLOCK.delete(b); for (const q of L) delete q.vt;
}
function moveTo(b, u, v, t) {
  if (Math.abs(b.u - u) + Math.abs(b.v - v) < .01 && !!b.t === !!t) { roomStep(); sound('open'); return true; } const [U, V] = area(b), inside = edgeOf(b) < .2, far1 = Math.hypot(u - P.u, v - P.v) > NEAR, there = far1 && without(b, () => { const q = { ...b, u, v }; if (t) q.t = 1; else delete q.t; const d = doorOf(q), r = route(P.u, P.v, ...d, 26000); return r.miss < .6 ? d : null; }); if (far1 && !there) { startMove(b, t); say('You cannot walk there from here.', 3); sound('no'); return false; } look(u - P.u, v - P.v); const min = handleMin(b) * slow();
  // if you stand where it stood, it stays lifted until the work is done
  P.act = { kind: 'make', lift: inside ? b : null, t: 0, d: clamp(.8 + min * .02, .8, 3), min, hard: 1, done() { const why = whyMove(b) || standsAt(b, u, v, t); if (why) { say(/[.]$/.test(why) ? why : up1(why) + '.', 3); sound('no'); return; } relocate(b, u, v, t); LIFT = lifted = null; raise(); if (there && !test(...there, hgt(...there)) && !solid(...there)) { [P.u, P.v] = there; P.z = hgt(P.u, P.v); look(b.u - P.u, b.v - P.v); } stepOut(b); sound('found'); const shut = wayOut(b); if (shut) say(shut + ' Clear the way or turn it.', 5); save(); } }; roomStep(); return true;
}
function turnHere(b) { // on the spot if there is room, else you choose a better place
  const why = whyMove(b); if (why) { say(up1(why) + '.', 3); sound('no'); return; } const t = b.t ? 0 : 1; let { u, v } = b; if (BUILD[b.k].grid) { const [U, V] = area({ ...b, t }); u = R((u - U / 2) * 2) / 2 + U / 2; v = R((v - V / 2) * 2) / 2 + V / 2; }
  const no = standsAt(b, u, v, t); if (no) { startMove(b, t); say(no + ' Choose another place for it.', 4); return; } menu = null; moveTo(b, u, v, t);
}
// ---------- taking apart. Half of the materials can be used again, and an odd one counts for you. What was stored in it is all yours
const half = n => Number.isInteger(n) ? Math.ceil(n * H.rebuild[2]) : round2(n * H.rebuild[2]), wetK = k => /water$|^milk$/.test(k);
function halfOf(b) { const n = {}; for (const m of madeOf(b)) for (const k in m.use) n[k] = (n[k] || 0) + m.use[k]; for (const k in n) n[k] = half(n[k]); return n; }
function yields(b) { // [thing, how many, how old] for everything that will lie on the ground
  const L = b.site && !b.part ? [] : Object.entries(halfOf(b)).map(([k, n]) => [k, n, 0]), add = (k, n, age = 0) => { if (n > 0 && IT[k] && !wetK(k)) L.push([k, n, age]); }; if (b.site) for (const k in b.site.got) add(k, b.site.got[k]);
  for (const k in b.store || {}) add(k, b.store[k], (b.age || {})[k]); for (const j of b.jobs || []) { if (j.t <= now()) add(j.k, j.n); else { const m = D.make.find(q => q.id === j.id) || recipe(j.k); for (const k in m.use) add(k, round2(m.use[k] * j.n / m.n)); } }
  if (BUILD[b.k].burns && b.fuel > 0) add('driftwood', Math.floor(b.fuel / H.wood.driftwood + 1e-6)); if (b.dung >= 1) add('dung', Math.floor(b.dung)); for (const q of contents(b)) { if (BUILD[q.k].furn) { for (const k in recipe(q.k).use) add(k, recipe(q.k).use[k]); for (const k in q.store || {}) add(k, q.store[k], (q.age || {})[k]); } else L.push(...yields(q)); }
  const by = {}, age = {}; for (const [k, n, a] of L) { mixAge(age, k, by[k] || 0, n, a); by[k] = round2((by[k] || 0) + n); } return Object.entries(by).map(([k, n]) => [k, n, age[k] || 0]);
}
function tearDown(b) {
  const why = whyStill(b); if (why) { say(up1(why) + '.', 3); sound('no'); return; } menu = null; look(b.u - P.u, b.v - P.v); const min = handleMin(b) * slow();
  P.act = { kind: 'make', t: 0, d: clamp(.8 + min * .02, .8, 3), min, hard: 1, done() {
    if (whyStill(b) || !S.built.includes(b)) return; const L = yields(b), gone = new Set([b, ...belongs(b)]), wild_ = b.who && b.who.length || b.duck; S.built = S.built.filter(q => !gone.has(q)); P.at = null; hover = null; raise(); for (const [k, n, age] of L) { const q = clearSpot(b.u, b.v, 6, .3, 1.7) || clearSpot(b.u, b.v, 9, .2, 1) || clearSpot(P.u, P.v, 9, .2, .6) || clearSpot(P.u, P.v, 4) || [P.u, P.v]; lay(k, n, q[0], q[1], 0, age); }
    if (wild_) makeWild(); if (b.k === 'shed' && !S.built.some(q => q.k === 'shed')) delete S.ring; roomStep(); sound('pick'); say(L.length ? 'Taken apart. What is left lies on the ground.' : 'Gone.', 4); save(); } };
}
// ---------- the lists
function goneMenu(b) {
  const sum = {}; for (const q of [b, ...contents(b)]) if (q.k !== 'bed' && !BUILD[q.k].furn && !(q.site && !q.part)) for (const [k, n] of Object.entries(halfOf(q))) sum[k] = round2((sum[k] || 0) + n); const L = Object.entries(sum), rest = [], animal = KEPT[b.k], n = herd(b).length, full = [b, ...contents(b)].some(q => Object.keys(q.store || {}).length || (q.jobs || []).length); if ([b, ...contents(b)].some(q => q.site && Object.values(q.site.got).some(n => n > 0))) rest.push('What you brought for the unfinished part comes back whole.'); if (full) rest.push('What is stored in it goes on the ground.'); if (contents(b).some(q => BUILD[q.k].furn)) rest.push('From the furniture you get everything back.'); if (animal && n) rest.push('The ' + animal + (n > 1 ? 's go' : ' goes') + ' back to ' + (animal === 'duck' ? 'the marsh.' : WILDHOME.goat + '.')); if (animal && (b.feed > 0 || b.wat > 0)) rest.push('Food and water in it are lost.');
  const why = whyStill(b); return { title: 'Take it apart?', text: (b.k === 'bed' ? 'The grass grows back. ' + (b.crop ? 'What grows here is lost.' : '') : 'You get half of the materials back: ' + L.map(([k, i]) => fine(i) + ' ' + many(k, i)).join(', ') + '. ' + rest.join(' ')).trim(), rows: [row('apart', 'Yes, take it apart', why || hours(Math.max(1, handleMin(b)) * slow()) + ' of work', !why, () => tearDown(b)), { ...row('back', 'Back', '', true, () => openBuilt(b)), lay: 'foot' }] };
}
function handleMenu(b) {
  const no = whyMove(b), t = hours(Math.max(1, handleMin(b)) * slow()), why = whyStill(b); return { title: nameOf(b), text: 'Moving and turning cost only time. ' + (ROOM[b.k] || H.store[b.k] || KEPT[b.k] ? 'What is in it comes along.' : ''), rows: [row('move', 'Move it', no || t + ', R turns it', !no, () => startMove(b)), row('turn', 'Turn it', !turns(b.k) ? 'it looks the same from every side' : no || t + (b.t ? ', door to the right' : ROOM[b.k] || BUILD[b.k].door ? ', door to the left' : ''), turns(b.k) && !no, () => turnHere(b)), row('apart', 'Take it apart', why || 'half of the materials back', !why, () => openList(() => goneMenu(b), b)), { ...row('back', 'Back', '', true, () => openBuilt(b)), lay: 'foot' }] };
}
const handleRow = b => ({ ...(fixedK(b.k) ? row('apart', b.k === 'bed' ? 'Give up this bed' : 'Take it apart', b.k === 'bed' ? '' : 'half of the materials back', true, () => openList(() => goneMenu(b), b)) : row('move', 'Move, turn or remove', '', true, () => openList(() => handleMenu(b), b))), lay: 'foot' });
for (const k in BUILD) if (!BUILD[k].furn && !BUILD[k].joins && !BUILD[k].land) { const list = BUILD[k].menu; BUILD[k].menu = b => { const q = list(b); if (b.site) return q; q.rows = q.grid ? [...q.rows, ...(k === 'shed' ? [{ ...row('shed', S.ring ? 'Hide its range' : 'Show its range', 'In it you build and make things without filling your bag', true, () => { S.ring = S.ring ? 0 : 1; menu = null; save(); }), sec: 2 }] : []), { ...handleRow(b), note: 'Put it elsewhere, give it a quarter turn, or take it apart', sec: 2 }] : [...q.rows, handleRow(b)]; return q; }; }
