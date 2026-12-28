// Nine more maps: things that grow, blow, drift, shake and turn dark.
"use strict";
const corner = (m, words, t, { y = 1690, size = 190, color = "#fff" } = {}) => m.text(words, 540, y, { size, font: "Anton", align: "center", color, thick: 20 });

// 31. An empire takes land and loses it, year by year
STYLES.empire = (root, s) => {
  chart(root, s, (m, t, cx) => {
    satellite(m, s.dim ?? .34); m.borders("#ffffff40", 1.4); const c = tint(s.tone, GOLD), held = s.items.filter(i => t >= i.t && t < (i.out ?? 1e9)), ids = [...new Set(held.flatMap(i => i.ids))];
    for (const i of s.items) { const k = ease(since(t, i.t, .5)), gone = i.out ? ease(since(t, i.out, .5)) : 0; if (!k || gone >= 1) continue; const p = m.path(i.ids); cx.globalAlpha = k * (1 - gone); cx.fillStyle = (gone ? HOT : c) + "9a"; cx.fill(p); if (k < 1 || gone) { cx.lineWidth = 14 * (1 - (gone || k)) + 3; cx.strokeStyle = "#fff"; cx.stroke(p); } cx.globalAlpha = 1; }
    if (ids.length) { cx.save(); cx.shadowColor = c; cx.shadowBlur = 30; cx.strokeStyle = c; cx.lineWidth = 6; cx.lineJoin = "round"; cx.stroke(m.path([LAND.join(ids)])); cx.restore(); }
    for (const p of s.places || []) m.place(p, t); const y = s.years; if (y) { let a = y[0], b = a; y.forEach((q, j) => { if (q.t <= t) { a = q; b = y[j + 1] || q; } }); const now = Math.round(b === a ? a.year : mix(a.year, b.year, since(t, a.t, b.t - a.t))); corner(m, now < 0 ? -now + " BC" : String(now), t, { y: s.yearY || 1660, color: c }); }
  }); says(root, s, false);
};

// 32. The wind as moving streaks
const field = (s, p) => { let u = 0, v = 0, n = 0; for (const f of s.flow) { const d = 1 / (.5 + (p[0] - f.at[0]) ** 2 + (p[1] - f.at[1]) ** 2); u += Math.sin(f.to * RAD) * f.speed * d; v += Math.cos(f.to * RAD) * f.speed * d; n += d; } return [u / n, v / n]; };
STYLES.wind = (root, s) => {
  const many = s.many || 420, most = Math.max(...s.flow.map(f => f.speed)); chart(root, s, (m, t, cx) => {
    satellite(m, s.dim ?? .3); m.borders("#ffffff55", 1.6); const a = m.lonlat(-80, -80), b = m.lonlat(W + 80, H + 80), unit = m.span / 60 / most; cx.lineCap = "round";
    for (let i = 0; i < many; i++) { const life = 1.6, q = (t / life + R(i)) % 1, g = Math.floor(t / life + R(i)), seed = [mix(a[0], b[0], R(i * 3 + g * 17)), mix(b[1], a[1], R(i * 5 + g * 29))]; let p = seed, L = [m.xy(p)], v; const steps = 16; for (let k = 0; k < steps; k++) { v = field(s, p); p = [p[0] + v[0] * unit * 1.5, p[1] + v[1] * unit * 1.5]; L.push(m.xy(p)); } const h = Math.hypot(...field(s, seed)) / most, head = q * steps * 1.4, tail = head - 6; cx.strokeStyle = h > .8 ? HOT : h > .55 ? GOLD : "#e8f6ff"; for (let k = 0; k < steps; k++) { if (k < tail || k > head) continue; cx.globalAlpha = .25 + .7 * (k - tail) / 6; cx.lineWidth = 3 + 4 * h * (k - tail) / 6; cx.beginPath(); cx.moveTo(...L[k]); cx.lineTo(...L[k + 1]); cx.stroke(); } } cx.globalAlpha = 1;
    for (const p of s.places || []) m.place(p, t, { size: 54 });
  }); says(root, s);
};

