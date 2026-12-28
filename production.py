"""Local frame-based compositor. Data-only timeline, fixed drawing providers."""
import json
import math
from pathlib import Path
import shutil
import subprocess
import tempfile


def value(track, frame, ease=False):
    from animation import curve, CURVES
    if type(ease) is not bool and ease not in CURVES:
        raise ValueError("Unknown easing")
    if type(track) in (int, float) and math.isfinite(track):
        return track
    if not isinstance(track, list) or not track:
        raise ValueError("Expected a number or keyframes")
    last = -1
    for pair in track:
        if (not isinstance(pair, list) or len(pair) != 2 or type(pair[0]) is not int
                or pair[0] <= last or type(pair[1]) not in (int, float)
                or not math.isfinite(pair[1])):
            raise ValueError("Expected increasing [frame, value] pairs")
        last = pair[0]
    if frame <= track[0][0]:
        return track[0][1]
    for (a, x), (b, y) in zip(track, track[1:]):
        if frame <= b:
            p = (frame-a)/(b-a)
            if ease:
                p = curve("smooth" if ease is True else ease,p)
            return x+(y-x)*p
    return track[-1][1]


def load(path):
    spec = json.loads(path.read_text(encoding="utf-8-sig"))
    if spec["schema"] != 1 or spec["fps"] not in (24, 25, 30, 60):
        raise ValueError("Unsupported timeline")
    if not spec["scenes"]:
        raise ValueError("No scenes")
    ids = set()
    for shot in spec["scenes"]:
        if shot["id"] in ids or type(shot["frames"]) is not int or not 1 <= shot["frames"] <= 3600:
            raise ValueError("Invalid scene ID or length")
        ids.add(shot["id"])
        if not shot["layers"]:
            raise ValueError("Empty scene")
        duration = shot.get("tear_in", 0)
        if shot.get("transition","tear") not in ("tear","iris"):
            raise ValueError("Unknown scene transition")
        if type(duration) is not int or duration < 0 or duration >= shot["frames"]:
            raise ValueError("Invalid transition length")
        for layer in shot["layers"]:
            if layer["kind"] not in ("text", "image", "sky", "ridge", "bridge", "train", "snow", "forest", "print", "moon", "study", "kinetic", "particles","editorial","rolling","eclipse","motif","orbit-study","tide","documentary","field","plate","map","scrim","paper","cutout","newsprint","bench"):
                raise ValueError("Unknown layer")
            if layer["kind"] in ("paper","cutout","newsprint"):
                import collage
                collage.frame(layer["kind"],layer,0,path.resolve().parent)
            if layer["kind"]=="map":
                import mapping
                mapping.validate(layer)
            if layer["kind"]=="plate":
                import plates
                plates.listing(str(plates.folder_for(path.resolve().parent,layer["sequence"])))
            if layer["kind"]=="bench":
                from creative import BENCH
                if layer.get("finish","toon") not in ("toon","studio"):
                    raise ValueError("Invalid workbench finish")
                if layer["preset"] not in BENCH or layer["channel"] not in ("veriova","biz-blitz"):
                    raise ValueError("Invalid workbench shot")
            if layer["kind"]=="field":
                from fieldwork import local, digest, require_rights, TYPES
                media = layer["media"]
                require_rights(media)
                asset = local(path.resolve().parent,media["file"])
                if asset.suffix.lower() not in TYPES or digest(asset)!=media["sha256"]:
                    raise ValueError("Invalid or changed field media")
            if layer["kind"]=="documentary":
                from documentary import SHOTS
                if layer["preset"] not in SHOTS:
                    raise ValueError("Unknown documentary shot")
            if layer["kind"]=="tide":
                from tide import PLATES
                if layer["preset"] not in PLATES:
                    raise ValueError("Unknown animation lab preset")
            if layer["kind"]=="orbit-study":
                from orbit_study import validate
                validate(layer)
            if layer["kind"]=="motif":
                from creative import MOTIFS
                if layer["preset"] not in MOTIFS or layer["channel"] not in ("veriova","biz-blitz"):
                    raise ValueError("Unknown illustration or channel")
            if layer["kind"]=="editorial":
                from editorial import validate
                validate(spec["story"],layer["preset"])
            if layer["kind"]=="study":
                from studies import NAMES
                if layer["preset"] not in NAMES:
                    raise ValueError("Unknown study preset")
            value(0,0,layer.get("ease",False))
            for key in ("x", "y", "scale", "opacity"):
                value(layer.get(key, 1), 0)
        for key in ("x", "y", "zoom"):
            value(shot.get("camera", {}).get(key, 1), 0)
    return spec


