import json, random, sys
from datetime import datetime
random.seed(1203)
LEVELS = {"INFO", "WARN", "ERROR"}

def ref(logs):
    latest = {}   # service -> (ts, idx, msg)
    counts = {}
    for idx, line in enumerate(logs):
        parts = line.strip().split(maxsplit=3)
        if len(parts) < 4: continue
        ts, level, service, msg = parts
        if level.upper() not in LEVELS: continue
        try: t = datetime.strptime(ts, "%Y-%m-%dT%H:%M:%S")
        except ValueError: continue
        if level.upper() != "ERROR": continue
        counts[service] = counts.get(service, 0) + 1
        if service not in latest or (t, idx) >= latest[service][:2]:
            latest[service] = (t, idx, msg)
    order = sorted(counts, key=lambda s: (-counts[s], s))
    return [f"{s} {counts[s]} {latest[s][2]}" for s in order]

S0 = ["2026-12-01T10:15:00 ERROR payments Timeout after 30s",
      "2026-12-01T10:16:00 INFO payments Retry succeeded",
      "2026-12-01T09:00:00 error auth Invalid token",
      "2026-12-01T08:00:00 ERROR payments Card declined",
      "2026-12-01T10:20:00 WARN search Slow query"]
S1 = ["2026-12-01T10:00:00 ERROR api Boom", "not a log line",
      "2026-12-01T25:00:00 ERROR api Bad hour", "2026-12-01T11:00:00 FATAL api Unknown level"]
cases = [(S0, True), (S1, True)]
cases += [
    ([], False),                                                    # no lines
    (["2026-12-01T10:00:00 INFO a ok", "2026-12-01T10:01:00 WARN b hmm"], False),  # no errors
    (["2026-12-01T10:00:00 ERROR zeta x", "2026-12-01T10:00:00 ERROR alpha y",
      "2026-12-01T10:00:00 ERROR mid z"], False),                   # count ties -> alphabetical
    (["2026-12-01T10:00:00 ERROR db first", "2026-12-01T10:00:00 ERROR db second"], False),  # same ts: later line wins
    (["   2026-12-01T10:00:00 ERROR db Disk  full on /var   ", "", "   "], False),  # whitespace, empty lines
    (["2026-12-01T10:00:00 ERROR api", "2026-12-01T10:00:00 ERROR api    ",
      "2026-12-01T10:00:00 ERROR", "2026-12-01T10:05:00 ErRoR api real one"], False),  # missing message
    (["2026-02-30T10:00:00 ERROR api bad day", "2026-12-01 10:00:00 ERROR api space not T",
      "yesterday ERROR api vague", "2026-12-01T10:00:60 ERROR api bad sec",
      "2026-12-01T09:59:59 ERROR api valid"], False),               # invalid timestamps
    (["2025-12-31T23:59:59 ERROR billing old year", "2026-01-01T00:00:00 ERROR billing new year",
      "2026-01-01T00:00:01 INFO billing fine", "2025-06-01T12:00:00 error billing older"], False),  # year boundary, out of order
    (["2026-12-01T10:00:00 DEBUG api x", "2026-12-01T10:00:00 err api y",
      "2026-12-01T10:00:00 Warn api z", "2026-12-01T10:00:00 Error web ok"], False),  # level variants
]
svcs = ["auth", "payments", "search", "api", "db", "billing", "web", "queue"]
def rand_line():
    r = random.random()
    if r < 0.05: return "garbage line here"
    if r < 0.08: return f"2026-13-0{random.randint(1,9)}T10:00:00 ERROR api bad month"
    ts = f"2026-{random.randint(1,12):02d}-{random.randint(1,28):02d}T{random.randint(0,23):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}"
    lvl = random.choice(["INFO", "WARN", "ERROR", "error", "Error", "info"])
    return f"{ts} {lvl} {random.choice(svcs)} event {random.randint(1, 10**6)} happened"
for n in (500, 10**5, 10**5):
    cases.append(([rand_line() for _ in range(n)], False))

out = [{"sample": s, "input": f"{len(l)}\n" + "".join(x + "\n" for x in l),
        "expected": "\n".join(ref(l))} for l, s in cases]
json.dump(out, open(sys.argv[1], "w"))
for c in out[:13]: print(repr(c["expected"]))
