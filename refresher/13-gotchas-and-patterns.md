[← Index](index.md)

# Gotchas and patterns

## Gotchas reviewers notice

- Mutable default argument: `def f(x, acc=[])` shares one list across calls. Use `acc=None`, then `if acc is None: acc = []`.
- `is` vs `==`: compare values with `==`; use `is` only for `None` (see [Comparisons](05-comparisons-and-truthiness.md)).
- `a.sort()` returns `None`.
- `split(" ")` vs `split()` (see [Strings](01-strings.md)).
- An empty list, dict, string or `0` is falsy. Use `if x is None` when 0 is a valid value.
- Integer division: `/` always returns a float, even `4 / 2` gives `2.0`. Use `//` for ints.
- Don't add or remove items from a list while looping over it. Build a new list (comprehension) instead.
- Deep recursion fails near 1000 calls (`RecursionError`). Use an iterative version or a stack for big inputs.
- Shadowing built-ins: naming a variable `list`, `dict`, `str`, `sum`, `max` or `id` breaks the built-in later.

## Which pattern is it?

Before designing classes, spend 30 seconds matching the problem to a row. The algorithm decides the core, and your structure goes around it.

| Hint in the problem | Pattern | Practice problem |
|---|---|---|
| "within the last N seconds", "at most K per window", "longest stretch under a budget" | **Sliding window**: a `deque` per key, or two pointers. Drop from the front, never look back. | window_shopping, key_card_alert, rate_limiter |
| "gaps", "overlaps", "free time", "merge ranges" | **Sort by start, then walk with a cursor** (`free_from = max(free_from, end)`) | free_slots |
| "if already X, ignore", login/logout, open/close | **Track current state** while walking events once: one variable per entity after grouping, or a dict keyed by entity in a single pass | session_totals |
| "group by", "per user", "for each X" | **`defaultdict(list)`** or **`Counter`** | error_summary, invalid_transactions |
| "duplicates count separately", "in input order" | **Track by index**, not value: an `id` field or a `[False] * n` list of flags | invalid_transactions |
| "ties share a rank", "top K", "sort by A then B" | **Sort key tuple**: `key=lambda x: (-x.score, x.name)` | leaderboard, top_words |
| "latest", "highest", "first among ties" | **`max(items, key=...)`**, which keeps the first among ties, so there's no need to sort | latest_versions |
| "all or nothing", "reject the whole order" | **Check everything first, then apply** | warehouse_orders |
| brackets, nesting, undo | **Stack**: a list with `append` and `pop` | matching_brackets |
| custom comparison ("1.10" > "1.9") | **Key function that returns a tuple** of ints, padded to the same length | latest_versions |

## Patterns that come up often

```python
# Two pointers on a sorted list: pair summing to target
i, j = 0, len(xs) - 1
while i < j:
    s = xs[i] + xs[j]
    if s == target: break
    if s < target: i += 1
    else: j -= 1

# Sliding window: longest substring without repeats
last, start, best = {}, 0, 0
for i, ch in enumerate(s):
    if last.get(ch, -1) >= start:
        start = last[ch] + 1
    last[ch] = i
    best = max(best, i - start + 1)

# Prefix sums: sum of xs[l:r] in O(1) after O(n) setup
pre = [0]
for x in xs: pre.append(pre[-1] + x)
pre[r] - pre[l]

# Grid neighbors (4 directions) with bounds check
for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    nr, nc = r + dr, c + dc
    if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]): ...

# BFS shortest path (unweighted)
dist = {start: 0}
q = deque([start])
while q:
    node = q.popleft()
    for nxt in adj[node]:
        if nxt not in dist:
            dist[nxt] = dist[node] + 1
            q.append(nxt)
```

Rough limits: n ≤ 10^3 allows O(n²); n ≤ 10^5–10^6 needs O(n log n) or O(n).
