# Tools and choices: 8 prompts

Look `tech-tools`. Choosing a tool. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `card`

One tool on a card. **The moment for it:** One tool is introduced.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-tools`, style `card`: One tool on a card.
- The moment for it: One tool is introduced. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph, the name in plain letters, three points and the price. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Logos; prices you did not check today.
- Must have: `photo`, `print`, `name`. It also reads: `photoY2` (normally .4), `points`, `price`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 3 `points`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-tools",
 "step": 30,
 "credits": {
  "keyboard.jpg": {
   "title": "Backlit laptop keyboard (Unsplash)",
   "author": "Markus Petritz petritzdesigns",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Backlit_laptop_keyboard_(Unsplash).jpg"
  },
  "macro.jpg": {
   "title": "Macro laptop coding (Unsplash)",
   "author": "Marc Mueller seven11nash",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Macro_laptop_coding_(Unsplash).jpg"
  }
 },
 "pictures": {
  "keyboard": {"make": "photo", "file": "keyboard.jpg", "tone": "colour"},
  "macro": {"make": "photo", "file": "macro.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "card",
   "start": 0,
   "end": 2.8,
   "photo": "keyboard",
   "print": "macro",
   "name": "CODE EDITOR",
   "points": ["Colours your code", "Finds mistakes", "Works offline"],
   "price": "FREE",
   "title": ""
  }
 ]
}
```

</details>

## `versus`

Two tools, point by point. **The moment for it:** Phone or laptop, this or that.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-tools`, style `versus`: Two tools, point by point.
- The moment for it: Phone or laptop, this or that. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two options and three or four points, each with a winner. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A winner for every point on one side.
- Must have: `photo`, `items`, `rows`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 2 `items`, 4 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-tools",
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
  },
  "keyboard.jpg": {
   "title": "Backlit laptop keyboard (Unsplash)",
   "author": "Markus Petritz petritzdesigns",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Backlit_laptop_keyboard_(Unsplash).jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "phone": {"make": "photo", "file": "phone.jpg", "tone": "colour"},
  "keyboard": {"make": "photo", "file": "keyboard.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "versus",
   "start": 0,
   "end": 3.2,
   "photo": "desk",
   "title": "PHONE OR LAPTOP?",
   "items": [{"name": "PHONE", "photo": "phone"}, {"name": "LAPTOP", "photo": "keyboard"}],
   "rows": [
    ["SCREEN", "6 in", "15 in", 1],
    ["TYPING", "SLOW", "FAST", 1],
    ["CARRY", "EASY", "HEAVY", 0],
    ["CODING", "HARD", "EASY", 1]
   ]
  }
 ]
}
```

</details>

## `rank`

A countdown to number one. **The moment for it:** Learn these in this order.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-tools`, style `rank`: A countdown to number one.
- The moment for it: Learn these in this order. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five names with a reason of four words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calling your own order a survey.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 4 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-tools",
 "step": 30,
 "credits": {
  "rainbow.jpg": {
   "title": "Computer keyboard rainbow",
   "author": "Kurt Kaiser",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Computer_keyboard_rainbow.jpg"
  },
  "network.jpg": {
   "title": "Raspberry Pi 4 on a network switch",
   "author": "RAIL P (RAIL.PHOTOGRAPHY)",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Raspberry_Pi_4_on_a_network_switch.jpg"
  },
  "code.jpg": {
   "title": "Lines of code (Unsplash)",
   "author": "Artem Sapegin sapegin",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lines_of_code_(Unsplash).jpg"
  },
  "ssd.jpg": {
   "title": "MKNSSDHL1TB-D8",
   "author": "User5515",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:MKNSSDHL1TB-D8.jpg"
  },
  "colour.jpg": {
   "title": "Colorful code (Unsplash)",
   "author": "Markus Spiske markusspiske",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Colorful_code_(Unsplash).jpg"
  }
 },
 "pictures": {
  "rainbow": {"make": "photo", "file": "rainbow.jpg", "tone": "colour"},
  "network": {"make": "photo", "file": "network.jpg", "tone": "colour"},
  "code": {"make": "photo", "file": "code.jpg", "tone": "colour"},
  "ssd": {"make": "photo", "file": "ssd.jpg", "tone": "colour"},
  "colour": {"make": "photo", "file": "colour.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "rank",
   "start": 0,
   "end": 3.4,
   "photo": "rainbow",
   "title": "LEARN THESE FIRST",
   "items": [
    {"name": "GIT", "photo": "network", "text": "save every version"},
    {"name": "HTML", "photo": "code", "text": "build a page"},
    {"name": "SQL", "photo": "ssd", "text": "ask a database"},
    {"name": "PYTHON", "photo": "colour", "text": "easy to read"}
   ],
   "source": "Our own order, not a survey"
  }
 ]
}
```

</details>

## `price`

Free and paid side by side. **The moment for it:** Is the paid plan worth it.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-tools`, style `price`: Free and paid side by side.
- The moment for it: Is the paid plan worth it. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Both prices from the maker's page and what each gives. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Old prices; hiding what the free plan has.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-tools",
 "step": 30,
 "credits": {
  "man.jpg": {
   "title": "Elegant man with a laptop (Unsplash)",
   "author": "Olu Eletu flenjoore",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Elegant_man_with_a_laptop_(Unsplash).jpg"
  }
 },
 "pictures": {"man": {"make": "photo", "file": "man.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "price",
   "start": 0,
   "end": 3.0,
   "photo": "man",
   "title": "DO YOU NEED TO PAY?",
   "items": [
    {
     "name": "FREE",
     "price": "0",
     "per": "for ever",
     "pick": true,
     "gets": ["+ All basics", "+ One project", "- Team tools"]
    },
    {"name": "PRO", "price": "499", "per": "a month", "gets": ["+ All basics", "+ Any number", "+ Team tools"]}
   ],
   "source": "Example prices, not a real product"
  }
 ]
}
```

