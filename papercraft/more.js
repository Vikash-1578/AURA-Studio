// Fifteen more paper sets, for any subject. Same rules as styles.js: pictures by name, times in seconds.
"use strict";
const TEX = c => `background-color:${c};background-image:url("${art("_grain").url}");background-size:1080px 1920px;background-blend-mode:multiply;`;
const at = (e, x, y, r = 0) => { gsap.set(e, { x, y, xPercent: -50, yPercent: -50, rotation: r }); Object.assign(e, { X: x, Y: y, R: r }); return e; };
const piece = (parent, w, h, css = "", cls = "lift") => { const e = el("o", parent), k = el(cls, e, `position:relative;width:${w}px;height:${h}px;${css}`); e.K = k; return e; };
const shot = (parent, name, x, y, w, h, css = "") => el("", parent, `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;background:#ddd url("${art(name).url}") center/cover;${css}`);
const write = (e, t, d = .5) => tl.fromTo(e, { clipPath: "inset(-20% 100% -20% -4%)" }, { clipPath: "inset(-20% -4% -20% -4%)", duration: d, ease: "none" }, t);
const svg = (parent, inner, css = "") => { const v = document.createElementNS(NS, "svg"); v.setAttribute("width", W); v.setAttribute("height", H); v.style.cssText = css; v.innerHTML = inner; parent.append(v); return v; };
const jag = (n, seed, a = 14) => [...Array(n)].map((_, i) => (R(i * 7 + seed) - .5) * a);
const postmark = (parent, text, x, y, r = -12) => { const e = at(el("o", parent, "width:300px;height:300px;opacity:.78"), x, y, r); e.innerHTML = `<svg width="300" height="300" style="position:absolute"><g fill="none" stroke="#2b2f3a" stroke-width="7"><circle cx="120" cy="150" r="112"/><circle cx="120" cy="150" r="80" stroke-width="4"/>${[96, 126, 156, 186].map(v => `<path d="M236 ${v}q32 -22 64 0t64 0t64 0"/>`).join("")}</g></svg>`; text.split("\n").forEach((l, i, z) => el("", e, `position:absolute;left:20px;width:200px;top:${150 - z.length * 21 + i * 42}px;text-align:center;font:38px/42px Oswald;color:#2b2f3a`).textContent = l); return e; };
const stampOf = (parent, name, x, y, w, r = 4) => { const h = w * 1.24, e = at(piece(parent, w, h, "background:radial-gradient(circle,transparent 7px,#f5efe0 7.5px) -11px -11px/22px 22px;padding:0", "near"), x, y, r); el("", e.K, "position:absolute;inset:11px;background:#f5efe0"); shot(e.K, name, 24, 24, w - 48, h - 48); return e; };

// 16. A toy theatre of coloured paper with cut-outs on sticks
STYLES.stage = (root, s) => {
  root.style.backgroundImage = `url("${art(s.card).url}")`; const c = s.colours || ["#e2674a", "#f0a93b", "#3f8f7a", "#23606e"];
  const rays = at(el("o", root), 540, 760); rays.innerHTML = `<svg>${[...Array(18)].map((_, i) => `<path d="M0 0L${Math.cos(i * .349) * 1700} ${Math.sin(i * .349) * 1700}L${Math.cos(i * .349 + .17) * 1700} ${Math.sin(i * .349 + .17) * 1700}Z" fill="#fff" opacity=".13"/>`).join("")}</svg>`; tl.fromTo(rays, { rotation: 0 }, { rotation: 16, duration: s.b - s.a, ease: "none" }, s.a);
  const hill = (y, amp, seed, colour, i) => { let d = `M-80 2000L-80 ${y}`; for (let x = -80; x <= 1160; x += 40) d += `L${x} ${y + Math.sin(x / 170 + seed) * amp + Math.sin(x / 60 + seed * 3) * amp * .16}`; const h = el("o", root); h.append(svg(h, `<path d="${d}L1160 2000Z" fill="${colour}"/>`, "filter:drop-shadow(0 -8px 9px #0006)")); tl.fromTo(h, { y: 900 }, { y: 0, duration: .5, ease: "back.out(1.2)", immediateRender: false }, s.start + i * .1); return h; };
  const layers = [[1180, 70, 1], [1360, 60, 3], [1530, 50, 5], [1690, 40, 8]], slots = placed(s.items, [{ x: 540, y: 720, w: 560, layer: 1 }, { x: 250, y: 420, w: 330, layer: 0 }, { x: 830, y: 1080, w: 380, layer: 2 }]);
  layers.forEach(([y, a, z], i) => {
    slots.filter(m => m.layer === i).forEach((m, j) => { const g = el("o", root); el("lift", g, `position:absolute;left:${m.x - 11}px;top:${m.y}px;width:22px;height:1500px;background:linear-gradient(90deg,#b98a54,#e8c08a,#a97b48)`); pic(g, m.photo, { x: m.x, y: m.y, w: m.w, r: m.r || 0 }); show(g, m.t); tl.fromTo(g, { y: 1500 }, { y: 0, duration: .55, ease: "back.out(1.3)", immediateRender: false }, m.t); g.style.transformOrigin = `${m.x}px 1900px`; tl.fromTo(g, { rotation: -2.4 }, { rotation: 2.4, duration: .62, repeat: 7, yoyo: true, ease: "sine.inOut", immediateRender: false }, m.t); });
    hill(y, a, z, c[i % c.length], i);
  });
  words(root, s, { y: 1640, w: 940, h: 230 });
};

