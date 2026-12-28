# Black-and-white case file: 29 prompts

Look `casefile`. Crime, mystery, investigation. Rules and limits: [casefile/README.md](../casefile/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `projector`

Slides dropping into a projector in a dark room. **The moment for it:** The film opens on what everyone believes, or closes on a question.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `projector`: Slides dropping into a projector in a dark room.
- The moment for it: The film opens on what everyone believes, or closes on a question. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three photographs that carry the belief and a line of two to four words for each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Slides with small text; more than one idea per slide.
- Must have: `items`.
- Length: about 2.9 s. The tested scene holds 3 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "northwest-tail.jpg": {
   "title": "Northwest Boeing 727 airstair (1975)",
   "author": "Robert Rynerson",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Boeing_727_airstair_(1975).jpg"
  }
 },
 "pictures": {
  "sketch": {"make": "photo", "file": "fbi-sketch.jpg", "size": [1000, 1400], "cy": 0.4, "contrast": 1.2},
  "tail": {"make": "photo", "file": "northwest-tail.jpg", "size": [900, 1170], "cx": 0.3, "contrast": 1.3}
 },
 "scenes": [
  {
   "style": "projector",
   "start": 0,
   "end": 2.9,
   "items": [
    {"photo": "sketch", "t": 0.02},
    {"photo": "tail", "t": 1.36, "zoom": 1.05},
    {"photo": "sketch", "t": 2.05, "zoom": 1.75, "y": 760}
   ],
   "words": [
    {"text": "EVERYONE SAYS", "t": 0.1, "y": 1560, "tone": "plain", "out": 1.36},
    {"text": "D.B. COOPER", "t": 1.36, "y": 1560, "tone": "plain", "out": 2.05},
    {"text": "GOT AWAY", "t": 2.05, "y": 1560, "tone": "amber"}
   ]
  }
 ]
}
```

</details>

## `report`

A typed report with a clipped photograph and amber marker. **The moment for it:** A statement or doubt has to be read, not just heard.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `report`: A typed report with a clipped photograph and amber marker.
- The moment for it: A statement or doubt has to be read, not just heard. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A clipped photograph, two or three short typed lines and the exact phrase for the amber pen. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Agency seals, form numbers, or words typed as if an agency wrote them.
- Must have: `ground`, `sheet`, `print`, `lines`.
- Length: about 3.3 s. The tested scene holds 3 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-building.jpg": {
   "title": "FBI Headquarters, J. Edgar Hoover Building",
   "author": "ajay_suresh",
   "licence": "CC BY 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:FBI_Headquarters_-_J._Edgar_Hoover_Building_(53840035941).jpg"
  },
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  }
 },
 "pictures": {
  "fbi": {"make": "photo", "file": "fbi-building.jpg", "size": [1240, 1150], "contrast": 1.3, "cx": 0.4},
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1},
  "paper": {"make": "card", "colour": [228, 222, 208], "size": [1000, 1560], "seed": 4}
 },
 "scenes": [
  {
   "style": "report",
   "start": 0,
   "end": 3.3,
   "ground": "desk",
   "sheet": "paper",
   "print": "fbi",
   "lines": [
    {"text": "THE FBI AGENTS", "t": 0.55, "step": 0.035, "size": 104},
    {"text": "WHO CHASED HIM", "t": 1.4, "step": 0.035, "size": 104},
    {"text": "DID NOT THINK SO.", "t": 2.1, "step": 0.024, "size": 90, "mark": "DID NOT", "at": 2.55}
   ]
  }
 ]
}
```

</details>

## `lineup`

A height chart with a name board. **The moment for it:** A suspect or unknown person is described.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `lineup`: A height chart with a name board.
- The moment for it: A suspect or unknown person is described. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sketch or freely licensed cut-out and the height range the record gives. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calling a living person guilty; heights nobody reported.
- Must have: `photo`, `print`. It also reads: `band`, `bandAt`, `board`.
- Length: about 2.7 s. The tested scene holds 2 `band`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-building.jpg": {
   "title": "FBI Headquarters, J. Edgar Hoover Building",
   "author": "ajay_suresh",
   "licence": "CC BY 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:FBI_Headquarters_-_J._Edgar_Hoover_Building_(53840035941).jpg"
  },
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "fbi": {"make": "photo", "file": "fbi-building.jpg", "size": [1240, 1150], "contrast": 1.3, "cx": 0.4},
  "man": {
   "make": "cutout",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "width": 1000,
   "border": 0,
   "whole": true,
   "contrast": 1.2
  }
 },
 "scenes": [
  {
   "style": "lineup",
   "start": 0,
   "end": 2.7,
   "photo": "fbi",
   "print": "man",
   "band": ["6'0\"", "5'10\""],
   "bandAt": 1.0,
   "board": {"text": "NAME: UNKNOWN\n24 NOV 1971", "t": 0.4},
   "words": [{"text": "A MAN IN A SUIT", "t": 1.9, "y": 330, "tone": "amber", "size": 120}]
  }
 ]
}
```

</details>

## `pages`

File pages turning over, a photograph on each. **The moment for it:** Three facts follow quickly from one file.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `pages`: File pages turning over, a photograph on each.
- The moment for it: Three facts follow quickly from one file. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph for each page with a caption of two or three words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Facts that need explaining.
- Must have: `ground`, `sheet`, `items`.
- Length: about 3.7 s. The tested scene holds 3 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "northwest-727.jpg": {
   "title": "Northwest Orient 727",
   "author": "clipperarctic",
   "licence": "CC BY-SA 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Orient_727_(6961699414).jpg"
  },
  "northwest-tail.jpg": {
   "title": "Northwest Boeing 727 airstair (1975)",
   "author": "Robert Rynerson",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Boeing_727_airstair_(1975).jpg"
  },
  "ransom-notes.jpg": {
   "title": "Recovered D.B. Cooper ransom money",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1},
  "paper": {"make": "card", "colour": [228, 222, 208], "size": [1000, 1560], "seed": 4},
  "plane": {"make": "photo", "file": "northwest-727.jpg", "size": [1200, 1560], "cx": 0.72, "contrast": 1.3},
  "tail": {"make": "photo", "file": "northwest-tail.jpg", "size": [900, 1170], "cx": 0.3, "contrast": 1.3},
  "money": {"make": "photo", "file": "ransom-notes.jpg", "size": [1000, 1300], "cx": 0.25, "contrast": 1.25}
 },
 "scenes": [
  {
   "style": "pages",
   "start": 0,
   "end": 3.65,
   "ground": "desk",
   "sheet": "paper",
   "items": [
    {"photo": "plane", "t": 0.05, "text": "A BOEING 727", "mark": "727"},
    {"photo": "tail", "t": 0.85, "text": "FLIGHT 305", "mark": "305"},
    {"photo": "money", "t": 1.85, "text": "THE RANSOM", "mark": "RANSOM"}
   ],
   "words": [
    {"text": "HIJACKED", "t": 0.7, "y": 1000, "tone": "red", "size": 200, "out": 1.72, "r": -4},
    {"count": [0, 200000], "prefix": "$", "t": 2.05, "y": 800, "size": 200, "over": 0.9}
   ]
  }
 ]
}
```