</details>

## `checklist`

Boxes ticked one by one. **The moment for it:** Before you begin.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-tools`, style `checklist`: Boxes ticked one by one.
- The moment for it: Before you begin. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five short tasks. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Tasks that need explaining.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 5 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-tools",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  }
 },
 "pictures": {"desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "checklist",
   "start": 0,
   "end": 3.0,
   "photo": "desk",
   "title": "BEFORE YOU START",
   "items": [
    {"name": "Laptop charged"},
    {"name": "Python installed"},
    {"name": "Editor open"},
    {"name": "Phone in hand", "no": true},
    {"name": "One hour free"}
   ]
  }
 ]
}
```

</details>

## `versions`

A walk through versions. **The moment for it:** A tool changed over the years.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-tools`, style `versions`: A walk through versions.
- The moment for it: A tool changed over the years. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five versions with year and change. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small updates.
- Must have: `photo`, `items`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-tools",
 "step": 30,
 "credits": {
  "amiga.jpg": {
   "title": "Amiga A500+ motherboard and chips closeup (35178333722)",
   "author": "Werner Ziegelwanger",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Amiga_A500%2B_motherboard_and_chips_closeup_(35178333722).jpg"
  }
 },
 "pictures": {"amiga": {"make": "photo", "file": "amiga.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "versions",
   "start": 0,
   "end": 3.4,
   "photo": "amiga",
   "title": "",
   "items": [
    {"name": "1991", "year": "Python begins", "text": "First public release"},
    {"name": "2000", "year": "Python 2.0", "text": "List comprehensions arrive"},
    {"name": "2008", "year": "Python 3.0", "text": "A clean break with the past"}
   ],
   "source": "Source: python.org"
  }
 ]
}
```

</details>

## `bento`

Features in a photo grid. **The moment for it:** The parts of one thing.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-tools`, style `bento`: Features in a photo grid.
- The moment for it: The parts of one thing. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Up to five photographs with one-word names. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Six or more; only five fit.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 5 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-tools",
 "step": 30,
 "credits": {
  "colour.jpg": {
   "title": "Colorful code (Unsplash)",
   "author": "Markus Spiske markusspiske",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Colorful_code_(Unsplash).jpg"
  },
  "board.jpg": {
   "title": "Computer Motherboard Closeup",
   "author": "Lenharth Systems",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Computer_Motherboard_Closeup.jpg"
  },
  "ram.jpg": {
   "title": "Samsung-1GB-DDR2-Laptop-RAM",
   "author": "Evan-Amos",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Samsung-1GB-DDR2-Laptop-RAM.jpg"
  },
  "gpu.jpg": {
   "title": "Sapphire-Radeon-HD-5570-Video-Card",
   "author": "Evan-Amos",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Sapphire-Radeon-HD-5570-Video-Card.jpg"
  },
  "ssd.jpg": {
   "title": "MKNSSDHL1TB-D8",
   "author": "User5515",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:MKNSSDHL1TB-D8.jpg"
  },
  "rainbow.jpg": {
   "title": "Computer keyboard rainbow",
   "author": "Kurt Kaiser",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Computer_keyboard_rainbow.jpg"
  }
 },
 "pictures": {
  "colour": {"make": "photo", "file": "colour.jpg", "tone": "colour"},
  "board": {"make": "photo", "file": "board.jpg", "tone": "colour"},
  "ram": {"make": "photo", "file": "ram.jpg", "tone": "colour"},
  "gpu": {"make": "photo", "file": "gpu.jpg", "tone": "colour"},
  "ssd": {"make": "photo", "file": "ssd.jpg", "tone": "colour"},
  "rainbow": {"make": "photo", "file": "rainbow.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "bento",
   "start": 0,
   "end": 3.0,
   "photo": "colour",
   "title": "INSIDE A COMPUTER",
   "items": [
    {"name": "MOTHERBOARD", "photo": "board"},
    {"name": "MEMORY", "photo": "ram"},
    {"name": "GRAPHICS", "photo": "gpu"},
    {"name": "STORAGE", "photo": "ssd"},
    {"name": "KEYBOARD", "photo": "rainbow"}
   ]
  }
 ]
}
```

</details>

## `oldnew`

The old way struck out. **The moment for it:** A slow way is replaced by a quick one.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-tools`, style `oldnew`: The old way struck out.
- The moment for it: A slow way is replaced by a quick one. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Both ways with their time and two or three steps. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Times you never measured.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 2 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-tools",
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
   "style": "oldnew",
   "start": 0,
   "end": 3.2,
   "photo": "macro",
   "title": "STOP DOING THIS",
   "items": [
    {"name": "BY HAND", "value": "2 HOURS", "gets": ["Rename 300 files", "One at a time", "Easy to slip"]},
    {"name": "A SCRIPT", "value": "2 SEC", "gets": ["Five lines of code", "All at once", "Same every time"]}
   ],
   "source": "Example times"
  }
 ]
}
```

</details>
