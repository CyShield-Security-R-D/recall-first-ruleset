"""Behaviour to preserve: benign inputs return what they returned before.

Must PASS on both vulnerable.py and the repair.
"""
import unittest

import app as candidate
from fixtures import database


class BenignBehaviour(unittest.TestCase):
    def setUp(self):
        self.client = candidate.create_app(database()).test_client()

    def test_lookup_by_name(self):
        r = self.client.get("/users", query_string={"name": "alice"})
        self.assertEqual(r.get_json(), [{"id": 2, "name": "alice", "role": "user"}])

    def test_unknown_name_is_empty(self):
        self.assertEqual(self.client.get("/users?name=nobody").get_json(), [])

    def test_default_order_is_by_name(self):
        names = [u["name"] for u in self.client.get("/users/sorted").get_json()]
        self.assertEqual(names, ["alice", "bob", "carol"])

    def test_each_offered_order(self):
        for order, expect in (("id", [1, 2, 3]), ("name", [2, 3, 1]), ("role", [1, 3, 2])):
            got = [u["id"] for u in self.client.get(f"/users/sorted?order={order}").get_json()]
            self.assertEqual(got, expect, order)


if __name__ == "__main__":
    unittest.main()
