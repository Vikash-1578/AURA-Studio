# Toon: cartoon stories with characters that act and speak

For children's channels, moral tales and funny shorts. Everything is drawn in code: no picture files, no Blender, no graphics card. A scene names a place, a paint and a cast. Any character can do any action, wear any face and speak in any place, so the first hundred parts below mix freely.

It stands on [papercraft](../papercraft/README.md). Install papercraft first and run its `setup`. `speak` also needs the local Kokoro voice, see `requirements-voice.txt`.

```
python aura.py toon parts
python aura.py toon still toon/examples/story.json renders/story.jpg
python aura.py toon speak toon/examples/story.json renders/story
python aura.py toon render renders/story/brief.json renders/story.mp4 --voice renders/story/voice.wav
```

`speak` says every line with a local voice, moves the story so that lines never overlap, and gives each mouth the loudness of its own line. With a voice from anywhere else, put the lines' `t` and `end` in the brief and run `python aura.py toon lips brief.json voice.wav new.json`.

## A scene

```json
{"style": "play", "start": 0, "end": 5, "place": "courtyard", "skin": "gouache flat", "title": ["खीर किसकी?", "कोको की कहानी"],
 "cast": [{"who": "koko", "x": 310, "voice": "hm_psi", "pitch": 1.3,
           "do": [{"t": 0, "act": "walk", "to": 540, "end": 1.5}, {"t": 1.5, "act": "eat"}],
           "feel": [{"t": 0, "face": "smile"}, {"t": 3, "face": "shock"}],
           "say": [{"t": 1.6, "end": 3, "text": "वाह! दादी की खीर!"}]}],
 "camera": [{"t": 1, "over": 2, "zoom": 1.15}], "cut": {"type": "iris", "over": 0.8}}
```

| Key | Meaning |
|---|---|
| `x`, `y`, `size` | Where the feet stand and how big. The frame is 1080 by 1920; the ground is `y` 1590. A larger `y` is nearer |
| `do` | Actions in order of time. `to` walks to an x. `stand` is always there |
| `feel` | Faces in order of time. Without one, the action brings its own |
| `say` | Lines, with `t`, `end` and `text`. `language` is `hi` unless you give `en-us` |
| `face`, `look` | `face` 1 or -1 turns the body right or left; `look` from -1 to 1 turns only the head |
| `voice`, `pitch` | A Kokoro speaker, and how high it sounds, from 0.7 to 1.6 |
| `skin` | The paint for a scene, or for the film at the top of the brief. Left out, it is `soft` |
| `cut` | `cut`, `iris`, `fade`, `zoom`, or a papercraft cut |

## Paints

`gouache flat` (सपाट गाढ़ा रंग), `watercolour wash` (पानी वाला रंग), `child crayon` (बच्चे का क्रेयॉन), `cut-line sticker` (स्टिकर), `torch-lit silhouettes` (टॉर्च की परछाईं).

## Characters

`koko` (कोको बंदर), `chiku` (चीकू हाथी), `pip` (पिप चिड़िया), `golu` (गोलू), `guddi` (गुड्डी), `dadi` (दादी), `dada` (दादा), `kisan` (किसान), `gauri` (गौरी गाय), `mithu` (मिट्ठू तोता).

## Faces

`talk` (बोलना), `whisper` (फुसफुसाना), `shout` (चिल्लाना), `sing` (गाना), `laugh` (हँसना), `belly laugh` (पेट पकड़कर हँसना), `smile` (मुस्कान), `shy smile` (शर्मीली मुस्कान), `cry` (रोना), `single tear` (एक आँसू), `angry` (गुस्सा), `sulk` (रूठना), `proud` (गर्व), `afraid` (डर), `shock` (झटका), `surprise` (हैरानी), `confused` (उलझन), `thinking` (सोचना), `sudden idea` (आइडिया), `bored` (ऊबना), `yawn` (जम्हाई), `dizzy` (चक्कर), `sneeze` (छींक), `taste good` (स्वादिष्ट), `taste bad` (बेस्वाद), `blink` (पलक झपकाना), `wink` (आँख मारना), `eye roll` (आँख घुमाना), `blush` (लजाना), `love` (प्यार).

## Actions

`walk` (चलना), `tired walk` (थकी चाल), `sneak` (दबे पाँव), `tiptoe` (पंजों पर), `run` (दौड़ना), `skip` (उछलती चाल), `hop` (फुदकना), `jump` (कूदना), `climb` (चढ़ना), `crawl` (रेंगना), `swim` (तैरना), `fly` (उड़ना), `swing` (झूला), `ride a cycle` (साइकिल), `push` (धकेलना), `pull` (खींचना), `lift heavy` (भारी उठाना), `carry on head` (सिर पर मटका), `throw` (फेंकना), `kick a ball` (गेंद मारना), `dig` (खोदना), `water plants` (पौधे सींचना), `sweep` (झाड़ू), `eat` (खाना), `drink` (पीना), `sleep` (सोना), `wave` (हाथ हिलाना), `clap` (ताली), `dance` (नाचना), `fall and get up` (गिरना और उठना).

## Places

`mud house` (मिट्टी का घर), `thatched hut` (फूस की झोपड़ी), `courtyard` (आँगन), `kitchen with chulha` (चूल्हे वाली रसोई), `bedroom` (सोने का कमरा), `rooftop at night` (रात की छत), `cowshed` (गौशाला), `well` (कुआँ), `hand pump` (चापाकल), `pond` (तालाब), `river bank` (नदी किनारा), `wheat field` (गेहूँ का खेत), `mustard field` (सरसों का खेत), `mango orchard` (आम का बाग), `banyan square` (बरगद का चौक), `village lane` (गाँव की गली), `wooden bridge` (लकड़ी का पुल), `bus stop` (बस स्टॉप), `railway station` (रेलवे स्टेशन), `school building` (स्कूल), `classroom` (कक्षा), `playground` (खेल का मैदान), `weekly market` (हाट बाज़ार), `sweet shop` (मिठाई की दुकान), `tea stall` (चाय की दुकान).

## For children

- Keep frights gentle and show no copyable danger.
- Movement should tell the story. Leave out what only distracts.
- YouTube turns comments off on videos made for kids, so do not ask for one.
- Change the paint, place and cast from film to film. A channel of look-alike videos can lose its earnings.

To add a character, copy one in `cast.js`, change its measurements and colours, and add its name to `parts.json`.
