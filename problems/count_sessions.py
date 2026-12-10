# MEDIUM — count_sessions
#
# You get a list of click events. Each event is a tuple (user, minute),
# where minute is an int. Events are NOT in order, and users are mixed together.
# The same user can have more than one event at the same minute.
#
# A user's clicks are grouped into "sessions":
# - Look at ONE user's clicks in time order.
# - If the gap from the previous click is MORE than `timeout` minutes,
#   a new session starts.
# - A gap of exactly `timeout` minutes stays in the same session.
# - A user's first click always starts their first session.
#
# Return a dict: user -> number of sessions that user had.
# Users are case-sensitive strings. No events -> {}.
# Do not change the input list.
# Example: [("a",0), ("a",30), ("a",61)], timeout=30 -> {"a": 2}
#
# ---------- REQUIREMENTS (fill in before coding) ----------
# 1. Input (your words):
# 2. Exact output shape:
# 3. One tiny example per rule (your own shorthand):
# 4. What isn't promised:
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from.
# -----------------------------------------------------------

def count_sessions(events, timeout):
    d_events = {}
    for user,minutes in events:
        if user not in d_events:
            d_events[user]= set()
            d_events[user].add(minutes)
        else:
            d_events[user].add(minutes)
    for k,v in d_events.items():
        d_events[k]=sorted(list(v))

 
    output = {}
    for k,v in d_events.items():
        sessions = 1
        for i in range(0,len(v)-1):
            if v[i+1]-v[i]>timeout:
                sessions+=1
        output[k]=sessions 

    return output



        



# ---------------- harness (don't edit) ----------------
import copy
tests = [
    # (([], 30), {}),
    # (([("a", 0)], 30), {"a": 1}),
    # (([("a", 0), ("a", 30)], 30), {"a": 1}),
    # (([("a", 0), ("a", 31)], 30), {"a": 2}),
    # (([("a", 100), ("a", 0), ("a", 50)], 30), {"a": 3}),
    # (([("a", 0), ("a", 0), ("a", 0)], 30), {"a": 1}),
    # (([("a", 0), ("a", 20), ("a", 40), ("a", 60)], 30), {"a": 1}),
    # (([("a", 0), ("b", 10), ("a", 50), ("b", 20)], 30), {"a": 2, "b": 1}),
    # (([("A", 0), ("a", 5)], 30), {"A": 1, "a": 1}),
    (([("a", 0), ("a", 10), ("a", 100), ("a", 200), ("a", 205)], 30), {"a": 3}),
    # (([("a", 3), ("a", 3), ("a", 4)], 0), {"a": 2}),
    # (([("x", 0), ("x", 60), ("y", 0)], 60), {"x": 1, "y": 1}),
    # (([("a", 40), ("a", 0), ("a", 20)], 30), {"a": 1}),
]
passed = 0
for i, ((ev, t), exp) in enumerate(tests, 1):
    before = copy.deepcopy(ev)
    got = count_sessions(ev, t)
    ok = got == exp and ev == before
    passed += ok
    note = "" if ev == before else "  (input was changed!)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(tests)} passed")