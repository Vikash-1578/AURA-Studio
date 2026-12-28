# Hand sketches: 11 prompts

Look `money-sketch`. One idea in a few pen strokes. Rules and limits: [money/README.md](../money/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `talk`

Two stick men talking. **The moment for it:** A beginner's question gets a sharp answer.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `talk`: Two stick men talking.
- The moment for it: A beginner's question gets a sharp answer. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two lines of five words or fewer. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Real people's words.
- Must have: `photo`. It also reads: `lines`, `head`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 2 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "office.jpg": {
   "title": "LOOM office workspaces",
   "author": "Loominade",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:LOOM_office_workspaces.jpg"
  }
 },
 "pictures": {"office": {"make": "photo", "file": "office.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "talk",
   "start": 0,
   "end": 2.6,
   "photo": "office",
   "lines": [{"t": 0.7, "text": "Buy a franchise!"}, {"t": 1.3, "text": "Who keeps the profit?"}]
  }
 ]
}
```

</details>

## `queue`

A line at a shop that thins out. **The moment for it:** Customers stop coming.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `queue`: A line at a shop that thins out.
- The moment for it: Customers stop coming. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: How many stood there and how many are left. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Exact claims; it is a picture of an idea.
- Must have: `photo`, `name`, `of`, `left`, `below`. It also reads: `head`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "street.jpg": {
   "title": "Milang. The Lake Hotel first licensed in 1856 just after the River Murray paddle steam trade began. Oldest part on the right. Additions made later in the 19th century. (29934439577)",
   "author": "denisbin from Adelaide, Australia",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Milang._The_Lake_Hotel_first_licensed_in_1856_just_after_the_River_Murray_paddle_steam_trade_began._Oldest_part_on_the_right._Additions_made_later_in_the_19th_century._(29934439577).jpg"
  }
 },
 "pictures": {"street": {"make": "photo", "file": "street.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "queue",
   "start": 0,
   "end": 2.7,
   "photo": "street",
   "head": "The first year was great",
   "name": "SUBS",
   "of": 7,
   "left": 2,
   "below": "then they stopped coming"
  }
 ]
}
```

</details>

## `napkin`

A chart drawn on a napkin. **The moment for it:** Four numbers explain it.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `napkin`: A chart drawn on a napkin.
- The moment for it: Four numbers explain it. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five values with their years and a source. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Long series.
- Must have: `photo`, `head`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `prefix` (normally ""), `suffix` (normally ""), `accent`.
- Length: about 2.6 s. The tested scene holds 4 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "burger.jpg": {
   "title": "Lunch-fast-food-hamburger-bacon (24031285020)",
   "author": "www.Pixel.la Free Stock Photos",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lunch-fast-food-hamburger-bacon_(24031285020).jpg"
  }
 },
 "pictures": {"burger": {"make": "photo", "file": "burger.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "napkin",
   "start": 0,
   "end": 2.6,
   "photo": "burger",
   "head": "Price of a Model T",
   "prefix": "$",
   "data": [["1910", 950], ["1914", 490], ["1921", 355], ["1925", 290]],
   "source": "Source: Model T price lists, 1909 to 1925"
  }
 ]
}
```

</details>

## `seesaw`

A weight lands on one side. **The moment for it:** One side carries the weight.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `seesaw`: A weight lands on one side.
- The moment for it: One side carries the weight. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two sides, two words each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Balanced cases.
- Must have: `photo`, `sides`. It also reads: `head`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 2 `sides`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "fed.jpg": {
   "title": "Eccles Building (26088200676)",
   "author": "Federalreserve",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eccles_Building_(26088200676).jpg"
  }
 },
 "pictures": {"fed": {"make": "photo", "file": "fed.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "seesaw",
   "start": 0,
   "end": 2.6,
   "photo": "fed",
   "head": "Who carries the risk?",
   "sides": ["the owner", "the loan"]
  }
 ]
}
```

</details>

## `snowball`

A debt rolling downhill. **The moment for it:** A debt grows by itself.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `snowball`: A debt rolling downhill.
- The moment for it: A debt grows by itself. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Start and end sums with how you worked them out. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Debts with no time given.
- Must have: `photo`, `to`, `below`. It also reads: `from`, `head`, `prefix` (normally ""), `suffix` (normally ""), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "crowd.jpg": {
   "title": "Crowds gathering outside New York Stock Exchange (2)",
   "author": "Associated Press",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Crowds_gathering_outside_New_York_Stock_Exchange_(2).jpg"
  }
 },
 "pictures": {"crowd": {"make": "photo", "file": "crowd.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "snowball",
   "start": 0,
   "end": 2.7,
   "photo": "crowd",
   "head": "Debt does not wait",
   "prefix": "$",
   "to": 9000,
   "below": "it only grows",
   "from": 100
  }
 ]
}
```

</details>

## `ladder`

Climbing until a step breaks. **The moment for it:** Growth went one step too far.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `ladder`: Climbing until a step breaks.
- The moment for it: Growth went one step too far. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five rungs, the last one breaking. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Success stories.
- Must have: `photo`, `rungs`. It also reads: `breaks`, `below` (normally ""), `head`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 4 `rungs`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "skyline.jpg": {
   "title": "Manhattan Skyline (95010593)",
   "author": "Sushant Sakhalkar",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Manhattan_Skyline_(95010593).jpeg"
  }
 },
 "pictures": {"skyline": {"make": "photo", "file": "skyline.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "ladder",
   "start": 0,
   "end": 2.8,
   "photo": "skyline",
   "head": "Growing too fast",
   "rungs": ["1 shop", "10 shops", "100 shops", "1,000 shops"],
   "below": "one step too far"
  }
 ]
}
```

