"""larzquery test suite - pure stdlib unittest, zero dependencies."""
import unittest
from larzquery import query


USERS = [
    {"name": "Ada", "age": 36, "active": True},
    {"name": "Bob", "age": 19, "active": False},
    {"name": "Cy",  "age": 52, "active": True},
    {"name": "Di",  "age": 28, "active": True},
]


class TestQuery(unittest.TestCase):
    def test_where_criteria(self):
        self.assertEqual(query(USERS).where(active=True).count(), 3)

    def test_where_predicate(self):
        self.assertEqual(query(USERS).where(lambda u: u["age"] >= 30).count(), 2)

    def test_chaining_order_limit_select(self):
        result = (query(USERS)
                  .where(active=True)
                  .order_by("age", desc=True)
                  .select("name"))
        self.assertEqual(result, [{"name": "Cy"}, {"name": "Ada"}, {"name": "Di"}])

    def test_order_ascending(self):
        names = query(USERS).order_by("age").pluck("name")
        self.assertEqual(names, ["Bob", "Di", "Ada", "Cy"])

    def test_limit_offset_first(self):
        self.assertEqual(query(USERS).limit(2).count(), 2)
        self.assertEqual(query(USERS).order_by("age").offset(1).first()["name"], "Di")

    def test_aggregates(self):
        q = query(USERS)
        self.assertEqual(query(USERS).sum("age"), 135)
        self.assertEqual(query(USERS).max("age"), 52)
        self.assertEqual(query(USERS).min("age"), 19)
        self.assertAlmostEqual(query(USERS).avg("age"), 33.75)

    def test_does_not_mutate_source(self):
        query(USERS).where(active=True).order_by("age")
        self.assertEqual(len(USERS), 4)   # original untouched
        self.assertEqual(USERS[0]["name"], "Ada")

    def test_order_by_with_missing_key(self):
        recs = [{"a": 1}, {}, {"a": 2}]
        # missing values sort last; no crash
        self.assertEqual(query(recs).order_by("a").pluck("a"), [1, 2, None])


if __name__ == "__main__":
    unittest.main()
