// ---------- life around the house. Each thing stands for something you own: firewood and food in your stores, the old axe once you have a better one, moss on a house that has stood for weeks
// Drawings: tools/art_around.py. Nothing here takes up room or can be used; it is part of the picture of the house
const ROOFS = { hut: [53, 27, 1.35], cabin_base: [92, 20, 2] }, WOODPILE = [1, 25, 70], AGED = [20, 45], LARDER = ['onion', 'chestnut', 'peas', 'radish', 'barley', 'fish'];
// the house you live in: the last log cabin with a roof, else the last hut
const dwelling = () => S.built.filter(b => b.has.cabin_roof && !LIFTS(b)).pop() || S.built.filter(b => b.k === 'hut' && !b.site && !LIFTS(b)).pop() || null, LIFTS = b => !!LIFT && LIFT.has(b);
// the stores that belong to a house: what stands in it, what stands near it, and a storage hut whose range touches it
const storesBy = b => S.built.filter(q => q.store && !q.site && (q.room === b.id || Math.hypot(q.u - b.u, q.v - b.v) < (q.k === 'shed' ? Math.max(16, reachOf(q) + 2) : 16)));
function aroundOf(b) { // what there is to see at this house
  if (!ROOFS[b.k] || !covered(b) || LIFTS(b)) return null; const age = S.day - ((b.k === 'hut' ? b.day : b.has.cabin_roof) || S.day), o = { moss: AGED.filter(n => age >= n).length, wood: 0, onions: 0, food: '', axe: 0 }; if (b !== dwelling()) return o;
  const L = storesBy(b), n = k => L.reduce((a, q) => a + (q.store[k] || 0), 0), kg = Object.keys(H.wood).reduce((a, k) => a + n(k) * H.wood[k], 0); o.wood = WOODPILE.filter(w => kg >= w).length; o.onions = n('onion') >= 3 ? 1 : 0; o.axe = S.bag.stone_axe && S.bag.copper_axe ? 1 : 0;
  const best = LARDER.map(k => [n(k), k]).filter(q => q[0] >= 1).sort((a, b) => b[0] - a[0])[0]; o.food = best ? best[1] : ''; return o;
}
const aroundKey = b => { if (!ROOFS[b.k]) return ''; const m = aroundKey.memo.get(b); if (m && clock >= m[0] && clock - m[0] < .5) return m[1]; const o = aroundOf(b), s = o ? Object.values(o).join() : ''; aroundKey.memo.set(b, [clock, s]); return s; }; aroundKey.memo = new WeakMap();
const BESIDE = new WeakMap(); // what stands at a house, so that its light edge runs round it too
function aroundStrips(b, one) { one = { ...one, by: 1 };
  const q = aroundOf(b), o = [], whole = []; BESIDE.set(b, whole); if (!q) return o; const [U, V] = ownSize(b), cab = b.k === 'cabin_base', open = openRoof(b), t = b.t, wing = wingAt(b, -1), [W, Z] = [12 * area(b)[1] + 14 * area(b)[0], area(b)], line = nearLine(Z[0], Z[1]), more = open ? { inside: 1 } : {};
  const free = (a, c) => { const [u, v] = out(b, a, c), z = hgt(u, v); return Math.abs(z - hgt(b.u, b.v)) < 2 && !wet(ground(u, v)) && !solid(u, v) && !S.built.some(p => p !== b && p.room === undefined && !LIFTS(p) && Math.abs(p.u - u) < area(p)[0] / 2 + .3 && Math.abs(p.v - v) < area(p)[1] / 2 + .3); };
  const stand = (n, a, c) => { if (!F[n] || !free(a, c)) return; const [u, v] = out(b, a, c); const x = R(SX(u, v)), y = FY(u, v), z = hgt(u, v); o.push({ ...one, ...more, f: F[n], x, y, z }); whole.push({ f: F[n], x, y: y - z }); };
  const hang = (n, a, c, h) => { if (open || !F[n]) return; const [u, v] = out(b, a, c), x = R(SX(u, v)), [ax, ay, w, g, ox, oy] = F[n]; for (let i = 0; i < w; i += 3) { const m = Math.min(3, w - i), y = one.y + line(clamp(x - ox + i + m / 2 - one.x, 0, W)) + 3.6; o.push({ ...one, f: [ax + i, ay, m, g, ox - i, oy], x, y, z: one.z + h + y - FY(u, v) }); } };
  // a stack along the front (long = 0) or along the long wall (long = 1), from a to a + L in paces of the house itself
  const pile = (n, long, a) => { const D = .4, L = (long ? !t : t) ? 1.28 : 1.08, face = (long ? !t : t) ? 'L' : 'R', c = long ? -D : V + D + .06, p = (long ? t : t) ? a + L : a, mid = a + L / 2; if (!(long ? free(-D - .3, mid) : free(mid, c + .25))) return; const [u, v] = long ? out(b, c, p) : out(b, p, c), f = F['home_wood' + n + '_' + face]; whole.push({ f, x: R(SX(u, v)), y: FY(u, v) - one.z }); o.push(...cutUp(f, { ...one, x: R(SX(u, v)), y: FY(u, v) }, face === 'L' ? 12 * L : 14 * L, face === 'L' ? X => X * 8 / 12 : X => -X * 8 / 14, more)); };
  const face = t ? 'R' : 'L', [RZ, K, UC] = ROOFS[b.k], roofAt = a => RZ - K * Math.abs(a - UC);
  if (q.moss) { const M = [[-.22, .25, 1], [.25, .62, 2], [-.3, .85, 2], [.6, .18, 3], [-.1, .5, 3], [.95, .8, 3], [.05, .1, 2]].slice(0, q.moss > 1 ? 7 : 3); for (const [a, s, i] of M) hang('home_moss_roof' + i + '_' + face, a, .2 + s * (V - .4), roofAt(a) - 1); if (cab && !wing) for (const [s, i] of [[.3, 1], [.62, 2], [.9, 1]].slice(0, q.moss > 1 ? 3 : 1)) hang('home_moss_stone' + i + '_' + face, -.03, .65 + s * (V - 1), 3); }
  if (cab) { const c = V - 1.24; if (q.wood) { if (wing) pile(q.wood, 0, 2.85); else { pile(q.wood, 1, c); if (q.wood > 2 && !open) pile(2, 1, .72); } } const s = wing ? .55 : 3.3; if (q.onions) hang('home_onions', s, V + .1, 17); if (q.food) stand('home_basket_' + q.food, s, V + .42); if (q.axe) stand('home_block', wing ? 4.5 : .35, V + .7); }
  else { if (q.wood) pile(q.wood, 0, 1.92); if (q.onions) hang('home_onions', 1.88, V + .14, 15); if (q.food) stand('home_basket_' + q.food, .4, V + .42); if (q.axe) stand('home_block', -.45, V + .5); }
  return o;
}
