# Leaderboard

A game server records the points each player earns per match. Build the final leaderboard.

Each result line is `"<name> <points>"`, for example `"ana 10"`. Points can be **negative** (penalties). A player can appear on many lines, and their **total** is the sum.

## Ranking

- Players are ordered by total, **highest first**.
- Players with the **same total share the same rank** and are listed **alphabetically** by name.
- After a tie, the next rank **skips ahead**: two players tied at rank 2 are followed by rank 4, not 3. (The rank equals 1 + the number of players with a strictly higher total.)

## Function Description

Complete the function `rankPlayers` in the editor below.

`rankPlayers` has the following parameter:

- `string results[n]`: the match results, in any order

**Returns**

- `string[]`: one line per player, formatted `"<rank> <name> <total>"`, in leaderboard order

## Input Format

The first line contains `n`. Each of the next `n` lines contains a result.

## Constraints

- `1 ≤ n ≤ 10^5`
- Names are 1 to 10 lowercase letters.
- `-100 ≤ points ≤ 100`

## Sample Input 0

```
7
ana 10
ben 7
cy 5
ana -3
dee 9
cy 2
eve 4
```

## Sample Output 0

```
1 dee 9
2 ana 7
2 ben 7
2 cy 7
5 eve 4
```

## Explanation 0

Totals: ana 10 − 3 = 7, ben 7, cy 5 + 2 = 7, dee 9, eve 4.

- `dee` has the highest total, so rank 1.
- `ana`, `ben` and `cy` tie at 7. They share rank 2 and are listed alphabetically.
- Four players are ahead of `eve`, so `eve` is rank 5.

## Sample Input 1

```
3
bo 3
al 3
cat 1
```

## Sample Output 1

```
1 al 3
1 bo 3
3 cat 1
```