// 33. Things floating away on a current, spreading as they go
STYLES.adrift = (root, s) => {
  const many = s.many || 130; chart(root, s, (m, t, cx) => {
    satellite(m); m.borders("#ffffff50", 1.4); const T = m.trip, now = clamp(t, T.start, T.end), p = since(t, T.start, T.end - T.start); m.line(T, T.start, now, { color: "#ffffff90", width: 5, dash: [6, 18], glow: false });
    for (let i = 0; i < many; i++) { const lag = R(i) ** 1.5 * .42, at = T.when(mix(T.start, T.end, Math.max(0, p - lag * p))).at, w = (s.spread || 5) * p, x = m.x(at[0] + (R(i + 7) + R(i + 71) - 1) * w), y = m.y(at[1] + (R(i + 19) + R(i + 91) - 1) * w * .8) + 4 * Math.sin(t * 4 + i); cx.save(); cx.translate(x, y); cx.rotate(R(i + 3) * 6 + t * (R(i + 5) - .5)); box(cx, -13, -7, 26, 15, 4, "#0009"); box(cx, -12, -9, 24, 14, 4, i % 5 ? "#fff4d8" : tint(s.tone, HOT)); cx.restore(); }
    for (const q of [...s.path, ...(s.places || [])]) if (q.name) m.place(q, t, { size: 54 }); if (s.days) corner(m, `DAY ${commas(s.days * p)}`, t, { color: GOLD, y: s.dayY || 1670, size: 170 });
  }, { curve: s.curve || "smooth" }); says(root, s, false);
};

// 34. An earthquake: the wave runs out at a true pace and towns shake as it reaches them
STYLES.quake = (root, s) => {
  const t0 = s.hit ?? s.start + .5, pace = s.pace || 260; chart(root, s, (m, t, cx) => {
    const near = Math.max(0, t - t0), shake = near ? 16 * Math.exp(-near * 1.5) : 0, f = Math.floor(t * 30); cx.translate((R(f) - .5) * shake * 2, (R(f + 50) - .5) * shake * 2); satellite(m, .2); m.borders("#ffffff66", 1.8); const [x, y] = m.xy(s.at);
    const ring = (d, color, w) => { cx.beginPath(); for (let i = 0; i <= 72; i++) cx.lineTo(...m.xy(from(s.at, d, i / 72 * 2 * Math.PI))); cx.closePath(); cx.strokeStyle = color; cx.lineWidth = w; cx.stroke(); };
    if (near) for (let k = 0; k < 7; k++) { const d = near * pace - k * pace * .22; if (d <= 0) continue; cx.globalAlpha = clamp(1.15 - near * .16 - k * .12); ring(d, k ? HOT : "#fff", k ? 12 - k : 9); } cx.globalAlpha = 1;
    if (near) { const k = outBack(near / .25), g = cx.createRadialGradient(x, y, 4, x, y, 150); g.addColorStop(0, HOT); g.addColorStop(1, HOT + "00"); cx.fillStyle = g; cx.beginPath(); cx.arc(x, y, 150 * k, 0, 7); cx.fill(); cx.fillStyle = "#fff"; cx.beginPath(); cx.arc(x, y, 18 * k, 0, 7); cx.fill(); if (s.size) m.text(s.size, clamp(x, 240, 840), y - 130, { size: 120, font: "Anton", align: "center", alpha: k, thick: 16 }); }
    for (const p of s.places || []) { const d = km(s.at, p.at), when = t0 + d / pace, h = t > when ? Math.exp(-(t - when) * 1.6) : 0; cx.save(); cx.translate((R(f + p.at[0]) - .5) * 40 * h, (R(f + p.at[1] + 9) - .5) * 40 * h); m.place({ ...p, t: s.a }, t, { color: t > when ? HOT : "#fff", size: 52 }); if (t > when) m.text(`${commas(d)} KM`, m.x(p.at[0]) + (turned(p.side, m.x(p.at[0]), 330, 0, W) === "left" ? -32 : 32), m.y(p.at[1]) + 54, { size: 38, color: GOLD, align: turned(p.side, m.x(p.at[0]), 330, 0, W) === "left" ? "right" : "left" }); cx.restore(); }
  }); says(root, s);
};

