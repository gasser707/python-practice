"""Generate hidden tests for the mock exam; every case is checked by two independent solutions."""
import json
import random
from collections import defaultdict

random.seed(20261205)
OUT = "/home/gasser/programming/python-practice/.hidden/mock_exam"


# ---------- Q1 warehouse_orders ----------
def q1_ref(stock, orders):
    inv = defaultdict(int)
    for line in stock:
        item, qty = line.split()
        inv[item] += int(qty)
    rejected = []
    for line in orders:
        oid, items = line.split()
        need = defaultdict(int)
        for part in items.split(","):
            item, qty = part.split(":")
            need[item] += int(qty)
        if all(inv.get(i, 0) >= q for i, q in need.items()):
            for i, q in need.items():
                inv[i] -= q
        else:
            rejected.append(oid)
    return rejected


def q1_alt(stock, orders):
    inv = {}
    for line in stock:
        item, qty = line.split()
        inv[item] = inv.get(item, 0) + int(qty)
    rejected = []
    for line in orders:
        oid, items = line.split()
        trial = dict(inv)
        ok = True
        for part in items.split(","):
            item, qty = part.split(":")
            trial[item] = trial.get(item, 0) - int(qty)
            if trial[item] < 0:
                ok = False
        if ok:
            inv = trial
        else:
            rejected.append(oid)
    return rejected


def q1_input(stock, orders):
    return "\n".join([str(len(stock)), *stock, str(len(orders)), *orders]) + "\n"


def q1_random(n_stock, n_orders, pool, max_qty, max_parts, unknown_rate=0.05):
    items = random.sample(pool, min(len(pool), max(1, n_stock)))
    stock = [f"{random.choice(items)} {random.randint(1, max_qty)}" for _ in range(n_stock)]
    orders = []
    ids = random.sample(range(1, 10**6), n_orders)
    for oid in ids:
        parts = []
        for _ in range(random.randint(1, max_parts)):
            item = random.choice(pool) if random.random() < unknown_rate else random.choice(items)
            parts.append(f"{item}:{random.randint(1, max_qty // 2 + 1)}")
        orders.append(f"{random.choice('ABCDEFGH')}{oid} {','.join(parts)}")
    return stock, orders


def words(n, length=(3, 8)):
    out = set()
    while len(out) < n:
        out.add("".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=random.randint(*length))))
    return sorted(out)


# ---------- Q2 latest_versions ----------
def q2_ref(releases):
    def key(v):
        parts = [int(p) for p in v.split(".")]
        while parts and parts[-1] == 0:
            parts.pop()
        return tuple(parts)

    best = {}
    for line in releases:
        tokens = line.split()
        if len(tokens) == 3:
            continue
        name, ver = tokens
        k = key(ver)
        if name not in best or k > best[name][0]:
            best[name] = (k, ver)
    return [f"{n} {best[n][1]}" for n in sorted(best)]


def q2_alt(releases):
    by_name = defaultdict(list)
    for idx, line in enumerate(releases):
        tokens = line.split()
        if len(tokens) == 2:
            name, ver = tokens
            padded = [int(p) for p in ver.split(".")] + [0] * 4
            by_name[name].append((padded[:4], -idx, ver))
    return [f"{n} {max(by_name[n])[2]}" for n in sorted(by_name)]


def q2_input(releases):
    return "\n".join([str(len(releases)), *releases]) + "\n"


def rand_version():
    parts = [str(random.randint(0, 12)) for _ in range(random.randint(1, 4))]
    if random.random() < 0.2:
        parts.append("0")
    if random.random() < 0.1:
        i = random.randrange(len(parts))
        parts[i] = parts[i].zfill(random.randint(2, 3))
    return ".".join(parts[:4])


def q2_random(n, names):
    out = []
    for _ in range(n):
        line = f"{random.choice(names)} {rand_version()}"
        if random.random() < 0.15:
            line += " yanked"
        out.append(line)
    return out


# ---------- Q3 free_slots ----------
DAY_START, DAY_END = 9 * 60, 17 * 60


def to_min(s):
    h, m = s.split(":")
    return int(h) * 60 + int(m)


def fmt(m):
    return f"{m // 60:02d}:{m % 60:02d}"


def q3_ref(meetings, min_length):
    iv = []
    for line in meetings:
        a, b = line.split("-")
        iv.append((max(to_min(a), DAY_START), min(to_min(b), DAY_END)))
    iv.sort()
    free, cur = [], DAY_START
    for s, e in iv:
        if s >= e:
            continue
        if s > cur:
            free.append((cur, s))
        cur = max(cur, e)
    if cur < DAY_END:
        free.append((cur, DAY_END))
    return [f"{fmt(a)}-{fmt(b)}" for a, b in free if b - a >= min_length]


def q3_alt(meetings, min_length):
    busy = [False] * (24 * 60)
    for line in meetings:
        a, b = line.split("-")
        for m in range(to_min(a), to_min(b)):
            busy[m] = True
    out, m = [], DAY_START
    while m < DAY_END:
        if busy[m]:
            m += 1
            continue
        start = m
        while m < DAY_END and not busy[m]:
            m += 1
        if m - start >= min_length:
            out.append(f"{fmt(start)}-{fmt(m)}")
    return out


def q3_input(meetings, min_length):
    return "\n".join([str(len(meetings)), *meetings, str(min_length)]) + "\n"


