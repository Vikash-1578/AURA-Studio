// Twelve case-file shots. Photographs are black and white; amber marks what matters, red is danger.
"use strict";
const AMBER = "#e8a33d", RED = "#c8312b", PAPERINK = "#1b1917";
const still = (p, n, o = {}) => pic(p, n, { cls: "", still: true, ...o });
const camera = (root, s, z = .07, y = 0) => { const c = el("cam", root); tl.fromTo(c, { scale: 1, y: 0 }, { scale: 1 + z, y, duration: s.b - s.a, ease: "none", immediateRender: false }, s.a); return c; };
const full = (parent, name, o = {}) => { const a = art(name), w = Math.max(W * 1.1, H * 1.1 * a.w / a.h); return still(parent, name, { w, ...o }); };
const ground = (cam, s, dim = .5) => { const g = full(cam, s.ground); g.K.style.filter = `brightness(${dim})`; return g; };
const sheet = (parent, name, x, y, w, h, r = 0) => { const e = el("o", parent), k = el("sheet", e, `position:relative;width:${w}px;height:${h}px;background-image:url("${art(name).url}")`); gsap.set(e, { x, y, xPercent: -50, yPercent: -50, rotation: r }); Object.assign(e, { K: k, X: x, Y: y, R: r }); return e; };
const framed = (parent, name, x, y, w, h, css = "") => el("", parent, `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:#222 url("${art(name).url}") center/cover;${css}`);

// Words: amber box, red box, or plain white. They wipe on like a marker and never leave the frame.
const LOOKS = { amber: [AMBER, "#141210"], red: [RED, "#fbf4e6"], black: ["#0c0c0d", "#f4efe2"], plain: ["", "#f7f3e8"] };
function say(root, w) {
  const text = w.count ? (w.prefix || "") + w.count[1].toLocaleString("en-US") : w.text, [bg, color] = LOOKS[w.tone || "amber"];
  const size = Math.min(w.size || 140, Math.floor(100 * 880 / (measure(text, "Anton", 100) + 2 * text.length)));
  const e = el("o", root), b = el("box", e, `font-size:${size}px;color:${color};padding:${bg ? `${size * .16}px ${size * .24}px` : 0};background:${bg || "none"};${bg ? "box-shadow:0 14px 34px #000a" : "text-shadow:0 5px 26px #000,0 0 60px #000c"}`);
  b.textContent = text; gsap.set(e, { x: w.x || 540, y: w.y || 1500, xPercent: -50, yPercent: -50, rotation: w.r || 0 }); show(e, w.t);
  tl.fromTo(b, { clipPath: "inset(-30% 100% -30% -5%)", scale: 1.12 }, { clipPath: "inset(-30% -5% -30% -5%)", scale: 1, duration: .24, ease: "power3.out", immediateRender: false }, w.t);
  if (w.count) { const o = { v: w.count[0] }, put = () => b.textContent = (w.prefix || "") + Math.round(o.v).toLocaleString("en-US"); b.style.minWidth = Math.ceil(measure(text, "Anton", size) + 2 * text.length + (bg ? size * .48 : 0)) + "px"; put(); tl.to(o, { v: w.count[1], duration: w.over || .9, ease: "power2.out", onUpdate: put }, w.t + .05); }
  if (w.out) tl.set(e, { autoAlpha: 0 }, w.out);
}
const says = (root, s) => (s.words || []).forEach(w => say(root, w));
window.caseTag = (root, text) => { const e = el("box", root, `position:absolute;left:54px;top:78px;z-index:99;font:38px Oswald;color:#f4efe2;background:#0c0c0de6;padding:14px 24px 14px 20px;border-left:12px solid ${AMBER}`); e.textContent = text; };

