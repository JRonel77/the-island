// ---------- one set of rules for every window with rows
// a box is something you can press, gold is the one E presses, no box means: only to know, or not now and why
// a row: icon, text, note, ok, fn. More words for it:
//   g, gn   the heading it stands under, and a few words at its right end
//   lay     'card' and 'cell' stand side by side (of: how many in a line), 'half' two in a line, 'tail' at the right end of the row before it, 'foot' at the bottom, always in the same place
//   head    what a card or a cell says, sub: the line under it. bar: how far it is, 0 to 1. main: E starts here. brief: a shorter note for narrow windows
// for a finger everything you press is a third higher
const ROWH1 = { row: 18, no: 15, fact: 13, card: 27, cell: 27, half: 18, head: 13 }, ROWH2 = { row: 24, no: 20, fact: 13, card: 33, cell: 33, half: 24, head: 15 }, BH = () => touch ? 23 : 17;
const startsAt = L => { let i = L.findIndex(r => r.main && r.ok); if (i < 0) i = L.findIndex(r => r.ok && r.lay !== 'foot'); return i < 0 ? Math.max(0, L.findIndex(r => r.ok)) : i; };
function openList(make, at) { if (mode !== 'play' || fade || P.hop) return; const q = make(); menu = { kind: 'list', make, sel: startsAt(q.rows), off: 0, hit: [], at }; K.clear(); fast = false; sound('open'); }
const under1 = (g, L, gn) => L.map(r => ({ g, ...(gn ? { gn } : {}), ...r }));

// where each row goes, counted from the top of the part that scrolls
function layRows(rows, w) {
  const ROWH = touch ? ROWH2 : ROWH1, at = [], foot = [], flow = []; let y = 0, g = '', line = null; const shut = () => { if (line) y += line.h; line = null; };
  rows.forEach((r, i) => {
    if (r.lay === 'foot') { foot.push(i); return; }
    const kind = r.lay || (!r.fn ? 'fact' : r.ok ? 'row' : 'no');
    if ((r.g || '') !== g) { shut(); g = r.g || ''; if (g) { if (y) y += 4; flow.push({ say: g, note: r.gn || '', y }); y += ROWH.head; } }
    if (kind === 'tail' && at[i - 1]) { const p = at[i - 1], W = R(w * .36); p.w = w - W - 3; at[i] = { x: w - W, y: p.y, w: W, h: p.h, kind: r.ok ? 'row' : 'no' }; return; }
    if (['card', 'cell', 'half'].includes(kind)) { const of = kind === 'half' ? 2 : r.of || 2; if (!line || line.kind !== kind || line.n >= of) { shut(); line = { kind, n: 0, h: ROWH[kind] }; } const cw = Math.floor((w - 3 * (of - 1)) / of); at[i] = { x: line.n * (cw + 3), y, w: line.n === of - 1 ? w - line.n * (cw + 3) : cw, h: ROWH[kind] - (kind === 'half' ? 1 : 3), kind }; line.n++; return; }
    shut(); const H = ROWH[kind]; at[i] = { x: 0, y, w, h: H - 1, kind }; y += H;
  });
  shut(); return { at, foot, flow, h: y };
}
const cutTo = (s, w) => { if (width(s) <= w) return s; while (s.length > 1 && width(s + '..') > w) s = s.slice(0, -1); return s.replace(/[ ,]+$/, '') + '..'; };
function faded(k, x, y, c = 'wh2') { iconFit(k, x, y); if (F['i_' + k]) for (let b = -7; b < 8; b++) for (let a = -8 + (b & 1); a < 9; a += 2) rect(c, x + a, y + b, 1, 1); }
function tickAt(x, y) { for (const [i, j] of [[0, 2], [1, 3], [2, 4], [3, 3], [4, 2], [5, 1], [6, 0]]) rect('gr0', x + i, y + j, 1, 2); }

