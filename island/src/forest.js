// ---------- the forest: every tree can be felled. What comes back, when and where: tools/island_regrow.py
// A stump of a broadleaved tree sends up shoots. A conifer or an old beech needs a seed, and seeds come from living trees near by. Dig the stump out and the ground is yours for good.
const WOODS = D.grow, isTree = o => !!o.r && (o.k in WOODS.shoots || o.k in WOODS.seed || WOODS.never.includes(o.k)), hewn = o => o.k === 'vine' ? S.hew[o.id] : S.got[o.id], kin = o => WOODS.family[o.k] || o.k, alive = o => hewn(o) === undefined && !S.dug[o.id];
const stumpOf = o => 'c_' + (o.k === 'windpine' ? 'pine' : o.k), NEEDLES = { pine: 1, windpine: 1, cedar: 1, fir: 1 }, treeName = o => ({ shrub: 'bush', scrub: 'bush', vine: 'tree', chestnut: 'chestnut', giant: 'old cedar', greatoak: 'old oak', windpine: 'pine' })[o.k] || o.k;
const barkFall = o => F[o.k === 'vine' ? 'c_vine' : WHAT[o.k].left];
let stands = null, rooted = null;
// what stands on the place of a tree today
function dressTree(o) {
  if (o.k === 'fallen' && S.dug[o.id]) { [o.f, o.sh, o.w, o.tree] = o.was; o.cut = o.hide = true; clearGround(o); return true; } if (!isTree(o)) return false; clearGround(o); o.young = 0;
  if (S.dug[o.id]) { [o.f, o.sh, o.w, o.tree] = o.was; o.cut = o.hide = true; o.g = 0; return true; } const d = hewn(o); if (d === undefined) return false;
  const a = WOODS.shoots[o.k], b = WOODS.seed[o.k], back = () => { delete S[o.k === 'vine' ? 'hew' : 'got'][o.id]; delete S.sown[o.id]; delete S.hp[o.id]; return false; }; let t = 0; if (a) { t = (S.day - d) / a; if (t >= 1) return back(); } else if (b && S.sown[o.id] !== undefined) { t = (S.day - S.sown[o.id]) / b; if (t >= 1) return back(); t = Math.max(t, .001); }
  [o.f, o.sh, o.w, o.tree] = o.was; const i = (R(o.u * 64) + R(o.v * 64)) % 2, y = 'y_' + (o.k === 'windpine' ? 'pine' : o.k), young = F[y + i] || F[y]; o.hide = !!o.under; o.cut = true; o.g = 0; o.w = null; o.tree = false; o.sh = F.sh_om; o.f = F[stumpOf(o)];
  if (a && t > .45 && young) { o.f = young; o.young = 2; } else if (a && t > .1 && F[stumpOf(o) + '_shoots']) o.f = F[stumpOf(o) + '_shoots']; else if (b && t > .4) { o.f = young; o.young = 2; } else if (b && t) { o.f = F[NEEDLES[o.k] ? 's_needle' : 's_leaf']; o.young = 1; } return true;
}
// a dug-out place no longer blocks your feet or your walls
function clearGround(o) { const k = (o.v | 0) * 200 + (o.u | 0), L = solids.get(k); if (!L) return; if (!rooted) rooted = new Map(); if (!rooted.has(o)) rooted.set(o, L.find(q => !q[3] && q[0] === o.u && q[1] === o.v)); const e = rooted.get(o), i = L.indexOf(e); if (!e) return; if (S.dug[o.id]) { if (i >= 0) L.splice(i, 1); } else if (i < 0) L.push(e); }
function forestBegin() { for (const k of ['dug', 'sown', 'hew', 'grub']) if (!S[k]) { S[k] = {}; if (k === 'sown') for (const L of spots.values()) for (const o of L) if (o.k in WOODS.seed && S.got[o.id] !== undefined) S.sown[o.id] = S.got[o.id] + Math.round(1 / WOODS.full); } }
// every tree that needs a seed, with the trees of its family around it and how much seed each of them sends
function standsOf() {
  if (stands) return stands; stands = []; const fam = {}, sum = {}; for (const L of spots.values()) for (const o of L) if (o.k in WOODS.seed || o.k === 'giant') (fam[kin(o)] = fam[kin(o)] || []).push(o);
  for (const k in fam) { let s = 0; for (const o of fam[k]) { const near = fam[k].filter(q => q !== o).map(q => [q, Math.exp(-Math.hypot(q.u - o.u, q.v - o.v) / WOODS.reach)]); const w = near.reduce((a, q) => a + q[1], 0); s += w; if (o.k in WOODS.seed) stands.push({ o, near: near.filter(q => q[1] > .002), fam: k }); } sum[k] = s / fam[k].length; } for (const q of stands) q.full = sum[q.fam]; return stands;
}
const seedChance = q => WOODS.full * Math.min(1, q.near.reduce((a, [t, w]) => a + (alive(t) ? w : 0), 0) / q.full) + WOODS.far;
const lot = (s, d) => { let h = (S.seed * 2654435761 ^ d * 40503) >>> 0; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0; h = Math.imul(h ^ h >>> 15, 2246822507) >>> 0; h = Math.imul(h ^ h >>> 13, 3266489909) >>> 0; return ((h ^ h >>> 16) >>> 0) / 4294967296; };
function forestDay() { for (const q of standsOf()) { const o = q.o; if (S.got[o.id] === undefined || S.sown[o.id] !== undefined || S.dug[o.id] || lot(o.id, S.day) >= seedChance(q)) continue; S.sown[o.id] = S.day; if (!o.fall) dress(o); } }

