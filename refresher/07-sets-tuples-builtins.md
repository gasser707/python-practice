[← Index](index.md)

# Sets, tuples and handy built-ins

## Sets and tuples

```python
s = set(a); s.add(5); s.discard(9)     # discard: no error if missing
a_set & b_set, a_set | b_set, a_set - b_set
seen = set()                           # O(1) membership; "x in list" is O(n)
t = (1, 2); x, y = t                   # tuples are hashable: usable as dict keys
list(dict.fromkeys(items))             # dedupe, keeping order
```

## Handy built-ins

```python
divmod(7, 2)          # (3, 1)
7 // 2, -7 // 2       # 3, -4  (floor division rounds down)
-7 % 2                # 1      (result takes the sign of the divisor)
2 ** 100              # ints never overflow
round(2.5)            # 2      (banker's rounding)
abs(-3), pow(2, 10)
float("inf")          # starting value for a running minimum
int("42"), str(42), int("ff", 16)
range(5), range(2, 10, 3)
reversed(a), enumerate(a, start=1)
```