// 17. Posters pasted on a wall; the top one comes off in strips
STYLES.wall = (root, s) => {
  backdrop(root, s, .7); const slots = [{ x: 200, y: 420, w: 640, r: -7 }, { x: 900, y: 1500, w: 660, r: 6 }, { x: 860, y: 380, w: 560, r: 4 }];
  placed(s.items, slots).forEach((m, i) => { const e = pic(root, m.photo, { ...m, cls: "near" }); enter(e, m, i); });
  const w = 900, h = 1240, under = at(piece(root, w, h, "", "near"), 540, 940, 1); shot(under.K, s.print, 0, 0, w, h);
  const top = at(piece(root, w, h, "", ""), 540, 940, 1), n = 5, t0 = s.tear || s.start + 1.1;
  for (let i = 0; i < n; i++) { const L = jag(13, i, 34), Q = jag(13, i + 1, 34), x0 = i * 100 / n, x1 = (i + 1) * 100 / n, pts = L.map((v, j) => `${i ? x0 + v / 9 : 0}% ${j * 100 / 12}%`).concat(Q.map((v, j) => `${i < n - 1 ? x1 + v / 9 : 100}% ${j * 100 / 12}%`).reverse()).join(","), g = el("", top.K, "position:absolute;inset:0;filter:drop-shadow(0 6px 8px #0007)"), back = el("", g, `position:absolute;inset:0;clip-path:polygon(${pts})`); shot(back, s.cover, 0, 0, w, h);
    const t = t0 + [2, 0, 4, 1, 3][i] * .17; g.style.transformOrigin = `${(x0 + x1) / 2}% 100%`; if (i !== (s.keep ?? 4)) { tl.to(g, { rotationX: -62, transformPerspective: 2200, filter: "drop-shadow(0 6px 8px #0007) brightness(1.25)", duration: .34, ease: "power2.in" }, t); tl.to(g, { y: 1500, rotation: (R(i) - .5) * 50, duration: .3, ease: "power2.in" }, t + .3); } }
  words(root, s, { y: 1680, w: 960, h: 230 });
};

// 18. A flip book: the subject moves a little on every page
STYLES.flipbook = (root, s) => {
  backdrop(root, s, .6); const w = 900, h = 1240, pad = at(piece(root, w, h, ""), 540, 880, -2); for (let i = 9; i > 0; i--) el("", pad.K, `position:absolute;left:${i * 2}px;top:${i * 4}px;width:${w}px;height:${h}px;${TEX("#f4ecd9")}border-bottom:2px solid #0003`);
  const leaf = () => { const p = el("", pad.K, `position:absolute;inset:0;${TEX("#f6efde")}overflow:hidden;transform-origin:50% 0`); const f = el("", p, "position:absolute;left:36px;top:110px;right:36px;bottom:36px;overflow:hidden"); shot(f, s.print, 0, 0, w - 72, h - 146); const q = pic(f, s.thing, { x: 414, y: 700, w: s.width || 300, cls: "", still: true }); p.Q = q; return p; };
  const below = leaf(), over = leaf(), from = s.from ?? 1200, to = s.to ?? 160, t0 = s.start + .15, step = .1333, n = Math.max(2, Math.floor((s.end - t0 - .1) / step)), Y = i => from + (to - from) * Math.pow(i / n, 1.6), X = i => 414 + (s.across || 0) * (Math.pow(i / n, 1.6) - .5), num = el("", pad.K, "position:absolute;right:46px;top:34px;font:46px Elite;color:#5b4d3a");
  for (let i = 0; i < n; i++) { const t = t0 + i * step; tl.set(below.Q, { y: Y(i + 1), x: X(i + 1) }, t); tl.set(over.Q, { y: Y(i), x: X(i) }, t); tl.set(num, { textContent: i + 1 }, t); tl.fromTo(over, { rotationX: 0, transformPerspective: 1900, filter: "brightness(1)" }, { rotationX: 118, filter: "brightness(.72)", duration: step * .96, ease: "power1.in", immediateRender: false }, t); }
  el("", pad.K, "position:absolute;left:0;top:-14px;width:100%;height:64px;background:#8f2f28;border-radius:6px;box-shadow:0 6px 9px #0006"); [180, 450, 720].forEach(x => el("", pad.K, `position:absolute;left:${x - 24}px;top:12px;width:48px;height:9px;border-radius:5px;background:#ddd;box-shadow:0 2px 2px #0008`));
  words(root, s, { y: 1690, w: 940, h: 230 });
};

