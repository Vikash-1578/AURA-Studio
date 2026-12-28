# Moving maps: 39 prompts

Look `map`. Where it happened, how far, which way. Rules and limits: [mapfilm/README.md](../mapfilm/README.md). How to use a prompt: [README.md](README.md).

This page is written by `python aura.py prompts write`. Change the cards, not the page.

## `flight`

A plane flies and draws its route. **The moment for it:** A plane goes from one city to another.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `flight`: A plane flies and draws its route.
- The moment for it: A plane goes from one city to another. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Both airports as longitude and latitude, the flight's time and the date. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A real flight path unless you have its points; say it is a sketch.
- Must have: `base`, `view`, `path`. It also reads: `by` (normally "plane"), `size` (normally 210), `curve` (normally "great"), `level`, `push` (normally .07), `follow`, `places`, `print`, `printAt`, `printBox`.
- Length: about 2.7 s. The tested scene holds 2 `path`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "atlantic.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "atlantic": {"make": "photo", "file": "atlantic.jpg", "tone": "colour", "bounds": [-75, 28, 5, 62], "gain": 1.25}
 },
 "scenes": [
  {
   "style": "flight",
   "start": 0,
   "end": 2.7,
   "base": "atlantic",
   "view": {"at": [-36, 45], "span": 33.5},
   "follow": 1,
   "curve": "great",
   "dim": 0.05,
   "path": [
    {"at": [-73.6, 40.74], "t": 0.2, "name": "NEW YORK", "side": "down"},
    {"at": [2.35, 48.86], "t": 2.3, "name": "PARIS", "side": "down"}
   ],
   "words": [
    {"text": "LINDBERGH, 1927", "t": 0.3},
    {"text": "33 HOURS 30 MINUTES", "t": 1.1, "y": 1710, "size": 90, "tone": "gold"}
   ]
  }
 ]
}
```

</details>

## `walk`

A person walks the route and leaves footprints. **The moment for it:** A march, a pilgrimage or an escape on foot.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `walk`: A person walks the route and leaves footprints.
- The moment for it: A march, a pilgrimage or an escape on foot. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The main stops with their order and one photograph of the walk. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Oceans; routes of only two points.
- Must have: `base`, `view`, `path`. It also reads: `by` (normally "walk"), `size` (normally 250), `curve`, `level`, `push` (normally .07), `follow`, `places`, `print`, `printAt`, `printBox`.
- Length: about 2.7 s. The tested scene holds 6 `path`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "gandhi.jpg": {
   "title": "Marche sel",
   "author": "Yann (talk)",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Marche_sel.jpg"
  },
  "gujarat.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  }
 },
 "pictures": {
  "gandhi": {"make": "photo", "file": "gandhi.jpg", "tone": "colour", "width": 1100},
  "gujarat": {"make": "photo", "file": "gujarat.jpg", "tone": "colour", "bounds": [70.2, 19.2, 75.4, 24.6]}
 },
 "scenes": [
  {
   "style": "walk",
   "start": 0,
   "end": 2.7,
   "base": "gujarat",
   "view": {"at": [72.62, 21.75], "span": 4.3},
   "print": "gandhi",
   "printBox": {"x": 285, "y": 520, "w": 450, "h": 330, "r": -3},
   "path": [
    {"at": [72.58, 23.06], "t": 0.1, "name": "SABARMATI"},
    {"at": [72.86, 22.69], "t": 0.8},
    {"at": [72.95, 22.3], "t": 1.2},
    {"at": [72.99, 21.7], "t": 1.7},
    {"at": [72.83, 21.2], "t": 2.05},
    {"at": [72.8, 20.89], "t": 2.4, "name": "DANDI", "side": "right"}
   ],
   "words": [
    {"text": "SALT MARCH, 1930", "t": 0.3},
    {"text": "24 DAYS ON FOOT", "t": 1.1, "y": 1710, "size": 90, "tone": "gold"}
   ]
  }
 ]
}
```

</details>

## `ride`

Car, train and ship take over from each other. **The moment for it:** The journey changes from train to car or ship.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `ride`: Car, train and ship take over from each other.
- The moment for it: The journey changes from train to car or ship. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Every stop and what carried them on each leg. Open each source yourself. Do not fill a gap with a guess.
- Avoid: A trip with a single vehicle: use flight or metro.
- Must have: `base`, `view`, `path`. It also reads: `size` (normally 120), `curve`, `level`, `push` (normally .07), `follow`, `places`, `print`, `printAt`, `printBox`.
- Length: about 2.9 s. The tested scene holds 2 `view`, 9 `path`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "europe.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "europe": {"make": "photo", "file": "europe.jpg", "tone": "colour", "bounds": [-25, 33, 45, 72], "gain": 1.25}
 },
 "scenes": [
  {
   "style": "ride",
   "start": 0,
   "end": 2.9,
   "base": "europe",
   "view": [{"t": 0.0, "at": [12, 46.5], "span": 26}, {"t": 2.4, "at": [21, 45], "span": 25}],
   "path": [
    {"at": [2.35, 48.86], "t": 0.1, "name": "PARIS", "by": "train", "side": "up"},
    {"at": [7.75, 48.57], "t": 0.4, "by": "train"},
    {"at": [11.56, 48.14], "t": 0.65, "name": "MUNICH", "by": "train", "side": "down"},
    {"at": [16.37, 48.2], "t": 0.95, "name": "VIENNA", "by": "train", "side": "up"},
    {"at": [19.04, 47.5], "t": 1.15, "by": "train"},
    {"at": [26.1, 44.43], "t": 1.6, "name": "BUCHAREST", "by": "train", "side": "up"},
    {"at": [27.95, 43.2], "t": 1.8, "name": "VARNA", "by": "ship", "side": "right"},
    {"at": [29.3, 42.1], "t": 2.1, "by": "ship"},
    {"at": [29.05, 41.1], "t": 2.45, "name": "CONSTANTINOPLE", "side": "down"}
   ],
   "words": [{"text": "ORIENT EXPRESS, 1883", "t": 0.3, "y": 1640}]
  }
 ]
}
```

</details>

## `meet`

Two routes run towards each other and meet. **The moment for it:** Two armies, teams or tunnels come together.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `meet`: Two routes run towards each other and meet.
- The moment for it: Two armies, teams or tunnels come together. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two routes with their dates and the meeting place. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Routes that never touched.
- Must have: `base`, `view`, `paths`. It also reads: `curve`, `tones`, `by` (normally "arrow"), `level`, `push` (normally .07), `follow`, `path`.
- Length: about 2.5 s. The tested scene holds 2 `paths`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "europe.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "europe": {"make": "photo", "file": "europe.jpg", "tone": "colour", "bounds": [-25, 33, 45, 72], "gain": 1.25}
 },
 "scenes": [
  {
   "style": "meet",
   "start": 0,
   "end": 2.5,
   "base": "europe",
   "view": {"at": [14.7, 52.2], "span": 38},
   "paths": [
    [
     {"at": [-1.2, 49.4], "t": 0.1, "name": "NORMANDY", "side": "up"},
     {"at": [2.35, 48.9], "t": 0.5},
     {"at": [6.8, 50.9], "t": 1.0},
     {"at": [13.0, 51.56], "t": 1.55, "name": "TORGAU"}
    ],
    [
     {"at": [30.5, 50.45], "t": 0.1, "name": "KYIV", "side": "down"},
     {"at": [24, 49.9], "t": 0.6},
     {"at": [18.5, 50.6], "t": 1.05},
     {"at": [13.0, 51.56], "t": 1.55}
    ]
   ],
   "words": [{"text": "25 APRIL 1945", "t": 1.55, "tone": "gold"}]
  }
 ]
}
```

</details>

## `stops`

