# Tech: a hundred and twenty shots for coding, AI and computers

Fourteen families for tutorials and explainers, open to any channel. Each has its own folder, page and example, so one can change without touching another. A real photograph is behind every scene. No Blender and no graphics card needed.

It stands on [papercraft](../papercraft/README.md) and the money kit. Install papercraft first, and run its `setup` again if you installed it earlier, because the code font is new.

```
python aura.py papercraft setup
python aura.py tech styles
python aura.py tech still tech/code/examples/demo.json renders/code.jpg --media inbox/tech
python aura.py tech render tech/code/examples/demo.json renders/code.mp4 --media inbox/tech --voice inbox/tech/voice.wav
```

Look at the `still` sheet before a full render. Each `examples/demo.json` shows every shot of its family once. Copy a scene from it to start. The example photographs are not in the repository; `credits` in each brief gives the page they come from.

## Code on screen: `tech-code`

| Shot | What it shows | Needs |
|---|---|---|
| `typing` | Code typing itself | `photo`, `code` |
| `lines` | Code arriving line by line | `photo`, `code` |
| `spotlight` | Light on the line that matters | `photo`, `code`, `items` |
| `morph` | Old code turning into new | `photo`, `before`, `after` |
| `diff` | Lines removed and added | `photo`, `rows` |
| `fix` | An error and its fix | `photo`, `code`, `line`, `error`, `good`, `out` |
| `split` | Code above, its real output below | `photo`, `code`, `out` |
| `tree` | A project's folders and files | `photo`, `rows` |
| `oneliner` | One line taken apart | `photo`, `items` |
| `scroll` | A long file that stops at one line | `photo`, `code`, `line` |
| `blocks` | What sits inside what | `photo`, `code` |
| `values` | Variables changing as the code runs | `photo`, `code`, `rows` |

## In the terminal: `tech-terminal`

| Shot | What it shows | Needs |
|---|---|---|
| `command` | Commands and their answers | `photo`, `rows` |
| `install` | Packages filling their bars | `photo`, `command`, `items` |
| `logs` | Logs racing past to one bad line | `photo`, `rows`, `hit` |
| `crash` | A red crash screen | `photo`, `rows`, `error` |
| `stages` | Commands ticked off in order | `photo`, `items` |
| `agent` | An AI helper working through a job | `photo`, `ask`, `items` |
| `ascii` | A real photograph in characters | `photo`, `print` |

## Screen recordings: `tech-screen`

| Shot | What it shows | Needs |
|---|---|---|
| `clickzoom` | The camera rushes in where you click | `photo`, `print`, `items` |
| `cursor` | A big cursor with a trail | `photo`, `print`, `items` |
| `keys` | Keys pressed, large | `photo`, `print`, `press` |
| `spot` | Everything dark but one part | `photo`, `print`, `items` |
| `blur` | Private things covered | `photo`, `print`, `items` |
| `laptop` | A laptop opening on the screen | `photo`, `print` |
| `phone` | The screen inside a phone | `photo`, `print` |
| `callouts` | Labels pointing at parts | `photo`, `print`, `items` |
| `compare` | Before and after with a slider | `photo`, `print`, `second` |
| `loupe` | A magnifier over small text | `photo`, `print`, `items` |
| `tilt` | A screen rising from flat | `photo`, `print` |

## How AI works: `tech-ai`

| Shot | What it shows | Needs |
|---|---|---|
| `chat` | A chat with typed answers | `photo`, `items` |
| `nextword` | Guessing the next word | `photo`, `text`, `items` |
| `network` | A neural network lighting up | `photo` |
| `tokens` | A sentence cut into tokens | `photo`, `pieces` |
| `attention` | Which words look at which | `photo`, `pieces`, `weights` |
| `agents` | One person, many helpers | `photo`, `items` |
| `window` | Memory filling and forgetting | `photo`, `items` |
| `lookup` | Finding the right page first | `photo`, `ask`, `items`, `answer` |
| `arena` | Two answers side by side | `photo`, `ask`, `items` |
| `denoise` | A photograph out of noise | `photo`, `print` |