// 19. A bar chart of cut paper
STYLES.bars = (root, s) => {
  root.style.backgroundImage = `url("${art(s.card).url}")`; const n = s.bars.length, top = Math.max(...s.bars.map(b => b.value)), base = 1560, room = 1000, w = Math.min(380, 860 / n - 40), gap = 960 / n;
  for (let i = 0; i <= 5; i++) el("", root, `position:absolute;left:60px;top:${base - room * i / 5}px;width:960px;border-top:4px dashed #ffffff40`);
  s.bars.forEach((b, i) => {
    const x = 60 + gap * (i + .5), h = room * b.value / top, g = el("o", root, `left:${x - w / 2}px;top:${base - h}px;width:${w}px;height:${h}px;overflow:visible`), k = el("lift", g, "position:absolute;inset:0"), v = el("", k, `position:absolute;inset:0;overflow:hidden;clip-path:polygon(${jag(9, i, 3).map((q, j) => `${j * 12.5}% ${1 + q / 3}%`).join(",")},100% 100%,0 100%);${TEX(b.colour || "#d8553f")}`); jitter.push([k, .5]);
    if (b.photo) { const q = pic(v, b.photo, { x: w / 2, y: h / 2 + 10, w: b.w || w * .7, cls: "near", still: true }); if (b.fill) { q.remove(); shot(v, b.photo, 16, 26, w - 32, h - 42); } }
    show(g, b.t); tl.fromTo(g, { y: h + 420 }, { y: 0, duration: .7, ease: "back.out(1.15)", immediateRender: false }, b.t);
    const num = at(el("o", root, "font:120px Anton;color:#fff;white-space:nowrap;text-shadow:0 6px 0 #0003"), x, base - h - 90), o = { v: 0 }, put = () => num.textContent = Math.round(o.v).toLocaleString("en-US") + (s.unit || ""); put(); show(num, b.t + .2); tl.to(o, { v: b.value, duration: .7, ease: "power2.out", onUpdate: put }, b.t + .2);
  });
  el("", root, `position:absolute;left:0;top:${base}px;width:1080px;height:400px;${TEX(s.floor || "#2b2622")}box-shadow:0 -10px 20px #0006`);
  s.bars.forEach((b, i) => { const e = label(root, b.name, { x: 60 + gap * (i + .5), y: base + 90, w: gap - 30, h: 130, r: i % 2 ? 1.5 : -1.5 }); slap(e, b.t + .1); });
  words(root, s, { y: 230, w: 900, h: 210 });
};

// 20. A paper wheel that turns pictures past a window
STYLES.wheel = (root, s) => {
  // The hub sits below the frame, so each picture fills the window and the next one swings in whole.
  const n = s.items.length * Math.max(1, Math.round(9 / s.items.length)), cx = 540, cy = 2700, rad = 1830, disc = at(el("o", root, "width:2px;height:2px"), cx, cy);
  const spoke = i => el("", disc, `position:absolute;left:1px;top:1px;width:0;height:0;transform:rotate(${i * 360 / n}deg)`);
  for (let i = 0; i < n; i++) el("", spoke(i), `position:absolute;left:-1300px;top:${-rad - 900}px;width:2600px;height:1900px;${TEX("#efe4cb")}`);
  for (let i = 0; i < n; i++) shot(spoke(i), s.items[i % s.items.length].photo, -500, -rad - 600, 1000, 1200);
  const turn = i => -i * 360 / n; tl.fromTo(disc, { rotation: 45 }, { rotation: 0, duration: .5, ease: "back.out(1.1)", immediateRender: false }, s.start - .1); s.items.forEach((m, i) => { if (i) tl.to(disc, { rotation: turn(i), duration: .5, ease: "back.inOut(1.1)" }, m.t); });
  const hole = "M80 380Q540 190 1000 380L945 1390Q540 1270 135 1390Z", cover = el("o", root); svg(cover, `<path fill-rule="evenodd" fill="${s.colour || "#1f5f6b"}" d="M-50-50H1130V1970H-50Z${hole}"/><path d="${hole}" fill="none" stroke="#f5ecd8" stroke-width="12"/>`, "filter:drop-shadow(0 14px 16px #000a)");
  s.items.forEach((m, i) => { if (!m.text) return; const e = label(root, m.text, { x: 540, y: 1560, w: 900, h: 220, r: i % 2 ? 1.5 : -1.5 }); slap(e, m.t + .3, 1.4); if (s.items[i + 1]) tl.set(e, { autoAlpha: 0 }, s.items[i + 1].t); });
  words(root, s, { y: 1640, w: 940, h: 220, tone: "amber" });
};

