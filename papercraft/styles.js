// Fifteen paper sets. Each takes the scene from the brief: pictures by name, words and
// times. None of them knows a topic. Times are seconds on the film's own clock.
"use strict";
const index = root => +root.id.slice(1);
const placed = (items, slots) => (items || []).map((m, i) => ({ ...slots[i % slots.length], ...m }));

// 1. Torn prints piled on coloured card
STYLES.torn = (root, s) => {
  if (s.card) root.style.backgroundImage = `url("${art(s.card).url}")`;
  (s.back || []).forEach((n, i) => { const e = pic(root, n, { x: 540 + (i ? 26 : 0), y: s.backY || 850, w: s.backW || 1050, r: i ? 6 : -3 }); push(e, s.a, s.b, { x: i ? -14 : 18, z: .05 }); });
  placed(s.items, [{ x: 270, y: 430, w: 430, r: -14 }, { x: 800, y: 400, w: 430, r: 12 }, { x: 250, y: 1560, w: 430, r: -8 }, { x: 850, y: 1530, w: 430, r: 17 }]).forEach((m, i) => { const e = pic(root, m.photo, m); enter(e, m, i); tl.to(e, { y: `+=${20}`, rotation: `+=${3}`, duration: Math.max(.2, s.b - m.t - .45), ease: "none" }, m.t + .45); });
  words(root, s, { y: 990, w: 980, h: 310 });
};

// 2. A clipping laid on a photograph and marked with a red pen
STYLES.newsprint = (root, s) => {
  backdrop(root, s, .5);
  const box = el("o", root), k = el("lift", box), a = art(s.sheet || "_news"), w = 980, h = w * a.h / a.w;
  gsap.set(box, { x: 540, y: 960, xPercent: -50, yPercent: -50, rotation: -2.5 }); jitter.push([k, .7]);
  const sheet = el("", k, `width:${w}px;height:${h}px;background:url("${a.url}") 0 0/100% 100%;position:relative;padding:96px 92px;color:#1d1a17`);
  const kick = el("", sheet, "font:34px Oswald;letter-spacing:6px;border-top:5px solid #1d1a17;border-bottom:2px solid #1d1a17;padding:10px 0;display:flex;justify-content:space-between"); (s.kicker || [""]).forEach(t => { const e = document.createElement("span"); e.textContent = t; kick.append(e); });
  const inner = w - 184, head = el("", sheet, "margin:22px 0 18px;line-height:.98");
  const spans = []; (s.headline || []).forEach(line => { const d = el("", head, `font:${Math.min(168, Math.floor(100 * inner / measure(line, "Playfair", 100)))}px Playfair;white-space:nowrap;line-height:1.02`); line.split(" ").forEach((t, i) => { if (i) d.append(" "); const e = document.createElement("span"); e.textContent = t; e.style.display = "inline-block"; d.append(e); spans.push(e); }); });
  const print = el("", sheet, `width:${inner}px;height:${s.printH || 560}px;background:#e4dac3 url("${art(s.print).url}") center/cover;border:2px solid #1d1a17`);
  const body = el("", sheet, `column-count:3;column-gap:26px;font:23px/29px Old;text-align:justify;margin-top:22px;height:${Math.max(60, h - 184 - 95 - head.offsetHeight - (s.printH || 560) - 70)}px;overflow:hidden;hyphens:auto`); body.textContent = s.body || "";
  const at = e => { let x = 0, y = 0, n = e; while (n && n !== sheet) { x += n.offsetLeft; y += n.offsetTop; n = n.offsetParent; } return [x, y, e.offsetWidth, e.offsetHeight]; };
  (s.marks || []).forEach((m, i) => { const [x, y, ww, hh] = m.word === "photo" ? at(print) : at(spans[m.word]); if (m.kind === "ring") ink(sheet, ringPath(x + ww / 2, y + hh / 2, ww * .56, hh * .56, i), m.t); else if (m.kind === "strike") ink(sheet, linePath(x - 14, y + hh * .62, x + ww + 14, y + hh * .5, i), m.t, { width: 17 }); else ink(sheet, linePath(x, y + hh * .98, x + ww, y + hh * .96, i), m.t); });
  Object.assign(box, { X: 540, Y: 960, R: -2.5 }); slide(box, s.start - .1, 0, 1900, .45, 6);
  tl.to(box, { scale: 1.09, y: 960 + (s.driftY ?? 40), rotation: -1.2, duration: s.b - s.start - .3, ease: "sine.inOut" }, s.start + .35);
  words(root, s, { y: 1690, w: 900, h: 190 });
};

