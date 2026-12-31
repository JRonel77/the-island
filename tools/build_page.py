"""The guide page and the GitHub front page, both from the text below: python3 tools/build_page.py <folder of the GitHub copy>"""
import sys, re, html, shutil, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent; PLAY = 'https://jronel77.github.io/the-island/'; GUIDE = PLAY+'guide/'; REPO = 'https://github.com/JRonel77/the-island'; VER = 'v0.1.0'; DL = REPO+'/releases/download/'+VER+'/'; WIN, MAC = DL+'The-Island-Windows.zip', DL+'The-Island-Mac-Apple-silicon.zip'
LEAD = 'A farming and crafting game on an island, in pixel art. You wash ashore with a few seeds and nothing else. Everything you make follows real science.'
EARLY = 'This is an early prototype. You can play it now, but things will change, some parts are missing, and you may meet bugs.'
INSTALL = [
 ('Any computer, in the browser', 'The easiest way. Nothing to install.', ['Open the [play page](%s).' % PLAY, 'Click **Step ashore**.', 'Next time, open the same page in the same browser and click **Carry on**.'], None),
 ('Windows 10 or 11', '64-bit, 153 MB.', ['Download the zip.', 'Right-click it and choose **Extract All**. The game does not start from inside the zip.', 'Open the new folder and double-click **The Island.exe**.', 'If Windows says it protected your PC, click **More info**, then **Run anyway**. You see this because the game is not signed with a paid certificate.'], ('Download for Windows', WIN)),
 ('Mac with an Apple chip', 'M1 or newer, macOS 13 or newer, 115 MB.', ['Download the zip, open it, and drag **The Island** into Applications.', 'Double-click the game. macOS says it could not check it. Click **Done**, not Move to Trash.', 'Open **System Settings**, then **Privacy & Security**. Scroll down to The Island and click **Open Anyway**.', 'On macOS 13 or 14: right-click the game and choose **Open** instead. You do this only once.'], ('Download for Mac', MAC)),
 ('Mac with an Intel chip', 'There is no download for these yet.', ['Click the Apple menu, then **About This Mac**. If it says Intel, this is you.', 'Play on the [play page](%s). It is the same game.' % PLAY], None),
 ('iPhone and iPad', 'Not tested on a real one yet. Tell us how it goes.', ['Open the [play page](%s) in Safari.' % PLAY, 'Tap **Step ashore**.', 'For an icon, tap Share, then **Add to Home Screen**. The icon can keep its own save, so choose Safari or the icon and stay with it.'], None),
 ('Android phone or tablet', 'Not tested on a real one yet. Tell us how it goes.', ['Open the [play page](%s) in Chrome.' % PLAY, 'Tap **Step ashore**.', 'For an icon, open the Chrome menu and tap **Add to Home screen**.'], None)]
SAVES = 'The game saves by itself, on your own device. Clearing your browser data deletes browser saves, and some phones do it after a week or more without a visit. To keep a copy or move to another device: **Save data**, **To a file**, then **From a file** on the other device.'
DAY = [
 ('Collect', 'Walk along the beach. Pick up sticks, stones and driftwood, and pull nettles. Your hands carry 10 kg.'),
 ('Make cord and a knife', 'Press **C**, or on a phone tap Bag, then Make. Two nettle stalks make a cord, one stone makes a knife.'),
 ('Make an axe', 'One stone becomes the axe head. Add a stick and two cords. Now you can chop trees.'),
 ('Light a fire', '4 sticks, 6 stones and a cord. Keep feeding it: a stick burns 45 minutes, driftwood over 7 hours. Fresh logs are too wet to burn.'),
 ('Find food and water', 'At low water, dig clams out of the sand and spear fish in the rock pools. A spear is 2 sticks and a cord, made at the fire. Roast your catch. Drink from streams, not from the sea.'),
 ('Weave a basket', 'Three willow rods, cut with the knife. It doubles what you can carry.'),
 ('Build a hut', '4 driftwood, 12 sticks, 8 reeds and 6 cords. Reeds grow at Reed Marsh, a 22-minute walk in game time. Then sleep inside: it is warmer, and nights are cold.')]