// 21. A cardboard box theatre with real depth
STYLES.diorama = (root, s) => {
  root.style.cssText += TEX("#5a4632"); const c = el("fill", root, "transform-origin:50% 48%"), boxed = el("", c, "position:absolute;left:80px;top:250px;width:920px;height:1240px;overflow:hidden;background:#111"); tl.fromTo(c, { scale: .86 }, { scale: 1.06, duration: s.b - s.a, ease: "sine.inOut", immediateRender: false }, s.a);
  const slide2 = (e, depth) => tl.fromTo(e, { x: `-=${depth}` }, { x: `+=${depth * 2}`, duration: s.b - s.a, ease: "sine.inOut", immediateRender: false }, s.a);
  slide2(pic(boxed, s.photo, { x: 460, y: 560, w: 1240, cls: "", still: true }), 14);
  placed(s.items, [{ x: 330, y: 560, w: 560 }, { x: 640, y: 760, w: 460 }]).forEach((m, i) => { const g = el("o", boxed); const e = pic(g, m.photo, { ...m, still: true }); if (m.rise !== false) { gsap.set(g, { transformOrigin: `${m.x}px ${m.y + e.Ht / 2}px`, transformPerspective: 1400 }); show(g, m.t); tl.fromTo(g, { rotationX: -88 }, { rotationX: 0, duration: .45, ease: "back.out(1.7)", immediateRender: false }, m.t); } slide2(e, 26 + i * 22); });
  el("", boxed, "position:absolute;inset:0;box-shadow:inset 0 60px 90px #000b,inset 60px 0 70px #0008,inset -60px 0 70px #0008,inset 0 -30px 60px #0007");
  const f = svg(c, `<path fill-rule="evenodd" fill="#c0935a" d="M-300-300H1400V2300H-300Z M80 250L540 244L1000 250L1003 900L1000 1490L540 1494L80 1490L77 900Z"/><path fill="none" stroke="#8b6536" stroke-width="16" stroke-dasharray="9 7" d="M80 250H1000V1490H80Z"/><path fill="none" stroke="#e0b67c" stroke-width="5" d="M66 236H1014V1504H66Z"/>`, "filter:drop-shadow(0 18px 22px #000c)"); for (let i = 0; i < 12; i++) el("", c, `position:absolute;left:${-60 + i * 104}px;top:-40px;width:3px;height:2050px;background:#0000000d`).style.clipPath = "polygon(0 0,100% 0,100% 14%,0 14%,0 76%,100% 76%,100% 100%,0 100%)";
  [[70, 170, -38], [900, 170, 38]].forEach(([x, y, r]) => el("", c, `position:absolute;left:${x}px;top:${y}px;width:170px;height:54px;background:#e9dcb2b8;transform:rotate(${r}deg);box-shadow:0 3px 5px #0004`));
  words(root, s, { y: 1660, w: 920, h: 220 });
};

// 22. A sheet folded in three that opens to the picture
STYLES.fold = (root, s) => {
  backdrop(root, s, .55); const w = 940, h = 1320, p = h / 3, g = at(el("o", root, `width:${w}px;height:${h}px;perspective:2600px`), 540, 900, -1.5), a = art(s.print), bg = i => `background:url("${a.url}") 0 ${-i * p}px/${w}px ${h}px`;
  const panel = i => { const e = el("", g, `position:absolute;left:0;top:${i * p}px;width:${w}px;height:${p + 1}px;transform-style:preserve-3d`), f = el("", e, `position:absolute;inset:0;${bg(i)};backface-visibility:hidden`), b = el("", e, `position:absolute;inset:0;${TEX(s.colour || "#e9dcc0")}backface-visibility:hidden;transform:rotateX(180deg)`); el("", f, `position:absolute;inset:0;background:linear-gradient(${i % 2 ? "#0000 82%,#0003" : "#fff2,#0000 20%"})`); if (s.title) el("", b, `position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:${fit(s.title, "Playfair", w * .9, 260)}px Playfair;color:#3a2f22`).textContent = i === 0 ? s.title : ""; return e; };
  const mid = panel(1), low = panel(2), up = panel(0); g.style.filter = "drop-shadow(0 16px 18px #0007)"; low.style.transformOrigin = "50% 0"; up.style.transformOrigin = "50% 100%";
  const t0 = s.open || s.start + .5; gsap.set(low, { rotationX: 179 }); gsap.set(up, { rotationX: -180 }); g.X = 540; g.Y = 900; g.R = -1.5;
  tl.fromTo(g, { y: 2300, rotation: 12 }, { y: 900, rotation: -1.5, duration: .4, ease: "power3.out", immediateRender: false }, s.start - .15); tl.to(up, { rotationX: 0, duration: .5, ease: "back.out(1.2)" }, t0); tl.to(low, { rotationX: 0, duration: .5, ease: "back.out(1.2)" }, t0 + .42); tl.to(g, { scale: 1.07, rotation: 1, duration: Math.max(.2, s.b - t0 - .9), ease: "sine.inOut" }, t0 + .9);
  words(root, s, { y: 1680, w: 940, h: 220 });
};

