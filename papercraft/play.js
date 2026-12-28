// Four sets made with a sheet and a pair of scissors: folding, a doll chain, a lantern and hole-punch dots.
"use strict";
const FLAT = {};
const easel = (root, s, draw) => { const c = document.createElement("canvas"); c.width = W; c.height = H; c.style.cssText = "position:absolute;inset:0"; root.append(c); const g = c.getContext("2d"); g.imageSmoothingQuality = "high"; paint(root, t => { g.setTransform(1, 0, 0, 1, 0, 0); g.globalAlpha = 1; g.clearRect(0, 0, W, H); draw(g, t); }); return c; };
// The page waits for every image in the document, so one drawn on a canvas is parked there
const drawn = name => { if (!FLAT[name]) { const i = FLAT[name] = new Image(); i.src = art(name).url; i.style.display = "none"; document.body.append(i); } return FLAT[name]; };

// Folding for real: every layer keeps where it came from on the sheet, so the photograph bends with the paper
const cutBy = (pts, n, d, side) => { const out = []; pts.forEach((p, i) => { const q = pts[(i + 1) % pts.length], a = (p[0] * n[0] + p[1] * n[1] - d) * side, b = (q[0] * n[0] + q[1] * n[1] - d) * side; if (a >= -1e-6) out.push(p); if ((a > 1e-6 && b < -1e-6) || (a < -1e-6 && b > 1e-6)) { const k = a / (a - b); out.push([p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k]); } }); return out; };
function foldOver(layers, a, b, side, p) {
  const l = Math.hypot(b[0] - a[0], b[1] - a[1]), n = [-(b[1] - a[1]) / l, (b[0] - a[0]) / l], d = a[0] * n[0] + a[1] * n[1], c = Math.cos(Math.PI * p), stay = [], move = [];
  if (p <= 0) return layers;
  const bend = [1 + (c - 1) * n[0] * n[0], (c - 1) * n[0] * n[1], (c - 1) * n[0] * n[1], 1 + (c - 1) * n[1] * n[1], -(c - 1) * d * n[0], -(c - 1) * d * n[1]];
  for (const y of layers) {
    const keep = cutBy(y.pts, n, d, -side), go = cutBy(y.pts, n, d, side); if (keep.length > 2) stay.push({ ...y, pts: keep });
    if (go.length > 2) { const m = y.m, q = bend; move.push({ pts: go.map(([x, z]) => [q[0] * x + q[2] * z + q[4], q[1] * x + q[3] * z + q[5]]), up: c < 0 ? !y.up : y.up, m: [q[0] * m[0] + q[2] * m[1], q[1] * m[0] + q[3] * m[1], q[0] * m[2] + q[2] * m[3], q[1] * m[2] + q[3] * m[3], q[0] * m[4] + q[2] * m[5] + q[4], q[1] * m[4] + q[3] * m[5] + q[5]], lit: 1 - .35 * Math.sin(Math.PI * p) }); }
  }
  return [...stay, ...(c < 0 ? move.reverse() : move)];
}
// 39. A photograph folds into a paper plane and flies off
STYLES.origami = (root, s) => {
  backdrop(root, s, .62); const i = drawn(s.print), w = 640, h = 900, t0 = s.start + .3, d = s.over || .34, fly = s.fly || t0 + d * 4 + .15;
  const steps = [[[320, 0], [0, 320], 1], [[320, 0], [640, 320], -1], [[320, 0], [0, 772], 1], [[320, 0], [640, 772], -1]], c = s.colour || "#f4ecd9";
  easel(root, s, (g, t) => {
    let y = [{ pts: [[0, 0], [w, 0], [w, h], [0, h]], m: [1, 0, 0, 1, 0, 0], up: true, lit: 1 }]; steps.forEach(([a, b, side], k) => { y = foldOver(y, a, b, side, soft(over(t, t0 + k * d, d))); });
    const inn = soft(over(t, s.start - .2, .4)), q = over(t, fly, s.end - fly + .2), up = q * q;
    g.save(); g.translate(540 + 260 * Math.sin(q * 2.4) + (1 - inn) * 900, 870 - 1700 * up + 60 * Math.sin(q * 6)); g.rotate(-.03 + .5 * Math.sin(q * 3) + (1 - inn) * .5); g.scale(1.12 - .55 * q, (1.12 - .55 * q)); g.translate(-w / 2, -h * .46);
    for (const e of y) { const o = new Path2D(); e.pts.forEach(z => o.lineTo(...z)); o.closePath(); g.save(); g.shadowColor = "#0008"; g.shadowBlur = 16 + 40 * q; g.shadowOffsetY = 8 + 60 * q; g.fillStyle = c; g.fill(o); g.restore(); g.save(); g.clip(o); if (e.up) { g.transform(...e.m); const k = Math.max(w / i.width, h / i.height); g.drawImage(i, (w - i.width * k) / 2, (h - i.height * k) / 2, i.width * k, i.height * k); g.strokeStyle = c; g.lineWidth = 34; g.strokeRect(0, 0, w, h); } g.restore(); g.fillStyle = `rgba(20,12,4,${.02 + (1 - e.lit) * .8 + (e.up ? 0 : .06)})`; g.fill(o); g.strokeStyle = "#0003"; g.lineWidth = 2; g.stroke(o); }
    g.restore();
  });
  words(root, s, { y: 1650, w: 940, h: 230 });
};

