[← Index](index.md)

# HackerRank specifics

- Most questions give you a function to fill in, and the template handles input and output. Don't rewrite the I/O.
- If you do need to read input yourself, pick ONE style (mixing them breaks, because `read()` consumes everything):

```python
# Line by line
n = int(input())
nums = list(map(int, input().split()))

# Or all at once (faster for big inputs): a flat list of tokens
import sys
data = sys.stdin.read().split()
n = int(data[0])
nums = list(map(int, data[1:1 + n]))
```

- Run the visible tests early, then think about hidden ones: empty input, one item, duplicates, ties, negatives, large n (avoid O(n²) when n can be 10^5).
- Readability counts, because engineers read the code: clear names, small helper functions, no dead code.
