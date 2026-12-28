// Old paper looks, things that change with time, and maps that carry figures.
"use strict";
// Parchment: the relief of the real picture stays, the colours become ink and paper
function parchment(m, t, name, ink = SEPIA) {
  const cx = m.cx; m.picture(name); const p = m.path(); cx.fillStyle = "#b9803a38"; cx.fill(p); cx.lineJoin = "round";
  for (const [w, a] of [[22, "14"], [13, "1e"], [6, "38"]]) { cx.strokeStyle = ink + a; cx.lineWidth = w; cx.stroke(p); } cx.strokeStyle = ink; cx.lineWidth = 2.6; cx.stroke(p);
}
function graticule(m, step, color, width = 1.5) { const cx = m.cx, a = m.lonlat(m.X, m.Y), b = m.lonlat(m.X + m.W, m.Y + m.H); cx.strokeStyle = color; cx.lineWidth = width; cx.beginPath(); for (let x = Math.ceil(a[0] / step) * step; x < b[0]; x += step) { cx.moveTo(m.x(x), m.Y); cx.lineTo(m.x(x), m.Y + m.H); } for (let y = Math.ceil(b[1] / step) * step; y < a[1]; y += step) { cx.moveTo(m.X, m.y(y)); cx.lineTo(m.X + m.W, m.y(y)); } cx.stroke(); }
const aged = cx => { const g = cx.createRadialGradient(540, 960, 520, 540, 960, 1180); g.addColorStop(0, "#5a2f0a00"); g.addColorStop(1, "#4a2406c0"); cx.fillStyle = g; cx.fillRect(0, 0, W, H); };
const GALLEON = new Path2D("M-46 18L46 18 34 42-32 42ZM-3-44L3-44 3 18-3 18ZM-30-22L-26-22-26 18-30 18ZM26-22L30-22 30 18 26 18ZM4-38Q36-22 4-6ZM-25-18Q2-6-25 8ZM31-16Q54-6 31 8Z");
const inkText = { font: "Old", color: SEPIA, edge: "#ecd9b0cc", thick: 8 };
const oldPlace = (m, p, t, color = "#8c1c13") => { const k = since(t, p.t, .3); if (!k) return; const [x, y] = m.xy(p.at), w = measure(p.name, "Old", p.size || 50) / 2, side = turned(p.side, x, w * 2 + 80, 0, W); if (x < 0 || x > W) return; m.cx.fillStyle = color; m.cx.beginPath(); m.cx.arc(x, y, 11 * k, 0, 7); m.cx.fill(); if (side === "up" || side === "down") m.text(p.name, clamp(x, w + 40, W - w - 40), y + (side === "up" ? -48 : 48) + (p.dy || 0), { ...inkText, size: p.size || 50, align: "center", alpha: k }); else m.text(p.name, x + (side === "left" ? -28 : 28), y, { ...inkText, size: p.size || 50, align: side === "left" ? "right" : "left", alpha: k }); };