// 3. A magazine whose cover turns to the story
STYLES.magazine = (root, s) => {
  backdrop(root, s, .55);
  const cam = el("o", root, "perspective:2600px;width:1080px;height:1920px"), book = el("fill", cam, "transform-style:preserve-3d"); book.style.transform = "rotateX(8deg) rotateZ(-3deg)";
  const w = 900, h = 1280, x = 90, y = 300, page = (z, css) => el("", book, `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;overflow:hidden;background:#efe7d6;transform-origin:0 50%;${css}`);
  const inside = page(0, "box-shadow:18px 30px 50px rgba(0,0,0,.6)"), bleed = (p, name) => el("", p, `position:absolute;inset:0;background:url("${art(name).url}") center/cover`);
  bleed(inside, s.inside); el("", inside, "position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.5),rgba(0,0,0,0) 16%),linear-gradient(0deg,rgba(0,0,0,.72),rgba(0,0,0,0) 46%)");
  const big = el("", inside, "position:absolute;left:56px;right:56px;bottom:72px;color:#f6efe0;text-transform:uppercase;line-height:1"); (s.story || []).forEach((t, i) => { const e = el("", big, `font:${Math.min(i ? 210 : 300, Math.floor(100 * 780 / measure(t.toUpperCase(), "Anton", 100)))}px Anton;line-height:1.06;color:${i ? "#e8a33d" : "#f6efe0"}`); e.textContent = t; });
  const cover = page(1, "transform-style:preserve-3d;overflow:visible;background:none"), front = el("", cover, "position:absolute;inset:0;backface-visibility:hidden;overflow:hidden;background:#d8892c"), back = el("", cover, "position:absolute;inset:0;backface-visibility:hidden;transform:rotateY(180deg);background:#e9e0cd");
  if (s.ground) bleed(front, s.ground);
  const mast = el("", front, `position:absolute;left:36px;right:36px;top:26px;text-align:center;font:${Math.floor(100 * 820 / measure(s.masthead || "", "Abril", 100))}px Abril;line-height:1;color:${s.ink || "#b3271f"}`); mast.textContent = s.masthead || "";
  const a = art(s.cover), cw = s.coverW || 780, face = el("", front, `position:absolute;left:${(w - cw) / 2}px;bottom:-40px;width:${cw}px;height:${cw * a.h / a.w}px;background:url("${a.url}") center/contain no-repeat;filter:drop-shadow(0 10px 18px rgba(0,0,0,.45))`);
  const lines = el("", front, "position:absolute;left:44px;bottom:56px;right:44px"); (s.lines || []).forEach((t, i) => { const e = el("", lines, `display:table;font:${i ? 58 : 92}px Oswald;color:${i ? "#1c1814" : "#fff8ea"};background:${i ? "#f0b13f" : "#b3271f"};padding:6px 20px 10px;margin-top:10px;line-height:1.12`); e.textContent = t; });
  el("", front, "position:absolute;inset:0;background:linear-gradient(100deg,rgba(0,0,0,.42),rgba(255,255,255,.18) 5%,rgba(0,0,0,.1) 8%,rgba(255,255,255,0) 30%,rgba(255,255,255,.16) 62%,rgba(255,255,255,0) 74%)");
  cam.R = 0; cam.X = 0; cam.Y = 0;
  tl.fromTo(cam, { scale: 1.02, y: 0 }, { scale: 1.1, y: -20, duration: s.b - s.a, ease: "sine.inOut", immediateRender: false }, s.a);
  if (s.turn) tl.to(cover, { rotationY: -178, duration: .62, ease: "power2.inOut" }, s.turn);
  words(root, s, { y: 1720, w: 900, h: 190 });
};

// 4. A scrapbook page: corners, tape, handwriting, a rubber stamp
STYLES.scrapbook = (root, s) => {
  const world = el("o", root, `width:${W}px;height:${H}px`); if (s.card) root.style.backgroundImage = `url("${art(s.card).url}")`;
  placed(s.items, [{ x: 520, y: 560, w: 880, r: -3 }, { x: 330, y: 1380, w: 440, r: -7 }, { x: 790, y: 1350, w: 430, r: 6 }]).forEach((m, i) => {
    const a = art(m.photo), h = m.h || m.w * a.h / a.w, e = el("o", world), k = el("lift", e); gsap.set(e, { x: m.x, y: m.y, xPercent: -50, yPercent: -50, rotation: m.r }); Object.assign(e, { X: m.x, Y: m.y, R: m.r }); jitter.push([k, .6]);
    if (m.plain) k.innerHTML = `<img src="${a.url}" style="width:${m.w}px">`; else { el("", k, `width:${m.w}px;height:${h}px;border:16px solid #f1e9d8;border-bottom-width:${m.caption ? 86 : 16}px;background:url("${a.url}") center/cover`); if (m.caption) hand(k, m.caption, { x: m.w / 2, y: h - 42, size: 62, r: -1 }); }
    if (!m.plain && m.fix !== "tape") [[0, 0, 0], [1, 0, 90], [1, 1, 180], [0, 1, 270]].forEach(([u, v, q]) => el("", k, `position:absolute;left:${u * m.w - 44}px;top:${v * h - 44}px;width:88px;height:88px;background:#16130f;clip-path:polygon(28% 28%,100% 28%,28% 100%);transform:rotate(${q}deg)`));
    if (m.fix === "tape" || m.plain) el("", k, `position:absolute;left:${m.w / 2 - 105}px;top:-34px;width:210px;height:62px;background:repeating-linear-gradient(90deg,rgba(232,214,160,.86) 0 9px,rgba(224,203,144,.86) 9px 18px);transform:rotate(${i % 2 ? 5 : -4}deg);clip-path:polygon(0 0,3% 12%,0 26%,3% 40%,0 55%,3% 70%,0 84%,2% 100%,100% 100%,97% 86%,100% 70%,97% 55%,100% 40%,97% 26%,100% 12%,98% 0)`);
    enter(e, m, i);
  });
  (s.notes || []).forEach(n => { const e = hand(world, n.text, { size: 96, color: "#f3ead8", ...n }); show(e, n.t); tl.fromTo(e, { clipPath: "inset(-20% 100% -20% 0%)" }, { clipPath: "inset(-20% -5% -20% 0%)", duration: n.over || .5, ease: "none", immediateRender: false }, n.t); if (n.arrow) { const [x0, y0, x1, y1] = n.arrow, mx = (x0 + x1) / 2 + 60, my = (y0 + y1) / 2 - 40, q = Math.atan2(y1 - my, x1 - mx); ink(world, `M${x0} ${y0}Q${mx} ${my} ${x1} ${y1}M${x1 - 44 * Math.cos(q - .5)} ${y1 - 44 * Math.sin(q - .5)}L${x1} ${y1}L${x1 - 44 * Math.cos(q + .5)} ${y1 - 44 * Math.sin(q + .5)}`, n.t + .3, { color: n.color || "#f3ead8", width: 8 }); } });
  if (s.stamp) { const m = s.stamp, e = el("o", world, `font:${m.size || 150}px Anton;color:#b3271f;border:13px solid #b3271f;padding:6px 34px 14px;letter-spacing:6px;line-height:1.1;opacity:.94;white-space:nowrap;background:${m.fill || "rgba(241,233,216,.86)"};-webkit-mask-image:radial-gradient(circle at 30% 40%,#000 55%,rgba(0,0,0,.55) 100%)`); e.textContent = m.text; gsap.set(e, { x: m.x || 540, y: m.y || 1660, xPercent: -50, yPercent: -50, rotation: m.r ?? -8 }); e.R = m.r ?? -8; slap(e, m.t, 2.4, 0, .16); }
  tl.fromTo(world, { scale: 1.0, y: 10 }, { scale: 1.06, y: -14, duration: s.b - s.a, ease: "sine.inOut", immediateRender: false }, s.a);
  words(root, s);
};

