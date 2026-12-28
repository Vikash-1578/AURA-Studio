// Eight sets taken from paper crafts: coiling, cutting, weaving, marbling, folding and pressing.
"use strict";
const paint = (root, draw) => painters.push([+root.id.slice(1), draw]);
const over = (t, a, d) => clamp((t - a) / d), soft = v => v * v * (3 - 2 * v);
const TINTS = ["#e2553f", "#f0a93b", "#2f8f83", "#24577a", "#f3e9d2", "#d9789a"];

// 31. Quilling: strips roll up into coils around the subject
STYLES.quill = (root, s) => {
  root.style.backgroundImage = `url("${art(s.card).url}")`; const c = s.colours || TINTS, cx = s.x || 540, cy = s.y || 780, list = [], keep = (s.width || 620) / 2, a = art(s.print), kh = keep * a.h / a.w;
  for (let i = 0; i < 900 && list.length < 64; i++) { const r = 46 + R(i + 3) * 104, x = R(i * 3) * 1140 - 30, y = 190 + R(i * 5 + 1) * 1330, dx = (x - cx) / (keep + r * .8), dy = (y - cy) / (kh + r * .8); if (dx * dx + dy * dy > .92 && list.every(q => Math.hypot(q.x - x, q.y - y) > (q.r + r) * .93)) list.push({ x, y, r, i }); }
  list.sort((p, q) => Math.hypot(p.x - cx, p.y - cy) - Math.hypot(q.x - cx, q.y - cy));
  const g = el("fill", root, "filter:drop-shadow(6px 11px 6px #0007)"), v = svg(g, ""); const d0 = s.start, span = s.over || 1.5;
  list.forEach((q, k) => { const turns = q.r / 15, dir = k % 2 ? 1 : -1, n = Math.ceil(turns * 22), drop2 = R(k + 70) > .6; let d = ""; for (let j = 0; j <= n; j++) { const e = j / n, r = q.r * (1 - e * .93), an = dir * e * turns * 6.283 + R(k) * 6, sq = drop2 ? 1 - .35 * Math.max(0, Math.cos(an)) : 1; d += (j ? "L" : "M") + (q.x + Math.cos(an) * r * sq).toFixed(1) + " " + (q.y + Math.sin(an) * r).toFixed(1); }
    [[c[k % c.length], 11], ["#ffffff66", 3]].forEach(([col, w]) => { const p = document.createElementNS(NS, "path"); p.setAttribute("d", d); p.setAttribute("fill", "none"); p.setAttribute("stroke", col); p.setAttribute("stroke-width", w); p.setAttribute("stroke-linejoin", "round"); v.append(p); const L = p.getTotalLength(); gsap.set(p, { strokeDasharray: L + 2, strokeDashoffset: L + 2 }); tl.to(p, { strokeDashoffset: 0, duration: .5, ease: "power1.out" }, d0 + span * k / list.length); }); });
  const m = pic(root, s.print, { x: cx, y: cy, w: keep * 2 }); slap(m, s.start + .05, 1.4); words(root, s, { y: 1670, w: 940, h: 230 });
};

// 32. Kirigami: one cut sheet opens and its blocks stand up
STYLES.kirigami = (root, s) => {
  root.style.cssText += TEX(s.colour || "#c9513f"); const stage = el("o", root, "width:900px;height:900px;perspective:2400px;perspective-origin:50% -20%"); gsap.set(stage, { x: 90, y: 330 });
  const cam = el("", stage, "position:absolute;inset:0;transform-style:preserve-3d"), face = (parent, css) => el("", parent, `position:absolute;backface-visibility:hidden;${css}`), a = art(s.print), paper = "#fbf7ec";
  const wall = el("", cam, `position:absolute;left:0;top:0;width:900px;height:900px;${TEX(paper)}box-shadow:0 0 60px #0005`); shot(wall, s.print, 30, 30, 840, 840); const floor = el("", cam, `position:absolute;left:0;top:900px;width:900px;height:760px;transform-origin:50% 0;${TEX(paper)}`), shade = el("", floor, "position:absolute;inset:0;background:linear-gradient(#0006,#0001 70%)");
  const cols = s.blocks || [[40, 180, 430, 300], [230, 150, 640, 200], [390, 190, 330, 420], [590, 130, 560, 260], [730, 140, 390, 370]], parts = cols.map(([x, w, h, z]) => ({ x, w, h, z, front: face(cam, `left:${x}px;top:${900 - h}px;width:${w}px;height:${h}px;background:url("${art(s.second || s.print).url}") ${-x}px ${-(900 - h)}px/900px 900px;box-shadow:inset 0 0 0 5px ${paper}`), top: face(cam, `left:${x}px;top:${900 - h}px;width:${w}px;height:10px;transform-origin:50% 0;background:${paper}`), side: [0, 1].map(q => face(cam, `left:${x + q * w}px;top:${900 - h}px;width:10px;height:${h}px;transform-origin:0 50%;background:${q ? "#cfc6b2" : "#e6decb"};backface-visibility:visible`)) }));
  paint(root, t => { const p = soft(over(t, s.start + .15, s.over || 1.1)), sway = Math.sin((t - s.start) * 1.1) * 15; cam.style.transform = `translateZ(-420px) rotateX(${-20 * p - 2}deg) rotateY(${sway * p}deg)`; floor.style.transform = `rotateX(${90 * p}deg)`; shade.style.opacity = p; parts.forEach(b => { const z = Math.max(1, b.z * p); b.front.style.transform = `translateZ(${z}px)`; b.top.style.height = z + "px"; b.top.style.transform = "rotateX(90deg)"; b.side.forEach(q => { q.style.width = z + "px"; q.style.transform = "rotateY(-90deg)"; }); }); });
  words(root, s, { y: 1650, w: 940, h: 230 });
};

