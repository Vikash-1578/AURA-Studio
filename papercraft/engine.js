// Shared paper vocabulary. A style builds its set from these and never touches the clock:
// everything is on one paused timeline, so any frame can be drawn on its own.
"use strict";
const W = 1080, H = 1920;
const STYLES = {};
const tl = gsap.timeline({ paused: true });
// A set may start its entrance just before its scene. In the first scene that is before zero, where a timeline cannot go
for (const k of ["set", "to", "from", "fromTo"]) { const f = tl[k].bind(tl); tl[k] = (...a) => { const n = a.length - 1; if (typeof a[n] === "number") a[n] = Math.max(0, a[n]); return f(...a); }; }
const jitter = [], painters = [];
let ART = {}, BRIEF = {};
const R = n => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); };
const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const el = (cls = "", parent, css = "") => { const e = document.createElement("div"); e.className = cls; e.style.cssText = css; if (parent) parent.append(e); return e; };
const art = name => { const a = ART[name]; if (!a) throw Error("No such picture in the brief: " + name); return a; };

// A picture held at its centre. The outer box is what the timeline moves; the inner one
// takes the hand-made wobble, so the two never fight.
function pic(parent, name, { x = 540, y = 960, w, r = 0, cls = "lift", still = false, css = "" } = {}) {
  const a = art(name), e = el("o", parent), k = el(cls, e), i = new Image();
  i.src = a.url; w = w || a.w; i.style.cssText = `width:${w}px;` + css; k.append(i);
  gsap.set(e, { x, y, xPercent: -50, yPercent: -50, rotation: r });
  Object.assign(e, { X: x, Y: y, Wd: w, Ht: w * a.h / a.w, R: r, K: k, I: i });
  if (!still) jitter.push([k, 1]);
  return e;
}
// Letters as a reader counts them: a Hindi letter keeps its vowel sign
const letters = text => [...new Intl.Segmenter("hi", { granularity: "grapheme" }).segment(text)].map(g => g.segment);
const ruler = document.createElement("canvas").getContext("2d");
function measure(text, font, size, spacing = 0) { ruler.font = `${size}px ${font}`; return ruler.measureText(text).width + spacing * text.length; }
function fit(text, font, w, h, spacing = 2) { return Math.floor(Math.min(h * (/[\u0900-\u097f]/.test(text) ? .54 : .74), 100 * (w * .88) / (measure(text, font, 100) + spacing * text.length))); }
// Words on a torn label. The type is sized to the label, so it can never run off it.
const TONES = { paper: ["_paper", "#1a1714"], red: ["_red", "#f6efe0"], amber: ["_amber", "#1a1714"], black: ["_black", "#f3ead8"] };
function label(parent, text, { x = 540, y = 1600, w = 860, h = 210, r = -2, tone = "paper", font = "Anton" } = {}) {
  const [bg, ink] = TONES[tone] || TONES.paper, e = el("o", parent), k = el("lift", e);
  const s = el("strip", k, `width:${w}px;height:${h}px;color:${ink};background-image:url("${art(bg).url}");font:${fit(text, font, w, h)}px ${font};letter-spacing:2px`);
  s.append(document.createElement("span")); s.firstChild.textContent = text;
  gsap.set(e, { x, y, xPercent: -50, yPercent: -50, rotation: r }); e.R = r; e.X = x; e.Y = y; e.S = s.firstChild; jitter.push([k, .8]);
  return e;
}
function hand(parent, text, { x, y, size = 84, r = -3, color = "#26303c", font = "Hand" } = {}) {
  const e = el("o", parent, `font:${size}px ${font};color:${color};white-space:nowrap;line-height:1`); e.textContent = text;
  gsap.set(e, { x, y, xPercent: -50, yPercent: -50, rotation: r }); e.R = r; return e;
}
const hide = e => tl.set(e, { autoAlpha: 0 }, 0);
const show = (e, t) => { hide(e); tl.set(e, { autoAlpha: 1 }, t); };
function slap(e, t, from = 1.7, turn = 8, d = .26) { show(e, t); tl.fromTo(e, { scale: from, rotation: e.R + turn }, { scale: 1, rotation: e.R, duration: d, ease: "back.out(1.6)", immediateRender: false }, t); }
function drop(e, t, d = .42) { show(e, t); tl.fromTo(e, { y: e.Y - 1700, rotation: e.R + 24 }, { y: e.Y, rotation: e.R, duration: d, ease: "back.out(1.1)", immediateRender: false }, t); }
function slide(e, t, dx = 1500, dy = 0, d = .5, turn = 10) { show(e, t); tl.fromTo(e, { x: e.X + dx, y: e.Y + dy, rotation: e.R + turn }, { x: e.X, y: e.Y, rotation: e.R, duration: d, ease: "power3.out", immediateRender: false }, t); }
function enter(e, item, i) { const k = item.enter || "slap", t = item.t; if (k === "drop") drop(e, t); else if (k === "left") slide(e, t, -1500); else if (k === "right") slide(e, t); else if (k === "rise") slide(e, t, 0, 1700, .5, 7); else if (k === "none") show(e, t); else slap(e, t, 1.7, i % 2 ? -9 : 9); }
const drift = (e, a, b, { x = 0, y = 0, z = 0, r = 0 }) => tl.fromTo(e, { x: `-=${x / 2}`, y: `-=${y / 2}` }, { x: `+=${x}`, y: `+=${y}`, scale: 1 + z, rotation: `+=${r}`, duration: b - a, ease: "sine.inOut", immediateRender: false }, a);
const push = (e, a, b, { x = 0, y = 0, z = 0 }, ease = "sine.inOut") => tl.fromTo(e, { x: e.X - x / 2, y: e.Y - y / 2, scale: 1 }, { x: e.X + x / 2, y: e.Y + y / 2, scale: 1 + z, duration: b - a, ease, immediateRender: false }, a);
// Labels listed under "words". count animates a figure, out removes a label again.
function words(parent, s, base = {}) {
  return (s.words || []).map(w => {
    const e = label(parent, w.count ? (w.prefix || "") + w.count[1].toLocaleString("en-US") : w.text, { ...base, ...w });
    slap(e, w.t, w.tone === "red" ? 2.1 : 1.6);
    if (w.count) { const o = { v: w.count[0] }; const put = () => e.S.textContent = (w.prefix || "") + Math.round(o.v).toLocaleString("en-US"); put(); tl.to(o, { v: w.count[1], duration: w.over || 1, ease: "power2.inOut", onUpdate: put }, w.t + .1); }
    if (w.out) tl.set(e, { autoAlpha: 0 }, w.out);
    return e;
  });
}
const NS = "http://www.w3.org/2000/svg";
function ink(parent, d, t, { color = "#c8302a", width = 13, over = .36, cap = "round" } = {}) {
  let v = parent.querySelector(":scope>svg.ink"); if (!v) { v = document.createElementNS(NS, "svg"); v.setAttribute("class", "ink"); v.setAttribute("width", 1); v.setAttribute("height", 1); parent.append(v); }
  const p = document.createElementNS(NS, "path"); p.setAttribute("d", d); p.setAttribute("fill", "none"); p.setAttribute("stroke", color); p.setAttribute("stroke-width", width); p.setAttribute("stroke-linecap", cap); p.setAttribute("stroke-linejoin", "round"); v.append(p);
  const n = p.getTotalLength(); gsap.set(p, { strokeDasharray: n + 2, strokeDashoffset: n + 2, opacity: 0 }); tl.set(p, { opacity: 1 }, t); tl.to(p, { strokeDashoffset: 0, duration: over, ease: "power1.inOut" }, t); return p;
}
const ringPath = (x, y, rx, ry, seed = 1) => { let d = ""; for (let i = 0; i <= 44; i++) { const a = -2.3 + i * .158, k = 1 + .05 * Math.sin(a * 2.1 + seed) + i * .0022; d += (i ? "L" : "M") + (x + Math.cos(a) * rx * k).toFixed(1) + " " + (y + Math.sin(a) * ry * k).toFixed(1); } return d; };
const linePath = (x0, y0, x1, y1, seed = 1) => { let d = `M${x0} ${y0}`; for (let i = 1; i <= 6; i++) d += `L${x0 + (x1 - x0) * i / 6} ${y0 + (y1 - y0) * i / 6 + (R(i + seed) - .5) * 14}`; return d; };
const backdrop = (root, s, dim = 1) => { if (s.card) root.style.backgroundImage = `url("${art(s.card).url}")`; if (!s.photo) return null; const a = art(s.photo), w = Math.max(W * 1.16, H * 1.16 * a.w / a.h); const p = pic(root, s.photo, { x: s.photoX || 540, y: s.photoY || 960, w, cls: "", still: true }); p.I.style.filter = `brightness(${s.dim || dim})`; push(p, s.a, s.b, { x: s.panX ?? 40, y: s.panY ?? 0, z: .05 }); return p; };

