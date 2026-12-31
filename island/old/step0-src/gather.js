// ---------- picking up, chopping and making the first tools
// Weights, minutes, days and recipes come from tools/island_rules.py through the build. Work costs minutes on the clock, not your patience.
const IT = D.items, ARMS = 10, BASKET = 20, ISTOOL = { blade: 1, stone_axe: 1, basket: 1 };
// what can be done with each thing: which item, how many, with which tool, how many blows, and what is left behind
const WHAT = {
  stick: { i: 'stick', n: 1, do: 'Pick up a stick' }, cobble: { i: 'cobble', n: 1, do: 'Pick up a cobble' }, shell: { i: 'shells', n: 1, do: 'Pick up a shell' }, drift: { i: 'driftwood', n: 1, do: 'Pick up driftwood' },
  nettle: { i: 'ramie', n: 2, do: 'Pull nettles', left: 'c_nettle' }, osier: { i: 'willow', n: 2, tool: 'blade', do: 'Cut willow rods', name: 'Osier', left: 'c_osier' },
  pine: { i: 'pine_log', n: 6, tool: 'stone_axe', hits: 6, do: 'Chop the pine', name: 'Pine', left: 'c_pine' }, oak: { i: 'oak_log', n: 5, tool: 'stone_axe', hits: 8, do: 'Chop the oak', name: 'Oak', left: 'c_oak' }, bamboo: { i: 'bamboo', n: 4, tool: 'stone_axe', hits: 4, do: 'Chop bamboo', name: 'Bamboo', left: 'c_bamboo' },
  chestnut: { no: 'Chestnut. Too thick for a stone axe.' }, greatoak: { no: 'An old oak. Too thick for a stone axe.' }, cedar: { no: 'Cedar. Too thick for a stone axe.' }, giant: { no: 'A thousand years old. Leave it standing.' }, fir: { no: 'Fir. Too thick for a stone axe.' }, beech: { no: 'Beech. Too thick for a stone axe.' }, fallen: { no: 'Rotten through. No use as wood.' }
};
const SHOOTS = 14, SWING = .5, HIT = .3, REACH = .95;
let floats = [], busy = new Set(), spots = new Map(), hover = null, touch = matchMedia('(pointer: coarse)').matches;
const round1 = x => Math.round(x * 10) / 10, burden = () => round1(Object.entries(S.bag).reduce((a, [k, n]) => a + (ISTOOL[k] ? 0 : IT[k].kg * n), 0)), cap = () => S.bag.basket ? BASKET : ARMS, fits = k => Math.floor((cap() - burden()) / IT[k].kg + 1e-6);
const up1 = s => s[0].toUpperCase() + s.slice(1), many = (k, n) => { const s = IT[k].name; return n === 1 || /(stalks|rods|wood|bamboo)$/.test(s) ? s : s + 's'; }, cost = w => R(D.gather[w.i].min * w.n / D.gather[w.i].n);