## Behind the screen: `tech-system`

| Shot | What it shows | Needs |
|---|---|---|
| `request` | A question to a server and its answer | `photo`, `items`, `ask`, `answer` |
| `packet` | One packet's whole journey | `photo`, `items` |
| `waiter` | An API as a waiter | `photo`, `items` |
| `balance` | Work shared between servers | `photo`, `items` |
| `cache` | Slow once, fast after | `photo`, `items`, `values` |
| `queue` | Jobs on a belt | `photo` |
| `join` | Two tables becoming one | `photo`, `tables`, `on` |
| `dns` | What happens when you press enter | `photo`, `address`, `items` |
| `deploy` | Code going up to the cloud | `photo` |
| `racks` | Servers switching on | `photo` |
| `eventloop` | Stack, waiting and queue | `photo`, `rows` |
| `spike` | Traffic breaking a server | `photo` |

## Tools and choices: `tech-tools`

| Shot | What it shows | Needs |
|---|---|---|
| `card` | One tool on a card | `photo`, `print`, `name` |
| `versus` | Two tools, point by point | `photo`, `items`, `rows` |
| `rank` | A countdown to number one | `photo`, `items` |
| `price` | Free and paid side by side | `photo`, `items` |
| `checklist` | Boxes ticked one by one | `photo`, `items` |
| `versions` | A walk through versions | `photo`, `items` |
| `bento` | Features in a photo grid | `photo`, `items` |
| `oldnew` | The old way struck out | `photo`, `items` |

## Data structures: `tech-data`

| Shot | What it shows | Needs |
|---|---|---|
| `array` | Numbered boxes, one picked | `photo`, `values`, `pick` |
| `stack` | Last in, first out | `photo`, `values` |
| `linked` | Boxes pointing to the next | `photo`, `values` |
| `bst` | A search down a tree | `photo`, `values`, `find` |
| `hash` | Names sent to their slots | `photo`, `items` |
| `paths` | The shortest way through | `photo`, `items`, `links`, `way` |
| `sorting` | Sorting methods racing | `photo`, `lanes` |
| `halving` | Half thrown away each time | `photo`, `values`, `find` |

## Staying safe: `tech-security`

| Shot | What it shows | Needs |
|---|---|---|
| `phish` | The signs in a fake email | `photo`, `from`, `address`, `subject`, `text`, `button`, `items` |
| `crack` | How long a password lasts | `photo`, `items` |
| `cipher` | A message locked and unlocked | `photo`, `text` |
| `middle` | Someone in between | `photo`, `items` |
| `spread` | A virus jumping between machines | `photo` |
| `firewall` | Good in, bad out | `photo`, `items` |
| `leak` | Records pouring out | `photo`, `rows` |
| `twostep` | A password and a code | `photo` |

## Inside the machine: `tech-hardware`

| Shot | What it shows | Needs |
|---|---|---|
| `parts` | A photograph pulled into parts | `photo`, `print`, `items` |
| `inward` | From the desk down to the chip | `photo`, `items` |
| `core` | Cores waking up | `photo`, `print` |
| `memory` | Memory filling up | `photo`, `print`, `items`, `total` |
| `speeds` | Which one is faster | `photo`, `items` |
| `layers` | Layers lifting apart | `photo`, `items` |
| `keypress` | From a key to the screen | `photo`, `print`, `items` |
| `cable` | Ones and zeros down a wire | `photo`, `items` |

## A project's history: `tech-git`

| Shot | What it shows | Needs |
|---|---|---|
| `commits` | Saves, one after another | `photo`, `items` |
| `branches` | A branch leaving and coming back | `photo` |
| `grow` | A project growing like a tree | `photo`, `name`, `folders` |
| `stars` | Stars counting up | `photo`, `count`, `name` |
| `pull` | A change checked and merged | `photo`, `name`, `plus`, `minus`, `items` |
| `squares` | A year of work in squares | `photo`, `counts` |