// 33. Marbling: colours swirl on water, then the paper lifts the pattern off
STYLES.marble = (root, s) => {
  const c = document.createElement("canvas"); c.width = 270; c.height = 480; c.style.cssText = "position:absolute;inset:0;width:1080px;height:1920px"; root.append(c); const g = c.getContext("2d"), im = g.createImageData(270, 480), pal = (s.colours || ["#123a5a", "#f1e7cf", "#d8553f", "#e8a33d", "#1f7f7a", "#f1e7cf"]).map(h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16)));
  paint(root, t => { const q = (t - s.start) * .55 + .35, grow = 6 + 15 * soft(over(t, s.start - .2, 1.2)); for (let y = 0, k = 0; y < 480; y++) for (let x = 0; x < 270; x++, k += 4) { let u = x / 135 - 1, v = y / 135 - 1.7; for (let i = 1; i < 4; i++) { const w = u; u += .42 / i * Math.sin(i * 1.7 * v + q * 1.3 + i); v += .42 / i * Math.cos(i * 1.9 * w - q + i * 2); } const f = Math.hypot(u, v) * grow * .42 + .35 * Math.sin(u * 3), n = Math.floor(f), e = f - n, a = pal[n % pal.length], z = e < .1 ? .72 : 1; im.data[k] = a[0] * z; im.data[k + 1] = a[1] * z; im.data[k + 2] = a[2] * z; im.data[k + 3] = 255; } g.putImageData(im, 0, 0); });
  el("fill", root, "background:radial-gradient(ellipse at 35% 20%,#fff5,#0000 40%),linear-gradient(#0000 60%,#0006)"); const e = at(piece(root, 760, 1010, `${TEX("#f8f1e0")}padding:0`), 540, 860, -3); shot(e.K, s.print, 34, 34, 692, 942); const t = s.lift || s.start + .55; show(e, t); tl.fromTo(e, { scale: .82, y: 900, filter: "brightness(.55) blur(5px)" }, { scale: 1, y: 860, filter: "brightness(1) blur(0px)", duration: .6, ease: "power2.out", immediateRender: false }, t); words(root, s, { y: 1640, w: 940, h: 230 });
};

// 34. Two photographs cut into strips and woven together
STYLES.weave = (root, s) => {
  root.style.cssText += TEX(s.colour || "#2c3f4f"); const c = s.columns || 6, r = s.rows || 8, w = 150, X = 540 - c * w / 2, Y = (s.y || 850) - r * w / 2, A = art(s.print).url, B = art(s.second).url, cell = (parent, url, i, j, x, y, dark) => el("", parent, `position:absolute;left:${x}px;top:${y}px;width:${w - 5}px;height:${w - 5}px;background:linear-gradient(${dark ? "90deg" : "0deg"},#0007,#0000 16%,#0000 84%,#0007),url("${url}") ${-i * w}px ${-j * w}px/${c * w}px ${r * w}px;background-size:auto,${c * w}px ${r * w}px`);
  const back = el("fill", root), front = el("fill", root), t0 = s.start - .1, d = s.over || 1.5;
  for (let i = 0; i < c; i++) { const g = el("o", back, "filter:drop-shadow(0 6px 6px #0006)"); for (let j = 0; j < r; j++) cell(g, B, i, j, X + i * w, Y + j * w, false); tl.fromTo(g, { y: -1700 }, { y: 0, duration: .34, ease: "power3.out", immediateRender: false }, t0 + i * .05); }
  for (let j = 0; j < r; j++) { const g = el("o", front, "filter:drop-shadow(0 7px 6px #0009)"), side = j % 2 ? 1 : -1, t = t0 + .4 + (d - .4) * j / r; for (let i = 0; i < c; i++) if ((i + j) % 2) cell(g, A, i, j, X + i * w, Y + j * w, true); show(g, t); tl.fromTo(g, { x: side * 1150 }, { x: 0, duration: .32, ease: "power2.out", immediateRender: false }, t); }
  words(root, s, { y: 1640, w: 940, h: 230 });
};

