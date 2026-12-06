[← Index](index.md)

# Classes and dataclasses

A dataclass is a normal class where Python writes the boilerplate: from the field list it generates `__init__`, a readable `__repr__`, and `__eq__` that compares values. Use one when the class is mostly data (a parsed record, a `User`, a `Point`).

```python
import dataclasses
from dataclasses import dataclass, field

@dataclass(frozen=True)            # frozen: immutable and hashable
class Point:
    x: int
    y: int = 0                     # default value

p = Point(1, 2)                    # Point(x=1, y=2)    readable when printed
Point(3)                           # Point(x=3, y=0)
p == Point(1, 2)                   # True               compares field values
p.x = 5                            # FrozenInstanceError
{p: "home"}                        # frozen, so usable as a dict key or in a set
dataclasses.replace(p, y=9)        # Point(x=1, y=9)    a modified copy
dataclasses.asdict(p)              # {'x': 1, 'y': 2}   handy before json.dumps

@dataclass
class Cart:
    items: list[str] = field(default_factory=list)   # mutable default needs a factory
    def add(self, item: str) -> None:                # methods work as usual
        self.items.append(item)

@dataclass(order=True)             # adds < and >, comparing fields in order
class Version:
    major: int
    minor: int
sorted([Version(1, 2), Version(0, 9)])   # [Version(major=0, minor=9), Version(major=1, minor=2)]
```

A normal class fits when it's mostly behavior: state that changes through methods, with rules to enforce.

```python
class Account:
    def __init__(self, owner: str, balance: int = 0) -> None:   # Ruby: initialize
        self.owner = owner                  # self is explicit everywhere (Ruby: @owner)
        self.balance = balance

    def withdraw(self, amount: int) -> None:
        if amount > self.balance:
            raise ValueError("insufficient funds")
        self.balance -= amount

    @property
    def is_empty(self) -> bool:             # read as acct.is_empty, no parentheses
        return self.balance == 0

    @classmethod
    def from_line(cls, line: str) -> "Account":   # alternate constructor
        owner, balance = line.split(",")
        return cls(owner, int(balance))

    def __repr__(self) -> str:              # Ruby: inspect
        return f"Account({self.owner!r}, {self.balance})"

acct = Account.from_line("amy,50")          # no `new`: call the class
acct.withdraw(20)                           # Account('amy', 30)
```

| Python | Ruby | TypeScript |
|---|---|---|
| `__init__(self, ...)` | `initialize` | `constructor` |
| `self.x` | `@x` | `this.x` |
| `__repr__` / `__str__` | `inspect` / `to_s` | `toString()` |
| `@dataclass` | `Struct.new` | class with parameter properties |
| `@dataclass(frozen=True)` | `Data.define` | `readonly` fields |