// 35. One country picked up and laid on another at its true size
STYLES.truesize = (root, s) => {
  const id = s.carry, home = middle(id), parts = country(id).parts; chart(root, s, (m, t, cx) => {
    satellite(m, .3); m.borders("#ffffff55", 1.5); const p = ease(since(t, s.move ?? s.start + .7, s.over || 1.1)), at = [mix(home[0], s.to[0], p), mix(home[1], s.to[1], p)], up = Math.sin(Math.PI * p) * 46 + 10, shape2 = new Path2D(), spot = (lon, lat) => { const dx = (lon - home[0]) * Math.cos(lat * RAD) * 111.2, dy = (lat - home[1]) * 111.2, y = at[1] + dy / 111.2; return m.xy([at[0] + dx / 111.2 / Math.cos(y * RAD), y]); };
    for (const q of parts) { if (Math.abs(q.box[0] - home[0]) > 40) continue; for (const r of q.rings) { r.forEach(([a, b], i) => shape2[i ? "lineTo" : "moveTo"](...spot(a, b))); shape2.closePath(); } }
    if (p > 0) { cx.save(); cx.strokeStyle = GOLD; cx.setLineDash([14, 12]); cx.lineWidth = 4; cx.stroke(m.path([id])); cx.restore(); } cx.save(); cx.shadowColor = "#000c"; cx.shadowBlur = 30; cx.shadowOffsetY = up; cx.shadowOffsetX = up * .5; cx.fillStyle = tint(s.tone, HOT) + "d8"; cx.fill(shape2); cx.restore(); cx.strokeStyle = "#fff"; cx.lineWidth = 5; cx.lineJoin = "round"; cx.stroke(shape2); if (s.name) m.text(s.name, ...m.xy(at), { size: s.nameSize || 78, font: "Anton", align: "center", thick: 14 }); for (const q of s.places || []) m.place(q, t);
  }); says(root, s);
};

// 36. Night crossing the Earth, with the clock in each city
STYLES.daylight = (root, s) => {
  const [h0, h1] = s.hours, tilt = Math.tan((s.sun ?? -23) * RAD || 1e-4); chart(root, s, (m, t, cx) => {
    const p = since(t, s.start + .1, s.end - s.start - .2), hour = mix(h0, h1, ease(p)), sun = 180 - hour * 15; m.picture(); m.shade("#0002"); const dark = soft2 => { const q = new Path2D(), pole = tilt < 0 ? 1 : -1; for (let x = -20; x <= W + 20; x += 10) { const lon = m.lonlat(x, 0)[0], lat = Math.atan(-Math.cos((lon - sun) * RAD) / tilt) / RAD + soft2 * pole; q.lineTo(x, m.y(lat)); } q.lineTo(W + 20, pole > 0 ? m.y(90) - 40 : m.y(-90) + 40); q.lineTo(-20, pole > 0 ? m.y(90) - 40 : m.y(-90) + 40); q.closePath(); return q; };
    for (const [d, a] of [[-9, .2], [-5, .3], [-1, .4], [4, .8], [9, 1]]) { cx.save(); cx.clip(dark(d)); if (d < 0) m.shade(`rgba(4,8,24,${a})`); else m.picture(s.night, a); cx.restore(); }
    for (const q of s.places || []) { const [x, y] = m.xy(q.at), z = ((hour + q.zone) % 24 + 24) % 24, lit = Math.sin(q.at[1] * RAD) * Math.sin((s.sun ?? -23) * RAD) + Math.cos(q.at[1] * RAD) * Math.cos((s.sun ?? -23) * RAD) * Math.cos((q.at[0] - sun) * RAD) > 0, words2 = `${String(Math.floor(z)).padStart(2, "0")}:${String(Math.floor(z * 60 % 60)).padStart(2, "0")}`; m.place({ ...q, t: s.a }, t, { color: lit ? GOLD : ICE, size: 50 }); const wide = measure(words2, "Anton", 76) + 40, left = clamp(x - wide / 2, 20, W - wide - 20), top = y + (q.side === "up" ? 40 : -150); box(cx, left, top, wide, 106, 14, "#0b0f14e0"); m.text(words2, left + wide / 2, top + 56, { size: 76, font: "Anton", align: "center", edge: "", color: lit ? GOLD : ICE }); }
  }); says(root, s);
};

