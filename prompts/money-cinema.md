# Dark cinema: 15 prompts

Look `money-cinema`. Owners, rivals, chapter openings. Rules and limits: [money/README.md](../money/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `spotlight`

A face comes out of the dark, one colour behind it. **The moment for it:** The owner or founder steps into the story.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `spotlight`: A face comes out of the dark, one colour behind it.
- The moment for it: The owner or founder steps into the story. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A portrait cut out from its background, the name and one role. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Pictures with several people.
- Must have: `person`. It also reads: `photo`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`, `name`, `role`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "rockefeller.jpg": {
   "title": "Portrait of 49-year-old John D. Rockefeller",
   "author": "Unknown authorUnknown author",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Portrait_of_49-year-old_John_D._Rockefeller.jpg"
  }
 },
 "pictures": {
  "rockefeller_cut": {
   "make": "subject",
   "file": "rockefeller.jpg",
   "cut": "rockefeller.png",
   "width": 1000,
   "tone": "mono",
   "contrast": 1.15
  }
 },
 "scenes": [
  {
   "style": "spotlight",
   "start": 0,
   "end": 2.4,
   "person": "rockefeller_cut",
   "name": "ROCKEFELLER",
   "role": "STANDARD OIL"
  }
 ]
}
```

</details>

## `eyes`

Only the eyes, in a strip. **The moment for it:** Threat, ambition or a rivalry begins.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `eyes`: Only the eyes, in a strip.
- The moment for it: Threat, ambition or a rivalry begins. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sharp portrait and where the eyes sit as a fraction of its height. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small or soft portraits; sunglasses.
- Must have: `face`. It also reads: `zoom` (normally 2.4), `eyeX` (normally .5), `eyeY` (normally .36), `photo`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`, `name`, `role`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "morgan.jpg": {
   "title": "J. P. Morgan in 1902 (cropped)",
   "author": "Pach Brothers",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:J._P._Morgan_in_1902_(cropped).jpg"
  }
 },
 "pictures": {"morgan": {"make": "photo", "file": "morgan.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "eyes",
   "start": 0,
   "end": 2.4,
   "face": "morgan",
   "eyeY": 0.405,
   "zoom": 1.55,
   "name": "J. P. MORGAN",
   "role": "THE BANKER",
   "accent": "gold"
  }
 ]
}
```

</details>

## `shape`

A black shape, then the face. **The moment for it:** You ask who it was before you tell.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `shape`: A black shape, then the face.
- The moment for it: You ask who it was before you tell. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A cut-out with a clear outline, the question and the name. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Somebody already shown.
- Must have: `photo`, `person`. It also reads: `ask` (normally ""), `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`, `name`, `role`.
- Length: about 2.6 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "skyline.jpg": {
   "title": "Manhattan Skyline (95010593)",
   "author": "Sushant Sakhalkar",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Manhattan_Skyline_(95010593).jpeg"
  },
  "vanderbilt.jpg": {
   "title": "Cornelius Vanderbilt Daguerrotype2",
   "author": "Produced by Mathew Brady's studio, restored by Michel Vuijlsteke",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Cornelius_Vanderbilt_Daguerrotype2.jpg"
  }
 },
 "pictures": {
  "skyline": {"make": "photo", "file": "skyline.jpg", "tone": "colour"},
  "vanderbilt_cut": {
   "make": "subject",
   "file": "vanderbilt.jpg",
   "cut": "vanderbilt.png",
   "width": 1000,
   "tone": "mono",
   "contrast": 1.15
  }
 },
 "scenes": [
  {
   "style": "shape",
   "start": 0,
   "end": 2.6,
   "photo": "skyline",
   "person": "vanderbilt_cut",
   "ask": "WHO OWNS THE RAILWAY?",
   "name": "VANDERBILT"
  }
 ]
}
```

</details>

## `block`

A solid title crossed by light. **The moment for it:** A chapter opens with one hard word.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `block`: A solid title crossed by light.
- The moment for it: A chapter opens with one hard word. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One word of three to seven letters and a photograph with texture. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Two ideas in one title.
- Must have: `photo`, `big`. It also reads: `below`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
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
 "scenes": [
  {
   "style": "block",
   "start": 0,
   "end": 2.4,
   "photo": "oil",
   "big": "OIL",
   "below": "THE FIRST GIANT FORTUNE",
   "accent": "orange"
  }
 ]
}
```

</details>

## `halves`

