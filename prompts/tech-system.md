# Behind the screen: 12 prompts

Look `tech-system`. Servers, networks, APIs. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `request`

A question to a server and its answer. **The moment for it:** What happens between an app and a server.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `request`: A question to a server and its answer.
- The moment for it: What happens between an app and a server. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Both sides, one request and its answer. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Real keys or tokens in the request.
- Must have: `photo`, `items`, `ask`, `answer`. It also reads: `status` (normally "RESPONSE"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 2 `items`, 1 `ask`, 2 `answer`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-system",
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
   "style": "request",
   "start": 0,
   "end": 3.4,
   "photo": "network",
   "title": "ONE REQUEST",
   "items": [{"name": "YOUR APP", "sign": "phone"}, {"name": "SERVER", "sign": "server"}],
   "ask": ["GET /weather?city=Jaipur"],
   "answer": ["{ \"city\": \"Jaipur\",", "  \"temp\": 24 }"],
   "status": "200 OK"
  }
 ]
}
```

</details>

## `packet`

One packet's whole journey. **The moment for it:** A message passes many hands.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `packet`: One packet's whole journey.
- The moment for it: A message passes many hands. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four or five stops in order. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Exact routes; they change.
- Must have: `photo`, `items`. It also reads: `load` (normally "01"), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 5 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-system",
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
   "style": "packet",
   "start": 0,
   "end": 3.6,
   "photo": "network",
   "title": "",
   "items": [
    {"name": "YOUR PHONE", "sign": "phone"},
    {"name": "WI-FI BOX", "sign": "server"},
    {"name": "INTERNET COMPANY", "sign": "cloud"},
    {"name": "DATA CENTRE", "sign": "server"},
    {"name": "THE VIDEO", "sign": "data"}
   ],
   "load": "01"
  }
 ]
}
```

</details>

## `waiter`

An API as a waiter. **The moment for it:** Somebody asks what an API is.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `waiter`: An API as a waiter.
- The moment for it: Somebody asks what an API is. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Who orders, who cooks, the order and the dish. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Experts; they know this picture.
- Must have: `photo`, `items`. It also reads: `back2` (normally "THE DATA"), `ask` (normally "THE ORDER"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-system",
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
   "style": "waiter",
   "start": 0,
   "end": 3.6,
   "photo": "desk",
   "title": "WHAT IS AN API?",
   "items": [{"name": "YOU", "sign": "user"}, {"name": "KITCHEN", "sign": "data"}],
   "ask": "THE ORDER",
   "back2": "THE FOOD"
  }
 ]
}
```

</details>

## `balance`

Work shared between servers. **The moment for it:** One server is not enough.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `balance`: Work shared between servers.
- The moment for it: One server is not enough. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four servers. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small sites that never need it.
- Must have: `photo`, `items`. It also reads: `centre` (normally "LOAD BALANCER"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-system",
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
   "style": "balance",
   "start": 0,
   "end": 3.4,
   "photo": "rack",
   "title": "",
   "items": [{"name": "ONE"}, {"name": "TWO", "down": true}, {"name": "THREE"}, {"name": "FOUR"}]
  }
 ]
}
```

</details>

## `cache`

Slow once, fast after. **The moment for it:** Why the second visit is faster.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `cache`: Slow once, fast after.
- The moment for it: Why the second visit is faster. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two times, measured or marked as an example. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Times without saying where they come from.
- Must have: `photo`, `items`, `values`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s. The tested scene holds 3 `items`, 2 `values`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-system",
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
   "style": "cache",
   "start": 0,
   "end": 3.6,
   "photo": "ssd",
   "title": "WHY IT GETS FASTER",
   "items": [{"name": "YOU", "sign": "user"}, {"name": "CACHE", "sign": "file"}, {"name": "DATABASE", "sign": "data"}],
   "values": ["900 ms", "20 ms"],
   "source": "Example figures"
  }
 ]
}
```

</details>

## `queue`

Jobs on a belt. **The moment for it:** Work waits its turn.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `queue`: Jobs on a belt.
- The moment for it: Work waits its turn. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: What the worker does, in one word. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Jobs that run at the same time.
- Must have: `photo`. It also reads: `worker` (normally "WORKER"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-system",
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
   "style": "queue",
   "start": 0,
   "end": 2.8,
   "photo": "server",
   "title": "FIRST COME, FIRST SERVED",
   "worker": "WORKER"
  }
 ]
}
```

