[← Index](index.md)

# Lists

Adding and removing (comments show `a` after each change, or what a call returns):

```python
a = [3, 1, 2]
a.append(4)          # [3, 1, 2, 4]
a.extend([5, 6])     # [3, 1, 2, 4, 5, 6]         adds each item
                     # (a.append([5, 6]) would add ONE item: [..., [5, 6]])
a.insert(0, 9)       # [9, 3, 1, 2, 4, 5, 6]
a.pop()              # returns 6  -> [9, 3, 1, 2, 4, 5]
a.pop(0)             # returns 9  -> [3, 1, 2, 4, 5]   O(n): use a deque for queues
a.remove(4)          # [3, 1, 2, 5]               first match; ValueError if missing
a.index(2)           # 2                          first match; ValueError if missing
a.count(3)           # 1
3 in a               # True                       O(n); use a set for many lookups
len(a), min(a), max(a), sum(a)   # (4, 1, 5, 11)
[1, 2] + [3]         # [1, 2, 3]
[0] * 3              # [0, 0, 0]
```

Sorting:

```python
nums = [3, 1, 2]
sorted(nums)                 # [1, 2, 3]   new list, nums unchanged
sorted(nums, reverse=True)   # [3, 2, 1]
nums.sort()                  # returns None, nums is now [1, 2, 3]
                             # never write nums = nums.sort()

words = ["kiwi", "fig", "banana", "apple"]
sorted(words)                # ['apple', 'banana', 'fig', 'kiwi']
sorted(words, key=len)       # ['fig', 'kiwi', 'apple', 'banana']
sorted(words, key=lambda w: (-len(w), w))   # ['banana', 'apple', 'kiwi', 'fig']
                                            # longest first, ties alphabetical
sorted(["b", "B", "a"])      # ['B', 'a', 'b']   capitals sort first
sorted(["b", "B", "a"], key=str.lower)      # ['a', 'b', 'B']
sorted("bca")                # ['a', 'b', 'c']   always a list; "".join(...) -> "abc"

pairs = [("cat", 2), ("amy", 1), ("bob", 2)]
sorted(pairs)                           # [('amy', 1), ('bob', 2), ('cat', 2)]  by 1st item, then 2nd
sorted(pairs, key=lambda p: p[1])       # [('amy', 1), ('cat', 2), ('bob', 2)]
                                        # stable: cat stays before bob, as in the input
sorted(pairs, key=lambda p: (-p[1], p[0]))   # [('bob', 2), ('cat', 2), ('amy', 1)]
                                             # count desc, then name asc
```

Indexing and slicing (`[start:stop:step]`, stop excluded):

```python
a = [10, 20, 30, 40, 50]
a[0], a[-1]          # (10, 50)
a[1:3]               # [20, 30]
a[:2], a[-2:]        # ([10, 20], [40, 50])   first two, last two
a[::2]               # [10, 30, 50]           every second item
a[::-1]              # [50, 40, 30, 20, 10]   reversed copy
a[10:]               # []                     slices never raise; a[10] raises IndexError
```

Copying:

```python
b = a                # NOT a copy: two names for the same list
b = a[:]             # shallow copy (or list(a), a.copy())
grid = [[1, 2], [3, 4]]
g2 = [row[:] for row in grid]   # copies the rows too; grid[:] would share them
```

Comprehensions:

```python
[x * 2 for x in range(5)]               # [0, 2, 4, 6, 8]
[x for x in range(10) if x % 3 == 0]    # [0, 3, 6, 9]                 filter goes at the end
["even" if x % 2 == 0 else "odd" for x in range(3)]   # ['even', 'odd', 'even']
                                        # if/else (choosing a value) goes at the start
[[0] * 3 for _ in range(2)]             # [[0, 0, 0], [0, 0, 0]]       2x3 grid, correct
[[0] * 3] * 2                           # looks the same, but both rows are ONE list:
                                        # g[0][0] = 1 also changes g[1][0]
[x for row in [[1, 2], [3]] for x in row]   # [1, 2, 3]   flatten (loops in reading order)
list(range(3)), list("abc")             # ([0, 1, 2], ['a', 'b', 'c'])
```