</details>

## `contact`

A strip of negatives with a camera hunting along it. **The moment for it:** The camera should hunt through pictures and stop at the right one.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `contact`: A strip of negatives with a camera hunting along it.
- The moment for it: The camera should hunt through pictures and stop at the right one. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three frames, the order of the hunt and which one gets the red ring. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Frames that all look alike.
- Must have: `items`, `path`. It also reads: `ring`.
- Length: about 2.8 s. The tested scene holds 3 `items`, 3 `path`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "round-canopy.jpg": {
   "title": "Operation Market Garden 80th Anniversary, Round Canopy Parachuting Team Jump",
   "author": "U.S. Army photo by Sgt. Austin",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Operation_Market_Garden_80th_Anniversary-_Round_Canopy_Parachuting_Team_Jump_(8644200).jpg"
  },
  "northwest-tail.jpg": {
   "title": "Northwest Boeing 727 airstair (1975)",
   "author": "Robert Rynerson",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Boeing_727_airstair_(1975).jpg"
  },
  "aft-stairs.jpg": {
   "title": "Aft airstair of PYTCHAir Boeing 727",
   "author": "Johnny Palmer (PYTCH)",
   "licence": "CC BY-SA 4.0",
   "source": "https://commons.wikimedia.org/wiki/File:Aft_airstair_of_PYTCHAir_Boeing_727.jpg"
  }
 },
 "pictures": {
  "canopy": {"make": "photo", "file": "round-canopy.jpg", "size": [1200, 1200], "cx": 0.05, "contrast": 1.4},
  "tail": {"make": "photo", "file": "northwest-tail.jpg", "size": [900, 1170], "cx": 0.3, "contrast": 1.3},
  "steps": {"make": "photo", "file": "aft-stairs.jpg", "size": [1100, 1100], "cy": 0.3, "contrast": 1.3}
 },
 "scenes": [
  {
   "style": "contact",
   "start": 0,
   "end": 2.75,
   "items": [{"photo": "canopy", "at": "50% 50%"}, {"photo": "tail", "at": "40% 70%"}, {"photo": "steps"}],
   "path": [{"frame": 0, "t": 0.05}, {"frame": 1, "t": 1.2}, {"frame": 2, "t": 1.9, "zoom": 1.12}],
   "ring": {"frame": 2, "t": 2.25, "rx": 250, "ry": 350, "y": -10},
   "words": [
    {"text": "4 PARACHUTES", "t": 0.2, "y": 1560, "tone": "amber", "out": 1.2},
    {"text": "THE BACK STAIRS", "t": 2.05, "y": 1640, "tone": "amber"}
   ]
  }
 ]
}
```

</details>

## `flash`

Darkness that a flashbulb opens for a moment. **The moment for it:** Night, shock or a quick list.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `flash`: Darkness that a flashbulb opens for a moment.
- The moment for it: Night, shock or a quick list. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three dark or dramatic photographs and a word card for each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Viewers sensitive to flicker: keep it to three flashes.
- Must have: `items`.
- Length: about 3.7 s. The tested scene holds 3 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "lightning.jpg": {
   "title": "Lightning in Dallas 2015",
   "author": "NOAA Photo Library",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Lightning_in_Dallas_2015.jpg"
  },
  "round-canopy.jpg": {
   "title": "Operation Market Garden 80th Anniversary, Round Canopy Parachuting Team Jump",
   "author": "U.S. Army photo by Sgt. Austin",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Operation_Market_Garden_80th_Anniversary-_Round_Canopy_Parachuting_Team_Jump_(8644200).jpg"
  },
  "loafer.jpg": {
   "title": "A Penny Loafer",
   "author": "Wikipedia-ce",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:A_Penny_Loafer.jpg"
  },
  "mountain-fog.jpg": {
   "title": "Fog covered mountain forest",
   "author": "Emily Morter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Fog_covered_mountain_forest_(Unsplash).jpg"
  }
 },
 "pictures": {
  "storm": {"make": "photo", "file": "lightning.jpg", "size": [1500, 2300], "cx": 0.62, "contrast": 1.4},
  "jumper": {
   "make": "cutout",
   "file": "round-canopy.jpg",
   "cut": "round-canopy.png",
   "width": 800,
   "border": 0,
   "whole": true,
   "contrast": 1.35
  },
  "shoe": {
   "make": "cutout",
   "file": "loafer.jpg",
   "cut": "loafer.png",
   "width": 1000,
   "border": 0,
   "whole": true,
   "contrast": 1.25
  },
  "hills": {"make": "photo", "file": "mountain-fog.jpg", "size": [1500, 2300], "cx": 0.45, "contrast": 1.35}
 },
 "scenes": [
  {
   "style": "flash",
   "start": 0,
   "end": 3.7,
   "items": [
    {"photo": "storm", "t": 0.1},
    {"photo": "jumper", "back": "storm", "t": 1.1, "w": 820, "y": 880, "dy": 120},
    {"photo": "shoe", "back": "hills", "t": 2.2, "w": 960, "y": 880, "r": -9}
   ],
   "words": [
    {"text": "INTO A STORM", "t": 0.45, "y": 1560, "tone": "plain", "out": 1.1},
    {"text": "AT NIGHT", "t": 1.45, "y": 1560, "tone": "plain", "out": 2.2},
    {"text": "IN LOAFERS", "t": 2.6, "y": 1400, "tone": "amber"}
   ]
  }
 ]
}
```

