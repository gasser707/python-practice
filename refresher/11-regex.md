[← Index](index.md)

# Regex

```python
import re
```

| Piece | Meaning |
|---|---|
| `\d` `\w` `\s` | digit, word character (letter, digit, `_`), whitespace |
| `.` | any character |
| `+` `*` `?` | one or more, zero or more, optional |
| `{4}` `{2,5}` | exactly 4, between 2 and 5 |
| `[abc]` `[^abc]` | one of these, none of these |
| `^` `$` | start, end |
| `(...)` | capture group |
| `\.` | a literal dot (escape special characters) |

```python
re.fullmatch(r"\d{3}-\d{4}", "555-1234")   # <re.Match ...>  (truthy): whole string matches
re.fullmatch(r"\d{3}-\d{4}", "555-12345")  # None
re.match(r"\d+", "12ab").group()           # '12'    must match at the START only
re.search(r"\d+", "ab12").group()          # '12'    first match ANYWHERE
re.findall(r"\d+", "a1b22c333")            # ['1', '22', '333']
re.findall(r"(\w+)=(\d+)", "a=1, b=22")    # [('a', '1'), ('b', '22')]   groups -> tuples
re.sub(r"\s+", " ", "a   b \t c")          # 'a b c'
re.split(r"[,;]\s*", "a, b;c")             # ['a', 'b', 'c']

m = re.fullmatch(r"(\w+)@(\w+)\.com", "amy@site.com")
m.group(1), m.groups()                     # ('amy', ('amy', 'site'))
m = re.match(r"(?P<user>\w+)@(?P<domain>[\w.]+)", "amy@site.com")
m["user"], m["domain"]                     # ('amy', 'site.com')   named groups

PHONE = re.compile(r"\d{3}-\d{4}")         # compile once when used in a loop
if PHONE.fullmatch(s): ...
```

- Always write patterns as raw strings `r"..."`, so Python leaves the backslashes alone.
- For validation use `fullmatch`. `match` only checks the start, so `re.match(r"\d{3}", "1234")` still matches.
- A failed match returns `None`, so check before calling `.group()`.
