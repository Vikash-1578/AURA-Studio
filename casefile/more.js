// Eight more case-file shots. Same colours and helpers as shots.js.
"use strict";
const sweep = (e, t, d = .4) => tl.fromTo(e, { clipPath: "inset(-20% 102% -20% -4%)" }, { clipPath: "inset(-20% -4% -20% -4%)", duration: d, ease: "none" }, t);
const run = (from, to, a, b, draw) => { const o = { v: from }; draw(from); tl.fromTo(o, { v: from }, { v: to, duration: b - a, ease: "none", immediateRender: false, onUpdate: () => draw(o.v) }, a); };
const two = n => String(Math.floor(n)).padStart(2, "0");
const svgIn = (parent, w, h, inner, css = "") => { const v = document.createElementNS(NS, "svg"); v.setAttribute("width", w); v.setAttribute("height", h); v.style.cssText = css; v.innerHTML = inner; parent.append(v); return v; };

// 13. A wall of security screens; one opens to the full frame
STYLES.cctv = (root, s) => {
  root.style.background = "#050606"; const n = s.items.length, pick = s.pick || { index: 0, t: s.start + 1.2 }, cells = n > 1 ? [[0, 0], [1, 0], [0, 1], [1, 1]] : [[0, 0]], k = n > 1 ? .5 : 1, [h0, m0, s0] = (s.clock || "20:13:00").split(":").map(Number);
  const make = (m, i, scale, parent) => {
    const g = el("o", parent, `width:1080px;height:1920px;overflow:hidden;transform-origin:0 0;background:#000`), a = art(m.photo), w = Math.max(1180, 2080 * a.w / a.h), p = still(g, m.photo, { w }); p.K.style.filter = "contrast(1.12) brightness(1.2) blur(1px)";
    tl.fromTo(p, { x: 520 }, { x: 560, duration: s.b - s.a, ease: "none", immediateRender: false }, s.a);
    el("fill", g, "background:repeating-linear-gradient(0deg,#0006 0 3px,#0000 3px 7px)"); el("fill", g, "background:radial-gradient(ellipse at center,#0000 45%,#000c)");
    const bar = el("", g, "position:absolute;left:0;width:100%;height:210px;background:linear-gradient(#fff0,#ffffff1f,#fff0)"); tl.fromTo(bar, { y: -300 }, { y: 2200, duration: 2.3, ease: "none", repeat: 2, immediateRender: false }, s.a - i * .6);
    const f = scale < 1 ? 86 : 58, txt = (x, y, text, right) => { const e = el("", g, `position:absolute;${right ? "right" : "left"}:${x}px;top:${y}px;font:${f}px Elite;color:#f1f3ee;text-shadow:0 0 12px #000,0 0 3px #000;white-space:pre`); e.textContent = text; return e; };
    txt(56, scale < 1 ? 60 : 190, m.text || `CAM ${two(i + 1)}`); const c = txt(56, 1770, ""); run(0, s.b - s.a, s.a, s.b, v => { const q = h0 * 3600 + m0 * 60 + s0 + v; c.textContent = `${two(q / 3600 % 24)}:${two(q / 60 % 60)}:${two(q % 60)}`; });
    const dot = el("", g, `position:absolute;right:60px;top:${scale < 1 ? 66 : 196}px;width:${f * .7}px;height:${f * .7}px;border-radius:50%;background:${RED};box-shadow:0 0 24px ${RED}`); tl.fromTo(dot, { opacity: 1 }, { opacity: .12, duration: .5, repeat: 9, yoyo: true, ease: "steps(1)", immediateRender: false }, s.a);
    return g;
  };
  if (n > 1) s.items.slice(0, 4).forEach((m, i) => { const g = make(m, i, k, root), [x, y] = cells[i]; gsap.set(g, { x: x * 540 + 4, y: y * 960 + 4, scale: .4926 }); tl.fromTo(g, { filter: "brightness(5)" }, { filter: "brightness(1)", duration: .22, immediateRender: false }, m.t); if (m.t > s.start) show(g, m.t); });
  const big = make(s.items[pick.index], pick.index, 1, root), [px, py] = cells[pick.index]; gsap.set(big, { x: px * 540, y: py * 960, scale: k });
  if (n > 1) { show(big, pick.t); tl.fromTo(big, { x: px * 540, y: py * 960, scale: k }, { x: 0, y: 0, scale: 1, duration: .34, ease: "power3.inOut", immediateRender: false }, pick.t); }
  if (s.box) { const [x, y, w, h] = s.box, t = s.boxAt || pick.t + .5, b = el("o", big, `width:${w * 1080}px;height:${h * 1920}px`); [[0, 0], [1, 0], [0, 1], [1, 1]].forEach(([i, j]) => el("", b, `position:absolute;${i ? "right" : "left"}:0;${j ? "bottom" : "top"}:0;width:90px;height:90px;border-${i ? "right" : "left"}:12px solid ${AMBER};border-${j ? "bottom" : "top"}:12px solid ${AMBER}`)); gsap.set(b, { x: x * 1080, y: y * 1920 }); show(b, t); tl.fromTo(b, { scale: 1.6 }, { scale: 1, duration: .26, ease: "back.out(1.5)", immediateRender: false }, t); }
  says(root, s);
};