// 35. Cut-paper banners on a string
STYLES.bunting = (root, s) => {
  root.style.backgroundImage = `url("${art(s.card).url}")`; if (s.photo) backdrop(root, s, .8); const c = s.colours || ["#e23f6d", "#f5a623", "#20a39e", "#7a4fc4", "#ef5b3a", "#2f80d0"], w = 330, h = 430;
  const cut = () => { let p = `M0 0H${w}V${h - 40}`; for (let i = 6; i > 0; i--) p += `Q${(i - .5) * w / 6} ${h + 30} ${(i - 1) * w / 6} ${h - 40}`; p += "Z"; const dot = (x, y, r) => p += `M${x - r} ${y}a${r} ${r} 0 1 0 ${2 * r} 0a${r} ${r} 0 1 0 ${-2 * r} 0Z`, gem = (x, y, r) => p += `M${x} ${y - r}L${x + r * .6} ${y}L${x} ${y + r}L${x - r * .6} ${y}Z`; for (let i = 0; i < 9; i++) gem(26 + i * 34.7, 30, 15); for (let i = 0; i < 16; i++) { const a = i * .3927; gem(w / 2 + Math.cos(a) * 143, 205 + Math.sin(a) * 143, 13); } for (let i = 0; i < 6; i++) dot((i + .5) * w / 6, h - 48, 12); return p; };
  s.items.forEach((m, i) => { const row = Math.floor(i / 3), col = i % 3, x = 180 + col * 360, y = 250 + row * 560 + (col === 1 ? 34 : 0), e = el("o", root, `width:${w}px;height:${h}px;transform-origin:50% 0`), k = el("near", e, "position:absolute;inset:0"); svg(k, `<path fill-rule="evenodd" fill="${c[i % c.length]}" fill-opacity=".94" d="${cut()}"/>`); shot(k, m.photo, w / 2 - 116, 89, 232, 232, `border-radius:50%;border:9px solid ${c[i % c.length]}`); gsap.set(e, { x: x - w / 2, y }); e.X = x - w / 2; e.Y = y; show(e, m.t); tl.fromTo(e, { y: y - 700 }, { y, duration: .4, ease: "back.out(1.4)", immediateRender: false }, m.t); paint(root, t => { const q = Math.max(0, t - m.t); e.style.rotate = `${Math.sin(q * 3.1 + i) * (2.2 + 9 * Math.exp(-q * 2.4))}deg`; k.style.transform = `perspective(900px) rotateX(${Math.sin(q * 2.3 + i * 2) * 9}deg)`; }); });
  for (let r = 0; r < Math.ceil(s.items.length / 3); r++) ink(root, `M-20 ${222 + r * 560}Q540 ${300 + r * 560} 1100 ${222 + r * 560}`, s.start - .2, { color: "#f4ead2", width: 8, over: .4 }); words(root, s, { y: 1600, w: 940, h: 230 });
};

// 36. Coloured sheets cut away one by one until the photograph shows
STYLES.cutaway = (root, s) => {
  const f = pic(root, s.print, { x: s.photoX || 540, y: s.photoY || 930, w: (s.zoom || 1) * Math.max(1180, 2000 * art(s.print).w / art(s.print).h), cls: "", still: true }); push(f, s.a, s.b, { z: .1 }); const c = s.colours || ["#17384a", "#1f6f78", "#e0a03a", "#d8553f", "#f1e4c8"], n = c.length, t0 = s.start - .05, d = s.over || 1.6;
  const hole = (r, k) => { let p = ""; for (let i = 0; i <= 90; i++) { const a = i / 90 * 6.2832, q = r * (1 + .1 * Math.sin(a * 3 + k * 1.3) + .06 * Math.sin(a * 5 - k * 2)); p += (i ? "L" : "M") + (540 + Math.cos(a) * q * .94).toFixed(1) + " " + ((s.y || 860) + Math.sin(a) * q * 1.32).toFixed(1); } return p + "Z"; };
  c.forEach((col, k) => { const g = el("lift", root, "position:absolute;inset:0"), v = svg(g, `<path fill-rule="evenodd" fill="${col}"/><path fill="none" stroke="#ffffff55" stroke-width="5"/>`), [a, b] = v.children, full2 = 390 + k * 62; paint(root, t => { const q = soft(over(t, t0 + d * .6 * (n - 1 - k) / n, d * .55)), r = 1 + full2 * q, h = hole(r, k); a.setAttribute("d", "M-60-60H1140V1980H-60Z" + (q > .002 ? h : "")); b.setAttribute("d", q > .002 ? h : ""); }); });
  words(root, s, { y: 1660, w: 940, h: 230 });
};

