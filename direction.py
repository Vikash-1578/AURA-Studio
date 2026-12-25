"""Render Hindi narration cues offline, keeping generated takes for review."""
import json
import os
from pathlib import Path
import tempfile

import voice
from voice_edit import ff, write

# Voice design hint for VoxCPM2, tempo factor, relative emphasis in dB
MODES = {
    "neutral": ("calm and conversational", 1, 0),
    "curious": ("curious with a questioning finish", 1.02, 0),
    "suspense": ("quiet, restrained tension", .92, -1.5),
    "reveal": ("confident with a clear emphasis", .97, 1.2),
}


def validate(cues):
    if not isinstance(cues, list) or not 1 <= len(cues) <= 30:
        raise ValueError("Expected 1–30 cues")
    for i, cue in enumerate(cues, 1):
        if (not isinstance(cue, dict) or set(cue) != {"text", "delivery", "pause_ms"}
                or not isinstance(cue["text"], str) or not cue["text"].strip()
                or len(cue["text"]) > 300 or not isinstance(cue["delivery"], str)
                or cue["delivery"] not in MODES or type(cue["pause_ms"]) is not int
                or not 0 <= cue["pause_ms"] <= 5000):
            raise ValueError(f"Invalid direction cue {i}")


def render(engine, script, folder, *, selector=None):
    import numpy as np
    dest = Path(folder).absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError("Choose a new output folder")
    cues = script if isinstance(script, list) else json.loads(Path(script).read_text(encoding="utf-8-sig"))
    validate(cues)
    os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    try:
        model = voice.load_model(engine) if selector is None else None
    except ImportError as exc:
        raise ValueError("Missing speech dependency: " + str(exc)) from exc
    dest.parent.mkdir(parents=True, exist_ok=True)
    chunks, timeline, cursor, rate = [], [], 0, None
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        out = Path(temp)/"takes"
        out.mkdir()
        for i, cue in enumerate(cues, 1):
            hint, tempo, gain = MODES[cue["delivery"]]
            style = "Warm male Hindi documentary narrator, " + hint if engine == "voxcpm2" else None
            raw = out/f"line-{i:02}.wav"
            if selector is None:
                samples, hz = voice.synth(engine, cue["text"].strip(), "hi", style=style, model=model)
                voice.export(samples, hz, raw)
            else:
                hz = selector.pick(i, cue, style, raw)
            if rate is not None and rate != hz:
                raise ValueError("Inconsistent sample rate")
            rate = int(hz)
            buf = ff(["-i", str(raw), "-af", f"atempo={tempo}", "-f", "f32le", "-"]).stdout
            audio = np.frombuffer(buf, dtype="<f4").astype(float)
            active = np.flatnonzero(abs(audio) > .004)
            if not active.size:
                raise ValueError("Empty cue")
            pad = int(.045*rate)
            audio = audio[max(0,active[0]-pad):active[-1]+pad+1]
            fade = min(int(.004*rate), len(audio)//2)
            if fade:
                audio[:fade] *= np.linspace(0,1,fade)
                audio[-fade:] *= np.linspace(1,0,fade)
            gap = round(rate*cue["pause_ms"]/1000)
            chunks.extend([audio*10**(gain/20), np.zeros(gap)])
            timeline.append(dict(**cue, start_frame=cursor, end_frame=cursor+len(audio),
                                 tempo=tempo, gain_db=gain, take=raw.name))
            cursor += len(audio)+gap
            if cursor > rate*120:
                raise ValueError("Split scripts longer than 120 seconds")
        mix = np.concatenate(chunks)
        write(out/"directed.wav", np.rint(mix*(.85*32767/np.max(abs(mix)))), rate)
        result = dict(engine=engine, rate=rate, seconds=cursor/rate, cues=timeline)
        if selector is not None:
            result["quality"] = selector.save(out)
        (out/"timeline.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
        out.rename(dest)
    return result