// 37. A journey drawn like an underground map
STYLES.metro = (root, s) => {
  const stops = s.path, c = tint(s.tone, HOT), bend = (a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], k = Math.min(Math.abs(dx), Math.abs(dy)); return [a, [a[0] + Math.sign(dx) * k, a[1] + Math.sign(dy) * k], b]; }; chart(root, s, (m, t, cx) => {
    satellite(m, .62); m.borders("#ffffff30", 1.4); const legs = stops.slice(1).map((q, i) => ({ L: bend(m.xy(stops[i].at), m.xy(q.at)), a: stops[i].t, b: q.t })); let head = m.xy(stops[0].at), dir = 0; const trace = [];
    for (const l of legs) { const k = ease(since(t, l.a, l.b - l.a)); if (t < l.a) break; const d1 = Math.hypot(l.L[1][0] - l.L[0][0], l.L[1][1] - l.L[0][1]), d2 = Math.hypot(l.L[2][0] - l.L[1][0], l.L[2][1] - l.L[1][1]), d = k * (d1 + d2), on = d < d1 ? [l.L[0], l.L[1], d / Math.max(1e-6, d1)] : [l.L[1], l.L[2], (d - d1) / Math.max(1e-6, d2)]; trace.push(l.L[0]); if (d >= d1) trace.push(l.L[1]); head = [mix(on[0][0], on[1][0], on[2]), mix(on[0][1], on[1][1], on[2])]; dir = Math.atan2(on[1][1] - on[0][1], on[1][0] - on[0][0]); trace.push(head); }
    cx.lineCap = cx.lineJoin = "round"; cx.globalAlpha = .28; cx.strokeStyle = "#fff"; cx.lineWidth = 12; cx.beginPath(); legs.forEach(l => l.L.forEach(q => cx.lineTo(...q))); cx.stroke(); cx.globalAlpha = 1; for (const [w, k] of [[38, "#fff"], [26, c]]) { cx.strokeStyle = k; cx.lineWidth = w; cx.beginPath(); trace.forEach(q => cx.lineTo(...q)); cx.stroke(); }
    stops.forEach((q, i) => { const [x, y] = m.xy(q.at), k = outBack(since(t, q.t, .3)), big = i === 0 || i === stops.length - 1 ? 27 : 20; cx.fillStyle = "#fff"; cx.strokeStyle = INKY; cx.lineWidth = 9; cx.beginPath(); cx.arc(x, y, Math.max(12, big * k), 0, 7); cx.fill(); cx.stroke(); if (q.name && k) { const wide = measure(q.name, "Oswald", 50), side = turned(q.side, x, wide + 80, 0, W); m.text(q.name, side === "left" ? x - 50 : side === "right" ? x + 50 : clamp(x, wide / 2 + 30, W - wide / 2 - 30), side === "down" ? y + 70 : side === "up" ? y - 70 : y, { size: 50, align: side === "left" ? "right" : side === "right" ? "left" : "center", alpha: clamp(k) }); } });
    cx.save(); cx.translate(...head); cx.rotate(dir); box(cx, -44, -24, 88, 48, 16, INKY); box(cx, -38, -18, 76, 36, 11, "#fff"); box(cx, 14, -11, 15, 22, 4, INKY); cx.restore();
  }); says(root, s);
};