KEYS = [('Walk', 'Arrow keys, WASD, or click a spot', 'Tap a spot'), ('Use or pick up', 'E, Space, or click the thing', 'Tap the thing'), ('Bag', 'B', 'Bag, top right'), ('Make things', 'C', 'Bag, then Make'), ('Map, and walk to a place', 'M', 'Map, top right'), ('Eat, sleep, wait', 'V', 'Tap the four bars'), ('Move, turn or remove a building', 'E on it. R turns it', 'Tap the building'), ('Help, saves, title page', 'H', '?, top right'), ('Sound on or off', 'N', 'Title page')]
BARS = 'Four bars at the top left: food, water, rest and warmth. Low bars make work take longer. You cannot die. If a bar runs out you faint, lose five hours and wake at home.'
DO = [
 ('camp', 'Survive', 'Make stone tools, build a fire and a hut, fish the rock pools, and read the tides and the weather.'),
 ('farm', 'Farm', 'Grow barley, peas, radishes and onions. Water them, feed the soil with compost, and bake bread. Keep ducks for eggs and goats for milk.'),
 ('cabin', 'Build a home', 'Raise a log cabin step by step, with a fireplace. Walk in, and place the bed, table and other furniture where you like.'),
 ('map', 'Explore', 'Find 30 places: forests, a marsh, a hot spring, a bat cave, and a volcano 905 m high.')]
MORE = ['Fire clay pots, boil water, cook stew, and dry, smoke or salt food for later', 'Burn charcoal, melt green stone into copper, and cast better tools', 'Clear trees, rocks and bushes to make room. The forest grows back by its own rules', 'Build a storage hut. Everything in its range can be used without carrying it', 'Make buildings longer, move them, turn them, or take them down and get half back']
UPDATES = [('0.1.0', '31 December 2026', 'The first version to share.', ['The whole island to walk, with day, night, tides, rain and seasons', 'Stone and copper tools, food that keeps, farming, ducks and goats', 'Huts, storage huts and log cabins you can walk into and furnish', 'A title page, four saves, and saves you can move between devices', 'Play page, Windows program and Mac app'])]
HOWUP = 'In the browser, reload the page to get the newest version. For Windows and Mac, download again and replace the old one. Your saves stay.'
NEXT = [
 ('Next', 'Across the river', 'A bridge, the west side of the island, and boats.'),
 ('Then', 'Bronze and the deep mine', 'Tin from the west makes bronze. Bronze tools, mine props and a pump open the mine.'),
 ('Then', 'The trading boat', 'A dock, fair trades, and new animals: hens, sheep and a cow.'),
 ('Later', 'Iron', 'A tall furnace, a forge, iron tools and a plough.'),
 ('Later', 'Water power and glass', 'A water wheel, a mill, a saw, glass and a glasshouse.'),
 ('Later', 'More life', 'Ducklings and kids, honeybees, wild boar, snow and the look of each season.')]
NEXTNOTE = 'This is the plan, not a promise. The order can change, and there are no dates yet.'
BUG = 'Tell the person who sent you the game, or [write it down on GitHub](%s/issues). Say what you did, what happened, and which device you use. A screenshot helps a lot.' % REPO
ALT = dict(camp='A thatched hut, a campfire and a drying rack in the woods', farm='A goat pen, a duck pen and garden beds', cabin='Inside a log cabin in the evening, with a bed, a table and a fire', map='The map of the island with its 30 places')

