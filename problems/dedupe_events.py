# Difficulty: Easy  (one pass, one set, one list)
#
# Task: dedupe_events(events)
# events: list of (event_id, user_id, ts) tuples.
#   event_id: str. user_id: str. ts: int.
# Return a LIST of tuples: keep only the FIRST row seen for each event_id.
# Keep the original input order (do not sort).
# Skip rows where event_id is "" (empty string).
# Do not mutate the input. Empty list -> [].
#
# REQUIREMENTS (fill in before coding)
# 1. Input: what is each argument, and what is each piece of a tuple? - list of tuples. event string, uesrs string, ts as int. 
# 2. Output shape: exact type and structure - list of tuples , event , user, ts 
# 3. One tiny example per rule: 
#   keep only the FIRST row seen for each event_id. - [("e1", "u1", 100), ("e2", "u2", 101), ("e1", "u1", 102)]  ---> [("e1", "u1", 100), ("e2", "u2", 101)]
#   Keep the original input order (do not sort) - [("e9", "u1", 5), ("e3", "u2", 1)] --> [("e9", "u1", 5), ("e3", "u2", 1)]
#   Skip rows where event_id is "" (empty string) - [("", "u1", 1), ("e1", "u1", 2), ("", "u2", 3)] --> [("e1", "u1", 2)]
#   Do not mutate the input. Empty list -> [] - ([], []) 
# 4. Not promised: sorted? duplicates? case? empty values? other? -- not sorted, user_id and ts can also be invalid , E1 and e1 are not the same thing, 

def dedupe_events(events):
    # your code here
    seen = {}
    for e in events: 
        if (len(e)==3):
            if (e[0]!="" and e[0] is not None):
                if (e[0] not in seen): 
                    seen[e[0]] = (e[1],e[2])
    output = []
    for k, v in seen.items():
        output.append((k,v[0],v[1]))
    return output 
# feedback dont do cehcks if the problem is not asking for .. could have used a set vs a dic. 
                
    


# ---------------- test harness (don't edit below) ----------------
import copy
TESTS = [
    ([("e1", "u1", 100), ("e2", "u2", 101), ("e1", "u1", 102)],
     [("e1", "u1", 100), ("e2", "u2", 101)]),
   
    ([("e9", "u1", 5), ("e3", "u2", 1)],
     [("e9", "u1", 5), ("e3", "u2", 1)]),
   
    ([("", "u1", 1), ("e1", "u1", 2), ("", "u2", 3)],
     [("e1", "u1", 2)]),
   
    ([], []),
   
    ([("e1", "u1", 50), ("e1", "u2", 10)],
     [("e1", "u1", 50)]),
   
    ([("E1", "u1", 1), ("e1", "u1", 2)],
     [("E1", "u1", 1), ("e1", "u1", 2)]),
]
passed = 0
for i, (inp, exp) in enumerate(TESTS, 1):
    before = copy.deepcopy(inp)
    got = dedupe_events(inp)
    ok = got == exp and inp == before
    passed += ok
    note = "" if inp == before else "  (input was mutated)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(TESTS)} passed")