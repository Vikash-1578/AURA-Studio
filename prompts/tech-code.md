# Code on screen: 12 prompts

Look `tech-code`. Code on screen. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `typing`

Code typing itself. **The moment for it:** The viewer meets a small program for the first time.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `typing`: Code typing itself.
- The moment for it: The viewer meets a small program for the first time. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to seven lines that run. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Pasting a whole file.
- Must have: `photo`, `code`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 5 `code`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "typing",
   "start": 0,
   "end": 2.8,
   "photo": "macro",
   "file": "loop.py",
   "title": "YOUR FIRST LOOP",
   "code": [
    "for i in range(1, 6):",
    "    if i % 2 == 0:",
    "        print(i, 'even')",
    "    else:",
    "        print(i, 'odd')"
   ]
  }
 ]
}
```

</details>

## `lines`

Code arriving line by line. **The moment for it:** Each line has its own job.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `lines`: Code arriving line by line.
- The moment for it: Each line has its own job. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to six lines, in the order you will say them. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Lines that only make sense together.
- Must have: `photo`, `code`. It also reads: `items`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 4 `code`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "lines",
   "start": 0,
   "end": 2.8,
   "photo": "code",
   "file": "hello.py",
   "title": "FOUR LINES",
   "code": ["name = 'Asha'", "age = 19", "if age >= 18:", "    print(name, 'can vote')"]
  }
 ]
}
```

</details>

## `spotlight`

Light on the line that matters. **The moment for it:** Working code needs reading, one line at a time.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `spotlight`: Light on the line that matters.
- The moment for it: Working code needs reading, one line at a time. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The code, two or three line numbers and a plain sentence for each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Explaining every line.
- Must have: `photo`, `code`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 5 `code`, 3 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "spotlight",
   "start": 0,
   "end": 3.2,
   "photo": "monitor",
   "file": "login.py",
   "title": "READ IT SLOWLY",
   "code": [
    "tries = 0",
    "while tries < 3:",
    "    word = input('Password: ')",
    "    tries = tries + 1",
    "print('Locked')"
   ],
   "items": [
    {"name": "Start counting from zero", "line": 1},
    {"name": "Three chances only", "line": 2},
    {"name": "Count every try", "line": 4}
   ]
  }
 ]
}
```

</details>

## `morph`

Old code turning into new. **The moment for it:** Shorter code does the same job.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `morph`: Old code turning into new.
- The moment for it: Shorter code does the same job. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Both versions, tested to give the same result. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Versions that differ in result.
- Must have: `photo`, `before`, `after`. It also reads: `turn`, `newfile`, `saved`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 3 `before`, 1 `after`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "morph",
   "start": 0,
   "end": 2.8,
   "photo": "colour",
   "file": "old.py",
   "newfile": "new.py",
   "title": "SAME JOB, ONE LINE",
   "before": ["squares = []", "for n in range(5):", "    squares.append(n * n)"],
   "after": ["squares = [n * n for n in range(5)]"],
   "saved": "3 LINES TO 1"
  }
 ]
}
```

</details>

## `diff`

Lines removed and added. **The moment for it:** Two or three lines changed.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `diff`: Lines removed and added.
- The moment for it: Two or three lines changed. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Rows marked with a space, a minus or a plus. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A change that touches the whole file.
- Must have: `photo`, `rows`. It also reads: `items`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 5 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "diff",
   "start": 0,
   "end": 2.8,
   "photo": "macro",
   "file": "price.py",
   "title": "WHAT CHANGED",
   "rows": [
    [" ", "def total(price):"],
    ["-", "    return price * 1.12"],
    ["+", "    tax = 0.18"],
    ["+", "    return price * (1 + tax)"],
    [" ", "print(total(100))"]
   ]
  }
 ]
}
```

</details>

## `fix`

An error and its fix. **The moment for it:** A real error has a one-line fix.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `fix`: An error and its fix.
- The moment for it: A real error has a one-line fix. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The code, the failing line, the real error text, the good line and its real output. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Typing the error from memory.
- Must have: `photo`, `code`, `line`, `error`, `good`, `out`. It also reads: `turn`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 5 `code`, 1 `error`, 1 `out`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "fix",
   "start": 0,
   "end": 3.6,
   "photo": "monitor",
   "file": "average.py",
   "title": "FIND IT. FIX IT.",
   "code": ["marks = [71, 84, 93]", "total = 0", "for m in marks:", "    total = total + m", "print(total / 0)"],
   "line": 5,
   "error": ["ZeroDivisionError: division by zero"],
   "good": "print(total / len(marks))",
   "out": ["82.66666666666667"],
   "tested": "Python 3.13.18"
  }
 ]
}
```

</details>

## `split`

