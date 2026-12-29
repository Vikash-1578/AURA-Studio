"""Local-only speech adapters for VoxCPM2 and Kokoro ONNX."""
from hashlib import sha256
import json
from pathlib import Path
import os
import tempfile
import wave

ROOT = Path(__file__).resolve().parent
VOICES = {"hi":"hm_psi", "en-us":"am_michael"}


def load_model(engine):
    if engine == "kokoro":
        from kokoro_onnx import Kokoro
        folder = Path(os.environ.get("AURA_KOKORO_DIR", ROOT/".aura-local/models/kokoro"))
        return Kokoro(str(folder/"kokoro-v1.0.int8.onnx"), str(folder/"voices-v1.0.bin"))
    if engine != "voxcpm2":
        raise ValueError("Unsupported voice engine")
    from voxcpm import VoxCPM
    return VoxCPM.from_pretrained(os.environ.get("AURA_VOXCPM_DIR","openbmb/VoxCPM2"),
                                   local_files_only=True, load_denoiser=False, optimize=False)


def reference(name):
    """A fixed speaker from voices/: the sound, the words said in it, and a digest for the cache."""
    listed = json.loads((ROOT/"voices/voices.json").read_text(encoding="utf-8"))
    path = ROOT/"voices"/str(name)
    if name not in listed or path.is_symlink() or not path.is_file():
        raise ValueError("Unknown fixed voice: " + str(name))
    return dict(file=str(path), text=listed[name]["text"], digest=sha256(path.read_bytes()).hexdigest()[:16])


def synth(engine, text, language, speaker=None, style=None, *, model=None, fixed=None):
    if model is None:
        model = load_model(engine)
    if engine == "kokoro":
        voice = speaker or VOICES[language]
        if voice not in model.get_voices():
            raise ValueError("Voice not installed: " + voice)
        return model.create(text, voice=voice, lang=language)
    if fixed:
        # The same recording is both the speaker and the sentence before this one, so every line
        # is said by one person. A style description would be read aloud here.
        speech = model.generate(text=text, prompt_wav_path=fixed["file"], prompt_text=fixed["text"],
                                reference_wav_path=fixed["file"], inference_timesteps=10,
                                cfg_value=2.0, max_len=600)
        return speech, model.tts_model.sample_rate
    speech = model.generate(text=f"({style}){text}" if style else text,
                            inference_timesteps=10, cfg_value=2.0, max_len=600)
    return speech, model.tts_model.sample_rate


def export(samples, rate, target):
    import numpy as np
    samples = np.asarray(samples, dtype=np.float32).squeeze()
    if (samples.ndim != 1 or not 8000 <= rate <= 96000 or len(samples) < rate//10
            or not np.isfinite(samples).all()):
        raise ValueError("Expected finite mono speech of at least 100 ms")
    peak = float(np.max(np.abs(samples)))
    if peak < 0.0001:
        raise ValueError("Silent narration")
    pcm = np.rint(samples*(.85/peak)*32767).astype("<i2")
    with tempfile.TemporaryDirectory(dir=target.parent) as folder:
        temp = Path(folder)/"audio.wav"
        with wave.open(str(temp),"wb") as out:
            out.setparams((1,2,int(rate),0,"NONE","NONE"))
            out.writeframes(pcm.tobytes())
        if os.name == "nt":
            os.rename(temp,target)
        else:
            os.link(temp,target)
    return dict(output=str(target), rate=int(rate), seconds=round(len(samples)/rate,3))


def narrate(engine, text, output, language="hi", speaker=None, style=None):
    target = Path(output).absolute()
    if target.suffix.lower() != ".wav" or target.exists() or target.is_symlink():
        raise ValueError("Choose a new WAV filename")
    if not text.strip() or len(text) > 300 or language not in VOICES:
        raise ValueError("Provide a 1-300 character line in Hindi or US English")
    if (engine == "kokoro" and style) or (engine == "voxcpm2" and speaker):
        raise ValueError("Use --speaker with Kokoro or --style with VoxCPM2")
    os.environ.update(HF_HUB_OFFLINE="1", TRANSFORMERS_OFFLINE="1")
    try:
        samples, rate = synth(engine, text.strip(), language, speaker, style)
        return dict(engine=engine, **export(samples,rate,target))
    except ImportError as exc:
        raise ValueError("Missing voice dependency: " + str(exc)) from exc
