# Brands and shops: 11 prompts

Look `money-brands`. Products, prices, shops. Rules and limits: [money/README.md](../money/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `hero`

The product alone on one bright colour. **The moment for it:** A product opens the story.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `hero`: The product alone on one bright colour.
- The moment for it: A product opens the story. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A clean cut-out of the product without its logo, and one big word. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A photograph with other products in it.
- Must have: `photo`, `thing`, `big`. It also reads: `accent`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5).
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-brands",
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
  "sub_cut": {"make": "subject", "file": "sub.jpg", "cut": "sub.png", "width": 1000, "tone": "colour", "contrast": 1.15}
 },
 "scenes": [
  {
   "style": "hero",
   "start": 0,
   "end": 2.4,
   "photo": "shelves",
   "thing": "sub_cut",
   "big": "LUNCH",
   "accent": "gold"
  }
 ]
}
```

</details>

## `callouts`

What each part of the product costs. **The moment for it:** What each part of a product costs.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `callouts`: What each part of the product costs.
- The moment for it: What each part of a product costs. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The cut-out, three parts with their position in fractions, price and source. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Prices you guessed.
- Must have: `photo`, `thing`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 3 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-brands",
 "step": 30,
 "credits": {
  "shelves.jpg": {
   "title": "Detergents-department-ramat-gan-supermarket-october-2015",
   "author": "Rakoon",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Detergents-department-ramat-gan-supermarket-october-2015.jpg"
  },
  "burger.jpg": {
   "title": "Lunch-fast-food-hamburger-bacon (24031285020)",
   "author": "www.Pixel.la Free Stock Photos",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lunch-fast-food-hamburger-bacon_(24031285020).jpg"
  }
 },
 "pictures": {
  "shelves": {"make": "photo", "file": "shelves.jpg", "tone": "colour"},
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
  {
   "style": "callouts",
   "start": 0,
   "end": 2.6,
   "photo": "shelves",
   "thing": "burger_cut",
   "title": "ONE BURGER",
   "items": [
    {"t": 0.4, "at": [0.35, 0.15], "name": "BUN", "price": "$0.40"},
    {"t": 0.75, "at": [0.72, 0.45], "name": "LETTUCE", "price": "$0.15"},
    {"t": 1.1, "at": [0.4, 0.7], "name": "MEAT", "price": "$1.90"}
   ],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `versus`

Two rivals split across the frame. **The moment for it:** Two rivals and one figure.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `versus`: Two rivals split across the frame.
- The moment for it: Two rivals and one figure. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph and the same figure for both, with its date. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Different years or countries.
- Must have: `items`. It also reads: `photo`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s. The tested scene holds 2 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-brands",
 "step": 30,
 "credits": {
  "burger.jpg": {
   "title": "Lunch-fast-food-hamburger-bacon (24031285020)",
   "author": "www.Pixel.la Free Stock Photos",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lunch-fast-food-hamburger-bacon_(24031285020).jpg"
  },
  "sub.jpg": {
   "title": "Submarine sandwich sub subway",
   "author": "Pixabay",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Submarine_sandwich_sub_subway.jpg"
  }
 },
 "pictures": {
  "burger": {"make": "photo", "file": "burger.jpg", "tone": "colour"},
  "sub": {"make": "photo", "file": "sub.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "versus",
   "start": 0,
   "end": 2.4,
   "photo": "burger",
   "items": [
    {"photo": "sub", "name": "SUBWAY", "value": "18,773", "label": "U.S. STORES, END OF 2025"},
    {"photo": "burger", "name": "MCDONALD'S", "value": "13,706", "label": "U.S. RESTAURANTS, END OF 2025"}
   ],
   "source": "Source: QSR Magazine, from company filings"
  }
 ]
}
```

</details>

## `closing`

