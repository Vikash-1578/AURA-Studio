# In the terminal: 7 prompts

Look `tech-terminal`. Commands and errors. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `command`

Commands and their answers. **The moment for it:** The first commands in a terminal.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-terminal`, style `command`: Commands and their answers.
- The moment for it: The first commands in a terminal. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four commands and their copied answers. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Commands that delete or change a system.
- Must have: `photo`, `rows`. It also reads: `items`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 6 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-terminal",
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
   "style": "command",
   "start": 0,
   "end": 3,
   "photo": "keyboard",
   "title": "FIRST COMMANDS",
   "tested": "Python 3.13.18",
   "rows": [
    ["$", "python3 --version"],
    [" ", "Python 3.13.18"],
    ["$", "cat hello.py"],
    [" ", "print('Hello, Jaipur')"],
    ["$", "python3 hello.py"],
    ["+", "Hello, Jaipur"]
   ]
  }
 ]
}
```

</details>

## `install`

Packages filling their bars. **The moment for it:** One command brings in many things.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-terminal`, style `install`: Packages filling their bars.
- The moment for it: One command brings in many things. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The exact command and two to five package names. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Names you have not checked; fakes exist.
- Must have: `photo`, `command`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 4 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-terminal",
 "step": 30,
 "credits": {
  "rack.jpg": {
   "title": "Rear of rack at NERSC data center - closeup",
   "author": "Derrick Coetzee from Berkeley, CA, USA",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Rear_of_rack_at_NERSC_data_center_-_closeup.jpg"
  }
 },
 "pictures": {"rack": {"make": "photo", "file": "rack.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "install",
   "start": 0,
   "end": 2.8,
   "photo": "rack",
   "title": "ONE COMMAND",
   "command": "pip install numpy pandas",
   "items": [{"name": "numpy"}, {"name": "pandas"}, {"name": "python-dateutil"}, {"name": "tzdata"}],
   "source": "Shortened for the screen"
  }
 ]
}
```

</details>

## `logs`

Logs racing past to one bad line. **The moment for it:** One bad line hides among thousands.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-terminal`, style `logs`: Logs racing past to one bad line.
- The moment for it: One bad line hides among thousands. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Ordinary lines, the bad one and when to stop. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Real addresses or customer data.
- Must have: `photo`, `rows`, `hit`. It also reads: `stop`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 6 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-terminal",
 "step": 30,
 "credits": {
  "server.jpg": {
   "title": "Technician with laptop working on server rack at NERSC",
   "author": "Derrick Coetzee from Berkeley, CA, USA",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Technician_with_laptop_working_on_server_rack_at_NERSC.jpg"
  }
 },
 "pictures": {"server": {"make": "photo", "file": "server.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "logs",
   "start": 0,
   "end": 3.2,
   "photo": "server",
   "title": "FIND THE ONE LINE",
   "file": "server.log",
   "hit": "ERROR disk is full",
   "stop": 1.9,
   "source": "Example log",
   "rows": [
    "INFO  GET /home 200",
    "INFO  GET /style.css 200",
    "INFO  POST /login 200",
    "WARN  slow query 812 ms",
    "INFO  GET /video 206",
    "INFO  GET /logo.png 304"
   ]
  }
 ]
}
```

</details>

## `crash`

A red crash screen. **The moment for it:** Something failed and the viewer has seen this screen.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-terminal`, style `crash`: A red crash screen.
- The moment for it: Something failed and the viewer has seen this screen. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The real traceback, shortened to its last lines. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Blaming a named product.
- Must have: `photo`, `rows`, `error`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 3 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-terminal",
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
   "style": "crash",
   "start": 0,
   "end": 2.8,
   "photo": "monitor",
   "title": "IT BROKE",
   "error": "ZeroDivisionError: division by zero",
   "rows": ["Traceback (most recent call last):", "  File 'app.py', line 5", "    print(total / 0)"]
  }
 ]
}
```

</details>

## `stages`

Commands ticked off in order. **The moment for it:** A job has a fixed order of commands.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-terminal`, style `stages`: Commands ticked off in order.
- The moment for it: A job has a fixed order of commands. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four steps with the command for each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Steps that need a choice.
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
 "look": "tech-terminal",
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
   "style": "stages",
   "start": 0,
   "end": 3.2,
   "photo": "colour",
   "title": "PUT IT ONLINE",
   "items": [
    {"name": "Start a project", "code": "git init"},
    {"name": "Pick the files", "code": "git add ."},
    {"name": "Save a version", "code": "git commit -m 'first'"},
    {"name": "Send it up", "code": "git push"}
   ]
  }
 ]
}
```

</details>

## `agent`

An AI helper working through a job. **The moment for it:** An AI helper works through a job by itself.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-terminal`, style `agent`: An AI helper working through a job.
- The moment for it: An AI helper works through a job by itself. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The request and three or four steps it takes. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Showing a made-up session as real.
- Must have: `photo`, `ask`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-terminal",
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
   "style": "agent",
   "start": 0,
   "end": 3.4,
   "photo": "macro",
   "title": "GIVE IT A JOB",
   "ask": "Fix the login bug",
   "items": [
    {"name": "Reading 14 files", "code": "login.py, users.py"},
    {"name": "Found the mistake", "code": "line 42"},
    {"name": "Editing", "code": "login.py +2 -1"},
    {"name": "Running tests", "code": "24 passed"}
   ],
   "source": "Example session"
  }
 ]
}
```

</details>

## `ascii`

A real photograph in characters. **The moment for it:** A striking opening in letters.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-terminal`, style `ascii`: A real photograph in characters.
- The moment for it: A striking opening in letters. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One photograph with a clear, bright subject. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Busy photographs; reading text.
- Must have: `photo`, `print`. It also reads: `across` (normally 72), `photoX` (normally .5), `photoY2` (normally .4), `colour`, `top` (normally 400), `over`, `dim`, `blur`, `grey`, `photoY` (normally .5), `accent`.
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
 "look": "tech-terminal",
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
   "style": "ascii",
   "start": 0,
   "end": 3.0,
   "photo": "robot",
   "print": "robot",
   "title": "A ROVER, IN LETTERS",
   "photoX": 0.55
  }
 ]
}
```

</details>
