# Inside the machine: 8 prompts

Look `tech-hardware`. Inside the machine. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `parts`

A photograph pulled into parts. **The moment for it:** What the pieces on a board are.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-hardware`, style `parts`: A photograph pulled into parts.
- The moment for it: What the pieces on a board are. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sharp photograph and two to four boxes in fractions. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Naming a part you are not sure of.
- Must have: `photo`, `print`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-hardware",
 "step": 30,
 "credits": {
  "amiga.jpg": {
   "title": "Amiga A500+ motherboard and chips closeup (35178333722)",
   "author": "Werner Ziegelwanger",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Amiga_A500%2B_motherboard_and_chips_closeup_(35178333722).jpg"
  },
  "gpu.jpg": {
   "title": "Sapphire-Radeon-HD-5570-Video-Card",
   "author": "Evan-Amos",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Sapphire-Radeon-HD-5570-Video-Card.jpg"
  }
 },
 "pictures": {
  "amiga": {"make": "photo", "file": "amiga.jpg", "tone": "colour"},
  "gpu": {"make": "photo", "file": "gpu.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "parts",
   "start": 0,
   "end": 3.4,
   "photo": "amiga",
   "print": "gpu",
   "title": "A GRAPHICS CARD",
   "items": [
    {"name": "FAN", "box": [0.46, 0.13, 0.82, 0.62], "x": 0.66, "y": 0.33},
    {"name": "PORTS", "box": [0.02, 0.35, 0.3, 0.98], "x": 0.24, "y": 0.66, "zoom": 1.2},
    {"name": "CONNECTOR", "box": [0.42, 0.5, 0.8, 0.82], "x": 0.68, "y": 0.72}
   ]
  }
 ]
}
```

</details>

## `inward`

From the desk down to the chip. **The moment for it:** From the desk down to the chip.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-hardware`, style `inward`: From the desk down to the chip.
- The moment for it: From the desk down to the chip. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three photographs, each a closer view, and the point to enter. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Pictures that do not follow each other.
- Must have: `photo`, `items`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-hardware",
 "step": 30,
 "credits": {
  "board.jpg": {
   "title": "Computer Motherboard Closeup",
   "author": "Lenharth Systems",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Computer_Motherboard_Closeup.jpg"
  },
  "phone.jpg": {
   "title": "Iphone, macbook and smartphone on a table (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Iphone,_macbook_and_smartphone_on_a_table_(Unsplash).jpg"
  },
  "chip.jpg": {
   "title": "7705AC TI 5BF AEJ1 PORTUGAL BF73",
   "author": "Epop",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:7705AC_TI_5BF_AEJ1_PORTUGAL_BF73.jpg"
  }
 },
 "pictures": {
  "board": {"make": "photo", "file": "board.jpg", "tone": "colour"},
  "phone": {"make": "photo", "file": "phone.jpg", "tone": "colour"},
  "chip": {"make": "photo", "file": "chip.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "inward",
   "start": 0,
   "end": 3.8,
   "photo": "board",
   "items": [
    {"name": "COMPUTER", "photo": "phone", "text": "you can hold it", "x": 0.4},
    {"name": "MOTHERBOARD", "photo": "board", "text": "a hand wide", "x": 0.3},
    {"name": "CHIP", "photo": "chip", "text": "smaller than a nail"}
   ]
  }
 ]
}
```

</details>

## `core`

Cores waking up. **The moment for it:** Why more cores help.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-hardware`, style `core`: Cores waking up.
- The moment for it: Why more cores help. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A chip photograph and the number of cores. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Saying twice the cores means twice the speed.
- Must have: `photo`, `print`. It also reads: `cores` (normally 8), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-hardware",
 "step": 30,
 "credits": {
  "board.jpg": {
   "title": "Computer Motherboard Closeup",
   "author": "Lenharth Systems",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Computer_Motherboard_Closeup.jpg"
  },
  "chip.jpg": {
   "title": "7705AC TI 5BF AEJ1 PORTUGAL BF73",
   "author": "Epop",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:7705AC_TI_5BF_AEJ1_PORTUGAL_BF73.jpg"
  }
 },
 "pictures": {
  "board": {"make": "photo", "file": "board.jpg", "tone": "colour"},
  "chip": {"make": "photo", "file": "chip.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "core",
   "start": 0,
   "end": 3.0,
   "photo": "board",
   "print": "chip",
   "title": "WORKING TOGETHER",
   "cores": 8
  }
 ]
}
```

</details>

## `memory`

