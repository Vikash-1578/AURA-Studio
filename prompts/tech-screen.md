# Screen recordings: 11 prompts

Look `tech-screen`. Screen recordings and tutorials. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `clickzoom`

The camera rushes in where you click. **The moment for it:** A tutorial step is a click in the right place.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `clickzoom`: The camera rushes in where you click.
- The moment for it: A tutorial step is a click in the right place. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sharp screenshot and one to three points in fractions. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small screenshots; they blur when enlarged.
- Must have: `photo`, `print`, `items`. It also reads: `zoom` (normally 2.1), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 2 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "clickzoom",
   "start": 0,
   "end": 3.4,
   "photo": "desk",
   "title": "WATCH THE CLICK",
   "items": [
    {"name": "ADD A TASK", "x": 0.9, "y": 0.055, "t": 0.6},
    {"name": "CHECK YOUR STREAK", "x": 0.88, "y": 0.21, "t": 1.9}
   ],
   "print": "page",
   "file": "Study Tracker"
  }
 ]
}
```

</details>

## `cursor`

A big cursor with a trail. **The moment for it:** The way across a page matters.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `cursor`: A big cursor with a trail.
- The moment for it: The way across a page matters. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A screenshot and two to four stops in order. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Stops that lie on top of each other.
- Must have: `photo`, `print`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 3 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "cursor",
   "start": 0,
   "end": 3.2,
   "photo": "desk",
   "title": "FOLLOW THE CURSOR",
   "items": [
    {"name": "TASKS", "x": 0.09, "y": 0.22, "t": 0.6},
    {"name": "HOURS", "x": 0.53, "y": 0.2, "t": 1.4},
    {"name": "NEW TASK", "x": 0.9, "y": 0.055, "t": 2.2}
   ],
   "print": "page",
   "file": "Study Tracker"
  }
 ]
}
```

</details>

## `keys`

Keys pressed, large. **The moment for it:** A shortcut saves time.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `keys`: Keys pressed, large.
- The moment for it: A shortcut saves time. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two or three keys and what they do. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Shortcuts that differ by system, without saying which.
- Must have: `photo`, `print`, `press`. It also reads: `does`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 3 `press`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "keys",
   "start": 0,
   "end": 2.8,
   "photo": "desk",
   "title": "ONE SHORTCUT",
   "press": ["CTRL", "SHIFT", "T"],
   "does": "BRINGS BACK THE CLOSED TAB",
   "print": "page",
   "file": "Study Tracker"
  }
 ]
}
```

</details>

## `spot`

Everything dark but one part. **The moment for it:** Only one part of a busy page matters.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `spot`: Everything dark but one part.
- The moment for it: Only one part of a busy page matters. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A screenshot and one or two boxes in fractions. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Covering private data; use blur.
- Must have: `photo`, `print`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 2 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "spot",
   "start": 0,
   "end": 3.0,
   "photo": "desk",
   "title": "ONLY THIS MATTERS",
   "items": [
    {"name": "YOUR TOTALS", "box": [0.24, 0.12, 0.97, 0.29], "t": 0.4},
    {"name": "TODAY'S WORK", "box": [0.24, 0.31, 0.97, 0.78], "t": 1.6}
   ],
   "print": "page",
   "file": "Study Tracker"
  }
 ]
}
```

</details>

## `blur`

Private things covered. **The moment for it:** A page shows something private.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `blur`: Private things covered.
- The moment for it: A page shows something private. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Boxes over every name, address, key and number. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Trusting blur alone for a real password; change it too.
- Must have: `photo`, `print`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 2 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "blur",
   "start": 0,
   "end": 2.8,
   "photo": "desk",
   "title": "HIDE THIS FIRST",
   "items": [
    {"name": "email", "box": [0.255, 0.605, 0.56, 0.665], "t": 0.6},
    {"name": "key", "box": [0.82, 0.605, 0.965, 0.665], "t": 1.2}
   ],
   "print": "page",
   "file": "Study Tracker"
  }
 ]
}
```

</details>

## `laptop`

A laptop opening on the screen. **The moment for it:** A finished page is shown to the world.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `laptop`: A laptop opening on the screen.
- The moment for it: A finished page is shown to the world. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One wide screenshot. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Phone screenshots.
- Must have: `photo`, `print`. It also reads: `scroll` (normally 1), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "phone.jpg": {
   "title": "Iphone, macbook and smartphone on a table (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Iphone,_macbook_and_smartphone_on_a_table_(Unsplash).jpg"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "phone": {"make": "photo", "file": "phone.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [{"style": "laptop", "start": 0, "end": 2.8, "photo": "phone", "title": "ON A LAPTOP", "print": "page"}]
}
```