Code above, its real output below. **The moment for it:** The viewer should see what the code prints.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `split`: Code above, its real output below.
- The moment for it: The viewer should see what the code prints. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The code and its copied output. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Output longer than five lines.
- Must have: `photo`, `code`, `out`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 4 `code`, 3 `out`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "split",
   "start": 0,
   "end": 3.2,
   "photo": "code",
   "file": "words.py",
   "title": "SEE WHAT IT PRINTS",
   "code": ["word = 'python'", "print(word.upper())", "print(word[::-1])", "print(len(word))"],
   "out": ["PYTHON", "nohtyp", "6"],
   "tested": "Python 3.13.18"
  }
 ]
}
```

</details>

## `tree`

A project's folders and files. **The moment for it:** A project's folders confuse beginners.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `tree`: A project's folders and files.
- The moment for it: A project's folders confuse beginners. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Up to eight rows with their depth. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Listing every file.
- Must have: `photo`, `rows`. It also reads: `items`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 8 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "tree",
   "start": 0,
   "end": 2.8,
   "photo": "keyboard",
   "file": "my-website",
   "title": "WHERE FILES LIVE",
   "rows": [
    [0, "my-website/"],
    [1, "index.html"],
    [1, "style.css"],
    [1, "js/"],
    [2, "app.js", true],
    [1, "images/"],
    [2, "logo.png"],
    [1, "README.md"]
   ]
  }
 ]
}
```

</details>

## `oneliner`

One line taken apart. **The moment for it:** One dense line has to be taken apart.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `oneliner`: One line taken apart.
- The moment for it: One dense line has to be taken apart. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The line cut into two to four pieces with plain names. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Lines that need outside context.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-code",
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
   "style": "oneliner",
   "start": 0,
   "end": 3.2,
   "photo": "colour",
   "file": "one line",
   "title": "READ THIS LINE",
   "items": [
    {"name": "make a list", "code": "[n*2"},
    {"name": "take each one", "code": "for n in nums"},
    {"name": "keep the big ones", "code": "if n > 5]"}
   ]
  }
 ]
}
```

</details>

## `scroll`

A long file that stops at one line. **The moment for it:** The answer hides deep in a long file.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `scroll`: A long file that stops at one line.
- The moment for it: The answer hides deep in a long file. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A long file you may show and the line to stop at. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Private or licensed code; keys in the file.
- Must have: `photo`, `code`, `line`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 98 `code`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "scroll",
   "start": 0,
   "end": 2.8,
   "photo": "monitor",
   "file": "sound.py",
   "title": "LINE 74",
   "code": [
    "\"\"\"Paper sounds made from noise and timed from the brief, ",
    "",
    "Every rip, slap and rustle comes from a cut or an entrance",
    "moved scene moves its sound. No samples and no downloads.",
    "\"\"\"",
    "from pathlib import Path",
    "import subprocess",
    "import wave",
    "",
    "import numpy as np",
    "",
    "RATE = 48000",
    "",
    "",
    "def _band(x, low, high):",
    "    f = np.fft.rfftfreq(len(x), 1/RATE)",
    "    shape = 1/(1+(low/np.maximum(f, 1e-3))**4)/(1+(f/high)",
    "    return np.fft.irfft(np.fft.rfft(x)*shape, len(x))",
    "",
    "",
    "def _peak(x):",
    "    return x/max(1e-9, np.abs(x).max())",
    "",
    "",
    "def make(kind, over=None, seed=1):",
    "    \"\"\"One effect as a mono array peaking at 1.\"\"\"",
    "    rng = np.random.default_rng(seed)",
    "    size = lambda s: int((over or s)*RATE)",
    "    if kind == \"rip\":",
    "        n = size(.42)",
    "        x = _band(rng.normal(size=n), 900, 9000)",
    "        burst = np.repeat(rng.random(n//180+1)**3, 180)[:n",
    "        return _peak(x*(.25+burst*2)*np.sin(np.linspace(0,",
    "    if kind == \"rustle\":",
    "        n = size(.5)",
    "        x = _band(rng.normal(size=n), 500, 5000)",
    "        burst = np.repeat(rng.random(n//700+1)**2, 700)[:n",
    "        return _peak(x*np.convolve(burst, np.ones(300)/300",
    "    if kind == \"slap\":",
    "        n = size(.16)",
    "        t = np.arange(n)/RATE",
    "        return _peak(np.sin(2*np.pi*(95-160*t)*t)*np.exp(-",
    "    if kind == \"tick\":",
    "        n = size(.05)",
    "        return _peak(_band(rng.normal(size=n), 1500, 8000)",
    "    if kind == \"pen\":",
    "        n = size(.4)",
    "        return _peak(_band(rng.normal(size=n), 1800, 7000)",
    "    if kind == \"ping\":",
    "        t = np.arange(size(1.1))/RATE",
    "        return _peak(np.sin(2*np.pi*1180*t)*np.exp(-t*5)+.",
    "    if kind == \"step\":",
    "        n = size(.13)",
    "        t = np.arange(n)/RATE",
    "        return _peak(_band(rng.normal(size=n), 180, 1500)*",
    "    if kind == \"engine\":",
    "        n = size(1.2)",
    "        t = np.arange(n)/RATE",
    "        return _peak((_peak(_band(rng.normal(size=n), 60, ",
    "    if kind == \"whoosh\":",
    "        n = size(.6)",
    "        return _peak(_band(rng.normal(size=n), 250, 2200)*",
    "    if kind == \"thunder\":",
    "        n = size(2.3)",
    "        t = np.arange(n)/RATE",
    "        body = _peak(_band(rng.normal(size=n), 20, 160)*np",
    "        return _peak(body+.35*_peak(_band(rng.normal(size=",
    "    if kind == \"rain\":",
    "        n = size(2)",
    "        return _peak(_band(rng.normal(size=n), 1200, 9000)",
    "    raise ValueError(\"Unknown paper sound: \"+str(kind))",
    "",
    "",
    "def cues(brief):",
    "    \"\"\"(kind, time, gain, length) for everything the brief",
    "    out = []",
    "    add = lambda kind, t, gain=.4, over=None: out.append((",
    "    for i, s in enumerate(brief[\"scenes\"]):",
    "        cut = s.get(\"cut\") or {}",
    "        kind, over = cut.get(\"type\", \"cut\"), cut.get(\"over",
    "        if kind != \"cut\":",
    "            name, gain = {\"rip\": (\"rip\", .5), \"peel\": (\"ru",
    "            add(name, s[\"start\"]-(over/2 if kind != \"drop\"",
    "        for key in (\"items\", \"words\", \"type\", \"pins\"):",
    "            for m in s.get(key) or []:",
    "                if m.get(\"t\") is not None and m[\"t\"] > s[\"",
    "                    add(\"slap\", m[\"t\"], .4)",
    "        for key in (\"marks\", \"strings\", \"routes\"):",
    "            for m in s.get(key) or []:",
    "                add(\"pen\", m[\"t\"], .24, m.get(\"over\"))",
    "        for m in s.get(\"items\") or []:",
    "            if m.get(\"cross\"):",
    "                add(\"pen\", m[\"cross\"], .32, .3)",
    "        for m in s.get(\"notes\") or []:",
    "            if s[\"style\"] == \"ransom\":",
    "                for j in range(len(m[\"text\"].replace(\" \", ",
    "                    add(\"tick\", m[\"t\"]+j*m.get(\"step\", .04",
    "            else:"
   ],
   "line": 74
  }
 ]
}
```

