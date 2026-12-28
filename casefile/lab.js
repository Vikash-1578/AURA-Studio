// Nine shots from the lab and the archive. Bands, needles and circles here are drawings that explain; they are never evidence.
"use strict";
const SLIDE = {}, shotOf = name => { if (!SLIDE[name]) { const i = new Image(); i.src = art(name).url; i.style.display = "none"; document.body.append(i); SLIDE[name] = i; } return SLIDE[name]; };
const bench = (root, s, draw) => { const c = document.createElement("canvas"); c.width = W; c.height = H; c.style.cssText = "position:absolute;inset:0"; root.append(c); const g = c.getContext("2d"); g.imageSmoothingQuality = "high"; painters.push([+root.id.slice(1), t => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.filter = "none"; g.globalCompositeOperation = "source-over"; g.clearRect(0, 0, W, H); draw(g, t); }]); return c; };
const part = (t, a, d) => clamp((t - a) / d), calm = v => v * v * (3 - 2 * v);
const cover = (g, i, x, y, w, h, z = 1, u = .5, v = .5) => { const k = Math.max(w / i.width, h / i.height) * z, a = w / k, b = h / k; g.drawImage(i, (i.width - a) * u, (i.height - b) * v, a, b, x, y, w, h); };
const print2 = (g, words, x, y, size, { color = "#f4efe2", font = "Oswald", align = "center", alpha = 1, edge = "#000b", wide } = {}) => { if (alpha <= 0) return; if (wide) size = Math.min(size, 100 * wide / measure(words, font, 100)); g.save(); g.globalAlpha *= alpha; g.font = `${size}px ${font}`; g.textAlign = align; g.textBaseline = "middle"; g.lineJoin = "round"; if (edge) { g.strokeStyle = edge; g.lineWidth = size * .16; g.strokeText(words, x, y); } g.fillStyle = color; g.fillText(words, x, y); g.restore(); };
const plaque = (g, x, y, w, h, r, color) => { g.fillStyle = color; g.beginPath(); g.roundRect(x, y, w, h, r); g.fill(); };

// 21. An old video tape: bent lines, a tracking band, the counter
STYLES.vhs = (root, s) => {
  const all = s.items.map(m => shotOf(m.photo)), low = document.createElement("canvas"); low.width = 360; low.height = 640; const q = low.getContext("2d");
  bench(root, s, (g, t) => {
    let k = 0; s.items.forEach((m, i) => { if (t >= m.t) k = i; }); const f = Math.floor(t * 30), jump = part(t, s.items[k].t, .35), z = 1.02 + .05 * part(t, s.items[k].t, 4); q.filter = "contrast(1.15) brightness(1.02)"; cover(q, all[k], 0, 0, 360, 640, z); q.filter = "none";
    const roll = jump < 1 && k ? (1 - jump) * 640 * .5 : 0; g.fillStyle = "#000"; g.fillRect(0, 0, W, H);
    for (let y = 0; y < 640; y += 4) { const band = ((y / 640 + t * .23) % 1), bad = band > .9 ? (band - .9) * 10 : 0, x = Math.sin(y * .05 + t * 7) * 2 + (R(f * 3 + y) - .5) * (3 + bad * 110 + (1 - jump) * 90) + (y > 610 ? (y - 610) * 2.4 : 0); g.drawImage(low, 0, (y + roll) % 640, 360, 4, x * 1.4, y * 3, W, 12.5); if (bad > .1) { g.fillStyle = `rgba(255,255,255,${.12 + .4 * R(f + y)})`; g.fillRect(R(f * 7 + y) * W, y * 3, 90 + R(y + f * 5) * 420, 5); } }
    g.globalCompositeOperation = "screen"; g.globalAlpha = .13; g.drawImage(low, 0, 0, 360, 640, 16, 0, W, H); g.globalAlpha = 1; g.globalCompositeOperation = "source-over"; g.fillStyle = "#0004"; for (let y = 0; y < H; y += 6) g.fillRect(0, y, W, 2.4);
    for (let i = 0; i < 160; i++) { g.fillStyle = `rgba(255,255,255,${R(i + f * 11) * .35})`; g.fillRect(R(i * 3 + f * 13) * W, R(i * 5 + f * 17) * H, 5, 3); }
    const v = g.createRadialGradient(540, 960, 600, 540, 960, 1150); v.addColorStop(0, "#0000"); v.addColorStop(1, "#000c"); g.fillStyle = v; g.fillRect(0, 0, W, H);
    const u = s.start, sec = (s.from || 0) + t - u; print2(g, "PLAY", 70, 262, 96, { font: "Oswald", align: "left" }); g.fillStyle = "#f4efe2"; g.beginPath(); g.moveTo(290, 224); g.lineTo(290, 290); g.lineTo(344, 257); g.fill(); print2(g, `${two(sec / 3600)}:${two(sec / 60 % 60)}:${two(sec % 60)}`, 1010, 262, 84, { font: "Oswald", align: "right" }); if (s.date) print2(g, s.date, 70, 1790, 88, { font: "Oswald", align: "left" });
  }); says(root, s);
};

