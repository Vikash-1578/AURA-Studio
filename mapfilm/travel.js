// Journeys and searches: something moves over the satellite picture, or something is looked for on it.
"use strict";
const spots = (m, s, t, o) => { for (const p of [...(s.path || []), ...(s.places || [])]) if (p.name) m.place(p, t, o); };
const inset = (root, s) => { if (s.print) print(root, s.print, { x: 760, y: 420, w: 500, h: 380, r: 3, t: s.printAt ?? s.start + .3, ...(s.printBox || {}) }); };

STYLES.flight = (root, s) => {
  chart(root, s, (m, t, cx) => {
    satellite(m); m.borders(); const T = m.trip, now = Math.min(t, T.end), h = m.head(T, now), p = clamp((now - T.start) / (T.end - T.start)), up = Math.sin(Math.PI * p);
    m.line(T, now, T.end, { color: "#ffffff80", width: 5, dash: [4, 20], glow: false }); m.line(T, T.start, now); spots(m, s, t); if (t >= T.start - .1) mover(m, s.by || "plane", h, (s.size || 210) * (.8 + .28 * up), t, { lift: 14 + 60 * up });
  }, { curve: s.curve || "great" }); inset(root, s); says(root, s);
};
STYLES.walk = (root, s) => {
  chart(root, s, (m, t, cx) => {
    satellite(m); m.borders(); const T = m.trip, now = Math.min(t, T.end), done = T.when(now).km, gap = 26 / m.k * 111; m.line(T, now, T.end, { color: "#ffffff90", width: 6, dash: [2, 18], glow: false }); m.line(T, T.start, now, { width: 7, color: GOLD + "aa" });
    for (let i = 1; i * gap < done; i++) { const a = m.xy(T.far((i - .4) * gap).at), b = m.xy(T.far((i + .4) * gap).at), an = Math.atan2(b[1] - a[1], b[0] - a[0]), side = i % 2 ? 9 : -9; cx.save(); cx.translate((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); cx.rotate(an); cx.fillStyle = INKY; cx.beginPath(); cx.ellipse(0, side, 12, 6.5, 0, 0, 7); cx.fill(); cx.fillStyle = "#fff"; cx.beginPath(); cx.ellipse(0, side, 9.5, 4.4, 0, 0, 7); cx.fill(); cx.restore(); }
    spots(m, s, t); mover(m, s.by || "walk", m.head(T, now), s.size || 250, now);
  }, { curve: s.curve }); inset(root, s); says(root, s);
};
STYLES.ride = (root, s) => {
  chart(root, s, (m, t, cx) => {
    satellite(m); m.borders(); const T = m.trip, now = Math.min(t, T.end); m.line(T, now, T.end, { color: "#ffffff80", width: 5, dash: [4, 18], glow: false });
    s.path.slice(0, -1).forEach((p, i) => { const a = p.t, b = Math.min(now, s.path[i + 1].t), rail = p.by === "train"; if (b <= a) return; if (p.by === "ship") m.line(T, a, b, { color: ICE, width: 9, dash: [30, 16] }); else m.line(T, a, b, { color: rail ? "#f4efe2" : GOLD, width: rail ? 13 : 11 }); if (rail) m.line(T, a, b, { color: INKY, width: 7, dash: [9, 13], glow: false }); });
    spots(m, s, t); const by = T.when(now).by; by === "train" ? train(m, T, now, s.size || 120, "#f4efe2") : mover(m, by || "car", m.head(T, now), s.size || 170, now, { lift: by === "plane" ? 40 : 0 });
  }, { curve: s.curve }); inset(root, s); says(root, s);
};
STYLES.meet = (root, s) => {
  const trips = s.paths.map(p => journey(p, s.curve)), end = Math.max(...trips.map(T => T.end)), at = s.paths[0][s.paths[0].length - 1].at;
  chart(root, s, (m, t, cx) => {
    satellite(m); m.borders(); trips.forEach((T, i) => { const now = Math.min(t, T.end), c = tint((s.tones || ["gold", "ice"])[i]); m.line(T, now, T.end, { color: "#ffffff70", width: 5, dash: [4, 18], glow: false }); m.line(T, T.start, now, { color: c, width: 13 }); s.paths[i].slice(0, -1).forEach(p => p.name && m.place(p, t, { color: c })); if (t < end) mover(m, s.by || "arrow", m.head(T, now), 100, now, { color: c }); });
    const k = t - end; if (k > 0) { const [x, y] = m.xy(at); for (const d of [0, .22]) { const q = clamp((k - d) / .8); cx.globalAlpha = 1 - q; cx.strokeStyle = "#fff"; cx.lineWidth = 16 * (1 - q) + 2; cx.beginPath(); cx.arc(x, y, 20 + 330 * q ** .6, 0, 7); cx.stroke(); } cx.globalAlpha = clamp(1 - k * 3.5); cx.fillStyle = "#fff"; cx.beginPath(); cx.arc(x, y, 160, 0, 7); cx.fill(); cx.globalAlpha = 1; m.place({ ...s.paths[0][s.paths[0].length - 1], t: end, size: 64, side: "down" }, t); }
  }); says(root, s);
};
STYLES.stops = (root, s) => {
  s.path = s.items; const y = s.cardY ?? 560;
  chart(root, s, (m, t, cx) => {
    satellite(m); m.borders(); const T = m.trip, now = Math.min(t, T.end); m.line(T, now, T.end, { color: "#ffffff80", width: 5, dash: [4, 18], glow: false }); m.line(T, T.start, now);
    s.items.forEach((p, i) => { const next = s.items[i + 1], out = next ? next.t - .1 : 1e9; if (t > p.t && t < out) { const [a, b] = m.xy(p.at), k = ease(since(t, p.t, .25)); cx.strokeStyle = "#fff"; cx.lineWidth = 5; cx.beginPath(); cx.moveTo(a, b); cx.lineTo(mix(a, 540, k), mix(b, y + 330, k)); cx.stroke(); } m.place({ ...p, side: "down" }, t); }); mover(m, s.by || "arrow", m.head(T, now), 100, now, { color: GOLD });
  }, { curve: s.curve || "great" });
  s.items.forEach((p, i) => print(root, p.photo, { x: 540, y, w: 860, h: 660, r: i % 2 ? 1.6 : -1.6, t: p.t + .06, out: s.items[i + 1] && s.items[i + 1].t - .05 })); says(root, s);
};
STYLES.clock = (root, s) => {
  chart(root, s, (m, t, cx) => {
    satellite(m); m.borders(); const T = m.trip, now = clamp(t, T.start, T.end), p = (now - T.start) / (T.end - T.start), far = T.when(now).km; m.line(T, now, T.end, { color: "#ffffff80", width: 5, dash: [4, 18], glow: false }); m.line(T, T.start, now); spots(m, s, t); mover(m, s.by || "plane", m.head(T, now), s.size || 180, now, { lift: 40 });
    const min = mix(s.clock[0], s.clock[1], far / T.total), x = 270, y = 1500; cx.fillStyle = "#0b0f14e8"; cx.beginPath(); cx.roundRect(60, 1290, 960, 420, 34); cx.fill();
    cx.strokeStyle = "#fff"; cx.lineWidth = 8; cx.beginPath(); cx.arc(x, y, 150, 0, 7); cx.stroke(); for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6; cx.lineWidth = i % 3 ? 4 : 9; cx.beginPath(); cx.moveTo(x + Math.sin(a) * 122, y - Math.cos(a) * 122); cx.lineTo(x + Math.sin(a) * 138, y - Math.cos(a) * 138); cx.stroke(); }
    cx.lineCap = "round"; [[min / 720, 74, 14, "#fff"], [min / 60, 112, 8, GOLD]].forEach(([a, l, w, c]) => { cx.strokeStyle = c; cx.lineWidth = w; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + Math.sin(a * 2 * Math.PI) * l, y - Math.cos(a * 2 * Math.PI) * l); cx.stroke(); });
    const hm = `${Math.floor(min / 60)} H ${String(Math.floor(min % 60 + 1e-6)).padStart(2, "0")} MIN`, miles = s.unit === "miles"; m.text(hm, 480, 1430, { size: 104, font: "Anton", color: GOLD, edge: "" }); m.text(commas(far * (miles ? .621371 : 1)) + (miles ? " MILES" : " KM"), 480, 1580, { size: 92, font: "Anton", edge: "" });
  }, { curve: s.curve || "great" }); says(root, s, false);
};