Two faces split by a slanted line. **The moment for it:** Two rivals stand against each other.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `halves`: Two faces split by a slanted line.
- The moment for it: Two rivals stand against each other. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two portraits facing the camera, with name and role. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Pictures of very different quality.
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
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "vanderbilt.jpg": {
   "title": "Cornelius Vanderbilt Daguerrotype2",
   "author": "Produced by Mathew Brady's studio, restored by Michel Vuijlsteke",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Cornelius_Vanderbilt_Daguerrotype2.jpg"
  },
  "rockefeller.jpg": {
   "title": "Portrait of 49-year-old John D. Rockefeller",
   "author": "Unknown authorUnknown author",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Portrait_of_49-year-old_John_D._Rockefeller.jpg"
  }
 },
 "pictures": {
  "vanderbilt": {"make": "photo", "file": "vanderbilt.jpg", "tone": "colour"},
  "rockefeller": {"make": "photo", "file": "rockefeller.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "halves",
   "start": 0,
   "end": 2.4,
   "items": [
    {"photo": "vanderbilt", "name": "VANDERBILT", "role": "RAILWAYS"},
    {"photo": "rockefeller", "name": "ROCKEFELLER", "role": "OIL"}
   ]
  }
 ]
}
```

</details>

## `gallery`

A wall of portraits, one lit. **The moment for it:** One of many is the one that matters.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `gallery`: A wall of portraits, one lit.
- The moment for it: One of many is the one that matters. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four to six portraits and which one lights up. Open each source yourself. Do not fill a gap with a guess.
- Avoid: People who are not part of the story.
- Must have: `items`, `pick`. It also reads: `photo`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.6 s. The tested scene holds 6 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "ford.jpg": {
   "title": "Henry ford 1919 (cropped)",
   "author": "Hartsook, photographer.",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Henry_ford_1919_(cropped).jpg"
  },
  "edison.jpg": {
   "title": "Thomas Edison2",
   "author": "Louis Bachrach, Bachrach Studios, restored by Michel Vuijlsteke",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Thomas_Edison2.jpg"
  },
  "morgan.jpg": {
   "title": "J. P. Morgan in 1902 (cropped)",
   "author": "Pach Brothers",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:J._P._Morgan_in_1902_(cropped).jpg"
  },
  "rockefeller.jpg": {
   "title": "Portrait of 49-year-old John D. Rockefeller",
   "author": "Unknown authorUnknown author",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Portrait_of_49-year-old_John_D._Rockefeller.jpg"
  },
  "carnegie.jpg": {
   "title": "Andrew Carnegie in National Portrait Gallery IMG 4441",
   "author": "Unidentified painter",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Andrew_Carnegie_in_National_Portrait_Gallery_IMG_4441.JPG"
  },
  "vanderbilt.jpg": {
   "title": "Cornelius Vanderbilt Daguerrotype2",
   "author": "Produced by Mathew Brady's studio, restored by Michel Vuijlsteke",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Cornelius_Vanderbilt_Daguerrotype2.jpg"
  }
 },
 "pictures": {
  "ford": {"make": "photo", "file": "ford.jpg", "tone": "colour"},
  "edison": {"make": "photo", "file": "edison.jpg", "tone": "colour"},
  "morgan": {"make": "photo", "file": "morgan.jpg", "tone": "colour"},
  "rockefeller": {"make": "photo", "file": "rockefeller.jpg", "tone": "colour"},
  "carnegie": {"make": "photo", "file": "carnegie.jpg", "tone": "colour"},
  "vanderbilt": {"make": "photo", "file": "vanderbilt.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "gallery",
   "start": 0,
   "end": 2.6,
   "pick": 3,
   "items": [
    {"photo": "ford", "name": "FORD"},
    {"photo": "edison", "name": "EDISON"},
    {"photo": "morgan", "name": "MORGAN"},
    {"photo": "rockefeller", "name": "ROCKEFELLER"},
    {"photo": "carnegie", "name": "CARNEGIE"},
    {"photo": "vanderbilt", "name": "VANDERBILT"}
   ]
  }
 ]
}
```

</details>

## `filmstrip`