Every stop opens a real photograph. **The moment for it:** Each place on a trip deserves a photograph.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `stops`: Every stop opens a real photograph.
- The moment for it: Each place on a trip deserves a photograph. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two to four places, one freely licensed photograph for each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than four stops in three seconds.
- Must have: `base`, `view`, `items`. It also reads: `path`, `cardY` (normally 560), `by` (normally "arrow"), `curve` (normally "great"), `level`, `push` (normally .07), `follow`.
- Length: about 3.0 s. The tested scene holds 2 `view`, 3 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  },
  "pyramids.jpg": {
   "title": "Giza-pyramids",
   "author": "Robster1983 at English Wikipedia",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Giza-pyramids.JPG"
  },
  "taj.jpg": {
   "title": "Taj Mahal 2018",
   "author": "Almbauer",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Taj_Mahal_2018.jpg"
  },
  "wall.jpg": {
   "title": "Great Wall of China July 2006",
   "author": "Velatrix",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Great_Wall_of_China_July_2006.JPG"
  }
 },
 "pictures": {
  "world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]},
  "pyramids": {"make": "photo", "file": "pyramids.jpg", "tone": "colour", "width": 1100},
  "taj": {"make": "photo", "file": "taj.jpg", "tone": "colour", "width": 1100},
  "wall": {"make": "photo", "file": "wall.jpg", "tone": "colour", "width": 1100}
 },
 "scenes": [
  {
   "style": "stops",
   "start": 0,
   "end": 3.0,
   "base": "world",
   "view": [{"t": 0.0, "at": [40, 26], "span": 60}, {"t": 2.4, "at": [108, 32], "span": 60}],
   "items": [
    {"at": [31.13, 29.98], "t": 0.15, "name": "GIZA", "photo": "pyramids"},
    {"at": [78.04, 27.17], "t": 1.15, "name": "AGRA", "photo": "taj"},
    {"at": [116.57, 40.43], "t": 2.1, "name": "GREAT WALL", "photo": "wall"}
   ]
  }
 ]
}
```

</details>

## `clock`

The route with hours and distance running. **The moment for it:** A speed record or a race against time.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `clock`: The route with hours and distance running.
- The moment for it: A speed record or a race against time. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Start, end and the time in minutes from a source. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Guessing the duration.
- Must have: `base`, `view`, `path`, `clock`. It also reads: `by` (normally "plane"), `size` (normally 180), `unit`, `curve` (normally "great"), `level`, `push` (normally .07), `follow`, `places`.
- Length: about 2.5 s. The tested scene holds 2 `path`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "atlantic.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "atlantic": {"make": "photo", "file": "atlantic.jpg", "tone": "colour", "bounds": [-75, 28, 5, 62], "gain": 1.25}
 },
 "scenes": [
  {
   "style": "clock",
   "start": 0,
   "end": 2.5,
   "base": "atlantic",
   "view": {"at": [-37, 45.5], "span": 32},
   "follow": 1,
   "clock": [0, 173],
   "path": [
    {"at": [-73.78, 40.64], "t": 0.2, "name": "NEW YORK", "side": "up"},
    {"at": [-0.45, 51.47], "t": 2.1, "name": "LONDON", "side": "up"}
   ],
   "words": [{"text": "CONCORDE RECORD, 1996", "t": 0.2, "y": 440, "size": 88}]
  }
 ]
}
```

</details>

## `globe`

The Earth turns and stops at a place. **The moment for it:** The story goes to a country the viewer may not place.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `globe`: The Earth turns and stops at a place.
- The moment for it: The story goes to a country the viewer may not place. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The place, its country code and where the turn begins. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Showing a street or building: use dive.
- Must have: `base`, `at`. It also reads: `turn` (normally 110), `path`, `arrive`, `mark`, `markAt`, `places`.
- Length: about 2.7 s. The tested scene holds 1 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "globe",
   "start": 0,
   "end": 2.7,
   "base": "world",
   "at": [79, 22],
   "turn": 150,
   "mark": "IND",
   "markAt": 1.7,
   "arrive": 1.8,
   "places": [{"at": [77.2, 28.6], "t": 1.95, "name": "NEW DELHI"}],
   "words": [{"text": "ONE PLANET. ONE PLACE.", "t": 0.3, "size": 110, "y": 1620}]
  }
 ]
}
```

</details>

## `dive`

From space down to one spot. **The moment for it:** From space down to one exact spot.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `dive`: From space down to one spot.
- The moment for it: From space down to one exact spot. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Four or five square satellite pictures of the same centre, widest first. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Pictures with different centres; the jump shows.
- Must have: `levels`, `at`. It also reads: `hold` (normally .25), `arrive`, `view`, `from` (normally 60), `to`, `base`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.9 s. The tested scene holds 5 `levels`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  },
  "giza0.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  },
  "giza1.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  },
  "giza2.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  },
  "giza3.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  }
 },
 "pictures": {
  "world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]},
  "giza0": {
   "make": "photo",
   "file": "giza0.jpg",
   "tone": "colour",
   "bounds": [24.20733, 23.978, 38.06067, 35.978],
   "gain": 0.84
  },
  "giza1": {
   "make": "photo",
   "file": "giza1.jpg",
   "tone": "colour",
   "bounds": [29.74867, 28.778, 32.51933, 31.178],
   "gain": 0.84
  },
  "giza2": {
   "make": "photo",
   "file": "giza2.jpg",
   "tone": "colour",
   "bounds": [30.85693, 29.738, 31.41107, 30.218],
   "gain": 0.84
  },
  "giza3": {
   "make": "photo",
   "file": "giza3.jpg",
   "tone": "colour",
   "bounds": [31.07628, 29.928, 31.19172, 30.028],
   "gain": 0.84
  }
 },
 "scenes": [
  {
   "style": "dive",
   "start": 0,
   "end": 2.9,
   "levels": ["world", "giza0", "giza1", "giza2", "giza3"],
   "at": [31.134, 29.978],
   "to": 0.045,
   "words": [{"text": "GIZA, EGYPT", "t": 2.3, "tone": "gold"}],
   "from": 70
  }
 ]
}
```

</details>

## `relief`

A flat map whose mountains rise. **The moment for it:** Mountains or a valley explain what happened.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `relief`: A flat map whose mountains rise.
- The moment for it: Mountains or a valley explain what happened. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A satellite picture and its height picture with the same bounds. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Flat land.
- Must have: `base`, `height`. It also reads: `tall` (normally 1.25), `rise`, `turn` (normally 0), `places`.
- Length: about 2.6 s. The tested scene holds 1 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "everest.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  },
  "everest-height.png": {
   "title": "Terrain Tiles",
   "author": "Mapzen, Tilezen and their sources, see the source page",
   "licence": "Open data, attribution required",
   "source": "https://github.com/tilezen/joerd/blob/master/docs/attribution.md"
  }
 },
 "pictures": {
  "everest": {
   "make": "photo",
   "file": "everest.jpg",
   "tone": "colour",
   "bounds": [86.67586, 27.768, 87.17414, 28.208],
   "gain": 0.86
  },
  "everest_h": {"make": "height", "file": "everest-height.png", "low": 2000, "high": 9000}
 },
 "scenes": [
  {
   "style": "relief",
   "start": 0,
   "end": 2.6,
   "base": "everest",
   "height": "everest_h",
   "tall": 1.3,
   "rise": 0.45,
   "places": [{"at": [86.925, 27.988], "t": 1.2, "name": "EVEREST"}],
   "words": [{"text": "THE MAP STANDS UP", "t": 0.4, "size": 110}]
  }
 ]
}
```

</details>

## `orbit`

The camera circles a peak. **The moment for it:** One peak or crater is the subject.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `orbit`: The camera circles a peak.
- The moment for it: One peak or crater is the subject. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The peak's position, its height picture and its height from a source. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Places without real relief.
- Must have: `base`, `height`, `at`. It also reads: `turn` (normally 200), `sweep` (normally 80), `away` (normally 11.5), `tall` (normally 1.15), `above` (normally 1.6), `places`.
- Length: about 2.6 s. The tested scene holds 1 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "everest.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  },
  "everest-height.png": {
   "title": "Terrain Tiles",
   "author": "Mapzen, Tilezen and their sources, see the source page",
   "licence": "Open data, attribution required",
   "source": "https://github.com/tilezen/joerd/blob/master/docs/attribution.md"
  }
 },
 "pictures": {
  "everest": {
   "make": "photo",
   "file": "everest.jpg",
   "tone": "colour",
   "bounds": [86.67586, 27.768, 87.17414, 28.208],
   "gain": 0.86
  },
  "everest_h": {"make": "height", "file": "everest-height.png", "low": 2000, "high": 9000}
 },
 "scenes": [
  {
   "style": "orbit",
   "start": 0,
   "end": 2.6,
   "base": "everest",
   "height": "everest_h",
   "at": [86.925, 27.988],
   "places": [{"at": [86.925, 27.988], "t": 0.3, "name": "8,849 M"}],
   "words": [{"text": "MOUNT EVEREST", "t": 0.4, "tone": "gold"}]
  }
 ]
}
```