</details>

## `torch`

A torch beam searching a dark photograph. **The moment for it:** A search that found nothing.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `torch`: A torch beam searching a dark photograph.
- The moment for it: A search that found nothing. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A wide dark photograph, the beam's path in pixels and crosses where the search failed. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Marking places nobody searched.
- Must have: `photo`, `path`. It also reads: `marks`.
- Length: about 5.3 s. The tested scene holds 5 `path`, 2 `marks`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "evergreen.jpg": {
   "title": "Evergreen forest in snow",
   "author": "Dorel Gnatiuc",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Evergreen_forest_in_snow_(Unsplash).jpg"
  }
 },
 "pictures": {"forest": {"make": "photo", "file": "evergreen.jpg", "size": [1500, 2300], "cx": 0.78, "contrast": 1.3}},
 "scenes": [
  {
   "style": "torch",
   "start": 0,
   "end": 5.3,
   "photo": "forest",
   "path": [
    {"x": 250, "y": 700, "t": 0.05, "r": 330},
    {"x": 820, "y": 960, "t": 0.3, "over": 1.2, "r": 360},
    {"x": 300, "y": 1250, "t": 1.7, "over": 0.9, "r": 360},
    {"x": 780, "y": 1330, "t": 2.9, "over": 0.8, "r": 420},
    {"x": 540, "y": 1050, "t": 3.9, "over": 0.6, "r": 620}
   ],
   "marks": [{"x": 820, "y": 960, "t": 1.5}, {"x": 300, "y": 1250, "t": 2.65}],
   "words": [
    {"text": "IF HE DIED THAT NIGHT", "t": 0.75, "y": 520, "tone": "plain", "size": 112, "out": 2.45},
    {"text": "WHERE IS", "t": 3.1, "y": 520, "tone": "plain", "size": 170},
    {"text": "THE BODY?", "t": 4.2, "y": 740, "tone": "amber", "size": 200}
   ]
  }
 ]
}
```

</details>

## `redact`

Blacked-out lines that slide open. **The moment for it:** A reveal should come line by line.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `redact`: Blacked-out lines that slide open.
- The moment for it: A reveal should come line by line. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four short lines in rising order and one photograph above them. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Pretending a real page was censored.
- Must have: `photo`, `lines`. It also reads: `top` (normally 700).
- Length: about 3.4 s. The tested scene holds 4 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "columbia-beach.jpg": {
   "title": "Aldridge Point Beach, Columbia River",
   "author": "Gary Halvorson, Oregon State Archives",
   "licence": "CC BY 4.0",
   "source": "https://commons.wikimedia.org/wiki/File:Aldridge_Point_Beach,_Columbia_River_-_DPLA_-_5dcd4b1ae5772a7b311c12c86b7c4693.jpg"
  }
 },
 "pictures": {"beach": {"make": "photo", "file": "columbia-beach.jpg", "size": [1400, 2200], "cx": 0.6, "contrast": 1.25}},
 "scenes": [
  {
   "style": "redact",
   "start": 0,
   "end": 3.45,
   "photo": "beach",
   "top": 760,
   "lines": [
    {"text": "NINE YEARS LATER", "t": 0.25},
    {"text": "AN 8-YEAR-OLD BOY", "t": 1.45},
    {"text": "DIGGING ON", "t": 2.3},
    {"text": "A RIVERBANK", "t": 2.85, "tone": "amber"}
   ]
  }
 ]
}
```

</details>

## `bag`

An evidence bag with a written tag. **The moment for it:** One real object matters.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `bag`: An evidence bag with a written tag.
- The moment for it: One real object matters. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A cut-out of the object, front and back when you have both, and its date or figure. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Several objects; an object that is only similar.
- Must have: `ground`, `print`. It also reads: `head` (normally "EVIDENCE"), `width` (normally 440), `turn` (normally 9), `second`.
- Length: about 4.3 s.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "ransom-notes.jpg": {
   "title": "Recovered D.B. Cooper ransom money",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  }
 },
 "pictures": {
  "note": {
   "make": "cutout",
   "file": "ransom-notes.jpg",
   "cut": "banknote.png",
   "width": 520,
   "border": 0,
   "whole": true,
   "contrast": 1.3
  },
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1}
 },
 "scenes": [
  {
   "style": "bag",
   "start": 0,
   "end": 4.3,
   "ground": "desk",
   "print": "note",
   "second": "note",
   "words": [
    {"count": [0, 5800], "prefix": "$", "t": 0.4, "y": 1290, "size": 230, "over": 0.7, "out": 2.8},
    {"text": "OF THE RANSOM", "t": 1.85, "y": 1540, "tone": "plain", "out": 2.8},
    {"text": "ROTTING IN THE SAND", "t": 2.9, "y": 1420, "tone": "red"}
   ]
  }
 ]
}
```

</details>

## `loupe`

A magnifier travelling over the real detail. **The moment for it:** A serial number, date or face proves the point.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `loupe`: A magnifier travelling over the real detail.
- The moment for it: A serial number, date or face proves the point. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sharp photograph, the detail's position in fractions and the box to mark. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Low-resolution pictures; the detail must survive the zoom.
- Must have: `photo`, `path`. It also reads: `width`, `size` (normally 780), `zoom` (normally 2.1), `box`, `boxAt`.
- Length: about 1.9 s. The tested scene holds 2 `path`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "ransom-serial.jpg": {
   "title": "Recovered D.B. Cooper ransom note",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {"serial": {"make": "photo", "file": "ransom-serial.jpg", "width": 1500, "contrast": 1.3}},
 "scenes": [
  {
   "style": "loupe",
   "start": 0,
   "end": 1.93,
   "photo": "serial",
   "zoom": 1.75,
   "path": [{"x": 0.4, "y": 0.45, "t": 0.0}, {"x": 0.655, "y": 0.69, "t": 0.15, "over": 0.6}],
   "box": [0.615, 0.55, 0.085, 0.27],
   "boxAt": 0.8,
   "words": [{"text": "SERIALS MATCHED", "t": 1.25, "y": 420, "tone": "amber"}]
  }
 ]
}
```