// 22. Circles from phone towers close in on one spot
STYLES.tower = (root, s) => {
  const i = shotOf(s.photo), P = m => [m.x * W, m.y * H], hit = s.found || { t: s.end - 1.1 };
  bench(root, s, (g, t) => {
    g.filter = "brightness(.62) contrast(1.15)"; cover(g, i, 0, 0, W, H, 1.02 + .05 * part(t, s.start, s.end - s.start)); g.filter = "none"; g.fillStyle = "#07131c55"; g.fillRect(0, 0, W, H);
    const arcs = s.items.map(m => ({ m, p: P(m), r: m.r * W * calm(part(t, m.t + .15, .7)) }));
    for (const { m, p, r } of arcs) { if (t < m.t) continue; g.fillStyle = AMBER + "1f"; g.beginPath(); g.arc(...p, r, 0, 7); g.fill(); g.strokeStyle = AMBER; g.lineWidth = 6; g.setLineDash([22, 14]); g.lineDashOffset = -t * 40; g.stroke(); g.setLineDash([]); for (let k = 0; k < 2; k++) { const w = ((t * .7 + k / 2) % 1); g.globalAlpha = 1 - w; g.lineWidth = 4; g.beginPath(); g.arc(...p, r * w, 0, 7); g.stroke(); } g.globalAlpha = 1; }
    const h = part(t, hit.t, .35); if (h) { g.save(); for (const { p, r } of arcs) { g.beginPath(); g.arc(...p, r, 0, 7); g.clip(); } g.fillStyle = `rgba(200,49,43,${.75 * h})`; g.fillRect(0, 0, W, H); g.restore(); }
    for (const { m, p } of arcs) { const k = part(t, m.t, .25); if (!k) continue; const [x, y] = p; g.save(); g.translate(x, y); g.scale(k, k); g.strokeStyle = "#0b0b0c"; for (const [w, c] of [[17, "#0b0b0c"], [8, "#f4efe2"]]) { g.strokeStyle = c; g.lineWidth = w; g.lineCap = "round"; g.beginPath(); g.moveTo(-34, 60); g.lineTo(0, -62); g.lineTo(34, 60); g.moveTo(-23, 20); g.lineTo(26, 30); g.moveTo(23, 20); g.lineTo(-14, -14); g.stroke(); for (const q of [-1, 1]) { g.beginPath(); g.arc(0, -64, 32, q > 0 ? -.8 : Math.PI - .8, q > 0 ? .8 : Math.PI + .8); g.stroke(); } } g.restore(); if (m.name) print2(g, m.name, clamp(x, 170, W - 170), y + 106, 46, { alpha: k }); }
    if (h && hit.x != null) { const [x, y] = P(hit), z = 1 + (1 - h) * 3; g.strokeStyle = "#fff"; g.lineWidth = 7; g.beginPath(); g.arc(x, y, 46 * z, 0, 7); g.moveTo(x - 80 * z, y); g.lineTo(x - 26, y); g.moveTo(x + 80 * z, y); g.lineTo(x + 26, y); g.moveTo(x, y - 80 * z); g.lineTo(x, y - 26); g.moveTo(x, y + 80 * z); g.lineTo(x, y + 26); g.stroke(); }
  }); says(root, s);
};