// 23. A comic page built panel by panel
STYLES.comic = (root, s) => {
  const page = el("fill", root, `${TEX("#f7f0df")}transform-origin:50% 45%`); tl.fromTo(page, { scale: 1 }, { scale: 1.05, duration: s.b - s.a, ease: "none" }, s.a);
  const grid = [["4% 11%", "96% 9%", "96% 41%", "4% 45%"], ["4% 47%", "50% 45%", "44% 94%", "4% 94%"], ["52% 45%", "96% 43%", "96% 94%", "46% 94%"]], box = [[40, 170, 1000, 700], [40, 860, 510, 950], [490, 820, 550, 990]];
  s.items.forEach((m, i) => { const q = grid[i % 3], g = el("fill", page), k = el("fill", g, `clip-path:polygon(${q.join(",")});background:#151313`), [x, y, w, h] = box[i % 3], im = shot(k, m.photo, x, y, w, h, `background-size:cover;background-position:${m.focus || "center"};filter:contrast(1.45) saturate(1.5)`); el("", k, `position:absolute;inset:0;background:radial-gradient(circle,#0000 34%,${m.dots || "#1d3f8f66"} 38%) 0 0/13px 13px;mix-blend-mode:multiply`); const pts = q.map(p => p.split(" ").map((v, j) => parseFloat(v) * (j ? 19.2 : 10.8)).join(",")).join(" "); svg(g, `<polygon points="${pts}" fill="none" stroke="#151313" stroke-width="13" stroke-linejoin="round"/>`); show(g, m.t); g.style.transformOrigin = `${x + w / 2}px ${y + h / 2}px`; tl.fromTo(g, { scale: 1.5, rotation: i % 2 ? 7 : -7 }, { scale: 1, rotation: 0, duration: .22, ease: "back.out(1.8)", immediateRender: false }, m.t); tl.fromTo(im, { scale: 1.02 }, { scale: 1.16, duration: s.b - m.t, ease: "none", immediateRender: false }, m.t);
    if (m.text) { const c = el("o", page, `font:56px Oswald;background:#ffd94a;border:6px solid #151313;padding:8px 22px 12px;color:#151313;white-space:nowrap`); c.textContent = m.text; gsap.set(c, { x: x + 34, y: i ? y + h - 130 : y + 36 }); show(c, m.t + .15); } });
  if (s.bubble) { const b = s.bubble, e = at(el("o", page, "width:620px"), b.x || 700, b.y || 660, 0), lines = b.text.split("\n"); e.innerHTML = `<svg style="left:0;top:0"><path d="M310 ${lines.length * 84 + 60}C-60 ${lines.length * 84 + 60} -60 0 310 0S680 ${lines.length * 84 + 60} 330 ${lines.length * 84 + 60}L230 ${lines.length * 84 + 130}Z" fill="#fff" stroke="#151313" stroke-width="9"/></svg>`; lines.forEach((l, i) => el("", e, `position:relative;text-align:center;font:${Math.min(72, Math.floor(100 * 470 / Math.max(...lines.map(q => measure(q, "Anton", 100)))))}px/84px Anton;color:#151313;top:${28}px`).textContent = l); show(e, b.t); tl.fromTo(e, { scale: .2 }, { scale: 1, duration: .28, ease: "back.out(2.2)", immediateRender: false }, b.t); }
  words(root, s, { y: 1760, w: 940, h: 170 });
};

// 24. Sticky notes that make one picture
STYLES.mosaic = (root, s) => {
  root.style.backgroundImage = `url("${art(s.card).url}")`; const c = s.columns || 6, r = s.rows || 8, z = 166, x0 = 540 - c * z / 2, y0 = (s.y || 890) - r * z / 2, a = art(s.print), t0 = s.start + .1, over = s.over || 1.5, tint = ["#ffe14d", "#ff9ec4", "#8fe0ff", "#b6f07a"], cam = el("fill", root); tl.fromTo(cam, { scale: 1.12 }, { scale: 1, duration: s.b - s.a, ease: "sine.out" }, s.a);
  [...Array(c * r).keys()].sort((p, q) => R(p + 3) - R(q + 3)).forEach((n, k) => { const i = n % c, j = Math.floor(n / c), e = at(el("o", cam, `width:${z - 6}px;height:${z - 6}px;background:url("${a.url}") ${-i * z}px ${-j * z}px/${c * z}px ${r * z}px;filter:brightness(${s.light || 1});box-shadow:3px 12px 12px -4px #0008`), x0 + (i + .5) * z, y0 + (j + .5) * z, (R(n + 11) - .5) * 7); el("", e, `position:absolute;inset:0;background:${tint[(i * 3 + j) % 4]};mix-blend-mode:${s.blend || "multiply"};opacity:${s.tint ?? .4}`); el("", e, "position:absolute;inset:0;background:linear-gradient(#0002,#0000 18%,#0000 70%,#fff3)"); slap(e, t0 + over * k / (c * r), 1.9, 20, .2); });
  words(root, s, { y: 1700, w: 940, h: 220 });
};