// 14. A reel-to-reel recorder with its waveform and the words as they are heard
STYLES.tape = (root, s) => {
  const c = camera(root, s, .05); full(c, s.photo).K.style.filter = "brightness(.3) blur(5px)"; framed(c, s.print, 70, 190, 940, 690, "box-shadow:0 26px 60px #000c;border:14px solid #ece6d8;background-position:50% 30%");
  const d = el("", c, "position:absolute;left:50px;top:820px;width:980px;height:640px;border-radius:30px;background:linear-gradient(170deg,#3a3a3c,#19191b);box-shadow:0 36px 70px #000d,inset 0 3px 0 #ffffff30"); el("", d, "position:absolute;left:34px;top:34px;right:34px;height:400px;border-radius:18px;background:linear-gradient(#101011,#242426);box-shadow:inset 0 6px 20px #000");
  [[245, 1.06], [735, .82]].forEach(([x, z], i) => { const r = el("o", d, "width:360px;height:360px"); svgIn(r, 360, 360, `<circle cx="180" cy="180" r="${172 * z}" fill="#3b2a1c"/><circle cx="180" cy="180" r="${168 * z}" fill="none" stroke="#5c4430" stroke-width="3"/><circle cx="180" cy="180" r="${140 * z}" fill="none" stroke="#24180f" stroke-width="3"/><path fill="#c9c9c4" fill-rule="evenodd" d="M180 8A172 172 0 1 0 180 352A172 172 0 1 0 180 8Z${[0, 1, 2].map(q => { const a = q * 2.094, X = 180 + Math.cos(a) * 104, Y = 180 + Math.sin(a) * 104; return `M${X - 52} ${Y}A52 52 0 1 0 ${X + 52} ${Y}A52 52 0 1 0 ${X - 52} ${Y}Z`; }).join("")}" opacity=".9"/><circle cx="180" cy="180" r="34" fill="#19191b"/><circle cx="180" cy="180" r="13" fill="#d8d8d2"/>`); gsap.set(r, { x, y: 234, xPercent: -50, yPercent: -50 }); tl.fromTo(r, { rotation: 0 }, { rotation: 150 * (s.b - s.a) / z, duration: s.b - s.a, ease: "none", immediateRender: false }, s.a); });
  const wave = el("", d, "position:absolute;left:40px;top:456px;width:900px;height:150px;border-radius:12px;background:#0b0b0c;overflow:hidden"), bars = [...Array(60)].map((_, i) => el("", wave, `position:absolute;left:${10 + i * 14.8}px;top:75px;width:8px;height:4px;background:${AMBER};transform-origin:50% 50%`)), loud = t => (s.lines || []).some(m => t > m.t && t < m.t + m.text.length * (m.step || .045) + .15) ? 1 : .12;
  run(s.a, s.b, s.a, s.b, t => { const f = Math.floor(t * 24); bars.forEach((b, i) => { const at = t - (59 - i) / 34; b.style.transform = `scaleY(${1 + loud(at) * 30 * Math.abs(Math.sin((f - 59 + i) * 1.7) * R(f + i))})`; }); });
  (s.lines || []).forEach((m, i) => typed(c, { step: .045, ...m }, 70, 1510 + i * 110, m.size || 80, "#f7f3e8")); says(root, s);
};