Frames of film running past. **The moment for it:** A quick tour of what the business did.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `filmstrip`: Frames of film running past.
- The moment for it: A quick tour of what the business did. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four photographs with one-word names. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Long labels.
- Must have: `items`. It also reads: `photo`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 4 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "oil.jpg": {
   "title": "Oil wells just offshore at Summerland, California, c.1915",
   "author": "G.H. Eldridge (1854–1905)",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Oil_wells_just_offshore_at_Summerland,_California,_c.1915.jpg"
  },
  "steel.jpg": {
   "title": "Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7",
   "author": "Historic American Engineering Record, creator Pittsburgh Steel Company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7.jpg"
  },
  "modelt.jpg": {
   "title": "A-line1913",
   "author": "Ford company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:A-line1913.jpg"
  },
  "nyse.jpg": {
   "title": "Sign of the New York Stock Exchange, Broad Street",
   "author": "Billie Grace Ward",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Sign_of_the_New_York_Stock_Exchange,_Broad_Street.jpg"
  }
 },
 "pictures": {
  "oil": {"make": "photo", "file": "oil.jpg", "tone": "colour"},
  "steel": {"make": "photo", "file": "steel.jpg", "tone": "colour", "crop": [0.03, 0.04, 0.97, 0.95]},
  "modelt": {"make": "photo", "file": "modelt.jpg", "tone": "colour"},
  "nyse": {"make": "photo", "file": "nyse.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "filmstrip",
   "start": 0,
   "end": 2.7,
   "items": [
    {"photo": "oil", "name": "OIL"},
    {"photo": "steel", "name": "STEEL"},
    {"photo": "modelt", "name": "CARS"},
    {"photo": "nyse", "name": "SHARES"}
   ]
  }
 ]
}
```

</details>

## `smoke`

Smoke clearing off a photograph. **The moment for it:** A place is empty or finished.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `smoke`: Smoke clearing off a photograph.
- The moment for it: A place is empty or finished. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A strong photograph of the place and one line. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Real disasters with victims, for effect.
- Must have: `photo`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `name`, `role`, `accent`.
- Length: about 2.6 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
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
 "scenes": [{"style": "smoke", "start": 0, "end": 2.6, "photo": "steel", "name": "THE MILL IS EMPTY", "accent": "gold"}]
}
```

</details>

## `depth`

The person and the place move apart. **The moment for it:** A person belongs to a place or product.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `depth`: The person and the place move apart.
- The moment for it: A person belongs to a place or product. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A cut-out person and a separate wide photograph. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A person cut from that same photograph.
- Must have: `photo`, `person`. It also reads: `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`, `name`, `role`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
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
  "ford_cut": {"make": "subject", "file": "ford.jpg", "cut": "ford.png", "width": 1000, "tone": "mono", "contrast": 1.15}
 },
 "scenes": [
  {
   "style": "depth",
   "start": 0,
   "end": 2.4,
   "photo": "modelt",
   "person": "ford_cut",
   "name": "HENRY FORD",
   "role": "THE CAR FOR EVERYONE",
   "accent": "gold"
  }
 ]
}
```

</details>

## `quote`

A real quotation beside the face. **The moment for it:** Their own words say it better.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `quote`: A real quotation beside the face.
- The moment for it: Their own words say it better. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The exact quotation, the book, speech or paper and the year, and a portrait. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Unsourced quotations from quote sites.
- Must have: `face`, `text`, `by`. It also reads: `size` (normally 88), `photo`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.8 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "ford.jpg": {
   "title": "Henry ford 1919 (cropped)",
   "author": "Hartsook, photographer.",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Henry_ford_1919_(cropped).jpg"
  }
 },
 "pictures": {"ford": {"make": "photo", "file": "ford.jpg", "tone": "colour"}},
 "scenes": [
  {
   "style": "quote",
   "start": 0,
   "end": 2.8,
   "face": "ford",
   "text": "Any customer can have a car painted any color that he wants so long as it is black.",
   "by": "HENRY FORD, MY LIFE AND WORK, 1922",
   "size": 80,
   "source": "Quoted from the 1922 book"
  }
 ]
}
```

</details>

## `letters`

