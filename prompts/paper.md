# Paper collage: 42 prompts

Look `paper`. Warm, handmade, any subject. Rules and limits: [papercraft/README.md](../papercraft/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `torn`

Torn prints piled on coloured card. **The moment for it:** Several objects or amounts belong to one moment and should pile up fast.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `torn`: Torn prints piled on coloured card.
- The moment for it: Several objects or amounts belong to one moment and should pile up fast. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One wide print for the back and up to four objects as cut-outs or torn prints, plus the figure to count. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A long quote; more than one figure in the scene.
- Must have: `back`. It also reads: `card`, `backY` (normally 850), `backW` (normally 1050), `items`.
- Length: about 2.4 s. The tested scene holds 1 `back`, 4 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "ransom-notes.jpg": {
   "title": "Recovered D.B. Cooper ransom money",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "green": {"make": "card", "colour": [46, 82, 62], "seed": 3},
  "money": {"make": "torn", "file": "ransom-notes.jpg", "tone": "colour", "size": [1000, 1380], "cx": 0.3},
  "note": {
   "make": "cutout",
   "file": "ransom-notes.jpg",
   "cut": "banknote.png",
   "width": 430,
   "border": 0,
   "tone": "colour",
   "whole": true
  }
 },
 "scenes": [
  {
   "style": "torn",
   "start": 0,
   "end": 2.45,
   "card": "green",
   "back": ["money"],
   "items": [
    {"photo": "note", "t": 0.25},
    {"photo": "note", "t": 0.45},
    {"photo": "note", "t": 0.65},
    {"photo": "note", "t": 0.85}
   ],
   "words": [{"count": [0, 200000], "prefix": "$", "t": 0.6, "over": 1.0}]
  }
 ]
}
```

</details>

## `newsprint`

A printed clipping marked with a red pen. **The moment for it:** A claim is about to be doubted, or a paper of the time said something.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `newsprint`: A printed clipping marked with a red pen.
- The moment for it: A claim is about to be doubted, or a paper of the time said something. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A photograph for the clipping, a headline of two short lines and the exact word the red pen should ring. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Inventing a headline and passing it off as a real paper's.
- Must have: `photo`, `print`. It also reads: `sheet` (normally "_news"), `kicker`, `headline`, `printH` (normally 560), `body` (normally ""), `marks`, `driftY` (normally 40), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.2 s. The tested scene holds 2 `kicker`, 2 `headline`, 2 `marks`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "evergreen.jpg": {
   "title": "Evergreen forest in snow",
   "author": "Dorel Gnatiuc",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Evergreen_forest_in_snow_(Unsplash).jpg"
  },
  "fbi-building.jpg": {
   "title": "FBI Headquarters, J. Edgar Hoover Building",
   "author": "ajay_suresh",
   "licence": "CC BY 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:FBI_Headquarters_-_J._Edgar_Hoover_Building_(53840035941).jpg"
  }
 },
 "pictures": {
  "forest": {"make": "photo", "file": "evergreen.jpg", "size": [1500, 2300], "cx": 0.75, "contrast": 1.25, "gain": 1.15},
  "fbi_dots": {"make": "halftone", "file": "fbi-building.jpg", "size": [1000, 700], "cell": 8, "cx": 0.1}
 },
 "scenes": [
  {
   "style": "newsprint",
   "start": 0,
   "end": 3.2,
   "photo": "forest",
   "print": "fbi_dots",
   "kicker": ["VERIOVA FILES", "FLIGHT 305"],
   "headline": ["FBI AGENTS", "DOUBTED IT"],
   "body": "The agents who chased the hijacker did not believe he lived. He left the plane at night, in the rain, over forest, with a parachute he could not steer. He wore a business suit and loafers. Searchers on foot and in the air covered the ground below the flight path and found nothing that belonged to him. The case stayed open for decades. No one has ever proved who he was, or that he walked away.",
   "marks": [{"word": 0, "kind": "ring", "t": 0.67}, {"word": 2, "kind": "line", "t": 2.25}],
   "dim": 0.55
  }
 ]
}
```

</details>

## `magazine`

A magazine whose cover turns to the story. **The moment for it:** A person or a big subject enters the story for the first time.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `magazine`: A magazine whose cover turns to the story.
- The moment for it: A person or a big subject enters the story for the first time. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A clean cut-out of the person for the cover, and a different picture of the event for the inside page. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Three facts at once; a cover person nobody has named yet.
- Must have: `photo`, `cover`, `inside`. It also reads: `story`, `ground`, `masthead` (normally ""), `ink` (normally "#b3271f"), `coverW` (normally 780), `lines`, `turn`, `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 4.0 s. The tested scene holds 2 `lines`, 2 `story`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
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
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2100], "contrast": 1.05, "gain": 0.9},
  "man": {
   "make": "cutout",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "width": 980,
   "border": 24,
   "contrast": 1.12
  },
  "plane_page": {"make": "photo", "file": "northwest-tail.jpg", "tone": "red", "size": [900, 1280], "cx": 0.35, "cy": 0.2},
  "amber": {"make": "card", "colour": [226, 150, 38]}
 },
 "scenes": [
  {
   "style": "magazine",
   "start": 0,
   "end": 4.0,
   "photo": "desk",
   "masthead": "VERIOVA",
   "cover": "man",
   "inside": "plane_page",
   "ground": "amber",
   "lines": ["1971", "THE MAN IN A SUIT"],
   "turn": 2.57,
   "story": ["HIJACKED", "FLIGHT 305"]
  }
 ]
}
```

</details>

## `scrapbook`

Photo corners, tape, handwriting and a rubber stamp. **The moment for it:** Somebody found something: the thing, the place and the date.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `scrapbook`: Photo corners, tape, handwriting and a rubber stamp.
- The moment for it: Somebody found something: the thing, the place and the date. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The photograph of the find, one or two close pictures, a handwritten place or date and a figure for the stamp. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Tension or danger; it feels warm.
- Must have: `items`. It also reads: `card`, `notes`, `stamp`.
- Length: about 4.2 s. The tested scene holds 3 `items`, 2 `notes`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "columbia-beach.jpg": {
   "title": "Aldridge Point Beach, Columbia River",
   "author": "Gary Halvorson, Oregon State Archives",
   "licence": "CC BY 4.0",
   "source": "https://commons.wikimedia.org/wiki/File:Aldridge_Point_Beach,_Columbia_River_-_DPLA_-_5dcd4b1ae5772a7b311c12c86b7c4693.jpg"
  },
  "ransom-notes.jpg": {
   "title": "Recovered D.B. Cooper ransom money",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "kraft": {"make": "card", "colour": [92, 72, 54], "seed": 5},
  "beach": {"make": "photo", "file": "columbia-beach.jpg", "tone": "colour", "size": [1200, 900], "gain": 0.95},
  "money_card": {"make": "photo", "file": "ransom-notes.jpg", "tone": "colour", "size": [1100, 900], "cx": 0.3},
  "note": {
   "make": "cutout",
   "file": "ransom-notes.jpg",
   "cut": "banknote.png",
   "width": 430,
   "border": 0,
   "tone": "colour",
   "whole": true
  }
 },
 "scenes": [
  {
   "style": "scrapbook",
   "start": 0,
   "end": 4.2,
   "card": "kraft",
   "items": [
    {"photo": "beach", "t": 0.0, "x": 540, "y": 560, "w": 930, "h": 640, "r": -3, "enter": "none"},
    {"photo": "money_card", "t": 0.6, "x": 330, "y": 1270, "w": 560, "h": 460, "r": -6, "fix": "tape"},
    {"photo": "note", "plain": true, "t": 1.45, "x": 850, "y": 1270, "w": 290, "r": 12}
   ],
   "notes": [
    {"text": "1980, Columbia River", "t": 0.15, "x": 420, "y": 965, "size": 92},
    {"text": "rotting in the sand", "t": 2.75, "x": 560, "y": 1790, "size": 120}
   ],
   "stamp": {"text": "$5,800", "t": 1.1, "x": 560, "y": 1600, "size": 190, "r": -6}
  }
 ]
}
```

</details>

## `popup`

A pop-up book that folds open and shut. **The moment for it:** A chapter opens or closes and the place should stand up from the page.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `popup`: A pop-up book that folds open and shut.
- The moment for it: A chapter opens or closes and the place should stand up from the page. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A flat picture for the page, a floor picture and three or four cut-outs ordered from far to near by depth. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small detail; items without a transparent background.
- Must have: `page`, `items`. It also reads: `card`, `floor`, `binding`, `open`, `close`.
- Length: about 3.8 s. The tested scene holds 4 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "evergreen.jpg": {
   "title": "Evergreen forest in snow",
   "author": "Dorel Gnatiuc",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Evergreen_forest_in_snow_(Unsplash).jpg"
  },
  "mountain-fog.jpg": {
   "title": "Fog covered mountain forest",
   "author": "Emily Morter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Fog_covered_mountain_forest_(Unsplash).jpg"
  },
  "northwest-727.jpg": {
   "title": "Northwest Orient 727",
   "author": "clipperarctic",
   "licence": "CC BY-SA 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Orient_727_(6961699414).jpg"
  },
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "round-canopy.jpg": {
   "title": "Operation Market Garden 80th Anniversary, Round Canopy Parachuting Team Jump",
   "author": "U.S. Army photo by Sgt. Austin",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Operation_Market_Garden_80th_Anniversary-_Round_Canopy_Parachuting_Team_Jump_(8644200).jpg"
  }
 },
 "pictures": {
  "teal": {"make": "card", "colour": [36, 92, 102], "seed": 6},
  "forest_page": {"make": "photo", "file": "evergreen.jpg", "size": [1000, 1000], "cx": 0.75, "cy": 0.4, "tone": "night"},
  "forest_floor": {"make": "photo", "file": "mountain-fog.jpg", "size": [1000, 760], "cy": 0.2, "tone": "mono", "gain": 0.8},
  "clay": {"make": "card", "colour": [196, 104, 84], "seed": 4},
  "trees_pop": {"make": "ridge", "file": "evergreen.jpg", "width": 980, "level": 105},
  "tail_pop": {
   "make": "cutout",
   "file": "northwest-727.jpg",
   "cut": "northwest-727.png",
   "width": 860,
   "border": 16,
   "tone": "red"
  },
  "man_pop": {
   "make": "cutout",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "width": 430,
   "border": 14,
   "contrast": 1.12
  },
  "chute": {
   "make": "cutout",
   "file": "round-canopy.jpg",
   "cut": "round-canopy.png",
   "width": 640,
   "border": 0,
   "whole": true,
   "contrast": 1.3
  }
 },
 "scenes": [
  {
   "style": "popup",
   "start": 0,
   "end": 3.8,
   "card": "teal",
   "binding": "clay",
   "page": "forest_page",
   "title": "CASE CLOSED?",
   "items": [
    {"photo": "trees_pop", "w": 980, "depth": 150},
    {"photo": "tail_pop", "w": 700, "x": 60, "up": 520, "depth": 240},
    {"photo": "man_pop", "w": 360, "x": -250, "depth": 430},
    {"photo": "chute", "w": 300, "x": 270, "up": 170, "depth": 520}
   ],
   "open": 0.1,
   "close": 2.5,
   "words": [
    {"text": "FBI, 2016", "t": 0.6, "w": 640, "out": 2.18},
    {"text": "STOPPED LOOKING", "t": 2.22, "tone": "red", "out": 3.0}
   ],
   "floor": "forest_floor"
  }
 ]
}
```