</details>

## `prints`

An identity card filled in line by line. **The moment for it:** You sum up what is known and what is not.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `prints`: An identity card filled in line by line.
- The moment for it: You sum up what is known and what is not. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three or four fields such as name, age and place, with UNKNOWN where the record is silent. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Using anybody's real fingerprints or private address.
- Must have: `ground`, `sheet`, `print`, `lines`. It also reads: `inkAt`.
- Length: about 4.6 s. The tested scene holds 3 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  }
 },
 "pictures": {
  "sketch": {"make": "photo", "file": "fbi-sketch.jpg", "size": [1000, 1400], "cy": 0.4, "contrast": 1.2},
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1},
  "paper": {"make": "card", "colour": [228, 222, 208], "size": [1000, 1560], "seed": 4}
 },
 "scenes": [
  {
   "style": "prints",
   "start": 0,
   "end": 4.57,
   "ground": "desk",
   "sheet": "paper",
   "print": "sketch",
   "inkAt": 0.42,
   "lines": [
    {"name": "NAME", "text": "UNKNOWN", "t": 1.02},
    {"name": "BODY", "text": "NOT FOUND", "t": 2.52, "mark": "NOT", "at": 2.92},
    {"name": "PARACHUTE", "text": "NOT FOUND", "t": 3.62, "mark": "NOT", "at": 4.02}
   ]
  }
 ]
}
```

</details>

## `stamp`

A folder closed by a heavy stamp. **The moment for it:** A verdict or the closing of a case.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `stamp`: A folder closed by a heavy stamp.
- The moment for it: A verdict or the closing of a case. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The date, what was decided and one stamp word the record supports. Open each source yourself. Do not fill a gap with a guess.
- Avoid: GUILTY or SOLVED when no court or agency said so.
- Must have: `ground`, `sheet`, `print`, `stamp`. It also reads: `tab`, `lines`.
- Length: about 3.8 s. The tested scene holds 2 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  }
 },
 "pictures": {
  "sketch": {"make": "photo", "file": "fbi-sketch.jpg", "size": [1000, 1400], "cy": 0.4, "contrast": 1.2},
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1},
  "paper": {"make": "card", "colour": [228, 222, 208], "size": [1000, 1560], "seed": 4}
 },
 "scenes": [
  {
   "style": "stamp",
   "start": 0,
   "end": 3.8,
   "ground": "desk",
   "sheet": "paper",
   "print": "sketch",
   "tab": "COOPER  1971",
   "lines": [
    {"text": "JULY 2016", "t": 0.5, "step": 0.05, "size": 84, "mark": "2016", "at": 1.05},
    {"text": "ACTIVE SEARCH ENDS", "t": 1.85, "size": 66}
   ],
   "stamp": {"text": "UNSOLVED", "t": 2.95, "y": 1000}
  }
 ]
}
```

</details>

## `cctv`

A wall of security screens, one opening to the full frame. **The moment for it:** The last movement or a way out.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `cctv`: A wall of security screens, one opening to the full frame.
- The moment for it: The last movement or a way out. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Up to four photographs of the places and the time as a clock. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calling still photographs security footage.
- Must have: `items`. It also reads: `pick`, `clock` (normally "20:13:00"), `box`, `boxAt`.
- Length: about 3.2 s. The tested scene holds 4 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "northwest-727.jpg": {
   "title": "Northwest Orient 727",
   "author": "clipperarctic",
   "licence": "CC BY-SA 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Orient_727_(6961699414).jpg"
  },
  "northwest-tail.jpg": {
   "title": "Northwest Boeing 727 airstair (1975)",
   "author": "Robert Rynerson",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Boeing_727_airstair_(1975).jpg"
  },
  "fbi-building.jpg": {
   "title": "FBI Headquarters, J. Edgar Hoover Building",
   "author": "ajay_suresh",
   "licence": "CC BY 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:FBI_Headquarters_-_J._Edgar_Hoover_Building_(53840035941).jpg"
  },
  "aft-stairs.jpg": {
   "title": "Aft airstair of PYTCHAir Boeing 727",
   "author": "Johnny Palmer (PYTCH)",
   "licence": "CC BY-SA 4.0",
   "source": "https://commons.wikimedia.org/wiki/File:Aft_airstair_of_PYTCHAir_Boeing_727.jpg"
  }
 },
 "pictures": {
  "plane": {"make": "photo", "file": "northwest-727.jpg", "size": [1200, 1560], "cx": 0.72, "contrast": 1.3},
  "tail": {"make": "photo", "file": "northwest-tail.jpg", "size": [900, 1170], "cx": 0.3, "contrast": 1.3},
  "fbi": {"make": "photo", "file": "fbi-building.jpg", "size": [1240, 1150], "contrast": 1.3, "cx": 0.4},
  "steps": {"make": "photo", "file": "aft-stairs.jpg", "size": [1100, 1100], "cy": 0.3, "contrast": 1.3}
 },
 "scenes": [
  {
   "style": "cctv",
   "start": 0,
   "end": 3.2,
   "items": [
    {"photo": "plane", "t": 0.0},
    {"photo": "tail", "t": 0.12},
    {"photo": "fbi", "t": 0.24},
    {"photo": "steps", "t": 0.36}
   ],
   "pick": {"index": 3, "t": 1.15},
   "clock": "20:13:00",
   "box": [0.27, 0.3, 0.46, 0.34],
   "boxAt": 1.7,
   "words": [{"text": "THE WAY OUT", "t": 2.0, "y": 1560, "tone": "amber"}]
  }
 ]
}
```

</details>

## `tape`

A reel-to-reel recorder with its waveform and transcript. **The moment for it:** A call, a demand or testimony.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `tape`: A reel-to-reel recorder with its waveform and transcript.
- The moment for it: A call, a demand or testimony. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: What was said, from a transcript, in two short lines. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Invented quotations; writing words nobody recorded.
- Must have: `photo`, `print`. It also reads: `lines`.
- Length: about 3.4 s. The tested scene holds 2 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "lightning.jpg": {
   "title": "Lightning in Dallas 2015",
   "author": "NOAA Photo Library",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Lightning_in_Dallas_2015.jpg"
  },
  "northwest-tail.jpg": {
   "title": "Northwest Boeing 727 airstair (1975)",
   "author": "Robert Rynerson",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Boeing_727_airstair_(1975).jpg"
  }
 },
 "pictures": {
  "storm": {"make": "photo", "file": "lightning.jpg", "size": [1500, 2300], "cx": 0.62, "contrast": 1.4},
  "tail": {"make": "photo", "file": "northwest-tail.jpg", "size": [900, 1170], "cx": 0.3, "contrast": 1.3}
 },
 "scenes": [
  {
   "style": "tape",
   "start": 0,
   "end": 3.4,
   "photo": "storm",
   "print": "tail",
   "lines": [
    {"text": "HE WANTS $200,000", "t": 0.4, "mark": "$200,000", "at": 1.35},
    {"text": "AND 4 PARACHUTES", "t": 1.6}
   ]
  }
 ]
}
```