// 23. An ultraviolet lamp finds what the eye cannot
STYLES.uv = (root, s) => {
  const i = shotOf(s.photo), lay = document.createElement("canvas"); lay.width = W; lay.height = H; const q = lay.getContext("2d");
  bench(root, s, (g, t) => {
    let a = s.path[0], b = a; s.path.forEach((m, k) => { if (m.t <= t) { a = m; b = s.path[k + 1] || m; } }); const p = b === a ? 0 : calm(part(t, a.t, b.t - a.t)), x = a.x + (b.x - a.x) * p, y = a.y + (b.y - a.y) * p, r = s.size || 430;
    g.filter = "brightness(.3) contrast(1.1)"; cover(g, i, 0, 0, W, H, 1.04); g.filter = "none"; g.fillStyle = "#0b061c80"; g.fillRect(0, 0, W, H);
    q.globalCompositeOperation = "source-over"; q.clearRect(0, 0, W, H); q.filter = "brightness(.95) contrast(1.25)"; cover(q, i, 0, 0, W, H, 1.04); q.filter = "none"; q.globalCompositeOperation = "multiply"; q.fillStyle = "#6a3cff"; q.fillRect(0, 0, W, H); q.globalCompositeOperation = "source-over";
    q.shadowColor = "#7dffb0"; q.shadowBlur = 46; for (const m of s.lines) for (let k = 0; k < 2; k++) print2(q, m.text, m.x || 540, m.y || 900, m.size || 170, { font: "Hand", color: "#d6ffe2", edge: "", wide: 920 }); q.shadowBlur = 0; for (let k = 0; k < 70; k++) { q.fillStyle = `rgba(190,255,215,${.2 + .6 * R(k)})`; q.beginPath(); q.arc(R(k + 5) * W, R(k + 90) * H, 2 + R(k + 40) * 6, 0, 7); q.fill(); }
    q.globalCompositeOperation = "destination-in"; const m = q.createRadialGradient(x, y, r * .3, x, y, r * 1.15); m.addColorStop(0, "#000"); m.addColorStop(.7, "#000c"); m.addColorStop(1, "#0000"); q.fillStyle = m; q.fillRect(0, 0, W, H); q.globalCompositeOperation = "source-over"; g.drawImage(lay, 0, 0);
    g.globalCompositeOperation = "screen"; const h = g.createRadialGradient(x, y, 20, x, y, r * 1.6); h.addColorStop(0, "#7a4dff66"); h.addColorStop(1, "#3a10a000"); g.fillStyle = h; g.fillRect(0, 0, W, H);
  }); says(root, s);
};

// 24. Bars on a glowing plate, and the two that agree
STYLES.dna = (root, s) => {
  const i = shotOf(s.photo), n = s.lanes.length, w = 860 / n, seed = k => s.lanes[k].seed ?? k + 3, bars = k => [...Array(11)].map((_, j) => .06 + (j + .15 + .7 * R(seed(k) * 31 + j)) / 11 * .88), [m0, m1] = s.match || [], at = s.matchAt || s.start + 2;
  bench(root, s, (g, t) => {
    g.filter = "brightness(.3) blur(6px)"; cover(g, i, 0, 0, W, H, 1.08); g.filter = "none"; g.save(); g.shadowColor = "#bfe0ff66"; g.shadowBlur = 90; plaque(g, 80, 330, 920, 1140, 18, "#0d141b"); g.restore(); const u = g.createLinearGradient(0, 330, 0, 1470); u.addColorStop(0, "#1b2a38"); u.addColorStop(1, "#0a1016"); plaque(g, 96, 346, 888, 1108, 10, u);
    const run2 = calm(part(t, s.start + .1, s.over || 1.4)), yes = part(t, at, .4);
    s.lanes.forEach((l, k) => { const x = 110 + (k + .5) * w, on = yes && (k === m0 || k === m1); print2(g, l.name, x, 402, 50, { wide: w - 14, color: on ? AMBER : "#f4efe2" }); if (on) { g.strokeStyle = AMBER; g.lineWidth = 8 * yes; g.strokeRect(x - w * .47, 446, w * .94, 990); } bars(k).forEach((v, j) => { const y = 470 + 950 * v * run2, c = on ? AMBER : "#e6f2ff"; g.globalAlpha = (.45 + .55 * R(seed(k) * 17 + j)) * Math.min(1, run2 * 3); g.shadowColor = c; g.shadowBlur = 22; plaque(g, x - w * .36, y, w * .72, 10 + 13 * R(seed(k) * 5 + j), 6, c); g.shadowBlur = 0; g.globalAlpha = 1; if (yes && k === m0) { const z = 110 + (m1 + .5) * w; g.strokeStyle = AMBER; g.globalAlpha = .55 * yes; g.lineWidth = 3; g.setLineDash([9, 9]); g.beginPath(); g.moveTo(x, y + 9); g.lineTo(x + (z - x) * yes, y + 9); g.stroke(); g.setLineDash([]); g.globalAlpha = 1; } }); });
    print2(g, s.note2 || "ILLUSTRATION", 960, 1500, 30, { align: "right", color: "#ffffff90" });
  }); says(root, s);
};

