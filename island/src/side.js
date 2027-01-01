// ---------- side rooms: a low room under its own roof against the long wall of the cabin or the storage hut
// Drawings: tools/art_side.py. Numbers: tools/island_home.py (SIDES). A side room is a building of its own that knows its house (of) and its side (dir: -1 left of the door, 1 right of it).
// It keeps its place when the house gets longer, and it goes along when you move, turn or take apart the house
const SIDE = H.sides || {}, SIDEOF = Object.fromEntries(Object.entries(SIDE).map(([k, q]) => [q.k, k]));
const belongs = b => S.built.filter(q => q.room === b.id || q.of === b.id), wingsOf = b => S.built.filter(q => q.of === b.id && !q.site && SIDEOF[q.k]), wingAt = (b, dir) => wingsOf(b).find(q => q.dir === dir) || null, houseOf = b => b.of !== undefined && S.built.find(q => q.id === b.of) || b;
// the place of a side room along the wall of its house, counted from the back, and the opening in that wall
const alongOf = (b, w) => own(b, w.u, w.v)[1] - SIDE[b.k].d / 2, bayAt = (b, w) => clamp(R(alongOf(b, w) / BAY[b.k].d), 0, b.x || 0), wayOf = (b, dir) => { const w = SIDE[b.k] && wingAt(b, dir), q = SIDE[b.k]; return w ? q.way.map(x => x - q.c + alongOf(b, w)) : null; };
const inSide = (b, u, v) => !!SIDE[b.k] && wingsOf(b).some(w => { const [a, c] = own(w, u, v), q = SIDE[b.k]; return a > (w.dir < 0 ? .1 : -.16) && a < q.w + (w.dir < 0 ? .16 : -.1) && c > .05 && c < q.d - .05; });
// the floor of a house: its room, and one more for each side room
const wingRect = (b, w) => { const q = SIDE[b.k], l = w.dir < 0, [a, c] = out(w, l ? q.T : 0, q.T), [d, e] = out(w, l ? q.w : q.w - q.T, q.d - q.T); return [Math.min(a, d), Math.min(c, e), Math.max(a, d), Math.max(c, e)]; }, roomRects = b => [roomRect(b), ...(SIDE[b.k] ? wingsOf(b).map(w => wingRect(b, w)) : [])];
const roomSpan = b => { const L = roomRects(b); return [Math.min(...L.map(q => q[0])), Math.min(...L.map(q => q[1])), Math.max(...L.map(q => q[2])), Math.max(...L.map(q => q[3]))]; }, rectAt = (b, u, v) => { const L = roomRects(b); return L.find(([a, c, d, e]) => u >= a - .01 && u <= d + .01 && v >= c - .01 && v <= e + .01) || L[0]; };
// nothing may stand in the opening, nor right in front of it. a, c: where the piece is, seen from the house
function shutsWay(b, a, c, A, B_) { for (const dir of [-1, 1]) { const w = wayOf(b, dir), T = ROOM[b.k].T, U = ownSize(b)[0]; if (w && c + B_ / 2 > w[0] + .06 && c - B_ / 2 < w[1] - .06 && (dir < 0 ? a + A / 2 > -.4 && a - A / 2 < T + .4 : a + A / 2 > U - T - .4 && a - A / 2 < U + .4)) return 'That would block the way to the side room.'; } return ''; }
// ---------- what you see
const sideName = b => (b.k === 'cabin_side' ? 'cabin' : 'shed') + '_side_' + (b.dir < 0 ? 'l' : 'r'), sideSite = b => b.site.min ? 'site_' + sideName(b) + '1' : 'site_' + b.k;
const litHearth = b => { const h = hearthOf(b); return !!h && !h.site && !!h.lit; }, sideLook = b => { const c = houseOf(b); return sideName(b) + (openRoof(b) ? '_in' + (b.k === 'shed_side' && b.dir < 0 && bayAt(c, b) ? '_low' : '') : b.k === 'cabin_side' && litHearth(c) ? '_lit' : ''); };
function sideWalls(b) { // three walls. The fourth is that of the house
  if (b.site) return []; const q = SIDE[SIDEOF[b.k]], cab = b.k === 'cabin_side', r = cab ? .18 : .1, s = cab ? .28 : .14, o = [], add = (a, c) => o.push([...out(b, a, c), r]), far = b.dir < 0 ? r : q.w - r; for (let a = r; a < q.w - r + .01; a += s) { add(a, r); add(a, q.d - r); } add(q.w - r, r); add(q.w - r, q.d - r); for (let c = r; c < q.d - r + .01; c += s) add(far, c); add(far, q.d - r); return o;
}
function sideStrips(b, one) {
  const [U, V] = area(b), W = 12 * V + 14 * U, f = F[lookOf(b)], T = turnTag(b); if (b.site) { const o = cutUp(f, one, W, farLine(U, V)); if (b.dir < 0) for (const q of o) q.y += 4.7; return o; } let o; if (!openRoof(b)) o = cutUp(f, one, W, nearLine(U, V)); else {
    // the far edge of its floor. Left of the house that floor runs on through the opening, so it is laid before anyone who stands there
    const q = SIDE[SIDEOF[b.k]], l = b.dir < 0, e = b.k === 'cabin_side' ? .3 : .18, near = l ? -.45 : e, A = b.t ? U - e : U - near, C_ = b.t ? near : e, far = X => X < 14 * A + 12 * C_ ? 8 * C_ - Math.max(0, X - 12 * C_) * 8 / 14 : (X - 14 * A) * 8 / 12 - 8 * A;
    o = cutUp(f, one, W, far, { top: 100, inside: 1 }); o.push(...cutUp(F[sideName(b) + '_front' + T], one, W, nearLine(U, V), { inside: 1 }));
  } o[0].sh = F['sh_b_' + b.k + T]; o[0].sy = one.y; return o;
}
// the picture of an open house: with a side room behind it the wall between them is cut down
function roomLook(b) { const n = lookOf(b), w = SIDE[b.k] && openRoof(b) && wingAt(b, 1); return !w ? n : (b.k === 'cabin_base' ? 'cabin_in_r' : 'shed_in_r' + bayAt(b, w)) + longer(b) + turnTag(b); }
// the opening to a side room behind the house: there the floor lies under whoever walks through
function sillLine(b, w, far) { const [U] = area(b), q = wayOf(b, 1), T = .4; return X => { const c = b.t ? U - X / 14 : (X - 14 * U) / 12; return c < q[0] - .1 || c > q[1] + .1 ? far(X) : b.t ? -8 * X / 14 - 8 * T * (1 + 12 / 14) : 8 * (c - U) - 8 * T * (1 + 14 / 12); }; }
// with a side room on the right the fireplace is a drawing of its own
function hearthStrips(b, name, one, W, far) {
  const s = /^cabin_in(h|c|f\d)/.exec(name); if (!s) return []; const f = F['cabin_fire_' + s[1] + turnTag(b)], n = b.t ? (b.x || 0) * BAY.cabin_base.d : 0, o = cutUp(f, { ...one, x: one.x + R(14 * n), y: one.y - R(8 * n) }, W, X => far(clamp(X + R(14 * n), 0, W)) + R(8 * n), { inside: 1, top: 100 }); for (const q of o) q.y += 4.7; if (s[1][0] === 'f') o.forEach((q, i) => { q.flick = i * 6; q.fire = 1; q.long = turnTag(b); }); return o;
}
// the lit windows you see from outside. That of a side room on the right is hidden behind the corner of the house
const panes = c => { const L = [], l = wingAt(c, -1), q = SIDE.cabin_base; if (!l) L.push(out(c, 0, 2.62)); for (let i = 1; i <= (c.x || 0); i++) L.push(out(c, 0, 2.62 + 2 * i)); if (l) L.push(out(c, -.66, q.c + q.d)); return L; };
// ---------- building one
const sidePlace = (b, dir, o = 0) => out(b, dir < 0 ? -SIDE[b.k].w / 2 : ownSize(b)[0] + SIDE[b.k].w / 2, SIDE[b.k].c + SIDE[b.k].d / 2 + (o ? o * BAY[b.k].d : 0));
// where it can stand along a longer storage hut: near the door first. The cabin has one place for it, where the window is
function sideSpot(b, dir) {
  let why = ''; for (let o = b.k === 'cabin_base' ? 0 : b.x || 0; o >= 0; o--) { const [u, v] = sidePlace(b, dir, o), [A, B_] = area({ k: SIDE[b.k].k, t: b.t }), e = [u - A / 2 - .15, u + A / 2 + .15, v - B_ / 2 - .15, v + B_ / 2 + .15], i = b.t ? dir < 0 ? 2 : 3 : dir < 0 ? 1 : 0; e[i] += i % 2 ? -.4 : .4; if (S.built.some(p => isPatch(p) && Math.abs(p.u - u) < sizeOf(p) / 2 + A / 2 && Math.abs(p.v - v) < sizeOf(p) / 2 + B_ / 2)) { why = 'you are still clearing there'; continue; } const no = landFree(hgt(b.u, b.v), ...e); if (!no) return { u, v }; why = why || no.replace(/\.$/, '').replace(/^[A-Z]/, s => s.toLowerCase()); } return { why };
}
function whySide(b, dir) { const q = SIDE[b.k]; if (wingAt(b, dir)) return 'there is one already'; if (bayOf(b) || b.site) return 'finish the other part first'; if (contents(b).some(f => f.site)) return 'finish the fireplace first'; const t = recipe(q.k).needs.find(n => !hasTool(n)); if (t) return 'needs a ' + IT[t].name; return sideSpot(b, dir).why || ''; }
// left and right as you see them on the screen, whichever way the house faces
const sideText = (b, dir) => (dir < 0) === !b.t ? 'On the left' : 'On the right', isBehind = dir => dir > 0;
function sideMenu(b) {
  const q = SIDE[b.k], m = recipe(q.k), L = b.t ? [1, -1] : [-1, 1]; return { title: 'Add a side room', text: 'A low room under its own roof, ' + fine(q.w) + ' by ' + fine(q.d) + ' paces' + (q.kg ? ', for ' + q.kg + ' kg more' : '') + '. An opening in the wall leads into it. It takes ' + hours(m.min * slow()) + ' of work, ' + Object.entries(m.use).map(([k, n]) => fine(n) + ' ' + many(k, n)).join(', ') + '.',
    rows: [...L.map(dir => { const why = whySide(b, dir); return row(q.k, sideText(b, dir), why || (isBehind(dir) ? 'behind the roof' : 'in full view'), !why, () => startSide(b, dir)); }), row('hand', 'Back', '', true, () => openBuilt(b))] };
}
const sideRow = b => { const n = wingsOf(b).length, w = bayOf(b); return row(SIDE[b.k].k, 'Add a side room', n > 1 ? 'one on each side' : w ? 'you are building one part' : n ? 'one of two is there' : '', n < 2 && !w, () => openList(() => sideMenu(b), b)); };
function startSide(b, dir) { const why = whySide(b, dir); if (why) { say(up1(why) + '.', 3); sound('no'); return false; } const s = sideSpot(b, dir), q = { id: S.nextId = (S.nextId || 0) + 1, k: SIDE[b.k].k, u: s.u, v: s.v, day: S.day, has: {}, of: b.id, dir, ...(b.t ? { t: 1 } : {}), site: { got: {}, min: 0 } }; S.built.push(q); raise(); fillSite(q); openList(() => siteMenu(q), q); save(); return true; }
function sideFrom(k) { const b = S.built.filter(q => q.k === SIDEOF[k] && covered(q) && edgeOf(q) < NEAR).sort((a, c) => edgeOf(a) - edgeOf(c))[0]; if (!b) { say('Stand near the ' + (k === 'cabin_side' ? 'cabin' : 'storage hut') + ' that gets a side room.', 3); sound('no'); return false; } openList(() => sideMenu(b), b); return true; }
function joinSide(w) { raise(); const b = houseOf(w); if (b === w) return; const f = floorIn(b), [u0, v0, u1, v1] = wingRect(b, w), ok = (u, v, r) => f.list.some(i => Math.hypot(f.X(i) - u, f.Y(i) - v) < r); if (solid(P.u, P.v) || roomAt(P.u, P.v) === b && !ok(P.u, P.v, .1)) [P.u, P.v] = doorOf(b); roomStep(); if (!ok((u0 + u1) / 2, (v0 + v1) / 2, .6)) say('Your furniture blocks the opening to the side room. Move a piece.', 7); }
for (const k in SIDEOF) BUILD[k] = { size: H.size[k], big: 1, live: 1, side: 1, joins: SIDEOF[k], look: sideLook, menu: b => b.site ? siteMenu(b) : BUILD[houseOf(b).k].menu(houseOf(b)), strips: sideStrips, wall: sideWalls };
// ---------- moving the house: would all of it fit there?
function standsAt(b, u, v, t) {
  const L = wingsOf(b).map(w => [w.k, ...own(b, w.u, w.v)]), q = { ...b, u, v, t: t ? 1 : 0 }; return without(b, () => canStand(b.k, u, v, t, b.x) || L.map(([k, a, c]) => canStand(k, ...out(q, a, c), t)).find(s => s) || '');
}