// 25. An index card with numbered steps
STYLES.recipe = (root, s) => {
  backdrop(root, s, .7); const card = at(piece(root, 990, 1420, `${TEX("#fbf5e6")}border-radius:18px;overflow:hidden`), 540, 930, -1.4), k = card.K; jitter.push([k, .5]);
  for (let i = 0; i < 12; i++) el("", k, `position:absolute;left:0;top:${300 + i * 98}px;width:100%;height:3px;background:#7fb2d8`); el("", k, "position:absolute;left:0;top:206px;width:100%;height:5px;background:#d8483e");
  el("", k, `position:absolute;left:60px;top:52px;font:${Math.min(130, Math.floor(100 * 870 / measure(s.title, "Playfair", 100)))}px Playfair;color:#26221c;white-space:nowrap`).textContent = s.title;
  if (s.print) { const p = at(piece(k, 370, 340, "background:#fff", "near"), s.printX || 735, 1225, 5); shot(p.K, s.print, 16, 16, 338, 308); slap(p, s.printAt || s.start + .3); }
  s.steps.forEach((m, i) => { const y = 296 + i * 196, b = at(el("o", k, `width:112px;height:112px;border-radius:50%;background:${m.colour || ["#d8483e", "#e8a33d", "#2f8f83", "#3b6ea5"][i % 4]};color:#fff;font:74px/108px Anton;text-align:center`), 122, y + 64); b.textContent = i + 1; slap(b, m.t, 2, 20, .2); const w = el("", k, `position:absolute;left:206px;top:${y + 4}px;font:${Math.min(116, Math.floor(100 * 740 / measure(m.text, "Hand", 100)))}px/120px Hand;color:#26303c;white-space:nowrap`); w.textContent = m.text; write(w, m.t + .1, .45); });
  slide(card, s.start - .15, 0, 1900, .4, 7); words(root, s, { y: 1740, w: 900, h: 180 });
};

// 26. A travel journal: ticket, stamp, postmark, tape and a photo
STYLES.journal = (root, s) => {
  root.style.cssText += TEX(s.colour || "#d9bf92"); el("fill", root, "background:repeating-linear-gradient(0deg,#0000 0 58px,#0001 58px 61px),repeating-linear-gradient(90deg,#0000 0 58px,#0001 58px 61px)"); const cam = el("fill", root); tl.fromTo(cam, { scale: 1.08, rotation: -1.2 }, { scale: 1, rotation: .6, duration: s.b - s.a, ease: "sine.inOut" }, s.a);
  placed(s.items, [{ x: 480, y: 640, w: 800, r: -4 }, { x: 800, y: 1180, w: 470, r: 7 }]).forEach((m, i) => { const h = m.h || m.w * .8, e = at(piece(cam, m.w, h, "background:#fbf7ec", "near"), m.x, m.y, m.r); shot(e.K, m.photo, 20, 20, m.w - 40, h - 40); el("", e.K, `position:absolute;left:${m.w / 2 - 110}px;top:-34px;width:220px;height:66px;background:#f1d98acc;transform:rotate(-3deg);clip-path:polygon(0 0,3% 20%,0 40%,3% 60%,0 80%,3% 100%,97% 100%,100% 80%,97% 60%,100% 40%,97% 20%,100% 0)`); enter(e, m, i); });
  if (s.ticket) { const q = s.ticket, e = at(piece(cam, 700, 300, `${TEX("#e9694c")}clip-path:path("M0 0H700V110A40 40 0 0 0 700 190V300H0V190A40 40 0 0 0 0 110Z")`), q.x || 380, q.y || 1240, q.r || -8); el("", e.K, "position:absolute;left:520px;top:0;height:300px;border-left:6px dashed #fff8"); el("", e.K, "position:absolute;left:60px;top:34px;font:42px Oswald;color:#fff;letter-spacing:4px").textContent = q.kicker || "ADMIT ONE"; el("", e.K, `position:absolute;left:60px;top:96px;font:${Math.floor(Math.min(120, 100 * 430 / measure(q.text, "Anton", 100)))}px Anton;color:#fff;white-space:nowrap`).textContent = q.text; el("", e.K, "position:absolute;left:536px;top:88px;width:160px;text-align:center;font:92px Anton;color:#fff").textContent = q.side || "1"; slide(e, q.t, -1300, 200, .4, -14); }
  if (s.stamp) { const e = stampOf(cam, s.stamp.photo, s.stamp.x || 870, s.stamp.y || 330, 270, 6); slap(e, s.stamp.t); const p = postmark(cam, s.stamp.text || "", (s.stamp.x || 870) - 130, (s.stamp.y || 330) + 90); slap(p, s.stamp.t + .35, 2.2); }
  (s.notes || []).forEach(m => write(hand(cam, m.text, { x: 540, y: 1560, size: 120, ...m }), m.t, m.over || .5)); words(root, s, { y: 1700, w: 940, h: 220 });
};

