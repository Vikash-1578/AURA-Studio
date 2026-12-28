# Openings and big words: 10 prompts

Look `tech-title`. Openings and big words. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `hook`

Three words that land. **The moment for it:** The first two seconds.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `hook`: Three words that land.
- The moment for it: The first two seconds. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three words or short lines. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Four lines or more.
- Must have: `photo`, `rows`. It also reads: `hot`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s. The tested scene holds 3 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-title",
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
 "scenes": [{"style": "hook", "start": 0, "end": 2.4, "photo": "keyboard", "rows": ["STOP", "COPYING", "CODE"]}]
}
```

</details>

## `scramble`

Letters settling into words. **The moment for it:** A secret or a code comes to light.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `scramble`: Letters settling into words.
- The moment for it: A secret or a code comes to light. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One phrase of two to four words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Long sentences; they cannot be read while moving.
- Must have: `photo`, `name`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-title",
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
 "scenes": [{"style": "scramble", "start": 0, "end": 2.6, "photo": "colour", "name": "HOW HACKERS THINK"}]
}
```

</details>

## `flap`

A station board turning over. **The moment for it:** A list or a place on a station board.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `flap`: A station board turning over.
- The moment for it: A list or a place on a station board. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four words of similar length. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small letters or Hindi; test it first.
- Must have: `photo`, `rows`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 4 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-title",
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
 "scenes": [{"style": "flap", "start": 0, "end": 2.8, "photo": "desk", "rows": ["LEARN", "PYTHON", "IN 30", "DAYS"]}]
}
```

</details>

## `strike`

The wrong word crossed out. **The moment for it:** A habit is wrong and another is right.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `strike`: The wrong word crossed out.
- The moment for it: A habit is wrong and another is right. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The wrong phrase and the right one, two words each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Shaming people.
- Must have: `photo`, `wrong`, `name`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-title",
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
   "style": "strike",
   "start": 0,
   "end": 2.6,
   "photo": "man",
   "wrong": "WATCH TUTORIALS",
   "name": "BUILD THINGS"
  }
 ]
}
```

</details>

## `behind`

A word behind the person. **The moment for it:** A person or machine stands in front of the word.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `behind`: A word behind the person.
- The moment for it: A person or machine stands in front of the word. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A cut-out and a word of two to eight letters. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Words the subject hides.
- Must have: `photo`, `person`, `name`. It also reads: `accent`, `width` (normally 1150), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5).
- Length: about 2.6 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-title",
 "step": 30,
 "credits": {
  "chip.jpg": {
   "title": "7705AC TI 5BF AEJ1 PORTUGAL BF73",
   "author": "Epop",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:7705AC_TI_5BF_AEJ1_PORTUGAL_BF73.jpg"
  },
  "robot.jpg": {
   "title": "Curiosity - Robot Geologist and Chemist in One!",
   "author": "NASA/JPL-Caltech",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Curiosity_-_Robot_Geologist_and_Chemist_in_One!.jpg"
  }
 },
 "pictures": {
  "chip": {"make": "photo", "file": "chip.jpg", "tone": "colour"},
  "robot_cut": {"make": "subject", "file": "robot.jpg", "cut": "robot.png", "width": 1300, "tone": "colour"}
 },
 "scenes": [
  {
   "style": "behind",
   "start": 0,
   "end": 2.6,
   "photo": "chip",
   "person": "robot_cut",
   "name": "ON MARS",
   "accent": "gold",
   "width": 1250
  }
 ]
}
```

</details>

## `notify`

Messages piling up. **The moment for it:** Everything happens at once.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `notify`: Messages piling up.
- The moment for it: Everything happens at once. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five short messages of your own. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Real people's messages.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 4 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-title",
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
   "style": "notify",
   "start": 0,
   "end": 3.0,
   "photo": "phone",
   "items": [
    {"name": "Build", "text": "Your site is live", "sign": "tick"},
    {"name": "Bug report", "text": "Login does not work", "sign": "cross"},
    {"name": "New message", "text": "Can you fix it today?", "sign": "mail"},
    {"name": "Update", "text": "Three files changed", "sign": "file"}
   ]
  }
 ]
}
```

</details>

## `numbers`

One number counting. **The moment for it:** One number is the hook.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `numbers`: One number counting.
- The moment for it: One number is the hook. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The number, what it counts and how it was worked out. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Two numbers.
- Must have: `photo`, `count`, `name`. It also reads: `prefix` (normally ""), `places` (normally 0), `suffix` (normally ""), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 2 `count`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-title",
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
   "style": "numbers",
   "start": 0,
   "end": 2.6,
   "photo": "chip",
   "count": [0, 86400],
   "name": "SECONDS IN A DAY",
   "source": "24 x 60 x 60"
  }
 ]
}
```

</details>

## `search`

Typed into a search box. **The moment for it:** What people really type.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `search`: Typed into a search box.
- The moment for it: What people really type. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The phrase and two or three suggestions you saw. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Suggestions you invented for a real person.
- Must have: `photo`, `name`. It also reads: `rows`, `pick`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 3 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-title",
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
   "style": "search",
   "start": 0,
   "end": 3.0,
   "photo": "macro",
   "name": "how to learn coding",
   "pick": 0,
   "rows": ["how to learn coding free", "how to learn coding fast", "how to learn coding at home"]
  }
 ]
}
```

</details>

## `warning`

Tape and a warning sign. **The moment for it:** Stop before you do this.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `warning`: Tape and a warning sign.
- The moment for it: Stop before you do this. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One warning of three to five words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Fear without a reason.
- Must have: `photo`, `name`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-title",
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
 "scenes": [{"style": "warning", "start": 0, "end": 2.6, "photo": "board", "name": "NEVER SHARE THIS KEY"}]
}
```

</details>

## `next`

What comes next. **The moment for it:** The end, and what comes next time.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-title`, style `next`: What comes next.
- The moment for it: The end, and what comes next time. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A picture of the next subject and its title. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Promising a video you have not planned.
- Must have: `photo`, `print`, `name`. It also reads: `label` (normally "UP NEXT"), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-title",
 "step": 30,
 "credits": {
  "colour.jpg": {
   "title": "Colorful code (Unsplash)",
   "author": "Markus Spiske markusspiske",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Colorful_code_(Unsplash).jpg"
  },
  "robot.jpg": {
   "title": "Curiosity - Robot Geologist and Chemist in One!",
   "author": "NASA/JPL-Caltech",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Curiosity_-_Robot_Geologist_and_Chemist_in_One!.jpg"
  }
 },
 "pictures": {
  "colour": {"make": "photo", "file": "colour.jpg", "tone": "colour"},
  "robot": {"make": "photo", "file": "robot.jpg", "tone": "colour"}
 },
 "scenes": [
  {"style": "next", "start": 0, "end": 2.8, "photo": "colour", "print": "robot", "name": "BUILD YOUR FIRST BOT"}
 ]
}
```

</details>
