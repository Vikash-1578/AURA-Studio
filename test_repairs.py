import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from PIL import Image
import field_media
import fieldwork as fw
import story
import video_analysis as va
from skills.documentary.scripts import assets


class Repairs(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.spec = self.base/"input.json"
        self.out = self.base/"bundle"
        self.item = dict(file="reef.png",tags=["reef"],credit="Studio",origin="camera",
                         license="owned",heading="The reef",kind="context")
        self.data = dict(brief="Coral",sources={"a":"https://www.si.edu/ocean"},
                         snapshots={"a":"notes.txt"},library=[self.item],
                         beats=[dict(text="A coral reef",source="a",support="the reef is shallow")])
        (self.base/"notes.txt").write_text("The reef is shallow.",encoding="utf8")
        Image.new("RGB",(320,180),"blue").save(self.base/"reef.png")

    def bundle(self):
        self.spec.write_text(json.dumps(self.data),encoding="utf8")
        fw.gather(self.spec,self.out)
        return json.loads((self.out/"brief.json").read_text(encoding="utf8"))

    def test_new_subject_and_changed_claim(self):
        data = self.bundle()
        fw.validate(data)
        beat = data["beats"][0]
        board = {"shots":[{}]}
        field_media.plan(board,[beat])
        self.assertEqual(board["shots"][0]["visual"],"field")
        self.assertEqual(field_media.frame(beat["media"],.5,self.out).size,(720,1280))
        beat["text"] = "An unsupported statement"
        with self.assertRaisesRegex(ValueError,"evidence"):
            fw.validate(data)

    def test_changed_plate(self):
        data = self.bundle()
        (self.out/"plate-01.png").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError,"changed"):
            field_media.snapshot(data["beats"],self.out,self.base)

    def test_missing_passage(self):
        self.data["beats"][0]["support"] = "the reef is deep"
        with self.assertRaisesRegex(ValueError,"passage"):
            self.bundle()
        self.assertFalse(self.out.exists())

    def test_placeholders_and_unchecked_sources(self):
        for url in ["https://example.org/a","https://www.example.com","http://www.nasa.gov",
                    "https://127.0.0.1","https://a:b@www.si.edu"]:
            with self.assertRaises(ValueError):
                fw.validate_url(url)
        with self.assertRaisesRegex(ValueError,"evidence"):
            fw.validate(self.data)

    def test_no_generic_fallback(self):
        for visual in ("clock","lens","echo","fork"):
            with self.assertRaisesRegex(ValueError,"Missing relevant"):
                field_media.plan({"shots":[dict(id="01",text="Glacier",visual=visual)]},[{}])

    def test_missing_rights(self):
        self.item["license"] = "unknown"
        with self.assertRaisesRegex(ValueError,"rights"):
            self.bundle()
        self.assertFalse(self.out.exists())

    def test_no_implicit_upload(self):
        self.data.pop("library")
        self.spec.write_text(json.dumps(self.data),encoding="utf8")
        with patch.object(fw,"fetch") as fetch:
            with self.assertRaisesRegex(ValueError,"media.query"):
                fw.gather(self.spec,self.out,True)
            fetch.assert_not_called()

    def test_public_search_review_and_license(self):
        self.data["beats"][0]["media"] = {"query":"coral reef"}
        self.spec.write_text(json.dumps(self.data),encoding="utf8")
        info = dict(url="https://upload.wikimedia.org/wikipedia/commons/a/abc/Reef.png",
                    size=1000,width=320,height=320,extmetadata={
                        "Artist":{"value":"Artist"},"LicenseShortName":{"value":"CC BY 4.0"}})
        page = dict(title="File:Reef.png",imageinfo=[info])
        response = {"query":{"pages":[page]}}
        with patch.object(fw,"fetch",side_effect=[json.dumps(response).encode(),
                                                 (self.base/"reef.png").read_bytes()]):
            self.assertTrue(fw.gather(self.spec,self.out,True)["review_required"])
        info["extmetadata"]["LicenseShortName"]["value"] = "All rights reserved"
        with patch.object(fw,"fetch",return_value=json.dumps(response).encode()):
            self.assertEqual(fw.commons("reef"),[])

    def test_relative_preview(self):
        import creative
        self.data["channel"] = "veriova"
        self.data["beats"][0]["text"] = "A coral reef is visible in shallow water."
        self.bundle()
        preview = self.out/".."/"preview"
        creative.create("veriova",self.out/"brief.json",preview)
        self.assertTrue((preview/"frames.jpg").is_file())

    def test_clip_frames(self):
        self.item["file"] = "reef.mp4"
        va.run(["ffmpeg","-nostdin","-v","error","-f","lavfi","-i","testsrc2=s=320x180:d=1",
                "-c:v","libx264",str(self.base/"reef.mp4")])
        item = self.bundle()["beats"][0]["media"]
        self.assertEqual(len(field_media.clip(self.out/item["file"])),15)
        self.assertEqual(field_media.frame(item,.4,self.out).size,(720,1280))

    def test_topic_review(self):
        page = dict(title="झील",extract="यह झील पहाड़ों के बीच स्थित है। सर्दी में यह झील जम जाती है।",
                    images=[dict(title="चित्र:Lake.jpg")])
        with patch.object(fw,"fetch",return_value=json.dumps({"query":{"pages":[page]}}).encode()) as fetch:
            with self.assertRaises(ValueError):
                story.draft("झील",self.out)
            fetch.assert_not_called()
            story.draft("झील",self.out,True)
        data = json.loads((self.out/"draft.json").read_text(encoding="utf8"))
        self.assertTrue(data["review_required"])
        self.assertEqual(len(data["beats"]),2)
        self.assertEqual(data["beats"][0]["media"]["commons"],"Lake.jpg")
        fw.evidence(data,self.out,False)

    def test_low_contrast_boundaries(self):
        raw = b"".join(bytes([v])*va.BYTES*n for v,n in [(35,32),(55,28),(33,20)])
        self.assertEqual([s["start_s"] for s in va.timeline(raw,[],10)],[0,4,7.5])

    def test_nasa_offline(self):
        with patch.object(assets,"urlopen",side_effect=OSError("offline")):
            with self.assertRaisesRegex(ValueError,"Retry online"):
                assets.fetch(self.base)

    def test_missing_mcp(self):
        run = subprocess.run([sys.executable,"-S","aura_mcp.py"],capture_output=True,text=True)
        self.assertNotEqual(run.returncode,0)
        self.assertIn("requirements-mcp.txt",run.stderr)
        self.assertNotIn("Traceback",run.stderr)