</details>

## `ransom`

Letters cut from print and glued down one by one. **The moment for it:** The film ends on one question the viewer must answer.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `ransom`: Letters cut from print and glued down one by one.
- The moment for it: The film ends on one question the viewer must answer. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A question of six words or fewer, split over two or three notes, and one picture that belongs to it. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Full sentences; using it for calm facts.
- Must have: `photo`, `notes`. It also reads: `items`, `seed` (normally 1), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 5.4 s. The tested scene holds 3 `notes`, 1 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "evergreen.jpg": {
   "title": "Evergreen forest in snow",
   "author": "Dorel Gnatiuc",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Evergreen_forest_in_snow_(Unsplash).jpg"
  },
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "forest_night": {"make": "photo", "file": "evergreen.jpg", "size": [1500, 2300], "cx": 0.75, "tone": "night", "gain": 0.8},
  "man": {
   "make": "cutout",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "width": 980,
   "border": 24,
   "contrast": 1.12
  }
 },
 "scenes": [
  {
   "style": "ransom",
   "start": 0,
   "end": 5.4,
   "photo": "forest_night",
   "dim": 0.75,
   "panY": -80,
   "notes": [
    {"text": "WHERE IS\nTHE OTHER", "t": 0.15, "y": 385, "size": 170, "step": 0.06},
    {"text": "$194,000", "t": 1.6, "y": 735, "size": 230, "step": 0.09, "hot": true},
    {"text": "DID HE\nSURVIVE?", "t": 3.98, "y": 1590, "size": 190, "step": 0.05}
   ],
   "items": [{"photo": "man", "t": 2.75, "x": 540, "y": 1290, "w": 820, "r": 2, "enter": "rise"}]
  }
 ]
}
```

</details>

## `polaroid`

Instant photos thrown on a table and developing. **The moment for it:** You must say what was found and what was not.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `polaroid`: Instant photos thrown on a table and developing.
- The moment for it: You must say what was found and what was not. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Up to three photographs of real things with a caption of two or three words each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Wide landscapes; captions that need reading twice.
- Must have: `photo`, `items`. It also reads: `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 4.6 s. The tested scene holds 3 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "ransom-serial.jpg": {
   "title": "Recovered D.B. Cooper ransom note",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "mountain-fog.jpg": {
   "title": "Fog covered mountain forest",
   "author": "Emily Morter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Fog_covered_mountain_forest_(Unsplash).jpg"
  },
  "round-canopy.jpg": {
   "title": "Operation Market Garden 80th Anniversary, Round Canopy Parachuting Team Jump",
   "author": "U.S. Army photo by Sgt. Austin",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Operation_Market_Garden_80th_Anniversary-_Round_Canopy_Parachuting_Team_Jump_(8644200).jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "size": [1300, 2100], "contrast": 1.05, "gain": 0.9},
  "serial_photo": {"make": "photo", "file": "ransom-serial.jpg", "tone": "colour", "size": [900, 800], "cy": 0.85},
  "hills_card": {"make": "photo", "file": "mountain-fog.jpg", "size": [1100, 1100], "cx": 0.5, "cy": 0.8, "contrast": 1.3},
  "chute": {
   "make": "cutout",
   "file": "round-canopy.jpg",
   "cut": "round-canopy.png",
   "width": 640,
   "border": 0,
   "whole": true,
   "contrast": 1.3
  }
 },
 "scenes": [
  {
   "style": "polaroid",
   "start": 0,
   "end": 4.6,
   "photo": "desk",
   "items": [
    {"photo": "serial_photo", "t": 0.1, "caption": "all they found"},
    {"photo": "hills_card", "t": 2.3, "caption": "no body", "cross": 2.85},
    {"photo": "chute", "t": 3.4, "caption": "no parachute", "cross": 3.9, "zoom": "contain"}
   ]
  }
 ]
}
```

</details>

## `mapjoin`

A torn map put back together with a route. **The moment for it:** The viewer asks where it happened and the place is a small area.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `mapjoin`: A torn map put back together with a route.
- The moment for it: The viewer asks where it happened and the place is a small area. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A real map or aerial picture, the route points and pins as fractions of that picture. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Exact navigation; ring an area when the spot is not certain.
- Must have: `map`. It also reads: `card`, `w` (normally 1020), `y` (normally 900), `step` (normally .09), `routes`, `pins`, `zoom`.
- Length: about 2.2 s. The tested scene holds 1 `routes`, 2 `pins`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "nasa-lewis-river.jpg": {
   "title": "Landsat WELD true colour, Lewis River area",
   "author": "NASA GIBS / Worldview Snapshots",
   "licence": "Public domain",
   "source": "https://wvs.earthdata.nasa.gov/api/v1/snapshot"
  }
 },
 "pictures": {
  "slate": {"make": "card", "colour": [74, 99, 124], "seed": 2},
  "map": {
   "make": "pieces",
   "file": "nasa-lewis-river.jpg",
   "tone": "colour",
   "gain": 1.25,
   "stretch": [1234, 1300],
   "count": 8,
   "bounds": [45.35, -123.25, 46.45, -121.75]
  }
 },
 "scenes": [
  {
   "style": "mapjoin",
   "start": 0,
   "end": 2.23,
   "card": "slate",
   "map": "map",
   "w": 1040,
   "y": 880,
   "step": 0.06,
   "routes": [{"points": [[46.42, -122.63], [46.0, -122.6], [45.7, -122.66], [45.38, -122.82]], "t": 0.58, "over": 0.55}],
   "pins": [
    {"at": [45.95, -122.56], "ring": 150, "t": 0.93, "text": "JUMP AREA", "dx": 230, "dy": -190, "w": 330},
    {
     "at": [45.717, -122.76],
     "t": 1.38,
     "text": "THE RIVERBANK",
     "dx": -60,
     "dy": 110,
     "w": 430,
     "tone": "amber"
    }
   ]
  }
 ]
}
```

</details>

## `shadow`

