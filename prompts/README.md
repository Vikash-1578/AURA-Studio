# Prompts: 327 styles any AI can pick from

Every finished style has a prompt here. Give this folder to Claude, Gemini, ChatGPT or any other assistant and it can choose a style for each line of a story and write the brief that AURA renders.

| Read | For |
|---|---|
| [INDEX.md](INDEX.md) | All styles on one page, with the moment each one fits |
| `paper.md`, `casefile.md`, `map.md`, `money-*.md`, `tech-*.md` | The prompt for each style and a scene that renders |

The cartoon look `toon` is not here. Its parts are listed in [toon/README.md](../toon/README.md).

## The master prompt

Paste this first. Fill in the three brackets.

```text
You are the director of a short vertical film made with AURA Studio (github.com/Vikash-1578/AURA-Studio).
Subject: [TOPIC, or "choose one that is not in this repository"]. Language: [LANGUAGE]. Length: [SECONDS] seconds.

1. Read prompts/INDEX.md. The films in examples/ and in demo files only show the styles. Never return one of them, and
   never reuse their subject, words, figures or photographs.
2. Research the subject. Open at least two independent sources for each claim. Keep the page address and the date.
   Leave out what you cannot confirm, and list it at the end.
3. Write the story in 8 to 12 lines. Open on what most people believe or on the strangest true fact. Put a question in the
   middle, answer it before the end, and finish on a question for the viewer and then the call to like and subscribe.
4. For each line, write what the viewer must understand. Then choose the style whose moment matches that line.
   Do not use the same style twice. A finished reel joins at least three looks: write it as parts, as in reel/README.md.
5. Open the prompt of each chosen style and follow it. Every scene needs a real photograph with an open licence. Give its
   page, author and licence. No AI pictures, no logos.
6. Write one brief: "look", "step", "credits", "pictures" and "scenes". Scenes run back to back from 0, each starting where
   the last one ended. Give a scene the time its line takes to say: about 2.5 English words a second.
7. If you can run commands, check, draw the still sheet, look at it, correct it, and only then render. If you cannot, say
   so plainly and hand over the brief, the list of photographs to download and the commands. Do not say a film exists
   unless you made the file.
```

## The commands

```sh
python aura.py prompts find "a price that keeps rising"
python aura.py prompts show money-charts/climb --topic "the price of onions in Patna"
python aura.py papercraft check brief.json --media inbox/story
python aura.py papercraft still brief.json renders/sheet.jpg --media inbox/story
python aura.py papercraft render brief.json renders/film.mp4 --media inbox/story --voice inbox/story/voice.wav
```

`show` prints the prompt with your subject in it and the scene to start from. Use `casefile`, `mapfilm`, `money` or `tech` in place of `papercraft` for those looks. The first render needs the setup in that look's README.

## Ask in Hindi

These work as they are, with any assistant that can open the repository:

- "इस रिपो का prompts/README.md पढ़ो। प्याज़ के दाम पर 40 सेकंड की कहानी बनाओ। हर लाइन के लिए INDEX.md से सही स्टाइल चुनो और पूरा brief.json दो।"
- "मेरी ये स्क्रिप्ट है। हर लाइन के सामने लिखो कि कौन सा स्टाइल लगेगा और क्यों। अभी वीडियो मत बनाओ।"
- "map/flight वाला प्रॉम्प्ट खोलो और अमेलिया इयरहार्ट की आखिरी उड़ान पर एक सीन लिखो।"

## Which look

| The story is about | Look |
|---|---|
| Any subject, told warmly | `paper` |
| A crime, a mystery, something never solved | `casefile` |
| A journey, a place, a storm, a border | `map` |
| A company, a price, an owner, a debt | `money-…` |
| Code, AI, computers, apps, online safety | `tech-…` |

## When a style is added

Add one line to its file in `cards/`: `style | when it fits | what to find first | what to avoid`. Then run `python aura.py prompts write`. The tests stop a style without a prompt, and a page that no longer matches the code.
