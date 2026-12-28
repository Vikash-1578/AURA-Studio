// The toon stage: soft shapes, one jointed body for every character, and the paint a film is made with.
// A frame is drawn from its time alone. Nothing here is a picture file.
"use strict";
const GROUND = 1590, TOON = { cast: {}, face: {}, act: {}, place: {}, skin: {} };
let SK = {};                                            // the paint in use: flat, line, ink
const sn = Math.sin, cs = Math.cos, TAU = Math.PI * 2, RAD = Math.PI / 180;
const ease = p => { p = clamp(p); return p * p * (3 - 2 * p); }, mix = (a, b, p) => a + (b - a) * p, back = p => { p = clamp(p); return 1 + 2.7 * (p - 1) ** 3 + 1.7 * (p - 1) ** 2; };
const hump = p => sn(clamp(p) * Math.PI), wave = (u, f, a = 1, o = 0) => a * sn(u * f * TAU + o);
const sheetOf = (w = W, h = H) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c.getContext("2d"); };
const rgb = h => { h = h.slice(1); if (h.length === 3) h = [...h].map(c => c + c).join(""); return [0, 2, 4].map(i => parseInt(h.slice(i, i + 2), 16)); };
// Lighter for k above 0, darker for k below
const tone = (h, k) => "#" + rgb(h).map(v => Math.round(k > 0 ? v + (255 - v) * k : v * (1 + k)).toString(16).padStart(2, "0")).join("");
const edge = (cx, color, width = 5) => { if (SK.line === 0) return; cx.strokeStyle = SK.ink || tone(color, -.42); cx.lineWidth = width * (SK.line ?? 1); cx.lineJoin = cx.lineCap = "round"; cx.stroke(); };
// A closed shape with light from the upper left. box is [x, y, w, h] of the light.
function shape(cx, make, color, box, { line = 5 } = {}) {
  cx.beginPath(); make(cx); if (SK.flat || !box) cx.fillStyle = color; else { const [x, y, w, h] = box, g = cx.createRadialGradient(x + w * .34, y + h * .24, 1, x + w * .45, y + h * .45, Math.max(w, h) * .72); g.addColorStop(0, tone(color, .34)); g.addColorStop(.45, color); g.addColorStop(1, tone(color, -.2)); cx.fillStyle = g; }
  cx.fill(); if (line) edge(cx, color, line);
}
const ball = (cx, x, y, rx, ry = rx, color = "#fff", turn = 0, o) => shape(cx, c => c.ellipse(x, y, Math.abs(rx), Math.abs(ry), turn, 0, TAU), color, [x - rx, y - ry, 2 * rx, 2 * ry], o);
const slab = (cx, x, y, w, h, r, color, o) => shape(cx, c => c.roundRect(x, y, w, h, r), color, null, o);
const poly = (cx, pts, color, o) => shape(cx, c => { pts.forEach(p => c.lineTo(...p)); c.closePath(); }, color, null, o);
const path = (cx, d, color, o = {}) => { const p = new Path2D(d); if (color) { cx.fillStyle = color; cx.fill(p); } if (o.line !== 0 && SK.line !== 0) { cx.strokeStyle = o.ink || SK.ink || tone(color || "#444444", -.42); cx.lineWidth = (o.line || 5) * (SK.line ?? 1); cx.lineJoin = cx.lineCap = "round"; cx.stroke(p); } };
const line = (cx, pts, color, width = 8) => { cx.beginPath(); pts.forEach(p => cx.lineTo(...p)); cx.strokeStyle = color; cx.lineWidth = width; cx.lineCap = cx.lineJoin = "round"; cx.stroke(); };
const curve = (cx, a, b, c, color, width) => { cx.beginPath(); cx.moveTo(...a); cx.quadraticCurveTo(...b, ...c); cx.strokeStyle = color; cx.lineWidth = width; cx.lineCap = "round"; cx.stroke(); };
const at = (cx, x, y, turn, k, draw) => { cx.save(); cx.translate(x, y); if (turn) cx.rotate(turn * RAD); if (k !== 1) Array.isArray(k) ? cx.scale(...k) : cx.scale(k, k); draw(cx); cx.restore(); };
const star = (cx, x, y, r, color, turn = 0) => shape(cx, c => { for (let i = 0; i < 10; i++) { const a = turn + i * Math.PI / 5 - Math.PI / 2, q = i % 2 ? r * .46 : r; c.lineTo(x + cs(a) * q, y + sn(a) * q); } c.closePath(); }, color, null, { line: 3 });
const heart = (cx, x, y, r, color) => at(cx, x, y, 0, r / 20, c => path(c, "M0 16C-34 -8 -16 -28 0 -11C16 -28 34 -8 0 16Z", color, { line: 2 }));