def q3_random(n, lo=6 * 60, hi=20 * 60, dur=(5, 180)):
    out = []
    for _ in range(n):
        s = random.randint(lo, hi - 5)
        e = min(s + random.randint(*dur), 23 * 60 + 59)
        out.append(f"{fmt(s)}-{fmt(e)}")
    return out


# ---------- build ----------
def build(name, ref, alt, mk_input, cases, alt_ok=lambda args: True):
    tests = []
    for sample, args in cases:
        exp = ref(*args)
        if alt_ok(args):
            assert exp == alt(*args), (name, args)
        tests.append({"sample": sample, "input": mk_input(*args), "expected": "\n".join(exp).strip()})
    with open(f"{OUT}/{name}.json", "w") as f:
        json.dump(tests, f)
    sizes = [len(t["expected"].splitlines()) for t in tests]
    print(name, len(tests), "tests; output lines:", sizes)
    return tests


# Q1 cases
pool = words(60)
q1 = [
    (True, (["apple 5", "pear 2", "apple 3", "milk 1"],
            ["A1 apple:4,pear:1", "A2 milk:2", "A3 apple:3,apple:2", "A4 pear:1,apple:4", "A5 bread:1"])),
    (True, (["tea 2", "cup 1"], ["B1 tea:1,cup:2", "B2 tea:2"])),
    (False, (["x 10"], ["Z1 x:10", "Z2 x:1"])),                       # exact boundary then empty
    (False, (["x 10", "y 1"], ["Z1 x:3", "Z2 y:1,x:7", "Z3 x:5,x:5,x:1"])),
    (False, (["a 1"], ["Q1 a:1"])),                                    # nothing rejected
    (False, (["a 1"], ["Q1 b:1", "Q2 c:1,a:1", "Q3 a:2"])),            # unknown item blocks whole order
    (False, (["a 3", "a 3", "a 3"], ["Q1 a:9", "Q2 a:1"])),            # repeated stock lines add up
    (False, (["a 5", "b 5"], ["Q1 a:2,b:6", "Q2 a:5", "Q3 b:5"])),     # all-or-nothing
]
for _ in range(6):
    q1.append((False, q1_random(random.randint(1, 15), random.randint(1, 25), pool[:12], 20, 4)))
q1.append((False, q1_random(800, 3000, pool, 1000, 10)))
q1.append((False, q1_random(1000, 10000, pool, 1000, 10, unknown_rate=0.01)))
q1.append((False, q1_random(1000, 10000, pool[:20], 1000, 10, unknown_rate=0.0)))
build("warehouse_orders", q1_ref, q1_alt, q1_input, q1)

# Q2 cases
names = words(40)
q2 = [
    (True, (["web 1.9", "web 1.10", "api 2.0.1", "api 2.1 yanked", "db 3.0", "db 3", "web 1.10.0"],)),
    (True, (["cli 0.9 yanked", "ui 01.002", "ui 1.2.1"],)),
    (False, (["a 1.2", "a 1.2.0", "a 1.2.0.0"],)),                    # all equal -> first seen
    (False, (["a 1.2.0", "a 1.2"],)),
    (False, (["a 1.2", "a 1.2.0.1"],)),
    (False, (["a 2", "a 10", "a 9.99"],)),                            # numeric not string compare
    (False, (["a 1 yanked", "b 1 yanked", "c 0"],)),                  # yanked packages vanish
    (False, (["z 1", "y 1", "x 1", "zz 1", "z 0.1"],)),               # sorted by name
    (False, (["a 1.1 yanked", "a 1.1", "a 1.0"],)),                   # yank is per line
]
for _ in range(6):
    q2.append((False, (q2_random(random.randint(1, 30), names[:6]),)))
q2.append((False, (q2_random(100_000, names),)))
q2.append((False, (q2_random(100_000, names[:3]),)))
build("latest_versions", q2_ref, q2_alt, q2_input, q2)

# Q3 cases
q3 = [
    (True, (["13:00-14:00", "09:30-10:00", "10:00-10:45", "08:00-09:15", "13:30-15:00"], 30)),
    (True, (["07:00-08:30", "17:00-18:00"], 480)),
    (False, ([], 60)),                                                 # no meetings
    (False, ([], 481)),                                                # whole day too short
    (False, (["08:00-18:00"], 1)),                                     # fully booked
    (False, (["09:00-10:00", "10:00-11:00", "11:30-12:00"], 30)),     # touching + exact length
    (False, (["09:00-10:00", "10:00-11:00", "11:30-12:00"], 31)),
    (False, (["10:00-16:00", "11:00-12:00", "12:30-13:00"], 60)),     # nested inside long meeting
    (False, (["06:00-07:00", "18:00-19:00", "12:00-12:01"], 1)),      # outside hours ignored
    (False, (["16:59-17:30", "09:00-09:01"], 1)),
]
for _ in range(6):
    q3.append((False, (q3_random(random.randint(1, 12)), random.randint(1, 120))))
q3.append((False, (q3_random(150, dur=(1, 5)), 1)))
q3.append((False, (q3_random(100_000, dur=(1, 3)), 1)))
q3.append((False, (q3_random(100_000, lo=9 * 60, hi=17 * 60, dur=(1, 2)), 2)))
build("free_slots", q3_ref, q3_alt, q3_input, q3)