Shadow puppets behind a lit paper screen. **The moment for it:** Something happened that nobody photographed.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `shadow`: Shadow puppets behind a lit paper screen.
- The moment for it: Something happened that nobody photographed. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Clean silhouettes of the objects, a ridge line for the ground, and the weather only if a record gives it. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Faces or identity; showing a guess as fact.
- Must have: `items`. It also reads: `photo`, `photoX` (normally 540), `photoY` (normally 1500), `photoW` (normally 2300), `flash`, `rain`.
- Length: about 3.4 s. The tested scene holds 3 `items`, 2 `flash`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "evergreen.jpg": {
   "title": "Evergreen forest in snow",
   "author": "Dorel Gnatiuc",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Evergreen_forest_in_snow_(Unsplash).jpg"
  },
  "northwest-727.jpg": {
   "title": "Northwest Orient 727",
   "author": "clipperarctic",
   "licence": "CC BY-SA 2.0",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Orient_727_(6961699414).jpg"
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
  }
 },
 "pictures": {
  "forest_ridge": {"make": "ridge", "file": "evergreen.jpg", "width": 2300},
  "sh_plane": {"make": "silhouette", "file": "northwest-727.jpg", "cut": "northwest-727.png", "width": 900},
  "sh_chute": {"make": "silhouette", "file": "round-canopy.jpg", "cut": "round-canopy.png", "width": 620},
  "sh_shoe": {"make": "silhouette", "file": "loafer.jpg", "cut": "loafer.png", "width": 760}
 },
 "scenes": [
  {
   "style": "shadow",
   "start": 0,
   "end": 3.45,
   "photo": "forest_ridge",
   "photoY": 1560,
   "items": [
    {
     "photo": "sh_plane",
     "t": 0.0,
     "x": 300,
     "y": 400,
     "w": 820,
     "dx": 200,
     "to": {"x": -300, "y": 330, "r": -4},
     "over": 1.5
    },
    {
     "photo": "sh_chute",
     "t": 0.0,
     "x": 620,
     "y": 700,
     "w": 560,
     "dy": -260,
     "r": 9,
     "to": {"x": 470, "y": 930, "r": -8},
     "out": 2.12,
     "over": 2.2,
     "rodR": 6
    },
    {
     "photo": "sh_shoe",
     "t": 2.2,
     "x": 540,
     "y": 820,
     "w": 780,
     "dy": -120,
     "r": -14,
     "to": {"x": 540, "y": 880, "r": -6},
     "over": 1.2,
     "ease": "back.out(1.4)"
    }
   ],
   "rain": 0.1,
   "flash": [0.36, 0.52],
   "words": [
    {"text": "STORM", "t": 0.34, "y": 1330, "out": 1.36, "w": 800},
    {"text": "AT NIGHT", "t": 1.4, "y": 1330, "out": 2.16, "w": 800},
    {"text": "IN LOAFERS", "t": 2.48, "y": 1330, "w": 880}
   ]
  }
 ]
}
```

</details>

## `tracing`

Tracing paper that draws what is missing, then lifts. **The moment for it:** Something is missing, or then and now share one frame.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `tracing`: Tracing paper that draws what is missing, then lifts.
- The moment for it: Something is missing, or then and now share one frame. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A calm photograph of the place and a traced drawing of the person or object that belongs in it. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Busy photographs where thin lines get lost.
- Must have: `photo`, `items`. It also reads: `sheet` (normally "_vellum"), `haze` (normally .5), `lay`, `notes`, `lift`, `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 2.4 s. The tested scene holds 1 `items`, 1 `notes`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "evergreen.jpg": {
   "title": "Evergreen forest in snow",
   "author": "Dorel Gnatiuc",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Evergreen_forest_in_snow_(Unsplash).jpg"
  },
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "forest": {"make": "photo", "file": "evergreen.jpg", "size": [1500, 2300], "cx": 0.75, "contrast": 1.25, "gain": 1.15},
  "man_trace": {
   "make": "trace",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "subject": true,
   "width": 820,
   "ink": [32, 38, 58]
  }
 },
 "scenes": [
  {
   "style": "tracing",
   "start": 0,
   "end": 2.35,
   "photo": "forest",
   "panX": -60,
   "items": [{"photo": "man_trace", "t": 0.2, "x": 495, "y": 690, "w": 760, "over": 0.95}],
   "notes": [{"text": "died that night?", "t": 1.2, "x": 500, "y": 1330, "size": 132}],
   "lift": 1.77
  }
 ]
}
```

</details>

## `evidence`

Pinned prints and red thread with a walking camera. **The moment for it:** Three or four clues connect to each other.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `evidence`: Pinned prints and red thread with a walking camera.
- The moment for it: Three or four clues connect to each other. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A print for each clue with a short caption, which clue ties to which, and camera stops in telling order. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A single fact; red thread between things no source connects.
- Must have: `photo`, `items`. It also reads: `tile` (normally 1600), `dim` (normally .5), `strings`, `camera`.
- Length: about 2.9 s. The tested scene holds 4 `items`, 3 `strings`, 4 `camera`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  },
  "mountain-fog.jpg": {
   "title": "Fog covered mountain forest",
   "author": "Emily Morter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Fog_covered_mountain_forest_(Unsplash).jpg"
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
  "desk_tile": {"make": "photo", "file": "planks.jpg", "size": [1600, 1600], "contrast": 1.05, "gain": 0.9},
  "man_small": {
   "make": "cutout",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "width": 520,
   "border": 14,
   "contrast": 1.12
  },
  "hills_card": {"make": "photo", "file": "mountain-fog.jpg", "size": [1100, 1100], "cx": 0.5, "cy": 0.8, "contrast": 1.3},
  "stairs_card": {"make": "photo", "file": "aft-stairs.jpg", "size": [700, 900], "cy": 0.35},
  "plane_card": {"make": "photo", "file": "northwest-727.jpg", "tone": "red", "size": [900, 640], "cx": 0.5, "cy": 0.75}
 },
 "scenes": [
  {
   "style": "evidence",
   "start": 0,
   "end": 2.95,
   "photo": "desk_tile",
   "dim": 0.5,
   "items": [
    {"photo": "man_small", "plain": true, "x": 0, "y": 0, "w": 560, "t": 0.0, "caption": "1971"},
    {"photo": "hills_card", "x": 820, "y": -520, "w": 620, "t": 0.0, "r": 5, "caption": "SEARCHED"},
    {"photo": "stairs_card", "x": 900, "y": 440, "w": 520, "t": 0.0, "r": -4, "caption": "THE STAIRS"},
    {"photo": "plane_card", "x": 60, "y": 940, "w": 700, "t": 0.0, "r": 3, "caption": "FLIGHT 305"}
   ],
   "strings": [{"from": 0, "to": 1, "t": 0.25}, {"from": 1, "to": 2, "t": 1.0}, {"from": 2, "to": 3, "t": 1.6}],
   "camera": [
    {"t": 0.0, "x": 0, "y": -40, "z": 1.35},
    {"t": 0.32, "x": 800, "y": -420, "z": 1.3, "over": 0.6},
    {"t": 1.06, "x": 900, "y": 480, "z": 1.35, "over": 0.55},
    {"t": 1.7, "x": 440, "y": 190, "z": 0.68, "over": 0.7}
   ],
   "words": [{"text": "NO BODY FOUND", "t": 2.12, "tone": "red", "y": 1700}]
  }
 ]
}
```

</details>

## `calendar`

A tear-off pad counting through years or days. **The moment for it:** Years or days pass with nothing found.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `calendar`: A tear-off pad counting through years or days.
- The moment for it: Years or days pass with nothing found. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The first and last year or day, and a dark picture to sit behind the pad. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Any other idea; ranges so long that the pages blur past the point.
- Must have: `photo`, `from`, `to`. It also reads: `rest`, `first`, `head` (normally ""), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 1.4 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "evergreen.jpg": {
   "title": "Evergreen forest in snow",
   "author": "Dorel Gnatiuc",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Evergreen_forest_in_snow_(Unsplash).jpg"
  }
 },
 "pictures": {
  "forest_night": {"make": "photo", "file": "evergreen.jpg", "size": [1500, 2300], "cx": 0.75, "tone": "night", "gain": 0.8}
 },
 "scenes": [
  {
   "style": "calendar",
   "start": 0,
   "end": 1.37,
   "photo": "forest_night",
   "dim": 0.8,
   "from": 1971,
   "to": 1980,
   "head": "YEAR",
   "first": 0.1,
   "rest": 0.95
  }
 ]
}
```

</details>

## `crumple`

A crushed print opening on the desk. **The moment for it:** A document or picture surfaces that somebody threw away or forgot.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `crumple`: A crushed print opening on the desk.
- The moment for it: A document or picture surfaces that somebody threw away or forgot. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A sharp scan or photograph and the place on it, in fractions, that the pen should ring. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Delicate portraits; text the viewer has to read in full.
- Must have: `photo`, `print`. It also reads: `w` (normally 1020), `y` (normally 860), `open`, `over` (normally .7), `marks`, `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 1.9 s. The tested scene holds 1 `marks`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "columbia-beach.jpg": {
   "title": "Aldridge Point Beach, Columbia River",
   "author": "Gary Halvorson, Oregon State Archives",
   "licence": "CC BY 4.0",
   "source": "https://commons.wikimedia.org/wiki/File:Aldridge_Point_Beach,_Columbia_River_-_DPLA_-_5dcd4b1ae5772a7b311c12c86b7c4693.jpg"
  },
  "ransom-serial.jpg": {
   "title": "Recovered D.B. Cooper ransom note",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "beach_mono": {"make": "photo", "file": "columbia-beach.jpg", "size": [1300, 2100], "cx": 0.3, "contrast": 1.15},
  "serial": {
   "make": "crumple",
   "file": "ransom-serial.jpg",
   "tone": "colour",
   "size": [1000, 1240],
   "cy": 0.75,
   "stages": 9
  }
 },
 "scenes": [
  {
   "style": "crumple",
   "start": 0,
   "end": 1.85,
   "photo": "beach_mono",
   "print": "serial",
   "open": 0.15,
   "over": 0.62,
   "marks": [{"x": 0.42, "y": 0.44, "rx": 0.36, "ry": 0.17, "t": 0.95}],
   "words": [{"text": "SERIALS MATCHED", "t": 1.15, "tone": "red"}],
   "dim": 0.7
  }
 ]
}
```

</details>

## `tunnel`

A flight through layers of cut card. **The moment for it:** Falling, entering or diving into the event.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `tunnel`: A flight through layers of cut card.
- The moment for it: Falling, entering or diving into the event. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four card layers with holes and up to six cut-outs spaced by distance. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Reading; more than two short word cards.
- Must have: `photo`, `sheets`. It also reads: `items`, `from` (normally 0), `to` (normally 1700).
- Length: about 2.9 s. The tested scene holds 4 `sheets`, 6 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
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
  "northwest-tail.jpg": {
   "title": "Northwest Boeing 727 airstair (1975)",
   "author": "Robert Rynerson",
   "licence": "CC BY 2.5",
   "source": "https://commons.wikimedia.org/wiki/File:Northwest_Boeing_727_airstair_(1975).jpg"
  }
 },
 "pictures": {
  "storm": {"make": "photo", "file": "lightning.jpg", "tone": "night", "size": [1500, 2300], "cx": 0.6},
  "sheet1": {"make": "window", "colour": [36, 92, 102], "hole": 0.3, "seed": 1},
  "sheet2": {"make": "window", "colour": [226, 150, 38], "hole": 0.33, "seed": 2},
  "sheet3": {"make": "window", "colour": [74, 99, 124], "hole": 0.31, "seed": 3},
  "sheet4": {"make": "window", "colour": [190, 70, 56], "hole": 0.34, "seed": 4},
  "chute": {
   "make": "cutout",
   "file": "round-canopy.jpg",
   "cut": "round-canopy.png",
   "width": 640,
   "border": 0,
   "whole": true,
   "contrast": 1.3
  },
  "tail": {
   "make": "cutout",
   "file": "northwest-tail.jpg",
   "cut": "northwest-tail.png",
   "width": 1400,
   "border": 18,
   "tone": "red"
  },
  "jumper_big": {
   "make": "cutout",
   "file": "round-canopy.jpg",
   "cut": "jumper.png",
   "width": 190,
   "border": 5,
   "whole": true,
   "contrast": 1.5
  }
 },
 "scenes": [
  {
   "style": "tunnel",
   "start": 0,
   "end": 2.9,
   "photo": "storm",
   "sheets": ["sheet1", "sheet2", "sheet3", "sheet4"],
   "items": [
    {"photo": "chute", "t": 0.1, "x": 330, "y": 640, "w": 520, "z": 1500, "dy": 160, "dr": 6},
    {"photo": "chute", "t": 0.2, "x": 780, "y": 560, "w": 520, "z": 1750, "dy": 160, "dr": -7},
    {"photo": "chute", "t": 0.35, "x": 300, "y": 1240, "w": 520, "z": 1900, "dy": 160, "dr": 5},
    {"photo": "chute", "t": 0.5, "x": 790, "y": 1250, "w": 520, "z": 1620, "dy": 160, "dr": -5},
    {"photo": "tail", "t": 1.35, "x": 700, "y": 700, "w": 1250, "z": 2350, "dx": -60},
    {
     "photo": "jumper_big",
     "t": 1.7,
     "x": 600,
     "y": 880,
     "w": 170,
     "z": 2300,
     "dx": -170,
     "dy": 520,
     "dr": 160,
     "over": 1.3
    }
   ],
   "to": 1250,
   "words": [{"text": "4 PARACHUTES", "t": 0.25, "out": 1.4, "tone": "amber"}, {"text": "OUT THE BACK STAIRS", "t": 1.9}]
  }
 ]
}
```

