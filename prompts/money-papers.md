# Papers and news: 12 prompts

Look `money-papers`. What a paper or person said. Rules and limits: [money/README.md](../money/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `headline`

A newspaper page with a marked headline. **The moment for it:** One sentence sums up the news.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `headline`: A newspaper page with a marked headline.
- The moment for it: One sentence sums up the news. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sentence you wrote from the record and the phrase to mark. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A real newspaper's name on words it did not print.
- Must have: `photo`, `text`, `paper`, `date`. It also reads: `size` (normally 96), `mark`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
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
   "style": "headline",
   "start": 0,
   "end": 2.4,
   "photo": "crowd",
   "paper": "The Market Story",
   "date": "Retold from the record",
   "text": "The Dow lost 89 percent in under three years",
   "mark": "89 percent",
   "source": "Source: Federal Reserve History, Stock Market Crash of 1929. Page made for this film"
  }
 ]
}
```

</details>

## `pile`

Headlines landing on top of each other. **The moment for it:** The bad news kept coming.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `pile`: Headlines landing on top of each other.
- The moment for it: The bad news kept coming. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or more short findings with their year. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Repeating one finding in other words.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s. The tested scene holds 3 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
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
   "style": "pile",
   "start": 0,
   "end": 2.4,
   "photo": "mall",
   "items": [
    {"t": 0.15, "from": "2023", "text": "443 fewer Subway stores in one year"},
    {"t": 0.6, "from": "2024", "text": "631 fewer the year after", "mark": "631"},
    {"t": 1.05, "from": "2025", "text": "729 fewer again", "mark": "729"}
   ],
   "source": "Source: QSR Magazine, U.S. net store counts"
  }
 ]
}
```

</details>

## `filing`

A company paper, zooming to one line. **The moment for it:** A company's own paper gives it away.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `filing`: A company paper, zooming to one line.
- The moment for it: A company's own paper gives it away. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The figure or sentence from the filing, its year and the phrase to mark. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Changing a word; showing a real letterhead.
- Must have: `photo`, `head`, `text`, `mark`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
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
   "style": "filing",
   "start": 0,
   "end": 2.7,
   "photo": "office",
   "head": "Annual store count",
   "text": "At the end of 2024 the chain had 19,502 restaurants in the United States, down from about 27,100 in 2015.",
   "mark": "19,502 restaurants",
   "source": "Source: Subway franchise disclosure documents. Page made for this film"
  }
 ]
}
```

</details>

## `circled`

One phrase circled in red. **The moment for it:** A famous claim turned out wrong.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `circled`: One phrase circled in red.
- The moment for it: A famous claim turned out wrong. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The exact quotation, who said it, when, and a one-word remark. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Quotations you cannot trace.
- Must have: `photo`, `text`, `mark`. It also reads: `remark`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
 "step": 30,
 "credits": {
  "brokers.jpg": {
   "title": "Stockbrokers at the New York Stock Exchange",
   "author": "Associated Press",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Stockbrokers_at_the_New_York_Stock_Exchange.jpg"
  }
 },
 "pictures": {"brokers": {"make": "photo", "file": "brokers.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "circled",
   "start": 0,
   "end": 2.4,
   "photo": "brokers",
   "text": "Stock prices have reached what looks like a permanently high plateau.",
   "mark": "permanently high",
   "remark": "wrong",
   "source": "Irving Fisher, economist, October 1929"
  }
 ]
}
```

</details>

## `scroller`

A web page scrolling to the line. **The moment for it:** A web page holds the fact.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `scroller`: A web page scrolling to the line.
- The moment for it: A web page holds the fact. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The address, the sentence and the phrase to mark. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A page you have not opened.
- Must have: `photo`, `text`, `address`. It also reads: `mark`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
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
   "style": "scroller",
   "start": 0,
   "end": 2.7,
   "photo": "nyse",
   "address": "federalreservehistory.org",
   "text": "The Dow did not return to its pre-crash heights until November 1954.",
   "mark": "November 1954",
   "source": "Source: Federal Reserve History"
  }
 ]
}
```

</details>

## `post`

A public post with a face. **The moment for it:** Somebody said it in public.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `post`: A public post with a face.
- The moment for it: Somebody said it in public. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The exact words, the date, the source and a licensed portrait. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Inventing a post for a real person.
- Must have: `photo`, `face`, `name`, `date`, `text`. It also reads: `mark`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
 "step": 30,
 "credits": {
  "modelt.jpg": {
   "title": "A-line1913",
   "author": "Ford company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:A-line1913.jpg"
  },
  "ford.jpg": {
   "title": "Henry ford 1919 (cropped)",
   "author": "Hartsook, photographer.",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Henry_ford_1919_(cropped).jpg"
  }
 },
 "pictures": {
  "modelt": {"make": "photo", "file": "modelt.jpg", "tone": "colour"},
  "ford": {"make": "photo", "file": "ford.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "post",
   "start": 0,
   "end": 2.4,
   "photo": "modelt",
   "face": "ford",
   "name": "Henry Ford",
   "date": "On the Model T",
   "text": "Any customer can have a car painted any color that he wants so long as it is black.",
   "mark": "so long as it is black",
   "source": "Henry Ford, My Life and Work, 1922. Card made for this film"
  }
 ]
}
```

</details>