window.boot = async (brief, pictures) => {
  BRIEF = brief; ART = pictures;
  // The sets name eight typefaces. A brief's own choice takes over the name, so every set and every measure follows.
  const swapped = brief.faces || {}, css = document.styleSheets[0];
  for (let i = css.cssRules.length - 1; i >= 0; i--) { const c = css.cssRules[i]; if (c instanceof CSSFontFaceRule && swapped[c.style.getPropertyValue("font-family").replace(/["']/g, "")]) css.deleteRule(i); }
  for (const [name, rows] of Object.entries(swapped)) for (const f of rows) document.fonts.add(await new FontFace(name, `url("${f.url}")`, f.range ? { unicodeRange: f.range } : {}).load());
  // Spacing would cut the line that joins Hindi letters
  if (/[\u0900-\u097f]/.test(JSON.stringify(brief.scenes))) css.insertRule("*{letter-spacing:0!important}", css.cssRules.length);
  await Promise.all(["Anton", "Elite", "Hand", "Playfair", "Abril", "Bowlby", "Oswald", "Old"].map(f => document.fonts.load("40px " + f)));
  if ([...document.fonts].some(f => f.status !== "loaded")) throw Error("A papercraft font did not load");
  if (window.before) await window.before(brief, pictures);
  brief.scenes.forEach((s, i) => {
    const root = el("scene", document.body); root.id = "s" + i;
    if (brief.only && !brief.only.includes(i)) return;
    if (!STYLES[s.style]) throw Error("Unknown paper style: " + s.style);
    // a and b run a little past the cut on both sides, because a tear shows both scenes
    s.a = Math.max(0, s.start - .25); s.b = s.end + .35;
    STYLES[s.style](root, s);
    if (s.tag && window.caseTag) window.caseTag(root, s.tag);
    else if (s.tag) { const e = label(root, s.tag, { x: 40 + 30 + s.tag.length * 13, y: 96, w: 70 + s.tag.length * 26, h: 78, r: -1.5, tone: "black", font: "Oswald" }); e.style.zIndex = 99; }
  });
  await Promise.all([...document.images].map(i => i.decode()));
  tl.set({}, {}, brief.duration + 1);
  return true;
};
window.seek = (n, t) => {
  const step = BRIEF.step || 15; t = Math.floor(t * step + 1e-3) / step + 1e-4;
  tl.seek(t, false);
  document.querySelectorAll(".scene").forEach((e, i) => e.style.visibility = i === n ? "visible" : "hidden");
  const f = Math.floor(t * 10);
  jitter.forEach(([k, a], i) => k.style.transform = `translate(${(R(i * 9 + f) - .5) * 5 * a}px,${(R(i * 5 + f + 50) - .5) * 5 * a}px) rotate(${(R(i * 3 + f + 90) - .5) * .9 * a}deg)`);
  painters.forEach(([i, draw]) => { if (i === n) draw(t); });
};