// 40. A chain of paper people opens out; some are cut away
const DOLL = new Path2D("M0-150C-30-150-46-128-46-104C-46-84-36-70-22-62L-22-50C-60-46-84-24-110-6L-110 24C-84 14-66 4-48 0L-48 60-62 150-14 150 0 78 14 150 62 150 48 60 48 0C66 4 84 14 110 24L110-6C84-24 60-46 22-50L22-62C36-70 46-84 46-104C46-128 30-150 0-150Z");
STYLES.dolls = (root, s) => {
  backdrop(root, s, .5); const rows = s.rows || 4, n = s.across || 5, lost = new Set(), want = s.lost || 0, all = rows * n; for (let k = 0; lost.size < want && k < 999; k++) lost.add(Math.floor(R(k * 7 + 2) * all));
  const t0 = s.start + .15, gone = s.gone || s.start + 1.5, cols = s.colours || ["#f6efe0", "#f0a93b", "#e2553f", "#8fc1b5"], fallen = [...lost];
  easel(root, s, (g, t) => { for (let r = 0; r < rows; r++) { const k = soft(over(t, t0 + r * .16, .6)), step = (960 / n) * k, z = 960 / n / 220, y = 420 + r * (1060 / rows) + 90 * z; if (!k) continue; for (let j = 0; j < n; j++) { const id = r * n + j, turn = Math.max(.04, k), side = j % 2 ? 1 : -1, off = fallen.indexOf(id), q = off < 0 ? 0 : over(t, gone + off * .7 / Math.max(1, want), 1); g.save(); g.translate(540 + (j - (n - 1) / 2) * step + q * side * 90, y + q * q * 1700 + 5 * Math.sin(t * 3 + j)); g.rotate(q * side * 1.6); g.scale(z * turn, z); g.shadowColor = "#0009"; g.shadowBlur = 18; g.shadowOffsetY = 12; g.fillStyle = cols[r % cols.length]; g.fill(DOLL); g.shadowColor = "transparent"; g.fillStyle = `rgba(0,0,0,${(1 - k) * .5 + (j % 2 ? .09 : 0)})`; g.fill(DOLL); g.strokeStyle = "#0000001c"; g.lineWidth = 3; g.beginPath(); g.moveTo(0, -150); g.lineTo(0, 78); g.stroke(); g.restore(); } } });
  words(root, s, { y: 1660, w: 940, h: 230 });
};