// 27. An envelope that opens and lets the pictures out
STYLES.envelope = (root, s) => {
  backdrop(root, s, .6); const c = s.colour || "#d9b98a", g = el("o", root), w = 960, h = 640, x = 60, y = 1120; el("lift", g, `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;${TEX(c)}filter:brightness(.62) drop-shadow(0 26px 24px #000a)`);
  const flap = el("", g, `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:400px;transform-origin:50% 0`), fl = el("", flap, `position:absolute;inset:0;${TEX(c)}clip-path:polygon(0 0,100% 0,54% 96%,50% 100%,46% 96%)`); el("", fl, "position:absolute;inset:0;background:linear-gradient(#0000 40%,#0003)");
  const out = placed(s.items, [{ x: 330, y: 640, w: 560, r: -11 }, { x: 760, y: 660, w: 560, r: 10 }, { x: 540, y: 560, w: 640, r: -2 }]).map(m => { const hh = m.h || m.w * 1.2, e = at(piece(g, m.w, hh, "background:#fbf7ec", "near"), m.x, m.y, m.r); shot(e.K, m.photo, 22, 22, m.w - 44, hh - 44); show(e, m.t); tl.fromTo(e, { x: 540, y: 1480, rotation: 0, scale: .82 }, { x: 540, y: 820, rotation: m.r / 2, scale: .92, duration: .28, ease: "power2.out", immediateRender: false }, m.t); tl.to(e, { x: m.x, y: m.y, rotation: m.r, scale: 1, duration: .3, ease: "back.out(1.3)" }, m.t + .28); return e; });
  const front = el("lift", g, `position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px`); el("", front, `position:absolute;inset:0;${TEX(c)}clip-path:polygon(0 0,50% 56%,100% 0,100% 100%,0 100%)`); svg(front, `<path d="M0 ${h}L${w * .44} ${h * .5}M${w} ${h}L${w * .56} ${h * .5}" stroke="#0003" stroke-width="5"/>`);
  const t0 = s.open || s.start + .3; gsap.set(flap, { zIndex: 5, transformPerspective: 1800 }); tl.fromTo(flap, { rotationX: 0 }, { rotationX: 180, duration: .36, ease: "power2.inOut" }, t0); tl.set(flap, { zIndex: 0 }, t0 + .18); out.forEach(e => e.style.zIndex = 2); front.style.zIndex = 3; g.firstChild.style.zIndex = 1;
  tl.fromTo(g, { y: 1300 }, { y: 0, duration: .38, ease: "back.out(1.1)", immediateRender: false }, s.start - .15); words(root, s, { y: 1530, w: 820, h: 210 });
};

// 28. A postcard: the picture, then the written side
STYLES.postcard = (root, s) => {
  backdrop(root, s, .6); const w = 1000, h = 1360, g = at(el("o", root, "width:0;height:0"), 540, 900, -3), f = el("", g, `position:absolute;left:${-w / 2}px;top:${-h / 2}px;width:${w}px;height:${h}px;background:#fbf7ec;backface-visibility:hidden;box-shadow:0 30px 50px #000a`), b = el("", g, `position:absolute;left:${-w / 2}px;top:${-h / 2}px;width:${w}px;height:${h}px;${TEX("#f8f0dc")}backface-visibility:hidden;box-shadow:0 30px 50px #000a`); shot(f, s.print, 34, 34, w - 68, h - 68);
  if (s.title) el("", f, `position:absolute;left:70px;bottom:80px;font:${Math.min(210, Math.floor(100 * 830 / measure(s.title, "Bowlby", 100)))}px Bowlby;color:#fff;-webkit-text-stroke:5px #1c2a3a;paint-order:stroke;text-shadow:0 10px 0 #1c2a3a;white-space:nowrap`).textContent = s.title;
  gsap.set(b, { rotationY: 180 }); const t = s.turn || (s.start + s.end) / 2; [[f, 0, -180], [b, 180, 0]].forEach(([e, p, q]) => tl.fromTo(e, { rotationY: p, transformPerspective: 2400 }, { rotationY: q, duration: .5, ease: "power2.inOut" }, t));
  if (s.stamp) { stampOf(b, s.stamp.photo, 800, 230, 280, 3); const p = postmark(b, s.stamp.text || "", 560, 250, -9); slap(p, t + .5, 2); } el("", b, "position:absolute;left:70px;top:470px;width:860px;border-top:5px solid #7a6a52");
  (s.notes || []).forEach((m, i) => { const e = el("", b, `position:absolute;left:80px;top:${560 + i * 230}px;font:${Math.min(150, Math.floor(100 * 840 / measure(m.text, "Hand", 100)))}px Hand;color:#1d3d73;white-space:nowrap`); e.textContent = m.text; write(e, m.t, m.over || .4); });
  tl.fromTo(g, { y: -900, rotation: 16 }, { y: 900, rotation: -3, duration: .42, ease: "back.out(1.1)", immediateRender: false }, s.start - .12); tl.to(g, { rotation: 1.5, scale: 1.03, duration: s.b - s.start - .4, ease: "sine.inOut" }, s.start + .35); words(root, s, { y: 1720, w: 940, h: 200 });
};

