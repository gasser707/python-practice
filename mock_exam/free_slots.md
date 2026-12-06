# Free Slots

A team wants to book a meeting. You get everyone's busy times combined into one list, and must find the free gaps in the working day that are long enough.

The working day runs from `09:00` to `17:00`.

## Rules

- Each meeting is `"HH:MM-HH:MM"` (start-end) in 24-hour time. Meetings are **in no particular order** and may **overlap**.
- Meetings can start before `09:00` or end after `17:00`. Only the part inside the working day matters.
- Meetings that touch (`10:00-11:00` and `11:00-12:00`) leave **no** gap between them.
- A free slot counts only if it's **at least** `minLength` minutes long.

## Function Description

Complete the function `freeSlots` in the editor below.

`freeSlots` has the following parameters:

- `string meetings[n]`: the busy times
- `int minLength`: the shortest useful slot, in minutes

**Returns**

- `string[]`: the free slots as `"HH:MM-HH:MM"`, zero-padded, **in chronological order**. Return an empty list if there are none.

## Input Format

The first line contains `n`. Each of the next `n` lines contains a meeting.
The last line contains `minLength`.

## Constraints

- `0 ≤ n ≤ 10^5`
- `1 ≤ minLength ≤ 480`
- Times are between `00:00` and `23:59`, and each meeting's start is before its end.

## Sample Input 0

```
5
13:00-14:00
09:30-10:00
10:00-10:45
08:00-09:15
13:30-15:00
30
```

## Sample Output 0

```
10:45-13:00
15:00-17:00
```

## Explanation 0

Inside the working day, the busy times are 09:00-09:15, 09:30-10:45 (two touching meetings) and 13:00-15:00 (two overlapping meetings). The gaps are:

- 09:15-09:30: only 15 minutes, too short
- 10:45-13:00: 135 minutes
- 15:00-17:00: 120 minutes

## Sample Input 1

```
2
07:00-08:30
17:00-18:00
480
```

## Sample Output 1

```
09:00-17:00
```

## Explanation 1

Both meetings are outside the working day, so the whole day is free. That's exactly 480 minutes, which meets `minLength`.
