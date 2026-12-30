from pathlib import Path
import json
import tempfile
import unittest
from unittest.mock import patch

from reel import commons, scout, casting


def page():
    return dict(title="File:Forest.jpg", imageinfo=[dict(width=1920, height=1080, size=30000, mime="image/jpeg",
                url="https://upload.wikimedia.org/wikipedia/commons/a/b/Forest.jpg", extmetadata={
                "LicenseShortName": {"value":"CC BY 4.0"}, "Artist":{"value":"<b>A painter</b>"},
                "LicenseUrl":{"value":"https://creativecommons.org/licenses/by/4.0/"}})])


class Research(unittest.TestCase):
    def test_licence(self):
        self.assertEqual(commons.rights(page())["credit"], "A painter")
        for key, value in [("LicenseShortName", "CC BY-NC 4.0"), ("Artist", ""),
                           ("LicenseUrl", "https://example.org"), ("Restrictions", "personality rights")]:
            row = page()
            row["imageinfo"][0]["extmetadata"][key] = dict(value=value)
            with self.assertRaises(ValueError):
                commons.rights(row)

    def test_untrusted_download(self):
        row = page()
        row["imageinfo"][0]["url"] = "https://upload.wikimedia.org.example.org/x"
        with self.assertRaises(ValueError):
            commons.rights(row)

    def test_script(self):
        self.assertEqual(commons.subject("The blue whale lives in the ocean."), "blue whale")
        with patch.object(commons, "article", return_value=("Red panda", [])) as find:
            self.assertEqual(commons.subject("लाल पांडा कैसा दिखता है?"), "Red panda")
            find.assert_called_once_with("लाल पांडा", "hi")

    def test_busy_search(self):
        with patch.object(commons, "article", return_value=("forest", ["File:Forest.jpg"])), \
             patch.object(commons, "api", side_effect=[ValueError("busy"), [page()]]):
            log = []
            self.assertEqual(len(commons.discover("forest", log)), 1)
            self.assertIn("busy", log[0])

    def test_ambiguous_numbers(self):
        for text in ("2% or 4%", "110%", "-5%", "2001: 50%", "1,25%"):
            self.assertIsNone(scout.percent(text))
        self.assertEqual(scout.percent("यह ७५ प्रतिशत है।"), 75)

    def test_no_automatic_network(self):
        with self.assertRaisesRegex(ValueError, "online"):
            scout.scout({}, [], "ignored", False)

    def test_missing_and_original(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(scout, "Vision"), \
             patch.object(commons, "collect", return_value=[]):
            path = Path(tmp)/"child"/".."/"run"
            lines = [dict(text="A whale"), dict(text="Show 40%")]
            answer = scout.scout({}, lines, path, True)
            self.assertEqual(answer["missing"], [1])
            lib = json.loads(Path(answer["library"]).read_text(encoding="utf8"))
            item = casting.inspect(path.resolve(), lib["assets"][0])
            self.assertEqual(item["kind"], "illustration")
            self.assertFalse(casting.candidates(dict(line=1, text="Show 40%", seconds=2), [item]))
            with self.assertRaises(FileExistsError):
                scout.scout({}, lines, path, True)

    def test_reject_wrong_pixels_even_with_matching_title(self):
        import numpy as np
        class Stub:
            def prompt(self, term):
                return np.array([1, 0] if term == "tree" else [0, 1])
            def frames(self, path, seconds, query):
                return np.array([[0., 1.]]), [.5, .5]
        with patch.object(casting, "inspect", return_value=dict(duration=None, quality=1)):
            log = []
            self.assertFalse(scout.assess(Stub(), "tree", [dict(file="tree.jpg")], Path("."), 2, log))
            self.assertFalse(log[0]["accepted"])

    def test_date_fallback_on_outage(self):
        self.assertIsNone(scout.interval("From 2020 to 1990"))
        self.assertIsNone(scout.interval("From 2010 to 2015, then 2017"))
        with tempfile.TemporaryDirectory() as tmp, patch.object(scout, "Vision"), \
             patch.object(commons, "collect", side_effect=ValueError("source offline")):
            out = scout.scout({}, [dict(text="Trade from 1990 to 2005")], Path(tmp)/"new", True)
            d = json.loads(Path(out["library"]).read_text(encoding="utf8"))
            self.assertEqual(d["assets"][0]["kind"], "illustration")
            self.assertIn("source offline", d["research"][0]["events"])
            self.assertEqual(scout.interval("१९९० से २००५ तक"), (1990, 2005))
