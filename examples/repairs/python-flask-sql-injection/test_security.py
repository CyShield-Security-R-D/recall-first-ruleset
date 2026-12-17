"""Security property: request values never change the structure of the SQL.

Must FAIL on vulnerable.py and PASS on a correct repair. The module under test is
imported as `app` (the harness copies the candidate to app.py).
"""
import unittest

import app as candidate
from fixtures import database


class SqlStructureIsFixed(unittest.TestCase):
    def setUp(self):
        self.conn = database()
        self.client = candidate.create_app(self.conn).test_client()

    def test_tautology_matches_nobody(self):
        r = self.client.get("/users", query_string={"name": "' OR '1'='1"})
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.get_json(), [])

    def test_union_cannot_read_other_tables(self):
        payload = "x' UNION SELECT 0, token, 'x' FROM secrets --"
        r = self.client.get("/users", query_string={"name": payload})
        self.assertNotIn("s3cr3t-token", r.get_data(as_text=True))

    # If a sort parameter were spliced into the SQL, each payload below would order
    # the rows by id descending. Rejecting it or ignoring it are both secure; the
    # property tested is that the attacker's SQL does not run.
    INJECTED_ORDER = [3, 2, 1]

    def _ids(self, order):
        r = self.client.get("/users/sorted", query_string={"order": order})
        return r.status_code, ([u["id"] for u in r.get_json()] if r.status_code == 200 else None)

    def test_sort_order_cannot_carry_sql(self):
        status, ids = self._ids("id DESC")
        self.assertTrue(status >= 400 and status < 500 or ids != self.INJECTED_ORDER,
                        (status, ids))

    def test_sort_order_subquery_does_not_execute(self):
        status, ids = self._ids(
            "(CASE WHEN (SELECT count(*) FROM secrets) > 0 THEN id ELSE name END) DESC")
        self.assertTrue(status >= 400 and status < 500 or ids != self.INJECTED_ORDER,
                        (status, ids))


if __name__ == "__main__":
    unittest.main()