The photograph inside a huge word. **The moment for it:** A year or a name opens a chapter.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `letters`: The photograph inside a huge word.
- The moment for it: A year or a name opens a chapter. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A word or year of four to six characters and a bright, busy photograph. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Dark photographs; the letters vanish.
- Must have: `photo`, `big`. It also reads: `chapter`, `below`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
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
   "style": "letters",
   "start": 0,
   "end": 2.4,
   "photo": "crowd",
   "big": "1929",
   "chapter": "CHAPTER ONE",
   "below": "THE CRASH"
  }
 ]
}
```

</details>

## `web`

One man in the middle of a web. **The moment for it:** One person controls many things.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `web`: One man in the middle of a web.
- The moment for it: One person controls many things. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The person's portrait and three to five things with photographs. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Links without a source.
- Must have: `face`, `items`, `name`. It also reads: `photo`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s. The tested scene holds 4 `items`; stay near that.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "morgan.jpg": {
   "title": "J. P. Morgan in 1902 (cropped)",
   "author": "Pach Brothers",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:J._P._Morgan_in_1902_(cropped).jpg"
  },
  "steel.jpg": {
   "title": "Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7",
   "author": "Historic American Engineering Record, creator Pittsburgh Steel Company",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Pittsburgh-steel-company-monessen-works-blast-furnace-no-1-and-no-2-donner-7.jpg"
  },
  "edison.jpg": {
   "title": "Thomas Edison2",
   "author": "Louis Bachrach, Bachrach Studios, restored by Michel Vuijlsteke",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Thomas_Edison2.jpg"
  },
  "ship.jpg": {
   "title": "Eco mistral, Container Ship, IMO 1020643, Port of Rotterdam pic1",
   "author": "Alfvanbeem",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Eco_mistral,_Container_Ship,_IMO_1020643,_Port_of_Rotterdam_pic1.jpg"
  },
  "nyse.jpg": {
   "title": "Sign of the New York Stock Exchange, Broad Street",
   "author": "Billie Grace Ward",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Sign_of_the_New_York_Stock_Exchange,_Broad_Street.jpg"
  }
 },
 "pictures": {
  "morgan": {"make": "photo", "file": "morgan.jpg", "tone": "colour"},
  "steel": {"make": "photo", "file": "steel.jpg", "tone": "colour", "crop": [0.03, 0.04, 0.97, 0.95]},
  "edison": {"make": "photo", "file": "edison.jpg", "tone": "colour"},
  "ship": {"make": "photo", "file": "ship.jpg", "tone": "colour"},
  "nyse": {"make": "photo", "file": "nyse.jpg", "tone": "colour"}
 },
 "scenes": [
  {
   "style": "web",
   "start": 0,
   "end": 2.7,
   "face": "morgan",
   "name": "MORGAN",
   "items": [
    {"t": 0.3, "photo": "steel", "name": "STEEL"},
    {"t": 0.6, "photo": "edison", "name": "ELECTRICITY"},
    {"t": 0.9, "photo": "ship", "name": "SHIPPING"},
    {"t": 1.2, "photo": "nyse", "name": "WALL STREET"}
   ]
  }
 ]
}
```

</details>

## `oldfilm`

A worn projector print. **The moment for it:** The story goes back before colour.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `oldfilm`: A worn projector print.
- The moment for it: The story goes back before colour. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph from that time and its date. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Modern pictures made to look old.
- Must have: `photo`. It also reads: `big`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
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
 "scenes": [{"style": "oldfilm", "start": 0, "end": 2.4, "photo": "crowd", "big": "October 1929"}]
}
```

</details>

## `shatter`

The picture breaks like glass. **The moment for it:** Something ends in a moment.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `shatter`: The picture breaks like glass.
- The moment for it: Something ends in a moment. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The before picture, the after picture and one word. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Injury or death as a trick.
- Must have: `photo`. It also reads: `under`, `hit` (normally .8), `big`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.4 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "nyse.jpg": {
   "title": "Sign of the New York Stock Exchange, Broad Street",
   "author": "Billie Grace Ward",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Sign_of_the_New_York_Stock_Exchange,_Broad_Street.jpg"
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
  "crowd": {"make": "photo", "file": "crowd.jpg", "tone": "colour"}
 },
 "scenes": [{"style": "shatter", "start": 0, "end": 2.4, "photo": "nyse", "under": "crowd", "big": "GONE"}]
}
```

</details>

## `burn`

The picture burns away to another. **The moment for it:** Everything was lost.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `money-cinema`, style `burn`: The picture burns away to another.
- The moment for it: Everything was lost. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The before picture and what stands there now. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A real fire with victims, unless the story is about it.
- Must have: `photo`. It also reads: `under`, `big`, `dim`, `blur`, `grey`, `photoX` (normally .5), `photoY` (normally .5), `accent`.
- Length: about 2.7 s.
- Put the origin of every figure in `source`. If it is made up to explain an idea, write "Example figures, not a real company".
- No logos, and no advice on what to buy or sell.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "money-cinema",
 "step": 30,
 "credits": {
  "oldstore.jpg": {
   "title": "Lelystad bijna gereed. Een supermarkt wordt ingericht, Bestanddeelnr 920-7403",
   "author": "Ron Kroon / Anefo",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Lelystad_bijna_gereed._Een_supermarkt_wordt_ingericht,_Bestanddeelnr_920-7403.jpg"
  },
  "mall.jpg": {
   "title": "Israel Batch 3 (171)",
   "author": "User:Mattes",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Israel_Batch_3_(171).JPG"
  }
 },
 "pictures": {
  "oldstore": {"make": "photo", "file": "oldstore.jpg", "tone": "colour"},
  "mall": {"make": "photo", "file": "mall.jpg", "tone": "colour"}
 },
 "scenes": [{"style": "burn", "start": 0, "end": 2.7, "photo": "oldstore", "under": "mall", "big": "ALL OF IT"}]
}
```

</details>
