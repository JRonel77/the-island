// ---------- the log cabin: four parts you see grow, a room you walk into, and what stands in it. Also the mound, the kiln and the copper furnace
// The house is the drawing in tools/art_lodge.py: 4 by 4 tiles, and a strip of .65 behind it for the chimney. Its door faces you. Rooms and furniture: inside.js
const PARTS = ['cabin_walls', 'cabin_roof'];
const working = b => (b.jobs || []).length > 0 && b.jobs[0].t > now(), hearthOf = b => S.built.find(q => q.k === 'fireplace' && q.room === b.id);
Object.assign(BUILD, {
  mound: { size: H.size.mound, slots: 1, live: 1, tell: 'So little air gets in that the wood chars and does not burn.', look: b => !(b.jobs || []).length ? 'mound' : working(b) ? 'mound_on' : 'mound_open', menu: workMenu, smoke: b => working(b) ? [0, 0, 24] : null },
  kiln: { size: H.size.kiln, slots: 2, big: 1, live: 1, tell: 'The fire is below, the pots stand above it.', look: b => working(b) ? 'kiln_hot' : 'kiln', flame: b => working(b) ? [0, 0, 35, 'kiln'] : null, menu: workMenu, smoke: b => working(b) ? [0, 0, 47] : null },
  bowl_furnace: { r: .62, solid: [[0, 0, .42], [1.3, -.15, .3]], slots: 1, live: 1, tell: 'Copper melts at 1,085 degrees. Wood does not get there. Charcoal and bellows do.', flame: b => working(b) ? [.46, .46, 15, 'furnace'] : null, look: b => working(b) ? 'bowl_furnace_hot' + Math.floor(clock * 3) % 2 : S.bag.bellows ? 'bowl_furnace_b' : 'bowl_furnace', menu: workMenu, smoke: b => working(b) ? [.46, .46, 27] : null },
  cabin_base: { size: H.size.cabin_base, grid: 1, big: 1, live: 1, door: [.5, 1.02], warm: 'cabin', look: lodgeLook, menu: lodgeMenu, strips: roomStrips, wall: lodgeWalls, smoke: b => { const h = hearthOf(b); if (!h || !h.lit || h.site || openRoof(b)) return null; const [u, v] = out(b, 2, .32); return [u - b.u, v - b.v, 124]; }, flame: b => { const h = hearthOf(b); if (!h || !h.lit || h.site || !openRoof(b)) return null; const [u, v] = out(b, 2, 1.38); return [u - b.u, v - b.v, 2, 'hearth']; } },
  fireplace: { size: H.size.fireplace, big: 1, burns: 1, roof: 1, slot: [2, 1.25], stand: [2, 1.95], need: 'cabin_walls', look: () => 'hearth_box', strips: () => [], menu: fireMenu, same: 'campfire' }
});
// ---------- what you see of it
function lodgeLook(b) {
  const w = b.has.cabin_walls, go = b.part && b.site && b.site.min > 0, h = hearthOf(b), c = !h ? '' : !h.site ? 'c' : h.site.min > 0 ? 'h' : '', lit = c === 'c' && h.lit;
  const x = longer(b), name = n => F[n + x] ? n + x : n.replace(/h$/, '') + x; if (w && openRoof(b)) return name(lit ? 'cabin_inf0' : 'cabin_in' + c); return b.has.cabin_roof ? name('cabin3' + c + (lit ? '_lit' : '')) : w ? (b.part === 'cabin_roof' && go ? 'cabin2r' : 'cabin2') + c : go ? 'cabin1w' : 'cabin1';
}
function lodgeWalls(b) { // round logs you bump into, and a door you do not. A side room has an opening of its own
  const [U, V] = ownSize(b), { V0, D: [D0, D1] } = ROOM.cabin_base, o = [], r = .18, add = (u, v, q = r) => o.push([...out(b, u, v), q]); if (!b.has.cabin_walls) return null;
  for (let u = r; u <= U - r + .01; u += .28) { add(u, V0 + r); if (u < D0 - .1 || u > D1 + .1) add(u, V - r); } add(D0 - .1, V - r); add(D1 + .1, V - r); for (const [w, u] of [[wayOf(b, -1), r], [wayOf(b, 1), U - r]]) { if (w) { add(u, w[0] - .1); add(u, w[1] + .1); } for (let v = V0 + r; v <= V - r + .01; v += .28) if (!w || v < w[0] - .1 || v > w[1] + .1) add(u, v); } for (let u = 1.45; u < 2.7; u += .28) add(u, .3); return o;
}
// a flame that stands on a kiln or a furnace, or in the open fireplace of the house
function flamesOn(S2) { for (const b of S.built) { const f = BUILD[b.k].flame, q = f && (!b.site || b.part) ? f(b) : null; if (!q || Math.hypot(b.u - P.u, b.v - P.v) > 30) continue; const u = b.u + q[0], v = b.v + q[1]; const near = { hearth: 1, kiln: 18 }[q[3]] || 9; S2.push({ y: FY(u, v) + near, x: R(SX(u, v)), z: hgt(b.u, b.v) + q[2] + near, f: F['flame_' + q[3] + burnAt(b, 12)], top: 60 }); } }
// your shadow on the floor of the room
function floorShade(x, flat, z) { const [ax, ay, w, h, ox, oy] = F.sh_os, x0 = x - ox - cam.x, y0 = R(flat - z) - oy - cam.y; for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) if (AT[(ay + j) * AW + ax + i] !== 255 && x0 + i >= 0 && x0 + i < VW && y0 + j >= 0 && y0 + j < VH) { const o = (y0 + j) * VW + x0 + i; B[o] = D.shade[B[o]]; } }
const onHouse = k => PARTS.includes(k) || !!(BUILD[k] && (BUILD[k].slot || BUILD[k].furn));
// ---------- building it, part by part
const nearLodge = need => S.built.find(b => b.k === 'cabin_base' && (!b.site || b.part) && (!need || b.has[need]) && edgeOf(b) < NEAR) || null;
const nextPart = b => b.site ? '' : PARTS.find(k => !b.has[k]) || '';
// why a part or a piece of furniture cannot go in yet; empty when it can
function whyPart(k) {
  if (FURN[k]) return whyFurn(k);
  const m = recipe(k), slot = BUILD[k] && BUILD[k].slot, b = nearLodge(slot ? BUILD[k].need : k === 'cabin_roof' ? 'cabin_walls' : ''); if (!b) return slot || k === 'cabin_roof' ? 'needs ' + (slot ? BUILD[k].need === 'cabin_roof' ? 'a cabin with a roof' : 'the walls of a cabin' : 'the walls of a cabin') + ' near by' : 'needs the stone base of a cabin near by';
  if (slot ? S.built.some(q => q.k === k && q.room === b.id) : b.has[k]) return 'done'; if (!slot && b.site) return 'finish the other part first'; const t = m.needs.find(q => !/^cabin/.test(q) && !hasTool(q)); return t ? 'needs a ' + IT[t].name : '';
}
function startPart(k) { // walls and roof go on the house itself
  const why = whyPart(k); if (why) { say(up1(why) + '.', 3); sound('no'); return false; } const b = nearLodge(); b.part = k; b.site = { got: {}, min: 0 }; raise(); fillSite(b); openList(() => siteMenu(b), b); save(); return true;
}
function putInside(m) { // the hearth has its place in the room, furniture goes where you want it
  if (FURN[m.k]) return startFurn(m);
  const why = whyPart(m.k); if (why) { say(up1(why) + '.', 3); sound('no'); return false; } const c = nearLodge(BUILD[m.k].need), q = BUILD[m.k], spot = out(c, ...q.slot); if (!q.big && !most(m)) { sound('no'); return false; } if (P.room === c) { const [U, V] = area({ k: m.k, t: c.t }); if (Math.abs(P.u - spot[0]) < U / 2 + .2 && Math.abs(P.v - spot[1]) < V / 2 + .2) [P.u, P.v] = out(c, ...q.stand); } const had = S.built.length, ok = construct(m, ...spot, b => { b.room = c.id; }, c.t); if (q.big && S.built.length > had) openList(() => siteMenu(S.built[S.built.length - 1]), S.built[S.built.length - 1]); return ok;
}
function lodgeMenu(b) {
  const k = nextPart(b), h = hearthOf(b), rows = [], part = q => { const m = recipe(q), why = whyPart(q); return row(q, { cabin_walls: 'Raise the log walls', cabin_roof: 'Put on the roof', fireplace: 'Build the fireplace' }[q], why || R(m.min / 60) + ' h, ' + Object.entries(m.use).map(([a, n]) => fine(n) + ' ' + many(a, n)).join(', '), !why, () => BUILD[q] ? putInside(m) : startPart(q)); };
  if (k) rows.push(part(k)); if (b.has.cabin_walls && !h) rows.push(part('fireplace')); if (b.has.cabin_walls) rows.push(goRow(b)); if (b.has.cabin_roof && !b.site && BAY.cabin_base) rows.push(sideRow(b)), rows.push(bayRow(b)); const s = homeScore(b);
  return { title: b.has.cabin_roof ? 'Log cabin' : 'Log cabin, being built', text: b.has.cabin_roof ? 'Your home. ' + scoreText(s) : b.has.cabin_walls ? 'The walls stand. Rain still falls in.' : 'The stone base is ready.', rows };
}
function tableMenu(b) {
  const L = Object.keys(H.eat).filter(k => IT[k] && count(k) >= 1); return { title: title(b.k), text: L.length ? 'Sit down and eat. What lies in the chest is on the table too.' : 'Nothing to eat in the house.', rows: L.map(k => row(k, eatText(k) + ' (' + fine(count(k)) + ')', gives(k), H.eat[k][0] ? S.need.food < 97 : S.need.water < 97, () => eatHere(k))).concat(furnRows(b)) };
}
// smoke from a chimney, a mound or a kiln
function chimneys(dt) { for (const b of S.built) { const f = BUILD[b.k].smoke, q = f && !b.site || f && b.part ? f(b) : null; if (!q || Math.hypot(b.u - P.u, b.v - P.v) > 24) continue; if (puffDue(b, dt, 3.6)) { const u = b.u + q[0], v = b.v + q[1]; smokeUp('puff', SX(u, v), FY(u, v) - hgt(b.u, b.v) - q[2], rnd(3.2, 4.2)); } } smoulder(dt); }
// smoke rises in puffs, one after the other. They swell, drift with the wind, and swing from side to side further the higher they are, so the whole column curls
const puffDue = (b, dt, n) => { const t = (DUE.get(b) || 0) - dt * n; if (t > 0) { DUE.set(b, t); return false; } DUE.set(b, rnd(.75, 1.25)); return true; }, DUE = new WeakMap(), wind = () => 3 + 2.4 * Math.sin(clock * .13) + 1.2 * Math.sin(clock * .41);
function smokeUp(kind, x, y, d, vy = -12) { parts.push({ x: x + rnd(-.8, .8), y, vx: wind(), vy: vy * rnd(.92, 1.08), g: 1.6, t: 0, d, puff: kind + Math.floor(rnd(0, 3)), at: clock }); }
function drawPuff(p) { const f = F[p.puff + '_' + Math.min(7, Math.floor(p.t / p.d * 8))], x = R(p.x + Math.sin(p.at * 2.5 - p.t * .7) * Math.min(6, p.t * p.t * 1.6)) - f[4] - cam.x, y = R(p.y) - f[5] - cam.y; for (let j = 0; j < f[3]; j++) { const q = y + j; if (q < 0 || q >= VH) continue; for (let i = 0; i < f[2]; i++) { const c = AT[(f[1] + j) * AW + f[0] + i]; if (c !== 255 && x + i >= 0 && x + i < VW) B[q * VW + x + i] = c; } } }
// a fire in the open: thin smoke and now and then a spark
function smoulder(dt) { for (const b of S.built) { if (!b.lit || b.site || b.room !== undefined || Math.hypot(b.u - P.u, b.v - P.v) > 26) continue; const x = SX(b.u, b.v), y = FY(b.u, b.v) - hgt(b.u, b.v), low = b.fuel < 1; if (puffDue(b, dt, low ? 1.6 : 2.6)) smokeUp('wisp', x + rnd(-1.5, 1.5), y - (low ? 9 : 21), rnd(1.7, 2.5), -14); if (!low && Math.random() < dt * 2.2) parts.push({ x: x + rnd(-4, 4), y: y - rnd(12, 20), vx: rnd(-5, 9), vy: rnd(-34, -20), g: 6, c: pick(['or4', 'or5', 'or2']), t: 0, d: rnd(.4, 1), s: 1 }); } }
// at night the window of a warm house shows its light
function lamp(b) { const c = b.room === undefined ? null : lodgeOf(b); if (!c || openRoof(c) || !c.has.cabin_walls) return false; for (const at1 of panes(c)) { const x = R(SX(...at1)) - cam.x, y = R(FY(...at1) - hgt(c.u, c.v)) - cam.y - 20; for (let j = -13; j <= 14; j++) for (let i = -14; i <= 14; i++) { const p = x + i, q = y + j; if (p < 0 || q < 0 || p >= VW || q >= VH) continue; const v = B[q * VW + p], d = Math.hypot(i / 14, j / 13) + (bayer[(q & 3) * 4 + (p & 3)] - 8) / 60; const n = v === C.or3 || v === C.or4 ? 2 : d < 1 ? 1 : 0; if (n > GLOW[q * VW + p]) GLOW[q * VW + p] = n; } } return true; }
// while a room is open, a building that stands in front of it must not hide it
function inFront(b, x, top, w) { const r = P.room || P.place && P.place.room; if (mode !== 'play' || !r || b === r) return false; return [r, ...wingsOf(r)].some(r => { const f = F[lookOf(r)], [cu, cv] = corner(r), a = SX(cu, cv) - f[4], y = FY(cu, cv) - hgt(r.u, r.v) - f[5]; return FY(b.u, b.v) > FY(r.u, r.v) && x + w > a + 8 && x < a + f[2] - 8 && top < y + f[3] - 6; }); }