</details>

## `riso`

A two-ink poster sliding into register. **The moment for it:** The first two seconds need a poster that stops the thumb.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `riso`: A two-ink poster sliding into register.
- The moment for it: The first two seconds need a poster that stops the thumb. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A person or object with strong light and dark, printed as two halftone plates, and three to six words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Realistic colour; low-contrast photographs.
- Must have: `plates`. It also reads: `inks`, `sunY` (normally 300), `y` (normally 900), `w` (normally 1120), `mask`, `sun`, `type`.
- Length: about 3.0 s. The tested scene holds 2 `plates`, 2 `type`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "fbi-sketch.jpg": {
   "title": "D.B. Cooper composite sketch",
   "author": "Federal Bureau of Investigation",
   "licence": "Public domain",
   "source": "https://www.fbi.gov/history/famous-cases/db-cooper-hijacking"
  }
 },
 "pictures": {
  "man_shape": {"make": "silhouette", "file": "fbi-sketch.jpg", "cut": "fbi-sketch.png", "width": 1100},
  "man_dots2": {
   "make": "halftone",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "subject": true,
   "width": 1100,
   "cell": 14,
   "angle": 75
  },
  "man_dots": {
   "make": "halftone",
   "file": "fbi-sketch.jpg",
   "cut": "fbi-sketch.png",
   "subject": true,
   "width": 1100,
   "cell": 10,
   "angle": 45
  }
 },
 "scenes": [
  {
   "style": "riso",
   "start": 0,
   "end": 2.95,
   "plates": ["man_dots2", "man_dots"],
   "w": 960,
   "y": 900,
   "sunY": 250,
   "type": [
    {"text": "GOT AWAY", "t": 1.7, "y": 1500, "w": 930},
    {"text": "WITH IT?", "t": 2.14, "y": 1715, "w": 560, "ink": "a"}
   ],
   "mask": "man_shape"
  }
 ]
}
```

</details>

## `stage`

A toy theatre of coloured paper with cut-outs on sticks. **The moment for it:** A light story, or one for children, with things that move across a set.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `stage`: A toy theatre of coloured paper with cut-outs on sticks.
- The moment for it: A light story, or one for children, with things that move across a set. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Cut-outs of the objects and a layer for each, so some stand behind the hills. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Deaths, crime or other grim subjects.
- Must have: `card`, `items`. It also reads: `colours`.
- Length: about 2.8 s. The tested scene holds 3 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "moon.jpg": {
   "title": "AS11-44-6667 - Full Moon Photographed From Apollo 11 Spacecraft",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:AS11-44-6667_-_Full_Moon_Photographed_From_Apollo_11_Spacecraft.jpg"
  },
  "liftoff.jpg": {
   "title": "Launch of the Saturn V with Apollo 11",
   "author": "NASA, uploaded by Cygni_18",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Launch_of_the_Saturn_V_with_Apollo_11_(48300001196).jpg"
  },
  "crew.jpg": {
   "title": "Apollo 11 Crew",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Crew.jpg"
  }
 },
 "pictures": {
  "sky": {"make": "card", "colour": [88, 176, 208], "seed": 1},
  "c_moon": {
   "make": "cutout",
   "file": "moon.jpg",
   "cut": "moon.png",
   "width": 560,
   "border": 16,
   "tone": "colour",
   "whole": true
  },
  "c_rocket": {
   "make": "cutout",
   "file": "liftoff.jpg",
   "cut": "liftoff.png",
   "width": 420,
   "border": 14,
   "tone": "colour",
   "whole": true
  },
  "c_crew": {
   "make": "cutout",
   "file": "crew.jpg",
   "cut": "crew.png",
   "width": 1000,
   "border": 16,
   "tone": "colour",
   "whole": true
  }
 },
 "scenes": [
  {
   "style": "stage",
   "start": 0,
   "end": 2.8,
   "card": "sky",
   "items": [
    {"photo": "c_moon", "t": 0.05, "x": 800, "y": 430, "w": 420, "layer": 0},
    {"photo": "c_rocket", "t": 0.3, "x": 300, "y": 760, "w": 300, "r": -6, "layer": 1},
    {"photo": "c_crew", "t": 0.65, "x": 590, "y": 1270, "w": 800, "layer": 2}
   ],
   "words": [{"text": "THREE MEN. ONE ROCKET.", "t": 1.1, "tone": "red"}]
  }
 ]
}
```

</details>

## `wall`

Street posters, the top one torn off in strips. **The moment for it:** A before and an after, or a launch that covers what was there.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `wall`: Street posters, the top one torn off in strips.
- The moment for it: A before and an after, or a launch that covers what was there. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The old poster picture, the new one below it, and two more for the wall around them. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small print; two pictures that look alike.
- Must have: `photo`, `cover`, `print`. It also reads: `items`, `tear`, `keep` (normally 4), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 2.9 s. The tested scene holds 2 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "launch.jpg": {
   "title": "Apollo 11 Launch - GPN-2000-000628",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Launch_-_GPN-2000-000628.jpg"
  },
  "crew.jpg": {
   "title": "Apollo 11 Crew",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Crew.jpg"
  },
  "moon.jpg": {
   "title": "AS11-44-6667 - Full Moon Photographed From Apollo 11 Spacecraft",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:AS11-44-6667_-_Full_Moon_Photographed_From_Apollo_11_Spacecraft.jpg"
  },
  "aldrin.jpg": {
   "title": "Aldrin Apollo 11",
   "author": "Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Aldrin_Apollo_11.jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1300, 2200]},
  "launch": {"make": "photo", "file": "launch.jpg", "tone": "colour", "size": [1200, 1600], "cy": 0.35},
  "crew": {"make": "photo", "file": "crew.jpg", "tone": "colour", "size": [1200, 1400], "cx": 0.47},
  "moon": {"make": "photo", "file": "moon.jpg", "tone": "colour", "size": [1300, 1300]},
  "aldrin": {"make": "photo", "file": "aldrin.jpg", "tone": "colour", "size": [1200, 1600], "cx": 0.6, "cy": 0.1}
 },
 "scenes": [
  {
   "style": "wall",
   "start": 0,
   "end": 2.9,
   "photo": "desk",
   "items": [{"photo": "moon", "t": 0.02, "enter": "none"}, {"photo": "aldrin", "t": 0.02, "enter": "none"}],
   "cover": "crew",
   "print": "launch",
   "tear": 0.9,
   "words": [{"text": "16 JULY 1969", "t": 1.9, "tone": "amber"}]
  }
 ]
}
```

</details>

## `flipbook`

A flip book that moves the subject page by page. **The moment for it:** One object makes one movement: up, down or across.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `flipbook`: A flip book that moves the subject page by page.
- The moment for it: One object makes one movement: up, down or across. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A single clean cut-out and a plain sky or ground behind it, with a start and end height. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Still subjects; two things moving at once.
- Must have: `photo`, `print`, `thing`. It also reads: `width` (normally 300), `from` (normally 1200), `to` (normally 160), `across` (normally 0), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 2.8 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "launch.jpg": {
   "title": "Apollo 11 Launch - GPN-2000-000628",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Launch_-_GPN-2000-000628.jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1300, 2200]},
  "bluesky": {"make": "photo", "file": "launch.jpg", "tone": "colour", "crop": [0, 0, 0.45, 0.45], "size": [1000, 1300]},
  "c_flame": {
   "make": "cutout",
   "file": "launch.jpg",
   "cut": "launch.png",
   "width": 900,
   "border": 0,
   "tone": "colour",
   "whole": true
  }
 },
 "scenes": [
  {
   "style": "flipbook",
   "start": 0,
   "end": 2.8,
   "photo": "desk",
   "print": "bluesky",
   "thing": "c_flame",
   "width": 760,
   "words": [{"text": "LIFTOFF", "t": 0.5, "tone": "red"}],
   "from": 1500,
   "to": 520,
   "across": 420
  }
 ]
}
```