def locate(spec, frame):
    if frame < 0:
        raise ValueError("Negative frame")
    for scene in spec["scenes"]:
        if frame < scene["frames"]:
            return scene, frame
        frame -= scene["frames"]
    raise ValueError("Frame beyond timeline")


def frame_image(spec, frame, folder, previous=None):
    import motion
    shot, f = locate(spec, frame)
    if shot.get("shutter"):
        from animation import shutter
        span = shot["shutter"]
        if type(span) not in (int,float) or not 0 < span <= 1:
            raise ValueError("Shutter must be a fraction of one frame")
        canvas = shutter(lambda t: compose(spec,frame-f+max(0,min(shot["frames"]-1,t)),folder),f,span,8)
    else:
        canvas = compose(spec, frame, folder)
    duration = shot.get("tear_in", 0)
    if f < duration and frame > f:
        old = previous if previous is not None else compose(spec, frame-f-1, folder)
        amount = value([[0,0],[duration,1]], f, True)
        if shot.get("transition")=="iris":
            from PIL import Image
            canvas = Image.composite(canvas, old, motion.matte(canvas.size,"circle",amount))
        else:
            canvas = motion.transition(old, canvas, amount)
    return canvas


def compose(spec, frame, folder):
    from PIL import Image
    import night_art
    import motion
    shot, f = locate(spec, frame)
    canvas = Image.new("RGB", (720, 1280), shot.get("background", "#091828"))
    cam = shot.get("camera", {})
    zoom = value(cam.get("zoom", 1), f, cam.get("ease",True))
    if not .25 <= zoom <= 5:
        raise ValueError("Invalid camera zoom")
    for layer in shot["layers"]:
        if not layer.get("start", 0) <= f < layer.get("end", shot["frames"]):
            continue
        kind = layer["kind"]
        alpha = value(layer.get("opacity", 1), f, True)
        if not 0 <= alpha <= 1:
            raise ValueError("Invalid opacity")
        if not alpha:
            continue
        if kind == "snow":
            night_art.snow(canvas, frame, layer.get("count", 130))
            continue
        if kind=="plate":
            import plates
            image = plates.frame(folder,layer["sequence"],f/max(1,shot["frames"]-1))
            if layer.get("fill"):  # cover the frame whatever the plate was rendered at
                cover = max(720/image.width,1280/image.height)
                image = image.resize((round(image.width*cover),round(image.height*cover)),
                                     Image.Resampling.LANCZOS)
        elif kind in ("paper","cutout","newsprint"):
            import collage
            image = collage.frame(kind,layer,f/max(1,shot["frames"]-1),folder)
        elif kind=="scrim":
            image = motion.scrim(round(layer.get("width",720)),round(layer.get("height",180)),
                                 tuple(layer.get("color",(6,10,20))),layer.get("strength",.72),
                                 layer.get("feather",.45))
        elif kind=="map":
            import mapping
            image = mapping.frame(layer,f/max(1,shot["frames"]-1))
        elif kind=="field":
            import field_media
            image = field_media.frame(layer["media"],f/max(1,shot["frames"]-1),folder)
        elif kind=="documentary":
            from doc_art import frame as documentary_frame
            image = documentary_frame(layer["preset"],f/max(1,shot["frames"]-1),folder)
        elif kind=="tide":
            import tide
            image = tide.frame(layer["preset"],f/max(1,shot["frames"]-1),folder)
        elif kind=="orbit-study":
            from orbit_study import draw
            image = draw(layer,f/max(1,shot["frames"]-1))
        elif kind=="bench":
            import workbench
            image = workbench.frame(layer,f,shot["frames"],spec["fps"])
        elif kind=="motif":
            import motifs
            image = motifs.frame(layer["preset"],layer["channel"],f/max(1,shot["frames"]-1))
        elif kind=="eclipse":
            from eclipse import frame as eclipse_frame
            image = eclipse_frame(layer["preset"], f/max(1,shot["frames"]-1))
        elif kind=="rolling":
            import rolling
            image = rolling.frame(f*30/spec["fps"],layer.get("angle",14))
        elif kind=="editorial":
            from editorial import draw
            image = draw(spec["story"],layer["preset"],f/max(1,shot["frames"]-1),folder)
        elif kind in ("kinetic","particles"):
            from animation import overlay
            start = layer.get("start",0)
            duration = layer.get("end",shot["frames"])-start
            image = overlay(layer,min(1,(f-start)/max(1,duration-1)))
        elif kind == "study":
            from studies import illustration
            image = illustration(layer["preset"],f/max(1,shot["frames"]-1),shot["frames"])
        elif kind == "moon":
            from lunar_art import moon
            image = moon(value(layer["phase"], f, True))
        elif kind == "print":
            from lunar_art import illustration
            image = illustration(layer["design"])
        elif kind == "image":
            path = folder / layer["file"]
            if path.resolve() != path or not path.is_relative_to(folder):
                raise ValueError("Image must be in the timeline folder")
            image = night_art.picture(path)
        else:
            image = night_art.art(kind, shot.get("look", "night"), layer.get("text", ""),
                                  layer.get("size", 48), layer.get("color", "#fff3d5"),
                                  layer.get("font", "bold"), round(value(layer.get("tracking", 0), f, True)))
        image = motion.decorate(image, layer, f, value)
        depth = layer.get("depth", 0 if kind == "text" else 1)
        z = 1 + depth*(zoom-1)
        scale = z * value(layer.get("scale", 1), f, layer.get("scale_ease",True))
        if not .01 <= scale <= 6:
            raise ValueError("Invalid layer scale")
        x, y = [c + (value(layer.get(k, c), f, layer.get("ease", False))-c)*z
                - depth*value(cam.get(k, 0), f, cam.get("ease",True)) for k, c in (("x", 360), ("y", 640))]
        left, top = round(x-image.width*scale/2), round(y-image.height*scale/2)
        a, b = max(0, left), max(0, top)
        w, h = min(720, left+round(image.width*scale))-a, min(1280, top+round(image.height*scale))-b
        if w <= 0 or h <= 0:
            continue
        patch = image.transform((w, h), Image.Transform.AFFINE,
            (1/scale, 0, (a-left)/scale, 0, 1/scale, (b-top)/scale), Image.Resampling.BILINEAR)
        mask = patch.getchannel("A")
        if alpha < 1:
            mask = mask.point(lambda v: round(v*alpha))
        canvas.paste(patch, (a, b), mask)
    if shot.get("treatment"):
        import art_direction
        canvas = art_direction.apply(canvas, shot["treatment"])
    return motion.grain(canvas, shot["grain"]) if shot.get("grain") else canvas


