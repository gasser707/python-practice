# Key-Card Alert

An office building logs every time an employee swipes their key card. Security wants to flag anyone who swipes **three or more times within one hour**, as a sign that a card might be shared.

You get two lists of the same length: `names[i]` swiped at `times[i]`. All swipes happen on the same day.

## Function Description

Complete the function `alertNames` in the editor below.

`alertNames` has the following parameters:

- `string names[n]`: who swiped, one entry per swipe
- `string times[n]`: when they swiped, in 24-hour `"HH:MM"` format, **not in any particular order**

**Returns**

- `string[]`: every employee who swiped 3 or more times within one hour, **sorted alphabetically**, each listed once. Return an empty list if nobody triggers the alert.

## Rules

- "Within one hour" includes the boundary: `"10:00"`, `"10:30"` and `"11:00"` count (60 minutes from first to last). `"10:00"`, `"10:30"` and `"11:01"` don't (61 minutes).
- All swipes are on the same day, so `"23:50"` and `"00:10"` are almost a full day apart, not 20 minutes.
- Two swipes at the exact same time both count.

## Input Format

The first line contains an integer `n`. Each of the next `n` lines contains `names[i]`.
The next line contains `n` again. Each of the next `n` lines contains `times[i]`.

## Constraints

- `1 ≤ n ≤ 10^5`
- `names[i]` is 1 to 10 lowercase letters.
- `times[i]` is a valid time from `"00:00"` to `"23:59"`.

## Sample Input 0

```
7
amy
bob
amy
bob
amy
bob
bob
7
10:10
08:00
09:10
09:30
09:55
11:00
12:45
```

## Sample Output 0

```
amy
```

## Explanation 0

- `amy` swiped at 10:10, 09:10 and 09:55. Sorted, that's 09:10, 09:55, 10:10: three swipes in exactly 60 minutes, so she's flagged.
- `bob` swiped at 08:00, 09:30, 11:00 and 12:45. No three of those fit within an hour.

## Sample Input 1

```
12
zed
kim
lee
zed
abe
kim
lee
zed
kim
abe
lee
abe
12
23:30
12:00
08:00
23:59
17:00
12:30
08:00
00:10
13:01
17:59
08:00
17:30
```

## Sample Output 1

```
abe
lee
```

## Explanation 1

- `zed` (00:10, 23:30, 23:59): the swipes don't wrap around midnight, so no.
- `kim` (12:00, 12:30, 13:01): 61 minutes from first to last, so no.
- `lee` swiped three times at 08:00, so yes.
- `abe` (17:00, 17:30, 17:59): 59 minutes, so yes.

The names are returned in alphabetical order.
