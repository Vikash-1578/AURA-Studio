# Make them answer: 6 prompts

Look `tech-quiz`. Questions for the viewer. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `guess`

What does this print?. **The moment for it:** The viewer should stop and answer.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-quiz`, style `guess`: What does this print?.
- The moment for it: The viewer should stop and answer. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Code of two to five lines, four choices and the tested answer. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Trick questions nobody would write.
- Must have: `photo`, `code`, `choices`, `right`. It also reads: `reveal`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 4.4 s. The tested scene holds 4 `code`, 4 `choices`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-quiz",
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
   "style": "guess",
   "start": 0,
   "end": 4.4,
   "photo": "macro",
   "file": "quiz.py",
   "title": "WHAT PRINTS?",
   "code": ["x = [1, 2, 3]", "y = x", "y.append(4)", "print(len(x))"],
   "choices": ["3", "4", "1", "Error"],
   "right": 1,
   "tested": "Python 3.13.18"
  }
 ]
}
```

</details>

## `bughunt`

Find the mistake. **The moment for it:** There is one mistake.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-quiz`, style `bughunt`: Find the mistake.
- The moment for it: There is one mistake. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Code of three to six lines, the line and the reason. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Two mistakes.
- Must have: `photo`, `code`, `line`, `answer`. It also reads: `reveal`, `bug`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 4.4 s. The tested scene holds 3 `code`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-quiz",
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
   "style": "bughunt",
   "start": 0,
   "end": 4.4,
   "photo": "monitor",
   "file": "bug.py",
   "title": "ONE MISTAKE",
   "code": ["age = input('Age: ')", "if age > 18:", "    print('Welcome')"],
   "line": 1,
   "bug": "input('Age: ')",
   "answer": "input gives text. Wrap it in int()"
  }
 ]
}
```

</details>

## `countdown`

A question against the clock. **The moment for it:** One quick question.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-quiz`, style `countdown`: A question against the clock.
- The moment for it: One quick question. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A question of six words or fewer and a short answer. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Questions with two right answers.
- Must have: `photo`, `ask`, `answer`. It also reads: `reveal`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 4.2 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-quiz",
 "step": 30,
 "credits": {
  "rainbow.jpg": {
   "title": "Computer keyboard rainbow",
   "author": "Kurt Kaiser",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Computer_keyboard_rainbow.jpg"
  }
 },
 "pictures": {"rainbow": {"make": "photo", "file": "rainbow.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "countdown",
   "start": 0,
   "end": 4.2,
   "photo": "rainbow",
   "ask": "WHAT DOES CPU STAND FOR?",
   "answer": "CENTRAL PROCESSING UNIT",
   "title": ""
  }
 ]
}
```

</details>

## `tiers`

Sorted from S to C. **The moment for it:** You sort things from best to worst.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-quiz`, style `tiers`: Sorted from S to C.
- The moment for it: You sort things from best to worst. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four to seven names with a tier, marked as your opinion. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calling it research.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 6 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-quiz",
 "step": 30,
 "credits": {
  "colour.jpg": {
   "title": "Colorful code (Unsplash)",
   "author": "Markus Spiske markusspiske",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Colorful_code_(Unsplash).jpg"
  },
  "network.jpg": {
   "title": "Raspberry Pi 4 on a network switch",
   "author": "RAIL P (RAIL.PHOTOGRAPHY)",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Raspberry_Pi_4_on_a_network_switch.jpg"
  },
  "ssd.jpg": {
   "title": "MKNSSDHL1TB-D8",
   "author": "User5515",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:MKNSSDHL1TB-D8.jpg"
  },
  "code.jpg": {
   "title": "Lines of code (Unsplash)",
   "author": "Artem Sapegin sapegin",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lines_of_code_(Unsplash).jpg"
  },
  "rack.jpg": {
   "title": "Rear of rack at NERSC data center - closeup",
   "author": "Derrick Coetzee from Berkeley, CA, USA",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Rear_of_rack_at_NERSC_data_center_-_closeup.jpg"
  },
  "desk.jpg": {
   "title": "Man with smartphone and laptop (Unsplash)",
   "author": "Alejandro Escamilla alejandroescamilla",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Man_with_smartphone_and_laptop_(Unsplash).jpg"
  }
 },
 "pictures": {
  "colour": {"make": "photo", "file": "colour.jpg", "tone": "colour"},
  "network": {"make": "photo", "file": "network.jpg", "tone": "colour"},
  "ssd": {"make": "photo", "file": "ssd.jpg", "tone": "colour"},
  "code": {"make": "photo", "file": "code.jpg", "tone": "colour"},
  "rack": {"make": "photo", "file": "rack.jpg", "tone": "colour"},
  "desk": {"make": "photo", "file": "desk.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "tiers",
   "start": 0,
   "end": 3.6,
   "photo": "colour",
   "title": "LEARN IN 2027",
   "items": [
    {"name": "PYTHON", "photo": "colour", "tier": "S"},
    {"name": "GIT", "photo": "network", "tier": "S"},
    {"name": "SQL", "photo": "ssd", "tier": "A"},
    {"name": "HTML", "photo": "code", "tier": "A"},
    {"name": "LINUX", "photo": "rack", "tier": "B"},
    {"name": "EXCEL", "photo": "desk", "tier": "C"}
   ],
   "source": "Our own opinion"
  }
 ]
}
```

</details>

## `race`

Two versions, same job. **The moment for it:** Two ways to do the same job.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-quiz`, style `race`: Two versions, same job.
- The moment for it: Two ways to do the same job. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Both codes, timed on the same machine. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Timing once; run it several times.
- Must have: `photo`, `items`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-quiz",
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
   "style": "race",
   "start": 0,
   "end": 3.6,
   "photo": "chip",
   "title": "LIST OR SET?",
   "items": [
    {
     "name": "list",
     "code": ["big = list(range(200000))", "for i in range(50):", "    199999 in big"],
     "ms": 42.8
    },
    {
     "name": "set",
     "code": ["big = set(range(200000))", "for i in range(50):", "    199999 in big"],
     "ms": 0.002
    }
   ],
   "tested": "Python 3.13.18",
   "source": "Timed here with Python 3.13.18, looking only"
  }
 ]
}
```

</details>

## `blank`

Fill in the gap. **The moment for it:** One word is missing.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-quiz`, style `blank`: Fill in the gap.
- The moment for it: One word is missing. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The code with a gap, the word and why. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Gaps that several words fill.
- Must have: `photo`, `code`, `answer`. It also reads: `reveal`, `why`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 4.2 s. The tested scene holds 2 `code`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-quiz",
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
   "style": "blank",
   "start": 0,
   "end": 4.2,
   "photo": "code",
   "file": "gap.py",
   "title": "MAKE IT PRINT 9",
   "code": ["nums = [4, 9, 2]", "print(___(nums))"],
   "answer": "max",
   "why": "max picks the largest one",
   "tested": "Python 3.13.18"
  }
 ]
}
```

</details>