</details>

## `bars`

A bar chart of cut paper with counting figures. **The moment for it:** Two to four numbers must be compared once.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `bars`: A bar chart of cut paper with counting figures.
- The moment for it: Two to four numbers must be compared once. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The figures with one unit, a source, and a cut-out for the bar that wins. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Time series; bars whose units differ.
- Must have: `card`, `bars`. It also reads: `unit` (normally ""), `floor` (normally "#2b2622").
- Length: about 2.9 s. The tested scene holds 2 `bars`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "liftoff.jpg": {
   "title": "Launch of the Saturn V with Apollo 11",
   "author": "NASA, uploaded by Cygni_18",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Launch_of_the_Saturn_V_with_Apollo_11_(48300001196).jpg"
  }
 },
 "pictures": {
  "teal": {"make": "card", "colour": [31, 95, 107], "seed": 2},
  "c_rocket": {
   "make": "cutout",
   "file": "liftoff.jpg",
   "cut": "liftoff.png",
   "width": 420,
   "border": 14,
   "tone": "colour",
   "whole": true
  }
 },
 "scenes": [
  {
   "style": "bars",
   "start": 0,
   "end": 2.9,
   "card": "teal",
   "unit": " FT",
   "bars": [
    {"name": "STATUE OF LIBERTY", "value": 305, "t": 0.25, "colour": "#8fb7a4"},
    {"name": "SATURN V", "value": 363, "t": 0.85, "colour": "#e9694c", "photo": "c_rocket", "w": 300}
   ],
   "words": [{"text": "TALLER THAN LIBERTY", "t": 1.7, "tone": "amber"}]
  }
 ]
}
```

</details>

## `wheel`

A paper wheel turning pictures past a window. **The moment for it:** Three to six steps or days happen in order.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `wheel`: A paper wheel turning pictures past a window.
- The moment for it: Three to six steps or days happen in order. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One photograph per step and a label of two or three words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A single picture; steps with no order.
- Must have: `card`, `items`. It also reads: `colour` (normally "#1f5f6b").
- Length: about 3.2 s. The tested scene holds 3 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "launch.jpg": {
   "title": "Apollo 11 Launch - GPN-2000-000628",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Launch_-_GPN-2000-000628.jpg"
  },
  "ascent.jpg": {
   "title": "Earth, Moon and Lunar Module, AS11-44-6643",
   "author": "NASA / Apollo 11",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Earth,_Moon_and_Lunar_Module,_AS11-44-6643.jpg"
  },
  "eagle.jpg": {
   "title": "Eagle In Lunar Orbit - GPN-2000-001210",
   "author": "NASA Michael Collins",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eagle_In_Lunar_Orbit_-_GPN-2000-001210.jpg"
  }
 },
 "pictures": {
  "teal": {"make": "card", "colour": [31, 95, 107], "seed": 2},
  "launch": {"make": "photo", "file": "launch.jpg", "tone": "colour", "size": [1200, 1600], "cy": 0.35},
  "ascent": {"make": "photo", "file": "ascent.jpg", "tone": "colour", "size": [1100, 1150], "cy": 0.9},
  "eagle": {"make": "photo", "file": "eagle.jpg", "tone": "colour", "size": [1300, 1000], "cy": 0.6}
 },
 "scenes": [
  {
   "style": "wheel",
   "start": 0,
   "end": 3.2,
   "card": "teal",
   "items": [
    {"photo": "launch", "t": 0.05, "text": "DAY 1  LAUNCH"},
    {"photo": "ascent", "t": 1.05, "text": "DAY 4  LUNAR ORBIT"},
    {"photo": "eagle", "t": 2.05, "text": "DAY 5  LANDING"}
   ]
  }
 ]
}
```

</details>

## `diorama`

A cardboard box theatre with depth. **The moment for it:** You need to show a place and who stood in it.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `diorama`: A cardboard box theatre with depth.
- The moment for it: You need to show a place and who stood in it. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A wide photograph of the place and two or three cut-outs of people or objects with their heights. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Flat documents; people who were never there.
- Must have: `photo`, `items`.
- Length: about 2.9 s. The tested scene holds 2 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "flag.jpg": {
   "title": "Buzz salutes the U.S. Flag",
   "author": "NASA / Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Buzz_salutes_the_U.S._Flag.jpg"
  },
  "eagle.jpg": {
   "title": "Eagle In Lunar Orbit - GPN-2000-001210",
   "author": "NASA Michael Collins",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eagle_In_Lunar_Orbit_-_GPN-2000-001210.jpg"
  },
  "aldrin.jpg": {
   "title": "Aldrin Apollo 11",
   "author": "Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Aldrin_Apollo_11.jpg"
  }
 },
 "pictures": {
  "surface": {"make": "photo", "file": "flag.jpg", "tone": "colour", "size": [1500, 1800], "cx": 0.3, "cy": 0.9},
  "c_eagle": {
   "make": "cutout",
   "file": "eagle.jpg",
   "cut": "eagle.png",
   "width": 900,
   "border": 0,
   "tone": "colour",
   "whole": true
  },
  "c_aldrin": {
   "make": "cutout",
   "file": "aldrin.jpg",
   "cut": "aldrin.png",
   "width": 700,
   "border": 0,
   "tone": "colour",
   "whole": true
  }
 },
 "scenes": [
  {
   "style": "diorama",
   "start": 0,
   "end": 2.9,
   "photo": "surface",
   "items": [
    {"photo": "c_eagle", "t": 0.3, "x": 300, "y": 560, "w": 620},
    {"photo": "c_aldrin", "t": 0.8, "x": 650, "y": 850, "w": 440}
   ],
   "words": [{"text": "20 JULY 1969", "t": 1.3}]
  }
 ]
}
```

</details>

## `fold`

A sheet folded in three that opens to the picture. **The moment for it:** One picture is worth waiting for.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `fold`: A sheet folded in three that opens to the picture.
- The moment for it: One picture is worth waiting for. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The one strongest photograph and a title for the folded front. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Several pictures; a picture already shown earlier.
- Must have: `photo`, `print`. It also reads: `colour` (normally "#e9dcc0"), `open`, `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 2.8 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "bootprint.jpg": {
   "title": "Apollo 11 bootprint",
   "author": "NASA / Buzz Aldrin",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_bootprint.jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1300, 2200]},
  "boot": {"make": "photo", "file": "bootprint.jpg", "tone": "colour", "size": [1200, 1680], "cx": 0.52}
 },
 "scenes": [
  {
   "style": "fold",
   "start": 0,
   "end": 2.8,
   "photo": "desk",
   "print": "boot",
   "title": "One small step",
   "open": 0.5,
   "words": [{"text": "A BOOTPRINT ON THE MOON", "t": 1.6, "tone": "amber"}]
  }
 ]
}
```

</details>

## `comic`

A comic page built panel by panel. **The moment for it:** Quick action with a famous line.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `comic`: A comic page built panel by panel.
- The moment for it: Quick action with a famous line. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three photographs in order and a real, sourced line for the bubble. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calm scenes; invented words in a real person's mouth.
- Must have: `items`. It also reads: `bubble`.
- Length: about 3.0 s. The tested scene holds 3 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "eagle.jpg": {
   "title": "Eagle In Lunar Orbit - GPN-2000-001210",
   "author": "NASA Michael Collins",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eagle_In_Lunar_Orbit_-_GPN-2000-001210.jpg"
  },
  "aldrin.jpg": {
   "title": "Aldrin Apollo 11",
   "author": "Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Aldrin_Apollo_11.jpg"
  },
  "flag.jpg": {
   "title": "Buzz salutes the U.S. Flag",
   "author": "NASA / Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Buzz_salutes_the_U.S._Flag.jpg"
  }
 },
 "pictures": {
  "eagle": {"make": "photo", "file": "eagle.jpg", "tone": "colour", "size": [1300, 1000], "cy": 0.6},
  "aldrin": {"make": "photo", "file": "aldrin.jpg", "tone": "colour", "size": [1200, 1600], "cx": 0.6, "cy": 0.1},
  "flag": {"make": "photo", "file": "flag.jpg", "tone": "colour", "size": [1100, 1300], "cx": 0.55}
 },
 "scenes": [
  {
   "style": "comic",
   "start": 0,
   "end": 3.0,
   "items": [
    {"photo": "eagle", "t": 0.05, "text": "TRANQUILITY BASE"},
    {"photo": "aldrin", "t": 0.7, "dots": "#8f1d1d55"},
    {"photo": "flag", "t": 1.15, "dots": "#8f6a1d55"}
   ],
   "bubble": {"text": "THE EAGLE\nHAS LANDED", "t": 0.35, "x": 690, "y": 640}
  }
 ]
}
```

</details>

## `mosaic`