</details>

## `balloon`

Something blown up until it bursts. **The moment for it:** A bubble grows and bursts.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `balloon`: Something blown up until it bursts.
- The moment for it: A bubble grows and bursts. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One word on the balloon and one line below. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Prices that only slipped.
- Must have: `photo`, `word`, `below`. It also reads: `head`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "nyse.jpg": {
   "title": "Sign of the New York Stock Exchange, Broad Street",
   "author": "Billie Grace Ward",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Sign_of_the_New_York_Stock_Exchange,_Broad_Street.jpg"
  }
 },
 "pictures": {"nyse": {"make": "photo", "file": "nyse.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "balloon",
   "start": 0,
   "end": 2.7,
   "photo": "nyse",
   "word": "PRICE",
   "below": "everyone keeps blowing"
  }
 ]
}
```

</details>

## `mill`

Running and getting nowhere. **The moment for it:** Working harder without getting ahead.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `mill`: Running and getting nowhere.
- The moment for it: Working harder without getting ahead. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One line for the effort and one for the result. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Real progress.
- Must have: `photo`, `below`. It also reads: `head`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.5 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "oldstore.jpg": {
   "title": "Lelystad bijna gereed. Een supermarkt wordt ingericht, Bestanddeelnr 920-7403",
   "author": "Ron Kroon / Anefo",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lelystad_bijna_gereed._Een_supermarkt_wordt_ingericht,_Bestanddeelnr_920-7403.jpg"
  }
 },
 "pictures": {"oldstore": {"make": "photo", "file": "oldstore.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "mill",
   "start": 0,
   "end": 2.5,
   "photo": "oldstore",
   "head": "Sales go up. So does the rent.",
   "below": "same place, more tired"
  }
 ]
}
```

</details>

## `crossroads`

Two ways to go. **The moment for it:** A choice between two bad ways.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `crossroads`: Two ways to go.
- The moment for it: A choice between two bad ways. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two choices, each with its cost. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A right answer that is obvious.
- Must have: `photo`, `items`. It also reads: `head`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 2 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "mall.jpg": {
   "title": "Israel Batch 3 (171)",
   "author": "User:Mattes",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Israel_Batch_3_(171).JPG"
  }
 },
 "pictures": {"mall": {"make": "photo", "file": "mall.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "crossroads",
   "start": 0,
   "end": 2.6,
   "photo": "mall",
   "items": [
    {"t": 0.7, "name": "CLOSE", "note": "lose the shop"},
    {"t": 1.1, "name": "BORROW", "note": "lose more later"}
   ]
  }
 ]
}
```

</details>

## `equation`

A sum worked out by hand. **The moment for it:** The sum tells the story.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `equation`: A sum worked out by hand.
- The moment for it: The sum tells the story. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four rows that really add up. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Sums the viewer cannot check in three seconds.
- Must have: `photo`, `rows`. It also reads: `head`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 4 `rows`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "coins.jpg": {
   "title": "A pile of Ukrainian currency coins",
   "author": "Роман Рябенко",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:A_pile_of_Ukrainian_currency_coins.jpg"
  }
 },
 "pictures": {"coins": {"make": "photo", "file": "coins.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "equation",
   "start": 0,
   "end": 2.8,
   "photo": "coins",
   "head": "One bad month",
   "rows": [["Sales", "$40k"], ["Costs", "-$24k"], ["Rent + fees", "-$17k"], ["Left", "-$1k"]]
  }
 ]
}
```

</details>

## `iceberg`

The small part you see, the big part you do not. **The moment for it:** The visible price hides the rest.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-sketch`, style `iceberg`: The small part you see, the big part you do not.
- The moment for it: The visible price hides the rest. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One visible thing and three to five hidden ones. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Hidden costs nobody named.
- Must have: `photo`, `above`, `below`. It also reads: `head`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.2 s. The tested scene holds 5 `below`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-sketch",
 "step": 30,
 "credits": {
  "oldstore.jpg": {
   "title": "Lelystad bijna gereed. Een supermarkt wordt ingericht, Bestanddeelnr 920-7403",
   "author": "Ron Kroon / Anefo",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lelystad_bijna_gereed._Een_supermarkt_wordt_ingericht,_Bestanddeelnr_920-7403.jpg"
  }
 },
 "pictures": {"oldstore": {"make": "photo", "file": "oldstore.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "iceberg",
   "start": 0,
   "end": 3.2,
   "photo": "oldstore",
   "above": "What you see: the price",
   "below": ["rent", "wages", "fees", "loan payments", "tax"]
  }
 ]
}
```

</details>