</details>

## `wanted`

A poster nailed to a wall. **The moment for it:** A person was named, or could never be named.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `wanted`: A poster nailed to a wall.
- The moment for it: A person was named, or could never be named. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sketch and two short lines from the notice. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A living person who was cleared.
- Must have: `ground`, `sheet`, `print`. It also reads: `head` (normally "WANTED"), `lines`.
- Length: about 3.0 s. The tested scene holds 2 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  }
 },
 "pictures": {
  "sketch": {"make": "photo", "file": "fbi-sketch.jpg", "size": [1000, 1400], "cy": 0.4, "contrast": 1.2},
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1},
  "paper": {"make": "card", "colour": [228, 222, 208], "size": [1000, 1560], "seed": 4}
 },
 "scenes": [
  {
   "style": "wanted",
   "start": 0,
   "end": 3.0,
   "ground": "desk",
   "sheet": "paper",
   "head": "WANTED",
   "print": "sketch",
   "lines": [{"text": "NAME UNKNOWN", "t": 0.7}, {"text": "$200,000 TAKEN", "t": 1.25, "tone": "red"}]
  }
 ]
}
```

</details>

## `exposure`

Two pictures in one body, dissolving slowly. **The moment for it:** A mood, a theory or an opening about one person.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `exposure`: Two pictures in one body, dissolving slowly.
- The moment for it: A mood, a theory or an opening about one person. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A cut-out with a clear outline and one or two landscapes to fill it. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Facts and figures.
- Must have: `print`, `items`. It also reads: `width` (normally 1500), `y` (normally 300), `face` (normally .5).
- Length: about 3.6 s. The tested scene holds 2 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "evergreen.jpg": {
   "title": "Evergreen forest in snow",
   "author": "Dorel Gnatiuc",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Evergreen_forest_in_snow_(Unsplash).jpg"
  },
  "lightning.jpg": {
   "title": "Lightning in Dallas 2015",
   "author": "NOAA Photo Library",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Lightning_in_Dallas_2015.jpg"
  }
 },
 "pictures": {
  "man": {
   "make": "cutout",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "width": 1000,
   "border": 0,
   "whole": true,
   "contrast": 1.2
  },
  "forest": {"make": "photo", "file": "evergreen.jpg", "size": [1500, 2300], "cx": 0.78, "contrast": 1.3},
  "storm": {"make": "photo", "file": "lightning.jpg", "size": [1500, 2300], "cx": 0.62, "contrast": 1.4}
 },
 "scenes": [
  {
   "style": "exposure",
   "start": 0,
   "end": 3.6,
   "print": "man",
   "width": 1360,
   "y": 360,
   "items": [{"photo": "forest", "t": 0.0}, {"photo": "storm", "t": 1.5, "over": 1.1}],
   "words": [{"text": "LOST IN THE STORM?", "t": 1.2, "y": 1560, "tone": "amber"}]
  }
 ]
}
```

</details>

## `sketch`