</details>

## `phone`

The screen inside a phone. **The moment for it:** An app or a mobile page.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `phone`: The screen inside a phone.
- The moment for it: An app or a mobile page. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One tall screenshot and a tap point if needed. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Wide screenshots.
- Must have: `photo`, `print`. It also reads: `items`, `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 1 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "phone.jpg": {
   "title": "Iphone, macbook and smartphone on a table (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Iphone,_macbook_and_smartphone_on_a_table_(Unsplash).jpg"
  },
  "mobile.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "phone": {"make": "photo", "file": "phone.jpg", "tone": "colour"},
  "mobile": {"make": "photo", "file": "mobile.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "phone",
   "start": 0,
   "end": 3.0,
   "photo": "phone",
   "title": "ON A PHONE",
   "print": "mobile",
   "items": [{"name": "tap", "x": 0.5, "y": 0.35, "t": 1.0}]
  }
 ]
}
```

</details>

## `callouts`

Labels pointing at parts. **The moment for it:** A new screen has three parts to know.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `callouts`: Labels pointing at parts.
- The moment for it: A new screen has three parts to know. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A screenshot and two to four points with one-word names. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than four labels.
- Must have: `photo`, `print`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 3 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "callouts",
   "start": 0,
   "end": 3.0,
   "photo": "desk",
   "title": "THREE PARTS",
   "items": [
    {"name": "MENU", "x": 0.12, "y": 0.3},
    {"name": "NUMBERS", "x": 0.55, "y": 0.21},
    {"name": "BUTTON", "x": 0.9, "y": 0.055}
   ],
   "print": "page",
   "file": "Study Tracker"
  }
 ]
}
```

</details>

## `compare`

Before and after with a slider. **The moment for it:** A change should be seen at a glance.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `compare`: Before and after with a slider.
- The moment for it: A change should be seen at a glance. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two screenshots of the same size and place. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Two different pages.
- Must have: `photo`, `print`, `second`. It also reads: `sides`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 2 `sides`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "plain.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "plain": {"make": "photo", "file": "plain.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "compare",
   "start": 0,
   "end": 3.0,
   "photo": "desk",
   "title": "ADD SOME CSS",
   "print": "plain",
   "second": "page",
   "file": "Study Tracker",
   "sides": ["WITH CSS", "PLAIN HTML"]
  }
 ]
}
```

</details>

## `loupe`

A magnifier over small text. **The moment for it:** Something small on the page matters.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `loupe`: A magnifier over small text.
- The moment for it: Something small on the page matters. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sharp screenshot and one or two points. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Text that is soft in the original.
- Must have: `photo`, `print`, `items`. It also reads: `zoom` (normally 2.6), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 2 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "loupe",
   "start": 0,
   "end": 3.0,
   "photo": "desk",
   "title": "READ THE SMALL PRINT",
   "items": [
    {"name": "12.5 HOURS", "x": 0.56, "y": 0.21, "t": 0.5},
    {"name": "7 DAY STREAK", "x": 0.82, "y": 0.21, "t": 1.6}
   ],
   "print": "page",
   "file": "Study Tracker"
  }
 ]
}
```

</details>

## `tilt`

A screen rising from flat. **The moment for it:** A page makes its entrance.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-screen`, style `tilt`: A screen rising from flat.
- The moment for it: A page makes its entrance. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One full screenshot. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Explaining details.
- Must have: `photo`, `print`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-screen",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  },
  "page.jpg": {
   "title": "Sample page made for this demo",
   "author": "AURA Studio",
   "licence": "CC0",
   "source": "https://github.com/Vikash-1578/AURA-Studio"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "page": {"make": "photo", "file": "page.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "tilt",
   "start": 0,
   "end": 2.8,
   "photo": "desk",
   "title": "THE WHOLE PAGE",
   "print": "page",
   "file": "Study Tracker"
  }
 ]
}
```

</details>
