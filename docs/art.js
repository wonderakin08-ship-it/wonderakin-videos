// Drawings, ported from the video studio (art.py) to canvas. A ball "look" is {c, top, pat, eyes, brow, mouth}.
const OUT = '#261a38';
const LOOK = {
  blaze: { c: [238, 62, 52], top: 'flame', eyes: 'angry', mouth: 'smirk' }, splash: { c: [52, 152, 235], pat: 'drops', mouth: 'smile' },
  boulder: { c: [140, 146, 158], pat: 'rock', eyes: 'angry', mouth: 'stache' }, zip: { c: [255, 205, 30], pat: 'bolts', mouth: 'grin' },
  duchess: { c: [168, 92, 214], top: 'crown', pat: 'dots', eyes: 'lash', mouth: 'frown' }, sprout: { c: [104, 196, 72], top: 'leaf', mouth: 'smile' },
  boo: { c: [240, 243, 252], eyes: 'big', mouth: 'o' }, patch: { c: [247, 138, 38], pat: 'stripes', eyes: 'patch', mouth: 'smile' }
};
const rgb = (c, f = 1) => `rgb(${c.map(v => Math.round(Math.max(0, Math.min(255, f <= 1 ? v * f : v + (255 - v) * (f - 1))))).join()})`;
const pth = (pts, close = true) => { const p = new Path2D(); p.moveTo(...pts[0]); for (const q of pts.slice(1)) q.length === 2 ? p.lineTo(...q) : p.quadraticCurveTo(...q); if (close) p.closePath(); return p; };
const fill = (g, p, c) => { g.fillStyle = c; g.fill(p); };
const line = (g, p, c = OUT, w = 5) => { g.strokeStyle = c; g.lineWidth = w; g.lineCap = g.lineJoin = 'round'; g.stroke(p); };
const shape = (g, p, c, w = 5) => { fill(g, p, c); line(g, p, OUT, w); };
const oval = (x, y, w, h) => { const p = new Path2D(); p.ellipse(x + w / 2, y + h / 2, w / 2, h / 2, 0, 0, 7); return p; };
const circ = (x, y, r) => oval(x - r, y - r, 2 * r, 2 * r);
function label(g, s, x, y, size, col = '#fff', st = 0, al = 'center') {
  g.font = `900 ${size}px 'Lilita One','Noto Sans','Noto Sans Georgian',sans-serif`; g.textAlign = al; g.textBaseline = 'alphabetic';
  if (st) { g.lineWidth = st; g.lineJoin = 'round'; g.strokeStyle = OUT; g.strokeText(s, x, y); } g.fillStyle = col; g.fillText(s, x, y);
}
const TOPS = {
  none() {}, 
  leaf(g, t) { line(g, pth([[0, -46], [2, -62, -2, -74]], 0), OUT, 11); line(g, pth([[0, -46], [2, -62, -2, -74]], 0), '#468c32', 6); const w = Math.sin(t * 7) * 4; shape(g, pth([[-2, -72], [-34, -98 + w, -42, -70 + w], [-24, -56, -2, -72]]), '#7edc56', 4); shape(g, pth([[-2, -72], [26, -102 - w, 40, -76 - w], [22, -58, -2, -72]]), '#7edc56', 4); },
  flame(g, t) { const w = Math.sin(t * 16) * 5; shape(g, pth([[-34, -36], [-44, -66, -26, -82 + w], [-22, -66, -12, -64], [-10, -88, 8, -102 - w], [6, -82, 18, -70], [26, -78, 30, -88 + w], [44, -62, 34, -36]]), '#ff961e', 4); fill(g, pth([[-18, -40], [-20, -60, -8, -62], [0, -74, 6, -82], [12, -62, 20, -58], [22, -46, 18, -38]]), '#ffde50'); },
  horns(g) { for (const s of [-1, 1]) shape(g, pth([[s * 16, -44], [s * 24, -62, s * 44, -76], [s * 52, -48, s * 38, -30]]), '#ffe2a0', 4); },
  antenna(g, t) { const w = Math.sin(t * 6) * 6; line(g, pth([[0, -46], [0, -66, w, -82]], 0), OUT, 6); shape(g, circ(w, -86, 9), '#ff5a78', 4); },
  spikes(g) { for (const x of [-26, 0, 26]) shape(g, pth([[x - 14, -38], [x * 1.2, -84 + Math.abs(x) * .5], [x + 14, -38]]), '#4fd0c0', 4); }
};
const FRONT = {
  crown(g) { g.save(); g.translate(0, -48); g.rotate(-.14); shape(g, pth([[-26, 6], [-30, -24], [-13, -9], [0, -32], [13, -9], [30, -24], [26, 6]]), '#ffd032', 4); fill(g, circ(0, -4, 5), '#eb3c5a'); g.restore(); },
  cap(g) { shape(g, pth([[-40, -26], [-38, -66, 0, -66], [38, -66, 40, -26], [0, -38, -40, -26]]), '#2f7de0', 4); shape(g, pth([[8, -34], [44, -36, 70, -20], [44, -14, 10, -22]]), '#1f5cb0', 4); fill(g, circ(0, -64, 6), '#fff'); },
  band(g) { shape(g, pth([[-49, -28], [0, -46, 49, -28], [47, -14], [0, -32, -47, -14]]), '#eb3c5a', 4); shape(g, pth([[-48, -20], [-72, -30], [-68, -12], [-76, 2], [-48, -14]]), '#eb3c5a', 4); },
  wizard(g) { shape(g, pth([[-34, -34], [-10, -70, 14, -112], [18, -70, 34, -34]]), '#5a46c8', 4); shape(g, pth([[-52, -30], [0, -46, 52, -30], [0, -20, -52, -30]]), '#4636a0', 4); fill(g, circ(4, -62, 6), '#ffd84a'); }
};
const PATS = {
  none() {}, drops(g, c) { for (const a of [0, 2.094, 4.189]) { g.save(); g.rotate(a); g.globalAlpha = .5; fill(g, oval(-14, -50, 28, 16), rgb(c, 1.5)); g.restore(); } },
  rock(g, c) { for (const q of [[-30, -26, 9], [28, 22, 11], [-8, 36, 7], [34, -22, 6]]) fill(g, circ(...q), rgb(c, .8)); line(g, pth([[-52, 6], [-34, 12], [-28, 2], [-16, 8]], 0), rgb(c, .6), 3); },
  bolts(g, c) { for (const a of [.35, 3.49]) { g.save(); g.rotate(a); fill(g, pth([[-10, -54], [8, -54], [0, -40], [12, -40], [-8, -18], [-2, -34], [-14, -34]]), rgb(c, .82)); g.restore(); } },
  dots(g, c) { for (let a = 0; a < 6; a++) fill(g, circ(40 * Math.cos(a * 1.047), 40 * Math.sin(a * 1.047), 6), rgb(c, 1.4)); },
  stripes(g, c) { fill(g, pth([[-60, 22], [60, 22], [60, 32], [-60, 32]]), rgb(c, .8)); fill(g, pth([[-60, 38], [60, 38], [60, 47], [-60, 47]]), rgb(c, .8)); },
  half(g, c) { fill(g, pth([[0, -60], [60, -60], [60, 60], [0, 60]]), rgb(c, .74)); },
  star(g, c) { const p = []; for (let h = 0; h < 10; h++) { const r = h % 2 ? 20 : 46; p.push([r * Math.sin(h * Math.PI / 5), -r * Math.cos(h * Math.PI / 5)]); } fill(g, pth(p), rgb(c, 1.4)); }
};
function drawBall(g, L, x, y, r, { a = 0, tilt = 0, sq = 0, mood = 'calm', look = [0, 0], t = 0, blink = false } = {}) {
  const c = L.c, R = 52, E = L.eyes || 'plain'; g.save(); g.translate(x, y); g.scale(r / 52 * (1 + sq), r / 52 * (1 - sq));
  g.save(); g.rotate(tilt); (TOPS[L.top] || TOPS.none)(g, t); g.restore();
  const face = circ(0, 0, R), gr = g.createRadialGradient(-16, -20, 0, -16, -20, R * 1.55); gr.addColorStop(0, rgb(c, 1.45)); gr.addColorStop(.42, rgb(c)); gr.addColorStop(1, rgb(c, .62)); fill(g, face, gr);
  g.save(); g.clip(face); g.rotate(a); (PATS[L.pat] || PATS.none)(g, c); g.restore();
  line(g, face, OUT, 5); fill(g, oval(-32, -42, 24, 13), 'rgba(255,255,255,.6)');
  g.rotate(tilt);
  const pat = E === 'patch', cover = () => { line(g, pth([[-48, -24], [0, -30, 50, -20]], 0), OUT, 6); shape(g, pth([[4, -20], [32, -22], [32, -4, 18, 8], [5, -4, 4, -20]]), '#221c2c', 3); };
  if (mood === 'hurt') { for (const s of [-1, 1]) line(g, pth([[s * 26, -16], [s * 10, -7], [s * 26, 2]], 0), OUT, 5.5); fill(g, oval(-9, 13, 18, 16), OUT); if (pat) cover(); }
  else {
    const scared = mood === 'scared', sleepy = mood === 'sleepy', big = E === 'big' ? 2 : 0, [rx, ry, pr] = scared ? [16, 20, 4.5] : [13 + big, 15 + big, 7.5];
    for (const s of [-1, 1]) {
      if (pat && s === 1) continue;
      if (mood === 'happy' || blink) { line(g, pth([[s * 17 - 12, -2], [s * 17, -19, s * 17 + 12, -2]], 0), OUT, 5.5); continue; }
      const e = oval(s * 17 - rx, -6 - ry, 2 * rx, 2 * ry); fill(g, e, '#fff'); g.save(); g.clip(e);
      const px = s * 17 + look[0] * (rx - pr * .7), py = -6 + (sleepy ? 6 : look[1] * (ry - pr * .7)); fill(g, circ(px, py, pr), '#181024'); fill(g, circ(px - 2, py - 2.5, pr * .32), '#fff');
      if (sleepy) { fill(g, pth([[s * 17 - 20, -30], [s * 17 + 20, -30], [s * 17 + 20, -4], [s * 17 - 20, -4]]), rgb(c, .8)); line(g, pth([[s * 17 - 20, -4], [s * 17 + 20, -4]], 0), OUT, 4); }
      g.restore(); line(g, e, OUT, 3.2);
    }
    if (pat) cover();
    if (mood !== 'happy' && !sleepy) for (const s of [-1, 1]) {
      if (pat && s === 1) continue;
      const b = scared ? [-32, -23] : E === 'angry' ? [-13, -25] : E === 'lash' ? [-27, -27] : null; if (b) line(g, pth([[s * 7, b[0]], [s * 30, b[1]]], 0), OUT, 6);
      if (E === 'lash' && !scared) line(g, pth([[s * 29, -14], [s * 37, -20]], 0), OUT, 3.5);
    }
    const M = L.mouth;
    if (scared) shape(g, pth([[-14, 28], [-14, 12, 0, 12], [14, 12, 14, 28], [0, 22, -14, 28]]), '#781428', 3.5);
    else if (sleepy) { const o = 6 + 4 * Math.sin(t * 1.6); fill(g, oval(-6, 20 - o / 2, 12, o), OUT); }
    else if (mood === 'happy') { shape(g, pth([[-18, 10], [0, 16, 18, 10], [16, 34, 0, 34], [-16, 34, -18, 10]]), '#82182c', 3.5); fill(g, oval(-8, 23, 16, 9), '#ff7882'); }
    else if (M === 'stache') shape(g, pth([[0, 12], [-16, 6, -26, 20], [-12, 26, 0, 18], [12, 26, 26, 20], [16, 6, 0, 12]]), '#464854', 3);
    else if (M === 'smirk') line(g, pth([[-12, 22], [2, 14, 14, 16]], 0), OUT, 5);
    else if (M === 'grin') shape(g, pth([[-15, 12], [15, 12], [13, 26, 0, 26], [-13, 26, -15, 12]]), '#fff', 3.5);
    else if (M === 'o') fill(g, oval(-6, 14, 12, 12), OUT);
    else if (M === 'frown') line(g, pth([[-9, 20], [0, 14, 10, 20]], 0), OUT, 5);
    else line(g, pth([[-13, 14], [0, 26, 13, 14]], 0), OUT, 5);
  }
  if (FRONT[L.top]) FRONT[L.top](g);
  if (mood === 'scared') for (let k = 0; k < 2; k++) { const q = (t * 2 + k * .5) % 1; g.globalAlpha = 1 - q; fill(g, oval(34 + q * 16, -34 + q * q * 30, 8, 12), '#8cd7ff'); }
  g.restore();
}
function drawMunch(g, x, y, s, m, look = [0, 0], t = 0, blink = false, chew = 0) {
  g.save(); g.translate(x, y); g.scale(s * (1 + chew * .05), s * (1 - chew * .06));
  const H = 60 + m * 250, ty = -H * .55 - 190, bot = H * .55 + 80, W = 400;
  for (const k of [-1, 1]) { g.save(); g.scale(k, 1); shape(g, pth([[190, ty + 50], [300, ty - 10, 310, ty - 120], [330, ty - 10, 290, ty + 110]]), '#ffe2a0', 9); g.restore(); }
  const body = pth([[-W * .72, ty + 90], [-W * .5, ty - 30, 0, ty - 26], [W * .5, ty - 30, W * .72, ty + 90], [W * 1.02, 0, W * .78, bot - 40], [W * .5, bot + 66, 0, bot + 60], [-W * .5, bot + 66, -W * .78, bot - 40], [-W * 1.02, 0, -W * .72, ty + 90]]);
  const gr = g.createLinearGradient(0, ty, 0, bot + 60); gr.addColorStop(0, '#60cdbe'); gr.addColorStop(1, '#1c7882'); shape(g, body, gr, 11);
  for (const q of [[-250, 40, 26], [262, 90, 20], [-215, 130, 15], [240, -40, 16]]) fill(g, circ(...q), 'rgba(22,100,112,.6)');
  const mw = W * .62, mp = pth([[-mw, -H * .32], [0, -H * .66, mw, -H * .32], [mw * 1.05, H * .62, 0, H * .62], [-mw * 1.05, H * .62, -mw, -H * .32]]); fill(g, mp, '#4a0c26');
  g.save(); g.clip(mp); fill(g, oval(-mw * .6, H * .2, mw * 1.2, H * .8), '#ec6078');
  for (let k = -3; k < 4; k++) { const tx = k * mw * .29, th = 30 + m * 34; fill(g, pth([[tx - 32, -H * .7], [tx + 32, -H * .7], [tx, -H * .5 + th + Math.abs(k) * 6]]), '#fffbee'); fill(g, pth([[tx - 32, H * .8], [tx + 32, H * .8], [tx, H * .56 - th]]), '#fffbee'); }
  g.restore(); line(g, mp, OUT, 9);
  for (const [k, rr] of [[-1, 74], [1, 60]]) {
    const ey = ty + 78;
    if (blink) { line(g, pth([[k * 92 - 50, ey], [k * 92, ey + 26, k * 92 + 50, ey]], 0), OUT, 10); continue; }
    shape(g, circ(k * 92, ey, rr), '#fffae1', 9); fill(g, circ(k * 92 + look[0] * rr * .5, ey + look[1] * rr * .5, rr * .34), '#1e0e28'); fill(g, circ(k * 92 + look[0] * rr * .5 - 7, ey + look[1] * rr * .5 - 9, rr * .1), '#fff');
    line(g, pth([[k * 30, ey - rr * .55], [k * (100 + rr * .75), ey - rr * 1.12]], 0), OUT, 20);
  }
  g.restore();
}
const ROOMC = [[196, 178, 240], [166, 222, 178], [242, 164, 160], [250, 222, 146], [150, 208, 240], [246, 184, 214], [176, 226, 214], [250, 196, 140], [186, 196, 244]];
const TOPY = -400, VH = 1530; // canvas y = room y - TOPY
function drawRoom(g, i) { // everything that never moves; cached by the game
  const R = Sim.ROOMS[i], c = ROOMC[i]; g.save(); g.translate(0, -TOPY);
  const gr = g.createLinearGradient(0, TOPY, 0, Sim.BODY); gr.addColorStop(0, rgb(c, 1.3)); gr.addColorStop(1, rgb(c, .93)); g.fillStyle = gr; g.fillRect(0, TOPY, 1080, VH);
  g.fillStyle = 'rgba(255,255,255,.22)'; for (let y = -340, k = 0; y < Sim.BODY; y += 95, k++) for (let x = 120 + (k % 2) * 75; x < 1020; x += 150) { g.beginPath(); g.arc(x, y, 13, 0, 7); g.fill(); }
  g.fillStyle = rgb(c, .42); g.fillRect(0, TOPY, 48, VH); g.fillRect(1032, TOPY, 48, VH); g.save(); g.beginPath(); g.rect(0, TOPY, 48, VH); g.rect(1032, TOPY, 48, VH); g.clip(); g.strokeStyle = rgb(c, .32); g.lineWidth = 4;
  for (let y = TOPY, k = 0; y < 1140; y += 62, k++) for (const x of [0, 1032]) { g.strokeRect(x - (k % 2 ? 20 : 0), y, 68, 62); } g.restore();
  line(g, pth([[48, TOPY], [48, 1200]], 0), OUT, 8); line(g, pth([[1032, TOPY], [1032, 1200]], 0), OUT, 8);
  const [a, b] = Sim.floorSegs(R.hole), hl = R.hole - Sim.HOLE / 2, hr = R.hole + Sim.HOLE / 2;
  for (const p of [[[48, a[1] - 14], [hl, 1020], [hl, 1200], [48, 1200]], [[1032, b[1] - 14], [hr, 1020], [hr, 1200], [1032, 1200]]]) { const q = pth(p); fill(g, q, rgb(c, .5)); line(g, q, OUT, 8); }
  g.fillStyle = OUT; g.fillRect(hl, 1046, hr - hl, 200);
  g.fillStyle = '#ffd63c'; g.fillRect(hl + 3, 1024, hr - hl - 6, 9);
  // exit sign
  const sx = R.hole, sy = 905, fits = !R.o.some(o => (o.t === 'peg' || o.t === 'bumper') && Math.hypot(o.x - sx, o.y - sy) < 130); if (fits) { g.globalAlpha = .9; const q = new Path2D(); q.roundRect(sx - 70, sy - 34, 140, 62, 16); shape(g, q, '#2fb45f', 7); shape(g, pth([[sx - 16, sy + 30], [sx + 16, sy + 30], [sx, sy + 54]]), '#2fb45f', 6); label(g, 'EXIT', sx, sy + 15, 40); g.globalAlpha = 1; }
  for (const o of R.o) {
    if (o.t === 'ramp') { const p = pth([o.a, o.b], 0); line(g, p, OUT, 36); line(g, p, '#c98a4b', 24); const q = pth([[o.a[0], o.a[1] - 6], [o.b[0], o.b[1] - 6]], 0); line(g, q, '#e6b277', 6); }
    if (o.t === 'peg') { shape(g, circ(o.x, o.y, o.r - 3), '#fff', 7); g.save(); g.clip(circ(o.x, o.y, o.r - 6)); for (const k of [-24, 0, 24]) line(g, pth([[o.x + k - 14, o.y + 30], [o.x + k + 14, o.y - 30]], 0), '#e8433a', 11); g.restore(); }
  }
  g.restore();
}
function drawMovers(g, i, t, bumps = {}, now = 0) {
  Sim.ROOMS[i].o.forEach((o, k) => {
    if (o.t === 'bumper') { const q = Math.max(0, 1 - (now - (bumps[k] ?? -9)) * 5), r = o.r + q * 9 - 3; shape(g, circ(o.x, o.y, r), q > .1 ? '#fff' : '#ff5a78', 8); fill(g, circ(o.x, o.y, r * .62), '#ffd63c'); fill(g, oval(o.x - r * .55, o.y - r * .72, r * .5, r * .28), 'rgba(255,255,255,.7)'); return; }
    if (o.t === 'peg' || o.t === 'ramp') return;
    const [x, y, a] = Sim.pose(o, t);
    if (o.t === 'spin') { for (const [w, c] of [[36, OUT], [23, '#2fb0a4']]) for (const d of [0, Math.PI / 2]) line(g, pth([[x - o.L * Math.cos(a + d), y - o.L * Math.sin(a + d)], [x + o.L * Math.cos(a + d), y + o.L * Math.sin(a + d)]], 0), c, w); shape(g, circ(x, y, 17), '#ffd63c', 6); }
    if (o.t === 'shelf') { line(g, pth([[70, y], [1010, y]], 0), 'rgba(38,26,56,.25)', 5); line(g, pth([[x - o.L, y], [x + o.L, y]], 0), OUT, 38); line(g, pth([[x - o.L, y], [x + o.L, y]], 0), '#2fb0a4', 24); for (const d of [-.7, 0, .7]) fill(g, circ(x + d * o.L, y, 6), OUT); }
    if (o.t === 'hammer') { line(g, pth([[o.x, o.y], [x, y]], 0), OUT, 24); line(g, pth([[o.x, o.y], [x, y]], 0), '#d98a4a', 12); fill(g, circ(o.x, o.y, 15), OUT); shape(g, circ(x, y, o.r - 4), '#4c4668', 9); fill(g, oval(x - 44, y - 52, 36, 20), 'rgba(255,255,255,.3)'); label(g, 'BONK', x, y + 13, 38); }
  });
}