Sticky notes that make one picture. **The moment for it:** A face or object should appear out of small pieces.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `mosaic`: Sticky notes that make one picture.
- The moment for it: A face or object should appear out of small pieces. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A portrait or object that reads even when it is blurred. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small text or fine detail in the picture.
- Must have: `card`, `print`. It also reads: `columns` (normally 6), `rows` (normally 8), `y` (normally 890), `over` (normally 1.5), `light` (normally 1), `blend` (normally "multiply"), `tint` (normally .4).
- Length: about 2.8 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "aldrin.jpg": {
   "title": "Aldrin Apollo 11",
   "author": "Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Aldrin_Apollo_11.jpg"
  }
 },
 "pictures": {
  "navy": {"make": "card", "colour": [28, 42, 74], "seed": 3},
  "aldrin": {"make": "photo", "file": "aldrin.jpg", "tone": "colour", "size": [1200, 1600], "cx": 0.6, "cy": 0.1}
 },
 "scenes": [
  {
   "style": "mosaic",
   "start": 0,
   "end": 2.8,
   "card": "navy",
   "print": "aldrin",
   "over": 1.35,
   "words": [{"text": "BUZZ ALDRIN", "t": 1.6}],
   "light": 1.45,
   "tint": 0.3
  }
 ]
}
```

</details>

## `recipe`

An index card with numbered steps. **The moment for it:** How something was done, in three or four steps.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `recipe`: An index card with numbered steps.
- The moment for it: How something was done, in three or four steps. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A title that starts with "How to" and steps of four to six words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than four steps; instructions that could hurt somebody.
- Must have: `photo`, `title`, `steps`. It also reads: `print`, `printX` (normally 735), `printAt`, `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.2 s. The tested scene holds 4 `steps`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "moon.jpg": {
   "title": "AS11-44-6667 - Full Moon Photographed From Apollo 11 Spacecraft",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:AS11-44-6667_-_Full_Moon_Photographed_From_Apollo_11_Spacecraft.jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1300, 2200]},
  "moon": {"make": "photo", "file": "moon.jpg", "tone": "colour", "size": [1300, 1300]}
 },
 "scenes": [
  {
   "style": "recipe",
   "start": 0,
   "end": 3.2,
   "photo": "desk",
   "title": "How to reach the Moon",
   "print": "moon",
   "printAt": 2.2,
   "printX": 770,
   "steps": [
    {"text": "Ride a 363 ft rocket", "t": 0.35},
    {"text": "Coast for three days", "t": 0.85},
    {"text": "Land with care", "t": 1.35},
    {"text": "Bring rocks home", "t": 1.8}
   ]
  }
 ]
}
```

</details>

## `journal`

A travel journal with ticket, stamp and postmark. **The moment for it:** A journey: the ticket, the date and what was brought back.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `journal`: A travel journal with ticket, stamp and postmark.
- The moment for it: A journey: the ticket, the date and what was brought back. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One or two travel photographs, a ticket line, a stamp date and one handwritten fact. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Breaking news or danger.
- Must have: `items`. It also reads: `colour` (normally "#d9bf92"), `ticket`, `stamp`, `notes`.
- Length: about 3.0 s. The tested scene holds 2 `items`, 1 `notes`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "rocks.jpg": {
   "title": "View of lunar rocks contained on second Apollo 11 sample return container (s69-45519)",
   "author": "NASA Johnson Space Center",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:View_of_lunar_rocks_contained_on_second_Apollo_11_sample_return_container_(s69-45519).jpg"
  },
  "eagle.jpg": {
   "title": "Eagle In Lunar Orbit - GPN-2000-001210",
   "author": "NASA Michael Collins",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eagle_In_Lunar_Orbit_-_GPN-2000-001210.jpg"
  },
  "moon.jpg": {
   "title": "AS11-44-6667 - Full Moon Photographed From Apollo 11 Spacecraft",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:AS11-44-6667_-_Full_Moon_Photographed_From_Apollo_11_Spacecraft.jpg"
  }
 },
 "pictures": {
  "rocks": {"make": "photo", "file": "rocks.jpg", "tone": "colour", "size": [1300, 1040]},
  "eagle": {"make": "photo", "file": "eagle.jpg", "tone": "colour", "size": [1300, 1000], "cy": 0.6},
  "moon": {"make": "photo", "file": "moon.jpg", "tone": "colour", "size": [1300, 1300]}
 },
 "scenes": [
  {
   "style": "journal",
   "start": 0,
   "end": 3.0,
   "items": [
    {"photo": "rocks", "t": 0.15, "x": 500, "y": 640, "w": 860, "r": -4},
    {"photo": "eagle", "t": 1.3, "x": 790, "y": 1330, "w": 470, "h": 400, "r": 6}
   ],
   "stamp": {"photo": "moon", "t": 0.6, "text": "JULY\n1969", "x": 860, "y": 300},
   "ticket": {"text": "MOON", "kicker": "EARTH TO", "side": "11", "t": 0.95, "x": 330, "y": 1150},
   "notes": [{"text": "21.5 kg of Moon rock", "t": 1.7, "x": 540, "y": 1660, "size": 140}]
  }
 ]
}
```

</details>

## `envelope`

An envelope that opens and lets pictures out. **The moment for it:** A set of three pictures arrives together.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `envelope`: An envelope that opens and lets pictures out.
- The moment for it: A set of three pictures arrives together. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three photographs of the same subject from different sides. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Text; pictures that do not belong together.
- Must have: `photo`, `items`. It also reads: `colour` (normally "#d9b98a"), `open`, `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.0 s. The tested scene holds 3 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "control.jpg": {
   "title": "Apollo 11 Celebration at Mission Control - GPN-2000-001141",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Celebration_at_Mission_Control_-_GPN-2000-001141.jpg"
  },
  "splash.jpg": {
   "title": "Splashdown 3",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Splashdown_3.jpg"
  },
  "earthrise.jpg": {
   "title": "NASA-Apollo8-Dec24-Earthrise",
   "author": "NASA/Bill Anders",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:NASA-Apollo8-Dec24-Earthrise.jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1300, 2200]},
  "control": {"make": "photo", "file": "control.jpg", "tone": "colour", "size": [1200, 1440], "cx": 0.45},
  "splash": {"make": "photo", "file": "splash.jpg", "tone": "colour", "size": [1131, 1131]},
  "earth": {"make": "photo", "file": "earthrise.jpg", "tone": "colour", "size": [1200, 1440], "cx": 0.75}
 },
 "scenes": [
  {
   "style": "envelope",
   "start": 0,
   "end": 3.0,
   "photo": "desk",
   "open": 0.25,
   "items": [
    {"photo": "control", "t": 0.65},
    {"photo": "splash", "t": 1.05, "h": 600},
    {"photo": "earth", "t": 1.45, "w": 680, "y": 600}
   ],
   "words": [{"text": "EARTH, FROM THE MOON", "t": 1.95}]
  }
 ]
}
```

</details>

## `postcard`

A postcard that turns to its written side. **The moment for it:** A place, a date and one short message.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `postcard`: A postcard that turns to its written side.
- The moment for it: A place, a date and one short message. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A wide view of the place and three short lines for the written side. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Long messages; a message written as if a real person sent it.
- Must have: `photo`, `print`. It also reads: `turn`, `stamp`, `notes`, `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.1 s. The tested scene holds 3 `notes`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "splash.jpg": {
   "title": "Splashdown 3",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Splashdown_3.jpg"
  },
  "earthrise.jpg": {
   "title": "NASA-Apollo8-Dec24-Earthrise",
   "author": "NASA/Bill Anders",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:NASA-Apollo8-Dec24-Earthrise.jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1300, 2200]},
  "splash": {"make": "photo", "file": "splash.jpg", "tone": "colour", "size": [1131, 1131]},
  "earth": {"make": "photo", "file": "earthrise.jpg", "tone": "colour", "size": [1200, 1440], "cx": 0.75}
 },
 "scenes": [
  {
   "style": "postcard",
   "start": 0,
   "end": 3.1,
   "photo": "desk",
   "print": "splash",
   "title": "SPLASHDOWN",
   "turn": 1.25,
   "stamp": {"photo": "earth", "text": "24 JUL\n1969", "t": 1.8},
   "notes": [
    {"text": "Pacific Ocean", "t": 1.8},
    {"text": "8 days, 3 hours", "t": 2.1},
    {"text": "All three are safe.", "t": 2.4}
   ]
  }
 ]
}
```

</details>

## `scroll`

A scroll rolling open down the frame. **The moment for it:** History, honours or an old list of deeds.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `scroll`: A scroll rolling open down the frame.
- The moment for it: History, honours or an old list of deeds. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One wide historic picture and a title of one or two words. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Modern gadgets or business figures.
- Must have: `photo`, `print`. It also reads: `open`, `over` (normally 1.1), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 2.8 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "parade.jpg": {
   "title": "Apollo 11 ticker tape parade 2",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_ticker_tape_parade_2.jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1300, 2200]},
  "parade": {"make": "photo", "file": "parade.jpg", "tone": "colour", "size": [1300, 1500], "cx": 0.35}
 },
 "scenes": [
  {
   "style": "scroll",
   "start": 0,
   "end": 2.8,
   "photo": "desk",
   "print": "parade",
   "title": "Heroes",
   "open": 0.15,
   "over": 1.0,
   "words": [{"text": "NEW YORK, 1969", "t": 1.4, "tone": "red"}]
  }
 ]
}
```

</details>

## `stickers`

Stickers leaving their sheet and landing. **The moment for it:** The last scene, or four objects that sum the story up.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `stickers`: Stickers leaving their sheet and landing.
- The moment for it: The last scene, or four objects that sum the story up. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four simple cut-outs with clear outlines. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Sad endings.
- Must have: `photo`, `items`. It also reads: `colour` (normally "#f2efe6"), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.2 s. The tested scene holds 4 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "moon.jpg": {
   "title": "AS11-44-6667 - Full Moon Photographed From Apollo 11 Spacecraft",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:AS11-44-6667_-_Full_Moon_Photographed_From_Apollo_11_Spacecraft.jpg"
  },
  "liftoff.jpg": {
   "title": "Launch of the Saturn V with Apollo 11",
   "author": "NASA, uploaded by Cygni_18",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Launch_of_the_Saturn_V_with_Apollo_11_(48300001196).jpg"
  },
  "eagle.jpg": {
   "title": "Eagle In Lunar Orbit - GPN-2000-001210",
   "author": "NASA Michael Collins",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eagle_In_Lunar_Orbit_-_GPN-2000-001210.jpg"
  },
  "aldrin.jpg": {
   "title": "Aldrin Apollo 11",
   "author": "Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Aldrin_Apollo_11.jpg"
  }
 },
 "pictures": {
  "desk": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1300, 2200]},
  "s_moon": {
   "make": "cutout",
   "file": "moon.jpg",
   "cut": "moon.png",
   "width": 560,
   "border": 20,
   "tone": "colour",
   "whole": true
  },
  "s_rocket": {
   "make": "cutout",
   "file": "liftoff.jpg",
   "cut": "liftoff.png",
   "width": 300,
   "border": 20,
   "tone": "colour",
   "whole": true
  },
  "s_eagle": {
   "make": "cutout",
   "file": "eagle.jpg",
   "cut": "eagle.png",
   "width": 640,
   "border": 20,
   "tone": "colour",
   "whole": true
  },
  "s_aldrin": {
   "make": "cutout",
   "file": "aldrin.jpg",
   "cut": "aldrin.png",
   "width": 520,
   "border": 20,
   "tone": "colour",
   "whole": true
  }
 },
 "scenes": [
  {
   "style": "stickers",
   "start": 0,
   "end": 3.2,
   "photo": "desk",
   "items": [
    {"photo": "s_moon", "t": 0.35},
    {"photo": "s_rocket", "t": 0.7, "w": 250, "y": 560},
    {"photo": "s_eagle", "t": 1.05, "w": 500},
    {"photo": "s_aldrin", "t": 1.4, "w": 330}
   ],
   "words": [{"text": "30 PAPER STYLES", "t": 2.0, "tone": "amber"}]
  }
 ]
}
```

