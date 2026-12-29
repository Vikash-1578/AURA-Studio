"""The bed under a reel: slow chords, plucks and a low pulse made here, plus the sounds of each cut."""
from pathlib import Path
import subprocess

import numpy as np

from papercraft import sound

RATE = 48000
MOODS = {
    "mystery": dict(beat=60/66, gain=.5, plucks=(0, None, 3, None, 4, None, 2, None), pulse=(0,),
                    chords=((38, 45, 50, 53, 57), (34, 41, 50, 53, 58), (43, 50, 55, 58, 62), (33, 45, 49, 52, 57))),
    "business": dict(beat=60/88, gain=.42, plucks=(0, 2, 3, 4, 3, 2, 4, 3), pulse=(0, 2),
                     chords=((45, 52, 57, 60, 64), (41, 48, 57, 60, 65), (48, 55, 60, 64, 67), (43, 50, 59, 62, 67))),
}


def score(seconds, mood):
    rules, n = MOODS[mood], int(seconds*RATE)
    out, beat, bar = np.zeros(n), rules["beat"], 0
    hz = lambda key: 440*2**((key-69)/12)
    while bar*4*beat < seconds:
        chord, start = rules["chords"][bar % 4], int(bar*4*beat*RATE)
        long = min(int(4*beat*RATE*1.15), n-start)
        if long < RATE//10:
            break
        t = np.arange(long)/RATE
        shape = np.minimum(1, t/.6)*np.minimum(1, (t[-1]-t)/.5)
        for key in chord:
            w = 2*np.pi*hz(key)*t
            out[start:start+long] += shape*(np.sin(w)+.35*np.sin(1.003*w+1)+.12*np.sin(2*w))*(.05 if key > 50 else .075)
        for i, note in enumerate(rules["plucks"]):
            a = start+int(i*beat/2*RATE)
            l = min(int(1.1*RATE), n-a)
            if note is not None and l > 0:
                z, f = np.arange(l)/RATE, hz(chord[note]+12)
                out[a:a+l] += .075*np.exp(-z*4.2)*(np.sin(2*np.pi*f*z)+.3*np.sin(4*np.pi*f*z)*np.exp(-z*5))*np.minimum(1, z/.006)
        for i in rules["pulse"]:
            a = start+int(i*beat*RATE)
            l = min(int(.5*RATE), n-a)
            if l > 0:
                z = np.arange(l)/RATE
                out[a:a+l] += .2*np.exp(-z*8)*np.sin(2*np.pi*(48*z+3.2*(1-np.exp(-z*22))))
        bar += 1
    return out*rules["gain"]


def mix(spec, voice, output, mood="mystery"):
    seconds = spec["seconds"]
    n = int(seconds*RATE)
    bed = np.zeros(n)
    heard = list(spec["cues"])
    for j, (a, b) in enumerate(zip(spec["shots"], spec["shots"][1:])):
        heard.append(("whoosh", b["a"]-.14, .16 if j % 2 else .11, .32))
    for o in spec["titles"]:
        heard.append(("slap", o["t"]+.12, .6, None) if o.get("kind") == "stamp" else ("tick", o["t"], .3, None))
    for said, _, _ in spec["end"]["buttons"]:
        heard += [("tick", said, .75, None), ("slap", said, .25, None)]
    for j, (kind, t, gain, over) in enumerate(heard):
        x = sound.make(kind, over, j+1)
        i = max(0, int(t*RATE))
        x = x[:max(0, n-i)]
        bed[i:i+len(x)] += x*gain
    v = sound._read(voice, seconds)
    v = np.pad(v, (0, max(0, n-len(v))))[:n]
    level = np.convolve(np.abs(v), np.ones(9600)/9600, "same")
    out = v/max(1e-9, np.abs(v).max())*.8+(bed*.42+score(seconds, mood))*(1-.5*np.clip(level/.05, 0, 1))
    fade = int(.5*RATE)
    out[-fade:] *= np.linspace(1, 0, fade)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", "-", "-af", "loudnorm=I=-14:TP=-1.5:LRA=9",
                    "-ar", str(RATE), "-ac", "2", str(output)], input=(out/np.abs(out).max()*.95).astype("<f4").tobytes(), check=True, timeout=300)
    return Path(output)
