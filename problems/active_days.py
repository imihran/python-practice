# EASY — active_days
#
# You get a list of login events. Each event is a tuple (user, day),
# for example ("ann", "2026-11-02"). The same user can log in more than
# once on the same day.
# Return a dict: user -> number of DIFFERENT days that user logged in.
# Only include users who logged in on at least `min_days` different days.
# Users and days are case-sensitive strings.
# Example: [("ann","d1"), ("ann","d1"), ("ann","d2"), ("bob","d1")], min_days=2 -> {"ann": 2}
# No events -> {}.
# Do not change the input.
#
# ---------- REQUIREMENTS (fill in before coding) ----------
# 1. Input (your words):
# 2. Exact output shape:
# 3. One tiny example per rule (your own shorthand):
# 4. What isn't promised:
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from.
# -----------------------------------------------------------

def active_days(events, min_days):
    min_days_log = {}
    for e in events:
        if e not in min_days_log:
            min_days_log[(e[0],e[1])]=1
        else:
            min_days_log[(e[0],e[1])]+=1
    output = {}
    
    for k,v  in min_days_log.items():
        if k[0] not in output:
            output[k[0]]=1
        else:
            output[k[0]]+=1
    output_final = {}
    for k,v in output.items():
        if v>= min_days:
            output_final[k]=v
    return output_final



# ---------------- harness (don't edit) ----------------
import copy
tests = [
    (([], 1), {}),
   
    (([("ann", "d1")], 1), {"ann": 1}),
   
    (([("ann", "d1")], 2), {}),

    (([("ann", "d1"), ("ann", "d1"), ("ann", "d2"), ("bob", "d1")], 2), {"ann": 2}),

    (([("ann", "d1"), ("ann", "d1"), ("ann", "d1")], 1), {"ann": 1}),
    (([("ann", "d1"), ("bob", "d1"), ("bob", "d2"), ("cy", "d3")], 1), {"ann": 1, "bob": 2, "cy": 1}),
    (([("Ann", "d1"), ("ann", "d2")], 1), {"Ann": 1, "ann": 1}),
    (([("ann", "d1"), ("ann", "D1")], 2), {"ann": 2}),
    (([("x", "d1"), ("x", "d2"), ("x", "d3"), ("y", "d1"), ("y", "d1"), ("y", "d2")], 3), {"x": 3}),
    (([("x", "d1"), ("y", "d2")], 5), {}),
]
passed = 0
for i, ((ev, md), exp) in enumerate(tests, 1):
    before = copy.deepcopy(ev)
    got = active_days(ev, md)
    ok = got == exp and ev == before
    passed += ok
    note = "" if ev == before else "  (input was changed!)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(tests)} passed")