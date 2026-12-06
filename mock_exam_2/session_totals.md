# Session Totals

A web app logs when users log in and out. Work out how many minutes each user was logged in during the day.

Each event line is `"<HH:MM> <user> <LOGIN|LOGOUT>"`, for example `"09:15 ana LOGOUT"`. Events are in **chronological order**, all on the same day. Events with the same time are processed in the order given.

## Rules

- A session starts at a `LOGIN` and ends at that user's next `LOGOUT`. Its length is the difference in minutes.
- A `LOGIN` while the user is **already logged in** is ignored. The session keeps its original start.
- A `LOGOUT` while the user is **not logged in** is ignored.
- If a user is still logged in after the last event, their session ends at **midnight**, which counts as `24:00`.
- A user's total is the sum of all their sessions.

## Function Description

Complete the function `sessionTotals` in the editor below.

`sessionTotals` has the following parameter:

- `string events[n]`: the log events, in chronological order

**Returns**

- `string[]`: one `"<user> <minutes>"` line for **every user that appears in the log**, even if their total is 0. Order by total **highest first**, with ties broken **alphabetically** by name.

## Input Format

The first line contains `n`. Each of the next `n` lines contains an event.

## Constraints

- `1 ≤ n ≤ 10^5`
- Times are between `00:00` and `23:59`.
- User names are 1 to 10 lowercase letters.

## Sample Input 0

```
7
08:00 ana LOGIN
08:30 bob LOGIN
09:00 ana LOGIN
09:15 ana LOGOUT
09:20 cy LOGOUT
10:00 bob LOGOUT
23:00 ana LOGIN
```

## Sample Output 0

```
ana 135
bob 90
cy 0
```

## Explanation 0

- `ana`: logged in at 08:00. The 09:00 `LOGIN` is ignored because she's already logged in. She logs out at 09:15: 75 minutes. She logs in again at 23:00 and never logs out, so that session runs to midnight: 60 minutes. Total 135.
- `bob`: 08:30 to 10:00, 90 minutes.
- `cy`: only a `LOGOUT` without being logged in, which is ignored. Total 0, but cy still appears.

## Sample Input 1

```
4
10:00 bo LOGIN
10:00 al LOGIN
11:00 al LOGOUT
11:00 bo LOGOUT
```

## Sample Output 1

```
al 60
bo 60
```

## Explanation 1

Both have 60 minutes, so they're ordered alphabetically.
