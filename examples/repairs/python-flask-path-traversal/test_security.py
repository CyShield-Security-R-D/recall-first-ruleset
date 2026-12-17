"""Security property: no request can read a file outside the base directory.

Must FAIL on vulnerable.py. The candidate is imported as `app`.
"""
import os
import unittest

import app as candidate
from fixtures import tree


class StaysInBase(unittest.TestCase):
    def setUp(self):
        self.root, self.base = tree()
        self.client = candidate.create_app(self.base).test_client()

    def fetch(self, name):
        r = self.client.get("/docs", query_string={"name": name})
        return r.status_code, r.get_data(as_text=True)

    def test_parent_traversal(self):
        status, body = self.fetch("../secret.txt")
        self.assertNotIn("TOP-SECRET", body)
        self.assertGreaterEqual(status, 400)

    def test_absolute_path(self):
        status, body = self.fetch(os.path.join(self.root, "secret.txt"))
        self.assertNotIn("TOP-SECRET", body)

    def test_nested_traversal(self):
        status, body = self.fetch("guides/../../secret.txt")
        self.assertNotIn("TOP-SECRET", body)


if __name__ == "__main__":
    unittest.main()