// 25. A film hung on a light box
STYLES.xray = (root, s) => {
  const i = shotOf(s.print), a = s.print; bench(root, s, (g, t) => {
    const k = t - s.start, on = k < .12 ? .15 : k < .2 ? .8 : k < .3 ? .25 : 1, drop3 = calm(part(t, s.start - .1, .35)); g.fillStyle = "#08090a"; g.fillRect(0, 0, W, H); g.save(); g.globalAlpha = on; g.shadowColor = "#dff1ff"; g.shadowBlur = 120; const l = g.createLinearGradient(0, 180, 0, 1560); l.addColorStop(0, "#f2f9ff"); l.addColorStop(.5, "#ffffff"); l.addColorStop(1, "#d3e6f3"); plaque(g, 60, 190, 960, 1370, 14, l); g.restore();
    const y = 260 - 1500 * (1 - drop3), z = 1 + .1 * part(t, s.start, s.end - s.start); g.save(); g.beginPath(); g.roundRect(130, y, 820, 1230, 26); g.clip(); g.fillStyle = "#04080c"; g.fillRect(0, 0, W, H); g.filter = "grayscale(1) invert(1) contrast(1.35) brightness(.8)"; cover(g, i, 130, y, 820, 1230, z, s.photoX ?? .5, s.photoY ?? .5); g.filter = "none"; g.globalCompositeOperation = "multiply"; g.fillStyle = "#8fc4e6"; g.fillRect(0, 0, W, H); g.globalCompositeOperation = "source-over"; g.fillStyle = `rgba(0,0,0,${1 - on})`; g.fillRect(0, 0, W, H); g.restore(); for (const x of [330, 750]) plaque(g, x - 40, y - 34, 80, 70, 8, "#b9bdc0"); if (s.side) print2(g, s.side, 870, y + 90, 90, { font: "Anton", edge: "" });
  });
  if (s.ring) ink(root, ringPath(s.ring.x, s.ring.y, s.ring.rx || 150, s.ring.ry || s.ring.rx || 150), s.ring.t, { color: RED, width: 16, over: .4 }); says(root, s);
};

