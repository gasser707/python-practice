[← Index](index.md)

# Comparisons, identity and boolean logic

Comparing values (`==  !=  <  <=  >  >=`) always gives `True` or `False`:

```python
3 == 3.0             # True    compares values, across int/float
3 != 4               # True
1 == "1"             # False   no automatic conversion
1 < "1"              # TypeError: can't order an int and a str
0 <= i < n           # chained: means 0 <= i and i < n (handy bounds check)
[1, 2] == [1, 2]     # True    same contents
[1, 2] < [1, 3]      # True    lists, tuples and strings compare item by item
(2, "a") < (2, "b")  # True    first items tie, so the second decides
"10" < "9"           # True    strings compare character by character, not as numbers
"Z" < "a"            # True    uppercase letters come before lowercase
0.1 + 0.2 == 0.3     # False   float rounding; use math.isclose(0.1 + 0.2, 0.3)
```

`is` checks whether two names refer to the same object, while `==` checks whether the values are equal:

```python
a = [1, 2]
b = [1, 2]
c = a
a == b               # True    equal values
a is b               # False   two separate lists
a is c               # True    c is another name for the same list
c.append(3)          # a is now [1, 2, 3] too

x is None            # the right way to test for None (not x == None)
x is not None        # reads better than: not x is None
```

Use `is` only with `None` (and `True`/`False` in rare cases). For numbers and strings it can work by accident, because Python reuses some small objects, and then fail on other values. Always compare those with `==`.

Membership (`in`, `not in`):

```python
3 in [1, 2, 3]       # True    O(n) for lists, O(1) for sets and dicts
3 not in {1, 2}      # True    prefer this over: not 3 in {1, 2}
"ell" in "hello"     # True    substring check
"a" in {"a": 1}      # True    dicts: checks keys
x in ("+", "-")      # instead of: x == "+" or x == "-"
```

`not`, `and`, `or`:

```python
not True             # False
not []               # True    not works on any value, using truthiness (below)
True and False       # False
True or False        # True
not x == y           # means not (x == y); just write x != y
a or b and c         # means a or (b and c): not binds tightest, then and, then or
                     # add parentheses when you mix them
```

`and` and `or` short-circuit, and they return one of the two operands, not necessarily a bool:

```python
0 or 5               # 5          or: first truthy value, else the last one
"" or "default"      # 'default'  common way to fill in a default...
0 or 10              # 10         ...but 0 counts as "empty" too, which may be a bug
3 and 5              # 5          and: first falsy value, else the last one
[] and xs[0]         # []         stops early, so xs[0] never runs
stack and stack[-1] == "("   # safe peek: stack[-1] runs only if stack isn't empty
```

Truthiness: every value counts as true or false in `if`, `while`, `not`, `and`, `or`:

```python
# Falsy:  False, None, 0, 0.0, "", [], {}, set(), ()
# Truthy: everything else, including "0", " ", [0], [[]], -1
if items: ...        # instead of: if len(items) > 0
if not stack: ...    # instead of: if len(stack) == 0
if x is None: ...    # when 0 or "" are valid values that must not count as missing
if done: ...         # instead of: if done == True
```

Booleans are integers (`True == 1`, `False == 0`), so you can count with them:

```python
True + True                  # 2
sum(x > 0 for x in [3, -1, 2])   # 2    how many are positive
```

Conditional expression (an `if` that produces a value):

```python
"even" if n % 2 == 0 else "odd"   # the else part is required
```

Common mistakes:

```python
if x == 1 or 2:      # ALWAYS true: it means (x == 1) or 2, and 2 is truthy
if x in (1, 2):      # correct

if type(x) == int:   # misses subclasses
if isinstance(x, int):   # preferred (note isinstance(True, int) is also True)
```
