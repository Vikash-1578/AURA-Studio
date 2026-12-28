# Money charts: 22 prompts

Look `money-charts`. Figures over years. Rules and limits: [money/README.md](../money/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `crash`

A line falling, red under it. **The moment for it:** A price or index falls hard.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `crash`: A line falling, red under it.
- The moment for it: A price or index falls hard. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Five to eight year and value pairs from one source, and the fall in percent. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Starting the axis high to make a small fall look large.
- Must have: `photo`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `floor` (normally 0), `over`, `accent`.
- Length: about 2.4 s. The tested scene holds 7 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "crash",
   "start": 0,
   "end": 2.4,
   "photo": "crowd",
   "title": "THE CRASH",
   "sub": "DOW JONES, 1929 TO 1932",
   "data": [
    ["1929", 381],
    ["NOV 1929", 199],
    ["APR 1930", 294],
    ["DEC 1930", 158],
    ["FEB 1931", 194],
    ["DEC 1931", 74],
    ["JULY 1932", 41]
   ],
   "source": "Source: Dow Jones closing values, Federal Reserve History",
   "words": [{"text": "DOWN 89%", "t": 1.5, "tone": "red"}]
  }
 ]
}
```

</details>

## `climb`

A line rising, green under it. **The moment for it:** A share or price rises.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `climb`: A line rising, green under it.
- The moment for it: A share or price rises. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to eight pairs from one source. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Adding a wiggle between real points.
- Must have: `photo`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `floor` (normally 0), `over`, `accent`.
- Length: about 2.4 s. The tested scene holds 3 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "modelt.jpg": {
   "title": "A-line1913",
   "author": "Ford company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:A-line1913.jpg"
  }
 },
 "pictures": {"modelt": {"make": "photo", "file": "modelt.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "climb",
   "start": 0,
   "end": 2.4,
   "photo": "modelt",
   "title": "FORD SPEEDS UP",
   "sub": "SHARE OF ALL U.S. CARS",
   "suffix": "%",
   "data": [["1908", 15], ["1914", 48], ["1923", 57]],
   "source": "Source: IEEE Spectrum, August 1908"
  }
 ]
}
```

</details>

## `race`

Bars overtaking each other by year. **The moment for it:** Rivals overtake each other over the years.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `race`: Bars overtaking each other by year.
- The moment for it: Rivals overtake each other over the years. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The same measure for each name in two or more years. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Different measures for different companies.
- Must have: `photo`, `names`, `frames`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `over`, `accent`.
- Length: about 2.7 s. The tested scene holds 3 `names`, 2 `frames`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "shelves.jpg": {
   "title": "Detergents-department-ramat-gan-supermarket-october-2015",
   "author": "Rakoon",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Detergents-department-ramat-gan-supermarket-october-2015.jpg"
  }
 },
 "pictures": {"shelves": {"make": "photo", "file": "shelves.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "race",
   "start": 0,
   "end": 2.7,
   "photo": "shelves",
   "title": "WHO HAS MOST SHOPS?",
   "sub": "THOUSANDS OF U.S. STORES",
   "places": 1,
   "names": ["SUBWAY", "STARBUCKS", "MCDONALD'S"],
   "frames": [{"at": 2015, "v": [27.1, 12.5, 14.3]}, {"at": 2025, "v": [18.8, 16.9, 13.7]}],
   "source": "Source: company filings, rounded"
  }
 ]
}
```

</details>

## `candles`

Candles, one per day. **The moment for it:** A few nervous days on the market.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `candles`: Candles, one per day.
- The moment for it: A few nervous days on the market. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Daily closes, with high and low when you have them. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Weeks of data; eight days is a full frame.
- Must have: `photo`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `over`, `accent`.
- Length: about 2.4 s. The tested scene holds 8 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "candles",
   "start": 0,
   "end": 2.4,
   "photo": "brokers",
   "title": "EIGHT DAYS",
   "sub": "DOW JONES, OCTOBER 1929",
   "data": [
    ["23", 326.51, 305.85],
    ["24", 305.85, 299.47],
    ["25", 299.47, 301.22],
    ["26", 301.22, 298.97],
    ["28", 298.97, 260.64],
    ["29", 260.64, 230.07],
    ["30", 230.07, 258.47],
    ["31", 258.47, 273.51]
   ],
   "source": "Source: Dow Jones daily closes. Each candle opens at the last close"
  }
 ]
}
```