</details>

## `blocks`

What sits inside what. **The moment for it:** Indentation decides what belongs to what.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `blocks`: What sits inside what.
- The moment for it: Indentation decides what belongs to what. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four to eight lines with two or three nested blocks. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Flat code.
- Must have: `photo`, `code`. It also reads: `indent` (normally 4), `items`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 5 `code`, 3 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "blocks",
   "start": 0,
   "end": 2.8,
   "photo": "macro",
   "file": "gate.py",
   "title": "WHAT IS INSIDE WHAT",
   "code": [
    "def enter(age, ticket):",
    "    if age >= 18:",
    "        if ticket:",
    "            return 'Welcome'",
    "    return 'Sorry'"
   ],
   "items": [{"name": "the function"}, {"name": "only adults"}, {"name": "only with a ticket"}]
  }
 ]
}
```

</details>

## `values`

Variables changing as the code runs. **The moment for it:** A loop changes its variables.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-code`, style `values`: Variables changing as the code runs.
- The moment for it: A loop changes its variables. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The code and the values after each step, from a real run. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than eight steps.
- Must have: `photo`, `code`, `rows`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 4 `code`, 8 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-code",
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
   "style": "values",
   "start": 0,
   "end": 3.6,
   "photo": "code",
   "file": "sum.py",
   "title": "WATCH THE BOXES",
   "code": ["total = 0", "for n in [4, 7, 9]:", "    total = total + n", "print(total)"],
   "tested": "Python 3.13.18",
   "rows": [
    {"line": 1, "vars": {"n": "-", "total": 0}},
    {"line": 2, "vars": {"n": 4, "total": 0}},
    {"line": 3, "vars": {"n": 4, "total": 4}},
    {"line": 2, "vars": {"n": 7, "total": 4}},
    {"line": 3, "vars": {"n": 7, "total": 11}},
    {"line": 2, "vars": {"n": 9, "total": 11}},
    {"line": 3, "vars": {"n": 9, "total": 20}},
    {"line": 4, "vars": {"n": 9, "total": 20}}
   ]
  }
 ]
}
```

</details>
