// ---------- the beginner's help: dragging a log, six quick slots, buttons that name their key, and the first goals with a marker
// ---------- one log, pole or beam on a cord behind you, whatever is in your bag. It is a pile that follows you, so building and making count it like any other
const TOWED = /_log$|^driftwood$|^beam$/, towOf = () => S.drop.find(q => q.tow), canTow = k => TOWED.test(k) && !towOf() && !S.lead && !P.room, towLen = k => k === 'beam' ? 1.65 : k === 'driftwood' ? 1.6 : 1.4;
function towIt(t) { // from a pile, or a pole as the sea left it
  const k = isDrop(t) ? t.k : WHAT[t.k].i; P.act = { kind: 'kneel', t: 0, d: .6, min: 2, done() {
    if (!canTow(k)) return; let age = 0; if (isDrop(t)) { if (!S.drop.includes(t)) return; age = t.age; t.n = round2(t.n - 1); if (t.n <= 0) S.drop.splice(S.drop.indexOf(t), 1); } else { S.got[t.id] = S.day; dress(t); }
    const q = { k, n: 1, u: t.u, v: t.v, tow: 1 }; if (age) q.age = age; S.drop.push(q); sound('pick'); if (!S.did.tow) { S.did.tow = S.day; say('You drag it behind you. Bring it where you build, it counts there.', 5); } save(); } }; return true;
}
function dropTow(quiet) { // onto a pile of the same kind, if one is beside it
  const q = towOf(); if (!q) return false; delete q.tow; delete q.way; const p = S.drop.find(d => d !== q && d.k === q.k && !d.wait && !(d.ready > now()) && Math.hypot(d.u - q.u, d.v - q.v) < 1.6); if (p) { p.n = round2(p.n + q.n); S.drop.splice(S.drop.indexOf(q), 1); } if (!quiet) sound('pick'); save(); return true;
}
function towStep() {
  const q = towOf(); if (!q) return; if (P.room) { [q.u, q.v] = doorOut(P.room); dropTow(true); say('The ' + IT[q.k].name + ' stays at the door.', 3); return; } const a = P.u - q.u, b = P.v - q.v, d = Math.hypot(a, b), L = towLen(q.k); if (d > 5) return void dropTow(true); if (d > L) { q.u += a * (1 - L / d); q.v += b * (1 - L / d); }
  if (d > .3) { const g = (Math.atan2(8 * (a - b), 14 * a + 12 * b) * 180 / Math.PI + 360) % 180; q.way = g < 14 || g > 166 ? 1 : g < 62 ? 0 : g > 118 ? 2 : 3; }
}
const towLook = q => F['tow_' + q.k + (q.way || 0)];
function towLine() { // the cord from your hand to the near end of the log
  const q = towOf(); if (!q || P.in || mode !== 'play') return; const a = P.u - q.u, b = P.v - q.v, d = Math.hypot(a, b) || 1, e = (towLen(q.k) - .75) / d, x0 = SX(P.u, P.v), y0 = FY(P.u, P.v) - P.z - 10, x1 = SX(q.u + a * e, q.v + b * e), y1 = FY(q.u + a * e, q.v + b * e) - hgt(q.u, q.v) - 4, n = Math.ceil(Math.max(Math.abs(x1 - x0), Math.abs(y1 - y0), 1)); if (n > 90) return;
  for (let i = 0; i <= n; i++) { const t = i / n; dot(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, i % 4 < 2 ? C.wh2 : C.ta2); }
}

