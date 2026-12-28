# A project's history: 6 prompts

Look `tech-git`. A project's history. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `commits`

Saves, one after another. **The moment for it:** Every save can be found again.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-git`, style `commits`: Saves, one after another.
- The moment for it: Every save can be found again. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four to six short messages with their codes. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Messages from a private project.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 6 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-git",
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
   "style": "commits",
   "start": 0,
   "end": 3.2,
   "photo": "colour",
   "title": "EVERY SAVE HAS A NAME",
   "items": [
    {"name": "Let a brief choose its own fonts", "id": "d705fa9"},
    {"name": "Grow the case-file look to twenty shots", "id": "f2c8bc9"},
    {"name": "Add eight paper crafts", "id": "9118617"},
    {"name": "Add moving maps", "id": "4414639"},
    {"name": "Add money", "id": "62736e0"},
    {"name": "Add twenty-six styles", "id": "0285439"}
   ],
   "source": "From this project's own history"
  }
 ]
}
```

</details>

## `branches`

A branch leaving and coming back. **The moment for it:** Try an idea without breaking the work.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-git`, style `branches`: A branch leaving and coming back.
- The moment for it: Try an idea without breaking the work. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Names for both branches if the defaults do not fit. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Explaining merge conflicts too.
- Must have: `photo`. It also reads: `main` (normally "main"), `side` (normally "new-idea"), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-git",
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
 "scenes": [{"style": "branches", "start": 0, "end": 3.4, "photo": "macro", "title": "TRY IT SAFELY"}]
}
```

</details>

## `grow`

A project growing like a tree. **The moment for it:** A project got big.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-git`, style `grow`: A project growing like a tree.
- The moment for it: A project got big. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Five to seven folders with their file counts. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Counts you did not count.
- Must have: `photo`, `name`, `folders`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.8 s. The tested scene holds 7 `folders`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-git",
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
   "style": "grow",
   "start": 0,
   "end": 3.8,
   "photo": "chip",
   "name": "AURA",
   "title": "A PROJECT IS BORN",
   "folders": [
    ["skills", 55],
    ["examples", 49],
    ["money", 31],
    ["papercraft", 18],
    ["mapfilm", 14],
    ["toolbridge", 11],
    ["casefile", 9]
   ],
   "source": "File counts from this project, seven largest folders"
  }
 ]
}
```

</details>

## `stars`

Stars counting up. **The moment for it:** People like a project.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-git`, style `stars`: Stars counting up.
- The moment for it: People like a project. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The count, the date and the page. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Growth you cannot show.
- Must have: `photo`, `count`, `name`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 2 `count`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-git",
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
   "style": "stars",
   "start": 0,
   "end": 3.0,
   "photo": "man",
   "name": "PEOPLE SAVED THIS PROJECT",
   "title": "",
   "count": [0, 12000],
   "source": "Example figure"
  }
 ]
}
```

</details>

## `pull`

A change checked and merged. **The moment for it:** A change is checked before it goes in.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-git`, style `pull`: A change checked and merged.
- The moment for it: A change is checked before it goes in. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The change, lines added and removed, and two or three checks. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A real person's name without asking.
- Must have: `photo`, `name`, `plus`, `minus`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 3 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-git",
 "step": 30,
 "credits": {
  "keyboard.jpg": {
   "title": "Backlit laptop keyboard (Unsplash)",
   "author": "Markus Petritz petritzdesigns",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Backlit_laptop_keyboard_(Unsplash).jpg"
  }
 },
 "pictures": {"keyboard": {"make": "photo", "file": "keyboard.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "pull",
   "start": 0,
   "end": 3.6,
   "photo": "keyboard",
   "title": "",
   "name": "Add a dark mode button",
   "plus": 48,
   "minus": 6,
   "items": [{"name": "Tests passed"}, {"name": "A friend read it"}, {"name": "No conflicts"}],
   "source": "Example change"
  }
 ]
}
```

</details>

## `squares`

A year of work in squares. **The moment for it:** Small steps every day.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-git`, style `squares`: A year of work in squares.
- The moment for it: Small steps every day. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The daily counts, or an example that says so. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Presenting a pattern as your own record.
- Must have: `photo`, `counts`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 182 `counts`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-git",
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
   "style": "squares",
   "start": 0,
   "end": 3.2,
   "photo": "code",
   "title": "",
   "counts": [3, 4, 1, 4, 5, 4, 0, 7, 0, 3, 1, 0, 2, 0, 4, 4, 4, 10, 6, 0, 0, 4, 1, 2, 7, 2, 0, 0, 4, 2, 0, 1, 1, 3, 0, 2, 4, 9, 1, 1, 3, 0, 7, 1, 8, 0, 1, 4, 0, 1, 2, 5, 6, 4, 3, 0, 8, 5, 3, 8, 1, 5, 0, 6, 4, 2, 5, 3, 2, 0, 1, 8, 3, 8, 5, 4, 0, 6, 5, 5, 0, 5, 7, 0, 6, 8, 9, 6, 11, 0, 0, 4, 0, 7, 5, 10, 4, 0, 0, 9, 1, 1, 5, 7, 0, 4, 6, 0, 10, 5, 6, 0, 7, 6, 6, 3, 5, 7, 0, 9, 5, 6, 7, 7, 6, 0, 5, 4, 9, 7, 6, 16, 0, 8, 8, 6, 3, 9, 6, 0, 6, 9, 9, 7, 6, 12, 0, 8, 3, 8, 7, 6, 8, 0, 7, 12, 7, 7, 10, 5, 0, 10, 6, 10, 4, 8, 2, 0, 5, 7, 8, 13, 12, 3, 0, 5, 11, 8, 3, 8, 4, 0],
   "source": "Example pattern"
  }
 ]
}
```

</details>