// 5. A pop-up book: every layer hangs on the same hinge angle as the page behind it
STYLES.popup = (root, s) => {
  if (s.card) root.style.backgroundImage = `url("${art(s.card).url}")`;
  const cam = el("fill", root, "perspective:2300px;perspective-origin:50% 26%"), book = el("", cam, "position:absolute;left:540px;top:985px;transform-style:preserve-3d"), FL = 78 * Math.PI / 180, w = 1000, depth = 760, bh = 1000;
  const floor = el("", book, `position:absolute;left:${-w / 2}px;top:0;width:${w}px;height:${depth}px;transform-origin:50% 0;transform:rotateX(78deg);background:url("${art(s.floor || s.page).url}") center/cover;box-shadow:0 0 0 14px #efe6d2,0 60px 90px 30px rgba(0,0,0,.55)`);
  const wall = el("", book, `position:absolute;left:${-w / 2}px;top:${-bh}px;width:${w}px;height:${bh}px;transform-origin:50% 100%;background:url("${art(s.page).url}") center/cover;box-shadow:0 0 0 14px #efe6d2;backface-visibility:hidden`);
  const coverBack = el("", book, `position:absolute;left:${-w / 2 - 14}px;top:${-bh - 14}px;width:${w + 28}px;height:${bh + 14}px;transform-origin:50% 100%;background:url("${art(s.binding || s.card).url}") center/cover;display:flex;align-items:center;justify-content:center`);
  const title = el("", coverBack, `transform:rotateX(180deg);font:${Math.min(170, Math.floor(100 * 800 / measure(s.title || " ", "Anton", 100)))}px Anton;color:#efe6d2;letter-spacing:4px;backface-visibility:visible`); title.textContent = s.title || "";
  const parts = (s.items || []).map(m => { const a = art(m.photo), h = m.w * a.h / a.w, d = m.depth ?? 200, i = el("", book, `position:absolute;left:${(m.x || 0) - m.w / 2}px;top:${-h}px;width:${m.w}px;height:${h}px;transform-origin:50% 100%;background:url("${a.url}") center/100% 100%`); return { i, d, up: m.up || 0, h }; });
  const o = { fold: 100 };
  tl.set(o, { fold: 100 }, 0); if (s.open != null) tl.to(o, { fold: 0, duration: .75, ease: "back.out(1.15)" }, s.open); if (s.close != null) tl.to(o, { fold: 101.5, duration: .55, ease: "power2.in" }, s.close);
  painters.push([index(root), t => {
    const u = clamp((t - s.a) / (s.b - s.a)); book.style.transform = `rotateX(${-27 + 7 * u}deg) rotateY(${-15 + 27 * u}deg) scale(${.74 + .06 * u})`;
    wall.style.transform = `rotateX(${-o.fold}deg)`; coverBack.style.transform = `translate3d(0,${o.fold > 62 ? -10 : 0}px,${o.fold > 62 ? 16 : -3}px) rotateX(${-o.fold}deg)`; coverBack.style.visibility = o.fold > 62 ? "visible" : "hidden";
    parts.forEach(p => { p.i.style.transform = `translate3d(0,${p.d * Math.cos(FL) - p.up}px,${p.d * Math.sin(FL)}px) rotateX(${-o.fold}deg)`; p.i.style.visibility = o.fold > 93 ? "hidden" : "visible"; });
  }]);
  words(root, s, { y: 1720, w: 940, h: 200 });
};

