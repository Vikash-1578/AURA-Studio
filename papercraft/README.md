# Papercraft: forty-two paper styles without Blender

A film made of paper, from a JSON brief and real photographs. Photographs are torn, cut out, traced or printed in halftone. Each scene is one paper set, and scenes change by a rip, a page peel, a sheet dropped on top or an object crossing the lens. Everything runs on this computer. No image model is used, and a missing photograph stops the render.

## Set up once

Needs Python 3.11, Node.js 20 and FFmpeg.

```sh
pip install -r requirements-papercraft.txt
python -m playwright install chromium
python aura.py papercraft setup
```

`setup` installs GSAP and the fonts at pinned versions with install scripts disabled. Run it again after an update that adds fonts. Set `AURA_CHROME` to use a Chrome that is already installed.

## Make a film

```sh
python aura.py papercraft styles
python aura.py papercraft check papercraft/examples/cooper.json --media inbox/cooper
python aura.py papercraft still papercraft/examples/cooper.json renders/sheet.jpg --media inbox/cooper
python aura.py papercraft render papercraft/examples/cooper.json renders/paper.mp4 --media inbox/cooper --voice inbox/cooper/voice.wav
```

`still` draws two frames from every scene on one sheet. Look at it before a full render. `--voice` mixes paper sounds under the narration. Use `--audio` for a mix that is already finished. Photographs stay in `inbox/`, outside Git. The example lists the source page of each one.

## The styles

| Style | What it does | Good for | Weak at |
|---|---|---|---|
| `torn` | Torn prints and cut-outs piled on card, counting figures | Money, objects, lists | Long quotes |
| `newsprint` | A clipping with a headline, a halftone photo and red pen | A claim, a doubt | Fast cuts under 2 s |
| `magazine` | A cover that turns to the story inside | Introducing a person | Several facts at once |
| `scrapbook` | Photo corners, tape, handwriting, a stamp | A find, a place, a date | Tension |
| `popup` | A book that folds open and shut in 3D | Opening or closing a chapter | Small detail |
| `ransom` | Letters cut from print, glued one by one | The question at the end | Long sentences |
| `polaroid` | Instant photos that develop, with a red cross | What was found and what was not | Wide landscapes |
| `mapjoin` | A torn map joined up, then a route, rings and pins | Where it happened | Exact navigation |
| `shadow` | Silhouettes behind a lit screen, rain and lightning | Events nobody filmed | Faces |
| `tracing` | A drawing on tracing paper that lifts off the photo | Something missing, then and now | Busy photos |
| `evidence` | Pinned prints, red thread, a walking camera | Linking clues | One single fact |
| `calendar` | A pad that tears through years or days | Time passing | Anything else |
| `crumple` | A crushed print opening on the desk | A document that surfaced | Delicate images |
| `tunnel` | A flight through layers of cut card | Falling, entering, depth | Reading text |
| `riso` | A two-ink poster sliding into register | The first two seconds | Realistic colour |
| `stage` | A toy theatre of coloured hills with cut-outs on sticks | Children, light stories | Grim subjects |
| `wall` | Street posters, the top one torn off in strips | Before and after, a launch | Small print |
| `flipbook` | A flip book moving a cut-out page by page | One movement: up, down, across | Anything still |
| `bars` | Cut-paper bars with counting figures | Two to four numbers compared | Long time series |
| `wheel` | A paper wheel turning pictures past a window | Three to six steps in order | One single picture |
| `diorama` | A cardboard box theatre with depth | A place and who was there | Flat documents |
| `fold` | A sheet folded in three that opens | One picture worth waiting for | Several pictures |
| `comic` | A comic page, panel by panel, with a bubble | Action, a famous line | Calm scenes |
| `mosaic` | Sticky notes that make one picture | A face, a reveal | Fine detail |
| `recipe` | An index card with numbered steps | How something is done | More than four steps |
| `journal` | Ticket, stamp, postmark, tape and photos | Travel, a journey | Urgency |
| `envelope` | An envelope that lets pictures out | A set of three pictures | Text |
| `postcard` | A picture that turns to its written side | A place and a date | Long messages |
| `scroll` | A scroll rolling open | History, honours, lists of deeds | Modern subjects |
| `stickers` | Stickers leaving their sheet | Four objects, the last scene | Sad subjects |
| `quill` | Strips rolling into coils around a cut-out | One subject, a celebration | Serious news |
| `kirigami` | A cut sheet whose blocks stand up as it opens | Cities, buildings, growth | Close-up faces |
| `marble` | Colours swirling on water behind a print | Dreams, change, a title | Facts and figures |
| `weave` | Two photographs woven from strips | Two sides of one story | Small detail |
| `bunting` | Cut-paper banners swinging on a string | Festivals, up to six pictures | Tension |
| `cutaway` | Coloured sheets cut away to the photo | A reveal, going deeper | Fast cuts under 2 s |
| `star` | A folded paper star opening around a picture | One picture as the centre | Text |
| `emboss` | A picture pressed into blank paper | Quiet moments, honours | Busy photographs |
| `origami` | The photograph folds into a paper plane and flies off | A departure, a launch, letting go | Pictures whose subject is at the top edge |
| `dolls` | A chain of paper people; `lost` of them fall away | How many, and how many were left | Crowds above about forty |
| `lantern` | Up to five photographs turning on a lit lantern | A few days, festivals, night scenes | One single photograph |
| `punch` | Hole-punch dots blow in and settle into the picture | A reveal, a famous face or scene | Fine detail and small print |