// ---------- quick slots. What a slot does depends on where you stand: seed goes into the bed, wood on the fire, food into you
const QUICK = 6, quickable = k => !!IT[k] && !ISTOOL[k] && k !== 'duck' && !PARTS.includes(k) && !(BUILD[k] && (BUILD[k].joins || BUILD[k].slot)); let flash = null, carry = null;
// in a low window there is no room under the bag: the slots stand at its side while it is open
const slotsAside = () => VH < 257 && VW >= 326 && !!menu && /^(bag|make)$/.test(menu.kind), quickBox = i => slotsAside() ? [VW - 25, Math.min(55, VH - QUICK * 27 - 2) + 4 + i * 27] : [((VW - QUICK * 24 + 2) >> 1) + i * 24, VH - 26], quickAt = (x, y) => { const L = slotsAside(); for (let i = 0; i < QUICK; i++) { const [a, b] = quickBox(i); if (x >= a - 1 && x < a + 23 && y >= b - 4 && y < (L ? b + 23 : VH)) return i; } return -1; };
function setQuick(i, k) {
  if (!k) return; if (!quickable(k)) { menu.tip = ISTOOL[k] ? 'Tools work by themselves. No slot needed.' : 'That does not go in a slot.'; sound('no'); return; } S.noq = S.noq || {};
  if (S.quick[i] === k) { S.quick[i] = null; S.noq[k] = 1; menu.tip = 'Slot ' + (i + 1) + ' is empty.'; } else { const j = S.quick.indexOf(k); if (j >= 0) S.quick[j] = S.quick[i]; S.quick[i] = k; delete S.noq[k]; menu.tip = up1(IT[k].name) + ' is in slot ' + (i + 1) + '.'; } sound('pick'); save();
}
function autoQuick(k) { if (!H.eat[k] || S.quick.includes(k) || S.noq && S.noq[k]) return; const i = S.quick.indexOf(null); if (i >= 0) S.quick[i] = k; }
function quickUse(i) {
  if (mode !== 'play' || menu || fade || P.hop) return false; const k = S.quick[i]; flash = { i, t: clock }; if (!k) { openBag(); if (menu) menu.tip = 'Pick something, then a slot.'; return false; } const no = s => { say(s, 3); sound('no'); return false; }; if (P.act) return false; if (P.place) { if (!BUILD[k]) return false; P.place = null; } P.path = null; P.goal = null; P.then = null;
  const b = P.at && P.at.has && !P.at.site ? P.at : null; if (b && b.k === 'bed' && CROP[k] && !b.crop && !b.dead && S.sack[k]) return ripeIn(k) ? sowIt(b, k) : no('It will not ripen in this weather.');
  if (b && BUILD[b.k].burns && H.wood[k]) { const r = BUILD[b.k].menu(b).rows.find(r => r.icon === k && r.text.startsWith('Put on')); if (r && r.ok) { r.fn(); return true; } return no(count(k) < 1 ? 'No ' + many(k, 2) + ' left.' : 'The fire is full.'); }
  const e = H.eat[k]; if (e) { if (count(k) <= 0) return no('No ' + many(k, 2) + ' left.'); if (e[0] ? S.need.food >= 97 : S.need.water >= 97) return no(e[0] ? 'You are full.' : 'You are not thirsty.'); return eatHere(k); }
  if (BUILD[k]) { const m = recipe(k); if (!m) return false; if (most(m) || BUILD[k].big) { startPlace(m); return true; } return no(up1(IT[k].name) + ' ' + needText(m) + '.'); }
  if (!(S.bag[k] > 0)) return no(CROP[k] && S.sack[k] ? 'Stand at an empty bed to sow it.' : 'No ' + many(k, 2) + ' in your bag.'); putDown(k, 1); return true;
}
const quickCount = k => BUILD[k] ? (recipe(k) ? BUILD[k].big ? 1 : most(recipe(k)) : 0) : H.eat[k] ? count(k) : (S.bag[k] || 0) || (CROP[k] ? S.sack[k] || 0 : 0);
function drawQuick() {
  for (let i = 0; i < QUICK; i++) {
    const [x, y] = quickBox(i), k = S.quick[i], n = k ? quickCount(k) : 0, on = flash && flash.i === i && clock - flash.t < .22 || menu && /bag|make/.test(menu.kind) && Math.floor(clock * 2.5) % 2; nine(on ? 'ui_slot_on' : 'ui_slot', x, y, 22, 22, 5);
    if (k) { icon(k, x + 11, y + 11); if (!(n > 0)) for (let b = 0; b < 14; b++) for (let a = b % 2; a < 14; a += 2) rect(on ? 'wh2' : 'wh0', x + 4 + a, y + 4 + b, 1, 1); if (n > 1 && !BUILD[k]) rim(fine(R(n * 10) / 10), x + 20 - width(fine(R(n * 10) / 10)), y + 13, 'wh3', 'ln0'); }
    if (!touch) { rect('ln0', x + 7, y - 5, 9, 10); rect('or5', x + 8, y - 4, 7, 8); rect('or3', x + 8, y + 3, 7, 1); text(String(i + 1), x + 10, y - 4, 'ln0'); } hot.push({ x: x - 1, y: y - 4, w: 24, h: 26, fn: () => quickUse(i) }); if (!menu || /bag|make/.test(menu.kind)) nameOn(k ? title(k) + (n > 0 ? '' : ': none left') : 'Empty. Fill it from your bag', x - 1, y - 5, 24, 27);
  }
}
// the bag is open: what you picked goes into the slot you tap, or press its number, or drag it there
const picked = () => menu.kind === 'bag' ? bagList()[menu.sel] : (pageOf(menu.page)[menu.sel] || {}).k;
function drawTip() { const q = toasts[0], s = q && clock - q.t >= menu.born && width(q.text) < VW - 8 ? q.text : menu.tip || (touch ? 'Tap a slot to keep it there' : '1 to 6: keep it in a slot'); if (!slotsAside() || VH > 229) { const w = width(s), a = (VW - w) >> 1, b = slotsAside() ? VH - 12 : VH - 42; rect('ln0', a - 5, b - 1, w + 10, 9); rect('ln0', a - 4, b - 2, w + 8, 11); text(s, a, b, 'wh2'); } if (carry && Math.hypot(mouse.x - carry.x, mouse.y - carry.y) > 4) icon(carry.k, mouse.x, mouse.y); }

// ---------- the buttons at the top right. Each shows its key; on a phone they only have their name
const BTNS = [['Bag', 'B', () => openBag()], ['Make', 'C', () => openBag('make')], ['Body', 'V', () => openBody()], ['Map', 'M', () => openMap()], ['Menu', 'H', () => openHelp()], ['eye', '', () => { showAll = showAll ? 0 : clock + 5; }]]; let btnEnd = 27;
function drawButtons() {
  const wide = VW >= 430, small = VW < 270 && !touch, w = ([s, k]) => s === 'eye' ? touch ? 27 : 20 : width(s) + (touch || small && s === 'Menu' ? 16 : 23), rows = wide ? [BTNS] : [[BTNS[0], BTNS[1], BTNS[4]], [BTNS[2], BTNS[3], BTNS[5]]]; const th = touch ? 26 : 20; btnEnd = 4 + rows.length * (th + 3);
  rows.forEach((L, j) => { let x = VW - 1 - L.reduce((a, b) => a + w(b) + 3, 0); const y = 4 + j * (th + 3), my = y + (th >> 1); for (const b of L) { const [s, k, fn] = b, W = w(b), eye = s === 'eye', cap1 = k && !touch && !(small && s === 'Menu'), on = mouse.on && !touch && !menu && mouse.x >= x && mouse.x < x + W && mouse.y >= y && mouse.y < y + th; nine(on || eye && showAll ? 'ui_slot_on' : 'ui_btn', x, y, W, th, 5); if (cap1) keyCap(k, x + 5, y + 4); if (eye) { icon('eye', x + (W >> 1), my); if (!menu) nameOn('Hold Tab: all you can use', x, y, W, 20); } else text(s, cap1 ? x + 17 : x + ((W - width(s)) >> 1), my - 4, 'ln2'); hot.push({ x, y, w: W, h: th, fn }); if (s === 'Bag') { const q = clamp(burden() / cap(), 0, 1); rect('wl2', x + 5, y + th - 4, W - 10, 1); rect(q > .95 ? 'rp1' : 'pl0', x + 5, y + th - 4, R((W - 10) * q), 1); } x += W + 3; } });
}
function drawTow() { // what you drag, and how to let go of it
  if (P.place) return PH() + 4;
  const q = towOf(); if (!q || P.place || menu) return 0; const s = 'Let go of the ' + IT[q.k].name, c = touch ? 0 : 13, W = width(s) + 14 + c, x = (VW - W) >> 1, y = VH - 52; nine('ui_plate', x, y, W, 19, 6); if (c) { rect('or5', x + 6, y + 4, 9, 11); rect('or3', x + 6, y + 14, 9, 1); text('G', x + 8, y + 6, 'ln0'); } text(s, x + 7 + c, y + 6, 'wh2'); hot.push({ x, y, w: W, h: 19, fn: () => dropTow() }); return 21;
}

