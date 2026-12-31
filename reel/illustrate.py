"""AURA illustration jobs: script, deterministic local generation, or agent handoff."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile

import fieldwork
from reel import casting, plan
from reel.continuity import Continuity, condition

RULES = [
    ("chorus", ["synchronized", "in unison", "एक साथ चमकते"]),
    ("answer", ["response signal", "reply flash", "जवाब में चमकती"]),
    ("rhythm", ["rhythm", "pulse pattern", "चमकने का ढंग", "लय", "धड़कन"]),
    ("reaction", ["chemical reaction", "रासायनिक क्रिया"]),
    ("beacon", ["light signal", "रोशनी एक इशारा", "signal light"]),
]
STYLE = "Editorial gouache with fine etched detail, deep teal shadows and luminous warm highlights"


def script_cues(brief):
    """A script-only preview does not drop its last sentence."""
    beats = brief.get("beats")
    if not isinstance(beats, list) or not 1 <= len(beats) <= 30:
        raise ValueError("Supply --voice or a list of 1-30 script beats")
    t, spoken = 0., []
    for beat in beats:
        if not isinstance(beat, dict) or not isinstance(beat.get("text"), str) or not beat["text"].strip():
            raise ValueError("Each beat needs text")
        length = beat.get("seconds", 2.5)
        if not isinstance(length, (int, float)) or not .7 <= length <= 3.2:
            raise ValueError("Use 0.7 to 3.2 seconds per beat")
        spoken.append(dict(text=beat["text"], start=t, end=t+length))
        t += length
    return spoken+[dict(text="", start=t, end=t)]


def jobs(brief, spoken):
    lines = plan(spoken)
    if not 1 <= len(lines) <= 30:
        raise ValueError("Need 1-30 visual cues followed by an ending")
    style = brief.get("art_style", STYLE)
    topic = brief.get("topic") or lines[0]["text"]
    directions = brief.get("directions", {})
    if not isinstance(topic, str) or not isinstance(style, str) or not isinstance(directions, dict):
        raise ValueError("Use text for topic/style and an object for directions")
    out = []
    for row in lines:
        i, text = row["line"], row["text"]
        if not .7 <= row["seconds"] <= 3.2:
            raise ValueError(f"Split or retime line {i} before illustrating")
        detail = casting.hits(text, ["inside", "close-up", "अंग", "सूक्ष्म", "अंदर"])
        treatment = next((k for k, terms in RULES if casting.hits(text, terms)), None)
        if casting.hits(text, ["not", "never", "नहीं"]):
            treatment = None
        framing = "macro detail" if detail else ["establishing view", "intimate portrait", "low angle"][i%3]
        look = "scope" if treatment in ("rhythm", "reaction", "beacon", "answer") else "loupe" if detail else "photo"
        direction = directions.get(str(i), {})
        if not isinstance(direction, dict) or direction.get("look", look) not in casting.PLATE_LOOKS:
            raise ValueError(f"Invalid direction on line {i}")
        if direction.get("literal"):
            treatment = None
        subject = direction.get("visual") or text
        prompt = (f"{topic}. {subject}. {framing}. {style}. Original vertical illustration, 9:16, "
                  "central subject above lower quarter, natural proportions, no text or logo.")
        seed = int(hashlib.sha256(f"{i}/{prompt}".encode()).hexdigest()[:8], 16)
        out.append(dict(row, prompt=prompt, seed=seed, motion=treatment, look=direction.get("look", look),
                        target=f"{i:02d}.png"))
        condition(brief, direction, out[-1])
    # Preserve meaningful framing. Only introduce mounting or panorama when needed.
    for i, job in enumerate(out):
        if i >= 2 and out[i-1]["look"] == out[i-2]["look"] == job["look"]:
            if "look" not in directions.get(str(i+1), {}):
                job["look"] = "print" if job["look"] != "print" else "panorama"
    for replacement in ("print", "panorama", "photo"):
        looks = [j["look"] for j in out]
        if len(set(looks)) >= min(3, len(out)):
            break
        if replacement in looks:
            continue
        available = [i for i, look in enumerate(looks)
                     if looks.count(look) > 1 and "look" not in directions.get(str(i+1), {})]
        if available:
            out[available[-1]]["look"] = replacement
    return out


class RejectedImage(ValueError):
    """The model withheld the image. Never save or score this candidate."""


def local_generator(model):
    """Only load an explicitly supplied trusted local diffusers directory."""
    import torch
    from diffusers import AutoPipelineForText2Image
    model = Path(model).resolve()
    if not (model/"model_index.json").is_file():
        raise ValueError("Expected an installed local Diffusers model directory")
    gpu = torch.cuda.is_available()
    variant = "fp16" if next(model.glob("*/*.fp16.safetensors"), None) else None
    pipe = AutoPipelineForText2Image.from_pretrained(
        str(model), local_files_only=True, use_safetensors=True, variant=variant,
        torch_dtype=torch.float16 if gpu else torch.float32)
    if gpu:
        pipe.enable_model_cpu_offload()
    def create(job, path):
        result = pipe(prompt=job["prompt"], negative_prompt=job.get("negative_prompt"), height=960, width=544, num_inference_steps=25,
                      generator=torch.Generator(device="cpu").manual_seed(job["seed"]))
        if getattr(result, "nsfw_content_detected", None) and any(result.nsfw_content_detected):
            raise RejectedImage(f"Model rejected artwork on line {job['line']}")
        result.images[0].save(path)
    return create


def export(brief, spoken, output, art=None, model=None, prompts_only=False, variants=1):
    if variants not in (1, 2, 3) or (variants > 1 and not model):
        raise ValueError("Variants require a local model and a count of 1 to 3")
    if sum(map(bool, (art, model, prompts_only))) > 1:
        raise ValueError("Choose only one artwork provider")
    queue = jobs(brief, spoken)
    dest = Path(output).resolve()
    if dest.exists():
        raise ValueError("Choose a fresh output folder")
    dest.parent.mkdir(parents=True, exist_ok=True)
    manifest = {k: brief[k] for k in ("channel", "for", "captions", "mood") if k in brief}
    if "firefly_views" in brief:
        manifest["firefly_views"] = brief["firefly_views"]
    manifest.update(assets=[], jobs=queue)
    generator = vision = None
    used = set()
    continuity = Continuity()
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        folder = Path(tmp)/"art"
        folder.mkdir()
        for job in ([] if prompts_only else queue):
            i = job["line"]
            file = folder/job["target"]
            if job["motion"]:
                from reel.light_art import paint
                file = file.with_suffix(".mp4")
                paint(file, job["motion"], job["seconds"], job["seed"])
                origin = "AURA motion illustration / "+job["motion"]
            elif art:
                source = fieldwork.local(Path(art).resolve(), job["target"])
                fieldwork.readable(source)
                shutil.copyfile(source, file)
                origin = "Agent illustration / "+job["target"]
            elif model:
                if generator is None:
                    generator = local_generator(model)
                if variants == 1 and "continuity" not in job:
                    generator(job, file)
                else:
                    from reel.vision import Vision
                    import cv2
                    if vision is None:
                        vision = Vision()
                    target = vision.prompt(job["prompt"])
                    scores, metrics = [], {}
                    for n in range(variants):
                        seed = (job["seed"]+n) % (2**32)
                        candidate = Path(tmp)/f"v{n}.png"
                        try:
                            generator(dict(job, seed=seed), candidate)
                        except RejectedImage:
                            job.setdefault("withheld_seeds", []).append(seed)
                            continue
                        im = cv2.imread(str(candidate))
                        if im is None or cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).std() < 6:
                            continue
                        embedding = vision.encode(im)
                        rank = cosine = float(embedding@target)
                        if "continuity" in job:
                            try:
                                rank, evidence, anchor = continuity.rank(vision, job, im, embedding, cosine)
                            except ValueError as error:
                                job.setdefault("excluded", []).append(dict(seed=seed, reason=str(error)))
                                continue
                            metrics[seed] = (evidence, anchor)
                        scores.append((rank, seed, candidate))
                    if not scores:
                        raise ValueError(f"No usable output on line {i}")
                    score, seed, winner = max(scores)
                    if metrics:
                        evidence, anchor = metrics[seed]
                        continuity.anchors.setdefault(job["continuity"], anchor)
                        job.update(chosen_seed=seed, cosine=evidence["prompt"],
                                   scores=[dict(seed=b, **metrics[b][0]) for _, b, _ in scores])
                    else:
                        job.update(chosen_seed=seed, cosine=score,
                                   scores=[dict(seed=b, cosine=a) for a, b, _ in scores])
                    shutil.copyfile(winner, file)
                origin = "Local generation / "+Path(model).name
            else:
                raise ValueError(f"Line {i} needs --model or --art. Use --prompts-only to export the jobs.")
            asset = dict(file=file.name, sha256=fieldwork.digest(file), tags=[job["text"]], cue=i,
                         heading=f"Illustration {i}", kind="illustration", origin=origin,
                         credit=brief["channel"], license="Original illustration", look=job["look"])
            if job["motion"]:
                asset.update(movie=True, reviewed_seconds=job["seconds"])
            check = casting.inspect(folder, asset)
            if check["duration"] is not None and check["duration"]+.001 < job["seconds"]:
                raise ValueError(f"Short render on line {i}")
            if asset["sha256"] in used:
                raise ValueError(f"Duplicate artwork on line {i}")
            used.add(asset["sha256"])
            manifest["assets"].append(asset)
        name = "jobs.json" if prompts_only else "library.json"
        (folder/name).write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf8")
        folder.rename(dest)
    imported = sum(a["origin"].startswith("Agent") for a in manifest["assets"])
    return dict(file=str(dest/name), generated=len(used)-imported, imported=imported, review="Inspect artwork, identity, facts and rights")
