"""Verify each installed package from its example, ignoring its executable helpers."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import academy
import production


def practice(case,key):
    try:
        import PIL
    except ImportError:
        case.skipTest("Pillow required")
    if not all(shutil.which(x) for x in ("ffmpeg","ffprobe")):
        case.skipTest("FFmpeg required")
    folder=Path(__file__).resolve().parent/"skills"/key
    source=folder/"examples/scene.json"
    spec=production.load(source)
    layer=spec["scenes"][0]["layers"][0]
    case.assertEqual(spec,academy.timeline(key,layer.get("angle",14)))
    baseline=json.loads((folder/"benchmarks/checks.json").read_text())
    case.assertTrue(baseline["passed"])
    case.assertEqual(json.loads((folder/"skill.json").read_text())["id"],key)
    with tempfile.TemporaryDirectory() as temp:
        path=Path(temp)/"check.mp4"
        production.render(source,path)
        result=academy.measure(key,spec,path)
        case.assertTrue(result["passed"],result)
        case.assertEqual(result["checks"],baseline["checks"])
        for name,value in baseline["metrics"].items():
            if name!="changed_pixels":
                case.assertAlmostEqual(result["metrics"][name],value,places=6)
