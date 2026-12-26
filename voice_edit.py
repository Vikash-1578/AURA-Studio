"""Offline narration mastering and loudness-matched comparisons for AURA WAVs."""
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import wave

TARGET = -18.0
CEILING = -2.0


def ff(args, data=None):
    try:
        return subprocess.run(["ffmpeg", "-hide_banner", "-nostdin", "-nostats", *args],
                              input=data, capture_output=True, check=True, timeout=120)
    except subprocess.CalledProcessError as exc:
        raise ValueError("FFmpeg failed: " + exc.stderr.decode(errors="replace")[-350:]) from exc
    except subprocess.TimeoutExpired as exc:
        raise ValueError("Voice processing timed out") from exc


def measure(path):
    log = ff(["-i", str(path), "-af",
              "silencedetect=n=-40dB:d=0.14,loudnorm=I=-18:TP=-2:LRA=9:print_format=json",
              "-f", "null", "-"]).stderr.decode(errors="replace")
    report = json.JSONDecoder().raw_decode(log[log.rindex("{"):])[0]
    loudness, peak = float(report["input_i"]), float(report["input_tp"])
    if not all(map(math.isfinite, (loudness, peak))):
        raise ValueError("No measurable narration")
    spans = re.findall(r"silence_start: ([0-9.]+).*?silence_end: ([0-9.]+)", log, re.S)
    return dict(lufs=loudness, true_peak_dbtp=peak, pauses=[[float(a),float(b)] for a,b in spans])


def pcm(path):
    import numpy as np
    with wave.open(str(path),"rb") as src:
        rate = src.getframerate()
        n = src.getnframes()
        if (src.getnchannels() != 1 or src.getsampwidth() != 2 or not 16000 <= rate <= 48000
                or not rate <= n <= 120*rate):
            raise ValueError("Expected 1–120 seconds of mono PCM16 WAV at 16–48 kHz")
        data = np.frombuffer(src.readframes(n),dtype="<i2")
        if len(data) != n:
            raise ValueError("Truncated input")
        return data, rate


def write(path, data, rate):
    with wave.open(str(path),"wb") as dst:
        dst.setparams((1,2,rate,0,"NONE","NONE"))
        dst.writeframes(data.astype("<i2").tobytes())


def pace(data, rate, pauses, maximum):
    import numpy as np
    pieces, edits, cursor = [], [], 0
    for a,b in pauses:
        if a < .05 or b >= len(data)/rate-.05 or b-a <= maximum+.08:
            continue
        left, right = round((a+maximum/2)*rate), round((b-maximum/2)*rate)
        fade = round(.005*rate)
        before = data[cursor:left].copy()
        before[-fade:] = before[-fade:]*np.linspace(1,0,fade)
        pieces.extend([before, data[right:right+fade]*np.linspace(0,1,fade)])
        cursor = right+fade
        edits.append(dict(start=a, original_s=round(b-a,3), kept_s=maximum))
    pieces.append(data[cursor:])
    return np.concatenate(pieces).astype("<i2"), edits