// 15. A poster nailed to a wall
STYLES.wanted = (root, s) => {
  const c = camera(root, s, .08); ground(c, s, .62); const p = sheet(c, s.sheet, 540, 930, 900, 1520, -2), k = p.K; k.style.backgroundColor = "#d9c49a"; k.style.backgroundBlendMode = "multiply"; p.style.transformOrigin = "50% 0";
  const line = (text, y, max, font, color = PAPERINK) => { const e = el("", k, `position:absolute;left:0;width:100%;top:${y}px;text-align:center;white-space:nowrap;color:${color};font:${Math.min(max, Math.floor(100 * 740 / measure(text, font, 100)))}px/1.05 ${font}`); e.textContent = text; return e; };
  line(s.head || "WANTED", 40, 290, "Bowlby"); framed(k, s.print, 110, 360, 680, 720, "border:10px solid #1b1917;background-position:50% 25%;filter:sepia(.35) contrast(1.1)");
  (s.lines || []).forEach((m, i) => { const e = line(m.text, 1110 + i * 165, m.size || 150, i ? "Anton" : "Playfair", m.tone === "red" ? "#a81f1b" : PAPERINK); sweep(e, m.t, .3); });
  el("", k, "position:absolute;left:430px;top:14px;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#eee,#666 50%,#222);box-shadow:0 7px 8px #0009");
  tl.fromTo(p, { scale: 1.7, rotation: 9 }, { scale: 1, rotation: -2, duration: .2, ease: "power3.in", immediateRender: false }, s.a + .12); tl.fromTo(p, { rotationX: 0, transformPerspective: 1800 }, { rotationX: 11, duration: .75, repeat: 3, yoyo: true, ease: "sine.inOut", immediateRender: false }, s.a + .4); says(root, s);
};

// 16. Two pictures in one body, dissolving slowly
STYLES.exposure = (root, s) => {
  root.style.background = "linear-gradient(#dcd8ce,#a9a59b)"; const a = art(s.print), w = s.width || 1500, h = w * a.h / a.w, y0 = s.y || 300, body = el("o", root, `width:${w}px;height:${h}px;mask:url("${a.url}") 0 0/100% 100%;background:#111`); gsap.set(body, { x: 540, y: y0, xPercent: -50, transformOrigin: "50% 40%" }); tl.fromTo(body, { scale: 1 }, { scale: 1.12, duration: s.b - s.a, ease: "none", immediateRender: false }, s.a);
  s.items.forEach((m, i) => { const g = el("fill", body), b = art(m.photo), W2 = Math.max(w * 1.15, h * 1.15 * b.w / b.h), p = still(g, m.photo, { x: w / 2, y: h / 2, w: W2 }); p.K.style.filter = "contrast(1.2) brightness(.82)"; tl.fromTo(p, { x: w / 2 - 50 }, { x: w / 2 + 50, duration: s.b - s.a, ease: "none", immediateRender: false }, s.a); if (i) { gsap.set(g, { opacity: 0 }); tl.to(g, { opacity: 1, duration: m.over || 1.1, ease: "sine.inOut" }, m.t); } });
  const face = el("fill", body, `background:url("${a.url}") 0 0/100% 100%;mix-blend-mode:hard-light`); tl.fromTo(face, { opacity: .95 }, { opacity: s.face ?? .5, duration: Math.min(1.6, s.b - s.a - .4), ease: "sine.inOut", immediateRender: false }, s.a + .2);
  el("fill", root, "background:linear-gradient(#0000 62%,#000b)"); says(root, s);
};