A street of shops going dark one by one. **The moment for it:** A chain shrinks.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `closing`: A street of shops going dark one by one.
- The moment for it: A chain shrinks. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: How many of how many closed, and a sign that is not a logo. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A chain that is only moving.
- Must have: `photo`, `name`, `of`, `lost`. It also reads: `accent`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5).
- Length: about 2.7 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-brands",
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
   "style": "closing",
   "start": 0,
   "end": 2.7,
   "photo": "skyline",
   "name": "SHOP",
   "of": 9,
   "lost": 6,
   "title": "ONE BY ONE"
  }
 ]
}
```

</details>

## `pricewar`

Two prices cutting each other. **The moment for it:** Two sellers undercut each other.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `pricewar`: Two prices cutting each other.
- The moment for it: Two sellers undercut each other. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four falling prices for each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Falls that did not happen at the same time.
- Must have: `photo`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s. The tested scene holds 2 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-brands",
 "step": 30,
 "credits": {
  "oldstore.jpg": {
   "title": "Lelystad bijna gereed. Een supermarkt wordt ingericht, Bestanddeelnr 920-7403",
   "author": "Ron Kroon / Anefo",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lelystad_bijna_gereed._Een_supermarkt_wordt_ingericht,_Bestanddeelnr_920-7403.jpg"
  },
  "burger.jpg": {
   "title": "Lunch-fast-food-hamburger-bacon (24031285020)",
   "author": "www.Pixel.la Free Stock Photos",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lunch-fast-food-hamburger-bacon_(24031285020).jpg"
  },
  "sub.jpg": {
   "title": "Submarine sandwich sub subway",
   "author": "Pixabay",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Submarine_sandwich_sub_subway.jpg"
  }
 },
 "pictures": {
  "oldstore": {"make": "photo", "file": "oldstore.jpg", "tone": "colour"},
  "burger": {"make": "photo", "file": "burger.jpg", "tone": "colour"},
  "sub": {"make": "photo", "file": "sub.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "pricewar",
   "start": 0,
   "end": 2.8,
   "photo": "oldstore",
   "title": "PRICE WAR",
   "items": [
    {"photo": "burger", "name": "BURGER SHOP", "prices": ["$5", "$4", "$3", "$2"]},
    {"photo": "sub", "name": "SANDWICH SHOP", "prices": ["$6", "$5", "$4", "$3"]}
   ],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `menu`

A menu board with prices crossed out. **The moment for it:** Everyday prices went up.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `menu`: A menu board with prices crossed out.
- The moment for it: Everyday prices went up. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four items with old and new price. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Items whose size also changed; use shrink.
- Must have: `photo`, `head`, `data`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 4 `data`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-brands",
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
   "style": "menu",
   "start": 0,
   "end": 2.7,
   "photo": "mall",
   "head": "Same menu, new price",
   "data": [["Burger", "$5", "$8"], ["Fries", "$2", "$4"], ["Drink", "$1", "$3"], ["Meal", "$7", "$13"]],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `unbox`

A box opens and the product rises. **The moment for it:** A new idea or product arrives.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `unbox`: A box opens and the product rises.
- The moment for it: A new idea or product arrives. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A cut-out and a name of one or two words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Old products the viewer knows.
- Must have: `photo`, `thing`, `name`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-brands",
 "step": 30,
 "credits": {
  "steel.jpg": {
   "title": "Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7",
   "author": "Historic American Engineering Record, creator Pittsburgh Steel Company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7.jpg"
  },
  "sub.jpg": {
   "title": "Submarine sandwich sub subway",
   "author": "Pixabay",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Submarine_sandwich_sub_subway.jpg"
  }
 },
 "pictures": {
  "steel": {"make": "photo", "file": "steel.jpg", "tone": "colour", "crop": [0.03, 0.04, 0.97, 0.95]},
  "sub_cut": {"make": "subject", "file": "sub.jpg", "cut": "sub.png", "width": 1000, "tone": "colour", "contrast": 1.15}
 },
 "scenes": [
  {
   "style": "unbox",
   "start": 0,
   "end": 2.6,
   "photo": "steel",
   "thing": "sub_cut",
   "name": "NEW",
   "title": "THE BIG IDEA"
  }
 ]
}
```

</details>

## `podium`