// 26. Four pens on moving paper; the answer makes them jump
STYLES.polygraph = (root, s) => {
  const i = shotOf(s.print), kick = s.kick || s.start + 1.6, wave = (k, u) => { const j = u > kick ? Math.exp(-(u - kick) * .9) * (1 - Math.exp(-(u - kick) * 14)) : 0; return [Math.sin(u * 3.2) * 22 + Math.sin(u * 6.9) * 6 + j * Math.sin(u * 7) * 62, Math.sin(u * 2.4 + 1) * 26 + j * Math.sin(u * 6 + 1) * 70, ((u * 1.7 % 1) < .16 ? Math.sin((u * 1.7 % 1) / .16 * 6.28) * (34 + j * 50) : 0) + j * 14, -j * 105 + Math.sin(u * 1.1) * 7][k]; };
  bench(root, s, (g, t) => {
    g.fillStyle = "#0b0b0c"; g.fillRect(0, 0, W, H); g.filter = "contrast(1.12)"; cover(g, i, 0, 0, W, 860, 1.02 + .07 * part(t, s.start, s.end - s.start), s.photoX ?? .5, s.photoY ?? .25); g.filter = "none"; const d = g.createLinearGradient(0, 560, 0, 870); d.addColorStop(0, "#0000"); d.addColorStop(1, "#0b0b0c"); g.fillStyle = d; g.fillRect(0, 560, W, 312);
    g.fillStyle = "#ece6d4"; g.fillRect(0, 850, W, 660); const sp = 240, off = (t * sp) % 48; g.strokeStyle = "#b5523d38"; g.lineWidth = 2; g.beginPath(); for (let x = -off; x < W; x += 48) { g.moveTo(x, 850); g.lineTo(x, 1510); } for (let y = 850; y <= 1510; y += 48) { g.moveTo(0, y); g.lineTo(W, y); } g.stroke(); for (let x = -((t * sp) % 96); x < W + 96; x += 96) for (const y of [872, 1488]) { g.fillStyle = "#0b0b0c"; g.beginPath(); g.arc(x, y, 10, 0, 7); g.fill(); }
    const head = 820; if (t > kick) { const x = head - (t - kick) * sp; g.fillStyle = AMBER + "55"; g.fillRect(x - 6, 890, Math.min(head - x, 300), 580); }
    for (let k = 0; k < 4; k++) { const y0 = 950 + k * 150, c = k === 3 ? RED : "#1b1917"; g.strokeStyle = c; g.lineWidth = 6; g.lineJoin = "round"; g.beginPath(); for (let x = 0; x <= head; x += 4) g.lineTo(x, y0 + wave(k, t - (head - x) / sp)); g.stroke(); const y = y0 + wave(k, t); g.strokeStyle = "#26262a"; g.lineWidth = 11; g.lineCap = "round"; g.beginPath(); g.moveTo(1100, y0 - 20); g.lineTo(head + 6, y); g.stroke(); g.fillStyle = c; g.beginPath(); g.arc(head, y, 11, 0, 7); g.fill(); }
  }); (s.lines || []).forEach((m, k) => typed(root, m, 70, 1560 + k * 120, m.size || 84, m.tone === "red" ? "#ff6a5e" : "#f7f3e8")); says(root, s);
};

// 27. The side of a milk carton
STYLES.milk = (root, s) => {
  const c = camera(root, s, .07); ground(c, s, .5); const b = el("o", c, "width:860px;height:1420px"); gsap.set(b, { x: 80, y: 250 });
  svgIn(b, 860, 1420, `<path d="M60 250L170 70H690L600 250Z" fill="#e9e5da"/><path d="M600 250L690 70 800 230V250Z" fill="#b9b4a7"/><path d="M170 0H690V78H170Z" fill="#f5f2e9"/><path d="M170 60H690" stroke="#0003" stroke-width="6"/><path d="M600 250H800V1360L600 1420Z" fill="#bcb7aa"/><path d="M60 250H600V1420H60Z" fill="#f3f0e6"/><path d="M60 1290H600V1420H60Z" fill="${RED}"/><path d="M600 1290L800 1246V1360L600 1420Z" fill="#8f211d"/>`, "position:absolute;left:0;top:0;filter:drop-shadow(0 40px 50px #000c)");
  const say2 = (text, y, size, font, color = PAPERINK) => { const e = el("", b, `position:absolute;left:60px;width:540px;top:${y}px;text-align:center;white-space:nowrap;color:${color};font:${Math.min(size, Math.floor(100 * 480 / measure(text, font, 100)))}px/1 ${font}`); e.textContent = text; return e; };
  say2(s.head || "MISSING", 285, 150, "Anton", RED); framed(b, s.print, 120, 440, 420, 500, `border:6px solid ${PAPERINK};background-position:50% 25%`); (s.lines || []).forEach((m, k) => sweep(say2(m.text, 970 + k * 100, m.size || 74, k ? "Oswald" : "Anton"), m.t, .28)); say2("MILK", 1312, 92, "Bowlby", "#f7f3e8");
  tl.fromTo(b, { x: 1300, rotation: 10 }, { x: 110, rotation: -1.5, duration: .5, ease: "power3.out", immediateRender: false }, s.a + .1); says(root, s);
};

