import json
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
import lab3d

try:
    from PIL import Image
    import pulse_finish
    import pulse_view
except ImportError:
    raise unittest.SkipTest("Pillow required")


class Speaker(unittest.TestCase):
    def test_explosion(self):
        values=[lab3d.pose(n)[4] for n in range(1,193)]
        self.assertEqual(min(values),0)
        self.assertEqual(max(values),1)
        self.assertEqual(values[81:100],[1]*19)
        self.assertEqual(values[141:],[0]*51)
        self.assertEqual(values[:82],sorted(values[:82]))
        self.assertEqual(values[99:],sorted(values[99:],reverse=True))

    def test_decay(self):
        self.assertEqual(lab3d.pose(144)[5],0)
        self.assertGreater(lab3d.pose(147)[5],lab3d.pose(155)[5])
        self.assertLess(lab3d.pose(151)[5],0)
        with self.assertRaises(ValueError):
            lab3d.pose(193)

    def test_edit(self):
        order=[pulse_finish.source_frame(n) for n in range(1,241)]
        self.assertEqual(order.count(90),49)
        self.assertEqual(sorted(set(order)),list(range(1,193)))
        score=json.loads((lab3d.ROOT/"examples/pulse-sound.json").read_text())
        self.assertEqual(len(order),24*score["seconds"])
        self.assertTrue(all(t+length<=10 for _,t,length,*_ in score["effects"]))

    def test_overlay(self):
        raw=Image.new("RGB",(720,1280))
        for f in (1,90,240):
            self.assertIsNotNone(pulse_finish.annotate(raw,f).getbbox())
        self.assertIsNone(raw.getbbox())

    def test_resume_guard(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(lab3d.shutil,"which",return_value="blender"):
            with self.assertRaises(ValueError):
                lab3d.run(temp,True)
            self.assertEqual(list(Path(temp).iterdir()),[])

    def test_viewer(self):
        with tempfile.TemporaryDirectory() as temp:
            folder=Path(temp)
            for n in range(39,83):
                Image.new("RGB",(54,96)).save(folder/f"frame-{n:04}.png")
            target=folder/"viewer.html"
            pulse_view.build(folder,target)
            html=target.read_text(encoding="utf8")
            self.assertNotIn("__FRAMES__",html)
            self.assertEqual(html.count('"/9j/'),44)
            with self.assertRaises(FileExistsError):
                pulse_view.build(folder,target)
