"""Optional cross-shot scoring. Similarity is evidence of style, not proof of anatomy."""
import math


def condition(brief, direction, job):
    group = direction.get("continuity", brief.get("continuity"))
    if not group or job["motion"]:
        return
    if not isinstance(group, str) or not isinstance(brief.get("subjects"), dict):
        raise ValueError("Use a named entry in subjects for continuity")
    profile = brief["subjects"].get(group)
    if not isinstance(profile, dict) or not isinstance(profile.get("identity"), str) or not profile["identity"].strip():
        raise ValueError("Missing subject identity: "+group)
    identity = profile["identity"].strip()
    structure = profile.get("anatomy", "")
    avoid = profile.get("avoid", "")
    if not all(isinstance(s, str) for s in (structure, avoid)):
        raise ValueError("Anatomy and avoid must be text")
    job.update(continuity=group, identity=identity,
               prompt=f"{identity}. {structure}. "+job["prompt"],
               negative_prompt="text, watermark, malformed, duplicated body, extra limbs, fused limbs, "+avoid,
               review="Check proportions, silhouette and continuity before publishing")


def palette(frame):
    import cv2
    import numpy as np
    # Compare chroma independently of the shot's light level.
    lab = cv2.cvtColor(cv2.resize(frame, (96, 96)), cv2.COLOR_BGR2LAB)
    hist = cv2.calcHist([lab], [1, 2], None, [16, 16], [0, 256, 0, 256])
    return np.sqrt(hist.ravel()/hist.sum())


class Continuity:
    def __init__(self):
        self.anchors = {}

    def rank(self, vision, job, frame, embedding, relevance):
        import numpy as np
        name = job["continuity"]
        tone = palette(frame)
        identity = float(embedding @ vision.prompt(job["identity"]))
        evidence = dict(subject=identity, prompt=relevance)
        rating = .63*relevance+.37*identity
        if name in self.anchors:
            line, first, colors = self.anchors[name]
            similarity = float(first @ embedding)
            match = float(tone @ colors)
            evidence.update(reference_line=line, similarity=similarity, palette=match)
            rating += .12*similarity+.065*match
        if not math.isfinite(rating) or identity < .18 or relevance < .16:
            raise ValueError("Weak subject or prompt match")
        if evidence.get("similarity", 1) < .45:
            raise ValueError("Visual reference mismatch")
        evidence["ranking"] = rating
        return rating, evidence, (job["line"], np.copy(embedding), tone)