A charcoal drawing that scribbles itself in. **The moment for it:** A moment nobody photographed.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `sketch`: A charcoal drawing that scribbles itself in.
- The moment for it: A moment nobody photographed. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph or drawing with a clear shape to scribble in. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Saying it is a real courtroom or police sketch when it is not.
- Must have: `ground`, `sheet`, `print`. It also reads: `over` (normally 1.7).
- Length: about 3.2 s.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "round-canopy.jpg": {
   "title": "Operation Market Garden 80th Anniversary, Round Canopy Parachuting Team Jump",
   "author": "U.S. Army photo by Sgt. Austin",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Operation_Market_Garden_80th_Anniversary-_Round_Canopy_Parachuting_Team_Jump_(8644200).jpg"
  },
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  }
 },
 "pictures": {
  "jumperview": {
   "make": "photo",
   "file": "round-canopy.jpg",
   "tone": "mono",
   "size": [900, 1330],
   "cx": 0.05,
   "contrast": 1.3
  },
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1},
  "paper": {"make": "card", "colour": [228, 222, 208], "size": [1000, 1560], "seed": 4}
 },
 "scenes": [
  {
   "style": "sketch",
   "start": 0,
   "end": 3.2,
   "ground": "desk",
   "sheet": "paper",
   "print": "jumperview",
   "over": 1.7,
   "words": [{"text": "ONE JUMP", "t": 2.0, "y": 1730, "tone": "amber"}]
  }
 ]
}
```

</details>

## `telex`

A teleprinter message, then the wire photograph. **The moment for it:** News broke at that time.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `telex`: A teleprinter message, then the wire photograph.
- The moment for it: News broke at that time. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The date, a two-line message in the wording of the record and the wire photograph. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Modern events; made-up agency names.
- Must have: `photo`, `lines`. It also reads: `print`, `printAt`, `over` (normally .9).
- Length: about 3.9 s. The tested scene holds 3 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "northwest-tail.jpg": {
   "title": "Northwest Boeing 727 airstair (1975)",
   "author": "Robert Rynerson",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Boeing_727_airstair_(1975).jpg"
  },
  "northwest-727.jpg": {
   "title": "Northwest Orient 727",
   "author": "clipperarctic",
   "licence": "CC BY-SA 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Orient_727_(6961699414).jpg"
  }
 },
 "pictures": {
  "tail": {"make": "photo", "file": "northwest-tail.jpg", "size": [900, 1170], "cx": 0.3, "contrast": 1.3},
  "plane": {"make": "photo", "file": "northwest-727.jpg", "size": [1200, 1560], "cx": 0.72, "contrast": 1.3}
 },
 "scenes": [
  {
   "style": "telex",
   "start": 0,
   "end": 3.9,
   "photo": "tail",
   "print": "plane",
   "lines": [
    {"text": "24 NOV 1971", "t": 0.05},
    {"text": "NORTHWEST FLIGHT 305", "t": 0.5},
    {"text": "MAN SAYS HE HAS A BOMB", "t": 1.15, "mark": "BOMB", "at": 1.95}
   ],
   "printAt": 2.0,
   "over": 0.95
  }
 ]
}
```

</details>

## `statement`

A handwritten statement on ruled paper. **The moment for it:** What a witness described.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `statement`: A handwritten statement on ruled paper.
- The moment for it: What a witness described. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three short handwritten lines from the statement and the words to mark. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Changing a witness's words.
- Must have: `ground`, `sheet`, `title`, `notes`. It also reads: `size` (normally 138), `print`.
- Length: about 3.6 s. The tested scene holds 3 `notes`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  }
 },
 "pictures": {
  "sketch": {"make": "photo", "file": "fbi-sketch.jpg", "size": [1000, 1400], "cy": 0.4, "contrast": 1.2},
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1},
  "paper": {"make": "card", "colour": [228, 222, 208], "size": [1000, 1560], "seed": 4}
 },
 "scenes": [
  {
   "style": "statement",
   "start": 0,
   "end": 3.6,
   "ground": "desk",
   "sheet": "paper",
   "title": "WHAT THE CREW SAW",
   "print": "sketch",
   "notes": [
    {"text": "A man in a dark suit.", "t": 0.4, "mark": "dark suit", "at": 1.0},
    {"text": "He ordered a bourbon.", "t": 1.15},
    {"text": "He stayed calm.", "t": 1.85, "mark": "calm", "at": 2.35}
   ]
  }
 ]
}
```

</details>

## `timeline`

Photographs pinned along a thread of years. **The moment for it:** A case ran over many years.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `timeline`: Photographs pinned along a thread of years.
- The moment for it: A case ran over many years. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One photograph per year, three to five of them, with two-word labels. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Events on the same day.
- Must have: `ground`, `items`.
- Length: about 4.6 s. The tested scene holds 3 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "northwest-727.jpg": {
   "title": "Northwest Orient 727",
   "author": "clipperarctic",
   "licence": "CC BY-SA 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Orient_727_(6961699414).jpg"
  },
  "ransom-notes.jpg": {
   "title": "Recovered D.B. Cooper ransom money",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1},
  "plane": {"make": "photo", "file": "northwest-727.jpg", "size": [1200, 1560], "cx": 0.72, "contrast": 1.3},
  "money": {"make": "photo", "file": "ransom-notes.jpg", "size": [1000, 1300], "cx": 0.25, "contrast": 1.25},
  "sketch": {"make": "photo", "file": "fbi-sketch.jpg", "size": [1000, 1400], "cy": 0.4, "contrast": 1.2}
 },
 "scenes": [
  {
   "style": "timeline",
   "start": 0,
   "end": 4.6,
   "ground": "desk",
   "items": [
    {"photo": "plane", "t": 0.1, "year": "1971", "text": "THE HIJACKING"},
    {"photo": "money", "t": 1.4, "year": "1980", "text": "$5,800 FOUND"},
    {"photo": "sketch", "t": 2.7, "year": "2016", "text": "ACTIVE SEARCH ENDS", "tone": "red"}
   ],
   "words": [{"text": "20 CASE-FILE STYLES", "t": 3.6, "y": 230, "tone": "black", "size": 120}]
  }
 ]
}
```

</details>

## `vhs`