// 17. A charcoal drawing that scribbles itself in
STYLES.sketch = (root, s) => {
  const c = camera(root, s, .06); ground(c, s, .5); const p = sheet(c, s.sheet, 540, 920, 980, 1500, 1); p.K.style.backgroundColor = "#c9bda4"; p.K.style.backgroundBlendMode = "multiply";
  const id = "sk" + Math.round(s.start * 100), a = art(s.print), w = 880, h = 1330, z = Math.max(w / a.w, h / a.h), iw = a.w * z, ih = a.h * z, rows = 19; let d = "M-40 0"; for (let i = 0; i <= rows; i++) d += `L${i % 2 ? -30 + R(i) * 60 : w + 30 - R(i) * 60} ${i * h / rows + (R(i + 40) - .5) * 26}`;
  const v = svgIn(p.K, w, h, `<defs><mask id="${id}" maskUnits="userSpaceOnUse" x="0" y="0" width="${w}" height="${h}"><path d="${d}" fill="none" stroke="#fff" stroke-width="104" stroke-linejoin="round" stroke-linecap="round"/></mask><filter id="${id}f"><feColorMatrix type="saturate" values="0"/><feComponentTransfer>${["R", "G", "B"].map(q => `<feFunc${q} type="linear" slope="1.05" intercept=".1"/>`).join("")}</feComponentTransfer></filter></defs><g mask="url(#${id})"><image href="${a.url}" x="${(w - iw) / 2}" y="${(h - ih) * .3}" width="${iw}" height="${ih}" filter="url(#${id}f)" style="mix-blend-mode:multiply"/>${[...Array(90)].map((_, i) => `<path d="M${R(i) * w} ${R(i + 9) * h}l${40 + R(i + 5) * 70} ${-50 - R(i + 6) * 60}" stroke="#1b1917" stroke-width="${2 + R(i + 7) * 3}" opacity=".28"/>`).join("")}</g>`, "left:50px;top:80px;overflow:hidden;mix-blend-mode:multiply");
  const path = v.querySelector("mask path"), len = path.getTotalLength(), t0 = s.start + .1, over = s.over || 1.7; path.setAttribute("stroke-dasharray", len + 2); const tip = el("o", p.K, "width:42px;height:460px;transform-origin:50% 100%"); el("", tip, "position:absolute;inset:0;background:linear-gradient(90deg,#151515,#4a4a4a 45%,#0d0d0d);clip-path:polygon(0 0,100% 0,100% 86%,58% 100%,42% 100%,0 86%);filter:drop-shadow(16px 14px 10px #0008)"); gsap.set(tip, { rotation: 32 });
  run(0, 1, t0, t0 + over, q => { path.setAttribute("stroke-dashoffset", (len + 2) * (1 - q)); const o = path.getPointAtLength(len * q); gsap.set(tip, { x: 50 + clamp(o.x, 0, w) - 21, y: 80 + clamp(o.y, 0, h) - 460 }); }); tl.to(tip, { autoAlpha: 0, duration: .15 }, t0 + over); says(root, s);
};