// 6. Letters cut from print and glued down one at a time
STYLES.ransom = (root, s) => {
  backdrop(root, s, .6);
  placed(s.items, [{ x: 540, y: 1330, w: 760, r: 2 }]).forEach((m, i) => { const e = pic(root, m.photo, m); enter(e, m, i); if (m.out) tl.set(e, { autoAlpha: 0 }, m.out); });
  const faces = ["Anton", "Playfair", "Abril", "Bowlby", "Elite", "Oswald", "Old"], stock = [["#efe6d2", "#1a1714"], ["#1b1917", "#f2ead8"], ["#c23a2e", "#f8f0df"], ["#e3a53c", "#1a1714"], ["#d9d2c1", "#8f241d"], ["#3f5d74", "#f2ead8"], ["#f6f1e4", "#24303a"]];
  let seed = s.seed || 1;
  (s.notes || []).forEach(n => {
    const lines = n.text.split("\n"), size = n.size || 170, rows = lines.map(line => letters(line).map(c => { seed++; if (c === " ") return { c, w: size * .3 }; const f = faces[Math.floor(R(seed) * faces.length)], z = size * (.82 + R(seed * 3) * .3); return { c: R(seed * 7) > .82 ? c.toLowerCase() : c, f, z, w: measure(c, f, z) + size * .22, h: z * 1.2, seed }; }));
    const widest = Math.max(...rows.map(r => r.reduce((a, g) => a + g.w + 5, 0))), k = Math.min(1, 1000 / widest); let count = 0;
    rows.forEach((row, ri) => { const total = row.reduce((a, g) => a + (g.w + 5) * k, 0); let x = 540 - total / 2; row.forEach(g => { if (g.c === " ") { x += g.w * k; return; } const [bg, fg] = n.hot ? stock[2] : stock[Math.floor(R(g.seed * 5) * stock.length)], e = el("o", root), q = el("near", e), b = 4 + R(g.seed) * 9;
      el("", q, `width:${g.w * k}px;height:${g.h * k}px;background:${bg};color:${fg};font:${g.z * k}px ${g.f};line-height:${g.h * k}px;text-align:center;clip-path:polygon(${b * R(g.seed + 1)}% ${b * R(g.seed + 2)}%,${100 - b * R(g.seed + 3)}% ${b * R(g.seed + 4)}%,${100 - b * R(g.seed + 5)}% ${100 - b * R(g.seed + 6)}%,${b * R(g.seed + 7)}% ${100 - b * R(g.seed + 8)}%)`).textContent = g.c;
      const y = (n.y || 700) + (ri - (rows.length - 1) / 2) * size * 1.32 * k + (R(g.seed * 2) - .5) * 22; e.R = (R(g.seed * 4) - .5) * 15; gsap.set(e, { x: x + g.w * k / 2, y, xPercent: -50, yPercent: -50, rotation: e.R }); jitter.push([q, 1.1]); slap(e, n.t + count * (n.step || .045), 2.2, 20, .16); if (n.out) tl.set(e, { autoAlpha: 0 }, n.out); count++; x += (g.w + 5) * k; }); });
  });
  words(root, s);
};

// 7. Instant photos thrown on a table, developing as they land
STYLES.polaroid = (root, s) => {
  backdrop(root, s, .8);
  placed(s.items, [{ x: 470, y: 760, w: 720, r: -6 }, { x: 610, y: 900, w: 720, r: 5 }, { x: 500, y: 1010, w: 720, r: -3 }]).forEach((m, i) => {
    const e = el("o", root), k = el("lift", e); gsap.set(e, { x: m.x, y: m.y, xPercent: -50, yPercent: -50, rotation: m.r }); Object.assign(e, { X: m.x, Y: m.y, R: m.r }); jitter.push([k, .5]);
    const card = el("", k, `width:${m.w}px;height:${m.w * 1.2}px;background:linear-gradient(160deg,#fbf7ec,#e9e1cf);padding:${m.w * .06}px;position:relative`), shot = el("", card, `width:100%;height:${m.w * .88}px;background:#15120f url("${art(m.photo).url}") ${m.look || "center"}/${m.zoom || "cover"} no-repeat;box-shadow:inset 0 0 26px rgba(0,0,0,.5)`);
    if (m.caption) hand(card, m.caption, { x: m.w / 2, y: m.w * 1.08, size: m.w * .13, r: -1.5 });
    slide(e, m.t, i % 2 ? 1300 : -1300, 500, .38, i % 2 ? 60 : -60);
    tl.to(e, { scale: 1.07, rotation: m.r + (i % 2 ? -2 : 2), duration: Math.max(.3, s.b - m.t - .4), ease: "none" }, m.t + .4);
    tl.fromTo(shot, { filter: "brightness(.22) sepia(.9) contrast(.7)" }, { filter: "brightness(1) sepia(.12) contrast(1.05)", duration: m.develop || .8, ease: "power1.out", immediateRender: false }, m.t + .12);
    if (m.cross) { const q = m.w; ink(card, linePath(q * .14, q * .16, q * .86, q * .84, i), m.cross, { width: 24, over: .16 }); ink(card, linePath(q * .86, q * .15, q * .14, q * .85, i + 3), m.cross + .15, { width: 24, over: .16 }); }
  });
  words(root, s, { y: 1700, w: 900, h: 190 });
};