def rich(s): s = html.escape(s, quote=False); s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s); return re.sub(r'\[(.+?)\]\((.+?)\)', lambda m: '<a href="%s">%s</a>' % (m[2].replace(PLAY, '../') if m[2] == PLAY else m[2], m[1]), s)
CSS = """:root{color-scheme:light;--wood:#3b282c;--plank:#5a2e2a;--cream:#fbf4d9;--sand:#f3e3b8;--ink:#3b1a16;--soft:#6d4636;--foam:#bfe9d6;--sea:#93aea9;--grass:#dfe894;--gold:#f6c467}
*{box-sizing:border-box;min-width:0}html{scroll-behavior:smooth;scroll-padding-top:64px}body{margin:0;background:var(--cream);color:var(--ink);font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow-x:clip}
img{max-width:100%;height:auto;display:block;image-rendering:pixelated}a{color:#7a2f16}h1,h2,h3,p,ol,ul{margin:0}h2{font-size:clamp(30px,4.4vw,42px);line-height:1.08}h3{font-size:21px;line-height:1.2}
.band{padding:clamp(36px,5vw,68px) max(5vw,16px)}.in{max-width:1160px;margin:auto}.sub{max-width:66ch;margin-top:12px}
.hero{background:var(--sea) url(../pictures/beach.png) 0 50%/cover;image-rendering:pixelated;padding:clamp(24px,5vw,64px) max(5vw,16px);min-height:min(78vh,640px);display:flex;align-items:center}
.sign{background:var(--wood);color:var(--cream);max-width:500px;padding:clamp(20px,3vw,34px);border:4px solid #2a1512;box-shadow:inset 0 5px 0 #8a4b34}.sign p{margin-top:16px}
.go{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}.b{display:inline-flex;align-items:center;min-height:48px;padding:8px 20px;font-weight:700;text-decoration:none;color:var(--ink);background:var(--gold);border:3px solid #2a1512;box-shadow:inset 0 -4px 0 #d18a45}.b:hover{background:#ffd98a}.b.two{background:var(--sand);box-shadow:inset 0 -4px 0 #cda77a}:focus-visible{outline:3px solid #1c6f86;outline-offset:3px}
nav{position:sticky;top:0;z-index:2;background:var(--plank);display:flex;gap:4px;overflow-x:auto;padding:0 max(5vw,16px)}nav a{flex:none;color:var(--cream);text-decoration:none;padding:12px 12px;font-weight:600}nav a:hover{text-decoration:underline}
.note{background:var(--gold);padding:16px max(5vw,16px)}.note p{max-width:1160px;margin:auto}
.dev{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr));gap:36px 40px;margin-top:32px}.dev small,.when{color:var(--soft);font-size:15px}.dev ol{padding-left:1.3em;margin:10px 0 16px}.dev li{margin-top:6px}
.foam{background:var(--foam)}.grass{background:var(--grass)}.sand{background:var(--sand)}.dark{background:var(--wood);color:var(--cream)}.dark a{color:var(--gold)}.dark .when{color:#e2bd91}
.day{list-style:none;padding:0;counter-reset:d;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:26px 36px;margin-top:30px}.day li{counter-increment:d;padding-left:58px;position:relative}.day li::before{content:counter(d);position:absolute;left:0;top:0;width:42px;height:42px;display:grid;place-items:center;font-weight:800;font-size:20px;background:var(--wood);color:var(--gold)}
.split{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:40px;align-items:center}@media(max-width:820px){.split{grid-template-columns:minmax(0,1fr)}}
.pics{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:36px 32px;margin-top:30px}.pics img{image-rendering:auto;width:100%;aspect-ratio:16/10;object-fit:cover;border:4px solid var(--wood)}.pics h3{margin-top:14px}.more{padding-left:1.2em;margin-top:30px;columns:2 380px;column-gap:40px}.more li{break-inside:avoid;margin-bottom:8px}
table{border-collapse:collapse;width:100%;margin-top:22px}th,td{text-align:left;padding:10px 12px 10px 0;vertical-align:top;border-bottom:2px solid #d8c08c}th{font-size:15px}
.road{list-style:none;padding:0;margin-top:30px}.road li{display:grid;grid-template-columns:90px minmax(0,300px) minmax(0,1fr);gap:4px 24px;padding:16px 0;border-top:2px solid #6b4238}@media(max-width:720px){.hero{background-position:62% 50%}.road li{grid-template-columns:minmax(0,1fr)}table{font-size:15px}}
footer{background:#2a1512;color:var(--cream);padding:28px max(5vw,16px)}footer a{color:var(--gold)}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}"""
def page():
    dev = ''.join('<section><h3>%s</h3><small>%s</small><ol>%s</ol>%s</section>' % (html.escape(n), html.escape(s), ''.join('<li>%s</li>' % rich(q) for q in L), '<a class="b" href="%s">%s</a>' % (b[1], b[0]) if b else '') for n, s, L, b in INSTALL)
    ups = ''.join('<h3 style="margin-top:28px">Version %s</h3><p class="when">%s</p><p>%s</p><ul style="padding-left:1.2em;margin-top:8px">%s</ul>' % (v, d, t, ''.join('<li>%s</li>' % rich(q) for q in L)) for v, d, t, L in UPDATES)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>The Island guide</title><meta name="description" content="{html.escape(LEAD)}"><meta property="og:title" content="The Island"><meta property="og:description" content="{html.escape(LEAD)}"><meta property="og:image" content="{PLAY}pictures/title.png"><link rel="icon" href="../desktop/icon.png"><style>{CSS}</style></head><body>
