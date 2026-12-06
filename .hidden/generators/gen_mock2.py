"""Hidden tests for mock exam 2; each case checked by two independent solutions."""
import bisect
import json
import random
from collections import defaultdict, deque

random.seed(20261206)
OUT = "/home/gasser/programming/python-practice/.hidden/mock_exam_2"


# ---------- Q1 leaderboard ----------
def q1_ref(results):
    totals = defaultdict(int)
    for line in results:
        name, points = line.split()
        totals[name] += int(points)
    ordered = sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))
    out, rank = [], 0
    for position, (name, total) in enumerate(ordered, start=1):
        if position == 1 or total != ordered[position - 2][1]:
            rank = position
        out.append(f"{rank} {name} {total}")
    return out


def q1_alt(results):
    totals = {}
    for line in results:
        name, points = line.split()
        totals[name] = totals.get(name, 0) + int(points)
    neg_sorted = sorted(-t for t in totals.values())
    rows = []
    for name, total in totals.items():
        better = bisect.bisect_left(neg_sorted, -total)  # players with strictly higher total
        rows.append((better + 1, name, total))
    rows.sort()
    return [f"{r} {n} {t}" for r, n, t in rows]


def q1_input(results):
    return "\n".join([str(len(results)), *results]) + "\n"


# ---------- Q2 rate_limiter ----------
def q2_ref(requests, limit, window):
    recent = defaultdict(deque)
    out = []
    for line in requests:
        ts, user = line.split()
        t = int(ts)
        q = recent[user]
        while q and q[0] <= t - window:
            q.popleft()
        if len(q) < limit:
            q.append(t)
            out.append("ALLOW")
        else:
            out.append("DENY")
    return out


def q2_alt(requests, limit, window):
    allowed = []  # (t, user)
    out = []
    for line in requests:
        ts, user = line.split()
        t = int(ts)
        count = sum(1 for (pt, pu) in allowed if pu == user and t - window < pt <= t)
        if count < limit:
            allowed.append((t, user))
            out.append("ALLOW")
        else:
            out.append("DENY")
    return out


def q2_input(requests, limit, window):
    return "\n".join([str(len(requests)), *requests, str(limit), str(window)]) + "\n"


def q2_random(n, users, max_gap, limit, window):
    t, out = random.randint(0, 5), []
    for _ in range(n):
        t += random.randint(0, max_gap)
        out.append(f"{t} {random.choice(users)}")
    return (out, limit, window)


# ---------- Q3 session_totals ----------
END_OF_DAY = 24 * 60


def to_min(s):
    h, m = s.split(":")
    return int(h) * 60 + int(m)


def q3_ref(events):
    totals = {}
    logged_in_at = {}
    for line in events:
        hhmm, user, action = line.split()
        t = to_min(hhmm)
        totals.setdefault(user, 0)
        if action == "LOGIN":
            logged_in_at.setdefault(user, t)
        elif user in logged_in_at:
            totals[user] += t - logged_in_at.pop(user)
    for user, start in logged_in_at.items():
        totals[user] += END_OF_DAY - start
    ordered = sorted(totals.items(), key=lambda kv: (-kv[1], kv[0]))
    return [f"{u} {m}" for u, m in ordered]


def q3_alt(events):
    per_user = defaultdict(list)
    for line in events:
        hhmm, user, action = line.split()
        per_user[user].append((to_min(hhmm), action))
    rows = []
    for user, evs in per_user.items():
        total, start = 0, None
        for t, action in evs + [(END_OF_DAY, "LOGOUT")]:
            if action == "LOGIN" and start is None:
                start = t
            elif action == "LOGOUT" and start is not None:
                total += t - start
                start = None
        rows.append((-total, user))
    rows.sort()
    return [f"{u} {-neg}" for neg, u in rows]


def q3_input(events):
    return "\n".join([str(len(events)), *events]) + "\n"


def fmt(m):
    return f"{m // 60:02d}:{m % 60:02d}"


def q3_random(n, users, login_bias=0.5):
    times = sorted(random.randint(0, END_OF_DAY - 1) for _ in range(n))
    return ([f"{fmt(t)} {random.choice(users)} {'LOGIN' if random.random() < login_bias else 'LOGOUT'}"
             for t in times],)


def q3_realistic(n_users, users):
    """Mostly well-behaved sessions with some noise."""
    evs = []
    for user in random.sample(users, n_users):
        t = random.randint(0, 300)
        while t < END_OF_DAY - 1:
            evs.append((t, user, "LOGIN"))
            if random.random() < 0.1:
                evs.append((min(t + random.randint(0, 30), END_OF_DAY - 1), user, "LOGIN"))
            t += random.randint(0, 240)
            if t >= END_OF_DAY or random.random() < 0.05:
                break
            evs.append((t, user, "LOGOUT"))
            if random.random() < 0.1:
                evs.append((t, user, "LOGOUT"))
            t += random.randint(1, 240)
    evs.sort(key=lambda e: e[0])
    return ([f"{fmt(t)} {u} {a}" for t, u, a in evs],)


