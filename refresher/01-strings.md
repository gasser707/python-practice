[← Index](index.md)

# Strings

Strings are immutable: every method returns a new string.

```python
s = "  Hello, World  "
s.strip()            # "Hello, World"     (also lstrip / rstrip)
s.strip().lower()    # "hello, world"     (upper, title, capitalize)
"a,b,,c".split(",")  # ["a", "b", "", "c"]
"a  b c".split()     # ["a", "b", "c"]    no arg: splits on any whitespace, drops empties
"a  b".split(" ")    # ["a", "", "b"]     explicit " " keeps empties (common bug)
"k=v=w".split("=", 1)   # ["k", "v=w"]   maxsplit
"x: y".partition(": ")  # ("x", ": ", "y")  always 3 parts, no exception
"-".join(["a", "b"])    # "a-b"           join takes an iterable of strings
"abc"[::-1]             # "cba"           reverse
"hello"[1:4]            # "ell"           slice [start:stop), stop excluded
"hello"[-1]             # "o"
"auth:".endswith(":")   # True            (startswith too; accepts a tuple)
"auth:".removesuffix(":")  # "auth"       (3.9+; removeprefix too)
"ell" in "hello"        # True
"hello".find("z")       # -1              (index() raises ValueError instead)
"hello".count("l")      # 2
"hello".replace("l", "L")  # "heLLo"
"abc123".isdigit(), "abc".isalpha(), "ab1".isalnum(), " ".isspace()  # False, True, True, True
"-5".isdigit()          # False           minus sign isn't a digit; use try: int(s)
ord("a"), chr(97)       # 97, "a"
ord(c) - ord("a")       # 0..25 index for a lowercase letter (26-slot count arrays)
import string; string.ascii_lowercase   # "abcdefghijklmnopqrstuvwxyz"
f"{name}: {count:>3} {ratio:.2f}"   # f-strings: width, alignment, decimals
```

Building a string in a loop: collect parts in a list, then `"".join(parts)`.
