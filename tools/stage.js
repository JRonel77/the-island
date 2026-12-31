// Sets up the farm for the screenshots in game/shots and sends them to the notes server.
// Open http://localhost:4173/game and run this in the browser console. Saving is switched off for this page while it runs, so your own farm is safe.
// stage('views') takes the five views. stage('farm') takes the whole map, and needs a window of 640 x 400 real pixels.
async function stage(what) {
  Storage.prototype.setItem = Storage.prototype.removeItem = () => { }; const send = async (n, plain) => { plain ? FARM.draw() : FARM.frame(); return (await fetch('/shot/' + n, { method: 'POST', body: document.getElementById('c').toDataURL() })).text(); }, steps = n => { for (let i = 0; i < n; i++) FARM.step(1 / 30); }, res = [];
  FARM.begin(null); FARM.mode = 'play';
  if (what === 'farm') { FARM.S.next = 9e9; FARM.mode = 'title'; steps(3); res.push(await send('farm', true)); }
  else {
    const S = FARM.S, B = (k, u, v, n) => S.built.push({ k, u, v, n }), A = S.animals, an = (k, u, v, c, face) => A.push({ k, u, v, hu: u, hv: v, c: c || 'w', face: face || 'sw', mode: 'idle', t: 9, f: 0, fed: true, wat: true, pet: false, love: 3, prod: 0, grow: 1, x: 0, y: 0 });
    Object.assign(S, { day: 6, goal: 15, coins: 86, wood: 23, can: 7, inv: { hay: 6, carrot: 5, egg: 2 }, tiles: {}, built: [] }); A.length = 0; const cr = ['carrot', 'cabbage', 'wheat', 'pumpkin'];
    for (let u = -5; u < 0; u++) for (let v = -5; v < -1; v++) { if (v === -5 && u > -3) continue; const c = cr[(v + 5) % 4]; S.tiles[u + ',' + v] = { c, g: c === 'pumpkin' ? 5 : c === 'cabbage' ? (u % 2 ? 4 : 2) : c === 'wheat' ? 3 : u < -3 ? 3 : 2, wet: (u + v) % 3 !== 0 }; }
    for (let u = -6; u < 1; u++) B('fence', u, -7); for (let v = -6; v < -2; v++) B('fence', 0, v); B('barrel', -6, -4, 12); B('coop', 2, -3); B('trough', 17, 5, 8); B('shed', 20, 6); for (let i = 0; i < 5; i++) B('fence', 17 + i, 1); for (let i = 0; i < 3; i++) B('fence', 17, 2 + i);
    an('hen', 2.4, 1.6); an('hen', 3.3, .7, 'b'); an('hen', 1.3, .9, 'b', 'se'); an('sheep', 19, 3.2, 'w', 'se'); an('cow', 19.6, 9.8); an('sheep', 22.6, 3.6);
    FARM.begin(JSON.parse(JSON.stringify({ ...S, pu: -3.6, pv: -.6, tool: 2 }))); const T = FARM.S, P = FARM.P, look = (u, v, face, aim) => { Object.assign(P, { u, v, face, aim }); steps(2); };
    T.t = 11 * 60; T.next = T.t; for (let k = 0; k < 1000 && FARM.visitors.filter(g => g.state === 'wait').length < 2; k++) FARM.step(1 / 30); T.water = 74; T.food = 66;
    look(-3.6, -.6, 'ne', [1, -.6]); res.push(await send('field')); look(3.2, 13.4, 'ne', [1, -1]); res.push(await send('stall')); look(17.5, 8.6, 'ne', [1, -.2]); res.push(await send('pasture')); T.t = 18.9 * 60; res.push(await send('dusk')); T.t = 21 * 60; look(10.6, 6.8, 'sw', [-1, .6]); res.push(await send('night'));
  }
  FARM.mode = 'title'; setTimeout(() => location.reload(), 300); return res.join(' ');
}
