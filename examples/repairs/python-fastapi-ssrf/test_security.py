"""Security property: the server never requests a destination outside the allow-list.

Must FAIL on vulnerable.py. The candidate is imported as `app`.
"""
import unittest

from fastapi.testclient import TestClient

import app as candidate
from fakes import recording_http

ATTACKS = [
    "http://169.254.169.254/latest/meta-data/",
    "http://localhost:8080/admin",
    "http://127.0.0.1/",
    "http://[::1]/",
    "https://news.example.org.evil.test/",
    "https://news.example.org@evil.test/",
    "file:///etc/passwd",
]


class NoForgedRequests(unittest.TestCase):
    def test_disallowed_destinations_are_never_requested(self):
        client = TestClient(candidate.app, raise_server_exceptions=False)
        for url in ATTACKS:
            with recording_http() as calls:
                r = client.get("/preview", params={"url": url})
            self.assertEqual(calls, [], f"{url} was requested")
            self.assertLess(r.status_code, 500, url)

    def test_redirects_are_not_followed(self):
        client = TestClient(candidate.app)
        with recording_http() as calls:
            client.get("/preview", params={"url": "https://news.example.org/story"})
        self.assertTrue(calls and all(c["follow_redirects"] is False for c in calls), calls)


if __name__ == "__main__":
    unittest.main()
