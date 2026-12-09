# MEDIUM — longest_streak
#
# You get a list of login events. Each event is a tuple (user, day),
# where day is an int (day 1, day 2, ...). Events are NOT in order.
# The same user can log in more than once on the same day.
#
# A "streak" is a run of consecutive days, like 4, 5, 6.
# Days 4 and 6 are NOT consecutive (5 is missing).
# A repeat login on the same day does not make a streak longer.
#
# Return a dict: user -> length of that user's LONGEST streak.
# Only include users whose longest streak is at least `min_len`.
# Users are case-sensitive strings. No events -> {}.
# Do not change the input.
# Example: [("ann",1), ("ann",2), ("ann",2), ("ann",4)], min_len=2 -> {"ann": 2}
#
# ---------- REQUIREMENTS (fill in before coding) ----------
# 1. Input (your words):
# 2. Exact output shape:
# 3. One tiny example per rule (your own shorthand):
# 4. What isn't promised:
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from.
# -----------------------------------------------------------

def longest_streak(events, min_len):
    streak = {}
    for e in events: 
        if e[0] not in streak:
            streak[e[0]]=set()
            streak[e[0]].add(e[1])
        else: 
            streak[e[0]].add(e[1])
    
    # convert set into sorted list
    for k,v in streak.items():
        streak[k]=list(sorted(v))


    output = {}
    for k,v in streak.items():
        strk =1
        prior_strk=1
        for i in range(0,len(v)-1):
            if((v[i+1]-v[i])==1):
               strk +=1
            else:
                prior_strk = max(prior_strk, strk)
                strk =1
        strk= max(prior_strk, strk)
        
        
        output[k]=strk
    
    return {k:v for k,v in output.items() if v >=min_len}
       



    


# ---------------- harness (don't edit) ----------------
import copy
tests = [
    (([], 1), {}),
    (([("ann", 1)], 1), {"ann": 1}),
    (([("ann", 1)], 2), {}),
    (([("ann", 1), ("ann", 2), ("ann", 3)], 1), {"ann": 3}),
    (([("ann", 3), ("ann", 1), ("ann", 2)], 1), {"ann": 3}),
    (([("ann", 1), ("ann", 2), ("ann", 2), ("ann", 4)], 2), {"ann": 2}),
    (([("ann", 1), ("ann", 1), ("ann", 1)], 2), {}),
    (([("ann", 1), ("ann", 3), ("ann", 5)], 1), {"ann": 1}),
    (([("ann", 2), ("ann", 1), ("ann", 5), ("ann", 6), ("ann", 7)], 1), {"ann": 3}),
    (([("ann", 1), ("bob", 2), ("ann", 2), ("bob", 4)], 2), {"ann": 2}),
    (([("Ann", 1), ("ann", 2)], 1), {"Ann": 1, "ann": 1}),
    (([("x", 10), ("x", 11), ("y", 5), ("y", 6), ("y", 7), ("z", 1)], 3), {"y": 3}),
    (([("x", 1), ("x", 2), ("x", 3), ("x", 7), ("x", 8)], 4), {}),
    (([("ann", 1), ("ann", 2), ("ann", 3), ("ann", 5), ("ann", 7)], 1), {"ann": 3}),

]
passed = 0
for i, ((ev, ml), exp) in enumerate(tests, 1):
    before = copy.deepcopy(ev)
    got = longest_streak(ev, ml)
    ok = got == exp and ev == before
    passed += ok
    note = "" if ev == before else "  (input was changed!)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(tests)} passed")