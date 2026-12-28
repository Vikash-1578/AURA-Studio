// The globe, the long dive and the mountains. All drawn pixel by pixel on the processor, no graphics card needed.
"use strict";
const PIX = {};
function pixels(name, limit = 4096) {
  if (PIX[name]) return PIX[name]; const i = BITS[name], k = Math.min(1, limit / i.width), c = document.createElement("canvas"); c.width = Math.round(i.width * k); c.height = Math.round(i.height * k);
  const g = c.getContext("2d", { willReadFrequently: true }); g.drawImage(i, 0, 0, c.width, c.height); return PIX[name] = { w: c.width, h: c.height, d: g.getImageData(0, 0, c.width, c.height).data };
}
const canvasOf = root => { const c = document.createElement("canvas"); c.width = W; c.height = H; c.className = "map"; root.append(c); return c.getContext("2d"); };

STYLES.globe = (root, s) => {
  const cx = canvasOf(root), src = pixels(s.base), D = 1000, r = D / 2, tilt = s.at[1] * RAD, turn = s.turn ?? 110, lats = new Float32Array(D * D), lons = new Float32Array(D * D), lit = new Float32Array(D * D);
  for (let j = 0; j < D; j++) for (let i = 0; i < D; i++) { const x = (i + .5 - r) / r, y = (r - j - .5) / r, q = x * x + y * y, n = j * D + i; if (q > 1) { lit[n] = -1; continue; } const z = Math.sqrt(1 - q); lats[n] = Math.asin(z * Math.sin(tilt) + y * Math.cos(tilt)) / RAD; lons[n] = Math.atan2(x, z * Math.cos(tilt) - y * Math.sin(tilt)) / RAD; lit[n] = clamp(.34 + .95 * (z * .72 - x * .42 + y * .4), .1, 1.25); }
  const off = document.createElement("canvas"); off.width = off.height = D; const ox = off.getContext("2d"), img = ox.createImageData(D, D), trip = s.path && journey(s.path, "great");
  painters.push([+root.id.slice(1), t => {
    const p = since(t, s.start, (s.arrive ?? s.end - .6) - s.start), lon0 = s.at[0] - turn * (1 - p) ** 2.4, R1 = 470 * (1 + .13 * ease(since(t, s.a, s.b - s.a))), X0 = 540, Y0 = 860, o = img.data;
    for (let n = 0, q = 0; n < lit.length; n++, q += 4) {
      const l = lit[n]; if (l < 0) { o[q + 3] = 0; continue; }
      let u = ((lon0 + lons[n] + 180) / 360 % 1 + 1) % 1 * src.w, v = (90 - lats[n]) / 180 * src.h; const a = u | 0, b = Math.min(src.h - 2, v | 0), fu = u - a, fv = v - b, e = (b * src.w + a % src.w) * 4, f = (b * src.w + (a + 1) % src.w) * 4, w = src.w * 4, g = src.d;
      for (let c = 0; c < 3; c++) o[q + c] = ((g[e + c] * (1 - fu) + g[f + c] * fu) * (1 - fv) + (g[e + w + c] * (1 - fu) + g[f + w + c] * fu) * fv) * l * 1.35 + (c === 2 ? 10 : 3);
      o[q + 3] = 255;
    }
    ox.putImageData(img, 0, 0); cx.fillStyle = "#04070c"; cx.fillRect(0, 0, W, H);
    for (let i = 0; i < 260; i++) { cx.globalAlpha = .2 + R(i) * .7; cx.fillStyle = "#fff"; const z = 1 + R(i + 400) * 2.4; cx.fillRect((R(i + 90) * 1300 + p * 60) % W, R(i + 700) * H, z, z); } cx.globalAlpha = 1;
    const glow = cx.createRadialGradient(X0, Y0, R1 * .96, X0, Y0, R1 * 1.17); glow.addColorStop(0, "#7cc4ffcc"); glow.addColorStop(.25, "#3f8fe255"); glow.addColorStop(1, "#3f8fe200"); cx.fillStyle = glow; cx.fillRect(0, 0, W, H);
    cx.save(); cx.beginPath(); cx.arc(X0, Y0, R1 - 1.5, 0, 7); cx.clip(); cx.drawImage(off, X0 - R1, Y0 - R1, R1 * 2, R1 * 2); cx.restore();
    const put = (at, up = 1) => { const a = (at[0] - lon0) * RAD, y = at[1] * RAD; return [X0 + R1 * up * Math.cos(y) * Math.sin(a), Y0 - R1 * up * (Math.sin(y) * Math.cos(tilt) - Math.cos(y) * Math.sin(tilt) * Math.cos(a)), Math.sin(y) * Math.sin(tilt) + Math.cos(y) * Math.cos(tilt) * Math.cos(a)]; };
    if (s.mark) for (const id of [].concat(s.mark)) { cx.beginPath(); for (const q of country(id).parts) for (const ring of q.rings) { let pen = false; for (const c of ring) { const [x, y, z] = put(c); if (z < .02) { pen = false; continue; } pen ? cx.lineTo(x, y) : cx.moveTo(x, y); pen = true; } } const k = since(t, s.markAt ?? s.start + 1, .4); cx.globalAlpha = k; cx.fillStyle = GOLD + "55"; cx.fill(); cx.strokeStyle = GOLD; cx.lineWidth = 4; cx.stroke(); cx.globalAlpha = 1; }
    if (trip) { cx.strokeStyle = GOLD; cx.lineWidth = 9; cx.lineCap = "round"; cx.beginPath(); let pen = false; for (const q of trip.pts) { if (q.t > t) break; const up = 1 + .12 * Math.sin(Math.PI * q.km / trip.total), [x, y, z] = put(q.at, up); if (z < 0) { pen = false; continue; } pen ? cx.lineTo(x, y) : cx.moveTo(x, y); pen = true; } cx.stroke(); }
    const M = { cx, X: 0, Y: 0, W, H, xy: c => put(c) }; for (const q of s.places || []) if (put(q.at)[2] > .1) placed(M, q, t, s);
  }]); says(root, s);
};
// A label for pictures that have their own projection
function placed(m, p, t, s) {
  const k = since(t, p.t ?? s.start, .35), cx = m.cx; if (!k) return; const [x, y] = m.xy(p.at), size = p.size || 52, tall = p.up ?? 0; cx.globalAlpha = k;
  if (tall) { cx.strokeStyle = "#fff"; cx.lineWidth = 5; cx.beginPath(); cx.moveTo(x, y); cx.lineTo(x, y - tall * outBack(k)); cx.stroke(); }
  cx.fillStyle = INKY; cx.beginPath(); cx.arc(x, y, 17, 0, 7); cx.fill(); cx.fillStyle = GOLD; cx.beginPath(); cx.arc(x, y, 11, 0, 7); cx.fill(); cx.font = `${size}px Oswald`; cx.textBaseline = "middle"; cx.textAlign = tall ? "center" : "left"; cx.lineJoin = "round"; cx.lineWidth = 10; cx.strokeStyle = "#000c";
  const wide = cx.measureText(p.name).width / 2, X = tall ? clamp(x, wide + 34, W - wide - 34) : x + 32, Y = tall ? y - tall * outBack(k) - size * .7 : y; cx.strokeText(p.name, X, Y); cx.fillStyle = "#fff"; cx.fillText(p.name, X, Y); cx.globalAlpha = 1;
}