// 18. A teleprinter: the message line by line, then the wire photograph
STYLES.telex = (root, s) => {
  const c = camera(root, s, .05); full(c, s.photo).K.style.filter = "brightness(.42)"; const lines = s.lines, gap = 122, mouth = 1540, w = 900, n = lines.length, tall = 780, long = n * gap + 130 + (s.print ? tall + 60 : 0);
  const roll = el("o", c, `left:90px;width:${w}px;height:${long + 1500}px;background:linear-gradient(90deg,#d8d2c2,#f3eee1 12%,#f3eee1 88%,#d8d2c2);box-shadow:0 0 50px #000a`); for (let i = 0; i < (long + 1500) / 60; i++) [16, w - 40].forEach(x => el("", roll, `position:absolute;left:${x}px;top:${i * 60 + 14}px;width:24px;height:24px;border-radius:50%;background:#3a3732`));
  const feed = y => mouth - y; lines.forEach((m, i) => { typed(roll, { step: .028, ...m }, 74, 70 + i * gap, m.size || 84); if (!i) tl.set(roll, { y: feed(70 + gap) }, 0); else tl.to(roll, { y: feed(70 + (i + 1) * gap), duration: .1, ease: "steps(3)" }, m.t - .1); });
  if (s.print) { const y = 90 + n * gap, t = s.printAt || lines[n - 1].t + .7, over = s.over || .9, q = framed(roll, s.print, 70, y, w - 140, tall, "filter:contrast(1.35)"); el("", q, "position:absolute;inset:0;background:repeating-linear-gradient(0deg,#0004 0 2px,#0000 2px 6px)"); tl.fromTo(q, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", duration: over, ease: "steps(26)" }, t); tl.to(roll, { y: feed(y + tall + 20), duration: over, ease: "steps(26)" }, t); }
  const box = el("", c, `position:absolute;left:-60px;top:${mouth}px;width:1200px;height:560px;background:linear-gradient(#4a4a4b,#1d1d1f 30%,#121213);box-shadow:0 -22px 40px #000b,inset 0 5px 0 #ffffff33`); el("", box, "position:absolute;left:130px;top:-12px;width:940px;height:30px;border-radius:14px;background:#09090a"); for (let i = 0; i < 3; i++) for (let j = 0; j < 10; j++) el("", box, `position:absolute;left:${190 + j * 82 + i * 18}px;top:${90 + i * 88}px;width:62px;height:62px;border-radius:50%;background:radial-gradient(circle at 40% 30%,#77777a,#2b2b2d 65%);box-shadow:0 6px 8px #000a`);
  says(root, s);
};

// 19. A handwritten statement on ruled paper
STYLES.statement = (root, s) => {
  const c = camera(root, s, .08, -20); ground(c, s, .45); const p = sheet(c, s.sheet, 540, 930, 980, 1540, -1.3), k = p.K; for (let i = 0; i < 12; i++) el("", k, `position:absolute;left:0;top:${300 + i * 100}px;width:100%;height:3px;background:#5f7f9a77`); el("", k, "position:absolute;left:112px;top:0;width:4px;height:100%;background:#c8312b88");
  el("", k, `position:absolute;left:140px;top:90px;white-space:nowrap;color:${PAPERINK};font:${Math.min(100, Math.floor(100 * 780 / measure(s.title, "Elite", 100)))}px Elite`).textContent = s.title;
  const size = Math.min(s.size || 138, ...s.notes.map(m => Math.floor(100 * 780 / measure(m.text, "Hand", 100))));
  s.notes.forEach((m, i) => { const e = el("", k, `position:absolute;left:146px;top:${300 + i * 200 + 170 - size * 1.02}px;font:${size}px/1.2 Hand;color:#1d3050;white-space:nowrap`), d = m.over || Math.max(.3, m.text.length * .022); if (m.mark) { const j = m.text.indexOf(m.mark); if (j < 0) throw Error("The marked words are not in the line: " + m.text); const q = el("", e, `position:absolute;left:${measure(m.text.slice(0, j), "Hand", size) - 8}px;top:14%;height:78%;width:${measure(m.mark, "Hand", size) + 16}px;background:#eda52fb8;transform-origin:0 50%`); tl.fromTo(q, { scaleX: 0 }, { scaleX: 1, duration: .28 }, m.at || m.t + d + .1); } el("", e, "position:relative").textContent = m.text; sweep(e, m.t, d); });
  if (s.print) { framed(k, s.print, 440, 1010, 470, 460, "border:14px solid #f3efe4;box-shadow:0 12px 26px #0008;transform:rotate(4deg);background-position:50% 25%"); el("clip", k, "left:640px;top:960px"); }
  tl.fromTo(p, { y: 2300, rotation: 8 }, { y: 930, rotation: -1.3, duration: .4, ease: "power3.out", immediateRender: false }, s.a + .05); says(root, s);
};

// 20. Photographs pinned along a thread of years
STYLES.timeline = (root, s) => {
  ground(root, s, .4); const world = el("o", root, "transform-origin:0 0"), step = 900, n = s.items.length, X = i => 540 + i * step, Y = 1290; gsap.set(world, { x: 0 });
  for (let i = 0; i < n; i++) ink(world, linePath(i ? X(i - 1) : -400, i ? Y : Y - 30, X(i), Y, i), Math.max(s.a, s.items[i].t - .32), { color: RED, width: 12, over: .36 }); ink(world, linePath(X(n - 1), Y, X(n - 1) + 1400, Y + 20, 9), s.items[n - 1].t + .1, { color: RED, width: 12, over: .5 });
  s.items.forEach((m, i) => { const g = el("o", world), k = el("", g, "position:relative;width:800px;height:900px;background:#f1ecdf;box-shadow:0 26px 50px #000b"); framed(k, m.photo, 30, 30, 740, 840, `background-position:${m.at || "center"}`); gsap.set(g, { x: X(i), y: 740, xPercent: -50, yPercent: -50, rotation: i % 2 ? 2 : -2 }); if (i) tl.to(world, { x: -i * step, duration: .5, ease: "power3.inOut" }, m.t - .35); tl.fromTo(g, { y: 640, scale: 1.12 }, { y: 740, scale: 1, duration: .3, ease: "back.out(1.4)", immediateRender: false }, m.t); if (i) show(g, m.t - .12);
    const pin = el("o", world, `width:56px;height:56px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff9b90,${RED} 45%,#6d120f);box-shadow:0 12px 12px #0009`); gsap.set(pin, { x: X(i), y: Y, xPercent: -50, yPercent: -50 }); show(pin, m.t); say(world, { text: m.year, t: m.t + .08, x: X(i), y: Y + 160, size: 190, tone: m.tone || "amber" }); if (m.text) say(world, { text: m.text, t: m.t + .25, x: X(i), y: Y + 340, size: 100, tone: "plain" }); });
  says(root, s);
};