</details>

## `join`

Two tables becoming one. **The moment for it:** Two tables share a column.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `join`: Two tables becoming one.
- The moment for it: Two tables share a column. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two small tables of two or three rows and the shared column. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Tables wider than three columns.
- Must have: `photo`, `tables`, `on`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 2 `tables`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-system",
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
   "style": "join",
   "start": 0,
   "end": 3.4,
   "photo": "macro",
   "title": "",
   "on": "id",
   "tables": [
    {"name": "STUDENTS", "cols": ["id", "name"], "rows": [[1, "Asha"], [2, "Ravi"], [3, "Meena"]]},
    {"name": "MARKS", "cols": ["id", "marks"], "rows": [[1, 91], [3, 78]]}
   ]
  }
 ]
}
```

</details>

## `dns`

What happens when you press enter. **The moment for it:** What happens after typing an address.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `dns`: What happens when you press enter.
- The moment for it: What happens after typing an address. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A harmless address and three or four steps. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Your own private address.
- Must have: `photo`, `address`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-system",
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
   "style": "dns",
   "start": 0,
   "end": 3.6,
   "photo": "keyboard",
   "title": "",
   "address": "wikipedia.org",
   "items": [
    {"name": "Do I know this name?", "text": "your computer"},
    {"name": "Ask the phone book", "text": "DNS server"},
    {"name": "Here is its number", "text": "an IP address"},
    {"name": "Page found", "text": "web server"}
   ]
  }
 ]
}
```

</details>

## `deploy`

Code going up to the cloud. **The moment for it:** Work goes live.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `deploy`: Code going up to the cloud.
- The moment for it: Work goes live. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The words for the moment it is online. Open each source yourself. Do not fill a gap with a guess.
- Avoid: How to deploy; use stages.
- Must have: `photo`. It also reads: `live` (normally "LIVE"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-system",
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
 "scenes": [{"style": "deploy", "start": 0, "end": 3.2, "photo": "phone", "title": "", "live": "LIVE FOR EVERYONE"}]
}
```

</details>

## `racks`

Servers switching on. **The moment for it:** The size of a data centre.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `racks`: Servers switching on.
- The moment for it: The size of a data centre. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A number of machines from a source. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A small company's one server.
- Must have: `photo`. It also reads: `across` (normally 4), `deep` (normally 4), `many`, `unit`, `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-system",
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
   "style": "racks",
   "start": 0,
   "end": 2.8,
   "photo": "rack",
   "title": "",
   "many": 1600,
   "unit": "SERVERS SWITCHED ON",
   "source": "Example figure"
  }
 ]
}
```

</details>

## `eventloop`

Stack, waiting and queue. **The moment for it:** Why code runs in a strange order.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `eventloop`: Stack, waiting and queue.
- The moment for it: Why code runs in a strange order. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The stack, waiting room and queue after each step. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A first lesson.
- Must have: `photo`, `rows`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 4.0 s. The tested scene holds 7 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-system",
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
   "style": "eventloop",
   "start": 0,
   "end": 4.0,
   "photo": "monitor",
   "title": "WHY IS 'TWO' LAST?",
   "rows": [
    {"stack": ["log one"], "wait": [], "queue": [], "out": []},
    {"stack": ["setTimeout"], "wait": [], "queue": [], "out": ["one"]},
    {"stack": [], "wait": ["two"], "queue": [], "out": ["one"]},
    {"stack": ["log three"], "wait": ["two"], "queue": [], "out": ["one"]},
    {"stack": [], "wait": [], "queue": ["two"], "out": ["one three"]},
    {"stack": ["two"], "wait": [], "queue": [], "out": ["one three"]},
    {"stack": [], "wait": [], "queue": [], "out": ["one three two"]}
   ]
  }
 ]
}
```

</details>

## `spike`

Traffic breaking a server. **The moment for it:** A site breaks because it went viral.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-system`, style `spike`: Traffic breaking a server.
- The moment for it: A site breaks because it went viral. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The visitors and what the page says when it fails. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Attacks on somebody's site.
- Must have: `photo`. It also reads: `limit` (normally "LIMIT"), `top` (normally 10000), `fail` (normally "503 SERVER DOWN"), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-system",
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
   "style": "spike",
   "start": 0,
   "end": 3.2,
   "photo": "server",
   "title": "IT WENT VIRAL",
   "top": 10000,
   "source": "Example figures"
  }
 ]
}
```

</details>
