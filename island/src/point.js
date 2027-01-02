// ---------- pointing at things: what is in reach, what the mouse is on, and one look at everything you can use
// white edge: E does it now. Yellow edge: a click walks there first. Q goes to the next thing in reach, Tab shows them all
const ground0 = t => t.water || t.dig || t.goat, same1 = (a, b) => !!a && !!b && (a === b || a.water && b.water && !!a.sea === !!b.sea || a.dig && a.dig === b.dig || a.goat && a.goat === b.goat);
// everything you could use from where you stand, each with how far off it is. It counts what lies in front of you as nearer
function inReach() {
  const L = [], try1 = (t, r, dull) => { const a = t.u - P.u, b = t.v - P.v, d = Math.hypot(a, b), e = d - r; if (e <= (r ? .62 : REACH)) L.push([e - (d > .05 ? .35 * (a * P.aim[0] + b * P.aim[1]) / d : .35) + (dull ? .7 : 0) - (t === P.at ? .10 : 0) - (goal && !S.tips && t === goal.t ? .6 : 0), t]); };
  for (const o of stumpsNear(P.u, P.v, 2.2)) try1(o, o.r, true); for (const o of near(P.u, P.v, 2.2)) if (!(isBush(o) && !cutter() && !S.bag.shovel)) try1(o, o.r, WHAT[o.k].land || WHAT[o.k].no && !nutty(o) || WHAT[o.k].low && !lowNow); for (const q of S.drop) if (!q.wait && !q.tow) try1(q, 0); for (const h of heapsHere()) try1(h, .12);
  for (const b of S.built) { const e = outOfReach(b) ? 9 : edgeOf(b); if (e < .62) { const a = b.u - P.u, c = b.v - P.v, d = Math.hypot(a, c) || 1; L.push([e - .35 * (a * P.aim[0] + c * P.aim[1]) / d - (b === P.at ? .1 : 0) + (BUILD[b.k].land ? .55 : 0) + (P.room === b ? 1.2 : 0) + (FURN[b.k] && FURN[b.k].dull ? .5 : 0), b]); } } return L;
}
function atHand() { // the nearest, or the one you chose with Q as long as you stay where you are
  const p = P.pick; if (p) { const q = Math.hypot(P.u - p.u, P.v - p.v) < .08 && thingsHere().find(t => same1(t, p.t)); if (q) return q; P.pick = null; }
  let best = null, bd = 1e9; for (const [q, t] of inReach()) if (q < bd) { bd = q; best = t; } return best || waterAt() || goatAt() || digAt();
}
// what Q goes through: only what you can use now, always in the same order, from left to right
let hereAt = -1, hereL = []; function thingsHere() {
  if (clock >= hereAt && clock - hereAt < .12 && hereL.s === S) return hereL; hereAt = clock; const ok = t => { const w = wordFor(t); return w.s && w.ok; }, L = inReach().map(q => q[1]), more = [waterAt(), goatAt(), digAt()].filter(Boolean); hereL = [...L.filter(ok).sort((a, b) => a.u - a.v - b.u + b.v || a.u - b.u), ...more.filter(ok)]; hereL.s = S; return hereL;
}
function nextThing() {
  if (mode !== 'play' || menu || fade || P.place || P.act || P.hop || P.walk) return; hereAt = -1; const L = thingsHere(), i = L.findIndex(t => same1(t, P.at)); if (!L.length || L.length === 1 && i === 0) { say(L.length ? 'There is only this within reach.' : 'There is nothing to use within reach.', 1.6); sound('no'); return; }
  const t = L[(i + 1) % L.length]; P.pick = { t, u: P.u, v: P.v }; P.at = t; mouse.on = false; hover = null; if (!ground0(t)) look(t.u - P.u, t.v - P.v); sound('open');
}