// Typewriter. mark is the phrase the amber pen runs over.
function typed(parent, m, x, y, size, color = PAPERINK) {
  size = Math.min(size, Math.floor(100 * ((parent.offsetWidth || 960) - x - 60) / measure(m.text, "Elite", 100)));
  const e = el("", parent, `position:absolute;left:${x}px;top:${y}px;font:${size}px/1.1 Elite;color:${color};white-space:pre`), at = m.mark ? m.text.indexOf(m.mark) : -1;
  if (m.mark && at < 0) throw Error("The marked words are not in the line: " + m.text);
  if (at >= 0) {
    const pen = el("", e, `position:absolute;left:${measure(m.text.slice(0, at), "Elite", size) - 8}px;top:-4%;height:100%;width:${measure(m.mark, "Elite", size) + 16}px;background:${m.tone === "red" ? "#c8312bcc" : "#eda52fd9"};transform-origin:0 50%;transform:rotate(-.6deg)`);
    tl.fromTo(pen, { scaleX: 0 }, { scaleX: 1, duration: .32, ease: "power1.inOut" }, m.at || m.t + .6);
  }
  letters(m.text).forEach((c, i) => { const k = el("", e, `display:inline-block;position:relative;top:${(R(i + y) - .5) * 3}px`); k.textContent = c === " " ? "\u00a0" : c; hide(k); tl.set(k, { autoAlpha: 1 }, m.t + i * (m.step || .03)); });
  return e;
}

STYLES.projector = (root, s) => {
  s.items.forEach((m, i) => {
    const g = el("fill", root), glow = full(g, m.photo, { w: 2300 }), next = s.items[i + 1];
    glow.K.style.filter = "blur(46px) brightness(.34)"; show(g, i ? m.t : 0); if (next) tl.set(g, { autoAlpha: 0 }, next.t);
    const f = el("o", g), k = el("", f, `position:relative;width:930px;height:1240px;border-radius:26px;overflow:hidden;background:#000;box-shadow:0 0 130px #fff3,0 0 0 3px #fff2`);
    const a = art(m.photo), w = Math.max(930, 1240 * a.w / a.h) * (m.zoom || 1), p = still(k, m.photo, { x: 465, y: m.y || 620, w });
    gsap.set(f, { x: 540, y: 850, xPercent: -50, yPercent: -50, rotation: i % 2 ? .7 : -.7 });
    tl.fromTo(p, { scale: 1 }, { scale: 1.12, duration: (next ? next.t : s.b) - m.t, ease: "none", immediateRender: false }, m.t);
    tl.fromTo(f, { y: 850 - 1500 }, { y: 850, duration: .2, ease: "power4.out", immediateRender: false }, m.t);
    tl.fromTo(k, { filter: "blur(16px) brightness(1.9)" }, { filter: "blur(0px) brightness(1)", duration: .34, ease: "power2.out", immediateRender: false }, m.t);
  });
  el("fill", root, "background:linear-gradient(200deg,#ffffff1f,transparent 42%);mix-blend-mode:screen");
  for (let i = 0; i < 26; i++) { const d = el("o", root, `width:${4 + R(i) * 7}px;aspect-ratio:1;border-radius:9px;background:#fff;opacity:${.12 + R(i + 9) * .3};filter:blur(1px)`); tl.fromTo(d, { x: R(i + 30) * W, y: R(i + 60) * H }, { x: R(i + 30) * W + 90, y: R(i + 60) * H - 130, duration: s.b - s.a, ease: "none", immediateRender: false }, s.a); }
  says(root, s);
};

STYLES.report = (root, s) => {
  const c = camera(root, s, .09, -40); ground(c, s, .42);
  const p = sheet(c, s.sheet, 540, 940, 960, 1560, -1.6), k = p.K;
  framed(k, s.print, 60, 90, 840, 780, "border:16px solid #f3efe4;box-shadow:0 10px 26px #0008;transform:rotate(1.4deg)"); el("clip", k, "left:170px;top:36px");
  s.lines.forEach((m, i) => typed(k, m, 60, 960 + i * (520 / s.lines.length), m.size || 62));
  tl.fromTo(p, { y: 1100, rotation: -5 }, { y: 940, rotation: -1.6, duration: .45, ease: "power3.out", immediateRender: false }, s.a);
  says(root, s);
};