// ---- the body -----------------------------------------------------------------------------------------------------
// Feet stand on 0,0 and up is minus. An arm or leg is [angle, bend] in degrees: 0 hangs down, plus swings to the right.
const REST = { x: 0, y: 0, rot: 0, sx: 1, sy: 1, lean: 0, head: 0, hy: 0, hx: 0, aL: [-24, 10], aR: [24, -10], lL: [-2, 0], lR: [2, 0], look: 0, tail: 0, ear: 0 };
const reach = (o, [a, b], u, l) => { const k = [o[0] + sn(a * RAD) * u, o[1] + cs(a * RAD) * u]; return [o, k, [k[0] + sn((a + b) * RAD) * l, k[1] + cs((a + b) * RAD) * l]]; };
// A limb narrows from the shoulder to the wrist and turns at a real elbow. Its root has no outline, so it grows out of the body.
function limb(cx, [a, b, c], w0, w1, color, { root = .1 } = {}) {
  const m = mix2(a, b, .66), n = mix2(b, c, .34), P = [], L = [], Q = []; for (let i = 0; i <= 5; i++) P.push(mix2(a, m, i / 5)); for (let i = 1; i <= 8; i++) { const p = i / 8; P.push(mix2(mix2(m, b, p), mix2(b, n, p), p)); } for (let i = 1; i <= 5; i++) P.push(mix2(n, c, i / 5));
  P.forEach((p, i) => { const u = P[Math.max(0, i - 1)], v = P[Math.min(P.length - 1, i + 1)], d = Math.hypot(v[0] - u[0], v[1] - u[1]) || 1, q = i / (P.length - 1), w = mix(w0, w1, q) * (1 + .07 * sn(q * TAU)) / 2; L.push([p[0] - (v[1] - u[1]) / d * w, p[1] + (v[0] - u[0]) / d * w]); Q.push([p[0] + (v[1] - u[1]) / d * w, p[1] - (v[0] - u[0]) / d * w]); });
  const from = Math.round(P.length * root); cx.fillStyle = color; cx.beginPath(); cx.arc(a[0], a[1], w0 / 2, 0, TAU); cx.fill(); cx.beginPath(); [...L, ...[...Q].reverse()].forEach(p => cx.lineTo(...p)); cx.closePath(); cx.fill(); cx.beginPath(); cx.arc(c[0], c[1], w1 / 2, 0, TAU); cx.fill();
  if (!SK.flat) { cx.save(); cx.globalAlpha *= .28; cx.beginPath(); P.slice(2).forEach((p, i) => cx.lineTo(mix(p[0], (L[i + 2][0] < Q[i + 2][0] ? L : Q)[i + 2][0], .4), mix(p[1], (L[i + 2][0] < Q[i + 2][0] ? L : Q)[i + 2][1], .4))); cx.strokeStyle = tone(color, .55); cx.lineWidth = w1 * .26; cx.lineCap = "round"; cx.stroke(); cx.restore(); }
  if (SK.line !== 0) for (const side of [L, Q]) { const clean = side.filter((o, i) => i >= from && P.every((p, j) => Math.hypot(o[0] - p[0], o[1] - p[1]) > mix(w0, w1, j / (P.length - 1)) * .43)); line(cx, clean, SK.ink || tone(color, -.42), 5 * (SK.line ?? 1)); }
}
// Round strokes joined into one outline: how fingers and toes are drawn
function joined(cx, parts, color, width = 4.5) { const run = (g, col) => { for (const [x0, y0, x1, y1, r] of parts) { cx.beginPath(); cx.moveTo(x0, y0); cx.lineTo(x1 + .01, y1); cx.strokeStyle = col; cx.lineWidth = r * 2 + g; cx.lineCap = "round"; cx.stroke(); } }; if (SK.line !== 0) run(width * 2 * (SK.line ?? 1), SK.ink || tone(color, -.42)); run(0, color); }
// A hand at the wrist, drawn along the forearm. how: open, easy, fist, point
function paw(cx, c, [p, q], r, color, how, side) {
  const a = Math.atan2(q[1] - p[1], q[0] - p[0]) / RAD, ink = SK.ink || tone(color, -.32), s = side;
  at(cx, q[0], q[1], a, 1, () => {
    if (c.hoof) { path(cx, `M${-r * .3} ${-r * .82}Q${r * .9} ${-r * 1.05} ${r * 1.55} ${-r * .72}Q${r * 1.8} 0 ${r * 1.55} ${r * .72}Q${r * .9} ${r * 1.05} ${-r * .3} ${r * .82}Z`, c.hoof); line(cx, [[r * 1.66, 0], [r * .7, 0]], tone(c.hoof, -.45), 6); return; }
    const F = { open: [[-34, 1.0], [-8, 1.16], [18, 1.08], [42, .82]], easy: [[-14, .82], [2, .92], [17, .86], [31, .66]], fist: [[-24, .36], [-6, .44], [12, .42], [30, .32]], point: [[-10, 1.35], [6, .42], [20, .4], [34, .32]] }[how], T = { open: [-72, .98], easy: [-46, .8], fist: [-52, .5], point: [-60, .6] }[how], cxr = r * .72;
    const part = ([d, l], w, x0) => { const g = d * RAD * s; return [x0, sn(g) * r * .42, x0 + cs(g) * r * (.5 + l), sn(g) * r * (.62 + l), w]; };
    const rows = [[0, 0, cxr, 0, r * .74], ...F.map((f, i) => part(f, r * [.27, .28, .27, .23][i] * (c.chubby || 1), cxr * .9)), part(T, r * .27 * (c.chubby || 1), r * .3)]; joined(cx, rows, color);
    if (how === "fist") for (const d of [-10, 10]) line(cx, [[r * 1.02, d * r / 24], [r * 1.4, d * r / 20]], ink, 3.5); else if (how !== "point") curve(cx, [r * .5, s * r * .18], [r * .84, s * r * .3], [r * 1.0, -s * r * .2], ink + "88", 3);
  });
}
// A foot whose sole sits h under the ankle, pointing along d
function foot(cx, c, x, y, turn, d, w, h) {
  const col = c.foot || c.color; at(cx, x, y, turn, [Math.sign(d || 1) * mix(.8, 1.06, Math.abs(d)), 1], () => {
    if (c.hoof) { path(cx, `M${-w * .52} ${-h * .5}L${w * .52} ${-h * .5}L${w * .86} ${h}L${-w * .62} ${h}Z`, c.hoof); line(cx, [[w * .28, h - 3], [w * .2, h * .1]], tone(c.hoof, -.45), 6); return; }
    if (c.nails) { path(cx, `M${-w * .56} ${-h * .6}Q${-w * .78} ${h} ${-w * .56} ${h}L${w * .8} ${h}Q${w * 1.02} ${h * .7} ${w * .56} ${-h * .6}Z`, col); for (const q of [.1, .42, .72]) ball(cx, w * q, h * .74, w * .13, h * .24, "#fff1d6", 0, { line: 3 }); return; }
    if (c.shoe) { path(cx, `M${-w * .52} ${-h * .55}Q${-w * .72} ${h * .4} ${-w * .6} ${h * .72}L${w * 1.24} ${h * .72}Q${w * 1.34} ${h * .1} ${w * .88} ${-h * .02}Q${w * .56} ${-h * .1} ${w * .46} ${-h * .55}Z`, c.shoe); slab(cx, -w * .64, h * .62, w * 1.94, h * .4, 7, "#ffffff", { line: 4 }); for (const q of [.5, .72]) line(cx, [[w * q, -h * .02 + q * 6], [w * (q - .12), h * .34]], "#fff", 5); return; }
    // Bare: heel, arch and toes in one outline
    const t = c.toes || 4, big = c.toes ? .24 : .2; joined(cx, [[0, -h * .3, 0, h * .3, w * .44], [-w * .2, h * .62, w * .62, h * .62, h * .4], [0, h * .2, w * .56, h * .5, h * .5], ...Array.from({ length: t }, (_, i) => { const q = i / (t - 1); return [w * .7, h * .6, w * mix(1.12, .94, q), h * mix(.68, .24, q), w * mix(big, big * .62, q)]; })], col);
  });
}
// Two bones to a point: the elbow goes out and down
function bend(o, T, u, l, s) { const dx = T[0] - o[0], dy = T[1] - o[1], d = clamp(Math.hypot(dx, dy), Math.abs(u - l) + 1, (u + l) * .995), g = Math.atan2(dx, dy), k = Math.acos(clamp((u * u + d * d - l * l) / (2 * u * d), -1, 1)), pick = [g + k, g - k].sort((a, b) => s * (sn(b) - sn(a)))[0], e = [o[0] + sn(pick) * u, o[1] + cs(pick) * u], q = Math.atan2(o[0] + dx * d / Math.hypot(dx, dy) - e[0], o[1] + dy * d / Math.hypot(dx, dy) - e[1]); return [o, e, [e[0] + sn(q) * l, e[1] + cs(q) * l]]; }
const wing = (cx, [a, , c], color, r) => { const l = Math.hypot(c[0] - a[0], c[1] - a[1]) + r; at(cx, a[0], a[1], Math.atan2(c[1] - a[1], c[0] - a[0]) / RAD, 1, () => { path(cx, `M-14 -20C${l * .4} ${-r * 1.5} ${l} ${-r * .8} ${l * 1.1} 0C${l * .95} ${r * .3} ${l * .9} ${r * .5} ${l * .82} ${r * .5}C${l * .7} ${r * .95} ${l * .6} ${r} ${l * .5} ${r * .8}C${l * .4} ${r * 1.2} ${l * .1} ${r} -14 20Z`, color); path(cx, `M${l * .3} ${r * .1}L${l * .85} ${r * .08}M${l * .25} ${r * .5}L${l * .6} ${r * .45}`, null, { ink: tone(color, -.25), line: 4 }); }); };

