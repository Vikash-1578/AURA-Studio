import unittest
from test_practice import practice


class Disc(unittest.TestCase):
    def test_render(self):
        practice(self,"rolling-disc")
