"""Render Hindi narration cues offline, keeping generated takes for review."""
import json
import math
import os
from pathlib import Path
import re
import tempfile
import wave

import voice
from voice_edit import ff, write

# Voice design hint for VoxCPM2, tempo factor, relative emphasis in dB
MODES = {
    "neutral": ("calm and conversational", 1, 0),
    "curious": ("curious with a questioning finish", 1.02, 0),
    "suspense": ("quiet, restrained tension", .92, -1.5),
    "reveal": ("confident with a clear emphasis", .97, 1.2),
}
PRESETS = ("veriova", "biz-blitz")
STYLE = "Warm male Hindi documentary narrator"
LEVEL_DBFS = -20.0  # spoken level each cue is matched to before its delivery gain
FPS = 30  # video rate the storyboard is timed in
DRIFT = .2  # octaves a line may move from the fixed speaker before it is said again
LEVEL_LIMIT = 12.0  # most a single cue may be moved to reach it


def pronounce(text, table):
    """Respell words the engine reads wrongly. Longest entry wins, case sensitive."""
    if not isinstance(table, dict) or len(table) > 200:
        raise ValueError("Use at most 200 pronunciation entries")
    for word, spoken in sorted(table.items(), key=lambda pair: -len(pair[0])):
        if (not isinstance(word, str) or not isinstance(spoken, str) or not word.strip()
                or not spoken.strip() or not 1 <= len(word) <= 60 or len(spoken) > 120):
            raise ValueError("Map 1-60 characters to 1-120 characters of spoken text")
        pattern = re.escape(word)
        if word[0].isalnum():
            pattern = r"\b" + pattern
        if word[-1].isalnum():
            pattern += r"\b"
        text = re.sub(pattern, lambda _, value=spoken: value, text)
    return text


def speech(engine, profile):
    """Resolve the speaker, style prefix and processing for one channel profile."""
    profile = dict(profile or {})
    if set(profile) - {"speaker", "style", "level", "process", "reference"}:
        raise ValueError("A voice profile takes speaker, style, level, process and reference")
    speaker, style = profile.get("speaker"), profile.get("style")
    if speaker is not None and (not isinstance(speaker, str)
                                or not re.fullmatch("[a-z]{2}_[a-z]+", speaker)):
        raise ValueError("Invalid speaker name")
    if style is not None and (not isinstance(style, str) or not 1 <= len(style.strip()) <= 120):
        raise ValueError("Keep the voice style between 1 and 120 characters")
    if not isinstance(profile.get("level", True), bool):
        raise ValueError("Voice profile level is true or false")
    preset = profile.get("process")
    if preset is not None and preset not in PRESETS:
        raise ValueError("Process with a known channel preset")
    result = dict(speaker=speaker if engine == "kokoro" else None,
                  style=(style or STYLE).strip() if engine == "voxcpm2" else None,
                  level=profile.get("level", True), process=preset)
    if engine == "voxcpm2" and profile.get("reference"):
        voice.reference(profile["reference"])
        result.update(style=None, reference=profile["reference"])
    return result


def steady(make, raw, expected, tries=4):
    """Keep the take closest to the fixed speaker's pitch. Stops at the first good one."""
    import voice_qa
    best = None
    for n in range(tries):
        take = raw.with_name(f"{raw.stem}-try-{n}.wav")
        hz = make(take)
        pitch = voice_qa.acoustic(take)["pitch_hz"]
        off = abs(math.log2(pitch/expected)) if pitch and expected else 0
        if best is None or off < best[0]:
            best = off, take, hz
        if off <= DRIFT:
            break
    best[1].replace(raw)
    for left in raw.parent.glob(f"{raw.stem}-try-*.wav"):
        left.unlink()
    return best[2], round(best[0], 3)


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


