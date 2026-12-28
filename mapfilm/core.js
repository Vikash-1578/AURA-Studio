// Map vocabulary. Every map is drawn on a canvas from longitude, latitude and time, so a frame never
// depends on the one before it. Positions in a brief are always [longitude, latitude].
"use strict";
const GOLD = "#ffcf33", HOT = "#ff4a36", ICE = "#6fd6ff", LEAF = "#7be08a", INKY = "#0b0f14", SEPIA = "#4a2c14";
const TINT = { gold: GOLD, red: HOT, ice: ICE, green: LEAF, white: "#ffffff", black: INKY, ink: SEPIA };
const tint = (name, other = GOLD) => TINT[name] || (/^#/.test(name || "") ? name : other);
const BITS = {}, LAND = {}, RAD = Math.PI / 180;
const ease = p => { p = clamp(p); return p * p * (3 - 2 * p); };
const outBack = p => { p = clamp(p); return Math.max(0, 1 + 2.7 * (p - 1) ** 3 + 1.7 * (p - 1) ** 2); };
const since = (t, from, over = .3) => clamp((t - from) / over);
const mix = (a, b, p) => a + (b - a) * p;

window.before = async (brief, pictures) => {
  const map = window.BORDERS[brief.borders || "india"];
  if (!map) throw Error("borders must be india or world");
  for (const g of map.objects.countries.geometries) {
    const f = topojson.feature(map, g).geometry; if (!f) continue; const polys = f.type === "Polygon" ? [f.coordinates] : f.coordinates;
    LAND[g.properties.id] = shape(polys, g.properties.name, g);
  }
  LAND.join = ids => shape(topojson.mergeArcs(map, ids.map(i => country(i).raw)).arcs.map(p => p.map(r => topojson.feature(map, { type: "LineString", arcs: r }).geometry.coordinates)), "", null);
  for (const [name, a] of Object.entries(pictures)) if (name[0] !== "_") { const i = new Image(); i.src = a.url; await i.decode(); BITS[name] = await createImageBitmap(i); }
};
function shape(polys, name, raw) {
  const box = [180, 90, -180, -90], parts = polys.map(p => { const b = [180, 90, -180, -90]; for (const [x, y] of p[0]) { b[0] = Math.min(b[0], x); b[1] = Math.min(b[1], y); b[2] = Math.max(b[2], x); b[3] = Math.max(b[3], y); } b.forEach((v, i) => box[i] = i < 2 ? Math.min(box[i], v) : Math.max(box[i], v)); return { rings: p, box: b }; });
  return { parts, name, raw, box };
}
function country(id) { if (!LAND[id] || id === "join") throw Error("No country with the code " + id); return LAND[id]; }
const everyone = () => Object.keys(LAND).filter(k => k !== "join");
// The middle of the largest part, so a label for France does not land in the Atlantic
function middle(id) {
  let best = 0, at = [0, 0];
  for (const p of country(id).parts) { let a = 0, x = 0, y = 0; const r = p.rings[0]; for (let i = 0; i < r.length - 1; i++) { const c = r[i][0] * r[i + 1][1] - r[i + 1][0] * r[i][1]; a += c; x += (r[i][0] + r[i + 1][0]) * c; y += (r[i][1] + r[i + 1][1]) * c; } if (Math.abs(a) > best) { best = Math.abs(a); at = [x / 3 / a, y / 3 / a]; } }
  return at;
}
function inside(id, lon, lat) {
  for (const p of country(id).parts) {
    if (lon < p.box[0] || lon > p.box[2] || lat < p.box[1] || lat > p.box[3]) continue;
    let odd = false; for (const r of p.rings) for (let i = 0, j = r.length - 1; i < r.length; j = i++) if (r[i][1] > lat !== r[j][1] > lat && lon < (r[j][0] - r[i][0]) * (lat - r[i][1]) / (r[j][1] - r[i][1]) + r[i][0]) odd = !odd;
    if (odd) return true;
  }
  return false;
}
const km = (a, b) => { const p = Math.sin((b[1] - a[1]) * RAD / 2) ** 2 + Math.cos(a[1] * RAD) * Math.cos(b[1] * RAD) * Math.sin((b[0] - a[0]) * RAD / 2) ** 2; return 12742 * Math.asin(Math.sqrt(p)); };
const from = (at, dist, bearing) => { const d = dist / 6371, y = at[1] * RAD, q = Math.asin(Math.sin(y) * Math.cos(d) + Math.cos(y) * Math.sin(d) * Math.cos(bearing)); return [at[0] + Math.atan2(Math.sin(bearing) * Math.sin(d) * Math.cos(y), Math.cos(d) - Math.sin(y) * Math.sin(q)) / RAD, q / RAD]; };
function great(a, b, p) {
  const v = ([x, y]) => [Math.cos(y * RAD) * Math.cos(x * RAD), Math.cos(y * RAD) * Math.sin(x * RAD), Math.sin(y * RAD)], A = v(a), B = v(b), w = Math.acos(clamp(A[0] * B[0] + A[1] * B[1] + A[2] * B[2], -1, 1));
  if (w < 1e-6) return a; const k = Math.sin((1 - p) * w) / Math.sin(w), l = Math.sin(p * w) / Math.sin(w), c = A.map((q, i) => q * k + B[i] * l); return [Math.atan2(c[1], c[0]) / RAD, Math.asin(clamp(c[2], -1, 1)) / RAD];
}
// A journey: points with times. curve is great (flown), smooth (rounded) or straight.
function journey(points, curve = "smooth") {
  const pts = [], n = points.length;
  const P = i => points[clamp(i, 0, n - 1)].at;
  for (let i = 0; i < n - 1; i++) for (let j = i ? 1 : 0; j <= 48; j++) {
    const p = j / 48, a = P(i), b = P(i + 1), z = P(i - 1), c = P(i + 2);
    const at = curve === "great" ? great(a, b, p) : curve === "straight" ? [mix(a[0], b[0], p), mix(a[1], b[1], p)] : [0, 1].map(k => .5 * (2 * a[k] + (b[k] - z[k]) * p + (2 * z[k] - 5 * a[k] + 4 * b[k] - c[k]) * p * p + (3 * a[k] - z[k] - 3 * b[k] + c[k]) * p ** 3));
    pts.push({ at, t: mix(points[i].t, points[i + 1].t, p * .5 + ease(p) * .5), by: points[i].by, km: pts.length ? pts[pts.length - 1].km + km(pts[pts.length - 1].at, at) : 0 });
  }
  const find = (key, v) => { if (v <= pts[0][key]) return [0, 0]; const e = pts.length - 1; if (v >= pts[e][key]) return [e - 1, 1]; let i = 0; while (pts[i + 1][key] < v) i++; return [i, (v - pts[i][key]) / Math.max(1e-9, pts[i + 1][key] - pts[i][key])]; };
  const read = ([i, p]) => ({ i, p, by: pts[i].by, km: mix(pts[i].km, pts[i + 1].km, p), at: [mix(pts[i].at[0], pts[i + 1].at[0], p), mix(pts[i].at[1], pts[i + 1].at[1], p)] });
  return { pts, total: pts[pts.length - 1].km, start: pts[0].t, end: pts[pts.length - 1].t, when: t => read(find("t", t)), far: d => read(find("km", d)) };
}

// One map in a box of the frame. s.view holds camera keys {t, at, span}; span is the height shown, in degrees.
function chart(root, s, draw, o = {}) {
  const c = document.createElement("canvas"), [X, Y, w, h] = o.box || [0, 0, W, H]; c.width = W; c.height = H; c.className = "map"; (o.into || root).append(c);
  const cx = c.getContext("2d"), n = +root.id.slice(1); cx.imageSmoothingQuality = "high";
  const keys = [].concat(s.view), sink = Math.cos((s.level ?? keys.reduce((a, k) => a + k.at[1], 0) / keys.length) * RAD);
  const m = { cx, s, W: w, H: h, X, Y, n };
  m.look = t => {
    let at, span, name = s.base; const b = ART[name].bounds;
    if (keys.length === 1) { const p = since(t, s.a, s.b - s.a); at = keys[0].at; span = keys[0].span * (1 - (s.push ?? .07) * p); }
    else { let i = 0; while (i < keys.length - 2 && t > keys[i + 1].t) i++; const a = keys[i], z = keys[i + 1], p = ease(since(t, a.t, z.t - a.t)); at = [mix(a.at[0], z.at[0], p), mix(a.at[1], z.at[1], p)]; span = Math.exp(mix(Math.log(a.span), Math.log(z.span), p)); }
    if (s.follow && m.trip) { const g = m.trip.when(t - .1).at; at = [mix(at[0], g[0], s.follow), mix(at[1], g[1], s.follow)]; }
    if (!o.free) {   // never look past the edge of the picture
      span = Math.min(span, (b[3] - b[1]) * .998, (b[2] - b[0]) * .998 * h / w * sink);
      const dx = span * w / h / sink / 2, dy = span / 2; at = [clamp(at[0], b[0] + dx, b[2] - dx), clamp(at[1], b[1] + dy, b[3] - dy)];
    }
    m.at = at; m.span = span; m.k = h / span; m.kx = m.k * sink; m.t = t;
  };
  m.x = lon => X + w / 2 + (lon - m.at[0]) * m.kx; m.y = lat => Y + h / 2 - (lat - m.at[1]) * m.k;
  m.xy = p => [m.x(p[0]), m.y(p[1])];
  m.lonlat = (x, y) => [m.at[0] + (x - X - w / 2) / m.kx, m.at[1] - (y - Y - h / 2) / m.k];
  m.picture = (name = s.base, alpha = 1) => {
    const i = BITS[name], b = ART[name].bounds; if (!b) throw Error("Give the picture " + name + " its bounds"); if (alpha <= 0) return;
    const l = m.x(b[0]), r = m.x(b[2]), u = m.y(b[3]), d = m.y(b[1]), x0 = Math.max(X, l), x1 = Math.min(X + w, r), y0 = Math.max(Y, u), y1 = Math.min(Y + h, d); if (x1 <= x0 || y1 <= y0) return;
    const fx = i.width / (r - l), fy = i.height / (d - u); cx.globalAlpha = alpha; cx.drawImage(i, (x0 - l) * fx, (y0 - u) * fy, (x1 - x0) * fx, (y1 - y0) * fy, x0, y0, x1 - x0, y1 - y0); cx.globalAlpha = 1;
  };
  m.path = ids => {
    const p = new Path2D(), L = m.lonlat(X, Y), Q = m.lonlat(X + w, Y + h), list = ids || everyone();
    for (const id of list) for (const q of (typeof id === "string" ? country(id) : id).parts) {
      if (q.box[2] < L[0] || q.box[0] > Q[0] || q.box[3] < Q[1] || q.box[1] > L[1]) continue;
      if ((q.box[2] - q.box[0]) * m.kx < 2) continue;
      for (const r of q.rings) { let u = 1e9, v = 1e9; r.forEach(([lon, lat], i) => { const x = m.x(lon), y = m.y(lat); if (i && i < r.length - 1 && Math.abs(x - u) + Math.abs(y - v) < 1.6) return; i ? p.lineTo(x, y) : p.moveTo(x, y); u = x; v = y; }); p.closePath(); }
    }
    return p;
  };
  m.borders = (color = "#ffffff73", width = 1.6, ids) => { cx.strokeStyle = color; cx.lineWidth = width; cx.lineJoin = "round"; cx.stroke(m.path(ids)); };
  m.shade = (color) => { cx.fillStyle = color; cx.fillRect(X, Y, w, h); };
  m.line = (trip, a, b, { color = GOLD, width = 11, dash, glow = true, offset = 0 } = {}) => {
    const A = trip.when(a), B = trip.when(b); if (b <= trip.start) return; cx.beginPath(); cx.moveTo(...m.xy(A.at)); for (let i = A.i + 1; i <= B.i; i++) cx.lineTo(...m.xy(trip.pts[i].at)); cx.lineTo(...m.xy(B.at));
    cx.lineCap = "round"; cx.lineJoin = "round"; cx.setLineDash(dash || []); cx.lineDashOffset = offset;
    if (glow) { cx.strokeStyle = "#0009"; cx.lineWidth = width + 9; cx.stroke(); } cx.strokeStyle = color; cx.lineWidth = width; cx.stroke(); cx.setLineDash([]);
  };
  // Where a traveller is and which way it faces on the screen
  m.head = (trip, t) => { const a = m.xy(trip.when(t - .06).at), b = m.xy(trip.when(t + .06).at), p = m.xy(trip.when(t).at); return { x: p[0], y: p[1], a: Math.hypot(b[0] - a[0], b[1] - a[1]) > .05 ? Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI / 2 : m.kept || 0 }; };
  m.text = (text, x, y, { size = 46, color = "#fff", font = "Oswald", align = "left", edge = "#000c", alpha = 1, thick = 9 } = {}) => { cx.globalAlpha = alpha; cx.font = `${size}px ${font}`; cx.textAlign = align; cx.textBaseline = "middle"; cx.lineJoin = "round"; if (edge) { cx.strokeStyle = edge; cx.lineWidth = thick; cx.strokeText(text, x, y); } cx.fillStyle = color; cx.fillText(text, x, y); cx.globalAlpha = 1; };
  // A named place: ring, dot and label. side picks where the label sits.
  m.place = (p, t, { color = "#fff", size = 46, font } = {}) => {
    const k = since(t, p.t ?? s.start, .35); if (!k || !p.at) return; const [x, y] = m.xy(p.at); if (x < X || x > X + w || y < Y || y > Y + h) return; const g = outBack(k), ring = (t - (p.t ?? s.start)) % 1.1;
    cx.strokeStyle = color; cx.lineWidth = 4; cx.globalAlpha = (1 - ring / 1.1) * .8; cx.beginPath(); cx.arc(x, y, 14 + ring * 46, 0, 7); cx.stroke(); cx.globalAlpha = 1;
    cx.fillStyle = INKY; cx.beginPath(); cx.arc(x, y, 17 * g, 0, 7); cx.fill(); cx.fillStyle = color; cx.beginPath(); cx.arc(x, y, 11 * g, 0, 7); cx.fill();
    if (!p.name) return; const f = { size: p.size || size, alpha: k, font }, d = 32, wide = (measure(p.name, font || "Oswald", f.size)) / 2, side = turned(p.side, x, wide * 2 + d + 30, X, X + w);
    if (side === "right") m.text(p.name, x + d, y, f); else if (side === "left") m.text(p.name, x - d, y, { ...f, align: "right" }); else m.text(p.name, clamp(x, X + wide + 34, X + w - wide - 34), y + (side === "up" ? -d - f.size * .5 : d + f.size * .5), { ...f, align: "center" });
  };
  if (s.path) m.trip = journey(s.path, o.curve || s.curve);
  painters.push([n, t => { m.look(t); cx.setTransform(1, 0, 0, 1, 0, 0); cx.clearRect(0, 0, W, H); cx.save(); if (o.box) { cx.beginPath(); cx.rect(X, Y, w, h); cx.clip(); } draw(m, t, cx); cx.restore(); }]);
  return m;
}
// A side label that would leave the frame goes to the other side
const turned = (side = "right", x, need, a, b) => side === "right" && x + need > b ? (x - need > a ? "left" : "down") : side === "left" && x - need < a ? (x + need < b ? "right" : "down") : side;
const satellite = (m, dim) => { m.picture(); m.shade(`rgba(4,9,16,${dim ?? m.s.dim ?? .16})`); };

// Travellers seen from above, nose up, in a 100 unit box
const PLANE = new Path2D("M0-52C5-52 7-42 7-32L7-15 50 13 50 22 7 9 5 33 19 43 19 49 0 44-19 49-19 43-5 33-7 9-50 22-50 13-7-15-7-32C-7-42-5-52 0-52Z");
const HULL = new Path2D("M0-52C13-34 16-18 16 2L13 48-13 48-16 2C-16-18-13-34 0-52Z"), DECK = new Path2D("M0-34C7-24 10-12 10 2L8 40-8 40-10 2C-10-12-7-24 0-34Z");
const ARROW = new Path2D("M0-52L34 40 0 22-34 40Z"), CAR = new Path2D("M-20-38Q-20-48-10-49L10-49Q20-48 20-38L21 40Q21 48 12 49L-12 49Q-21 48-21 40Z");
const box = (cx, x, y, w, h, r, color) => { cx.fillStyle = color; cx.beginPath(); cx.roundRect(x, y, w, h, r); cx.fill(); };
function mover(m, kind, h, size, t, { color = "#fff", lift = 0 } = {}) {
  const cx = m.cx, k = size / 100;
  if (kind === "walk") return walker(m, h, size, t, color);
  cx.save(); cx.translate(h.x + 10 + lift * .5, h.y + 14 + lift); cx.rotate(h.a); cx.scale(k, k); cx.fillStyle = "#0007"; cx.filter = `blur(${5 + lift / 9}px)`; cx.fill({ plane: PLANE, ship: HULL, car: CAR }[kind] || ARROW); cx.restore();
  cx.save(); cx.translate(h.x, h.y); cx.rotate(h.a); cx.scale(k, k); cx.lineWidth = 3.4; cx.strokeStyle = INKY; cx.lineJoin = "round";
  if (kind === "plane") { cx.stroke(PLANE); cx.fillStyle = color; cx.fill(PLANE); box(cx, -4, -44, 8, 5, 2, "#24405a"); }
  else if (kind === "ship") { cx.stroke(HULL); cx.fillStyle = "#1d2836"; cx.fill(HULL); cx.fillStyle = color; cx.fill(DECK); for (let i = 0; i < 4; i++) { cx.fillStyle = "#c8612c"; cx.beginPath(); cx.arc(0, -12 + i * 13, 4.6, 0, 7); cx.fill(); } }
  else if (kind === "car") { cx.stroke(CAR); cx.fillStyle = color; cx.fill(CAR); box(cx, -15, -22, 30, 15, 5, "#24405a"); box(cx, -14, 24, 28, 10, 4, "#24405a"); }
  else { cx.stroke(ARROW); cx.fillStyle = color; cx.fill(ARROW); }
  cx.restore();
}
// Coaches follow the engine along the same track
function train(m, trip, t, size, color) { const cx = m.cx, d = trip.when(t).km, gap = size * .62 / m.k * 111; for (let i = 4; i >= 0; i--) { const q = d - i * gap; if (q < 0) continue; const a = m.xy(trip.far(q - gap * .3).at), b = m.xy(trip.far(q + gap * .3).at), p = m.xy(trip.far(q).at); cx.save(); cx.translate(...p); cx.rotate(Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI / 2); const w = size * .3, h = size * .56; box(cx, -w / 2 + 6, -h / 2 + 9, w, h, 7, "#0007"); box(cx, -w / 2 - 3, -h / 2 - 3, w + 6, h + 6, 9, INKY); box(cx, -w / 2, -h / 2, w, h, 7, i ? color : HOT); box(cx, -w / 2 + 6, -h / 2 + 8, w - 12, i ? h - 16 : h * .3, 4, i ? "#00000030" : INKY); cx.restore(); } }
// A person walking in profile. The feet stand on the route.
function walker(m, h, size, t, color) {
  const cx = m.cx, k = size / 100, way = Math.sin(h.a) < -.05 ? -1 : 1, q = t * 7.5, limb = (x, y, a, b, l1, l2, w, c) => { const kx = x + Math.sin(a) * l1, ky = y + Math.cos(a) * l1, ex = kx + Math.sin(b) * l2, ey = ky + Math.cos(b) * l2; cx.lineWidth = w; cx.strokeStyle = c; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(kx, ky); cx.lineTo(ex, ey); cx.stroke(); return [ex, ey]; };
  cx.save(); cx.translate(h.x, h.y); cx.fillStyle = "#0008"; cx.beginPath(); cx.ellipse(4, 3, 26 * k, 7 * k, 0, 0, 7); cx.fill(); cx.scale(k * way, k); cx.translate(0, -Math.abs(Math.sin(q)) * 2.5); cx.lineCap = "round"; cx.lineJoin = "round";
  for (const pass of [0, 1]) {
    const e = pass ? 0 : 5, c = pass ? color : INKY, swing = Math.sin(q) * .55, dim = pass ? "#c9ced4" : INKY;
    limb(0, -46, -swing, -swing - .45 * Math.max(0, Math.cos(q)), 22, 22, 9 + e, dim); limb(1, -76, swing, swing + .5, 15, 14, 7 + e, dim);
    limb(0, -46, swing, swing - .45 * Math.max(0, -Math.cos(q)), 22, 22, 10 + e, c); cx.lineWidth = 17 + e; cx.strokeStyle = c; cx.beginPath(); cx.moveTo(0, -50); cx.lineTo(2, -74); cx.stroke();
    limb(3, -76, -swing, -swing + .6, 15, 14, 7 + e, c); cx.fillStyle = c; cx.beginPath(); cx.arc(4, -95, 9.5 + e / 2, 0, 7); cx.fill();
  }
  cx.restore();
}
function compass(cx, x, y, r, color, turn = 0) {
  cx.save(); cx.translate(x, y); cx.rotate(turn); cx.strokeStyle = cx.fillStyle = color; cx.lineWidth = r * .018; for (const q of [.74, .8]) { cx.beginPath(); cx.arc(0, 0, r * q, 0, 7); cx.stroke(); }
  for (let i = 0; i < 16; i++) { cx.save(); cx.rotate(i * Math.PI / 8); const l = r * (i % 4 ? i % 2 ? .5 : .74 : .98), w = r * (i % 4 ? .07 : .12); cx.beginPath(); cx.moveTo(0, -l); cx.lineTo(w, -w); cx.lineTo(0, 0); cx.closePath(); cx.fill(); cx.beginPath(); cx.moveTo(0, -l); cx.lineTo(-w, -w); cx.lineTo(0, 0); cx.closePath(); cx.stroke(); cx.restore(); }
  cx.font = `${r * .24}px Old`; cx.textAlign = "center"; cx.textBaseline = "middle"; cx.fillText("N", 0, -r * 1.14); cx.restore();
}

// Words over the map. They wipe on and are sized so they can never leave the frame.
const BOX = { plain: ["", "#ffffff"], gold: [GOLD, "#12100a"], red: [HOT, "#ffffff"], dark: ["#0b0f14e8", "#ffffff"] };
const commas = v => Math.round(v).toLocaleString("en-US");
function say(root, w) {
  const text = w.count ? (w.prefix || "") + commas(w.count[1]) + (w.suffix || "") : w.text, [bg, color] = BOX[w.tone || "plain"], size = Math.min(w.size || 128, Math.floor(100 * 880 / (measure(text, "Anton", 100) + 2 * text.length)));
  const e = el("o", root), b = el("box", e, `font-size:${size}px;color:${color};padding:${bg ? `${size * .16}px ${size * .24}px` : 0};background:${bg || "none"};${bg ? "box-shadow:0 14px 34px #0008" : "text-shadow:0 4px 10px #000c,0 0 50px #000c"}`);
  b.textContent = text; gsap.set(e, { x: w.x || 540, y: w.y || 1560, xPercent: -50, yPercent: -50 }); show(e, w.t);
  tl.fromTo(b, { clipPath: "inset(-30% 100% -30% -5%)", y: 26 }, { clipPath: "inset(-30% -5% -30% -5%)", y: 0, duration: .26, ease: "power3.out", immediateRender: false }, w.t);
  if (w.count) { const o = { v: w.count[0] }, put = () => b.textContent = (w.prefix || "") + (w.year ? Math.round(o.v) : commas(o.v)) + (w.suffix || ""); b.style.minWidth = Math.ceil(measure(text, "Anton", size) + 2 * text.length + (bg ? size * .48 : 0)) + "px"; put(); tl.to(o, { v: w.count[1], duration: w.over || 1, ease: "power1.inOut", onUpdate: put }, w.t + .05); }
  if (w.out) tl.set(e, { autoAlpha: 0 }, w.out);
}
const says = (root, s, low = true) => { if (low && (s.words || []).length) el("fill low", root); (s.words || []).forEach(w => say(root, w)); };
window.caseTag = (root, text) => { const e = el("box", root, `position:absolute;left:54px;top:78px;z-index:99;font:38px Oswald;color:#fff;background:#0b0f14e6;padding:14px 24px 14px 20px;border-left:12px solid ${GOLD}`); e.textContent = text; };
// A real photograph in a white frame
function print(root, name, { x, y, w, h, r = 0, t, out, css = "" }) {
  const e = el("o", root); el("shot", e, `width:${w}px;height:${h}px;background-image:url("${art(name).url}");${css}`); gsap.set(e, { x, y, xPercent: -50, yPercent: -50, rotation: r }); Object.assign(e, { X: x, Y: y, R: r }); show(e, t);
  tl.fromTo(e, { scale: .1, rotation: r - 9 }, { scale: 1, rotation: r, duration: .34, ease: "back.out(1.5)", immediateRender: false }, t); if (out) tl.to(e, { scale: .1, autoAlpha: 0, duration: .16, ease: "power2.in" }, out - .16); return e;
}
