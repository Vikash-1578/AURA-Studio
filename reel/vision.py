"""Local CLIP inference. Weights are opt-in, pinned and outside Git."""
from pathlib import Path
import os
import tempfile
from urllib.request import urlopen

from fieldwork import digest

ROOT = Path(__file__).resolve().parents[1]/".aura-local/models/clip32"
BASE = "https://huggingface.co/Xenova/clip-vit-base-patch32/resolve/6b7c523703ae26e39be4b03774966f8571c7f523/"
FILES = {
    "tokenizer.json": "f7f3b7af117d467b58374797691a6438d3e6b9e9cef800dfd5dced7f697a90cd",
    "onnx/text_model_quantized.onnx": "73baab855d406190da9faa498cfedf65f15cf309f4cc7385b7b032e6d08e5c3a",
    "onnx/vision_model_quantized.onnx": "583fd1110a514667812fee7d684952aaf82a99b959760c8d7dca7e0ab9839299",
}


def weights(install=False):
    for name, expected in FILES.items():
        path = ROOT/Path(name).name
        if install and not path.exists():
            ROOT.mkdir(parents=True, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=ROOT) as tmp:
                part = Path(tmp)/"partial"
                with urlopen(BASE+name, timeout=120) as response, part.open("wb") as f:
                    while block := response.read(1048576):
                        f.write(block)
                        if f.tell() > 100_000_000:
                            raise ValueError("Unexpected model size")
                if digest(part) != expected:
                    raise ValueError("Unexpected model hash")
                os.replace(part, path)
        if not path.is_file() or digest(path) != expected:
            raise ValueError(f"Missing or changed {name}. Run python -m reel.vision for first setup.")


class Vision:
    def __init__(self):
        import onnxruntime as ort
        from tokenizers import Tokenizer
        weights()
        self.tokenizer = Tokenizer.from_file(str(ROOT/"tokenizer.json"))
        self.tokenizer.enable_truncation(max_length=77)
        opts = ort.SessionOptions()
        opts.intra_op_num_threads = 3
        self.text, self.image = [ort.InferenceSession(str(ROOT/f"{name}_model_quantized.onnx"),
                                  opts, providers=["CPUExecutionProvider"]) for name in ("text", "vision")]

    def prompt(self, query):
        import numpy as np
        tokens = self.tokenizer.encode("a photo of "+query).ids
        vec = self.text.run(None, {"input_ids": np.array([tokens], dtype=np.int64)})[0][0]
        return vec/np.linalg.norm(vec)

    def encode(self, frame):
        import cv2
        import numpy as np
        h, w = frame.shape[:2]
        width = min(w, round(h*9/16))
        crop = frame[:, (w-width)//2:(w-width)//2+width]
        rgb = cv2.resize(crop, (224, 224), interpolation=cv2.INTER_AREA)[:, :, ::-1]/255.
        pixels = (rgb-[.48145466, .4578275, .40821073])/[.26862954, .26130258, .27577711]
        vec = self.image.run(None, {"pixel_values": pixels.transpose(2, 0, 1)[None].astype("float32")})[0][0]
        return vec/np.linalg.norm(vec)

    def samples(self, path, seconds):
        import cv2
        import numpy as np
        if path.suffix == ".jpg":
            return [cv2.imread(str(path))]
        cap = cv2.VideoCapture(str(path))
        try:
            count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            if seconds:
                count = min(count, round(seconds*cap.get(cv2.CAP_PROP_FPS)))
            frames = []
            for fraction in (.15, .5, .85):
                cap.set(cv2.CAP_PROP_POS_FRAMES, int(count*fraction))
                ok, frame = cap.read()
                if not ok:
                    raise ValueError("Missing video sample")
                frames.append(frame)
            return frames
        finally:
            cap.release()


    def frames(self, path, seconds, query):
        """Find one stable horizontal framing across the portion used by the edit."""
        import cv2
        import numpy as np
        frames = self.samples(path, seconds)
        h, w = frames[0].shape[:2]
        width = min(round(h*9/16), w)
        focus = .5
        if w > width*1.15:
            detail = self.prompt("portrait of "+query)
            target = self.prompt(query)
            points = np.linspace(.2, .8, 7)
            scores = []
            for point in points:
                x = int(w*point)
                radius = round(width*.26)
                crops = [frame[round(.14*h):round(.64*h), x-radius:x+radius] for frame in frames]
                regions = np.stack([self.encode(crop) for crop in crops])
                sharpness = [cv2.Laplacian(cv2.resize(crop, (128, 160)), cv2.CV_32F).std() for crop in crops]
                scores.append(float(np.median(regions@(target+detail)/2)+min(.017, np.median(sharpness)*.00027)))
            centre = np.average(points, weights=np.exp((np.array(scores)-max(scores))/.006))
            focus = float(np.clip((centre*w-width/2)/(w-width), 0, 1))
        start = round(focus*(w-width))
        vectors = [self.encode(frame[:, start:start+width]) for frame in frames]
        return np.stack(vectors), [round(focus, 4), .5]


if __name__ == "__main__":
    weights(install=True)
    print("Verified local CLIP files")