function body(cx, who, pose, face, t) {
  const c = TOON.cast[who], p = { ...REST, ...pose }, b = c.body, L = c.leg, look = clamp(p.look, -1, 1), slim = 1 - Math.abs(look) * .3, hipY = -L * 1, midY = hipY - b.ry * .82;
  cx.save(); cx.translate(p.x, p.y); cx.scale(p.sx, p.sy); if (p.rot) { cx.translate(0, midY); cx.rotate(p.rot * RAD); cx.translate(0, -midY); } if (p.under) p.under(cx);
  const lw = c.legW || 46, fh = c.claw ? 8 : lw * .62, bone = (L + 12 - fh) / 2, feet = [[-1, p.lL], [1, p.lR]].map(([s, a]) => reach([s * b.rx * .46 * slim, hipY - 12], a, bone, bone));
  const leg = i => { const [q, col] = [feet[i], c.legs || c.color], a = i ? p.lR : p.lL, shin = a[0] + a[1], d = Math.abs(look) > .2 ? Math.sign(look) : i ? .5 : -.5; limb(cx, q, lw * 1.16, lw * .8, col, { root: 0 }); const f = q[2]; if (c.claw) at(cx, f[0], f[1], -shin * .5, 1, () => { for (const e of [-1, 0, 1]) line(cx, [[0, -4], [e * 17 + d * 10, 9]], c.claw, 9); line(cx, [[0, -2], [-d * 14, 8]], c.claw, 8); }); else foot(cx, c, f[0], f[1], -shin * (shin * d < 0 ? .75 : .5), d, lw * .86, fh); };
  cx.save(); cx.translate(0, hipY); cx.rotate(p.lean * RAD); cx.translate(0, -hipY);
  const lean = q => { const x = q[0], y = q[1] - hipY, a = p.lean * RAD; return [x * cs(a) - y * sn(a), x * sn(a) + y * cs(a) + hipY]; };
  if (c.behind) c.behind(cx, p, t, midY, b); cx.restore();
  leg(0); leg(1);
  cx.save(); cx.translate(0, hipY); cx.rotate(p.lean * RAD); cx.translate(0, -hipY);
  const hc = [p.hx + look * 8, midY - b.ry * .8 - c.head.r * .72 + p.hy], prof = clamp((Math.abs(look) - .3) / .3), arms = [p.aL, p.aR], bones = c.arm * .5, armW = c.armW || 38, handR = armW * (c.handR || .56);
  const root = [-1, 1].map(s => [mix(s * b.rx * .74, Math.sign(look) * b.rx * (s === Math.sign(look) ? .16 : .42), prof), midY - b.ry * .42]);
  const sh = root.map((o, i) => { const q = reach(o, arms[i], bones, bones), T = i ? p.hR : p.hL, w = (i ? p.hRk : p.hLk) ?? 1, s = i ? 1 : -1; return T && w > 0 ? bend(o, mix2(q[2], [hc[0] + T[0] * c.head.r, hc[1] + T[1] * c.head.r], w), bones, bones, s) : q; });
  // A raised hand goes round a big head, not across the face
  if (p.clear) for (const i of [0, 1]) { const s = i ? 1 : -1; let a = [...arms[i]]; for (let n = 0; n < 40 && Math.hypot(sh[i][2][0] - hc[0], sh[i][2][1] - hc[1]) < c.head.r * 1.16 && Math.abs(a[0]) > 70; n++) { a = [a[0] - s * 3, a[1] + s * 1.2]; sh[i] = reach(root[i], a, bones, bones); } }
  const grip = sh.map(([, e, w]) => { const d = Math.hypot(w[0] - e[0], w[1] - e[1]) || 1; return [w[0] + (w[0] - e[0]) / d * handR * .95, w[1] + (w[1] - e[1]) / d * handR * .95]; });
  const arm = i => { const q = sh[i]; if (c.wing) return wing(cx, q, c.wing, armW * .9); const how = (i ? p.gR : p.gL) || p.grip || (q[2][1] < root[i][1] + 10 ? "open" : p.hold ? "fist" : "easy"), lifted = q[2][0] - q[1][0], side = q[2][1] < q[1][1] ? -(i ? 1 : -1) : Math.abs(look) > .3 ? Math.sign(look) : (i ? -1 : 1); if (c.sleeve) { limb(cx, q, armW * .94, armW * .7, c.color); const m = mix2(q[0], q[1], .82); limb(cx, [q[0], mix2(q[0], m, .5), m], armW * 1.2, armW * 1.12, c.sleeve); line(cx, [[m[0] - (q[1][1] - q[0][1]) / bones * armW * .54, m[1] + (q[1][0] - q[0][0]) / bones * armW * .54], [m[0] + (q[1][1] - q[0][1]) / bones * armW * .54, m[1] - (q[1][0] - q[0][0]) / bones * armW * .54]], SK.line === 0 ? c.sleeve : SK.ink || tone(c.sleeve, -.42), 5); } else limb(cx, q, armW * 1.14, armW * .78, c.color, { root: .2 }); paw(cx, c, [q[1], q[2]], handR, c.hand || c.color, how, side); };
  const far = look >= .3 ? 0 : look <= -.3 ? 1 : -1; if (far >= 0) arm(far); if (p.armsBehind) { arm(0); arm(1); }
  if (c.torso) c.torso(cx, p, t, midY, b, look); else { ball(cx, 0, midY, b.rx * (1 - Math.abs(look) * .06), b.ry, c.color); if (c.belly) ball(cx, look * b.rx * .28, midY + b.ry * .14, b.rx * .62, b.ry * .7, c.belly, 0, { line: 0 }); }
  if (c.wear) c.wear(cx, p, t, midY, b, look);
  if (p.mid) p.mid(cx, grip, t);
  at(cx, hc[0], hc[1] + c.head.r * .7, p.head, 1, () => { cx.translate(0, -c.head.r * .7); headOf(cx, c, p, face, t, look); });
  if (!p.armsBehind) for (const i of [0, 1]) if (i !== far) arm(i);
  if (p.hold) p.hold(cx, grip, hc, t);
  cx.restore(); if (p.over) p.over(cx, feet.map(q => q[2]), t); cx.restore();
  return { head: lean(hc), hands: sh.map(q => lean(q[2])) };
}
const mix2 = (a, b, k) => [mix(a[0], b[0], k), mix(a[1], b[1], k)];