// ---------- the first goals, from an empty beach to a night in your own hut. The game works out the next step from the recipes and from what you have
const FIRST = [['blade', 'Make a stone knife', 1], ['stone_axe', 'Make a stone axe', 1], ['drink', 'Drink some water'], ['campfire', 'Build a campfire', 1], ['lit', 'Light the fire'], ['ate', 'Eat something'], ['basket', 'Make a basket', 1], ['spear', 'Make a fish spear', 1], ['fished', 'Spear fish at low water'], ['roasted', 'Roast your fish'], ['hut', 'Build a hut', 1], ['supper', 'Eat before you sleep'], ['slept', 'Sleep in your hut']];
// ---------- the second part: food that comes back every day. A goal that has to wait for the sea or the night steps aside until its time
const PLENTY = [['fish_trap', 'Set a fish trap', 1], ['trapfish', 'Empty your fish trap'], ['trap2', 'Set a second fish trap'], ['bottle', 'Make a bamboo bottle', 1], ['stone_hoe', 'Make a stone hoe', 1], ['bed', 'Dig a garden bed', 1], ['sown', 'Sow the bed'], ['watered', 'Water the bed']], GOALS = [...FIRST, ...PLENTY];
const HUNGRY = ['meal', 'You are hungry'], THIRSTY = ['sip', 'You are thirsty'], COLD = ['cold', 'You are cold'], WEARY = ['bedtime', 'You are tired'], DUSK = ['cold', 'Warm up before you sleep'], STOCK = ['stock', 'Cook ahead. Rain puts fires out'], FROST = ['frost', 'Cold night. Lay on wood first'], CAPE = ['straw_cape', 'Winter. Make a straw cape', 1], FISHES = 4, trapsOut = () => S.built.filter(b => b.k === 'fish_trap' && !b.site), fireOut = () => S.built.find(b => b.k === 'campfire' && !b.site), openPool = () => { for (const L of spots.values()) for (const o of L) if (o.k === 'pool' && open1(o)) return true; return false; }, bedsOut = () => S.built.filter(b => b.k === 'bed' && !b.dead);
const daylight = () => S.t > 300 && S.t < 1230, sowable = () => Object.keys(CROP).filter(k => S.sack[k] > 0 && ripeIn(k)).sort((a, b) => ripeIn(a) - ripeIn(b))[0];
const WHEN = { roasted: () => count('fish') >= 1 && !raining(), fished: () => !!S.bag.spear && lowNow && daylight() && openPool(), supper: () => !!foodStep(), trapfish: () => trapsOut().some(b => trapped(b) >= 1), bed: () => !!sowable(), sown: () => !!sowable() && bedsOut().some(b => !b.crop), watered: () => bedsOut().some(b => b.crop && stageOf(b) < 3) };
const NIGHT = ['bedtime', 'It is late'], hutOut = () => S.built.find(b => b.k === 'hut' && !b.site), GOTIT = { roasted: () => S.did.roast_fish && count('fish') < 1, spear: () => S.bag.spear, fished: () => (S.speared || 0) >= FISHES, fish_trap: () => trapsOut().length, supper: () => S.need.food >= 60, trap2: () => trapsOut().length > 1, bottle: () => S.bag.bottle || S.bag.pot, stone_hoe: () => S.bag.stone_hoe, bed: () => bedsOut().length, sown: () => bedsOut().some(b => b.crop), watered: () => bedsOut().some(b => b.crop && b.w >= CROP[b.crop].litres) };
const DOES = { cobble: 'Pick up cobbles', stick: 'Pick up sticks', driftwood: 'Bring driftwood', ramie: 'Pull nettles', reeds: 'Cut reeds', bamboo: 'Chop bamboo', fish: 'Spear fish', willow: 'Cut willow rods', shellfish: 'Dig up clams', onion: 'Dig up wild onions', vine: 'Cut vines' }, ONE = { cobble: 'Pick up a cobble', stick: 'Pick up a stick', onion: 'Dig up a wild onion' };
let goal = null, goalT = 0, goalWas = null, cheer = null, aimAt = null;
let hungry = false, chilly = false, dusk = false; const learning = () => !S.tips || S.tips === 2 && S.day <= 21, isNight = () => S.t > 1230 || S.t < 270, readyFood = () => Object.keys(H.eat).filter(eatable).reduce((a, k) => a + count(k) * H.eat[k][0], 0), easyWarm = () => { const f = fireOut(); return dusk && f && (f.lit || !raining() && woodHere() + f.fuel >= 2 && edgeOf(f) < 9) && warmStep(); }, caught = () => (rawFood() || fits('fish') >= 1 && trapsOut().some(b => trapped(b) >= 1)) && !(raining() && !(fireOut() && fireOut().lit)), goalOf = () => {
  if (S.tips === 1) return null; const n = S.need; if (!hungry && n.food < (!learning() && readyFood() > 15 ? 30 : isNight() && Object.keys(H.eat).some(eatable) ? 58 : 42)) hungry = true; if (!dusk && n.warm < 60) dusk = true; if (dusk && n.warm >= 80) dusk = false; if (hungry && n.food >= (learning() ? 65 : 45)) hungry = false; if (!chilly && n.warm < 30) chilly = true; if (chilly && n.warm >= 55) chilly = false; if (S.did.campfire || S.tips || n.food < 15) { if (n.rest < (isNight() ? 35 : 20) && n.food >= 25 && n.water >= 25 && hutOut()) return n.warm < 40 && easyWarm() ? DUSK : nightStep() ? FROST : WEARY; if (chilly && n.food >= 15 && n.water >= 15) { if (n.food < 65 && readyFood() < 15 && caught() && foodStep()) return HUNGRY; if (warmStep()) return COLD; } if (n.water < 30 && n.water <= n.food) return THIRSTY; if (hungry && foodStep()) return HUNGRY; if (n.water < 30) return THIRSTY; }
  if (S.did.slept && (isNight() || S.t > 1080) && n.rest < 60 && nightStep()) return FROST;
  if (!S.tips && S.did.slept && isNight() && n.rest < 75 && hutOut()) return easyWarm() ? DUSK : NIGHT; if (!S.tips && S.did.slept && dusk && S.t > 1080 && !isNight() && hutOut() && warmStep()) return DUSK;
  if (learning() && S.did.slept && S.did.fish_trap && daylight() && readyFood() < 36 && caught()) return STOCK; if (S.tips && S.day > 20 && S.bag.blade && !S.bag.straw_cape && warmth(S.day, 0) < 8 && daylight() && S.t < 960 && n.warm >= 40 && n.food >= 40 && hutOut()) return CAPE;
  return S.tips ? null : GOALS.find(([k]) => !S.did[k] && (!WHEN[k] || WHEN[k]())) || null; }, FROM = {}; for (const k in WHAT) if (WHAT[k].i && !WHAT[k].no && !WHAT[k].land) (FROM[WHAT[k].i] = FROM[WHAT[k].i] || []).push(k);