</details>

## `skyline`

Bars as lit towers. **The moment for it:** A count of shops, homes or factories per year.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `skyline`: Bars as lit towers.
- The moment for it: A count of shops, homes or factories per year. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four to six values of one count. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Percentages.
- Must have: `photo`, `data`. It also reads: `accent`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally "").
- Length: about 2.4 s. The tested scene holds 6 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "skyline",
   "start": 0,
   "end": 2.4,
   "photo": "skyline",
   "title": "SHOPS GOING DARK",
   "sub": "SUBWAY, THOUSANDS OF U.S. STORES",
   "places": 1,
   "data": [["2015", 27.1], ["2017", 25.9], ["2019", 23.8], ["2021", 21.1], ["2023", 20.1], ["2025", 18.8]],
   "source": "Source: Subway franchise disclosure documents, U.S. stores"
  }
 ]
}
```

</details>

## `coins`

Coins dropping into stacks. **The moment for it:** A small price goes up or down.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `coins`: Coins dropping into stacks.
- The moment for it: A small price goes up or down. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five prices in one currency. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Sums in millions; use bills.
- Must have: `photo`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `accent`.
- Length: about 2.4 s. The tested scene holds 4 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "coins",
   "start": 0,
   "end": 2.4,
   "photo": "coins",
   "title": "PRICE OF A MODEL T",
   "prefix": "$",
   "data": [["1910", 950], ["1914", 490], ["1921", 355], ["1925", 290]],
   "source": "Source: Model T price lists, 1909 to 1925"
  }
 ]
}
```

</details>

## `bills`