<header class="hero"><div class="in" style="width:100%"><div class="sign"><h1><img src="../pictures/logo.png" width="752" height="144" alt="The Island"></h1><p>{LEAD}</p><div class="go"><a class="b" href="../">Play now</a><a class="b two" href="#install">Install it</a></div></div></div></header>
<nav aria-label="On this page"><a href="#install">Install</a><a href="#first">First day</a><a href="#keys">Controls</a><a href="#do">What you can do</a><a href="#updates">Updates</a><a href="#next">Coming next</a><a href="#bugs">Bugs</a></nav>
<div class="note"><p><b>Early prototype.</b> {EARLY.replace('This is an early prototype. ', '')}</p></div>
<section class="band" id="install"><div class="in"><h2>Play it on your device</h2><div class="dev">{dev}</div><p class="sub" style="margin-top:36px"><b>Your saves.</b> {rich(SAVES)}</p></div></section>
<section class="band foam" id="first"><div class="in"><h2>Your first day</h2><p class="sub">You start at Home Bay, beside the beach. Do these in order and you have a warm place to sleep.</p><ol class="day">{''.join('<li><h3>%s</h3><p>%s</p></li>' % (a, rich(b)) for a, b in DAY)}</ol></div></section>
<section class="band sand" id="keys"><div class="in split"><div><h2>Controls</h2><table><thead><tr><th>To do this</th><th>Computer</th><th>Phone</th></tr></thead><tbody>{''.join('<tr><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % k for k in KEYS)}</tbody></table></div><div><img src="../pictures/night.png" width="1280" height="800" alt="A campfire lights the camp at night" style="border:4px solid var(--wood)"><p style="margin-top:16px">{BARS}</p></div></div></section>
<section class="band grass" id="do"><div class="in"><h2>What you can do</h2><div class="pics">{''.join('<section><img loading="lazy" src="../pictures/%s.png" width="1280" height="800" alt="%s"><h3>%s</h3><p>%s</p></section>' % (p, ALT[p], t, d) for p, t, d in DO)}</div><ul class="more">{''.join('<li>%s.</li>' % m for m in MORE)}</ul></div></section>
<section class="band" id="updates"><div class="in"><h2>Updates</h2><p class="sub">{HOWUP}</p>{ups}</div></section>
<section class="band dark" id="next"><div class="in"><h2>Coming next</h2><p class="sub">{NEXTNOTE}</p><ol class="road">{''.join('<li><span class="when">%s</span><h3>%s</h3><p>%s</p></li>' % n for n in NEXT)}</ol></div></section>
<section class="band foam" id="bugs"><div class="in"><h2>Found a bug?</h2><p class="sub">{rich(BUG)}</p><div class="go"><a class="b" href="../">Play now</a></div></div></section>
<footer><div class="in"><a href="{REPO}">The project on GitHub</a>. Made by one person together with Claude.</div></footer></body></html>
"""
def readme():
    o = ['# The Island', LEAD, '![Home Bay, where you start](pictures/beach.png)', '## [▶ Play now in your browser](%s)' % PLAY, '**[Read the guide](%s)** · [Install](#install) · [Your first day](#your-first-day) · [Controls](#controls) · [What you can do](#what-you-can-do) · [Updates](#updates) · [Coming next](#coming-next)' % GUIDE, '> **Early prototype.** '+EARLY.replace('This is an early prototype. ', ''), '## Install']
    for n, s, L, b in INSTALL: o += ['### '+n, s+(' **[%s](%s)**' % b if b else ''), '\n'.join('%d. %s' % (i+1, q) for i, q in enumerate(L))]
    o += ['### Your saves', SAVES, '## Your first day', 'You start at Home Bay, beside the beach.', '\n'.join('%d. **%s.** %s' % (i+1, a, b) for i, (a, b) in enumerate(DAY)), '## Controls', '| To do this | Computer | Phone |\n|---|---|---|\n'+'\n'.join('| %s | %s | %s |' % k for k in KEYS), BARS, '## What you can do']
    o += ['| | |\n|---|---|\n'+'\n'.join('| ![%s](pictures/%s.png) | **%s.** %s |' % (ALT[p], p, t, d) for p, t, d in DO), '\n'.join('- '+m for m in MORE), '## Updates', HOWUP]
    for v, d, t, L in UPDATES: o += ['### %s, %s' % (v, d), t, '\n'.join('- '+q for q in L)]
    return '\n\n'.join(o+['## Coming next', NEXTNOTE, '| When | What | |\n|---|---|---|\n'+'\n'.join('| %s | **%s** | %s |' % n for n in NEXT), '## Found a bug?', BUG, '## How it is made', 'The game is one HTML file with no outside parts. Its pictures are drawn by the Python scripts in `tools/`, its code is in `island/src/`. [PROJECT.md](PROJECT.md) lists the files, [island/ISLAND.md](island/ISLAND.md) is the design of the island. The picture that set the first style is not included, so the few scripts that measure it (`tools/01` to `07`) do not run from this copy.', 'Made by one person together with Claude. The Windows and Mac programs use [Electron](https://www.electronjs.org).'])+'\n'
if __name__ == '__main__':
    out = pathlib.Path(sys.argv[1]); (out/'guide').mkdir(exist_ok=True); (out/'pictures').mkdir(exist_ok=True); (out/'guide'/'index.html').write_text(page()); (out/'README.md').write_text(readme())
    for p in sorted((ROOT/'page'/'pictures').glob('[!.]*.png')): shutil.copyfile(p, out/'pictures'/p.name)
    print('guide', (out/'guide'/'index.html').stat().st_size, 'readme', (out/'README.md').stat().st_size)