## `mail`

An email typed out. **The moment for it:** A message changed somebody's life.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `mail`: An email typed out.
- The moment for it: A message changed somebody's life. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The real message, or an example that says it is an example. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Private mail; real addresses.
- Must have: `photo`, `text`, `from`, `to`, `subject`. It also reads: `over`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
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
   "style": "mail",
   "start": 0,
   "end": 2.8,
   "photo": "office",
   "subject": "Rent goes up",
   "from": "Landlord",
   "to": "Shop owner",
   "text": "From next month your rent is double. Please sign by Friday.",
   "source": "Example message, not a real one"
  }
 ]
}
```

</details>

## `contract`

An agreement being signed. **The moment for it:** A clause nobody read.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `contract`: An agreement being signed.
- The moment for it: A clause nobody read. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One clause in plain words, the phrase to mark and who signs. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Presenting a sample as a real agreement.
- Must have: `photo`, `head`, `text`, `signer`. It also reads: `mark`, `seal`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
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
   "style": "contract",
   "start": 0,
   "end": 2.8,
   "photo": "street",
   "head": "Franchise Agreement",
   "text": "The owner pays a share of every sale, even in a month with no profit.",
   "mark": "even in a month with no profit",
   "signer": "A. Owner",
   "seal": "SIGNED",
   "source": "Example agreement, not a real one"
  }
 ]
}
```

</details>

## `ledger`

An account book filled by hand. **The moment for it:** A month's money in and out.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `ledger`: An account book filled by hand.
- The moment for it: A month's money in and out. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four or five lines and which one matters. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Rows that do not add up.
- Must have: `photo`, `head`, `data`. It also reads: `pick`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 5 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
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
   "style": "ledger",
   "start": 0,
   "end": 2.8,
   "photo": "oldstore",
   "head": "Shop account, June",
   "data": [
    ["Sales", "$40,000"],
    ["Food", "$12,000"],
    ["Staff", "$12,000"],
    ["Rent and fees", "$15,000"],
    ["Left", "$1,000"]
   ],
   "pick": 4,
   "source": "Example figures, not a real shop"
  }
 ]
}
```

</details>

## `clash`

Two statements against each other. **The moment for it:** Two statements contradict each other.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `clash`: Two statements against each other.
- The moment for it: Two statements contradict each other. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Both statements with their dates and a photograph for each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Cutting a quotation so its meaning changes.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 2 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
 "step": 30,
 "credits": {
  "nyse.jpg": {
   "title": "Sign of the New York Stock Exchange, Broad Street",
   "author": "Billie Grace Ward",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Sign_of_the_New_York_Stock_Exchange,_Broad_Street.jpg"
  },
  "brokers.jpg": {
   "title": "Stockbrokers at the New York Stock Exchange",
   "author": "Associated Press",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Stockbrokers_at_the_New_York_Stock_Exchange.jpg"
  },
  "crowd.jpg": {
   "title": "Crowds gathering outside New York Stock Exchange (2)",
   "author": "Associated Press",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Crowds_gathering_outside_New_York_Stock_Exchange_(2).jpg"
  }
 },
 "pictures": {
  "nyse": {"make": "photo", "file": "nyse.jpg", "tone": "colour"},
  "brokers": {"make": "photo", "file": "brokers.jpg", "tone": "colour"},
  "crowd": {"make": "photo", "file": "crowd.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "clash",
   "start": 0,
   "end": 2.7,
   "photo": "nyse",
   "items": [
    {
     "t": 0.15,
     "photo": "brokers",
     "from": "OCTOBER 1929",
     "text": "Prices are on a permanently high plateau",
     "mark": "permanently high"
    },
    {
     "t": 0.7,
     "photo": "crowd",
     "from": "JULY 1932",
     "text": "The Dow closes at 41, down 89 percent",
     "mark": "down 89 percent"
    }
   ],
   "source": "Source: Federal Reserve History. First line shortened from Irving Fisher"
  }
 ]
}
```

</details>

## `shredder`

A paper going through the shredder. **The moment for it:** A plan or promise was dropped.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `shredder`: A paper going through the shredder.
- The moment for it: A plan or promise was dropped. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The old plan in one sentence and the phrase that died. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Suggesting a real company destroyed evidence when nobody said so.
- Must have: `photo`, `head`, `text`. It also reads: `mark`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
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
   "style": "shredder",
   "start": 0,
   "end": 2.8,
   "photo": "office",
   "head": "The old plan",
   "text": "Open a new shop on every corner.",
   "mark": "every corner",
   "source": "Example page, not a real document"
  }
 ]
}
```

</details>

## `bill`

An invoice adding up to a shock. **The moment for it:** The total is the shock.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-papers`, style `bill`: An invoice adding up to a shock.
- The moment for it: The total is the shock. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four lines and their exact sum. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A total that does not match the lines.
- Must have: `photo`, `head`, `data`, `total`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 3 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-papers",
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
   "style": "bill",
   "start": 0,
   "end": 2.7,
   "photo": "mall",
   "head": "One closed shop",
   "data": [["Lease left to pay", "$60,000"], ["Equipment loan", "$45,000"], ["Back wages", "$15,000"]],
   "total": "$120,000 OWED",
   "source": "Example figures, not a real shop"
  }
 ]
}
```

</details>
