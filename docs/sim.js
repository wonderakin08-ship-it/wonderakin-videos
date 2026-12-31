// Ball Rivals race physics. The same code runs the visible race and the hidden re-runs that measure real chances.
const Sim = (() => {
  const XL = 60, XR = 1020, BODY = 1030, HOLE = 156, G = 1500, SUB = 4, FPS = 60, LIMIT = 14, PUSH = 300;
  // r radius, m mass, hop eagerness, e bounciness
  const CH = {
    blaze: { r: 52, m: 1.0, hop: 1.3, e: .55 }, splash: { r: 52, m: .9, hop: 1.0, e: .6 },
    boulder: { r: 60, m: 2.4, hop: .6, e: .2 }, zip: { r: 48, m: .7, hop: 1.7, e: .75 },
    duchess: { r: 52, m: 1.0, hop: .75, e: .45 }, sprout: { r: 46, m: .6, hop: .95, e: .6 },
    boo: { r: 50, m: .6, hop: .85, e: .65 }, patch: { r: 54, m: 1.2, hop: 1.0, e: .5 }
  };
  const MOOD = { sleepy: .35, normal: 1, hyped: 1.9 };
  const rng = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  const peg = (x, y) => ({ t: 'peg', x, y, r: 27 }), bump = (x, y, r) => ({ t: 'bumper', x, y, r }),
    spin = (x, y, L, w, p) => ({ t: 'spin', x, y, L, w, p }), shelf = (y, L, w, p, amp = 240) => ({ t: 'shelf', x: 540, amp, y, L, w, p }),
    ham = (x, y, L, r, amp, w, p) => ({ t: 'hammer', x, y, L, r, amp, w, p }), ramp = (x1, y1, x2, y2) => ({ t: 'ramp', a: [x1, y1], b: [x2, y2] });
  // Order = the order in which rooms open up for the player.
  const ROOMS = [
    { id: 'pegs', hole: 540, o: [0, 1, 2, 3].flatMap(r => [...Array(r % 2 ? 6 : 5)].map((_, k) => peg(540 + (k - (r % 2 ? 2.5 : 2)) * 192, 190 + r * 165)).filter(p => p.x > 90 && p.x < 990)) },
    { id: 'bumpers', hole: 540, o: [[250, 230, 66], [540, 330, 80], [830, 230, 66], [330, 560, 70], [750, 560, 70], [540, 740, 52]].map(a => bump(...a)) },
    { id: 'ramps', hole: 760, o: [ramp(XL, 170, 770, 300), ramp(XR, 430, 310, 560), ramp(XL, 690, 560, 770), bump(890, 610, 46)], guide: (x, y) => y < 300 ? 900 : y < 560 ? 170 : 760 },
    { id: 'spinners', hole: 330, o: [spin(330, 290, 165, 2.4, 0), spin(755, 330, 165, -2.4, .6), spin(560, 640, 150, 2.9, .3), peg(140, 560), peg(930, 640)] },
    { id: 'shelves', hole: 250, o: [shelf(230, 210, 1.7, 0), shelf(450, 210, -2, 1.2), shelf(670, 200, 2.3, 2.1, 230)] },
    { id: 'hammers', hole: 720, o: [ham(330, 60, 330, 74, .68, 2.5, 0), ham(740, 230, 330, 74, .68, 2.7, 1.4), peg(200, 640), peg(430, 700), peg(930, 660)] },
    { id: 'zigzag', hole: 300, o: [ramp(XR, 190, 400, 330), bump(170, 400, 54), ramp(XL, 560, 640, 690), bump(905, 620, 54), spin(790, 430, 95, 2.2, 0)], guide: (x, y) => y < 330 ? 240 : y < 690 ? 820 : 300 },
    { id: 'mixer', hole: 800, o: [180, 420, 660, 900].map(x => peg(x, 170)).concat([spin(230, 430, 120, 2.6, 0), spin(540, 430, 120, -2.6, .8), spin(850, 430, 120, 2.6, .4), bump(385, 690, 54), bump(660, 700, 46)]) },
    { id: 'guards', hole: 540, o: [spin(540, 220, 170, 2.6, 0), bump(245, 480, 54), bump(835, 480, 54), bump(540, 600, 60), bump(380, 770, 48), bump(700, 770, 48)] }
  ];
  const floorSegs = h => {
    const hl = h - HOLE / 2, hr = h + HOLE / 2, f = BODY;
    return [[XL, f - Math.min(150, (hl - XL) * .42), hl - 10, f + 4], [XR, f - Math.min(150, (XR - hr) * .42), hr + 10, f + 4], [hl - 10, f, hl - 10, f + 90], [hr + 10, f, hr + 10, f + 90]];
  };
  const pose = (o, t) => {
    if (o.t === 'spin') return [o.x, o.y, o.p + o.w * t];
    if (o.t === 'shelf') return [o.x + o.amp * Math.sin(o.w * t + o.p), o.y, 0];
    const a = o.amp * Math.sin(o.w * t + o.p); return [o.x + o.L * Math.sin(a), o.y + o.L * Math.cos(a), a];
  };
  function create({ room, balls, t0 = 0, seed = 1 }) {
    const R = ROOMS[room], rnd = rng(seed), U = (a, b) => a + (b - a) * rnd();
    const B = balls.map((b, i) => ({ ...b, i, y: -b.r - 1, vx: U(-60, 60), vy: U(-120, 0), a: 0, w: 0, slow: 0, push: 0, next: U(.1, .6), out: -1, hurt: 0 }));
    const st = floorSegs(R.hole).map(s => ({ s, r: 14, e: .3, f: .1 }));
    for (const o of R.o) if (o.t === 'ramp') st.push({ s: [...o.a, ...o.b], r: 14, e: .3, f: .12 });
    const S = { room, B, t: t0, time: 0, exits: [], last: null, hits: [], bumps: {}, over: false };
    const dt = 1 / FPS / SUB;
    function hit(b, nx, ny, d, svx, svy, e, f, kind, oi) { // n points from the obstacle to the ball
      b.x += nx * d; b.y += ny * d;
      const rx = b.vx - svx, ry = b.vy - svy, vn = rx * nx + ry * ny; if (vn >= 0) return;
      const k = -vn > 90 ? 1 + e * b.e * 1.5 : 1, jn = -vn * k; b.vx += nx * jn; b.vy += ny * jn;
      const tx = -ny, ty = nx, vt = rx * tx + ry * ty - b.w * b.r, jt = Math.max(-f * jn, Math.min(f * jn, -vt / 3));
      b.vx += tx * jt; b.vy += ty * jt; b.w -= 2 * jt / b.r;
      if (jn > 170) { S.hits.push({ kind, j: jn, x: b.x - nx * b.r, y: b.y - ny * b.r, i: b.i }); if (jn > 650) b.hurt = .35; }
      if (kind === 'bumper') { const kv = 780 * (1 - (b.guard || 0)) / Math.pow(b.m, .25); b.vx = b.vx * .35 + nx * kv; b.vy = b.vy * .35 + ny * kv; S.bumps[oi] = S.time; b.hurt = .35; }
    }
    function seg(b, x1, y1, x2, y2, r, vx, vy, om, e, f, kind, cx, cy) {
      const dx = x2 - x1, dy = y2 - y1, u = Math.max(0, Math.min(1, ((b.x - x1) * dx + (b.y - y1) * dy) / (dx * dx + dy * dy))), px = x1 + dx * u, py = y1 + dy * u;
      const qx = b.x - px, qy = b.y - py, D2 = qx * qx + qy * qy, m = r + b.r; if (D2 >= m * m || D2 === 0) return;
      const D = Math.sqrt(D2); if (om) { vx = -(py - cy) * om; vy = (px - cx) * om; } hit(b, qx / D, qy / D, m - D, vx, vy, e, f, kind);
    }
    const mov = R.o.map((o, oi) => ({ o, oi })).filter(q => q.o.t !== 'ramp');
    function sub() {
      const t = S.t;
      for (const q of mov) { const o = q.o; if (o.t === 'peg' || o.t === 'bumper') continue; q.p = pose(o, t); if (o.t === 'spin') { q.c = Math.cos(q.p[2]) * o.L; q.s = Math.sin(q.p[2]) * o.L; } else q.v = o.amp * o.w * Math.cos(o.w * t + o.p); }
      for (const b of B) {
        if (b.out >= 0) continue;
        b.vy += G * dt; b.vx += b.push * dt; b.x += b.vx * dt; b.y += b.vy * dt; b.a += b.w * dt;
        if (b.x < XL + b.r) hit(b, 1, 0, XL + b.r - b.x, 0, 0, .4, .25, 'wall');
        if (b.x > XR - b.r) hit(b, -1, 0, b.x - XR + b.r, 0, 0, .4, .25, 'wall');
        for (const q of st) { const s = q.s, m = q.r + b.r; if (b.y + m < (s[1] < s[3] ? s[1] : s[3]) || b.y - m > (s[1] > s[3] ? s[1] : s[3])) continue; seg(b, s[0], s[1], s[2], s[3], q.r, 0, 0, 0, q.e, q.f, 'wall'); }
        for (const Q of mov) {
          const o = Q.o, oi = Q.oi;
          if (o.t === 'peg' || o.t === 'bumper') { const x = b.x - o.x, y = b.y - o.y, m = o.r + b.r, D2 = x * x + y * y; if (D2 < m * m && D2) { const D = Math.sqrt(D2); hit(b, x / D, y / D, m - D, 0, 0, .7, .2, o.t, oi); } continue; }
          const x = Q.p[0], y = Q.p[1];
          if (o.t === 'hammer') {
            const dx = b.x - x, dy = b.y - y, m = o.r + b.r, D = Math.sqrt(dx * dx + dy * dy); if (D >= m || !D) continue;
            const av = Q.v * o.L, a = Q.p[2]; hit(b, dx / D, dy / D, m - D, av * Math.cos(a), -av * Math.sin(a), .9, .2, 'hammer', oi); continue;
          }
          if (o.t === 'shelf') { if (Math.abs(b.y - y) < b.r + 16) seg(b, x - o.L, y, x + o.L, y, 16, Q.v, 0, 0, .3, .5, 'wall'); continue; }
          const ex = b.x - x, ey = b.y - y, m = o.L + b.r + 15; if (ex * ex + ey * ey > m * m) continue;
          seg(b, x - Q.c, y - Q.s, x + Q.c, y + Q.s, 15, 0, 0, o.w, .5, .4, 'spin', x, y); seg(b, x + Q.s, y - Q.c, x - Q.s, y + Q.c, 15, 0, 0, o.w, .5, .4, 'spin', x, y);
        }
      }
      for (let i = 0; i < B.length; i++) for (let j = i + 1; j < B.length; j++) {
        const p = B[i], q = B[j]; if (p.out >= 0 || q.out >= 0) continue;
        const x = q.x - p.x, y = q.y - p.y, m = p.r + q.r, D2 = x * x + y * y; if (D2 >= m * m || !D2) continue;
        const D = Math.sqrt(D2), nx = x / D, ny = y / D, im = 1 / p.m + 1 / q.m, d = m - D;
        p.x -= nx * d / p.m / im; p.y -= ny * d / p.m / im; q.x += nx * d / q.m / im; q.y += ny * d / q.m / im;
        const vn = (q.vx - p.vx) * nx + (q.vy - p.vy) * ny; if (vn >= 0) continue;
        const J = -vn * (1 + (vn < -90 ? p.e * q.e : 0)) / im; p.vx -= J * nx / p.m; p.vy -= J * ny / p.m; q.vx += J * nx / q.m; q.vy += J * ny / q.m;
        if (J > 170) S.hits.push({ kind: 'ball', j: J, x: p.x + nx * p.r, y: p.y + ny * p.r, i });
      }
      S.t += dt;
    }
    S.step = () => { // one frame, 1/60 s
      if (S.over) return; S.hits.length = 0;
      for (let k = 0; k < SUB; k++) sub();
      S.time += 1 / FPS;
      for (const b of B) {
        if (b.out >= 0) continue;
        b.hurt = Math.max(0, b.hurt - 1 / FPS);
        const v = Math.hypot(b.vx, b.vy); if (v > 1500) { b.vx *= 1500 / v; b.vy *= 1500 / v; }
        { // every ball keeps leaning towards the exit; lively ones lean harder
          const dx = (R.guide ? R.guide(b.x, b.y) : R.hole) - b.x; b.push = S.time < .1 ? 0 : Math.max(-1, Math.min(1, dx / 90)) * PUSH * b.hop * MOOD[b.mood || 'normal'] * (1 + .8 * (b.aim || 0));
        }
        b.slow = v < 130 ? b.slow + 1 / FPS : 0;
        if (b.slow > b.next / (b.hop * MOOD[b.mood || 'normal'])) {
          const aim = b.aim || 0, tx = R.guide ? R.guide(b.x, b.y) : R.hole, dx = tx - b.x, n = 90 * (1 - aim);
          b.vx = Math.sign(dx) * Math.min(420 + 160 * aim, 120 + Math.abs(dx) * (.9 + .4 * aim)) + U(-n, n); b.vy = Math.abs(dx) > 50 ? -U(220, 480 - 120 * aim) : -80;
          b.w = b.vx / 60; b.slow = 0; b.next = U(.12, .7);
        }
        if (b.y > BODY + 78) { b.out = S.time; S.exits.push(b.i); }
      }
      const left = B.filter(b => b.out < 0);
      if (left.length === 1 || S.time > LIMIT) { // Munch takes whoever is furthest from the exit
        left.sort((p, q) => q.y - p.y); S.last = left[left.length - 1].i; for (const b of left.slice(0, -1)) S.exits.push(b.i); S.over = true;
      }
    };
    return S;
  }
  const run = (c, first) => { const s = create(c); while (!s.over && !(first && s.exits.length)) s.step(); return s; };
  // Win and last-place counts over n re-runs of the same start. Only hop timing and the tiny release wobble differ.
  function odds(cfg, n, seed = 1, spread = 0, first = false) {
    const w = cfg.balls.map(() => 0), l = cfg.balls.map(() => 0);
    for (let i = 0; i < n; i++) { const s = run({ ...cfg, seed: seed + i * 101, t0: (cfg.t0 || 0) + spread * i / n }, first); w[s.exits[0]]++; if (!first) l[s.last]++; }
    return { w, l, n };
  }
  return { XL, XR, BODY, HOLE, CH, MOOD, ROOMS, pose, floorSegs, create, run, odds, rng };
})();
if (typeof module !== 'undefined') module.exports = Sim;
