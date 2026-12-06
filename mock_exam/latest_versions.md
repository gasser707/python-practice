# Latest Versions

A package registry keeps a log of every release. For each package, find its latest version.

Each release line is `"<name> <version>"`, for example `"web 1.10.2"`. A line can also end with ` yanked` (`"web 1.11 yanked"`), which means that release was withdrawn. **Ignore yanked lines completely.**

## Comparing versions

A version is 1 to 4 numbers separated by dots.

- Compare versions **numerically**, part by part from the left: `1.10` is newer than `1.9`, and `2` is newer than `1.99.99`.
- Missing parts count as `0`, so `1.2`, `1.2.0` and `1.2.0.0` are **equal**.
- Parts may have leading zeros: `01.002` is the same as `1.2`.
- If several releases of a package tie for the latest version, use the one that appears **first** in the log, **printed exactly as written**.

## Function Description

Complete the function `latestVersions` in the editor below.

`latestVersions` has the following parameter:

- `string releases[n]`: the release log, in order

**Returns**

- `string[]`: one `"<name> <version>"` line per package, **sorted by package name**. Packages whose releases are all yanked don't appear.

## Input Format

The first line contains `n`. Each of the next `n` lines contains a release line.

## Constraints

- `1 ≤ n ≤ 10^5`
- Package names are 1 to 10 lowercase letters.
- Each version part is 1 to 3 digits.
- Every line is well-formed. At least one line isn't yanked.

## Sample Input 0

```
7
web 1.9
web 1.10
api 2.0.1
api 2.1 yanked
db 3.0
db 3
web 1.10.0
```

## Sample Output 0

```
api 2.0.1
db 3.0
web 1.10
```

## Explanation 0

- `api`: `2.1` is yanked, so the latest is `2.0.1`.
- `db`: `3.0` and `3` are equal, and `3.0` came first.
- `web`: `1.10` is newer than `1.9`. `1.10.0` ties with it but came later.

## Sample Input 1

```
3
cli 0.9 yanked
ui 01.002
ui 1.2.1
```

## Sample Output 1

```
ui 1.2.1
```

## Explanation 1

`cli` only has a yanked release, so it isn't listed. For `ui`, `01.002` is `1.2`, which is older than `1.2.1`.