Bundles of notes piling up. **The moment for it:** A sum changed by a lot.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `bills`: Bundles of notes piling up.
- The moment for it: A sum changed by a lot. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four sums and a freely licensed picture of a note. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Comparing two currencies.
- Must have: `photo`, `note`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `accent`.
- Length: about 2.4 s. The tested scene holds 3 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "vault.jpg": {
   "title": "Cleveland FRB Vault Door - brightened",
   "author": "Spamguy at English Wikipedia",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Cleveland_FRB_Vault_Door_-_brightened.jpg"
  },
  "cash.jpg": {
   "title": "U.S. hundred dollar bill, 1999",
   "author": "United States Treasury",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:U.S._hundred_dollar_bill,_1999.jpg"
  }
 },
 "pictures": {
  "vault": {"make": "photo", "file": "vault.jpg", "tone": "colour"},
  "cash": {"make": "photo", "file": "cash.jpg", "tone": "colour", "crop": [0.012, 0.02, 0.985, 0.985]}
 },
 "scenes": [
  {
   "style": "bills",
   "start": 0,
   "end": 2.4,
   "photo": "vault",
   "note": "cash",
   "title": "SAME CAR, LESS CASH",
   "prefix": "$",
   "data": [["1910", 950], ["1914", 490], ["1925", 290]],
   "source": "Source: Model T price lists, 1909 to 1925"
  }
 ]
}
```

</details>

## `waterfall`

What adds and what takes away. **The moment for it:** How a price turns into a small profit.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `waterfall`: What adds and what takes away.
- The moment for it: How a price turns into a small profit. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The start sum, each cost with its sign and the rest. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Costs that do not add up to the end figure.
- Must have: `photo`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `accent`.
- Length: about 2.4 s. The tested scene holds 6 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "waterfall",
   "start": 0,
   "end": 2.4,
   "photo": "burger",
   "title": "WHERE PROFIT GOES",
   "sub": "ONE $10 MEAL",
   "prefix": "$",
   "accent": "gold",
   "data": [["PRICE", 10, true], ["FOOD", -3], ["STAFF", -3], ["RENT", -1], ["OTHER", -2], ["LEFT", 1, true]],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `donut`

Shares around a picture. **The moment for it:** One part of the whole surprises.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `donut`: Shares around a picture.
- The moment for it: One part of the whole surprises. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four or five shares that add up to 100 and which one to pick. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than six slices.
- Must have: `photo`, `data`. It also reads: `inside`, `pick` (normally 0), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `over`, `accent`.
- Length: about 2.4 s. The tested scene holds 5 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "shelves.jpg": {
   "title": "Detergents-department-ramat-gan-supermarket-october-2015",
   "author": "Rakoon",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Detergents-department-ramat-gan-supermarket-october-2015.jpg"
  },
  "sub.jpg": {
   "title": "Submarine sandwich sub subway",
   "author": "Pixabay",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Submarine_sandwich_sub_subway.jpg"
  }
 },
 "pictures": {
  "shelves": {"make": "photo", "file": "shelves.jpg", "tone": "colour"},
  "sub": {"make": "photo", "file": "sub.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "donut",
   "start": 0,
   "end": 2.4,
   "photo": "shelves",
   "inside": "sub",
   "title": "ONE SANDWICH",
   "pick": 3,
   "data": [["FOOD", 30], ["STAFF", 30], ["RENT", 12], ["ROYALTY", 13], ["OTHER", 15]],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `treemap`

Blocks sized by share. **The moment for it:** Who gets the largest piece.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `treemap`: Blocks sized by share.
- The moment for it: Who gets the largest piece. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five shares with short names. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Shares that are nearly equal.
- Must have: `photo`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s. The tested scene holds 4 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "ship.jpg": {
   "title": "Eco mistral, Container Ship, IMO 1020643, Port of Rotterdam pic1",
   "author": "Alfvanbeem",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Eco_mistral,_Container_Ship,_IMO_1020643,_Port_of_Rotterdam_pic1.jpg"
  },
  "steel.jpg": {
   "title": "Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7",
   "author": "Historic American Engineering Record, creator Pittsburgh Steel Company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7.jpg"
  },
  "shelves.jpg": {
   "title": "Detergents-department-ramat-gan-supermarket-october-2015",
   "author": "Rakoon",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Detergents-department-ramat-gan-supermarket-october-2015.jpg"
  },
  "fed.jpg": {
   "title": "Eccles Building (26088200676)",
   "author": "Federalreserve",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eccles_Building_(26088200676).jpg"
  }
 },
 "pictures": {
  "ship": {"make": "photo", "file": "ship.jpg", "tone": "colour"},
  "steel": {"make": "photo", "file": "steel.jpg", "tone": "colour", "crop": [0.03, 0.04, 0.97, 0.95]},
  "shelves": {"make": "photo", "file": "shelves.jpg", "tone": "colour"},
  "fed": {"make": "photo", "file": "fed.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "treemap",
   "start": 0,
   "end": 2.4,
   "photo": "ship",
   "title": "WHO GETS THE MONEY",
   "data": [["FACTORY", 40, "steel"], ["SHIPPING", 15, "ship"], ["SHOP", 30, "shelves"], ["TAX", 15, "fed"]],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `gauge`

A needle in a danger dial. **The moment for it:** One figure is dangerously high.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `gauge`: A needle in a danger dial.
- The moment for it: One figure is dangerously high. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The range, the value and what the value measures. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Several figures; a range chosen to scare.
- Must have: `photo`, `range`, `value`. It also reads: `accent`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally "").
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "gauge",
   "start": 0,
   "end": 2.4,
   "photo": "nyse",
   "title": "FALL FROM THE TOP",
   "range": [0, 100],
   "value": 89,
   "suffix": "%",
   "accent": "red",
   "source": "Source: Dow Jones closing values, Federal Reserve History"
  }
 ]
}
```