// 8. A torn map put back together, then a route drawn across it
STYLES.mapjoin = (root, s) => {
  if (s.card) root.style.backgroundImage = `url("${art(s.card).url}")`;
  const a = art(s.map), w = s.w || 1020, k = w / a.w, world = el("o", root, `width:${w}px;height:${a.h * k}px`); gsap.set(world, { x: 540, y: s.y || 900, xPercent: -50, yPercent: -50, rotation: -1.5 });
  a.pieces.forEach((p, i) => { const e = el("o", world, "transform-origin:50% 50%"), q = el("near", e), im = new Image(); im.src = p.url; im.style.width = p.w * k + "px"; q.append(im); const x = (p.x + p.w / 2) * k, y = (p.y + p.h / 2) * k, g = Math.atan2(y - a.h * k / 2, x - w / 2) + (R(i) - .5); gsap.set(e, { x, y, xPercent: -50, yPercent: -50 }); const t = s.start - .05 + i * (s.step || .09); show(e, t); tl.fromTo(e, { x: x + Math.cos(g) * 1100, y: y + Math.sin(g) * 1300, rotation: (R(i * 3) - .5) * 150 }, { x: x + (R(i * 5) - .5) * 5, y: y + (R(i * 7) - .5) * 5, rotation: (R(i * 9) - .5) * 1.1, duration: .5, ease: "back.out(1.05)", immediateRender: false }, t); });
  const top = el("fill", world, "z-index:5"), xy = p => { if (!a.bounds) return [p[0] * w, p[1] * a.h * k]; const [s0, w0, n0, e0] = a.bounds; return [(p[1] - w0) / (e0 - w0) * w, (n0 - p[0]) / (n0 - s0) * a.h * k]; };
  (s.routes || []).forEach(q => { const d = q.points.map((p, i) => (i ? "L" : "M") + xy(p).join(" ")).join(""); ink(top, d, q.t, { color: "rgba(0,0,0,.45)", width: 19, over: q.over || .8 }); ink(top, d, q.t, { color: q.color || "#efe6d2", width: 12, over: q.over || .8 }); });
  (s.pins || []).forEach((p, i) => { const [x, y] = xy(p.at); if (p.ring) ink(top, ringPath(x, y, p.ring, p.ring * .86, i), p.t); else { const e = el("o", top); gsap.set(e, { x, y, xPercent: -50, yPercent: -50 }); e.R = 0; el("near", e, "width:46px;height:46px;border-radius:50%;background:radial-gradient(circle at 36% 32%,#ff8a78,#c8302a 45%,#7d1712)"); slap(e, p.t, 3, 0, .2); } if (p.text) { const e = label(top, p.text, { x: clamp(x + (p.dx || 0), 190, w - 190), y: y + (p.dy ?? -96), w: p.w || 380, h: p.h || 104, r: i % 2 ? 2 : -3, tone: p.tone || "paper" }); slap(e, p.t + .12); } });
  if (s.zoom) { const [x, y] = xy(s.zoom.at); tl.to(world, { scale: s.zoom.by || 1.5, x: 540 - (x - w / 2) * (s.zoom.by || 1.5), y: 900 - (y - a.h * k / 2) * (s.zoom.by || 1.5), duration: s.zoom.over || 1.2, ease: "power2.inOut" }, s.zoom.t); } else tl.to(world, { scale: 1.06, duration: s.b - s.start, ease: "sine.inOut" }, s.start);
  words(root, s, { y: 1700, w: 940, h: 190 });
};

// 9. Shadow puppets behind a lit paper screen
STYLES.shadow = (root, s) => {
  const glow = el("fill", root), back = s.photo ? pic(root, s.photo, { x: s.photoX || 540, y: s.photoY || 1500, w: s.photoW || 2300, cls: "", still: true }) : null; if (back) { back.K.style.filter = "blur(3px)"; push(back, s.a, s.b, { x: -120, z: .05 }); }
  const stage = el("fill", root);
  placed(s.items, [{ x: 540, y: 700, w: 800, r: 0 }]).forEach((m, i) => { const e = pic(stage, m.photo, { ...m, cls: "" }), b = m.blur ?? 1.6; e.K.style.filter = `blur(${b}px)`; if (m.rod !== false) { const g = el("", e.K, `position:absolute;left:50%;top:60%;width:7px;height:1900px;background:#1b0d06;transform:rotate(${m.rodR || 0}deg);transform-origin:50% 0;filter:blur(1px)`); } if (m.t > s.start) show(e, m.t); const to = m.to || {}; tl.fromTo(e, { x: m.x + (m.dx ?? 0), y: m.y + (m.dy ?? 0), rotation: m.r || 0, scale: 1 }, { x: to.x ?? m.x, y: to.y ?? m.y, rotation: to.r ?? (m.r || 0), scale: to.scale ?? 1, duration: m.over || Math.max(.3, (m.out || s.b) - m.t), ease: m.ease || "sine.inOut", immediateRender: false }, m.t); if (m.out) tl.set(e, { autoAlpha: 0 }, m.out); });
  (s.words || []).forEach(w => { const e = el("o", stage, `font:${fit(w.text, "Anton", w.w || 960, w.h || 260)}px Anton;color:#1c0d05;letter-spacing:6px;white-space:nowrap;filter:blur(1px)`); e.textContent = w.text; gsap.set(e, { x: w.x || 540, y: w.y || 1500, xPercent: -50, yPercent: -50, rotation: w.r || 0 }); e.R = w.r || 0; show(e, w.t); tl.fromTo(e, { scale: 1.5, opacity: 0 }, { scale: 1, opacity: .94, duration: .3, ease: "power2.out", immediateRender: false }, w.t); if (w.out) tl.set(e, { autoAlpha: 0 }, w.out); });
  const cv = document.createElement("canvas"); cv.width = 540; cv.height = 960; cv.className = "fill"; cv.style.cssText = "width:1080px;height:1920px"; root.append(cv); const g = cv.getContext("2d");
  const fibre = el("fill", root, `background:url("${art("_screen").url}") center/cover;mix-blend-mode:multiply;opacity:.75`); el("fill", root, "background:radial-gradient(ellipse at 50% 42%,rgba(0,0,0,0) 38%,rgba(28,8,0,.82) 100%)");
  painters.push([index(root), t => { const f = Math.min(1.2, .93 + .07 * R(Math.floor(t * 12)) + ((s.flash || []).some(q => t >= q && t < q + .13) ? .3 : 0)); glow.style.background = `radial-gradient(ellipse at ${50 + 2 * Math.sin(t * 5)}% 42%,rgb(${255 * Math.min(1, f)},${212 * f},${128 * f}) 0%,rgb(${236 * Math.min(1.08, f)},${150 * f},${54 * f}) 42%,rgb(${128 * f},${56 * f},14) 100%)`; g.clearRect(0, 0, 540, 960); if (s.rain && t > s.rain) { g.strokeStyle = "rgba(34,14,4,.42)"; g.lineWidth = 1.4; g.beginPath(); const q = Math.floor(t * 30); for (let i = 0; i < 150; i++) { const x = R(i + q * 13) * 640 - 40, y = R(i * 7 + q * 3) * 1000 - 40, l = 24 + R(i) * 44; g.moveTo(x, y); g.lineTo(x - l * .25, y + l); } g.stroke(); } }]);
};