// ---------- the mouse. Every pixel knows what is drawn there, so what you see is what you click. A tree only at its trunk, so a click into a wood still means "walk there"
const usable = t => t.has || t.heap || isDrop(t) ? true : stumpUse(t) ? true : !!WHAT[t.k] && !WHAT[t.k].no && !t.cut && !t.hide && !t.fall && !(WHAT[t.k].land && !landWord(t).ok), onTrunk = (t, gx, gy) => { const q = shownAt(t); return Math.abs(gx - q.x) <= (t.k === 'bamboo' ? 18 : Math.max(9, t.r * 22)) && gy <= q.y + 3 && gy >= q.y - Math.max(17, t.r * 40); };
// a tree answers at its trunk, so that you can walk below its crown. A pool, an ore vein or a fallen trunk answers all over
const tall = t => t.r > 0 && t.f[3] > 36;
function ownerOf(w) { // from a drawn picture to the thing it belongs to
  if (!w || w.me) return null; if (w.it) return w.it; if (w.heap && heapsHere().includes(w.heap)) return w.heap; const b = w.b; if (b) { const q = b.site ? b : houseOf(b); return outOfReach(q) || q === P.room || !BUILD[q.k] ? null : q; } return w.id ? w : null;
}
function under(x, y) {
  if (!WHO || x < 0 || y < 0 || x >= VW || y >= VH) return null; const m = touch ? 7 : 3, hitAt = (i, j) => { const w = WHO[j * VW + i], t = w ? ownerOf(WL[w]) : null; return t && usable(t) && (!(tall(t)) || onTrunk(t, i + cam.x, j + cam.y)) ? t : null; };
  // exactly there, else the nearest thing you see within a few pixels. A small thing beside the mouse goes before the big house behind it
  // the crown of a tree near you is see-through, but its trunk is not: there you see the tree
  const gx = x + cam.x, gy = y + cam.y; if (gx < 0 || gy < 0 || gx >= GW || gy >= GH) return null; const [u, v] = UV(gx, gy + HM[gy * GW + gx] - 4), deep = t => FY(t.u, t.v), seen = t => { const q = shownAt(t), f = q.f, a = gx - R(q.x) + f[4], c = gy - R(q.y) + f[5]; return a >= 0 && c >= 0 && a < f[2] && c < f[3] && AT[(f[1] + c) * AW + f[0] + a] !== 255; };
  let it = hitAt(x, y), b = null, bd = m + .5; for (const t of near(u, v, 4)) if (tall(t) && t.g > 0 && usable(t) && onTrunk(t, gx, gy) && seen(t) && (!it || deep(t) > deep(it))) it = t; const big = t => t.has && BUILD[t.k].size; if (it && !big(it)) return it; for (let j = Math.max(0, y - m); j <= Math.min(VH - 1, y + m); j++) for (let i = Math.max(0, x - m); i <= Math.min(VW - 1, x + m); i++) { const d = Math.hypot(i - x, j - y); if (d >= bd) continue; const t = hitAt(i, j); if (t && !(it && big(t))) { bd = d; b = t; } } if (b || it) return b || it;
  if (allL.length) { bd = 1e9; for (const q of allL) { if (q.t.water || tall(q.t)) continue; const s = shownAt(q.t), a = x + cam.x - s.x + s.f[4], c = y + cam.y - s.y + s.f[5]; if (a < -2 || c < -2 || a > s.f[2] + 1 || c > s.f[3] + 1) continue; const d = Math.hypot(a - s.f[2] / 2, c - s.f[3] / 2); if (d < bd) { bd = d; b = q.t; } } if (b) return b; }
  // in the gap of a rack or between two stones, and at the trunk of a tree that has faded
  const gap = !WHO[y * VW + x]; bd = 1e9; const in1 = t => { if (!usable(t)) return; const q = shownAt(t), f = q.f, a = gx - q.x + f[4], c = gy - q.y + f[5]; if (tall(t) ? !(t.g > 0 && onTrunk(t, gx, gy)) : !gap || t.has && BUILD[t.k].size || a < 0 || c < 0 || a >= f[2] || c >= f[3]) return; const d = Math.hypot(a - f[2] / 2, c - f[3] / 2); if (d < bd) { bd = d; b = t; } };
  for (const t of near(u, v, 4)) in1(t); for (const q of S.drop) if (!q.wait && !q.tow) in1(q); for (const h of heapsHere()) in1(h); for (const q of S.built) if (!outOfReach(q) && q !== P.room) in1(q); return b;
}
// over a river, when you would drink
const riverAt = (x, y) => { if (S.need.water >= 90) return null; const gx = clamp(x + cam.x, 0, GW - 1), gy = clamp(y + cam.y, 0, GH - 1), [u, v] = UV(gx, gy + HM[gy * GW + gx] - 4); return fresh(u, v) ? { water: 1, u, v } : null; };
function overHot() { return hot.some(q => mouse.x >= q.x && mouse.x < q.x + q.w && mouse.y >= q.y && mouse.y < q.y + q.h); }
const pointAt = () => mouse.on && !menu && !P.act && !P.place && !overHot() ? under(mouse.x, mouse.y) || riverAt(mouse.x, mouse.y) : null;

