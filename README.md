# larzquery

**Query a list of dicts the way you'd query a database — filter, sort, select.**

Once you have a collection of records (from a file, a store, an API), you need to
ask questions of it: "the active users, oldest first, just their names". larzquery
gives you a small, chainable query language over a plain list of dicts — `where`,
`order_by`, `limit`, `select`, and aggregates — so you can express those questions
readably, and understand how database queries work underneath. Zero dependencies.

## Install

```bash
pip install larzquery
```

## Use

```python
from larzquery import query

users = [{"name": "Ada", "age": 36, "active": True},
         {"name": "Bob", "age": 19, "active": False},
         {"name": "Cy",  "age": 52, "active": True}]

query(users).where(active=True).order_by("age", desc=True).select("name")
# [{'name': 'Cy'}, {'name': 'Ada'}]
query(users).where(lambda u: u["age"] >= 21).count()   # 2
```

## Learn to code with Larz

Part of the **learn-to-code toolkit** in the [Larz stack](https://github.com/larz-scripter) —
see the [Learn to Code platform](https://larzos.com/learn/). Pairs with
[larzstore](https://github.com/larz-scripter/larzstore).

## Tests

```bash
python -m unittest discover -s tests -v   # 8 tests
```

## License

MIT (c) larz-scripter