// 10. Tracing paper over a photograph: draw what is missing, then lift the sheet away
STYLES.tracing = (root, s) => {
  backdrop(root, s, .95);
  const sheet = el("o", root), k = el("near", sheet), a = art(s.sheet || "_vellum"), w = 990; gsap.set(sheet, { x: 540, y: 930, xPercent: -50, yPercent: -50, rotation: 1.5 }); Object.assign(sheet, { X: 540, Y: 930, R: 1.5 }); jitter.push([k, .4]);
  const im = new Image(); im.src = a.url; im.style.cssText = `width:${w}px;opacity:${s.haze || .5}`; k.append(im); const h = w * a.h / a.w;
  if (s.lay != null) slide(sheet, s.lay, 0, -1900, .5, -7);
  placed(s.items, [{ x: 495, y: 760, w: 760, r: 0 }]).forEach(m => { const e = pic(k, m.photo, { ...m, cls: "", still: true }); show(e, m.t); tl.fromTo(e.K, { clipPath: "polygon(0 0,0 0,0 100%,0 100%)" }, { clipPath: "polygon(0 0,130% 0,100% 100%,0 100%)", duration: m.over || .9, ease: "none", immediateRender: false }, m.t); });
  (s.notes || []).forEach((n, i) => { const e = hand(k, n.text, { size: 96, color: "#8f241d", ...n }); show(e, n.t); tl.fromTo(e, { clipPath: "inset(-20% 100% -20% 0)" }, { clipPath: "inset(-20% -5% -20% 0)", duration: n.over || .45, ease: "none", immediateRender: false }, n.t); });
  if (s.lift != null) tl.to(sheet, { y: -1500, x: 760, rotation: 17, duration: .6, ease: "power2.in" }, s.lift);
  words(root, s, { y: 1690, w: 940, h: 200 });
};

// 11. An evidence wall: pinned prints, red thread, a camera that walks between them
STYLES.evidence = (root, s) => {
  const world = el("o", root, "width:0;height:0"), a = art(s.photo), items = placed(s.items, [{ x: 0, y: 0, w: 640, r: -4 }, { x: 760, y: -420, w: 560, r: 5 }, { x: 820, y: 460, w: 600, r: -3 }, { x: -700, y: 520, w: 560, r: 4 }]);
  el("", world, `position:absolute;left:-2400px;top:-2400px;width:4800px;height:4800px;background:url("${a.url}") 0 0/${s.tile || 1600}px;filter:brightness(${s.dim || .5})`);
  items.forEach((m, i) => { const q = art(m.photo), h = m.h || m.w * q.h / q.w, e = el("o", world), k = el("lift", e); gsap.set(e, { x: m.x, y: m.y, xPercent: -50, yPercent: -50, rotation: m.r }); e.R = m.r; jitter.push([k, .5]); if (m.plain) k.innerHTML = `<img src="${q.url}" style="width:${m.w}px">`; else el("", k, `width:${m.w}px;height:${h}px;border:14px solid #efe7d5;background:url("${q.url}") center/cover`); if (m.caption) { const b = label(k, m.caption, { x: m.w / 2, y: h + 26, w: Math.min(m.w * 1.05, 90 + m.caption.length * 36), h: 96, r: 2, tone: m.tone || "paper", font: "Elite" }); b.style.zIndex = 2; } if (m.t > s.start) slap(e, m.t); m.top = [m.x, m.y - h / 2 + 34]; });
  const over = el("", world, "position:absolute;left:0;top:0;z-index:9");
  (s.strings || []).forEach(q => { const [x0, y0] = items[q.from].top, [x1, y1] = items[q.to].top, d = `M${x0} ${y0}Q${(x0 + x1) / 2} ${(y0 + y1) / 2 + 60} ${x1} ${y1}`; ink(over, d, q.t, { color: "rgba(0,0,0,.5)", width: 9, over: q.over || .4 }).setAttribute("transform", "translate(7 12)"); ink(over, d, q.t, { width: 7, over: q.over || .4 }); });
  items.forEach(m => { const e = el("o", over); gsap.set(e, { x: m.top[0], y: m.top[1], xPercent: -50, yPercent: -50 }); el("near", e, "width:38px;height:38px;border-radius:50%;background:radial-gradient(circle at 36% 32%,#ff9a88,#c8302a 48%,#74140f)"); if (m.t > s.start) show(e, m.t + .1); });
  const look = f => ({ x: 540 - f.x * f.z, y: 900 - f.y * f.z, scale: f.z }), cams = s.camera || [{ t: s.start, x: 0, y: 0, z: 1.2 }]; gsap.set(world, { ...look(cams[0]), rotation: -2 }); tl.set(world, { ...look(cams[0]), rotation: -2 }, 0);
  cams.slice(1).forEach((c, i) => tl.to(world, { ...look(c), rotation: i % 2 ? -1.5 : 1.5, duration: c.over || .8, ease: "power2.inOut" }, c.t));
  words(root, s, { y: 1690, w: 940, h: 200 });
};

