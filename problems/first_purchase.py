# Difficulty: Easy  (one pass, one dict)
#
# Task: first_purchase(purchases)
# purchases: list of (user_id, date) tuples.
#   user_id: str. date: str "YYYY-MM-DD", or None.
# Return a dict: user_id -> that user's EARLIEST date.
# Skip rows where date is None.
# A user whose dates are all None does not appear.
# Do not mutate the input. Empty list -> {}.
#
# REQUIREMENTS (fill in before coding)
# 1. Input: what is each argument, and what is each piece of a tuple? - list of tuples of user_Id and date. user_id is str and date is str with "YYYY-MM-DD" format 
# 2. Out-put shape: exact type and structure - dict. of user id and date. 
# 3. One tiny example per rule: users earliest purchase, skip rows where date == none, users whos dataes are all none do not appear . do not mutate input
# users earlies purchase 
#  ("u1", "2026-11-03"), ("u1", "2026-11-01") -- {(("u1", "2026-11-01")}
#  ("u1", None) -- skip none 
# all none dates we do skip the user completely 
# [], {}
# 4. Not promised: sorted? duplicates? case? None? other? not sorted, could have duplicate

def first_purchase(purchases):

    output = {}
    for p in purchases: 
        if (len(p)==2):
            if (p[1]!=None):
                if(p[0]not in output):
                    output[p[0]]=p[1]
                else:
                    if(p[1]<output[p[0]]):
                        output[p[0]]=p[1]


    # your code here
    return output


# ---------------- test harness (don't edit below) ----------------
import copy
TESTS = [
    ([("u1", "2026-11-03"), ("u1", "2026-11-01"), ("u2", "2026-10-30")],
    
     {"u1": "2026-11-01", "u2": "2026-10-30"}),
    
    ([("u1", None), ("u1", "2026-11-05")], {"u1": "2026-11-05"}),
    ([("u1", None)], {}),
    ([], {}),
    ([("a", "2026-01-02"), ("a", "2026-01-02")], {"a": "2026-01-02"}),
    ([("x", "2026-12-31"), ("y", "2025-01-01"), ("x", "2026-02-01")],
     {"x": "2026-02-01", "y": "2025-01-01"}),
]
passed = 0
for i, (inp, exp) in enumerate(TESTS, 1):
    before = copy.deepcopy(inp)
    got = first_purchase(inp)
    ok = got == exp and inp == before
    passed += ok
    note = "" if inp == before else "  (input was mutated)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(TESTS)} passed")