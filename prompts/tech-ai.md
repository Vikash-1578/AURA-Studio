# How AI works: 10 prompts

Look `tech-ai`. How AI works. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `chat`

A chat with typed answers. **The moment for it:** How a question is asked changes the answer.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `chat`: A chat with typed answers.
- The moment for it: How a question is asked changes the answer. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A short question and an answer; say if it is an example. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Putting invented words under a real AI's name.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 2 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-ai",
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
   "style": "chat",
   "start": 0,
   "end": 3.6,
   "photo": "desk",
   "title": "ASK IT WELL",
   "items": [
    {"me": true, "text": "Explain a loop to a ten year old"},
    {
     "text": "Imagine clapping five times. You do the same thing again and again, and stop at five. That is a loop.",
     "over": 1.2
    }
   ],
   "source": "Example chat"
  }
 ]
}
```

</details>

## `nextword`

Guessing the next word. **The moment for it:** How a language model writes.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `nextword`: Guessing the next word.
- The moment for it: How a language model writes. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sentence start and three or four words with example chances. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calling the figures measured.
- Must have: `photo`, `text`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-ai",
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
   "style": "nextword",
   "start": 0,
   "end": 3.2,
   "photo": "macro",
   "title": "IT GUESSES",
   "text": "The sky is",
   "items": [{"name": "blue", "v": 71}, {"name": "clear", "v": 14}, {"name": "dark", "v": 9}, {"name": "green", "v": 1}],
   "source": "Example figures, not from a real model"
  }
 ]
}
```

</details>

## `network`

A neural network lighting up. **The moment for it:** What a neural network is.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `network`: A neural network lighting up.
- The moment for it: What a neural network is. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Layer sizes and what goes in and comes out. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Claiming that is the real size.
- Must have: `photo`. It also reads: `layers`, `ends`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 4 `layers`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-ai",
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
   "style": "network",
   "start": 0,
   "end": 3.0,
   "photo": "chip",
   "title": "LAYERS",
   "layers": [4, 6, 6, 2],
   "ends": ["PIXELS", "CAT?"]
  }
 ]
}
```

</details>

## `tokens`

A sentence cut into tokens. **The moment for it:** Why AI counts or spells badly.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `tokens`: A sentence cut into tokens.
- The moment for it: Why AI counts or spells badly. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One word or short sentence cut into pieces. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Saying every model cuts it this way.
- Must have: `photo`, `pieces`. It also reads: `ids`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 5 `pieces`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-ai",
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
   "style": "tokens",
   "start": 0,
   "end": 3.0,
   "photo": "colour",
   "title": "HOW IT READS",
   "pieces": ["un", "believ", "able", " things", " happen"],
   "source": "Example split. Every model cuts words its own way"
  }
 ]
}
```

</details>

## `attention`

Which words look at which. **The moment for it:** How AI knows what a word refers to.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `attention`: Which words look at which.
- The moment for it: How AI knows what a word refers to. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A short sentence, the word in focus and a weight for each word. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Presenting the weights as measured.
- Must have: `photo`, `pieces`, `weights`. It also reads: `focus`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 7 `pieces`, 7 `weights`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-ai",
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
   "style": "attention",
   "start": 0,
   "end": 3.0,
   "photo": "chip",
   "title": "WHO IS 'IT'?",
   "pieces": ["The", "cat", "sat", "because", "it", "was", "tired"],
   "focus": 4,
   "weights": [0.08, 0.9, 0.2, 0.1, 0, 0.1, 0.5],
   "source": "Drawn to explain, not measured"
  }
 ]
}
```

</details>

## `agents`

One person, many helpers. **The moment for it:** One person hands work to several helpers.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `agents`: One person, many helpers.
- The moment for it: One person hands work to several helpers. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Who is in the middle and three to five jobs. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Promising they work without checking.
- Must have: `photo`, `items`. It also reads: `centre`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 5 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-ai",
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
   "style": "agents",
   "start": 0,
   "end": 3.2,
   "photo": "man",
   "title": "ONE BOSS, FIVE HELPERS",
   "centre": {"name": "YOU"},
   "items": [{"name": "RESEARCH"}, {"name": "WRITE"}, {"name": "CHECK"}, {"name": "DRAW"}, {"name": "TEST"}]
  }
 ]
}
```

</details>

## `window`

Memory filling and forgetting. **The moment for it:** AI forgets the start of a long talk.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `window`: Memory filling and forgetting.
- The moment for it: AI forgets the start of a long talk. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Six to nine short messages in order. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Naming a model's limit without its page.
- Must have: `photo`, `items`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 9 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-ai",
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
   "style": "window",
   "start": 0,
   "end": 3.6,
   "photo": "ram",
   "title": "IT FORGETS",
   "items": [
    {"name": "Your first question"},
    {"name": "Its answer"},
    {"name": "A long file"},
    {"name": "Another question"},
    {"name": "A big table"},
    {"name": "More code"},
    {"name": "A correction"},
    {"name": "Your new question"},
    {"name": "Its new answer"}
   ]
  }
 ]
}
```

</details>

## `lookup`

Finding the right page first. **The moment for it:** AI reads your papers before it answers.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `lookup`: Finding the right page first.
- The moment for it: AI reads your papers before it answers. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The question, the page titles and the one that holds the answer. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Saying this ends all mistakes.
- Must have: `photo`, `ask`, `items`, `answer`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 6 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-ai",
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
   "style": "lookup",
   "start": 0,
   "end": 3.4,
   "photo": "desk",
   "title": "",
   "ask": "When is the exam?",
   "answer": "12 January, room 4",
   "items": [
    {"name": "Fees"},
    {"name": "Timetable", "hit": true},
    {"name": "Hostel"},
    {"name": "Rules"},
    {"name": "Room list", "hit": true},
    {"name": "Library"}
   ],
   "source": "Example"
  }
 ]
}
```

</details>

## `arena`

Two answers side by side. **The moment for it:** Two answers are weighed.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `arena`: Two answers side by side.
- The moment for it: Two answers are weighed. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One question, two answers and why one is better. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Ranking real models from a single answer.
- Must have: `photo`, `ask`, `items`. It also reads: `best`, `verdict` (normally "PICK"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 2 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-ai",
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
   "style": "arena",
   "start": 0,
   "end": 3.6,
   "photo": "keyboard",
   "title": "WHICH IS BETTER?",
   "ask": "Name a sorting method",
   "items": [
    {
     "name": "MODEL A",
     "text": "Quick sort. It splits the list around one value, then sorts each side.",
     "value": "CLEAR"
    },
    {
     "name": "MODEL B",
     "text": "There are many ways to sort and each has its own use in practice.",
     "value": "VAGUE"
    }
   ],
   "best": 0,
   "verdict": "BETTER",
   "source": "Example answers"
  }
 ]
}
```

</details>

## `denoise`

A photograph out of noise. **The moment for it:** How AI makes a picture.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-ai`, style `denoise`: A photograph out of noise.
- The moment for it: How AI makes a picture. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One photograph with a clear subject. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Saying the photograph was made by AI.
- Must have: `photo`, `print`. It also reads: `photoX` (normally .5), `over`, `dim`, `blur`, `grey`, `photoY` (normally .5), `accent`.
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
 "look": "tech-ai",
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
 "scenes": [{"style": "denoise", "start": 0, "end": 3.4, "photo": "robot", "print": "robot", "photoX": 0.55}]
}
```

</details>
