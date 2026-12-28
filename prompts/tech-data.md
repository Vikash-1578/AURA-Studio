# Data structures: 8 prompts

Look `tech-data`. Data structures. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `array`

Numbered boxes, one picked. **The moment for it:** Counting starts at zero.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-data`, style `array`: Numbered boxes, one picked.
- The moment for it: Counting starts at zero. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four to seven values and which box to pick. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Long lists.
- Must have: `photo`, `values`, `pick`. It also reads: `name` (normally "list"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 6 `values`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-data",
 "step": 30,
 "credits": {
  "ram.jpg": {
   "title": "Samsung-1GB-DDR2-Laptop-RAM",
   "author": "Evan-Amos",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Samsung-1GB-DDR2-Laptop-RAM.jpg"
  }
 },
 "pictures": {"ram": {"make": "photo", "file": "ram.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "array",
   "start": 0,
   "end": 3,
   "photo": "ram",
   "title": "COUNT FROM ZERO",
   "values": [12, 7, 30, 4, 19, 8],
   "pick": 2,
   "name": "marks"
  }
 ]
}
```

</details>

## `stack`

Last in, first out. **The moment for it:** The last thing in comes out first.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-data`, style `stack`: Last in, first out.
- The moment for it: The last thing in comes out first. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five short names. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Cases where the first comes out first.
- Must have: `photo`, `values`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 4 `values`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-data",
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
   "style": "stack",
   "start": 0,
   "end": 3,
   "photo": "board",
   "title": "",
   "values": ["PAGE 1", "PAGE 2", "PAGE 3", "PAGE 4"]
  }
 ]
}
```

</details>

## `linked`

Boxes pointing to the next. **The moment for it:** Each item knows only the next.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-data`, style `linked`: Boxes pointing to the next.
- The moment for it: Each item knows only the next. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to six letters or names. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Teaching speed at the same time.
- Must have: `photo`, `values`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 5 `values`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-data",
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
   "style": "linked",
   "start": 0,
   "end": 3,
   "photo": "network",
   "title": "EACH POINTS TO THE NEXT",
   "values": ["A", "B", "C", "D", "E"]
  }
 ]
}
```

</details>

## `bst`

A search down a tree. **The moment for it:** Searching gets faster when things are sorted.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-data`, style `bst`: A search down a tree.
- The moment for it: Searching gets faster when things are sorted. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Five to seven numbers in a balanced order, and one to find. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Numbers already in order; the tree becomes a line.
- Must have: `photo`, `values`, `find`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 9 `values`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-data",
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
   "style": "bst",
   "start": 0,
   "end": 3.4,
   "photo": "colour",
   "title": "SMALL LEFT, BIG RIGHT",
   "values": [50, 30, 70, 20, 40, 60, 80, 35, 45],
   "find": 45
  }
 ]
}
```

</details>

## `hash`

Names sent to their slots. **The moment for it:** A name leads straight to its place.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-data`, style `hash`: Names sent to their slots.
- The moment for it: A name leads straight to its place. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five names with value and slot. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Claiming the slots are what a real program picks.
- Must have: `photo`, `items`. It also reads: `slots` (normally 6), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-data",
 "step": 30,
 "credits": {
  "ssd.jpg": {
   "title": "MKNSSDHL1TB-D8",
   "author": "User5515",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:MKNSSDHL1TB-D8.jpg"
  }
 },
 "pictures": {"ssd": {"make": "photo", "file": "ssd.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "hash",
   "start": 0,
   "end": 3.6,
   "photo": "ssd",
   "title": "NAME IN, SLOT OUT",
   "items": [
    {"name": "Asha", "value": 91, "slot": 3},
    {"name": "Ravi", "value": 64, "slot": 0},
    {"name": "Meena", "value": 78, "slot": 5},
    {"name": "Kabir", "value": 85, "slot": 2}
   ],
   "source": "Slots drawn to explain"
  }
 ]
}
```

</details>

## `paths`

The shortest way through. **The moment for it:** The shortest way is not the obvious one.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-data`, style `paths`: The shortest way through.
- The moment for it: The shortest way is not the obvious one. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Five to seven points, the lengths between them and the best way. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Lengths that do not add up to the total you show.
- Must have: `photo`, `items`, `links`, `way`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 7 `items`, 9 `links`, 4 `way`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-data",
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
   "style": "paths",
   "start": 0,
   "end": 3.2,
   "photo": "network",
   "title": "A TO G",
   "items": [
    {"name": "A", "x": 0.15, "y": 0.3},
    {"name": "B", "x": 0.5, "y": 0.26},
    {"name": "C", "x": 0.82, "y": 0.38},
    {"name": "D", "x": 0.25, "y": 0.55},
    {"name": "E", "x": 0.6, "y": 0.52},
    {"name": "F", "x": 0.42, "y": 0.76},
    {"name": "G", "x": 0.84, "y": 0.74}
   ],
   "links": [
    ["A", "B", 4],
    ["A", "D", 2],
    ["B", "C", 3],
    ["B", "E", 5],
    ["D", "E", 3],
    ["D", "F", 6],
    ["E", "G", 2],
    ["E", "C", 4],
    ["F", "G", 3]
   ],
   "way": ["A", "D", "E", "G"],
   "words": [{"text": "TOTAL 7", "t": 2.3, "tone": "gold", "y": 1620}]
  }
 ]
}
```

</details>

## `sorting`

Sorting methods racing. **The moment for it:** Some methods waste time.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-data`, style `sorting`: Sorting methods racing.
- The moment for it: Some methods waste time. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two or three methods and how many bars. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Saying one is always fastest.
- Must have: `photo`, `lanes`. It also reads: `many` (normally 28), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 4.0 s. The tested scene holds 3 `lanes`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-data",
 "step": 30,
 "credits": {
  "chip.jpg": {
   "title": "7705AC TI 5BF AEJ1 PORTUGAL BF73",
   "author": "Epop",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:7705AC_TI_5BF_AEJ1_PORTUGAL_BF73.jpg"
  }
 },
 "pictures": {"chip": {"make": "photo", "file": "chip.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "sorting",
   "start": 0,
   "end": 4.0,
   "photo": "chip",
   "title": "WHICH IS FASTEST?",
   "lanes": ["bubble", "insertion", "quick"],
   "many": 28
  }
 ]
}
```

</details>

## `halving`

Half thrown away each time. **The moment for it:** Guess a number by cutting the list in half.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-data`, style `halving`: Half thrown away each time.
- The moment for it: Guess a number by cutting the list in half. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Ten to sixteen sorted numbers and one to find. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Lists that are not sorted.
- Must have: `photo`, `values`, `find`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 20 `values`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-data",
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
   "style": "halving",
   "start": 0,
   "end": 3.2,
   "photo": "colour",
   "title": "FIND 67",
   "values": [3, 8, 12, 17, 21, 26, 33, 38, 41, 47, 52, 58, 63, 67, 71, 76, 82, 88, 93, 99],
   "find": 67
  }
 ]
}
```

</details>
