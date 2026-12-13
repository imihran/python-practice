# MEDIUM — covered_minutes
#
# You get a list of watch events. Each event is a tuple (user, start, end),
# where start and end are ints (minutes) and start < end always.
# A user watched every minute from start up to, but NOT including, end.
# So (u, 0, 5) covers minutes 0,1,2,3,4 -> 5 minutes.
#
# Events are NOT in order, and users are mixed together.
# One user's events can overlap, sit inside each other, touch, or repeat.
# A minute a user watched counts only ONCE for that user, even if several
# of their events cover it.
#
# Return a dict: user -> total number of distinct minutes that user watched.
# Users are case-sensitive strings. No events -> {}.
# Do not change the input list.
# Example: [("a",0,5), ("a",3,8)] -> {"a": 8}
#
# ---------- REQUIREMENTS (fill in before coding) ----------
# 1. Input (your words):
# 2. Exact output shape:
# 3. One tiny example per rule (your own shorthand):
# 4. What isn't promised:
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from.
# -----------------------------------------------------------

def covered_minutes(events):
    # build the data and sort it by start date 
    data = {}
    for user,start,end in events:
        if user not in data:
            data[user]=list()
            data[user].append([start,end])
        else: data[user].append([start,end])


    # sort it 
    for k,v in data.items():
        data[k] = sorted(v,key=lambda r: r[0])

    output = {}
    for k,v in data.items():
        for start, end in v:
            if k not in output:
                output[k]=[[start,end]]
            else:
                if (start >= output[k][-1][0] and start <= output[k][-1][1] and end >= output[k][-1][1]):
                    output[k][-1][1] = end
                if (start >= output[k][-1][0] and start <= output[k][-1][1] and end <= output[k][-1][1]):
                    pass
                else:
                    output[k].append([start,end])
    final_output ={}
    for k,v in output.items():
        final_output[k]=0
        for i in v:
            final_output[k]+=i[1]-i[0]
    
    return final_output

            



            

            




    


# ---------------- harness (don't edit) ----------------
import copy
tests = [
    ([], {}),
    ([("a", 0, 5)], {"a": 5}),
    ([("a", 0, 5), ("a", 10, 12)], {"a": 7}),
    ([("a", 0, 5), ("a", 3, 8)], {"a": 8}),
    ([("a", 0, 10), ("a", 2, 4)], {"a": 10}),
    ([("a", 3, 8), ("a", 0, 5)], {"a": 8}),
    ([("a", 0, 5), ("a", 5, 8)], {"a": 8}),
    ([("a", 0, 5), ("b", 3, 8)], {"a": 5, "b": 5}),
    ([("A", 0, 1), ("a", 0, 1)], {"A": 1, "a": 1}),
    ([("a", 0, 10), ("a", 2, 4), ("a", 6, 12)], {"a": 12}),
    ([("a", 0, 4), ("a", 0, 4)], {"a": 4}),
    ([("a", 20, 25), ("a", 0, 3), ("a", 2, 6), ("a", 10, 11)], {"a": 12}),
    ([("a", 0, 3), ("a", 10, 12), ("a", 1, 11)], {"a": 12}),
    ([("a", 0, 2), ("b", 1, 4), ("a", 3, 5), ("b", 0, 1)], {"a": 4, "b": 4}),
]
passed = 0
for i, (ev, exp) in enumerate(tests, 1):
    before = copy.deepcopy(ev)
    got = covered_minutes(ev)
    ok = got == exp and ev == before
    passed += ok
    note = "" if ev == before else "  (input was changed!)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(tests)} passed")