// 37. A folded paper star that opens in front of the picture
STYLES.star = (root, s) => {
  backdrop(root, s, .7); const n = 12, rad = 560, cx = 540, cy = s.y || 860, step = 360 / n, wrap = el("o", root); gsap.set(wrap, { x: cx, y: cy }); const an = step * Math.PI / 180, P = (r, k) => `${(Math.sin(an * k) * r).toFixed(1)} ${(-Math.cos(an * k) * r).toFixed(1)}`;
  // Half a cut wedge; every other one is its mirror, as folding makes them
  const wedge = `M${P(150, 0)}L${P(150, 1)}L${P(rad * .72, 1)}L${P(rad * .82, .62)}L${P(rad * .9, .8)}L${P(rad, 0)}Z M${P(210, .25)}L${P(300, .25)}L${P(330, .75)}L${P(230, .8)}Z M${P(350, 0)}L${P(410, .45)}L${P(470, 0)}Z M${P(360, 1)}L${P(395, .72)}L${P(425, 1)}Z`;
  const parts = [...Array(n)].map((_, i) => { const g = el("o", wrap), v = document.createElementNS(NS, "svg"); v.setAttribute("width", 1); v.setAttribute("height", 1); v.innerHTML = `<path fill-rule="evenodd" fill="${i % 2 ? "#f1ecde" : "#fffdf6"}" d="${wedge}"/>`; g.append(v); g.style.filter = "drop-shadow(0 7px 7px #0007)"; g.style.transformOrigin = "0 0"; return g; }), core = el("", wrap, `position:absolute;left:-168px;top:-168px;width:336px;height:336px;border-radius:50%;border:14px solid #fffdf6;background:url("${art(s.print).url}") center/cover;box-shadow:0 12px 22px #0009`);
  paint(root, t => { const p = soft(over(t, s.start + .15, s.over || 1.3)), all = n * p; parts.forEach((g, i) => { const k = Math.min(i, all), flip = i % 2 ? -1 : 1, base = k * step + (i % 2 ? step : 0); g.style.transform = `rotate(${base + (t - s.start) * 7}deg) scaleX(${flip})`; g.style.zIndex = n - i; }); core.style.transform = `scale(${soft(over(t, s.start + .9, .4)).toFixed(3)})`; core.style.zIndex = 40; const q = soft(over(t, s.start - .2, .35)); wrap.style.scale = .7 + .3 * q; });
  words(root, s, { y: 1640, w: 940, h: 230 });
};

// 38. A picture pressed into blank paper, shown by the light alone
STYLES.emboss = (root, s) => {
  root.style.cssText += TEX(s.colour || "#e9e3d4"); const e = pic(root, s.print, { x: 540, y: s.y || 860, w: s.width || 900, cls: "", still: true }), t = s.press || s.start + .55; show(e, t); push(e, s.a, s.b, { z: .06 });
  const lamp = el("fill", root, "mix-blend-mode:multiply"); paint(root, q => { const k = over(q, s.start, s.end - s.start); lamp.style.background = `radial-gradient(circle at ${10 + 80 * k}% ${22 + 14 * k}%,#fff 12%,#cfc6b4 62%,#8f8676)`; });
  const plate = at(el("o", root, "width:1010px;height:1250px;border-radius:26px;background:linear-gradient(135deg,#dfe2e4,#8d9296 45%,#c9cdd0 60%,#6d7276);box-shadow:0 50px 70px #0009,inset 0 0 0 12px #ffffff40"), 540, s.y || 860); [[60, 60], [950, 60], [60, 1190], [950, 1190]].forEach(([x, y]) => el("", plate, `position:absolute;left:${x - 24}px;top:${y - 24}px;width:48px;height:48px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#777 60%,#333)`));
  tl.fromTo(plate, { y: -900, scale: 1.18 }, { y: s.y || 860, scale: 1, duration: .32, ease: "power3.in", immediateRender: false }, t - .32); tl.to(plate, { y: -1000, scale: 1.18, duration: .42, ease: "power2.in" }, t + .16); words(root, s, { y: 1640, w: 940, h: 230, tone: "black" });
};