def encoder(ff, fps):
    return [ff, "-nostdin", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
            "-s", "720x1280", "-r", str(fps), "-i", "pipe:0"]


def pipe(args, frames):
    with subprocess.Popen(args, stdin=subprocess.PIPE) as proc:
        try:
            for image in frames:
                proc.stdin.write(image.tobytes())
            proc.stdin.close()
            if proc.wait(timeout=90):
                raise ValueError("Encoder failed")
        finally:
            if proc.poll() is None:
                proc.kill()


def segments(spec, folder, tmp, ff, cache):
    """Encode each scene to its own file, taking unchanged scenes from the cache."""
    import scene_cache
    rows, start = [], 0
    for i, shot in enumerate(spec["scenes"]):
        before = frame_image(spec, start-1, folder) if start and shot.get("tear_in", 0) else None
        name = scene_cache.scene(spec, i, folder, before)
        clip = tmp/f"scene-{i:03}.mp4"
        reused = cache.get(name, clip)
        if not reused:
            # No B-frames: every scene starts at zero and joins without a timestamp gap.
            pipe(encoder(ff, spec["fps"])+["-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                 "-bf", "0", "-pix_fmt", "yuv420p", "-video_track_timescale", "90000", str(clip)],
                 (frame_image(spec, n, folder, before) for n in range(start, start+shot["frames"])))
            cache.put(name, clip)
        rows.append(dict(id=shot["id"], frames=shot["frames"], reused=reused,
                         sha256=scene_cache.digest(clip)))
        start += shot["frames"]
    (tmp/"scenes.txt").write_text("".join(f"file 'scene-{i:03}.mp4'\n" for i in range(len(rows))),
                                  encoding="utf8", newline="\n")
    return rows


def render(path, output, still=None, cache=None):
    try:
        import night_art
    except ModuleNotFoundError as exc:
        raise ValueError("Install requirements-render.txt before rendering") from exc
    night_art.picture.cache_clear()
    import field_media
    field_media.still.cache_clear()
    field_media.clip.cache_clear()
    import plates
    plates.clear()
    path, output = Path(path).resolve(), Path(output).absolute()
    spec = load(path)
    count = sum(s["frames"] for s in spec["scenes"])
    rows = None
    if output.exists() or output.is_symlink():
        raise ValueError("Choose a new output path")
    if output.suffix.lower() != (".png" if still is not None else ".mp4"):
        raise ValueError("Use .png for --frame, .mp4 for video")
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        movie = Path(tmp) / output.name
        if still is not None:
            frame_image(spec, still, path.parent).save(movie)
        else:
            ff, probe = shutil.which("ffmpeg"), shutil.which("ffprobe")
            if not ff or not probe:
                raise ValueError("FFmpeg and FFprobe required")
            if cache:
                parts = Path(tmp) / "scenes"
                parts.mkdir()
                rows = segments(spec, path.parent, parts, ff, cache)
                args = [ff, "-nostdin", "-v", "error", "-f", "concat", "-i", str(parts/"scenes.txt")]
            else:
                args = encoder(ff, spec["fps"])
            if spec.get("foley") in ("rail", "paper"):
                if spec["foley"] == "rail":
                    from night_art import rail
                else:
                    from lunar_art import paper_sound as rail
                wav = Path(tmp) / "rail.wav"
                rail(wav, count/spec["fps"])
                args += ["-i", str(wav), "-c:a", "aac", "-b:a", "160k"]
            if cache:
                subprocess.run(args+["-c:v", "copy", "-movflags", "+faststart", str(movie)],
                               check=True, timeout=300)
            else:
                args += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt",
                         "yuv420p", "-movflags", "+faststart", str(movie)]
                def sequence():
                    old = last = None
                    for n in range(count):
                        if locate(spec,n)[1] == 0:
                            old = last
                        last = frame_image(spec, n, path.parent, old)
                        yield last
                pipe(args, sequence())
            decoded = subprocess.check_output([probe, "-v", "error", "-select_streams", "v:0",
                "-count_frames", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0",
                str(movie)], timeout=120)
            if int(decoded) != count:
                raise ValueError("Incomplete encoded output")
        import os
        if os.name == "nt":
            os.rename(movie, output)
        else:
            os.link(movie, output)
    result = dict(output=str(output), frames=count if still is None else 1, fps=spec["fps"])
    if rows is not None:
        result.update(scenes=rows, reused=sum(r["reused"] for r in rows),
                      rendered=sum(not r["reused"] for r in rows))
    return result