function drawList() {
  if (menu.amt) return drawAmount(); const q = menu.make(); if (q.grid) return drawStore(q);
  const W = Math.min(VW - 6, 268), w = W - 27, t = lines(q.text || '', W - 34).filter(s => s), rows = q.rows, L = layRows(rows, w), recipes = rows.filter(r => r.need), det = recipes.length ? 25 + 13 * Math.max(...recipes.map(r => Math.ceil(r.need.length / 2))) : 0;
  let fw = 0, fl = 0; const fat = L.foot.map(i => { const b = width(rows[i].text) + (F['i_' + rows[i].icon] ? 28 : 14); if (fw && fw + b > w) { fw = 0; fl++; } const o = [i, fw, fl, b]; fw += b + 4; return o; }); const bh = BH(), fh = L.foot.length ? 8 + (fl + 1) * (bh + 2) : 0, head = 31 + t.length * 11 + (q.gauge ? 11 : 0) + (t.length || q.gauge ? 5 : 0);
  // while it is open it may grow but does not shrink, so that nothing jumps away under the mouse
  const want = head + L.h + det + fh + 13, HH = menu.hh = Math.min(VH - 8, Math.max(menu.hh && menu.hw === W ? menu.hh : 0, 96, want)), x = (VW - W) >> 1, y = (VH - HH) >> 1, x0 = x + 13; menu.hw = W; menu.box = [x, y, W, HH]; menu.hit = []; menu.rows = rows; menu.cells = []; menu.shown = [];
  nine('ui_panel', x, y, W, HH, 10); text(q.title, x + 16, y + 14, 'rp0'); text('×', x + W - 20, y + 14, 'rp0'); if (hutsHere().length && recipes.length) { const s = 'Storage in range'; if (width(q.title) + width(s) + 66 < W) { text(s, x + W - 28 - width(s), y + 14, 'ta0'); icon('shed', x + W - 38 - width(s), y + 17); } } rect('wh0', x + 15, y + 25, W - 30, 1); t.forEach((l, i) => text(l, x + 17, y + 31 + i * 11, 'ln2'));
  if (q.gauge) { const b = y + 31 + t.length * 11, n = R((W - 36) * clamp(q.gauge, 0, 1)); rect('ln0', x + 17, b, W - 34, 7); rect('ws0', x + 18, b + 1, W - 36, 5); if (n) { rect('or4', x + 18, b + 1, n, 5); rect('or2', x + 18, b + 5, n, 1); } }
  menu.sel = clamp(menu.sel, 0, Math.max(0, rows.length - 1)); const y0 = y + head, y1 = y + HH - 11 - fh - det, room = Math.max(18, y1 - y0), most_ = Math.max(0, L.h - room); menu.scroll = most_;
  { const a = L.at[menu.sel]; if (menu.seen !== menu.sel && a) { const top = a.y < 20 ? 0 : a.y; if (top < menu.off) menu.off = top; if (a.y + a.h > menu.off + room) menu.off = a.y + a.h - room; } menu.seen = menu.sel; menu.off = clamp(R(menu.off || 0), 0, most_); }
  const moved = mouse.on && (menu.mx !== mouse.x || menu.my !== mouse.y), over = (a, b, c, d) => mouse.x >= a && mouse.x < a + c && mouse.y >= b && mouse.y < b + d; if (menu.mx === undefined && !touch) { menu.mx = mouse.x; menu.my = mouse.y; } const inside = (Y, h) => Y >= 0 && Y + h <= room + 1;
  const press = (i, a, b, c, d) => menu.hit.push([a, b, c, d, () => { menu.sel = menu.seen = i; if (rows[i].need && !rows[i].ok) menu.told = menu.pin = i; else menu.pin = -1; run(rows[i]); }, i]);
  rows.forEach((r, i) => { const a = L.at[i]; if (!a || !(r.fn || r.need)) return; menu.cells[i] = [x0 + a.x, a.y, a.w, a.h]; const Y = a.y - menu.off; if (inside(Y, a.h)) { press(i, x0 + a.x, y0 + Y, a.w, a.h); if (moved && menu.mx !== undefined && over(x0 + a.x, y0 + Y, a.w, a.h)) { menu.sel = menu.seen = i; } } });
  fat.forEach(([i, a, l, b]) => { menu.cells[i] = [x0 + a, L.h + 40 + l * 19, b, 17]; const Y = y + HH - 11 - fh + 7 + l * (bh + 2); menu.shown[i] = true; press(i, x0 + a, Y, b, bh); if (moved && menu.mx !== undefined && over(x0 + a, Y, b, bh)) menu.sel = menu.seen = i; }); if (mouse.on) { menu.mx = mouse.x; menu.my = mouse.y; }
  L.flow.forEach(h => { const Y = h.y - menu.off; if (!inside(Y, 12)) return; const b = y0 + Y; headAt(h.say, x0 + 3, b + 2, w - 5, h.note); });
  rows.forEach((r, i) => { const a = L.at[i]; if (!a) return; const Y = a.y - menu.off; menu.shown[i] = inside(Y, a.h); if (menu.shown[i]) drawRow(r, x0 + a.x, y0 + Y, a.w, a.h, a.kind, i === menu.sel); });
  fat.forEach(([i, a, l, b]) => { const r = rows[i], Y = y + HH - 11 - fh + 7 + l * (bh + 2), ic = F['i_' + r.icon], on = i === menu.sel; if (r.ok) nine(on ? 'ui_slot_on' : 'ui_btn', x0 + a, Y, b, bh, 5); else if (on) rect('wh1', x0 + a, Y, b, bh); if (ic) iconFit(r.icon, x0 + a + 11, Y + (bh >> 1)); text(r.text, x0 + a + (ic ? 20 : 7), Y + ((bh - 7) >> 1), r.ok ? 'ln2' : 'ta0'); }); if (fh) rect('wh0', x + 15, y + HH - 11 - fh + 2, W - 30, 1);
  if (most_ > 0) { const n = Math.max(12, R(room * room / L.h)), p = R((room - n) * menu.off / most_), X0 = x0 + w + 1; rect('wh0', X0, y0, 2, room); rect('wl2', X0, y0 + p, 2, n); if (menu.off > 0) menu.hit.push([X0 - 8, y0 - 6, 20, 16, () => { menu.off -= room - 24; }, -1]); if (menu.off < most_) { const a = x + (W >> 1); for (let i = 0; i < 4; i++) rect('rp0', a - 3 + i, y1 + 1 + i, 7 - 2 * i, 1); menu.hit.push([a - 22, y1 - 3, 44, 12, () => { menu.off += room - 24; }, -1]); } }
  if (det) drawNeeds(rows, x + 17, y + HH - 11 - fh - det, W - 34);
}
function drawRow(r, x, y, w, h, kind, on) {
  const bold = r.ok && r.fn;
  if (kind === 'card' || kind === 'cell') {
    if (bold) nine(on ? 'ui_slot_on' : 'ui_btn', x, y, w, h, 5); else { const c = on && r.fn ? 'wl2' : 'wh0'; rect(c, x + 1, y, w - 2, 1); rect(c, x + 1, y + h - 1, w - 2, 1); rect(c, x, y + 1, 1, h - 2); rect(c, x + w - 1, y + 1, 1, h - 2); }
    const ic = F['i_' + r.icon]; if (ic) (bold || kind === 'card' ? iconFit : faded)(r.icon, x + 12, y + (h >> 1) - (r.num >= 1 ? 3 : 0)); const t0 = y + ((h - 16) >> 1); if (r.num >= 1) rim(fine(Math.floor(r.num)), x + 12 - (width(fine(Math.floor(r.num))) >> 1), y + h - 10, 'wh3', 'ln0'); const a = x + (ic ? 23 : 7), room = w - (a - x) - 4; text(cutTo(r.head || r.text, room), a, r.sub || r.bar !== undefined ? t0 : y + ((h - 7) >> 1), bold || ic && kind === 'card' ? 'ln2' : 'ta0'); if (r.bar !== undefined) { const n = Math.min(room - 2, w < 90 ? 20 : 34); rect('ln0', a, t0 + 11, n, 5); rect('ws0', a + 1, t0 + 12, n - 2, 3); rect('te1', a + 1, t0 + 12, R((n - 2) * clamp(r.bar, 0, 1)), 3); text(cutTo(r.sub, room - n - 3), a + n + 3, t0 + 9, 'ta0'); } else if (r.sub) text(cutTo(r.sub, room), a, t0 + 9, bold ? r.good ? 'pl0' : 'ta0' : r.fn && !r.ok ? 'rp0' : 'ta0'); return;
  }
  const mid = y + (h >> 1), ty = y + ((h - 7) >> 1), bar = r.icon && r.icon.startsWith('b_') && S.need[r.icon.slice(2)] !== undefined && !r.fn && !r.g; if (bold) nine(on ? 'ui_slot_on' : 'ui_btn', x, y, w, h, 5); else if (on && (r.fn || r.need)) { rect('wh1', x, y, w, h); rect('wl2', x, y, 2, h); }
  iconFit(r.icon, x + 11, mid); const pad = r.icon ? Math.max(21, icW(r.icon)) : bold ? 7 : 4; text(r.text, x + pad, ty, r.fn && !r.ok ? 'ta0' : 'ln2'); if (bar) meter(r.icon.slice(2), x + 58, mid - 3, Math.min(60, w - 74 - width(r.note)), 7);
  const space = w - pad - 6 - width(r.text) - 6, bare = r.note && r.need && !r.ok ? r.note.replace(/^needs /, '') : '', miss = r.need && !r.ok && !r.full ? r.need.filter(o => !o.ok) : null, right = x + w - 6; if (r.done) { tickAt(right - 8, mid - 3); }
  const say1 = [r.note, r.brief, bare].find(s => s && width(s) <= space - (r.done ? 12 : 0)); if (say1) text(say1, right - width(say1) - (r.done ? 12 : 0), ty, r.fn && !r.ok ? 'rp0' : bold ? 'ln3' : 'ta0');
  else if (miss && miss.length) { let a = right; for (const o of miss.slice().reverse()) { const n = o.n ? fine(o.n) : ''; if (n) { a -= width(n); text(n, a, ty, 'rp0'); a -= 2; } const f = F['i_' + o.k]; a -= f ? f[2] : 0; iconFit(o.k, a + (f ? f[2] >> 1 : 0), mid); a -= 5; } const s = 'needs'; if (right - a + width(s) < space) text(s, a - width(s) + 2, ty, 'rp0'); }
  else if (r.note && space > 40) text(cutTo(r.note, space), right - width(cutTo(r.note, space)), ty, r.fn && !r.ok ? 'rp0' : 'ta0');
}
// the strip below: what the recipe you are on takes, how much of it you have, and a way to what is missing
function drawNeeds(rows, x, y, w) {
  const cur = rows[menu.sel]; if (cur && cur.need && !(menu.pin >= 0 && rows[menu.pin] && rows[menu.pin].need)) menu.told = menu.sel; const r = rows[menu.pin >= 0 ? menu.pin : menu.told]; rect('wh0', x - 2, y + 3, w + 4, 1); if (!r || !r.need) { text(touch ? 'Tap a row to see what it takes.' : 'Point at a row to see what it takes.', x, y + 9, 'ta0'); return; }
  const m = r.m, half = Math.ceil(r.need.length / 2), cw = (w >> 1) - 3; let s = hours((m.min + (waits(m) ? 0 : m.wait * 60)) * slow()) + ' of work' + (waits(m) ? ', then ' + hours(m.wait * 60) : ''); const name = title(m.k) + (m.n > 1 ? ' ×' + m.n : ''); if (width(name) + width(s) + 10 > w) s = s.replace(' of work', ''); text(name, x, y + 8, 'rp0'); text(s, x + w - width(s), y + 8, 'ta0');
  r.need.forEach((o, i) => { const to = !o.ok && D.make.find(q => q.k === o.k && q.page); needCell(o, x + (i >= half ? cw + 6 : 0), y + 20 + i % half * 13, cw, to && (() => { openBag('make'); if (menu) { menu.page = openBag.page = to.page; menu.sel = pageOf(to.page).indexOf(to); } })); });
}
// one thing a recipe takes: a tick when you have it, else how much you have. With a line under it a press leads to its own recipe
function needCell(o, x, y, w, go) {
  if (go) { rect('wh1', x - 1, y - 1, w + 2, 12); rect('wh0', x - 1, y + 10, w + 2, 1); menu.hit.push([x - 1, y - 1, w + 2, 12, go, -1]); } iconFit(o.k, x + 7, y + 5); const s = cutTo(up1(o.s), w - 28), free = w - 17 - width(s) - 4; text(s, x + 17, y + 1, 'ln2'); if (o.ok) return tickAt(x + w - 9, y + 1);
  const L = [o.no || (o.n ? 'have ' + fine(o.have) : 'not yet'), o.n ? fine(o.have) : ''].find(q => q && width(q) <= free); if (L) text(L, x + w - width(L) - 1, y + 1, 'rp0'); else for (let i = 0; i < 5; i++) { rect('rp1', x + w - 8 + i, y + 2 + i, 1, 1); rect('rp1', x + w - 4 - i, y + 2 + i, 1, 1); }
}
const icW = k => F['i_' + k] ? Math.max(20, 13 + ((F['i_' + k][2] + 1) >> 1)) : 7;
// a heading with a line beside it, the same in every window
function headAt(s, x, y, w, note, c = 'ta0') { text(s, x, y, 'rp0'); const n = note ? width(note) + 6 : 0; rect('wh0', x + 6 + width(s), y + 4, Math.max(0, w - width(s) - 6 - n), 1); if (n) text(note, x + w - n + 6, y, c); }
// the name of what the mouse points at, on a small plate. Drawn last, over everything
let tag = null; const nameOn = (s, x, y, w, h) => { if (s && mouse.on && !touch && mouse.x >= x && mouse.x < x + w && mouse.y >= y && mouse.y < y + h) tag = [s, x + (w >> 1), y, h]; };
function drawTag() { if (!tag) return; const [s, a, b, h] = tag, W = width(s) + 12, x = clamp(a - (W >> 1), 2, VW - W - 2), y = b - 19 < 2 ? b + h + 3 : b - 19; nine('ui_plate', x, y, W, 17, 6); text(s, x + 6, y + 5, 'wh2'); }
// over something you can press the mouse becomes a hand
function handNow() {
  if (!mouse.on || touch || !S || fade) return ''; const on = (a, b, c, d) => mouse.x >= a && mouse.x < a + c && mouse.y >= b && mouse.y < b + d; if (mode === 'title' && !menu) return titleAt.some(q => on(...q)) ? 'pointer' : '';
  if (menu) { const [x, y, w] = menu.box || [0, 0, 0]; return (menu.hit || []).some(q => on(...q)) || on(x + w - 26, y, 26, 24) || menu.kind === 'map' && nearest() >= 0 || /^(bag|make)$/.test(menu.kind) && quickAt(mouse.x, mouse.y) >= 0 ? 'pointer' : ''; } return hot.some(q => on(q.x, q.y, q.w, q.h)) || hover && !P.place ? 'pointer' : '';
}
let hand = ''; function afterFrame() { drawTag(); const c = handNow(); if (c !== hand) cvs.style.cursor = hand = c; }
// after a press the same row stays picked if it can be pressed again, else the next thing worth pressing
function run(r) { if (!r.fn || !r.ok) { sound('no'); return; } const was = menu; r.fn(); if (menu && menu === was && menu.kind === 'list' && !menu.amt && !menu.cells_) { const q = menu.make(); if (q.grid) return; const i = q.rows.findIndex(o => o.text === r.text && o.ok && o.lay === r.lay); menu.sel = i >= 0 ? i : startsAt(q.rows); } }
function listKey(k) { if (menu.amt) return amountKey(k); menu.pin = -1; if (!menu.cells) return; if (!menu.cells[menu.sel]) { const i = menu.cells.findIndex(c => c); if (i >= 0) menu.sel = i; } gridKey(k); }