STYLES.lineup = (root, s) => {
  const c = camera(root, s, .06); const wall = full(c, s.photo); wall.K.style.filter = "brightness(1.15) contrast(.55) blur(7px)";
  const rows = ["6'6\"", "6'4\"", "6'2\"", "6'0\"", "5'10\"", "5'8\"", "5'6\"", "5'4\""], [hi, lo] = s.band || ["6'0\"", "5'10\""];
  const Y = i => 260 + i * 150;
  if (s.bandAt) { const y0 = Y(rows.indexOf(hi)), y1 = Y(rows.indexOf(lo)); const b = el("", c, `position:absolute;left:0;top:${y0}px;width:1080px;height:${y1 - y0}px;background:#eda52fd0;transform-origin:0 50%`); tl.fromTo(b, { scaleX: 0 }, { scaleX: 1, duration: .35, ease: "power2.inOut" }, s.bandAt); }
  rows.forEach((r, i) => { el("", c, `position:absolute;left:0;top:${Y(i) - 3}px;width:1080px;height:6px;background:#111b`); [40, 890].forEach(x => el("", c, `position:absolute;left:${x}px;top:${Y(i) - 74}px;font:64px Oswald;color:#141414`).textContent = r); });
  const m = pic(c, s.print, { x: 540, y: 1310, w: 800, still: true }); gsap.set(m, { y: 1290 }); m.K.style.filter = "contrast(1.5) brightness(.82)";
  tl.fromTo(m, { x: 1500 }, { x: 540, duration: .42, ease: "power3.out", immediateRender: false }, s.a + .1);
  if (s.board) { const b = el("o", c), k = el("", b, `width:800px;padding:34px 0 26px;background:#121213;border:7px solid #d9d5ca;text-align:center;font:${Math.min(92, Math.floor(100 * 740 / Math.max(...s.board.text.split("\n").map(q => measure(q, "Oswald", 100)))))}px/1.15 Oswald;color:#f3efe4;box-shadow:0 20px 44px #000b`); s.board.text.split("\n").forEach(l => el("", k).textContent = l); gsap.set(b, { x: 540, y: 1620, xPercent: -50, yPercent: -50, rotation: -1 }); show(b, s.board.t); tl.fromTo(b, { y: 2150 }, { y: 1620, duration: .34, ease: "back.out(1.2)", immediateRender: false }, s.board.t); }
  says(root, s);
};

STYLES.pages = (root, s) => {
  const c = camera(root, s, .05); ground(c, s, .4); const book = el("fill", c, "perspective:2600px");
  sheet(book, s.sheet, 556, 916, 960, 1500, 2.2);
  [...s.items].reverse().forEach((m, j) => {
    const i = s.items.length - 1 - j, p = sheet(book, s.sheet, 540, 900, 960, 1500, i % 2 ? 1 : -1), next = s.items[i + 1];
    framed(p.K, m.photo, 50, 60, 860, 1120, `background-position:${m.at || "center"}`);
    if (m.text) typed(p.K, { text: m.text, t: m.t + .1, step: .022, mark: m.mark, at: m.t + .55, tone: m.tone }, 60, 1270, m.size || 112);
    p.style.transformOrigin = "50% 0%"; const z = p.K; z.style.transformOrigin = "50% 0%"; z.style.backfaceVisibility = "hidden";
    if (next) { tl.fromTo(z, { rotationX: 0, transformPerspective: 2400, filter: "brightness(1)" }, { rotationX: 100, filter: "brightness(.45)", duration: .34, ease: "power2.in", immediateRender: false }, next.t - .2); tl.set(p, { autoAlpha: 0 }, next.t + .14); }
  });
  for (let i = 0; i < 5; i++) el("", book, `position:absolute;left:${260 + i * 140}px;top:128px;width:26px;height:56px;border-radius:13px;background:linear-gradient(90deg,#666,#ddd,#555);box-shadow:0 4px 6px #0009`);
  says(root, s);
};

STYLES.contact = (root, s) => {
  const strip = el("o", root, "transform-origin:0 0"), step = 960; full(root, s.items[0].photo, { w: 2300 }).K.style.filter = "blur(40px) brightness(.2)"; root.append(strip);
  const n = s.items.length; el("", strip, `position:absolute;left:0;top:-1400px;width:1080px;height:${n * step + 2800}px;background:#090909ee`);
  for (let i = -14; i < n * 9 + 14; i++) [22, 1002].forEach(x => el("", strip, `position:absolute;left:${x}px;top:${i * 107}px;width:56px;height:62px;border-radius:12px;background:#d8d4c8`));
  s.items.forEach((m, i) => { framed(strip, m.photo, 110, i * step + 30, 860, 860, `background-position:${m.at || "center"}`); el("", strip, `position:absolute;left:116px;top:${i * step + 898}px;font:40px Oswald;color:${AMBER}`).textContent = `${21 + i}      \u25b8 ${21 + i}A`; });
  const go = i => ({ y: 960 - (i * step + 460) }); gsap.set(strip, { ...go(s.path[0].frame), scale: 1 });
  s.path.forEach((m, i) => { const last = s.path[i - 1], z = m.zoom || 1, a = go(m.frame); if (last) tl.to(strip, { y: 960 - (m.frame * step + 460) * z, x: 540 - 540 * z, scale: z, duration: .42, ease: "power3.inOut" }, m.t); else tl.set(strip, a, 0); });
  if (s.ring) { const y = s.ring.frame * step + 460; ink(strip, ringPath(540 + (s.ring.x || 0), y + (s.ring.y || 0), s.ring.rx || 330, s.ring.ry || 330), s.ring.t, { color: RED, width: 17, over: .4 }); }
  says(root, s);
};

