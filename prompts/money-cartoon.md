# Paper cartoon rooms: 15 prompts

Look `money-cartoon`. A business scene nobody photographed. Rules and limits: [money/README.md](../money/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `office`

The boss behind his desk. **The moment for it:** A decision from the top.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `office`: The boss behind his desk.
- The moment for it: A decision from the top. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One order of two or three words, not tied to a real person. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Making the cartoon boss look like somebody real.
- Must have: `photo`. It also reads: `lines`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s. The tested scene holds 1 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
   "style": "office",
   "start": 0,
   "end": 2.4,
   "photo": "skyline",
   "lines": [{"text": "OPEN MORE\nSHOPS!", "t": 0.4}]
  }
 ]
}
```

</details>

## `shop`

Owner and customer at the counter. **The moment for it:** A customer meets a new price.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `shop`: Owner and customer at the counter.
- The moment for it: A customer meets a new price. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two short lines, one for each side of the counter. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Long talk.
- Must have: `photo`. It also reads: `lines`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 2 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
   "style": "shop",
   "start": 0,
   "end": 2.6,
   "photo": "burger",
   "lines": [{"text": "SEVEN\nDOLLARS", "t": 0.3}, {"text": "LAST YEAR IT\nWAS FIVE!", "t": 1.1}]
  }
 ]
}
```

</details>

## `court`

A judge with a hammer. **The moment for it:** A case reaches a judge.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `court`: A judge with a hammer.
- The moment for it: A case reaches a judge. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One line for the judge and a photograph of a court or the subject. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Announcing a verdict that was never given.
- Must have: `photo`. It also reads: `lines`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 2 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
   "style": "court",
   "start": 0,
   "end": 2.6,
   "photo": "crowd",
   "lines": [{"text": "ORDER!", "t": 0.5, "out": 1.2}, {"text": "WHERE IS\nTHE MONEY?", "t": 1.2}]
  }
 ]
}
```

</details>

## `meeting`

Four people round a table. **The moment for it:** A group cannot agree.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `meeting`: Four people round a table.
- The moment for it: A group cannot agree. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three one-word lines. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Claiming what was said in a real meeting.
- Must have: `photo`. It also reads: `lines`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 3 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
   "style": "meeting",
   "start": 0,
   "end": 2.7,
   "photo": "nyse",
   "lines": [
    {"text": "SELL?", "t": 0.3, "out": 1.0},
    {"text": "NEVER.", "t": 0.8, "out": 1.5},
    {"text": "RAISE\nPRICES!", "t": 1.3}
   ]
  }
 ]
}
```

</details>

## `factory`

Workers, gears and a running belt. **The moment for it:** Something is made in huge numbers.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `factory`: Workers, gears and a running belt.
- The moment for it: Something is made in huge numbers. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A cut-out of the product and the output from a source. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Unsourced output.
- Must have: `photo`, `thing`. It also reads: `board`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
 "step": 30,
 "credits": {
  "modelt.jpg": {
   "title": "A-line1913",
   "author": "Ford company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:A-line1913.jpg"
  },
  "burger.jpg": {
   "title": "Lunch-fast-food-hamburger-bacon (24031285020)",
   "author": "www.Pixel.la Free Stock Photos",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lunch-fast-food-hamburger-bacon_(24031285020).jpg"
  }
 },
 "pictures": {
  "modelt": {"make": "photo", "file": "modelt.jpg", "tone": "colour"},
  "burger_cut": {
   "make": "subject",
   "file": "burger.jpg",
   "cut": "burger.png",
   "width": 1000,
   "tone": "colour",
   "contrast": 1.15
  }
 },
 "scenes": [
  {"style": "factory", "start": 0, "end": 2.4, "photo": "modelt", "thing": "burger_cut", "board": "1,000 A DAY"}
 ]
}
```

</details>

## `vault`

A round vault door swings open. **The moment for it:** Money is locked away or hoarded.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `vault`: A round vault door swings open.
- The moment for it: Money is locked away or hoarded. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One line and a photograph of gold, notes or a bank. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Accusing a real person of hiding money.
- Must have: `photo`. It also reads: `lines`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 1 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
 "step": 30,
 "credits": {
  "gold.jpg": {
   "title": "Gold bullion bars",
   "author": "Stevebidmead",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Gold_bullion_bars.jpg"
  }
 },
 "pictures": {"gold": {"make": "photo", "file": "gold.jpg", "tone": "colour"}},
 "scenes": [{"style": "vault", "start": 0, "end": 2.6, "photo": "gold", "lines": [{"text": "ALL OURS", "t": 1.4}]}]
}
```

</details>

## `studio`

A news desk with a screen. **The moment for it:** The news reports it.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `studio`: A news desk with a screen.
- The moment for it: The news reports it. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One headline of three to five words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A real channel's name or logo.
- Must have: `photo`, `board`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
 "scenes": [{"style": "studio", "start": 0, "end": 2.4, "photo": "crowd", "board": "MARKET FALLS AGAIN"}]
}
```

</details>

## `street`

A street where shops close. **The moment for it:** Shops close on one street.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `street`: A street where shops close.
- The moment for it: Shops close on one street. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two or three kinds of shop and which ones close. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Real shops that are still open.
- Must have: `photo`, `names`. It also reads: `closed`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 3 `names`, 2 `closed`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
   "style": "street",
   "start": 0,
   "end": 2.7,
   "photo": "mall",
   "names": ["BOOKS", "SHOES", "TOYS"],
   "closed": [1, 0]
  }
 ]
}
```

</details>

## `stage`