// ---------- what you can make at a place. Two ways to the same thing say from what
const HEADS = { drying_rack: ['On the rack', 'Hang up'], salt_pan: ['In the pan', 'Fill it'], kiln: ['In the kiln', 'Fire something'], oven: ['In the oven', 'Bake'], mound: ['In the mound', 'Burn'], bowl_furnace: ['In the furnace', 'Melt and cast'], compost_heap: ['In the heap', 'Lay in'] };
function fromWhat(m, L) { const same = L.filter(q => q.k === m.k); if (same.length < 2) return ''; const own = Object.keys(m.use).filter(k => same.every(q => q === m || !q.use[k])); return own.length ? (own.length === Object.keys(m.use).length ? ', from ' : ', with ') + many(own[0], 2) : ', only ' + many(Object.keys(m.use)[0], 2); }
function recipeRows(at) {
  const L = D.make.filter(m => m.at === at && m.page && !BUILD[m.k] && !(ISTOOL[m.k] && S.bag[m.k])), verb = m => (HEADS[at] || [])[1] || (m.page === 'Food' ? 'Cook' : 'Make'), out = L.map(m => {
    const n = most(m), full = !freeSlot(at0(at)), wait = waits(m) ? hours(m.wait * 60) : '', work = R((m.min + (wait ? 0 : m.wait * 60)) * slow()) + ' min', one = Object.assign(row(m.k, title(m.k) + (m.n > 1 ? ' ×' + m.n : '') + fromWhat(m, L), n ? work + (wait ? ', then ' + wait : '') : full ? 'no place free' : needText(m), n > 0, () => make(m)), { m, g: verb(m), need: needsOf(m), all: needText(m, true), full, brief: n ? wait || work : '' });
    return [one, ...(n > 1 && !ISTOOL[m.k] && !wait ? [Object.assign(row('', 'All ' + n * m.n, R(m.min * n * slow()) + ' min', true, () => make(m, n)), { g: verb(m), lay: 'tail' })] : [])];
  });
  const rank = o => o[0].ok ? 0 : 1 + o[0].need.filter(q => !q.ok).length, heads = [...new Set(out.map(o => o[0].g))]; return out.sort((a, b) => heads.indexOf(a[0].g) - heads.indexOf(b[0].g) || rank(a) - rank(b)).flat();
}
// ---------- things that need time: one card for each place, then what you can start
function jobRows(b) {
  return (b.jobs || []).map(j => {
    const left = j.t - now(), n = Math.min(j.n, fits(j.k)), m = D.make.find(q => q.id === j.id) || recipe(j.k), what = (j.n > 1 ? fine(j.n) + ' ' : '') + many(j.k, j.n), base = { lay: 'card', head: up1(what) };
    return left > 0 ? { ...row(j.k, up1(many(j.k, j.n)) + (j.n > 1 ? ' ×' + j.n : ''), 'ready in ' + hours(left), false, null), ...base, sub: left < 60 ? hours(left) : left < 2880 ? R(left / 60) + ' h' : hours(left), bar: m ? 1 - left / (m.wait * 60) : 0 }
      : { ...row(j.k, 'Take ' + what, n < 1 ? 'too heavy' : n < j.n ? 'you can carry ' + n : 'ready', n > 0, () => { const q = Math.min(j.n, fits(j.k)); if (q < 1) return; gain(j.k, q, P.u, P.v); j.n = round2(j.n - q); if (j.n <= 0) b.jobs.splice(b.jobs.indexOf(j), 1); sound('pick'); raise(); if (recipe(j.k)) opened(recipe(j.k)); }), ...base, sub: n < 1 ? 'too heavy' : n < j.n ? 'room for ' + n : 'Take', good: 1 };
  });
}
function workMenu(b) {
  if (b.ready > now()) return { title: title(b.k), text: 'Still drying. Ready in ' + hours(b.ready - now()) + '.', rows: [row('sun', 'Wait an hour', '', true, () => sit(60))] };
  const n = slots(b), L = jobRows(b), ready = L.filter(r => r.ok), free = n - L.length, [where, start] = HEADS[b.k] || ['In it', 'Make'], cards = [...L, ...Array.from({ length: Math.max(0, free) }, () => ({ ...row('', 'Empty', '', null, null), lay: 'card', head: 'Empty' }))].map(r => ({ ...r, of: clamp(n, 2, 3) })), soon = Math.min(...(b.jobs || []).map(j => j.t - now())), isReady = soon <= 0;
  const all = ready.length > 1 ? [{ ...row('bag', 'Take everything', ready.length + ' places', true, () => { const J = (b.jobs || []).filter(j => j.t <= now()).slice(); for (const j of J) { const r = jobRows(b)[b.jobs.indexOf(j)]; if (r && r.ok) r.fn(); } }), main: 1 }] : [];
  return { title: title(b.k), text: BUILD[b.k].tell, rows: [...under1(where, [...cards, ...all], n > 1 ? free > 0 ? free + ' of ' + n + ' free' : 'full' : ''), ...(free > 0 ? recipeRows(b.k) : [{ ...row('', isReady ? 'No place is free. Take something out first.' : 'No place is free for another ' + hours(soon) + '.', '', null, null), g: start }])] };
}