</details>

## `odometer`

Big rolling digits. **The moment for it:** A total so big it should roll.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `odometer`: Big rolling digits.
- The moment for it: A total so big it should roll. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The final number and its unit. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small numbers; use words with a count.
- Must have: `photo`, `to`. It also reads: `from` (normally 0), `unit`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `over`, `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "modelt.jpg": {
   "title": "A-line1913",
   "author": "Ford company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:A-line1913.jpg"
  }
 },
 "pictures": {"modelt": {"make": "photo", "file": "modelt.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "odometer",
   "start": 0,
   "end": 2.4,
   "photo": "modelt",
   "title": "FORD MODEL T",
   "to": 15000000,
   "unit": "CARS SOLD",
   "source": "Source: IEEE Spectrum"
  }
 ]
}
```

</details>

## `window`

The photograph shows through the rise. **The moment for it:** Growth, with the product seen through it.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `window`: The photograph shows through the rise.
- The moment for it: Growth, with the product seen through it. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or more values and a bright picture for the inside. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Falling values; use crash.
- Must have: `photo`, `data`. It also reads: `inside`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `floor` (normally 0), `over`, `accent`.
- Length: about 2.4 s. The tested scene holds 3 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "oil.jpg": {
   "title": "Oil wells just offshore at Summerland, California, c.1915",
   "author": "G.H. Eldridge (1854–1905)",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Oil_wells_just_offshore_at_Summerland,_California,_c.1915.jpg"
  },
  "skyline.jpg": {
   "title": "Manhattan Skyline (95010593)",
   "author": "Sushant Sakhalkar",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Manhattan_Skyline_(95010593).jpeg"
  }
 },
 "pictures": {
  "oil": {"make": "photo", "file": "oil.jpg", "tone": "colour"},
  "skyline": {"make": "photo", "file": "skyline.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "window",
   "start": 0,
   "end": 2.4,
   "photo": "oil",
   "inside": "skyline",
   "title": "CARS MADE A YEAR",
   "sub": "FORD MODEL T, THOUSANDS",
   "data": [["1913", 200], ["1919", 820], ["1923", 1800]],
   "source": "Source: CarWhere Research, rounded"
  }
 ]
}
```

</details>

## `cross`

Two lines trading places. **The moment for it:** One rises while the other falls and they trade places.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `cross`: Two lines trading places.
- The moment for it: One rises while the other falls and they trade places. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two lines with the same unit and years. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Two different scales on one chart.
- Must have: `photo`, `lines`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `over`, `accent`.
- Length: about 2.4 s. The tested scene holds 2 `lines`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "cross",
   "start": 0,
   "end": 2.4,
   "photo": "street",
   "title": "TRADING PLACES",
   "sub": "THOUSANDS OF U.S. STORES",
   "places": 1,
   "lines": [
    {"name": "SUBWAY", "tone": "green", "data": [["2015", 27.1], ["2025", 18.8]]},
    {"name": "STARBUCKS", "tone": "gold", "data": [["2015", 12.5], ["2025", 16.9]]}
   ],
   "source": "Source: company filings, rounded"
  }
 ]
}
```

</details>

## `icons`

