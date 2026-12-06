[← Index](index.md)

# JSON and CSV

## JSON

```python
import json

data = json.loads('{"name": "amy", "tags": ["a"], "active": true, "age": null}')
# {'name': 'amy', 'tags': ['a'], 'active': True, 'age': None}    string -> dict
json.dumps({"a": 1, "ok": False, "x": None})   # '{"a": 1, "ok": false, "x": null}'
json.dumps(data, indent=2, sort_keys=True)     # pretty-printed

with open("data.json") as f:       # load / dump work on files,
    data = json.load(f)            # loads / dumps (with "s") on strings
```

- `true`/`false`/`null` become `True`/`False`/`None`.
- Dict keys always come back as strings: `json.dumps({1: "a"})` gives `'{"1": "a"}'`.
- A `datetime` (and most custom objects) can't be serialized: `TypeError`. Convert first with `.isoformat()` or `dataclasses.asdict(...)`.
- Invalid JSON raises `json.JSONDecodeError`. Single quotes aren't valid JSON: `json.loads("{'a': 1}")` fails.

## CSV

Don't parse CSV with `split(",")`: quoted fields can contain commas.

```python
'amy,"Paris, FR",30'.split(",")    # ['amy', '"Paris', ' FR"', '30']   wrong
```

```python
import csv, io

text = 'name,city,amount\namy,"Paris, FR",30\nbob,Rome,12.5\namy,Oslo,10\n'

rows = list(csv.reader(io.StringIO(text)))   # io.StringIO makes a string act like a file
# [['name', 'city', 'amount'], ['amy', 'Paris, FR', '30'], ['bob', 'Rome', '12.5'], ...]
header, *data = rows               # split off the header row

for row in csv.DictReader(io.StringIO(text)):   # each row as a dict keyed by the header
    row                            # {'name': 'amy', 'city': 'Paris, FR', 'amount': '30'}
```

Every value comes back as a string, so convert before doing math:

```python
from collections import defaultdict

totals = defaultdict(float)
for row in csv.DictReader(io.StringIO(text)):
    totals[row["name"]] += float(row["amount"])
dict(totals)                       # {'amy': 40.0, 'bob': 12.5}
```

Files and other options:

```python
with open("data.csv", newline="") as f:   # newline="" is what the csv docs ask for
    for row in csv.DictReader(f): ...

csv.reader(f, delimiter=";")             # semicolon- or tab-separated ("\t")
csv.reader(f, skipinitialspace=True)     # ignore the space after each comma
```

Writing (quoting is handled for you):

```python
out = io.StringIO()                       # or open("out.csv", "w", newline="")
w = csv.writer(out)
w.writerow(["name", "note"])
w.writerow(["amy", 'said "hi", left'])
out.getvalue()                            # 'name,note\r\namy,"said ""hi"", left"\r\n'

w = csv.DictWriter(out, fieldnames=["name", "total"])
w.writeheader()
w.writerows([{"name": "amy", "total": 40.0}])
```

- A row with fewer fields than the header gets `None` for the missing ones in `DictReader`: check before using.
- Values aren't stripped: `" y "` stays `" y "` unless you `.strip()` it.
- The writer ends lines with `\r\n` by default (the CSV standard).
