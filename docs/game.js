{
const $ = s => document.querySelector(s), cv = $('#stage'), g = cv.getContext('2d'), panel = $('#panel');
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`), calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const NAMES = { blaze: 'Blaze', splash: 'Splash', boulder: 'Boulder', zip: 'Zip', duchess: 'Duchess', sprout: 'Sprout', boo: 'Boo', patch: 'Patch' }, IDS = Object.keys(NAMES);
const COLS = [[[255, 110, 160], 0], [[64, 190, 180], 0], [[90, 120, 240], 0], [[250, 170, 40], 0], [[120, 210, 80], 15], [[180, 110, 240], 15], [[230, 60, 60], 15], [[70, 74, 96], 30], [[245, 245, 250], 30], [[255, 214, 70], 50]];
const SHOP = { top: { none: 0, leaf: 0, antenna: 10, spikes: 20, horns: 25, band: 30, cap: 40, flame: 50, wizard: 70, crown: 100 }, eyes: { plain: 0, big: 0, angry: 10, lash: 15, patch: 35 }, mouth: { smile: 0, o: 0, frown: 5, smirk: 10, grin: 20, stache: 40 }, pat: { none: 0, dots: 0, stripes: 10, half: 15, drops: 20, bolts: 30, star: 45 } };
const UPC = [15, 25, 40, 60, 90], CUPS = 3, LEAGUES = 6;

/* saved progress: this browser at once, plus the player's own database row when signed in */
const KEY = 'ball-rivals-game-1';
const guessLang = () => { for (const l of navigator.languages || []) { const k = l.slice(0, 2).toLowerCase(); if (LANGS[k]) return k; } return 'en'; };
const fresh = () => ({ v: 1, pts: 0, earned: 0, races: 0, hits: 0, streak: 0, best: 0, log: [], book: {}, me: { name: '', c: 0, top: 'none', eyes: 'plain', mouth: 'smile', pat: 'none' }, up: { hop: 0, mass: 0, aim: 0, guard: 0 }, own: [], cups: 0, arena: 0, lang: guessLang(), snd: 1, rev: 0 });
const mend = d => { const f = fresh(); return d && d.v === 1 ? { ...f, ...d, me: { ...f.me, ...d.me }, up: { ...f.up, ...d.up }, lang: LANGS[d.lang] ? d.lang : f.lang } : f; };
let S = fresh(), ref = null, saveT = 0; try { S = mend(JSON.parse(localStorage.getItem(KEY))); } catch (e) {}
const push = () => { clearTimeout(saveT); if (ref) saveT = setTimeout(() => ref.set(JSON.parse(JSON.stringify(S))).catch(() => {}), 1200); };
const save = () => { S.rev++; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} push(); };
(async () => {
  try {
    const [db, user] = await Promise.all([window.claude?.use('db'), window.claude?.use('user')]); if (!db || !user) return;
    const id = await user.id(); if (!id) return; const r = db.doc(`data/users/${id}/save`), s = await r.get(); if (s.metadata?.fromCache) return;
    const d = s.exists ? mend(s.data()) : null; ref = r;
    if (d && d.rev > S.rev) { S = d; try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} if (phase === 'scout') paint(); head(); } else if (S.rev) push();
  } catch (e) {}
})();

const T = () => TX[S.lang], myLook = () => ({ c: COLS[S.me.c][0], top: S.me.top, eyes: S.me.eyes, mouth: S.me.mouth, pat: S.me.pat }), myName = () => S.me.name || T().myball;
const look = id => id === 'me' ? myLook() : LOOK[id], nm = id => id === 'me' ? myName() : NAMES[id];
const myStats = () => ({ r: 52, m: 1 + .6 * S.up.mass, hop: .9 + .3 * S.up.hop, e: .5, aim: .19 * S.up.aim, guard: .17 * S.up.guard });
const league = () => Math.min(LEAGUES, 1 + Math.floor(S.cups / CUPS)), openRooms = () => Math.min(9, 3 + Math.floor(S.races / 3));

/* sound */
let ac = null, lastS = 0;
function snd(f, f2, d, type = 'triangle', v = .14, at = 0) { if (!S.snd || !ac) return; const o = ac.createOscillator(), a = ac.createGain(), t = ac.currentTime + at; o.type = type; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(f2, t + d); a.gain.setValueAtTime(v, t); a.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(a).connect(ac.destination); o.start(t); o.stop(t + d); }
const wake = () => { try { ac = ac || new AudioContext(); if (ac.state === 'suspended') ac.resume().catch(() => {}); } catch (e) {} }; addEventListener('pointerdown', wake); addEventListener('keydown', wake);
const tune = n => n.forEach((f, i) => snd(f, f, .22, 'triangle', .16, i * .11));

/* a race */
let mode = 'guess', phase = 'scout', race = null, sim = null, clock = 0, pick = null, eat = null, acc = 0, ct = 0, eatT = 0, res = null, fx = [], jobs = [], O = null, roomCv = document.createElement('canvas'), roomI = -1, lastRoom = -1;
roomCv.width = 1080; roomCv.height = VH;
const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
const SLOT = i => 150 + i * 195, rmood = () => ['sleepy', 'normal', 'normal', 'hyped'][Math.random() * 4 | 0];
function newRace() {
  const n = openRooms(); let room, balls, fav = 0;
  for (let k = 0; k < 7; k++) {
    do room = Math.random() * n | 0; while (room === lastRoom && n > 1);
    if (mode === 'guess') {
      balls = shuffle(IDS).slice(0, 5).map((id, i) => ({ id, ...Sim.CH[id], x: SLOT(i), mood: rmood() }));
      const o = Sim.odds({ room, balls, t0: clock }, 24, k * 977 + S.races, 9, true); fav = Math.max(...o.w) / 24; if (fav >= .34 && fav <= .8) break; // skip races that are a coin toss or already decided
    } else {
      const L = league(), riv = shuffle(IDS).slice(0, 4).map(id => ({ id, ...Sim.CH[id], hop: Sim.CH[id].hop * (.76 + .1 * L), aim: .08 * (L - 1), mood: 'normal' }));
      balls = [...riv.slice(0, 2), { id: 'me', ...myStats(), mood: 'normal' }, ...riv.slice(2)].map((b, i) => ({ ...b, x: SLOT(i) })); break;
    }
  }
  lastRoom = room; race = { room, balls }; pick = eat = res = O = sim = null; jobs = []; fx = []; phase = 'scout'; paint();
}
function start() {
  if (phase !== 'scout' || (mode === 'guess' && pick === null)) return;
  phase = 'count'; ct = 0; paint(); cv.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' });
}
const N = 150;
function launch() {
  const cfg = { room: race.room, balls: race.balls.map(b => ({ ...b })), t0: clock }; race.cfg = cfg; sim = Sim.create({ ...cfg, seed: Math.random() * 1e9 | 0 }); acc = 0; phase = 'run'; snd(300, 90, .3, 'square', .08);
  O = { w: cfg.balls.map(() => 0), l: cfg.balls.map(() => 0), n: 0, alt: {} };
  const seed = Math.random() * 1e8 | 0;
  jobs = [...Array(N)].map((_, i) => () => { const s = Sim.run({ ...cfg, seed: seed + i * 13 }); O.w[s.exits[0]]++; O.l[s.last]++; O.n++; });
  if (mode === 'guess') jobs.push(() => { // what made the favourite the favourite: change one thing at a time and re-run
    const f = O.f = O.w.indexOf(Math.max(...O.w)), tryIt = (k, make, n) => { O.alt[k] = [0, 0]; for (let i = 0; i < n; i++) jobs.push(() => { const s = Sim.run({ ...cfg, balls: make(i), seed: seed + i * 13 + 7 }, true); O.alt[k][0] += s.exits[0] === f; O.alt[k][1]++; }); };
    const put = x => cfg.balls.map((b, i) => i === f ? { ...b, ...x } : b);
    if (cfg.balls[f].mood !== 'normal') tryIt('mood', () => put({ mood: 'normal' }), 80);
    tryIt('body', () => put({ r: 52, m: 1, hop: 1, e: .5 }), 80);
    tryIt('spot', i => { const o = [0, 1, 2, 3, 4].filter(k => k !== f)[i % 4], x = cfg.balls[f].x; return cfg.balls.map((b, k) => k === f ? { ...b, x: cfg.balls[o].x } : k === o ? { ...b, x } : b); }, 100);
  });
}
function finish() { // all jobs are done and the race is over
  const t = T(), first = sim.exits[0], ids = race.balls.map(b => b.id), lines = []; let head;
  const add = (s, p) => lines.push([s, p]);
  if (mode === 'guess') {
    const f = O.f, p = O.w.map(w => w / O.n), ok = first === pick; ids.forEach((id, i) => { const b = S.book[id] = S.book[id] || { r: 0, w: 0 }; b.r++; b.w += i === first; });
    const rooms = openRooms(); S.races++; S.log = [...S.log, [ok ? 1 : 0, +p[pick].toFixed(2), +p[f].toFixed(2)]].slice(-200);
    if (ok) { S.hits++; S.streak++; S.best = Math.max(S.best, S.streak); add('win', 10); if (p[pick] < p[f] - .08) add('brave', 5); if (S.streak > 1) add(['streak', S.streak], Math.min(10, 2 * (S.streak - 1))); }
    else { S.streak = 0; if (p[pick] >= p[f] - .05) add('good', 4); if (sim.exits[1] === pick) add('second', 2); }
    if (eat !== null && sim.last === eat) add('eat', 6);
    let why = 'even', gap = .05; if (p[f] - [...p].sort((a, b) => b - a)[1] > .06) for (const k in O.alt) { const d = p[f] - O.alt[k][0] / O.alt[k][1]; if (d > gap) { gap = d; why = k; } }
    if (why === 'mood' && race.balls[f].mood === 'sleepy') why = 'moodbad'; if (why === 'even' && race.balls[f].mood === 'sleepy' && p[f] > .4) why = 'moodbad';
    res = { ok, first, p, f, why, slept: !ok && race.balls[pick].mood === 'sleepy', open: openRooms() > rooms ? openRooms() - 1 : -1 };
  } else {
    const me = ids.indexOf('me'), place = sim.last === me ? 5 : sim.exits.indexOf(me) + 1, L = league(); S.arena++;
    if (place === 1) { S.cups++; add('aw', 8 + 2 * L); } else if (place === 2) add('a2', 4);
    res = { ok: place === 1, place, p: O.w.map(w => w / O.n), me, newl: league() > L ? league() : 0 };
  }
  res.lines = lines; const sum = lines.reduce((a, l) => a + l[1], 0); S.pts += sum; S.earned += sum; phase = 'done'; save(); paint();
  if (res.ok) { tune([523, 659, 784, 1047]); if (!calm) for (let i = 0; i < 70; i++) fx.push({ x: 540, y: 300, vx: (Math.random() - .5) * 1100, vy: -Math.random() * 900 - 100, c: rgb(LOOK[IDS[i % 8]].c), l: 2.2, s: 12 + Math.random() * 12, k: 'conf' }); } else tune([392, 330]);
}

/* the frame */
let prev = performance.now(), wall = 0;
function frame(now) {
  requestAnimationFrame(frame); const dt = Math.min(.05, (now - prev) / 1000); prev = now; wall += dt;
  if (mode === 'me' || mode === 'book') { if (mode === 'me') portrait(); else bookStage(); return; }
  if (!race) return;
  if (phase === 'scout' || phase === 'count') clock += dt * .8;
  if (phase === 'count') { const a = Math.ceil(ct / .55); ct += dt; if (Math.ceil(ct / .55) !== a && ct < 1.6) snd(440, 440, .1, 'square', .06); if (ct >= 1.65) launch(); }
  if (phase === 'run') {
    const out = sim.B.filter(b => b.out < 0).length; acc += dt * 60 * (out <= 2 && out < sim.B.length ? .6 : .8); // a touch slower than real time, so there is something to see
    while (acc >= 1 && !sim.over) { acc--; const n0 = sim.exits.length; sim.step(); for (const h of sim.hits) { if (h.j > 260 && fx.length < 90) fx.push({ x: h.x, y: h.y, l: .28, s: Math.min(46, h.j / 14), k: 'pop' }); if (wall - lastS > .045 && h.j > 200) { lastS = wall; const v = Math.min(.12, h.j / 7000); h.kind === 'bumper' ? snd(520, 900, .12, 'sine', v) : h.kind === 'hammer' ? snd(170, 60, .2, 'square', v) : snd(260 + 40 * h.i, 150, .07, 'triangle', v); } }
      if (sim.exits.length > n0 && !sim.over) { snd(500, 1000, .16, 'sine', .12); fx.push({ x: Sim.ROOMS[race.room].hole, y: 960, l: 1.1, k: 'tag', s: sim.exits.length, id: race.balls[sim.exits[n0]].id }); } }
    if (sim.over) { phase = 'eat'; eatT = 0; }
  }
  if (phase === 'eat') { const e0 = eatT; eatT += dt; if (e0 < .85 && eatT >= .85) { snd(200, 50, .22, 'sawtooth', .16); } for (const c of [1.15, 1.4, 1.65]) if (e0 < c && eatT >= c) snd(130, 70, .08, 'square', .07); }
  if (jobs.length) { const end = performance.now() + (phase === 'run' ? 5 : 12); while (jobs.length && performance.now() < end) jobs.shift()(); }
  if (phase === 'eat' && eatT > 2 && !jobs.length) finish();
  draw(dt);
}
const ease = u => u * u * (3 - 2 * u), cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
function draw(dt) {
  if (roomI !== race.room) { roomI = race.room; const q = roomCv.getContext('2d'); q.clearRect(0, 0, 1080, VH); drawRoom(q, roomI); }
  const T0 = sim ? sim.t : clock, B = sim ? sim.B : race.balls; g.setTransform(1, 0, 0, 1, 0, 0); g.drawImage(roomCv, 0, 0); g.translate(0, -TOPY);
  let mx = 540, my = -215, m = .12, chew = 0, last = null; const blink = wall % 4.1 < .13;
  if (phase === 'eat' || phase === 'done') { last = sim.B[sim.last]; const u = phase === 'done' ? 9 : eatT, go = ease(cl(u / .8)), back = ease(cl((u - 1.05) / .8)), k = go * (1 - back); mx = 540 + (last.x - 540) * k; my = -215 + (last.y + 215) * k; m = u < .85 ? .12 + .75 * go : cl(.87 - (u - .85) * 9, .04); chew = u > 1 && u < 2 ? Math.sin(u * 24) : 0; }
  const lead = sim && phase === 'run' ? sim.B.filter(b => b.out < 0).sort((a, b) => a.y - b.y)[0] : null, ml = lead ? [cl((lead.x - 540) / 400, -1), .8] : [Math.sin(wall * .9) * .7, .7];
  if (phase !== 'eat') drawMunch(g, mx, my, .5, m, ml, wall, blink, chew);
  drawMovers(g, race.room, T0, sim?.bumps, sim?.time);
  if (!sim) { g.fillStyle = '#ffd63c'; g.fillRect(52, 0, 976, 24); g.save(); g.beginPath(); g.rect(52, 0, 976, 24); g.clip(); g.fillStyle = OUT; for (let x = 30; x < 1040; x += 60) fill(g, pth([[x, 0], [x + 28, 0], [x + 12, 24], [x - 16, 24]]), OUT); g.restore(); line(g, pth([[52, 0], [1028, 0], [1028, 24], [52, 24]]), OUT, 5); }
  B.forEach((b, i) => {
    let x = b.x, y = b.y ?? -b.r, o = { t: wall + i, blink: (wall + i * 1.7) % 3.6 < .12 };
    if (!sim) {
      y = -b.r - 2; const hy = b.mood === 'hyped', sl = b.mood === 'sleepy', ph = (wall * (hy ? 2.6 : 1) + i * .37) % 1;
      if (hy) { y -= Math.sin(ph * Math.PI) * 26; o.sq = ph < .1 || ph > .9 ? .08 : -.03; o.look = [Math.sin(wall * 6 + i) * .7, .4]; o.blink = false; }
      else if (sl) { o.mood = 'sleepy'; o.tilt = .16 + Math.sin(wall * 1.3 + i) * .05; o.sq = Math.sin(wall * 1.6 + i) * .03; o.blink = false; }
      else o.look = [Math.sin(wall * .8 + i * 2) * .8, .5];
    } else {
      if (b.out >= 0) return; if (phase !== 'run' && i !== sim.last) return; if (phase === 'done' || (phase === 'eat' && eatT > .85)) return;
      o.a = b.a; o.tilt = cl(b.vx / 1500, -.35, .35); const v = Math.hypot(b.vx, b.vy) || 1; o.look = [b.vx / v * .8, b.vy / v * .8];
      const left = sim.B.length - sim.exits.length; o.mood = phase === 'eat' ? 'scared' : b.hurt > 0 ? 'hurt' : left <= 2 ? 'scared' : b.y > 800 ? 'happy' : b.mood === 'sleepy' && sim.time < 1.2 ? 'sleepy' : 'calm'; o.sq = b.hurt > .25 ? .1 : 0;
    }
    drawBall(g, look(b.id), x, y, b.r, o);
    if (!sim && b.mood === 'sleepy') { const q = (wall * .5 + i * .3) % 1; g.globalAlpha = 1 - q; label(g, 'z', x + 40 + q * 18, y - 40 - q * 40, 30 + q * 16, '#fff', 7); g.globalAlpha = 1; }
    const mine = mode === 'arena' ? b.id === 'me' : i === pick;
    if (mine || (mode === 'guess' && i === eat)) { const yy = y - b.r - (look(b.id).top && look(b.id).top !== 'none' ? 62 : 26) + Math.sin(wall * 6) * 5; shape(g, pth([[x - 20, yy - 24], [x + 20, yy - 24], [x, yy + 4]]), mine ? '#8fe0d2' : '#ff7a6a', 6); }
  });
  if (phase === 'eat') drawMunch(g, mx, my, .5, m, [0, .8], wall, eatT > 1.1, chew);
  fx = fx.filter(f => (f.l -= dt) > 0);
  for (const f of fx) {
    if (f.k === 'pop') { const q = 1 - f.l / .28; g.globalAlpha = 1 - q; for (let k = 0; k < 6; k++) { const a = k * 1.047 + .3, r = f.s * (.4 + q); line(g, pth([[f.x + Math.cos(a) * r, f.y + Math.sin(a) * r], [f.x + Math.cos(a) * r * 1.5, f.y + Math.sin(a) * r * 1.5]], 0), '#fff', 6); } }
    else if (f.k === 'tag') { const q = 1 - f.l / 1.1; g.globalAlpha = cl(f.l * 3); label(g, `${f.s}. ${nm(f.id)}`, cl(f.x, 200, 880), f.y - q * 110, 58, f.s === 1 ? '#ffd63c' : '#fff', 14); }
    else { f.vy += 1100 * dt; f.x += f.vx * dt; f.y += f.vy * dt; g.save(); g.translate(f.x, f.y); g.rotate(f.l * 6); g.globalAlpha = cl(f.l); g.fillStyle = f.c; g.fillRect(-f.s / 2, -f.s / 3, f.s, f.s / 1.5); g.restore(); }
    g.globalAlpha = 1;
  }
  if (phase === 'count') { const k = 3 - Math.floor(ct / .55), u = (ct / .55) % 1; label(g, String(Math.max(1, k)), 540, 560, 300 * (1.15 - u * .2), '#fff', 34); }
  if (phase === 'done') {
    const id = race.balls[sim.exits[0]].id, y = 370 - Math.abs(Math.sin(wall * 5)) * 46; g.fillStyle = 'rgba(38,26,56,.45)'; g.fillRect(0, TOPY, 1080, VH);
    shape(g, pth([[330, 530], [750, 530], [750, 720], [330, 720]]), '#ffc93c', 9); label(g, '1', 540, 684, 160, '#fff', 20); drawBall(g, look(id), 540, y, 150, { mood: 'happy', t: wall }); label(g, nm(id), 540, 822, 84, '#ffd63c', 18);
    drawMunch(g, 540, -215, .5, .04, [0, .6], wall, blink, 0);
  }
}
function ground(c) { g.setTransform(1, 0, 0, 1, 0, 0); g.fillStyle = rgb(c, 1.25); g.fillRect(0, 0, 1080, VH); g.fillStyle = 'rgba(255,255,255,.35)'; for (let y = 60, k = 0; y < VH; y += 110, k++) for (let x = (k % 2) * 80 + 40; x < 1080; x += 160) { g.beginPath(); g.arc(x, y, 17, 0, 7); g.fill(); } g.fillStyle = rgb(c, .6); g.fillRect(0, 1130, 1080, 400); line(g, pth([[0, 1130], [1080, 1130]], 0), OUT, 10); }
function portrait() {
  ground([150, 208, 240]); g.fillStyle = 'rgba(38,26,56,.3)'; g.fill(oval(300, 1130, 480, 70)); const h = Math.abs(Math.sin(wall * 2.6)) * 70, L = myLook();
  drawBall(g, L, 540, 890 - h, 265, { t: wall, a: Math.sin(wall * .7) * .3, look: [Math.sin(wall) * .6, 0], blink: wall % 3.4 < .13, sq: h < 9 ? .06 : 0 }); label(g, myName(), 540, 1340, Math.min(110, 1500 / Math.max(6, myName().length)), '#fff', 22);
}
function bookStage() { ground([250, 222, 146]); drawMunch(g, 540, 330, .72, .3 + .1 * Math.sin(wall * 2), [Math.sin(wall), .8], wall, wall % 4 < .13); IDS.forEach((id, i) => drawBall(g, LOOK[id], 170 + (i % 4) * 247, (i < 4 ? 780 : 1030) - Math.abs(Math.sin(wall * 3 + i)) * 26, 88, { t: wall + i, blink: (wall + i) % 3.3 < .12, look: [0, -.6] })); }

/* panels */
const face = (id, o = '') => `<canvas width="140" height="140" data-id="${id}" ${o}></canvas>`;
function faces() { panel.querySelectorAll('canvas[data-id]').forEach(c => { const q = c.getContext('2d'); let L = look(c.dataset.id); if (c.dataset.k) L = { ...L, [c.dataset.k]: c.dataset.k === 'c' ? COLS[c.dataset.v][0] : c.dataset.v }; q.clearRect(0, 0, 140, 140); drawBall(q, L, 70, 86, 46, { t: 1 }); }); }
const head = () => { $('#pts').textContent = T().pts(S.pts); $('#code').textContent = S.lang.toUpperCase(); $('#lang').value = S.lang; document.documentElement.lang = S.lang; $('#snd').innerHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9z" fill="currentColor"/>${S.snd ? '<path d="M17 9a4 4 0 0 1 0 6M19.5 6.500a8 8 0 0 1 0 11"/>' : '<path d="M17 9.500l5 5M22 9.500l-5 5"/>'}</svg>`; $('#snd').setAttribute('aria-pressed', !!S.snd); $('#tabs').innerHTML = ['guess', 'arena', 'me', 'book'].map((m, i) => `<button data-tab="${m}" aria-current="${m === mode}">${T().tabs[i]}</button>`).join(''); };
const lines = () => res.lines.length ? `<ul class="pts">${res.lines.map(([k, p]) => `<li><span>${Array.isArray(k) ? T()[k[0]](k[1]) : k === 'aw' ? T().a1 : T()[k]}</span><b>+${p}</b></li>`).join('')}</ul>` : `<p>${T().nil}. ${T().again}</p>`;
const bars = (p, me, ids) => p.map((v, i) => [v, i]).sort((a, b) => b[0] - a[0]).map(([v, i]) => `<div class="bar ${i === me ? 'me' : ''}"><span>${esc(nm(ids[i]))}</span><i style="width:${Math.max(1, v * 100)}%"></i><span>${Math.round(v * 100)}%</span></div>`).join('');
function paint() {
  head(); const t = T(); let h = '';
  if (mode === 'guess') {
    const ids = race.balls.map(b => b.id), row = (k, sel) => `<div class="row">${ids.map((id, i) => `<button class="pick ${k}" data-${k}="${i}" aria-pressed="${sel === i}">${face(id)}${nm(id)}</button>`).join('')}</div>`;
    if (phase === 'scout') h = `<h2>${t.q1}</h2>${pick === null ? `<p class="small">${t.q1b}</p>` : ''}${row('pick', pick)}${pick !== null ? `<h2 style="margin-top:12px">${t.q2}</h2><p class="small">${t.q2b}</p>${row('eat', eat)}` : ''}<button class="go" id="go" ${pick === null ? 'disabled' : ''}>${pick === null ? t.choose : t.go}</button>${S.races < 4 && pick === null ? help() : ''}`;
    else if (phase !== 'done') h = `<h2>${t.running}</h2><div class="box small">${t.yours}: <b>${nm(ids[pick])}</b>${eat !== null ? `<br>${t.eaten}: <b>${nm(ids[eat])}</b>` : ''}</div>`;
    else h = `<h2>${(res.ok ? t.hit : t.miss)(nm(ids[res.first]))}</h2>${lines()}<button class="go" id="next">${t.next}</button><div class="box"><h2>${t.odds}</h2>${bars(res.p, pick, ids)}<p class="small" style="margin:8px 0">${t.oddsb(O.n)}</p><p style="margin:0"><b>${t.why[res.why](nm(ids[res.f]))}</b>${res.slept ? ' ' + t.slept(nm(ids[pick])) : ''}</p></div>${res.open >= 0 ? `<div class="box"><b>${t.open(t.rooms[res.open])}</b></div>` : ''}`;
  } else if (mode === 'arena') {
    const L = league(), top = `<p class="small"><b>${t.league(L)}</b>. ${L === LEAGUES ? t.top(S.cups) : t.cups(S.cups, L * CUPS - S.cups)}</p>`;
    if (phase === 'scout') h = `<h2>${t.arena}</h2>${top}<p>${t.arenab}</p><div class="row"><button class="buy" data-mv="-1">← ${t.left}</button><button class="buy" data-mv="1">${t.right} →</button></div><button class="go" id="go">${t.go}</button>`;
    else if (phase !== 'done') h = `<h2>${t.running}</h2>${top}`;
    else h = `<h2>${res.place === 1 ? t.aw : res.place === 2 ? t.a2 : res.place === 5 ? t.ae : t.am(res.place)}</h2>${lines()}${res.newl ? `<div class="box"><b>${t.newl(res.newl)}</b></div>` : ''}<button class="go" id="next">${t.next}</button><div class="box"><p><b>${t.chance(Math.round(res.p[res.me] * 100))}</b> ${res.ok ? '' : t.tip}</p>${bars(res.p, res.me, race.balls.map(b => b.id))}</div>${top}`;
  } else if (mode === 'me') {
    const sw = (k, title, list) => `<b>${title}</b><div class="sw">${list.map(([v, c]) => { const own = !c || S.own.includes(k + v), on = String(S.me[k]) === String(v); return `<button data-buy="${k}" data-v="${v}" data-c="${own ? 0 : c}" aria-pressed="${on}" aria-label="${title} ${v}" ${!own && S.pts < c ? 'disabled style="opacity:.55"' : ''}>${face('me', `data-k="${k}" data-v="${v}"`)}${own ? '' : c}</button>`; }).join('')}</div>`;
    h = `<h2>${t.upg}</h2><p class="small">${t.upb}</p><div class="box">${Object.keys(S.up).map(k => { const l = S.up[k], c = UPC[l]; return `<div class="up"><div><b>${t.up[k][0]}</b><div class="small">${t.up[k][1]}</div><div class="pips">${UPC.map((_, i) => `<i class="${i < l ? 'on' : ''}"></i>`).join('')}</div></div><button class="buy" data-up="${k}" aria-label="${t.up[k][0]} ${c ?? ''}" ${c === undefined || S.pts < c ? 'disabled' : ''}>${c ?? t.max}</button></div>`; }).join('')}</div>
    <h2>${t.me}</h2><div class="box"><label for="name"><b>${t.name}</b></label><input id="name" maxlength="12" autocomplete="off" value="${esc(S.me.name)}" placeholder="${t.myball}">${sw('c', t.col, COLS.map((c, i) => [i, c[1]]))}${sw('top', t.topp, Object.entries(SHOP.top))}${sw('eyes', t.face, Object.entries(SHOP.eyes))}${sw('mouth', t.mouth, Object.entries(SHOP.mouth))}${sw('pat', t.pat, Object.entries(SHOP.pat))}</div>`;
  } else {
    const n = S.log.length, k = Math.min(20, n), l = S.log.slice(-k), pc = (a, i) => a.reduce((x, y) => x + y[i], 0) / a.length, b = (s, v, me) => `<div class="bar ${me ? 'me' : ''}"><span>${s}</span><i style="width:${Math.max(1, v * 100)}%"></i><span>${Math.round(v * 100)}%</span></div>`;
    h = `<h2>${t.book}</h2>${n ? `<div class="box"><div class="big"><div><b>${S.races}</b>${t.races}</div><div><b>${S.hits}</b>${t.hits}</div><div><b>${S.best}</b>${t.ser}</div></div><p style="margin:14px 0 4px"><b>${t.last(k)}</b></p>${b(t.you, pc(l, 0), 1)}${b(t.luck, .2)}${b(t.best, pc(l, 2))}<p class="small" style="margin:8px 0 0">${t.bookb}</p></div>` : `<div class="box">${t.nob}</div>`}${help()}<h2>${t.chars}</h2><div class="box">${IDS.map(id => `<div class="ch">${face(id)}<div><b>${NAMES[id]}</b><div class="small">${t.tr[id]}</div></div><b>${S.book[id] ? t.seen(S.book[id].w, S.book[id].r) : ''}</b></div>`).join('')}<p class="small" style="margin:8px 0 0">${t.seenb}</p></div>`;
  }
  panel.innerHTML = h; faces();
}
const help = () => `<div class="box small" style="margin-top:12px"><b>${T().help[0]}</b><ul style="margin:6px 0 0;padding-left:20px">${T().help.slice(1).map(x => `<li>${x}</li>`).join('')}</ul></div>`;
const again = sel => panel.querySelector(sel)?.focus({ preventScroll: true });
function choose(i, k) { if (phase !== 'scout' || mode !== 'guess') return; if (k === 'eat') eat = eat === i || i === pick ? null : i; else { pick = i; if (eat === i) eat = null; } snd(600, 760, .07, 'sine', .1); paint(); again(`[data-${k}="${i}"]`); }
function move(d, to) { const b = race.balls, i = b.findIndex(q => q.id === 'me'), j = to ?? i + d; if (phase !== 'scout' || j < 0 || j > 4 || i === j) return; [b[i], b[j]] = [b[j], b[i]]; b.forEach((q, k) => q.x = SLOT(k)); snd(500, 620, .07, 'sine', .1); }
panel.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b || b.disabled) return; const d = b.dataset;
  if (d.pick) choose(+d.pick, 'pick'); else if (d.eat) choose(+d.eat, 'eat'); else if (b.id === 'go') start(); else if (b.id === 'next') { newRace(); scrollTo({ top: 0, behavior: calm ? 'auto' : 'smooth' }); } else if (d.mv) move(+d.mv);
  else if (d.up) { const c = UPC[S.up[d.up]]; if (c && S.pts >= c) { S.pts -= c; S.up[d.up]++; save(); tune([523, 784]); paint(); again(`[data-up=${d.up}]`); } }
  else if (d.buy) { const c = +d.c, v = d.buy === 'c' ? +d.v : d.v; if (S.pts < c) return; if (c) { S.pts -= c; S.own.push(d.buy + d.v); tune([523, 784]); } S.me[d.buy] = v; save(); paint(); again(`[data-buy=${d.buy}][data-v="${d.v}"]`); }
});
panel.addEventListener('input', e => { if (e.target.id === 'name') { S.me.name = e.target.value.trim().slice(0, 12); save(); } });
cv.addEventListener('click', e => { if (phase !== 'scout' || !race || (mode !== 'guess' && mode !== 'arena')) return; const r = cv.getBoundingClientRect(), x = (e.clientX - r.left - cv.clientLeft) / cv.clientWidth * 1080, y = (e.clientY - r.top - cv.clientTop) / cv.clientHeight * VH + TOPY; if (y > 60 || y < -190) return; const i = Math.round((x - 150) / 195); if (i < 0 || i > 4) return; mode === 'guess' ? choose(i, 'pick') : move(0, i); });
const RES = ['guess', 'arena'];
$('#tabs').addEventListener('click', e => { const m = e.target.closest('button')?.dataset.tab; if (!m || m === mode) return; mode = m; if (RES.includes(m)) newRace(); else { phase = 'scout'; race = null; jobs = []; sim = null; paint(); } $(`[data-tab=${m}]`).focus({ preventScroll: true }); });
$('#lang').innerHTML = Object.entries(LANGS).map(([k, v]) => `<option value="${k}">${v}</option>`).join(''); $('#lang').addEventListener('change', e => { S.lang = e.target.value; save(); paint(); }); $('#snd').addEventListener('click', () => { S.snd = S.snd ? 0 : 1; save(); head(); });
newRace(); requestAnimationFrame(t => { prev = t; frame(t); }); document.fonts?.ready.then(() => { roomI = -1; });
}