// ---------- what stands where, and what is left of it
function gatherSetup() { // once, after the things on the island are known
  for (const o of SO) { o.k = o.n.replace(/\d+$/, ''); if (!WHAT[o.k]) continue; o.id = R(o.u * 64) + ',' + R(o.v * 64); o.was = [o.f, o.sh, o.w, o.tree]; const k = (o.v | 0) * 200 + (o.u | 0); if (!spots.has(k)) spots.set(k, []); spots.get(k).push(o); }
  for (const k in IT) { const f = F['i_' + k]; F['g_' + k] = [f[0], f[1], f[2], f[3], f[2] >> 1, f[3] - 1]; }
}
function dress(o) { // show a thing as it is today: whole, cut, or gone
  const w = WHAT[o.k], d = S.got[o.id], age = S.day - d; [o.f, o.sh, o.w, o.tree] = o.was; o.hide = o.cut = false; if (d === undefined) return; if (age >= D.gather[w.i].back) { delete S.got[o.id]; return; }
  o.cut = true; o.g = 0; if (!w.left) { o.hide = true; return; } o.f = F[o.k === 'oak' && age >= SHOOTS ? 'c_oak_shoots' : w.left]; o.sh = w.hits ? F.sh_om : null; o.w = null; o.tree = false;
}
function dressAll() { for (const L of spots.values()) for (const o of L) if (!o.fall) dress(o); }
function gatherBegin() { // a save may come from an older island: keep only what still exists
  for (const k in S.bag) if (!IT[k] || !(S.bag[k] > 0)) delete S.bag[k]; S.drop = S.drop.filter(q => IT[q.k] && q.n > 0); for (const L of spots.values()) for (const o of L) { o.fall = null; o.shake = 0; } busy.clear(); floats = []; dressAll();
}
function near(u, v, r) { const o = []; for (let b = (v - r) | 0; b <= v + r; b++) for (let a = (u - r) | 0; a <= u + r; a++) { const L = spots.get(b * 200 + a); if (L) for (const q of L) if (!q.hide && !q.cut && !q.fall && Math.hypot(q.u - u, q.v - v) < r) o.push(q); } return o; }
// the thing within reach that you face; the last one keeps its place unless another is clearly closer
function atHand() {
  let best = null, bd = 1e9; const try1 = (t, r, dull) => { const a = t.u - P.u, b = t.v - P.v, d = Math.hypot(a, b), e = d - r; if (e > (r ? .62 : REACH)) return; const q = e - (d > .05 ? .35 * (a * P.aim[0] + b * P.aim[1]) / d : .35) + (dull ? .7 : 0) - (t === P.at ? .10 : 0); if (q < bd) { bd = q; best = t; } };
  for (const o of near(P.u, P.v, 2.2)) try1(o, o.r, WHAT[o.k].no); for (const q of S.drop) if (!q.wait) try1(q, 0); return best;
}
const isDrop = t => !t.was, wordFor = t => { if (isDrop(t)) return { s: 'Take ' + many(t.k, t.n) + (t.n > 1 ? ' (' + t.n + ')' : ''), ok: fits(t.k) > 0 }; const w = WHAT[t.k]; if (w.no) return { s: w.no, ok: false, dull: true }; if (w.tool && !S.bag[w.tool]) return { s: w.name + '. Needs a ' + IT[w.tool].name + '.', ok: false }; const m = cost(w); return { s: w.do + (m >= 5 ? '   ' + m + ' min' : ''), ok: true }; };