STYLES.antique = (root, s) => {
  chart(root, s, (m, t, cx) => {
    parchment(m, t); graticule(m, s.lines || 10, SEPIA + "40"); const T = m.trip; compass(cx, s.roseX ?? 830, s.roseY ?? 420, 150, SEPIA, .25 * Math.sin((t - s.start) * 1.2) * Math.exp(s.start - t));
    if (T) { const now = Math.min(t, T.end); m.line(T, T.start, now, { color: "#8c1c13", width: 7, dash: [20, 16], glow: false }); const h = m.head(T, now); cx.save(); cx.translate(h.x, h.y - 34 + 5 * Math.sin(t * 5)); cx.rotate(.06 * Math.sin(t * 4)); const k = (s.size || 190) / 100; cx.scale(Math.sin(h.a) < 0 ? -k : k, k); cx.lineWidth = 5; cx.strokeStyle = "#ecd9b0"; cx.lineJoin = "round"; cx.stroke(GALLEON); cx.fillStyle = SEPIA; cx.fill(GALLEON); cx.restore(); }
    for (const p of [...(s.path || []), ...(s.places || [])]) if (p.name) oldPlace(m, p, t); aged(cx); cx.strokeStyle = SEPIA; cx.lineWidth = 5; cx.strokeRect(34, 34, W - 68, H - 68); cx.lineWidth = 2; cx.strokeRect(48, 48, W - 96, H - 96);
  }, { curve: s.curve }); says(root, s);
};
STYLES.treasure = (root, s) => {
  root.style.background = `#1a0f07 url("${art(s.ground).url}") center/cover`; const hold = el("cam", root, "position:absolute;inset:0"), edge = []; for (let i = 0; i < 180; i++) { const a = i / 180 * 2 * Math.PI, q = 1 / Math.max(Math.abs(Math.cos(a)) / 480, Math.abs(Math.sin(a)) / 800), k = q - 12 - 34 * R(i) * R(i + 7) - 16 * Math.sin(i * .5) ** 2; edge.push([540 + Math.cos(a) * k, 900 + Math.sin(a) * k]); }
  const sheet = () => { const p = new Path2D(); edge.forEach(q => p.lineTo(...q)); p.closePath(); return p; };
  chart(root, s, (m, t, cx) => {
    const P = sheet(), T = m.trip; cx.save(); cx.shadowColor = "#000d"; cx.shadowBlur = 60; cx.shadowOffsetY = 34; cx.fillStyle = "#c9a468"; cx.fill(P); cx.restore(); cx.save(); cx.clip(P); parchment(m, t); compass(cx, s.roseX ?? 300, s.roseY ?? 1420, 130, SEPIA);
    const now = Math.min(t, T.end); m.line(T, T.start, now, { color: "#8c1c13", width: 12, dash: [28, 24], glow: false }); for (const p of s.path) if (p.name) oldPlace(m, p, t); const k = since(t, T.end, .3), [x, y] = m.xy(s.path[s.path.length - 1].at); if (k) { cx.strokeStyle = "#a01710"; cx.lineWidth = 26; cx.lineCap = "round"; const r = 62; cx.beginPath(); cx.moveTo(x - r, y - r); cx.lineTo(mix(x - r, x + r, clamp(k * 2)), mix(y - r, y + r, clamp(k * 2))); if (k > .5) { cx.moveTo(x + r, y - r); cx.lineTo(mix(x + r, x - r, k * 2 - 1), mix(y - r, y + r, k * 2 - 1)); } cx.stroke(); }
    for (const [w, c] of [[90, "#3a1a0530"], [52, "#2a120455"], [22, "#150902a0"], [8, "#0a0401"]]) { cx.strokeStyle = c; cx.lineWidth = w; cx.stroke(P); } cx.strokeStyle = "#3b1f0b38"; cx.lineWidth = 3; for (const f of [.33, .66]) { cx.beginPath(); cx.moveTo(1080 * f, 0); cx.lineTo(1080 * f + 8, H); cx.stroke(); cx.beginPath(); cx.moveTo(0, H * f * .95); cx.lineTo(W, H * f * .95 + 8); cx.stroke(); } cx.restore();
  }, { curve: s.curve, into: hold }); tl.fromTo(hold, { scale: 1.12, rotation: -3 }, { scale: 1, rotation: -.8, duration: s.end - s.start, ease: "power2.out", immediateRender: false }, s.start); says(root, s);
};
STYLES.thennow = (root, s) => {
  const T0 = s.wipe ?? s.start + .6, over = s.over ?? 1; chart(root, s, (m, t, cx) => {
    const x = 1100 - 1120 * ease(since(t, T0, over)); parchment(m, t, s.old); graticule(m, s.lines || 5, SEPIA + "40"); for (const p of s.items) oldPlace(m, { ...p, name: p.old, t: s.a }, t); aged(cx);
    cx.save(); cx.beginPath(); cx.rect(x, 0, W, H); cx.clip(); satellite(m); m.borders("#ffffff80", 2); for (const p of s.items) m.place({ ...p, t: s.a }, t, { size: 52 }); cx.restore();
    if (x < W + 10 && x > -10) { cx.fillStyle = "#fff"; cx.fillRect(x - 5, 0, 10, H); cx.beginPath(); cx.arc(x, 960, 46, 0, 7); cx.fill(); cx.strokeStyle = INKY; cx.lineWidth = 8; cx.lineCap = "round"; for (const q of [-1, 1]) { cx.beginPath(); cx.moveTo(x + q * 10, 942); cx.lineTo(x + q * 26, 960); cx.lineTo(x + q * 10, 978); cx.stroke(); } }
  }); says(root, s);
};
STYLES.warroom = (root, s) => {
  root.style.background = `#120c07 url("${art(s.ground).url}") center/cover`; el("fill", root, "background:#0009"); const stage = el("fill", root, "perspective:1700px;perspective-origin:50% 20%"), table = el("fill", stage, "transform-origin:50% 60%;box-shadow:0 60px 90px #000d,0 0 0 26px #3b2413,0 0 0 32px #1b0f07");
  chart(root, s, (m, t, cx) => {
    m.picture(); m.shade("rgba(214,178,112,.30)"); m.borders("#1a120ab0", 2.6); graticule(m, s.lines || 2, "#1a120a40"); for (const p of s.places || []) m.place({ ...p, t: s.a }, t, { color: "#fff" });
    for (const v of s.moves) { const k = ease(since(t, v.t, v.over ?? .8)); if (!k) continue; const a = m.xy(v.from), b = m.xy(v.to), c = tint(v.tone, HOT), bend = v.bend ?? 60, dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy), nx = -dy / l, ny = dx / l, on = q => [mix(a[0], b[0], q) + nx * bend * Math.sin(Math.PI * q), mix(a[1], b[1], q) + ny * bend * Math.sin(Math.PI * q)], L = [], Q = []; for (let i = 0; i <= 24; i++) { const q = i / 24 * k * .86, p = on(q), w = 10 + 24 * (i / 24); L.push([p[0] + nx * w, p[1] + ny * w]); Q.unshift([p[0] - nx * w, p[1] - ny * w]); } const e = on(k * .86), z = on(k); cx.beginPath(); for (const p of L) cx.lineTo(...p); cx.lineTo(e[0] + nx * 70, e[1] + ny * 70); cx.lineTo(...z); cx.lineTo(e[0] - nx * 70, e[1] - ny * 70); for (const p of Q) cx.lineTo(...p); cx.closePath(); cx.save(); cx.shadowColor = "#000a"; cx.shadowBlur = 18; cx.shadowOffsetY = 12; cx.fillStyle = c + "e6"; cx.fill(); cx.restore(); cx.strokeStyle = "#fffc"; cx.lineWidth = 4; cx.stroke(); }
    for (const v of s.moves) { const k = ease(since(t, v.t, v.over ?? .8)), a = m.xy(v.from), b = m.xy(v.to), l = Math.hypot(b[0] - a[0], b[1] - a[1]), n = [-(b[1] - a[1]) / l, (b[0] - a[0]) / l], x = mix(a[0], b[0], k * .5) + n[0] * (v.bend ?? 60) * Math.sin(Math.PI * k * .5), y = mix(a[1], b[1], k * .5) + n[1] * (v.bend ?? 60) * Math.sin(Math.PI * k * .5), c = tint(v.tone, HOT), w = 92, h = 58; box(cx, x - w / 2 + 14, y - h / 2 + 30, w, h, 8, "#0008"); box(cx, x - w / 2, y - h / 2, w, h + 26, 8, "#3a2413"); box(cx, x - w / 2, y - h / 2, w, h, 8, "#f3e6c8"); cx.strokeStyle = c; cx.lineWidth = 8; cx.strokeRect(x - w / 2 + 12, y - h / 2 + 11, w - 24, h - 22); cx.beginPath(); cx.moveTo(x - w / 2 + 12, y - h / 2 + 11); cx.lineTo(x + w / 2 - 12, y + h / 2 - 11); cx.moveTo(x + w / 2 - 12, y - h / 2 + 11); cx.lineTo(x - w / 2 + 12, y + h / 2 - 11); cx.stroke(); }
  }, { into: table }); tl.fromTo(table, { rotationX: 46, scale: .98, y: 40 }, { rotationX: 34, scale: 1.1, y: 0, duration: s.b - s.a, ease: "sine.inOut", immediateRender: false }, s.a);
  const lamp = el("fill", root, "background:radial-gradient(ellipse 760px 900px at 50% 46%,#ffd99026 0%,#0000 45%,#000c 100%)"); tl.fromTo(lamp, { x: -30 }, { x: 30, duration: s.b - s.a, ease: "sine.inOut", immediateRender: false }, s.a); says(root, s);
};
STYLES.newsmap = (root, s) => {
  root.style.background = "#2a241c"; const page = el("fill", root, `background:url("${art("_news").url}") center/112% 108%`), k = Math.min(200, Math.floor(100 * 920 / measure(s.title, "Playfair", 100)));
  el("", page, "position:absolute;left:80px;top:236px;width:920px;border-top:8px solid #1a1714;border-bottom:3px solid #1a1714;height:18px"); const head = el("", page, `position:absolute;left:0;width:1080px;top:276px;text-align:center;font:${k}px/1.05 Playfair;color:#1a1714;white-space:nowrap`); head.textContent = s.title; if (s.deck) { const d = el("", page, `position:absolute;left:0;width:1080px;top:${300 + k}px;text-align:center;font:${Math.min(50, Math.floor(100 * 900 / measure(s.deck, "Old", 100)))}px/1.1 Old;color:#1a1714`); d.textContent = s.deck; }
  const top = 390 + k; for (let c = 0; c < 3; c++) for (let i = 0; i < 9; i++) el("", page, `position:absolute;left:${80 + c * 316}px;top:${top + 950 + i * 26}px;height:9px;width:${i === 8 ? 150 : 270 + R(c * 9 + i) * 18}px;background:#1a171470`);
  chart(root, s, (m, t, cx) => {
    m.picture(); cx.save(); cx.globalCompositeOperation = "multiply"; m.shade("#efe3c6"); cx.restore(); m.borders("#14110e", 3); const now = t; for (const v of s.moves || []) { const q = ease(since(now, v.t, v.over ?? .5)); if (!q) continue; const a = m.xy(v.from), b = m.xy(v.to), x = mix(a[0], b[0], q), y = mix(a[1], b[1], q), an = Math.atan2(b[1] - a[1], b[0] - a[0]); for (const [c, w, g] of [["#efe3c6", 42, 14], ["#14110e", 26, 0]]) { cx.strokeStyle = cx.fillStyle = c; cx.lineWidth = w; cx.lineCap = "butt"; cx.beginPath(); cx.moveTo(a[0], a[1]); cx.lineTo(x - Math.cos(an) * 50, y - Math.sin(an) * 50); cx.stroke(); cx.save(); cx.translate(x, y); cx.rotate(an); cx.beginPath(); cx.moveTo(8 + g, 0); cx.lineTo(-62 - g * .6, -40 - g); cx.lineTo(-62 - g * .6, 40 + g); cx.closePath(); cx.fill(); cx.restore(); } }
    for (const p of s.places || []) { const [x, y] = m.xy(p.at); cx.fillStyle = "#14110e"; cx.beginPath(); cx.arc(x, y, 13, 0, 7); cx.fill(); m.text(p.name, x + (p.side === "left" ? -26 : p.side === "right" ? 26 : 0), y + (p.side === "up" ? -46 : p.side === "down" ? 46 : 0), { size: p.size || 48, font: "Playfair", color: "#14110e", edge: "#efe3c6", thick: 12, align: p.side === "left" ? "right" : p.side === "right" ? "left" : "center" }); }
    cx.strokeStyle = "#14110e"; cx.lineWidth = 6; cx.strokeRect(83, top + 3, 914, 904);
  }, { box: [80, top, 920, 910], into: page }); tl.fromTo(page, { scale: 1.5, rotation: -9 }, { scale: 1.02, rotation: -1.2, duration: .6, ease: "power3.out", immediateRender: false }, s.a); tl.to(page, { scale: 1.1, duration: s.b - s.a - .6, ease: "none" }, s.a + .6); says(root, s);
};

