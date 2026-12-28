// Shared vocabulary of the money families. A frame is drawn from its time alone, on one canvas over a real photograph.
"use strict";
const GOLD = "#ffcf33", HOT = "#ff4136", UP = "#2fd27a", ICE = "#58c4ff", INKY = "#0b0d10", CREAM = "#f6efdf", RAD = Math.PI / 180;
const TINT = { gold: GOLD, red: HOT, green: UP, ice: ICE, white: "#ffffff", black: INKY, cream: CREAM, violet: "#a98bff", orange: "#ff8f3a" };
const tint = (n, other = GOLD) => TINT[n] || (/^#/.test(n || "") ? n : other), HUES = [GOLD, ICE, HOT, UP, TINT.violet, TINT.orange, "#ff86c0", "#7de0d3"];
const BITS = {}, PLATES = {};
const ease = p => { p = clamp(p); return p * p * (3 - 2 * p); }, back = p => { p = clamp(p); return Math.max(0, 1 + 2.7 * (p - 1) ** 3 + 1.7 * (p - 1) ** 2); }, fall = p => clamp(p) ** 2;
const since = (t, from, over = .3) => clamp((t - from) / over), mix = (a, b, p) => a + (b - a) * p, commas = (v, d = 0) => v.toLocaleString("en-US", { minimumFractionDigits: d, maximumFractionDigits: d });
window.before = async (brief, pictures) => { for (const [k, a] of Object.entries(pictures)) if (k[0] !== "_") { const i = new Image(); i.src = a.url; await i.decode(); BITS[k] = await createImageBitmap(i); } };
const bit = n => { if (!BITS[n]) throw Error("No such picture in the brief: " + n); return BITS[n]; };
const sheetOf = (w, h) => { const c = document.createElement("canvas"); c.width = w; c.height = h; return c.getContext("2d"); };
// The photograph behind a scene, filled to the frame once and kept
function plate(name, { dim = .5, blur = 0, grey = .35, x = .5, y = .5, wash } = {}) {
  const key = [name, dim, blur, grey, x, y, wash].join(); if (PLATES[key]) return PLATES[key]; const i = bit(name), w = 1200, h = 2134, g = sheetOf(w, h), k = Math.max(w / i.width, h / i.height); g.filter = `blur(${blur}px) grayscale(${grey}) brightness(${dim}) contrast(1.08)`; g.imageSmoothingQuality = "high"; g.drawImage(i, (w - i.width * k) * x, (h - i.height * k) * y, i.width * k, i.height * k); g.filter = "none"; if (wash) { g.fillStyle = wash; g.fillRect(0, 0, w, h); } return PLATES[key] = g.canvas;
}
function text(cx, words, x, y, size, { color = "#fff", font = "Anton", align = "center", alpha = 1, edge = "#000c", thick, wide, turn = 0 } = {}) {
  if (alpha <= 0) return size; words = String(words); if (wide) size = Math.min(size, 100 * wide / Math.max(1, measure(words, font, 100))); cx.save(); cx.globalAlpha *= alpha; cx.translate(x, y); cx.rotate(turn); cx.font = `${size}px ${font}`; cx.textAlign = align; cx.textBaseline = "middle"; cx.lineJoin = "round"; if (edge) { cx.strokeStyle = edge; cx.lineWidth = thick ?? size * .14; cx.strokeText(words, 0, 0); } cx.fillStyle = color; cx.fillText(words, 0, 0); cx.restore(); return size;
}
const slab = (cx, x, y, w, h, r, color) => { cx.fillStyle = color; cx.beginPath(); cx.roundRect(x, y, w, h, r); cx.fill(); };
const line = (cx, pts, color, width, dash) => { cx.beginPath(); pts.forEach(p => cx.lineTo(...p)); cx.strokeStyle = color; cx.lineWidth = width; cx.lineCap = "round"; cx.lineJoin = "round"; cx.setLineDash(dash || []); cx.stroke(); cx.setLineDash([]); };
const shadow = (cx, blur, y = blur * .4, color = "#000b") => { cx.shadowColor = color; cx.shadowBlur = blur; cx.shadowOffsetY = y; }, plain = cx => { cx.shadowColor = "transparent"; cx.shadowBlur = cx.shadowOffsetY = cx.shadowOffsetX = 0; };
// A picture inside a box, cropped like a window
function crop(cx, name, x, y, w, h, { zoom = 1, cx: ax = .5, cy: ay = .5, r = 0, filter } = {}) { const i = typeof name === "string" ? bit(name) : name, k = Math.max(w / i.width, h / i.height) * zoom, sw = w / k, sh = h / k; cx.save(); if (r) { cx.beginPath(); cx.roundRect(x, y, w, h, r); cx.clip(); } if (filter) cx.filter = filter; cx.drawImage(i, (i.width - sw) * ax, (i.height - sh) * ay, sw, sh, x, y, w, h); cx.restore(); }
// A cut-out standing on y, centred on x
function stand(cx, name, x, y, w, { filter, flip, lift = 0 } = {}) { const i = bit(name), h = w * i.height / i.width; cx.save(); cx.translate(x, y); if (flip) cx.scale(-1, 1); if (filter) cx.filter = filter; if (lift) shadow(cx, lift); cx.drawImage(i, -w / 2, -h, w, h); cx.restore(); return h; }
function bars3(cx, x, y, w, h, d, color) { cx.fillStyle = color; cx.fillRect(x, y - h, w, h); cx.fillStyle = "#ffffff50"; cx.beginPath(); cx.moveTo(x, y - h); cx.lineTo(x + d, y - h - d * .6); cx.lineTo(x + w + d, y - h - d * .6); cx.lineTo(x + w, y - h); cx.fill(); cx.save(); cx.beginPath(); cx.moveTo(x + w, y); cx.lineTo(x + w, y - h); cx.lineTo(x + w + d, y - h - d * .6); cx.lineTo(x + w + d, y - d * .6); cx.closePath(); cx.fillStyle = color; cx.fill(); cx.fillStyle = "#0007"; cx.fill(); cx.restore(); }
function coin(cx, x, y, r, flat = .32) { const e = r * .26; cx.fillStyle = "#a9741a"; cx.beginPath(); cx.ellipse(x, y + e, r, r * flat, 0, 0, 7); cx.fill(); cx.fillRect(x - r, y, 2 * r, e); cx.fillStyle = "#c98f24"; for (let i = -9; i < 10; i++) cx.fillRect(x + r * Math.sin(i / 9 * 1.5) - 1.5, y + r * flat * Math.cos(i / 9 * 1.5) * .9, 3, e); const g = cx.createLinearGradient(x - r, y, x + r, y); g.addColorStop(0, "#ffdf7a"); g.addColorStop(.5, "#ffc531"); g.addColorStop(1, "#e09d1c"); cx.fillStyle = g; cx.beginPath(); cx.ellipse(x, y, r, r * flat, 0, 0, 7); cx.fill(); cx.strokeStyle = "#b67f18"; cx.lineWidth = Math.max(1.5, r * .05); cx.beginPath(); cx.ellipse(x, y, r * .76, r * flat * .76, 0, 0, 7); cx.stroke(); }
const hand2 = (cx, x, y, k = 1) => { cx.save(); cx.translate(x, y); cx.scale(k, k); cx.fillStyle = "#fff"; cx.strokeStyle = "#111"; cx.lineWidth = 5; cx.beginPath(); cx.moveTo(0, 0); cx.lineTo(0, 62); cx.lineTo(15, 48); cx.lineTo(26, 74); cx.lineTo(38, 68); cx.lineTo(27, 43); cx.lineTo(46, 42); cx.closePath(); cx.stroke(); cx.fill(); cx.restore(); };

// One scene: photograph, drawing, then words. o.back false leaves the frame to the drawing.
function scene(root, s, draw, o = {}) {
  const c = document.createElement("canvas"); c.width = W; c.height = H; c.style.cssText = "position:absolute;left:0;top:0"; root.append(c); const cx = c.getContext("2d"); cx.imageSmoothingQuality = "high";
  const photo = o.back !== false && s.photo && plate(s.photo, { dim: s.dim ?? o.dim ?? .5, blur: s.blur ?? o.blur ?? 0, grey: s.grey ?? o.grey ?? .35, x: s.photoX ?? .5, y: s.photoY ?? .5, wash: o.wash });
  painters.push([+root.id.slice(1), t => { const p = (t - s.start) / (s.end - s.start); cx.setTransform(1, 0, 0, 1, 0, 0); cx.globalAlpha = 1; cx.clearRect(0, 0, W, H); if (photo) { const z = 1.02 + .06 * clamp(p, -.2, 1.2), w = W * z, h = H * z; cx.drawImage(photo, (W - w) / 2, (H - h) / 2, w, h); } cx.save(); draw(cx, t, clamp(p)); cx.restore(); if (s.title && !o.ownTitle) heading(cx, s, t); if (s.source) text(cx, s.source, 540, 1868, 30, { font: "Oswald", color: "#ffffffc8", wide: 980, thick: 5 }); }]);
  (s.words || []).forEach(w => say(root, w)); return cx;
}
const heading = (cx, s, t) => { const k = since(t, s.start + .05, .3); cx.save(); cx.translate(0, 26 * (1 - ease(k))); text(cx, s.title, 60, 264, 112, { align: "left", alpha: k, wide: 960 }); if (s.sub) text(cx, s.sub, 62, 364, 54, { align: "left", alpha: k, color: tint(s.accent), font: "Oswald", wide: 950 }); cx.restore(); };
const BOX = { plain: ["", "#ffffff"], gold: [GOLD, "#12100a"], red: [HOT, "#ffffff"], green: [UP, "#06170d"], dark: ["#0b0d10e8", "#ffffff"] };
function say(root, w) {
  const words = w.count ? (w.prefix || "") + commas(w.count[1]) + (w.suffix || "") : w.text, [bg, color] = BOX[w.tone || "plain"], size = Math.min(w.size || 128, Math.floor(100 * 880 / (measure(words, "Anton", 100) + 2 * words.length))), e = el("o", root), b = el("box", e, `font-size:${size}px;color:${color};padding:${bg ? `${size * .16}px ${size * .24}px` : 0};background:${bg || "none"};${bg ? "box-shadow:0 14px 34px #0008" : "text-shadow:0 4px 10px #000c,0 0 50px #000c"}`);
  b.textContent = words; gsap.set(e, { x: w.x || 540, y: w.y || 1640, xPercent: -50, yPercent: -50 }); show(e, w.t); tl.fromTo(b, { clipPath: "inset(-30% 100% -30% -5%)", y: 26 }, { clipPath: "inset(-30% -5% -30% -5%)", y: 0, duration: .26, ease: "power3.out", immediateRender: false }, w.t); if (w.out) tl.set(e, { autoAlpha: 0 }, w.out);
}
window.caseTag = (root, words) => { const e = el("box", root, `position:absolute;left:54px;top:78px;z-index:99;font:38px Oswald;color:#fff;background:#0b0d10e6;padding:14px 24px 14px 20px;border-left:12px solid ${GOLD}`); e.textContent = words; };