// ---------- doing it
function float(k, n, u, v, z = 24) { floats.push({ k, s: (n > 0 ? '+' : '') + n, x: SX(u, v), y: FY(u, v) - hgt(u, v) - z, t: 0 }); }
function gain(k, n, u, v) { S.bag[k] = (S.bag[k] || 0) + n; float(k, n, u, v); }
function tooHeavy(k) { say('Too heavy. You carry ' + burden() + ' of ' + cap() + ' kg, and ' + (k === 'driftwood' || k === 'bamboo' ? 'this' : 'a ' + many(k, 1)) + ' weighs ' + IT[k].kg + ' kg.' + (S.bag.basket ? '' : ' A basket would help.'), 4); sound('no'); }
function use(t = P.at) {
  if (!t || P.act || P.hop || fade || menu || mode !== 'play') return false; P.path = null; P.goal = null; P.then = null; P.walk = 0; if (Math.hypot(t.u - P.u, t.v - P.v) > .05) look(t.u - P.u, t.v - P.v);
  if (isDrop(t)) { if (!fits(t.k)) return tooHeavy(t.k), false; P.act = { kind: 'kneel', t: 0, d: .45, min: 1, done() { const n = Math.min(t.n, fits(t.k)); if (n < 1 || !S.drop.includes(t)) return; t.n -= n; if (!t.n) S.drop.splice(S.drop.indexOf(t), 1); gain(t.k, n, t.u, t.v); sound('pick'); } }; return true; }
  const w = WHAT[t.k]; if (w.no) { say(w.no, 3); sound('no'); return false; } if (w.tool && !S.bag[w.tool]) { say('You need a ' + IT[w.tool].name + '. The bag shows how to make one.', 4); sound('no'); return false; }
  if (w.hits) { P.act = { kind: 'chop', t: 0, o: t, w }; return true; } if (!fits(w.i)) return tooHeavy(w.i), false;
  P.act = { kind: 'kneel', t: 0, d: w.n > 1 ? .8 : .5, min: cost(w), cut: !!w.tool, done() { S.got[t.id] = S.day; dress(t); const n = Math.min(w.n, fits(w.i)); gain(w.i, n, t.u, t.v); if (n < w.n) lay(w.i, w.n - n, t.u, t.v); sound(w.tool ? 'cut' : 'pick'); chips(5, SX(t.u, t.v), FY(t.u, t.v) - hgt(t.u, t.v) - 5, w.left ? ['gr0', 'gr3', 'pl2'] : /cobble|shells|driftwood/.test(w.i) ? ['rl3', 'rl4'] : ['wl2', 'lf3']); } }; return true;
}
function acting(dt) {
  const a = P.act; const b = a.t; a.t += dt; if (a.kind !== 'chop') { S.t += a.min * Math.min(dt, a.d - b) / a.d; if (a.kind === 'make' && Math.floor(a.t * 4) !== Math.floor(b * 4)) { sound(a.stone ? 'knap' : 'twist'); if (a.stone) chips(3, SX(P.u, P.v) + (P.face[1] === 'e' ? 5 : -5), FY(P.u, P.v) - P.z - 8, ['sk1', 'sk2', 'wh2']); } if (a.t >= a.d) { P.act = null; a.done(); save(); } return; }
  if (b < HIT && a.t >= HIT) strike(a.o, a.w); if (P.act && a.t >= SWING) a.t -= SWING;
}
function chips(n, x, y, c) { for (let i = 0; i < n; i++) parts.push({ x: x + rnd(-3, 3), y: y + rnd(-2, 2), vx: rnd(-34, 34), vy: rnd(-46, -14), g: 150, c: pick(c), t: 0, d: rnd(.25, .5), s: pick([1, 1, 2]) }); }
function strike(o, w) {
  S.t += cost(w) / w.hits; const h = S.hp[o.id] = (S.hp[o.id] || 0) + 1; o.shake = .22; busy.add(o); sound('chop'); const y = o.y - o.z, e = SX(P.u, P.v) < o.x ? -4 : 4; chips(5, o.x + e, y - 9, ['wl5', 'wl4', 'wl2']);
  for (let i = 0; i < 4; i++) parts.push({ x: o.x + rnd(-16, 16), y: y - o.f[5] * rnd(.5, .85), vx: rnd(-8, 8), vy: rnd(4, 16), g: 22, c: pick(['lf3', 'lf1', 'gr3', 'pl2']), t: 0, d: rnd(.6, 1.1), s: 1 }); if (h >= w.hits) fell(o, w);
}
// ---------- a tree comes down away from you, and its logs lie along the line it fell on
function fell(o, w) {
  P.act = null; delete S.hp[o.id]; S.got[o.id] = S.day; let dir = SX(P.u, P.v) <= o.x ? 1 : -1; const n = w.hits < 5 ? [w.n] : w.n > 5 ? [2, 2, 2] : [2, 2, 1], at = (d, i) => { const q = d * (i + 1.15) * 16 * 8 / 208; return [o.u + q, o.v + q]; }, good = d => n.filter((_, i) => { const q = clearSpot(...at(d, i), .5, .3); return q && !q.dim; }).length;
  if (good(-dir) > good(dir)) dir = -dir; n.forEach((k, i) => { let q = clearSpot(...at(dir, i), .8, .3); if (!q || q.dim) q = clearSpot(P.u, P.v, 3, .3) || q || [P.u, P.v]; lay(w.i, k, q[0], q[1], .62); }); o.fall = { t: 0, dir }; sound('fall'); save();
}
// would a pile here be hidden behind a bush, a trunk or bamboo? (a crown in front turns see-through when you come near)
function dimAt(u, v) {
  const x = R(SX(u, v)), y = FY(u, v), s = R(y - hgt(u, v)); let n = 0; const L = SO.filter(o => !o.hide && !o.fall && o.y > y && o.y < y + 130 && Math.abs(o.x - x) < 70);
  for (const [a, b] of [[-7, -3], [0, -5], [7, -3], [0, -1]]) if (L.some(o => { const [ax, ay, w, h, ox, oy] = o.f, i = x + a - o.x + ox, j = s + b - R(o.y - o.z) + oy; return i >= 0 && j >= (o.tree && o.k !== 'bamboo' ? oy - 16 : 0) && i < w && j < h && AT[(ay + j) * AW + ax + i] !== 255; })) n++; return n > 1;
}
// room for a thing to lie where you can get to it and see it: dry, level, no trunk against it, no wall or river in between
function clearSpot(u, v, r, wide = .12) {
  let dim = null; for (let q = 0; q <= r; q += .2) for (let a = 0; a < 6.28; a += q ? .7 : 9) { const x = u + Math.cos(a) * q, y = v + Math.sin(a) * q; if (test(x, y, hgt(x, y)) || solid(x, y, wide) || Math.hypot(x - P.u, y - P.v) < .5 || ground(x, y) === BAR || KIND[ground(x, y)] === 'pool' || S.drop.some(d => Math.hypot(d.u - x, d.v - y) < .6) || !direct(P.u, P.v, x, y) && route(P.u, P.v, x, y, 900).miss > .5) continue; if (!dimAt(x, y)) return [x, y]; dim = dim || Object.assign([x, y], { dim: true }); } return dim;
}
function lay(k, n, u, v, wait = 0) { const q = wait ? null : S.drop.find(d => d.k === k && !d.wait && Math.hypot(d.u - u, d.v - v) < .8); if (q) { q.n += n; return q; } const d = { k, n, u, v }; if (wait) d.wait = wait; S.drop.push(d); return d; }
function putDown(k, n) { // onto a pile of the same kind if there is one beside you, or in front of your feet
  n = Math.min(n, S.bag[k] || 0); if (n < 1 || ISTOOL[k]) return; const p = S.drop.filter(d => d.k === k && !d.wait && Math.hypot(d.u - P.u, d.v - P.v) < 1.6 && direct(P.u, P.v, d.u, d.v)).sort((a, b) => Math.hypot(a.u - P.u, a.v - P.v) - Math.hypot(b.u - P.u, b.v - P.v))[0], q = p ? [p.u, p.v] : clearSpot(P.u + P.aim[0] * .7, P.v + P.aim[1] * .7, 1.6); if (!q) { say('No room to put it here.', 2.5); sound('no'); return; }
  S.bag[k] -= n; if (!S.bag[k]) delete S.bag[k]; if (p) p.n += n; else lay(k, n, q[0], q[1]); sound('pick'); save();
}
const pileOf = q => q.k === 'shells' ? F[q.n > 1 ? 'shell2' : 'shell0'] : q.k === 'driftwood' ? F.drift0 : /log|bamboo/.test(q.k) ? F['d_' + q.k + Math.min(6, q.n)] : q.k === 'stick' || q.k === 'cobble' ? F[q.n > 2 ? 'd_' + q.k : q.k + (q.k === 'cobble' ? q.n - 1 : 0)] : F['d_' + q.k] || F['g_' + q.k];
function gatherStep(dt) {
  for (const q of S.drop) if (q.wait && (q.wait -= dt) <= 0) delete q.wait; for (const q of floats) { q.t += dt; q.y -= dt * 16; } floats = floats.filter(q => q.t < 1.3);
  for (const o of busy) { if (!o.shake && !o.fall) busy.delete(o); if (o.shake) o.shake = Math.max(0, o.shake - dt); if (o.fall && (o.fall.t += dt) > .7) { const d = o.fall.dir; for (let i = 0; i < 16; i++) parts.push({ x: o.x + d * rnd(6, o.was[0][3] * .8), y: o.y - o.z + rnd(-6, 4), vx: rnd(-20, 20), vy: rnd(-34, -6), g: 60, c: pick(['lf3', 'lf1', 'gr3', 'pl2', 'ta2']), t: 0, d: rnd(.4, .9), s: pick([1, 1, 2]) }); o.fall = null; dress(o); } }
  if (P.at && (isDrop(P.at) ? !S.drop.includes(P.at) : P.at.hide || P.at.cut || P.at.fall)) P.at = null; if (!P.act) P.at = P.hop ? null : atHand();
}