First, second and third. **The moment for it:** Who is first, second and third.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `podium`: First, second and third.
- The moment for it: Who is first, second and third. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three names with one measure and its date. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Ties; ranks from different lists.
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
 "look": "money-brands",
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
  "coins.jpg": {
   "title": "A pile of Ukrainian currency coins",
   "author": "Роман Рябенко",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:A_pile_of_Ukrainian_currency_coins.jpg"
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
  "coins": {"make": "photo", "file": "coins.jpg", "tone": "colour"},
  "burger": {"make": "photo", "file": "burger.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "podium",
   "start": 0,
   "end": 2.4,
   "photo": "street",
   "title": "MOST U.S. SHOPS",
   "sub": "END OF 2025",
   "items": [
    {"photo": "sub", "name": "SUBWAY", "value": "18,773"},
    {"photo": "coins", "name": "STARBUCKS", "value": "16,860"},
    {"photo": "burger", "name": "MCDONALD'S", "value": "13,706"}
   ],
   "source": "Source: QSR Magazine. Starbucks at the end of its 2025 year"
  }
 ]
}
```

</details>

## `reasons`

Reasons ticked or crossed. **The moment for it:** Why it failed, or why it worked.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `reasons`: Reasons ticked or crossed.
- The moment for it: Why it failed, or why it worked. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four reasons, each with a photograph and whether it holds. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Reasons nobody reported.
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
 "look": "money-brands",
 "step": 30,
 "credits": {
  "mall.jpg": {
   "title": "Israel Batch 3 (171)",
   "author": "User:Mattes",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Israel_Batch_3_(171).JPG"
  },
  "street.jpg": {
   "title": "Milang. The Lake Hotel first licensed in 1856 just after the River Murray paddle steam trade began. Oldest part on the right. Additions made later in the 19th century. (29934439577)",
   "author": "denisbin from Adelaide, Australia",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Milang._The_Lake_Hotel_first_licensed_in_1856_just_after_the_River_Murray_paddle_steam_trade_began._Oldest_part_on_the_right._Additions_made_later_in_the_19th_century._(29934439577).jpg"
  },
  "shelves.jpg": {
   "title": "Detergents-department-ramat-gan-supermarket-october-2015",
   "author": "Rakoon",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Detergents-department-ramat-gan-supermarket-october-2015.jpg"
  },
  "ship.jpg": {
   "title": "Eco mistral, Container Ship, IMO 1020643, Port of Rotterdam pic1",
   "author": "Alfvanbeem",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Eco_mistral,_Container_Ship,_IMO_1020643,_Port_of_Rotterdam_pic1.jpg"
  },
  "burger.jpg": {
   "title": "Lunch-fast-food-hamburger-bacon (24031285020)",
   "author": "www.Pixel.la Free Stock Photos",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lunch-fast-food-hamburger-bacon_(24031285020).jpg"
  }
 },
 "pictures": {
  "mall": {"make": "photo", "file": "mall.jpg", "tone": "colour"},
  "street": {"make": "photo", "file": "street.jpg", "tone": "colour"},
  "shelves": {"make": "photo", "file": "shelves.jpg", "tone": "colour"},
  "ship": {"make": "photo", "file": "ship.jpg", "tone": "colour"},
  "burger": {"make": "photo", "file": "burger.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "reasons",
   "start": 0,
   "end": 2.7,
   "photo": "mall",
   "title": "WHY SHOPS CLOSE",
   "items": [
    {"t": 0.3, "photo": "street", "name": "RENT TOO HIGH"},
    {"t": 0.65, "photo": "shelves", "name": "TOO MANY SHOPS"},
    {"t": 1.0, "photo": "ship", "name": "FOOD COSTS UP"},
    {"t": 1.35, "photo": "burger", "name": "STILL HUNGRY", "good": true}
   ]
  }
 ]
}
```

</details>

## `shrink`

The same price for less. **The moment for it:** The same price buys less.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `shrink`: The same price for less.
- The moment for it: The same price buys less. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Old and new size, the unit, the price and the source. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A product whose recipe changed instead.
- Must have: `photo`, `thing`, `size`, `unit`, `price`. It also reads: `keep` (normally .7), `remark` (normally ""), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-brands",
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
  "sub_cut": {"make": "subject", "file": "sub.jpg", "cut": "sub.png", "width": 1000, "tone": "colour", "contrast": 1.15}
 },
 "scenes": [
  {
   "style": "shrink",
   "start": 0,
   "end": 2.6,
   "photo": "shelves",
   "thing": "sub_cut",
   "title": "SPOT THE CHANGE",
   "size": [30, 24],
   "unit": "CM",
   "keep": 0.8,
   "price": "$6",
   "remark": "THE PRICE STAYED",
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>

## `owners`

One owner behind many names. **The moment for it:** One owner sits behind many names.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-brands`, style `owners`: One owner behind many names.
- The moment for it: One owner sits behind many names. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The owner and three to five names with photographs. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Old ownership; check that it is still true.
- Must have: `photo`, `owner`, `items`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 3.0 s. The tested scene holds 4 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-brands",
 "step": 30,
 "credits": {
  "skyline.jpg": {
   "title": "Manhattan Skyline (95010593)",
   "author": "Sushant Sakhalkar",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Manhattan_Skyline_(95010593).jpeg"
  },
  "burger.jpg": {
   "title": "Lunch-fast-food-hamburger-bacon (24031285020)",
   "author": "www.Pixel.la Free Stock Photos",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lunch-fast-food-hamburger-bacon_(24031285020).jpg"
  },
  "sub.jpg": {
   "title": "Submarine sandwich sub subway",
   "author": "Pixabay",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Submarine_sandwich_sub_subway.jpg"
  },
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
  }
 },
 "pictures": {
  "skyline": {"make": "photo", "file": "skyline.jpg", "tone": "colour"},
  "burger": {"make": "photo", "file": "burger.jpg", "tone": "colour"},
  "sub": {"make": "photo", "file": "sub.jpg", "tone": "colour"},
  "shelves": {"make": "photo", "file": "shelves.jpg", "tone": "colour"},
  "oldstore": {"make": "photo", "file": "oldstore.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "owners",
   "start": 0,
   "end": 3.0,
   "photo": "skyline",
   "title": "ONE OWNER",
   "owner": "ONE COMPANY",
   "items": [
    {"photo": "burger", "name": "BURGERS"},
    {"photo": "sub", "name": "SANDWICHES"},
    {"photo": "shelves", "name": "GROCERIES"},
    {"photo": "oldstore", "name": "CORNER SHOPS"}
   ],
   "source": "Example figures, not a real company"
  }
 ]
}
```

</details>