Out of a hundred, some disappear. **The moment for it:** So many out of a hundred disappeared.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `icons`: Out of a hundred, some disappear.
- The moment for it: So many out of a hundred disappeared. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The share lost, rounded, and an icon that fits. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Shares below three percent; nothing seems to happen.
- Must have: `photo`, `of`, `lost`, `icon`. It also reads: `accent`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `over`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "icons",
   "start": 0,
   "end": 2.4,
   "photo": "mall",
   "title": "SHOPS THAT VANISHED",
   "sub": "SUBWAY, 2015 TO 2025",
   "icon": "shop",
   "of": 100,
   "lost": 31,
   "accent": "gold",
   "source": "Source: Subway franchise disclosure documents, U.S. stores"
  }
 ]
}
```

</details>

## `receipt`

A till prints where the money goes. **The moment for it:** Where a customer's money goes.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `receipt`: A till prints where the money goes.
- The moment for it: Where a customer's money goes. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four or five costs that add up to the bill. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than six lines; they cannot be read.
- Must have: `photo`, `shop`, `data`. It also reads: `pick`, `places` (normally 2), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `prefix` (normally ""), `suffix` (normally ""), `accent`.
- Length: about 2.7 s. The tested scene holds 5 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "receipt",
   "start": 0,
   "end": 2.7,
   "photo": "oldstore",
   "shop": "THE $10 MEAL",
   "prefix": "$",
   "pick": 4,
   "data": [["FOOD", 3], ["STAFF", 3], ["RENT", 1], ["EVERYTHING ELSE", 2], ["PROFIT", 1]],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `ticker`

Share boards running past. **The moment for it:** Several shares or prices moved on one day.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `ticker`: Share boards running past.
- The moment for it: Several shares or prices moved on one day. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five names with value and move. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Old prices without their date.
- Must have: `photo`, `items`. It also reads: `pick` (normally 0), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `accent`.
- Length: about 2.4 s. The tested scene holds 3 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "ticker",
   "start": 0,
   "end": 2.4,
   "photo": "nyse",
   "prefix": "",
   "items": [
    {"name": "DOW, 29 OCT", "v": 230.07, "move": -12},
    {"name": "DOW, 30 OCT", "v": 258.47, "move": 12},
    {"name": "DOW, 28 OCT", "v": 260.64, "move": -13}
   ],
   "source": "Source: Dow Jones daily closes, 1929"
  }
 ]
}
```

</details>

## `slope`

Before and after. **The moment for it:** Two moments only: before and after.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `slope`: Before and after.
- The moment for it: Two moments only: before and after. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four names with both values. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Anything where the years between matter.
- Must have: `photo`, `ends`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `over`, `accent`.
- Length: about 2.4 s. The tested scene holds 2 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "modelt.jpg": {
   "title": "A-line1913",
   "author": "Ford company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:A-line1913.jpg"
  }
 },
 "pictures": {"modelt": {"make": "photo", "file": "modelt.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "slope",
   "start": 0,
   "end": 2.4,
   "photo": "modelt",
   "title": "CHEAPER EVERY YEAR",
   "ends": ["1909", "1925"],
   "prefix": "$",
   "data": [["TOURING", 850, 290], ["COUPE", 950, 520]],
   "source": "Source: Model T price lists, 1909 to 1925"
  }
 ]
}
```

</details>

## `bubbles`

Bubbles sized by value. **The moment for it:** A few sizes compared without exact reading.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `bubbles`: Bubbles sized by value.
- The moment for it: A few sizes compared without exact reading. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four values of one measure. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Values that are close to each other.
- Must have: `photo`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `accent`.
- Length: about 2.4 s. The tested scene holds 3 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "street.jpg": {
   "title": "Milang. The Lake Hotel first licensed in 1856 just after the River Murray paddle steam trade began. Oldest part on the right. Additions made later in the 19th century. (29934439577)",
   "author": "denisbin from Adelaide, Australia",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Milang._The_Lake_Hotel_first_licensed_in_1856_just_after_the_River_Murray_paddle_steam_trade_began._Oldest_part_on_the_right._Additions_made_later_in_the_19th_century._(29934439577).jpg"
  },
  "sub.jpg": {
   "title": "Submarine sandwich sub subway",
   "author": "Pixabay",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Submarine_sandwich_sub_subway.jpg"
  },
  "burger.jpg": {
   "title": "Lunch-fast-food-hamburger-bacon (24031285020)",
   "author": "www.Pixel.la Free Stock Photos",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lunch-fast-food-hamburger-bacon_(24031285020).jpg"
  }
 },
 "pictures": {
  "street": {"make": "photo", "file": "street.jpg", "tone": "colour"},
  "sub": {"make": "photo", "file": "sub.jpg", "tone": "colour"},
  "burger": {"make": "photo", "file": "burger.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "bubbles",
   "start": 0,
   "end": 2.4,
   "photo": "street",
   "title": "U.S. STORES, 2025",
   "sub": "THOUSANDS",
   "places": 1,
   "data": [["SUBWAY", 18.8, "sub"], ["STARBUCKS", 16.9], ["MCDONALD'S", 13.7, "burger"]],
   "source": "Source: company filings, rounded"
  }
 ]
}
```