</details>

## `quill`

Paper strips rolling into coils around the subject. **The moment for it:** One subject deserves celebration.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `quill`: Paper strips rolling into coils around the subject.
- The moment for it: One subject deserves celebration. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One cut-out with a simple outline and card in a calm colour. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Serious news; several subjects.
- Must have: `card`, `print`. It also reads: `colours`, `x` (normally 540), `y` (normally 780), `width` (normally 620), `over` (normally 1.5).
- Length: about 3.0 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "moon.jpg": {
   "title": "AS11-44-6667 - Full Moon Photographed From Apollo 11 Spacecraft",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:AS11-44-6667_-_Full_Moon_Photographed_From_Apollo_11_Spacecraft.jpg"
  }
 },
 "pictures": {
  "cream": {"make": "card", "colour": [243, 233, 210], "seed": 5},
  "q_moon": {
   "make": "cutout",
   "file": "moon.jpg",
   "cut": "moon.png",
   "width": 800,
   "border": 0,
   "tone": "colour",
   "whole": true
  }
 },
 "scenes": [
  {
   "style": "quill",
   "start": 0,
   "end": 3.0,
   "card": "cream",
   "print": "q_moon",
   "width": 600,
   "words": [{"text": "THE MOON", "t": 1.5, "tone": "red"}]
  }
 ]
}
```

</details>

## `kirigami`

One cut sheet whose blocks stand up as it opens. **The moment for it:** A city, a building or something growing.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `kirigami`: One cut sheet whose blocks stand up as it opens.
- The moment for it: A city, a building or something growing. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A tall photograph for the front and a second one that shows through behind. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Close-up faces; the cuts break them.
- Must have: `print`. It also reads: `colour` (normally "#c9513f"), `blocks`, `second`, `over` (normally 1.1).
- Length: about 3.0 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "launch.jpg": {
   "title": "Apollo 11 Launch - GPN-2000-000628",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Launch_-_GPN-2000-000628.jpg"
  },
  "parade.jpg": {
   "title": "Apollo 11 ticker tape parade 2",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_ticker_tape_parade_2.jpg"
  }
 },
 "pictures": {
  "launch": {"make": "photo", "file": "launch.jpg", "tone": "colour", "size": [1200, 1600], "cy": 0.35},
  "k_parade": {"make": "photo", "file": "parade.jpg", "tone": "colour", "size": [900, 900], "cx": 0.35}
 },
 "scenes": [
  {
   "style": "kirigami",
   "start": 0,
   "end": 3.0,
   "print": "launch",
   "second": "k_parade",
   "words": [{"text": "A CITY CHEERS", "t": 1.4}]
  }
 ]
}
```

</details>

## `marble`

Colours swirling on water behind a lifted print. **The moment for it:** A dream, a change or a title with no figures.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `marble`: Colours swirling on water behind a lifted print.
- The moment for it: A dream, a change or a title with no figures. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One photograph of a round or simple shape and a short phrase. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Facts and numbers.
- Must have: `print`. It also reads: `colours`, `lift`.
- Length: about 2.9 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "earthrise.jpg": {
   "title": "NASA-Apollo8-Dec24-Earthrise",
   "author": "NASA/Bill Anders",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:NASA-Apollo8-Dec24-Earthrise.jpg"
  }
 },
 "pictures": {"earth": {"make": "photo", "file": "earthrise.jpg", "tone": "colour", "size": [1200, 1440], "cx": 0.75}},
 "scenes": [
  {
   "style": "marble",
   "start": 0,
   "end": 2.9,
   "print": "earth",
   "lift": 0.6,
   "words": [{"text": "HOME, IN COLOUR", "t": 1.4, "tone": "amber"}]
  }
 ]
}
```

</details>

## `weave`

Two photographs woven from strips. **The moment for it:** Two sides of one story should share the frame.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `weave`: Two photographs woven from strips.
- The moment for it: Two sides of one story should share the frame. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two photographs with the subject in the same place in both. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small detail; two pictures of the same colour.
- Must have: `print`, `second`. It also reads: `colour` (normally "#2c3f4f"), `columns` (normally 6), `rows` (normally 8), `y` (normally 850), `over` (normally 1.5).
- Length: about 3.0 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "liftoff.jpg": {
   "title": "Launch of the Saturn V with Apollo 11",
   "author": "NASA, uploaded by Cygni_18",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Launch_of_the_Saturn_V_with_Apollo_11_(48300001196).jpg"
  },
  "splash.jpg": {
   "title": "Splashdown 3",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Splashdown_3.jpg"
  }
 },
 "pictures": {
  "w_up": {"make": "photo", "file": "liftoff.jpg", "tone": "colour", "size": [900, 1200], "cy": 0.25},
  "w_down": {"make": "photo", "file": "splash.jpg", "tone": "colour", "size": [900, 1200]}
 },
 "scenes": [
  {
   "style": "weave",
   "start": 0,
   "end": 3.0,
   "print": "w_up",
   "second": "w_down",
   "words": [{"text": "OUT AND BACK", "t": 1.8}]
  }
 ]
}
```

</details>

## `bunting`

Cut-paper banners swinging on a string. **The moment for it:** A welcome, a festival or up to six people or pictures.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `bunting`: Cut-paper banners swinging on a string.
- The moment for it: A welcome, a festival or up to six people or pictures. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Up to six portraits or square pictures. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Tension or loss.
- Must have: `card`, `items`. It also reads: `photo`, `colours`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.0 s. The tested scene holds 6 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "crew.jpg": {
   "title": "Apollo 11 Crew",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Crew.jpg"
  },
  "moon.jpg": {
   "title": "AS11-44-6667 - Full Moon Photographed From Apollo 11 Spacecraft",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:AS11-44-6667_-_Full_Moon_Photographed_From_Apollo_11_Spacecraft.jpg"
  },
  "flag.jpg": {
   "title": "Buzz salutes the U.S. Flag",
   "author": "NASA / Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Buzz_salutes_the_U.S._Flag.jpg"
  },
  "eagle.jpg": {
   "title": "Eagle In Lunar Orbit - GPN-2000-001210",
   "author": "NASA Michael Collins",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Eagle_In_Lunar_Orbit_-_GPN-2000-001210.jpg"
  },
  "splash.jpg": {
   "title": "Splashdown 3",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Splashdown_3.jpg"
  },
  "parade.jpg": {
   "title": "Apollo 11 ticker tape parade 2",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_ticker_tape_parade_2.jpg"
  }
 },
 "pictures": {
  "sky": {"make": "card", "colour": [88, 176, 208], "seed": 1},
  "crew": {"make": "photo", "file": "crew.jpg", "tone": "colour", "size": [1200, 1400], "cx": 0.47},
  "moon": {"make": "photo", "file": "moon.jpg", "tone": "colour", "size": [1300, 1300]},
  "flag": {"make": "photo", "file": "flag.jpg", "tone": "colour", "size": [1100, 1300], "cx": 0.55},
  "eagle": {"make": "photo", "file": "eagle.jpg", "tone": "colour", "size": [1300, 1000], "cy": 0.6},
  "splash": {"make": "photo", "file": "splash.jpg", "tone": "colour", "size": [1131, 1131]},
  "parade": {"make": "photo", "file": "parade.jpg", "tone": "colour", "size": [1300, 1500], "cx": 0.35}
 },
 "scenes": [
  {
   "style": "bunting",
   "start": 0,
   "end": 3.0,
   "card": "sky",
   "items": [
    {"photo": "crew", "t": 0.05},
    {"photo": "moon", "t": 0.19},
    {"photo": "flag", "t": 0.33},
    {"photo": "eagle", "t": 0.47},
    {"photo": "splash", "t": 0.61},
    {"photo": "parade", "t": 0.75}
   ],
   "words": [{"text": "WELCOME HOME", "t": 1.4, "tone": "red"}]
  }
 ]
}
```

</details>

## `cutaway`

Coloured sheets cut away until the photo shows. **The moment for it:** You go deeper until the real thing shows.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `cutaway`: Coloured sheets cut away until the photo shows.
- The moment for it: You go deeper until the real thing shows. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One photograph with its subject near the middle and the point to centre it on. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Scenes under two seconds.
- Must have: `print`. It also reads: `photoX` (normally 540), `photoY` (normally 930), `zoom` (normally 1), `colours`, `over` (normally 1.6), `y` (normally 860).
- Length: about 3.0 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "aldrin.jpg": {
   "title": "Aldrin Apollo 11",
   "author": "Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Aldrin_Apollo_11.jpg"
  }
 },
 "pictures": {
  "aldrin": {"make": "photo", "file": "aldrin.jpg", "tone": "colour", "size": [1200, 1600], "cx": 0.6, "cy": 0.1}
 },
 "scenes": [
  {
   "style": "cutaway",
   "start": 0,
   "end": 3.0,
   "print": "aldrin",
   "over": 1.6,
   "words": [{"text": "LOOK CLOSER", "t": 1.8, "tone": "amber"}],
   "photoY": 1240
  }
 ]
}
```

