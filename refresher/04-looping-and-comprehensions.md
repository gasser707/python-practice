[← Index](index.md)

# Looping and comprehensions

## Looping the Pythonic way

Loop over items, not indexes. Use `range(len(...))` only when you really need to work with positions, such as comparing `a[i]` with `a[i + 1]` or writing into `a[i]`.

```python
nums = [10, 20, 30]
for x in nums: ...                          # not: for i in range(len(nums)): x = nums[i]
for i, x in enumerate(nums): ...            # (0, 10), (1, 20), (2, 30)
for i, x in enumerate(nums, start=1): ...   # (1, 10), (2, 20), (3, 30)
for x in reversed(nums): ...                # 30, 20, 10
for k, v in d.items(): ...                  # dict keys and values together

names, ages = ["amy", "bob"], [30, 25]
for name, age in zip(names, ages): ...      # ('amy', 30), ('bob', 25); stops at the shorter one
list(zip(nums, nums[1:]))                   # [(10, 20), (20, 30)]   adjacent pairs
list(zip(*[[1, 2, 3], [4, 5, 6]]))          # [(1, 4), (2, 5), (3, 6)]   transpose a grid

for r, row in enumerate(grid):              # 2D with coordinates
    for c, val in enumerate(row): ...
```

Unpacking:

```python
x, y = 1, 2
x, y = y, x                     # swap: x == 2, y == 1
first, *rest = [1, 2, 3]        # first == 1, rest == [2, 3]
*init, last = [1, 2, 3]         # init == [1, 2], last == 3
for name, (px, py) in [("p", (1, 2))]: ...   # nested unpacking
```

Let a built-in do the loop:

```python
sum(x * x for x in nums)                    # 1400
sum(1 for w in words if w.startswith("a"))  # 1     count matches
any(x > 25 for x in nums)                   # True  stops at the first match
all(x > 0 for x in nums)                    # True
next((x for x in nums if x > 15), None)     # 20    first match, or None
max(words, key=len)                         # 'banana'
```

`for ... else`: the `else` block runs only if the loop finished without `break`.

```python
for x in nums:
    if x == 99:
        break
else:
    print("not found")          # prints, since 99 isn't in nums
```

## Comprehensions, generators, map/filter, lambda

The Pythonic default is a comprehension. Square brackets build a list right away; parentheses make a generator, which produces items one at a time as they're asked for (lazy, like Ruby's `.lazy`).

```python
nums = [1, 2, 3, 4]
[x * x for x in nums]            # [1, 4, 9, 16]       list: built now, reusable
(x * x for x in nums)            # <generator object>  nothing computed yet
sum(x * x for x in nums)         # 30   a generator passed straight to a function needs no extra ()
max(len(w) for w in ["hi", "hey"])   # 3
"-".join(str(x) for x in nums)   # '1-2-3-4'
{x % 2 for x in nums}            # {0, 1}               set comprehension
```

A generator can only be looped over once:

```python
g = (x * x for x in nums)
list(g)                          # [1, 4, 9, 16]
list(g)                          # []    already used up, and no error tells you
len(g)                           # TypeError; g[0] too
```

Pick a list when you need the result more than once, or `len`, indexing, slicing, sorting or printing. Pick a generator when it's used once, especially feeding `sum`, `any`, `all`, `min`, `max`, `join`, `Counter` or a `for` loop, or when the data is huge.

`map` and `filter` are fine with a function that already has a name. With a `lambda`, write a comprehension instead:

```python
list(map(int, "1 2 3".split()))         # [1, 2, 3]       good: named function
list(map(str.upper, ["a", "b"]))        # ['A', 'B']
list(filter(None, ["a", "", "b"]))      # ['a', 'b']      drops falsy items
list(map(lambda x: x * 2, nums))        # works, but write [x * 2 for x in nums]
list(filter(lambda x: x > 2, nums))     # works, but write [x for x in nums if x > 2]
```

`lambda` is a one-expression unnamed function. Its main job is the `key=` argument: `sorted(..., key=lambda p: (-p[1], p[0]))`, `max(..., key=...)`. If it needs a name or more than one expression, write a `def`.

`functools.reduce` is rarely needed; a built-in usually does the job:

```python
from functools import reduce
import math
reduce(lambda a, b: a + b, nums)  # 10   but just write sum(nums)
math.prod(nums)                   # 24   product
```

Generator functions: `yield` hands back one value and pauses until the next value is asked for. Use one when the logic doesn't fit in a single expression:

```python
def evens_up_to(n):
    for i in range(0, n + 1, 2):
        yield i

list(evens_up_to(6))             # [0, 2, 4, 6]
for e in evens_up_to(4): ...     # 0, 2, 4
```