</details>

## `section`

The ground is cut open to show its height. **The moment for it:** Heights or depths have to be compared inside the ground.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `section`: The ground is cut open to show its height.
- The moment for it: Heights or depths have to be compared inside the ground. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The height picture and two or three levels in metres with sources. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Levels that sit too close to read.
- Must have: `base`, `height`, `at`. It also reads: `arrive`, `tall` (normally 1.3), `levels`.
- Length: about 2.7 s. The tested scene holds 2 `levels`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "everest.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  },
  "everest-height.png": {
   "title": "Terrain Tiles",
   "author": "Mapzen, Tilezen and their sources, see the source page",
   "licence": "Open data, attribution required",
   "source": "https://github.com/tilezen/joerd/blob/master/docs/attribution.md"
  }
 },
 "pictures": {
  "everest": {
   "make": "photo",
   "file": "everest.jpg",
   "tone": "colour",
   "bounds": [86.67586, 27.768, 87.17414, 28.208],
   "gain": 0.86
  },
  "everest_h": {"make": "height", "file": "everest-height.png", "low": 2000, "high": 9000}
 },
 "scenes": [
  {
   "style": "section",
   "start": 0,
   "end": 2.7,
   "base": "everest",
   "height": "everest_h",
   "at": [86.925, 27.988],
   "levels": [
    {"h": 8849, "t": 1.5, "text": "SUMMIT 8,849 M", "tone": "gold"},
    {"h": 5364, "t": 1.9, "text": "BASE CAMP 5,364 M", "tone": "white"}
   ]
  }
 ]
}
```

</details>

## `antique`

An old sea chart with a sailing ship. **The moment for it:** A voyage from the age of sail.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `antique`: An old sea chart with a sailing ship.
- The moment for it: A voyage from the age of sail. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The route points and a satellite picture toned as a chart. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Presenting it as a real old map.
- Must have: `base`, `view`. It also reads: `lines` (normally 10), `roseX` (normally 830), `roseY` (normally 420), `size` (normally 190), `path`, `places`, `curve`, `level`, `push` (normally .07), `follow`.
- Length: about 2.6 s. The tested scene holds 4 `path`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "w_chart": {"make": "photo", "file": "world-day.jpg", "tone": "chart", "contrast": 1.5, "bounds": [-180, -90, 180, 90]}
 },
 "scenes": [
  {
   "style": "antique",
   "start": 0,
   "end": 2.6,
   "base": "w_chart",
   "view": {"at": [-39, 28], "span": 118},
   "roseY": 430,
   "lines": 10,
   "path": [
    {"at": [-6.9, 37.2], "t": 0.1, "name": "PALOS", "side": "up"},
    {"at": [-17.1, 28.1], "t": 0.8, "name": "CANARY ISLANDS", "side": "down"},
    {"at": [-45, 27.5], "t": 1.5},
    {"at": [-74.5, 24.0], "t": 2.3, "name": "SAN SALVADOR", "side": "down"}
   ],
   "words": [{"text": "COLUMBUS, 1492", "t": 0.3}]
  }
 ]
}
```

</details>

## `treasure`