const HUES = ["#ff6b57", "#ffb43b", "#ffe066", "#8fdc6b", "#48c9a9", "#4fb8ff", "#8a8cff", "#d67bff", "#ff7fb6"];
STYLES.borders = (root, s) => {
  const whole = LAND.join(s.union), T0 = s.split ?? s.start + .9; chart(root, s, (m, t, cx) => {
    satellite(m, .3); m.borders("#ffffff4d"); const k = ease(since(t, T0, .5));
    if (k < 1) { const p = m.path([whole]); cx.globalAlpha = (1 - k) * ease(since(t, s.start, .3)); cx.fillStyle = tint(s.tone || "red") + "a6"; cx.fill(p); cx.strokeStyle = "#fff"; cx.lineWidth = 6; cx.lineJoin = "round"; cx.stroke(p); cx.globalAlpha = 1; if (s.before) m.text(s.before, ...m.xy(s.beforeAt), { size: 76, font: "Anton", align: "center", alpha: 1 - k }); }
    if (k > 0) s.union.forEach((id, i) => { const p = m.path([id]), g = since(t, T0 + i * .035, .3); if (!g) return; const c = middle(id), [x, y] = m.xy(c), z = 1 + .12 * Math.sin(Math.PI * g); cx.save(); cx.translate(x, y); cx.scale(z, z); cx.translate(-x, -y); cx.globalAlpha = g; cx.fillStyle = HUES[i * 4 % 9] + "a0"; cx.fill(p); cx.strokeStyle = "#fff"; cx.lineWidth = 3.5; cx.stroke(p); cx.restore(); cx.globalAlpha = 1; });
    for (const p of s.items || []) { const g = since(t, p.t ?? T0 + .5, .3); if (g) m.text(p.name, ...m.xy(p.at || middle(p.id)), { size: p.size || 34, align: "center", alpha: g, thick: 8 }); }
  }); says(root, s);
};
const GALE = ["#6fd6ff", "#7be08a", "#ffe066", "#ffb43b", "#ff7a3b", "#ff3b3b"];
STYLES.storm = (root, s) => {
  const eye = document.createElement("canvas"); eye.width = eye.height = 900; const ex = eye.getContext("2d"), pic0 = BITS[s.print], q = Math.min(pic0.width, pic0.height); ex.drawImage(pic0, (pic0.width - q) / 2, (pic0.height - q) / 2, q, q, 0, 0, 900, 900); ex.globalCompositeOperation = "destination-in"; const g = ex.createRadialGradient(450, 450, 150, 450, 450, 450); g.addColorStop(0, "#000"); g.addColorStop(.6, "#000d"); g.addColorStop(1, "#0000"); ex.fillStyle = g; ex.fillRect(0, 0, 900, 900);
  chart(root, s, (m, t, cx) => {
    satellite(m); m.borders(); const T = m.trip, now = Math.min(t, T.end); m.line(T, now, T.end, { color: "#ffffff60", width: 5, dash: [4, 18], glow: false }); s.path.slice(0, -1).forEach((p, i) => { if (now > p.t) m.line(T, p.t, Math.min(now, s.path[i + 1].t), { color: GALE[p.cat || 0], width: 14 }); });
    let i = 0; while (i < s.path.length - 2 && now > s.path[i + 1].t) i++; const a = s.path[i], b = s.path[i + 1], f = clamp((now - a.t) / (b.t - a.t)), cat = mix(a.cat || 0, b.cat || 0, f), h = m.xy(T.when(now).at), r = (150 + 62 * cat) * (s.size || 1); cx.save(); cx.translate(...h); cx.rotate(-(t - s.start) * .9); cx.drawImage(eye, -r, -r, 2 * r, 2 * r); cx.restore();
    spots(m, s, t); const n = Math.round(cat); cx.fillStyle = "#0b0f14e6"; cx.beginPath(); cx.roundRect(60, 230, 400, 150, 22); cx.fill(); cx.fillStyle = GALE[n]; cx.beginPath(); cx.roundRect(76, 246, 118, 118, 16); cx.fill(); m.text(n ? String(n) : "TS", 135, 308, { size: 84, font: "Anton", align: "center", color: INKY, edge: "" }); m.text(n ? "CATEGORY" : "STORM", 216, 306, { size: 54, edge: "" });
  }, { curve: s.curve }); says(root, s);
};
STYLES.nightlights = (root, s) => {
  const T0 = s.dusk ?? s.start + .35, over = s.over ?? 1; chart(root, s, (m, t, cx) => {
    m.picture(); m.borders("#ffffff80", 2, s.mark && [].concat(s.mark)); const p = since(t, T0, over), soft = 520, x = mix(W + soft, -soft, ease(p)); if (p > 0) { const g = m.veil ||= (() => { const c = document.createElement("canvas"); c.width = W; c.height = H; return c.getContext("2d"); })(), keep = m.cx; g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = "source-over"; g.clearRect(0, 0, W, H); m.cx = g; g.imageSmoothingQuality = "high"; }
    if (p > 0) { const g = m.veil; const b = ART[s.night].bounds, i = BITS[s.night], l = m.x(b[0]), r = m.x(b[2]), u = m.y(b[3]), d = m.y(b[1]); g.drawImage(i, l, u, r - l, d - u); g.globalCompositeOperation = "lighter"; g.globalAlpha = .5 + .12 * Math.sin(t * 9); g.drawImage(i, l, u, r - l, d - u); g.globalAlpha = 1; g.globalCompositeOperation = "destination-in"; const w = g.createLinearGradient(x, 300, x + soft, 0); w.addColorStop(0, "#0000"); w.addColorStop(1, "#000"); g.fillStyle = w; g.fillRect(0, 0, W, H); m.cx = cx; cx.drawImage(g.canvas, 0, 0); m.borders(`rgba(150,190,255,${.55 * p})`, 2, s.mark && [].concat(s.mark)); }
    for (const q of s.places || []) m.place(q, t, { color: GOLD });
  }); says(root, s);
};
STYLES.depth = (root, s) => {
  const deep = Math.max(...s.items.map(p => p.h)), T0 = s.start + .5, T1 = s.arrive ?? s.end - .5, room = 2300, scale = room / deep, cx = canvasOf(root), i = BITS[s.base], p0 = BITS[s.print]; const n = +root.id.slice(1);
  const specks = [...Array(150)].map((_, j) => [R(j) * W, R(j + 200) * (room + 1500), 1 + R(j + 400) * 4]);
  painters.push([n, t => {
    const p = ease(since(t, T0, T1 - T0)), sea = 900, y0 = sea - p * (room - 440), here = p * deep; cx.fillStyle = "#010407"; cx.fillRect(0, 0, W, H);
    const w = Math.max(W, 900 * p0.width / p0.height) * 1.02, h = w * p0.height / p0.width; if (y0 > 0) { cx.drawImage(p0, (W - w) / 2 - 20 * p, y0 - h + (s.sink ?? 120), w, h); }
    const g = cx.createLinearGradient(0, y0, 0, y0 + room); [[0, "#2f86b5"], [.05, "#1c5f8c"], [.2, "#0b3354"], [.45, "#051a2d"], [1, "#02070d"]].forEach(q => g.addColorStop(...q)); cx.globalAlpha = .97; cx.fillStyle = g; cx.beginPath(); cx.moveTo(0, H + 9); cx.lineTo(0, y0); for (let x = 0; x <= W; x += 20) cx.lineTo(x, y0 + 7 * Math.sin(x * .02 + t * 4) + 4 * Math.sin(x * .05 - t * 3)); cx.lineTo(W, H + 9); cx.fill(); cx.globalAlpha = 1;
    // the real sea floor picture fades in from below
    const fy = y0 + room, a = ART[s.base].bounds, sx = (s.at[0] - 5 - a[0]) / (a[2] - a[0]) * i.width, sw = 10 / (a[2] - a[0]) * i.width, sh = sw * .55, sy = (a[3] - s.at[1]) / (a[3] - a[1]) * i.height - sh / 2; if (fy < H + 300) { cx.save(); cx.beginPath(); cx.moveTo(0, H); for (let x = 0; x <= W; x += 30) cx.lineTo(x, fy + 26 * Math.sin(x * .006 + 1) + 9 * Math.sin(x * .03)); cx.lineTo(W, H); cx.clip(); cx.filter = "brightness(1.7) saturate(.6)"; cx.drawImage(i, sx, sy, sw, sh, 0, fy - 40, W, H - fy + 60); cx.filter = "none"; const d = cx.createLinearGradient(0, fy - 40, 0, H); d.addColorStop(0, "#0000"); d.addColorStop(1, "#000d"); cx.fillStyle = d; cx.fillRect(0, fy - 40, W, H); cx.restore(); }
    for (const [x, y, r] of specks) { const Y = y0 + 30 + y + 12 * Math.sin(t + x); if (Y < 0 || Y > Math.min(H, fy)) continue; cx.fillStyle = "#cfe9ff38"; cx.beginPath(); cx.arc(x, Y, r, 0, 7); cx.fill(); }
    cx.strokeStyle = "#fff"; cx.lineWidth = 6; cx.beginPath(); cx.moveTo(150, y0); cx.lineTo(150, y0 + here * scale); cx.stroke(); cx.fillStyle = HOT; cx.beginPath(); cx.arc(150, y0 + here * scale, 18, 0, 7); cx.fill();
    for (const q of s.items) { const Y = y0 + q.h * scale, k = clamp((here - q.h) / deep * 14 + (q.h === deep ? since(t, T1 - .02, .2) : 0)); if (!k || Y < 470) continue; cx.globalAlpha = k; cx.strokeStyle = "#ffffff90"; cx.lineWidth = 3; cx.setLineDash([14, 12]); cx.beginPath(); cx.moveTo(150, Y); cx.lineTo(1040, Y); cx.stroke(); cx.setLineDash([]); cx.globalAlpha = 1; textOn(cx, q.text, 210, Y - 38, 50, k); }
    textOn(cx, commas(here) + " M", 540, 330, 150, since(t, T0, .2), "Anton", "center", GOLD);
  }]); says(root, s);
};
function textOn(cx, text, x, y, size, alpha = 1, font = "Oswald", align = "left", color = "#fff") { cx.globalAlpha = alpha; cx.font = `${size}px ${font}`; cx.textAlign = align; cx.textBaseline = "middle"; cx.lineJoin = "round"; cx.lineWidth = size * .16; cx.strokeStyle = "#000c"; cx.strokeText(text, x, y); cx.fillStyle = color; cx.fillText(text, x, y); cx.globalAlpha = 1; }
STYLES.spread = (root, s) => {
  const speed = s.speed ?? 330, c = tint(s.tone || "red"), low = document.createElement("canvas"); low.width = W / 4; low.height = H / 4; const g = low.getContext("2d");
  chart(root, s, (m, t, cx) => {
    satellite(m, .34); g.globalCompositeOperation = "source-over"; g.clearRect(0, 0, W, H); g.save(); g.scale(.25, .25); g.fillStyle = c;
    s.items.forEach((p, i) => { const age = t - p.t; if (age <= 0) return; const [x, y] = m.xy(p.at), r = speed * age ** .7 / 111 * m.k * (p.grow ?? 1); g.beginPath(); for (let j = 0; j <= 70; j++) { const a = j / 70 * 2 * Math.PI, z = 1 + .22 * Math.sin(a * 3 + i * 2) + .13 * Math.sin(a * 7 + i + age) + .07 * Math.sin(a * 13 - i * 3); g.lineTo(x + Math.cos(a) * r * z, y + Math.sin(a) * r * z); } g.fill(); }); g.restore();
    const lp = m.path(); cx.save(); cx.clip(lp); cx.globalAlpha = .34; cx.filter = "blur(26px)"; cx.drawImage(low, 0, 0, W, H); cx.filter = "blur(6px)"; cx.globalAlpha = .62; cx.drawImage(low, 0, 0, W, H); cx.filter = "none"; cx.restore(); cx.globalAlpha = 1; m.borders("#ffffff50"); for (const p of s.items) if (p.name) m.place(p, t, { color: "#fff" });
  }); says(root, s);
};
STYLES.fill = (root, s) => {
  const mids = {}; s.items.forEach(m => m.ids.forEach(i => mids[i] = middle(i))); chart(root, s, (m, t, cx) => {
    satellite(m, .34); s.items.forEach((p, i) => p.ids.forEach((id, j) => { const k = ease(since(t, p.t + j * .025, .4)); if (!k) return; const q = m.path([id]), b = country(id), [x, y] = m.xy(mids[id]), r = Math.hypot(b.box[2] - b.box[0], b.box[3] - b.box[1]) * m.k; cx.save(); cx.clip(q); cx.fillStyle = (p.tone ? tint(p.tone) : HUES[(5 + i * 8) % 9]) + "cc"; cx.beginPath(); cx.arc(x, y, r * k, 0, 7); cx.fill(); cx.restore(); cx.globalAlpha = k; cx.strokeStyle = "#fff"; cx.lineWidth = 3; cx.stroke(q); cx.globalAlpha = 1; })); m.borders("#ffffff50"); for (const p of s.places || []) m.place(p, t);
  });
  const now = el("box", root, "position:absolute;left:60px;top:220px;font-size:170px;color:#fff;text-shadow:0 6px 30px #000c"), note = el("box", root, `position:absolute;left:66px;top:400px;font-size:64px;color:${GOLD};text-shadow:0 4px 18px #000c`); painters.push([+root.id.slice(1), t => { const p = [...s.items].reverse().find(q => t >= q.t); now.textContent = p ? p.big || "" : ""; note.textContent = p ? p.small || "" : ""; }]); says(root, s);
};
STYLES.dots = (root, s) => {
  const lots = s.items.map((p, k) => { const list = []; let i = 0; for (; list.length < p.n && i < 200000; i++) { const parts = country(p.id).box, x = mix(parts[0], parts[2], R(i * 2 + k * 977)), y = mix(parts[1], parts[3], R(i * 2 + 1 + k * 977)); if (inside(p.id, x, y)) list.push([x, y]); } return list; });
  chart(root, s, (m, t, cx) => {
    satellite(m, .4); m.borders("#ffffff60", 2); s.items.forEach((p, k) => { const c = tint(p.tone, HUES[k * 2 % 9]), n = p.n * ease(since(t, p.t, p.over ?? .8)); lots[k].forEach((d, i) => { if (i >= n) return; const [x, y] = m.xy(d), g = outBack(clamp((n - i) / 9)); cx.fillStyle = "#000a"; cx.beginPath(); cx.arc(x + 2, y + 4, 11 * g, 0, 7); cx.fill(); cx.fillStyle = c; cx.beginPath(); cx.arc(x, y, (s.size || 9.5) * g, 0, 7); cx.fill(); }); });
    s.items.forEach((p, k) => { if (!p.name) return; const g = since(t, p.t, .3), [x, y] = m.xy(p.label || middle(p.id)), c = tint(p.tone, HUES[k * 2 % 9]); if (g) { m.text(p.name, x, y, { size: 54, align: "center", alpha: g }); m.text(commas(p.value * ease(since(t, p.t, p.over ?? .8))) + (p.unit || ""), x, y + 62, { size: 60, align: "center", alpha: g, color: c, font: "Anton" }); } });
  }); says(root, s);
};
STYLES.swell = (root, s) => {
  chart(root, s, (m, t, cx) => {
    m.picture(); m.shade("rgba(4,9,16,.5)"); m.borders("#ffffff40"); const list = s.items.map(p => ({ ...p, p: ease(since(t, p.t, p.over ?? .8)) })).sort((a, b) => a.k - b.k);
    for (const p of list) { const q = m.path([p.id]), [x, y] = m.xy(p.about || middle(p.id)), z = mix(1, p.k, p.p), hue = tint(p.tone, p.k > 1 ? HOT : ICE); cx.save(); cx.translate(x + (p.dx || 0) * p.p, y + (p.dy || 0) * p.p); cx.scale(z, z); cx.translate(-x, -y); cx.shadowColor = "#000c"; cx.shadowBlur = 30; cx.shadowOffsetY = 14; cx.fillStyle = INKY; cx.fill(q); cx.shadowColor = "transparent"; cx.save(); cx.clip(q); m.picture(); cx.fillStyle = hue + (p.p ? "70" : "20"); cx.fill(q); cx.restore(); cx.strokeStyle = "#fff"; cx.lineWidth = 3.5 / z; cx.stroke(q); cx.restore(); }
    for (const p of list) if (p.name) { const [x, y] = m.xy(p.about || middle(p.id)), a = x + (p.dx || 0) * p.p + (p.tx || 0), b = y + (p.dy || 0) * p.p + (p.ty || 0); m.text(p.name, a, b, { size: 42, align: "center" }); if (p.note) m.text(p.note, a, b + 50, { size: 46, align: "center", font: "Anton", color: GOLD, alpha: p.p }); }
  }); says(root, s);
};
STYLES.trade = (root, s) => {
  const flows = s.flows.map(f => ({ ...f, T: journey(f.path.map((at, i) => ({ at, t: f.t + (f.over ?? 1) * i / (f.path.length - 1) })), f.curve || "smooth") }));
  chart(root, s, (m, t, cx) => {
    satellite(m, .3); m.borders("#ffffff50"); for (const f of flows) { const T = f.T, c = tint(f.tone), now = Math.min(t, T.end), done = T.when(now).km, w = f.weight || 12; if (t <= T.start) continue; m.line(T, T.start, now, { color: c + "80", width: w }); const gap = 62 / m.k * 111, run = (t - T.start) * gap * 3.4; for (let d = run % gap; d < done; d += gap) { const [x, y] = m.xy(T.far(d).at), g = cx.createRadialGradient(x, y, 0, x, y, w); g.addColorStop(0, "#fff"); g.addColorStop(.4, c); g.addColorStop(1, c + "00"); cx.fillStyle = g; cx.beginPath(); cx.arc(x, y, w, 0, 7); cx.fill(); } if (f.name) { const k = since(t, T.end - .25, .3), [x, y] = m.xy(f.label || T.far(T.total / 2).at); if (k) m.text(f.name, x, y, { size: f.size || 56, color: c, font: "Anton", alpha: k, align: f.align || "center" }); } }
    for (const p of s.places || []) m.place(p, t);
  }); says(root, s);
};
