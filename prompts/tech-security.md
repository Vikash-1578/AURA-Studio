# Staying safe: 8 prompts

Look `tech-security`. Staying safe online. Rules and limits: [tech/README.md](../tech/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `phish`

The signs in a fake email. **The moment for it:** A fake message gives itself away.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-security`, style `phish`: The signs in a fake email.
- The moment for it: A fake message gives itself away. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: An invented mail and three or four signs. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A real bank's name; a working link.
- Must have: `photo`, `from`, `address`, `subject`, `text`, `button`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.8 s. The tested scene holds 4 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-security",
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
   "style": "phish",
   "start": 0,
   "end": 3.8,
   "photo": "phone",
   "title": "SPOT THE FAKE",
   "from": "Your Bank",
   "address": "help@y0ur-bank.example",
   "subject": "Account closing TODAY",
   "text": "Dear customer, your account will be closed in two hours. Press the button and enter your details to keep it.",
   "button": "KEEP MY ACCOUNT",
   "items": [
    {"name": "STRANGE ADDRESS", "on": "address"},
    {"name": "IT RUSHES YOU", "on": "subject"},
    {"name": "ASKS FOR DETAILS", "on": "text"},
    {"name": "NEVER PRESS IT", "on": "button"}
   ],
   "source": "An invented email"
  }
 ]
}
```

</details>

## `crack`

How long a password lasts. **The moment for it:** Short passwords fall quickly.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-security`, style `crack`: How long a password lasts.
- The moment for it: Short passwords fall quickly. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three example passwords and how the times were worked out. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Anybody's real password.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-security",
 "step": 30,
 "credits": {
  "padlock.jpg": {
   "title": "Three padlocks",
   "author": "Mx. Granger",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Three_padlocks.jpg"
  }
 },
 "pictures": {"padlock": {"make": "photo", "file": "padlock.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "crack",
   "start": 0,
   "end": 3.6,
   "photo": "padlock",
   "title": "HOW LONG WOULD IT LAST?",
   "items": [
    {"name": "sunshine", "seconds": 20.8827064576, "time": "21 SECONDS"},
    {"name": "Sun5h1ne", "seconds": 21834.0105584896, "time": "6 HOURS"},
    {"name": "river-lamp-tiger", "seconds": 7976644307687.251, "time": "250,000 YEARS"}
   ],
   "source": "Worked out at 10 billion guesses a second, trying every letter. Common words fall faster"
  }
 ]
}
```

</details>

## `cipher`

A message locked and unlocked. **The moment for it:** Why locked messages stay private.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-security`, style `cipher`: A message locked and unlocked.
- The moment for it: Why locked messages stay private. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A harmless message of three to five words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Saying nothing can ever be broken.
- Must have: `photo`, `text`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.6 s.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-security",
 "step": 30,
 "credits": {
  "padlock.jpg": {
   "title": "Three padlocks",
   "author": "Mx. Granger",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Three_padlocks.jpg"
  }
 },
 "pictures": {"padlock": {"make": "photo", "file": "padlock.jpg", "tone": "colour"}},
 "scenes": [{"style": "cipher", "start": 0, "end": 3.6, "photo": "padlock", "title": "", "text": "MEET ME AT FIVE"}]
}
```

</details>

## `middle`

Someone in between. **The moment for it:** Public wifi and somebody who listens.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-security`, style `middle`: Someone in between.
- The moment for it: Public wifi and somebody who listens. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Who talks to whom. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Steps that help a listener.
- Must have: `photo`, `items`. It also reads: `warn` (normally "SOMEONE IS LISTENING"), `calm` (normally "YOU THINK IT GOES HERE"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 2 `items`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-security",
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
   "style": "middle",
   "start": 0,
   "end": 3.4,
   "photo": "network",
   "title": "",
   "items": [{"name": "YOU", "sign": "phone"}, {"name": "BANK", "sign": "server"}]
  }
 ]
}
```

</details>

## `spread`

A virus jumping between machines. **The moment for it:** One machine infects the rest.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-security`, style `spread`: A virus jumping between machines.
- The moment for it: One machine infects the rest. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Which machines were updated and stay green. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Details of real malware.
- Must have: `photo`. It also reads: `from`, `safe`, `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.4 s. The tested scene holds 2 `safe`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-security",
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
   "style": "spread",
   "start": 0,
   "end": 3.4,
   "photo": "server",
   "title": "ONE BAD FILE",
   "safe": [[4, 1], [5, 4]],
   "source": "Drawn to explain. Green ones were updated"
  }
 ]
}
```

</details>

## `firewall`

Good in, bad out. **The moment for it:** Some things get in and some do not.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-security`, style `firewall`: Good in, bad out.
- The moment for it: Some things get in and some do not. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five visitors and whether each may pass. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Port numbers for beginners.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-security",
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
   "style": "firewall",
   "start": 0,
   "end": 3.4,
   "photo": "rack",
   "title": "WHO GETS IN?",
   "items": [{"name": "EMAIL"}, {"name": "VIRUS", "bad": true}, {"name": "WEB PAGE"}, {"name": "STRANGER", "bad": true}]
  }
 ]
}
```

</details>

## `leak`

Records pouring out. **The moment for it:** Many accounts were stolen.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-security`, style `leak`: Records pouring out.
- The moment for it: Many accounts were stolen. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The number from the company or a regulator, and which kinds of data. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Showing real records.
- Must have: `photo`, `rows`. It also reads: `many`, `unit` (normally "ACCOUNTS"), `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 4 `rows`; stay near that.
- Run code before you show it, copy its real output and say what ran it in `tested`.
- Call a made-up chat, price or time an example in `source`.
- No logos.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "tech-security",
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
   "style": "leak",
   "start": 0,
   "end": 3.0,
   "photo": "ssd",
   "title": "",
   "many": 1000000,
   "unit": "ACCOUNTS",
   "source": "Example figure",
   "rows": ["name", "email", "phone", "address"]
  }
 ]
}
```

</details>

## `twostep`

A password and a code. **The moment for it:** A second lock saves the account.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `tech-security`, style `twostep`: A password and a code.
- The moment for it: A second lock saves the account. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A title of a few words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Showing a code from a real account.
- Must have: `photo`. It also reads: `code` (normally "482913"), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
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
 "look": "tech-security",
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
 "scenes": [{"style": "twostep", "start": 0, "end": 3.4, "photo": "phone", "title": "ADD A SECOND LOCK"}]
}
```

</details>