</details>

## `star`

A folded paper star that opens around a picture. **The moment for it:** One picture is the centre of the whole story.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `star`: A folded paper star that opens around a picture.
- The moment for it: One picture is the centre of the whole story. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The main photograph and a wider one for the background. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Text or several facts.
- Must have: `photo`, `print`. It also reads: `y` (normally 860), `over` (normally 1.3), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.0 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "launch.jpg": {
   "title": "Apollo 11 Launch - GPN-2000-000628",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Launch_-_GPN-2000-000628.jpg"
  },
  "crew.jpg": {
   "title": "Apollo 11 Crew",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Crew.jpg"
  }
 },
 "pictures": {
  "launch": {"make": "photo", "file": "launch.jpg", "tone": "colour", "size": [1200, 1600], "cy": 0.35},
  "crew": {"make": "photo", "file": "crew.jpg", "tone": "colour", "size": [1200, 1400], "cx": 0.47}
 },
 "scenes": [
  {
   "style": "star",
   "start": 0,
   "end": 3.0,
   "photo": "launch",
   "print": "crew",
   "words": [{"text": "MISSION COMPLETE", "t": 1.6}]
  }
 ]
}
```

</details>

## `emboss`

A picture pressed into blank paper by a plate. **The moment for it:** A quiet moment: an honour, a memorial, an ending.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `emboss`: A picture pressed into blank paper by a plate.
- The moment for it: A quiet moment: an honour, a memorial, an ending. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A subject with a strong outline, cut out, so the plate can press it. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Busy photographs; fast scenes.
- Must have: `print`. It also reads: `colour` (normally "#e9e3d4"), `y` (normally 860), `width` (normally 900), `press`.
- Length: about 3.0 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 15,
 "credits": {
  "aldrin.jpg": {
   "title": "Aldrin Apollo 11",
   "author": "Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Aldrin_Apollo_11.jpg"
  }
 },
 "pictures": {
  "rocketrelief": {"make": "emboss", "file": "aldrin.jpg", "cut": "aldrin.png", "subject": true, "width": 900, "depth": 1.1}
 },
 "scenes": [
  {
   "style": "emboss",
   "start": 0,
   "end": 3.0,
   "print": "rocketrelief",
   "width": 620,
   "press": 0.5,
   "words": [{"text": "38 PAPER STYLES", "t": 1.7, "tone": "black"}]
  }
 ]
}
```

</details>

## `origami`

A photograph folded into a paper plane that flies off. **The moment for it:** Somebody or something leaves for good.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `origami`: A photograph folded into a paper plane that flies off.
- The moment for it: Somebody or something leaves for good. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A tall photograph whose subject is in the lower or middle part. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Pictures with the subject at the top edge; it folds away first.
- Must have: `photo`, `print`. It also reads: `over` (normally .34), `fly`, `colour` (normally "#f4ecd9"), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.2 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 30,
 "credits": {
  "moon.jpg": {
   "title": "AS11-44-6667 - Full Moon Photographed From Apollo 11 Spacecraft",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:AS11-44-6667_-_Full_Moon_Photographed_From_Apollo_11_Spacecraft.jpg"
  },
  "launch.jpg": {
   "title": "Apollo 11 Launch - GPN-2000-000628",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Launch_-_GPN-2000-000628.jpg"
  }
 },
 "pictures": {
  "moon": {"make": "photo", "file": "moon.jpg", "tone": "colour", "size": [1300, 1300]},
  "launch": {"make": "photo", "file": "launch.jpg", "tone": "colour", "size": [1200, 1600], "cy": 0.35}
 },
 "scenes": [
  {
   "style": "origami",
   "start": 0,
   "end": 3.2,
   "photo": "moon",
   "print": "launch",
   "words": [{"text": "LIFTOFF", "t": 0.5, "tone": "red"}]
  }
 ]
}
```

</details>

## `dolls`

A chain of paper people, some cut away. **The moment for it:** How many people there were and how many were left.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `dolls`: A chain of paper people, some cut away.
- The moment for it: How many people there were and how many were left. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The two counts from a source, fitted to rows and columns. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Crowds above about forty; joking about deaths.
- Must have: `photo`. It also reads: `rows` (normally 4), `across` (normally 5), `lost` (normally 0), `gone`, `colours`, `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.2 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 30,
 "credits": {
  "parade.jpg": {
   "title": "Apollo 11 ticker tape parade 2",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_ticker_tape_parade_2.jpg"
  }
 },
 "pictures": {"parade": {"make": "photo", "file": "parade.jpg", "tone": "colour", "size": [1300, 1500], "cx": 0.35}},
 "scenes": [
  {
   "style": "dolls",
   "start": 0,
   "end": 3.2,
   "photo": "parade",
   "rows": 4,
   "across": 6,
   "lost": 12,
   "gone": 1.6,
   "words": [{"text": "24 FLEW TO THE MOON", "t": 0.4, "out": 1.6}, {"text": "12 WALKED ON IT", "t": 1.6, "tone": "red"}]
  }
 ]
}
```

</details>

## `lantern`

Photographs turning on a lit paper lantern. **The moment for it:** A few days or a festival night.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `lantern`: Photographs turning on a lit paper lantern.
- The moment for it: A few days or a festival night. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five photographs that work at the same height. Open each source yourself. Do not fill a gap with a guess.
- Avoid: One photograph; pictures with text.
- Must have: `photo`, `items`. It also reads: `speed` (normally .62), `card`, `photoX` (normally 540), `photoY` (normally 960), `dim`, `panX` (normally 40), `panY` (normally 0).
- Length: about 3.0 s. The tested scene holds 5 `items`; stay near that.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 30,
 "credits": {
  "moon.jpg": {
   "title": "AS11-44-6667 - Full Moon Photographed From Apollo 11 Spacecraft",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:AS11-44-6667_-_Full_Moon_Photographed_From_Apollo_11_Spacecraft.jpg"
  },
  "crew.jpg": {
   "title": "Apollo 11 Crew",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Apollo_11_Crew.jpg"
  },
  "aldrin.jpg": {
   "title": "Aldrin Apollo 11",
   "author": "Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Aldrin_Apollo_11.jpg"
  },
  "earthrise.jpg": {
   "title": "NASA-Apollo8-Dec24-Earthrise",
   "author": "NASA/Bill Anders",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:NASA-Apollo8-Dec24-Earthrise.jpg"
  },
  "flag.jpg": {
   "title": "Buzz salutes the U.S. Flag",
   "author": "NASA / Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Buzz_salutes_the_U.S._Flag.jpg"
  },
  "splash.jpg": {
   "title": "Splashdown 3",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Splashdown_3.jpg"
  }
 },
 "pictures": {
  "moon": {"make": "photo", "file": "moon.jpg", "tone": "colour", "size": [1300, 1300]},
  "crew": {"make": "photo", "file": "crew.jpg", "tone": "colour", "size": [1200, 1400], "cx": 0.47},
  "aldrin": {"make": "photo", "file": "aldrin.jpg", "tone": "colour", "size": [1200, 1600], "cx": 0.6, "cy": 0.1},
  "earth": {"make": "photo", "file": "earthrise.jpg", "tone": "colour", "size": [1200, 1440], "cx": 0.75},
  "flag": {"make": "photo", "file": "flag.jpg", "tone": "colour", "size": [1100, 1300], "cx": 0.55},
  "splash": {"make": "photo", "file": "splash.jpg", "tone": "colour", "size": [1131, 1131]}
 },
 "scenes": [
  {
   "style": "lantern",
   "start": 0,
   "end": 3.0,
   "photo": "moon",
   "items": [{"photo": "crew"}, {"photo": "aldrin"}, {"photo": "earth"}, {"photo": "flag"}, {"photo": "splash"}],
   "words": [{"text": "ONE LONG WEEK", "t": 0.5}]
  }
 ]
}
```

</details>

## `punch`

Hole-punch dots that settle into the picture. **The moment for it:** A famous face or scene should come together from dots.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `paper`, style `punch`: Hole-punch dots that settle into the picture.
- The moment for it: A famous face or scene should come together from dots. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: One picture that reads from far away. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Small print; fine texture.
- Must have: `card`, `print`. It also reads: `across` (normally 46), `top` (normally 250), `over` (normally 1.5).
- Length: about 3.0 s.
- Every photograph is real and has a line in `credits`.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "step": 30,
 "credits": {
  "aldrin.jpg": {
   "title": "Aldrin Apollo 11",
   "author": "Neil A. Armstrong",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Aldrin_Apollo_11.jpg"
  }
 },
 "pictures": {
  "cream": {"make": "card", "colour": [243, 233, 210], "seed": 5},
  "aldrin": {"make": "photo", "file": "aldrin.jpg", "tone": "colour", "size": [1200, 1600], "cx": 0.6, "cy": 0.1}
 },
 "scenes": [
  {
   "style": "punch",
   "start": 0,
   "end": 3.0,
   "card": "cream",
   "print": "aldrin",
   "words": [{"text": "JULY 1969", "t": 1.7, "tone": "red"}]
  }
 ]
}
```

</details>
