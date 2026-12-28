# Moving maps in thirty-nine styles

Maps for any channel or topic: journeys, searches, storms, old charts, figures. Every map is drawn on a real satellite picture, never on an empty graphic. No Blender and no graphics card needed.

It uses papercraft's brief format, picture making, fonts and renderer.

```sh
python aura.py mapfilm setup
python aura.py mapfilm styles
python aura.py mapfilm still mapfilm/examples/thirty.json renders/maps.jpg --media inbox/maps
python aura.py mapfilm render mapfilm/examples/thirty.json renders/maps.mp4 --media inbox/maps --voice inbox/maps/voice.wav
```

Look at the `still` sheet before a full render. `examples/thirty.json` shows the first thirty and `examples/nine.json` the rest, one scene each. Copy a scene from it to start.

| Style | What it does | It needs |
|---|---|---|
| `flight` | A plane draws its route | `path` |
| `walk` | A person walks and leaves footprints | `path` |
| `ride` | Train, car and ship take over from each other | `path` with `by` |
| `meet` | Two routes meet | `paths` |
| `stops` | Each stop opens a photograph | `items` with `photo` |
| `clock` | Hours and distance run with the route | `path`, `clock` in minutes |
| `globe` | The Earth turns to a place | `at`, optional `mark`, `path` |
| `dive` | From space to one spot | `levels`, widest picture first |
| `relief` | A flat map whose mountains rise | `height` |
| `orbit` | The camera circles a peak | `height`, `at` |
| `section` | The ground cut open | `height`, `at`, `levels` in metres |
| `antique` | An old sea chart and a sailing ship | a `chart` picture, `path` |
| `treasure` | A burnt map with a cross | a `chart` picture, `ground`, `path` |
| `thennow` | An old map wiped by the present | `old`, `items` with `old` and `name` |
| `warroom` | Blocks and arrows on a table | `ground`, `moves` |
| `newsmap` | A map in a newspaper | `title`, `deck`, `moves` |
| `radar` | A sweep that lights what it passes | `at`, `items` |
| `radius` | A circle over true distance | `at`, `km` |
| `grid` | A search square by square | `area`, `cells`, `at` |
| `lens` | A magnifier over sharper pictures | `levels`, `at` |
| `threads` | Pins, red thread, photographs | `items` |
| `borders` | One country becomes many | `union`, a list of country codes |
| `storm` | A storm on its track | `path` with `cat`, `print` |
| `nightlights` | Night falls, cities light up | `night` |
| `depth` | From the surface to the sea floor | `print`, `items` with `h` in metres |
| `spread` | Something creeping over land | `items` |
| `fill` | Countries colouring in, year by year | `items` with `ids` |
| `dots` | One dot for so many people | `items` with `id`, `n`, `value` |
| `swell` | Countries growing or shrinking | `items` with `id`, `k` |
| `trade` | Goods flowing along lines | `flows` |
| `empire` | An empire taking land and losing it | `items` with `ids`, `t`, `out`; `years` |
| `wind` | The wind as moving streaks | `flow`: `at`, `to` in degrees, `speed` |
| `adrift` | Things floating away on a current | `path`, `days`, `spread` |
| `quake` | An earthquake wave reaching towns one by one | `at`, `hit`, `size`, `places` |
| `truesize` | One country laid on another at true size | `carry`, `to` |
| `daylight` | Night crossing the Earth with a clock in each city | `night`, `hours` in UTC, `sun`, `places` with `zone` |
| `metro` | A journey drawn like an underground map | `path` |
| `heat` | Where it happened most, as heat | `items` with `v` |
| `lift` | One country cut out and lifted off the map | `mark`, `name` |

`empire` colours today's countries, so say so on screen when the old border ran elsewhere. `wind` and `adrift` are drawn from the few directions and points you give; they show the idea and are not a forecast or a recorded track. `sun` is the sun's latitude: -23 in late December, 0 in March and September, 23 in late June.

## The brief

Set `"look": "map"` and `"step": 30`.

- Places are always `[longitude, latitude]`, east and north positive.
- `view` is the camera: `{"at": [lon, lat], "span": degrees of height}`. A list of these with `t` moves the camera. `"follow": 1` keeps the traveller in the frame. The frame is tall, so it shows roughly half as many degrees across as it does down.
- `by` is `plane`, `car`, `train`, `ship`, `walk` or `arrow`. `curve` is `great`, `smooth` or `straight`.
- `side` places a label `right`, `left`, `up` or `down`. A label that would leave the frame changes side by itself.
- Countries use three-letter codes, for example `IND`, `USA`, `GBR`.
- A satellite picture needs `"tone": "colour"` and `bounds` as `[west, south, east, north]`. `"tone": "chart"` turns it into parchment. A height picture uses `"make": "height"` with `low` and `high` in metres.
- `swell` scales length, so `k` is the square root of how many times larger the area should be.
- Cuts: `zoom`, `whip`, `fade`, and all of papercraft's.
- Fonts change as in papercraft, and Hindi labels work.

## Pictures

Pictures are not stored in the repository. Put yours in the media folder and give each its credit.

- World and regions by day, and night lights: NASA Blue Marble and Black Marble, from the GIBS map service. Public domain, credit NASA.
- Close views: Sentinel-2 cloudless by EOX. The 2016 edition is CC BY 4.0 and the credit must stay in the description. Later editions have other terms, read them first.
- Heights: Terrain Tiles on AWS (Mapzen, Tilezen). Keep the attribution the source asks for.

## Borders

The shapes come from Natural Earth, public domain, simplified. `"borders": "india"` is the default and draws the lines as India claims them. `"borders": "world"` draws who controls the ground, with Crimea put back in Ukraine.

India has laws about maps that show its outer boundary wrongly. Natural Earth is not the Survey of India, so keep the default for videos published from India, and check the official map when the boundary itself is the subject.

## Rules

- Distances are computed from the places given. A drawn route is a sketch, not a survey. Say "about" when a source does.
- `spread` shows where and when something was recorded. The coloured area between the points is only an impression, so say so if the story depends on it.
- `radar` is a drawing. Do not present it as a recording.
- Every figure in `dots`, `swell`, `fill` and `depth` needs a source.