## Make them answer: `tech-quiz`

| Shot | What it shows | Needs |
|---|---|---|
| `guess` | What does this print? | `photo`, `code`, `choices`, `right` |
| `bughunt` | Find the mistake | `photo`, `code`, `line`, `answer` |
| `countdown` | A question against the clock | `photo`, `ask`, `answer` |
| `tiers` | Sorted from S to C | `photo`, `items` |
| `race` | Two versions, same job | `photo`, `items` |
| `blank` | Fill in the gap | `photo`, `code`, `answer` |

## Old machines: `tech-retro`

| Shot | What it shows | Needs |
|---|---|---|
| `windows` | Grey windows piling up | `photo`, `items` |
| `crt` | A glowing glass screen | `photo`, `print`, `rows` |
| `pixels` | A photograph in chunky pixels | `photo`, `print` |
| `wave` | Neon sun over a grid | `photo`, `print`, `name` |
| `glitch` | A signal breaking up | `photo`, `print`, `name` |
| `boot` | A machine starting up | `photo`, `print`, `rows`, `name` |

## Building pages: `tech-web`

| Shot | What it shows | Needs |
|---|---|---|
| `boxmodel` | Content, padding, border, margin | `photo`, `box` |
| `flex` | Boxes lining up | `photo`, `rows` |
| `grid` | Boxes on a grid | `photo`, `size`, `items` |
| `responsive` | One page on three screens | `photo`, `print` |
| `regex` | A pattern finding its matches | `photo`, `pattern`, `rows` |
| `json` | Data becoming a table | `photo`, `value` |
| `sandwich` | A page's layers lifted | `photo`, `items` |
| `status` | What 200, 404 and 500 mean | `photo`, `items` |

## Openings and big words: `tech-title`

| Shot | What it shows | Needs |
|---|---|---|
| `hook` | Three words that land | `photo`, `rows` |
| `scramble` | Letters settling into words | `photo`, `name` |
| `flap` | A station board turning over | `photo`, `rows` |
| `strike` | The wrong word crossed out | `photo`, `wrong`, `name` |
| `behind` | A word behind the person | `photo`, `person`, `name` |
| `notify` | Messages piling up | `photo`, `items` |
| `numbers` | One number counting | `photo`, `count`, `name` |
| `search` | Typed into a search box | `photo`, `name` |
| `warning` | Tape and a warning sign | `photo`, `name` |
| `next` | What comes next | `photo`, `print`, `name` |

## The brief

- Set `"look": "tech-code"` and `"step": 30`. One brief uses one family. To mix families, render the parts and join them.
- `photo` is the picture behind. `title` and `sub` sit on top, `words` land over the scene, `source` is printed at the bottom, `tag` names the shot in a demo.
- `items` arrive one after another and share the time evenly. Give an item its own `t` to fix the moment.
- In `screen`, points and boxes are fractions of the picture in `print`, so they stay on the button when the size changes.
- Signs for boxes: `user`, `server`, `data`, `cloud`, `phone`, `laptop`, `lock`, `mail`, `robot`, `mask`, `file`, `gear`, `tick`, `cross`, `star`, `plate`.

## Rules

- Run the code before showing it. `fix`, `split`, `values`, `command`, `guess`, `race` and `blank` will not render until `tested` says what ran it. Copy the output, do not guess it.
- Show about 28 letters a line and nine lines at most. Smaller type cannot be read on a phone.
- Use a real recording or screenshot in `screen`. Cover names, addresses, keys and passwords with `blur` before anything else.
- `chat`, `arena` and `agent` are drawn. If the words were made up, say so in `source`. Never show an invented answer as if a named AI gave it.
- `security` shows what a trick looks like from the victim's side. Do not add steps that would help somebody attack.
- No company logos. Name a tool in plain letters.
- Prices, speeds and dates change. Check them on the maker's own page and put that page in `source`.
