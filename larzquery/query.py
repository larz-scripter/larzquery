# -*- coding: utf-8 -*-
"""Query a list of dicts the way you'd query a database - filter, sort, select.

Once you have a collection of records (from a file, a store, an API), you need to
ask questions of it: 'the active users, oldest first, just their names'. larzquery
gives you a small, chainable query language over a plain list of dicts - where,
order_by, limit, select, and aggregates - so you can express those questions
readably, and understand how database queries work underneath. Zero dependencies.

    from larzquery import query

    users = [{"name": "Ada", "age": 36, "active": True},
             {"name": "Bob", "age": 19, "active": False},
             {"name": "Cy",  "age": 52, "active": True}]

    query(users).where(active=True).order_by("age", desc=True).select("name")
    # [{'name': 'Cy'}, {'name': 'Ada'}]
    query(users).where(lambda u: u["age"] >= 21).count()   # 2
"""

__all__ = ["Query", "query"]


class Query(object):
    """A chainable query over a list of dicts. Chaining methods narrow/order the
    set; terminal methods (all/first/count/select/pluck/sum/avg/min/max) return
    results."""

    def __init__(self, records):
        self._records = [dict(r) for r in records]

    # --- chainable ---
    def where(self, predicate=None, **criteria):
        """Keep records matching a ``predicate`` and/or field==value ``criteria``."""
        def keep(r):
            if predicate is not None and not predicate(r):
                return False
            return all(r.get(k) == v for k, v in criteria.items())
        self._records = [r for r in self._records if keep(r)]
        return self

    def order_by(self, key, desc=False):
        """Sort by a field (missing values sort last)."""
        present = [r for r in self._records if r.get(key) is not None]
        missing = [r for r in self._records if r.get(key) is None]
        present.sort(key=lambda r: r.get(key), reverse=desc)
        self._records = present + missing
        return self

    def limit(self, n):
        self._records = self._records[:n]
        return self

    def offset(self, n):
        self._records = self._records[n:]
        return self

    # --- terminal ---
    def all(self):
        return list(self._records)

    def first(self):
        return self._records[0] if self._records else None

    def count(self):
        return len(self._records)

    def select(self, *fields):
        """Return each record trimmed to just ``fields``."""
        return [{f: r.get(f) for f in fields} for r in self._records]

    def pluck(self, field):
        """Return a flat list of one field's values."""
        return [r.get(field) for r in self._records]

    def sum(self, field):
        return sum(r.get(field, 0) for r in self._records)

    def avg(self, field):
        values = [r.get(field, 0) for r in self._records]
        return sum(values) / len(values) if values else 0

    def min(self, field):
        values = [r.get(field) for r in self._records if r.get(field) is not None]
        return min(values) if values else None

    def max(self, field):
        values = [r.get(field) for r in self._records if r.get(field) is not None]
        return max(values) if values else None

    def __iter__(self):
        return iter(self._records)

    def __len__(self):
        return len(self._records)


def query(records):
    """Start a query over a list of dict records."""
    return Query(records)