Memory filling up. **The moment for it:** Why a computer slows down.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-hardware`, style `memory`: Memory filling up.
- The moment for it: Why a computer slows down. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Total memory and three to five programs with their use. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Figures from a different computer than you name.
- Must have: `photo`, `print`, `items`, `total`. It also reads: `unit` (normally "GB"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-hardware",
 "step": 30,
 "credits": {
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
  }
 },
 "pictures": {
  "board": {"make": "photo", "file": "board.jpg", "tone": "colour"},
  "ram": {"make": "photo", "file": "ram.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "memory",
   "start": 0,
   "end": 3.4,
   "photo": "board",
   "print": "ram",
   "title": "",
   "total": 8,
   "items": [
    {"name": "SYSTEM", "v": 2.5},
    {"name": "BROWSER", "v": 3},
    {"name": "EDITOR", "v": 1.2},
    {"name": "GAME", "v": 1}
   ],
   "source": "Example figures"
  }
 ]
}
```

</details>

## `speeds`

Which one is faster. **The moment for it:** Which storage is faster.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-hardware`, style `speeds`: Which one is faster.
- The moment for it: Which storage is faster. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four kinds with typical speeds and a source. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Bars drawn as if they were to scale.
- Must have: `photo`, `items`. It also reads: `unit` (normally ""), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-hardware",
 "step": 30,
 "credits": {
  "board.jpg": {
   "title": "Computer Motherboard Closeup",
   "author": "Lenharth Systems",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Computer_Motherboard_Closeup.jpg"
  }
 },
 "pictures": {"board": {"make": "photo", "file": "board.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "speeds",
   "start": 0,
   "end": 3.2,
   "photo": "board",
   "title": "WHO READS FASTEST?",
   "items": [
    {"name": "HARD DISK", "v": 150, "text": "150 MB/s"},
    {"name": "SSD", "v": 3500, "text": "3,500 MB/s"},
    {"name": "MEMORY", "v": 25000, "text": "25,000 MB/s"}
   ],
   "source": "Typical rounded figures. Bars are not to scale"
  }
 ]
}
```

</details>

## `layers`

Layers lifting apart. **The moment for it:** What is inside the case.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-hardware`, style `layers`: Layers lifting apart.
- The moment for it: What is inside the case. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five layers from top to bottom. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Repair steps.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-hardware",
 "step": 30,
 "credits": {
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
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
  "rainbow.jpg": {
   "title": "Computer keyboard rainbow",
   "author": "Kurt Kaiser",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Computer_keyboard_rainbow.jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"},
  "board": {"make": "photo", "file": "board.jpg", "tone": "colour"},
  "ram": {"make": "photo", "file": "ram.jpg", "tone": "colour"},
  "rainbow": {"make": "photo", "file": "rainbow.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "layers",
   "start": 0,
   "end": 3.2,
   "photo": "desk",
   "title": "INSIDE A LAPTOP",
   "items": [
    {"name": "CASE"},
    {"name": "BOARD", "photo": "board"},
    {"name": "MEMORY", "photo": "ram"},
    {"name": "KEYS", "photo": "rainbow"}
   ]
  }
 ]
}
```

</details>

## `keypress`

From a key to the screen. **The moment for it:** What happens in the time of one key.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-hardware`, style `keypress`: From a key to the screen.
- The moment for it: What happens in the time of one key. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The key, a keyboard photograph and three or four steps with times. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Exact times without a source.
- Must have: `photo`, `print`, `items`. It also reads: `key` (normally "A"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 4 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-hardware",
 "step": 30,
 "credits": {
  "macro.jpg": {
   "title": "Macro laptop coding (Unsplash)",
   "author": "Marc Mueller seven11nash",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Macro_laptop_coding_(Unsplash).jpg"
  },
  "rainbow.jpg": {
   "title": "Computer keyboard rainbow",
   "author": "Kurt Kaiser",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Computer_keyboard_rainbow.jpg"
  }
 },
 "pictures": {
  "macro": {"make": "photo", "file": "macro.jpg", "tone": "colour"},
  "rainbow": {"make": "photo", "file": "rainbow.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "keypress",
   "start": 0,
   "end": 3.6,
   "photo": "macro",
   "print": "rainbow",
   "key": "A",
   "title": "",
   "items": [
    {"name": "Key closes a switch", "time": "0 ms"},
    {"name": "Keyboard sends a code", "time": "+5 ms"},
    {"name": "System gives it to the app", "time": "+1 ms"},
    {"name": "Screen draws the letter", "time": "+16 ms"}
   ],
   "source": "Example timings"
  }
 ]
}
```

</details>

## `cable`

Ones and zeros down a wire. **The moment for it:** How fast a line is.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-hardware`, style `cable`: Ones and zeros down a wire.
- The moment for it: How fast a line is. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Both ends, the speed and its unit. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Mixing bits with bytes.
- Must have: `photo`, `items`. It also reads: `speed`, `unit` (normally ""), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-hardware",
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
   "style": "cable",
   "start": 0,
   "end": 3.0,
   "photo": "network",
   "title": "",
   "items": [{"name": "YOUR ROOM"}, {"name": "THE WORLD"}],
   "speed": 100,
   "unit": "Mbps",
   "source": "Example speed"
  }
 ]
}
```

</details>
