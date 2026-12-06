import json, random, sys
random.seed(2026)

def ref(prices, budget):
    best = total = left = 0
    for right, p in enumerate(prices):
        total += p
        while total > budget:
            total -= prices[left]; left += 1
        best = max(best, right - left + 1)
    return best

def brute(prices, budget):
    best = 0
    for i in range(len(prices)):
        s = 0
        for j in range(i, len(prices)):
            s += prices[j]
            if s > budget: break
            best = max(best, j - i + 1)
    return best

cases = []  # (prices, budget, sample)
cases.append(([2, 1, 1, 3, 4], 5, True))
cases.append(([7, 8, 9], 5, True))
cases += [
    ([5], 5, False),                       # single, exactly budget
    ([6], 5, False),                       # single, too expensive
    ([1, 2, 3], 0, False),                 # zero budget
    ([1, 1, 1, 1], 4, False),              # whole street fits exactly
    ([9, 9, 1, 1, 1], 3, False),           # best stretch at the end
    ([1, 1, 1, 9, 9], 3, False),           # best stretch at the start
    ([3, 10, 1, 1, 10, 2, 2, 2], 6, False),# best stretch in the middle-end; greedy traps
    ([10**9] * 5, 10**14, False),          # big numbers, everything fits
    ([4, 2, 10, 1, 1, 1, 1, 10], 4, False),
]
for _ in range(4):                         # small random, checked by brute force
    n = random.randint(5, 40)
    cases.append(([random.randint(1, 20) for _ in range(n)], random.randint(0, 80), False))
n = 10**5                                  # large: O(n^2) must time out
cases.append(([random.randint(1, 10**9) for _ in range(n)], 5 * 10**10, False))
cases.append(([random.randint(1, 100) for _ in range(n)], 10**14, False))   # whole street fits
cases.append(([random.randint(1, 1000) for _ in range(n)], 2 * 10**6, False))

out = []
for prices, budget, sample in cases:
    exp = ref(prices, budget)
    if len(prices) <= 1000:
        assert exp == brute(prices, budget), (prices, budget)
    out.append({"sample": sample,
                "input": f"{len(prices)}\n" + "\n".join(map(str, prices)) + f"\n{budget}\n",
                "expected": str(exp)})
json.dump(out, open(sys.argv[1], "w"))
print([c["expected"] for c in out])