</details>

## `slicednote`

A banknote cut into shares. **The moment for it:** Follow one hundred of something.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `slicednote`: A banknote cut into shares.
- The moment for it: Follow one hundred of something. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Shares that add up to 100 and a picture of a note. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Shares with decimals.
- Must have: `photo`, `note`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `accent`.
- Length: about 2.4 s. The tested scene holds 4 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "shelves.jpg": {
   "title": "Detergents-department-ramat-gan-supermarket-october-2015",
   "author": "Rakoon",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Detergents-department-ramat-gan-supermarket-october-2015.jpg"
  },
  "cash.jpg": {
   "title": "U.S. hundred dollar bill, 1999",
   "author": "United States Treasury",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:U.S._hundred_dollar_bill,_1999.jpg"
  }
 },
 "pictures": {
  "shelves": {"make": "photo", "file": "shelves.jpg", "tone": "colour"},
  "cash": {"make": "photo", "file": "cash.jpg", "tone": "colour", "crop": [0.012, 0.02, 0.985, 0.985]}
 },
 "scenes": [
  {
   "style": "slicednote",
   "start": 0,
   "end": 2.4,
   "photo": "shelves",
   "note": "cash",
   "title": "FOLLOW $100",
   "prefix": "$",
   "data": [["FOOD", 30], ["STAFF", 30], ["RENT AND BILLS", 30], ["PROFIT", 10]],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `heartbeat`

A heart monitor for a nervous market. **The moment for it:** A market panics for a few days.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `heartbeat`: A heart monitor for a nervous market.
- The moment for it: A market panics for a few days. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to six daily moves in percent. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calm years.
- Must have: `photo`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `over`, `accent`.
- Length: about 2.4 s. The tested scene holds 4 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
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
   "style": "heartbeat",
   "start": 0,
   "end": 2.4,
   "photo": "crowd",
   "title": "",
   "data": [["24 OCT", -2], ["28 OCT", -13], ["29 OCT", -12], ["30 OCT", 12]],
   "source": "Source: Dow Jones, October 1929, rounded"
  }
 ]
}
```

</details>

## `compound`

Savings growing on themselves for decades. **The moment for it:** Savings or debt grow over decades.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-charts`, style `compound`: Savings growing on themselves for decades.
- The moment for it: Savings or debt grow over decades. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Monthly sum, yearly rate and years, named as an example. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Promising a return; it is arithmetic, not advice.
- Must have: `photo`, `monthly`, `rate`, `years`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `places` (normally 0), `prefix` (normally ""), `suffix` (normally ""), `over`, `accent`.
- Length: about 3.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-charts",
 "step": 30,
 "credits": {
  "vault.jpg": {
   "title": "Cleveland FRB Vault Door - brightened",
   "author": "Spamguy at English Wikipedia",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Cleveland_FRB_Vault_Door_-_brightened.jpg"
  }
 },
 "pictures": {"vault": {"make": "photo", "file": "vault.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "compound",
   "start": 0,
   "end": 3.4,
   "photo": "vault",
   "title": "$100 A MONTH",
   "sub": "AT 7% A YEAR, FOR 30 YEARS",
   "prefix": "$",
   "monthly": 100,
   "rate": 7,
   "years": 30,
   "source": "Worked example: 7% a year, added monthly. Real returns change"
  }
 ]
}
```

</details>