// ---------- a fire: cook, wood, and the fire itself
const MORNING = 420, dark1 = () => S.t % 1440 > 900 || S.t % 1440 < MORNING - 60, tillMorning = () => ((MORNING - S.t % 1440 + 1440) % 1440) / 60;
function nightWood(b) { // what has to go on now, so that it burns until morning: driftwood first, the dry logs last
  const want = Math.min(24, tillMorning() * H.burn), L = []; let f = b.fuel; for (const k of Object.keys(H.wood).filter(k => IT[k]).sort((a, c) => (a === 'dry_log') - (c === 'dry_log') || H.wood[c] - H.wood[a])) { let n = 0; while (f < want - .05 && count(k) >= n + 1 && f + H.wood[k] <= 24) { f += H.wood[k]; n++; } if (n) L.push([k, n]); } return { L, fuel: f, want };
}
function fireMenu(b) {
  const wood = Object.entries(H.wood).filter(([k]) => IT[k]).map(([k, kg], i, A) => { const n = count(k), full = b.fuel + kg > 24; return { ...row(k, 'Put on ' + (k === 'driftwood' ? 'driftwood' : 'a ' + IT[k].name), n ? hours(kg / H.burn * 60) + ', you have ' + fine(n) : 'none here', n >= 1 && !full, () => { spend(k, 1); b.fuel = round2(b.fuel + kg); sound('pick'); raise(); save(); }), lay: 'cell', of: A.length, head: up1(k === 'driftwood' ? k : IT[k].name), sub: n < 1 ? 'none here' : full ? 'it is full' : '+' + hours(kg / H.burn * 60).replace(/ (\d+) min/, ' $1'), num: n }; });
  const wet = raining() && !BUILD[b.k].roof, lightIt = () => { menu = null; look(b.u - P.u, b.v - P.v); P.act = { kind: 'make', t: 0, d: 1.4, min: 10 * slow(), done() { if (b.fuel > 0) { b.lit = true; S.did.lit = S.did.lit || S.day; raise(); sound('fire'); openList(() => BUILD[b.k].menu(b), b); save(); } } }; };
  const q = dark1() ? nightWood(b) : null, night = q && q.L.length ? [{ ...row('moon', 'Wood until morning', q.L.map(([k, n]) => n + ' ' + many(k, n)).join(', ') + (q.fuel < q.want - 1 ? ', not enough' : ''), true, () => { for (const [k, n] of q.L) { spend(k, n); b.fuel = round2(b.fuel + n * H.wood[k]); } sound('pick'); raise(); save(); }), brief: q.L.reduce((a, [, n]) => a + n, 0) + ' pieces' }] : [];
  const burn = under1('Wood', [...wood, ...night]), T = b.fuel / H.burn * 60, gauge = b.fuel / 24;
  if (!b.lit) return { title: nameOf(b), gauge, text: b.fuel > 0 ? 'Wood for ' + hours(T) + ' lies ready. It is not lit.' : 'Cold ashes. Put some wood on.', rows: [{ ...row('b_warm', 'Light it', !(b.fuel > 0) ? 'needs wood first' : wet ? 'not in the rain' : '10 min with a stick drill', b.fuel > 0 && !wet, lightIt), main: 1 }, ...burn] };
  return { title: nameOf(b), gauge, text: 'It burns for another ' + hours(T) + '.', rows: [...recipeRows(BUILD[b.k].same || b.k), ...(IT.stew && hasTool('pot') ? [{ ...row('stew', 'Stew', RAWFOOD().some(k => count(k) > 0) ? 'choose what goes in' : 'needs raw food', RAWFOOD().some(k => count(k) > 0), () => { stewPot = {}; openList(() => stewMenu(b), b); }), g: 'Cook' }] : []), ...burn, ...under1('By the fire', [{ ...row('b_rest', 'Sit here for an hour', 'you warm up', true, () => sit(60)), lay: 'half', brief: ' ' }, { ...row('b_warm', 'Put it out', '', true, () => { b.lit = false; raise(); }), lay: 'half' }])] };
}