STYLES.flash = (root, s) => {
  s.items.forEach((m, i) => {
    const g = el("fill", root), next = s.items[i + 1], end = next ? next.t : s.b; show(g, i ? m.t : 0); if (next) tl.set(g, { autoAlpha: 0 }, next.t);
    const b = full(g, m.back || m.photo, {}); b.K.style.filter = "brightness(.5)"; let p = b;
    if (m.back) { p = still(g, m.photo, { x: m.x || 540, y: m.y || 900, w: m.w || 900, r: m.r || 0 }); p.K.style.filter = "drop-shadow(0 30px 40px #000)"; }
    tl.fromTo(p, { scale: 1 }, { scale: 1.14, duration: end - m.t, ease: "none", immediateRender: false }, m.t);
    if (m.back && m.dy) tl.fromTo(p, { y: p.Y - m.dy }, { y: p.Y + m.dy, duration: end - m.t, ease: "none", immediateRender: false }, m.t);
    // Two pops, then the bulb dies down but the picture stays readable
    tl.fromTo(g, { filter: "brightness(6)" }, { filter: "brightness(.55)", duration: .16, ease: "power2.out", immediateRender: false }, m.t);
    tl.fromTo(g, { filter: "brightness(3.4)" }, { filter: "brightness(.92)", duration: .6, ease: "power2.out", immediateRender: false }, m.t + .18);
  });
  says(root, s);
};

STYLES.torch = (root, s) => {
  const c = camera(root, s, .08); full(c, s.photo).K.style.filter = "brightness(.16)";
  const lit = el("fill", c), p = full(lit, s.photo); p.K.style.filter = "brightness(1.35) contrast(1.1)";
  const o = { x: s.path[0].x, y: s.path[0].y, r: s.path[0].r || 380 }, put = () => { lit.style.maskImage = `radial-gradient(circle at ${o.x}px ${o.y}px,#000 ${o.r * .55}px,#0008 ${o.r * .85}px,transparent ${o.r * 1.25}px)`; }; put();
  s.path.forEach((m, i) => { if (i) tl.to(o, { x: m.x, y: m.y, r: m.r || 380, duration: m.over || .7, ease: "sine.inOut", onUpdate: put }, m.t); });
  (s.marks || []).forEach(m => { const d = 90; [[-d, -d, d, d], [d, -d, -d, d]].forEach(([a, b, e, f], j) => ink(c, linePath(m.x + a, m.y + b, m.x + e, m.y + f, j), m.t + j * .14, { color: RED, width: 20, over: .14 })); });
  says(root, s);
};

STYLES.redact = (root, s) => {
  const c = camera(root, s, .1); full(c, s.photo).K.style.filter = "brightness(.72)"; el("fill dark", c);
  const top = s.top || 700; s.lines.forEach((m, i) => {
    const size = Math.min(m.size || 104, Math.floor(100 * 850 / measure(m.text, "Elite", 100))), w = measure(m.text, "Elite", size) + 70, h = 150, y = top + i * 184;
    const e = el("", root, `position:absolute;left:70px;top:${y}px;width:${w}px;height:${h}px;background:${m.tone === "amber" ? AMBER : "#ece6d8"};color:${PAPERINK};font:${size}px/${h + 14}px Elite;padding-left:35px;white-space:pre;box-shadow:0 14px 30px #000a;overflow:hidden`); e.textContent = m.text;
    const bar = el("", e, `position:absolute;left:0;top:0;width:100%;height:100%;background:#09090a;transform-origin:100% 50%`); tl.fromTo(bar, { scaleX: 1 }, { scaleX: 0, duration: m.over || .3, ease: "power3.inOut" }, m.t);
    tl.fromTo(e, { x: -1100 }, { x: 0, duration: .3, ease: "power3.out", immediateRender: false }, s.a + .12 + i * .07);
  });
  says(root, s);
};

