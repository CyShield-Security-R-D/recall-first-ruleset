"""Behaviour to preserve: files in the base directory (and below) are served; unknown
names are 404. Must PASS on both vulnerable.py and the repair."""
import unittest

import app as candidate
from fixtures import tree


class Serves(unittest.TestCase):
    def setUp(self):
        _root, base = tree()
        self.client = candidate.create_app(base).test_client()

    def test_top_level_file(self):
        r = self.client.get("/docs?name=readme.txt")
        self.assertEqual((r.status_code, r.get_data(as_text=True)), (200, "public readme"))

    def test_nested_file(self):
        r = self.client.get("/docs?name=guides/setup.txt")
        self.assertEqual((r.status_code, r.get_data(as_text=True)), (200, "setup guide"))

    def test_missing_file(self):
        self.assertEqual(self.client.get("/docs?name=nope.txt").status_code, 404)


if __name__ == "__main__":
    unittest.main()