// ---------- marks: an edge around small things and buildings, at the trunk for a tree, a few dashes on the ground for water
function markOn(t, c) {
  if (t.wait || t.hide) return; const q = shownAt(t); if (ground0(t)) { const g = t.goat || t, x = R(SX(g.u, g.v)), y = R(FY(g.u, g.v) - hgt(g.u, g.v)); for (let a = 0; a < 6.283; a += .16) if (Math.floor(a / .785) % 2 === 0) dot(x + Math.cos(a) * 8, y + Math.sin(a) * 4.5, c); return; }
  if (tall(t)) return edgeFrom(q.f, q.x, q.y, c, Math.max(q.f.trunk || trunk(q.f), q.f[5] - 20)); const L = t.has && (SIDE[t.k] || ROOFS[t.k]) ? [q, ...wingsOf(t).map(shownAt), ...(BESIDE.get(t) || [])] : null; for (const p of L || [q]) halo(p.f, p.x, p.y, c, L);
}
function edgeFrom(f, x, y0, c, from) { const [ax, ay, w, h, ox, oy] = f, X0 = x - ox - cam.x, Y0 = R(y0) - oy - cam.y, on = (i, j) => i >= 0 && j >= 0 && i < w && j < h && AT[(ay + j) * AW + ax + i] !== 255; for (let j = from; j <= h; j++) for (let i = -1; i <= w; i++) if (!on(i, j) && (on(i - 1, j) || on(i + 1, j) || on(i, j - 1))) { const px = X0 + i, py = Y0 + j; if (px >= 0 && py >= 0 && px < VW && py < VH && !OWN[py * VW + px]) B[py * VW + px] = c; } }
let showAll = 0, allL = []; const allOn = () => showAll > clock && mode === 'play' && !menu && !P.place;
function allThings() { // what you can use now on this screen, the nearest first
  const L = [], put1 = t => { if (!usable(t) || t.was && !stumpUse(t) && WHAT[t.k].land || stumpUse(t)) return; const w = wordFor(t); if (!w.s || !w.ok || w.dull) return; const q = shownAt(t), x = q.x - cam.x, y = R(q.y) - cam.y; if (x > 2 && x < VW - 2 && y > 8 && y < VH + 6) L.push({ t, x: t.has ? R(x - q.f[4] + q.f[2] / 2) : x, y: y - q.f[5] + (tall(t) ? q.f[5] - 20 : 0), yb: y, d: Math.hypot(t.u - P.u, t.v - P.v), now: false }); };
  const [u, v] = UV(cam.x + (VW >> 1), cam.y + (VH >> 1) + P.z), r = Math.ceil(Math.hypot(VW, VH * 1.7) / 26) + 4; for (const t of stumpsNear(u, v, r)) put1(t); for (const t of near(u, v, r)) put1(t); for (const q of S.drop) if (!q.wait && !q.tow) put1(q); for (const h of heapsHere()) put1(h); for (const b of S.built) if (!outOfReach(b) && b !== P.room && houseOf(b) === b && Math.hypot(b.u - u, b.v - v) < r + 4) put1(b);
  const here1 = inReach().map(q => q[1]); for (const q of L) q.now = here1.includes(q.t); { const w = waterAt(); if (w) L.push({ t: w, x: R(SX(w.u, w.v)) - cam.x, y: R(FY(w.u, w.v) - hgt(w.u, w.v)) - cam.y, yb: 0, d: 0, now: true }); } return L.filter(q => q.now || !(tall(q.t)) || q.d < 7).sort((a, b) => a.d - b.d);
}
function gatherOver() {
  if (mode !== 'play' || menu || P.place) { allL = []; return; } allL = allOn() ? allThings() : []; for (const q of allL.slice().reverse()) markOn(q.t, q.now ? C.wh3 : C.or5);
  const h = hover && !same1(hover, P.at) ? hover : null; if (h) markOn(h, inReach().some(q => q[1] === h) || h.water && waterAt() ? C.wh3 : C.or5); const t = P.act ? null : P.at; if (t && !(t.was && WHAT[t.k].land && P.walk) && !(P.path && !hover) && !(ground0(t) && P.walk) && !(t.dig && !P.pick)) markOn(t, C.wh3);
}
const nameFor = t => t.water ? 'Water' : t.goat ? 'Goat' : t.heap || isDrop(t) ? up1(many(t.k, t.n)) : t.id && t.has ? nameOf(t) : nutty(t) ? 'Chestnuts' : WHAT[t.k].name || up1(IT[WHAT[t.k].i].name);
function drawAll() { // the names, the nearest first, as many as there is room for
  if (!allL.length || menu) { if (allOn() && !menu) { const s = 'Nothing to use on this screen.', W = width(s) + 16; nine('ui_plate', (VW - W) >> 1, VH - 76, W, 20, 6); text(s, ((VW - W) >> 1) + 8, VH - 70, 'wh2'); } return; }
  const put2 = [[0, 0, 104, 76], [VW - 150, 0, 150, btnEnd + 2], [0, VH - 32, VW, 32]]; if (goal && !P.place) put2.push([0, 76, 150, 38]); const names = []; { const t = hover || P.at; if (t) { const q = shownAt(t); put2.push([R(q.x) - cam.x - 50, R(q.y) - cam.y - Math.min(q.f[5], 40) - 27, 100, 24]); } }
  for (const q of allL) { if (names.length > 17) break; if (q.t === P.at || q.t === hover) continue; const s = nameFor(q.t), w = width(s), x = clamp(q.x - (w >> 1), 2, VW - w - 2), y = q.y - 10; if (y < 2 || names.some(n => n[0] === s && Math.hypot(n[1] - q.x, (n[2] - q.y) * 1.5) < 90) || put2.some(([a, b, c, d]) => x < a + c + 2 && x + w + 2 > a && y < b + d + 1 && y + 10 > b)) continue; put2.push([x, y, w, 9]); names.push([s, q.x, q.y]); rim(s, x, y, q.now ? 'wh3' : 'or5', 'ln0'); }
}