// 12. A tear-off pad: one sheet per step, ripped away fast, then it rests
STYLES.calendar = (root, s) => {
  backdrop(root, s, .6);
  const w = 860, h = 1040, pad = el("o", root); gsap.set(pad, { x: 540, y: 900, xPercent: -50, yPercent: -50, rotation: -2 }); const box = el("", pad, `position:relative;width:${w}px;height:${h}px`), n = Math.abs(s.to - s.from), dir = Math.sign(s.to - s.from), last = s.rest ?? s.end - .35, first = s.first ?? s.start + .12;
  for (let i = n; i >= 0; i--) {
    const e = el("near", box, `position:absolute;left:0;top:${i > 2 ? 12 : i * 5}px;width:${w}px;height:${h}px;transform-origin:20% 0`), p = el("", e, `width:100%;height:100%;background:#f2ead9 url("${art("_news").url}") center/160%;color:#1a1714;position:relative;overflow:hidden`);
    const top = el("", p, "position:absolute;left:0;right:0;top:0;height:220px;background:#b3271f;color:#f6efe0;font:118px Oswald;line-height:215px;text-align:center;letter-spacing:14px"); top.textContent = s.head || "";
    const num = String(s.from + dir * i), q = el("", p, `position:absolute;left:0;right:0;top:250px;text-align:center;font:${Math.min(560, Math.floor(100 * 800 / measure(num, "Anton", 100)))}px Anton;line-height:${h - 290}px;color:${i === n ? "#b3271f" : "#1a1714"}`); q.textContent = num;
    // the sheet on top goes first: it swings from one corner, then falls out of frame
    if (i < n) { const t = first + (last - first) * Math.pow(i / n, .8); tl.to(e, { rotation: (i % 2 ? 1 : -1) * (24 + R(i) * 40), x: (R(i * 3) - .5) * 1500, y: 1900, duration: .42, ease: "power2.in" }, t); e.style.zIndex = 50 - i; }
  }
  const bar = el("near", box, `position:absolute;left:-14px;top:-34px;width:${w + 28}px;height:62px;background:linear-gradient(#5a5148,#2a2520);z-index:60`); for (let i = 0; i < 9; i++) el("", bar, `position:absolute;left:${40 + i * 98}px;top:16px;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#8a8073 60%,#3a332c)`);
  tl.fromTo(pad, { scale: .95 }, { scale: 1.08, duration: s.b - s.a, ease: "sine.inOut", immediateRender: false }, s.a);
  words(root, s, { y: 1640, w: 900, h: 200 });
};

// 13. A crushed print opening on the desk
STYLES.crumple = (root, s) => {
  backdrop(root, s, .75);
  const a = art(s.print), box = el("o", root), k = el("lift", box), w = s.w || 1020, h = w * a.h / a.w; gsap.set(box, { x: 540, y: s.y || 860, xPercent: -50, yPercent: -50, rotation: -2 }); const hold = el("", k, `position:relative;width:${w}px;height:${h}px`);
  const f = a.urls.map(u => { const i = new Image(); i.src = u; i.style.cssText = `position:absolute;left:0;top:0;width:${w}px`; hold.append(i); return i; }), t0 = s.open ?? s.start + .1, over = s.over || .7;
  painters.push([index(root), t => { const n = Math.round(clamp((t - t0) / over) * (f.length - 1)); f.forEach((i, j) => i.style.visibility = j === n ? "inherit" : "hidden"); }]);
  tl.fromTo(box, { y: -700, rotation: -120, scale: .8 }, { y: (s.y || 860) + 60, rotation: 14, scale: 1, duration: .3, ease: "power2.in", immediateRender: false }, s.start - .16); tl.to(box, { rotation: -3, y: s.y || 860, duration: over, ease: "power1.out" }, t0 + .04); tl.to(box, { scale: 1.09, duration: Math.max(.3, s.b - t0 - over), ease: "sine.inOut" }, t0 + over);
  (s.marks || []).forEach((m, i) => ink(hold, ringPath(m.x * w, m.y * h, m.rx * w, m.ry * h, i), m.t));
  words(root, s, { y: 1640, w: 960, h: 230 });
};

