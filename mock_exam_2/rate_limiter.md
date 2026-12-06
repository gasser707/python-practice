# Rate Limiter

An API limits how often each user can call it. Decide, request by request, whether to allow or deny it.

Each request line is `"<timestamp> <user>"`, where `timestamp` is in whole seconds, for example `"12 ana"`. Requests arrive in **non-decreasing timestamp order**, and several can share the same second.

## Rules

A request from user `u` at time `t` is **allowed** if, counting only **allowed** requests from `u` with a timestamp in the last `window` seconds, there are **fewer than `limit`**. Otherwise it's **denied**.

- "In the last `window` seconds" means timestamps `ts` with `t - window < ts ≤ t`. A request from exactly `window` seconds ago **no longer counts**.
- **Denied requests don't count** towards the limit.
- Each user has their own limit. Users never affect each other.

## Function Description

Complete the function `processRequests` in the editor below.

`processRequests` has the following parameters:

- `string requests[n]`: the requests, in arrival order
- `int limit`: the most allowed requests per user in any window
- `int window`: the window length in seconds

**Returns**

- `string[]`: `"ALLOW"` or `"DENY"` for each request, in the same order

## Input Format

The first line contains `n`. Each of the next `n` lines contains a request.
The next line contains `limit`, and the last line contains `window`.

## Constraints

- `1 ≤ n ≤ 10^5`
- `1 ≤ limit ≤ 100`, `1 ≤ window ≤ 10^5`
- `0 ≤ timestamp ≤ 10^6`
- User names are 1 to 10 lowercase letters.

## Sample Input 0

```
7
1 ana
2 ana
3 bob
5 ana
11 ana
12 ana
12 ana
2
10
```

## Sample Output 0

```
ALLOW
ALLOW
ALLOW
DENY
ALLOW
ALLOW
DENY
```

## Explanation 0

`limit = 2`, `window = 10`.

- `1 ana`, `2 ana`: ana has made 0 and then 1 allowed requests, so both are allowed.
- `3 bob`: bob has his own limit, so allowed.
- `5 ana`: ana's allowed requests at 1 and 2 are both in the window (−5, 5], so it's denied.
- `11 ana`: the window is (1, 11]. The request at 1 has dropped out, leaving only the one at 2, so it's allowed.
- `12 ana` (first): the window is (2, 12]. The request at 2 has dropped out, and the one at 5 was denied so it doesn't count. Only the one at 11 counts, so it's allowed.
- `12 ana` (second): the requests at 11 and 12 count, so it's denied.

## Sample Input 1

```
3
7 cy
7 cy
8 cy
1
1
```

## Sample Output 1

```
ALLOW
DENY
ALLOW
```

## Explanation 1

With `window = 1`, the request at 7 no longer counts at time 8, because `8 - 1 < 7` is false.
