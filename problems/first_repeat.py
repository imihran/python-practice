# EASY — first_repeat (set membership)
#
# You get a list of user ids (strings) in the order they visited a page.
# Return the first id to show up a SECOND time, meaning the id whose
# repeat visit happens earliest in the list.
# If no id ever repeats, return None.
# Ids are case-sensitive: "A" and "a" are different users.
# Example: ["ann", "bob", "ann"] -> "ann"
# Example: ["ann", "bob", "bob", "ann"] -> "bob"   (bob's repeat comes first)
# Empty list -> None.
# Do not change the input.
#
# ---------- REQUIREMENTS (fill in before coding) ----------
# 1. Input (your words):
# 2. Exact output shape:
# 3. One tiny example per rule (your own shorthand):
# 4. What isn't promised:
# BEFORE YOU RUN: for every `if` in your code, name the spec line it comes from.
# -----------------------------------------------------------

def first_repeat(visits):
    if len(visits)==0:
        return None
    seen = {} # could have been a set. 
    
    for v in visits:
        if v not in seen:
            seen[v]=1
        else: 
            seen[v]+=1
            if seen[v]==2:
                return v
    return None


# ---------------- harness (don't edit) ----------------
import copy
tests = [
    ([], None),
    (["ann"], None),
    (["ann", "bob", "ann"], "ann"),
    (["ann", "bob", "bob", "ann"], "bob"),
    (["ann", "bob", "cy"], None),
    (["x", "y", "z", "y", "x"], "y"),
    (["A", "a"], None),
    (["a", "a"], "a"),
    (["u1", "u2", "u3", "u1", "u2", "u2"], "u1"),
    (["p", "q", "r", "s", "t", "s", "p"], "s"),
]
passed = 0
for i, (inp, exp) in enumerate(tests, 1):
    before = copy.deepcopy(inp)
    got = first_repeat(inp)
    ok = got == exp and inp == before
    passed += ok
    note = "" if inp == before else "  (input was changed!)"
    print(f"Test {i}: {'PASS' if ok else 'FAIL'}  got={got!r}  expected={exp!r}{note}")
print(f"{passed}/{len(tests)} passed")