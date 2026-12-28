# Case file: twenty-nine black-and-white shots

A case-file look for any channel, first made for the Valentich film, rebuilt so that a real photograph sits behind every shot. Photographs are black and white. Amber marks the word or detail that matters. Red is for danger and for what was never found.

It uses papercraft's setup, brief format, picture making and renderer. Install [papercraft](../papercraft/README.md) first, then:

```sh
python aura.py casefile styles
python aura.py casefile still casefile/examples/cooper.json renders/case.jpg --media inbox/cooper
python aura.py casefile render casefile/examples/cooper.json renders/case.mp4 --media inbox/cooper --voice inbox/cooper/voice.wav
```

Look at the `still` sheet before a full render.

| Shot | What it does | Good for |
|---|---|---|
| `projector` | Slides drop into a projector in a dark room | The opening claim, the last question |
| `report` | Lines typed under a clipped photo, amber pen on one phrase | A statement or a doubt |
| `lineup` | A height chart, a name board, an amber band | Introducing a person |
| `pages` | File pages turn, a photo on each | Three facts in a row |
| `contact` | The camera hunts along a strip of negatives, red ring on one | Choosing between pictures |
| `flash` | A flashbulb opens the dark for a moment | Night, shock, quick lists |
| `torch` | A beam searches a dark photo, red crosses where nothing is | A search that failed |
| `redact` | Black bars slide off typed lines | A reveal told in steps |
| `bag` | An evidence bag drops onto the desk | One real object |
| `loupe` | A magnifier travels to a detail and marks it amber | Serial numbers, dates, faces |
| `prints` | An identity card filled in line by line | What is known and not known |
| `stamp` | A folder closed by a heavy stamp | A verdict, a closed case |
| `cctv` | A wall of security screens, one opens to the full frame | Movement, last seen |
| `tape` | A reel-to-reel recorder, its waveform and the words | A call, a demand, testimony |
| `wanted` | A poster nailed to a wall | Naming or not naming a person |
| `exposure` | A landscape inside a face, dissolving slowly | Mood, a theory, an opening |
| `sketch` | A charcoal drawing that scribbles itself in | A moment nobody photographed |
| `telex` | A teleprinter message, then the wire photograph | Breaking news of the time |
| `statement` | Handwriting on ruled paper with amber marker | What witnesses described |
| `timeline` | Photographs pinned along a thread of years | A case over many years |
| `vhs` | An old video tape with its counter running | The 1980s and 1990s, home video |
| `tower` | Circles from phone towers closing in on one spot | Where somebody was |
| `uv` | An ultraviolet lamp that finds hidden writing | What was missed the first time |
| `dna` | Bars on a glowing plate and the two that agree | A match, or no match |
| `xray` | A film hung on a light box | Looking inside, a hidden object |
| `polygraph` | Pens on moving paper that jump at the answer | One question and one answer |
| `milk` | A missing person on a milk carton | A disappearance |
| `microfilm` | Old film racing past and stopping on one page | A find in the archive |
| `markers` | Numbered markers set down beside what was found | Two to five objects or details |

`examples/cooper.json` shows the first twelve `examples/cooper-more.json` the next eight and `examples/lab.json` the last nine.

## The brief

Set `"look": "casefile"` and `"step": 30`. Besides papercraft's cuts there are `burn` (overexposure), `slide` (the next slide pushes in) and `negative`.

- `words` are amber, red, black or plain boxes. `count` runs a figure, `out` removes a word.
- `lines` are typed. `mark` is the exact phrase the pen covers and `at` is when.
- In `loupe`, `path` and `box` are fractions of the photograph, so they stay on the detail.
- In `torch`, `path` is in pixels of the 1080 by 1920 frame.
- `tag` prints the shot's name for a demo. Leave it out of a real film.

Fonts are changed as in papercraft: `"fonts": "modern"`, a list of roles, or your own font file.

## Rules

- `cctv` puts a clock over a still photograph. Do not say it is security footage when it is not. The same goes for `tape`, `telex` and `statement`: write what the record says, never an invented quotation.
- The papers are ours. Do not add an agency's seal, letterhead or form number, and do not type words into a report as if an agency wrote them.
- The fingerprints on the identity card are drawn, not anybody's prints.
- The person in the line-up may be a sketch or a photograph with a clear licence. Do not call a living person guilty.
- `dna`, `polygraph`, `uv`, `tower` and `xray` are drawings that explain a finding. Use them only for a result the record gives, and never as if they were the real test. `dna` prints the word ILLUSTRATION. `xray` is the photograph in negative, not a medical picture.
- On `milk`, use the person's real notice for the words. Leave out a private person's address and family.
- Do not show a scene without a photograph.
