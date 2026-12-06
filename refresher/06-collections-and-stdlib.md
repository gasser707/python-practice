[← Index](index.md)

# collections, heapq, bisect, itertools, functools

## collections: write less code

```python
from collections import Counter, defaultdict, deque

c = Counter("banana")         # Counter({'a': 3, 'n': 2, 'b': 1})
c = Counter(words)
c["x"] += 1                   # missing keys start at 0
c.most_common(2)              # [('a', 3), ('n', 2)]; ties keep first-seen order,
                              # so sort yourself when ties must go alphabetically
Counter("listen") == Counter("silent")   # True: anagram check
Counter("aab") - Counter("ab")           # Counter({'a': 1}); drops zero/negative counts

groups = defaultdict(list)
for w in words:
    groups["".join(sorted(w))].append(w)   # anagram groups
dict(groups)                  # convert back before returning if a plain dict is expected

q = deque([1, 2]); q.append(3); q.popleft()   # O(1) queue (for BFS)
```

## heapq and bisect

```python
import heapq
h = [5, 1, 4]
heapq.heapify(h)              # in place, O(n); h[0] is always the smallest
heapq.heappush(h, 2)
heapq.heappop(h)              # 1
heapq.nlargest(2, [5, 1, 4])  # [5, 4]   (nsmallest too; both take key=)
heapq.heappush(h, -7)         # min-heap only: push negatives for a max-heap
heapq.heappush(pq, (dist, node))   # tuples compare by first item: priority queue

import bisect
xs = [1, 3, 3, 7]             # must already be sorted
bisect.bisect_left(xs, 3)     # 1   first index where 3 could go
bisect.bisect_right(xs, 3)    # 3   index after the last 3
bisect.insort(xs, 5)          # insert keeping it sorted
```

## itertools and functools

```python
from itertools import combinations, permutations, product, accumulate, groupby
list(combinations([1, 2, 3], 2))   # [(1, 2), (1, 3), (2, 3)]
list(permutations("ab"))           # [('a', 'b'), ('b', 'a')]
list(product([0, 1], repeat=2))    # [(0, 0), (0, 1), (1, 0), (1, 1)]
list(accumulate([1, 2, 3]))        # [1, 3, 6]   running sums
[(k, len(list(g))) for k, g in groupby("aaabcc")]   # [('a', 3), ('b', 1), ('c', 2)]
                                   # groupby only groups ADJACENT equal items

from functools import cache        # (3.9+; lru_cache(maxsize=None) on older)
@cache
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)   # memoized: O(n), not O(2^n)
```