// ---------- the shovel
const DIGOUT = { shrub: D.clear.bush.dig, scrub: D.clear.bush.dig, bamboo: 20, camellia: 30, alder: 35, mulberry: 35, vine: 35, pine: 45, windpine: 45, fir: 45, willow: 50, oak: 60, beech: 60, cedar: 75, chestnut: 90, greatoak: 360, giant: 480 };
const digMin = o => o.young === 1 ? 5 : o.young === 2 ? Math.min(20, DIGOUT[o.k]) : DIGOUT[o.k], rootWood = o => o.young ? 1 : o.k === 'bamboo' ? 0 : Math.min(20, R(DIGOUT[o.k] / 15));
// a cut place you can still do something with: dig out what is left, or fell the tree under the vines
const stumpUse = o => !o.cut || o.hide || o.fall || !isTree(o) && !isBush(o) || S.dug[o.id] ? '' : o.k === 'vine' && hewn(o) === undefined && !isHeap(o) ? S.bag.stone_axe ? 'fell' : '' : S.bag.shovel ? 'dig' : '';
function stumpsNear(u, v, r) { const o = []; for (let b = (v - r) | 0; b <= v + r; b++) for (let a = (u - r) | 0; a <= u + r; a++) for (const q of spots.get(b * 200 + a) || []) if (q.cut && stumpUse(q) && Math.hypot(q.u - u, q.v - v) < r) o.push(q); return o; }
const stumpWord = o => { if (stumpUse(o) === 'fell') return { s: WHAT.vinetree.do + '   ' + R(cost(WHAT.vinetree) * slow()) + ' min', ok: true }; const m = (digMin(o) - (S.grub[o.id] || 0)) * slow(); return { s: 'Dig out the ' + (o.young ? 'young ' + treeName(o) : treeName(o) === 'tree' || o.k === 'bamboo' ? 'roots' : isBush(o) ? 'bush' : treeName(o) + ' stump') + '   ' + (m >= 90 ? hours(m) : R(m) + ' min'), ok: true }; };
function digOut(o) { // long digging goes in turns of an hour
  const all = digMin(o), left = all - (S.grub[o.id] || 0), w = Math.min(60, left); look(o.u - P.u, o.v - P.v); P.act = { kind: 'dig', t: 0, d: clamp(.9 + w * .03, 1.1, 2.6), min: w * slow(), hard: 1, done() {
    S.grub[o.id] = (S.grub[o.id] || 0) + w; sound('cut'); chips(12, SX(o.u, o.v), FY(o.u, o.v) - hgt(o.u, o.v) - 4, ['rp1', 'or0', 'wl2', 'bk1']); if (S.grub[o.id] < all - .1) { if (tired()) say('You are too worn out to go on. What you have dug stays dug.', 4); else digOut(o); return; }
    const n = rootWood(o) + (isBush(o) && !o.cut ? CLEAR.bush.sticks : 0); delete S.grub[o.id]; delete S.sown[o.id]; delete S.hp[o.id]; delete S.got[o.id]; delete S.hew[o.id]; S.dug[o.id] = S.day; dress(o); if (n) layNear('stick', n, o); sound(isBush(o) ? 'cut' : 'fall'); if (!S.did.dug && !isBush(o)) { S.did.dug = S.day; say('The ground is free. Nothing grows back here, so you can build on it or dig a bed.', 6); } } }; return true;
}
// said when you want to build or dig where a tree stands or stood
function inTheWay(u, v) { let b = null, bd = 1.3; for (const L of [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => spots.get(((v | 0) + (i / 3 | 0) - 1) * 200 + (u | 0) + i % 3 - 1))) for (const o of L || []) if ((isTree(o) || isRock(o)) && !S.dug[o.id]) { const d = Math.hypot(o.u - u, o.v - v) - o.r; if (d < .12 && d < bd) { bd = d; b = o; } } let q = null; if (!b) for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) for (const c of solids.get(((v | 0) + j) * 200 + (u | 0) + i) || []) if (c[3] && Math.hypot(c[0] - u, c[1] - v) < c[2] + .15) q = c[3]; if (q) return 'The ' + roomName(q) + ' is in the way.'; return !b ? 'Something is in the way.' : isRock(b) ? 'A rock is in the way. ' + (S.bag.shovel ? 'Dig it out.' : 'You need a shovel.') : b.cut && hewn(b) !== undefined ? 'A stump is in the way. ' + (S.bag.shovel ? 'Dig it out.' : 'You need a shovel.') : 'A tree is in the way.'; }
