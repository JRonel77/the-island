"""A copy of the game with progress inside it: python3 tools/with_save.py saves.json
saves.json is {"now": which one is in use, "saves": [text of place 1, 2, 3, 4]}. When the file is first opened, each save goes into an empty place; nothing there is written over."""
import sys, json, hashlib, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent; q = json.load(open(sys.argv[1])); L = [s for s in q['saves'] if s]; used = [i for i, s in enumerate(q['saves']) if s]
if not L: sys.exit('no save in that file')
for s in L: d = json.loads(s); assert d['day'] >= 1 and isinstance(d['built'], list)
now = used.index(int(q.get('now') or 0)) if int(q.get('now') or 0) in used else 0; gift = json.dumps(dict(id=hashlib.sha256(''.join(L).encode()).hexdigest()[:12], now=now, saves=L)).replace('<', '\\u003c')
js = """<script>(() => { const G = %s, K = 'the-island-' + 1, key = i => i ? K + '-' + (i + 1) : K;
// some phone viewers allow a page no storage: then the game keeps its saves only until you close it
let S; try { S = window.localStorage; S.setItem(K + '-try', 1); S.removeItem(K + '-try'); } catch (e) { const m = new Map(); S = { getItem: k => m.has(k) ? m.get(k) : null, setItem: (k, v) => { m.set(k, String(v)); }, removeItem: k => { m.delete(k); } }; Object.defineProperty(window, 'localStorage', { value: S, configurable: true }); }
try { if (S.getItem(K + '-gift-' + G.id)) return; let all = true; G.saves.forEach((s, n) => { const i = [0, 1, 2, 3].find(i => !S.getItem(key(i))); if (i === undefined) { all = false; return; } S.setItem(key(i), s); if (n === G.now) S.setItem(K + '-now', i); }); if (all) S.setItem(K + '-gift-' + G.id, 1); } catch (e) { } })();</script>
""" % gift
page = (ROOT/'island'/'index.html').read_text(); assert page.count('<script>const D=') == 1; out = ROOT/'send'/'The Island with my save.html'; out.write_text(page.replace('<script>const D=', js+'<script>const D=')); print(out.name, round(out.stat().st_size/1048576, 2), 'MB; day', [json.loads(s)['day'] for s in L])