// 14. A tunnel of cut card: the camera flies through one opening after another
STYLES.tunnel = (root, s) => {
  const far = pic(root, s.photo, { x: 540, y: 960, w: 2300, cls: "", still: true }), layers = [];
  (s.sheets || []).forEach((n, i) => { const e = pic(root, n, { w: 1500, cls: "lift", still: true }); layers.push({ e, z: 900 + i * 520, sheet: true, i }); });
  (s.items || []).forEach(m => { const e = pic(root, m.photo, { ...m, cls: "lift" }); show(e, m.t); if (m.out) tl.set(e, { autoAlpha: 0 }, m.out); layers.push({ e, z: m.z, m }); });
  layers.sort((p, q) => q.z - p.z).forEach((l, i) => l.e.style.zIndex = i + 1); const from = s.from ?? 0, to = s.to ?? 1700;
  painters.push([index(root), t => {
    const u = clamp((t - s.a) / (s.b - s.a)), c = from + (to - from) * (u * .75 + .25 * u * u); gsap.set(far, { scale: 1 + u * .12, rotation: -2 + 4 * u });
    layers.forEach(l => { const d = l.z - c; if (d < 60) { l.e.style.display = "none"; return; } l.e.style.display = ""; const k = 900 / d; if (l.sheet) gsap.set(l.e, { scale: k, rotation: (l.i % 2 ? 1 : -1) * (6 + u * 9), x: 540 + 30 * Math.sin(l.i * 2 + t), y: 960, opacity: clamp(d / 170) }); else { const m = l.m, fall = clamp((t - m.t) / (m.over || 1.2)); gsap.set(l.e, { scale: k, x: 540 + ((m.x + (m.dx || 0) * fall) - 540) * k, y: 960 + ((m.y + (m.dy || 0) * fall) - 960) * k, rotation: (m.r || 0) + (m.dr || 0) * fall }); } });
  }]);
  words(root, s, { y: 1690, w: 960, h: 220 }).forEach(e => e.style.zIndex = 90);
};

// 15. A two-ink poster, plates sliding into register
STYLES.riso = (root, s) => {
  root.style.background = `#efe5cf url("${art("_screen").url}") center/cover`; root.style.backgroundBlendMode = "multiply";
  const inkA = s.inks?.[0] || "#d2402f", inkB = s.inks?.[1] || "#17404d", world = el("o", root, `width:${W}px;height:${H}px`), plate = (name, color, o) => { const a = art(name), h = o.w * a.h / a.w; return el("o", world, `width:${o.w}px;height:${h}px;background:${color};-webkit-mask:url("${a.url}") 0 0/100% 100%;mix-blend-mode:multiply;left:${o.x - o.w / 2}px;top:${o.y - h / 2}px`); };
  const sun = el("o", world, `width:900px;height:900px;border-radius:50%;background:${inkA};mix-blend-mode:multiply;left:90px;top:${s.sunY || 300}px`), m = { x: 540, y: s.y || 900, w: s.w || 1120 }, knock = s.mask ? plate(s.mask, "#efe5cf", m) : null, b = plate(s.plates[1] || s.plates[0], inkB, m), a = plate(s.plates[0], inkA, m);
  if (s.sun === false) sun.style.display = "none"; const t = s.start; if (knock) { knock.style.mixBlendMode = "normal"; tl.fromTo(knock, { opacity: 0 }, { opacity: 1, duration: .2, immediateRender: false }, t + .05); } tl.fromTo(sun, { scale: .2 }, { scale: 1, duration: .5, ease: "back.out(1.3)", immediateRender: false }, t - .1); tl.fromTo(a, { x: -220, opacity: 0 }, { x: -14, opacity: .85, duration: .45, ease: "power3.out", immediateRender: false }, t); tl.fromTo(b, { x: 240, opacity: 0 }, { x: 8, y: 6, opacity: 1, duration: .5, ease: "power3.out", immediateRender: false }, t + .1);
  (s.type || []).forEach((q, i) => { const c = q.ink === "a" ? inkA : inkB, e = el("o", world, `font:${Math.floor(100 * (q.w || 1000) / measure(q.text, "Anton", 100))}px Anton;color:${c};mix-blend-mode:multiply;white-space:nowrap;line-height:1`); e.textContent = q.text; gsap.set(e, { x: 540, y: q.y, xPercent: -50, yPercent: -50, rotation: q.r || 0 }); e.R = q.r || 0; const g = el("o", world, e.style.cssText.replace(c, q.ink === "a" ? inkB : inkA)); g.textContent = q.text; gsap.set(g, { x: 551, y: q.y + 9, xPercent: -50, yPercent: -50, rotation: q.r || 0, opacity: .5 }); g.R = q.r || 0; slap(e, q.t, 1.5, 4); slap(g, q.t + .05, 1.5, 4); tl.set(g, { opacity: .5 }, q.t + .06); });
  painters.push([index(root), v => { const f = Math.floor(v * 7); world.style.translate = `${(R(f) - .5) * 5}px ${(R(f + 9) - .5) * 5}px`; }]); tl.fromTo(world, { scale: 1 }, { scale: 1.07, duration: s.b - s.a, ease: "sine.inOut", immediateRender: false }, s.a);
  words(root, s);
};
window.STYLE_NAMES = Object.keys(STYLES);