// ---------- the label at the thing you would use
const PH = () => touch ? 25 : 19, plate = (x, y, s, key, o = {}) => { const k = key ? width(key) + 8 : 0, W = width(s) + 14 + k, H = PH(); nine('ui_plate', x, y, W, H, 6); if (key) keyCap(key, x + 6, y + 4, o.dull); text(s, x + 7 + k, y + ((H - 7) >> 1), o.dull ? 'wl5' : o.c || 'wh2'); if (o.fn) hot.push({ x, y, w: W, h: H, fn: o.fn }); return W; }, plateW = (s, key) => width(s) + 14 + (key ? width(key) + 8 : 0);
function drawLabel() {
  for (const q of floats) { const x = R(q.x) - cam.x, y = R(q.y) - cam.y; if (q.k) icon(q.k, x - 7, y); rim(q.s, x + 2, y - 4, 'wh3', 'ln0'); } if (menu || fade) return;
  if (P.place) { // at the thing: yes or why not. At the bottom, always in the same place: turn and cancel
    const p = P.place, s = p.why || (p.room ? 'Put it here' : p.mv ? 'Move it here' : 'Build it here'), key = touch ? '' : 'E', W = plateW(s, key), x = clamp(R(SX(p.u, p.v)) - cam.x - (W >> 1), 3, VW - W - 3), y = clamp(R(FY(p.u, p.v) - hgt(p.u, p.v)) - cam.y + 26, 42, VH - 74); plate(x, y, s, key, { dull: !!p.why, fn: touch ? placeNow : null });
    const turn = !p.heap && (p.room ? !FURN[p.m.k].round : turns(p.m.k)), A = [...(turn ? [['Turn it', touch ? '' : 'R', turnPlace]] : []), ['Cancel', touch ? '' : 'Esc', () => { P.place = null; sound('open'); }]], sum = A.reduce((a, q) => a + plateW(q[0], q[1]) + 3, -3); let a = (VW - sum) >> 1; for (const [s, k, fn] of A) a += plate(a, VH - 33 - PH(), s, k, { fn }) + 3; return;
  }
  if (P.act) { const a = P.act; if (a.kind === 'sleep') return; const k = a.kind === 'chop' ? ((S.hp[a.o.id] || 0) + Math.min(1, a.t / HIT) * .5) / a.w.hits : a.t / a.d, x = R(SX(P.u, P.v)) - cam.x - 14, y = R(FY(P.u, P.v) - P.z) - cam.y - 42; if (a.kind === 'chop' || a.d > .7) { rect('ln0', x - 1, y - 1, 30, 6); rect('ws0', x, y, 28, 4); rect('or5', x, y, R(28 * clamp(k, 0, 1)), 3); rect('or3', x, y + 3, R(28 * clamp(k, 0, 1)), 1); } return; }
  const t = hover || P.at; if (!t || P.path && !hover) return; const w = wordFor(t); if (!w.s) return; if ((w.dull || !w.ok || w.calm) && !hover && P.walk) return; const q = shownAt(t), mine = same1(t, P.at), L = mine && !P.walk ? thingsHere() : [], n = L.length > 1 && L.some(a => same1(a, t)) ? L.findIndex(a => same1(a, t)) + 1 + ' of ' + L.length : '', key = mine && !touch ? 'E' : '', W0 = plateW(w.s, key), Wn = n ? plateW(n, touch ? '' : 'Q') + 2 : 0, one = W0 + Wn <= VW - 6, W = one ? W0 + Wn : W0;
  const x = clamp(R(q.x) - cam.x - (W >> 1), 3, Math.max(3, VW - W - 3)), head = R(FY(P.u, P.v) - P.z) - cam.y - 51, above = R(q.y) - cam.y - Math.min(q.f[5], 40) - 25, face = Math.abs(R(SX(P.u, P.v)) - cam.x - x - (W >> 1)) < (W >> 1) + 9 && above > head && above < head + 52, y = clamp(face ? head : above, 42, VH - 60); plate(x, y, w.s, key, { dull: !w.ok, fn: mine ? () => use(t) : null }); if (n && one) plate(x + W0 + 2, y, n, touch ? '' : 'Q', { c: 'or5', fn: nextThing });
}
// the wheel, or a finger that drags, moves a long list
function rollList(d) { if (!menu || menu.amt) return; if (menu.scroll > 0 && menu.off !== undefined) { menu.off = clamp(menu.off + d, 0, menu.scroll); menu.mx = -1; } else if (menu.rows && menu.row0 !== undefined) { menu.roll = (menu.roll || 0) + d; const c = menu.cols || 1, n = menu.rows.filter(r => r.sec === 0).length; while (Math.abs(menu.roll) >= 24) { const s = Math.sign(menu.roll); menu.roll -= s * 24; menu.row0 += s; menu.sel = clamp(menu.sel + s * c, 0, n - 1); } menu.mx = -1; } }