// 29. A scroll that rolls open down the frame
STYLES.scroll = (root, s) => {
  backdrop(root, s, .5); const w = 900, top = 250, full = 1330, t0 = s.open || s.start + .2, d = s.over || 1.1, sheet = el("", root, `position:absolute;left:${540 - w / 2}px;top:${top}px;width:${w}px;height:${full}px;${TEX("#e8d2a2")}box-shadow:inset 70px 0 60px -40px #8a5f2a88,inset -70px 0 60px -40px #8a5f2a88`);
  if (s.title) el("", sheet, `position:absolute;left:0;width:100%;top:70px;text-align:center;font:${Math.min(170, Math.floor(100 * 760 / measure(s.title, "Abril", 100)))}px Abril;color:#4a2c12`).textContent = s.title; shot(sheet, s.print, 70, s.title ? 290 : 80, w - 140, full - (s.title ? 400 : 190), "filter:sepia(.38) contrast(1.08);border:6px solid #6b431c");
  const roller = (y, parent) => { const e = at(el("o", parent, `width:${w + 60}px;height:104px;border-radius:52px;background:linear-gradient(#fff3d2,#e2c58c 30%,#a97d3e 78%,#6f4b1e);box-shadow:0 20px 24px #0009`), 540, y); [-1, 1].forEach(k => el("", e, `position:absolute;top:18px;${k < 0 ? "left" : "right"}:-64px;width:84px;height:68px;border-radius:34px;background:linear-gradient(#b0713a,#5c3211)`)); return e; };
  roller(top, root); const low = roller(top + 60, root); tl.fromTo(sheet, { clipPath: `inset(0 0 ${full - 50}px 0)` }, { clipPath: "inset(0 0 0px 0)", duration: d, ease: "power2.inOut" }, t0); tl.fromTo(low, { y: top + 50 }, { y: top + full, duration: d, ease: "power2.inOut" }, t0); words(root, s, { y: 1740, w: 900, h: 190 });
};

// 30. Stickers that leave their sheet and land on the page
STYLES.stickers = (root, s) => {
  backdrop(root, s, .75); const sheet = at(piece(root, 960, 1560, `${TEX(s.colour || "#f2efe6")}border-radius:30px`), 540, 900, 2), k = sheet.K; el("", k, "position:absolute;inset:26px;border:5px dashed #0002;border-radius:18px"); tl.fromTo(sheet, { x: 1700, rotation: 18 }, { x: 540, rotation: 2, duration: .36, ease: "power3.out", immediateRender: false }, s.start - .15);
  placed(s.items, [{ x: 300, y: 470, w: 470, r: -9 }, { x: 790, y: 520, w: 420, r: 9 }, { x: 330, y: 1130, w: 430, r: 7 }, { x: 780, y: 1180, w: 440, r: -7 }]).forEach((m, i) => { const ghost = pic(k, m.photo, { x: m.x - 60, y: m.y - 120, w: m.w * .8, cls: "", still: true }); ghost.K.style.cssText += "filter:brightness(0);opacity:.1"; const e = pic(root, m.photo, { ...m, cls: "near", still: true }), big = m.scale || 1; hide(e); tl.set(e, { autoAlpha: 1 }, m.t); tl.fromTo(e, { scale: .8, rotation: 0, x: m.x, y: m.y }, { scale: 1.5, rotation: m.r - 12, y: m.y - 130, duration: .16, ease: "power2.out", immediateRender: false }, m.t); tl.to(e, { scale: big, rotation: m.r, y: m.y, duration: .16, ease: "power3.in" }, m.t + .16);
    const mask = `url("${art(m.photo).url}") 0 0/100% 100%`, shine = el("", e.K, `position:absolute;inset:0;mask:${mask};background:linear-gradient(115deg,#fff0 42%,#ffffffb8 50%,#fff0 58%) 0 0/300% 100%`); tl.fromTo(shine, { backgroundPosition: "130% 0" }, { backgroundPosition: "-30% 0", duration: .6, ease: "none" }, m.t + .3); });
  words(root, s, { y: 1650, w: 940, h: 240 });
};