// ---------- making
const recipe = k => D.make.find(m => m.k === k), most = m => ISTOOL[m.k] && S.bag[m.k] || m.needs.some(k => !S.bag[k]) ? 0 : Math.min(ISTOOL[m.k] ? 1 : 99, ...Object.entries(m.use).map(([k, n]) => Math.floor((S.bag[k] || 0) / n)));
function make(m, n = 1) {
  n = Math.min(n, most(m)); if (n < 1) { sound('no'); return false; } menu = null; P.path = null; P.goal = null; P.walk = 0;
  P.act = { kind: 'make', t: 0, d: clamp(.8 + m.min * n * .035, 1, 3), min: m.min * n, stone: /blade|axehead/.test(m.k), done() { n = Math.min(n, most(m)); if (n < 1) return; for (const k in m.use) if (!(S.bag[k] -= m.use[k] * n)) delete S.bag[k]; gain(m.k, n, P.u, P.v); sound('found'); if (!S.did[m.k]) { S.did[m.k] = S.day; say(m.opens, 5); } } }; return true;
}

// ---------- the bag and the workbench: one panel with two pages
function openBag(kind = 'bag') { if (mode !== 'play' || fade || P.act || P.hop) return; menu = { kind, sel: kind === 'make' ? openBag.last || 0 : 0, hit: [] }; K.clear(); fast = false; sound('open'); }
const bagList = () => Object.keys(IT).filter(k => S.bag[k]);
function button(s, x, y, on, fn) { const w = width(s) + 14; nine(on ? 'ui_slot_on' : 'ui_slot', x, y, w, 17, 5); text(s, x + 7, y + 5, on ? 'ln1' : 'ta0'); if (on) menu.hit.push([x, y, w, 17, fn]); return w + 4; }
function drawBag() {
  const W = Math.min(VW - 6, 268), H = 214, x = (VW - W) >> 1, y = (VH - H) >> 1, bag = menu.kind === 'bag'; menu.box = [x, y, W, H]; menu.hit = []; nine('ui_panel', x, y, W, H, 10); let a = x + 13;
  for (const [k, s] of [['bag', 'Bag'], ['make', 'Make']]) { const w = width(s) + 14, on = menu.kind === k; nine(on ? 'ui_slot_on' : 'ui_slot', a, y + 11, w, 17, 5); text(s, a + 7, y + 16, on ? 'ln1' : 'ta0'); if (!on) menu.hit.push([a, y + 11, w, 17, () => openBag(k)]); a += w + 3; }
  const load = burden() + ' of ' + cap() + ' kg'; text(load, x + W - 30 - width(load), y + 16, burden() > cap() - 1 ? 'rp0' : 'ta0'); text('×', x + W - 20, y + 16, 'rp0'); rect('wh0', x + 13, y + 31, W - 26, 1); (bag ? drawThings : drawMake)(x + 14, y + 37, W - 28, H - 48);
}
function drawThings(x, y, w, h) {
  const L = bagList(), n = Math.floor(w / 24); menu.cols = n; if (!L.length) { lines('Your hands are empty. Look for stones on the beach, sticks under the trees and tall nettles by the river.', w).forEach((l, i) => text(l, x, y + i * 11, 'ln2')); return; } menu.sel = clamp(menu.sel, 0, L.length - 1);
  L.forEach((k, i) => { const a = x + i % n * 24, b = y + Math.floor(i / n) * 24; nine(i === menu.sel ? 'ui_slot_on' : 'ui_slot', a, b, 22, 22, 5); icon(k, a + 11, b + 11); if (S.bag[k] > 1) rim(String(S.bag[k]), a + 20 - width(S.bag[k]), b + 13, 'wh3', 'ln0'); menu.hit.push([a, b, 22, 22, () => { menu.sel = i; sound('open'); }]); });
  const k = L[menu.sel], q = IT[k], b = y + 80; rect('wh0', x, b - 7, w, 1); text(up1(q.name), x, b, 'rp0'); const s = ISTOOL[k] ? 'always with you' : S.bag[k] + ' × ' + q.kg + ' kg'; text(s, x + w - width(s), b, 'ta0'); lines(q.text, w).forEach((l, i) => text(l, x, b + 13 + i * 11, 'ln2'));
  if (!ISTOOL[k]) { const c = button('Put down one', x, y + h - 19, true, () => putDown(k, 1)); if (S.bag[k] > 1) button('Put down all', x + c, y + h - 19, true, () => putDown(k, 999)); }
}
function drawMake(x, y, w, h) {
  menu.sel = openBag.last = clamp(menu.sel, 0, D.make.length - 1); D.make.forEach((m, i) => { const a = x + i * 24, on = i === menu.sel, ok = most(m) > 0, has = ISTOOL[m.k] && S.bag[m.k]; nine(on ? 'ui_slot_on' : 'ui_slot', a, y, 22, 22, 5); icon(m.k, a + 11, y + 11); if (ok) { rect('ln0', a + 15, y - 1, 7, 7); rect('gr4', a + 16, y, 5, 5); } else if (has) for (const [i, j] of [[0, 2], [1, 3], [2, 4], [3, 3], [4, 2], [5, 1], [6, 0]]) { rect('ln0', a + 13 + i, y + 12 + j, 2, 3); rect('gr4', a + 13 + i, y + 12 + j, 1, 2); }; menu.hit.push([a, y, 22, 22, () => { menu.sel = i; sound('open'); }]); });
  const m = D.make[menu.sel], q = IT[m.k], has = ISTOOL[m.k] && S.bag[m.k], can = most(m); let b = y + 30; text(up1(q.name), x, b, 'rp0'); const t = m.min + ' min of work'; text(t, x + w - width(t), b, 'ta0'); b += 13; lines(q.text, w).forEach(l => { text(l, x, b, 'ln2'); b += 11; }); b += 4;
  if (has) text('You have one. A second would not help you.', x, b, 'ta0'); else {
    for (const [k, n] of [...Object.entries(m.use), ...m.needs.map(k => [k, 0])]) { const own = S.bag[k] || 0, ok = own >= Math.max(1, n); icon(k, x + 7, b + 5); text(n ? n + ' ' + many(k, n) : 'A ' + IT[k].name + ' to cut with', x + 18, b + 1, 'ln2'); const s = n ? 'you have ' + own : ok ? 'you have one' : 'not yet'; text(s, x + w - width(s), b + 1, ok ? 'pl0' : 'rp0'); b += 14; }
    const miss = Object.keys(m.use).find(k => (S.bag[k] || 0) < m.use[k]) || m.needs.find(k => !S.bag[k]); if (miss) lines(up1(IT[miss].name) + ': ' + (IT[miss].where || 'Make it here.').replace(/^./, c => c.toLowerCase()), w).slice(0, 2).forEach((l, i) => text(l, x, y + h - 21 + i * 11, 'ta0')); else { const c = button(ISTOOL[m.k] || can === 1 ? 'Make it' : 'Make one', x, y + h - 19, true, () => make(m)); if (can > 1) button('Make ' + can, x + c, y + h - 19, true, () => make(m, can)); }
  }
}
function bagKey(k) {
  const bag = menu.kind === 'bag', n = bag ? bagList().length : D.make.length, c = bag ? menu.cols || 1 : 1, d = { arrowleft: -1, a: -1, arrowright: 1, d: 1, arrowup: -c, w: -c, arrowdown: c, s: c }[k]; if (d) { if (menu.sel + d >= 0 && menu.sel + d < n) { menu.sel += d; sound('open'); } return; }
  if (k === 'tab' || k === (bag ? 'c' : 'b')) return openBag(bag ? 'make' : 'bag'); if (!['enter', ' ', 'e'].includes(k)) return; if (!bag) return void make(D.make[menu.sel]); const q = bagList()[menu.sel]; if (q) putDown(q, 1);
}