A burnt treasure map with a cross. **The moment for it:** A wreck, a hoard or a lost place.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `treasure`: A burnt treasure map with a cross.
- The moment for it: A wreck, a hoard or a lost place. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Where the record puts it, and a wooden or stone ground picture. Open each source yourself. Do not fill a gap with a guess.
- Avoid: An exact cross when only an area is known.
- Must have: `base`, `view`, `path`, `ground`. It also reads: `roseX` (normally 300), `roseY` (normally 1420), `curve`, `level`, `push` (normally .07), `follow`.
- Length: about 2.5 s. The tested scene holds 4 `path`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "planks": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1080, 1920]},
  "w_chart": {"make": "photo", "file": "world-day.jpg", "tone": "chart", "contrast": 1.5, "bounds": [-180, -90, 180, 90]}
 },
 "scenes": [
  {
   "style": "treasure",
   "start": 0,
   "end": 2.5,
   "base": "w_chart",
   "ground": "planks",
   "view": {"at": [-77.7, 9.9], "span": 18.5},
   "path": [
    {"at": [-79.65, 9.6], "t": 0.1, "name": "PORTOBELO", "side": "up"},
    {"at": [-78.6, 10.7], "t": 0.7},
    {"at": [-77, 10.9], "t": 1.2},
    {"at": [-75.9, 10.2], "t": 1.7, "name": "SAN JOSE, 1708", "side": "down", "dy": 70}
   ],
   "words": [{"text": "SUNK WITH ITS GOLD", "t": 1.0, "y": 1640, "size": 110}]
  }
 ]
}
```

</details>

## `thennow`

An old map wiped away by the present. **The moment for it:** Old names became new names.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `thennow`: An old map wiped away by the present.
- The moment for it: Old names became new names. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two or three cities with both names, and the same area as an old chart. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Names whose change is still disputed, without saying so.
- Must have: `base`, `old`, `view`, `items`. It also reads: `wipe`, `over` (normally 1), `lines` (normally 5), `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.6 s. The tested scene holds 3 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "europe.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "europe": {"make": "photo", "file": "europe.jpg", "tone": "colour", "bounds": [-25, 33, 45, 72], "gain": 1.25},
  "e_chart": {"make": "photo", "file": "europe.jpg", "tone": "chart", "contrast": 1.4, "bounds": [-25, 33, 45, 72]}
 },
 "scenes": [
  {
   "style": "thennow",
   "start": 0,
   "end": 2.6,
   "base": "europe",
   "old": "e_chart",
   "wipe": 0.8,
   "view": {"at": [30.2, 39.6], "span": 14.5},
   "items": [
    {"at": [28.98, 41.01], "old": "CONSTANTINOPLE", "name": "ISTANBUL"},
    {"at": [32.85, 39.93], "old": "ANGORA", "name": "ANKARA"},
    {"at": [27.14, 38.42], "old": "SMYRNA", "name": "IZMIR", "side": "right"}
   ],
   "words": [{"text": "SAME CITIES, NEW NAMES", "t": 0.3, "size": 100}]
  }
 ]
}
```

</details>

## `warroom`

Blocks and arrows pushed over a table. **The moment for it:** A battle plan or a landing.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `warroom`: Blocks and arrows pushed over a table.
- The moment for it: A battle plan or a landing. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two or three moves with sides, direction and date. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Troop numbers without a source.
- Must have: `base`, `view`, `ground`, `moves`. It also reads: `lines` (normally 2), `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.6 s. The tested scene holds 2 `places`, 3 `moves`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "planks.jpg": {
   "title": "Weatherworn planks on top of wooden table",
   "author": "W.carter",
   "licence": "CC0",
   "source": "https://commons.wikimedia.org/wiki/File:Weatherworn_planks_on_top_of_wooden_table.jpg"
  },
  "europe.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "planks": {"make": "photo", "file": "planks.jpg", "tone": "colour", "size": [1080, 1920]},
  "europe": {"make": "photo", "file": "europe.jpg", "tone": "colour", "bounds": [-25, 33, 45, 72], "gain": 1.25}
 },
 "scenes": [
  {
   "style": "warroom",
   "start": 0,
   "end": 2.6,
   "base": "europe",
   "ground": "planks",
   "view": {"at": [-0.6, 50.1], "span": 6.2},
   "places": [
    {"at": [-1.4, 50.9], "name": "SOUTHAMPTON", "side": "up"},
    {"at": [-0.37, 49.18], "name": "CAEN", "side": "down"}
   ],
   "moves": [
    {"from": [-2.0, 50.6], "to": [-1.25, 49.45], "t": 0.4, "tone": "ice", "bend": -30},
    {"from": [-0.6, 50.75], "to": [-0.75, 49.4], "t": 0.7, "tone": "ice", "bend": 20},
    {"from": [0.5, 50.7], "to": [-0.2, 49.4], "t": 1.0, "tone": "ice", "bend": 50}
   ],
   "words": [{"text": "6 JUNE 1944", "t": 0.5, "tone": "red"}]
  }
 ]
}
```

</details>

## `newsmap`

A map printed in a newspaper. **The moment for it:** A news event of the past needs a place and an arrow.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `newsmap`: A map printed in a newspaper.
- The moment for it: A news event of the past needs a place and an arrow. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: A headline of three or four words, a deck line and the towns. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Copying a real paper's name or layout.
- Must have: `base`, `view`, `title`. It also reads: `deck`, `moves`, `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.5 s. The tested scene holds 4 `places`, 3 `moves`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "europe.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "e_grey": {
   "make": "photo",
   "file": "europe.jpg",
   "tone": "mono",
   "contrast": 1.0,
   "gain": 1.9,
   "bounds": [-25, 33, 45, 72]
  }
 },
 "scenes": [
  {
   "style": "newsmap",
   "start": 0,
   "end": 2.5,
   "base": "e_grey",
   "title": "BERLIN CUT OFF",
   "deck": "Only the sky is left open, 1948",
   "view": {"at": [11.6, 51.7], "span": 7.4},
   "places": [
    {"at": [13.4, 52.52], "name": "BERLIN", "side": "right"},
    {"at": [10, 53.55], "name": "HAMBURG", "side": "up"},
    {"at": [9.73, 52.37], "name": "HANOVER", "side": "left", "size": 40},
    {"at": [8.68, 50.11], "name": "FRANKFURT", "side": "down"}
   ],
   "moves": [
    {"from": [10, 53.55], "to": [13.1, 52.65], "t": 0.7},
    {"from": [9.73, 52.37], "to": [12.95, 52.48], "t": 1.0},
    {"from": [8.68, 50.11], "to": [13.1, 52.3], "t": 1.3}
   ]
  }
 ]
}
```

</details>

## `radar`

A radar sweep that lights up what it passes. **The moment for it:** Ships or planes were followed and then lost.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `radar`: A radar sweep that lights up what it passes.
- The moment for it: Ships or planes were followed and then lost. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The centre, each contact's position and when it vanished. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calling it a real recording.
- Must have: `base`, `view`, `at`, `items`. It also reads: `every` (normally 1.7), `name`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.8 s. The tested scene holds 5 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "gulf.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"gulf": {"make": "photo", "file": "gulf.jpg", "tone": "colour", "bounds": [-100, 14, -70, 42], "gain": 1.2}},
 "scenes": [
  {
   "style": "radar",
   "start": 0,
   "end": 2.8,
   "base": "gulf",
   "view": {"at": [-79.4, 26.6], "span": 14},
   "at": [-80.1, 26.1],
   "name": "FORT LAUDERDALE",
   "every": 1.3,
   "items": [
    {"at": [-78.6, 26.6], "out": 1.6},
    {"at": [-78.0, 27.0], "out": 1.7},
    {"at": [-78.3, 27.4], "out": 1.8},
    {"at": [-77.8, 26.4], "out": 1.9},
    {"at": [-77.6, 27.5], "out": 2.0}
   ],
   "words": [
    {"text": "FLIGHT 19. FIVE PLANES.", "t": 0.3, "size": 100},
    {"text": "NEVER FOUND", "t": 1.7, "y": 1710, "tone": "red", "size": 100}
   ]
  }
 ]
}
```

</details>

## `radius`

A circle spreading over real distance. **The moment for it:** How far something could reach.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `radius`: A circle spreading over real distance.
- The moment for it: How far something could reach. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The centre and the true distance in kilometres. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Blast or range figures without a source.
- Must have: `base`, `view`, `at`, `km`. It also reads: `from`, `over` (normally 1.2), `tone` (normally "red"), `bearing` (normally 0), `places`, `name`, `side` (normally "down"), `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.6 s. The tested scene holds 4 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "radius",
   "start": 0,
   "end": 2.6,
   "base": "world",
   "view": {"at": [-83, 29], "span": 62},
   "at": [-83.2, 22.7],
   "km": 2000,
   "name": "CUBA",
   "bearing": 318,
   "over": 1.3,
   "places": [
    {"at": [-80.2, 25.8], "name": "MIAMI"},
    {"at": [-95.4, 29.8], "name": "HOUSTON", "side": "left"},
    {"at": [-77.04, 38.9], "name": "WASHINGTON"},
    {"at": [-87.6, 41.9], "name": "CHICAGO", "side": "up"}
   ],
   "words": [{"text": "MISSILE RANGE, 1962", "t": 0.4}]
  }
 ]
}
```

</details>

## `grid`

A search, square by square. **The moment for it:** A long search over a known area.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `grid`: A search, square by square.
- The moment for it: A long search over a known area. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The area as west, south, east, north, the grid size and where it was found. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Claiming the squares are the real search pattern.
- Must have: `base`, `view`, `at`, `area`, `cells`. It also reads: `found`, `name`, `side` (normally "right"), `level`, `push` (normally .07), `follow`, `path`, `curve`, `print`, `printAt`, `printBox`.
- Length: about 2.8 s.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "atlantic.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "atlantic": {"make": "photo", "file": "atlantic.jpg", "tone": "colour", "bounds": [-75, 28, 5, 62], "gain": 1.25}
 },
 "scenes": [
  {
   "style": "grid",
   "start": 0,
   "end": 2.8,
   "base": "atlantic",
   "view": {"at": [-49.9, 41.9], "span": 5.2},
   "area": [-51.2, 40.7, -48.6, 43.1],
   "cells": [5, 6],
   "at": [-49.95, 41.73],
   "name": "TITANIC",
   "side": "down",
   "found": 1.9,
   "words": [
    {"text": "73 YEARS ON THE SEA FLOOR", "t": 0.3, "size": 92},
    {"text": "FOUND, 1 SEPTEMBER 1985", "t": 2.0, "y": 1710, "tone": "gold", "size": 80}
   ]
  }
 ]
}
```

</details>

## `lens`

A magnifier showing sharper pictures. **The moment for it:** One building or field hides in a wide view.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `lens`: A magnifier showing sharper pictures.
- The moment for it: One building or field hides in a wide view. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three square pictures of the same point, each sharper. Open each source yourself. Do not fill a gap with a guess.
- Avoid: One picture enlarged; it turns to blur.
- Must have: `base`, `view`, `at`. It also reads: `arrive`, `zoom` (normally 9), `size` (normally 360), `levels`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.6 s. The tested scene holds 3 `levels`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "giza0.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  },
  "giza1.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  },
  "giza2.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  },
  "giza3.jpg": {
   "title": "Sentinel-2 cloudless 2016",
   "author": "EOX IT Services GmbH (contains modified Copernicus Sentinel data 2016 and 2017)",
   "licence": "CC BY 4.0",
   "source": "https://s2maps.eu"
  }
 },
 "pictures": {
  "giza0": {
   "make": "photo",
   "file": "giza0.jpg",
   "tone": "colour",
   "bounds": [24.20733, 23.978, 38.06067, 35.978],
   "gain": 0.84
  },
  "giza1": {
   "make": "photo",
   "file": "giza1.jpg",
   "tone": "colour",
   "bounds": [29.74867, 28.778, 32.51933, 31.178],
   "gain": 0.84
  },
  "giza2": {
   "make": "photo",
   "file": "giza2.jpg",
   "tone": "colour",
   "bounds": [30.85693, 29.738, 31.41107, 30.218],
   "gain": 0.84
  },
  "giza3": {
   "make": "photo",
   "file": "giza3.jpg",
   "tone": "colour",
   "bounds": [31.07628, 29.928, 31.19172, 30.028],
   "gain": 0.84
  }
 },
 "scenes": [
  {
   "style": "lens",
   "start": 0,
   "end": 2.6,
   "base": "giza0",
   "view": {"at": [31.134, 29.978], "span": 10.5},
   "levels": ["giza1", "giza2", "giza3"],
   "at": [31.1325, 29.977],
   "zoom": 130,
   "push": 0.03,
   "words": [{"text": "LOOK CLOSER", "t": 0.4}]
  }
 ]
}
```

