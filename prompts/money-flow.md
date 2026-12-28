# Where the money goes: 11 prompts

Look `money-flow`. Who gets paid, what leaks. Rules and limits: [money/README.md](../money/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `chain`

Notes travel from hand to hand. **The moment for it:** Who gets paid, hand to hand.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `chain`: Notes travel from hand to hand.
- The moment for it: Who gets paid, hand to hand. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five people or firms in order, with photographs. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A chain that splits; use tree.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 4 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
 "step": 30,
 "credits": {
  "shelves.jpg": {
   "title": "Detergents-department-ramat-gan-supermarket-october-2015",
   "author": "Rakoon",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Detergents-department-ramat-gan-supermarket-october-2015.jpg"
  },
  "oldstore.jpg": {
   "title": "Lelystad bijna gereed. Een supermarkt wordt ingericht, Bestanddeelnr 920-7403",
   "author": "Ron Kroon / Anefo",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lelystad_bijna_gereed._Een_supermarkt_wordt_ingericht,_Bestanddeelnr_920-7403.jpg"
  },
  "street.jpg": {
   "title": "Milang. The Lake Hotel first licensed in 1856 just after the River Murray paddle steam trade began. Oldest part on the right. Additions made later in the 19th century. (29934439577)",
   "author": "denisbin from Adelaide, Australia",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Milang._The_Lake_Hotel_first_licensed_in_1856_just_after_the_River_Murray_paddle_steam_trade_began._Oldest_part_on_the_right._Additions_made_later_in_the_19th_century._(29934439577).jpg"
  },
  "office.jpg": {
   "title": "LOOM office workspaces",
   "author": "Loominade",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:LOOM_office_workspaces.jpg"
  },
  "nyse.jpg": {
   "title": "Sign of the New York Stock Exchange, Broad Street",
   "author": "Billie Grace Ward",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Sign_of_the_New_York_Stock_Exchange,_Broad_Street.jpg"
  }
 },
 "pictures": {
  "shelves": {"make": "photo", "file": "shelves.jpg", "tone": "colour"},
  "oldstore": {"make": "photo", "file": "oldstore.jpg", "tone": "colour"},
  "street": {"make": "photo", "file": "street.jpg", "tone": "colour"},
  "office": {"make": "photo", "file": "office.jpg", "tone": "colour"},
  "nyse": {"make": "photo", "file": "nyse.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "chain",
   "start": 0,
   "end": 2.7,
   "photo": "shelves",
   "title": "WHO GETS PAID?",
   "items": [
    {"t": 0.15, "photo": "oldstore", "name": "CUSTOMER"},
    {"t": 0.5, "photo": "street", "name": "SHOP"},
    {"t": 0.85, "photo": "office", "name": "HEAD OFFICE"},
    {"t": 1.2, "photo": "nyse", "name": "INVESTORS"}
   ]
  }
 ]
}
```

</details>

## `tree`

One pot splits between many. **The moment for it:** One pot is shared out.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `tree`: One pot splits between many.
- The moment for it: One pot is shared out. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The total and three to five parts that add up. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Parts without a total.
- Must have: `photo`, `top`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 4 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
 "step": 30,
 "credits": {
  "vault.jpg": {
   "title": "Cleveland FRB Vault Door - brightened",
   "author": "Spamguy at English Wikipedia",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Cleveland_FRB_Vault_Door_-_brightened.jpg"
  },
  "burger.jpg": {
   "title": "Lunch-fast-food-hamburger-bacon (24031285020)",
   "author": "www.Pixel.la Free Stock Photos",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lunch-fast-food-hamburger-bacon_(24031285020).jpg"
  },
  "oldstore.jpg": {
   "title": "Lelystad bijna gereed. Een supermarkt wordt ingericht, Bestanddeelnr 920-7403",
   "author": "Ron Kroon / Anefo",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lelystad_bijna_gereed._Een_supermarkt_wordt_ingericht,_Bestanddeelnr_920-7403.jpg"
  },
  "street.jpg": {
   "title": "Milang. The Lake Hotel first licensed in 1856 just after the River Murray paddle steam trade began. Oldest part on the right. Additions made later in the 19th century. (29934439577)",
   "author": "denisbin from Adelaide, Australia",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Milang._The_Lake_Hotel_first_licensed_in_1856_just_after_the_River_Murray_paddle_steam_trade_began._Oldest_part_on_the_right._Additions_made_later_in_the_19th_century._(29934439577).jpg"
  },
  "fed.jpg": {
   "title": "Eccles Building (26088200676)",
   "author": "Federalreserve",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eccles_Building_(26088200676).jpg"
  }
 },
 "pictures": {
  "vault": {"make": "photo", "file": "vault.jpg", "tone": "colour"},
  "burger": {"make": "photo", "file": "burger.jpg", "tone": "colour"},
  "oldstore": {"make": "photo", "file": "oldstore.jpg", "tone": "colour"},
  "street": {"make": "photo", "file": "street.jpg", "tone": "colour"},
  "fed": {"make": "photo", "file": "fed.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "tree",
   "start": 0,
   "end": 2.6,
   "photo": "vault",
   "title": "ONE POT, MANY HANDS",
   "top": {"name": "SALES", "value": "$100"},
   "items": [
    {"t": 0.45, "photo": "burger", "name": "FOOD"},
    {"t": 0.65, "photo": "oldstore", "name": "STAFF"},
    {"t": 0.85, "photo": "street", "name": "RENT"},
    {"t": 1.05, "photo": "fed", "name": "TAX"}
   ]
  }
 ]
}
```