def render(engine, script, folder, *, selector=None, profile=None, cache=None):
    import numpy as np
    dest = Path(folder).absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError("Choose a new output folder")
    cues = script if isinstance(script, list) else json.loads(Path(script).read_text(encoding="utf-8-sig"))
    validate(cues)
    voiced = speech(engine, profile)
    os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    model = None
    fixed = voice.reference(voiced["reference"]) if voiced.get("reference") else None
    if fixed:
        import voice_qa
        expected = voice_qa.acoustic(fixed["file"])["pitch_hz"]
        if selector is not None:
            selector.fixed = fixed
    drift = {}
    dest.parent.mkdir(parents=True, exist_ok=True)
    chunks, flats, timeline, reused, cursor, rate = [], [], [], [], 0, None
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        out = Path(temp)/"takes"
        out.mkdir()
        for i, cue in enumerate(cues, 1):
            hint, tempo, gain = MODES[cue["delivery"]]
            style = f"{voiced['style']}, {hint}" if voiced["style"] else None
            raw = out/f"line-{i:02}.wav"
            if selector is None:
                name = None
                if cache:
                    import scene_cache
                    name = scene_cache.take(engine, cue["text"].strip(), voiced["speaker"],
                                            "fixed:"+fixed["digest"] if fixed else style)
                if cache and cache.get(name, raw):
                    reused.append(i)
                    with wave.open(str(raw), "rb") as w:
                        hz = w.getframerate()
                else:
                    try:
                        model = model or voice.load_model(engine)
                    except ImportError as exc:
                        raise ValueError("Missing speech dependency: " + str(exc)) from exc
                    def say(target):
                        extra = dict(fixed=fixed) if fixed else {}
                        samples, hz = voice.synth(engine, cue["text"].strip(), "hi", speaker=voiced["speaker"],
                                                  style=style, model=model, **extra)
                        voice.export(samples, hz, target)
                        return hz
                    if fixed:
                        hz, drift[i] = steady(say, raw, expected)
                    else:
                        hz = say(raw)
                    if cache:
                        cache.put(name, raw)
            else:
                hz = selector.pick(i, cue, style, raw, voiced["speaker"])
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
            # Match every cue to one spoken level so the delivery gain is the only difference.
            level = 0.0
            if voiced["level"]:
                loudness = float(np.sqrt(np.mean(audio**2)))
                if loudness > 0:
                    level = max(-LEVEL_LIMIT, min(LEVEL_LIMIT,
                                                  LEVEL_DBFS-20*math.log10(loudness)))
            gap = round(rate*cue["pause_ms"]/1000)
            if rate % FPS == 0:
                # End every cue on a video frame, so changing one line cannot shift the
                # rounding of the scenes after it.
                audio = np.pad(audio, (0, -(len(audio)+gap) % (rate//FPS)))
            matched = audio*10**(level/20)
            chunks.extend([matched*10**(gain/20), np.zeros(gap)])
            flats.extend([matched, np.zeros(gap)])
            timeline.append(dict(**cue, start_frame=cursor, end_frame=cursor+len(audio),
                                 tempo=tempo, gain_db=gain, level_db=round(level, 2),
                                 take=raw.name))
            cursor += len(audio)+gap
            if cursor > rate*120:
                raise ValueError("Split scripts longer than 120 seconds")
        mix = np.concatenate(chunks)
        write(out/"directed.wav", np.rint(mix*(.85*32767/np.max(abs(mix)))), rate)
        result = dict(engine=engine, rate=rate, seconds=cursor/rate, voice=voiced, cues=timeline)
        if voiced["process"]:
            # Keep the dry take. Shape the evenly levelled speech, then put the delivery
            # emphasis on top, so the compressor cannot flatten the direction.
            import voice_edit
            flat = np.concatenate(flats)
            write(out/"flat.wav", np.rint(flat*(.85*32767/np.max(abs(flat)))), rate)
            eq = voice_edit.sweeten(out/"flat.wav", out/"shaped.wav", voiced["process"])
            shaped, hz = voice_edit.pcm(out/"shaped.wav")
            shaped = shaped.astype(float)
            for row in timeline:
                shaped[row["start_frame"]:row["end_frame"]] *= 10**(row["gain_db"]/20)
            write(out/"directed-processed.wav",
                  np.rint(shaped*(.85*32767/np.max(abs(shaped)))), rate)
            for name in ("flat.wav", "shaped.wav"):
                (out/name).unlink()
            result["processed"] = dict(file="directed-processed.wav",
                                       preset=voiced["process"], eq=eq)
        if fixed:
            # Octaves from the fixed speaker. A line above DRIFT needs a listen.
            result["drift"] = drift
        if cache:
            result["reused_takes"] = reused
        if selector is not None:
            result["quality"] = selector.save(out)
        (out/"timeline.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf8")
        out.rename(dest)
    return result
