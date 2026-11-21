# Difficulty: Easy  (one pass, one dict)
#
# Task: net_spend(txns)
# txns: list of (user_id, amount) tuples.
#   user_id: str. amount: float (refunds are negative).
# Return a dict: user_id -> sum of ALL that user's amounts, rounded to 2 decimals.
# Refunds (negative) and zero amounts COUNT.
# Every user that appears in txns appears in the output, even if net is 0.0 or negative.
# Do not mutate the input. Empty list -> {}.
#
# REQUIREMENTS (fill in before coding)
# 1. Input: what is each argument, and what is each piece of a tuple? - tuples of users string and amounts floats 
# 2. Output shape: exact type and structure - dict, sum of all users transactions. 
# 3. One tiny example per rule (shorthand is fine):
#  u1,2 , u1 , -2  --> u1 , 0 .00
#  u1, 0 - > u1, 0.00 
# u1 , -2 _. u1, -2.00
# 4. Not promised: sorted? duplicates? case? value ranges? other? - not sorted, not asking to check if each input is valid. 
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from. this is a case when i need to find users, and keep track of their amount. the output is a dict so my data structure is a dict. 

def net_spend(txns):
    output = {}
    for t in txns:
        if (t[0] not in output):
            output[t[0]]=t[1]
        else:
            output[t[0]]= output[t[0]] + t[1]

    return {u: round(v,2)  for u,v in output.items()}

   

# ---------------- test harness (don't edit below) ----------------
import copy
TESTS = [
    # ([("u1", 10.0), ("u2", 5.0), ("u1", 2.5)], {"u1": 12.5, "u2": 5.0}),
  
    # ([("u1", 20.0), ("u1", -5.0)], {"u1": 15.0}),
  
    # ([("u1", 7.0), ("u1", -7.0)], {"u1": 0.0}),
  
    # ([("u9", 0.0)], {"u9": 0.0}),
  
    # ([], {}),
  
    # ([("a", 0.1), ("a", 0.2)], {"a": 0.3}),
  
    ([("zz", -3.0), ("U1", 1.0), ("u1", 2.0)], {"zz": -3.0, "U1": 1.0, "u1": 2.0}),
]
passed = 0
for i, (inp, exp) in enumerate(TESTS, 1):
    before = copy.deepcopy(inp)
    got = net_spend(inp)
    ok = got == exp and inp == before
    passed += ok
    note = "" if inp == before else "  (input was mutated)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(TESTS)} passed")