// ---------- seeing it
function tumble(f, x, flat, z, a) { // a falling tree, turned about its foot without mixing any colours
  const [ax, ay, w, h, ox, oy] = f, c = Math.cos(a), s = Math.sin(a), X0 = x - cam.x, Y0 = R(flat - z) - 5 - cam.y, r = h + 6, lim = Math.floor(flat + 14) - cam.y; for (let py = Math.max(0, Y0 - r); py < Math.min(VH, Y0 + 24); py++) for (let px = Math.max(0, X0 - r); px < Math.min(VW, X0 + r); px++) { const dx = px - X0, dy = py - Y0, i = Math.floor(dx * c + dy * s + ox + .5), j = Math.floor(-dx * s + dy * c + oy - 4.5); if (i < 0 || j < 0 || i >= w || j >= h) continue; const q = AT[(ay + j) * AW + ax + i], o = py * VW + px; if (q !== 255 && HM[(py + cam.y) * GW + px + cam.x] <= lim - py) { B[o] = q; OWN[o] = 0; } }
}
function halo(f, x, y0, c) { const [ax, ay, w, h, ox, oy] = f, X0 = x - ox - cam.x, Y0 = R(y0) - oy - cam.y, on = (i, j) => i >= 0 && j >= 0 && i < w && j < h && AT[(ay + j) * AW + ax + i] !== 255; for (let j = -1; j <= h; j++) for (let i = -1; i <= w; i++) if (!on(i, j) && (on(i - 1, j) || on(i + 1, j) || on(i, j - 1) || on(i, j + 1))) { const px = X0 + i, py = Y0 + j; if (px >= 0 && py >= 0 && px < VW && py < VH && !OWN[py * VW + px]) B[py * VW + px] = c; } }
const shownAt = t => isDrop(t) ? { f: pileOf(t), x: R(SX(t.u, t.v)), y: FY(t.u, t.v) - hgt(t.u, t.v) } : { f: t.f, x: t.x, y: t.y - t.z };
function gatherDrops(S2, cx, cy) { for (const q of S.drop) { if (q.wait) continue; const x = R(SX(q.u, q.v)), y = FY(q.u, q.v), z = hgt(q.u, q.v); if (x < cx - 40 || x > cx + VW + 40 || y - z < cy - 40 || y - z > cy + VH + 40) continue; shade(F.sh_om, x + 2, y, z); S2.push({ y, x, z, f: pileOf(q), top: 2 }); } }
function gatherOver() { // the thing you would use, and the one under the mouse, get a light edge
  if (mode !== 'play' || menu) return; for (const t of new Set([P.act ? null : P.at, hover])) if (t && !t.r && !t.wait && !t.hide) { const q = shownAt(t); halo(q.f, q.x, q.y, C.wh3); }
}
function drawLabel() {
  for (const q of floats) { const x = R(q.x) - cam.x, y = R(q.y) - cam.y; icon(q.k, x - 7, y); rim(q.s, x + 2, y - 4, 'wh3', 'ln0'); } if (menu || fade) return;
  if (P.act) { const a = P.act, k = a.kind === 'chop' ? ((S.hp[a.o.id] || 0) + Math.min(1, a.t / HIT) * .5) / a.w.hits : a.t / a.d, x = R(SX(P.u, P.v)) - cam.x - 14, y = R(FY(P.u, P.v) - P.z) - cam.y - 42; if (a.kind === 'chop' || a.d > .7) { rect('ln0', x - 1, y - 1, 30, 6); rect('ws0', x, y, 28, 4); rect('or5', x, y, R(28 * clamp(k, 0, 1)), 3); rect('or3', x, y + 3, R(28 * clamp(k, 0, 1)), 1); } return; }
  const t = hover || P.at; if (!t || P.path && !hover) return; const w = wordFor(t); if (w.dull || !w.ok && !hover && P.walk) return; const q = shownAt(t), key = t === P.at && !touch ? 13 : 0, W = width(w.s) + 14 + key, x = clamp(R(q.x) - cam.x - (W >> 1), 3, VW - W - 3), head = R(FY(P.u, P.v) - P.z) - cam.y - 51, above = R(q.y) - cam.y - Math.min(q.f[5], 40) - 25, face = Math.abs(R(SX(P.u, P.v)) - cam.x - x - (W >> 1)) < (W >> 1) + 9 && above > head && above < head + 52, y = clamp(face ? head : above, 42, VH - 60); nine('ui_plate', x, y, W, 19, 6); if (key) { rect(w.ok ? 'or5' : 'wl2', x + 6, y + 4, 9, 11); rect(w.ok ? 'or3' : 'wl0', x + 6, y + 14, 9, 1); text('E', x + 8, y + 6, 'ln0'); } text(w.s, x + 7 + key, y + 6, w.ok ? 'wh2' : 'wl5'); if (t === P.at) hot.push({ x, y, w: W, h: 19, fn: () => use(t) });
}
// ---------- the mouse: a small thing anywhere on it, a tree only at its trunk, so a click into a wood still means "walk there"
function under(x, y) { let b = null, by = -1e9; const gx = x + cam.x, gy = y + cam.y, [u, v] = UV(gx, gy + 14); const try1 = t => { const q = shownAt(t), f = q.f, trunk = t.r > 0; if (trunk ? Math.abs(gx - q.x) > 9 || gy > q.y + 3 || gy < q.y - 17 : gx < q.x - f[4] - 3 || gx > q.x - f[4] + f[2] + 3 || gy < q.y - f[5] - 3 || gy > q.y - f[5] + f[3] + 3) return; if (q.y > by) { by = q.y; b = t; } }; const z = P.z; for (const o of near(u + z / 17, v + z / 17, 7)) if (!WHAT[o.k].no) try1(o); for (const q of S.drop) if (!q.wait) try1(q); return b; }
const acrossWater = t => { for (let i = 1; i < 12; i++) if (wet(ground(P.u + (t.u - P.u) * i / 12, P.v + (t.v - P.v) * i / 12))) return true; return false; };
// where you stand to use it: beside a trunk, and in front of a bush, so that you are not hidden behind it
function standFor(t) {
  if (t.r) { const n = P.u - t.u, m = P.v - t.v, d = Math.hypot(n, m) || 1, k = t.r + .34; return freeSpot(t.u + n / d * k, t.v + m / d * k); } const k = t.k === 'nettle' || t.k === 'osier' ? .52 : .34; let b = null, bd = 1e9;
  for (const [x, y] of [[-.71, .71], [-1, .1], [-.1, 1], [-.9, .45], [-.45, .9]]) { const u = t.u + x * k, v = t.v + y * k, d = Math.hypot(u - P.u, v - P.v); if (d < bd && !test(u, v, hgt(t.u, t.v)) && direct(t.u, t.v, u, v)) { bd = d; b = [u, v]; } } return b || [t.u, t.v];
}
function goUse(t) { if (t === P.at) return use(t); const g = standFor(t), r = route(P.u, P.v, ...g, 26000); P.act = null; P.goal = null; P.skip = P.stuck = P.again = 0; P.path = r.path.slice(1); const end = P.path.length ? P.path[P.path.length - 1] : [P.u, P.v]; if (direct(...end, ...g)) P.path.push(g); P.then = () => { P.at = t; if (Math.hypot(t.u - P.u, t.v - P.v) - (t.r || 0) < REACH + .2) use(t); else say(acrossWater(t) ? 'The water is in between.' : 'You cannot get to it from here.', 2.5); }; if (!P.path.length) { const f = P.then; P.path = P.then = null; f(); } return true; }
