[← Index](index.md)

# Dicts

Reading and writing (comments show `d` after each change, or what a lookup returns):

```python
d = {"a": 1, "b": 2}
d["c"] = 3           # {'a': 1, 'b': 2, 'c': 3}
d["a"] = 10          # {'a': 10, 'b': 2, 'c': 3}   same key overwrites
d["z"]               # KeyError
d.get("z")           # None
d.get("z", 0)        # 0
"a" in d             # True    checks keys, not values
10 in d.values()     # True
d.pop("b")           # returns 2 -> {'a': 10, 'c': 3}
d.pop("z", None)     # None    safe: no KeyError
del d["c"]           # {'a': 10}   KeyError if missing
len(d)               # 1
d[(1, 2)] = "ok"     # tuples work as keys; d[[1, 2]] raises TypeError (lists aren't hashable)
```

Views:

```python
d = {"a": 1, "b": 2}
list(d)              # ['a', 'b']       looping over a dict gives its keys
list(d.values())     # [1, 2]
list(d.items())      # [('a', 1), ('b', 2)]
```

Counting and grouping by hand ([`Counter` and `defaultdict`](06-collections-and-stdlib.md) do the same with less code):

```python
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1      # {'b': 1, 'a': 3, 'n': 2}

groups = {}
for w in ["ant", "bee", "ape"]:
    groups.setdefault(w[0], []).append(w)   # {'a': ['ant', 'ape'], 'b': ['bee']}
```

Building and transforming:

```python
dict(zip(["a", "b"], [1, 2]))        # {'a': 1, 'b': 2}
dict([("a", 1), ("b", 2)])           # {'a': 1, 'b': 2}   from pairs
dict.fromkeys("abc", 0)              # {'a': 0, 'b': 0, 'c': 0}
{w: len(w) for w in ["hi", "hey"]}   # {'hi': 2, 'hey': 3}

d = {"a": 1, "b": 2}
{k: v for k, v in d.items() if v > 1}   # {'b': 2}           filter
{v: k for k, v in d.items()}            # {1: 'a', 2: 'b'}   invert; repeated values: last key wins
d | {"b": 20, "c": 3}                   # {'a': 1, 'b': 20, 'c': 3}
                                        # merge (3.9+), right side wins; d.update(...) does it in place
```

Sorting and finding extremes:

```python
scores = {"cat": 3, "bob": 5, "amy": 3}
sorted(scores)                                   # ['amy', 'bob', 'cat']   keys only
sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
                                                 # [('bob', 5), ('cat', 3), ('amy', 3)]
sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
                                                 # [('bob', 5), ('amy', 3), ('cat', 3)]
                                                 # ties go alphabetically: usually what's asked
max(scores, key=scores.get)                      # 'bob'   key with the largest value
max(scores.values())                             # 5
[k for k, v in scores.items() if v == 3]         # ['cat', 'amy']   every key with that value
```

Dicts keep insertion order. Don't add or delete keys while looping over the dict; loop over `list(d)` instead.