// ---- the head and what it feels -----------------------------------------------------------------------------------
// eye: how open, look: where the pupils go, brow: [height, slant], mouth: smile -1..1, open 0..1, wide, round
const CALM = { eye: 1, eyeL: null, eyeR: null, px: 0, py: 0, pupil: 1, brow: [0, 0], browR: null, smile: .5, open: 0, wide: 1, round: 0, teeth: 0, tongue: 0, blush: .35, lid: 0 };
function headOf(cx, c, p, face, t, look) {
  const f = { ...CALM, ...face }, h = c.head, r = h.r, dx = look * r * .24, tilt = f.shake ? wave(t, 9, f.shake) : 0;
  cx.save(); cx.translate(tilt, 0); if (c.headBack) c.headBack(cx, p, t, r, look, f); if (c.skull) c.skull(cx, r, look); else ball(cx, 0, 0, r * (h.wide || 1), r, c.color);
  if (c.mask) c.mask(cx, r, dx, look);
  const gap = r * (h.gap || .4) * (1 - Math.abs(look) * .12), ey = r * (h.eyeY ?? -.02), er = r * (h.eye || .23);
  for (const s of [-1, 1]) if (f.blush > 0) { cx.save(); cx.globalAlpha *= Math.min(.75, f.blush); const g = cx.createRadialGradient(dx + s * gap * 1.45, ey + r * .42, 1, dx + s * gap * 1.45, ey + r * .42, r * .22); g.addColorStop(0, "#ff6f7d"); g.addColorStop(.5, "#ff6f7dcc"); g.addColorStop(1, "#ff6f7d00"); cx.fillStyle = g; cx.beginPath(); cx.arc(dx + s * gap * 1.45, ey + r * .42, r * .22, 0, TAU); cx.fill(); cx.restore(); }
  for (const s of [-1, 1]) eye(cx, c, f, dx + s * gap, ey, er, s, t);
  if (c.mouth) c.mouth(cx, f, r, dx, look, t); else lips(cx, f, dx * 1.25, r * (h.mouthY ?? .52), r * (h.mouth || .3));
  if (c.nose) c.nose(cx, r, dx, look, f, t); if (c.headFront) c.headFront(cx, p, t, r, look, f, dx);
  if (f.mark) f.mark(cx, r, t, { gap, ey, er, dx }); cx.restore();
}
function eye(cx, c, f, x, y, r, s, t) {
  const open = (s < 0 ? f.eyeL : f.eyeR) ?? f.eye, ink = SK.ink || "#2a1713", br = s > 0 && f.browR ? f.browR : f.brow, k = clamp(open, 0, 1.35);
  if (f.special === "spiral") { cx.beginPath(); for (let i = 0; i < 46; i++) { const a = i * .36 + t * 5 * s, q = r * i / 46; cx.lineTo(x + cs(a) * q, y + sn(a) * q); } cx.strokeStyle = ink; cx.lineWidth = 6; cx.stroke(); }
  else if (f.special === "heart") heart(cx, x, y, r * (1.02 + wave(t, 2, .1)), "#ff3b62");
  else if (k < .12) { const up = f.arc ?? 1; cx.beginPath(); cx.moveTo(x - r * .9, y + r * .12 * up); cx.quadraticCurveTo(x, y - r * .75 * up, x + r * .9, y + r * .12 * up); cx.strokeStyle = ink; cx.lineWidth = r * .24; cx.lineCap = "round"; cx.stroke(); }
  else {
    const ry = r * 1.12 * k; cx.save(); cx.beginPath(); cx.ellipse(x, y, r, ry, 0, 0, TAU); cx.fillStyle = "#fff"; cx.fill(); cx.save(); cx.clip();
    const pr = r * .72 * f.pupil, ix = x + f.px * r * .42, iy = y + f.py * r * .42; cx.fillStyle = c.eyes || "#5a2d12"; cx.beginPath(); cx.arc(ix, iy, pr, 0, TAU); cx.fill(); cx.fillStyle = "#1a0d0a"; cx.beginPath(); cx.arc(ix, iy, pr * .62, 0, TAU); cx.fill();
    cx.fillStyle = "#fff"; cx.beginPath(); cx.arc(ix - pr * .32, iy - pr * .4, pr * .3, 0, TAU); cx.arc(ix + pr * .36, iy + pr * .34, pr * .14, 0, TAU); cx.fill();
    if (f.lid) { cx.fillStyle = c.lid || tone(c.skin || c.color, -.08); cx.fillRect(x - r * 1.2, y - r * 1.4, r * 2.4, r * 2.7 * f.lid); line(cx, [[x - r, y - r * 1.4 + r * 2.7 * f.lid], [x + r, y - r * 1.4 + r * 2.7 * f.lid]], ink, 6); }
    cx.restore(); cx.beginPath(); cx.ellipse(x, y, r, ry, 0, 0, TAU); cx.strokeStyle = ink; cx.lineWidth = r * .1; cx.stroke(); cx.beginPath(); cx.ellipse(x, y, r, ry, 0, Math.PI * 1.08, Math.PI * 1.92); cx.lineWidth = r * .2; cx.stroke(); if (c.lash) for (const a of [0, 1]) line(cx, [[x + s * r * (.8 + a * .15), y - ry * (.62 - a * .34)], [x + s * r * (1.2 + a * .15), y - ry * (.92 - a * .4)]], ink, r * .13); cx.restore();
  }
  at(cx, x, y - r * (1.5 + br[0] * .55) - (k > 1 ? r * .1 : 0), -s * br[1], 1, () => { cx.beginPath(); cx.moveTo(-r * .62, r * .1); cx.quadraticCurveTo(0, -r * .32, r * .62, r * .1); cx.strokeStyle = c.brow || tone(c.skin || c.color, -.62); cx.lineWidth = r * (c.browW || .2); cx.lineCap = "round"; cx.stroke(); });
}
function lips(cx, f, x, y, w) {
  const ink = SK.ink || "#7a1f24"; w *= f.wide * (1 - f.round * .5); const s = f.smile, o = clamp(f.open), up = -s * w * .34, dn = s * w * .5;
  if (o < .06) { cx.beginPath(); if (f.zig) for (let i = 0; i <= 6; i++) cx.lineTo(x - w * .8 + i * w * .27, y + (i % 2 ? 1 : -1) * w * .12); else { cx.moveTo(x - w, y + up); cx.quadraticCurveTo(x, y + dn * 1.5, x + w, y + up); } cx.strokeStyle = ink; cx.lineWidth = Math.max(5, w * .12); cx.lineCap = cx.lineJoin = "round"; cx.stroke(); }
  else {
    const deep = w * (.25 + o * 1.35); cx.save(); const hole = new Path2D(); if (f.round > .5) hole.ellipse(x, y + deep * .3, w * .8, deep * .75, 0, 0, TAU); else { hole.moveTo(x - w, y + up); hole.quadraticCurveTo(x, y + up + (s > 0 ? w * .16 * s : w * .7 * s), x + w, y + up); hole.bezierCurveTo(x + w * .92, y + deep * .95 + up * .3, x + w * .4, y + deep + dn * .2, x, y + deep + dn * .2); hole.bezierCurveTo(x - w * .4, y + deep + dn * .2, x - w * .92, y + deep * .95 + up * .3, x - w, y + up); }
    cx.fillStyle = "#6d1420"; cx.fill(hole); cx.save(); cx.clip(hole); cx.fillStyle = "#ff7b86"; cx.beginPath(); cx.ellipse(x, y + deep * 1.02, w * .62, deep * .42, 0, 0, TAU); cx.fill(); if (f.teeth) { cx.fillStyle = "#fff"; cx.fillRect(x - w, y - w, w * 2, w + deep * .26 * f.teeth + (s > 0 ? w * .08 : -w * .12)); } cx.restore(); cx.strokeStyle = ink; cx.lineWidth = Math.max(4, w * .1); cx.lineJoin = "round"; cx.stroke(hole); cx.restore();
    if (f.tongue) shape(cx, c => c.roundRect(x - w * .3, y + deep * .6, w * .6, w * .8 * f.tongue, w * .3), "#ff7b86", null, { line: 4 });
  }
}
// A beak opens where lips would
const beak = (cx, f, x, y, w, color, hook = 0) => { const o = clamp(f.open) * w * .8, s = f.smile * w * .12; path(cx, `M${x - w * .5} ${y}Q${x} ${y + o * 1.5 + w * .5} ${x + w * .5} ${y}Z`, tone(color, -.22)); if (o > 4) path(cx, `M${x - w * .34} ${y + 2}Q${x} ${y + o * 1.1 + w * .18} ${x + w * .34} ${y + 2}Z`, "#6d1420", { line: 0 }); path(cx, `M${x - w * .62} ${y + s * -1}Q${x - w * .4} ${y - w * .62} ${x} ${y - w * .62}Q${x + w * .4} ${y - w * .62} ${x + w * .62} ${y - s}Q${x + w * .2} ${y + w * .12} ${x} ${y + w * (.3 + hook)}Q${x - w * .2} ${y + w * .12} ${x - w * .62} ${y - s}Z`, color); };