</details>

## `threads`

Pins, red thread and photographs. **The moment for it:** Places far apart belong to one story.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `threads`: Pins, red thread and photographs.
- The moment for it: Places far apart belong to one story. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Three to five places with names, and photographs if you have them. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Links no source makes.
- Must have: `base`, `view`, `items`. It also reads: `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.8 s. The tested scene holds 5 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  },
  "caravan.jpg": {
   "title": "Desert caravan LCCN2001705578",
   "author": "Frank and Frances Carpenter Collection",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Desert_caravan_LCCN2001705578.jpg"
  }
 },
 "pictures": {
  "world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]},
  "caravan": {"make": "photo", "file": "caravan.jpg", "tone": "colour", "width": 1100}
 },
 "scenes": [
  {
   "style": "threads",
   "start": 0,
   "end": 2.8,
   "base": "world",
   "view": {"at": [69, 33], "span": 126},
   "items": [
    {"at": [108.9, 34.3], "t": 0.15, "name": "XI'AN"},
    {"at": [94.7, 40.1], "t": 0.55, "name": "DUNHUANG", "photo": "caravan", "x": 800, "y": 480},
    {"at": [67, 39.65], "t": 1.0, "name": "SAMARKAND"},
    {"at": [44.4, 33.3], "t": 1.45, "name": "BAGHDAD"},
    {"at": [29, 41], "t": 1.9, "name": "CONSTANTINOPLE"}
   ],
   "words": [{"text": "THE SILK ROAD", "t": 0.4}]
  }
 ]
}
```

</details>

## `borders`

One country breaking into many. **The moment for it:** One country broke into several.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `borders`: One country breaking into many.
- The moment for it: One country broke into several. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The country codes of all parts, the date and five names to label. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Borders in dispute, without saying whose line it is.
- Must have: `base`, `view`, `union`. It also reads: `split`, `tone` (normally "red"), `before`, `beforeAt`, `items`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.6 s. The tested scene holds 15 `union`, 5 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "borders",
   "start": 0,
   "end": 2.6,
   "base": "world",
   "view": {"at": [52, 51], "span": 66},
   "union": ["RUS", "UKR", "BLR", "KAZ", "UZB", "TKM", "KGZ", "TJK", "GEO", "AZE", "ARM", "MDA", "LTU", "LVA", "EST"],
   "split": 1.0,
   "before": "SOVIET UNION",
   "beforeAt": [56, 57],
   "items": [
    {"id": "RUS", "name": "RUSSIA", "at": [52, 58], "size": 52},
    {"id": "UKR", "name": "UKRAINE"},
    {"id": "KAZ", "name": "KAZAKHSTAN"},
    {"id": "UZB", "name": "UZBEKISTAN", "size": 28},
    {"id": "BLR", "name": "BELARUS", "size": 26}
   ],
   "words": [
    {"text": "1991", "t": 0.2, "out": 1.0, "size": 170},
    {"text": "FIFTEEN COUNTRIES", "t": 1.05, "tone": "red"}
   ]
  }
 ]
}
```

</details>

## `storm`

A storm along its track, with its strength. **The moment for it:** A cyclone or hurricane moved along a track.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `storm`: A storm along its track, with its strength.
- The moment for it: A cyclone or hurricane moved along a track. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Track points with date and category, and the storm's own satellite photograph. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Smoothing over missing days.
- Must have: `base`, `view`, `path`, `print`. It also reads: `size` (normally 1), `curve`, `level`, `push` (normally .07), `follow`, `places`.
- Length: about 2.8 s. The tested scene holds 9 `path`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "katrina.jpg": {
   "title": "Katrina 2005-08-28 1700Z",
   "author": "NASA",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:Katrina_2005-08-28_1700Z.jpg"
  },
  "gulf.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "storm": {"make": "photo", "file": "katrina.jpg", "tone": "colour", "crop": [0.13, 0.155, 1, 0.81], "width": 1100},
  "gulf": {"make": "photo", "file": "gulf.jpg", "tone": "colour", "bounds": [-100, 14, -70, 42], "gain": 1.2}
 },
 "scenes": [
  {
   "style": "storm",
   "start": 0,
   "end": 2.8,
   "base": "gulf",
   "print": "storm",
   "view": {"at": [-84.4, 27.2], "span": 24.5},
   "path": [
    {"at": [-75.1, 23.1], "t": 0.1, "cat": 0},
    {"at": [-76.9, 25.4], "t": 0.35, "cat": 0},
    {"at": [-79.6, 26.2], "t": 0.65, "cat": 0},
    {"at": [-80.3, 25.9], "t": 0.8, "cat": 1},
    {"at": [-83.3, 24.6], "t": 1.15, "cat": 2},
    {"at": [-85.9, 24.8], "t": 1.45, "cat": 3},
    {"at": [-87.7, 25.7], "t": 1.75, "cat": 5},
    {"at": [-89.0, 26.9], "t": 2.0, "cat": 5},
    {"at": [-89.6, 29.1], "t": 2.35, "cat": 3, "name": "LANDFALL", "side": "left"}
   ],
   "words": [{"text": "KATRINA, AUGUST 2005", "t": 0.3}]
  }
 ]
}
```

</details>

## `nightlights`

Night falls and the cities light up. **The moment for it:** Growth, power cuts or a city at night.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `nightlights`: Night falls and the cities light up.
- The moment for it: Growth, power cuts or a city at night. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Day and night pictures of the same area, and the cities to name. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Saying the lights prove wealth by themselves.
- Must have: `base`, `night`, `view`. It also reads: `dusk`, `over` (normally 1), `mark`, `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.6 s. The tested scene holds 4 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "asia.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  },
  "world-night.jpg": {
   "title": "Black Marble, VIIRS night lights",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "asia": {"make": "photo", "file": "asia.jpg", "tone": "colour", "bounds": [60, 0, 125, 55], "gain": 1.15},
  "wnight": {"make": "photo", "file": "world-night.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}
 },
 "scenes": [
  {
   "style": "nightlights",
   "start": 0,
   "end": 2.6,
   "base": "asia",
   "night": "wnight",
   "mark": "IND",
   "view": {"at": [81.6, 22.4], "span": 44.5},
   "dusk": 0.4,
   "places": [
    {"at": [77.2, 28.6], "t": 1.3, "name": "DELHI"},
    {"at": [72.9, 19.1], "t": 1.5, "name": "MUMBAI", "side": "right"},
    {"at": [88.36, 22.57], "t": 1.7, "name": "KOLKATA", "side": "down"},
    {"at": [77.6, 12.97], "t": 1.9, "name": "BENGALURU", "side": "right"}
   ],
   "words": [{"text": "WHEN NIGHT FALLS", "t": 0.4, "size": 110}]
  }
 ]
}
```

