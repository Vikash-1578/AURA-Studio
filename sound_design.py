"""Local, deterministic scene effects and narration-led stereo mixing."""
import json
import math
from pathlib import Path
import tempfile
import wave

from voice_edit import ff, measure

RATE = 48000
KINDS = ("impact", "paper", "riser", "sweep", "ratchet", "fan")


def effect(kind, seconds, seed):
    import numpy as np
    if kind not in KINDS or not .05 <= seconds <= 6:
        raise ValueError("Invalid effect or duration")
    count = round(seconds*RATE)
    rng = np.random.default_rng(seed)
    t = np.arange(count)/RATE
    progress = t/seconds
    noise = rng.standard_normal(count)
    def smooth(width):
        return np.convolve(noise, np.ones(width)/math.sqrt(width), mode="same")
    if kind == "impact":
        phase = 2*np.pi*(58*t+3*(1-np.exp(-40*t)))
        signal = np.sin(phase)*np.exp(-7*t)+.35*smooth(8)*np.exp(-42*t)
    elif kind == "ratchet":
        tick = np.mod(t,.048)
        signal = (smooth(3)*.52+np.sin(2*np.pi*tick*1840))*np.exp(-tick*185)
    elif kind == "fan":
        signal = (smooth(60)+.26*smooth(11))*(.9+.1*np.sin(2*np.pi*37*t))*np.sin(np.pi*progress)**.65
    elif kind == "paper":
        texture = smooth(5)-.52*smooth(19)
        folds = np.interp(progress, np.linspace(0,1,42), rng.random(42)**3)
        signal = texture*(.06+folds)*np.sin(np.pi*progress)**.8
    elif kind == "riser":
        signal = (smooth(56)+progress*smooth(10))*progress**2*np.exp(-36*progress**55)
    else:
        signal = smooth(23)*np.exp(-33*(progress-.48)**2)
    signal *= np.clip(np.minimum(t,seconds-t)/.008,0,1)
    return signal/max(1e-9,np.max(abs(signal)))


def stereo(mono, start, end):
    import numpy as np
    if not (-1 <= start <= 1 and -1 <= end <= 1):
        raise ValueError("Pan outside -1..1")
    angle = np.linspace(start+1,end+1,len(mono))*np.pi/4
    return np.column_stack((mono*np.cos(angle),mono*np.sin(angle)))


def duck(voice):
    import numpy as np
    # 10 ms windows, 40 ms lookahead and gradual 240 ms recovery.
    step = RATE//100
    blocks = np.pad(voice,(0,(-len(voice))%step)).reshape(-1,step)
    active = np.sqrt(np.mean(blocks**2,axis=1)) > .012
    amount = np.zeros(len(active))
    for offset in range(-4,25):
        idx = np.flatnonzero(active)+offset
        idx = idx[(idx>=0)&(idx<len(active))]
        amount[idx] = np.maximum(amount[idx], 1-abs(offset)/(5 if offset<0 else 25))
    return 10**(-9*np.interp(np.arange(len(voice)),np.arange(len(amount))*step,amount)/20)


def save(path, data):
    import numpy as np
    if not np.isfinite(data).all() or np.max(abs(data))>1:
        raise ValueError("Invalid stem level")
    with wave.open(str(path),"wb") as w:
        w.setparams((2,2,RATE,0,"NONE","NONE"))
        w.writeframes(np.rint(data*32767).astype("<i2").tobytes())


def read(path, seconds, channels=2, tempo=1):
    import numpy as np
    if not path.is_file() or path.suffix.lower()!=".wav" or path.is_symlink():
        raise ValueError("Expected local WAV")
    if not .8<=tempo<=1.25:
        raise ValueError("Tempo must be 0.8–1.25")
    buf = ff(["-protocol_whitelist","file","-f","wav","-i",str(path),"-t",str(seconds),
              "-af", f"atempo={tempo}" if tempo!=1 else "anull",
              "-ar",str(RATE),"-ac",str(channels),"-f","f32le","-"]).stdout
    return np.frombuffer(buf,"<f4").reshape(-1,channels).astype(float)


def region(start, length, n):
    a = round(start*RATE)
    if a<0 or length<1 or a+length>n:
        raise ValueError("Cue outside mix")
    return slice(a,a+length)