// ---- speech --------------------------------------------------------------------------------------------------------
// The mouth takes its shape from the letters being said and its size from how loud the voice is at that moment.
const VOWEL = [[/[आाॉऑa]/i, [1, 1, 0]], [/[इईिीएऐेैyei]/i, [.42, 1.18, 0]], [/[उऊुूओऔोौuo]/i, [.55, .72, .9]], [/[मबपभफmbpfv]/i, [0, 1, 0]], [/[क-हa-z]/i, [.5, 1, 0]]];
const sounds = {};
function speech(m, t) {
  const units = sounds[m.text] ||= letters(m.text || "अआ").filter(g => /[\p{L}]/u.test(g)).flatMap(g => { const tail = [...g].reverse(), v = VOWEL.slice(0, 3).find(([re]) => tail.some(ch => re.test(ch))), shut = /[मबपभफmbp]/i.test(g); return [...(shut ? [VOWEL[3][1]] : []), v ? v[1] : VOWEL[4][1]]; });
  const p = clamp((t - m.t) / (m.end - m.t)), i = p * units.length, a = units[Math.min(units.length - 1, Math.floor(i))], b = units[Math.min(units.length - 1, Math.floor(i) + 1)], k = ease(((i % 1) - .5) * 2), v = a.map((x, j) => mix(x, b[j], k));
  const loud = m.loud ? m.loud[Math.min(m.loud.length - 1, Math.floor((t - m.t) * 30))] : .75 + .25 * sn(t * 21); return { open: v[0] * (.25 + .85 * loud) * (loud < .06 ? 0 : 1), wide: v[1], round: v[2] };
}