An old video tape with its counter running. **The moment for it:** The 1980s or 1990s, or home video.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `vhs`: An old video tape with its counter running.
- The moment for it: The 1980s or 1990s, or home video. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One or two photographs from that time and a date for the counter. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Presenting stills as real recorded video.
- Must have: `items`. It also reads: `from` (normally 0), `date`.
- Length: about 3.0 s. The tested scene holds 2 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "northwest-727.jpg": {
   "title": "Northwest Orient 727",
   "author": "clipperarctic",
   "licence": "CC BY-SA 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Orient_727_(6961699414).jpg"
  },
  "fbi-building.jpg": {
   "title": "FBI Headquarters, J. Edgar Hoover Building",
   "author": "ajay_suresh",
   "licence": "CC BY 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:FBI_Headquarters_-_J._Edgar_Hoover_Building_(53840035941).jpg"
  }
 },
 "pictures": {
  "plane": {"make": "photo", "file": "northwest-727.jpg", "size": [1200, 1560], "cx": 0.72, "contrast": 1.3},
  "fbi": {"make": "photo", "file": "fbi-building.jpg", "size": [1240, 1150], "contrast": 1.3, "cx": 0.4}
 },
 "scenes": [
  {
   "style": "vhs",
   "start": 0,
   "end": 3,
   "items": [{"photo": "plane", "t": 0}, {"photo": "fbi", "t": 1.5}],
   "date": "NOV 24 1971",
   "from": 1510
  }
 ]
}
```

</details>

## `tower`

Circles from phone towers closing in on one spot. **The moment for it:** Phone data placed somebody near a spot.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `tower`: Circles from phone towers closing in on one spot.
- The moment for it: Phone data placed somebody near a spot. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Tower positions and reach as fractions, and the area where they overlap. Open each source yourself. Do not fill a gap with a guess.
- Avoid: An exact dot when the record gives only an area.
- Must have: `photo`, `items`. It also reads: `found`.
- Length: about 3.2 s. The tested scene holds 3 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "evergreen.jpg": {
   "title": "Evergreen forest in snow",
   "author": "Dorel Gnatiuc",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Evergreen_forest_in_snow_(Unsplash).jpg"
  }
 },
 "pictures": {"forest": {"make": "photo", "file": "evergreen.jpg", "size": [1500, 2300], "cx": 0.78, "contrast": 1.3}},
 "scenes": [
  {
   "style": "tower",
   "start": 0,
   "end": 3.2,
   "photo": "forest",
   "items": [
    {"x": 0.24, "y": 0.32, "r": 0.52, "t": 0.2, "name": "TOWER 1"},
    {"x": 0.78, "y": 0.36, "r": 0.5, "t": 0.6, "name": "TOWER 2"},
    {"x": 0.46, "y": 0.62, "r": 0.48, "t": 1.0, "name": "TOWER 3"}
   ],
   "found": {"t": 1.9, "x": 0.49, "y": 0.42},
   "words": [{"text": "ONE SMALL AREA", "t": 2.0, "tone": "red", "y": 1660}]
  }
 ]
}
```

</details>

## `uv`

An ultraviolet lamp that finds hidden writing. **The moment for it:** Something was missed the first time.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `uv`: An ultraviolet lamp that finds hidden writing.
- The moment for it: Something was missed the first time. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph, the lamp's path and the short hidden words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Hidden writing that no report mentions.
- Must have: `photo`, `path`, `lines`. It also reads: `size` (normally 430).
- Length: about 3.2 s. The tested scene holds 3 `path`, 1 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "ransom-notes.jpg": {
   "title": "Recovered D.B. Cooper ransom money",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {"money": {"make": "photo", "file": "ransom-notes.jpg", "size": [1000, 1300], "cx": 0.25, "contrast": 1.25}},
 "scenes": [
  {
   "style": "uv",
   "start": 0,
   "end": 3.2,
   "photo": "money",
   "path": [{"x": 200, "y": 500, "t": 0.1}, {"x": 760, "y": 760, "t": 1.1}, {"x": 500, "y": 960, "t": 2.1}],
   "lines": [{"text": "NOT HIM", "x": 540, "y": 930, "size": 190, "t": 0.1}],
   "words": [{"text": "HIDDEN WRITING", "t": 2.1}]
  }
 ]
}
```

</details>

## `dna`

Bars on a glowing plate and the two that agree. **The moment for it:** A test matched, or did not.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `dna`: Bars on a glowing plate and the two that agree.
- The moment for it: A test matched, or did not. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Which samples were compared and the result in the record. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Showing the bars as the real test; keep the word ILLUSTRATION.
- Must have: `photo`, `lanes`. It also reads: `match`, `matchAt`, `over` (normally 1.4), `note2` (normally "ILLUSTRATION").
- Length: about 3.2 s. The tested scene holds 4 `lanes`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "northwest-tail.jpg": {
   "title": "Northwest Boeing 727 airstair (1975)",
   "author": "Robert Rynerson",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Boeing_727_airstair_(1975).jpg"
  }
 },
 "pictures": {"tail": {"make": "photo", "file": "northwest-tail.jpg", "size": [900, 1170], "cx": 0.3, "contrast": 1.3}},
 "scenes": [
  {
   "style": "dna",
   "start": 0,
   "end": 3.2,
   "photo": "tail",
   "lanes": [
    {"name": "SCENE", "seed": 9},
    {"name": "MAN A", "seed": 4},
    {"name": "MAN B", "seed": 9},
    {"name": "MAN C", "seed": 14}
   ],
   "match": [0, 2],
   "matchAt": 1.9,
   "words": [{"text": "A MATCH", "t": 2.0, "tone": "red"}]
  }
 ]
}
```

</details>

## `xray`