</details>

## `depth`

A fall from the surface to the sea floor. **The moment for it:** A wreck, trench or dive.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `depth`: A fall from the surface to the sea floor.
- The moment for it: A wreck, trench or dive. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The place, the photograph waiting at the bottom and two or three depths in metres. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Depths without a source.
- Must have: `base`, `at`, `print`, `items`. It also reads: `arrive`, `sink` (normally 120).
- Length: about 3.0 s. The tested scene holds 3 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "titanic.jpg": {
   "title": "RMS Titanic 3",
   "author": "Francis Godolphin Osbourne Stuart",
   "licence": "Public domain",
   "source": "https://commons.wikimedia.org/wiki/File:RMS_Titanic_3.jpg"
  },
  "atlantic.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "titanic": {"make": "photo", "file": "titanic.jpg", "tone": "colour", "width": 1100},
  "atlantic": {"make": "photo", "file": "atlantic.jpg", "tone": "colour", "bounds": [-75, 28, 5, 62], "gain": 1.25}
 },
 "scenes": [
  {
   "style": "depth",
   "start": 0,
   "end": 3.0,
   "base": "atlantic",
   "print": "titanic",
   "at": [-49.95, 41.73],
   "items": [
    {"h": 200, "text": "SUNLIGHT FADES  200 M"},
    {"h": 1000, "text": "NO SUNLIGHT  1,000 M"},
    {"h": 3800, "text": "TITANIC  3,800 M"}
   ]
  }
 ]
}
```

</details>

## `spread`

A disease or a fire creeping over land. **The moment for it:** A disease, fire or revolt moved over land.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `spread`: A disease or a fire creeping over land.
- The moment for it: A disease, fire or revolt moved over land. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Each place with its date in order, five to eight of them. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Treating the coloured area between places as exact.
- Must have: `base`, `view`, `items`. It also reads: `speed` (normally 330), `tone` (normally "red"), `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.9 s. The tested scene holds 8 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "europe.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "europe": {"make": "photo", "file": "europe.jpg", "tone": "colour", "bounds": [-25, 33, 45, 72], "gain": 1.25}
 },
 "scenes": [
  {
   "style": "spread",
   "start": 0,
   "end": 2.9,
   "base": "europe",
   "view": {"at": [9.5, 49.5], "span": 33},
   "speed": 420,
   "items": [
    {"at": [15.55, 38.19], "t": 0.1, "name": "MESSINA, 1347"},
    {"at": [8.93, 44.41], "t": 0.55},
    {"at": [5.37, 43.3], "t": 0.65},
    {"at": [2.35, 48.86], "t": 1.05, "name": "PARIS, 1348", "side": "up"},
    {"at": [-0.13, 51.5], "t": 1.45, "name": "LONDON"},
    {"at": [5.32, 60.39], "t": 1.85, "name": "BERGEN, 1349"},
    {"at": [10, 53.55], "t": 2.05},
    {"at": [16.4, 48.2], "t": 1.7}
   ],
   "words": [{"text": "THE BLACK DEATH", "t": 0.4, "y": 1720, "tone": "red"}]
  }
 ]
}
```

</details>

## `fill`

Countries filling with colour, year by year. **The moment for it:** Countries joined or changed year by year.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `fill`: Countries filling with colour, year by year.
- The moment for it: Countries joined or changed year by year. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Groups of country codes with the year each joined. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Showing today's borders as if they were the old ones.
- Must have: `base`, `view`, `items`. It also reads: `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.9 s. The tested scene holds 6 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "europe.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "europe": {"make": "photo", "file": "europe.jpg", "tone": "colour", "bounds": [-25, 33, 45, 72], "gain": 1.25}
 },
 "scenes": [
  {
   "style": "fill",
   "start": 0,
   "end": 2.9,
   "base": "europe",
   "view": {"at": [10, 51.5], "span": 37},
   "items": [
    {"big": "1957", "small": "SIX COUNTRIES", "ids": ["BEL", "FRA", "DEU", "ITA", "LUX", "NLD"], "t": 0.2},
    {"big": "1973", "small": "NINE", "ids": ["DNK", "IRL", "GBR"], "t": 0.57},
    {"big": "1986", "small": "TWELVE", "ids": ["GRC", "ESP", "PRT"], "t": 0.94},
    {"big": "1995", "small": "FIFTEEN", "ids": ["AUT", "FIN", "SWE"], "t": 1.31},
    {
     "big": "2004",
     "small": "TWENTY-FIVE",
     "ids": ["CYP", "CZE", "EST", "HUN", "LVA", "LTU", "MLT", "POL", "SVK", "SVN"],
     "t": 1.68
    },
    {"big": "2013", "small": "TWENTY-EIGHT", "ids": ["BGR", "ROU", "HRV"], "t": 2.05}
   ],
   "words": [{"text": "HOW EUROPE JOINED", "t": 0.4, "size": 110}]
  }
 ]
}
```

</details>

## `dots`

One dot for so many people. **The moment for it:** A population or toll should be felt, not read.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `dots`: One dot for so many people.
- The moment for it: A population or toll should be felt, not read. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The figure, what one dot stands for and the country code. Open each source yourself. Do not fill a gap with a guess.
- Avoid: More than two countries at once.
- Must have: `base`, `view`, `items`. It also reads: `size` (normally 9.5), `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.7 s. The tested scene holds 2 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "dots",
   "start": 0,
   "end": 2.7,
   "base": "world",
   "size": 8,
   "view": {"at": [101, 27], "span": 106},
   "items": [
    {
     "id": "IND",
     "n": 145,
     "t": 0.25,
     "over": 1.0,
     "name": "INDIA",
     "value": 1451,
     "unit": " MILLION",
     "label": [79.5, 1],
     "tone": "gold"
    },
    {
     "id": "CHN",
     "n": 142,
     "t": 0.6,
     "over": 1.1,
     "name": "CHINA",
     "value": 1419,
     "unit": " MILLION",
     "label": [104, 57],
     "tone": "red"
    }
   ],
   "words": [{"text": "1 DOT = 10 MILLION PEOPLE", "t": 0.3, "y": 1740, "size": 88}]
  }
 ]
}
```

</details>

## `swell`

Countries growing and shrinking by a figure. **The moment for it:** A small country is large by some measure.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `swell`: Countries growing and shrinking by a figure.
- The moment for it: A small country is large by some measure. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Two or three countries and the square root of the size ratio for each. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Leaving out what the size stands for.
- Must have: `base`, `view`, `items`. It also reads: `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.7 s. The tested scene holds 2 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "swell",
   "start": 0,
   "end": 2.7,
   "base": "world",
   "view": {"at": [103, 31], "span": 62},
   "items": [
    {"id": "MNG", "k": 0.12, "t": 0.6, "name": "MONGOLIA", "note": "3.5 MILLION", "ty": -70},
    {
     "id": "BGD",
     "k": 2.8,
     "t": 1.0,
     "name": "BANGLADESH",
     "note": "174 MILLION",
     "dx": 30,
     "dy": 70,
     "ty": 190
    }
   ],
   "words": [{"text": "SIZED BY POPULATION", "t": 0.4, "y": 1740, "size": 110}]
  }
 ]
}
```

</details>

## `trade`

Goods flowing along their lines. **The moment for it:** A shorter or longer way for goods.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `trade`: Goods flowing along their lines.
- The moment for it: A shorter or longer way for goods. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Each way as points over the sea, and the true difference in length. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Lines that cross land by mistake.
- Must have: `base`, `view`, `flows`. It also reads: `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.9 s. The tested scene holds 2 `flows`, 2 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "trade",
   "start": 0,
   "end": 2.9,
   "base": "world",
   "view": {"at": [29.5, 8], "span": 166},
   "flows": [
    {
     "path": [
      [4, 51.9],
      [-6, 48.5],
      [-11, 40],
      [-18, 20],
      [-14, 4],
      [4, -18],
      [17, -35.5],
      [28, -35.5],
      [43, -22],
      [56, 2],
      [72.5, 18.9]
     ],
     "t": 0.15,
     "over": 1.7,
     "tone": "red",
     "name": "ROUND AFRICA",
     "label": [3, -24],
     "size": 52
    },
    {
     "path": [
      [4, 51.9],
      [-6, 48.5],
      [-10, 40],
      [-5.6, 35.95],
      [10, 37.8],
      [25, 34],
      [32.4, 31.2],
      [33.2, 28],
      [38.5, 20],
      [43.3, 12.6],
      [52, 13],
      [72.5, 18.9]
     ],
     "t": 1.0,
     "over": 1.2,
     "tone": "gold",
     "name": "VIA SUEZ",
     "label": [50, 22],
     "size": 52
    }
   ],
   "places": [
    {"at": [4, 51.9], "name": "ROTTERDAM", "t": 0.1, "side": "up"},
    {"at": [72.8, 18.9], "name": "MUMBAI", "t": 0.2, "side": "up"}
   ],
   "words": [{"text": "41% SHORTER, SINCE 1869", "t": 1.7, "tone": "gold", "size": 100}]
  }
 ]
}
```

</details>

## `empire`

An empire taking land and losing it. **The moment for it:** An empire grew and then lost land.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `empire`: An empire taking land and losing it.
- The moment for it: An empire grew and then lost land. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Country codes with the years of gain and loss. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Hiding that it is drawn on today's borders.
- Must have: `base`, `view`, `items`. It also reads: `dim` (normally .34), `tone`, `places`, `years`, `yearY` (normally 1660), `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 3.4 s. The tested scene holds 7 `items`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "empire",
   "start": 0,
   "end": 3.4,
   "base": "world",
   "view": {"at": [14, 43], "span": 62},
   "tone": "red",
   "years": [
    {"t": 0.2, "year": -264},
    {"t": 0.9, "year": -50},
    {"t": 1.7, "year": 117},
    {"t": 2.1, "year": 117},
    {"t": 3.0, "year": 476}
   ],
   "items": [
    {"ids": ["ITA"], "t": 0.2, "out": 3.0},
    {"ids": ["ESP", "PRT"], "t": 0.45, "out": 2.95},
    {"ids": ["GRC", "ALB", "MKD"], "t": 0.65},
    {"ids": ["FRA", "BEL", "CHE"], "t": 0.9, "out": 2.9},
    {"ids": ["TUR", "BGR", "SRB", "HRV", "SVN", "BIH", "MNE", "AUT"], "t": 1.15},
    {"ids": ["GBR"], "t": 1.35, "out": 2.75},
    {"ids": ["ROU"], "t": 1.6, "out": 2.45}
   ],
   "words": [{"text": "ROME, ON TODAY'S BORDERS", "t": 0.3, "size": 84, "y": 290}]
  }
 ]
}
```

</details>

## `wind`

The wind as moving streaks. **The moment for it:** A monsoon or trade wind explains the event.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `wind`: The wind as moving streaks.
- The moment for it: A monsoon or trade wind explains the event. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Six to eight positions with direction in degrees and speed. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calling it a forecast or a measurement.
- Must have: `base`, `view`, `flow`. It also reads: `many` (normally 420), `dim` (normally .3), `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.8 s. The tested scene holds 8 `flow`, 2 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "asia.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"asia": {"make": "photo", "file": "asia.jpg", "tone": "colour", "bounds": [60, 0, 125, 55], "gain": 1.15}},
 "scenes": [
  {
   "style": "wind",
   "start": 0,
   "end": 2.8,
   "base": "asia",
   "view": {"at": [80, 17], "span": 44},
   "flow": [
    {"at": [62, 5], "to": 50, "speed": 9},
    {"at": [66, 12], "to": 60, "speed": 12},
    {"at": [74, 14], "to": 80, "speed": 9},
    {"at": [85, 12], "to": 50, "speed": 9},
    {"at": [90, 20], "to": 10, "speed": 7},
    {"at": [84, 26], "to": 290, "speed": 6},
    {"at": [74, 28], "to": 320, "speed": 4},
    {"at": [100, 10], "to": 60, "speed": 7}
   ],
   "places": [
    {"at": [72.9, 19.1], "name": "MUMBAI", "t": 0.7, "side": "right"},
    {"at": [85.1, 25.6], "name": "PATNA", "t": 1.1, "side": "up"}
   ],
   "words": [{"text": "HOW THE MONSOON COMES IN", "t": 0.4, "size": 92}]
  }
 ]
}
```

</details>

## `adrift`

Things floating away on a current. **The moment for it:** Wreckage or bottles floated far.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `adrift`: Things floating away on a current.
- The moment for it: Wreckage or bottles floated far. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Where it began, where pieces were found and the number of days. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Calling the line a recorded track.
- Must have: `base`, `view`, `path`. It also reads: `many` (normally 130), `spread` (normally 5), `tone`, `places`, `days`, `dayY` (normally 1670), `curve` (normally "smooth"), `level`, `push` (normally .07), `follow`.
- Length: about 3.7 s. The tested scene holds 4 `path`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "adrift",
   "start": 0,
   "end": 3.7,
   "base": "world",
   "view": {"at": [77, -20], "span": 94},
   "days": 508,
   "spread": 9,
   "tone": "red",
   "path": [
    {"at": [95, -35], "name": "SEARCH AREA", "t": 0.3, "side": "down"},
    {"at": [90, -26], "t": 1.0},
    {"at": [74, -18], "t": 1.8},
    {"at": [55.5, -21.1], "name": "REUNION", "t": 2.8, "side": "up"}
   ],
   "words": [{"text": "MH370: FIRST PIECE FOUND", "t": 0.4, "size": 90, "y": 420}]
  }
 ]
}
```

