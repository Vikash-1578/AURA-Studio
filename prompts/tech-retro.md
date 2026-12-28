# Old machines: 6 prompts

Look `tech-retro`. Old computers. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `windows`

Grey windows piling up. **The moment for it:** Old computers, or too many messages.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-retro`, style `windows`: Grey windows piling up.
- The moment for it: Old computers, or too many messages. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four short messages of your own. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A real system's logo.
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
 "look": "tech-retro",
 "step": 30,
 "credits": {
  "robot.jpg": {
   "title": "Curiosity - Robot Geologist and Chemist in One!",
   "author": "NASA/JPL-Caltech",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Curiosity_-_Robot_Geologist_and_Chemist_in_One!.jpg"
  }
 },
 "pictures": {"robot": {"make": "photo", "file": "robot.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "windows",
   "start": 0,
   "end": 3.2,
   "photo": "robot",
   "file": "rover.bmp",
   "title": "",
   "items": [
    {"name": "Message", "text": "You have 1 new idea"},
    {"name": "Error", "text": "Something went wrong", "bad": true}
   ]
  }
 ]
}
```

</details>

## `crt`

A glowing glass screen. **The moment for it:** The first computers.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-retro`, style `crt`: A glowing glass screen.
- The moment for it: The first computers. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph from that time and one or two lines. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Modern machines.
- Must have: `photo`, `print`, `rows`. It also reads: `colour`, `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 2 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-retro",
 "step": 30,
 "credits": {
  "amiga.jpg": {
   "title": "Amiga A500+ motherboard and chips closeup (35178333722)",
   "author": "Werner Ziegelwanger",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Amiga_A500%2B_motherboard_and_chips_closeup_(35178333722).jpg"
  },
  "eniac.jpg": {
   "title": "ENIAC-changing a tube",
   "author": "M. Weik",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:ENIAC-changing_a_tube.jpg"
  }
 },
 "pictures": {
  "amiga": {"make": "photo", "file": "amiga.jpg", "tone": "colour"},
  "eniac": {"make": "photo", "file": "eniac.jpg", "tone": "colour", "crop": [0, 0, 1, 0.93]}
 },
 "scenes": [
  {
   "style": "crt",
   "start": 0,
   "end": 3.4,
   "photo": "amiga",
   "print": "eniac",
   "title": "",
   "rows": ["ONE BAD TUBE", "AND IT STOPS"]
  }
 ]
}
```

</details>

## `pixels`

A photograph in chunky pixels. **The moment for it:** Games and the 1980s.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-retro`, style `pixels`: A photograph in chunky pixels.
- The moment for it: Games and the 1980s. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph with a clear outline. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small detail.
- Must have: `photo`, `print`. It also reads: `across` (normally 72), `photoX` (normally .5), `score`, `over`, `dim`, `blur`, `grey`, `photoY` (normally .5), `accent`.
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
 "look": "tech-retro",
 "step": 30,
 "credits": {
  "robot.jpg": {
   "title": "Curiosity - Robot Geologist and Chemist in One!",
   "author": "NASA/JPL-Caltech",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Curiosity_-_Robot_Geologist_and_Chemist_in_One!.jpg"
  }
 },
 "pictures": {"robot": {"make": "photo", "file": "robot.jpg", "tone": "colour"}},
 "scenes": [
  {"style": "pixels", "start": 0, "end": 3.0, "photo": "robot", "print": "robot", "photoX": 0.55, "score": 9500}
 ]
}
```

</details>

## `wave`

Neon sun over a grid. **The moment for it:** A neon title.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-retro`, style `wave`: Neon sun over a grid.
- The moment for it: A neon title. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One word and a photograph with a strong shape. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Serious subjects.
- Must have: `photo`, `print`, `name`. It also reads: `photoX` (normally .5), `dim`, `blur`, `grey`, `photoY` (normally .5), `accent`.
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
 "look": "tech-retro",
 "step": 30,
 "credits": {
  "keyboard.jpg": {
   "title": "Backlit laptop keyboard (Unsplash)",
   "author": "Markus Petritz petritzdesigns",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Backlit_laptop_keyboard_(Unsplash).jpg"
  },
  "robot.jpg": {
   "title": "Curiosity - Robot Geologist and Chemist in One!",
   "author": "NASA/JPL-Caltech",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Curiosity_-_Robot_Geologist_and_Chemist_in_One!.jpg"
  }
 },
 "pictures": {
  "keyboard": {"make": "photo", "file": "keyboard.jpg", "tone": "colour"},
  "robot": {"make": "photo", "file": "robot.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "wave",
   "start": 0,
   "end": 3.0,
   "photo": "keyboard",
   "print": "robot",
   "photoX": 0.6,
   "name": "RETRO"
  }
 ]
}
```

</details>

## `glitch`

A signal breaking up. **The moment for it:** A system failed.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-retro`, style `glitch`: A signal breaking up.
- The moment for it: A system failed. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph and two or three words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Long scenes; keep it under three seconds.
- Must have: `photo`, `print`, `name`. It also reads: `hits`, `photoX` (normally .5), `dim`, `blur`, `grey`, `photoY` (normally .5), `accent`.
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
 "look": "tech-retro",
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
 "scenes": [{"style": "glitch", "start": 0, "end": 2.8, "photo": "man", "print": "man", "name": "SYSTEM FAILED"}]
}
```

</details>

## `boot`

A machine starting up. **The moment for it:** A machine or a story starts up.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-retro`, style `boot`: A machine starting up.
- The moment for it: A machine or a story starts up. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four to six short checks and one word at the end. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A real maker's start screen.
- Must have: `photo`, `print`, `rows`, `name`. It also reads: `photoX` (normally .5), `over`, `dim`, `blur`, `grey`, `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 6 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-retro",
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
  }
 },
 "pictures": {
  "board": {"make": "photo", "file": "board.jpg", "tone": "colour"},
  "phone": {"make": "photo", "file": "phone.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "boot",
   "start": 0,
   "end": 3.6,
   "photo": "board",
   "print": "phone",
   "name": "READY",
   "rows": [
    ["MEMORY TEST", "OK"],
    ["KEYBOARD", "OK"],
    ["DISK", "OK"],
    ["NETWORK", "WAIT"],
    ["NETWORK", "OK"],
    "STARTING..."
   ]
  }
 ]
}
```

</details>