// 38. Where it happens most, as heat
const RAMP = [[0, 0, 40, 160], [.3, 0, 190, 220], [.5, 120, 230, 90], [.7, 255, 215, 40], [.88, 255, 90, 30], [1, 255, 240, 225]];
STYLES.heat = (root, s) => {
  const lay = document.createElement("canvas"); lay.width = 270; lay.height = 480; const q = lay.getContext("2d", { willReadFrequently: true }), top = Math.max(...s.items.map(i => i.v || 1)), look = [...Array(256)].map((_, i) => { const v = i / 255; let k = 0; while (k < RAMP.length - 2 && v > RAMP[k + 1][0]) k++; const a = RAMP[k], b = RAMP[k + 1], p = (v - a[0]) / (b[0] - a[0]); return [1, 2, 3].map(j => mix(a[j], b[j], p)); });
  chart(root, s, (m, t, cx) => { satellite(m, .42); m.borders("#ffffff55", 1.6); q.clearRect(0, 0, 270, 480); for (const i of s.items) { const k = ease(since(t, i.t, .6)); if (!k) continue; const [x, y] = m.xy(i.at), r = (i.r || s.radius || 150) / 4 * (.6 + .4 * k) * (1 + .04 * Math.sin(t * 5 + i.at[0])), g = q.createRadialGradient(x / 4, y / 4, 0, x / 4, y / 4, r), a = (.25 + .75 * (i.v || 1) / top) * k; g.addColorStop(0, `rgba(0,0,0,${a})`); g.addColorStop(.5, `rgba(0,0,0,${a * .42})`); g.addColorStop(1, "rgba(0,0,0,0)"); q.fillStyle = g; q.fillRect(0, 0, 270, 480); } const d = q.getImageData(0, 0, 270, 480), z = d.data; for (let i = 0; i < z.length; i += 4) { const v = z[i + 3]; if (!v) continue; const c = look[v]; z[i] = c[0]; z[i + 1] = c[1]; z[i + 2] = c[2]; z[i + 3] = Math.min(225, v * 2.3); } q.putImageData(d, 0, 0); cx.imageSmoothingEnabled = true; cx.drawImage(lay, 0, 0, W, H); for (const p of s.places || []) m.place(p, t, { size: 52 }); }); says(root, s);
};

// 39. One country cut out and lifted off the map
STYLES.lift = (root, s) => {
  chart(root, s, (m, t, cx) => {
    m.picture(); const k = outBack(since(t, s.rise ?? s.start + .5, .7)), ids = [].concat(s.mark), h = 90 * k; m.shade(`rgba(3,7,12,${.15 + .5 * clamp(k)})`); m.borders("#ffffff30", 1.4); const p = m.path(ids); cx.save(); cx.shadowColor = "#000"; cx.shadowBlur = 60; cx.shadowOffsetX = 40 * k; cx.shadowOffsetY = 70 * k; cx.fillStyle = "#000"; cx.fill(p); cx.restore();
    for (let i = 0; i <= h; i += 3) { cx.save(); cx.translate(0, -i); cx.fillStyle = i > h - 8 ? "#fff" : `rgb(${mix(70, 130, i / 90)},${mix(48, 92, i / 90)},${mix(26, 52, i / 90)})`; cx.fill(p); cx.restore(); } cx.save(); cx.translate(0, -h); cx.clip(p); m.picture(); m.shade("#ffffff14"); if (s.tone) m.shade(tint(s.tone) + "55"); cx.restore(); cx.save(); cx.translate(0, -h); cx.strokeStyle = tint(s.edge, GOLD); cx.lineWidth = 6; cx.lineJoin = "round"; cx.stroke(p); if (s.name) { const [x, y] = m.xy(s.nameAt || middle(ids[0])); m.text(s.name, x, y, { size: s.nameSize || 110, font: "Anton", align: "center", thick: 16, alpha: since(t, (s.rise ?? s.start + .5) + .3) }); } cx.restore(); for (const q of s.places || []) m.place(q, t);
  }); says(root, s);
};