Four examples show every style: `examples/cooper.json` has the first fifteen. `examples/apollo.json`, `examples/apollo-craft.json` and `examples/apollo-play.json` have the rest, with public-domain NASA photographs.

## Your own colours

The sets know no channel and no topic. Change the `colour` of any `card` or `strip` picture, or give a set its own: `colours` for the hills of `stage`, `colour` for `wheel`, `fold`, `envelope`, `journal` and `stickers`, and one for each entry in `bars`.

## Your own fonts

```sh
python aura.py papercraft fonts
```

lists 28 typefaces, the ready-made pairings and the roles. Put the choice at the top of the brief:

```json
"fonts": "comic"
"fonts": {"headline": "bebas", "hand": "patrick"}
"fonts": {"headline": "MyFont.ttf"}
```

The first line takes a whole pairing: `modern`, `comic`, `classic`, `sport` or `hindi`. The second changes only the roles it names. The third uses your own `.ttf`, `.otf` or `.woff2` file from the `--media` folder; check that its licence allows video. The roles are `headline`, `tag`, `typed`, `hand`, `title`, `display`, `poster` and `news`. Without `fonts` a film looks as it always did.

Hindi works in every set. A typeface without Hindi letters borrows them from a matching one, so the words are never drawn as empty boxes. The same option works in casefile briefs.

## The brief

- `credits` holds title, author, licence and source for each file. A picture without a credit is refused.
- `pictures` names each paper piece and how it is made: `photo`, `torn`, `cutout`, `halftone`, `trace`, `silhouette`, `ridge`, `pieces`, `crumple`, `window`, `card`, `strip` or `emboss`. Cut-outs need a transparent PNG in `cut`, or rembg installed. `tone` is `mono`, `red`, `night` or `colour`.
- `scenes` run back to back. Each has a `style`, `start`, `end`, its pictures, and entries with a time `t` on the film's clock. `cut` describes how the scene arrives: `rip`, `peel`, `drop`, `sweep` with a cut-out in `thing`, or `cut`.
- `tag` prints a small label in the corner. It is there for the demo. Leave it out of a real film.

Labels size their type to the paper, so words cannot run off. Pictures are cached in `.aura-local/papercraft` and redrawn when the photograph, its settings or the drawing code changes.

## Limits

- The film is always 1080 by 1920.
- Motion is stepped at 15 frames a second to look hand made. Set `step` to 30 for smooth motion.
- A map line is as exact as the points given to it. Ring an area when the place is not certain.
- Check facts and picture rights before publishing. This command never publishes.
- The set code and layouts here were written for AURA. GSAP keeps its own [no-charge licence](https://gsap.com/standard-license), which does not allow building a visual animation builder that competes with Webflow.
