import json, random
from collections import defaultdict
from itertools import combinations
random.seed(1204)

# ---------- key card ----------
def mins(t): h, m = t.split(":"); return int(h) * 60 + int(m)
def kc_ref(names, times):
    by = defaultdict(list)
    for n, t in zip(names, times): by[n].append(mins(t))
    out = []
    for n, ts in by.items():
        ts.sort()
        if any(ts[i + 2] - ts[i] <= 60 for i in range(len(ts) - 2)): out.append(n)
    return sorted(out)
def kc_brute(names, times):
    by = defaultdict(list)
    for n, t in zip(names, times): by[n].append(mins(t))
    return sorted(n for n, ts in by.items()
                  if any(max(c) - min(c) <= 60 for c in combinations(ts, 3)))
def kc_input(names, times):
    return f"{len(names)}\n" + "".join(n + "\n" for n in names) + f"{len(times)}\n" + "".join(t + "\n" for t in times)
def hm(m): return f"{m // 60:02d}:{m % 60:02d}"

kc = [
    (["amy","bob","amy","bob","amy","bob","bob"], ["10:10","08:00","09:10","09:30","09:55","11:00","12:45"], True),
    (["zed","kim","lee","zed","abe","kim","lee","zed","kim","abe","lee","abe"],
     ["23:30","12:00","08:00","23:59","17:00","12:30","08:00","00:10","13:01","17:59","08:00","17:30"], True),
    (["solo"], ["09:00"], False),                                           # one swipe
    (["a","a"], ["09:00","09:00"], False),                                  # only two
    (["a","a","a"], ["10:00","10:30","11:00"], False),                      # exactly 60
    (["a","a","a"], ["10:00","10:30","11:01"], False),                      # 61
    (["a","a","a","a"], ["08:00","10:00","10:40","11:30"], False),          # middle three fit? 10:00-11:30=90 no; 08..10:40 no -> none
    (["a","a","a","a"], ["08:00","10:00","10:40","10:59"], False),          # last three fit
    (["b","b","b","a","a","a","c","c","c"], ["01:00","01:01","01:02","05:00","05:00","05:00","20:00","22:00","23:00"], False),  # alphabetical
    (["x","x","x"], ["23:59","00:00","00:01"], False),                      # no midnight wrap
    (["p","q","p","q","p","q"], ["10:00","10:00","10:20","10:20","10:40","12:00"], False),  # interleaved people
    (["n"] * 5, ["00:00","00:59","01:58","02:57","03:56"], False),          # 59-minute steps: pairs only
]
for k in range(30):                                                          # small random, brute-checked
    n = random.randint(3, 15); ppl = random.sample(["ann","ben","cy","dee","eli"], random.randint(1, 3))
    kc.append(([random.choice(ppl) for _ in range(n)], [hm(random.randint(0, 1439)) for _ in range(n)], False))
kc = kc[:12] + random.sample(kc[12:], 4)
big_people = ["".join(random.choices("abcdefghij", k=random.randint(3, 8))) for _ in range(30000)]
names = [random.choice(big_people) for _ in range(10**5)]
kc.append((names, [hm(random.randint(0, 1439)) for _ in names], False))      # large, many people
names = [random.choice(["alpha","beta","gamma"]) for _ in range(10**5)]
kc.append((names, [hm(random.randint(0, 1439)) for _ in names], False))      # large, few people

out = []
for names, times, sample in kc:
    exp = kc_ref(names, times)
    if len(names) <= 20: assert exp == kc_brute(names, times), (names, times)
    out.append({"sample": sample, "input": kc_input(names, times), "expected": "\n".join(exp)})
json.dump(out, open(".hidden/key_card_alert.json", "w"))
print("key card:", [c["expected"].replace("\n", ",")[:40] for c in out])

# ---------- invalid transactions ----------
def parse(t): n, tm, a, c = t.split(","); return n, int(tm), int(a), c
def it_ref(txs):
    recs = [parse(t) for t in txs]
    by = defaultdict(list)
    for i, r in enumerate(recs): by[r[0]].append(i)
    bad = set()
    for i, (n, tm, a, c) in enumerate(recs):
        if a > 1000: bad.add(i); continue
        for j in by[n]:
            if j != i and recs[j][3] != c and abs(recs[j][1] - tm) <= 60: bad.add(i); break
    return [txs[i] for i in range(len(txs)) if i in bad]
def it_brute(txs):
    recs = [parse(t) for t in txs]; res = []
    for i, x in enumerate(recs):
        if x[2] > 1000 or any(j != i and y[0] == x[0] and y[3] != x[3] and abs(y[1] - x[1]) <= 60 for j, y in enumerate(recs)):
            res.append(txs[i])
    return res
it = [
    (["amy,20,800,paris","amy,50,100,berlin","bob,10,1200,rome","bob,500,50,rome"], True),
    (["cara,0,10,oslo","cara,61,10,lima","cara,200,1001,oslo"], True),
    (["a,100,10,x","a,160,10,y"], False),                                   # exactly 60: both invalid
    (["a,100,10,x","a,120,10,x","a,150,10,x"], False),                      # same city: valid
    (["a,10,1000,x"], False),                                               # exactly 1000: valid
    (["a,10,1001,x","a,10,1001,x"], False),                                 # duplicates both listed
    (["a,10,1500,x","a,20,10,y"], False),                                   # first breaks both rules, listed once
    (["a,10,10,x","b,10,10,y"], False),                                     # different people
    (["a,500,10,x","a,0,10,y","a,1000,10,z"], False),                       # far apart, out of order
    (["a,0,10,x","a,50,10,y","a,100,10,x"], False),                         # chain: all three
    (["m,300,10,x","m,250,10,y","n,260,10,z","m,900,2000,x"], False),
]
for k in range(25):
    n = random.randint(2, 12)
    it.append(([f"{random.choice(['ann','bo','cy'])},{random.randint(0, 300)},{random.randint(0, 1100)},{random.choice(['oslo','rome','lima'])}" for _ in range(n)], False))
it = it[:11] + random.sample(it[11:], 4)
it.append(([f"{random.choice(['ann','bo','cy','dee','eli'])},{random.randint(0, 1000)},{random.randint(0, 1050)},{random.choice(['oslo','rome','lima','kiev'])}" for _ in range(2000)], False))
it.append(([f"u{random.randint(0, 400)},{random.randint(0, 1000)},{random.randint(0, 2000)},{random.choice(['oslo','rome'])}" for _ in range(2000)], False))
out = []
for txs, sample in it:
    exp = it_ref(txs); assert exp == it_brute(txs), txs
    out.append({"sample": sample, "input": f"{len(txs)}\n" + "".join(t + "\n" for t in txs), "expected": "\n".join(exp)})
json.dump(out, open(".hidden/invalid_transactions.json", "w"))
print("invalid tx:", [c["expected"].count("\n") + (1 if c["expected"] else 0) for c in out])
