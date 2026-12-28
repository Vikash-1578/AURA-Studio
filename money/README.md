# Money, brands and power: seven families

Ninety-seven shots for business and finance stories, open to any channel. Each family has its own folder, page and example, so one can change without touching another. A real photograph is in every scene. No Blender and no graphics card needed.

| Look | Family | Shots | Good for |
|---|---|---|---|
| `money-charts` | Charts over photographs | 22 | A fall, a rise, a comparison |
| `money-papers` | Papers and news | 12 | What a filing, a headline or a person said |
| `money-cinema` | Dark cinema | 15 | An owner, a rivalry, a chapter opening |
| `money-cartoon` | Paper cartoon rooms | 15 | A scene nobody photographed, told lightly |
| `money-brands` | Brands and shops | 11 | A product, a price, a closing chain |
| `money-flow` | Where the money goes | 11 | Who gets paid and what leaks |
| `money-sketch` | Hand sketches | 11 | One idea explained in seconds |

```sh
python aura.py papercraft setup
python aura.py money styles
python aura.py money still money/charts/examples/demo.json renders/charts.jpg --media inbox/money
python aura.py money render money/charts/examples/demo.json renders/charts.mp4 --media inbox/money --voice inbox/money/voice.wav
```

`styles` lists every shot by family. Each `examples/demo.json` shows all shots of its family in order. Copy a scene from there to start, and look at the `still` sheet before a full render.

## The brief

- Set `"look": "money-charts"` and `"step": 30`. One brief uses one family. To mix families in a film, render the parts and join them.
- `photo` is the picture behind the scene. `dim`, `blur` and `grey` change how strongly it shows.
- `title`, `sub` and `words` are drawn large. `accent` is `gold`, `red`, `green`, `ice`, `violet`, `orange` or a hex colour.
- `prefix`, `suffix` and `places` format figures: `"$"`, `"%"`, decimals.
- A cut-out needs `"make": "subject"` and a transparent PNG in `cut`, or rembg installed.
- Cuts: `zoom`, `whip`, `fade`, `flash`, and all of papercraft's.
- Cartoon people: `boss`, `owner`, `worker`, `cook`, `judge`, `clerk`, `buyer`, `reporter`, `banker`, `driver`. They are our own drawings.

## Rules

- Charts and papers will not run without `source`. It is printed at the bottom of the frame. If the figures are made up to explain an idea, write "Example figures, not a real company".
- Lines join only the values you give. Nothing wiggles for effect.
- A candle opens at the previous close unless you give more. Add the day's high and low when you have them.
- Papers, posts and emails are drawn by us. Copy the words exactly, say in `source` that the page was made for the film, and never use a real letterhead, seal or company logo.
- Do not put invented words in a real person's mouth. The cartoon people are nobody in particular, so keep it that way.
- A lawsuit's claims are "alleged". Say if the company denied them.
- No advice on what to buy or sell.

Pictures are not stored in the repository. The examples used public-domain and CC0 photographs from Wikimedia Commons, and one vault photograph under CC BY 2.5 that needs its credit. Each example lists them.
