[← Index](index.md)

# Exceptions

```python
try:
    n = int("abc")
except ValueError as e:            # Ruby: rescue ValueError => e
    print(e)                       # invalid literal for int() with base 10: 'abc'
except (TypeError, KeyError):      # several types at once
    ...
else:
    ...                            # runs only if nothing was raised
finally:
    ...                            # always runs (Ruby: ensure)

raise ValueError("bad input")      # Ruby: raise ArgumentError, "bad input"

class InvalidLogLine(Exception):   # custom exception
    pass
```

The ones you'll meet most:

```python
int("abc")        # ValueError         right type, bad value
{}["k"]           # KeyError           use d.get("k") when a missing key is normal
[][0]             # IndexError
1 / 0             # ZeroDivisionError
None.upper()      # AttributeError     usually a variable that's unexpectedly None
"a" + 1           # TypeError          wrong type
```

- Catch the specific exception, never a bare `except:`, which also swallows typos and Ctrl+C.
- For "parse or skip" code, a helper that returns `None` on failure keeps the main logic clean (see `parse_iso_datetime` in [error_summary_polished.py](../error_summary_polished.py)).