STYLES.dive = (root, s) => {
  const names = s.levels, wide = n => ART[n].bounds[3] - ART[n].bounds[1], [t0, t1] = [s.start + (s.hold ?? .25), s.arrive ?? s.end - .45];
  s.view = [{ t: t0, at: s.at, span: s.from ?? 60 }, { t: t1, at: s.at, span: s.to ?? wide(names[names.length - 1]) * .6 }]; s.base = names[0]; s.level = s.at[1];
  chart(root, s, (m, t, cx) => {
    m.picture(names[0]); names.slice(1).forEach(n => { const b = ART[n].bounds, cover = Math.min((b[2] - b[0]) * m.kx / W, (b[3] - b[1]) * m.k / H); m.picture(n, ease((cover - .62) / .5)); }); m.shade("rgba(4,9,16,.08)");
    const [x, y] = m.xy(s.at), fast = Math.sin(Math.PI * since(t, t0, t1 - t0)); cx.strokeStyle = "#ffffffd0"; cx.lineWidth = 6; const q = 150 + fast * 190; for (const [i, j] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { cx.beginPath(); cx.moveTo(x + i * q, y + j * (q - 60)); cx.lineTo(x + i * q, y + j * q); cx.lineTo(x + i * (q - 60), y + j * q); cx.stroke(); }
    const w = W / m.kx * 111.2 * Math.cos(s.at[1] * RAD); m.text((w > 20 ? commas(w) : w.toFixed(1)) + " KM ACROSS", 540, y + q + 62, { align: "center", size: 50 });
  }, { free: true }); says(root, s);
};

// Mountains from a height picture. x is east and y is north of the middle, in kilometres.
function land(s) {
  const tex = pixels(s.base), hp = pixels(s.height), meta = ART[s.height], b = ART[s.base].bounds, low = meta.low / 1000, high = meta.high / 1000, L = (b[3] - b[1]) * 111.2 / 2, img = new ImageData(W, H), out = new Uint32Array(img.data.buffer), row = new Float32Array(3);
  const height = (u, v) => { const x = clamp(u * hp.w - .5, 0, hp.w - 1.001), y = clamp(v * hp.h - .5, 0, hp.h - 1.001), i = x | 0, j = y | 0, p = x - i, q = y - j, e = (j * hp.w + i) * 4, f = e + hp.w * 4, d = hp.d, g = k => d[k] * 256 + d[k + 1]; return low + ((g(e) * (1 - p) + g(e + 4) * p) * (1 - q) + (g(f) * (1 - p) + g(f + 4) * p) * q) / 65535 * (high - low); };
  const at = (x, y) => height((x / L + 1) / 2, (1 - y / L) / 2), local = c => [(c[0] - (b[0] + b[2]) / 2) * 111.2 * Math.cos((b[1] + b[3]) / 2 * RAD), (c[1] - (b[1] + b[3]) / 2) * 111.2];
  const colour = (u, v) => { const x = clamp(u * tex.w - .5, 0, tex.w - 1.001), y = clamp(v * tex.h - .5, 0, tex.h - 1.001), i = x | 0, j = y | 0, p = x - i, q = y - j, e = (j * tex.w + i) * 4, f = e + tex.w * 4, d = tex.d; for (let c = 0; c < 3; c++) row[c] = (d[e + c] * (1 - p) + d[e + 4 + c] * p) * (1 - q) + (d[f + c] * (1 - p) + d[f + 4 + c] * p) * q; };
  // cam: x, y, h in km, turn in radians from north, sky is the row of the horizon, f the lens, up stretches heights
  const view = (cx, cam) => {
    const { x, y, h, turn, sky, f, up = 1, near = 1.5, far = L * 2.4, face } = cam, fx = Math.sin(turn), fy = Math.cos(turn), rx = fy, ry = -fx;
    for (let j = 0; j < H; j++) { const p = clamp(j / Math.max(200, sky + 260)); out.fill((255 << 24) | (mix(150, 226, p) << 16) | (mix(96, 214, p) << 8) | mix(52, 202, p), j * W, (j + 1) * W); }
    for (let i = 0; i < W; i++) {
      const q = (i - W / 2) / f, dx = fx + rx * q, dy = fy + ry * q; let floor = H;
      for (let z = near; z < far; z += .02 + z * .0021) {
        const u = ((x + dx * z) / L + 1) / 2, v = (1 - (y + dy * z) / L) / 2; if (u < 0 || v < 0 || u > 1 || v > 1) { if (z > near * 3 && floor < H) break; continue; }
        const g = height(u, v), top = Math.max(0, Math.round(sky + f * (h - g * up) / z)); if (top >= floor) continue;
        colour(u, v); const light = clamp(.9 + (g - height(u - .0035, v - .0025)) * up * 3.4, .3, 1.16), fog = clamp((z / far - .22) * 1.05, 0, .82);
        const c = (255 << 24) | (clamp(mix(row[2] * light, 226, fog), 0, 255) << 16) | (clamp(mix(row[1] * light, 214, fog), 0, 255) << 8) | clamp(mix(row[0] * light, 202, fog), 0, 255);
        for (let j = top, k = top * W + i; j < floor; j++, k += W) out[k] = c; floor = top; if (!top) break;
      }
      if (face) { // the cut side of the ground
        const u = ((x + dx * near) / L + 1) / 2, v = (1 - (y + dy * near) / L) / 2; if (u < 0 || u > 1) continue; const top = Math.max(0, Math.round(sky + f * (h - height(u, v) * up) / near));
        for (let j = top, k = top * W + i; j < H; j++, k += W) { const a = h - (j - sky) * near / f, w = a * 5.2 + .5 * Math.sin(i * .009 + a * 1.4) + .22 * Math.sin(i * .031 + 2), n = Math.floor(w), e = .8 + .3 * R(n) + .1 * R(i * 7 + j * 13) - (j - top < 7 ? -.5 : 0) - clamp((j - top) / 1900) * .45, rusty = R(n + 40); out[k] = (255 << 24) | (clamp(mix(66, 92, rusty) * e, 0, 255) << 16) | (clamp(mix(84, 118, rusty) * e, 0, 255) << 8) | clamp(mix(138, 160, rusty) * e, 0, 255); }
      }
    }
    cx.putImageData(img, 0, 0);
    return (px, py, ph) => { const ex = px - x, ey = py - y, z = ex * fx + ey * fy; return [W / 2 + f * (ex * rx + ey * ry) / z, sky + f * (h - ph * up) / z, z]; };
  };
  return { at, local, view, L };
}
const named = (m, g, see, s, t, up) => (s.places || []).forEach(p => { const [x, y] = g.local(p.at), q = see(x, y, p.h != null ? p.h / 1000 : g.at(x, y)); if (q[2] > 0) placed({ cx: m, xy: () => q }, { up, ...p }, t, s); });

STYLES.relief = (root, s) => {
  const cx = canvasOf(root), g = land(s); painters.push([+root.id.slice(1), t => {
    const p = since(t, s.start, s.end - s.start), up = .02 + (s.tall ?? 1.25) * outBack(since(t, s.rise ?? s.start + .25, .9)), turn = (s.turn ?? 0) * RAD + (p - .5) * .16, d = 25 - 4 * p, h = 5 * up + 14.5 - 3 * p;
    const see = g.view(cx, { x: -Math.sin(turn) * d, y: -Math.cos(turn) * d, h, turn, sky: 60 - 90 * (1 - p), f: 1250, up, near: 3 }); named(cx, g, see, s, t, 190);
  }]); says(root, s);
};
STYLES.orbit = (root, s) => {
  const cx = canvasOf(root), g = land(s), c = g.local(s.at); painters.push([+root.id.slice(1), t => {
    const p = (t - s.start) / (s.end - s.start), turn = ((s.turn ?? 200) + (s.sweep ?? 80) * (p - .5)) * RAD, d = s.away ?? 11.5, up = s.tall ?? 1.15;
    const see = g.view(cx, { x: c[0] - Math.sin(turn) * d, y: c[1] - Math.cos(turn) * d, h: g.at(...c) * up + (s.above ?? 1.6), turn, sky: 560, f: 1150, up, near: .8 }); named(cx, g, see, s, t, 230);
  }]); says(root, s);
};
STYLES.section = (root, s) => {
  const cx = canvasOf(root), g = land(s), c = g.local(s.at); painters.push([+root.id.slice(1), t => {
    const p = ease(since(t, s.start, (s.arrive ?? s.start + 1.3) - s.start)), y = mix(c[1] - 10, c[1], p), D = 15, up = s.tall ?? 1.3;
    const see = g.view(cx, { x: c[0], y: y - D, h: 9.6 * up + 1.1, turn: 0, sky: 470, f: 1150, up, near: D, face: true });
    for (const m of s.levels || []) { const k = since(t, m.t, .4), [, Y] = see(c[0], y, m.h / 1000); if (!k) continue; cx.strokeStyle = tint(m.tone, "#ffffff"); cx.lineWidth = 5; cx.setLineDash([22, 14]); cx.beginPath(); cx.moveTo(60, Y); cx.lineTo(60 + 960 * k, Y); cx.stroke(); cx.setLineDash([]); cx.globalAlpha = k; cx.font = "46px Oswald"; cx.textAlign = "left"; cx.textBaseline = "bottom"; cx.lineJoin = "round"; cx.lineWidth = 10; cx.strokeStyle = "#000c"; cx.strokeText(m.text, 64, Y - 8); cx.fillStyle = "#fff"; cx.fillText(m.text, 64, Y - 8); cx.globalAlpha = 1; }
  }]); says(root, s);
};