function guideBegin() {
  const q = Array.isArray(S.quick) ? S.quick : []; S.quick = Array.from({ length: QUICK }, (_, i) => q[i] && quickable(q[i]) ? q[i] : null); S.noq = S.noq || {}; let one = false; for (const d of S.drop) if (d.tow) { if (one || !TOWED.test(d.k)) delete d.tow; one = true; } goal = goalWas = cheer = aimAt = carry = flash = null; goalT = 0;
  foodAt = null; hungry = chilly = dusk = false; const skip = (L, no = []) => { for (const [k] of L) if (!no.includes(k)) S.did[k] = S.did[k] || 1; }; if (S.did.roast_fish) S.did.fished = S.did.roasted = S.did.trapfish = S.did.roast_fish; for (const k of ['spear', 'fish_trap', 'trap2', 'bottle', 'stone_hoe', 'bed', 'sown']) if (!S.did[k] && GOTIT[k]()) S.did[k] = S.day;
  // who knows how to live here is left alone. Everyone else still gets the part about food, also in an old game
  if (S.day > 30 || S.did.kiln || S.did.reap_radish || S.did.stone_hoe && S.did.fish_trap) { skip(GOALS); S.tips = S.tips || 2; } else if (S.did.hut || S.day > 6) { skip(FIRST, ['spear', 'fished']); if (S.tips === 2 && PLENTY.some(([k]) => !S.did[k])) S.tips = 0; } else { if (S.built.some(b => b.lit) || S.did.spear || S.did.roast_clams || S.did.roast_fish) S.did.lit = S.did.lit || 1; if (S.day > 1) S.did.ate = S.did.ate || 1; }
}
// what is still missing for a recipe: get = things to gather, mk = things to make, the first one first
function bill(use, stock = {}, out = { get: {}, mk: [] }) {
  for (const [k, n] of Object.entries(use)) { if (!(k in stock)) stock[k] = count(k); const have = Math.min(stock[k], n), lack = round2(n - have); stock[k] -= have; if (lack <= 0) continue; const m = FROM[k] ? null : D.make.find(m => m.k === k && !m.at && m.page); if (!m) { out.get[k] = (out.get[k] || 0) + lack; continue; } const t = Math.ceil(lack / m.n - 1e-6); bill(Object.fromEntries(Object.entries(m.use).map(([q, x]) => [q, x * t])), stock, out); const old = out.mk.find(q => q[0] === m); if (old) old[1] += t; else out.mk.push([m, t]); }
  return out;
}
const open1 = o => { const w = WHAT[o.k]; return !o.hide && !o.cut && !o.fall && !S.dug[o.id] && !(w.tool && !S.bag[axeOf(w)]) && !(w.low && !lowNow); };
// the nearest place to get one of these things, by the way you would walk: what looks near may lie across the river. It stays the same until you have been there
function sourceOf(ks) {
  const far = t => Math.hypot(t.u - P.u, t.v - P.v), good = q => q && ks.includes(q.k) && (isDrop(q.t) ? S.drop.includes(q.t) && !q.t.tow : open1(q.t)); if (good(aimAt) && clock - aimAt.at < 4) return aimAt; const hand = inHand(), L = [];
  for (const k of ks) { for (const q of S.drop) if (q.k === k && !q.tow && !q.wait && !(q.ready > now()) && !hand(q)) L.push({ k, t: q }); const kinds = FROM[k]; if (kinds) for (const Q of spots.values()) for (const o of Q) if (kinds.includes(o.k) && open1(o)) L.push({ k, t: o }); } if (!L.length) return aimAt = null; L.sort((a, b) => far(a.t) - far(b.t));
  if (good(aimAt) && far(L[0].t) > far(aimAt.t) * .5) { aimAt.at = clock; return aimAt; } let best = null, n = 0; for (const q of L.slice(0, 20)) { if (++n > 5 && best && best.m < far(best.t) * 1.5 + 12) break; const r = route(P.u, P.v, ...standFor(q.t), 26000); if (r.miss < 1 && (!best || r.minutes < best.m)) best = { ...q, m: r.minutes }; } best = best || L[0]; best.at = clock; return aimAt = best;
}
function waterNear1() { if (aimAt && aimAt.k === 'water' && Math.hypot(aimAt.t.u - P.u, aimAt.t.v - P.v) < aimAt.far + 6) return aimAt; for (let r = .5; r < 60; r += .5) for (let i = 0, n = Math.ceil(6 + r * 3); i < n; i++) { const a = i / n * 6.283, u = P.u + Math.cos(a) * r, v = P.v + Math.sin(a) * r; if (!fresh(u, v)) continue; const x = P.u + Math.cos(a) * (r - .7), y = P.v + Math.sin(a) * (r - .7); if (test(x, y, hgt(x, y)) || r > 2 && route(P.u, P.v, x, y, 26000).miss > .8) continue; return aimAt = { k: 'water', t: { water: 1, u, v }, far: r, at: clock }; } return null; }
// an easy way: not around the whole river
const easyWay = (x, y) => { const r = route(P.u, P.v, x, y, 26000), h = route(PLACE.base.u, PLACE.base.v, x, y, 26000); return r.miss < .6 && h.miss < .6 && h.minutes < Math.hypot(x - PLACE.base.u, y - PLACE.base.v) * 1.3 + 8; };
// a place where a trap or a bed can stand, and where you stand to put it there
let siteAt = null; const around = (u, v, r, f) => { for (let d = 0; d <= r; d += .5) for (let i = 0, n = Math.max(1, Math.ceil(d * 5)); i < n; i++) { const q = f(u + Math.cos(i / n * 6.283) * d, v + Math.sin(i / n * 6.283) * d); if (q) return q; } return null; };
const nearTrap = (u, v, gap) => S.built.some(b => b.k === 'fish_trap' && Math.hypot(b.u - u, b.v - v) < gap);
function siteFor(k) {
  if (siteAt && siteAt.k === k && siteAt.n === S.built.length && siteAt.s === S && (siteAt.q || clock - siteAt.at < 2 && clock >= siteAt.at)) return siteAt.q; const h = S.built.find(b => b.k === 'hut' || b.k === 'cabin_base') || PLACE.base; let q = null;
  if (k === 'fish_trap') q = around(h.u, h.v, 26, (a, b) => { const u = R(a * 8) / 8, v = R(b * 8) / 8; if (ground(u, v) !== RIVER || seaDist[tile(u, v)] > 8 || nearTrap(u, v, 3.2)) return null; const s = around(u, v, 1.4, (x, y) => Math.hypot(x - u, y - v) > .6 && !test(x, y, hgt(x, y)) && !solid(x, y) && easyWay(x, y) ? [x, y] : null); return s && { k, u, v, go: 1, su: s[0], sv: s[1] }; });
  if (k === 'bed') q = around(h.u + 2, h.v + 2, 16, (a, b) => { const u = Math.floor(a) + .5, v = Math.floor(b) + .5; return Math.hypot(u - h.u, v - h.v) < 3.2 || bedPlace(u, v) || !easyWay(u, v) ? null : { k, u, v, go: 1, su: u, sv: v }; });
  siteAt = { k, n: S.built.length, s: S, at: clock, q }; return q;
}
const openSite = (k, r = 6) => { const q = siteFor(k); return q && Math.hypot(q.u - P.u, q.v - P.v) < r && !canStand(k, q.u, q.v) ? q : null; };
// parts that lie beside you count, but only as long as you stay. Before a walk you have to take them along
function leftLying(m, t, far = 4) { if (!t || Math.hypot((t.su ?? t.u) - P.u, (t.sv ?? t.v) - P.v) <= far) return null; for (const k in m.use) if (!(S.bag[k] >= m.use[k]) && fits(k) >= 1) { const d = S.drop.find(d => d.k === k && !d.tow && !d.wait && Math.hypot(d.u - P.u, d.v - P.v) < NEAR); if (d) return { icon: k, s: 'Pick up the ' + many(k, 2), t: d }; } return null; }
function placeIt(k) { const q = siteFor(k), m = recipe(k), lies = leftLying(m, q); if (lies) return lies; return !q || Math.hypot(q.su - P.u, q.sv - P.v) < 3 ? { icon: k, s: 'Choose a place for it', make: m } : { icon: k, s: k === 'bed' ? 'Go to good soil' : 'Go to the river mouth', t: q }; }
// ---------- the quickest food there is right now: what is ready, then what can be cooked, then what can be fetched
let foodAt = null; const eatable = k => H.eat[k][0] >= 2 && count(k) >= 1, RAW = { fish: 1, chestnut: 1, shellfish: 2 };
function foodStep() { if (foodAt && foodAt.s === S && clock - foodAt.t < .1 && clock >= foodAt.t) return foodAt.q; const q = findFood(); foodAt = { s: S, t: clock, q }; return q; }
const rawFood = () => Object.keys(RAW).find(k => count(k) >= RAW[k]);
// wood first, all of it, then light it. A fire that burns gets more only when it runs low
function burnStep(fire, kg, wood, full) { if (fire.fuel < (fire.lit && !full ? .5 : kg * .8)) { if (fire.fuel + wood < kg * .8) return woodStep(Math.ceil(kg - fire.fuel - wood)); const lies = fire.fuel + Object.keys(H.wood).reduce((a, k) => a + (S.bag[k] || 0) * H.wood[k], 0) < kg * .8 && leftLying({ use: { stick: kg, driftwood: 1, dry_log: 1 } }, fire, 1.7); if (lies) return lies; return { icon: 'stick', s: 'Open it and put wood on', t: fire }; } return fire.lit ? null : { icon: 'campfire', s: 'Open it and light it', t: fire }; }
// one piece of driftwood burns as long as ten sticks, so it may lie further off. Sticks run out around a house. A tree you fell gives dry twigs, so when the next stick is far, a near tree is the better way
let woodAt = null; function woodStep(n) {
  const old = woodAt && woodAt.s === S && woodAt.q.t, tell = q => q.k ? { ...q, s: (q.k === 'stick' ? n === 1 && !count('stick') ? ONE.stick : DOES.stick : DOES.driftwood) + ' for the fire', n: count(q.k), of: round2(count(q.k) + (q.k === 'stick' ? n : 1)) } : q; if (old && (isDrop(old) ? S.drop.includes(old) && !old.tow : open1(old)) && clock - woodAt.at < 4 && clock >= woodAt.at) { woodAt.at = clock; return tell(woodAt.q); }
  const keep = aimAt, put = q => { aimAt = keep; woodAt = { s: S, at: clock, q }; return tell(q); }; aimAt = null; const far = t => Math.hypot(t.u - P.u, t.v - P.v), s = fetch1({ stick: n }), ds = s.t ? far(s.t) : 1e9; aimAt = null; const w = fetch1({ driftwood: 1 }), dw = w.t ? far(w.t) : 1e9, q = dw < ds + 12 ? w : s, d = Math.min(ds, dw); if (d < 30 || !S.bag.stone_axe && !S.bag.copper_axe) return put(q);
  const L = []; for (const Q of spots.values()) for (const o of Q) if (H.twigs[o.k] >= 2 && far(o) < d * .6 && open1(o)) L.push(o); L.sort((a, b) => far(a) - far(b)); const o = L.slice(0, 5).find(o => route(P.u, P.v, ...standFor(o), 26000).miss < 1); return put(o ? { icon: 'stick', s: 'Chop a tree, its dry twigs burn', t: o } : q);
}
const woodHere = () => Object.keys(H.wood).reduce((a, k) => a + count(k) * H.wood[k], 0);
// a winter night in a hut takes more warmth than you have. A fire at the door, with wood for all of it, keeps you warm until morning
const NIGHTLONG = 9, nightLoss = () => { const h = hutOut(); return h ? NIGHTLONG * .5 * Math.max(0, H.comfy.sleep - warmth(S.day, metres(h.u, h.v)) + .6 * H.swing - H.feel.hut - (S.bag.straw_cape ? H.feel.straw_cape : 0)) : 0; };
function nightStep() {
  const fire = fireOut(), h = hutOut(); if (!fire || !h || S.need.warm - nightLoss() > 15 || raining() && !fire.lit || Math.hypot(fire.u - h.u, fire.v - h.v) - Math.max(...area(h)) / 2 > 2.5) return null; return burnStep(fire, Math.ceil(NIGHTLONG * H.burn), woodHere(), true);
}
// cold: a fire, or in the rain a roof
function warmStep() {
  const fire = fireOut(), hut = hutOut(); if (raining() && !(fire && fire.lit)) return hut ? P.room === hut ? null : { icon: 'hut', s: 'Go into your hut', t: hut } : null; if (!fire) return nextStep(['campfire', '', 1]);
  return burnStep(fire, 4, woodHere()) || { icon: 'b_warm', s: 'Open it and sit beside it', t: fire };
}
// a fire with enough wood for all of it: half a kilo of wood for each, and a quarter of an hour
function cookStep(raw) {
  const fire = fireOut(); if (!fire) return nextStep(['campfire', '', 1]); if (!fire.lit && raining()) return null; const lies = leftLying({ use: { [raw]: RAW[raw] } }, fire, 1.7); if (lies) return lies; const n = S.need.food < 20 ? 1 : Math.min(6, Math.floor(count(raw) / RAW[raw])), kg = Math.ceil(n * .84); const wood = woodHere();
  const q = burnStep(fire, kg, wood); if (q) return q;
  return { icon: raw === 'shellfish' ? 'roast_clams' : raw === 'fish' ? 'roast_fish' : 'roast_chestnuts', s: 'Roast the ' + many(raw, 2) + ' on the fire', t: fire };
}
function findFood() {
  { const f = fireOut(), raw = f && f.lit && f.fuel >= .5 && edgeOf(f) < 3 && S.need.food > 15 && rawFood(); if (raw) return cookStep(raw); } // while it burns, the rest goes on too
  const e = Object.keys(H.eat).filter(eatable).sort((a, b) => H.eat[b][0] - H.eat[a][0])[0]; if (e) { const i = S.quick.indexOf(e), v = e === 'milk' ? 'Drink milk' : e === 'stew' ? 'Eat stew' : 'Eat ' + many(e, 1); return { icon: e, s: v + (i >= 0 && S.bag[e] ? touch ? ', from its slot' : ': key ' + (i + 1) : ''), fn: () => eatHere(e) }; }
  const raw = rawFood(); if (raw) { const q = cookStep(raw); if (q) return q; } { let b = null, d = 40; for (const q of S.drop) if (!q.wait && q.n >= 1 && (H.eat[q.k] && H.eat[q.k][0] >= 2 || q.k === 'fish' || q.k === 'chestnut')) { const e = Math.hypot(q.u - P.u, q.v - P.v); if (e < d) { b = q; d = e; } } if (b) return { icon: b.k, s: 'Pick up the ' + many(b.k, 2), t: b }; }
  const plenty = raw && count(raw) >= RAW[raw] * 4, trap = !plenty && fits('fish') >= 1 && trapsOut().find(b => trapped(b) >= 1); if (trap) return { icon: 'fish', s: 'Take the fish from your trap', t: trap }; const bed = S.built.find(b => b.k === 'bed' && /radish|onion/.test(b.crop) && !b.dead && stageOf(b) === 3); if (bed) return { icon: bed.crop, s: 'Harvest your ' + many(bed.crop, 2), t: bed };
  const pool = S.bag.spear && lowNow; for (const k of [pool && !plenty && 'fish', lowNow && !plenty && 'shellfish', 'onion']) { if (!k) continue; const q = sourceOf([k]); if (q) return { icon: k, s: q.t && isDrop(q.t) ? 'Pick up the ' + many(k, 2) : k === 'onion' ? ONE.onion : DOES[k], t: q.t }; }
  if (seasonNow() === 2) { let b = null, d = 1e9; for (const L of spots.values()) for (const o of L) if (nutty(o)) { const e = Math.hypot(o.u - P.u, o.v - P.v); if (e < d) { b = o; d = e; } } if (b && d < 60) return { icon: 'chestnut', s: 'Gather chestnuts', t: b }; } return null;
}
// for the warnings and the window "How you feel": the same in words, also when there is nothing to do but wait
const foodHint = () => { const q = foodStep(); return q ? q.s : rawFood() && raining() ? 'Roast your ' + many(rawFood(), 2) + ' when the rain stops' : 'Low water at ' + hhmm(lowAt() % 1440); };
// how long the food within reach lasts. A day takes about 75 points, if some of it fills you
const DAYFOOD = 75, foodDays = () => { let n = 0; for (const k in H.eat) if (H.eat[k][0] > 0) n += count(k) * H.eat[k][0]; for (const [k, c] of [['fish', 'roast_fish'], ['chestnut', 'roast_chestnuts'], ['shellfish', 'roast_clams']]) if (IT[k] && H.eat[c]) n += Math.floor(count(k) / RAW[k]) * H.eat[c][0]; return n / DAYFOOD; }, foodFor = () => { const d = foodDays(); return d < .1 ? 'none' : d < .75 ? 'for half a day' : d < 1.5 ? 'for about a day' : 'for about ' + R(d) + ' days'; };
function fainted() { // hunger brought you down: the note comes back and shows what is still missing
  S.tips = 0; for (const k of ['spear', 'fish_trap', 'trap2', 'stone_hoe', 'bed', 'sown', 'watered']) if (!GOTIT[k]()) delete S.did[k]; if (S.did.hut) for (const [k] of FIRST) if (k !== 'spear') S.did[k] = S.did[k] || S.day; goalT = 0;
}
function fetch1(get, sum) { const q = sourceOf(Object.keys(get)); if (!q) { const k = Object.keys(get)[0]; return { icon: k, s: DOES[k] || 'Find ' + many(k, 2) }; } const have = sum ? round2(Math.max(0, (sum[q.k] || 0) - get[q.k])) : count(q.k); const of = round2(have + get[q.k]); return { icon: q.k, s: of <= 1 && ONE[q.k] || DOES[q.k] || 'Find ' + many(q.k, 2), t: q.t, k: q.k, n: have, of: round2(have + get[q.k]) }; }
function nextStep(g) {
  const [k, , mk] = g, fire = S.built.find(b => b.k === 'campfire' && !b.site), hut = S.built.find(b => b.k === 'hut' && !b.site);
  const makeIt = (m, n) => ({ icon: m.k, s: BUILD[m.k] ? 'Choose a place for it' : 'Make ' + (n > 1 ? n + ' ' : 'the ') + many(m.k, n), make: m }), full = q => q.k && fits(q.k) < 1 && !canTow(q.k), bagFull = () => { const need = recipe(k) ? recipe(k).use : {}, L = Object.keys(S.bag).filter(q => !ISTOOL[q]).map(q => [q, Math.floor(S.bag[q] - (need[q] || 0))]).filter(q => q[1] > 0).sort((a, b) => b[1] * IT[b[0]].kg - a[1] * IT[a[0]].kg)[0]; return L ? { icon: L[0], s: 'Too heavy. Put down ' + L[1] + ' ' + many(...L), fn: () => putDown(...L) } : { icon: 'basket', s: 'Your bag is full. Put something down', fn: () => openBag() }; };
  if (k === 'meal' || k === 'supper') return foodStep(); if (k === 'sip') return nextStep(['drink']); if (k === 'cold') return warmStep(); if (k === 'frost') return nightStep(); if (k === 'stock') return rawFood() ? cookStep(rawFood()) : { icon: 'fish', s: 'Take the fish from your trap', t: trapsOut().find(b => trapped(b) >= 1) }; if (k === 'roasted') return cookStep('fish'); if (k === 'bedtime') return { icon: 'b_rest', s: 'Open it and sleep', t: hutOut() };
  if (k === 'fished') { const q = sourceOf(['fish']); return q ? { icon: 'fish', s: DOES.fish, t: q.t, n: S.speared || 0, of: FISHES } : null; }
  if (k === 'trapfish') return { icon: 'fish', s: 'Take the fish out', t: trapsOut().find(b => trapped(b) >= 1) };
  if (k === 'trap2') return nextStep(['fish_trap', '', 1]); if (k === 'bed' && S.bag.stone_hoe) return placeIt('bed');
  if (k === 'sown') { const c = sowable(); return { icon: c, s: 'Open it and sow ' + IT[c].name, t: bedsOut().find(b => !b.crop) }; }
  if (k === 'watered') { const b = bedsOut().find(b => b.crop && stageOf(b) < 3), q = (S.bag.water || 0) + (S.bag.clean_water || 0) < 1 && waterNear1(); return q ? { icon: 'bottle', s: 'Fill your bottle', t: q.t } : { icon: 'drop', s: 'Open it and water it', t: b }; }
  if (mk) {
    const m = recipe(k), b = S.built.find(b => b.k === k && b.site); if (BUILD[k] && BUILD[k].big) {
      if (!b) return makeIt(m, 1); if (siteReady(b)) return { icon: k, s: 'Work on your ' + IT[k].name, t: b }; const use = Object.fromEntries(Object.keys(m.use).filter(q => siteNeed(b, q) > 0).map(q => [q, siteNeed(b, q)])), L = bill(use), held = Object.keys(use).filter(q => count(q) > 0), kg = held.reduce((a, q) => a + IT[q].kg * Math.min(count(q), use[q]), 0), near1 = edgeOf(b) < NEAR - .5;
      const mkNow = L.mk.find(([q, n]) => most(q) >= n); if (mkNow) return makeIt(...mkNow); const any = Object.keys(L.get).length, next = any ? fetch1(L.get) : null; if (held.length && (!any || full(next) || near1 && kg >= 8)) return { icon: k, s: near1 ? 'Put in what you have' : 'Bring it to your ' + IT[k].name, t: b }; return !next ? { icon: k, s: 'Work on your ' + IT[k].name, t: b } : full(next) ? bagFull() : next;
    }
    const L = bill(m.use), mkNow = L.mk.find(([q, n]) => most(q) >= n); if (mkNow) return makeIt(...mkNow); if (Object.keys(L.get).length) { const next = fetch1(L.get), lies = leftLying(m, next.t); if (lies) return lies; return full(next) ? bagFull() : next; } if (m.at && fire && !station(m.at)) return fire.lit ? { icon: k, s: 'Go to your fire', t: fire } : nextStep(['lit']); return k === 'fish_trap' ? placeIt(k) : makeIt(m, 1);
  }
  if (k === 'drink') { const q = waterNear1(); return { icon: 'drop', s: 'Go to the river or a stream', t: q && q.t }; }
  if (k === 'lit' || k === 'ate' && fire && !fire.lit && count('shellfish') >= 2) { if (!fire) return makeIt(recipe('campfire'), 1); if (raining()) return { icon: 'campfire', s: 'Too wet now. Wait for dry weather' }; if (fire.fuel > 0) return { icon: 'campfire', s: 'Open it and light it', t: fire }; return count('stick') + count('driftwood') >= 1 ? { icon: 'stick', s: 'Open it and put wood on', t: fire } : { ...fetch1({ stick: 2 }) }; }
  if (k === 'ate') { const e = Object.keys(H.eat).find(q => H.eat[q][0] && count(q) >= 1); if (e) { const i = S.quick.indexOf(e); return { icon: e, s: 'Eat the ' + IT[e].name + (i >= 0 ? touch ? ', from its slot' : ': key ' + (i + 1) : ''), fn: () => eatHere(e) }; } if (count('shellfish') >= 2) return { icon: 'roast_clams', s: 'Cook the clams on the fire', t: fire }; const get = { onion: 1 }; if (lowNow) get.shellfish = Math.max(1, 2 - count('shellfish')); return fetch1(get); }
  if (k === 'slept') { return { icon: 'b_rest', s: S.need.rest > 88 ? 'Come back when you are tired' : 'Open it and sleep', t: hut }; } return null;
}
function goalStep() {
  if (mode !== 'play' || menu || fade || clock - goalT < .35 && clock >= goalT && goalOf() === goalWas) return; goalT = clock; for (const k of ['roasted', 'sown']) if (!S.did[k] && GOTIT[k]()) S.did[k] = S.day; let g = goalOf(); while (g && GOTIT[g[0]] && GOTIT[g[0]]()) { S.did[g[0]] = S.day; if (!goalWas) goalWas = g; const q = goalOf(); if (q === g) break; g = q; } if (goalWas && goalWas !== g && S.did[goalWas[0]]) { cheer = { s: goalWas[1], t: clock }; if (goalWas[0] === 'slept') say('You have a home. Now see to your food: two fish traps and a garden feed you day after day.', 8); } if (!S.tips && GOALS.every(([k]) => S.did[k])) { S.tips = 2; g = goalOf(); save(); sound('found'); say('Two traps and a garden keep you fed. Look into the traps each morning, water the beds, and sow more. Cook ahead while it is dry. The island is yours.', 10); } if (S.hush && (!g || g[0] !== S.hush)) delete S.hush; goalWas = g; goal = g ? nextStep(g) : null; if (!goal || !goal.t) aimAt = null;
}
// a click on the note does the next step for you: it opens the right page, or walks you there
function goalGo(a = goal) {
  if (!a || P.act || P.hop) return; if (a.fn) return a.fn(); if (a.make) { openBag('make'); return; } const t = a.t; if (!t) return; if (!t.water && !t.go) return goUse(t); const r = route(P.u, P.v, t.go ? t.su : t.u, t.go ? t.sv : t.v, 26000); P.goal = null; P.skip = P.stuck = P.again = 0; P.path = r.path.slice(1); P.then = () => { look(t.u - P.u, t.v - P.v); if (t.go) return; const w = waterAt() || t; if (w) use(w); }; if (!P.path.length) { const f = P.then; P.path = P.then = null; f(); }
}
function drawGoal() {
  const g = goalOf(), ch = cheer && clock - cheer.t < 1.7 && clock >= cheer.t ? cheer : null; if (P.place || !ch && (!g || !goal || S.hush === g[0])) return; const x = 4, y = 78, head = ch ? ch.s : g[1], s = ch ? 'Done' : goal.s, n = ch || goal.of === undefined ? '' : fine(goal.n) + ' of ' + fine(goal.of), key = !ch && goal.make && !touch, W = Math.min(VW - 8, Math.max(width(head) + 46, width(s) + (n ? width(n) + 8 : 0) + (key ? 14 : 0) + 34, 96)); nine('ui_note', x, y, W, 34, 4);
  if (ch) for (const [i, j] of [[0, 4], [1, 5], [2, 6], [3, 7], [4, 6], [5, 5], [6, 4], [7, 3], [8, 2], [9, 1]]) { rect('ln1', x + 7 + i, y + 10 + j, 3, 4); rect('gr0', x + 8 + i, y + 11 + j, 1, 2); } else iconFit(goal.icon, x + 13, y + 14); text(head, x + 25, y + 6, 'rp0'); text(s, x + 25, y + 17, ch ? 'pl0' : 'ln2'); if (n) text(n, x + 31 + width(s), y + 17, 'ta0'); if (key) { const a = x + 29 + width(s); rect('or5', a, y + 15, 9, 11); rect('or3', a, y + 25, 9, 1); text('C', a + 2, y + 17, 'ln0'); }
  const L = FIRST.every(([k]) => S.did[k]) || !g && ch && PLENTY.some(([, s]) => s === ch.s) ? PLENTY : FIRST; if (!S.tips) L.forEach(([k], i) => rect(S.did[k] ? 'gr0' : g && k === g[0] ? 'or4' : 'wh0', x + 7 + i * 7, y + 28, 5, 2)); if (ch) return; hot.push({ x: x + W - 19, y, w: 19, h: 20, fn: () => { S.hush = g[0]; say('This goal is hidden. The next one shows again. Menu brings it back.', 4); sound('open'); save(); } }); text('×', x + W - 12, y + 6, 'rp0'); hot.push({ x, y, w: W, h: 34, fn: goalGo });
}
function drawMarker() { // a yellow arrow over the thing, or at the edge of the screen when it is further off
  const t = goal && goal.t; if (!t || menu || P.place || P.act || S.tips || S.hush || t === P.at || t === hover || t.water && P.at && P.at.water) return; const q = t.water || t.go ? { x: R(SX(t.u, t.v)), y: FY(t.u, t.v) - hgt(t.u, t.v), h: 6 } : (q => ({ x: t.has ? R(SX(t.u, t.v)) : q.x, y: t.has ? FY(t.u, t.v) - hgt(t.u, t.v) : q.y, h: Math.min(t.has ? 44 : 30, q.f[5]) }))(shownAt(t)), x = q.x - cam.x, y = R(q.y) - cam.y, bob = Math.floor(clock * 4) % 2 * 2;
  const x0 = 12, x1 = VW - 12, y0 = 124, y1 = VH - 60; if (x > x0 && x < x1 && y - q.h > (x < 176 ? y0 : 30) && y < VH - 30) { const f = F.ui_arrow; return void img('ui_arrow', x - (f[2] >> 1), y - q.h - f[3] - 5 - bob); }
  const cx = VW >> 1, cy = VH >> 1, dx = x - cx, dy = y - cy, k = Math.min(dx ? ((dx > 0 ? x1 : x0) - cx) / dx : 1e9, dy ? ((dy > 0 ? y1 : (dx < 0 ? y0 : btnEnd + 26)) - cy) / dy : 1e9, 1), a = R(cx + dx * k), b = R(cy + dy * k), side = Math.abs(a - x0) < 2 ? '_l' : Math.abs(a - x1) < 2 ? '_r' : dy < 0 ? '_u' : '', f = F['ui_arrow' + side], o = side === '_l' ? [-bob, 0] : side === '_r' ? [bob, 0] : side ? [0, -bob] : [0, bob]; img('ui_arrow' + side, a - (f[2] >> 1) + o[0], b - (f[3] >> 1) + o[1]);
  const s = R(Math.hypot(t.u - P.u, t.v - P.v)) + ' paces', w = width(s); rim(s, clamp(a - (w >> 1), 5, VW - w - 5), side === '' ? b - 18 : b + 10, 'wh3', 'ln0');
}
