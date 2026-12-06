# Window Shopping

Maya is walking down a street lined with `n` souvenir stalls. Stall `i` sells exactly one souvenir, priced at `prices[i]`.

Maya wants to buy one souvenir from **each stall in an unbroken stretch** of the street. She can start and stop at any stall, but she can't skip a stall in the middle. She has `budget` money in total and can't go over it.

What is the maximum number of stalls she can buy from?

## Function Description

Complete the function `maxStalls` in the editor below.

`maxStalls` has the following parameters:

- `int prices[n]`: the price of the souvenir at each stall, in street order
- `long budget`: the total amount Maya can spend

**Returns**

- `int`: the length of the longest unbroken stretch of stalls whose total price is at most `budget`. Return `0` if she can't afford even one souvenir.

## Input Format

The first line contains an integer `n`, the number of stalls.
Each of the next `n` lines contains an integer `prices[i]`.
The last line contains a long integer `budget`.

## Constraints

- `1 ≤ n ≤ 10^5`
- `1 ≤ prices[i] ≤ 10^9`
- `0 ≤ budget ≤ 10^14`

## Sample Input 0

```
5
2
1
1
3
4
5
```

## Sample Output 0

```
3
```

## Explanation 0

`prices = [2, 1, 1, 3, 4]`, `budget = 5`.

- Stalls 0–2 cost `2 + 1 + 1 = 4`, which fits.
- Stalls 1–3 cost `1 + 1 + 3 = 5`, which also fits (spending exactly the budget is allowed).
- No stretch of 4 stalls fits: `2 + 1 + 1 + 3 = 7` and `1 + 1 + 3 + 4 = 9`.

The answer is `3`.

## Sample Input 1

```
3
7
8
9
5
```

## Sample Output 1

```
0
```

## Explanation 1

Every souvenir costs more than the budget of `5`, so Maya can't buy anything.
