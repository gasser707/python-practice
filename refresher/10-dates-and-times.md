[← Index](index.md)

# Dates and times

```python
from datetime import datetime, date, timedelta

dt = datetime.fromisoformat("2026-12-01T10:15:00")   # datetime(2026, 12, 1, 10, 15)  fast
datetime.strptime("01/12/2026 10:15", "%d/%m/%Y %H:%M")   # any format, but ~25x slower
dt.strftime("%Y-%m-%d %H:%M")      # '2026-12-01 10:15'   datetime -> string
dt.isoformat()                     # '2026-12-01T10:15:00'
dt.year, dt.month, dt.hour         # (2026, 12, 10)
dt.weekday(), dt.strftime("%A")    # (1, 'Tuesday')    Monday is 0
dt + timedelta(days=1, hours=2)    # datetime(2026, 12, 2, 12, 15)

a = datetime(2026, 12, 1, 10, 0)
b = datetime(2026, 12, 3, 12, 30)
a < b                              # True       compare directly
b - a                              # timedelta(days=2, seconds=9000)
(b - a).total_seconds()            # 181800.0   use this, not .seconds (which drops the days)
(b - a).days                       # 2
date(2026, 12, 25) - date(2026, 12, 1)   # 24 days
date(2026, 2, 30)                  # ValueError: day is out of range for month
datetime.now(), date.today()
```

Format codes: `%Y` year, `%m` month, `%d` day, `%H` hour (24h), `%M` minute, `%S` second, `%A` weekday name, `%b` short month name.

Gotcha: comparing a datetime that has a timezone with one that doesn't raises `TypeError`. `fromisoformat` creates one with a timezone if the string ends in something like `+02:00`.