</details>

## `loop`

Money going round in a circle. **The moment for it:** Money goes round and comes back.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `loop`: Money going round in a circle.
- The moment for it: Money goes round and comes back. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four stations in a circle. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A path with an end.
- Must have: `photo`, `items`. It also reads: `middle`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 4 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
 "step": 30,
 "credits": {
  "skyline.jpg": {
   "title": "Manhattan Skyline (95010593)",
   "author": "Sushant Sakhalkar",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Manhattan_Skyline_(95010593).jpeg"
  },
  "fed.jpg": {
   "title": "Eccles Building (26088200676)",
   "author": "Federalreserve",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eccles_Building_(26088200676).jpg"
  },
  "street.jpg": {
   "title": "Milang. The Lake Hotel first licensed in 1856 just after the River Murray paddle steam trade began. Oldest part on the right. Additions made later in the 19th century. (29934439577)",
   "author": "denisbin from Adelaide, Australia",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Milang._The_Lake_Hotel_first_licensed_in_1856_just_after_the_River_Murray_paddle_steam_trade_began._Oldest_part_on_the_right._Additions_made_later_in_the_19th_century._(29934439577).jpg"
  },
  "modelt.jpg": {
   "title": "A-line1913",
   "author": "Ford company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:A-line1913.jpg"
  },
  "shelves.jpg": {
   "title": "Detergents-department-ramat-gan-supermarket-october-2015",
   "author": "Rakoon",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Detergents-department-ramat-gan-supermarket-october-2015.jpg"
  }
 },
 "pictures": {
  "skyline": {"make": "photo", "file": "skyline.jpg", "tone": "colour"},
  "fed": {"make": "photo", "file": "fed.jpg", "tone": "colour"},
  "street": {"make": "photo", "file": "street.jpg", "tone": "colour"},
  "modelt": {"make": "photo", "file": "modelt.jpg", "tone": "colour"},
  "shelves": {"make": "photo", "file": "shelves.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "loop",
   "start": 0,
   "end": 2.6,
   "photo": "skyline",
   "title": "ROUND AND ROUND",
   "middle": "AGAIN",
   "items": [
    {"photo": "fed", "name": "BANK"},
    {"photo": "street", "name": "SHOP"},
    {"photo": "modelt", "name": "WORKER"},
    {"photo": "shelves", "name": "SPENDING"}
   ]
  }
 ]
}
```

</details>

## `leak`

A tank of cash with holes. **The moment for it:** Money disappears while nobody looks.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `leak`: A tank of cash with holes.
- The moment for it: Money disappears while nobody looks. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four leaks and how much is left. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than four holes.
- Must have: `photo`, `items`, `total`, `left`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 3 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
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
   "style": "leak",
   "start": 0,
   "end": 2.8,
   "photo": "mall",
   "title": "WHERE DID IT GO?",
   "total": 10000,
   "left": 0.18,
   "items": [{"t": 0.4, "name": "RENT"}, {"t": 0.75, "name": "FEES"}, {"t": 1.1, "name": "DEBT"}],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `funnel`

Many at the top, few at the bottom. **The moment for it:** Many start and few finish.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `funnel`: Many at the top, few at the bottom.
- The moment for it: Many start and few finish. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five counts, each smaller than the last. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Counts of different groups.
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
 "look": "money-flow",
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
   "style": "funnel",
   "start": 0,
   "end": 2.4,
   "photo": "crowd",
   "title": "FROM STREET TO SALE",
   "data": [["PEOPLE WALK PAST", 1000], ["LOOK INSIDE", 300], ["COME IN", 80], ["BUY", 20]],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `fish`

A big company eats the small ones. **The moment for it:** A giant buys its rivals.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `fish`: A big company eats the small ones.
- The moment for it: A giant buys its rivals. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The buyer and two or three names it bought. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Mergers of equals.
- Must have: `photo`, `top`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 3 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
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
 "scenes": [
  {
   "style": "fish",
   "start": 0,
   "end": 2.8,
   "photo": "ship",
   "title": "BUY THE RIVAL",
   "top": {"name": "GIANT"},
   "items": [{"name": "SMALL"}, {"name": "LOCAL"}, {"name": "FAMILY SHOP"}]
  }
 ]
}
```