// 28. Microfilm racing past, then stopping on the page that matters
STYLES.microfilm = (root, s) => {
  const all = s.items.map(m => shotOf(m.photo)), stop = s.stop || s.start + 1.5, pitch = 1180; bench(root, s, (g, t) => {
    const p = part(t, s.start - .2, stop - s.start + .2), e = 1 - (1 - p) ** 3, n = s.frames || 14, pos = e * n * pitch, v = 3 * (1 - p) ** 2 * n * pitch / Math.max(.5, stop - s.start); g.fillStyle = "#050607"; g.fillRect(0, 0, W, H); g.save(); g.beginPath(); g.roundRect(50, 190, 980, 1360, 40); g.clip(); g.fillStyle = "#0b1014"; g.fillRect(0, 0, W, H); const blur = Math.min(26, v / 260); if (blur > 1) g.filter = `blur(${(blur / 3).toFixed(1)}px)`;
    const first = Math.floor(pos / pitch); for (let k = first; k <= first + 2; k++) { const y = 260 + k * pitch - pos, last = k === n, i = last ? all[all.length - 1] : all[k % all.length], turn = last ? part(t, stop + .1, .3) : 0, copies = blur > 4 ? 5 : 1; for (let c = 0; c < copies; c++) { g.globalAlpha = 1 / (c + 1); const f = `grayscale(1) invert(${1 - turn}) contrast(1.15)`; g.filter = blur > 1 ? f + ` blur(${(blur / 4).toFixed(1)}px)` : f; cover(g, i, 110, y - c * blur * 5, 860, 1100, 1 + .05 * turn * part(t, stop, 3)); } g.globalAlpha = 1; } g.filter = "none"; g.fillStyle = "#9fd0e022"; g.fillRect(0, 0, W, H);
    for (let k = 0; k < 9; k++) { g.strokeStyle = "#ffffff40"; g.lineWidth = 1.5; const x = 110 + R(k + Math.floor(t * 6)) * 860; g.beginPath(); g.moveTo(x, 190); g.lineTo(x + 6, 1550); g.stroke(); } const r = g.createRadialGradient(540, 870, 380, 540, 870, 900); r.addColorStop(0, "#0000"); r.addColorStop(1, "#000d"); g.fillStyle = r; g.fillRect(0, 0, W, H); g.restore(); g.strokeStyle = "#2a2d30"; g.lineWidth = 24; g.beginPath(); g.roundRect(50, 190, 980, 1360, 40); g.stroke();
  }); if (s.ring) ink(root, ringPath(s.ring.x, s.ring.y, s.ring.rx || 260, s.ring.ry || 110), s.ring.t, { color: RED, width: 16, over: .4 }); says(root, s);
};

// 29. Numbered markers go down beside what was found
STYLES.markers = (root, s) => {
  const i = shotOf(s.photo); bench(root, s, (g, t) => {
    let k = -1; s.items.forEach((m, j) => { if (t >= m.t - .25) k = j; }); const eye = j => j < 0 ? [.5, .5, 1.06] : [s.items[j].x, s.items[j].y, s.zoom || 1.5], a = eye(k - 1), b = eye(k), q = k < 0 ? 1 : calm(part(t, s.items[k].t - .25, .45)), z = a[2] + (b[2] - a[2]) * q, fx = a[0] + (b[0] - a[0]) * q, fy = a[1] + (b[1] - a[1]) * q, x0 = clamp(540 - fx * W * z, W - W * z, 0), y0 = clamp(900 - fy * H * z, H - H * z, 0);
    g.filter = "contrast(1.15) brightness(.8)"; cover(g, i, x0, y0, W * z, H * z); g.filter = "none"; s.items.forEach((m, j) => { const p = part(t, m.t, .16); if (!p) return; const x = x0 + m.x * W * z, y = y0 + m.y * H * z, d = (1 - p) * -260, u = 92 * z / 1.4; g.fillStyle = "#0008"; g.beginPath(); g.ellipse(x + 14, y + 8, u * .95, u * .2, 0, 0, 7); g.fill(); g.fillStyle = "#a87417"; g.beginPath(); g.moveTo(x + u * .5, y + d); g.lineTo(x + u * .95, y - 14 + d); g.lineTo(x + u * .2, y - u * 1.5 + d); g.lineTo(x, y - u * 1.5 + d); g.fill(); g.fillStyle = "#f2b63a"; g.beginPath(); g.moveTo(x - u * .7, y + d); g.lineTo(x + u * .7, y + d); g.lineTo(x + u * .34, y - u * 1.5 + d); g.lineTo(x - u * .34, y - u * 1.5 + d); g.closePath(); g.fill(); print2(g, String(j + 1), x, y - u * .62 + d, u * .95, { font: "Anton", color: "#15120c", edge: "" }); if (m.name && j === k) print2(g, m.name, clamp(x, 260, 820), y + 80, 62, { alpha: part(t, m.t + .15, .2), wide: 760 }); });
  }); says(root, s);
};