def tone(data, rate, preset):
    import numpy as np
    size = int(.04*rate)
    blocks = data[:len(data)//size*size].reshape(-1,size)
    power = (abs(np.fft.rfft(blocks*np.hanning(size)))**2).sum(axis=0)
    hz = np.fft.rfftfreq(size,1/rate)
    def band(lo,hi):
        return float(power[(hz>=lo)&(hz<hi)].sum())
    ratio = 10*math.log10((band(2500,5000)+1)/(band(100,1000)+1))
    presence = 2.7 if ratio < -20 else 1.0
    warm, cut, freq, attack = (1.0,-1.5,420,12) if preset == "veriova" else (0,-1.8,285,8)
    if preset == "biz-blitz":
        presence += .6
    filters = ["aformat=sample_fmts=fltp","highpass=f=62:p=2",
               f"equalizer=f=140:t=q:w=1:g={warm}",
               f"equalizer=f={freq}:t=q:w=1.05:g={cut}",
               f"equalizer=f=3250:t=q:w=0.82:g={presence}",
               f"acompressor=threshold=0.1:ratio=2.3:attack={attack}:release=125:knee=3:detection=rms"]
    return filters, dict(presence_ratio_db=round(ratio,2),presence_boost_db=presence,
                         low_mid_hz=freq,low_mid_db=cut,warmth_db=warm)


def sweeten(source, target, preset):
    """Apply only the channel tone chain, keeping pacing, timing and length identical."""
    if preset not in ("veriova","biz-blitz"):
        raise ValueError("Unknown preset")
    source, target = Path(source), Path(target)
    if target.exists() or target.is_symlink():
        raise ValueError("Choose a new processed filename")
    data, rate = pcm(source)
    filters, settings = tone(data, rate, preset)
    ff(["-i",str(source),"-af",",".join(filters),"-c:a","pcm_s16le",str(target)])
    processed, after = pcm(target)
    if after != rate or len(processed) != len(data):
        raise ValueError("Voice processing changed the take length")
    settings["peak_dbfs"] = round(20*math.log10(max(1, abs(processed).max())/32768), 2)
    return settings


def master(source, destination, preset="veriova", keep_pauses=False):
    if preset not in ("veriova","biz-blitz"):
        raise ValueError("Unknown preset")
    if not shutil.which("ffmpeg"):
        raise ValueError("FFmpeg required")
    try:
        import numpy as np
    except ImportError as exc:
        raise ValueError("Install NumPy to process voice") from exc
    source, dest = Path(source).resolve(), Path(destination).absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError("Choose a new output directory")
    if source.suffix.lower() != ".wav" or not source.is_file():
        raise ValueError("Supply a local WAV file")
    try:
        data, rate = pcm(source)
    except (wave.Error, EOFError) as exc:
        raise ValueError("Invalid WAV") from exc
    original = measure(source)
    paced, edits = pace(data,rate,[] if keep_pauses else original["pauses"],
                        .55 if preset=="veriova" else .4)
    filters, settings = tone(paced,rate,preset)
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        folder = Path(tmp)
        export = folder/"export"
        export.mkdir()
        edited = export/"processed.wav"
        write(folder/"paced.wav",paced,rate)
        gain = TARGET-original["lufs"]+2
        for _ in range(4):
            chain = filters+[f"volume={gain}dB","aresample=192000",
                             "alimiter=limit=0.75:attack=5:release=75:level=false:latency=true",
                             f"aresample={rate}"]
            ff(["-y","-i",str(folder/"paced.wav"),"-af",",".join(chain),
                "-c:a","pcm_s16le",str(edited)])
            processed = measure(edited)
            if abs(TARGET-processed["lufs"]) <= .15:
                break
            gain += TARGET-processed["lufs"]
        if processed["true_peak_dbtp"] > CEILING or abs(processed["lufs"]-TARGET) > .5:
            raise ValueError("Master missed peak or loudness tolerance. Review input dynamics.")
        matched = []
        stats = []
        reference = min(original["lufs"], processed["lufs"]) - max(
            0, original["true_peak_dbtp"]-CEILING, processed["true_peak_dbtp"]-CEILING)
        for file, info in [(source,original),(edited,processed)]:
            audio, _ = pcm(file)
            scaled = np.rint(audio*10**((reference-info["lufs"])/20)).astype("<i2")
            part = folder/f"part-{len(matched)}.wav"
            write(part,scaled,rate)
            stats.append(measure(part))
            matched.append(scaled)
        difference = abs(stats[0]["lufs"]-stats[1]["lufs"])
        if difference > .2:
            raise ValueError("A/B loudness match exceeded 0.2 LU")
        gap = round(.8*rate)
        write(export/"comparison.wav",np.concatenate(
            [matched[0],np.zeros(gap,dtype="<i2"),matched[1]]),rate)
        result = dict(preset=preset,rate=rate,raw=original,master=processed,eq=settings,
                      pause_edits=edits,raw_seconds=len(data)/rate,master_seconds=len(matched[1])/rate,
                      comparison=dict(order=["raw","processed"],second_starts_s=(len(data)+gap)/rate,
                                      lufs=[s["lufs"] for s in stats],difference_lu=round(difference,3)))
        (export/"report.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
        export.rename(dest)
    return result
