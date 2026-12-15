# Difficulty: Medium
# Practice
#
# shortest_quota_seconds(records, quota)
#
# records: a list of ingest records. Each record is a tuple (source, ts, kb),
#          where source is a str, ts is an int (seconds), and kb is a
#          positive int (kilobytes delivered by that record).
# quota: a positive int (kilobytes).
#
# Records are NOT in time order, and sources are mixed together.
# A source may deliver several records at the same ts; all of them count.
#
# For each source, consider time ranges [a, b] where a and b are ts values
# of that source's records and a <= b. The range covers every record of
# that source whose ts is between a and b, including a and b.
# The range's duration is b - a seconds, and its volume is the total kb of
# the records it covers.
#
# For each source, find the smallest duration of any range whose volume is
# at least quota. If no range of that source reaches quota, even one
# covering all of its records, the source's answer is None.
# A single record whose kb is at least quota gives duration 0.
#
# Return a dict mapping each source that appears in records to its answer
# (an int number of seconds, or None).
# No records -> {}.
# Do not change the input list or its tuples.
#
# Example:
#   records = [("ingest", 12, 6), ("ingest", 0, 4), ("ingest", 10, 6),
#              ("ingest", 3, 5)]
#   quota = 10
#   [3, 12] covers 5 + 6 + 6 = 17 kb and lasts 9 s.
#   [10, 12] covers 6 + 6 = 12 kb and lasts 2 s.
#   -> {"ingest": 2}
#
# ---------- REQUIREMENTS (fill in before coding) ----------
# 1. Input (your words):
#
# 2. Exact output shape:
#
# 3. One tiny example per rule (your own shorthand):
#
# 4. What isn't promised:
#
# BEFORE YOU RUN: for every `if` in your code, name the spec line it implements
# -----------------------------------------------------------

def shortest_quota_seconds(records, quota):
    data = {}

    for r,t,s in records:
        if r not in data:
            data[r]= set()
            data[r].add((t,s))
        else:
            data[r].add((t,s))
    
    
    for r,d in data.items():
        data[r] = sorted(d,key=lambda r: r[0])   

    for r,d in data.items():     
        l = 0
        r=1
        current_volume = d[l][1]+d[r][1]
        while r<len(d):
            if(current_volume<quota):
                r+=1
                current_volume+=d[r][1]
            else:
                l+=1
                current_volume-=d[l-1][1]


    
    return data



# ---------------- harness (don't edit) ----------------
import copy
tests = [
    # ([], 5, {}),
    # ([("api", 7, 3)], 3, {"api": 0}),
    # ([("api", 7, 3)], 4, {"api": None}),
    ([("ingest", 12, 6), ("ingest", 0, 4), ("ingest", 10, 6), ("ingest", 3, 5)], 10,
     {"ingest": 2}),
    # ([("api", 0, 2), ("api", 5, 2), ("api", 9, 2)], 4,
    #  {"api": 4}),
    # ([("api", 0, 2), ("api", 5, 2), ("api", 9, 2)], 5,
    #  {"api": 9}),
    # ([("api", 0, 3), ("api", 4, 3), ("api", 4, 3), ("api", 20, 1)], 6,
    #  {"api": 0}),
    # ([("api", 0, 1), ("api", 1, 1), ("api", 2, 1), ("api", 3, 5)], 5,
    #  {"api": 0}),
    # ([("api", 0, 1), ("api", 1, 1), ("api", 2, 1), ("api", 3, 5)], 6,
    #  {"api": 1}),
    # ([("api", 10, 4), ("api", 0, 4), ("api", 6, 4), ("api", 3, 4)], 8,
    #  {"api": 3}),
    # ([("api", 0, 5), ("web", 1, 1), ("api", 2, 5), ("web", 50, 1), ("web", 51, 1)], 2,
    #  {"api": 0, "web": 1}),
    # ([("api", 0, 1), ("web", 0, 9), ("api", 4, 1), ("web", 30, 9)], 9,
    #  {"api": None, "web": 0}),
    # ([("Web", 0, 2), ("web", 0, 2), ("Web", 8, 2)], 4,
    #  {"Web": 8, "web": None}),
    # ([("api", 100, 1), ("api", 0, 3), ("api", 40, 3), ("api", 41, 3), ("api", 90, 2)], 6,
    #  {"api": 1}),
    # ([("api", 5, 2), ("api", 5, 2), ("api", 5, 2)], 6,
    #  {"api": 0}),
]
passed = 0
for i, (rec, quota, exp) in enumerate(tests, 1):
    before = copy.deepcopy(rec)
    got = shortest_quota_seconds(rec, quota)
    ok = got == exp and rec == before
    passed += ok
    note = "" if rec == before else "  (input was changed!)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(tests)} passed")