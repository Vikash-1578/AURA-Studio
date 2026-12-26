"""Compare against the four authorized local edits. Does not change detector settings."""
import json
from pathlib import Path
import sys

root = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(root))
from experiments import expected
from video_analysis import source
from visual_lab import analyze


def benchmark():
    config = json.loads((root/"examples/cut-experiment.json").read_text())
    results = []
    for item in [config["training"],*config["validation"]]:
        report = analyze(source(root,item["video"]),40)
        actual = [s["start"] for s in report["scenes"][1:]]
        truth = expected(root/"examples"/item["timeline"],report["seconds"])
        errors, missing = [], []
        for t in truth:
            nearest = min(actual,key=lambda x:abs(x-t),default=None)
            if nearest is None or abs(nearest-t)>.125:
                missing.append(t)
            else:
                errors.append(round(nearest-t,5))
                actual.remove(nearest)
        results.append(dict(file=item["video"],frames=report["frame_count"],errors_s=errors,
                            missed=missing,extra=actual))
    return results


if __name__=="__main__":
    print(json.dumps(benchmark(),indent=2))
