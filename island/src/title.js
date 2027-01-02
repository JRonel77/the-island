// ---------- the title page and the saves. Four places for a game; the first one is where the only save used to be
const SLOTS = 4, SEASON = ['Spring', 'Summer', 'Autumn', 'Winter'], MONTH = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const keyOf = i => i ? SAVES + '-' + (i + 1) : SAVES, used = i => !!load(i), firstFree = () => [...Array(SLOTS).keys()].findIndex(i => !used(i));
function pickSlot(i) { slot = i; try { localStorage.setItem(SAVES + '-now', i); } catch (e) { } }
function findSlot() { let i = 0; try { i = +localStorage.getItem(SAVES + '-now') || 0; } catch (e) { } slot = i >= 0 && i < SLOTS ? Math.floor(i) : 0; if (!used(slot)) { const L = [...Array(SLOTS).keys()].filter(used).sort((a, b) => (load(b).at || 0) - (load(a).at || 0)); if (L.length) slot = L[0]; } }
// the view behind the title: your own home in the light of late afternoon, or the beach where it all begins
let titleSel = 0, titleAt = [];
const HOMES = ['cabin_base', 'hut', 'shed', 'campfire'];
function titleView() { mode = 'title'; menu = null; toasts = []; card = null; fade = null; K.clear(); fast = false; titleSel = 0; begin(load()); S.t = 1035; const k = HOMES.find(k => S.built.some(b => b.k === k)), b = S.built.find(b => b.k === k); titleView.low = b ? .3 : 0; titleView.at = b ? [SX(b.u, b.v), FY(b.u, b.v) - hgt(b.u, b.v) - 26] : [SX(PLACE.beach.u, PLACE.beach.v) + 20, FY(PLACE.beach.u, PLACE.beach.v) - 34]; }
function goTitle() { save(); sound('open'); titleView(); }
function playSlot(i, fresh) { if (mode === 'play') save(); wake(); pickSlot(i); const s = fresh ? null : load(i); K.clear(); fast = false; fade = null; begin(s); mode = 'play'; menu = null; here = null; card = null; sound('open'); save(); say(s ? 'Welcome back. It is day ' + S.day + '.' : 'You wake up on a beach with nothing. The note on the left tells you what to do first.', 7); }
function titleRows() { return [...(used(slot) ? [['Carry on', () => playSlot(slot)]] : []), [used(slot) ? 'New game' : 'Step ashore', newGame], ['Save data', openSaves], ['Help', openHelp], ['Sound', () => setMute(!mute), titleRows.bar || (titleRows.bar = { x: 0, w: 50 })]]; }
function newGame() { const i = used(slot) ? firstFree() : slot; if (i >= 0) return playSlot(i, true); openSaves(); menu.note = 'All four are in use. Erase one to begin a new island.'; }
function titleGo(i) { const r = titleRows()[i]; if (r) { wake(); r[1](); } }
function titleKey(k) { const n = titleRows().length; if (['arrowdown', 's', 'arrowup', 'w'].includes(k)) { titleSel = (titleSel + (k === 'arrowdown' || k === 's' ? 1 : n - 1)) % n; sound('open'); } else if (['enter', ' ', 'e'].includes(k)) titleGo(titleSel); else if (k === 'h') openHelp(); else if (['arrowleft', 'a', 'arrowright', 'd'].includes(k) && titleRows()[titleSel][2]) setVol((mute ? 0 : vol) + (/d|right/.test(k) ? 1 : -1)); }
function drawTitle() {
  titleAt = []; if (menu) return; const rows = titleRows(), f = F.ui_logo, w = 104, s = used(slot) ? dayOf(S.day) + ', ' + nameAt(S) : 'Thirty places to find', say1 = lines(s, VW - 30)[0], H = f[3] + 30 + rows.length * 19 + 4, y = Math.max(4, Math.min(VH - H - 6, R(VH * .16))), x = (VW - f[2]) >> 1; img('ui_logo', x, y);
  // a gull on the l, that looks about
  { const q = F['gull_' + (Math.floor(clock / 3.7) % 3 ? 'l' : 'r') + (clock % 5.3 < .5 ? 1 : 0)]; X.drawImage(AC2, q[0], q[1], q[2], q[3], x + LOGO_L - q[4], y + 2 - q[5], q[2], q[3]); }
  const pw = width(say1) + 20, a = (VW - pw) >> 1; nine('ui_plate', a, y + f[3] + 5, pw, 19, 6); text(say1, a + 10, y + f[3] + 11, 'wh2');
  rows.forEach(([r, , bar], i) => { const c = (VW - w) >> 1, b = y + f[3] + 30 + i * 19; nine(i === titleSel ? 'ui_slot_on' : 'ui_slot', c, b, w, 17, 5); text(r, bar ? c + 9 : c + ((w - width(r)) >> 1), b + 5, 'ln2'); if (bar) { bar.x = c + w - bar.w - 8; volBar(bar.x, b + 5, bar.w); } titleAt.push([c, b, w, 17]); });
}
const LOGO_L = 116;
const dayOf = d => SEASON[Math.floor((d - 1) / 28) % 4] + ', day ' + d, nameAt = s => D.places.reduce((a, b) => Math.hypot(a.u - s.u, a.v - s.v) < Math.hypot(b.u - s.u, b.v - s.v) ? a : b).name;
// ---------- the save data page
function openSaves() { if (fade) return; if (mode === 'play') save(); menu = { kind: 'saves', sel: slot, btn: 0, hit: [], box: [0, 0, 0, 0] }; K.clear(); fast = false; sound('open'); }
function homeOf(s) { const L = (s.built || []).filter(b => !b.site && BUILD[b.k] && !BUILD[b.k].land && !BUILD[b.k].furn), k = HOMES.find(k => L.some(b => b.k === k)), n = L.length - 1; const done = k === 'cabin_base' && L.some(b => b.k === k && b.has && b.has.cabin_roof); return k ? [done ? 'cabin_roof' : k, (done ? 'Log cabin' : up1(IT[k].name)) + (n > 0 ? ' and ' + n + ' more' : '')] : ['stick', L.length ? L.length + ' thing' + (L.length > 1 ? 's' : '') + ' built' : 'No home yet']; }
function whenOf(t) { if (!t) return ''; const d = new Date(t), n = new Date(), h = d.getHours() + ':' + String(d.getMinutes()).padStart(2, '0'); return (d.toDateString() === n.toDateString() ? 'Today ' : d.getDate() + ' ' + MONTH[d.getMonth()] + ' ') + h; }
function saveButtons() {
  const i = menu.sel, s = load(i); if (menu.sure) return [['Keep it', () => { menu.sure = false; menu.btn = 0; menu.note = ''; }], ['Yes, erase it', () => eraseSlot(i)]];
  return s ? [[mode === 'play' && i === slot ? 'Go back' : 'Play', () => { if (mode === 'play' && i === slot) menu = null; else playSlot(i); }], ['Copy', () => copySlot(i)], ['To a file', () => toFile(i)], ['Erase', () => { menu.sure = true; menu.btn = 0; menu.note = dayOf(s.day) + ' will be gone for good.'; }]] : [['New game', () => playSlot(i, true)], ['From a file', () => fromFile(i)]];
}
function savesPick(i) { if (menu.sel !== i || menu.sure) { menu.sel = i; menu.btn = 0; menu.sure = false; menu.note = ''; sound('open'); } }
function eraseSlot(i) { try { localStorage.removeItem(keyOf(i)); } catch (e) { } const now = i === slot, m = menu; if (now) { mode = 'title'; findSlot(); titleView(); } menu = Object.assign(m, { sure: false, btn: 0, note: 'Erased.' }); sound('no'); }
function copySlot(i) { const j = firstFree(); if (j < 0) { menu.note = 'No empty place to copy it to.'; sound('no'); return; } try { localStorage.setItem(keyOf(j), localStorage.getItem(keyOf(i))); } catch (e) { menu.note = 'There is no room for another save.'; sound('no'); return; } menu.sel = j; menu.btn = 0; menu.note = 'Copied. This is the copy.'; sound('pick'); }
// a save as a file, to keep it safe or to take it to another computer or phone
function toFile(i) { const s = load(i), a = document.createElement('a'), u = URL.createObjectURL(new Blob([JSON.stringify({ game: 'The Island', save: s })], { type: 'application/json' })); a.href = u; a.download = 'The Island, day ' + s.day + '.json'; a.click(); setTimeout(() => URL.revokeObjectURL(u), 20000); menu.note = 'Look for "The Island, day ' + s.day + '" in your downloads.'; sound('pick'); }
function fromFile(i) { const q = document.createElement('input'); q.type = 'file'; q.accept = '.json,application/json'; q.onchange = () => { const f = q.files[0]; if (f) f.text().then(t => takeFile(i, t), () => takeFile(i, '')); }; q.click(); }
function takeFile(i, t) { const s = readSave(t); if (!menu || menu.kind !== 'saves') return false; if (!s || used(i)) { menu.note = 'That file is not a save of this game.'; sound('no'); return false; } try { localStorage.setItem(keyOf(i), JSON.stringify(s)); } catch (e) { menu.note = 'There is no room for another save.'; sound('no'); return false; } menu.sel = i; menu.btn = 0; menu.note = 'It is in. Press Play to go there.'; sound('found'); return true; }
// anybody can make a file: only what this game knows comes in
function readSave(t) {
  try {
    if (t.length > 3e6) return null; const q = JSON.parse(t), s = q && q.save || q, num = Number.isFinite, obj = o => !!o && typeof o === 'object' && !Array.isArray(o); if (!obj(s) || ![s.u, s.v, s.t, s.day].every(num) || s.u < 0 || s.v < 0 || s.u >= D.tw || s.v >= D.th || s.t < 0 || s.t >= 1440 || s.day < 1 || s.day % 1 || !obj(s.bag) || !Array.isArray(s.built) || !Array.isArray(s.drop)) return null;
    for (const k in s.bag) if (!IT[k] || !num(s.bag[k]) || s.bag[k] < 0) delete s.bag[k]; s.built = s.built.filter(b => obj(b) && BUILD[b.k] && IT[b.k] && num(b.u) && num(b.v)); s.drop = s.drop.filter(d => obj(d) && IT[d.k] && num(d.n) && num(d.u) && num(d.v));
    for (const k of ['seen', 'got', 'did', 'need', 'warned', 'hp']) if (s[k] !== undefined && !obj(s[k])) delete s[k]; return s;
  } catch (e) { return null; }
}
function savesKey(k) {
  const L = saveButtons(), d = { arrowup: -1, w: -1, arrowdown: 1, s: 1 }[k], e = { arrowleft: -1, a: -1, arrowright: 1, d: 1 }[k];
  if (d) savesPick((menu.sel + d + SLOTS) % SLOTS); else if (e) { menu.btn = clamp(menu.btn + e, 0, L.length - 1); sound('open'); } else if (['enter', ' ', 'e'].includes(k)) L[Math.min(menu.btn, L.length - 1)][1]();
}
function drawSaves() {
  const W = Math.min(VW - 6, 268), ch = clamp(Math.floor((VH - 8 - 67 - BH()) / SLOTS), 20, 36), HH = 67 + BH() + SLOTS * ch, x = (VW - W) >> 1, y = Math.max(2, (VH - HH) >> 1), in_ = W - 30, small = ch < 30; menu.box = [x, y, W, HH]; menu.hit = [];
  nine('ui_panel', x, y, W, HH, 10); text('Save data', x + 16, y + 14, 'rp0'); text('×', x + W - 20, y + 14, 'rp0'); rect('wh0', x + 15, y + 25, W - 30, 1);
  for (let i = 0; i < SLOTS; i++) {
    const a = x + 13, b = y + 30 + i * ch, on = i === menu.sel, s = load(i), h = ch - 2, r = a + W - 26 - 7; nine(on ? 'ui_slot_on' : 'ui_slot', a, b, W - 26, h, 5); menu.hit.push([a, b, W - 26, h, () => savesPick(i)]); const c = small ? 'ln2' : 'ln1', m = small ? b + ((h - 7) >> 1) : b + 7, t0 = a + 32;
    if (!s) { text(String(i + 1), a + 16, m, 'ta0'); text('Empty', t0, m, 'ta0'); if (!small) text('Room for a new island', t0, b + 19, 'ta0'); continue; }
    const [k, home] = homeOf(s); icon(F['i_' + k] ? k : 'stick', a + 17, b + (h >> 1)); text(dayOf(s.day), t0, m, c); const w = i === slot ? 'In use' : whenOf(s.at); text(w, r - width(w), m, i === slot ? 'pl0' : 'ta0');
    if (!small) { const p = nameAt(s), l = home + '. ' + p, z = i === slot ? whenOf(s.at) : '', room = r - t0 - (z ? width(z) + 8 : 0); text(width(l) <= room ? l : home, t0, b + 19, 'ta0'); if (z) text(z, r - width(z), b + 19, 'ta0'); }
  }
  const b0 = y + 30 + SLOTS * ch + 4; lines(menu.note || (used(menu.sel) ? 'The game saves itself as you play.' : 'Begin here, or bring a save from a file.'), in_)
    .slice(0, 1).forEach(l => text(l, x + 16, b0, menu.sure ? 'rp0' : 'ta0')); let c = x + 15; const L = saveButtons(); menu.btn = clamp(menu.btn, 0, L.length - 1); L.forEach(([s, fn], i) => { const w = width(s) + 14; nine(i === menu.btn ? 'ui_slot_on' : 'ui_btn', c, b0 + 13, w, BH(), 5); text(s, c + 7, b0 + 13 + ((BH() - 7) >> 1), 'ln2'); menu.hit.push([c, b0 + 13, w, BH(), () => { menu.btn = i; fn(); }]); c += w + 4; });
}