</details>

## `quake`

An earthquake wave reaching towns one by one. **The moment for it:** An earthquake reached towns in turn.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `quake`: An earthquake wave reaching towns one by one.
- The moment for it: An earthquake reached towns in turn. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Epicentre, magnitude, time and three towns with distance. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Exact arrival times without a source.
- Must have: `base`, `view`, `at`. It also reads: `hit`, `pace` (normally 260), `size`, `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 3.4 s. The tested scene holds 3 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "asia.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"asia": {"make": "photo", "file": "asia.jpg", "tone": "colour", "bounds": [60, 0, 125, 55], "gain": 1.15}},
 "scenes": [
  {
   "style": "quake",
   "start": 0,
   "end": 3.4,
   "base": "asia",
   "view": {"at": [75.5, 23.5], "span": 27},
   "at": [70.23, 23.42],
   "hit": 0.5,
   "pace": 420,
   "size": "7.7",
   "places": [
    {"at": [72.57, 23.03], "name": "AHMEDABAD", "side": "right"},
    {"at": [72.88, 19.08], "name": "MUMBAI"},
    {"at": [77.2, 28.6], "name": "DELHI"}
   ],
   "words": [{"text": "BHUJ, 26 JANUARY 2001", "t": 0.7, "size": 100}]
  }
 ]
}
```