</details>

## `belt`

A conveyor that jams. **The moment for it:** One missing thing stops everything.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `belt`: A conveyor that jams.
- The moment for it: One missing thing stops everything. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: What is blocked, in two words, and what follows. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Slow decline; use tide.
- Must have: `photo`, `block`. It also reads: `jam` (normally 1.2), `remark` (normally ""), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
 "step": 30,
 "credits": {
  "steel.jpg": {
   "title": "Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7",
   "author": "Historic American Engineering Record, creator Pittsburgh Steel Company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7.jpg"
  }
 },
 "pictures": {"steel": {"make": "photo", "file": "steel.jpg", "tone": "colour", "crop": [0.03, 0.04, 0.97, 0.95]}},
 "scenes": [
  {
   "style": "belt",
   "start": 0,
   "end": 2.7,
   "photo": "steel",
   "title": "THE BOTTLENECK",
   "jam": 1.2,
   "block": "NO DRIVERS",
   "remark": "EVERYTHING STOPS"
  }
 ]
}
```

</details>

## `tide`

The water drops and boats are stranded. **The moment for it:** Easy money dries up and somebody is stranded.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `tide`: The water drops and boats are stranded.
- The moment for it: Easy money dries up and somebody is stranded. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: What the water is, and two or three who depend on it. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Real floods.
- Must have: `photo`, `items`, `water`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 3 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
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
 "scenes": [
  {
   "style": "tide",
   "start": 0,
   "end": 2.7,
   "photo": "ship",
   "title": "WHEN CREDIT DRIES UP",
   "water": "CHEAP LOANS",
   "items": [{"name": "BANK"}, {"name": "SHOP"}, {"name": "FACTORY"}]
  }
 ]
}
```

</details>

## `lift`

A lift between price floors. **The moment for it:** A price moves between floors.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `lift`: A lift between price floors.
- The moment for it: A price moves between floors. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four prices as floors, the start and the end. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Prices with cents that crowd the sign.
- Must have: `photo`, `floors`, `to`. It also reads: `from`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s. The tested scene holds 4 `floors`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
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
   "style": "lift",
   "start": 0,
   "end": 2.4,
   "photo": "modelt",
   "title": "PRICE GOES DOWN",
   "sub": "MODEL T TOURING CAR",
   "floors": ["$290", "$490", "$690", "$850"],
   "to": 0,
   "source": "Source: Model T price lists, 1909 to 1925",
   "from": 3
  }
 ]
}
```

</details>

## `inflation`

A coin that buys less each year. **The moment for it:** The same coin buys less.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `inflation`: A coin that buys less each year.
- The moment for it: The same coin buys less. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The coin, the years and what is left of its value, with how you worked it out. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A rate without its country and years.
- Must have: `photo`, `coin`, `left`, `years`, `worth`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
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
   "style": "inflation",
   "start": 0,
   "end": 2.6,
   "photo": "coins",
   "title": "SAME DOLLAR",
   "coin": "$1",
   "left": 0.5,
   "worth": 1,
   "years": [1, 24],
   "source": "Example: 3% inflation a year for 24 years"
  }
 ]
}
```

</details>

## `river`

One stream of money splitting into costs. **The moment for it:** One stream of money splits into costs.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-flow`, style `river`: One stream of money splitting into costs.
- The moment for it: One stream of money splits into costs. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The start, the shares that add up to it and which share is good. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than six branches.
- Must have: `photo`, `from`, `data`. It also reads: `good`, `prefix` (normally ""), `suffix` (normally ""), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 5 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-flow",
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
   "style": "river",
   "start": 0,
   "end": 3.0,
   "photo": "burger",
   "title": "WHERE $10 GOES",
   "prefix": "$",
   "data": [["FOOD", 3], ["STAFF", 3], ["RENT", 1], ["OTHER", 2], ["LEFT", 1]],
   "good": 4,
   "source": "Example figures, not a real company",
   "from": "$10 MEAL"
  }
 ]
}
```

</details>
