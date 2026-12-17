"""Behaviour to preserve: an allowed article is fetched and summarised as before.

Must PASS on both vulnerable.py and the repair.
"""
import unittest

from fastapi.testclient import TestClient

import app as candidate
from fakes import recording_http


class Preview(unittest.TestCase):
    def test_allowed_url_is_fetched_once(self):
        client = TestClient(candidate.app)
        with recording_http() as calls:
            r = client.get("/preview", params={"url": "https://news.example.org/story?id=7"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.json(), {"status": 200, "title": "<title>Example</title>"})
        self.assertEqual([c["url"] for c in calls], ["https://news.example.org/story?id=7"])


if __name__ == "__main__":
    unittest.main()
