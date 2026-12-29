"""Offline, conservative Hindi take selection. ASR differences are review leads."""
from difflib import SequenceMatcher
import json
import math
from pathlib import Path
import shutil
import unicodedata
import wave

import direction
import voice


def words(text):
    return "".join(c if unicodedata.category(c)[0] in "LMN" else " "
                   for c in unicodedata.normalize("NFC", text.casefold())).split()


def compare(text, heard):
    target, actual = words(text), words(heard)
    if not target:
        raise ValueError("Expected spoken text")
    changes = []
    for kind, a, b, c, d in SequenceMatcher(None, target, actual, autojunk=False).get_opcodes():
        if kind != "equal":
            changes.append(dict(kind={"insert":"extra","delete":"missing","replace":"check"}[kind],
                                expected=target[a:b], heard=actual[c:d], heard_index=c))
    similarity = SequenceMatcher(None, "".join(target), "".join(actual), autojunk=False).ratio()
    retry = (not actual or abs(len(actual)-len(target)) >= max(2, math.ceil(len(target)*.3))
             or similarity < .50)
    return dict(changes=changes, similarity=round(similarity,4), retry=retry)


def acoustic(file):
    import numpy as np
    with wave.open(str(file),"rb") as w:
        rate = w.getframerate()
        if (w.getsampwidth()!=2 or w.getnchannels()!=1 or not 16000<=rate<=48000
                or not rate//10<=w.getnframes()<=120*rate or w.getcomptype()!="NONE"):
            raise ValueError("Expected a local mono PCM16 take, 0.1–120 seconds")
        data = np.frombuffer(w.readframes(w.getnframes()),"<i2").astype(float)/32768
        if len(data)!=w.getnframes():
            raise ValueError("Truncated audio")
    size = rate//50
    rms = np.sqrt(np.mean(data[:len(data)//size*size].reshape(-1,size)**2,axis=1))
    active = np.flatnonzero(rms>.008)
    if not active.size:
        raise ValueError("Silent take")
    gaps = [{"start_s":round((int(a)+1)*size/rate,3),"seconds":round((int(b-a)-1)*size/rate,3)}
            for a,b in zip(active,active[1:]) if (b-a-1)*size>=rate*.8]
    pitches = []
    for k in active[::2]:
        block = data[k*size:(k+2)*size]
        if len(block)<2*size:
            continue
        block = block-block.mean()
        corr = np.correlate(block,block,"full")[len(block)-1:]
        lo, hi = rate//350, rate//75
        lag = lo+np.argmax(corr[lo:hi])
        if corr[0]>0 and corr[lag]>.48*corr[0]:
            pitches.append(rate/lag)
    pitch = round(float(np.median(pitches)),1) if len(pitches)>=5 else None
    return dict(rate=rate, seconds=round(len(data)/rate,3), pauses=gaps, pitch_hz=pitch)


def tail_cut(text, check, pauses):
    n = len(words(text))
    tokens = check["tokens"]
    if n < 4 or len(tokens) < n+3 or not check["retry"]:
        return None
    prefix = " ".join(t["word"] for t in tokens[:n])
    if compare(text,prefix)["similarity"] < .78 or words(prefix)[-1:] != words(text)[-1:]:
        return None
    end = tokens[n-1]["end"]
    for a,b in pauses:
        if (b-a >= .35 and a-.12 <= end <= b+.12 and a >= tokens[n-1]["start"]-.15
                and b <= tokens[n]["end"]+.05):
            return (a+b)/2
    return None


class Selector:
    def __init__(self, source, engine, retries, recognizer, trim_tail=False):
        self.trim_tail = trim_tail
        self.source, self.engine, self.retries = source, engine, retries
        self.asr, self.model, self.rows, self.anchor = recognizer, None, [], None
        self.fixed = None

    def inspect(self, path, text):
        info = acoustic(path)
        segments, _ = self.asr.transcribe(str(path),language="hi",word_timestamps=True,
                                         condition_on_previous_text=False,beam_size=3)
        tokens = [dict(word=w.word.strip(),start=round(float(w.start),3),end=round(float(w.end),3))
                  for s in segments for w in (s.words or [])]
        match = compare(text," ".join(t["word"] for t in tokens))
        pitch = info["pitch_hz"]
        drift = bool(pitch and self.anchor and abs(math.log2(pitch/self.anchor))>.4)
        return dict(file=path.name, **info, **match, tokens=tokens, pitch_shift=drift)

    def pick(self, i, cue, style, raw, speaker=None):
        src = self.source/raw.name
        if src.is_symlink() or not src.is_file():
            raise ValueError("Missing local line WAV")
        candidates = [src]
        checks = [self.inspect(src,cue["text"])]
        for attempt in range(self.retries):
            if not checks[-1]["retry"] and not checks[-1]["pauses"]:
                break
            if self.model is None:
                self.model = voice.load_model(self.engine)
            samples, rate = voice.synth(self.engine,cue["text"],"hi",speaker,style,model=self.model,
                                         **(dict(fixed=self.fixed) if self.fixed else {}))
            take = raw.with_name(f"{raw.stem}-retry-{attempt+1}.wav")
            voice.export(samples,rate,take)
            if rate != checks[0]["rate"]:
                raise ValueError("Retry sample rate mismatch")
            candidates.append(take)
            checks.append(self.inspect(take,cue["text"]))
        if self.trim_tail and all(c["retry"] for c in checks) and checks[0]["seconds"] >= 1:
            import voice_edit
            cut = tail_cut(cue["text"],checks[0],voice_edit.measure(src)["pauses"])
            if cut is not None and cut >= 1:
                take = raw.with_name(f"{raw.stem}-trim.wav")
                data, rate = voice_edit.pcm(src)
                voice_edit.write(take,data[:round(rate*cut)],rate)
                trimmed = self.inspect(take,cue["text"])
                trimmed["cut_seconds"] = cut
                if not trimmed["retry"] and trimmed["similarity"] >= .75:
                    candidates.append(take)
                    checks.append(trimmed)
        best = min(range(len(checks)), key=lambda n: (
            checks[n]["retry"], len(checks[n]["pauses"]), checks[n]["pitch_shift"], -checks[n]["similarity"]))
        selected = checks[best]
        shutil.copyfile(candidates[best],raw)
        if not self.anchor and not selected["retry"]:
            self.anchor = selected["pitch_hz"]
        status = ("unresolved" if selected["retry"] else "review" if
                  selected["changes"] or selected["pauses"] or selected["pitch_shift"]
                  or "cut_seconds" in selected else "matched")
        self.rows.append(dict(line=i, expected=cue["text"], selected=best, status=status, attempts=checks))
        return selected["rate"]

    def save(self,out):
        summary = {status:sum(r["status"]==status for r in self.rows)
                   for status in ("matched","review","unresolved")}
        (out/"quality.json").write_text(json.dumps(dict(summary=summary,lines=self.rows),
                                                 ensure_ascii=False,indent=2),encoding="utf8")
        return summary


def review(source, folder, retries=0, trim_tail=False):
    source = Path(source)
    timeline = json.loads((source/"timeline.json").read_text(encoding="utf-8"))
    engine = timeline["engine"]
    if engine not in ("kokoro","voxcpm2") or retries not in range(4):
        raise ValueError("Invalid engine or retry budget")
    cues = [{k:row[k] for k in ("text","delivery","pause_ms")} for row in timeline["cues"]]
    direction.validate(cues)
    try:
        from faster_whisper import WhisperModel
        asr = WhisperModel("small",device="cpu",compute_type="int8",local_files_only=True,cpu_threads=6)
        return direction.render(engine,cues,folder,profile=timeline.get("voice"),
                                selector=Selector(source,engine,retries,asr,trim_tail))
    except (ImportError,RuntimeError,wave.Error,EOFError) as exc:
        raise ValueError(f"Offline voice check failed: {exc}") from exc