</details>

## `truesize`

One country laid on another at true size. **The moment for it:** A map has fooled everyone about a country's size.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `truesize`: One country laid on another at true size.
- The moment for it: A map has fooled everyone about a country's size. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The country code and a place near the equator to move it to. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Two countries at the same latitude; nothing changes.
- Must have: `base`, `view`, `carry`, `to`. It also reads: `move`, `over` (normally 1.1), `tone`, `name`, `nameSize` (normally 78), `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 3.0 s. The tested scene holds 2 `view`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "truesize",
   "start": 0,
   "end": 3.0,
   "base": "world",
   "view": [{"t": 0.0, "at": [-40, 58], "span": 88}, {"t": 2.0, "at": [16, 8], "span": 88}],
   "level": 30,
   "carry": "GRL",
   "to": [20, 6],
   "move": 0.7,
   "over": 1.2,
   "tone": "red",
   "name": "GREENLAND",
   "nameSize": 60,
   "words": [{"text": "SMALLER THAN YOU THINK", "t": 1.9, "size": 100}]
  }
 ]
}
```

</details>

## `daylight`

Night crossing the Earth with a clock in each city. **The moment for it:** The same moment has two different clocks.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `daylight`: Night crossing the Earth with a clock in each city.
- The moment for it: The same moment has two different clocks. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: The hours in UTC, the time of year and two or three cities with their zones. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Forgetting summer time where it applied.
- Must have: `base`, `night`, `view`, `hours`, `places`. It also reads: `sun` (normally -23), `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 3.2 s. The tested scene holds 2 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  },
  "world-night.jpg": {
   "title": "Black Marble, VIIRS night lights",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {
  "world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]},
  "wnight": {"make": "photo", "file": "world-night.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}
 },
 "scenes": [
  {
   "style": "daylight",
   "start": 0,
   "end": 3.2,
   "base": "world",
   "night": "wnight",
   "view": {"at": [38, 14], "span": 150},
   "level": 0,
   "hours": [8, 20],
   "sun": -23,
   "places": [
    {"at": [-0.1, 51.5], "name": "LONDON", "zone": 0, "side": "right"},
    {"at": [77.2, 28.6], "name": "DELHI", "zone": 5.5, "side": "left"}
   ],
   "words": [{"text": "SAME MOMENT, TWO CLOCKS", "t": 0.4, "size": 96}]
  }
 ]
}
```

</details>

## `metro`

A journey drawn like an underground map. **The moment for it:** A long journey has clear stops.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `metro`: A journey drawn like an underground map.
- The moment for it: A long journey has clear stops. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Five or six stations in order. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Real distances; the drawing bends them.
- Must have: `base`, `view`, `path`. It also reads: `tone`, `level`, `push` (normally .07), `follow`, `curve`.
- Length: about 3.0 s. The tested scene holds 6 `path`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "world-day.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"world": {"make": "photo", "file": "world-day.jpg", "tone": "colour", "bounds": [-180, -90, 180, 90]}},
 "scenes": [
  {
   "style": "metro",
   "start": 0,
   "end": 3.0,
   "base": "world",
   "view": {"at": [15.5, 45], "span": 50},
   "tone": "red",
   "path": [
    {"at": [2.35, 48.86], "name": "PARIS", "t": 0.2, "side": "up"},
    {"at": [11.58, 48.14], "name": "MUNICH", "t": 0.8, "side": "up"},
    {"at": [16.37, 48.2], "name": "VIENNA", "t": 1.15, "side": "down"},
    {"at": [19.04, 47.5], "name": "BUDAPEST", "t": 1.45, "side": "right"},
    {"at": [26.1, 44.43], "name": "BUCHAREST", "t": 1.95, "side": "right"},
    {"at": [28.98, 41.01], "name": "ISTANBUL", "t": 2.4, "side": "down"}
   ],
   "words": [{"text": "THE ORIENT EXPRESS, 1883", "t": 0.3, "size": 94}]
  }
 ]
}
```

</details>

## `heat`

Where it happened most, as heat. **The moment for it:** Something happened again and again in some places.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `heat`: Where it happened most, as heat.
- The moment for it: Something happened again and again in some places. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Each event's position and size from one dataset. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Mixing sources that count differently.
- Must have: `base`, `view`, `items`. It also reads: `radius` (normally 150), `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 3.0 s. The tested scene holds 7 `items`, 2 `places`; stay near that.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "asia.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"asia": {"make": "photo", "file": "asia.jpg", "tone": "colour", "bounds": [60, 0, 125, 55], "gain": 1.15}},
 "scenes": [
  {
   "style": "heat",
   "start": 0,
   "end": 3.0,
   "base": "asia",
   "view": {"at": [84, 27.5], "span": 53},
   "radius": 170,
   "items": [
    {"at": [91, 26], "v": 8.1, "t": 0.3},
    {"at": [76.3, 32.1], "v": 7.8, "t": 0.55},
    {"at": [86.6, 27.0], "v": 8.0, "t": 0.8},
    {"at": [96.4, 28.4], "v": 8.6, "t": 1.05},
    {"at": [70.2, 23.4], "v": 7.7, "t": 1.3},
    {"at": [73.6, 34.5], "v": 7.6, "t": 1.55},
    {"at": [84.7, 28.2], "v": 7.8, "t": 1.8}
   ],
   "places": [
    {"at": [85.1, 25.6], "name": "PATNA", "t": 0.2, "side": "down"},
    {"at": [77.2, 28.6], "name": "DELHI", "t": 0.2, "side": "left"}
   ],
   "words": [{"text": "SEVEN GREAT EARTHQUAKES", "t": 0.4, "size": 94}]
  }
 ]
}
```

</details>

## `lift`

One country cut out and lifted off the map. **The moment for it:** One country is the subject from here on.

```text
Write one AURA Studio scene about [TOPIC]. The viewer must understand: [ONE SENTENCE].
- Look `map`, style `lift`: One country cut out and lifted off the map.
- The moment for it: One country is the subject from here on. If that is not this moment, say so and name a better style from prompts/INDEX.md.
- Find first: Its country code and where the name should sit. Open each source yourself. Do not fill a gap with a guess.
- Avoid: Several countries in a row; it becomes a habit.
- Must have: `base`, `view`, `mark`. It also reads: `rise`, `tone`, `edge`, `name`, `nameAt`, `nameSize` (normally 110), `places`, `level`, `push` (normally .07), `follow`, `path`, `curve`.
- Length: about 2.8 s.
- Places are `[longitude, latitude]`.
- Keep `"borders": "india"` for videos published from India.
- Every figure needs a source.
- The scene below shows the shape only. Write new words, times, figures, pictures and credits for this topic. Do not reuse its subject.
- Return the brief as JSON, then the page and licence of every photograph, then what you could not verify.
```

<details><summary>A scene that renders</summary>

```json
{
 "look": "map",
 "step": 30,
 "credits": {
  "asia.jpg": {
   "title": "Blue Marble, shaded relief and bathymetry",
   "author": "NASA Earth Observatory / GIBS",
   "licence": "Public domain",
   "source": "https://www.earthdata.nasa.gov/engage/open-data-services-software/earthdata-developer-portal/gibs-api"
  }
 },
 "pictures": {"asia": {"make": "photo", "file": "asia.jpg", "tone": "colour", "bounds": [60, 0, 125, 55], "gain": 1.15}},
 "scenes": [
  {
   "style": "lift",
   "start": 0,
   "end": 2.8,
   "base": "asia",
   "view": {"at": [82, 22.5], "span": 46},
   "mark": "IND",
   "name": "INDIA",
   "rise": 0.5,
   "nameAt": [79, 22],
   "words": [{"text": "ONE COUNTRY AT A TIME", "t": 0.8, "size": 100}]
  }
 ]
}
```

</details>
