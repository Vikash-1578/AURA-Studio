# Building pages: 8 prompts

Look `tech-web`. Building web pages. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `boxmodel`

Content, padding, border, margin. **The moment for it:** Spacing on a page confuses beginners.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-web`, style `boxmodel`: Content, padding, border, margin.
- The moment for it: Spacing on a page confuses beginners. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Padding, border and margin in pixels. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Teaching layout at the same time.
- Must have: `photo`, `box`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-web",
 "step": 30,
 "credits": {
  "code.jpg": {
   "title": "Lines of code (Unsplash)",
   "author": "Artem Sapegin sapegin",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lines_of_code_(Unsplash).jpg"
  }
 },
 "pictures": {"code": {"make": "photo", "file": "code.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "boxmodel",
   "start": 0,
   "end": 3.2,
   "photo": "code",
   "title": "EVERY BOX HAS FOUR",
   "box": {"padding": 90, "border": 60, "margin": 90}
  }
 ]
}
```

</details>

## `flex`

Boxes lining up. **The moment for it:** Boxes should line up.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-web`, style `flex`: Boxes lining up.
- The moment for it: Boxes should line up. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four settings to walk through. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Settings that look the same with three boxes.
- Must have: `photo`, `rows`. It also reads: `count` (normally 3), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 4.0 s. The tested scene holds 4 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-web",
 "step": 30,
 "credits": {
  "macro.jpg": {
   "title": "Macro laptop coding (Unsplash)",
   "author": "Marc Mueller seven11nash",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Macro_laptop_coding_(Unsplash).jpg"
  }
 },
 "pictures": {"macro": {"make": "photo", "file": "macro.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "flex",
   "start": 0,
   "end": 4.0,
   "photo": "macro",
   "title": "MOVE THE BOXES",
   "rows": ["flex-start", "center", "space-between", "space-evenly"]
  }
 ]
}
```

</details>

## `grid`

Boxes on a grid. **The moment for it:** A page is planned in columns and rows.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-web`, style `grid`: Boxes on a grid.
- The moment for it: A page is planned in columns and rows. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The grid size and three to five areas. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Areas that overlap.
- Must have: `photo`, `size`, `items`. It also reads: `css` (normally "display: grid;"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 4 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-web",
 "step": 30,
 "credits": {
  "colour.jpg": {
   "title": "Colorful code (Unsplash)",
   "author": "Markus Spiske markusspiske",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Colorful_code_(Unsplash).jpg"
  }
 },
 "pictures": {"colour": {"make": "photo", "file": "colour.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "grid",
   "start": 0,
   "end": 3.2,
   "photo": "colour",
   "title": "",
   "size": [4, 4],
   "items": [
    {"name": "HEADER", "at4": [0, 0, 4, 1]},
    {"name": "MENU", "at4": [0, 1, 1, 2]},
    {"name": "PAGE", "at4": [1, 1, 3, 2]},
    {"name": "FOOTER", "at4": [0, 3, 4, 1]}
   ]
  }
 ]
}
```

</details>

## `responsive`

One page on three screens. **The moment for it:** One page fits every screen.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-web`, style `responsive`: One page on three screens.
- The moment for it: One page fits every screen. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One wide photograph or page picture. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A picture with small text.
- Must have: `photo`, `print`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-web",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "phone.jpg": {
   "title": "Iphone, macbook and smartphone on a table (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Iphone,_macbook_and_smartphone_on_a_table_(Unsplash).jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "phone": {"make": "photo", "file": "phone.jpg", "tone": "colour"}
 },
 "scenes": [{"style": "responsive", "start": 0, "end": 3.4, "photo": "desk", "print": "phone", "title": "ONE PAGE"}]
}
```

</details>

## `regex`

A pattern finding its matches. **The moment for it:** A pattern finds what you need.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-web`, style `regex`: A pattern finding its matches.
- The moment for it: A pattern finds what you need. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The pattern and three or four lines, some without a match. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Patterns you have not run.
- Must have: `photo`, `pattern`, `rows`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 4 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-web",
 "step": 30,
 "credits": {
  "monitor.jpg": {
   "title": "Code on computer monitor (Unsplash)",
   "author": "Markus Spiske markusspiske",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Code_on_computer_monitor_(Unsplash).jpg"
  }
 },
 "pictures": {"monitor": {"make": "photo", "file": "monitor.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "regex",
   "start": 0,
   "end": 3.4,
   "photo": "monitor",
   "title": "",
   "pattern": "[0-9]{4}",
   "rows": ["Born in 2003", "Call 98 times", "From 1999 to 2024", "No numbers here"]
  }
 ]
}
```

</details>

## `json`

Data becoming a table. **The moment for it:** Data is only names and values.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-web`, style `json`: Data becoming a table.
- The moment for it: Data is only names and values. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A small value with one list inside. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Deep nesting.
- Must have: `photo`, `value`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-web",
 "step": 30,
 "credits": {
  "macro.jpg": {
   "title": "Macro laptop coding (Unsplash)",
   "author": "Marc Mueller seven11nash",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Macro_laptop_coding_(Unsplash).jpg"
  }
 },
 "pictures": {"macro": {"make": "photo", "file": "macro.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "json",
   "start": 0,
   "end": 3.4,
   "photo": "macro",
   "title": "",
   "value": {"name": "Asha", "age": 19, "city": "Jaipur", "skills": ["Python", "SQL"]}
  }
 ]
}
```

</details>

## `sandwich`

A page's layers lifted. **The moment for it:** HTML, CSS and JavaScript each have a job.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-web`, style `sandwich`: A page's layers lifted.
- The moment for it: HTML, CSS and JavaScript each have a job. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four layers with three words each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than one page.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 3 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-web",
 "step": 30,
 "credits": {
  "phone.jpg": {
   "title": "Iphone, macbook and smartphone on a table (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Iphone,_macbook_and_smartphone_on_a_table_(Unsplash).jpg"
  }
 },
 "pictures": {"phone": {"make": "photo", "file": "phone.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "sandwich",
   "start": 0,
   "end": 3.4,
   "photo": "phone",
   "title": "",
   "items": [
    {"name": "HTML", "text": "the bones"},
    {"name": "CSS", "text": "the clothes"},
    {"name": "JS", "text": "the muscles"}
   ]
  }
 ]
}
```

</details>

## `status`

What 200, 404 and 500 mean. **The moment for it:** What 404 and its relatives mean.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-web`, style `status`: What 200, 404 and 500 mean.
- The moment for it: What 404 and its relatives mean. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three codes with a plain sentence each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Rare codes.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.8 s. The tested scene holds 3 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-web",
 "step": 30,
 "credits": {
  "network.jpg": {
   "title": "Raspberry Pi 4 on a network switch",
   "author": "RAIL P (RAIL.PHOTOGRAPHY)",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Raspberry_Pi_4_on_a_network_switch.jpg"
  }
 },
 "pictures": {"network": {"make": "photo", "file": "network.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "status",
   "start": 0,
   "end": 3.8,
   "photo": "network",
   "title": "",
   "items": [
    {"name": "OK", "code": 200, "text": "Here is your page"},
    {"name": "NOT FOUND", "code": 404, "text": "No page at this address"},
    {"name": "SERVER ERROR", "code": 500, "text": "The fault is on their side"}
   ]
  }
 ]
}
```

</details>