# ---------- shared ----------
def words(n, length=(2, 8)):
    out = set()
    while len(out) < n:
        out.add("".join(random.choices("abcdefghijklmnopqrstuvwxyz", k=random.randint(*length))))
    return sorted(out)


def build(name, ref, alt, mk_input, cases, alt_ok=lambda args: True):
    tests = []
    for sample, args in cases:
        exp = ref(*args)
        if alt_ok(args):
            assert exp == alt(*args), (name, args if len(str(args)) < 400 else "big")
        tests.append({"sample": sample, "input": mk_input(*args), "expected": "\n".join(exp).strip()})
    with open(f"{OUT}/{name}.json", "w") as f:
        json.dump(tests, f)
    print(name, len(tests), "tests; output lines:", [len(t["expected"].splitlines()) for t in tests])


names = words(80)

# Q1
q1 = [
    (True, (["ana 10", "ben 7", "cy 5", "ana -3", "dee 9", "cy 2", "eve 4"],)),
    (True, (["bo 3", "al 3", "cat 1"],)),
    (False, (["zed -5"],)),
    (False, (["a 0", "b 0", "c 0"],)),                       # everyone tied
    (False, (["a 5", "b 4", "c 3"],)),                       # no ties
    (False, (["a 5", "b 5", "c 4", "d 4", "e 1"],)),         # 1 1 3 3 5
    (False, (["x 10", "x -10", "y -1", "z 3", "z -4"],)),    # zeros and negatives
    (False, (["b 2", "a 1", "b -1"],)),                      # tie created by summing
]
for _ in range(6):
    q1.append((False, ([f"{random.choice(names[:8])} {random.randint(-5, 10)}" for _ in range(random.randint(1, 20))],)))
q1.append((False, ([f"{random.choice(names)} {random.randint(-100, 100)}" for _ in range(100_000)],)))
q1.append((False, ([f"{random.choice(names)} {random.randint(0, 3)}" for _ in range(100_000)],)))
build("leaderboard", q1_ref, q1_alt, q1_input, q1)

# Q2
q2 = [
    (True, (["1 ana", "2 ana", "3 bob", "5 ana", "11 ana", "12 ana", "12 ana"], 2, 10)),
    (True, (["7 cy", "7 cy", "8 cy"], 1, 1)),
    (False, (["0 a", "0 a", "0 a", "0 a"], 3, 5)),                     # same instant
    (False, (["0 a", "0 b", "0 a", "0 b"], 1, 100)),                   # per user
    (False, (["0 a", "9 a", "10 a", "19 a", "20 a"], 1, 10)),          # exact boundary
    (False, (["0 a", "1 a", "2 a", "3 a", "11 a", "12 a"], 2, 10)),    # denied don't count
    (False, (["5 a"], 1, 1)),
]
for _ in range(6):
    q2.append((False, q2_random(random.randint(1, 30), names[:3], 3, random.randint(1, 4), random.randint(1, 15))))
q2.append((False, q2_random(3000, names[:5], 2, 5, 30)))
q2.append((False, q2_random(100_000, names[:2], 1, 100, 1000)))
q2.append((False, q2_random(100_000, names, 3, 3, 50)))
q2.append((False, q2_random(100_000, ["solo"], 0, 50, 100_000)))   # one user, all same second
build("rate_limiter", q2_ref, q2_alt, q2_input, q2, alt_ok=lambda a: len(a[0]) <= 3000)

# Q3
q3 = [
    (True, (["08:00 ana LOGIN", "08:30 bob LOGIN", "09:00 ana LOGIN", "09:15 ana LOGOUT",
             "09:20 cy LOGOUT", "10:00 bob LOGOUT", "23:00 ana LOGIN"],)),
    (True, (["10:00 bo LOGIN", "10:00 al LOGIN", "11:00 al LOGOUT", "11:00 bo LOGOUT"],)),
    (False, (["12:00 dee LOGIN", "12:00 dee LOGOUT"],)),                # zero-length session
    (False, (["00:00 a LOGIN"],)),                                      # open all day
    (False, (["23:59 a LOGIN"],)),
    (False, (["05:00 a LOGOUT", "06:00 a LOGOUT"],)),                   # only stray logouts
    (False, (["01:00 a LOGIN", "02:00 a LOGOUT", "02:00 a LOGOUT", "03:00 a LOGIN", "04:30 a LOGOUT"],)),
    (False, (["01:00 b LOGIN", "01:30 b LOGIN", "02:00 b LOGIN", "03:00 b LOGOUT"],)),
    (False, (["09:00 z LOGIN", "10:00 y LOGIN", "11:00 z LOGOUT", "12:00 y LOGOUT"],)),  # tie -> name
]
for _ in range(5):
    q3.append((False, q3_random(random.randint(1, 25), names[:4])))
q3.append((False, q3_realistic(30, names)))
q3.append((False, q3_random(100_000, names)))
q3.append((False, q3_realistic(80, names)))
build("session_totals", q3_ref, q3_alt, q3_input, q3)