STYLES.bag = (root, s) => {
  const c = camera(root, s, .08); ground(c, s, .55); const b = el("o", c), k = el("", b, "position:relative;width:860px;height:1330px;border-radius:22px;background:linear-gradient(115deg,#ffffff3d,#ffffff14 30%,#ffffff30 52%,#ffffff12 70%,#ffffff2e);box-shadow:0 40px 80px #000c,inset 0 0 0 4px #ffffff66,inset 0 0 90px #ffffff33");
  gsap.set(b, { x: 540, y: 930, xPercent: -50, yPercent: -50 });
  const head = el("", k, `position:absolute;left:0;top:0;width:100%;height:210px;border-radius:22px 22px 0 0;background:${RED};color:#fbf4e6;font:128px/206px Anton;letter-spacing:14px;text-align:center`); head.textContent = s.head || "EVIDENCE";
  const n = still(k, s.print, { x: 430, y: 760, w: s.width || 440, r: s.turn || 9 }); n.K.style.filter = "brightness(.72) contrast(1.25) drop-shadow(0 16px 18px #0009)";
  if (s.second) { const q = still(k, s.second, { x: 250, y: 800, w: (s.width || 440) * .8, r: -14 }); q.K.style.filter = "brightness(.55) contrast(1.25)"; k.insertBefore(q, n); gsap.set(n, { x: 560 }); }
  for (let i = 0; i < 5; i++) el("", k, `position:absolute;left:${60 + i * 165}px;top:${250 + R(i) * 200}px;width:${26 + R(i + 2) * 40}px;height:${420 + R(i + 4) * 480}px;background:linear-gradient(90deg,transparent,#ffffff70,transparent);transform:rotate(${(R(i + 6) - .5) * 26}deg);filter:blur(5px)`);
  tl.fromTo(b, { y: -900, rotation: 13 }, { y: 930, rotation: -2.5, duration: .5, ease: "back.out(1.1)", immediateRender: false }, s.a + .05); tl.to(b, { rotation: 1.2, duration: s.b - s.a - .6, ease: "sine.inOut" }, s.a + .56);
  says(root, s);
};

STYLES.loupe = (root, s) => {
  const a = art(s.photo), w = s.width || Math.max(W, H * a.w / a.h) * 1.04, h = w * a.h / a.w, c = el("fill", root), base = still(c, s.photo, { w }); base.K.style.filter = "brightness(.62)";
  const D = s.size || 780, z = s.zoom || 2.1, g = el("o", c, `width:${D}px;height:${D}px;border-radius:50%;overflow:hidden;border:20px solid #161617;box-shadow:0 0 0 5px #c9c5ba,0 40px 70px #000d,inset 0 0 60px #000`), i = el("", g, `position:absolute;left:0;top:0;width:${w * z}px;height:${h * z}px;background:url("${a.url}") 0 0/100% 100%`);
  if (s.box) { const [x, y, bw, bh] = s.box; const m = el("", i, `position:absolute;left:${x * 100}%;top:${y * 100}%;width:${bw * 100}%;height:${bh * 100}%;background:#eda52f;mix-blend-mode:multiply;transform-origin:50% 0`); tl.fromTo(m, { scaleY: 0 }, { scaleY: 1, duration: .4, ease: "power1.inOut" }, s.boxAt || s.start + .6); }
  el("", g, "position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 30% 22%,#ffffff55,transparent 34%)");
  // path is in fractions of the photograph, so it points at the detail whatever its size
  const o = { u: s.path[0].x, v: s.path[0].y }, put = () => { const px = 540 - w / 2 + o.u * w, py = 960 - h / 2 + o.v * h; gsap.set(g, { x: clamp(px, D * .42, W - D * .42) - D / 2, y: clamp(py, D * .5, H - D * .5) - D / 2 }); i.style.transform = `translate(${D / 2 - 20 - o.u * w * z}px,${D / 2 - 20 - o.v * h * z}px)`; }; put();
  s.path.forEach((m, j) => { if (j) tl.to(o, { u: m.x, v: m.y, duration: m.over || .6, ease: "power2.inOut", onUpdate: put }, m.t); });
  says(root, s);
};