// 41. Photographs on the sides of a lit paper lantern
STYLES.lantern = (root, s) => {
  backdrop(root, s, .22); const pics = s.items.map(m => drawn(m.photo)), n = Math.max(5, pics.length), rad = 400, h = 960, top = 330, ribs = 30;
  easel(root, s, (g, t) => {
    const turn = (t - s.start) * (s.speed || .62) - .3, glow = .92 + .08 * Math.sin(t * 9) * Math.sin(t * 5.3), sway = 9 * Math.sin(t * 1.4), halo = g.createRadialGradient(540, top + h / 2, 60, 540, top + h / 2, 1000); halo.addColorStop(0, `rgba(255,178,74,${.62 * glow})`); halo.addColorStop(1, "rgba(255,140,40,0)"); g.fillStyle = halo; g.fillRect(0, 0, W, H);
    g.translate(sway, 0); g.strokeStyle = "#1c120a"; g.lineWidth = 7; g.beginPath(); g.moveTo(540 - sway, -10); g.lineTo(540, top - 60); g.stroke();
    const bulge = v => .8 + .2 * Math.sin(Math.PI * v), a = 6.2832 / n;
    for (let k = 0; k < n; k++) for (let u = 0; u < 40; u++) {
      const x0 = Math.sin(k * a + u / 40 * a + turn), z0 = Math.cos(k * a + u / 40 * a + turn), x1 = Math.sin(k * a + (u + 1) / 40 * a + turn), z1 = Math.cos(k * a + (u + 1) / 40 * a + turn); if (z0 + z1 < 0 || x1 <= x0) continue; const i = pics[k % pics.length], f = Math.max(a * rad / i.width, h / i.height), sw = a * rad / f, sh = h / f, sx = (i.width - sw) / 2 + sw * u / 40, sy = (i.height - sh) / 2;
      for (let r = 0; r < 40; r++) { const b = bulge((r + .5) / 40); g.drawImage(i, sx, sy + sh * r / 40, Math.max(1, sw / 40), sh / 40, 540 + x0 * rad * b, top + h * r / 40, (x1 - x0) * rad * b + 1, h / 40 + 1); if (u === 0 || u === 39) { g.fillStyle = "#2a1608"; g.fillRect(540 + x0 * rad * b - 3, top + h * r / 40, 8, h / 40 + 1); } }
    }
    const shape = new Path2D(); for (let i = 0; i <= 24; i++) shape.lineTo(540 - rad * bulge(i / 24), top + h * i / 24); for (let i = 24; i >= 0; i--) shape.lineTo(540 + rad * bulge(i / 24), top + h * i / 24); shape.closePath(); g.save(); g.clip(shape); g.globalCompositeOperation = "multiply"; const warm = g.createRadialGradient(540, top + h * .55, 40, 540, top + h * .55, 620); warm.addColorStop(0, "#fff3d0"); warm.addColorStop(.6, "#ffbf6a"); warm.addColorStop(1, "#8a4212"); g.fillStyle = warm; g.fillRect(0, 0, W, H); g.globalCompositeOperation = "screen"; g.fillStyle = `rgba(255,170,70,${.16 * glow})`; g.fillRect(0, 0, W, H); g.restore();
    g.strokeStyle = "#3a1d0a66"; g.lineWidth = 3; for (let i = 1; i < ribs; i++) { const b = bulge(i / ribs) * rad; g.beginPath(); g.ellipse(540, top + h * i / ribs, b, 16, 0, 0, Math.PI); g.stroke(); }
    for (const [y, k] of [[top - 40, -1], [top + h, 1]]) { g.fillStyle = "#2a1608"; g.beginPath(); g.roundRect(540 - rad * .84, y, rad * 1.68, 44, 12); g.fill(); } g.strokeStyle = "#c8452c"; g.lineWidth = 7; for (let i = -5; i <= 5; i++) { g.beginPath(); g.moveTo(540 + i * 9, top + h + 44); g.quadraticCurveTo(540 + i * 9 + sway, top + h + 130, 540 + i * 13 + sway * 2, top + h + 210); g.stroke(); }
  });
  words(root, s, { y: 1700, w: 940, h: 200 });
};

// 42. Hole-punch dots blow in and settle into the picture
STYLES.punch = (root, s) => {
  root.style.backgroundImage = `url("${art(s.card).url}")`; const i = drawn(s.print), n = s.across || 46, w = 930 / n; let dots = null;
  const make = () => { const rows = Math.round(n * Math.min(1.4, i.naturalHeight / i.naturalWidth)), c = document.createElement("canvas"); c.width = n; c.height = rows; const g = c.getContext("2d"), k = Math.max(n / i.naturalWidth, rows / i.naturalHeight); g.imageSmoothingQuality = "high"; g.drawImage(i, (n - i.naturalWidth * k) / 2, (rows - i.naturalHeight * k) / 2, i.naturalWidth * k, i.naturalHeight * k); const p = g.getImageData(0, 0, n, rows).data, out = []; for (let y = 0; y < rows; y++) for (let x = 0; x < n; x++) { const q = (y * n + x) * 4, z = y * n + x; out.push({ x: 75 + (x + .5) * w, y: (s.top || 250) + (y + .5) * w, c: `rgb(${p[q]},${p[q + 1]},${p[q + 2]})`, d: R(z) * .75 + y / rows * .35, a: R(z + 9) * 6.28, r: w * (.43 + .05 * R(z + 4)) }); } return out; };
  const t0 = s.start - .1, span = s.over || 1.5;
  easel(root, s, (g, t) => { dots = dots || make(); for (const q of dots) { const k = soft(over(t, t0 + q.d * span / 1.1, .55)); if (!k) continue; const e = 1 - k, x = q.x + Math.cos(q.a) * 1100 * e * e, y = q.y - 900 * e * e + Math.sin(q.a) * 500 * e; g.fillStyle = "#0004"; g.beginPath(); g.arc(x + 3 + 20 * e, y + 5 + 30 * e, q.r, 0, 7); g.fill(); g.fillStyle = q.c; g.beginPath(); g.ellipse(x, y, q.r, q.r * (1 - .7 * Math.abs(Math.sin(e * 9))), q.a, 0, 7); g.fill(); } });
  words(root, s, { y: 1720, w: 940, h: 200 });
};