// ---- one scene -----------------------------------------------------------------------------------------------------
const pick = (kind, name) => { const v = TOON[kind][name]; if (!v) throw Error(`No ${kind} called ${name}. Use ${Object.keys(TOON[kind]).join(", ")}`); return v; };
const last = (rows, t) => { let r = null; for (const m of rows || []) if (t >= m.t - 1e-6) r = m; return r; };
function where(m, t) { let x = m.x ?? 540, turn = m.face ?? 0; for (const a of m.do || []) if (a.to != null && t >= a.t) { const p = clamp((t - a.t) / ((a.end ?? a.t + 1.5) - a.t)); if (p < 1 || a.to !== x) turn = p < 1 ? Math.sign(a.to - x) : turn; x = mix(x, a.to, p); } return [x, turn]; }
function person(cx, m, s, t) {
  const c = pick("cast", m.who), a = last(m.do, t) || { act: "stand", t: s.start }, end = a.end ?? ((m.do || []).find(b => b.t > a.t)?.t ?? s.end), u = t - a.t, p = clamp(u / (end - a.t)), f = last(m.feel, t), said = (m.say || []).find(q => t >= q.t && t < q.end), [x, turn] = where(m, t);
  const doing = a.act === "stand" || t > end && a.end ? null : pick("act", a.act), pose = doing ? doing(u, p, c, m) : { sy: 1 + wave(t, .5, .008), aL: [-22 + wave(t, .5, 2), 12], aR: [22 - wave(t, .5, 2), -12] };
  let face = { ...(f ? pick("face", f.face)(t - f.t, t, c) : pose.feel ? pick("face", pose.feel)(u, t, c) : {}) }; const nod = face.pose || {}; if (said) { const v = speech(said, t); face = { ...face, open: v.open, wide: (face.wide ?? 1) * v.wide * .9, round: v.round, zig: 0 }; if (!doing) { pose.head = (pose.head || 0) + wave(t, 1.1, 3); pose.aR = [44 + wave(t, .8, 16), 50 + wave(t, 1.3, 14)]; } }
  if (!f?.keep && (t + x * .01) % 3.4 < .13 && (face.eye ?? 1) > .4 && !face.special) face.eye = .05, face.arc = -.6;
  const flip = (turn || 0) < 0 ? -1 : 1, look = pose.look ?? (turn ? .62 : m.look ?? 0), all = { ...pose }; for (const [k, v] of Object.entries(nod)) all[k] = typeof v === "number" && !["sx", "sy"].includes(k) ? (all[k] || 0) + v : doing && /^(a[LR]|h[LR]k?|g[LR])$/.test(k) ? all[k] : v;
  const size = (m.size || 1.12) * (c.size || 1), y = (m.y ?? GROUND); cx.save(); cx.translate(x, y);
  if (!all.float) { cx.save(); cx.globalAlpha = .26 * clamp(1 + (all.y || 0) / 500, .3, 1); cx.fillStyle = "#1b1530"; cx.beginPath(); cx.ellipse((all.x || 0) * size * flip, 4, c.body.rx * 1.25 * size * (all.wideShadow || 1), 24 * size, 0, 0, TAU); cx.fill(); cx.restore(); }
  cx.scale(size * flip, size); cx.globalAlpha = m.alpha ?? 1; body(cx, m.who, { ...all, look }, face, t); cx.restore();
}
const NOISE = {};
// Speckle and strokes that sit still under a paint
function noise(name, make) { if (!NOISE[name]) { const g = sheetOf(); make(g); NOISE[name] = g.canvas; } return NOISE[name]; }
STYLES.play = (root, s) => {
  const c = document.createElement("canvas"); c.width = W; c.height = H; c.style.cssText = "position:absolute;left:0;top:0"; root.append(c); const cx = c.getContext("2d"), skin = pick("skin", s.skin || BRIEF.skin || "soft"), make = pick("place", s.place || "village lane");
  SK = skin.paint; const wideW = W + 500, still = sheetOf(wideW, H); still.translate(250, 0); const place = make(still, s) || {}; SK = {}; const set = skin.place ? skin.place(still.canvas) : still.canvas, cast = sheetOf();
  painters.push([+root.id.slice(1), t => {
    SK = skin.paint; cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalAlpha = 1; cx.filter = "none"; cx.clearRect(0, 0, W, H); const cam = { x: 0, y: 0, zoom: 1 }; let from = { ...cam }; for (const m of s.camera || []) { const p = ease((t - m.t) / (m.over || 1)); if (t < m.t) break; for (const k of ["x", "y", "zoom"]) cam[k] = mix(from[k], m[k] ?? from[k], p); from = { ...cam }; }
    const view = g => { g.translate(540, 1100); g.scale(cam.zoom, cam.zoom); g.translate(-540 - cam.x, -1100 - cam.y); }; cx.save(); view(cx); cx.drawImage(set, -250, 0); if (place.live && !skin.live) place.live(cx, t - s.start, t); cx.restore();
    if (place.live && skin.live) { const g = skin.sheet(); g.save(); view(g); place.live(g, t - s.start, t); g.restore(); skin.live(cx, g); }
    cast.setTransform(1, 0, 0, 1, 0, 0); cast.clearRect(0, 0, W, H); cast.save(); view(cast); [...(s.cast || [])].sort((a, b) => (a.y ?? GROUND) - (b.y ?? GROUND)).forEach(m => { cast.save(); person(cast, m, s, t); cast.restore(); }); cast.restore();
    if (skin.cast) skin.cast(cx, cast.canvas, t); else cx.drawImage(cast.canvas, 0, 0); if (place.front) { cx.save(); view(cx); place.front(cx, t - s.start, t); cx.restore(); } if (skin.over) skin.over(cx, t);
    if (s.title) sayTitle(cx, s, t); SK = {};
  }]);
};
function sayTitle(cx, s, t) { const k = back((t - s.start - .05) / .35), rows = [].concat(s.title); if (k <= 0) return; cx.save(); cx.translate(540, 250); cx.scale(k, k); rows.forEach((w, i) => { let size = i ? 62 : 104; cx.font = `800 ${size}px Baloo`; size = Math.min(size, size * 940 / cx.measureText(w).width); cx.font = `800 ${size}px Baloo`; cx.textAlign = "center"; cx.textBaseline = "middle"; cx.lineJoin = "round"; const y = i * 98; cx.strokeStyle = "#3a1c5c"; cx.lineWidth = size * .26; cx.strokeText(w, 0, y); cx.fillStyle = i ? "#fff" : "#ffd23f"; cx.fillText(w, 0, y); }); cx.restore(); }
window.before = async () => { for (const [f, r] of [["devanagari", "U+0900-097F,U+200C-200D,U+25CC"], ["latin", "U+0000-00FF"]]) document.fonts.add(await new FontFace("Baloo", `url("../papercraft/node_modules/@fontsource/baloo-2/files/baloo-2-${f}-800-normal.woff2")`, { weight: "800", unicodeRange: r }).load()); };