// A drawn whorl, not anybody's print
function whorl(parent, x, y, k = 1) {
  const v = document.createElementNS(NS, "svg"); v.setAttribute("width", 1); v.setAttribute("height", 1); v.style.cssText = `left:${x}px;top:${y}px`; parent.append(v); const all = [];
  for (let r = 1; r < 17; r++) { let d = ""; for (let i = 0; i <= 60; i++) { const a = i / 60 * 6.2832, q = r * 9 * k * (1 + .07 * Math.sin(3 * a + r * .35) + .05 * Math.sin(5 * a - r)); d += (i ? "L" : "M") + (Math.cos(a) * q * .8).toFixed(1) + " " + (Math.sin(a) * q * 1.12 + r * 1.5 * k).toFixed(1); } const p = document.createElementNS(NS, "path"); p.setAttribute("d", d); p.setAttribute("fill", "none"); p.setAttribute("stroke", "#1b1917"); p.setAttribute("stroke-width", 4.6 * k); p.setAttribute("stroke-dasharray", `${60 + R(r) * 160} ${5 + R(r + 7) * 9}`); p.setAttribute("opacity", .5 + R(r + 3) * .4); v.append(p); all.push(p); }
  return all;
}
STYLES.prints = (root, s) => {
  const c = camera(root, s, .08, -30); ground(c, s, .42); const p = sheet(c, s.sheet, 540, 930, 980, 1500, 1.2), k = p.K;
  framed(k, s.print, 60, 70, 420, 560, "border:12px solid #f6f2e8;box-shadow:0 8px 20px #0007");
  for (let i = 0; i < 2; i++) { const b = el("", k, `position:absolute;left:${530 + i * 205}px;top:70px;width:190px;height:560px;border:4px solid #1b1917;overflow:hidden`); [150, 420].forEach((y, j) => { const t = (s.inkAt || s.start + .2) + (i * 2 + j) * .1; whorl(b, 92, y, .74 + R(i + j) * .1).forEach((q, n) => { gsap.set(q, { visibility: "hidden" }); tl.set(q, { visibility: "visible" }, t + n * .008); }); }); }
  s.lines.forEach((m, i) => { const y = 720 + i * (720 / s.lines.length); el("", k, `position:absolute;left:60px;top:${y}px;font:44px Oswald;color:#1b1917aa;letter-spacing:3px`).textContent = m.name; typed(k, m, 60, y + 72, m.size || 100, m.tone === "red" ? "#a81f1b" : PAPERINK); el("", k, `position:absolute;left:60px;top:${y + 196}px;width:860px;height:4px;background:#1b1917`); });
  tl.fromTo(p, { x: 1500, rotation: 14 }, { x: 540, rotation: 1.2, duration: .42, ease: "power3.out", immediateRender: false }, s.a + .1);
  says(root, s);
};

STYLES.stamp = (root, s) => {
  const c = camera(root, s, .06), shake = el("fill", c); ground(shake, s, .42);
  el("", shake, "position:absolute;left:90px;top:250px;width:430px;height:150px;background:#9c7f4e;border-radius:26px 26px 0 0;box-shadow:0 -6px 20px #0006"); const f = el("sheet", shake, "left:60px;top:330px;width:960px;height:1270px;background:linear-gradient(160deg,#b99a62,#a08250)");
  if (s.tab) el("", shake, "position:absolute;left:130px;top:268px;font:52px Elite;color:#231c10").textContent = s.tab;
  const h = el("sheet", f, `left:60px;top:70px;width:840px;height:1130px;background-image:url("${art(s.sheet).url}");transform:rotate(-1.2deg);box-shadow:0 8px 24px #0007`);
  framed(h, s.print, 45, 45, 750, 760, "background-position:50% 20%"); (s.lines || []).forEach((m, i) => typed(h, m, 50, 860 + i * 100, m.size || 62));
  const e = el("o", shake), b = el("box", e, `font-size:${Math.min(210, Math.floor(100 * 830 / measure(s.stamp.text, "Anton", 100)))}px;color:${RED};border:18px solid ${RED};border-radius:16px;padding:22px 34px 26px;background:#ece6d8a8`); b.textContent = s.stamp.text;
  gsap.set(e, { x: 540, y: s.stamp.y || 1010, xPercent: -50, yPercent: -50, rotation: -11 }); e.R = -11; show(e, s.stamp.t);
  tl.fromTo(e, { scale: 2.8, opacity: .2 }, { scale: 1, opacity: 1, duration: .13, ease: "power3.in", immediateRender: false }, s.stamp.t);
  [[14, -20], [-12, 13], [7, -7], [0, 0]].forEach(([x, y], i) => tl.to(shake, { x, y, duration: .05, ease: "none" }, s.stamp.t + .12 + i * .05));
  says(root, s);
};