def mix(spec, takes, dest, bed=None):
    import numpy as np
    config = json.loads(Path(spec).read_text(encoding="utf-8-sig"))
    target = Path(dest).absolute()
    if target.exists() or target.is_symlink() or not 1<=config["seconds"]<=60:
        raise ValueError("Use a new directory and 1–60 seconds")
    n = round(config["seconds"]*RATE)
    voice = np.zeros(n)
    fx = np.zeros((n,2))
    previous = 0
    timings = []
    if "directed" not in config and (Path(takes)/"directed.wav").is_file():
        # A recorded directed take must never be silently replaced by flat raw lines.
        raise ValueError("Directed narration present. Re-plan the score against these takes.")
    if "directed" in config:
        track = config["directed"]
        name = track.get("file","directed.wav")
        if name not in ("directed.wav","directed-processed.wav"):
            raise ValueError("Unknown directed narration file")
        x = read(Path(takes)/name,61,1).ravel()
        if any(tempo!=1 for _,tempo in config["lines"]) or np.max(abs(x))<.001:
            raise ValueError("Silent directed audio or double tempo processing")
        loc = region(track["offset"],len(x),n)
        voice[loc] = x*.68/np.max(abs(x))
        for (start,_),end in zip(config["lines"],track["ends"],strict=True):
            if not previous<=start<end<=(loc.stop+1)/RATE:
                raise ValueError("Invalid directed line range")
            timings.append([start,end])
            previous=end
    for i,(start,tempo) in enumerate([] if "directed" in config else config["lines"],1):
        x = read(Path(takes)/f"line-{i:02}.wav",61,1,tempo).ravel()
        loc = region(start,len(x),n)
        if loc.start<previous or np.max(abs(x))<.001:
            raise ValueError("Overlapping or silent narration")
        previous = loc.stop
        voice[loc] = x*.68/np.max(abs(x))
        timings.append([start,loc.stop/RATE])
    for i,(kind,start,duration,level,left,right) in enumerate(config["effects"]):
        if not -60<=level<=0:
            raise ValueError("Effect level outside -60..0 dB")
        x = effect(kind,duration,i+1)
        fx[region(start,len(x),n)] += stereo(x,left,right)*10**(level/20)
    ambience = np.zeros_like(fx)
    if bed:
        ambience = read(Path(bed),config["seconds"])
        if len(ambience)!=n or np.max(abs(ambience))<.0001:
            raise ValueError("Supply a non-silent background covering the mix")
        ambience *= min(.036/np.sqrt(np.mean(ambience**2)), .38/np.max(abs(ambience)))
    gain = duck(voice)
    ambience *= gain[:,None]
    fx *= np.sqrt(gain[:,None])
    for start,duration in config.get("quiet",[]):
        loc = region(start,round(duration*RATE),n)
        ramp = min(960,(loc.stop-loc.start)//2)
        for track in (ambience,fx):
            track[loc] *= np.interp(np.arange(loc.stop-loc.start),[0,ramp,loc.stop-loc.start-ramp,loc.stop-loc.start],[1,0,0,1])[:,None]
    for track in (ambience,fx):
        track[:2400] *= np.linspace(0,1,2400)[:,None]
        track[-12000:] *= np.linspace(1,0,12000)[:,None]
    dialogue = stereo(voice,0,0)
    total = dialogue+ambience+fx
    target.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        out = Path(tmp)/"mix"
        out.mkdir()
        for name,track in [("voice",dialogue),("effects",fx),("background",ambience)]:
            save(out/(name+".wav"),track)
        dry = Path(tmp)/"sum.wav"
        save(dry,total/max(1,np.max(abs(total))/.95))
        master = out/"master.wav"
        boost = -16-measure(dry)["lufs"]
        for _ in range(4):
            ff(["-y","-i",str(dry),"-af",f"volume={boost}dB,aresample=192000,"
                "alimiter=limit=0.76:attack=5:release=90:level=false:latency=true,aresample=48000",
                "-c:a","pcm_s16le",str(master)])
            stats = measure(master)
            if abs(stats["lufs"]+16)<.3:
                break
            boost += -16-stats["lufs"]
        if abs(stats["lufs"]+16)>.5 or stats["true_peak_dbtp"]>-1.5:
            raise ValueError("Master failed loudness or peak checks")
        with wave.open(str(master),"rb") as w:
            if w.getnframes()!=n:
                raise ValueError("Mix duration changed")
        report = dict(seconds=n/RATE,lines=timings,master=stats,rate=RATE,
                      dialogue_source=config["directed"].get("file","directed.wav")
                      if "directed" in config else "raw lines",
                      max_duck_db=round(float(-20*np.log10(gain.min())),2))
        (out/"report.json").write_text(json.dumps(report,indent=2),encoding="utf8")
        out.rename(target)
    return report
