# Error Summary

Your team's services write log lines like this:

```
2026-12-01T10:15:00 ERROR payments Timeout after 30s
```

That's four fields separated by spaces: a **timestamp**, a **level**, a **service** name, and a **message**. The message is the rest of the line and may contain spaces.

On-call engineers want a quick summary: for each service that logged at least one error, how many errors it had and what the **most recent** error said.

## Function Description

Complete the function `summarizeErrors` in the editor below.

`summarizeErrors` has the following parameter:

- `string logs[n]`: the log lines, **not necessarily in time order**

**Returns**

- `string[]`: one line per service with at least one `ERROR`, formatted as

  ```
  <service> <error_count> <latest_error_message>
  ```

  ordered by `error_count` (highest first), then by service name (alphabetical). Return an empty list if there are no errors.

## Rules

- **timestamp** has the format `YYYY-MM-DDTHH:MM:SS` and must be a real date and time.
- **level** is `INFO`, `WARN` or `ERROR`, in any letter case (`error` and `Error` count as `ERROR`).
- **service** is a single word. **message** is everything after it and must not be empty.
- Ignore leading and trailing whitespace on a line.
- **Skip malformed lines**: missing fields, an invalid timestamp, or an unknown level. Don't crash.
- The "latest" error is the one with the latest timestamp. If two errors from the same service have the same timestamp, the one that appears later in `logs` wins.

## Input Format

The first line contains an integer `n`. Each of the next `n` lines contains one log line.

## Constraints

- `0 ≤ n ≤ 10^5`
- Each line is at most 200 characters long.

## Sample Input 0

```
5
2026-12-01T10:15:00 ERROR payments Timeout after 30s
2026-12-01T10:16:00 INFO payments Retry succeeded
2026-12-01T09:00:00 error auth Invalid token
2026-12-01T08:00:00 ERROR payments Card declined
2026-12-01T10:20:00 WARN search Slow query
```

## Sample Output 0

```
payments 2 Timeout after 30s
auth 1 Invalid token
```

## Explanation 0

- `payments` has two errors. The later one (10:15) is "Timeout after 30s", even though "Card declined" appears later in the input.
- `auth` has one error. Its level is lowercase `error`, which still counts.
- `search` only has a warning, so it isn't listed.

## Sample Input 1

```
4
2026-12-01T10:00:00 ERROR api Boom
not a log line
2026-12-01T25:00:00 ERROR api Bad hour
2026-12-01T11:00:00 FATAL api Unknown level
```

## Sample Output 1

```
api 1 Boom
```

## Explanation 1

Only the first line is valid. The second has too few fields, the third has an impossible hour (25), and the fourth has an unknown level.