Curtains open on one person. **The moment for it:** A promise is sold to the public.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `stage`: Curtains open on one person.
- The moment for it: A promise is sold to the public. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One line for the speaker. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Words a real person did not say.
- Must have: `photo`. It also reads: `who` (normally "boss"), `lines`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.5 s. The tested scene holds 1 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
 "step": 30,
 "credits": {
  "oil.jpg": {
   "title": "Oil wells just offshore at Summerland, California, c.1915",
   "author": "G.H. Eldridge (1854–1905)",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Oil_wells_just_offshore_at_Summerland,_California,_c.1915.jpg"
  }
 },
 "pictures": {"oil": {"make": "photo", "file": "oil.jpg", "tone": "colour"}},
 "scenes": [{"style": "stage", "start": 0, "end": 2.5, "photo": "oil", "lines": [{"text": "TRUST ME", "t": 1.0}]}]
}
```

</details>

## `auction`

Bidders raising cards. **The moment for it:** A price climbs with every bid.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `auction`: Bidders raising cards.
- The moment for it: A price climbs with every bid. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four or five bids in rising order. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Bids without a source for a real sale.
- Must have: `photo`, `bids`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 5 `bids`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
   "style": "auction",
   "start": 0,
   "end": 2.7,
   "photo": "fed",
   "bids": ["$1 MILLION", "$3 MILLION", "$7 MILLION", "$12 MILLION", "SOLD!"]
  }
 ]
}
```

</details>

## `class`

A lesson on the blackboard. **The moment for it:** An idea needs a small sum on the board.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `class`: A lesson on the blackboard.
- The moment for it: An idea needs a small sum on the board. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four rows of five words or fewer. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Teaching two ideas in one scene.
- Must have: `photo`, `rows`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 4 `rows`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
   "style": "class",
   "start": 0,
   "end": 2.7,
   "photo": "coins",
   "rows": ["Earn $100", "Spend $120", "Borrow $20", "Pay it back... later?"]
  }
 ]
}
```

</details>

## `phone`

Two people on the phone. **The moment for it:** Bad news arrives by phone.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `phone`: Two people on the phone.
- The moment for it: Bad news arrives by phone. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One line each, the second a reaction. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Explaining the whole story by phone.
- Must have: `photo`. It also reads: `lines`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 2 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
   "style": "phone",
   "start": 0,
   "end": 2.6,
   "photo": "skyline",
   "lines": [{"text": "THE RENT\nIS DOUBLE", "t": 0.3}, {"text": "WHAT?!", "t": 1.3}]
  }
 ]
}
```

</details>

## `scales`

Two things weighed. **The moment for it:** Two sides are not equal.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `scales`: Two things weighed.
- The moment for it: Two sides are not equal. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two names of one or two words and which side is heavy. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Three sides.
- Must have: `photo`, `sides`. It also reads: `heavy` (normally 1), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s. The tested scene holds 2 `sides`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
 "step": 30,
 "credits": {
  "court.jpg": {
   "title": "SECOND FLOOR, MUNICIPAL COURTROOM, VIEW OF AUDIENCE CHAIRS AND JUDGES BENCH - City Hall, Atlantic and Tennessee Avenues, Atlantic City, Atlantic County, NJ HABS NJ,1-ATCI,5-21",
   "author": "Unknown",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:SECOND_FLOOR,_MUNICIPAL_COURTROOM,_VIEW_OF_AUDIENCE_CHAIRS_AND_JUDGES_BENCH_-_City_Hall,_Atlantic_and_Tennessee_Avenues,_Atlantic_City,_Atlantic_County,_NJ_HABS_NJ,1-ATCI,5-21.tif"
  }
 },
 "pictures": {"court": {"make": "photo", "file": "court.jpg", "tone": "colour", "crop": [0.04, 0.04, 0.97, 0.95]}},
 "scenes": [
  {
   "style": "scales",
   "start": 0,
   "end": 2.4,
   "photo": "court",
   "sides": [{"name": "ONE OWNER", "who": "owner"}, {"name": "FEES"}]
  }
 ]
}
```

</details>

## `deal`

A handshake. **The moment for it:** Two sides shake hands.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `deal`: A handshake.
- The moment for it: Two sides shake hands. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Which two figures meet and a two-word board. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A deal that was only discussed.
- Must have: `photo`, `pair`. It also reads: `board`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.5 s. The tested scene holds 2 `pair`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
 "step": 30,
 "credits": {
  "ship.jpg": {
   "title": "Eco mistral, Container Ship, IMO 1020643, Port of Rotterdam pic1",
   "author": "Alfvanbeem",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Eco_mistral,_Container_Ship,_IMO_1020643,_Port_of_Rotterdam_pic1.jpg"
  }
 },
 "pictures": {"ship": {"make": "photo", "file": "ship.jpg", "tone": "colour"}},
 "scenes": [{"style": "deal", "start": 0, "end": 2.5, "photo": "ship", "pair": ["boss", "owner"], "board": "DEAL DONE"}]
}
```

</details>

## `lastday`

The last day of a shop. **The moment for it:** A shop's last day.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cartoon`, style `lastday`: The last day of a shop.
- The moment for it: A shop's last day. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The sign and one quiet line. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Mocking people who lost their work.
- Must have: `photo`, `board`. It also reads: `lines`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 1 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cartoon",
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
   "style": "lastday",
   "start": 0,
   "end": 2.7,
   "photo": "oldstore",
   "board": "CLOSING TODAY",
   "lines": [{"text": "THIRTY YEARS...", "t": 0.5}]
  }
 ]
}
```

</details>