A film hung on a light box. **The moment for it:** Something is hidden inside.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `xray`: A film hung on a light box.
- The moment for it: Something is hidden inside. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A cut-out or photograph whose outline stays clear in negative, and the spot to ring. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calling it a medical picture.
- Must have: `print`. It also reads: `photoX` (normally .5), `photoY` (normally .5), `side`, `ring`.
- Length: about 2.8 s.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "man": {
   "make": "cutout",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "width": 1000,
   "border": 0,
   "whole": true,
   "contrast": 1.2
  }
 },
 "scenes": [
  {
   "style": "xray",
   "start": 0,
   "end": 2.8,
   "print": "man",
   "side": "R",
   "ring": {"x": 540, "y": 720, "rx": 190, "ry": 80, "t": 1.5},
   "words": [{"text": "LOOK CLOSER", "t": 1.6}]
  }
 ]
}
```

</details>

## `polygraph`

Pens on moving paper that jump at the answer. **The moment for it:** One question and one answer carry the scene.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `polygraph`: Pens on moving paper that jump at the answer.
- The moment for it: One question and one answer carry the scene. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The question and answer as recorded, and the moment the pens jump. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Saying the machine proves a lie.
- Must have: `print`. It also reads: `kick`, `photoX` (normally .5), `photoY` (normally .25), `lines`.
- Length: about 3.6 s. The tested scene holds 2 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {"sketch": {"make": "photo", "file": "fbi-sketch.jpg", "size": [1000, 1400], "cy": 0.4, "contrast": 1.2}},
 "scenes": [
  {
   "style": "polygraph",
   "start": 0,
   "end": 3.6,
   "print": "sketch",
   "kick": 1.8,
   "lines": [{"text": "WERE YOU ON THE PLANE?", "t": 0.5}, {"text": "NO.", "t": 1.5, "tone": "red", "size": 100}]
  }
 ]
}
```

</details>

## `milk`

A missing person on the side of a milk carton. **The moment for it:** A disappearance.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `milk`: A missing person on the side of a milk carton.
- The moment for it: A disappearance. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The notice's own words and a licensed photograph or sketch. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A private person's address or family.
- Must have: `ground`, `print`. It also reads: `head` (normally "MISSING"), `lines`.
- Length: about 3.0 s. The tested scene holds 3 `lines`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  }
 },
 "pictures": {
  "sketch": {"make": "photo", "file": "fbi-sketch.jpg", "size": [1000, 1400], "cy": 0.4, "contrast": 1.2},
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2300], "contrast": 1.1}
 },
 "scenes": [
  {
   "style": "milk",
   "start": 0,
   "end": 3.0,
   "ground": "desk",
   "print": "sketch",
   "lines": [
    {"text": "D.B. COOPER", "t": 0.7},
    {"text": "LAST SEEN 24 NOV 1971", "t": 1.1},
    {"text": "AGE: MID 40s", "t": 1.5}
   ]
  }
 ]
}
```

</details>

## `microfilm`

Old film racing past and stopping on one page. **The moment for it:** An old page was found in an archive.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `microfilm`: Old film racing past and stopping on one page.
- The moment for it: An old page was found in an archive. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Several archive pictures and the one it stops on, with the spot to ring. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Modern documents.
- Must have: `items`. It also reads: `stop`, `frames` (normally 14), `ring`.
- Length: about 3.2 s. The tested scene holds 4 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "fbi-building.jpg": {
   "title": "FBI Headquarters, J. Edgar Hoover Building",
   "author": "ajay_suresh",
   "licence": "CC BY 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:FBI_Headquarters_-_J._Edgar_Hoover_Building_(53840035941).jpg"
  },
  "ransom-notes.jpg": {
   "title": "Recovered D.B. Cooper ransom money",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "aft-stairs.jpg": {
   "title": "Aft airstair of PYTCHAir Boeing 727",
   "author": "Johnny Palmer (PYTCH)",
   "licence": "CC BY-SA 4.0",
   "source": "https://commons.wikimedia.org/wiki/File:Aft_airstair_of_PYTCHAir_Boeing_727.jpg"
  },
  "northwest-727.jpg": {
   "title": "Northwest Orient 727",
   "author": "clipperarctic",
   "licence": "CC BY-SA 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Orient_727_(6961699414).jpg"
  }
 },
 "pictures": {
  "fbi": {"make": "photo", "file": "fbi-building.jpg", "size": [1240, 1150], "contrast": 1.3, "cx": 0.4},
  "money": {"make": "photo", "file": "ransom-notes.jpg", "size": [1000, 1300], "cx": 0.25, "contrast": 1.25},
  "steps": {"make": "photo", "file": "aft-stairs.jpg", "size": [1100, 1100], "cy": 0.3, "contrast": 1.3},
  "plane": {"make": "photo", "file": "northwest-727.jpg", "size": [1200, 1560], "cx": 0.72, "contrast": 1.3}
 },
 "scenes": [
  {
   "style": "microfilm",
   "start": 0,
   "end": 3.2,
   "items": [{"photo": "fbi"}, {"photo": "money"}, {"photo": "steps"}, {"photo": "plane"}],
   "stop": 1.6,
   "ring": {"x": 560, "y": 760, "rx": 330, "ry": 150, "t": 2.2},
   "words": [{"text": "FOUND IT", "t": 2.3, "tone": "red"}]
  }
 ]
}
```

</details>

## `markers`

Numbered markers set down beside what was found. **The moment for it:** Two to five details lie in one place.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `casefile`, style `markers`: Numbered markers set down beside what was found.
- The moment for it: Two to five details lie in one place. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One photograph and each detail's position in fractions with a two-word name. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Objects that are not in the picture.
- Must have: `photo`, `items`. It also reads: `zoom` (normally 1.5).
- Length: about 3.4 s. The tested scene holds 3 `items`; stay near that.
- Black and white with amber on what matters and red for danger.
- Never call a living person guilty, and never invent a quotation, seal or form number.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "casefile",
 "step": 30,
 "credits": {
  "ransom-notes.jpg": {
   "title": "Recovered D.B. Cooper ransom money",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {"money": {"make": "photo", "file": "ransom-notes.jpg", "size": [1000, 1300], "cx": 0.25, "contrast": 1.25}},
 "scenes": [
  {
   "style": "markers",
   "start": 0,
   "end": 3.4,
   "photo": "money",
   "items": [
    {"x": 0.3, "y": 0.3, "t": 0.4, "name": "FIRST NOTE"},
    {"x": 0.7, "y": 0.5, "t": 1.3, "name": "SERIAL NUMBER"},
    {"x": 0.4, "y": 0.72, "t": 2.2, "name": "TORN EDGE"}
   ]
  }
 ]
}
```

</details>