STYLES.radar = (root, s) => {
  const turn = s.every ?? 1.7, green = "#59f0a2"; chart(root, s, (m, t, cx) => {
    m.picture(); m.shade("rgba(0,26,18,.62)"); m.borders("#59f0a270", 2); const [x, y] = m.xy(s.at), r = 500, a = (t - s.start) / turn * 2 * Math.PI, hit = p => { const [u, v] = m.xy(p.at); return ((Math.atan2(v - y, u - x) - (s.start ? 0 : 0)) % 6.2832 + 6.2832) % 6.2832; };
    cx.save(); cx.beginPath(); cx.arc(x, y, r, 0, 7); cx.clip(); const g = cx.createConicGradient(a, x, y); g.addColorStop(0, "#59f0a200"); g.addColorStop(.72, "#59f0a200"); g.addColorStop(1, "#59f0a2a8"); cx.fillStyle = g; cx.fillRect(x - r, y - r, 2 * r, 2 * r); cx.restore();
    cx.strokeStyle = green + "b0"; cx.lineWidth = 3; for (const q of [.25, .5, .75, 1]) { cx.beginPath(); cx.arc(x, y, r * q, 0, 7); cx.stroke(); } cx.beginPath(); cx.moveTo(x - r, y); cx.lineTo(x + r, y); cx.moveTo(x, y - r); cx.lineTo(x, y + r); cx.stroke(); for (let i = 0; i < 72; i++) { const b = i * Math.PI / 36; cx.beginPath(); cx.moveTo(x + Math.cos(b) * r, y + Math.sin(b) * r); cx.lineTo(x + Math.cos(b) * (r - (i % 6 ? 12 : 26)), y + Math.sin(b) * (r - (i % 6 ? 12 : 26))); cx.stroke(); }
    cx.lineWidth = 7; cx.strokeStyle = green; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + Math.cos(a) * r, y + Math.sin(a) * r); cx.stroke();
    for (const p of s.items) { const age = ((a - hit(p)) % 6.2832 + 6.2832) % 6.2832 / 6.2832 * turn, seen = t - age >= s.start && (!p.out || t - age < p.out); if (!seen) continue; const [u, v] = m.xy(p.at), k = 1 - age / turn; cx.globalAlpha = .25 + .75 * k; cx.shadowColor = green; cx.shadowBlur = 26; cx.fillStyle = "#d8ffe9"; cx.beginPath(); cx.arc(u, v, 10 + 12 * k, 0, 7); cx.fill(); cx.shadowBlur = 0; cx.globalAlpha = 1; if (p.name) m.text(p.name, u + 34, v, { size: 40, color: "#d8ffe9", alpha: .3 + .7 * k }); }
    m.place({ at: s.at, name: s.name, t: s.start, side: "down" }, t, { color: green });
  }); says(root, s);
};
STYLES.radius = (root, s) => {
  const T0 = s.from ?? s.start + .35, over = s.over ?? 1.2; chart(root, s, (m, t, cx) => {
    satellite(m); m.borders(); const now = s.km * ease(since(t, T0, over)), ring = d => { cx.beginPath(); for (let i = 0; i <= 120; i++) cx.lineTo(...m.xy(from(s.at, d, i * Math.PI / 60))); cx.closePath(); }, c = tint(s.tone || "red");
    if (now > 1) { ring(now); cx.fillStyle = c + "4d"; cx.fill(); cx.strokeStyle = "#0008"; cx.lineWidth = 15; cx.stroke(); cx.strokeStyle = c; cx.lineWidth = 9; cx.stroke(); for (const q of [.33, .66]) { ring(now * q); cx.lineWidth = 3; cx.setLineDash([12, 12]); cx.stroke(); cx.setLineDash([]); } const e = m.xy(from(s.at, now, (s.bearing ?? 0) * RAD)); m.text(commas(now) + " KM", clamp(e[0], 160, 920), clamp(e[1] - 40, 220, 1700), { size: 58, align: "center" }); }
    for (const p of s.places || []) { const got = km(s.at, p.at) <= now; m.place({ ...p, t: s.start }, t, { color: got ? c : "#fff" }); } m.place({ at: s.at, name: s.name, t: s.start, side: s.side || "down" }, t, { color: GOLD, size: 54 });
  }); says(root, s);
};
STYLES.grid = (root, s) => {
  const [w0, s0, e0, n0] = s.area, [cols, rows] = s.cells, order = []; for (let j = 0; j < rows; j++) for (let i = 0; i < cols; i++) order.push([j % 2 ? cols - 1 - i : i, j]); const cell = [Math.floor((s.at[0] - w0) / (e0 - w0) * cols), Math.floor((n0 - s.at[1]) / (n0 - s0) * rows)], stop = order.findIndex(c => c[0] === cell[0] && c[1] === cell[1]); if (stop < 0) throw Error("The find must lie inside the searched area");
  const T0 = s.start + .25, T1 = s.found ?? s.end - .9; chart(root, s, (m, t, cx) => {
    satellite(m); m.borders(); const n = Math.min(stop, Math.floor((t - T0) / (T1 - T0) * (stop + 1))), done = t >= T1;
    order.forEach(([i, j], q) => { const x = m.x(mix(w0, e0, i / cols)), y = m.y(mix(n0, s0, j / rows)), w = m.x(mix(w0, e0, (i + 1) / cols)) - x, h = m.y(mix(n0, s0, (j + 1) / rows)) - y; if (done && q === stop) { cx.fillStyle = HOT + (Math.floor((t - T1) * 7) % 2 && t - T1 < .7 ? "40" : "b0"); cx.fillRect(x, y, w, h); } else if (q < n || done && q < stop) { cx.fillStyle = "#0b0f1480"; cx.fillRect(x, y, w, h); cx.strokeStyle = "#ffffff60"; cx.lineWidth = 4; cx.beginPath(); cx.moveTo(x + w * .38, y + h * .38); cx.lineTo(x + w * .62, y + h * .62); cx.moveTo(x + w * .62, y + h * .38); cx.lineTo(x + w * .38, y + h * .62); cx.stroke(); } else if (q === n && !done && t > T0) { cx.fillStyle = GOLD + "80"; cx.fillRect(x, y, w, h); } cx.strokeStyle = "#ffffffb0"; cx.lineWidth = 3; cx.strokeRect(x, y, w, h); });
    if (done) m.place({ at: s.at, name: s.name, t: T1, side: s.side || "right", size: 58 }, t, { color: GOLD });
  }); inset(root, s); says(root, s);
};
STYLES.lens = (root, s) => {
  const T0 = s.arrive ?? s.start + .9, zoom = s.zoom || 9; chart(root, s, (m, t, cx) => {
    satellite(m, .3); const p = ease(since(t, s.start, T0 - s.start)), [x1, y1] = m.xy(s.at), x = mix(-250, x1, p) + 6 * Math.sin(t * 2), y = mix(1500, y1, p) + 6 * Math.cos(t * 1.7), r = s.size || 360, o = m.lonlat(x, y), keep = { at: m.at, k: m.k, kx: m.kx };
    cx.save(); cx.translate(x, y); cx.rotate(.72); const g = cx.createLinearGradient(-34, 0, 34, 0); g.addColorStop(0, "#2a1509"); g.addColorStop(.45, "#8a5427"); g.addColorStop(1, "#241207"); cx.shadowColor = "#000b"; cx.shadowBlur = 40; cx.shadowOffsetY = 26; cx.fillStyle = g; cx.beginPath(); cx.roundRect(-34, r + 10, 68, 620, 30); cx.fill(); cx.restore();
    cx.save(); cx.shadowColor = "#000c"; cx.shadowBlur = 60; cx.shadowOffsetY = 34; cx.beginPath(); cx.arc(x, y, r + 20, 0, 7); cx.fillStyle = "#20242a"; cx.fill(); cx.restore();
    cx.save(); cx.beginPath(); cx.arc(x, y, r, 0, 7); cx.clip(); m.at = [o[0] - (x - 540) / (m.kx * zoom), o[1] + (y - 960) / (m.k * zoom)]; m.k *= zoom; m.kx *= zoom; m.picture(); (s.levels || []).forEach(n => m.picture(n)); cx.restore(); Object.assign(m, keep);
    cx.lineWidth = 26; const rim = cx.createLinearGradient(x - r, y - r, x + r, y + r); rim.addColorStop(0, "#fff2cf"); rim.addColorStop(.4, "#a9803e"); rim.addColorStop(.6, "#6b4a1b"); rim.addColorStop(1, "#e8c98a"); cx.strokeStyle = rim; cx.beginPath(); cx.arc(x, y, r + 10, 0, 7); cx.stroke(); cx.strokeStyle = "#ffffff50"; cx.lineWidth = 16; cx.lineCap = "round"; cx.beginPath(); cx.arc(x, y, r - 40, 3.6, 4.5); cx.stroke();
  }); says(root, s);
};
STYLES.threads = (root, s) => {
  chart(root, s, (m, t, cx) => {
    m.picture(); m.shade("rgba(30,18,8,.42)"); m.borders("#ffffff50"); s.items.forEach((p, i) => { const z = s.items[i - 1]; if (!z) return; const k = ease(since(t, z.t + .1, p.t - z.t - .1)); if (!k) return; const a = m.xy(z.at), b = m.xy(p.at), sag = 34; for (const [d, c, w] of [[9, "#0008", 9], [0, "#d3201c", 7], [-1.5, "#ff7a70", 2]]) { cx.beginPath(); for (let j = 0; j <= 30; j++) { const q = j / 30 * k; cx.lineTo(mix(a[0], b[0], q) + d * .6, mix(a[1], b[1], q) + Math.sin(Math.PI * q) * sag + d - 26); } cx.strokeStyle = c; cx.lineWidth = w; cx.lineCap = "round"; cx.stroke(); } });
    for (const p of s.items) { const k = since(t, p.t, .16); if (!k) continue; const [x, y] = m.xy(p.at), up = 26 + 260 * (1 - k); cx.strokeStyle = "#0009"; cx.lineWidth = 7; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x + 22, y + 5); cx.stroke(); cx.strokeStyle = "#d9dde2"; cx.lineWidth = 5; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x, y - up); cx.stroke(); const g = cx.createRadialGradient(x - 7, y - up - 7, 2, x, y - up, 21); g.addColorStop(0, "#ffb0a6"); g.addColorStop(.4, HOT); g.addColorStop(1, "#8c120c"); cx.fillStyle = g; cx.beginPath(); cx.arc(x, y - up, 21, 0, 7); cx.fill(); if (p.name) { const w = measure(p.name, "Oswald", 46) / 2; m.text(p.name, clamp(x, w + 34, W - w - 34), y + 46, { align: "center", alpha: k }); } }
  }); s.items.forEach((p, i) => p.photo && print(root, p.photo, { x: p.x ?? 300, y: p.y ?? 460, w: p.w || 420, h: p.h || 500, r: i % 2 ? 4 : -4, t: p.t + .1 })); says(root, s);
};
